// Sprint 61-02 (odluke Kresimira 4. 12. 2026): trase dana – jedna vožnja Von → cilj po danu, uvijek jedan smjer.
// Trasa je krivudava kao dosad: 1–2 usputna grada, 700–1000 km kroz mrežu (spiele.yaml dreieck: min_km / max_km), Von i cilj
// barem min_luft km zračno, nijedna stanica dvaput, nigdje okret veći od 120°, zaobilaznost po mogućnosti ≤ 1,45 × najkraći put.
// Von: ravnomjerno po kolodvorima (najmanje korišteni prvi), isti Von ne unutar 7 dana; cilj isto ravnomjerno, ne jučerašnji.
// Ponovljivo (fiksno sjeme): isti ulaz = iste trase. Dani koji u bazi već imaju dan (daily_offers) se ne diraju.
// Tablica: public.tag_trassen (migracija 20261204150000_sprint61_02_tag_trassen.sql). Pitanja dana: tag_pakete (61-01), spaja ih baza (61-03).
//
// Pokretanje (Kresimir, iz B_App/web):
//   npm run trassen -- --trocken          ← samo pregled (data/trassen-<igra>.json), ništa se ne šalje
//   npm run trassen                       ← 400 dana od 1. 11. 2026 u bazu
//   npm run trassen -- --tage 500         ← više dana;  --spiel <igra> (zadano de)
// Potrebno u .env.local: NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spielId, spielKonfig } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const CONTENT = path.resolve(WEB, "../content");
const argv = process.argv.slice(2);
const TROCKEN = argv.includes("--trocken");
const TAGE = Number(argv[argv.indexOf("--tage") + 1]) > 0 && argv.includes("--tage") ? Number(argv[argv.indexOf("--tage") + 1]) : 400;
// Sprint 61 (odluka Kresimira 4. 12. 2026): novi raspored – Tag 1 = 1. 11. 2026 (content/spiele.yaml start se mijenja u 61-04)
const START = "2026-11-01";
const SPIEL = spielId(CONTENT);
const S = spielKonfig(CONTENT, SPIEL);
const SEED = 20261101;
const SPERRE_VON = 7; // isti Von ne unutar 7 dana

function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rand = rng(SEED);
const mischen = (arr) => {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};

// --- mreža i najkraći putovi (kao dosad u plan.mjs) ---
const orte = Object.fromEntries(S.orte.map((o) => [o.id, o]));
const kanten = S.kanten;
const nachbarn = Object.fromEntries(Object.keys(orte).map((id) => [id, []]));
for (const [a, b, km] of kanten) {
  nachbarn[a].push([b, km]);
  nachbarn[b].push([a, km]);
}
function dijkstra(von) {
  const dist = { [von]: 0 };
  const vor = {};
  const offen = new Set(Object.keys(orte));
  while (offen.size) {
    let u = null;
    for (const x of offen) if (dist[x] !== undefined && (u === null || dist[x] < dist[u])) u = x;
    if (u === null) break;
    offen.delete(u);
    for (const [v, km] of nachbarn[u])
      if (dist[u] + km < (dist[v] ?? Infinity)) {
        dist[v] = dist[u] + km;
        vor[v] = u;
      }
  }
  return { dist, vor };
}
const alle = Object.fromEntries(Object.keys(orte).map((id) => [id, dijkstra(id)]));
const alleDist = Object.fromEntries(Object.keys(orte).map((id) => [id, alle[id].dist]));
function pfad(von, nach) {
  const ids = [nach];
  while (ids[0] !== von) ids.unshift(alle[von].vor[ids[0]]);
  return ids;
}
const luft = (a, b) => {
  const A = orte[a], B = orte[b];
  const R = 6371, p1 = (A.lat * Math.PI) / 180, p2 = (B.lat * Math.PI) / 180;
  const dp = p2 - p1, dl = ((B.lon - A.lon) * Math.PI) / 180;
  return 2 * R * Math.asin(Math.sqrt(Math.sin(dp / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) ** 2));
};

// --- trasa ---
const MIN_KM = S.dreieck.minKm;
const MAX_KM = S.dreieck.maxKm;
const MIN_LUFT = S.dreieck.minLuft;
const MAX_KNICK = 120;
const MAX_UMWEG = 1.45;
const kandidaten = Object.keys(orte).filter((id) => orte[id].typ !== "natur" || ["sylt", "ruegen", "zugspitze", "lindau", "berchtesgaden"].includes(id));
const ueberKandidaten = Object.keys(orte).filter((id) => orte[id].typ !== "natur");
const kmKante = {};
for (const [a, b, km] of kanten) kmKante[a + "|" + b] = kmKante[b + "|" + a] = km;
const laenge = (ids) => ids.slice(1).reduce((s, id, i) => s + kmKante[ids[i] + "|" + id], 0);
const xy = (id) => [orte[id].lon * Math.cos((51 * Math.PI) / 180), orte[id].lat];
function knick(a, b, c) {
  const [ax, ay] = xy(a), [bx, by] = xy(b), [cx, cy] = xy(c);
  const ux = bx - ax, uy = by - ay, vx = cx - bx, vy = cy - by;
  const cos = (ux * vx + uy * vy) / (Math.hypot(ux, uy) * Math.hypot(vx, vy) || 1);
  return (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
}
function trasseOk(ids) {
  if (new Set(ids).size !== ids.length) return false;
  const km = laenge(ids);
  if (km < MIN_KM || km > MAX_KM) return false;
  for (let i = 1; i < ids.length - 1; i++) if (knick(ids[i - 1], ids[i], ids[i + 1]) > MAX_KNICK) return false;
  return true;
}
function trasse(von, nach) {
  const direkt = alleDist[von][nach];
  const gefunden = new Map();
  for (let p = 0; p < 500; p++) {
    const n = p < 250 ? 1 : 2;
    const ueber = mischen(ueberKandidaten.filter((x) => x !== von && x !== nach)).slice(0, n);
    ueber.sort((x, y) => alleDist[von][x] - alleDist[von][y]);
    const punkte = [von, ...ueber, nach];
    let ids = [von];
    for (let i = 1; i < punkte.length; i++) ids = ids.concat(pfad(punkte[i - 1], punkte[i]).slice(1));
    const key = ids.join(">");
    if (!gefunden.has(key) && trasseOk(ids)) gefunden.set(key, { ids, ueber, km: Math.round(laenge(ids)), umweg: laenge(ids) / direkt });
  }
  const liste = [...gefunden.values()];
  if (!liste.length) return null;
  const gut = liste.filter((t) => t.umweg <= MAX_UMWEG);
  const t = gut.length ? mischen(gut)[0] : liste.sort((x, y) => x.umweg - y.umweg)[0];
  return { ueber: t.ueber, km: t.km, ids: t.ids };
}

// --- dani ---
const einsatzVon = Object.fromEntries(kandidaten.map((k) => [k, 0]));
const einsatzZiel = Object.fromEntries(kandidaten.map((k) => [k, 0]));
const letzteVon = [];
let gesternZiel = null;
const datumFuerTag = (n) => {
  const d = new Date(`${START}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + n - 1);
  return d.toISOString().slice(0, 10);
};
function tagWaehlen() {
  for (let p = 0; p < 4000; p++) {
    const vonPool = kandidaten.filter((k) => !letzteVon.includes(k));
    const von = mischen(vonPool).slice(0, 12).sort((x, y) => einsatzVon[x] - einsatzVon[y])[0];
    const zielPool = kandidaten.filter((k) => k !== von && k !== gesternZiel && luft(von, k) >= MIN_LUFT);
    const ziel = mischen(zielPool).slice(0, 12).sort((x, y) => einsatzZiel[x] - einsatzZiel[y])[0];
    if (!ziel) continue;
    const t = trasse(von, ziel);
    if (!t) continue;
    einsatzVon[von]++;
    einsatzZiel[ziel]++;
    letzteVon.push(von);
    if (letzteVon.length > SPERRE_VON) letzteVon.shift();
    gesternZiel = ziel;
    return { von, ziel, trasse: t };
  }
  throw new Error(`ne mogu naći trasu ${MIN_KM}–${MAX_KM} km`);
}

const zeilen = [];
for (let tag = 1; tag <= TAGE; tag++) {
  const t = tagWaehlen();
  zeilen.push({ spiel: SPIEL, datum: datumFuerTag(tag), tag, von: t.von, ziel: t.ziel, trasse: t.trasse });
}
const km = zeilen.map((z) => z.trasse.km);
const vonAnzahl = Object.values(einsatzVon);
console.log(
  `trassen: ${zeilen.length} dana (${zeilen[0].datum} … ${zeilen[zeilen.length - 1].datum}), ${MIN_KM}–${MAX_KM} km (stvarno ${Math.min(...km)}–${Math.max(...km)}, prosjek ${Math.round(km.reduce((a, b) => a + b, 0) / km.length)}),` +
    ` Von po kolodvoru ${Math.min(...vonAnzahl)}–${Math.max(...vonAnzahl)}×`
);
fs.writeFileSync(path.join(WEB, "data", `trassen-${SPIEL}.json`), JSON.stringify(zeilen.map((z) => ({ tag: z.tag, datum: z.datum, von: z.von, ziel: z.ziel, km: z.trasse.km, ueber: z.trasse.ueber })), null, 1));
if (TROCKEN) {
  console.log(`trassen: --trocken, ništa nije poslano (pregled: data/trassen-${SPIEL}.json)`);
  process.exit(0);
}

function envLaden() {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p))
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  return { ...env, ...process.env };
}
const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");
const kopf = { apikey: KEY, Authorization: `Bearer ${KEY}`, "Content-Type": "application/json" };

// dani koji već postoje u bazi (daily_offers) ostaju kakvi jesu
const r0 = await fetch(`${URL_}/rest/v1/daily_offers?select=game_date&country=eq.${SPIEL}&game_date=gte.${START}`, { headers: kopf });
if (!r0.ok) throw new Error(`daily_offers: ${r0.status} ${await r0.text()}`);
const vorhanden = new Set((await r0.json()).map((x) => x.game_date));
const neu = zeilen.filter((z) => !vorhanden.has(z.datum));
console.log(`trassen: ${vorhanden.size} dana već ima dan u bazi (ne diram), šaljem ${neu.length}`);
for (let i = 0; i < neu.length; i += 100) {
  const r = await fetch(`${URL_}/rest/v1/tag_trassen?on_conflict=spiel,datum`, {
    method: "POST",
    headers: { ...kopf, Prefer: "resolution=merge-duplicates,return=minimal" },
    body: JSON.stringify(neu.slice(i, i + 100)),
  });
  if (!r.ok) throw new Error(`tag_trassen: ${r.status} ${await r.text()}`);
}
console.log("trassen: gotovo");

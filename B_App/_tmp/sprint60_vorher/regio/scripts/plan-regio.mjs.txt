// Sprint 10b – raspored dana Regio igara: content/plan/<igra>/tag-XX.yaml (format 2, isti kao glavna igra).
// Razlike prema glavnoj igri (content/spiele.yaml → regio_regeln; Claudeov prijedlog 20. 11. 2026):
//   - Tagesdreieck u mreži regije (netz_<igra>.yaml), trase dreieck_min_km–dreieck_max_km (≈ 300–400 km)
//   - samo Hinfahrt, fragen_pro_tag pitanja (6): svako iz drugog područja, težina leicht/mittel/schwer 3 : 2 : 1,
//     isti dan ne dvaput iz iste podgrupe; pitanje iz Kataloga ide u igru samo jednom
//   - pitanja: content/katalog-regio/<regio>/ (status: bereit), id kat_<regio>_GG_PP_QQ
//   - zasad bez lokalnih pitanja (routenfragen)
// Dok nema Regio pitanja: `--opce` posuđuje opća pitanja (stare kategorije i Katalog) – SAMO za lokalni test igre;
// takav plan nosi `test_opce: true` i supabase:tage ga odbija.
//
// Pokretanje (iz B_App/web):
//   npm run plan:regio                              ← svih 5 regija (postojeće dane ne dira)
//   npm run plan:regio -- --spiel nord              ← jedna regija (ili de-regio-nord)
//   npm run plan:regio -- --ueberschreiben          ← sve iznova
//   npm run plan:regio -- --spiel nord --opce       ← test bez Regio pitanja
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";
import { fileURLToPath } from "node:url";
import { FORMAT, dreieckPruefen } from "./dreieck.mjs";
import { katalogLaden } from "./katalog.mjs";
import { spielKonfig, spielPfade, spieleLaden } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const CONTENT = path.resolve(HIER, "../../content");
const SEED = 20261120;
const UEBERSCHREIBEN = process.argv.includes("--ueberschreiben");
const OPCE = process.argv.includes("--opce");
const BEREICHE = ["geografie", "natur", "essen", "sport", "kultur", "wissenschaft", "alltag", "offen"];
const MAX_TAGE = 40;
const PAUSE_MIN = 30, PAUSE_MAX = 60; // samo za posuđene stare kategorije (--opce)
const MAX_KNICK = 120;
const MAX_UMWEG = 1.45;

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
function yamlDateien(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...yamlDateien(p));
    else if (e.name.endsWith(".yaml") && !e.name.endsWith(".neu.yaml")) out.push(p);
  }
  return out;
}

// ---------- pitanja ----------
function pitanjaLaden(S) {
  const KATS = [];
  const HAUPT = spielPfade(CONTENT, S.id).haupt; // 44-07: glavna igra regije (de)
  const reg = katalogLaden(CONTENT, S.regio, HAUPT);
  for (const { k } of reg.bereit) {
    if (!BEREICHE.includes(k.bereich)) continue;
    KATS.push({ id: k.id, bereich: k.bereich, basis: k.basis, s: k.schwierigkeit, frei: 0, genutzt: 0, katalog: true });
  }
  const info = { regio: KATS.length, regioAlle: reg.alle.length, opce: 0 };
  if (OPCE) {
    for (const f of yamlDateien(path.join(CONTENT, "kategorien"))) {
      const k = yaml.load(fs.readFileSync(f, "utf8"));
      if (!(k.routen || []).includes(HAUPT) || !BEREICHE.includes(k.bereich)) continue;
      KATS.push({ id: k.id, bereich: k.bereich, basis: k.basis || k.id, s: k.schwierigkeit || "leicht", frei: 0, genutzt: 0, opce: true });
      info.opce++;
    }
    for (const { k } of katalogLaden(CONTENT, null, HAUPT).bereit) {
      if (!BEREICHE.includes(k.bereich)) continue;
      KATS.push({ id: k.id, bereich: k.bereich, basis: k.basis, s: k.schwierigkeit, frei: 0, genutzt: 0, katalog: true, opce: true });
      info.opce++;
    }
  }
  return { KATS, info };
}

function planen(S) {
  const rand = rng(SEED + S.id.length * 7919 + S.id.charCodeAt(9));
  const mischen = (arr) => {
    const a = [...arr];
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  };
  const waehle = (arr) => arr[Math.floor(rand() * arr.length)];
  const ziel = path.join(CONTENT, "plan", S.id);
  const ANZ = S.regeln.fragen_pro_tag;
  const MIX = S.schwierigkeit; // { leicht, mittel, schwer }
  if (MIX.leicht + MIX.mittel + MIX.schwer !== ANZ) throw new Error(`${S.id}: schwierigkeit ${JSON.stringify(MIX)} ne daje ${ANZ} pitanja`);

  const { KATS, info } = pitanjaLaden(S);
  // bez --ueberschreiben postojeći dani ostaju: njihova pitanja iz Kataloga su potrošena
  if (!UEBERSCHREIBEN && fs.existsSync(ziel)) {
    const vorhanden = new Set();
    for (const f of fs.readdirSync(ziel).filter((x) => /^tag-\d+\.yaml$/.test(x)))
      for (const id of yaml.load(fs.readFileSync(path.join(ziel, f), "utf8"))?.hinfahrt ?? []) vorhanden.add(id);
    for (const k of KATS) if (k.katalog && vorhanden.has(k.id)) k.frei = Infinity;
  }
  const bester = (arr) => {
    const reg = arr.filter((k) => !k.opce);
    if (reg.length) arr = reg; // prava Regio pitanja imaju prednost
    const m = Math.min(...arr.map((k) => k.genutzt));
    return waehle(arr.filter((k) => k.genutzt === m));
  };
  function fahrtPlanen(t) {
    const frei = (b, s) => KATS.filter((k) => k.bereich === b && k.s === s && k.frei <= t);
    // područja: ANZ različitih, težine prema MIX
    for (let p = 0; p < 200; p++) {
      const bereiche = mischen(BEREICHE).slice(0, ANZ);
      const stufen = mischen([...Array(MIX.leicht).fill("leicht"), ...Array(MIX.mittel).fill("mittel"), ...Array(MIX.schwer).fill("schwer")]);
      if (bereiche.some((b, i) => !frei(b, stufen[i]).length)) continue;
      const ids = [], basen = new Set(), gewaehlt = [];
      let ok = true;
      for (let i = 0; i < ANZ && ok; i++) {
        const pool = frei(bereiche[i], stufen[i]).filter((k) => !basen.has(k.basis));
        if (!pool.length) { ok = false; break; }
        const k = bester(pool);
        ids.push(k.id); basen.add(k.basis); gewaehlt.push(k);
      }
      if (ok) return gewaehlt;
    }
    return null;
  }
  const TAGESPLAN = [];
  for (let t = 0; t < MAX_TAGE; t++) {
    const f = fahrtPlanen(t);
    if (!f) break;
    for (const k of f) {
      k.frei = k.katalog ? Infinity : t + PAUSE_MIN + Math.floor(rand() * (PAUSE_MAX - PAUSE_MIN + 1));
      k.genutzt++;
    }
    TAGESPLAN.push(f);
  }
  const TAGE = TAGESPLAN.length;

  // ---------- mreža i trase (isto kao plan.mjs, parametri regije) ----------
  const orte = Object.fromEntries(S.orte.map((o) => [o.id, o]));
  const kanten = S.kanten;
  const nachbarn = Object.fromEntries(Object.keys(orte).map((id) => [id, []]));
  for (const [a, b, km] of kanten) {
    nachbarn[a].push([b, km]);
    nachbarn[b].push([a, km]);
  }
  function dijkstra(von) {
    const dist = { [von]: 0 }, vor = {};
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
  const pfad = (von, nach) => {
    const ids = [nach];
    while (ids[0] !== von) ids.unshift(alle[von].vor[ids[0]]);
    return ids;
  };
  const luft = (a, b) => {
    const A = orte[a], B = orte[b];
    const p1 = (A.lat * Math.PI) / 180, p2 = (B.lat * Math.PI) / 180;
    const dp = p2 - p1, dl = ((B.lon - A.lon) * Math.PI) / 180;
    return 2 * 6371 * Math.asin(Math.sqrt(Math.sin(dp / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) ** 2));
  };
  const { minKm: MIN_KM, maxKm: MAX_KM, minLuft: MIN_LUFT } = S.dreieck;
  const kandidaten = Object.keys(orte);
  const ueberKandidaten = Object.keys(orte).filter((id) => orte[id].typ !== "natur");
  const kmKante = {};
  for (const [a, b, km] of kanten) kmKante[a + "|" + b] = kmKante[b + "|" + a] = km;
  const laenge = (ids) => ids.slice(1).reduce((s, id, i) => s + kmKante[ids[i] + "|" + id], 0);
  const xy = (id) => [orte[id].lon * Math.cos((51 * Math.PI) / 180), orte[id].lat];
  const knick = (a, b, c) => {
    const [ax, ay] = xy(a), [bx, by] = xy(b), [cx, cy] = xy(c);
    const ux = bx - ax, uy = by - ay, vx = cx - bx, vy = cy - by;
    const cos = (ux * vx + uy * vy) / (Math.hypot(ux, uy) * Math.hypot(vx, vy) || 1);
    return (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
  };
  const trasseOk = (ids) => {
    if (new Set(ids).size !== ids.length) return false;
    const km = laenge(ids);
    if (km < MIN_KM || km > MAX_KM) return false;
    for (let i = 1; i < ids.length - 1; i++) if (knick(ids[i - 1], ids[i], ids[i + 1]) > MAX_KNICK) return false;
    return true;
  };
  function trasse(von, nach) {
    const direkt = alle[von].dist[nach];
    const gefunden = new Map();
    const direktIds = pfad(von, nach);
    if (trasseOk(direktIds)) gefunden.set(direktIds.join(">"), { ids: direktIds, ueber: [], km: Math.round(laenge(direktIds)), umweg: 1 });
    for (let p = 0; p < 500; p++) {
      const n = p < 250 ? 1 : 2;
      const ueber = mischen(ueberKandidaten.filter((x) => x !== von && x !== nach)).slice(0, n);
      ueber.sort((x, y) => alle[von].dist[x] - alle[von].dist[y]);
      const punkte = [von, ...ueber, nach];
      let ids = [von];
      for (let i = 1; i < punkte.length; i++) ids = ids.concat(pfad(punkte[i - 1], punkte[i]).slice(1));
      const key = ids.join(">");
      if (!gefunden.has(key) && trasseOk(ids)) gefunden.set(key, { ids, ueber, km: Math.round(laenge(ids)), umweg: laenge(ids) / direkt });
    }
    const svi = [...gefunden.values()];
    if (!svi.length) return null;
    const gut = svi.filter((t) => t.umweg <= MAX_UMWEG);
    return gut.length ? mischen(gut)[0] : svi.sort((x, y) => x.umweg - y.umweg)[0];
  }
  const einsatz = Object.fromEntries(kandidaten.map((k) => [k, 0]));
  let gestern = new Set();
  const umgekehrt = (t) => ({ ids: [...t.ids].reverse(), ueber: [...t.ueber].reverse(), km: t.km, umweg: t.umweg });
  function waehleDreieck() {
    for (let p = 0; p < 6000; p++) {
      const pool = p < 3000 ? kandidaten.filter((k) => !gestern.has(k)) : kandidaten;
      const uzorak = mischen(pool).slice(0, 20).sort((x, y) => einsatz[x] - einsatz[y]);
      const a = uzorak[0];
      const b = uzorak.find((x) => x !== a && luft(a, x) >= MIN_LUFT);
      if (!b) continue;
      const c = uzorak.find((x) => x !== a && x !== b && luft(a, x) >= MIN_LUFT && luft(b, x) >= MIN_LUFT);
      if (!c) continue;
      const st = mischen([a, b, c]);
      const trassen = {};
      let ok = true;
      for (let i = 0; i < 3 && ok; i++)
        for (let j = i + 1; j < 3 && ok; j++) {
          const t = trasse(st[i], st[j]);
          if (!t) ok = false;
          else {
            trassen[`${st[i]}>${st[j]}`] = t;
            trassen[`${st[j]}>${st[i]}`] = umgekehrt(t);
          }
        }
      if (!ok) continue;
      gestern = new Set(st);
      st.forEach((x) => einsatz[x]++);
      return { stationen: st, trassen };
    }
    throw new Error(`${S.id}: ne mogu naći trokut s trasama ${MIN_KM}–${MAX_KM} km (stanice ≥ ${MIN_LUFT} km zračno)`);
  }

  const proB = BEREICHE.map((b) => `${b} ${KATS.filter((k) => k.bereich === b && !k.opce).length}`).join(", ");
  console.log(`\n${S.id}: Regio pitanja spremnih ${info.regio} (od ${info.regioAlle}); po području: ${proB}` + (OPCE ? ` · posuđeno općih: ${info.opce} (--opce)` : ""));
  if (!TAGE) {
    console.log(`${S.id}: nema dovoljno pitanja ni za jedan dan (treba ${ANZ} iz različitih područja, težina ${MIX.leicht}/${MIX.mittel}/${MIX.schwer})` + (OPCE ? "" : " – za test igre: --opce"));
    return;
  }
  fs.mkdirSync(ziel, { recursive: true });
  const nachbarKante = new Set(kanten.flatMap(([a, b]) => [a + "|" + b, b + "|" + a]));
  let geschrieben = 0;
  const alleKm = [];
  for (let t = 0; t < TAGE; t++) {
    const { stationen, trassen } = waehleDreieck();
    const datei = path.join(ziel, `tag-${String(t + 1).padStart(2, "0")}.yaml`);
    const plan = {
      format: FORMAT,
      tag: t + 1,
      netz: S.id,
      ...(OPCE && TAGESPLAN[t].some((k) => k.opce) ? { test_opce: true } : {}),
      stationen,
      trassen: Object.fromEntries(Object.entries(trassen).map(([k, v]) => [k, { ueber: v.ueber, km: v.km, ids: v.ids }])),
      hinfahrt: mischen(TAGESPLAN[t]).map((k) => k.id),
    };
    const fehler = dreieckPruefen(plan, { nachbarKante, orte: new Set(Object.keys(orte)), minKm: MIN_KM, maxKm: MAX_KM });
    if (fehler.length) throw new Error(`${S.id} Tag ${t + 1}: trokut nije valjan – ${fehler.join("; ")}`);
    const paare = [];
    for (let i = 0; i < 3; i++)
      for (let j = i + 1; j < 3; j++) {
        const v = trassen[`${stationen[i]}>${stationen[j]}`];
        alleKm.push(v.km);
        paare.push(`${orte[stationen[i]].name} – ${orte[stationen[j]].name}: ${v.km} km` + (v.ueber.length ? ` über ${v.ueber.map((u) => orte[u].name).join(", ")}` : ""));
      }
    if (fs.existsSync(datei) && !UEBERSCHREIBEN) continue;
    const kopf =
      `# ${S.name} – Tag ${t + 1}, Tagesdreieck, generiert mit scripts/plan-regio.mjs (seed ${SEED}).\n` +
      `# Samo Hinfahrt (${ANZ} pitanja). Ručne izmjene su dopuštene (trasa = ids redom, susjedi u mreži regije).\n` +
      (plan.test_opce ? "# TEST: posuđena opća pitanja (--opce) – ne učitavati u Supabase.\n" : "") +
      `# Paare:\n#   ${paare.join("\n#   ")}\n`;
    fs.writeFileSync(datei, kopf + yaml.dump(plan, { lineWidth: 160, flowLevel: 3 }));
    geschrieben++;
  }
  alleKm.sort((a, b) => a - b);
  console.log(
    `${S.id}: ${TAGE} dana (${geschrieben} zapisano) u content/plan/${S.id}; trase min ${alleKm[0]} km, medijan ${alleKm[alleKm.length >> 1]} km, max ${alleKm[alleKm.length - 1]} km` +
      (TAGE < MAX_TAGE ? ` · pitanja dostaje za ${TAGE} dana (cilj ${MAX_TAGE})` : "")
  );
}

const i = process.argv.indexOf("--spiel");
const wunsch = i > 0 ? process.argv[i + 1] : null;
const regio = spieleLaden(CONTENT).spiele.filter((s) => s.art === "regio" && (!wunsch || s.id === wunsch || s.regio === wunsch));
if (!regio.length) throw new Error(`nepoznata Regio igra ${wunsch}`);
for (const sp of regio) planen(spielKonfig(CONTENT, sp.id));

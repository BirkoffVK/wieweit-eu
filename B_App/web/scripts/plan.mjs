// Raspored dana (Bahn-Netz, Tagesdreieck): content/plan/<igra>/tag-XX.yaml (format 2; glavna igra de: content/plan/de/)
// Svaki dan: 3 stanice (igrač bira polazište i jedno od preostala dva odredišta; sva tri para su krivudave
// trase 700–1000 km), 8 pitanja za Hinfahrt i 8 drugih za Rückfahrt.
// Pravila: po vožnji 4 leicht + 2 mittel + 1 schwer + 1 lokalno (polje `schwierigkeit` u kategoriji),
// po jedna kategorija iz svakog od 8 područja po vožnji, isti "basis" ne isti dan,
// svaki dan barem jedna `kurzliste`, ponavljanje kategorije tek nakon 30–60 dana (odluke 17. 11. 2026).
// Broj dana = koliko sadržaj dopušta (najviše 40) – to je rezerva.
// Lokalna pitanja (2 po igri): build-data.mjs svakom mjestu s pitanjima dnevno dodijeli dva; igra uzme
// prvo mjesto na trasi (Hin od Von, Rück od Endstation) – vidi rueck/je_ort u build-data.mjs.
// Pokretanje: npm run plan  (postojeće ne dira; -- --ueberschreiben za sve; 44-07: -- --spiel <glavna igra>, zadano de → content/plan/<igra>/)
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";
import { fileURLToPath } from "node:url";
import { FORMAT, dreieckPruefen } from "./dreieck.mjs";
import { katalogLaden } from "./katalog.mjs";
import { spielId, spielKonfig, spielPfade } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const CONTENT = path.resolve(HIER, "../../content");
const SEED = 20261116;
const UEBERSCHREIBEN = process.argv.includes("--ueberschreiben");
const BEREICHE = ["geografie", "natur", "essen", "sport", "kultur", "wissenschaft", "alltag", "offen"];
const lies = (p) => yaml.load(fs.readFileSync(path.join(CONTENT, p), "utf8"));
// 44-07: glavna igra iz --spiel (zadano de); Regio igre: npm run plan:regio
const SPIEL = spielId(CONTENT);
const S = spielKonfig(CONTENT, SPIEL);
if (S.art === "regio") throw new Error(`${SPIEL} je Regio igra – pokreni: npm run plan:regio -- --spiel ${SPIEL}`);
const P = spielPfade(CONTENT, SPIEL);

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
function yamlDateien(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...yamlDateien(p));
    else if (e.name.endsWith(".yaml") && !e.name.endsWith(".neu.yaml")) out.push(p);
  }
  return out;
}

// --- kategorije (odluke 17. 11. 2026) ---
// Svaka vožnja = po jedna kategorija iz svakog od 8 područja: 1 schwer + 2–3 mittel + ostalo leicht;
// jedna kategorija one težine koje ima više od minimuma je „dodatna" i zamjenjuje je lokalno pitanje
// (ona se ne troši). Dnevno: nijedna kategorija ni isti "basis" dvaput, barem jedna `kurzliste`
// (koja nije zamijenjena). Prikazana kategorija smije se ponovno pojaviti tek nakon 30–60 dana (nasumično).
// Dani se slažu redom dok ima sadržaja (najviše MAX_TAGE) – broj dana = rezerva.
const MAX_TAGE = 60; // 27. 11. 2026: zatvoreni test treba ≥ 45 dana rezerve (bilo 40)
const PAUSE_MIN = 30, PAUSE_MAX = 60;
const MIN = { leicht: 4, mittel: 2, schwer: 1 };
const KATS = [];
for (const f of yamlDateien(path.join(CONTENT, "kategorien"))) {
  const k = yaml.load(fs.readFileSync(f, "utf8"));
  if (!(k.routen || []).includes(SPIEL) || !BEREICHE.includes(k.bereich)) continue;
  const s = k.schwierigkeit || "leicht";
  if (!MIN[s]) throw new Error(`${k.id}: nepoznata schwierigkeit "${s}"`);
  KATS.push({ id: k.id, bereich: k.bereich, basis: k.basis || k.id, s, kurz: !!k.kurzliste, frei: 0, genutzt: 0 });
}
// Katalog (Sprint 09e, odluke Kresimira 19. 11. 2026): samo `status: bereit`; ima prednost pred starim kategorijama
// (miješa se dok Katalog ne preuzme sve); pitanje ide u igru samo jednom; basis = podgrupa (jedno dnevno).
const KATALOG = katalogLaden(CONTENT, null, SPIEL);
for (const { k } of KATALOG.bereit) {
  if (!BEREICHE.includes(k.bereich)) continue; // bez područja → ispis niže
  KATS.push({ id: k.id, bereich: k.bereich, basis: k.basis, s: k.schwierigkeit, kurz: !!k.kurzliste, frei: 0, genutzt: 0, katalog: true });
}
// bez --ueberschreiben postojeći dani ostaju: njihova pitanja iz Kataloga su potrošena
if (!UEBERSCHREIBEN) {
  const dir = path.join(CONTENT, P.plan);
  const vorhanden = new Set();
  if (fs.existsSync(dir))
    for (const f of fs.readdirSync(dir).filter((x) => /^tag-\d+\.yaml$/.test(x))) {
      const p = yaml.load(fs.readFileSync(path.join(dir, f), "utf8"));
      for (const id of [...(p?.hinfahrt ?? []), ...(p?.rueckfahrt ?? [])]) if (String(id).startsWith("kat_")) vorhanden.add(id);
    }
  for (const k of KATS) if (k.katalog && vorhanden.has(k.id)) k.frei = Infinity;
}
const waehle = (arr) => arr[Math.floor(rand() * arr.length)];
// najmanje korištene imaju prednost
const bester = (arr) => {
  const kat = arr.filter((k) => k.katalog);
  if (kat.length) arr = kat; // Katalog ima prednost
  const m = Math.min(...arr.map((k) => k.genutzt));
  return waehle(arr.filter((k) => k.genutzt === m));
};
function fahrtPlanen(t, heute, basisHeute) {
  const frei = (b, s) => KATS.filter((k) => k.bereich === b && k.s === s && k.frei <= t && !heute.has(k.id) && !basisHeute.has(k.basis));
  const zuweisung = {};
  const offen = new Set(BEREICHE);
  const mitS = BEREICHE.filter((b) => frei(b, "schwer").length);
  if (!mitS.length) return null;
  const sB = waehle(mitS);
  zuweisung[sB] = "schwer";
  offen.delete(sB);
  const anzM = rand() < 0.5 ? 2 : 3;
  const mitM = mischen([...offen].filter((b) => frei(b, "mittel").length));
  // područja bez lakih moraju dati srednju
  const ohneL = [...offen].filter((b) => !frei(b, "leicht").length);
  if (ohneL.some((b) => !frei(b, "mittel").length)) return null;
  const mB = [...ohneL, ...mitM.filter((b) => !ohneL.includes(b))].slice(0, Math.max(anzM, ohneL.length));
  if (mB.length < 2 || mB.length > 3) return null;
  for (const b of mB) { zuweisung[b] = "mittel"; offen.delete(b); }
  for (const b of offen) zuweisung[b] = "leicht";
  const plan = {};
  const lokalH = new Set(heute), lokalB = new Set(basisHeute);
  // kratka lista: točno jedna dnevno, ciljano (27. 11.: nasumičan izbor ju je uz ~50 preostalih gotovo nikad pogodio → plan stao
  // na danu 55 iako je pitanja bilo za 180). Bira se područje u kojem slobodna kratka lista ima traženu težinu; ako nema, dan ide bez nje.
  const reihe = mischen(BEREICHE);
  const kurzFrei = (b) => KATS.filter((k) => k.kurz && k.bereich === b && k.s === zuweisung[b] && k.frei <= t && !lokalH.has(k.id) && !lokalB.has(k.basis));
  const kurzB = heute.size ? null : waehle(reihe.filter((b) => kurzFrei(b).length)) ?? null;
  for (const b of reihe) {
    let pool = KATS.filter((k) => k.bereich === b && k.s === zuweisung[b] && k.frei <= t && !lokalH.has(k.id) && !lokalB.has(k.basis));
    if (!pool.length) return null;
    if (b === kurzB) pool = pool.filter((k) => k.kurz);
    else if (pool.some((k) => !k.kurz)) pool = pool.filter((k) => !k.kurz); // kratke liste štedimo: najviše jedna dnevno
    const k = bester(pool);
    plan[b] = k;
    lokalH.add(k.id);
    lokalB.add(k.basis);
  }
  const ueber = mB.length === 3 ? "mittel" : "leicht";
  const extra = waehle(BEREICHE.filter((b) => zuweisung[b] === ueber && !plan[b].kurz)) || waehle(BEREICHE.filter((b) => zuweisung[b] === ueber));
  return { plan, extra, lokalH, lokalB };
}
// odluka Kresimira 20. 11. 2026: glavna igra samo Hinfahrt (regeln.yaml rueckfahrt: false) – Rückfahrt se ne planira
const MIT_RUECK = lies(P.regeln).rueckfahrt !== false;
const TAGESPLAN = []; // [{hin:{plan,extra}, rueck:{plan,extra} | null}]
for (let t = 0; t < MAX_TAGE; t++) {
  let tag = null;
  for (let p = 0; p < 400 && !tag; p++) {
    const hin = fahrtPlanen(t, new Set(), new Set());
    if (!hin) continue;
    const rueck = MIT_RUECK ? fahrtPlanen(t, hin.lokalH, hin.lokalB) : null;
    if (MIT_RUECK && !rueck) continue;
    const gezeigt = [hin, rueck].filter(Boolean).flatMap((f) => BEREICHE.filter((b) => b !== f.extra).map((b) => f.plan[b]));
    if (!gezeigt.some((k) => k.kurz) && KATS.some((k) => k.kurz && k.frei <= t)) continue; // bez kratke liste samo kad ih više nema
    tag = { hin, rueck, gezeigt };
  }
  if (!tag) break;
  for (const k of tag.gezeigt) {
    k.frei = k.katalog ? Infinity : t + PAUSE_MIN + Math.floor(rand() * (PAUSE_MAX - PAUSE_MIN + 1));
    k.genutzt++;
  }
  TAGESPLAN.push(tag);
}
const TAGE = TAGESPLAN.length;
{
  const kb = KATS.filter((k) => k.katalog);
  const genutzt = kb.filter((k) => k.genutzt > 0).length;
  const proB = BEREICHE.map((b) => `${b} ${kb.filter((k) => k.bereich === b && !k.genutzt && k.frei !== Infinity).length}`).join(", ");
  console.log(
    `plan: Katalog – spremnih ${KATALOG.bereit.length} (od ${KATALOG.alle.length}), u planu ${genutzt}, preostalo po području: ${proB}` +
      (KATALOG.ohneBereich.length ? ` · bez područja (ne ulaze): ${KATALOG.ohneBereich.length}` : "")
  );
}
if (TAGE < MAX_TAGE) {
  // što nedostaje: slobodne kategorije na danu na kojem je stalo (područje: leicht/mittel/schwer, kurz)
  const t = TAGE;
  const zeile = BEREICHE.map((b) => `${b} ${["leicht", "mittel", "schwer"].map((s) => KATS.filter((k) => k.bereich === b && k.s === s && k.frei <= t).length).join("/")}`).join(", ");
  console.log(`plan: sadržaj dostaje za ${TAGE} dana (cilj ${MAX_TAGE}). Slobodno na danu ${t + 1} (L/M/S): ${zeile}; kurzliste ${KATS.filter((k) => k.kurz && k.frei <= t).length}`);
}
if (TAGE < 1) throw new Error("ne mogu složiti ni jedan dan (težina / područja / basis / kurzliste)");
// fahrt(v) → { ids: [8 kategorija u nasumičnom redu], platz: mjesto (1–8) dodatne kategorije za lokalno pitanje }
function fahrt(v) {
  const f = v % 2 ? TAGESPLAN[v >> 1].rueck : TAGESPLAN[v >> 1].hin;
  const reihenfolge = mischen(BEREICHE);
  return { ids: reihenfolge.map((b) => f.plan[b].id), platz: reihenfolge.indexOf(f.extra) + 1 };
}

// --- mreža i najkraći putovi ---
const orte = Object.fromEntries(S.orte.map((o) => [o.id, o])); // 44-07: točke i mreža igre (spielKonfig)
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

// --- Tagesdreieck: 3 stanice i 3 para (Sprint 01, 17. 11. 2026) ---
// 3 stanice A, B, C; igrač bira polazište i jedno od preostala dva odredišta (6 smjerova, 3 para).
// Sve tri stanice međusobno barem MIN_LUFT km zračno; za svaki par jedna krivudava trasa, obrnuti smjer = ista trasa unatrag.
// Trasa nije najkraći put nego "krivudava": 1–2 usputna grada (über), ukupno MIN_KM–MAX_KM kroz mrežu,
// nijedna stanica (pa ni pruga) dvaput, nigdje okret veći od MAX_KNICK stupnjeva.
// Lokalno pitanje: bilo koje mjesto na trasi s pitanjima (bira igra), pa svaka trasa mora proći kroz barem jedno.
const MIN_KM = S.dreieck.minKm; // 44-07: iz spiele.yaml (dreieck), zadano 700 / 1000 / 450
const MAX_KM = S.dreieck.maxKm;
const MIN_LUFT = S.dreieck.minLuft;
const MAX_KNICK = 120;
const codes = lies("routenfragen/codes.yaml").orte;
const mitFragen = new Set(codes.filter((c) => orte[c.ort] && c.fragen > 0).map((c) => c.ort));
const kandidaten = Object.keys(orte).filter((id) => orte[id].typ !== "natur" || ["sylt", "ruegen", "zugspitze", "lindau", "berchtesgaden"].includes(id));
const ueberKandidaten = Object.keys(orte).filter((id) => orte[id].typ !== "natur");
const kmKante = {};
for (const [a, b, km] of kanten) kmKante[a + "|" + b] = kmKante[b + "|" + a] = km;
const laenge = (ids) => ids.slice(1).reduce((s, id, i) => s + kmKante[ids[i] + "|" + id], 0);
const xy = (id) => [orte[id].lon * Math.cos((51 * Math.PI) / 180), orte[id].lat];
function knick(a, b, c) {
  // skretanje na b (0° = ravno, 180° = natrag)
  const [ax, ay] = xy(a), [bx, by] = xy(b), [cx, cy] = xy(c);
  const ux = bx - ax, uy = by - ay, vx = cx - bx, vy = cy - by;
  const cos = (ux * vx + uy * vy) / (Math.hypot(ux, uy) * Math.hypot(vx, vy) || 1);
  return (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
}
function trasseOk(ids) {
  if (new Set(ids).size !== ids.length) return false; // nijedna stanica dvaput
  const km = laenge(ids);
  if (km < MIN_KM || km > MAX_KM) return false;
  for (let i = 1; i < ids.length - 1; i++) if (knick(ids[i - 1], ids[i], ids[i + 1]) > MAX_KNICK) return false;
  return ids.some((id) => mitFragen.has(id));
}
// krivudava trasa preko 1–2 usputna grada; vraća { ids, ueber, km } ili null.
// Od svih ispravnih trasa bira se jedna od manje zaobilaznih (km / najkraći put ≤ MAX_UMWEG), a ako takve nema,
// najmanje zaobilazna – da trasa izgleda kao putovanje, a ne kao luk unatrag.
const MAX_UMWEG = 1.45;
function trasse(von, nach) {
  const direkt = alleDist[von][nach];
  const gefunden = new Map();
  for (let p = 0; p < 500; p++) {
    const n = p < 250 ? 1 : 2;
    const ueber = mischen(ueberKandidaten.filter((x) => x !== von && x !== nach)).slice(0, n);
    ueber.sort((x, y) => alleDist[von][x] - alleDist[von][y]); // bliži polaznoj prvi
    const punkte = [von, ...ueber, nach];
    let ids = [von];
    for (let i = 1; i < punkte.length; i++) ids = ids.concat(pfad(punkte[i - 1], punkte[i]).slice(1));
    const key = ids.join(">");
    if (!gefunden.has(key) && trasseOk(ids)) gefunden.set(key, { ids, ueber, km: Math.round(laenge(ids)), umweg: laenge(ids) / direkt });
  }
  const alle = [...gefunden.values()];
  if (!alle.length) return null;
  const gut = alle.filter((t) => t.umweg <= MAX_UMWEG);
  const t = gut.length ? mischen(gut)[0] : alle.sort((x, y) => x.umweg - y.umweg)[0];
  return { ids: t.ids, ueber: t.ueber, km: t.km, umweg: t.umweg };
}

// stanice koje se rjeđe pojavljuju imaju prednost (raznolikost), jučerašnje se po mogućnosti izbjegavaju
const einsatz = Object.fromEntries(kandidaten.map((k) => [k, 0]));
let gestern = new Set();
const umgekehrt = (t) => ({ ids: [...t.ids].reverse(), ueber: [...t.ueber].reverse(), km: t.km, umweg: t.umweg });
function waehleDreieck() {
  for (let p = 0; p < 6000; p++) {
    const pool = p < 3000 ? kandidaten.filter((k) => !gestern.has(k)) : kandidaten;
    // izbor iz manje korištenih: od nasumičnog uzorka uzmi najmanje korištene
    const uzorak = mischen(pool).slice(0, 24).sort((x, y) => einsatz[x] - einsatz[y]);
    // najmanje korištena stanica koja u uzorku ima dva partnera na ≥ MIN_LUFT; stanice u sredini Njemačke (Kassel,
    // Göttingen, Erfurt …) ih imaju malo i prije su blokirale izbor (27. 11.: plan stao na danu 45 od 60)
    let a = null, b = null, c = null;
    for (const x of uzorak) {
      const bb = uzorak.find((y) => y !== x && luft(x, y) >= MIN_LUFT);
      const cc = bb && uzorak.find((y) => y !== x && y !== bb && luft(x, y) >= MIN_LUFT && luft(bb, y) >= MIN_LUFT);
      if (cc) { a = x; b = bb; c = cc; break; }
    }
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
  throw new Error("ne mogu naći trokut od 3 stanice s trasama " + MIN_KM + "–" + MAX_KM + " km za sva tri para");
}

const ziel = path.join(CONTENT, P.plan);
fs.mkdirSync(ziel, { recursive: true });
let geschrieben = 0;
const alleKm = [];
const alleUmweg = [];
const nachbarKante = new Set(kanten.flatMap(([a, b]) => [a + "|" + b, b + "|" + a]));
const zusammenfassung = [];
for (let t = 0; t < TAGE; t++) {
  const { stationen, trassen } = waehleDreieck();
  const datei = path.join(ziel, `tag-${String(t + 1).padStart(2, "0")}.yaml`);
  const hinF = fahrt(2 * t);
  const rueckF = MIT_RUECK ? fahrt(2 * t + 1) : null;
  const plan = {
    format: FORMAT,
    tag: t + 1,
    netz: SPIEL,
    stationen, // Tagesdreieck: 3 stanice; svaka je polazište s 2 cilja (preostale dvije)
    // trasa po smjeru "von>nach" (6 smjerova; obrnuti smjer para = ista trasa unatrag): usputni gradovi (über), km, sve stanice redom
    trassen: Object.fromEntries(Object.entries(trassen).map(([k, v]) => [k, { ueber: v.ueber, km: v.km, ids: v.ids }])),
    hinfahrt: hinF.ids,
    ...(rueckF ? { rueckfahrt: rueckF.ids } : {}),
    // mjesto dodatne kategorije koju zamjenjuje lokalno pitanje (Hin / Rück); samo pitanje bira igra po trasi
    routenfrage: { ersetzt_platz: hinF.platz, ...(rueckF ? { rueck_ersetzt_platz: rueckF.platz } : {}) },
  };
  const fehler = dreieckPruefen(plan, { nachbarKante, orte: new Set(Object.keys(orte)), minKm: MIN_KM, maxKm: MAX_KM });
  if (fehler.length) throw new Error(`Tag ${t + 1}: trokut nije valjan – ${fehler.join("; ")}`);
  const paare = [];
  for (let i = 0; i < 3; i++)
    for (let j = i + 1; j < 3; j++) {
      const v = trassen[`${stationen[i]}>${stationen[j]}`];
      alleKm.push(v.km);
      alleUmweg.push(v.umweg);
      paare.push({ v: stationen[i], n: stationen[j], t: v });
    }
  const warn = paare.filter((p) => p.t.umweg > MAX_UMWEG).map((p) => `${orte[p.v].name}–${orte[p.n].name} zaobilazak ${p.t.umweg.toFixed(2)}`);
  zusammenfassung.push(
    `Tag ${String(t + 1).padStart(2)}: ${stationen.map((x) => orte[x].name).join(" · ")} | ` +
      paare.map((p) => `${orte[p.v].name}–${orte[p.n].name} ${p.t.km} km`).join(", ") +
      (warn.length ? `  ⚠ ${warn.join(", ")}` : "")
  );
  if (fs.existsSync(datei) && !UEBERSCHREIBEN) continue;
  const info = paare
    .map((p) => `${orte[p.v].name} – ${orte[p.n].name}: ${p.t.km} km über ${p.t.ueber.map((u) => orte[u].name).join(", ")}`)
    .join("\n#   ");
  const kopf = `# Tag ${t + 1} – Tagesdreieck, generiert mit scripts/plan.mjs (seed ${SEED}). Ručne izmjene su dopuštene\n# (trasa = ids redom, susjedi u mreži; oba smjera para moraju ostati ista trasa).\n# Paare:\n#   ${info}\n`;
  fs.writeFileSync(datei, kopf + yaml.dump(plan, { lineWidth: 160, flowLevel: 3 }));
  geschrieben++;
}
// stari dani iznad TAGE (iz Koncepta 1) se brišu
for (const f of fs.readdirSync(ziel)) {
  const m = f.match(/^tag-(\d+)\.yaml$/);
  if (m && parseInt(m[1], 10) > TAGE && UEBERSCHREIBEN) fs.unlinkSync(path.join(ziel, f));
}
alleKm.sort((a, b) => a - b);
console.log(zusammenfassung.join("\n"));
console.log(
  `plan: ${geschrieben} dana u content/${P.plan}; ${alleKm.length} trasa: min ${alleKm[0]} km, medijan ${alleKm[alleKm.length >> 1]} km, max ${alleKm[alleKm.length - 1]} km; zaobilazak (km / najkraći put) medijan ${alleUmweg.sort((a, b) => a - b)[alleUmweg.length >> 1].toFixed(2)}, max ${alleUmweg[alleUmweg.length - 1].toFixed(2)}`
);

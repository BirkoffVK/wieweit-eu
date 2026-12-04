// Pretvara YAML iz ../content u podatke igre (Koncept 2: Bahn-Netz). Pokreće se automatski prije dev/build.
// 63-08: izvor istine je Supabase; ovdje ostaju samo mreža, karta, polja i pravila (prijelaz – vidi Sprint 64); data/*.json se ne uređuje ručno.
// Sprint 10b – izdanja igre (content/spiele.yaml): gradi se igra iz NEXT_PUBLIC_WIEWEIT_SPIEL (zadano "de"):
//   data/spiel-voll.json                                    ← odabrana igra (testdaten); Sprint 12: data/spiel.json i
//   data/karte.json su uvijek GLAVNA igra (ugrađena u preglednik)
//   data/spiele/<id>.json                                   ← puni podaci SVAKE igre (supabase:sync, supabase:tage --spiel,
//                                                              Worker); igra bez plana dobiva samo mrežu, polja i pravila
// Sprint 12 (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige):
//   public/daten/<id>.json, public/daten/karte_<id>.json    ← podaci SVAKE lige za preglednik (u Supabase načinu bez
//                                                              popisa odgovora); igra ih učitava kad igrač odabere ligu.
//                                                              Glavna igra je i dalje ugrađena (data/spiel.json, data/karte.json).
import fs from "node:fs";
import path from "node:path";
import * as yaml from "js-yaml";
import { fileURLToPath } from "node:url";
import { felderBerechnen } from "./felder.mjs";
import { envLokal, hauptSpiele, hauptVon, spielId, spielKonfig, spielPfade, spieleLaden, spieleListe } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const CONTENT = path.resolve(WEB, "../content");
const lies = (p) => yaml.load(fs.readFileSync(path.join(CONTENT, p), "utf8"));
const ENV = envLokal(WEB);
const SPIEL = spielId(CONTENT, ENV);
// 44-07: ugrađena glavna igra = prva glavna igra u spiele.yaml (danas de); ostale igre preglednik učitava iz public/daten/
const STANDARD = hauptSpiele(CONTENT)[0]?.id ?? "de";

// Sprint 37-10: { "01": "geografie", … } iz najnovijeg izdanja Kataloga (bereich null = još nije raspoređeno)
function katalogGruppen(spielId) {
  const dir = path.join(CONTENT, spielPfade(CONTENT, spielPfade(CONTENT, spielId).haupt).katalog); // 44-07: Katalog glavne igre
  if (!fs.existsSync(dir)) return {};
  const ed = fs.readdirSync(dir).filter((x) => /^e\d{2}$/.test(x)).sort().pop();
  const p = ed ? path.join(dir, ed, "gruppen.yaml") : null;
  if (!p || !fs.existsSync(p)) return {};
  const g = yaml.load(fs.readFileSync(p, "utf8")) ?? {};
  return Object.fromEntries(Object.entries(g).map(([k, x]) => [k, x?.bereich ?? null]));
}

// Sve točke (imena za lokalna pitanja), uključujući AT/CH; 44-07: točke svih glavnih igara
const orte = Object.fromEntries(
  [...new Set([...hauptSpiele(CONTENT).flatMap((h) => spielPfade(CONTENT, h.id).orte)])]
    .filter((f) => fs.existsSync(path.join(CONTENT, f)))
    .flatMap((f) => lies(f).orte ?? [])
    .map((o) => [o.id, o])
);
// 63-08 (Supabase = jedini izvor istine): Katalog, content/kategorien i plan dana se više ne čitaju – dani i pitanja su u bazi
// (tag_erstellen → daily_offers; igra ih učitava – lib/server.ts tageLaden). Stara verzija: _arhiva/kod_2026-12-05/build-data.mjs.
const kleinAlle = JSON.parse(fs.readFileSync(path.join(WEB, "data", "orte_klein.json"), "utf8")).orte;
// 44-07: tekstovi kolodvora svih glavnih igara (routen/texte_<igra>.yaml)
const alleTexte = Object.assign({}, ...hauptSpiele(CONTENT).map((h) => spielPfade(CONTENT, h.id).texte).filter((f) => fs.existsSync(path.join(CONTENT, f))).map((f) => lies(f)));

function bauen(S) {
  const karte = JSON.parse(fs.readFileSync(path.join(WEB, "data", S.karte), "utf8"));
  const { lon0, lat0, top, k } = karte.proj;
  const C = Math.cos((lat0 * Math.PI) / 180);
  const projiziere = (lon, lat) => [+((lon - lon0) * C * k).toFixed(1), +((top - lat) * k).toFixed(1)];
  const kanten = S.kanten;
  const netzIds = new Set(S.orte.map((o) => o.id));

  // Mreža (Netzplan)
  const netzOrte = S.orte.map((o) => {
    const [x, y] = projiziere(o.lon, o.lat);
    return { id: o.id, name: o.name, x, y, typ: o.typ };
  });
  // manja mjesta (putokaz): od S.kleinMin stanovnika (glavna igra 15 000)
  const klein = kleinAlle
    .filter((o) => o.c === "DE" && o.p >= S.kleinMin && !/Bauerschaft|Siedlung/.test(o.n))
    .map((o) => {
      const [x, y] = projiziere(o.lon, o.lat);
      return { n: o.n, x, y };
    });

  // Polja (Voronoi oko svih točaka mreže, odrezano granicom zemlje) – bodovanje površinom
  const F = felderBerechnen({ orte: netzOrte, laender: karte.laender, w: karte.w, h: karte.h, proj: karte.proj });
  const texte = Object.fromEntries(Object.entries(alleTexte).filter(([id]) => netzIds.has(id)));
  const regeln = S.regeln;

  const spiel = {
    generiert: new Date().toISOString(),
    spiel: { id: S.id, name: S.name, kurz: S.kurz, art: S.art, pfad: S.pfad, start: S.start, sprache: S.sprache, zeitzone: S.zeitzone }, // Sprint 37: jezik i zona
    spiele: spieleListe(CONTENT),
    domain: spieleLaden(CONTENT).domain, // 44-04: poddomene-ulazi (Worker)
    // Sprint 37-10 (odluka Kresimira 27. 11. 2026): grupa Kataloga → područje (content/katalog/e01/gruppen.yaml) –
    // statistika u dva stupnja (područje → grupe / teme duela)
    katalog_gruppen: katalogGruppen(S.id),
    regeln: {
      zeit_pro_frage_s: regeln.zeit_pro_frage_s,
      lesezeit_s: regeln.lesezeit_s,
      fehlversuch_km: regeln.fehlversuch_km,
      ziel_km: regeln.ziel_km,
      fahrzeuge: regeln.fahrzeuge,
      jackpot: regeln.jackpot,
      radar_ab_km: regeln.radar_ab_km,
      radar_km: regeln.radar_km,
      km_anteil_min: regeln.km_anteil_min, // Sprint 09e: kontinuirano bodovanje
      km_anteil_max: regeln.km_anteil_max,
      seltenheit_min_fahrten: regeln.seltenheit_min_fahrten ?? 50,
      seltenheit_k: regeln.seltenheit_k ?? 100,
      fragen_pro_tag: regeln.fragen_pro_tag ?? 8, // Sprint 60: 8 pitanja dnevno
    },
    netz: { orte: netzOrte, kanten },
    felder: F.felder,
    deutschland_km2: F.deutschland_km2,
    klein,
    texte,
    tage: [], // 63-08: dani su u bazi
  };
  return { spiel, karte, F };
}

// Puni podaci svih igara (mreža, polja i pravila trebaju serveru i kad igra još nema plana)
fs.mkdirSync(path.join(WEB, "data", "spiele"), { recursive: true });
fs.mkdirSync(path.join(WEB, "public", "daten"), { recursive: true });
let gewaehlt = null;
const alleGebaut = [];
for (const { id } of spieleLaden(CONTENT).spiele) {
  const S = spielKonfig(CONTENT, id);
  const b = bauen(S);
  fs.writeFileSync(path.join(WEB, "data", "spiele", `${id}.json`), JSON.stringify(b.spiel));
  alleGebaut.push({ id, b });
  if (id === SPIEL) gewaehlt = b;
  else console.log(`data: ${id}: ${b.spiel.tage.length} dana, ${b.spiel.netz.orte.length} stanica / ${b.spiel.netz.kanten.length} veza, ${b.spiel.felder.length} polja`);
}
// Sprint 60: stare datoteke bivših Regio liga (de-regio-*) – brišu se, da ih supabase:sync ne kopira na server
for (const dir of ["data/spiele", "public/daten"])
  for (const f of fs.readdirSync(path.join(WEB, dir))) if (f.includes("-regio-")) fs.rmSync(path.join(WEB, dir, f));
const { spiel, F } = gewaehlt;
// Sprint 12: u preglednik je uvijek ugrađena GLAVNA igra (ostale glavne igre učitava iz public/daten/)
const haupt = alleGebaut.find((x) => x.id === STANDARD)?.b ?? gewaehlt;
// Puni podaci (s odgovorima) uvijek u data/spiel-voll.json – za supabase:tage i testdaten (ne ide u preglednik).
fs.writeFileSync(path.join(WEB, "data", "spiel-voll.json"), JSON.stringify(spiel));
// karta glavne igre (lib/liga.ts – ugrađena; karte ostalih igara u public/daten/)
fs.writeFileSync(path.join(WEB, "data", "karte.json"), JSON.stringify(haupt.karte));
// Supabase način (Sprint 02c): odgovori se provjeravaju na serveru, pa igra dobiva pitanja BEZ popisa odgovora.
// Način = u .env.local postoje NEXT_PUBLIC_SUPABASE_URL i ..._PUBLISHABLE_KEY, a NEXT_PUBLIC_WIEWEIT_LOKAL nije 1 (isto kao lib/server.ts).
const SERVER = !!ENV.NEXT_PUBLIC_SUPABASE_URL && !!ENV.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY && ENV.NEXT_PUBLIC_WIEWEIT_LOKAL !== "1";
const ohne = (f) => ({ ...f, antworten: [], anzahl_antworten: f.antworten.length });
// Sprint 12: klijentske datoteke svih liga (isti oblik kao data/spiel.json) + karta lige
const fuerKlijent = (sp) =>
  SERVER
    ? {
        ...sp,
        tage: sp.tage.map((t) => ({ ...t, fragen: t.fragen.map(ohne) })),
      }
    : sp;
fs.writeFileSync(path.join(WEB, "data", "spiel.json"), JSON.stringify(fuerKlijent(haupt.spiel)));
for (const { id, b } of alleGebaut) {
  fs.writeFileSync(path.join(WEB, "public", "daten", `${id}.json`), JSON.stringify(fuerKlijent(b.spiel)));
  fs.writeFileSync(path.join(WEB, "public", "daten", `karte_${id}.json`), JSON.stringify(b.karte));
}
// 44-01: jezici sučelja za preglednik (lib/texte.ts učitava po odabiru); de-DE je ugrađen u igru
const TEXTE_ZIEL = path.join(WEB, "public", "daten", "texte");
fs.mkdirSync(TEXTE_ZIEL, { recursive: true });
for (const f of fs.readdirSync(TEXTE_ZIEL)) if (f.endsWith(".json")) fs.rmSync(path.join(TEXTE_ZIEL, f)); // generirano – samo kopije iz texte/
const sprachen = fs.readdirSync(path.join(WEB, "texte")).filter((f) => f.endsWith(".json") && f !== "de-DE.json");
for (const f of sprachen) fs.copyFileSync(path.join(WEB, "texte", f), path.join(TEXTE_ZIEL, f));
// 44-05: popis jezika sučelja za izbor u Fahrgastu (de-DE + datoteke iz texte/)
fs.writeFileSync(path.join(TEXTE_ZIEL, "index.json"), JSON.stringify(["de-DE", ...sprachen.map((f) => f.slice(0, -5))]));
if (sprachen.length) console.log(`data: public/daten/texte – ${sprachen.join(", ")}`);
console.log(`data: public/daten – ${alleGebaut.length} liga za preglednik (${alleGebaut.map((x) => `${x.id}: ${x.b.spiel.tage.length} dana`).join(", ")})`);
console.log(`data: ugrađena glavna igra (data/spiel.json); spiel-voll.json = ${SPIEL} (${spiel.spiel.name})`);
console.log(SERVER ? "data: Supabase način – spiel.json BEZ popisa odgovora (provjera na serveru)" : "data: lokalni način – spiel.json s odgovorima");
const n = spiel.tage.reduce((s, t) => s + t.fragen.length, 0);
console.log(`data: ${spiel.tage.length} dana, ${n} pitanja, mreža ${spiel.netz.orte.length} stanica / ${spiel.netz.kanten.length} veza, ${F.felder.length} polja (${F.summe_km2.toLocaleString("de-DE")} km²), ${spiel.klein.length} manjih mjesta, ${Object.keys(spiel.texte).length} tekstova`);

// 63-08: lernen.json se više ne slaže pri buildu – Lernen čita bazu; za lokalni razvoj bez baze ručno `npm run lernen`.

// Pretvara YAML iz ../content u podatke igre (Koncept 2: Bahn-Netz). Pokreće se automatski prije dev/build.
// 63-08: izvor istine je Supabase; ovdje ostaju samo mreža, karta, polja i pravila (prijelaz – vidi Sprint 64); data/*.json se ne uređuje ručno.
// 64-02a/b: igre, mreža, grupe Kataloga i pravila čitaju se iz baze (spiel_daten_lesen – jedan poziv). Odgovor baze sprema se u
// data/baza-stand.json; bez veze s bazom build radi s tom kopijom uz upozorenje. Iz datoteka ostaju samo obrisi karte (data/karte_<igra>.json),
// manja mjesta (data/orte_klein.json). 64-03a: i tekstovi gradova su u bazi (netz_texte).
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
import { fileURLToPath } from "node:url";
import { felderBerechnen } from "./felder.mjs";
import { envLokal } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const ENV = envLokal(WEB);

// 64-02b: jedan poziv baze za sve (igre, mreža, grupe, pravila); kopija u data/baza-stand.json za build bez veze
const STAND = path.join(WEB, "data", "baza-stand.json");
const DB = await datenAusBaze();
async function datenAusBaze() {
  const url = ENV.NEXT_PUBLIC_SUPABASE_URL;
  const key = ENV.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY;
  if (url && key) {
    try {
      const r = await fetch(`${url}/rest/v1/rpc/spiel_daten_lesen`, { method: "POST", headers: { apikey: key, "Content-Type": "application/json" }, body: "{}" });
      if (r.ok) {
        const d = await r.json();
        if (d?.igre?.length) {
          fs.writeFileSync(STAND, JSON.stringify(d));
          return d;
        }
      }
      console.warn(`data: baza nije vratila podatke igre (HTTP ${r.status}) – je li izveden SQL 64-02a?`);
    } catch (e) {
      console.warn(`data: baza ne odgovara (${e.message})`);
    }
  }
  if (!fs.existsSync(STAND)) throw new Error("data: nema podataka igre – izvedi SQL 64-02a i provjeri NEXT_PUBLIC_SUPABASE_URL / _PUBLISHABLE_KEY u .env.local");
  console.warn("data: radim s kopijom zadnjeg odgovora baze (data/baza-stand.json)");
  return JSON.parse(fs.readFileSync(STAND, "utf8"));
}
// 77-07 (Kresimir 10. 12. 2026): igra = karta + jezik pitanja (šifra IG001-K-DE-L-de); mreža, polja, obris i tekstovi kolodvora po KARTI igre.
// Datoteke ostaju po igri (data/spiele/<šifra igre>.json, public/daten/<šifra igre>.json) – dvije igre iste karte dijele mrežu.
DB.spiele = DB.igre.map((i) => ({
  id: i.kod, name: i.naziv, kurz: i.kurz ?? i.naziv, art: "haupt", pfad: i.karta.pfad, einstieg: i.einstieg ?? null,
  start: "", sprache: i.jezik.ui_sprache ?? i.jezik.kod, zeitzone: i.karta.zeitzone, land: i.karta.kod,
  karta: i.karta.kod, jezik: i.jezik.kod, prvi_dan_nr: i.prvi_dan_nr, quelle: i.quellen?.[0]?.quelle ?? null,
}));
// --spiel <šifra igre> > NEXT_PUBLIC_WIEWEIT_SPIEL > prva aktivna igra
const SPIEL = (() => {
  const i = process.argv.indexOf("--spiel");
  const id = (i > 0 ? process.argv[i + 1] : null) || ENV.NEXT_PUBLIC_WIEWEIT_SPIEL || DB.spiele[0].id;
  if (!DB.spiele.some((x) => x.id === id)) throw new Error(`nepoznata igra ${id} (baza: ${DB.spiele.map((x) => x.id).join(", ")})`);
  return id;
})();
// 44-07: ugrađena glavna igra = prva glavna igra (danas de); ostale igre preglednik učitava iz public/daten/
const STANDARD = DB.spiele[0].id;
const regelnFuer = (id) => DB.regeln?.[id] ?? DB.regeln?.[STANDARD] ?? (() => { throw new Error(`data: ${id}: nema pravila u bazi (SQL 64-01a)`); })();
// za izbor igre u aplikaciji (isti oblik kao dosad iz spiele.yaml)
const SPIELE_LISTE = DB.spiele.map((x) => ({
  id: x.id, name: x.name, kurz: x.kurz ?? x.name, art: x.art, pfad: x.pfad,
  ...(x.einstieg ? { einstieg: x.einstieg } : {}),
  start: String(x.start), sprache: x.sprache, zeitzone: x.zeitzone,
  land: x.land, // 57-08: zemlja karte (Worker: schema.org kolodvora)
  karta: x.karta, jezik: x.jezik, prvi_dan_nr: x.prvi_dan_nr, quelle: x.quelle, // 77-07; quelle = izvor pitanja (nazivi tema duela)
}));
function spielKonfig(x) {
  const netz = DB.netz?.[x.karta]; // 77-07: mreža po karti igre
  if (!netz?.orte?.length) throw new Error(`data: ${x.id}: nema mreže karte ${x.karta} u bazi (netz_orte)`);
  return { ...SPIELE_LISTE.find((y) => y.id === x.id), orte: netz.orte, kanten: netz.kanten.map(([a, b, km]) => [a, b, Number(km)]), karte: `karte_${x.karta.toLowerCase()}.json`, kleinMin: 15000, land: x.land }; // 57-05: zemlja karte (putokaz)
}

// 63-08 (Supabase = jedini izvor istine): Katalog, content/kategorien i plan dana se više ne čitaju – dani i pitanja su u bazi
// (tag_erstellen → daily_offers; igra ih učitava – lib/server.ts tageLaden). Stara verzija: _arhiva/kod_2026-12-05/build-data.mjs.
const kleinAlle = JSON.parse(fs.readFileSync(path.join(WEB, "data", "orte_klein.json"), "utf8")).orte;
// 64-03a: tekstovi kolodvora (pozdrav + rečenica) iz baze, na jeziku igre (netz_texte; uređuje admin Inhalte › Netz)
if (!DB.texte) throw new Error("data: baza ne vraća tekstove kolodvora – izvedi SQL 64-03a");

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
    .filter((o) => o.c === S.land && o.p >= S.kleinMin && !/Bauerschaft|Siedlung/.test(o.n))
    .map((o) => {
      const [x, y] = projiziere(o.lon, o.lat);
      return { n: o.n, x, y };
    });

  // Polja (Voronoi oko svih točaka mreže, odrezano granicom zemlje) – bodovanje površinom
  const F = felderBerechnen({ orte: netzOrte, laender: karte.laender, w: karte.w, h: karte.h, proj: karte.proj });
  const texte = Object.fromEntries(Object.entries(DB.texte[S.karta] ?? {}).filter(([id]) => netzIds.has(id)));
  const regeln = regelnFuer(S.id); // 64-01a: iz baze

  const spiel = {
    generiert: new Date().toISOString(),
    spiel: { id: S.id, name: S.name, kurz: S.kurz, art: S.art, pfad: S.pfad, start: S.start, sprache: S.sprache, zeitzone: S.zeitzone, karta: S.karta, jezik: S.jezik, prvi_dan_nr: S.prvi_dan_nr, quelle: S.quelle }, // Sprint 37: jezik i zona; 77-07: karta, jezik pitanja, izvor
    spiele: SPIELE_LISTE,
    domain: DB.domain, // 44-04: poddomene-ulazi (Worker)
    // Sprint 37-10 (odluka Kresimira 27. 11. 2026): grupa Kataloga → područje – statistika u dva stupnja (područje → grupe / teme duela).
    // 64-02b: iz baze (katalog_gruppen, najnovije aktivno izdanje)
    katalog_gruppen: DB.gruppen ?? {},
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
  // 64-02b: podaci kolodvora za Worker (dosad iz orte.yaml) – samo u data/spiele/<id>.json, ne u preglednik
  // 64-04a: i činjenice (brojevi) i odobrena slika (Storage, bucket 'bahnhof')
  const orteInfo = Object.fromEntries(
    S.orte.map((o) => [
      o.id,
      {
        land: o.land ?? null,
        lat: o.lat,
        lon: o.lon,
        ...(o.wikipedia ? { wiki: o.wikipedia } : {}),
        ...(o.wikidata ? { wd: o.wikidata } : {}), // 57-08: Wikipedia na jeziku stranice kolodvora (Worker)
        ...(o.einwohner != null ? { ew: o.einwohner, ew_stand: o.einwohner_stand ?? null } : {}),
        ...(o.hoehe_m != null ? { hoehe: o.hoehe_m } : {}),
        ...(o.bild_datei ? { bild: { datei: o.bild_datei, autor: o.bild_autor, lizenz: o.bild_lizenz, lizenz_url: o.bild_lizenz_url ?? null, seite: o.bild_seite ?? null } } : {}),
      },
    ]),
  );
  return { spiel, karte, F, orteInfo };
}

// Puni podaci svih igara (mreža, polja i pravila trebaju serveru i kad igra još nema plana)
fs.mkdirSync(path.join(WEB, "data", "spiele"), { recursive: true });
fs.mkdirSync(path.join(WEB, "public", "daten"), { recursive: true });
let gewaehlt = null;
const alleGebaut = [];
for (const x of DB.spiele) {
  const id = x.id;
  const S = spielKonfig(x);
  const b = bauen(S);
  fs.writeFileSync(path.join(WEB, "data", "spiele", `${id}.json`), JSON.stringify({ ...b.spiel, orte_info: b.orteInfo }));
  alleGebaut.push({ id, b });
  if (id === SPIEL) gewaehlt = b;
  else console.log(`data: ${id}: ${b.spiel.tage.length} dana, ${b.spiel.netz.orte.length} stanica / ${b.spiel.netz.kanten.length} veza, ${b.spiel.felder.length} polja`);
}
// Sprint 60 / 77-07: datoteke igara kojih više nema (Regio, stare oznake de/hr/gb) – brišu se, da ih supabase:sync ne kopira na server
const IDS = new Set(alleGebaut.map((x) => x.id));
for (const dir of ["data/spiele", "public/daten"])
  for (const f of fs.readdirSync(path.join(WEB, dir)))
    if (f.endsWith(".json") && !IDS.has(f.replace(/^karte_/, "").slice(0, -5))) fs.rmSync(path.join(WEB, dir, f));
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
// 64-03d: nazivi kolodvora (egzonimi) i rečenice na ostalim jezicima – public/daten/orte/<igra>_<jezik>.json (igra ih učitava po jeziku sučelja)
const ORTE_ZIEL = path.join(WEB, "public", "daten", "orte");
fs.mkdirSync(ORTE_ZIEL, { recursive: true });
for (const f of fs.readdirSync(ORTE_ZIEL)) if (f.endsWith(".json")) fs.rmSync(path.join(ORTE_ZIEL, f)); // generirano
let orteDateien = 0;
// 77-07: tekstovi su po karti – datoteka po igri (<šifra igre>_<jezik>.json), kao dosad
for (const [id, orte] of DB.spiele.map((x) => [x.id, DB.texte_i18n?.[x.karta] ?? {}])) {
  const proSprache = {};
  for (const [ort, sprachen] of Object.entries(orte))
    for (const [s, x] of Object.entries(sprachen)) (proSprache[s] ??= {})[ort] = { ...(x.name ? { n: x.name } : {}), ...(x.text ? { t: x.text } : {}) };
  for (const [s, d] of Object.entries(proSprache)) {
    fs.writeFileSync(path.join(ORTE_ZIEL, `${id}_${s}.json`), JSON.stringify(d));
    orteDateien++;
  }
}
if (!DB.texte_i18n) console.warn("data: baza ne vraća nazive / tekstove kolodvora po jeziku – izvedi SQL 64-03b");
else console.log(`data: public/daten/orte – ${orteDateien} datoteka (nazivi i tekstovi kolodvora po jeziku)`);
// 78-00c (Kresimir 10. 12. 2026: sadržaj bez builda): tekstovi sučelja igre više se ne kopiraju u public/daten/texte – Worker ih
// poslužuje iz baze na istim adresama (/daten/texte/<jezik>.json, index.json, alle.json); stare kopije se brišu
fs.rmSync(path.join(WEB, "public", "daten", "texte"), { recursive: true, force: true });
console.log(`data: public/daten – ${alleGebaut.length} liga za preglednik (${alleGebaut.map((x) => `${x.id}: ${x.b.spiel.tage.length} dana`).join(", ")})`);
console.log(`data: ugrađena glavna igra (data/spiel.json); spiel-voll.json = ${SPIEL} (${spiel.spiel.name})`);
console.log(SERVER ? "data: Supabase način – spiel.json BEZ popisa odgovora (provjera na serveru)" : "data: lokalni način – spiel.json s odgovorima");
const n = spiel.tage.reduce((s, t) => s + t.fragen.length, 0);
console.log(`data: ${spiel.tage.length} dana, ${n} pitanja, mreža ${spiel.netz.orte.length} stanica / ${spiel.netz.kanten.length} veza, ${F.felder.length} polja (${F.summe_km2.toLocaleString("de-DE")} km²), ${spiel.klein.length} manjih mjesta, ${Object.keys(spiel.texte).length} tekstova`);

// 63-08: lernen.json se više ne slaže pri buildu – Lernen čita bazu; za lokalni razvoj bez baze ručno `npm run lernen`.

// Zajedničko za editor (Sprint 09): putanje, normalizacija, čitanje/pisanje baze pitanja (content/katalog).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import YAML from "yaml";
import { hauptVon, spielPfade, spieleLaden } from "../../web/scripts/spiele.mjs";

export const EDITOR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
export const B_APP = path.resolve(EDITOR, "..");
// Izvorne liste (reorganizacija Kresimira 20. 11. 2026): content/source-liste/DE-DE/ = glavna igra,
// content/source-liste/DE-<liga>/ = Regio (liga iz content/spiele.yaml, npr. nord → R1; šifre R1.GG.PP.QQ).
// Sprint 10b – `--regio <ime>` (ili WIEWEIT_REGIO) prebacuje uvoz i editor na Regio → content/katalog-regio/<ime>/
// (id u igri kat_<ime>_GG_PP_QQ).
// 44-08 (odluka Kresimira 28. 11. 2026: jezik sučelja ≠ igra): igra čiji se sadržaj uređuje – `--spiel <igra>` (de, de-regio-nord, hr …;
// ili WIEWEIT_SPIEL), zadano prva glavna igra; `--regio <ime>` ostaje kao kratica. Putanje iz web/scripts/spiele.mjs → spielPfade (44-07).
const CONTENT = path.join(B_APP, "content");
const SPIELE = spieleLaden(CONTENT).spiele;
const spielArg = (() => {
  const wert = (n) => (process.argv.indexOf(n) > 0 ? process.argv[process.argv.indexOf(n) + 1] : null);
  return wert("--spiel") || wert("--regio") || process.env.WIEWEIT_SPIEL || process.env.WIEWEIT_REGIO || null;
})();
const SP = spielArg ? SPIELE.find((s) => s.id === spielArg || s.regio === spielArg) : SPIELE.find((s) => s.art === "haupt");
if (!SP) throw new Error(`--spiel: nepoznata igra „${spielArg}“ (${SPIELE.map((s) => s.id).join(", ")})`);
const HSP = hauptVon(SPIELE, SP) ?? SP;
export const SPIEL = SP.id;
export const SPIEL_NAME = SP.name ?? SP.id;
export const REGIO = SP.art === "regio" ? SP.regio : null;
export const HAUPT = HSP.id;
export const SPRACHE = String(SP.sprache ?? HSP.sprache ?? "de-DE"); // jezik sadržaja (pitanja, Wikipedia)
export const ZONE = String(SP.zeitzone ?? HSP.zeitzone ?? "Europe/Berlin");
export const START = String(SP.start ?? "2026-11-16"); // Tag 1 igre
export const LIGA = REGIO ? (SP.liga ?? null) : null;
export const WIKI = SPRACHE.split("-")[0]; // Wikipedia jezika igre (de → de.wikipedia.org)
// Izdanje (odluka Kresimira 20. 11. 2026): svaki očišćeni set pitanja je jedno izdanje (01, 02 …) – izdanja se ne
// miješaju ni u bazi ni u igri. `--edition 02` (ili WIEWEIT_EDITION), zadano 01.
// Izvor: source-liste/DE-DE/E<izdanje>/ (ako mapa postoji, inače izravno source-liste/DE-DE/); isto za DE-<liga>.
// Baza: content/katalog/e<izdanje>/GG/GG.PP.QQ.yaml (Regio: content/katalog-regio/<ime>/e<izdanje>/…).
// Id u igri: kat_e<izdanje>_GG_PP_QQ (Regio: kat_<ime>_e<izdanje>_GG_PP_QQ).
export const EDITION = (() => {
  const i = process.argv.indexOf("--edition");
  const e = String((i > 0 ? process.argv[i + 1] : null) || process.env.WIEWEIT_EDITION || "01").replace(/^e/i, "").padStart(2, "0");
  if (!/^\d{2}$/.test(e)) throw new Error(`--edition: neispravno izdanje „${e}“ (npr. 01, 02)`);
  return e;
})();
// izvorne liste: glavna igra source-liste/<JEZIK-ZEMLJA> (de-DE → DE-DE), Regio source-liste/<JEZIK>-<liga> (DE-R1)
const QUELLE_BASIS = path.join(CONTENT, "source-liste", REGIO ? `${SPRACHE.split("-")[0].toUpperCase()}-${LIGA ?? "?"}` : SPRACHE.toUpperCase());
export const QUELLE = fs.existsSync(path.join(QUELLE_BASIS, `E${EDITION}`)) ? path.join(QUELLE_BASIS, `E${EDITION}`) : QUELLE_BASIS;
export const KATALOG = path.join(CONTENT, spielPfade(CONTENT, SPIEL).katalog, `e${EDITION}`);
// Regio pitanja: područje (bereich) grupe dolazi iz Kataloga glavne igre (de: content/katalog/e<izdanje>/gruppen.yaml) ako ga regija nema
export const KATALOG_HAUPT = path.join(CONTENT, spielPfade(CONTENT, HAUPT).katalog, `e${EDITION}`);
export const PLAN_ID = SPIEL;
// id: kat_[<regija>|<glavna igra osim de>_]e<NN>_ (44-07)
export const KAT_PREFIX = "kat_" + (REGIO ? `${REGIO}_` : HAUPT === "de" ? "" : `${HAUPT}_`) + `e${EDITION}_`;
export const katIdAus = (code) => KAT_PREFIX + String(code).replace(/\./g, "_");
export const CACHE = path.join(EDITOR, ".cache");

export const heute = () => new Intl.DateTimeFormat("sv-SE", { timeZone: ZONE }).format(new Date()); // dan po zoni igre (44-08)

// isto kao web/lib/erkennen.ts (normalisieren)
const ARTIKEL = /^(der|die|das|den|dem|des|ein|eine|einen|einem|einer) /;
export function norm(s) {
  let t = String(s ?? "").toLowerCase().trim();
  t = t.replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss");
  t = t.normalize("NFD").replace(/[̀-ͯ]/g, "");
  t = t.replace(/[-–—_/.,;:!?'"„“”‚‘’()[\]{}&*]/g, " ");
  t = t.replace(/\s+/g, " ").trim();
  return t.replace(ARTIKEL, "");
}

// rijetkost iz udjela (03e/09): r = 1 − ln(1 + 100·udio) / ln(101); udio = pv / zbroj pv pitanja
export function seltenheit(pvListe) {
  const summe = pvListe.reduce((s, x) => s + (x ?? 0), 0);
  return pvListe.map((pv) => (pv == null || summe <= 0 ? null : 1 - Math.log(1 + (100 * pv) / summe) / Math.log(101)));
}

export const lesenYaml = (p) => YAML.parse(fs.readFileSync(p, "utf8"));

export const FRAGE_KOPF =
  " Wie weit? – pitanje iz kataloga (Sprint 09). Uređuje se u editoru; ponovni uvoz ne pregazi uređeno.\n" +
  " edition = izdanje (set pitanja). status: entwurf | pruefen | bereit | verlaengern | inaktiv.\n" +
  " U plan dana idu samo „bereit“ s freigabe: true. Pri objavi (supabase:tage) se dopisuje veroeffentlicht (datum, igra,\n" +
  " dan – ostaje zauvijek) i freigabe postaje false; za ponovnu objavu freigabe se ručno vraća na true.\n" +
  ` pv_monat = posjećenost (pv_quelle: wiki = ${WIKI}.wikipedia, rang = privremena procjena iz ranga); artikel = članak.\n` +
  " Rijetkost se ne sprema: računa se iz pv_monat pri buildu.";

export function schreibenYaml(p, kopfKommentar, obj, { trocken = false } = {}) {
  // popis odgovora uvijek zadnji (čitljivost; tekstualni upis 09d računa s tim)
  if (obj && !(obj instanceof Map) && Array.isArray(obj.antworten)) {
    const { antworten, ...rest } = obj;
    obj = { ...rest, antworten };
  }
  const doc = new YAML.Document(obj);
  // svaki odgovor u jednom retku (kraće datoteke, čitljiv diff u gitu)
  const liste = doc.get("antworten");
  if (liste && YAML.isSeq(liste)) for (const it of liste.items) if (YAML.isMap(it)) it.flow = true;
  doc.commentBefore = kopfKommentar;
  if (!trocken) {
    fs.mkdirSync(path.dirname(p), { recursive: true });
    fs.writeFileSync(p, doc.toString({ lineWidth: 0 }));
  }
}

export const fragePfad = (code) => path.join(KATALOG, code.slice(0, 2), `${code}.yaml`);

// sve datoteke pitanja (sortirano po šifri)
export function alleFragen() {
  if (!fs.existsSync(KATALOG)) return [];
  const out = [];
  for (const g of fs.readdirSync(KATALOG).sort()) {
    const dir = path.join(KATALOG, g);
    if (!/^\d{2}$/.test(g) || !fs.statSync(dir).isDirectory()) continue;
    for (const f of fs.readdirSync(dir).sort()) if (/^\d{2}\.\d{2}\.\d{2}\.yaml$/.test(f)) out.push(path.join(dir, f));
  }
  return out;
}

// odgovori sortirani po posjećenosti (najposjećeniji prvi), bez posjećenosti na kraju po šifri
export const sortierenAntworten = (alle) =>
  alle.sort((a, b) => (b.pv_monat ?? -1) - (a.pv_monat ?? -1) || String(a.code).localeCompare(String(b.code)));

// Privremena procjena učestalosti iz ranga (odluka Kresimira 20. 11. 2026): dok Wikipedija (npm run pageviews) ne
// prođe, rang od ChatGPT-a (šifra _001 = najčešći) je procjena; pageviews je kasnije zamjenjuje mjerenjem, a stvarnu
// učestalost na kraju daju odgovori igrača. Krivulja kao dosad testirana (30 000 · 0,82^mjesto, najmanje 10), bez
// slučajnog šuma (zamjenjuje pv_quelle: zufall); build iz nje računa rijetkost.
// Pitanja koja već imaju izmjerenu posjećenost s Wikipedije (pv_quelle: wiki, grupe 01–06) ostaju netaknuta –
// u jednom pitanju se ne miješaju mjerenja i procjene. Vraća broj promijenjenih odgovora.
export const SCHAETZ_QUELLE = "rang";
const rangNr = (a) => Number(String(a.code).match(/_(\d+)$/)?.[1] ?? 1e9);
export function schaetzen(d) {
  const ant = d.antworten ?? [];
  if (ant.some((a) => a.pv_quelle === "wiki")) return 0;
  let n = 0;
  // mjesto = broj iz šifre (_001 = 1.): brisanje odgovora ne pomiče procjenu ostalih
  [...ant]
    .forEach((a) => {
      const i = Math.min(rangNr(a), 1000) - 1;
      const pv = Math.max(10, Math.round(30000 * Math.pow(0.82, i)));
      if (a.pv_monat !== pv || a.pv_quelle !== SCHAETZ_QUELLE) n++;
      a.pv_monat = pv;
      a.pv_quelle = SCHAETZ_QUELLE;
      delete a.pv_hinweis;
    });
  d.antworten = sortierenAntworten(ant);
  return n;
}

export function argWert(name) {
  const i = process.argv.indexOf(name);
  return i > 0 ? process.argv[i + 1] : undefined;
}

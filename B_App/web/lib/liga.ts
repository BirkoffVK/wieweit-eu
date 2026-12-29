// Sprint 12 – aktivna liga (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige, liga se bira u igri).
// Cijela igra čita podatke preko ovog modula (preko lib/spieldaten.ts). Vrijednosti su „žive“ (export let): kad se liga
// promijeni (ligaSetzen), igra se iznova složi (Spiel.tsx: key = liga), pa svaka komponenta pri iscrtavanju vidi novu ligu.
// Pravilo: podatke lige čitati samo PRI ISCRTAVANJU ili u funkciji – nikad u konstanti na razini modula.
//
// 78-00h2 (Kresimir 10. 12. 2026: sav sadržaj u bazi, build samo za kod): u igri više nema ugrađenih podataka. Popis igara, podaci igre
// i obris karte dolaze iz Workera (/daten/igre.json, /daten/igra/<igra>.json, /daten/karta/<KARTA>.json – slaže ih baza). Ulaz
// (Spiel.tsx, app/page.tsx) prije prvog prikaza čeka igrenLaden() (popis igara + glavna igra HAUPT = prva igra popisa); do tada su
// HAUPT, LIGEN, L, D … prazni. Kopija na uređaju (R1): zadnji popis i podaci igara u localStorageu s verzijom sadržaja
// (/daten/verzija.json) – ponovno otvaranje odmah iz kopije, provjera verzije i osvježavanje u pozadini.
// Kasnije (06b odluke): privatna liga = tablica nad Bundesligom (art "privat", basis "de"), dvoboj = vlastiti način igre
// s vlastitim pitanjima – oba dolaze kao nove vrste u LigaInfo, ne kao nova izvedba igre.
import type { Spieldaten, SpielInfo } from "./typen";
import { stationMap } from "./netz";
import { feldMap } from "./felder";
import { landName, landNameIzvorno } from "./regionen";

import { PSEUDO, aktuelleSprache, intlSprache, spracheSetzen, sprachKurzName, sprachName, t } from "./texte";
type Pfad = { name: string; d: string };
export type KarteDaten = {
  w: number;
  h: number;
  laender: (Pfad & { iso?: string })[];
  nachbarn: Pfad[];
  seen: Pfad[];
  proj?: unknown;
};

export type Liga = {
  id: string; // šifra igre: "IG001-K-DE-L-de" …
  info: SpielInfo;
  D: Spieldaten;
  karte: KarteDaten;
  ST: ReturnType<typeof stationMap>;
  FM: ReturnType<typeof feldMap>;
  flaeche: number; // zbroj svih polja = 100 % lige (Njemačka ili regija)
};

function bauen(D: Spieldaten, karte: KarteDaten): Liga {
  const info: SpielInfo = D.spiel ?? { id: "de", name: "WieWeit?", kurz: "Deutschland", art: "haupt", pfad: "/de/" }; // texte:ignore – zamjena kad podaci nemaju polje spiel
  return {
    id: info.id,
    info,
    D,
    karte,
    ST: stationMap(D.netz),
    FM: feldMap(D.felder),
    flaeche: D.felder.reduce((s, f) => s + f.a, 0),
  };
}

// 78-00h2: prazna igra dok podaci nisu učitani (ulaz ionako čeka igrenLaden – ovo samo štiti od pada pri slučajnom ranom čitanju)
const LEER: Liga = bauen(
  { generiert: "", regeln: { fahrzeuge: [] }, netz: { orte: [], kanten: [] }, felder: [], deutschland_km2: 0, klein: [], texte: {}, tage: [] } as unknown as Spieldaten,
  { w: 0, h: 0, laender: [], nachbarn: [], seen: [] }
);

// glavna igra (prva u popisu igara) i sve igre – 78-00h2: žive vrijednosti, postavlja ih igrenLaden()
export let HAUPT: Liga = LEER;
export let LIGEN: SpielInfo[] = [];

// ---------- žive vrijednosti aktivne lige ----------
export let L: Liga = HAUPT;
export let D: Spieldaten = HAUPT.D;
export let ST = HAUPT.ST;
export let FM = HAUPT.FM;
export let DE_KM2 = HAUPT.flaeche; // ime ostaje (glavna igra: km² Njemačke)
export let KARTE: KarteDaten = HAUPT.karte;
export let SPIEL_ID = HAUPT.id;
// ključevi u pregledniku po ligi (glavna igra ostaje "wieweit:de:…" – stari spremljeni dani ostaju)
export let SPEICHER_PREFIX = `wieweit:${HAUPT.id}:`;

export function ligaSetzen(l: Liga) {
  L = l;
  D = l.D;
  ST = l.ST;
  FM = l.FM;
  DE_KM2 = l.flaeche;
  KARTE = l.karte;
  SPIEL_ID = l.id;
  SPEICHER_PREFIX = `wieweit:${l.id}:`;
  spracheSetzen(sucheljeZa(l.info).sprache, l.info.zeitzone); // Sprint 37: jezik i zona aktivne igre; 16. 12.: KO / IR – jezik nacionalne igre
  workerSpieleMerken();
}
// 90-15 / 16. 12. 2026: moje tri igre za zaglavlje stranica Workera (pohrana preglednika) – pri svakoj promjeni igre i trojke,
// ne samo kad se iscrta zaglavlje igre (CH otvorena → Worker pokazuje KO-EU · IR-DACH · CH)
export function workerSpieleMerken() {
  try {
    if (!HAUPTSPIELE().length) return;
    const meine = meineSpiele();
    localStorage.setItem("wieweit:meine_spiele", JSON.stringify(meine.map((s) => ({ p: s.pfad, k: s.karta, s: s.sprache, z: s.znak, n: ligaName(s), l: zemljaIgre(s) }))));
    const nac = meine.find((s) => (s.razina ?? "nac") === "nac");
    if (nac) localStorage.setItem(NAC_KLJUC, nac.id);
  } catch {}
}

// ---------- učitavanje (78-00h2: iz Workera, s kopijom na uređaju) ----------
const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";
const KOPIJA = "wieweit:daten:"; // + igre | igra:<igra> | karta:<KARTA>
// područja sadržaja (inhalt_verzija) o kojima ovisi pojedina adresa – isto kao ključ predmemorije u Workeru (worker/src/daten.ts)
const B_IGRE = ["igre", "karte", "postavke"]; // 109-01: postavke = zatvorene zemlje
const B_IGRA = ["igre", "karte", "regeln"];
const B_KARTA = ["karte"];

type Verzije = Record<string, number>;
let VERZIJE: Promise<Verzije | null> | null = null;
// verzije sadržaja – jednom po otvaranju (bez veze ili starog Workera: null = vrijedi kopija / adresa bez ?v=)
function verzijeLaden(): Promise<Verzije | null> {
  VERZIJE ??= fetch(`${BASIS}/daten/verzija.json`) // Worker: max-age 30 s
    .then((r) => (r.ok ? (r.json() as Promise<Verzije>) : null))
    .catch(() => null);
  return VERZIJE;
}
const verzijaZa = (v: Verzije | null, bereiche: string[]) => (v ? bereiche.map((b) => v[b] ?? 0).join(".") : "");

function kopijaLesen<T>(kljuc: string): { v: string; d: T } | null {
  try {
    const s = localStorage.getItem(KOPIJA + kljuc);
    return s ? (JSON.parse(s) as { v: string; d: T }) : null;
  } catch {
    return null; // privatni način, pun spremnik, oštećen zapis
  }
}
function kopijaSchreiben(kljuc: string, v: string, d: unknown) {
  try {
    localStorage.setItem(KOPIJA + kljuc, JSON.stringify({ v, d }));
  } catch {
    // privatni način / pun spremnik – igra radi i bez kopije
  }
}

// ?v=<verzija> u adresi: preglednik ne smije dati staru kopiju iz svoje predmemorije kad se sadržaj promijeni
async function holen<T>(datei: string, v: string): Promise<T> {
  const r = await fetch(`${BASIS}/daten/${datei}${v ? `?v=${v}` : ""}`);
  if (!r.ok) throw new Error(t("liga.laden_fehler", { status: r.status }));
  return (await r.json()) as T;
}

// kopija na uređaju odmah (provjera verzije i osvježavanje u pozadini – nova verzija vrijedi od sljedećeg otvaranja);
// bez kopije: verzija pa podaci. Kopija se uvijek čita iznova (JSON.parse) – igra smije mijenjati objekte (nazivi, dani).
async function datenHolen<T>(datei: string, kljuc: string, bereiche: string[]): Promise<T> {
  const alt = typeof window === "undefined" ? null : kopijaLesen<T>(kljuc);
  const frisch = async (): Promise<T> => {
    const v = verzijaZa(await verzijeLaden(), bereiche);
    if (alt && v && alt.v === v) return alt.d;
    const d = await holen<T>(datei, v);
    kopijaSchreiben(kljuc, v, d);
    return d;
  };
  if (alt) {
    frisch().catch(() => {});
    return alt.d;
  }
  return frisch();
}

let LISTE: Promise<void> | null = null;
/** 78-00h2: samo popis igara (LIGEN) – dovoljno za ligaAusUrl / ligaInfo; igra se onda učitava usporedo s glavnom (igrenLaden). */
export function igrenListeLaden(): Promise<void> {
  LISTE ??= (async () => {
    const liste = await datenHolen<SpielInfo[]>("igre.json", "igre", B_IGRE);
    if (!Array.isArray(liste) || !liste.length) throw new Error(t("liga.laden_fehler", { status: 404 }));
    LIGEN = liste;
  })();
  LISTE.catch(() => {
    LISTE = null; // sljedeći pokušaj ponovno učitava
  });
  return LISTE;
}

let START: Promise<void> | null = null;
/** 78-00h2: popis igara i glavna igra (HAUPT) iz Workera – ulaz u igru ga čeka prije prvog prikaza. */
export function igrenLaden(): Promise<void> {
  START ??= (async () => {
    await igrenListeLaden();
    const h = await ligaLaden(LIGEN[0].id);
    HAUPT = h;
    if (L === LEER) ligaSetzen(h);
  })();
  START.catch(() => {
    START = null; // sljedeći pokušaj ponovno učitava
  });
  return START;
}

// 86-03: pozadina karte (boje zemlje, područja krajolika, koji krajolici postoje) – Worker /daten/pozadina/<KARTA>.json
export type PozadinaDaten = {
  farben: { a: string; b: string; c: string } | null;
  krajolik: boolean;
  // 87-06c: IR karta – boje karata država regije (boja prati zemlju kolodvora na kojem je vlak)
  laender?: Record<string, { a: string; b: string; c: string }> | null;
  // ime: datoteka krajolika (IR karta: krajolik s karte države, npr. DE-alpe, CH) – bez njega <KARTA>-<kod>
  podrucja: { kod: string; regije: string[]; krajolik: boolean; ime?: string }[];
};
export const pozadinaLaden = (karta: string) => datenHolen<PozadinaDaten>(`pozadina/${karta}.json`, `pozadina:${karta}`, B_KARTA);

let KATEGORIEN: Promise<Set<string>> | null = null;
/** 82-03: šifre kategorija koje imaju ikonu (/kategorien/<kod>.webp); greška = prazan skup (bez ikona, samo nazivi). */
export function kategorienLaden(): Promise<Set<string>> {
  KATEGORIEN ??= datenHolen<string[]>("kategorien.json", "kategorien", ["kategorien"])
    .then((l) => new Set(Array.isArray(l) ? l : []))
    .catch(() => {
      KATEGORIEN = null; // sljedeći prikaz pokušava ponovno
      return new Set<string>();
    });
  return KATEGORIEN;
}

const CACHE = new Map<string, Promise<Liga>>();

export function ligaInfo(id: string): SpielInfo | undefined {
  return LIGEN.find((s) => s.id === id);
}

export function ligaLaden(id: string): Promise<Liga> {
  let p = CACHE.get(id);
  if (!p) {
    const info = ligaInfo(id);
    if (!info) return Promise.reject(new Error(t("liga.gibt_es_nicht", { id })));
    p = (async () => {
      // 78-00h2: karta igre iz popisa (spiel.karta); podaci i obris paralelno
      const karta = info.karta ?? "";
      const [d, k] = await Promise.all([
        datenHolen<Spieldaten>(`igra/${id}.json`, `igra:${id}`, B_IGRA),
        datenHolen<KarteDaten>(`karta/${karta}.json`, `karta:${karta}`, B_KARTA),
      ]);
      return bauen(d, k);
    })();
    p.catch(() => CACHE.delete(id)); // sljedeći pokušaj ponovno učitava
    CACHE.set(id, p);
  }
  return p;
}

// 64-03d (Kresimir 5. 12. 2026: „sav sadržaj mora moći biti na jeziku igrača“): nazivi kolodvora (egzonimi) i rečenica u oblačiću na
// jeziku sučelja igrača – 78-00h2: Worker /daten/orte/<igra>_<jezik>.json (iz baze, netz_texte). Učitava se jednom, prije prvog prikaza igre
// (promjena jezika sučelja ionako iznova učita igru); mijenjaju se objekti stanica (ST dijeli iste objekte), pa svaki prikaz naziva vidi
// prijevod. Bez datoteke ili prijevoda ostaje izvorni naziv / tekst. Pozdrav ostaje izvoran.
// Sprint 100-04 (23. 12. 2026): „učitano“ tek nakon uspjeha (prije se upisivalo prije zahtjeva pa se nakon greške više nije pokušavalo);
// zahtjev u tijeku dijele svi koji ga traže
const ORTE_GELADEN = new Set<string>();
const ORTE_LAEDT = new Map<string, Promise<void>>();
export function ortsSpracheLaden(l: Liga, ui: string): Promise<void> {
  const z = ui.slice(0, 2);
  const kljuc = `${l.id}|${z}`;
  if (!z || ui === PSEUDO || z === (l.info.sprache ?? "de").slice(0, 2) || ORTE_GELADEN.has(kljuc)) return Promise.resolve(); // 16. 12.: po igri i jeziku
  const u = ORTE_LAEDT.get(kljuc);
  if (u) return u;
  const p = (async () => {
    try {
      const d = await holen<Record<string, { n?: string; t?: string }>>(`orte/${l.id}_${z}.json`, verzijaZa(await verzijeLaden(), B_KARTA));
      for (const o of l.D.netz.orte) {
        const x = d[o.id];
        if (x?.n) o.name = x.n;
        if (x?.t && l.D.texte[o.id]) l.D.texte[o.id] = { ...l.D.texte[o.id], text: x.t };
      }
      ORTE_GELADEN.add(kljuc);
    } catch {
      // bez veze / bez prijevoda: izvorni nazivi; sljedeće otvaranje pokuša ponovno
    } finally {
      ORTE_LAEDT.delete(kljuc);
    }
  })();
  ORTE_LAEDT.set(kljuc, p);
  return p;
}

// zahtjev za promjenu lige (detail = spiele.id) – sluša ga Spiel.tsx (izbornik liga, Mehr)
export const LIGA_EVENT = "wieweit:liga";

// kratki naziv za izbornik i zaglavlje – 73-04 (odluka Kresimira 8. 12. 2026): jedna liga bez imena (nema više „Bundesliga“ / „Regio-Liga“);
// gdje se lige moraju razlikovati, razlikuju se po jeziku i jezičnoj varijanti
// 77-08 (Kresimir 10. 12. 2026): igra = karta + jezik pitanja (naziv karte na jeziku sučelja; jezik bez zemlje,
// varijante at / ch s punim nazivom „Deutsch (Österreich)“)
// 14. 12. 2026 (Kresimir): samo zemlja – jezik još samo u zemljama s više službenih jezika (CH, CA, BE), gdje razlikuje igre
const VISE_JEZIKA = new Set(["CH", "CA", "BE"]);
// 96-13: zemlja lige – nacionalna liga koja vozi na karti IR lige (Malta na IR-APEN) ostaje Malta
export const zemljaIgre = (s: SpielInfo | undefined) => s?.land ?? s?.karta;
// 17. 12. 2026 (Kresimir): KO i IR igre – naziv igre iz baze (igre.kurz: Europe, DACH, Balkan …), isti na svim jezicima;
// dok je u bazi još šifra igre, nema naziva (prikaz kao prije)
const nazivKoIr = (s: SpielInfo) => ((s.razina === "ko" || s.razina === "ir") && s.kurz && s.kurz !== s.id ? s.kurz : null);
// kratki naziv igre bez jezika: KO / IR = naziv igre, nacionalna = zemlja (kartice vožnji, „Sljedeća vožnja“)
export const igraKratko = (s: SpielInfo | undefined) => {
  if (!s) return "";
  const z = zemljaIgre(s);
  return nazivKoIr(s) ?? (z ? landName(z) : ligaName(s));
};
export const ligaName = (s: SpielInfo | undefined) => {
  if (!s) return "";
  const sprache = s.sprache ?? "de-DE";
  const z = zemljaIgre(s);
  const ime = nazivKoIr(s);
  if (ime) return ime;
  if (!z) return sprachName(sprache);
  if (!VISE_JEZIKA.has(z)) return landName(z);
  return `${landName(z)} - ${sprachKurzName(sprache)}`;
};
// 17. 12. 2026 (Kresimir): izbornik igara gore desno – naziv zemlje NA JEZIKU TE IGRE (Ελλάδα, Hrvatska, Deutschland), ne preveden na jezik
// sučelja: igrač prepozna svoju zemlju i jezik i kad ne razumije trenutno sučelje (kao izbor jezika u ozbiljnim aplikacijama).
// Zemlje s više jezika: „Suisse - Français“. Interrail i kontinent kao ligaName.
export const ligaNameIzvorno = (s: SpielInfo | undefined) => {
  const z = zemljaIgre(s);
  if (!s || !z || !/^[A-Z]{2}$/.test(z)) return ligaName(s);
  const sprache = s.sprache ?? "de-DE";
  const land = landNameIzvorno(z, sprache); // 106-03: iz baze (Intl je za dio jezika davao njemački naziv)
  return VISE_JEZIKA.has(z) ? `${land} - ${sprachKurzName(sprache)}` : land;
};

/** 109-02: naslov stranice (kartica preglednika, tražilica) – isto kao Worker (landseite.ts landTitel); bez zemlje („/“, KO, IR) opći */
export const landTitel = (s?: SpielInfo): string => {
  const z = s && (s.razina ?? "nac") === "nac" ? zemljaIgre(s) : undefined;
  return z ? t("landseite.titel", { land: landNameIzvorno(z, aktuelleSprache()) }) : t("landseite.titel_start");
};

// liga iz adrese: ?liga=<id>; inače glavna igra – 78-00h2: radi za svaku putanju karte iz popisa igara (/at/ …), tek nakon igrenListeLaden()
// 57-05: igra i iz putanje (/hr/, /gb/ …) – prije samo ?liga=<id>; nepoznata putanja = glavna igra
export function ligaAusUrl(pfad: string, suche: string): string {
  const id = new URLSearchParams(suche).get("liga");
  if (id && ligaInfo(id) && !ligaInfo(id)!.zu) return id;
  const seg = pfad.split("/").filter(Boolean)[0];
  return (seg && LIGEN.find((s) => s.art === "haupt" && s.pfad.split("/").filter(Boolean)[0] === seg)?.id) || LIGEN[0]?.id || HAUPT.id; // 78-00h2: zadano prva igra popisa (HAUPT se možda još učitava)
}

// 44-04 (odluka Kresimira 28. 11. 2026, O1): svaka glavna igra na putanji svog jezika (/de/ …). Putanja igre aktivne lige
// – za poveznice (pozivnica, duel) i za „/“.
export const startPfad = (pfad = L.info.pfad) => `/${pfad.split("/").filter(Boolean)[0] ?? "de"}/`;
// zapamćena igra: Worker na „/“ šalje igrača na nju (prije jezika preglednika); godinu dana, samo ova domena
export function startMerken(pfad = L.info.pfad) {
  if (typeof document === "undefined") return;
  document.cookie = `wieweit_start=${startPfad(pfad).slice(1, -1)}; path=/; max-age=31536000; SameSite=Lax`;
}

// 44-05: igre igrača (do 3, iz profila) – žive vrijednosti za zastavice u zaglavlju; bez profila = prva glavna igra
export const MEINE_SPIELE_EVENT = "wieweit:meine-spiele";
const HAUPTSPIELE = () => LIGEN.filter((s) => s.art === "haupt" && !s.zu); // 109-01: bez zatvorenih zemalja (izbor, izbornik, moje igre)
let MEINE: string[] = [];
// 89 (Kresimir 12. 12. 2026, privremeno do onboardinga): bez izbora u profilu tri igre – zemlja igrača (prva igra s kojom je došao) + Njemačka
// + GB; igrač iz Njemačke ili GB kao treću dobiva Austriju. („Glupo, ali će poslužiti za sada“ – s Interrailom igre kojima igrač prirodno pripada.)
const EIGENE_KLJUC = "wieweit:eigene_igra";
const IR_KLJUC = "wieweit:ir_neu"; // 106-05: Interrail igra izabrana pri dolasku – vrijedi dok je profil ne preuzme
const NAC_KLJUC = "wieweit:nac_igra"; // 16. 12. 2026: zadnja nacionalna igra (jezik sadržaja KO / IR)
/** prva igra s kojom je igrač došao (adresa / jezik uređaja) = njegova zemlja; pamti se jednom */
export function eigeneMerken(id: string) {
  try {
    if (!localStorage.getItem(EIGENE_KLJUC)) localStorage.setItem(EIGENE_KLJUC, id);
  } catch {}
}
// 87-09 (Sprint 87, R8): igrač ima tri vožnje dnevno – zajedničku (karta i jezik njegove zemlje), Interrail (regija njegove zemlje; Švicarska:
// regija po jeziku sučelja – IR igra koja ima taj jezik) i nacionalnu. Dok zajednička ili IR igra ne postoji (nije aktivna), mjesto popunjavaju
// dosadašnje zadane igre (Njemačka, GB, Austrija) – uvijek tri kartice.
// 87-14e (Kresimir 15. 12. 2026): tri zastave = tri veličine karte – kontinent, Interrail, zemlja; bez proizvoljnog izbora. Zajednička = igra
// kontinenta zemlje igrača (karta KO-…), dok je nema zajednička igra na karti zemlje. Izbor samo za Interrail, kad je zemlja u više IR karata
// (DE: DACH i Simplon) – izbor iz profila (hint), inače kao prije. Zemlja = nacionalna igra iz profila, inače prva igra s kojom je igrač došao.
const nacionalna = (s: SpielInfo) => (s.razina ?? "nac") === "nac";
const lokal = (k: string): string | null => {
  try {
    return localStorage.getItem(k);
  } catch {
    return null;
  }
};
/** 106-05: nacionalna igra koju je igrač stvarno izabrao ili igrao (profil, preglednik) – null = nova osoba bez izabrane zemlje */
export function izabranaNac(): SpielInfo | null {
  const h = HAUPTSPIELE().filter(nacionalna);
  const nadji = (id: string | null) => h.find((s) => s.id === id);
  return h.find((s) => MEINE.includes(s.id)) ?? nadji(lokal(NAC_KLJUC)) ?? nadji(lokal(EIGENE_KLJUC)) ?? null;
}
/** 106-05: izbor zemlje (i Interrail regije) pri dolasku; igre se slažu iz njega (standardSpiele), profil ga preuzima pri učitavanju */
export function zemljaIzabrana(nac: SpielInfo, ir?: SpielInfo) {
  try {
    localStorage.setItem(EIGENE_KLJUC, nac.id);
    localStorage.setItem(NAC_KLJUC, nac.id);
    if (ir) localStorage.setItem(IR_KLJUC, ir.id);
  } catch {}
}
/** 106-05 (P4a): KO / IR igra kojoj zemlja nacionalne igre pripada */
export const igraZaZemlju = (s: SpielInfo, nac: SpielInfo) => nacionalna(s) || (s.laender ?? []).includes(zemljaIgre(nac) ?? "");
/** Interrail igre zemlje; najprije ona na jeziku sučelja (Švicarska, francuski → France) */
export const irIgre = (nac: SpielInfo, ui?: string): SpielInfo[] => {
  const l = irZaZemlju(HAUPTSPIELE(), nac);
  const da = (s: SpielInfo) => (s.sprachen ?? [s.sprache]).includes(ui ?? nac.sprache ?? "");
  return [...l.filter(da), ...l.filter((s) => !da(s))];
};
/** 106-05: igra zemlje uređaja (de-AT → Austrija, inače prva igra na jeziku preglednika) – prijedlog na vrhu izbora i rezerva bez izbora */
export function igraUredjaja(): SpielInfo | undefined {
  const h = HAUPTSPIELE().filter(nacionalna);
  const l = typeof navigator === "undefined" ? [] : (navigator.languages ?? [navigator.language]);
  for (const j of l) {
    const [jezik, z] = j.split("-");
    const jez = jezik === "no" || jezik === "nn" ? "nb" : jezik;
    const naJeziku = h.filter((s) => (s.sprachen ?? [s.sprache ?? ""]).some((x) => x.split("-")[0] === jez));
    const s = (z && h.find((x) => zemljaIgre(x) === z.toUpperCase())) || naJeziku.find((x) => zemljaIgre(x) === jez.toUpperCase()) || naJeziku.find((x) => x.sprache?.toLowerCase().endsWith(`-${(zemljaIgre(x) ?? "").toLowerCase()}`)) || naJeziku[0];
    if (s) return s;
  }
  return undefined;
}
function standardSpiele(h: SpielInfo[], hint: SpielInfo[] = []): SpielInfo[] {
  let eigene: string | null = null;
  try {
    eigene = localStorage.getItem(EIGENE_KLJUC);
  } catch {}
  const nacionalne = h.filter(nacionalna);
  // 16. 12. 2026 (Kresimir): otvorena nacionalna igra je zemlja igrača – HR otvorena → KO-EU · IR-EXYU · HR (ne zemlja iz starog profila)
  const otvorena = h.find((s) => s.id === SPIEL_ID && nacionalna(s));
  // 16. 12. 2026: zadnja nacionalna igra iz preglednika – KO / IR otvoren izravno dok profil još nije stigao (jezik sadržaja)
  let zadnja: string | null = null;
  try {
    zadnja = localStorage.getItem(NAC_KLJUC);
  } catch {}
  const nac =
    otvorena ?? hint.find(nacionalna) ?? h.find((s) => s.id === zadnja && nacionalna(s)) ?? h.find((s) => s.id === eigene && nacionalna(s)) ?? nacionalne[0] ?? h[0];
  if (!nac) return [];
  const zemlja = zemljaIgre(nac) ?? "";
  const zaj =
    h.find((s) => s.razina === "ko" && s.karta?.startsWith("KO-") && (s.laender ?? []).includes(zemlja)) ??
    h.find((s) => s.razina === "ko" && s.karta === zemlja && s.jezik === nac.jezik) ??
    h.find((s) => s.razina === "ko" && s.karta === zemlja);
  const irSve = irZaZemlju(h, nac);
  const ir = irSve.find((s) => s.id === lokal(IR_KLJUC)) ?? hint.find((s) => irSve.includes(s)) ?? irSve.find((s) => (s.sprachen ?? [s.sprache]).includes(nac.sprache ?? "")) ?? irSve[0];
  const karta = (k: string) => nacionalne.find((s) => zemljaIgre(s) === k);
  const liste = [zaj, ir, nac, karta("DE"), karta("GB"), karta("AT")].filter((s): s is SpielInfo => !!s);
  return [...new Set(liste)].slice(0, 3);
}
const irZaZemlju = (h: SpielInfo[], nac: SpielInfo) => h.filter((s) => s.razina === "ir" && (s.laender ?? []).includes(zemljaIgre(nac) ?? ""));
// 87-14e: profil (MEINE) samo daje zemlju i izabranu Interrail igru – tri igre uvijek slaže standardSpiele
export const meineSpiele = (): SpielInfo[] => {
  const h = HAUPTSPIELE();
  const m = MEINE.map((id) => h.find((s) => s.id === id)).filter((s): s is SpielInfo => !!s);
  return standardSpiele(h, m);
};
/** 16. 12. 2026: složene tri igre kad se razlikuju od profila (za upis u profil), inače null */
export const meineGeaendert = (): string[] | null => {
  const ids = meineSpiele().map((s) => s.id);
  return ids.length && ids.join("|") !== MEINE.join("|") ? ids : null;
};
/** 16. 12. 2026 (Kresimir): jezik nacionalne igre vrijedi za sve tri razine (i duel) – oznaka za izbor jezika sadržaja (igra_jezik_za, Edge `ui`):
 *  sučelje ako ga nacionalna igra ima (Švicarska: fr-CH → chf), isti osnovni jezik među dodatnima (fr → fr-CH), inače osnovni jezik
 *  nacionalne igre (Hrvat s engleskim sučeljem → hr-HR). Bez nacionalne igre sučelje. */
export function inhaltUi(ui: string): string {
  const nac = meineSpiele().find(nacionalna);
  if (!nac) return ui;
  const sp = nac.sprachen?.length ? nac.sprachen : [nac.sprache ?? ui];
  const u = ui.toLowerCase();
  return sp.find((s) => s.toLowerCase() === u) ?? sp.slice(1).find((s) => s.split("-")[0].toLowerCase() === u.split("-")[0]) ?? sp[0] ?? ui;
}
/** 16. 12. 2026 (Kresimir): jezik sučelja i izbor jezika slijede NACIONALNU igru igrača i na KO i IR igri – izbornik samo kad nacionalna igra
 *  ima više jezika (Švicarska, Belgija, Kanada) i samo s njima; inače jezik nacionalne igre (Hrvat: hr-HR), izbornik skriven.
 *  Prije: jezici otvorene igre (KO-EU ~40 jezika → izbornik sa svima, stari izbor fr-CH ostajao i u hrvatskoj trojci). */
export function sucheljeZa(info: SpielInfo): { sprache?: string; sprachen?: string[] } {
  if (nacionalna(info)) return { sprache: info.sprache, sprachen: info.sprachen };
  const nac = meineSpiele().find(nacionalna);
  return nac ? { sprache: nac.sprache, sprachen: nac.sprachen?.length ? nac.sprachen : nac.sprache ? [nac.sprache] : [] } : { sprache: info.sprache, sprachen: info.sprachen };
}
/** 87-14e: Interrail igre zemlje igrača – izbor samo kad ih je više (DE: DACH i Simplon) */
export const irIzbor = (): SpielInfo[] => {
  const nac = meineSpiele().find(nacionalna);
  return nac ? irZaZemlju(HAUPTSPIELE(), nac) : [];
};
/** sve objavljene igre (izbornik zemalja u zaglavlju) */
export const alleSpiele = (): SpielInfo[] => HAUPTSPIELE();
export function meineSpieleSetzen(ids: string[] | null | undefined) {
  MEINE = ids ?? [];
  try {
    const neu = localStorage.getItem(IR_KLJUC);
    if (neu && MEINE.includes(neu)) localStorage.removeItem(IR_KLJUC); // profil je preuzeo izbor
  } catch {}
  workerSpieleMerken();
  if (typeof window !== "undefined") window.dispatchEvent(new Event(MEINE_SPIELE_EVENT));
}
/** Glavne igre koje igrač još nema (za „+ Sprache“). */
export const weitereSpiele = () => HAUPTSPIELE().filter((s) => !meineSpiele().some((m) => m.id === s.id));
/** 106-04: zastava ZEMLJE (MD → 🇲🇩) – igra i zemlja; flagge(jezik) samo za jezike */
export const zastavaZemlje = (land: string) =>
  /^[A-Z]{2}$/.test(land) ? String.fromCodePoint(...land.split("").map((c) => 0x1f1e6 + c.charCodeAt(0) - 65)) : "";
/** Zastava iz jezika igre (de-DE → 🇩🇪): regionalni znakovi, bez slika i tuđih marki.
 *  45-03k (odluka Kresimira 1. 12. 2026): latinski ima oznaku la-VA (Vatikan, zbog oblika jezik-ZEMLJA), a znak je antički hram. */
const ZNAK: Record<string, string> = { "la-VA": "🏛️" };
export const flagge = (sprache = "de-DE") =>
  ZNAK[sprache] ?? // texte:ignore (znak, ne tekst)
  String.fromCodePoint(...(sprache.split("-")[1] ?? "DE").toUpperCase().split("").map((c) => 0x1f1e6 + c.charCodeAt(0) - 65));



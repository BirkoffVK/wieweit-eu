// Sprint 78-00i (Kresimir 10. 12. 2026: sav sadržaj u bazi, build samo za kod): sadržaj Workera iz baze umjesto ugrađenog daten.json.
// RPC worker_daten_dio() (javni ključ; 109: u dijelovima, prije sve odjednom iz worker_daten): igre, kolodvori (objavljena mreža karte + činjenice), obrisi karata, veze, odobrene slike, nazivi po jeziku,
// vozila, domena, adrese stranica kolodvora po karti. Čita se na početku zahtjeva (inhaltVorbereiten, kao texteVorbereiten) i drži u memoriji;
// nova verzija područja karte / igre / regeln (inhalt_verzija, okidači 78-00b) → novo učitavanje. Odgovor se čuva i u Cache API-ju pod ključem
// verzije, pa novi izolat ne zove bazu dok se sadržaj ne promijeni. Baza ne odgovara → ostaje zadnji učitani sadržaj.
// Moduli čitaju tekući sadržaj samo preko inhalt() / pomoćnih funkcija – nikad u konstanti na razini modula (sadržaj se mijenja u radu).
import { landZu, rpcFuer, verzija, type DatenEnv } from "./daten";
import { jednom } from "./jednom";
import { orteUebersetzbar } from "./orteSprache";

export type SpielInfo = {
  id: string;
  name: string;
  kurz: string;
  art: string;
  pfad: string;
  sprache?: string; // 44-04
  einstieg?: string;
  land?: string; // 57-08: zemlja karte
  zeitzone?: string; // 57-09
  karta?: string; // 77-07
  jezik?: string;
  sprachen?: string[]; // 84-01: jezici sučelja igre (Švicarska: de-CH, fr-CH, it-CH)
  razina?: string; // 87: ko | ir | nac
};
export type Ort = {
  n: string;
  t: string;
  l: string;
  lat: number;
  lon: number;
  w?: string;
  q?: string;
  tx?: string;
  g?: string;
  s: Record<string, [number, number, number | null]>; // po igri: x, y na karti igre, površina polja
  k?: string; // 16. 12. 2026: zemlja kolodvora (karta s 2 slova) – adresa stranice kolodvora
};
export type Karte = { w: number; h: number; box: number[]; laender: string[]; seen: string[] };
export type Medien = {
  wiki?: string;
  bild?: { src: string; autor: string; lizenz: string; lizenz_url: string | null; seite: string | null };
  fakten: { ew?: number; stand?: string | null; hoehe?: number }; // 64-04a: brojevi (izvor Wikidata), rečenica iz teksta sučelja
};
export type Prijevod = { n?: string; t?: string };
export type Inhalt = {
  spiele: SpielInfo[];
  orte: Record<string, Ort>;
  medien: Record<string, Medien>;
  orteSprachen: Record<string, Record<string, Prijevod>>; // 64-03d: jezik (2 slova; 81-09: naše oznake pod jezikom sučelja, npr. de-CH) → kolodvor → naziv / rečenica
  karten: Record<string, Pick<Karte, "w" | "h" | "box">>; // po igri (ista karta → isti objekt); obrisi: karteMitObris
  kantenSpiel: Record<string, [string, string, number][]>;
  fahrzeuge: { id: string; e: string; ab: number }[];
  jackpot: { id: string; e: string };
  domain: string;
  bahnhofBasis: Record<string, string>; // karta (malim) → adresa stranica kolodvora (karte.bahnhof_pfad)
  v: string; // verzija sadržaja (karte.igre.regeln) – ?v= na osnovnoj karti, dio ključa cachea stranica
};
type Roh = Omit<Inhalt, "karten" | "medien" | "bahnhofBasis" | "v" | "jackpot"> & {
  karten: Record<string, Karte>; // po karti
  medien: Record<string, Omit<Medien, "bild"> & { bild?: Omit<NonNullable<Medien["bild"]>, "src"> & { datei: string } }>;
  bahnhof_basis: Record<string, string>;
  jackpot: { id: string; e: string } | null;
};

// prije prvog učitavanja (ili kad baza nikad nije odgovorila): prazno, s dosadašnjim zadanim vrijednostima
const LEER: Inhalt = {
  spiele: [],
  orte: {},
  medien: {},
  orteSprachen: {},
  karten: {},
  kantenSpiel: {},
  fahrzeuge: [],
  jackpot: { id: "rakete", e: "🚀" },
  domain: "wieweit.com",
  bahnhofBasis: { de: "/de/bahnhof/" },
  v: "",
};
let AKTUELL: Inhalt = LEER;

/** Tekući sadržaj Workera (uvijek preko ove funkcije – mijenja se u radu). */
export const inhalt = (): Inhalt => AKTUELL;
export const spiele = () => AKTUELL.spiele;
/** zadana igra = prva aktivna igra (redoslijed u adminu) */
export const hauptSpiel = (): SpielInfo | undefined => AKTUELL.spiele.find((s) => s.art === "haupt") ?? AKTUELL.spiele[0];
/** 109-01: igre koje se nude – bez nacionalnih igara zatvorenih zemalja (njihovi kolodvori ostaju zbog KO i IR) */
export const offeneSpiele = () => AKTUELL.spiele.filter((s) => !landZu(s));
export const hauptSpiele = () => offeneSpiele().filter((s) => s.art === "haupt");

function aufbereiten(r: Roh, env: DatenEnv, v: string): Inhalt {
  // slika u Supabase Storageu (bucket 'bahnhof', samo odobrena) – javna adresa iz SUPABASE_URL (dosad vorbereiten.mjs iz web/.env.local)
  const storage = `${(env.SUPABASE_URL || "https://auth.wieweit.com").replace(/\/$/, "")}/storage/v1/object/public/bahnhof/`;
  const medien: Record<string, Medien> = {};
  for (const [id, m] of Object.entries(r.medien ?? {})) {
    const { bild, ...rest } = m;
    medien[id] = bild ? { ...rest, bild: { src: storage + encodeURIComponent(bild.datei), autor: bild.autor, lizenz: bild.lizenz, lizenz_url: bild.lizenz_url, seite: bild.seite } } : rest;
  }
  const karten: Inhalt["karten"] = {};
  for (const s of r.spiele ?? []) if (s.karta && r.karten?.[s.karta]) karten[s.id] = r.karten[s.karta];
  const orte = r.orte ?? {};
  const orteSprachen: Inhalt["orteSprachen"] = {}; // 109: puni se po jeziku stranice (orteJezikLaden)
  orteUebersetzbar(orte, orteSprachen); // 64-03d: n / tx na jeziku zahtjeva
  return {
    spiele: r.spiele ?? [],
    orte,
    medien,
    orteSprachen,
    karten,
    kantenSpiel: r.kantenSpiel ?? {},
    fahrzeuge: r.fahrzeuge ?? [],
    jackpot: r.jackpot ?? LEER.jackpot,
    domain: r.domain || LEER.domain,
    bahnhofBasis: Object.keys(r.bahnhof_basis ?? {}).length ? r.bahnhof_basis : LEER.bahnhofBasis,
    v,
  };
}

// Sprint 100-03 (23. 12. 2026): nakon greške ili dok je snimka u bazi starija od verzije, novi pokušaj tek nakon pauze – zahtjevi
// u međuvremenu rade sa zadnjim dobrim sadržajem (prije: svaki zahtjev čekao bazu ~3 s i opet ništa)
let PAUZA_DO = 0;

// Sprint 109 (28. 12. 2026): sadržaj u dijelovima – worker_daten_dio(p_kljuc). Prije je svaki novi izolat čitao sve odjednom (22,6 MB: nazivi
// na svim jezicima 14,7 i obrisi karata 5,3), pa je baza znala prekinuti upit nakon 3 s. Dijelovi: „kern“ (igre, kolodvori, slike, veze,
// veličine karata; ~2,6 MB), „jezik:<jezik>“ (nazivi i rečenice kolodvora), „karta:<KARTA>“ (obrisi za sliku karte).
type Dio = Record<string, unknown> & { _v?: string };
const ZADNJI = "zadnji";
const dioKljuc = (origin: string, dio: string, v: string) => new Request(`${origin}/__daten/dio/${encodeURIComponent(dio)}?v=${v}`, { method: "GET" });
const izCachea = async (k: Request): Promise<Dio | null> => {
  const r = await caches.default.match(k).catch(() => undefined);
  return r ? ((await r.json().catch(() => null)) as Dio | null) : null;
};
const uCache = (k: Request, d: Dio, sekunde = 86400) =>
  caches.default.put(k, new Response(JSON.stringify(d), { headers: { "Content-Type": "application/json", "Cache-Control": `public, max-age=${sekunde}` } })).catch(() => {});

/** Dio sadržaja uz osnovni (jezik ili karta), za trenutačnu verziju; greška baze = zadnji dobar ili ništa. */
async function dioLaden(env: DatenEnv, origin: string, dio: string): Promise<Dio | null> {
  const v = AKTUELL.v;
  const k = dioKljuc(origin, dio, v);
  const stari = await izCachea(k);
  if (stari) return stari;
  try {
    const d = (await rpcFuer(env)<Dio | null>("worker_daten_dio", { p_kljuc: dio })) ?? {};
    // samo dio iste verzije ide pod njezin ključ (snimka u bazi zna kasniti do minute)
    await Promise.all([d._v === v ? uCache(k, d) : null, uCache(dioKljuc(origin, dio, ZADNJI), d, 7 * 86400)]);
    return d;
  } catch (e) {
    console.error("worker_daten_dio", dio, e);
    return izCachea(dioKljuc(origin, dio, ZADNJI));
  }
}

/** Nazivi kolodvora na jeziku stranice – prije svake stranice koja ispisuje kolodvore. Bez njih ostaju izvorni nazivi. */
export async function orteJezikLaden(env: DatenEnv, origin: string, ui: string): Promise<void> {
  if (!/^[a-z]{2}(-[A-Z]{2})?$/.test(ui)) return;
  const I = AKTUELL.orteSprachen; // novi sadržaj = novi prazan popis
  const v = AKTUELL.v;
  await Promise.all(
    [...new Set([ui, ui.slice(0, 2)])].map((j) =>
      jednom(`jezik:${j}:${v}`, () => !!I[j], async () => {
        const d = await dioLaden(env, origin, `jezik:${j}`);
        if (d) I[j] = d as Record<string, Prijevod>;
      })
    )
  );
}

/** Karta igre s obrisima (samo za sliku karte – ostale stranice trebaju samo njezinu veličinu). */
export async function karteMitObris(env: DatenEnv, origin: string, spiel: string): Promise<Karte | null> {
  const karta = AKTUELL.spiele.find((s) => s.id === spiel)?.karta;
  const k = AKTUELL.karten[spiel];
  if (!karta || !k) return null;
  const d = await dioLaden(env, origin, `karta:${karta}`);
  return d && Array.isArray(d.laender) ? { ...k, laender: d.laender as string[], seen: (d.seen as string[]) ?? [] } : null;
}

const ima = () => AKTUELL.spiele.length > 0;
async function kernLaden(env: DatenEnv, origin: string, v: string): Promise<void> {
  const kljuc = dioKljuc(origin, "kern", v);
  const zadnji = dioKljuc(origin, "kern", ZADNJI); // 100-03: zadnji dobar, za novi izolat nakon greške
  const stari = v ? await izCachea(kljuc) : null;
  if (stari) {
    if (AKTUELL.v !== v) AKTUELL = aufbereiten(stari as unknown as Roh, env, v);
    return;
  }
  let roh: Dio | null = null;
  for (let i = 0; i < 2 && !roh; i++) {
    // drugi pokušaj samo kad nema nikakvog sadržaja (novi izolat): bez njega bi postojeća stranica javila 404
    if (i && ima()) break;
    roh = await rpcFuer(env)<Dio | null>("worker_daten_dio", { p_kljuc: "kern" }).catch((e) => (console.error("worker_daten_dio", "kern", e), null));
  }
  if (roh && roh._v === v) {
    AKTUELL = aufbereiten(roh as unknown as Roh, env, v);
    PAUZA_DO = 0;
    await Promise.all([uCache(kljuc, roh), uCache(zadnji, roh, 7 * 86400)]);
    return;
  }
  // snimka još stara (bez spremanja pod novu verziju) ili greška: zadnje što imamo, novi pokušaj za 15 s / 60 s
  PAUZA_DO = Date.now() + (roh ? 15_000 : 60_000);
  if (roh) {
    if (AKTUELL.v !== roh._v) AKTUELL = aufbereiten(roh as unknown as Roh, env, roh._v ?? "");
  } else if (!ima()) {
    const z = await izCachea(zadnji);
    if (z) AKTUELL = aufbereiten(z as unknown as Roh, env, z._v ?? ZADNJI);
    else PAUZA_DO = 0; // nema ničega: sljedeći zahtjev pokušava odmah
  }
}

/** Prije obrade zahtjeva: sadržaj iz baze, ako se verzija promijenila (ključ: verzije područja karte, igre, regeln).
 *  Snimku u bazi (_v = njezina verzija) obnavlja zakazani posao svake minute. Dok ima starijeg sadržaja, stranica ga odmah koristi, a novi
 *  se učitava u pozadini; čeka se samo u novom izolatu. */
export async function inhaltVorbereiten(env: DatenEnv, origin: string, ctx: ExecutionContext): Promise<void> {
  const v = await Promise.all(["karte", "igre", "regeln"].map((b) => verzija(env, b))).then((x) => x.join("."), () => ""); // "" = baza ne odgovara
  if ((v && v === AKTUELL.v) || Date.now() < PAUZA_DO || (!v && ima())) return;
  const posao = jednom("kern", () => (v ? AKTUELL.v === v : ima()), () => kernLaden(env, origin, v));
  if (ima()) ctx.waitUntil(posao.catch((e) => console.error("inhalt", e)));
  else await posao;
}

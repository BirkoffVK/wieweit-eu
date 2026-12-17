// Sprint 78-00i (Kresimir 10. 12. 2026: sav sadržaj u bazi, build samo za kod): sadržaj Workera iz baze umjesto ugrađenog daten.json.
// RPC worker_daten() (javni ključ): igre, kolodvori (objavljena mreža karte + činjenice), obrisi karata, veze, odobrene slike, nazivi po jeziku,
// vozila, domena, adrese stranica kolodvora po karti. Čita se na početku zahtjeva (inhaltVorbereiten, kao texteVorbereiten) i drži u memoriji;
// nova verzija područja karte / igre / regeln (inhalt_verzija, okidači 78-00b) → novo učitavanje. Odgovor se čuva i u Cache API-ju pod ključem
// verzije, pa novi izolat ne zove bazu dok se sadržaj ne promijeni. Baza ne odgovara → ostaje zadnji učitani sadržaj.
// Moduli čitaju tekući sadržaj samo preko inhalt() / pomoćnih funkcija – nikad u konstanti na razini modula (sadržaj se mijenja u radu).
import { rpcFuer, verzija, type DatenEnv } from "./daten";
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
  karten: Record<string, Karte>; // po igri (ista karta → isti objekt)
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
let LAEDT: Promise<void> | null = null;

/** Tekući sadržaj Workera (uvijek preko ove funkcije – mijenja se u radu). */
export const inhalt = (): Inhalt => AKTUELL;
export const spiele = () => AKTUELL.spiele;
/** zadana igra = prva aktivna igra (redoslijed u adminu) */
export const hauptSpiel = (): SpielInfo | undefined => AKTUELL.spiele.find((s) => s.art === "haupt") ?? AKTUELL.spiele[0];
export const hauptSpiele = () => AKTUELL.spiele.filter((s) => s.art === "haupt");

function aufbereiten(r: Roh, env: DatenEnv, v: string): Inhalt {
  // slika u Supabase Storageu (bucket 'bahnhof', samo odobrena) – javna adresa iz SUPABASE_URL (dosad vorbereiten.mjs iz web/.env.local)
  const storage = `${(env.SUPABASE_URL || "https://auth.wieweit.com").replace(/\/$/, "")}/storage/v1/object/public/bahnhof/`;
  const medien: Record<string, Medien> = {};
  for (const [id, m] of Object.entries(r.medien ?? {})) {
    const { bild, ...rest } = m;
    medien[id] = bild ? { ...rest, bild: { src: storage + encodeURIComponent(bild.datei), autor: bild.autor, lizenz: bild.lizenz, lizenz_url: bild.lizenz_url, seite: bild.seite } } : rest;
  }
  const karten: Record<string, Karte> = {};
  for (const s of r.spiele ?? []) if (s.karta && r.karten?.[s.karta]) karten[s.id] = r.karten[s.karta];
  const orte = r.orte ?? {};
  const orteSprachen = r.orteSprachen ?? {};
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

/** Prije obrade zahtjeva: sadržaj iz baze, ako se verzija promijenila (ključ: verzije područja karte, igre, regeln). */
export async function inhaltVorbereiten(env: DatenEnv, origin: string): Promise<void> {
  const v = (await Promise.all(["karte", "igre", "regeln"].map((b) => verzija(env, b)))).join(".");
  if (v === AKTUELL.v) return;
  // istovremeni zahtjevi istog izolata čekaju isto učitavanje
  LAEDT ??= (async () => {
    const kljuc = new Request(`${origin}/__daten/worker_daten?v=${v}`, { method: "GET" });
    const cache = caches.default;
    const stari = await cache.match(kljuc).catch(() => undefined);
    let roh: Roh | null;
    if (stari) roh = (await stari.json()) as Roh;
    else {
      roh = await rpcFuer(env)<Roh | null>("worker_daten");
      if (roh) await cache.put(kljuc, new Response(JSON.stringify(roh), { headers: { "Content-Type": "application/json", "Cache-Control": "public, max-age=86400" } })).catch(() => {});
    }
    if (roh) AKTUELL = aufbereiten(roh, env, v);
  })().finally(() => {
    LAEDT = null;
  });
  return LAEDT;
}

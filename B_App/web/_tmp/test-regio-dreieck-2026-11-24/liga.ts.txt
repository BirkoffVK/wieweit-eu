// Sprint 12 – aktivna liga (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige, liga se bira u igri).
// Cijela igra čita podatke preko ovog modula (preko lib/spieldaten.ts). Vrijednosti su „žive“ (export let): kad se liga
// promijeni (ligaSetzen), igra se iznova složi (Spiel.tsx: key = liga), pa svaka komponenta pri iscrtavanju vidi novu ligu.
// Pravilo: podatke lige čitati samo PRI ISCRTAVANJU ili u funkciji – nikad u konstanti na razini modula.
//
// Glavna igra (Bundesliga) je ugrađena (data/spiel.json, data/karte.json – brzo prvo otvaranje); Regio lige se
// učitavaju tek kad ih igrač odabere (public/daten/<id>.json, karte_<id>.json – build-data).
// Kasnije (06b odluke): privatna liga = tablica nad Bundesligom (art "privat", basis "de"), dvoboj = vlastiti način igre
// s vlastitim pitanjima – oba dolaze kao nove vrste u LigaInfo, ne kao nova izvedba igre.
import deDaten from "@/data/spiel.json";
import deKarte from "@/data/karte.json";
import type { Spieldaten, SpielInfo } from "./typen";
import { stationMap } from "./netz";
import { feldMap } from "./felder";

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
  id: string; // spiele.id: "de", "de-regio-nord" …
  info: SpielInfo;
  D: Spieldaten;
  karte: KarteDaten;
  ST: ReturnType<typeof stationMap>;
  FM: ReturnType<typeof feldMap>;
  flaeche: number; // zbroj svih polja = 100 % lige (Njemačka ili regija)
};

function bauen(D: Spieldaten, karte: KarteDaten): Liga {
  const info: SpielInfo = D.spiel ?? { id: "de", name: "Wie weit?", kurz: "Deutschland", art: "haupt", pfad: "/" };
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

export const HAUPT: Liga = bauen(deDaten as unknown as Spieldaten, deKarte as unknown as KarteDaten);
// sve lige (popis iz content/spiele.yaml, ugrađen u glavnu igru)
export const LIGEN: SpielInfo[] = HAUPT.D.spiele?.length ? HAUPT.D.spiele : [HAUPT.info];

// ---------- žive vrijednosti aktivne lige ----------
export let L: Liga = HAUPT;
export let D: Spieldaten = HAUPT.D;
export let ST = HAUPT.ST;
export let FM = HAUPT.FM;
export let DE_KM2 = HAUPT.flaeche; // ime ostaje (glavna igra: km² Njemačke)
export let KARTE: KarteDaten = HAUPT.karte;
export let SPIEL_ID = HAUPT.id;
export let REGIO = HAUPT.info.art === "regio";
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
  REGIO = l.info.art === "regio";
  SPEICHER_PREFIX = `wieweit:${l.id}:`;
}

// ---------- učitavanje ----------
const CACHE = new Map<string, Promise<Liga>>([[HAUPT.id, Promise.resolve(HAUPT)]]);
const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";

export function ligaInfo(id: string): SpielInfo | undefined {
  return LIGEN.find((s) => s.id === id);
}

export function ligaLaden(id: string): Promise<Liga> {
  let p = CACHE.get(id);
  if (!p) {
    if (!ligaInfo(id)) return Promise.reject(new Error(`Diese Liga gibt es nicht: ${id}`));
    p = (async () => {
      const holen = async (datei: string) => {
        const r = await fetch(`${BASIS}/daten/${datei}`);
        if (!r.ok) throw new Error(`Liga konnte nicht geladen werden (${r.status}).`);
        return r.json();
      };
      const [d, k] = await Promise.all([holen(`${id}.json`), holen(`karte_${id}.json`)]);
      return bauen(d as Spieldaten, k as KarteDaten);
    })();
    p.catch(() => CACHE.delete(id)); // sljedeći pokušaj ponovno učitava
    CACHE.set(id, p);
  }
  return p;
}

// zahtjev za promjenu lige (detail = spiele.id) – sluša ga Spiel.tsx (izbornik liga, Mehr, Regio zaključavanje)
export const LIGA_EVENT = "wieweit:liga";

// kratki naziv za izbornik i zaglavlje
export const ligaName = (s: SpielInfo | undefined) => (!s ? "" : s.art === "regio" ? `Regio ${s.kurz || s.name}` : "Bundesliga");

// liga iz adrese: /de/regio/<ime>/ ili ?liga=<ime|id>; inače glavna igra
export function ligaAusUrl(pfad: string, suche: string): string {
  const m = pfad.match(/\/de\/regio\/([a-z0-9-]+)/);
  const q = new URLSearchParams(suche).get("liga");
  const kurz = m?.[1] ?? q;
  if (!kurz) return HAUPT.id;
  const id = kurz.startsWith("de") ? kurz : `de-regio-${kurz}`;
  return ligaInfo(id) ? id : HAUPT.id;
}

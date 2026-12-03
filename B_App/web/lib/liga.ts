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

import { intlSprache, spracheSetzen, t } from "./texte";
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
spracheSetzen(HAUPT.info.sprache, HAUPT.info.zeitzone); // Sprint 37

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
  spracheSetzen(l.info.sprache, l.info.zeitzone); // Sprint 37: jezik i zona aktivne igre
}

// ---------- učitavanje ----------
const CACHE = new Map<string, Promise<Liga>>([[HAUPT.id, Promise.resolve(HAUPT)]]);
const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";

export function ligaInfo(id: string): SpielInfo | undefined {
  return LIGEN.find((s) => s.id === id);
}

// ---------- Test 24. 11. 2026 (odluka Kresimira): Regio liga otvorena samo na dan svog trokuta ----------
// Regio liga je otvorena na dan kad je barem jedan od tri kolodvora dnevnog trokuta Bundeslige u njezinoj regiji
// (savezne zemlje iz content/spiele.yaml → laender). Ostale su taj dan zatvorene za sve. Isto pravilo na serveru:
// public.regio_offen() (migracija 20261124180000_regio_dreieck.sql).
const START_DE = () => HAUPT.info.start ?? "2026-11-16";
export function bundesligaTagHeute(): number {
  const [j, m, d] = START_DE().split("-").map(Number);
  const heute = new Date();
  heute.setHours(0, 0, 0, 0);
  return Math.round((heute.getTime() - new Date(j, m - 1, d).getTime()) / 86400000) + 1;
}
export function regioOffen(s: SpielInfo | undefined, tag = bundesligaTagHeute()): boolean {
  if (!s || s.art !== "regio" || !s.laender?.length) return true; // stari podaci bez laender: ne zaključavati (server odlučuje)
  const t = HAUPT.D.tage[tag - 1];
  if (!t) return true;
  return t.stationen.some((id) => {
    const bl = HAUPT.FM[id]?.bl?.replace(/^DE-/, ""); // polja: „DE-BY“, spiele.yaml: „BY“
    return !!bl && s.laender!.includes(bl);
  });
}
// sljedeći dan kad je liga opet otvorena: „morgen“ ili „Do 26.11.“; null = nije u planu
export function regioWiederOffen(s: SpielInfo | undefined): string | null {
  const heute = bundesligaTagHeute();
  for (let n = heute + 1; n <= HAUPT.D.tage.length; n++) {
    if (!regioOffen(s, n)) continue;
    if (n === heute + 1) return "morgen";
    const [j, m, d] = START_DE().split("-").map(Number);
    const dt = new Date(j, m - 1, d + n - 1);
    return dt.toLocaleDateString(intlSprache(), { weekday: "short", day: "numeric", month: "numeric" });
  }
  return null;
}

export function ligaLaden(id: string): Promise<Liga> {
  let p = CACHE.get(id);
  if (!p) {
    if (!ligaInfo(id)) return Promise.reject(new Error(t("liga.gibt_es_nicht", { id })));
    p = (async () => {
      const holen = async (datei: string) => {
        const r = await fetch(`${BASIS}/daten/${datei}`);
        if (!r.ok) throw new Error(t("liga.laden_fehler", { status: r.status }));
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
export const ligaName = (s: SpielInfo | undefined) => (!s ? "" : s.art === "regio" ? t("liga.regio_name", { kurz: s.kurz || s.name }) : t("liga.bundesliga"));

// 44-04 (odluka Kresimira 28. 11. 2026, O1): svaka glavna igra na putanji svog jezika (/de/ …). Putanja igre aktivne lige
// (Regio liga → njezina glavna igra: /de/regio/nord/ → /de/) – za poveznice (pozivnica, duel) i za „/“.
export const startPfad = (pfad = L.info.pfad) => `/${pfad.split("/").filter(Boolean)[0] ?? "de"}/`;
// zapamćena igra: Worker na „/“ šalje igrača na nju (prije jezika preglednika); godinu dana, samo ova domena
export function startMerken(pfad = L.info.pfad) {
  if (typeof document === "undefined") return;
  document.cookie = `wieweit_start=${startPfad(pfad).slice(1, -1)}; path=/; max-age=31536000; SameSite=Lax`;
}

// 44-05: igre igrača (do 3, iz profila) – žive vrijednosti za zastavice u zaglavlju; bez profila = prva glavna igra
export const MEINE_SPIELE_EVENT = "wieweit:meine-spiele";
const HAUPTSPIELE = () => LIGEN.filter((s) => s.art === "haupt");
let MEINE: string[] = [];
export const meineSpiele = (): SpielInfo[] => {
  const h = HAUPTSPIELE();
  const m = MEINE.map((id) => h.find((s) => s.id === id)).filter((s): s is SpielInfo => !!s);
  return m.length ? m : h.slice(0, 1);
};
export function meineSpieleSetzen(ids: string[] | null | undefined) {
  MEINE = ids ?? [];
  if (typeof window !== "undefined") window.dispatchEvent(new Event(MEINE_SPIELE_EVENT));
}
/** Glavne igre koje igrač još nema (za „+ Sprache“). */
export const weitereSpiele = () => HAUPTSPIELE().filter((s) => !meineSpiele().some((m) => m.id === s.id));
/** Zastava iz jezika igre (de-DE → 🇩🇪): regionalni znakovi, bez slika i tuđih marki.
 *  45-03k (odluka Kresimira 1. 12. 2026): latinski ima oznaku la-VA (Vatikan, zbog oblika jezik-ZEMLJA), a znak je antički hram. */
const ZNAK: Record<string, string> = { "la-VA": "🏛️" };
export const flagge = (sprache = "de-DE") =>
  ZNAK[sprache] ?? // texte:ignore (znak, ne tekst)
  String.fromCodePoint(...(sprache.split("-")[1] ?? "DE").toUpperCase().split("").map((c) => 0x1f1e6 + c.charCodeAt(0) - 65));

// liga iz adrese: /de/regio/<ime>/ ili ?liga=<ime|id>; inače glavna igra
export function ligaAusUrl(pfad: string, suche: string): string {
  const m = pfad.match(/\/de\/regio\/([a-z0-9-]+)/);
  const q = new URLSearchParams(suche).get("liga");
  const kurz = m?.[1] ?? q;
  if (!kurz) return HAUPT.id;
  const id = kurz.startsWith("de") ? kurz : `de-regio-${kurz}`;
  return ligaInfo(id) ? id : HAUPT.id;
}

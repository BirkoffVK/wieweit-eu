// Sprint 12 – aktivna liga (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige, liga se bira u igri).
// Cijela igra čita podatke preko ovog modula (preko lib/spieldaten.ts). Vrijednosti su „žive“ (export let): kad se liga
// promijeni (ligaSetzen), igra se iznova složi (Spiel.tsx: key = liga), pa svaka komponenta pri iscrtavanju vidi novu ligu.
// Pravilo: podatke lige čitati samo PRI ISCRTAVANJU ili u funkciji – nikad u konstanti na razini modula.
//
// Glavna igra (Bundesliga) je ugrađena (data/spiel.json, data/karte.json – brzo prvo otvaranje); ostale glavne igre (npr. hr, Sprint 57)
// učitavaju se tek kad ih igrač odabere (public/daten/<id>.json, karte_<id>.json – build-data). Sprint 60: Regio lige ukinute.
// Kasnije (06b odluke): privatna liga = tablica nad Bundesligom (art "privat", basis "de"), dvoboj = vlastiti način igre
// s vlastitim pitanjima – oba dolaze kao nove vrste u LigaInfo, ne kao nova izvedba igre.
import deDaten from "@/data/spiel.json";
import deKarte from "@/data/karte.json";
import type { Spieldaten, SpielInfo } from "./typen";
import { stationMap } from "./netz";
import { feldMap } from "./felder";

import { PSEUDO, intlSprache, spracheSetzen, sprachName, t } from "./texte";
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
  id: string; // spiele.id: "de" …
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
  SPEICHER_PREFIX = `wieweit:${l.id}:`;
  spracheSetzen(l.info.sprache, l.info.zeitzone); // Sprint 37: jezik i zona aktivne igre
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

// 64-03d (Kresimir 5. 12. 2026: „sav sadržaj mora moći biti na jeziku igrača“): nazivi kolodvora (egzonimi) i rečenica u oblačiću na
// jeziku sučelja igrača – public/daten/orte/<igra>_<jezik>.json (build iz baze, netz_texte). Učitava se jednom, prije prvog prikaza igre
// (promjena jezika sučelja ionako iznova učita igru); mijenjaju se objekti stanica (ST dijeli iste objekte), pa svaki prikaz naziva vidi
// prijevod. Bez datoteke ili prijevoda ostaje izvorni naziv / tekst. Pozdrav ostaje izvoran.
const ORTE_GELADEN = new Set<string>();
export async function ortsSpracheLaden(l: Liga, ui: string): Promise<void> {
  const z = ui.slice(0, 2);
  if (!z || ui === PSEUDO || z === (l.info.sprache ?? "de").slice(0, 2) || ORTE_GELADEN.has(l.id)) return;
  ORTE_GELADEN.add(l.id);
  try {
    const r = await fetch(`${BASIS}/daten/orte/${l.id}_${z}.json`);
    if (!r.ok) return;
    const d = (await r.json()) as Record<string, { n?: string; t?: string }>;
    for (const o of l.D.netz.orte) {
      const x = d[o.id];
      if (x?.n) o.name = x.n;
      if (x?.t && l.D.texte[o.id]) l.D.texte[o.id] = { ...l.D.texte[o.id], text: x.t };
    }
  } catch {
    // bez veze: izvorni nazivi
  }
}

// zahtjev za promjenu lige (detail = spiele.id) – sluša ga Spiel.tsx (izbornik liga, Mehr)
export const LIGA_EVENT = "wieweit:liga";

// kratki naziv za izbornik i zaglavlje – 73-04 (odluka Kresimira 8. 12. 2026): jedna liga bez imena (nema više „Bundesliga“ / „Regio-Liga“);
// gdje se lige moraju razlikovati, razlikuju se po jeziku i jezičnoj varijanti
export const ligaName = (s: SpielInfo | undefined) => (!s ? "" : sprachName(s.sprache ?? "de-DE"));

// liga iz adrese: ?liga=<id>; inače glavna igra
// 57-05: igra i iz putanje (/hr/, /gb/ …) – prije samo ?liga=<id>; nepoznata putanja = glavna igra
export function ligaAusUrl(pfad: string, suche: string): string {
  const id = new URLSearchParams(suche).get("liga");
  if (id && ligaInfo(id)) return id;
  const seg = pfad.split("/").filter(Boolean)[0];
  return (seg && LIGEN.find((s) => s.art === "haupt" && s.pfad.split("/").filter(Boolean)[0] === seg)?.id) || HAUPT.id;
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



// Sprint 77-07 (Kresimir 10. 12. 2026, odluka O3): adresa stranice kolodvora nosi KARTU kolodvora – ne jezik.
//   /de/bahnhof/…  kolodvori karte DE   /hr/kolodvor/… karte HR   /gb/station/… karte GB
// Stranica je na jeziku sučelja posjetitelja (kolačić wieweit_ui); bez kolačića (npr. tražilica) na jeziku karte. Tko želi drugu
// kombinaciju (karta HR, sučelje en) – može. Stara adresa /en/station/… (57-08: adresa po jeziku) vodi na adresu karte kolodvora.
// Karta zahtjeva (popis kolodvora, poveznice „Bahnhöfe“) = prvi dio adrese (/hr/…), inače karta zadane igre.
// 78-00i: adrese po karti iz baze (karte.bahnhof_pfad aktivnih karata, worker_daten → inhalt().bahnhofBasis) – nova karta bez izmjene koda.
import { AsyncLocalStorage } from "node:async_hooks";
import { hauptSpiel, inhalt, spiele } from "./inhalt";

/** adrese stranica kolodvora po karti (karta malim → /<…>/) */
export const bahnhofBasen = (): Record<string, string> => inhalt().bahnhofBasis;

// regularni izraz adrese kolodvora složen iz adresa karata (+ stara /en/station/ za preusmjeravanje); iznova samo kad se adrese promijene
let PFAD_QUELLE: Record<string, string> | null = null;
let PFAD_RE = /^$/;
/** /<adresa karte>[/<slug>[/]] – m[1] = adresa bez kosih crta, m[2] = slug, m[3] = kosa crta na kraju */
export function bahnhofPfad(): RegExp {
  const b = bahnhofBasen();
  if (b !== PFAD_QUELLE) {
    const teile = [...new Set([...Object.values(b).map((p) => p.replace(/^\/|\/$/g, "")), "en/station"])]
      .filter(Boolean)
      .map((p) => p.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    PFAD_RE = new RegExp(`^\\/(${teile.join("|")})(?:\\/(?:([A-Za-z0-9_-]{2,40})(\\/?))?)?$`);
    PFAD_QUELLE = b;
  }
  return PFAD_RE;
}

const standardKarta = () => (hauptSpiel()?.karta ?? "DE").toLowerCase();
// jezik sučelja karte = jezik prve igre te karte (DE → de-DE, HR → hr-HR, GB → en-GB)
const kartaUi = (karta: string) => spiele().find((s) => s.karta?.toLowerCase() === karta)?.sprache;

/** karta (de / hr / gb …) kolodvora – iz igara u kojima je kolodvor */
// 16. 12. 2026 (Kresimir: „kolodvor je uvijek unutar svoje zemlje“): zemlja kolodvora (worker_daten k) kad ima adresu kolodvora –
// Napulj → /it/stazione/, Metković → /hr/kolodvor/; prije prva igra kolodvora (KO-EU / IR bez adrese → /de/bahnhof/)
export const kartaVon = (id: string): string => {
  const k = inhalt().orte[id]?.k?.toLowerCase();
  if (k && bahnhofBasen()[k]) return k;
  return (spiele().find((s) => inhalt().orte[id]?.s[s.id])?.karta ?? standardKarta()).toLowerCase();
};
/** karta iz adrese (prvi dio putanje), inače karta zadane igre */
export const kartaAusPfad = (pfad: string): string => {
  const k = pfad.split("/")[1] ?? "";
  if (bahnhofBasen()[k] || spiele().some((s) => s.karta?.toLowerCase() === k)) return k;
  // 87-09: putanja igre koja nije karta (zajednička vožnja /de-zaj/) → karta te igre
  return spiele().find((s) => s.pfad === `/${k}/`)?.karta?.toLowerCase() ?? standardKarta();
};

const KARTA = new AsyncLocalStorage<string>(); // karta ovog zahtjeva
export const mitKarta = <R>(karta: string, f: () => R): R => KARTA.run(karta, f);
export const aktuelleKarta = (): string => KARTA.getStore() ?? standardKarta();
// 16. 12. 2026 (Kresimir): otvorena igra igrača (?igra=<id> iz poveznice igre) – kolodvor je u više igara (KO, IR, zemlja);
// stranica pokazuje kartu i podatke te igre, pozadinu i istaknutu zastavu njezine karte. Bez parametra (tražilica) sve igre kolodvora.
const IGRA = new AsyncLocalStorage<string>();
export const mitIgra = <R>(igra: string, f: () => R): R => IGRA.run(igra, f);
export const aktuelleIgra = (): string => IGRA.getStore() ?? "";
/** karta prikaza: karta otvorene igre, inače karta adrese */
export const seitenKarta = (): string => spiele().find((s) => s.id === aktuelleIgra())?.karta?.toLowerCase() || aktuelleKarta();
/** ?igra= za poveznice unutar stranica (ostaje se u igri igrača) */
export const igraQuery = (): string => (aktuelleIgra() ? `?igra=${encodeURIComponent(aktuelleIgra())}` : "");

/** adresa popisa kolodvora karte (zadano: karta ovog zahtjeva) */
export const bahnhofBasis = (karta = aktuelleKarta()) => {
  const b = bahnhofBasen();
  return b[karta] ?? b[standardKarta()] ?? "/de/bahnhof/";
};
/** karta adrese kolodvora (de / hr / gb …); stara jezična adresa /en/station/ → null */
export const basisKarta = (basis: string): string | null => Object.entries(bahnhofBasen()).find(([, p]) => p === basis)?.[0] ?? null;
/** 84-03 (Kresimir 12. 12. 2026: jezik slijedi zemlju): jezici sučelja karte = jezici njezinih igara (Švicarska: de-CH, fr-CH, it-CH) */
export const kartaSprachen = (karta = aktuelleKarta()): string[] => [
  ...new Set(spiele().filter((s) => s.karta?.toLowerCase() === karta).flatMap((s) => s.sprachen ?? (s.sprache ? [s.sprache] : []))),
];
/** 84-03: adresa karte (/hr/reisen/, /hr/kolodvor/ …) – kolačić vrijedi samo ako je jezik te karte (xx za testere), inače jezik karte */
export const uiFuerKarta = (karta: string, ui: string): string => (ui && (ui === "xx" || kartaSprachen(karta).includes(ui)) ? ui : kartaUi(karta) || "de-DE");
/** prvi dio adrese je karta (/hr/…, /gb/station/…) */
export const pfadHatKarta = (pfad: string): boolean => {
  const k = pfad.split("/")[1] ?? "";
  return !!bahnhofBasen()[k] || spiele().some((s) => s.karta?.toLowerCase() === k || s.pfad === `/${k}/`); // 87-09: i /de-zaj/
};
/** jezik sučelja stranice kolodvora: kolačić posjetitelja, inače jezik karte */
export const uiFuerBahnhof = (karta: string, ui: string): string => ui || kartaUi(karta) || "de-DE";

// Sprint 37 (odluka Kresimira 25. 11. 2026): svi tekstovi sučelja su u datotekama po jeziku (web/texte/<jezik>.json),
// nikad izravno u komponentama. Komponenta zna samo ključ: t("duell.starten").
// - Jezik dolazi iz aktivne igre (content/spiele.yaml → sprache); liga.ts ga postavlja preko spracheSetzen().
// - de-AT i de-CH sadrže samo razlike – što nema, uzima se iz de-DE (BASIS).
// - Vrijednost je tekst ili objekt množine { one, other, … } (pravila jezika zna preglednik: Intl.PluralRules).
// - {ime} u tekstu = zamjena: t("duell.gegen", { name }) ; {n} kod množine = broj kako je predan (formatirati s fmtZahl po potrebi).
// Samo za igru u pregledniku: ne uvoziti u lib/ datoteke koje se kopiraju na server (erkennen, felder, netz, fahrt, typen).
import type { ReactNode } from "react";
import deDE from "../texte/de-DE.json";

type Mnozina = Partial<Record<Intl.LDMLPluralRule, string>> & { other: string };
type Wert = string | Mnozina;
type Vars = Record<string, string | number | null | undefined>;
export type TextKey = keyof typeof deDE;

const SPRACHEN: Record<string, Record<string, Wert>> = { "de-DE": deDE as Record<string, Wert> };
const BASIS: Record<string, string> = { "de-AT": "de-DE", "de-CH": "de-DE" };

let SPRACHE = "de-DE";
let ZONE = "Europe/Berlin";

export function spracheSetzen(sprache?: string, zeitzone?: string) {
  SPRACHE = sprache && (SPRACHEN[sprache] || BASIS[sprache]) ? sprache : "de-DE";
  ZONE = zeitzone || "Europe/Berlin";
}
export const aktuelleSprache = () => SPRACHE;
export const aktuelleZone = () => ZONE;

function wert(key: string): Wert | undefined {
  let s: string | undefined = SPRACHE;
  while (s) {
    const w = SPRACHEN[s]?.[key];
    if (w !== undefined) return w;
    s = BASIS[s];
  }
  return deDE[key as TextKey] as Wert | undefined;
}

function ersetzen(text: string, vars?: Vars): string {
  if (!vars) return text;
  return text.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k] ?? "") : m));
}

/** Postoji li ključ (npr. kod greške sa servera: server.<kod>). */
export const textDa = (key: string): key is TextKey => wert(key) !== undefined;

/** Tekst za ključ, sa zamjenama {ime}. */
export function t(key: TextKey, vars?: Vars): string {
  const w = wert(key);
  if (w === undefined) return key;
  return ersetzen(typeof w === "string" ? w : w.other, vars);
}

/** Naziv iz sadržaja po id-u (vozila, stupnjevi, Erfolge): tekst iz datoteke jezika, inače naziv iz podataka. */
export function tId(praefix: string, id: string | null | undefined, ersatz: string): string {
  const k = `${praefix}${id ?? ""}`;
  return id && textDa(k) ? t(k) : ersatz;
}

/** Množina: tn("duell.fahrscheine", 3) → „3 Fahrscheine“. {n} = broj (za format jezika predati vars { n: fmtZahl(x) }). */
export function tn(key: TextKey, n: number, vars?: Vars): string {
  const w = wert(key);
  if (w === undefined) return key;
  if (typeof w === "string") return ersetzen(w, { n, ...vars });
  const oblik = w[new Intl.PluralRules(SPRACHE).select(n)] ?? w.other;
  return ersetzen(oblik, { n, ...vars });
}

/** Tekst s React elementima umjesto {ime}: tx("duell.dran_gegen", { name: <b>{n}</b> }). */
export function tx(key: TextKey, teile: Record<string, ReactNode>): ReactNode[] {
  const w = wert(key);
  const text = w === undefined ? key : typeof w === "string" ? w : w.other;
  return text.split(/(\{\w+\})/).map((dio) => {
    const m = /^\{(\w+)\}$/.exec(dio);
    return m && m[1] in teile ? teile[m[1]] : dio;
  });
}

/** Broj u formatu jezika (1.234,5). */
export const fmtZahl = (n: number, opt?: Intl.NumberFormatOptions) => n.toLocaleString(SPRACHE, opt);

/** Datum/vrijeme u formatu jezika i zoni igre. */
export const fmtDatum = (d: Date | number | string, opt?: Intl.DateTimeFormatOptions) =>
  new Intl.DateTimeFormat(SPRACHE, { timeZone: ZONE, ...opt }).format(typeof d === "string" ? new Date(d) : d);

// Sprint 37 (odluka Kresimira 25. 11. 2026): tekstovi javnih stranica (Reisen, Bahnhöfe) iz istih datoteka kao igra
// (B_App/web/texte/<jezik>.json) – jedan izvor za igru i Worker. Isti oblik kao web/lib/texte.ts (t, tn, formati).
import deDE from "../../web/texte/de-DE.json";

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
  return (deDE as Record<string, Wert>)[key];
}
const ersetzen = (text: string, vars?: Vars) => (vars ? text.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k] ?? "") : m)) : text);

export function t(key: TextKey, vars?: Vars): string {
  const w = wert(key);
  if (w === undefined) return key;
  return ersetzen(typeof w === "string" ? w : w.other, vars);
}
export function tn(key: TextKey, n: number, vars?: Vars): string {
  const w = wert(key);
  if (w === undefined) return key;
  if (typeof w === "string") return ersetzen(w, { n, ...vars });
  return ersetzen(w[new Intl.PluralRules(SPRACHE).select(n)] ?? w.other, { n, ...vars });
}
/** Svi ključevi s prefiksom (npr. "klient.") – za skriptu u pregledniku. */
export function tGruppe(praefix: string): Record<string, string> {
  const out: Record<string, string> = {};
  for (const k of Object.keys(deDE)) if (k.startsWith(praefix)) out[k] = t(k as TextKey);
  return out;
}

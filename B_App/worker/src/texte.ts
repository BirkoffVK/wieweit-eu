// Sprint 37 (odluka Kresimira 25. 11. 2026): tekstovi javnih stranica (Reisen, Bahnhöfe) iz istih datoteka kao igra
// (B_App/web/texte/<jezik>.json) – jedan izvor za igru i Worker. Isti oblik kao web/lib/texte.ts (t, tn, formati).
// 44-01: jezik sučelja ≠ jezik igre. Ostale jezike (osim ugrađenog de-DE) `vorbereiten.mjs` stavlja u daten.json (`texte`);
// jezik sučelja dolazi iz kolačića `wieweit_ui` (postavlja ga igra) i vrijedi samo za taj zahtjev (AsyncLocalStorage –
// istovremeni zahtjevi u istom Workeru ne miješaju jezike). `xx` = pseudo-jezik: svaki tekst u [zagradama].
import { AsyncLocalStorage } from "node:async_hooks";
import deDE from "../../web/texte/de-DE.json";
import daten from "./daten.json";

type Mnozina = Partial<Record<Intl.LDMLPluralRule, string>> & { other: string };
type Wert = string | Mnozina;
type Vars = Record<string, string | number | null | undefined>;
export type TextKey = keyof typeof deDE;

export const PSEUDO = "xx";
const SPRACHEN: Record<string, Record<string, Wert>> = { "de-DE": deDE as Record<string, Wert> };
const BASIS: Record<string, string> = { "de-AT": "de-DE", "de-CH": "de-DE" };
for (const [s, { _basis, ...j }] of Object.entries(((daten as { texte?: Record<string, Record<string, Wert>> }).texte ?? {}))) {
  if (typeof _basis === "string" && _basis !== s) BASIS[s] = _basis;
  SPRACHEN[s] = j;
}
const bekannt = (s: string) => !!(SPRACHEN[s] || BASIS[s]);

let SPRACHE = "de-DE"; // jezik igre (zadano za sve zahtjeve)
let ZONE = "Europe/Berlin";
const UI = new AsyncLocalStorage<string>(); // jezik sučelja ovog zahtjeva

export function spracheSetzen(sprache?: string, zeitzone?: string) {
  SPRACHE = sprache && bekannt(sprache) ? sprache : "de-DE";
  ZONE = zeitzone || "Europe/Berlin";
}
/** Jezik sučelja iz kolačića `wieweit_ui` (samo poznati jezik ili xx), inače "" = jezik igre. */
export function uiAusAnfrage(req: Request): string {
  const m = /(?:^|;\s*)wieweit_ui=([^;]*)/.exec(req.headers.get("Cookie") ?? "");
  const s = m ? decodeURIComponent(m[1]) : "";
  return s === PSEUDO || bekannt(s) ? s : "";
}
/** Obrada zahtjeva s jezikom sučelja (svi t()/tn() unutra koriste taj jezik). */
export const mitUiSprache = <R>(ui: string, f: () => R): R => UI.run(ui, f);

const textSprache = () => UI.getStore() || SPRACHE;
/** 45-03c: jezici sučelja (de-DE + daten.texte) i jezik ovog zahtjeva – za izbor jezika u zaglavlju.
 *  66-01: samo jezici s kvačicom (Übersetzung › Jezici u igri); ostali i dalje rade za tko ih već ima (kolačić). */
const MENUE = (daten as { menue?: string[] | null }).menue ?? null;
export const sprachenListe = () => Object.keys(SPRACHEN).filter((s) => !MENUE || MENUE.includes(s));
export const uiJetzt = () => textSprache();
/** 45-03f (odluka Kresimira 1. 12. 2026): izbornik jezika grupiran po jeziku – naslov = naziv jezika na samom tom jeziku
 *  („Deutsch“, „English“, „Español“ …), skupine abecedno po naslovu, unutar skupine redoslijed popisa. */
export function sprachGruppen(liste: string[]): { titel: string; sprachen: string[] }[] {
  const m = new Map<string, string[]>();
  for (const s of liste) {
    const j = SKUPINA[s]?.[0] ?? s.split("-")[0];
    m.set(j, [...(m.get(j) ?? []), s]);
  }
  const titel = (j: string, s: string) => {
    if (SKUPINA[s]) return SKUPINA[s][1];
    let n = j;
    try {
      n = new Intl.DisplayNames([intlCode(s)], { type: "language" }).of(j) ?? j;
    } catch {}
    return n.charAt(0).toLocaleUpperCase(intlCode(s)) + n.slice(1);
  };
  return [...m.entries()].map(([j, sprachen]) => ({ titel: titel(j, sprachen[0]), sprachen })).sort((a, b) => a.titel.localeCompare(b.titel));
}
/** Naziv jezika na samom tom jeziku (isto kao web/lib/texte.ts sprachName). */
export function sprachName(code: string): string {
  try {
    return NAZIV[code] ?? new Intl.DisplayNames([intlCode(code)], { type: "language" }).of(code) ?? code;
  } catch {
    return code;
  }
}
/** Jezik formata (brojevi, datumi, množina, sortiranje): xx → jezik igre. */
export const aktuelleSprache = () => (textSprache() === PSEUDO ? SPRACHE : textSprache());
// 45-03e: srpski latinicom – za Intl „sr-Latn-RS“ (preglednik i Worker za „sr-RS“ pišu ćirilicom); oznaka jezika ostaje „sr-RS“.
const INTL: Record<string, string> = { "sr-RS": "sr-Latn-RS", "sr-ME": "sr-Latn-ME" };
// 45-03i (odluka Kresimira 1. 12. 2026): crnogorski s tehničkom oznakom sr-ME (sustav prima samo xx-YY) – vlastiti naziv, skupina i kratica
const NAZIV: Record<string, string> = { "sr-ME": "crnogorski (Crna Gora)", "la-VA": "Latina" };
const SKUPINA: Record<string, [string, string]> = { "sr-ME": ["cnr", "Crnogorski"], "la-VA": ["la", "Latina"] };
const KRATICA: Record<string, string> = { "sr-ME": "CNR" };
/** Kratica jezika za gumb u zaglavlju (de-DE → DE, sr-ME → CNR). */
export const sprachKurz = (s: string) => KRATICA[s] ?? s.split("-")[0].toUpperCase();
export const intlCode = (s: string) => INTL[s] ?? s;
export const intlSprache = () => intlCode(aktuelleSprache());
export const aktuelleZone = () => ZONE;

function wert(key: string): Wert | undefined {
  const pseudo = textSprache() === PSEUDO;
  let s: string | undefined = pseudo ? SPRACHE : textSprache();
  let w: Wert | undefined;
  while (s && w === undefined) {
    w = SPRACHEN[s]?.[key];
    s = BASIS[s];
  }
  w ??= (deDE as Record<string, Wert>)[key];
  if (w === undefined || !pseudo) return w;
  return typeof w === "string" ? `[${w}]` : (Object.fromEntries(Object.entries(w).map(([k, v]) => [k, `[${v}]`])) as Mnozina);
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
  return ersetzen(w[new Intl.PluralRules(aktuelleSprache()).select(n)] ?? w.other, { n, ...vars });
}
/** Svi ključevi s prefiksom (npr. "klient.") – za skriptu u pregledniku. */
export function tGruppe(praefix: string): Record<string, string> {
  const out: Record<string, string> = {};
  for (const k of Object.keys(deDE)) if (k.startsWith(praefix)) out[k] = t(k as TextKey);
  return out;
}

// Sprint 37 (odluka Kresimira 25. 11. 2026): tekstovi javnih stranica (Reisen, Bahnhöfe) iz istih datoteka kao igra
// (B_App/web/texte/<jezik>.json) – jedan izvor za igru i Worker. Isti oblik kao web/lib/texte.ts (t, tn, formati).
// 44-01: jezik sučelja ≠ jezik igre. Ostale jezike (osim ugrađenog de-DE) `vorbereiten.mjs` stavlja u daten.json (`texte`);
// jezik sučelja dolazi iz kolačića `wieweit_ui` (postavlja ga igra) i vrijedi samo za taj zahtjev (AsyncLocalStorage –
// istovremeni zahtjevi u istom Workeru ne miješaju jezike). `xx` = pseudo-jezik: svaki tekst u [zagradama].
import { AsyncLocalStorage } from "node:async_hooks";
import deDE from "../../web/texte/de-DE.json";
import { rpcFuer, verzija, type DatenEnv } from "./daten";
import { jednom } from "./jednom";

type Mnozina = Partial<Record<Intl.LDMLPluralRule, string>> & { other: string };
type Wert = string | Mnozina;
type Vars = Record<string, string | number | null | undefined>;
export type TextKey = keyof typeof deDE;

export const PSEUDO = "xx";
const SPRACHEN: Record<string, Record<string, Wert>> = { "de-DE": deDE as Record<string, Wert> };
const BASIS: Record<string, string> = { "de-AT": "de-DE", "de-CH": "de-DE" };
// 78-00d (Kresimir 10. 12. 2026: sadržaj bez builda): jezici i tekstovi iz baze (ui_sprachen_menue, ui_texte_sprache), po verziji „texte“
// (okidači 78-00b) – izmjena u adminu vidljiva bez deploya Workera; ugrađeni de-DE ostaje rezerva kad baza ne odgovara
let TEXTE_V = -1;
let ALLE: string[] = [];
let MENUE: string[] | null = null;
const GELADEN = new Set<string>(); // jezici učitani u ovoj verziji
const bekannt = (s: string) => !!(SPRACHEN[s] || BASIS[s] || ALLE.includes(s));
async function jezikLaden(env: DatenEnv, s: string): Promise<void> {
  if (!s || s === PSEUDO) return;
  // 109: bez zajedničkog obećanja (jednom.ts); greška = sljedeći zahtjev pokušava ponovno
  await jednom(`text:${s}`, () => GELADEN.has(s), async () => {
    const v = TEXTE_V;
    const d = await rpcFuer(env)<Record<string, Wert> | null>("ui_texte_sprache", { p_sprache: s });
    if (d) {
      const { _basis, ...j } = d;
      if (typeof _basis === "string" && _basis !== s) {
        BASIS[s] = _basis;
        await jezikLaden(env, _basis);
      }
      SPRACHEN[s] = s === "de-DE" ? { ...(deDE as Record<string, Wert>), ...j } : j;
    }
    if (v === TEXTE_V) GELADEN.add(s);
  }).catch((e) => console.error("texte", s, e));
}
/** Prije obrade zahtjeva: popis jezika i de-DE (nova verzija → sve iznova), zatim jezik sučelja ovog zahtjeva. */
export async function texteVorbereiten(env: DatenEnv, ui = ""): Promise<void> {
  const v = await verzija(env, "texte").catch(() => TEXTE_V);
  if (v !== TEXTE_V) {
    const m = await rpcFuer(env)<{ index: string[]; alle: string[] }>("ui_sprachen_menue").catch(() => null);
    if (m && v !== TEXTE_V) {
      // 109: stari tekstovi ostaju dok novi ne stignu – drugi zahtjev ih možda upravo ispisuje (prije: nakratko njemački)
      for (const k of Object.keys(SPRACHEN)) if (k !== "de-DE" && !m.alle.includes(k)) delete SPRACHEN[k];
      GELADEN.clear();
      ALLE = m.alle;
      MENUE = m.index;
      TEXTE_V = v;
    }
  }
  await Promise.all([jezikLaden(env, "de-DE"), ui === "de-DE" ? null : jezikLaden(env, ui)]);
}

// jezik s više varijanti: koja je osnovna kad preglednik traži samo jezik (basis se čita tek s tekstovima jezika)
const HAUPT: Record<string, string> = { de: "de-DE", en: "en-GB", es: "es-ES", fr: "fr-FR", it: "it-IT", pt: "pt-PT", sq: "sq-AL", sr: "sr-RS" };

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
/** 23. 12. 2026: podijeljena poveznica nosi jezik pošiljatelja (?sprache=hr-HR) – za naslov i opis pregleda poveznice. */
export function uiAusParam(url: URL): string {
  const s = url.searchParams.get("sprache") ?? "";
  return bekannt(s) ? s : "";
}
/** 105-12: francuski za Québec (kanadski, inače francuski iz Francuske). */
export const uiFrancuski = () => (bekannt("fr-CA") ? "fr-CA" : "fr-FR");
/** Jezici preglednika (Accept-Language), najpoželjniji prvi, malim slovima. */
export function wunschSprachen(req: Request): string[] {
  return (req.headers.get("Accept-Language") ?? "")
    .split(",")
    .map((x) => {
      const [tag, ...p] = x.trim().split(";");
      const q = p.map((s) => s.trim()).find((s) => s.startsWith("q="));
      return { tag: tag.toLowerCase(), q: q ? Number(q.slice(2)) || 0 : 1 };
    })
    .filter((x) => x.tag && x.tag !== "*" && x.q > 0)
    .sort((a, b) => b.q - a.q)
    .map((x) => x.tag);
}
/** 105-01: jezik sučelja prema pregledniku – ista oznaka, inače osnovni jezik istog naziva (de-LU → de-DE); "" = nijedan poznat. */
export function uiAusBrowser(req: Request): string {
  const alle = ["de-DE", ...ALLE.filter((s) => s !== "de-DE")];
  for (const tag of wunschSprachen(req)) {
    const gleich = alle.filter((s) => s.split("-")[0] === tag.split("-")[0]);
    const s = alle.find((x) => x.toLowerCase() === tag) ?? HAUPT[tag.split("-")[0]] ?? gleich[0];
    if (s && bekannt(s)) return s;
  }
  return "";
}
/** Obrada zahtjeva s jezikom sučelja (svi t()/tn() unutra koriste taj jezik). */
export const mitUiSprache = <R>(ui: string, f: () => R): R => UI.run(ui, f);

const textSprache = () => UI.getStore() || SPRACHE;
/** 45-03c: jezici sučelja (de-DE + daten.texte) i jezik ovog zahtjeva – za izbor jezika u zaglavlju.
 *  66-01: samo jezici s kvačicom (Übersetzung › Jezici u igri); ostali i dalje rade za tko ih već ima (kolačić). */
export const sprachenListe = () => (MENUE ?? Object.keys(SPRACHEN)).filter((s) => s === "de-DE" || bekannt(s));
export const uiJetzt = () => textSprache();
// Sprint 106-03: izvorni nazivi jezika i zemalja iz baze (paket de-DE: eigen.sprache.<jezik>, eigen.land.<ZEMLJA>[_<jezik>] – slaže ih
// ui_eigennamen iz jezici i land.*); Intl samo rezerva – preglednik i Worker nemaju nazive za sve jezike („Mazedonisch“, „AM“, „Irish“)
const eigen = (k: string): string | undefined => {
  const w = SPRACHEN["de-DE"]?.[k];
  return typeof w === "string" ? w : undefined;
};
/** Naziv zemlje na jeziku te zemlje (Ελλάδα, Hrvatska); sprache = jezik u zemlji s više jezika (CH + fr-CH → Suisse). */
export const landEigenName = (land: string, sprache?: string): string | undefined => (sprache && eigen(`eigen.land.${land}_${sprache}`)) || eigen(`eigen.land.${land}`);
/** 81-07 (Kresimir 11. 12. 2026): izbornik jezika po ZEMLJI – isto kao web/lib/texte.ts sprachGruppen (zemlja s jednim jezikom = jedna
 *  stavka, zemlja s više jezika = skupina „Schweiz · Suisse · Svizzera“ sa stavkama sprachKurzName). (45-03f: prije po jeziku.) */
export function sprachGruppen(liste: string[]): { titel: string; sprachen: string[] }[] {
  const m = new Map<string, string[]>();
  for (const s of liste) {
    const land = s.split("-")[1] ?? s;
    m.set(land, [...(m.get(land) ?? []), s]);
  }
  const titel = (land: string, sprachen: string[]) => {
    if (sprachen.length === 1) return sprachName(sprachen[0]);
    const namen = sprachen.map((s) => {
      const e = landEigenName(land, s);
      if (e) return e;
      try {
        return new Intl.DisplayNames([intlCode(s)], { type: "region" }).of(land) ?? land;
      } catch {
        return land;
      }
    });
    return [...new Set(namen)].join(" · ");
  };
  return [...m.entries()].map(([land, sprachen]) => ({ titel: titel(land, sprachen), sprachen })).sort((a, b) => a.titel.localeCompare(b.titel));
}
/** 81-07: naziv jezika bez zemlje na samom tom jeziku („Français“) – stavka unutar skupine zemlje (isto kao web/lib/texte.ts). */
export function sprachKurzName(code: string): string {
  const e = eigen(`eigen.sprache.${code}`);
  if (e) return e.replace(/\s*\([^)]*\)$/, ""); // „Deutsch (Schweiz)“ → „Deutsch“
  if (SKUPINA[code]) return SKUPINA[code][1];
  let n = code.split("-")[0];
  try {
    n = new Intl.DisplayNames([intlCode(code)], { type: "language" }).of(n) ?? n;
  } catch {}
  return n.charAt(0).toLocaleUpperCase(intlCode(code)) + n.slice(1);
}
/** Naziv jezika na samom tom jeziku (isto kao web/lib/texte.ts sprachName). */
export function sprachName(code: string): string {
  try {
    return eigen(`eigen.sprache.${code}`) ?? NAZIV[code] ?? new Intl.DisplayNames([intlCode(code)], { type: "language" }).of(code) ?? code;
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

// Sprint 106-03: jezici za koje Chrome nema datume (piše ih na jeziku preglednika: „So., 27.12.“ u makedonskom) – nazivi dana i mjeseci iz
// tekstova (format.*), brojevi po srodnom jeziku. Isto u web/lib/texte.ts i worker/src/texte.ts.
const OHNE_INTL: Record<string, string> = { az: "tr-TR", bs: "hr-HR", ga: "en-GB", hy: "ru-RU", is: "de-DE", ka: "ru-RU", la: "it-IT", lb: "de-DE", mk: "de-DE", mt: "en-GB", sq: "de-DE" };
/** Jezik za Intl.NumberFormat (brojevi, cijene). */
export const intlZahl = () => OHNE_INTL[aktuelleSprache().split("-")[0]] ?? intlSprache();
export function datumText(d: Date, o: Intl.DateTimeFormatOptions): string {
  const l = aktuelleSprache().split("-")[0];
  if (!(l in OHNE_INTL) || o.hour) return new Intl.DateTimeFormat(intlSprache(), o).format(d);
  const p = Object.fromEntries(
    new Intl.DateTimeFormat("en-GB", { timeZone: o.timeZone, weekday: "short", day: "numeric", month: "numeric", year: "numeric" }).formatToParts(d).map((x) => [x.type, x.value])
  );
  const iz = (k: TextKey, i: number) => t(k).split("|")[i] ?? "";
  const mj = Number(p.month) - 1;
  const godina = o.year ? (o.year === "2-digit" ? p.year.slice(2) : p.year) : "";
  const crta = l === "ga" || l === "mt" ? "/" : ".";
  let s: string;
  if (o.month === "long" || o.month === "short") s = o.day ? `${p.day}${["is", "lb", "bs"].includes(l) ? "." : ""} ${iz("format.monate_datum", mj)} ${godina}` : `${iz("format.monate", mj)} ${godina}`;
  else s = [p.day, p.month, godina].filter(Boolean).join(crta) + (crta === "." && !godina ? "." : "");
  const w = o.weekday ? iz(o.weekday === "long" ? "format.tage_lang" : "format.tage_kurz", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].indexOf(p.weekday)) : "";
  return (w ? `${w}, ` : "") + s.trim();
}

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
// datum u nekim jezicima već završava točkom (hr „2027.“, bg „г.“) – na kraju rečenice samo jedna (isto u web/lib/texte.ts)
const ersetzen = (text: string, vars?: Vars) =>
  vars
    ? text.replace(/\{(\w+)\}(\.(?!\.))?/g, (m, k, tocka = "") => {
        if (!(k in vars)) return m;
        const v = String(vars[k] ?? "");
        return tocka && v.endsWith(".") ? v : v + tocka;
      })
    : text;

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

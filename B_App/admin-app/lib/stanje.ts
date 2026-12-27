// 16. 12. 2026: snimka teških brojanja za Inhalte › Izdanja (admin_stanje) – prijevod i razlikovne riječi po skupini i jeziku, Skretnica po jeziku.
// Broji se samo na gumb „Snimi stanje“ (admin_stanje_snimi_izvor / _weiche), stranica pokazuje snimku.

import { intlSprache } from "@web/lib/texte";

export type IzvorRed = {
  edition: string; fragen: number; fragen_text: number; antworten: number; antworten_text: number; duel: number; duel_text: number;
  grupe: number; grupe_text: number;
};
export type KurzStand = { odgovora: number; generirano: number; rucno: number; s_rijecima: number };
export type WeicheRed = { fragen: number; aussagen: number; verweis: number; nicht_dazu: number };

export type Snimka =
  | { vrsta: "izvor"; kljuc: string; sprache: string; podaci: { editionen: IzvorRed[]; kurz: KurzStand }; snimljeno: string }
  | { vrsta: "weiche"; kljuc: ""; sprache: string; podaci: WeicheRed; snimljeno: string };

export type Stanje = { snimke: Snimka[]; jezici: Record<string, string[]> }; // jezici: osnovni prvi, pa dodatni

export const snimkaKljuc = (s: Pick<Snimka, "vrsta" | "kljuc" | "sprache">) => `${s.vrsta}|${s.kljuc}|${s.sprache}`;

// 107-03 / 107-17: koliko je snimka stara („prije 3 dana“) – uz svaki datum snimke; starija od 6 h na „Danas“ osvježi se sama
export const SNIMKA_MAX_H = 6;
export function starost(iso: string): string {
  const min = Math.max(0, Math.round((Date.now() - Date.parse(iso)) / 60_000));
  const f = new Intl.RelativeTimeFormat(intlSprache(), { numeric: "auto" });
  return min < 60 ? f.format(-min, "minute") : min < 48 * 60 ? f.format(-Math.round(min / 60), "hour") : f.format(-Math.round(min / 1440), "day");
}
export const zastarjelo = (iso: string | null | undefined, sati = SNIMKA_MAX_H) => !iso || Date.now() - Date.parse(iso) > sati * 3_600_000;

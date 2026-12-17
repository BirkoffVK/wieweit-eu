// 16. 12. 2026: snimka teških brojanja za Inhalte › Izdanja (admin_stanje) – prijevod i razlikovne riječi po skupini i jeziku, Skretnica po jeziku.
// Broji se samo na gumb „Snimi stanje“ (admin_stanje_snimi_izvor / _weiche), stranica pokazuje snimku.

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

// Sprint 45-01b/b2: zajedničko za moderaciju (ručni pregled i KI-provjera) – tipovi iz admin_queue / admin_frage, nazivi stanja, KI-format.
import { fmtDatum, t, type TextKey } from "@web/lib/texte";

export type Art = "heute" | "dauerhaft" | "alias" | "falsch" | "pending";
export type Zeile = {
  id: number;
  daily_offer_id: number;
  spiel: string;
  game_date: string;
  question_id: string;
  richtung: "hin" | "rueck" | null;
  position: number | null;
  sample: string;
  varianten: string[] | null;
  status: Art;
  canonical: string | null;
  auto: boolean;
  decided_via: string | null;
  vorschlag: "alias" | "neu" | "heute" | "falsch" | null;
  vorschlag_antwort: string | null;
  vorschlag_sicher: boolean | null;
  vorschlag_grund: string | null;
  anzahl: number;
  spieler: number;
  preracun: number;
  first_entered_at: string;
};
export type Frage = { frage?: string; grenzen?: string; antworten?: string[]; fehler?: string };

export const STATUS: Record<Art, TextKey> = { pending: "admin.s_offen", heute: "admin.s_heute", dauerhaft: "admin.s_dauerhaft", alias: "admin.v_alias", falsch: "admin.v_falsch" };
export const VORSCHLAG: Record<string, TextKey> = { alias: "admin.v_alias", neu: "admin.v_neu", heute: "admin.s_heute", falsch: "admin.v_falsch" };
export const zeit = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" });
export const tag = (d: string) => fmtDatum(`${d}T12:00:00Z`, { weekday: "short", day: "2-digit", month: "2-digit" });

// Lige (public.spiele): glavna igra = Bundesliga, Regio lige s glavnom igrom (haupt). Odgovori Regio liga dolaze u isti red (admin_queue po glavnoj igri).
export type Liga = { id: string; name: string; regio: boolean; haupt: string };
type SpielZeile = { id: string; name: string; art: string; haupt: string | null };
export function ligenBauen(zeilen: SpielZeile[]): Liga[] {
  const marke = new Map(zeilen.filter((s) => s.art !== "regio").map((s) => [s.id, s.name]));
  return zeilen.map((s) => {
    const haupt = s.haupt ?? s.id;
    // „WieWeit? Regio Nord“ → „Regio Nord“ (ime glavne igre kao prefiks)
    const pre = marke.get(haupt) ?? "";
    const name = s.art === "regio" ? (pre && s.name.startsWith(pre) ? s.name.slice(pre.length).trim() : s.name) : t("liga.bundesliga");
    return { id: s.id, name, regio: s.art === "regio", haupt };
  });
}
export const ligaName = (ligen: Liga[], id: string) => ligen.find((l) => l.id === id)?.name ?? id;

// KI-format (03g, 45-01b2): paketi po ligi – Bundesliga 1–2 … 7–8 (Rückfahrt izbačen), svaka Regio liga jedan paket (6 pitanja);
// najviše 50 upisa po promptu (najprije s najviše igrača; odluka Kresimira 29. 11. 2026 – manji prompt, sigurniji odgovor).
// Odgovor KI-ja: „ID|art|Antwort|sicher|Grund“ (stari oblik s ja/nein na 5. mjestu se još prihvaća), ostali redci se preskaču.
export const LLM_MAX = 50;
// admin sam bira koliko upisa ide u jedan prompt (polje u KI-Prüfungu); LLM_GRENZE = najviše što admin_ki_paket vraća
export const LLM_MIN = 10;
export const LLM_GRENZE = 200;
export type Paket = { key: string; liga: Liga; von: number; bis: number };
export const paketeBauen = (ligen: Liga[]): Paket[] =>
  ligen.flatMap((l) => (l.regio ? [{ key: l.id, liga: l, von: 1, bis: 99 }] : [1, 3, 5, 7].map((v) => ({ key: `${l.id}|${v}`, liga: l, von: v, bis: v + 1 }))));
// redak paketa za prompt (admin_ki_paket, 45-P3)
export type KiZeile = { id: number; daily_offer_id: number; game_date: string; question_id: string; sample: string; varianten: string[] | null; spieler: number; anzahl: number };
export const paketFragen = (x: Paket) => (x.liga.regio ? t("admin.app_alle_fragen") : t("admin.app_fragen", { von: x.von, bis: x.bis }));
export const paketTitel = (x: Paket) => `${x.liga.name} · ${paketFragen(x)}`;

export function antwortLesen(text: string) {
  const out: { id: number; art: string; antwort: string; sicher: boolean; grund: string }[] = [];
  for (const roh of text.split(/\r?\n/)) {
    const z = roh.trim().replace(/^[-*•]\s*/, "");
    if (!/^(\d+)\s*\|/.test(z)) continue;
    const teil = z.split("|").map((s) => s.trim());
    const alt = teil.length >= 6 && /^(ja|nein|yes|no)$/i.test(teil[4] || "");
    out.push({ id: Number(teil[0]), art: (teil[1] || "").toLowerCase(), antwort: teil[2] || "", sicher: /^sicher/i.test(teil[3] || ""), grund: teil.slice(alt ? 5 : 4).join(" | ") });
  }
  return out;
}

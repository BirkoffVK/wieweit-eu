// Sprint 45-01b/b2: zajedničko za moderaciju (ručni pregled i KI-provjera) – tipovi iz admin_queue / admin_frage, nazivi stanja, KI-format.
import { fmtDatum, sprachNameIn, t, type TextKey } from "@web/lib/texte";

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
  sprache?: string; // 65-04b2: jezik upisa
};
// 65-04b2: pitanje i popis na jeziku upisa; liste = šifra (k) i naziv (n)
export type Eintrag = { k?: string; n: string };
export type Frage = { frage?: string; grenzen?: string; antworten?: string[]; liste?: Eintrag[]; sprache?: string; fehler?: string };

export const STATUS: Record<Art, TextKey> = { pending: "admin.s_offen", heute: "admin.s_heute", dauerhaft: "admin.s_dauerhaft", alias: "admin.v_alias", falsch: "admin.v_falsch" };
export const VORSCHLAG: Record<string, TextKey> = { alias: "admin.v_alias", neu: "admin.v_neu", heute: "admin.s_heute", falsch: "admin.v_falsch" };
export const zeit = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" });
export const tag = (d: string) => fmtDatum(`${d}T12:00:00Z`, { weekday: "short", day: "2-digit", month: "2-digit" });

// Lige (public.spiele): glavne igre (Sprint 60: Regio lige ukinute).
// 73-09 (odluka Kresimira 8. 12. 2026): jedna liga po jeziku i varijanti, bez imena („Bundesliga“) – prikazuje se jezik igre.
export type Liga = { id: string; name: string; haupt: string };
type SpielZeile = { id: string; name: string; art: string; haupt: string | null; sprache?: string | null };
// jezik igre: iz baze kad ga funkcija vraća; glavna igra „de“ = de-DE
export const spielSprache = (id: string, sprache?: string | null) => sprache || (id === "de" ? "de-DE" : id);
export const ligaAnzeige = (id: string, sprache?: string | null) => sprachNameIn(spielSprache(id, sprache));
export function ligenBauen(zeilen: SpielZeile[]): Liga[] {
  return zeilen.map((s) => ({ id: s.id, name: ligaAnzeige(s.id, s.sprache), haupt: s.haupt ?? s.id }));
}
export const ligaName = (ligen: Liga[], id: string) => ligen.find((l) => l.id === id)?.name ?? id;

// KI-format (03g, 45-01b2): paketi po igri – pitanja 1–2 … 7–8;
// najviše 50 upisa po promptu (najprije s najviše igrača; odluka Kresimira 29. 11. 2026 – manji prompt, sigurniji odgovor).
// Odgovor KI-ja: „ID|art|Antwort|sicher|Grund“ (stari oblik s ja/nein na 5. mjestu se još prihvaća), ostali redci se preskaču.
export const LLM_MAX = 50;
// admin sam bira koliko upisa ide u jedan prompt (polje u KI-Prüfungu); LLM_GRENZE = najviše što admin_ki_paket vraća
export const LLM_MIN = 10;
export const LLM_GRENZE = 200;
export type Paket = { key: string; liga: Liga; von: number; bis: number };
export const paketeBauen = (ligen: Liga[]): Paket[] =>
  ligen.flatMap((l) => [1, 3, 5, 7].map((v) => ({ key: `${l.id}|${v}`, liga: l, von: v, bis: v + 1 })));
// redak paketa za prompt (admin_ki_paket, 45-P3)
export type KiZeile = { id: number; daily_offer_id: number; game_date: string; question_id: string; sample: string; varianten: string[] | null; spieler: number; anzahl: number; sprache?: string };
// 72-10: vlastiti ključ – „admin.app_fragen“ je od 62-01 naziv kartice („Fragen“, bez brojeva) pa su sva 4 paketa bila „Pitanja“
export const paketFragen = (x: Paket) => t("admin.app_ki_paket_fragen", { von: x.von, bis: x.bis });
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

// Sprint 45-01d2: zajedničko za Betrieb › Partner (raspored, obrazac, izvještaji) – tipovi iz admin_partner / admin_partner_bericht i pomoćne funkcije.
// Pravila provodi baza (admin_partner_speichern, 37-09): ništa se ne briše, bez preklapanja, započet zakup se ne mijenja (osim imena, linka,
// kraja, dogovora i bilješke), zaključan zakup (kraj + 2 dana) se ne mijenja.
import { aktuelleSprache, fmtDatum, fmtZahl, t, textDa } from "@web/lib/texte";
import { ligaAnzeige } from "./antworten";

export type Buchung = {
  id: string;
  spiel: string;
  zielgruppe?: string | null; // 75-06d; od 77-06c uvijek null (zakup po igri)
  fahrzeug: string;
  name: string;
  url: string | null;
  von: string;
  bis: string;
  preis_woche: number | null;
  tkp: number | null;
  garantie: number | null;
  notiz: string | null;
  logo: string | null;
  logo_url: string | null;
  test: boolean;
  storniert: boolean;
  begonnen: boolean;
  abgeschlossen: string | null;
  archiv_ausblenden: boolean;
};
export type PartnerDaten = {
  heute: string;
  von: string;
  bis: string;
  wochen: string[]; // ponedjeljci prikazanih tjedana
  spiele: { id: string; name: string; sprache?: string | null }[];
  konfig: { tkp_standard?: number | null; fahrzeuge?: string[] } | null;
  buchungen: Buchung[];
  prognose_fahrt: { spiel: string; fahrzeug: string; anzeigen: number }[];
  prognose_start: { spiel: string; anzeigen: number }[];
  wochen_spieler: { woche: string; spieler: number }[] | null;
  geraet: { mobil: number; desktop: number } | null;
  stunden: number[];
};

export const FAHRZEUGE = ["zu_fuss", "fahrrad", "bus", "auto", "zug", "schnellzug", "flugzeug", "rakete"];
export const LOGO_MAX = 300 * 1024;
export const LOGO_TYPEN: Record<string, string> = { "image/png": "png", "image/svg+xml": "svg", "image/webp": "webp", "image/jpeg": "jpg" };

const mittag = (iso: string) => new Date(`${iso}T12:00:00Z`);
export const tagPlus = (iso: string, n: number) => {
  const d = mittag(iso);
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
};
export const montag = (iso: string) => tagPlus(iso, -((mittag(iso).getUTCDay() + 6) % 7));
// kalendarski tjedan (ISO): tjedan četvrtka
export function kw(iso: string): number {
  const do_ = tagPlus(iso, 3 - ((mittag(iso).getUTCDay() + 6) % 7));
  return 1 + Math.floor((mittag(do_).getTime() - mittag(`${do_.slice(0, 4)}-01-01`).getTime()) / 604_800_000);
}
export const tagText = (iso: string) => fmtDatum(mittag(iso), { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" });
export const tagKurz = (iso: string) => fmtDatum(mittag(iso), { day: "2-digit", month: "2-digit", timeZone: "UTC" });
export const wochenZahl = (b: { von: string; bis: string }) => Math.ceil((mittag(b.bis).getTime() - mittag(b.von).getTime() + 86_400_000) / 604_800_000);

export const zahl = (v: unknown, nachkomma = 0) => (v === null || v === undefined || v === "" ? "–" : fmtZahl(Number(v), { maximumFractionDigits: nachkomma, minimumFractionDigits: 0 }));
export const euro = (v: unknown) => (v === null || v === undefined || v === "" ? "–" : Number(v).toLocaleString(aktuelleSprache(), { style: "currency", currency: "EUR" }));
// tekst iz datoteke jezika po ključu iz baze; bez teksta – zamjena
const tOder = (key: string, ersatz: string) => (textDa(key) ? t(key) : ersatz);
// naziv vozila iz datoteke jezika (fahrzeug.<id>)
export const fahrzeugName = (id: string) => tOder(`fahrzeug.${id}`, id);
// 107-08: naziv igre (nacionalna = zemlja na jeziku admina, KO / IR = njihov naziv)
export const ligaName = (d: PartnerDaten | null, id: string) => ligaAnzeige(id, d?.spiele.find((x) => x.id === id)?.name);
export const fahrzeuge = (d: PartnerDaten | null) => (d?.konfig?.fahrzeuge?.length ? d.konfig.fahrzeuge : FAHRZEUGE);
// greška baze „partner:<kod>“ → tekst (admin.pa_fehler_<kod>)
export function fehlerText(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  const kod = /partner:(\w+)/.exec(m)?.[1];
  return kod ? tOder(`admin.pa_fehler_${kod}`, m) : m;
}
export function status(d: PartnerDaten, b: Buchung): string {
  if (b.storniert) return t("admin.pa_st_storniert");
  if (b.abgeschlossen) return t("admin.pa_st_abgeschlossen");
  if (b.von > d.heute) return t("admin.pa_st_geplant");
  if (b.bis < d.heute) return t("admin.pa_st_beendet");
  return t("admin.pa_st_laeuft");
}
// očekivani prikazi tjedno: u vožnji (po vozilu) + na naslovnici (po ligi)
export function prognose(d: PartnerDaten, spiel: string, fz: string) {
  const fahrt = Number(d.prognose_fahrt.find((x) => x.spiel === spiel && x.fahrzeug === fz)?.anzeigen || 0);
  const start = Number(d.prognose_start.find((x) => x.spiel === spiel)?.anzeigen || 0);
  return { fahrt, start, gesamt: fahrt + start };
}
export function vereinbarung(b: Buchung): string {
  const x: string[] = [];
  if (b.preis_woche != null) x.push(t("admin.pa_v_fest", { preis: euro(b.preis_woche) }));
  if (b.tkp != null) x.push(t("admin.pa_v_tkp", { tkp: euro(b.tkp) }));
  if (b.garantie != null) x.push(t("admin.pa_v_garantie", { n: zahl(b.garantie) }));
  return x.join(" · ") || "–";
}

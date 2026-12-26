import { startPfad } from "./liga";
import { aktuelleSprache, t } from "./texte";

// 23. 12. 2026 (Kresimir): pregled poveznice (naslov i opis ispod og.png) na jeziku na kojem igra pošiljatelj – Worker ga čita iz ?sprache=;
// igra se primatelju i dalje otvara na njegovu jeziku. Duel i liga vode na svoju stranicu, sve ostalo na kartu koju
// pošiljatelj igra (24. 12. 2026, Kresimir: /hr/ u adresi) – „/“ preusmjerava, a WhatsApp na računalu tada ne složi pregled.
export function mitSprache(url: string): string {
  return `${url}${url.includes("?") ? "&" : "?"}sprache=${encodeURIComponent(aktuelleSprache())}`;
}
export const startLink = () => mitSprache(`${window.location.origin}${startPfad()}`);
// Test 24. 11. 2026 (Kresimir): „Link schicken“ na iPhoneu nije radio. Na http (npr. http://192.168.…:3000) preglednik nema
// navigator.share ni navigator.clipboard (samo sigurna veza / https) – greška se tiho progutala i ništa se nije dogodilo.
// Sada: dijeljenje → ako ga nema ili ne uspije, kopiranje → ako nema clipboard API-ja, staro kopiranje preko skrivenog polja.
export type TeilenErgebnis = "geteilt" | "kopiert" | "abgebrochen" | "fehler";

export async function teilenOderKopieren(d: { title?: string; text: string; url?: string }): Promise<TeilenErgebnis> {
  const voll = d.url && !d.text.includes(d.url) ? `${d.text} ${d.url}` : d.text;
  if (typeof navigator !== "undefined" && typeof navigator.share === "function") {
    try {
      // 24. 12. 2026: poveznica koja je već u tekstu (pozivnica u ligu) ne šalje se još jednom – WhatsApp ju je dopisao drugi put
      await navigator.share(d.url && d.text.includes(d.url) ? { title: d.title, text: d.text } : d);
      return "geteilt";
    } catch (e) {
      if (e instanceof DOMException && e.name === "AbortError") return "abgebrochen";
      // inače (nije dopušteno, nema geste …) – kopirati
    }
  }
  return (await kopieren(voll)) ? "kopiert" : "fehler";
}

export async function kopieren(t: string): Promise<boolean> {
  try {
    if (typeof navigator !== "undefined" && navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(t);
      return true;
    }
  } catch {
    // dalje na staro kopiranje
  }
  try {
    const ta = document.createElement("textarea");
    ta.value = t;
    ta.setAttribute("readonly", "");
    Object.assign(ta.style, { position: "fixed", top: "0", left: "0", opacity: "0", fontSize: "16px" }); // 16 px: iOS ne zumira
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    ta.setSelectionRange(0, t.length);
    const ok = document.execCommand("copy");
    ta.remove();
    return ok;
  } catch {
    return false;
  }
}

/** Tekst za gumb/poruku nakon pokušaja; null = ništa ne mijenjati (podijeljeno ili odustao). */
export function teilenMeldung(r: TeilenErgebnis, kopiertText = t("teilen.link_kopiert")): string | null {
  if (r === "kopiert") return kopiertText;
  if (r === "fehler") return t("teilen.nicht_moeglich");
  return null;
}

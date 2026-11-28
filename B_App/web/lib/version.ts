// Sprint 40 (odluka Kresimira 27. 11. 2026): automatsko osvježavanje na novu verziju – bez service workera, bez teksta za igrača.
// Build upisuje oznaku u kod (NEXT_PUBLIC_VERSION, next.config.mjs) i u out/version.json. Igra provjerava pri povratku u prvi plan
// i svakih 15 min; nova verzija se učita tiho – pri povratku iz pozadine ili pri promjeni prikaza, i samo kad ništa nije u tijeku
// (blokade: useVersionSperre / versionSperre, polje s fokusom, otvoren dijalog). Najviše jedno osvježavanje po verziji (sessionStorage).
// Lokalni razvoj (npm run dev): isključeno.
import { useEffect } from "react";

const VERSION = process.env.NEXT_PUBLIC_VERSION ?? "";
const AKTIV = !!VERSION && process.env.NODE_ENV === "production";
const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";
const PRUEF_MS = 15 * 60 * 1000;
const KEY = "wieweit:version-geladen"; // verzija za koju je već jednom osvježeno (zaštita od petlje)

let neu: string | null = null; // oznaka nove verzije na serveru (kad je poznata)
const sperren = new Set<string | symbol>();

// stanje koje se ne smije prekinuti (vožnja, duel u igri, traženje protivnika, nespremljen unos …)
export function useVersionSperre(aktiv: boolean) {
  useEffect(() => {
    if (!aktiv) return;
    const s = Symbol();
    sperren.add(s);
    return () => {
      sperren.delete(s);
    };
  }, [aktiv]);
}
// isto izvan komponenti (npr. Paddle naplata)
export function versionSperre(name: string, an: boolean) {
  if (an) sperren.add(name);
  else sperren.delete(name);
}

function frei(): boolean {
  if (sperren.size > 0) return false;
  const el = document.activeElement as HTMLElement | null;
  if (el && (el.tagName === "TEXTAREA" || el.tagName === "SELECT" || el.isContentEditable)) return false;
  if (el instanceof HTMLInputElement && !["button", "submit", "checkbox", "radio", "range"].includes(el.type)) return false;
  // vidljiv dijalog (proslava, kartica igrača, potvrde …)
  const dialoge = document.querySelectorAll<HTMLElement>('[role="dialog"], [role="alertdialog"], [aria-modal="true"], dialog[open]');
  return ![...dialoge].some((d) => d.getClientRects().length > 0);
}

async function pruefen(): Promise<void> {
  if (!AKTIV || neu || document.visibilityState !== "visible") return;
  try {
    const r = await fetch(`${BASIS}/version.json?t=${Date.now()}`, { cache: "no-store" });
    if (!r.ok) return;
    const v = (await r.json())?.version;
    if (typeof v === "string" && v && v !== VERSION) neu = v;
  } catch {
    // slaba mreža – sljedeća provjera
  }
}

// učitaj novu verziju ako je poznata i ništa nije u tijeku; adresa (?ansicht=…, ?tag=…) ostaje
function neuLaden(): void {
  if (!neu || !frei()) return;
  try {
    if (sessionStorage.getItem(KEY) === neu) return;
    sessionStorage.setItem(KEY, neu);
  } catch {
    return; // bez sessionStoragea nema zaštite od petlje – ne osvježavati
  }
  window.location.reload();
}

// promjena prikaza (Spiel.tsx) – poziva se nakon što je adresa novog prikaza postavljena
export function versionBeiWechsel(): void {
  if (AKTIV) window.setTimeout(neuLaden, 0);
}

// jednom pri pokretanju igre: provjera pri povratku u prvi plan (pa osvježavanje) i svakih 15 min
let gestartet = false;
export function versionStarten(): void {
  if (!AKTIV || gestartet || typeof window === "undefined") return;
  gestartet = true;
  void pruefen();
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") void pruefen().then(neuLaden);
  });
  window.setInterval(() => void pruefen(), PRUEF_MS);
}

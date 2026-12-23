// Sprint 86-03 (Kresimir 12. 12. 2026, varijanta D): stanje za pozadinu igre – vožnja dana (trasa, prijeđeni km, kraj) i prekidač animacije.
// Partie javlja vožnju (pozadinaFahrt), Pozadina.tsx je crta; bez DOM-a osim localStorage / matchMedia.
import { useSyncExternalStore } from "react";
import type { PfadPunkt } from "./typen";

/** ids = kolodvori trase dana redom; km = prijeđeno od polazišta; fertig = vožnja gotova (tek tada se smije vidjeti cijela trasa i cilj);
 *  unterwegs = igrač odgovara na pitanja vožnje (13. 12., Kresimir: mala karta samo tada – nakon vožnje animacija je na glavnoj karti) */
// Sprint 102: pfad = točke trase (iz mreže dana) – pozadina više nema mrežu karte
export type PozadinaFahrt = { ids: string[]; pfad?: PfadPunkt[]; km: number; fertig: boolean; unterwegs: boolean } | null;

let FAHRT: PozadinaFahrt = null;
const SLUSATELJI = new Set<() => void>();
const javi = () => SLUSATELJI.forEach((f) => f());
const pretplata = (f: () => void) => {
  SLUSATELJI.add(f);
  return () => {
    SLUSATELJI.delete(f);
  };
};

export function pozadinaFahrt(f: PozadinaFahrt) {
  if (f && FAHRT && f.km === FAHRT.km && f.fertig === FAHRT.fertig && f.unterwegs === FAHRT.unterwegs && f.ids === FAHRT.ids && f.pfad === FAHRT.pfad) return;
  FAHRT = f;
  javi();
}
export const usePozadinaFahrt = () => useSyncExternalStore(pretplata, () => FAHRT, () => null);

// prekidač animacije (Putnik): točkica stalno kruži, pa je igrač mora moći ugasiti; sustav „manje kretanja“ uvijek gasi
const ANIM_KLJUC = "wieweit:animacija";
export function animacijaGesetzt(): boolean {
  try {
    return localStorage.getItem(ANIM_KLJUC) !== "0";
  } catch {
    return true;
  }
}
export function animacijaSetzen(an: boolean) {
  try {
    if (an) localStorage.removeItem(ANIM_KLJUC);
    else localStorage.setItem(ANIM_KLJUC, "0");
  } catch {}
  javi();
}
const manjeKretanja = () => typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
/** samo izbor igrača (prekidač u Putniku), bez postavke sustava */
export const useAnimacijaGesetzt = () => useSyncExternalStore(pretplata, animacijaGesetzt, () => true);
export const useAnimacija = () => useSyncExternalStore(pretplata, () => animacijaGesetzt() && !manjeKretanja(), () => false);

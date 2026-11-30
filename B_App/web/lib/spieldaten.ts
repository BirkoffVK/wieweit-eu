import { t, fmtZahl } from "./texte";
// Zajednički podaci igre i formatiranje brojeva – za Spiel i ostale prikaze.
// Sprint 12: podaci su podaci AKTIVNE lige (lib/liga.ts) – žive vrijednosti, čitati ih samo pri iscrtavanju ili u funkciji.
// Rückfahrt je izbačen iz igre (odluka Kresimira 20. 11. 2026); server ga i dalje poznaje (lib/fahrt.ts dijeli se sa serverom).
export { D, ST, FM, DE_KM2, KARTE, SPIEL_ID, REGIO, SPEICHER_PREFIX, LIGEN as SPIELE, startPfad } from "./liga";

export const kmText = (km: number) => t("einheit.km", { n: fmtZahl(Math.round(km)) });
export const km2Text = (a: number) => t("einheit.km2", { n: fmtZahl(Math.round(a)) });
export const prozText = (p: number) => t("allgemein.prozent", { n: Math.round(p) });

import { t, fmtZahl } from "./texte";
// Zajednički podaci igre i formatiranje brojeva – za Spiel i ostale prikaze.
// Sprint 12: podaci su podaci AKTIVNE lige (lib/liga.ts) – žive vrijednosti, čitati ih samo pri iscrtavanju ili u funkciji.
// Rückfahrt je izbačen iz igre (odluka Kresimira 20. 11. 2026); server ga i dalje poznaje (lib/fahrt.ts dijeli se sa serverom).
export { D, ST, FM, DE_KM2, KARTE, SPIEL_ID, SPEICHER_PREFIX, LIGEN as SPIELE, startPfad } from "./liga";

// 73-02: broj se ne odvaja od susjedne riječi pri prijelomu („46 km“, „Stufe 9“, „60 %“) – razmak oko broja postaje nerazdvojni
export const fest = (s: string) => s.replace(/ (?=\d)/g, " ").replace(/(\d) (?=\S)/g, "$1 ");
export const kmText = (km: number) => fest(t("einheit.km", { n: fmtZahl(Math.round(km)) }));
export const km2Text = (a: number) => fest(t("einheit.km2", { n: fmtZahl(Math.round(a)) }));
export const prozText = (p: number) => fest(t("allgemein.prozent", { n: Math.round(p) }));
// 72-05: osvojeni dio zemlje – svugdje isto zaokruživanje (jedna decimala), kao u Tagesbilanzu
export const landProzText = (p: number) => t("allgemein.prozent", { n: fmtZahl(p, { maximumFractionDigits: 1 }) });

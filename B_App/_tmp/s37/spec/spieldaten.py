DATEI="lib/spieldaten.ts"
IMPORT="t, fmtZahl"
R=[(6,'export const kmText = (km: number) => `${Math.round(km).toLocaleString("de-DE")} km`;','export const kmText = (km: number) => t("einheit.km", { n: fmtZahl(Math.round(km)) });'),
 (7,'export const km2Text = (a: number) => `${Math.round(a).toLocaleString("de-DE")} km²`;','export const km2Text = (a: number) => t("einheit.km2", { n: fmtZahl(Math.round(a)) });'),
 (8,'export const prozText = (p: number) => `${Math.round(p)} %`;','export const prozText = (p: number) => t("allgemein.prozent", { n: Math.round(p) });')]
K={"einheit.km2":"{n} km²"}

// Zajednički podaci igre (iz data/spiel.json) i formatiranje brojeva – za Spiel i ostale prikaze.
import daten from "@/data/spiel.json";
import type { Spieldaten } from "./typen";
import { stationMap } from "./netz";
import { feldMap } from "./felder";

export const D = daten as unknown as Spieldaten;
export const ST = stationMap(D.netz);
export const FM = feldMap(D.felder);
export const DE_KM2 = D.felder.reduce((s, f) => s + f.a, 0); // zbroj svih polja = 100 % Njemačke

export const kmText = (km: number) => `${Math.round(km).toLocaleString("de-DE")} km`;
export const km2Text = (a: number) => `${Math.round(a).toLocaleString("de-DE")} km²`;
export const prozText = (p: number) => `${Math.round(p)} %`;

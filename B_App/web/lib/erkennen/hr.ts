// 65-03b: modul prepoznavanja – hrvatski. Pravila: suedslawisch.ts (odluke Kresimira 6. 12. 2026).
import { ENDUNGEN_HR, suedslawisch } from "./suedslawisch.ts";

export const HR = suedslawisch("hr", { jat: true, endungen: ENDUNGEN_HR });

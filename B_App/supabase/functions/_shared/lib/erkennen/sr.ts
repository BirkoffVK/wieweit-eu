// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 65-03b: modul prepoznavanja – srpski (latinica i ćirilica). Pravila: suedslawisch.ts (odluke Kresimira 6. 12. 2026).
import { ENDUNGEN_HR, suedslawisch } from "./suedslawisch.ts";

export const SR = suedslawisch("sr", { jat: true, endungen: ENDUNGEN_HR });

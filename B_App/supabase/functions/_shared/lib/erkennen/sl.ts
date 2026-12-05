// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 65-03b: modul prepoznavanja – slovenski (bez jata). Pravila: suedslawisch.ts (odluke Kresimira 6. 12. 2026).
import { ENDUNGEN_SL, suedslawisch } from "./suedslawisch.ts";

export const SL = suedslawisch("sl", { jat: false, endungen: ENDUNGEN_SL });

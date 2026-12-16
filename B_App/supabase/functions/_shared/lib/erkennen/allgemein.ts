// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 65-03a: opći modul prepoznavanja – za jezik bez vlastitog modula (odluka Kresimira 6. 12. 2026):
// mala slova, bez dijakritike, interpunkcija → razmak, udvojena slova; bez članova, nastavaka i pravila zvuka.
// Jezgra i dalje oprašta tipfelere (udaljenost) i nudi „Meinst du?“.
import type { SprachModul } from "./modul.ts";

// slova koja Unicode ne rastavlja na osnovu + kvačicu
const SONDER: Record<string, string> = { ß: "ss", æ: "ae", œ: "oe", ø: "o", ł: "l", đ: "d", ħ: "h", ı: "i", þ: "th", ð: "d" };

function normalisieren(s: string): string {
  let t = s.toLowerCase().trim();
  t = t.replace(/[ßæœøłđħıþð]/g, (c) => SONDER[c]);
  t = t.normalize("NFD").replace(/[̀-ͯ]/g, "");
  t = t.replace(/[-–—_/.,;:!?'"„“”‚‘’«»()[\]{}&*]/g, " "); // + i # ostaju (C, C++, C#)
  t = t.replace(/[՝՛՞։·]/g, " "); // 92-05: armenska i grčka interpunkcija (zarez, naglasak, upitnik, točka; ano teleia)
  t = t.replace(/\s+/g, " ").trim();
  return t;
}

const leicht = (s: string) => normalisieren(s).replace(/ /g, "");
const skelett = (s: string) => leicht(s).replace(/(.)\1+/g, "$1"); // udvojena slova
const stamm = (sk: string) => sk;
const klang = () => "";

export const ALLGEMEIN: SprachModul = { id: "allgemein", normalisieren, leicht, skelett, stamm, klang };

// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// 65-03a (odluke Kresimira 5. i 6. 12. 2026): prepoznavanje = zajednička jezgra (lib/erkennen.ts) + modul po jeziku.
// Modul zna samo svoj jezik: članove, dijakritiku, „kostur“ (tipične zamjene), nastavke i zvuk. Jezgra ne zna nijedan jezik.
// Novi jezik = nova datoteka u lib/erkennen/ + zapis u MODULE (lib/erkennen.ts) + u DATEIEN (scripts/supabase-sync.mjs).

export type SprachModul = {
  id: string;
  /** ključ za točan zapis: mala slova, dijakritika, interpunkcija, bez članova */
  normalisieren: (s: string) => string;
  /** dijakritika u svim zapisima, bez razmaka (vrijedi i za kratke riječi) */
  leicht: (s: string) => string;
  /** „kostur“: tipične zamjene slova i udvojena slova */
  skelett: (s: string) => string;
  /** kostur bez nastavaka (množina, padeži) */
  stamm: (sk: string) => string;
  /** zvuk riječi za „Meinst du?“ ("" = jezik nema pravilo zvuka) */
  klang: (s: string) => string;
  /** 65-03b: kratke riječi (do 4 slova) smiju i kroz kostur i nastavke (hr reka = rijeka, Puli = Pula); tipfeleri i dalje samo od 5 slova */
  kurzVariante?: boolean;
  /** 65-03d: ključ moderacije (`normalized` – isti prijedlog, isto pravilo); bez njega normalisieren. Njemački ostaje normalisieren (ključevi u bazi). */
  schluessel?: (s: string) => string;
};

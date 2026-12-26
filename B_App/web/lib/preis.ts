// Sprint 105-01: pravila prikaza Paddleovih cijena, bez DOM-a – koriste ih igra (lib/abo.ts) i javni cjenik u Workeru (worker/src/recht.ts)
export type PreisArt = "monat" | "jahr" | "familie_monat" | "familie_jahr";
export const PLUS_STEUER = ["US", "CA"]; // Paddle tax_mode "location": ovdje porez dolazi povrh cijene, drugdje je uključen
export const OHNE_CENT = ["CLP", "JPY", "KRW", "VND"]; // valute bez decimala u Paddleu (Intl se razlikuje, npr. COP – zato popis)

// Izbornici po abecedi (Kresimir 15. 12. 2026: „jedino rješenje kada moram pronaći jedan pojam od 45“) – ključ = ono što se vidi na početku opcije.
export const abc = <T>(liste: readonly T[] | null | undefined, kljuc: (x: T) => string): T[] =>
  [...(liste ?? [])].sort((a, b) => kljuc(a).localeCompare(kljuc(b), undefined, { sensitivity: "base", numeric: true }));

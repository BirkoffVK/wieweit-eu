// Sprint 109 (28. 12. 2026): jedno učitavanje za sve istovremene zahtjeve istog izolata, bez zajedničkog obećanja (Promise).
// Cloudflare: obećanje pripada zahtjevu koji ga je stvorio. Kad taj zahtjev završi ili ga posjetitelj prekine, ostali koji ga čekaju čekaju
// bez kraja („This promise was created by a request that has since ended“) – stranica se nije otvorila. Zato ovdje ostali samo gledaju je li
// podatak stigao, a nakon najdužeg čekanja učitaju ga sami. NIKAD Promise u varijabli modula.
const RADI = new Map<string, number>();
let BROJ = 0;
const pauza = (ms: number) => new Promise<void>((ok) => setTimeout(ok, ms));

/** kljuc = što se učitava; gotovo() = podatak je već tu; posao() = učitavanje (sprema u varijablu modula). */
export async function jednom(kljuc: string, gotovo: () => boolean, posao: () => Promise<void>, najduze = 2500): Promise<void> {
  const kraj = Date.now() + najduze;
  while (!gotovo() && RADI.has(kljuc) && Date.now() < kraj) await pauza(40);
  if (gotovo()) return;
  const moj = ++BROJ;
  RADI.set(kljuc, moj);
  try {
    await posao();
  } finally {
    if (RADI.get(kljuc) === moj) RADI.delete(kljuc);
  }
}

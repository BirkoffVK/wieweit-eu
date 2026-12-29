// Sprint 64-03d (Kresimir 5. 12. 2026: „sav sadržaj mora moći biti na jeziku igrača“): naziv kolodvora (egzonim) i rečenica na jeziku sučelja
// ovog zahtjeva (kolačić wieweit_ui). Polja n (naziv) i tx (rečenica) u mjestima postaju getteri – svaka stranica koja čita O[id].n dobiva prijevod,
// bez prijevoda izvorni naziv / tekst. Pozdrav (g) ostaje izvoran.
// 78-00i: podaci iz baze (worker_daten_dio „jezik:<jezik>“, src/inhalt.ts; I se puni naknadno, po jeziku stranice); poziva se pri svakom novom učitavanju sadržaja (ne više jednom pri uvozu).
import { PSEUDO, uiJetzt } from "./texte";

type Prijevod = { n?: string; t?: string };

function pametno(o: Record<string, unknown>, id: string, I: Record<string, Record<string, Prijevod>>) {
  const jetzt = (): Prijevod | undefined => {
    const ui = uiJetzt();
    // 81-09: naše oznake (at, chd, chf …) dolaze pod oznakom sučelja (de-AT, fr-CH) – prvo puna oznaka, pa jezik (2 slova)
    return ui && ui !== PSEUDO ? (I[ui]?.[id] ?? I[ui.slice(0, 2)]?.[id]) : undefined;
  };
  const n0 = o.n;
  Object.defineProperty(o, "n", { get: () => jetzt()?.n ?? n0, enumerable: true, configurable: true });
  if ("tx" in o) {
    const t0 = o.tx;
    Object.defineProperty(o, "tx", { get: () => jetzt()?.t ?? t0, enumerable: true, configurable: true });
  }
}

/** Mjesta (id → { n, tx, … }) dobivaju gettere za naziv i rečenicu na jeziku zahtjeva. */
export function orteUebersetzbar(orte: object, I: Record<string, Record<string, Prijevod>>): void {
  for (const [id, o] of Object.entries(orte as Record<string, Record<string, unknown>>)) pametno(o, id, I);
}

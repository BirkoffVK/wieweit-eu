// Sprint 64-03d (Kresimir 5. 12. 2026: „sav sadržaj mora moći biti na jeziku igrača“): naziv kolodvora (egzonim) i rečenica na jeziku sučelja
// ovog zahtjeva (kolačić wieweit_ui). Podaci: daten.orteSprachen (vorbereiten.mjs iz web/public/daten/orte/<igra>_<jezik>.json – build iz baze).
// Polja n (naziv) i tx (rečenica) u daten.orte i daten.stationen postaju getteri – svaka stranica koja čita O[id].n dobiva prijevod,
// bez prijevoda izvorni naziv / tekst. Pozdrav (g) ostaje izvoran. Uvozi se jednom, u index.ts.
import daten from "./daten.json";
import { PSEUDO, uiJetzt } from "./texte";

type Prijevod = { n?: string; t?: string };
const I = (daten as unknown as { orteSprachen?: Record<string, Record<string, Prijevod>> }).orteSprachen ?? {};

function jetzt(id: string): Prijevod | undefined {
  const ui = uiJetzt();
  return ui && ui !== PSEUDO ? I[ui.slice(0, 2)]?.[id] : undefined;
}

function pametno(o: Record<string, unknown>, id: string) {
  const n0 = o.n;
  Object.defineProperty(o, "n", { get: () => jetzt(id)?.n ?? n0, enumerable: true, configurable: true });
  if ("tx" in o) {
    const t0 = o.tx;
    Object.defineProperty(o, "tx", { get: () => jetzt(id)?.t ?? t0, enumerable: true, configurable: true });
  }
}

if (Object.keys(I).length) {
  for (const [id, o] of Object.entries(daten.orte as unknown as Record<string, Record<string, unknown>>)) pametno(o, id);
  for (const [id, o] of Object.entries(daten.stationen as unknown as Record<string, Record<string, unknown>>)) pametno(o, id);
}

// Privremena procjena učestalosti iz ranga (odluka Kresimira 20. 11. 2026) – dok Wikipedija (npm run pageviews) ne prođe;
// zamjenjuje slučajne brojeve (pageviews-zufall). npm run pageviews kasnije te vrijednosti zamjenjuje mjerenjem.
// Za svako pitanje bez izmjerene posjećenosti (pv_quelle: wiki) upisuje pv_monat = 30 000 · 0,82^mjesto (najmanje 10)
// po redoslijedu od ChatGPT-a (šifra _001 = najčešći) i pv_quelle: rang. Uvoz (npm run import) to radi sam za nova
// pitanja; ova skripta je za postojeće datoteke.
//   npm run schaetzung                    ← glavna igra (content/katalog)
//   npm run schaetzung -- --regio nord    ← Regio (content/katalog-regio/nord)
//   npm run schaetzung -- --trocken       ← samo broj, ništa se ne zapisuje
import { alleFragen, lesenYaml, schreibenYaml, FRAGE_KOPF, schaetzen, REGIO } from "../lib/katalog.mjs";

const TROCKEN = process.argv.includes("--trocken");
let fragen = 0, antworten = 0, wiki = 0;
for (const p of alleFragen()) {
  const d = lesenYaml(p);
  if ((d.antworten ?? []).some((a) => a.pv_quelle === "wiki")) { wiki++; continue; }
  const n = schaetzen(d);
  if (!n) continue;
  fragen++;
  antworten += n;
  if (!TROCKEN) schreibenYaml(p, FRAGE_KOPF, d);
}
console.log(`${REGIO ? `regio ${REGIO}` : "glavna igra"}: procjena iz ranga u ${fragen} pitanja (${antworten} odgovora) · s Wikipedijom ostaje ${wiki} pitanja${TROCKEN ? " · --trocken, ništa nije zapisano" : ""}`);

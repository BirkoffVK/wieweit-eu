// PRIVREMENO (Kresimir, 20. 11. 2026): slučajna posjećenost dok prava (npm run pageviews) ne prođe – samo za test igre.
// Popunjava samo odgovore bez ikakve posjećenosti (pv_monat prazno, bez pv_quelle i pv_hinweis) i označava ih
// pv_quelle: zufall. Pravo povlačenje (npm run pageviews) te odgovore ponovno obrađuje i zamjenjuje stvarnim brojem;
// ako članak ne nađe, slučajni broj briše (ne postaje pv_excel).
// Broj nije potpuno slučajan: popisi od ChatGPT-a idu otprilike od najčešćeg prema rjeđem, pa je osnova po mjestu
// u popisu (30 000 · 0,82^mjesto) × slučajni faktor 0,5–2 – rijetkost tako izgleda kao prava.
//   npm run pageviews:zufall                 ← sve grupe
//   npm run pageviews:zufall -- --gruppe 07  ← jedna grupa (ili --untergruppe 07.01, --frage 07.01.01)
//   npm run pageviews:zufall -- --trocken    ← samo broj, ništa se ne zapisuje
import { alleFragen, lesenYaml, schreibenYaml, FRAGE_KOPF, argWert } from "../lib/katalog.mjs";
import path from "node:path";

const TROCKEN = process.argv.includes("--trocken");
const FILTER = argWert("--frage") ?? argWert("--untergruppe") ?? argWert("--gruppe") ?? "";
let seed = 20261120;
const rand = () => {
  seed = (seed * 1103515245 + 12345) >>> 0;
  return seed / 4294967296;
};
let fragen = 0, antworten = 0;
for (const p of alleFragen().filter((p) => path.basename(p, ".yaml").startsWith(FILTER))) {
  const d = lesenYaml(p);
  let n = 0;
  (d.antworten ?? []).forEach((a, i) => {
    if (a.pv_monat != null || a.pv_quelle || a.pv_hinweis) return;
    a.pv_monat = Math.max(10, Math.round(30000 * Math.pow(0.82, i) * Math.pow(2, rand() * 2 - 1)));
    a.pv_quelle = "zufall";
    n++;
  });
  if (!n) continue;
  fragen++;
  antworten += n;
  if (!TROCKEN) schreibenYaml(p, FRAGE_KOPF, d);
}
console.log(`pageviews:zufall: ${TROCKEN ? "--trocken, " : ""}${antworten} odgovora u ${fragen} pitanja dobilo slučajnu posjećenost (pv_quelle: zufall)`);

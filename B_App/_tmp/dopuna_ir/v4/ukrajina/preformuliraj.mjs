// 16. 12. 2026 (Kresimir „da, pripremi“): IR-V4 = Srednja Europa i Ukrajina – pitanja i granice koja nabrajaju samo PL/CZ/SK/HU
// dobivaju i Ukrajinu. Strojna pravila + ručne iznimke (RUCNO); izlaz prijedlog.json + prijedlog.txt (stari → novi) za pregled.
import fs from "node:fs";
const ULAZ = "../sonnet/ulaz";
const P = [
  [/w Polsce, Czechach, na Słowacji lub na Węgrzech/g, "w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie"],
  [/w Polsce, Czechach, na Słowacji i na Węgrzech/g, "w Polsce, Czechach, na Słowacji, na Węgrzech i na Ukrainie"],
  [/w Polsce, na Słowacji, na Węgrzech lub w Czechach/g, "w Polsce, na Słowacji, na Węgrzech, w Czechach lub na Ukrainie"],
  [/w Polsce, na Słowacji, w Czechach lub na Węgrzech/g, "w Polsce, na Słowacji, w Czechach, na Węgrzech lub na Ukrainie"],
  [/w Polsce, na Węgrzech, w Czechach lub na Słowacji/g, "w Polsce, na Węgrzech, w Czechach, na Słowacji lub na Ukrainie"],
  [/w Polsce, Czechach, na Słowacji lub Węgrzech/g, "w Polsce, Czechach, na Słowacji, Węgrzech lub na Ukrainie"],
  [/w Polsce, Czechach, na Słowacji albo na Węgrzech/g, "w Polsce, Czechach, na Słowacji, na Węgrzech albo na Ukrainie"],
  [/w Polsce, Czechach lub na Słowacji/g, "w Polsce, Czechach, na Słowacji lub na Ukrainie"],
  [/w Polsce, na Węgrzech, w Czechach lub na Słowacji/g, "w Polsce, na Węgrzech, w Czechach, na Słowacji lub na Ukrainie"],
  [/z Polski, Czech, Słowacji lub Węgier/g, "z Polski, Czech, Słowacji, Węgier lub Ukrainy"],
  [/z Polski, Czech, Słowacji, Węgier lub Czechosłowacji/g, "z Polski, Czech, Słowacji, Węgier, Ukrainy lub Czechosłowacji"],
  [/w barwach Polski, Czech, Słowacji, Węgier lub Czechosłowacji/g, "w barwach Polski, Czech, Słowacji, Węgier, Ukrainy lub Czechosłowacji"],
  [/reprezentacji Polski, Węgier, Czechosłowacji, Czech lub Słowacji/g, "reprezentacji Polski, Węgier, Czechosłowacji, Czech, Słowacji lub Ukrainy"],
  [/z Polską, Czechami, Słowacją lub Węgrami/g, "z Polską, Czechami, Słowacją, Węgrami lub Ukrainą"],
  [/Polski, Czech, Słowacji lub Węgier/g, "Polski, Czech, Słowacji, Węgier lub Ukrainy"],
  [/Polski, Węgier, Czech lub Słowacji/g, "Polski, Węgier, Czech, Słowacji lub Ukrainy"],
  [/dzisiejszej Polski, Czech, Słowacji lub Węgier/g, "dzisiejszej Polski, Czech, Słowacji, Węgier lub Ukrainy"],
  [/Polskę, Czechy, Słowację lub Węgry/g, "Polskę, Czechy, Słowację, Węgry lub Ukrainę"],
  [/spoza Polski, Czech, Słowacji i Węgier/g, "spoza Polski, Czech, Słowacji, Węgier i Ukrainy"],
  [/\(Polska, Czechy, Słowacja, Węgry\)/g, "(Polska, Czechy, Słowacja, Węgry, Ukraina)"],
  [/Grupy Wyszehradzkiej \(Polska, Czechy, Słowacja, Węgry, Ukraina\)/g, "regionu (Polska, Czechy, Słowacja, Węgry, Ukraina)"],
  [/krajach Grupy Wyszehradzkiej/g, "krajach regionu (Polska, Czechy, Słowacja, Węgry, Ukraina)"],
  [/krajów Grupy Wyszehradzkiej/g, "krajów regionu (Polska, Czechy, Słowacja, Węgry, Ukraina)"],
  [/w krajach V4/g, "w Europie Środkowej i na Ukrainie"],
  [/w regionie V4/g, "w Europie Środkowej i na Ukrainie"],
  [/krajach V4/g, "krajach regionu (Polska, Czechy, Słowacja, Węgry, Ukraina)"],
  [/kraju V4/g, "kraju regionu"],
  [/czterech krajów regionu/g, "pięciu krajów regionu"],
  [/czterech krajów/g, "pięciu krajów"],
  [/czterech państw/g, "pięciu państw"],
  [/tych czterech krajach/g, "tych pięciu krajach"],
  [/czterech lig krajowych/g, "pięciu lig krajowych"],
  [/dwa z czterech krajów regionu/g, "dwa z pięciu krajów regionu"],
  [/z czterech krajów/g, "z pięciu krajów"],
  [/z tych krajów; nie liczą się rzeki z jednego kraju/g, "z tych krajów; nie liczą się rzeki z jednego kraju"],
  [/na Słowacji, na Węgrzech albo w sąsiedniej Austrii/g, "na Słowacji, na Węgrzech, na Ukrainie albo w sąsiedniej Austrii"],
  [/języku polskim, czeskim, słowackim lub węgierskim/g, "języku polskim, czeskim, słowackim, węgierskim lub ukraińskim"],
  [/w języku czeskim, słowackim lub węgierskim/g, "w języku czeskim, słowackim, węgierskim lub ukraińskim"],
];
// ručno (cijeli novi tekst) – gdje pravila ne pogađaju smisao
const RUCNO = {
  "14.02.160": { grenzen: "Liczy się instrument o długiej tradycji w muzyce ludowej co najmniej jednego z pięciu krajów regionu (także bandura czy trembita z Ukrainy); nie liczą się instrumenty nowoczesne (np. gitara elektryczna, syntezator) ani instrumenty z innych regionów (np. bałałajka)." },
  "14.05.160": { grenzen: "Liczy się tylko kompozytor, nie dyrygent ani wykonawca; kompozytorzy urodzeni poza tym obszarem (np. na Białorusi, w Rumunii czy Austrii) się nie liczą." },
  "13.01.160": { grenzen: "Tylko tytuły z Polski, Czech, Słowacji, Węgier lub Ukrainy, nie z Niemiec, Austrii ani Szwajcarii." },
  "04.06.161": { grenzen: "Tylko kanały na terenie tych pięciu krajów; bez kanałów poza regionem." },
  "04.06.160": { grenzen: "Tylko rzeki płynące przez co najmniej dwa z tych pięciu krajów; nie liczą się rzeki z jednego kraju." },
  "23.03.160": { grenzen: "Tylko resorty rządów tych pięciu krajów; ten sam typ resortu w kilku krajach liczy się raz." },
};
const out = [];
for (const f of fs.readdirSync(ULAZ).sort()) {
  const s = fs.readFileSync(`${ULAZ}/${f}`, "utf8").split("\n");
  const code = f.replace(/\.txt$/, "");
  const frage = s[1].replace(/^Pitanje: /, "");
  const grenzen = s[2].replace(/^Što vrijedi: /, "");
  let nf = frage, ng = grenzen;
  for (const [a, b] of P) { nf = nf.replace(a, b); ng = ng.replace(a, b); }
  if (RUCNO[code]?.frage) nf = RUCNO[code].frage;
  if (RUCNO[code]?.grenzen) ng = RUCNO[code].grenzen;
  if (nf !== frage || ng !== grenzen) out.push({ code, frage, grenzen, nf, ng });
}
fs.writeFileSync("prijedlog.json", JSON.stringify(out, null, 1));
fs.writeFileSync("prijedlog.txt", out.map((x) => `## ${x.code}\n${x.nf !== x.frage ? `P: ${x.nf}\n` : ""}${x.ng !== x.grenzen ? `G: ${x.ng}\n` : ""}`).join(""));
console.log("promijenjeno", out.length);

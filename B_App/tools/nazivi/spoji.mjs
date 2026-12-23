// praznine + Wikidata → prijedlog naziva u pravom pismu; ostatak za agente
import fs from "node:fs";
const dir = process.argv[2];
const s = fs.readFileSync(dir + "/gap.json", "utf8");
const g = JSON.parse(s.slice(s.indexOf("{"))).rows[0].g;
const wd = JSON.parse(fs.readFileSync(dir + "/wikidata.json", "utf8"));
const PISMO = { bg: "cyr", mk: "cyr", ru: "cyr", uk: "cyr", el: "grc", ka: "geo", hy: "arm" };
const pismo = (t) => /[\u0400-\u04FF]/.test(t) ? "cyr" : /[\u0370-\u03FF]/.test(t) ? "grc" : /[\u10A0-\u10FF]/.test(t) ? "geo" : /[\u0530-\u058F]/.test(t) ? "arm" : "lat";
const nadjeno = [], ostatak = [];
for (const [karta, l, id, q, izvorni] of g) {
  const z = PISMO[l] ?? "lat";
  const lab = wd[q] ?? {};
  let n = lab[l];
  if (l === "sr") n = [lab["sr-latn"], lab["sr-el"], lab.sr].find((x) => x && pismo(x) === "lat");
  // Wikidata zna dodati pojašnjenje u zagradi ili zarez (npr. „Bar (grad)“) – naziv bez njega
  if (n) n = n.replace(/\s*\([^)]*\)\s*$/, "").trim();
  if (n && pismo(n) === z) nadjeno.push([karta, id, l, n]);
  else ostatak.push([karta, l, id, q, izvorni, lab.en ?? null]);
}
fs.writeFileSync(dir + "/wikidata_nazivi.json", JSON.stringify(nadjeno));
fs.writeFileSync(dir + "/ostatak.json", JSON.stringify(ostatak));
const po = {}; for (const x of ostatak) po[x[1]] = (po[x[1]] ?? 0) + 1;
console.log("Wikidata:", nadjeno.length, "ostatak:", ostatak.length, "razl. kolodvora u ostatku:", new Set(ostatak.map((x) => x[2])).size);
console.log(Object.entries(po).sort((a, b) => b[1] - a[1]).map(([k, v]) => k + ":" + v).join(" "));

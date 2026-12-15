// Provjera izlaza agenata (34 ključa, ista rezervirana mjesta kao de-DE) i SQL za ui_texte (qa 'import' kao ostali prijevodi).
const fs = require("fs"), path = require("path");
const D = __dirname;
const izvor = JSON.parse(fs.readFileSync(path.join(D, "izvor.json"), "utf8"));
const kljucevi = Object.keys(izvor);
const mjesta = (s) => (String(s).match(/\{\w+\}/g) || []).sort().join(",");
const redovi = [], greske = [];
for (const f of fs.readdirSync(path.join(D, "izlaz")).filter((x) => x.endsWith(".json")).sort()) {
  const jez = f.replace(".json", "");
  let o;
  try { o = JSON.parse(fs.readFileSync(path.join(D, "izlaz", f), "utf8")); } catch (e) { greske.push(`${jez}: JSON ${e.message}`); continue; }
  for (const k of kljucevi) {
    const v = o[k];
    if (typeof v !== "string" || !v.trim()) { greske.push(`${jez}: nema ${k}`); continue; }
    if (mjesta(v) !== mjesta(izvor[k]["de-DE"])) { greske.push(`${jez}: mjesta ${k} „${v}“`); continue; }
    redovi.push([k, jez, v.trim()]);
  }
  const visak = Object.keys(o).filter((k) => !kljucevi.includes(k));
  if (visak.length) greske.push(`${jez}: višak ${visak.join(",")}`);
}
const q = (s) => "$t$" + s + "$t$";
const sql = `-- 13. 12. 2026 (Kresimir: „idemo to napraviti, pusti agente“): prijevod 34 nova teksta sučelja (vodič, dobrodošlica, uvod u Lernen, tri vožnje,\n` +
  `-- ljestvica) na osnovne jezike sučelja – agenti (Sonnet, pretplata) + Claudeov pregled. Varijante (fr-CH, es-MX …) nasljeđuju osnovni jezik.\n` +
  `insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values\n` +
  redovi.map(([k, j, v]) => `(${q(k)}, ${q(j)}, 'spiel', to_jsonb(${q(v)}::text), 'import')`).join(",\n") +
  `\non conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;\n`;
fs.writeFileSync(path.join(D, "prijevod.sql"), sql);
console.log(`jezika ${new Set(redovi.map((r) => r[1])).size}, redaka ${redovi.length}, grešaka ${greske.length}`);
greske.forEach((g) => console.log("  " + g));

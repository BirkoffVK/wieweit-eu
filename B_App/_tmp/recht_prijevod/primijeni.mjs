// Unos nalaza provjere u prijevod.   Iz B_App: node _tmp/recht_prijevod/primijeni.mjs <jezik> [--bez 3,7,12] [--samo 1,2] [--proba]
// Čita nalazi/<jezik>.json (redni brojevi od 1). Prije prve izmjene sprema izvorni prijevod u v1/<jezik>/ (ništa se ne briše).
// Odluke (uneseno / preskočeno) zapisuje u nalazi/<jezik>.odluke.json – iz toga nastaje izvještaj.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const OVDJE = path.dirname(fileURLToPath(import.meta.url));
const IZVOR = path.resolve(OVDJE, "../../../A_Doku/AA_Strategija/Pravne-stranice");
const arg = process.argv.slice(2);
const jezik = arg[0];
const lista = (z) => { const i = arg.indexOf(z); return i < 0 ? null : new Set(arg[i + 1].split(",").map(Number)); };
const bez = lista("--bez") ?? new Set(), samo = lista("--samo"), proba = arg.includes("--proba");
const nalazi = JSON.parse(fs.readFileSync(path.join(OVDJE, "nalazi", `${jezik}.json`), "utf8").replace(/^\uFEFF/, ""));

const v1 = path.join(OVDJE, "v1", jezik);
if (!proba && !fs.existsSync(v1)) {
  fs.mkdirSync(v1, { recursive: true });
  for (const f of fs.readdirSync(path.join(IZVOR, jezik))) fs.copyFileSync(path.join(IZVOR, jezik, f), path.join(v1, f));
}
const dat = {};
const odluke = [];
nalazi.forEach((n, i) => {
  const br = i + 1;
  const uzmi = !bez.has(br) && (!samo || samo.has(br));
  let stanje = uzmi ? "uneseno" : "preskočeno";
  if (uzmi) {
    const p = path.join(IZVOR, jezik, n.file);
    if (!dat[n.file]) { const s = fs.readFileSync(p, "utf8"); dat[n.file] = { p, crlf: s.includes("\r\n"), redci: s.replace(/\r\n/g, "\n").split("\n") }; }
    const r = dat[n.file].redci[n.line - 1] ?? "";
    const k = n.old ? r.split(n.old).length - 1 : 0;
    if (k === 1) dat[n.file].redci[n.line - 1] = r.replace(n.old, () => n.new);
    else if (r.includes(n.new) && k === 0) stanje = "već uneseno";
    else { stanje = `NIJE UNESENO („old“ ${k}×)`; console.log(`! #${br} ${n.file}:${n.line} – „old“ se u retku nalazi ${k} puta`); }
  }
  odluke.push({ br, file: n.file, line: n.line, severity: n.severity, stanje, en: n.en, old: n.old, new: n.new, why: n.why });
});
if (!proba) {
  for (const d of Object.values(dat)) fs.writeFileSync(d.p, d.redci.join(d.crlf ? "\r\n" : "\n"));
  const po = path.join(OVDJE, "nalazi", `${jezik}.odluke.json`);
  // ponovljeno pokretanje: zadrži ranije „uneseno“
  let prije = [];
  if (fs.existsSync(po)) prije = JSON.parse(fs.readFileSync(po, "utf8"));
  for (const o of odluke) { const s = prije.find((x) => x.br === o.br); if (s && s.stanje === "uneseno" && o.stanje !== "uneseno") o.stanje = "uneseno"; }
  fs.writeFileSync(po, JSON.stringify(odluke, null, 1));
}
const broj = (s) => odluke.filter((o) => o.stanje === s).length;
console.log(`${jezik}: nalaza ${nalazi.length}, uneseno ${broj("uneseno")}, preskočeno ${broj("preskočeno")}, već uneseno ${broj("već uneseno")}, neuspjelo ${odluke.filter((o) => o.stanje.startsWith("NIJE")).length}${proba ? " (proba)" : ""}`);

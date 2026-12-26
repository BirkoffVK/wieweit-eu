// Provjera datoteke nalaza provjeravatelja: nalazi/<jezik>.json   (iz B_App: node _tmp/recht_prijevod/nalazi_provjeri.mjs <jezik>)
// Svaki nalaz mora imati file, line, severity, old, new, why; „old“ se mora nalaziti točno jednom u navedenom retku prijevoda.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const OVDJE = path.dirname(fileURLToPath(import.meta.url));
const IZVOR = path.resolve(OVDJE, "../../../A_Doku/AA_Strategija/Pravne-stranice");
const jezik = process.argv[2];
if (!jezik) throw new Error("jezik?");
const p = path.join(OVDJE, "nalazi", `${jezik}.json`);
let nalazi;
try { nalazi = JSON.parse(fs.readFileSync(p, "utf8").replace(/^\uFEFF/, "")); } catch (e) { console.log("ERROR: not valid JSON: " + e.message); process.exit(1); }
if (!Array.isArray(nalazi)) { console.log("ERROR: top level must be an array"); process.exit(1); }
const redci = {};
let gr = 0;
const po = {};
nalazi.forEach((n, i) => {
  const gdje = `#${i + 1} ${n.file}:${n.line}`;
  for (const k of ["file", "line", "severity", "old", "new", "why"]) if (n[k] === undefined || n[k] === "") { console.log(`ERROR ${gdje}: missing "${k}"`); gr++; }
  if (!["WRONG", "DOUBTFUL", "TERM", "STYLE"].includes(n.severity)) { console.log(`ERROR ${gdje}: severity "${n.severity}"`); gr++; }
  po[n.severity] = (po[n.severity] ?? 0) + 1;
  const f = path.join(IZVOR, jezik, String(n.file));
  if (!fs.existsSync(f)) { console.log(`ERROR ${gdje}: no such file`); gr++; return; }
  redci[n.file] ??= fs.readFileSync(f, "utf8").replace(/\r\n/g, "\n").split("\n");
  const r = redci[n.file][n.line - 1];
  if (r === undefined) { console.log(`ERROR ${gdje}: no such line`); gr++; return; }
  const k = typeof n.old === "string" && n.old ? r.split(n.old).length - 1 : 0;
  if (k !== 1) { console.log(`ERROR ${gdje}: "old" occurs ${k} times in that line (must be exactly 1)`); gr++; }
  if (n.old === n.new) { console.log(`ERROR ${gdje}: "old" and "new" are identical`); gr++; }
});
console.log(`${jezik}: ${nalazi.length} findings ${JSON.stringify(po)}, errors ${gr}`);
process.exitCode = gr ? 1 : 0;

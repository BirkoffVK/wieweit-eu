// Sažet ispis nalaza za pregled.   Iz B_App: node _tmp/recht_prijevod/nalazi_ispis.mjs <jezik> [WRONG,DOUBTFUL,TERM,STYLE]
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const OVDJE = path.dirname(fileURLToPath(import.meta.url));
const [jezik, filt] = process.argv.slice(2);
const n = JSON.parse(fs.readFileSync(path.join(OVDJE, "nalazi", `${jezik}.json`), "utf8").replace(/^\uFEFF/, ""));
const f = filt ? new Set(filt.split(",")) : null;
const kr = (s, d) => (String(s ?? "").length > d ? String(s).slice(0, d) + "…" : String(s ?? ""));
n.forEach((x, i) => {
  if (f && !f.has(x.severity)) return;
  console.log(`#${i + 1} ${x.severity} ${String(x.file).slice(0, 2)}:${x.line} | EN: ${kr(x.en, 110)}\n   - ${kr(x.old, 150)}\n   + ${kr(x.new, 150)}\n   ? ${kr(x.why, 260)}`);
});
console.log(`${jezik}: ${n.length}`);

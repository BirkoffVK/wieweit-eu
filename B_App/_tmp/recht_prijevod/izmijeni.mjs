// Moja izmjena prijedloga provjeravatelja prije unosa.  Iz B_App: node _tmp/recht_prijevod/izmijeni.mjs <jezik> <br> "<novi new>" ["<novi old>"]
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const OVDJE = path.dirname(fileURLToPath(import.meta.url));
const [jezik, br, novo, staro] = process.argv.slice(2);
const p = path.join(OVDJE, "nalazi", `${jezik}.json`);
const n = JSON.parse(fs.readFileSync(p, "utf8").replace(/^\uFEFF/, ""));
const x = n[Number(br) - 1];
x.prijedlog_provjere = x.prijedlog_provjere ?? x.new;
x.new = novo;
if (staro) x.old = staro;
fs.writeFileSync(p, JSON.stringify(n, null, 1));
console.log(`${jezik} #${br}: new = ${novo}`);

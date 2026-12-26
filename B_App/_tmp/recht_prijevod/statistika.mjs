// Zbroj nalaza provjere po jeziku.  Iz B_App: node _tmp/recht_prijevod/statistika.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const OVDJE = path.dirname(fileURLToPath(import.meta.url));
const dir = path.join(OVDJE, "nalazi");
const jezici = fs.readdirSync(dir).filter((f) => f.endsWith(".json") && !f.endsWith(".odluke.json")).map((f) => f.replace(".json", "")).sort();
let uk = { n: 0, W: 0, D: 0, T: 0, S: 0, un: 0, pr: 0, moje: 0 };
for (const j of jezici) {
  const n = JSON.parse(fs.readFileSync(path.join(dir, j + ".json"), "utf8").replace(/^\uFEFF/, ""));
  const b = (s) => n.filter((x) => x.severity === s).length;
  const po = path.join(dir, j + ".odluke.json");
  let un = "-", pr = "-", moje = n.filter((x) => x.prijedlog_provjere).length;
  if (fs.existsSync(po)) {
    const o = JSON.parse(fs.readFileSync(po, "utf8"));
    const lista = Array.isArray(o) ? o : o.odluke ?? o.nalazi ?? [];
    un = lista.filter((x) => /unesen/i.test(x.stanje ?? "")).length;
    pr = lista.filter((x) => /preskoc|preskoč/i.test(x.stanje ?? "")).length;
  }
  console.log(`| ${j} | ${n.length} | ${b("WRONG")} | ${b("DOUBTFUL")} | ${b("TERM")} | ${b("STYLE")} | ${un} | ${pr} | ${moje} |`);
  if (j !== "de" && j !== "hr") { uk.n += n.length; uk.W += b("WRONG"); uk.D += b("DOUBTFUL"); uk.T += b("TERM"); uk.S += b("STYLE"); uk.un += +un || 0; uk.pr += +pr || 0; uk.moje += moje; }
}
console.log(`| ukupno (bez de, hr) | ${uk.n} | ${uk.W} | ${uk.D} | ${uk.T} | ${uk.S} | ${uk.un} | ${uk.pr} | ${uk.moje} |`);

// web/.env.local + okolina (okolina ima prednost) – za skripte builda (texte-sync, texte-pruefen). 78-00l: izdvojeno iz spiele.mjs (arhivirano).
import fs from "node:fs";
import path from "node:path";

export function envLokal(WEB) {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p))
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  return { ...env, ...process.env };
}

// Build za objavu (Sprint 12, odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige).
// JEDAN build: glavna igra na /de/ (Sprint 60: Regio lige ukinute), podaci igara u out/daten/ (build-data → public/daten/). Worker (worker/wrangler.jsonc → assets ../web/out) poslužuje sve iz web/out/.
//   npm run build:alle   ← isto kao npm run build (ostaje radi navike i uputa)
import { spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const opt = { stdio: "inherit", shell: process.platform === "win32", cwd: WEB };
for (const [cmd, args] of [["node", ["scripts/texte-sync.mjs"]], ["node", ["scripts/build-data.mjs"]], ["npx", ["next", "build"]], ["node", ["scripts/next-segmente.mjs", "out"]]]) { // 72-08: next-segmente – nazivi s točkama za predučitavanje // 65-00a: tekstovi iz baze
  const r = spawnSync(cmd, args, opt);
  if (r.status !== 0) process.exit(r.status ?? 1);
}
console.log("\nbuild:alle: gotovo – web/out/ (glavna igra + out/daten/)");

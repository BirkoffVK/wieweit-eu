// Build za objavu (Sprint 12, odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige).
// Do Sprinta 12 svaka Regio igra se gradila zasebno (basePath /de/regio/<ime>); sada je to JEDAN build:
// glavna igra na /, Regio lige kao ulazne stranice /de/regio/<ime>/ (app/de/regio/[regio]) iste igre, podaci liga u
// out/daten/ (build-data → public/daten/). Worker (worker/wrangler.jsonc → assets ../web/out) poslužuje sve iz web/out/.
//   npm run build:alle   ← isto kao npm run build (ostaje radi navike i uputa)
import { spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const opt = { stdio: "inherit", shell: process.platform === "win32", cwd: WEB };
for (const [cmd, args] of [["node", ["scripts/build-data.mjs"]], ["npx", ["next", "build"]]]) {
  const r = spawnSync(cmd, args, opt);
  if (r.status !== 0) process.exit(r.status ?? 1);
}
console.log("\nbuild:alle: gotovo – web/out/ (glavna igra + Regio ulazne stranice + out/daten/)");

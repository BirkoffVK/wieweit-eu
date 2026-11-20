// Sprint 10b → Sprint 12: Regio lige su sada u istoj igri (izbornik liga gore, odluka Kresimira 20. 11. 2026).
// `npm run regio -- nord mobil` zato samo pokreće `npm run mobil` – ligu odabereš u igri ili otvoriš
// http://localhost:3000/de/regio/nord/ (radi i za build: `npm run regio -- nord build` = `npm run build`).
import { spawnSync } from "node:child_process";

const [kurz, skripta = "mobil", ...rest] = process.argv.slice(2);
console.log(`Sprint 12: ligu biraš u igri${kurz && kurz !== "de" ? ` (ili /de/regio/${kurz}/)` : ""} → npm run ${skripta}`);
const r = spawnSync("npm", ["run", skripta, ...(rest.length ? ["--", ...rest] : [])], {
  stdio: "inherit",
  shell: process.platform === "win32",
});
process.exit(r.status ?? 1);

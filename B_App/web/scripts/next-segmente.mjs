// 72-08 (8. 12. 2026): Next 16 statični export sprema podatke za predučitavanje stranice u podmape
// (`inhalte/antworten/__next.inhalte/antworten/__PAGE__.txt`), a preglednik ih traži kao jednu datoteku s točkama
// (`inhalte/antworten/__next.inhalte.antworten.__PAGE__.txt`) → 404 pri svakom predučitavanju i spor prijelaz među stranicama.
// Skripta nakon builda uz svaku takvu datoteku napiše kopiju pod nazivom s točkama (podmape ostaju).
// Pokretanje: `node ../web/scripts/next-segmente.mjs out` (admin-app) / `node scripts/next-segmente.mjs out` (web) – postbuild.
import fs from "node:fs";
import path from "node:path";

const OUT = path.resolve(process.argv[2] ?? "out");
if (!fs.existsSync(OUT)) {
  console.warn(`next-segmente: nema mape ${OUT} – preskačem`);
  process.exit(0);
}

let n = 0;
function datoteke(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const p = path.join(dir, e.name);
    return e.isDirectory() ? datoteke(p) : [p];
  });
}
function gehen(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!e.isDirectory() || e.name === "_next") continue;
    const p = path.join(dir, e.name);
    if (e.name.startsWith("__next.")) {
      // sve datoteke ispod `__next.X/…` → `__next.X.<put s točkama>` u istoj mapi kao `__next.X`
      for (const f of datoteke(p)) {
        const rel = path.relative(p, f).split(path.sep).join(".");
        const ziel = path.join(dir, `${e.name}.${rel}`);
        fs.copyFileSync(f, ziel);
        n++;
      }
    } else gehen(p);
  }
}
gehen(OUT);
console.log(`next-segmente: ${n} datoteka za predučitavanje dodano pod nazivom s točkama`);

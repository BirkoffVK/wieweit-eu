// Kopira zajedničku logiku igre na server (Sprint 02b): lib/*.ts → supabase/functions/_shared/lib/ i
// statične podatke (pravila, mreža, površine polja) svake igre → supabase/functions/_shared/spieldaten.ts (iz data/spiele/*.json).
// Edge Functions (Deno) traže nastavak .ts u importima, pa se relativni importi prepisuju.
// Pokretanje: `npm run data` pa `npm run supabase:sync` – prije svakog `npx supabase functions deploy`.
// Kopije se NE uređuju ručno: izvor istine je web/lib/.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const ZIEL = path.resolve(WEB, "../supabase/functions/_shared");
const DATEIEN = ["typen.ts", "erkennen.ts", "netz.ts", "felder.ts", "fahrt.ts", "trassen.ts", "testdaten.ts"]; // 61-03b: generator trasa; 61-06: testni podaci
const KOPF = "// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.\n";

fs.mkdirSync(path.join(ZIEL, "lib"), { recursive: true });
for (const f of DATEIEN) {
  let s = fs.readFileSync(path.join(WEB, "lib", f), "utf8");
  if (/from\s+["']@\//.test(s)) throw new Error(`lib/${f}: import preko @/ ne radi na serveru – koristi relativni put`);
  s = s.replace(/(from\s+["'])(\.\.?\/[^"']+?)(["'])/g, (m, a, p, b) => (p.endsWith(".ts") ? m : `${a}${p}.ts${b}`));
  fs.writeFileSync(path.join(ZIEL, "lib", f), KOPF + s);
}

// Sprint 10b: podaci SVAKE igre iz data/spiele/<id>.json – build-data ih uvijek gradi sve
const dir = path.join(WEB, "data", "spiele");
if (!fs.existsSync(path.join(dir, "de.json"))) throw new Error("nema data/spiele/de.json – najprije 'npm run data'");
const daten = {};
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith(".json")).sort()) {
  const D = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
  daten[path.basename(f, ".json")] = { regeln: D.regeln, netz: D.netz, felder: D.felder.map((x) => ({ id: x.id, a: x.a })) };
}
fs.writeFileSync(
  path.join(ZIEL, "spieldaten.ts"),
  KOPF.replace("web/lib/", "web/data/spiele/*.json") +
    "// Pravila, mreža i površine polja po izdanju igre (de …) za izračun na serveru (dani i odgovori su u bazi).\n" +
    `export const SPIELDATEN = ${JSON.stringify(daten)};\n`
);
console.log(
  `supabase:sync: ${DATEIEN.length} datoteka → supabase/functions/_shared/lib, spieldaten.ts (` +
    Object.entries(daten).map(([id, d]) => `${id}: ${d.netz.orte.length} stanica`).join(", ") + ")"
);

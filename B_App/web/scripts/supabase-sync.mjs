// Kopira zajedničku logiku igre na server (Sprint 02b): lib/*.ts → supabase/functions/_shared/lib/ i
// statične podatke (pravila, mreža, površine polja) → supabase/functions/_shared/spieldaten.ts (iz data/spiel-voll.json).
// Edge Functions (Deno) traže nastavak .ts u importima, pa se relativni importi prepisuju.
// Pokretanje: `npm run data` pa `npm run supabase:sync` – prije svakog `npx supabase functions deploy`.
// Kopije se NE uređuju ručno: izvor istine je web/lib/.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const ZIEL = path.resolve(WEB, "../supabase/functions/_shared");
const DATEIEN = ["typen.ts", "erkennen.ts", "netz.ts", "felder.ts", "fahrt.ts"];
const KOPF = "// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.\n";

fs.mkdirSync(path.join(ZIEL, "lib"), { recursive: true });
for (const f of DATEIEN) {
  let s = fs.readFileSync(path.join(WEB, "lib", f), "utf8");
  if (/from\s+["']@\//.test(s)) throw new Error(`lib/${f}: import preko @/ ne radi na serveru – koristi relativni put`);
  s = s.replace(/(from\s+["'])(\.\.?\/[^"']+?)(["'])/g, (m, a, p, b) => (p.endsWith(".ts") ? m : `${a}${p}.ts${b}`));
  fs.writeFileSync(path.join(ZIEL, "lib", f), KOPF + s);
}

const spielPfad = path.join(WEB, "data", "spiel-voll.json");
if (!fs.existsSync(spielPfad)) throw new Error("nema data/spiel-voll.json – najprije 'npm run data'");
const D = JSON.parse(fs.readFileSync(spielPfad, "utf8"));
const daten = {
  regeln: D.regeln,
  netz: D.netz,
  felder: D.felder.map((f) => ({ id: f.id, a: f.a })),
};
fs.writeFileSync(
  path.join(ZIEL, "spieldaten.ts"),
  KOPF.replace("web/lib/", "web/data/spiel-voll.json") +
    "// Pravila, mreža i površine polja za izračun na serveru (dani i odgovori su u bazi).\n" +
    `export const SPIELDATEN = ${JSON.stringify(daten)};\n`
);
console.log(`supabase:sync: ${DATEIEN.length} datoteka → supabase/functions/_shared/lib, spieldaten.ts (${daten.netz.orte.length} stanica, ${daten.felder.length} polja)`);

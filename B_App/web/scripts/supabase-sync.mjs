// Kopira zajedničku logiku igre na server (Sprint 02b): lib/*.ts → supabase/functions/_shared/lib/ i
// 78-00g: podaci igara se više ne kopiraju – Edge ih čita iz baze (karta_geometrie, spiel_regeln).
// Edge Functions (Deno) traže nastavak .ts u importima, pa se relativni importi prepisuju.
// Pokretanje: `npm run supabase:sync` – prije svakog `npx supabase functions deploy` (78-00h3: `npm run data` ukinut).
// Kopije se NE uređuju ručno: izvor istine je web/lib/.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const ZIEL = path.resolve(WEB, "../supabase/functions/_shared");
const DATEIEN = ["typen.ts", "erkennen.ts", "erkennen/modul.ts", "erkennen/de.ts", "erkennen/allgemein.ts", "erkennen/suedslawisch.ts", "erkennen/hr.ts", "erkennen/sr.ts", "erkennen/bs.ts", "erkennen/sl.ts", "erkennen/en.ts", "erkennen/funktionswoerter.ts", "erkennen/pismo.ts", "erkennen/endungen.ts", "netz.ts", "felder.ts", "fahrt.ts", "trassen.ts", "testdaten.ts", "karta.ts"]; // 61-03b: generator trasa; 61-06: testni podaci; 65-03a: moduli prepoznavanja po jeziku; 92-02: članovi i veznici; 92-03: pismo; 92-04: nastavci; 78-00f: geometrija karte
const KOPF = "// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.\n";

for (const f of DATEIEN) {
  fs.mkdirSync(path.dirname(path.join(ZIEL, "lib", f)), { recursive: true });
  let s = fs.readFileSync(path.join(WEB, "lib", f), "utf8");
  if (/from\s+["']@\//.test(s)) throw new Error(`lib/${f}: import preko @/ ne radi na serveru – koristi relativni put`);
  s = s.replace(/(from\s+["'])(\.\.?\/[^"']+?)(["'])/g, (m, a, p, b) => (p.endsWith(".ts") ? m : `${a}${p}.ts${b}`));
  fs.writeFileSync(path.join(ZIEL, "lib", f), KOPF + s);
}

// 78-00g (sadržaj bez builda): podaci igara (mreža, polja) više se ne ugrađuju u Edge – Edge ih čita iz baze (karta_geometrie)
console.log(`supabase:sync: ${DATEIEN.length} datoteka → supabase/functions/_shared/lib`);

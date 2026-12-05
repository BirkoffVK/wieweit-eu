// Sprint 64-04a: prvo punjenje slika kolodvora u Supabase Storage (bucket 'bahnhof') – iz web/public/bahnhof/<id>.jpg za sve kolodvore
// koji u bazi imaju bild_datei (netz_orte, SQL 64-04a). Nakon toga slike žive samo u Storageu; nove slike dodaje admin (Inhalte › Netz).
// Ponovno pokretanje je bezopasno: slika koja već postoji u Storageu se preskače.
//
// Pokretanje (Kresimir, iz B_App/web):
//   npm run supabase:bahnhof -- --trocken     ← samo pregled
//   npm run supabase:bahnhof
// Potrebno u .env.local: NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { envLokal } from "./spiele.mjs";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const BILDER = path.join(WEB, "public", "bahnhof");
const TROCKEN = process.argv.includes("--trocken");
const env = envLokal(WEB);
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");
const kopf = { apikey: KEY, Authorization: `Bearer ${KEY}` };

const r = await fetch(`${URL_}/rest/v1/netz_orte?select=spiel,id,bild_datei&bild_datei=not.is.null`, { headers: kopf });
if (!r.ok) throw new Error(`netz_orte: ${r.status} ${await r.text()} – je li izveden SQL 64-04a?`);
const orte = await r.json();
const fehlen = orte.filter((o) => !fs.existsSync(path.join(BILDER, o.bild_datei)));
console.log(`supabase:bahnhof: ${orte.length} kolodvora sa slikom u bazi, ${fehlen.length} bez datoteke u web/public/bahnhof/`);
for (const o of fehlen) console.log(`  nema datoteke: ${o.bild_datei}`);
if (TROCKEN) process.exit(0);

let neu = 0;
let schon = 0;
for (const o of orte) {
  const p = path.join(BILDER, o.bild_datei);
  if (!fs.existsSync(p)) continue;
  const typ = o.bild_datei.endsWith(".png") ? "image/png" : o.bild_datei.endsWith(".webp") ? "image/webp" : "image/jpeg";
  const up = await fetch(`${URL_}/storage/v1/object/bahnhof/${encodeURIComponent(o.bild_datei)}`, {
    method: "POST",
    headers: { ...kopf, "Content-Type": typ, "x-upsert": "false", "Cache-Control": "max-age=31536000" },
    body: fs.readFileSync(p),
  });
  if (up.ok) neu++;
  else {
    const t = await up.text();
    if (up.status === 409 || /exists|Duplicate/i.test(t)) schon++;
    else throw new Error(`${o.bild_datei}: ${up.status} ${t}`);
  }
}
console.log(`supabase:bahnhof: ${neu} slika poslano, ${schon} već postoji u Storageu`);

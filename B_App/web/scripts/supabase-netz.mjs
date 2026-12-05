// Sprint 61-03b (odluke Kresimira 4. 12. 2026): prvo punjenje mreže pruga u bazu (netz_orte, netz_kanten) iz content/routen.
// Nakon toga generator trasa radi iz admina (Inhalte › Bestand › Generator → Edge Function fahrt, radnja „trassen“).
// Ponovno pokretanje je bezopasno (upsert po igri i šifri); veze kojih više nema u datotekama se brišu.
// 64-02: od tada je izvor baza (build, Worker i Edge čitaju netz_orte / netz_kanten) – ova skripta služi samo za PRVO punjenje nove karte.
//
// Pokretanje (Kresimir, iz B_App/web):
//   npm run supabase:netz -- --trocken     ← samo pregled
//   npm run supabase:netz                  ← glavna igra de;  --spiel <igra> za drugu
// Potrebno u .env.local: NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spielId, spielKonfig } from "./spiele.mjs";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const CONTENT = path.resolve(WEB, "../content");
const TROCKEN = process.argv.includes("--trocken");
const SPIEL = spielId(CONTENT);
const S = spielKonfig(CONTENT, SPIEL);
// prirodna mjesta smiju biti Von / cilj samo iznimno (kao dosad u plan.mjs)
const NATUR_ENDPUNKT = new Set(["sylt", "ruegen", "zugspitze", "lindau", "berchtesgaden"]);

const orte = S.orte.map((o, i) => ({
  spiel: SPIEL,
  id: o.id,
  name: o.name,
  typ: o.typ,
  lat: o.lat,
  lon: o.lon,
  land: o.land ?? null, // 64-02a: i podaci za stranice kolodvora i redoslijed (boje polja)
  einwohner_tsd: o.einwohner_tsd ?? null,
  wikipedia: o.wikipedia ?? null,
  reihenfolge: i + 1,
  endpunkt: o.typ !== "natur" || NATUR_ENDPUNKT.has(o.id),
  aktiv: true,
}));
const kanten = S.kanten.map(([a, b, km]) => ({ spiel: SPIEL, a, b, km }));
console.log(`supabase:netz: ${SPIEL} – ${orte.length} kolodvora (${orte.filter((o) => o.endpunkt).length} smije biti Von/cilj), ${kanten.length} veza`);
if (TROCKEN) process.exit(0);

function envLaden() {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p))
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  return { ...env, ...process.env };
}
const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");
const kopf = { apikey: KEY, Authorization: `Bearer ${KEY}`, "Content-Type": "application/json" };
const senden = async (tabelle, zeilen, konflikt) => {
  const r = await fetch(`${URL_}/rest/v1/${tabelle}?on_conflict=${konflikt}`, {
    method: "POST",
    headers: { ...kopf, Prefer: "resolution=merge-duplicates,return=minimal" },
    body: JSON.stringify(zeilen),
  });
  if (!r.ok) throw new Error(`${tabelle}: ${r.status} ${await r.text()}`);
};

// veze se pune iznova (stare veze igre brišu se), kolodvori upsert
const del = await fetch(`${URL_}/rest/v1/netz_kanten?spiel=eq.${SPIEL}`, { method: "DELETE", headers: kopf });
if (!del.ok) throw new Error(`netz_kanten (brisanje): ${del.status} ${await del.text()}`);
await senden("netz_orte", orte, "spiel,id");
await senden("netz_kanten", kanten, "spiel,a,b");
console.log("supabase:netz: gotovo");

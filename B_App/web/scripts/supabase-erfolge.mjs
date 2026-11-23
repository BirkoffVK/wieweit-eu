// Sprint 20 – Bahnpunkte i Erfolge u bazu: content/erfolge.yaml (razine, iznosi, postignuća) + polja svih liga
// (data/spiele/<igra>.json → površina i Bundesland po polju, za „erobert“ i „Überall gewesen“) → public.erfolge_laden,
// zatim ponovni izračun napretka svih igrača (public.fortschritt_alle).
//
// Pokretanje (Kresimir, iz B_App/web; najprije migracija 20261123160000_sprint20_bahnpunkte_erfolge.sql):
//   npm run data                              ← svježi podaci liga (data/spiele/*.json), ako ih još nema
//   npm run supabase:erfolge -- --trocken     ← samo pregled (data/supabase-erfolge.json), ništa se ne šalje
//   npm run supabase:erfolge                  ← šalje i preračunava napredak svih igrača
//
// Potrebno u .env.local (ne ide u git): NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import * as yaml from "js-yaml";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const CONTENT = path.resolve(WEB, "../content");
const TROCKEN = process.argv.includes("--trocken");

function envLaden() {
  const p = path.join(WEB, ".env.local");
  const env = {};
  if (fs.existsSync(p)) {
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  }
  return { ...env, ...process.env };
}

const quelle = yaml.load(fs.readFileSync(path.join(CONTENT, "erfolge.yaml"), "utf8"));
const METRIKEN = new Set([
  "fahrten", "ziele", "km", "raketen", "perfekt", "geblitzt", "mitternacht", "fruehaufsteher", "punktlandung", "knapp_daneben",
  "doppelrakete", "heimspiel", "heimat_dreieck", "feiertag", "antworten_anerkannt", "serie_max", "flaeche_proz", "bahnhoefe",
  "bahnhoefe_alle", "laender_alle", "land_ganz", "einsamer_wolf", "seltenste",
  "duell_siege", "duell_remis", "duell_perfekt", "duell_serie_max", "aufholjagd", "ligen", "ligen_gegruendet", "mitspieler", "liga_tagessiege",
]);
const fehler = [];
const ids = new Set();
for (const e of quelle.erfolge ?? []) {
  if (!e.id || ids.has(e.id)) fehler.push(`id „${e.id}“ fehlt oder doppelt`);
  ids.add(e.id);
  if (!["liga", "global"].includes(e.scope)) fehler.push(`${e.id}: scope „${e.scope}“`);
  if (!METRIKEN.has(e.metrik)) fehler.push(`${e.id}: metrik „${e.metrik}“ nepoznata`);
  if (!["bronze", "silber", "gold"].includes(e.stufe ?? "bronze")) fehler.push(`${e.id}: stufe „${e.stufe}“`);
  if (!(Number(e.ab) >= 0)) fehler.push(`${e.id}: ab „${e.ab}“`);
  if (!e.name || !e.text || !e.emoji) fehler.push(`${e.id}: name/text/emoji`);
}
if (fehler.length) {
  console.error("supabase:erfolge – greške u content/erfolge.yaml:\n  " + fehler.join("\n  "));
  process.exit(1);
}

// polja svih liga (površina, Bundesland)
const felder = [];
const SPIELE = path.join(WEB, "data", "spiele");
if (fs.existsSync(SPIELE)) {
  for (const f of fs.readdirSync(SPIELE).filter((x) => x.endsWith(".json"))) {
    const spiel = f.replace(/\.json$/, "");
    const d = JSON.parse(fs.readFileSync(path.join(SPIELE, f), "utf8"));
    for (const [id, fe] of Object.entries(d.felder ?? {})) felder.push({ spiel, id, km2: fe.a, bl: fe.bl ?? null });
  }
}
const proSpiel = felder.reduce((m, f) => ((m[f.spiel] = (m[f.spiel] ?? 0) + 1), m), {});
const p = { stufen: quelle.stufen, punkte: quelle.punkte, erfolge: quelle.erfolge, felder };
const zaehl = (scope) => p.erfolge.filter((e) => e.scope === scope).length;
console.log(`supabase:erfolge: ${p.erfolge.length} Erfolge (liga ${zaehl("liga")}, global ${zaehl("global")}, geheim ${p.erfolge.filter((e) => e.geheim).length}) · ${p.stufen.length} razina`);
console.log(`supabase:erfolge: polja ${Object.entries(proSpiel).map(([s, n]) => `${s} ${n}`).join(" · ") || "– (najprije npm run data)"}`);

if (TROCKEN) {
  fs.mkdirSync(path.join(WEB, "data"), { recursive: true });
  fs.writeFileSync(path.join(WEB, "data", "supabase-erfolge.json"), JSON.stringify(p, null, 2));
  console.log("supabase:erfolge: --trocken, ništa nije poslano (pregled: data/supabase-erfolge.json)");
  process.exit(0);
}

const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");
const rpc = async (ime, body) => {
  const res = await fetch(`${URL_}/rest/v1/rpc/${ime}`, {
    method: "POST",
    headers: { apikey: KEY, "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const t = await res.text();
  if (!res.ok) throw new Error(`supabase:erfolge: ${ime} ${res.status} ${t}`);
  return JSON.parse(t);
};
const r = await rpc("erfolge_laden", { p });
console.log(`supabase:erfolge: poslano – ${r.erfolge} Erfolge, ${r.felder} polja`);
const n = await rpc("fortschritt_alle", {});
console.log(`supabase:erfolge: napredak preračunat za ${n} igrača`);

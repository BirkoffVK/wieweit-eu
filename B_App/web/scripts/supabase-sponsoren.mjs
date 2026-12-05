// Sprint 23 – sponzorska mjesta na vozilima: content/sponsoren.yaml (+ logotipi u public/sponsoren/) → public.sponsoren_laden.
// Odluke Kresimira 23. 11. 2026 (A_Doku/AC_Sprint/23_Sprint_Sponzori_Vozila.md). Povijest ostaje: zakup se nikad ne briše,
// kod započetog zakupa ne mijenjaju se igra, vozilo, početak ni logo – baza to provjerava i odbija.
//
// Pokretanje (Kresimir, iz B_App/web; najprije migracija 20261124110000_sprint23_sponsoren.sql):
//   npm run supabase:sponsoren -- --trocken     ← samo provjera (data/supabase-sponsoren.json), ništa se ne šalje
//   npm run supabase:sponsoren                  ← u bazu; zatim deploy igre (novi logo mora biti online)
//   npm run supabase:sponsoren -- --ohne-test   ← bez testnih zakupa (prije objave; testni se storniraju, ne brišu)
//
// Potrebno u .env.local (ne ide u git): NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";
import * as yaml from "js-yaml";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const CONTENT = path.resolve(WEB, "../content");
const LOGOS = path.join(WEB, "public", "sponsoren");
const TROCKEN = process.argv.includes("--trocken");
const OHNE_TEST = process.argv.includes("--ohne-test");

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

// 64-01a: vozila iz pravila zadnjeg builda (izvor: baza, spiel_regeln)
const regeln = JSON.parse(fs.readFileSync(path.join(WEB, "data", "spiel.json"), "utf8")).regeln;
const FAHRZEUGE = [...(regeln.fahrzeuge ?? []).map((f) => f.id), regeln.jackpot?.id].filter(Boolean);
const spiele = yaml.load(fs.readFileSync(path.join(CONTENT, "spiele.yaml"), "utf8"));
const SPIELE = new Set((spiele.spiele ?? []).map((s) => s.id));
const quelle = yaml.load(fs.readFileSync(path.join(CONTENT, "sponsoren.yaml"), "utf8")) ?? {};

const datum = (v) => (v instanceof Date ? v.toISOString().slice(0, 10) : String(v ?? ""));
const fehler = [];
const ids = new Set();
const buchungen = [];
for (const b of quelle.buchungen ?? []) {
  const id = String(b.id ?? "");
  const wer = id || "(bez id-a)";
  if (!/^[a-z0-9][a-z0-9-]{2,60}$/.test(id)) fehler.push(`${wer}: id samo mala slova, brojke i crtice (3–61 znak)`);
  if (ids.has(id)) fehler.push(`${wer}: id dvaput`);
  ids.add(id);
  if (!SPIELE.has(b.spiel)) fehler.push(`${wer}: spiel „${b.spiel}“ nije u spiele.yaml`);
  if (!FAHRZEUGE.includes(b.fahrzeug)) fehler.push(`${wer}: fahrzeug „${b.fahrzeug}“ – dopušteno: ${FAHRZEUGE.join(", ")}`);
  if (!b.name || String(b.name).trim().length < 2) fehler.push(`${wer}: name nedostaje`);
  if (b.url && !/^https:\/\//.test(b.url)) fehler.push(`${wer}: url mora počinjati s https://`);
  const von = datum(b.von), bis = datum(b.bis);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(von) || !/^\d{4}-\d{2}-\d{2}$/.test(bis) || bis < von) fehler.push(`${wer}: von/bis (JJJJ-MM-TT, bis ≥ von)`);
  let hash = null;
  if (!/^[A-Za-z0-9._-]+\.(svg|png|webp|jpg|jpeg)$/.test(b.logo ?? "")) fehler.push(`${wer}: logo „${b.logo}“ (ime datoteke: svg, png, webp, jpg)`);
  else if (!fs.existsSync(path.join(LOGOS, b.logo))) fehler.push(`${wer}: datoteka public/sponsoren/${b.logo} ne postoji`);
  else hash = crypto.createHash("sha256").update(fs.readFileSync(path.join(LOGOS, b.logo))).digest("hex");
  buchungen.push({
    id, spiel: b.spiel, fahrzeug: b.fahrzeug, name: String(b.name ?? "").trim(), url: b.url ?? null, logo: b.logo, logo_hash: hash,
    von, bis, archiv_ausblenden: !!b.archiv_ausblenden, storniert: !!b.storniert, test: !!b.test,
  });
}
// preklapanje istog mjesta (baza provjerava još jednom)
const aktiv = buchungen.filter((b) => !b.storniert && !(OHNE_TEST && b.test));
for (let i = 0; i < aktiv.length; i++)
  for (let k = i + 1; k < aktiv.length; k++) {
    const a = aktiv[i], c = aktiv[k];
    if (a.spiel === c.spiel && a.fahrzeug === c.fahrzeug && a.von <= c.bis && c.von <= a.bis)
      fehler.push(`${a.id} i ${c.id}: isto mjesto (${a.spiel} · ${a.fahrzeug}) u istom razdoblju`);
  }
const e = quelle.einstellungen ?? {};
if (e.kontakt_url && !/^(https:\/\/|mailto:)/.test(e.kontakt_url)) fehler.push("einstellungen.kontakt_url: https:// ili mailto:");
if (fehler.length) {
  console.error("supabase:sponsoren – greške u content/sponsoren.yaml:\n  " + fehler.join("\n  "));
  process.exit(1);
}

const p = { konfig: { frei_hinweis: e.frei_hinweis !== false, kontakt_url: e.kontakt_url ?? null, fahrzeuge: FAHRZEUGE }, buchungen, ohne_test: OHNE_TEST };
console.log(`supabase:sponsoren: ${buchungen.length} zakup(a) (test ${buchungen.filter((b) => b.test).length}, storniert ${buchungen.filter((b) => b.storniert).length})` +
  `${OHNE_TEST ? " · --ohne-test" : ""} · slobodno mjesto: ${p.konfig.frei_hinweis ? "„Sponsor werden“" : "ništa"}`);

if (TROCKEN) {
  fs.mkdirSync(path.join(WEB, "data"), { recursive: true });
  fs.writeFileSync(path.join(WEB, "data", "supabase-sponsoren.json"), JSON.stringify(p, null, 2));
  console.log("supabase:sponsoren: --trocken, ništa nije poslano (pregled: data/supabase-sponsoren.json)");
  process.exit(0);
}

const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");
const res = await fetch(`${URL_}/rest/v1/rpc/sponsoren_laden`, {
  method: "POST",
  headers: { apikey: KEY, "Content-Type": "application/json" },
  body: JSON.stringify({ p }),
});
const t = await res.text();
if (!res.ok) throw new Error(`supabase:sponsoren: ${res.status} ${t}`);
const r = JSON.parse(t);
if (!r.ok) {
  console.error("supabase:sponsoren – baza je odbila (ništa nije promijenjeno):\n  " + r.fehler.join("\n  "));
  process.exit(1);
}
console.log(`supabase:sponsoren: poslano – novih ${r.neu}, promijenjenih ${r.geaendert}, istih ${r.gleich}` +
  (r.test_storniert ? `, testnih storniranih ${r.test_storniert}` : "") + ". Novi logo: deploy igre.");

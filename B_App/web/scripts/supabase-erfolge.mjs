// Sprint 20 / 37-06 – Erfolge i Bahnpunkte u bazu: content/erfolge.yaml (izvori Bahnpunkte, razina, zamjena, obitelji Erfolga)
// + polja svih liga (data/spiele/<igra>.json → površina i Bundesland po polju, za „Erobert“, „Bahnhöfe“, „Landesmeister“)
// → public.erfolge_laden, zatim ponovni izračun napretka svih igrača (public.fortschritt_alle).
// 37-06 (odluka Kresimira 26. 11. 2026): yaml je SAMO POČETNO PUNJENJE – brojke i tekstovi se podešavaju u adminu („Erfolge“).
// Bez --ueberschreiben dodaju se samo nove obitelji i novi ključevi; ono što je podešeno u adminu ostaje.
//
// Pokretanje (Kresimir, iz B_App/web; najprije migracija 20261127100000_sprint37_06_erfolge.sql):
//   npm run supabase:erfolge -- --trocken          ← samo pregled (data/supabase-erfolge.json), ništa se ne šalje
//   npm run supabase:erfolge                       ← nove obitelji i ključevi + polja liga, zatim preračun svih igrača
//   npm run supabase:erfolge -- --ueberschreiben   ← prepiše i vrijednosti iz admina vrijednostima iz yaml-a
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

const UEBER = process.argv.includes("--ueberschreiben");
const quelle = yaml.load(fs.readFileSync(path.join(CONTENT, "erfolge.yaml"), "utf8"));
// metrike koje računa public.fortschritt_berechnen (37-06)
const METRIKEN = new Set([
  "fahrten", "ziele", "km", "raketen", "perfekt", "geblitzt", "mitternacht", "fruehaufsteher", "punktlandung", "knapp_daneben",
  "doppelrakete", "heimspiel", "feiertag", "antworten_anerkannt", "serie_max", "grosser_tag", "einsamer_wolf", "seltenste",
  "tagesbester", "duelle", "duell_siege", "duell_remis", "duell_perfekt", "duell_serie_max", "duell_elo_max", "aufholjagd",
  "gruppen_gestartet", "gruppensiege", "volle_zehn", "ligen", "ligen_gegruendet", "mitspieler", "liga_tagessiege", "werber",
  "fruehzug", "pendlerzug", "duell_fenster", "flaeche_proz", "bahnhoefe_proz", "laender_ganz",
  "bahnhoefe_alle", "laender_ganz_max", "karte_komplett", "fenster", "andenken", // 37-07
]);
const GRUPPEN = new Set(["fahren", "wissen", "karte", "duell", "gemeinsam", "zuege", "geheim"]);
const fehler = [];
const ids = new Set();
// 37-07: Erfolg ima točno 8 razina (uniformnost); stavke zbirke (teile) točno 1 prag i bez Bahnpunkte
const pruefen = (f, teil) => {
  if (!f.id || ids.has(f.id)) fehler.push(`id „${f.id}“ fehlt oder doppelt`);
  ids.add(f.id);
  if (!teil && !GRUPPEN.has(f.gruppe)) fehler.push(`${f.id}: gruppe „${f.gruppe}“`);
  if (!METRIKEN.has(f.metrik)) fehler.push(`${f.id}: metrik „${f.metrik}“ nepoznata`);
  const st = f.stufen ?? [];
  if (st.length !== (teil ? 1 : 8) || st.some((x, i) => !(x > 0) || (i > 0 && x <= st[i - 1]))) fehler.push(`${f.id}: stufen (${teil ? "1 prag" : "točno 8, rastuće"})`);
  const pu = teil ? [0] : f.punkte ?? (quelle.stufen_punkte ?? []).slice(0, st.length);
  if (pu.length !== st.length) fehler.push(`${f.id}: punkte (isto koliko stufen)`);
  if (!f.name || !f.text) fehler.push(`${f.id}: name/text`);
  return { ...f, scope: "global", punkte: pu, ...(teil ? { gruppe: "geheim", sammlung: "andenken" } : {}) };
};
const familien = [...(quelle.familien ?? []).map((f) => pruefen(f, false)), ...(quelle.teile ?? []).map((f) => pruefen(f, true))];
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
    // 72-05: felder je popis – šifra polja je fe.id (prije redni broj „0“, „1“ … → statistika „0 % erobert“)
    for (const [k, fe] of Object.entries(d.felder ?? {})) felder.push({ spiel, id: fe.id ?? k, km2: fe.a, bl: fe.bl ?? null });
  }
}
const proSpiel = felder.reduce((m, f) => ((m[f.spiel] = (m[f.spiel] ?? 0) + 1), m), {});
const p = { punkte: quelle.punkte, familien, ausgemustert: quelle.ausgemustert ?? [], felder, ueberschreiben: UEBER };
console.log(`supabase:erfolge: ${familien.filter((f) => !f.sammlung).length} Erfolge + ${familien.filter((f) => f.sammlung).length} Andenken (geheim ${familien.filter((f) => f.geheim).length})${UEBER ? " · ÜBERSCHREIBEN" : ""}`);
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
console.log(`supabase:erfolge: poslano – ${r.familien} Erfolge (novih ${r.neu}${r.ueberschrieben ? ", prepisano" : ""}), ${r.felder} polja`);
// 37-06b: preračun u obrocima (najviše ~4 s po zahtjevu) (jedan zahtjev za sve može prijeći vremensko ograničenje); greške se ispisuju
let ab = 0, nFehler = 0, letzter = null;
for (;;) {
  const t = await rpc("fortschritt_teil", { p_ab: ab, p_anzahl: 200 });
  ab += t.anzahl;
  nFehler += t.fehler;
  letzter = t.letzter_fehler || letzter;
  process.stdout.write(`\rsupabase:erfolge: preračun ${ab} / ${t.gesamt}`);
  if (!t.weiter || t.anzahl === 0) break;
}
console.log(`\nsupabase:erfolge: napredak preračunat za ${ab} igrača${nFehler ? ` – GREŠKE: ${nFehler}, zadnja: ${letzter}` : ""}`);
if (nFehler) process.exitCode = 1;

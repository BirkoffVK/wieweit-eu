// Sprint 19b – duel-pitanja u bazu: content/duell/**/<paket>.yaml → public.duell_fragen (funkcija duell_fragen_laden).
//
// Pokretanje (Kresimir, iz B_App/web; najprije migracija 20261123100000_sprint19b_duell.sql u SQL Editoru):
//   npm run supabase:duell -- --trocken     ← samo pregled (piše data/supabase-duell.json), ništa se ne šalje
//   npm run supabase:duell                  ← šalje sva pitanja spremna za igru (i testna iz content/duell/test/)
//   npm run supabase:duell -- --ohne-test   ← bez testnih pitanja (prije objave)
//   npm run supabase:duell -- --spiel de    ← 44-07: samo pitanja jedne igre (glavna igra s Regio ligama)
//
// U bazu idu samo pitanja: status ok, freigabe: true, bez pogrešaka (pruefung „F: …“), točno 4 odgovora i točno jedan
// točan. Pitanja kojih više nema u popisu postaju u bazi neaktivna (ne brišu se – možda su u odigranim duelima).
//
// Područje (bereich, odluka Kresimira 22. 11. 2026: Regio pitanja = „regional“):
//   Regio liga (de-regio-*) ili grupa „Regional“ → regional; inače grupa Kataloga (katalog_code GG… ili naziv grupe)
//   → bereich iz content/katalog/e01/gruppen.yaml, a dok je tamo prazan → prijedlog editora (Područja, 19. 11. 2026).
//
// Potrebno u .env.local (ne ide u git): NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import * as yaml from "js-yaml";
import { hauptSpiele, spielPfade, spieleLaden } from "./spiele.mjs";

const HIER = path.dirname(fileURLToPath(import.meta.url));
const WEB = path.resolve(HIER, "..");
const CONTENT = path.resolve(WEB, "../content");
const DUELL = path.join(CONTENT, "duell");

const args = new Set(process.argv.slice(2));
const TROCKEN = args.has("--trocken");
const OHNE_TEST = args.has("--ohne-test");
// 44-07: --spiel <igra> → samo pitanja te igre (glavna igra uključuje svoje Regio lige); bez njega sve igre
const NUR_SPIEL = process.argv.includes("--spiel") ? process.argv[process.argv.indexOf("--spiel") + 1] : null;

const BEREICHE = ["geografie", "natur", "essen", "sport", "kultur", "wissenschaft", "alltag", "offen", "regional"];
// isti prijedlog kao editor (editor/public/editor.js, Područja → „Preuzmi prijedlog“) – vrijedi dok gruppen.yaml nema bereich
const PRIJEDLOG = {
  "01": "geografie", "02": "geografie", "05": "geografie",
  "04": "natur", "20": "natur", "21": "natur",
  "08": "essen", "09": "essen",
  "18": "sport", "19": "sport",
  "13": "kultur", "14": "kultur", "17": "kultur",
  "11": "wissenschaft", "22": "wissenschaft", "23": "wissenschaft",
  "03": "alltag", "06": "alltag", "07": "alltag", "10": "alltag", "12": "alltag",
  "15": "offen", "16": "offen", "24": "offen",
};

const norm = (s) => String(s ?? "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, " ").trim();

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

// ───────────── grupe Kataloga: kod → područje, naziv → kod ─────────────
// 44-07: grupe iz Kataloga glavne igre pitanja (liga de / de-regio-* → content/katalog, druga igra → content/katalog-<igra>)
const STANDARD = hauptSpiele(CONTENT)[0]?.id ?? "de";
const GRUPPEN_JE = new Map();
function gruppenFuer(liga) {
  const id = spieleLaden(CONTENT).spiele.some((s) => s.id === liga) ? liga : STANDARD;
  const h = spielPfade(CONTENT, id).haupt;
  if (!GRUPPEN_JE.has(h)) {
    const p = path.join(CONTENT, spielPfade(CONTENT, h).katalog, "e01", "gruppen.yaml");
    GRUPPEN_JE.set(h, fs.existsSync(p) ? yaml.load(fs.readFileSync(p, "utf8")) ?? {} : {});
  }
  return GRUPPEN_JE.get(h);
}
const bereichFuerCode = (gg, liga) => gruppenFuer(liga)[gg]?.bereich || PRIJEDLOG[gg] || null;
const codeFuerName = (liga) => new Map(Object.entries(gruppenFuer(liga)).map(([gg, g]) => [norm(g?.name), gg]));

function bereichFinden(f) {
  const liga = String(f.liga ?? STANDARD);
  if (liga.includes("-regio-") || norm(f.gruppe) === "regional") return { bereich: "regional" };
  if (f.bereich && BEREICHE.includes(f.bereich)) return { bereich: f.bereich };
  const kod = String(f.katalog_code ?? "").trim().replace(/^R\d+\./i, "").replace(/^kat_(?:[a-z]{2}_)?e\d+_/i, "");
  const gg = kod.match(/^(\d{2})/)?.[1];
  if (gg && bereichFuerCode(gg, liga)) return { bereich: bereichFuerCode(gg, liga) };
  const n = norm(f.gruppe);
  const namen = codeFuerName(liga);
  if (namen.has(n)) return { bereich: bereichFuerCode(namen.get(n), liga) ?? "offen" };
  // naziv grupe malo drukčiji (npr. „Fernsehen, Film & Serien“ ↔ „Fernsehen, Serien & Kino“): prva riječ
  const prva = n.split(" ")[0];
  const kandidati = [...namen.entries()].filter(([name]) => prva && name.split(" ")[0] === prva);
  if (kandidati.length === 1) return { bereich: bereichFuerCode(kandidati[0][1], liga) ?? "offen" };
  return { bereich: "offen", warnung: `područje nepoznato (grupa „${f.gruppe ?? ""}“) → offen` };
}

// Sprint 30 (odluke Kresimira 23./24. 11. 2026): tema duela = grupa Kataloga „01“…„24“ (i za Regio – bez „regional“)
function themaFinden(f) {
  const liga = String(f.liga ?? STANDARD); // 44-07: grupe Kataloga glavne igre pitanja
  const kod = String(f.katalog_code ?? "").trim().replace(/^R\d+\./i, "").replace(/^kat_e\d+_/i, "").replace(/^kat_[a-z]+_/i, "");
  const gg = kod.match(/^(\d{2})/)?.[1];
  if (gg && gruppenFuer(liga)[gg]) return gg;
  const n = norm(f.gruppe);
  const namen = codeFuerName(liga);
  if (namen.has(n)) return namen.get(n);
  const prva = n.split(" ")[0];
  const kandidati = [...namen.entries()].filter(([name]) => prva && name.split(" ")[0] === prva);
  if (kandidati.length === 1) return kandidati[0][1];
  return null;
}

// ───────────── čitanje paketa ─────────────
function yamlDateien(dir) {
  if (!fs.existsSync(dir)) return [];
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) {
      if (e.name === "eingang" || e.name.startsWith("_")) continue;
      out.push(...yamlDateien(p));
    } else if (e.name.endsWith(".yaml") && !e.name.endsWith(".neu.yaml")) out.push(p);
  }
  return out.sort();
}

const fragen = [];
const zaehl = { gesamt: 0, ok: 0, ohne_freigabe: 0, fehler: 0, status: 0, test: 0 };
const warnungen = [];
const ids = new Set();
for (const datei of yamlDateien(DUELL)) {
  const rel = path.relative(DUELL, datei).split(path.sep).join("/");
  const test = rel.startsWith("test/");
  if (test && OHNE_TEST) continue;
  const p = yaml.load(fs.readFileSync(datei, "utf8"));
  for (const f of p?.fragen ?? []) {
    zaehl.gesamt++;
    if (f.status !== "ok") { zaehl.status++; continue; }
    if (f.freigabe !== true) { zaehl.ohne_freigabe++; continue; }
    const a = f.antworten ?? [];
    const fehlerhaft = (f.pruefung ?? []).some((x) => String(x).startsWith("F:"))
      || a.length !== 4 || a.filter((x) => x.richtig === true).length !== 1
      || a.some((x) => !x.text || !x.erklaerung) || !["dazu", "nicht_dazu"].includes(f.typ) || !f.frage || !f.id;
    if (fehlerhaft) { zaehl.fehler++; warnungen.push(`${f.id ?? rel}: pogreška – ne ide u bazu`); continue; }
    if (ids.has(f.id)) { zaehl.fehler++; warnungen.push(`${f.id}: id dvaput – drugi preskočen (${rel})`); continue; }
    ids.add(f.id);
    const b = bereichFinden(f);
    if (b.warnung) warnungen.push(`${f.id}: ${b.warnung}`);
    const thema = themaFinden(f);
    if (!thema) warnungen.push(`${f.id}: tema (grupa Kataloga) nepoznata – grupa „${f.gruppe ?? ""}“ (pitanje ide pod staro područje)`);
    fragen.push({
      id: f.id, liga: f.liga ?? p.liga ?? STANDARD, paket: f.paket ?? p.paket ?? null, typ: f.typ, frage: f.frage,
      bereich: b.bereich, thema, schwierigkeit: f.schwierigkeit || null,
      antworten: a.map((x) => ({ text: String(x.text), richtig: x.richtig === true, erklaerung: String(x.erklaerung) })),
      quelle: f.quelle ?? null, test,
    });
    zaehl.ok++;
    if (test) zaehl.test++;
  }
}

if (NUR_SPIEL) {
  const bekannt = new Set(spieleLaden(CONTENT).spiele.map((s) => s.id));
  if (!bekannt.has(NUR_SPIEL)) throw new Error(`nepoznata igra "${NUR_SPIEL}" – vidi content/spiele.yaml`);
  const vorher = fragen.length;
  fragen.splice(0, fragen.length, ...fragen.filter((f) => f.liga === NUR_SPIEL || (bekannt.has(f.liga) && spielPfade(CONTENT, f.liga).haupt === NUR_SPIEL)));
  console.log(`supabase:duell: --spiel ${NUR_SPIEL}: ${fragen.length} od ${vorher} pitanja`);
}

const proBereich = {};
for (const f of fragen) proBereich[f.thema ?? f.bereich] = (proBereich[f.thema ?? f.bereich] ?? 0) + 1; // Sprint 30: po temi
console.log(`supabase:duell: ${zaehl.ok} pitanja za bazu (od toga testnih ${zaehl.test}) · u datotekama ${zaehl.gesamt} · ` +
  `nije ok ${zaehl.status} · bez freigabe ${zaehl.ohne_freigabe} · s pogreškom ${zaehl.fehler}`);
console.log(`supabase:duell: po temi ${Object.entries(proBereich).map(([b, n]) => `${b} ${n}`).join(" · ")}`);
const malo = Object.entries(proBereich).filter(([, n]) => n > 0 && n < 3).map(([b]) => b);
if (malo.length) console.log(`supabase:duell: manje od 3 pitanja (tema se ne nudi): ${malo.join(", ")}`);
for (const w of warnungen.slice(0, 30)) console.log(`  ! ${w}`);
if (warnungen.length > 30) console.log(`  … još ${warnungen.length - 30}`);

if (TROCKEN) {
  fs.mkdirSync(path.join(WEB, "data"), { recursive: true });
  fs.writeFileSync(path.join(WEB, "data", "supabase-duell.json"), JSON.stringify(fragen, null, 2));
  console.log("supabase:duell: --trocken, ništa nije poslano (pregled: data/supabase-duell.json)");
  process.exit(0);
}
if (!fragen.length) {
  console.log("supabase:duell: nema pitanja za slanje – ništa nije poslano");
  process.exit(0);
}

const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
if (!KEY.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");

// 27. 11. 2026: u obrocima (9.656 odjednom → „statement timeout“); na kraju duell_fragen_deaktivieren za sve kojih više nema
const OBROK = 1500;
async function rpc(ime, body) {
  const res = await fetch(`${URL_}/rest/v1/rpc/${ime}`, {
    method: "POST",
    headers: { apikey: KEY, "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`supabase:duell: ${ime} ${res.status} ${text}`);
  return JSON.parse(text);
}
let neu = 0, aktualisiert = 0;
for (let i = 0; i < fragen.length; i += OBROK) {
  const r = await rpc("duell_fragen_laden", { p_fragen: fragen.slice(i, i + OBROK), p_alle: false });
  neu += r.neu; aktualisiert += r.aktualisiert;
  console.log(`supabase:duell: obrok ${Math.min(i + OBROK, fragen.length)} / ${fragen.length}`);
}
const r = await rpc("duell_fragen_deaktivieren", { p_ids: fragen.map((f) => f.id) });
console.log(`supabase:duell: poslano – novih ${neu}, ažuriranih ${aktualisiert}, neaktivnih ${r.deaktiviert}`);
console.log(`supabase:duell: aktivno u bazi po području ${Object.entries(r.aktiv_pro_bereich ?? {}).map(([b, n]) => `${b} ${n}`).join(" · ")}`);

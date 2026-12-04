// Sprint 19b – duel-pitanja u bazu → public.duell_fragen, duell_optionen, duell_texte (63-01: funkcija duell_master_laden).
// Sprint 61-06 (odluka Kresimira 4. 12. 2026): izvor je njemački Duell-master (content/duell-master/duell_de_GG.json), ne više YAML paketi.
//
// Pokretanje (Kresimir, iz B_App/web; najprije migracija 20261123100000_sprint19b_duell.sql u SQL Editoru):
//   npm run supabase:duell -- --trocken     ← samo pregled (piše data/supabase-duell.json), ništa se ne šalje
//   npm run supabase:duell                  ← šalje sva pregledana pitanja (u obrocima)
//
// U bazu idu pitanja s ocjenom claude_1 = ok, točno 3 kriva odgovora, sve s objašnjenjem. Pitanja kojih više nema u popisu
// postaju u bazi neaktivna (ne brišu se – možda su u odigranim duelima). Tema = grupa Kataloga GG, područje iz
// content/katalog/e01/gruppen.yaml (dok je tamo prazno → prijedlog editora).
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

const args = new Set(process.argv.slice(2));
const TROCKEN = args.has("--trocken");
// 44-07: --spiel <igra> → samo pitanja te igre (glavna igra uključuje svoje Regio lige); bez njega sve igre
const NUR_SPIEL = process.argv.includes("--spiel") ? process.argv[process.argv.indexOf("--spiel") + 1] : null;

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
// ───────────── čitanje: Duell-master (Sprint 61-06, odluka Kresimira 4. 12. 2026) ─────────────
// content/duell-master/duell_de_GG.json – njemački master svih duel-pitanja (ed_01). U bazu idu pitanja s ocjenom
// pruefung.claude_1 = „ok“ (pregledana); nesigurna / s greškom / bez ocjene ostaju vani. Tema = grupa GG iz šifre (DE-GG-PP-QQ-NNN).
// Stari YAML paketi (content/duell/) i testna pitanja više ne idu u bazu – u bazi postaju neaktivni (duell_fragen_nur_quelle).
const MASTER = path.join(CONTENT, "duell-master");
const fragen = [];
const zaehl = { gesamt: 0, ok: 0, ohne_freigabe: 0, fehler: 0, status: 0, test: 0 };
const warnungen = [];
const ids = new Set();
for (const datei of fs.readdirSync(MASTER).filter((f) => /^duell_de_\d{2}\.json$/.test(f)).sort()) {
  for (const q of JSON.parse(fs.readFileSync(path.join(MASTER, datei), "utf8"))) {
    zaehl.gesamt++;
    if (q.pruefung?.claude_1 !== "ok") { zaehl.status++; continue; }
    const m = String(q.sifra ?? "").match(/^DE-(\d{2})-(\d{2})-(\d{2})-(\d{3})$/);
    const falsch = Array.isArray(q.falsch) ? q.falsch : [];
    const fehlerhaft = !m || !q.frage || !q.richtig || !q.erklaerung || falsch.length !== 3 || falsch.some((x) => !x?.antwort || !x?.erklaerung)
      || !["dazu", "nicht_dazu"].includes(q.typ);
    if (fehlerhaft) { zaehl.fehler++; warnungen.push(`${q.sifra ?? datei}: nepotpuno – ne ide u bazu`); continue; }
    // 63-01: šifra bez jezika (ista u svakom jeziku); odgovori dobivaju <šifra>-1 … -4 u bazi
    const id = `D-${m[1]}-${m[2]}-${m[3]}-${m[4]}`;
    if (ids.has(id)) { zaehl.fehler++; warnungen.push(`${id}: šifra dvaput – drugo preskočeno`); continue; }
    ids.add(id);
    const gg = m[1];
    fragen.push({
      id, liga: STANDARD, sprache: "de", katalog_code: `${m[1]}.${m[2]}.${m[3]}`, edition: q.edition ?? "ed_01", pruefung: q.pruefung ?? {},
      typ: q.typ, frage: q.frage, bereich: bereichFuerCode(gg, STANDARD) ?? "offen", thema: gg, schwierigkeit: q.schwierigkeit || null,
      // točan odgovor prvi – baza redni broj odgovora miješa po šifri (iz broja se ne vidi točan)
      optionen: [{ text: String(q.richtig), richtig: true, erklaerung: String(q.erklaerung) },
        ...falsch.map((x) => ({ text: String(x.antwort), richtig: false, erklaerung: String(x.erklaerung) }))],
    });
    zaehl.ok++;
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

// 27. 11. 2026: u obrocima (9.656 odjednom → „statement timeout“); na kraju duell_fragen_nur_quelle (neaktivno sve što nije iz mastera)
const OBROK = 500; // 63-01: novi oblik piše 3 tablice po pitanju – manji obroci (vremensko ograničenje)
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
  const r = await rpc("duell_master_laden", { p_fragen: fragen.slice(i, i + OBROK) }); // 63-01: pitanje + odgovori + tekst po jeziku
  neu += r.neu; aktualisiert += r.aktualisiert;
  console.log(`supabase:duell: obrok ${Math.min(i + OBROK, fragen.length)} / ${fragen.length}`);
}
// 61-06: neaktivno sve što nije iz Duell-mastera (stari YAML paketi, testna pitanja)
const r = await rpc("duell_fragen_nur_quelle", { p_quelle: "duell-master" });
console.log(`supabase:duell: poslano – novih ${neu}, ažuriranih ${aktualisiert}, neaktivnih ${r.deaktiviert}`);
console.log(`supabase:duell: aktivno u bazi po području ${Object.entries(r.aktiv_pro_bereich ?? {}).map(([b, n]) => `${b} ${n}`).join(" · ")}`);

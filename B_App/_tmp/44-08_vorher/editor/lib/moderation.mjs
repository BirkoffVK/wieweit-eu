// Sprint 09d – odluke moderacije (admin: „Dauerhaft“, „Alias von …“) iz baze u YAML.
// Odluka u igri vrijedi odmah (answer_rules); ovdje se upisuje u pravu datoteku pitanja i označava
// (answer_rules.yaml_done_at), da sadržaj u gitu bude potpun i kad se pitanje vrati.
//
// Pitanje ↔ datoteka (question_id):
//   content/kategorien/**/<id>.yaml i content/routenfragen/**/*.yaml  → polje `id` u datoteci
//   content/katalog/e<NN>/GG/GG.PP.QQ.yaml                           → kat_e<NN>_GG_PP_QQ (izdanja od 20. 11. 2026)
// Kategorije i pitanja s rute: upis kao TEKST (dodaju se/mijenjaju samo potrebni retci), da format i komentari
// ostanu točno kakvi jesu (YAML biblioteka bi mijenjala razmake u svih 770 datoteka). Katalog: preko lib/katalog.
import fs from "node:fs";
import path from "node:path";
import YAML from "yaml";
import { B_APP, KATALOG, fragePfad, lesenYaml, schreibenYaml, FRAGE_KOPF, sortierenAntworten, norm, heute } from "./katalog.mjs";

const CONTENT = path.join(B_APP, "content");

// ---------- Supabase (tajni ključ samo ovdje, iz web/.env.local) ----------
function env() {
  const p = path.join(B_APP, "web", ".env.local");
  const e = {};
  if (fs.existsSync(p))
    for (const z of fs.readFileSync(p, "utf8").split(/\r?\n/)) {
      const m = z.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/);
      if (m) e[m[1]] = m[2].replace(/^["']|["']$/g, "");
    }
  return { ...e, ...process.env };
}
function verbindung() {
  const e = env();
  const url = e.NEXT_PUBLIC_SUPABASE_URL;
  const key = e.SUPABASE_SECRET_KEY;
  if (!url || !key) throw new Error("u web/.env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
  if (!key.startsWith("sb_secret_")) throw new Error("SUPABASE_SECRET_KEY mora počinjati sa sb_secret_");
  return { url, key };
}
async function rest(pfad, opt = {}) {
  const { url, key } = verbindung();
  const res = await fetch(`${url}/rest/v1/${pfad}`, {
    ...opt,
    headers: { apikey: key, "Content-Type": "application/json", ...(opt.headers ?? {}) },
  });
  const t = await res.text();
  if (!res.ok) throw new Error(`Supabase ${res.status}: ${t.slice(0, 300)}`);
  return t ? JSON.parse(t) : null;
}

// ---------- datoteke pitanja ----------
function* yamlDateien(dir) {
  if (!fs.existsSync(dir)) return;
  for (const f of fs.readdirSync(dir)) {
    const x = path.join(dir, f);
    if (fs.statSync(x).isDirectory()) yield* yamlDateien(x);
    else if (f.endsWith(".yaml") && f !== "codes.yaml" && !f.endsWith(".neu.yaml")) yield x;
  }
}
let index = null;
function dateiIndex() {
  if (index) return index;
  index = new Map(); // question_id → { art, pfad }
  for (const [art, dir] of [["kategorie", "kategorien"], ["route", "routenfragen"]])
    for (const p of yamlDateien(path.join(CONTENT, dir))) {
      const m = fs.readFileSync(p, "utf8").match(/^id:\s*["']?([\w-]+)["']?\s*$/m);
      if (m) index.set(m[1], { art, pfad: p });
    }
  return index;
}
// Katalog: kat_[<regija>_]e<NN>_GG_PP_QQ → content/katalog[-regio/<regija>]/e<NN>/GG/GG.PP.QQ.yaml (izdanja, 20. 11. 2026)
function finden(qid) {
  const m = qid.match(/^kat_(?:([a-z]+)_)?e(\d{2})_(\d{2})_(\d{2})_(\d{2})$/);
  if (m) {
    const code = `${m[3]}.${m[4]}.${m[5]}`;
    const p = path.join(B_APP, "content", ...(m[1] ? ["katalog-regio", m[1]] : ["katalog"]), `e${m[2]}`, m[3], `${code}.yaml`);
    return fs.existsSync(p) ? { art: "katalog", pfad: p, code } : null;
  }
  return dateiIndex().get(qid) ?? null;
}
// pitanje i odgovori (samo za prikaz i provjeru)
function lesenFrage(z) {
  const d = lesenYaml(z.pfad);
  return { frage: d.frage, antworten: (d.antworten ?? []).map((a) => ({ name: String(a.name), aliase: (a.aliase ?? []).map(String) })) };
}
const enthalten = (antworten, text) => antworten.some((a) => [a.name, ...a.aliase].some((t) => norm(t) === norm(text)));
const antwortVon = (antworten, name) => antworten.find((a) => norm(a.name) === norm(name)) ?? antworten.find((a) => a.aliase.some((t) => norm(t) === norm(name)));

// ---------- pregled ----------
export async function offeneRegeln() {
  index = null; // nove datoteke od zadnjeg puta
  const regeln = await rest("answer_rules?select=id,question_id,normalized,kind,display,canonical,created_at&yaml_done_at=is.null&kind=in.(dauerhaft,alias)&order=question_id,created_at");
  return regeln.map((r) => {
    const z = finden(r.question_id);
    if (!z) return { ...r, datei: null, zustand: "nepoznato pitanje" };
    const f = lesenFrage(z);
    let zustand = "za upis";
    if (r.kind === "dauerhaft" && enthalten(f.antworten, r.canonical)) zustand = "već u YAML-u";
    if (r.kind === "alias") {
      const ziel = antwortVon(f.antworten, r.canonical);
      if (!ziel) zustand = `nema odgovora „${r.canonical}“`;
      else if (enthalten([ziel], r.display)) zustand = "već u YAML-u";
    }
    return { ...r, datei: path.relative(CONTENT, z.pfad).replace(/\\/g, "/"), art: z.art, frage: f.frage, zustand };
  });
}

// ---------- upis: kategorije i pitanja s rute (tekst) ----------
const slugVon = (s) =>
  String(s).toLowerCase().replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
    .normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "antwort";
const quote = (s) => JSON.stringify(String(s));
const flowListe = (arr) => "[" + arr.map(quote).join(", ") + "]";

function textDauerhaft(pfad, name, alias) {
  const t = fs.readFileSync(pfad, "utf8");
  const d = YAML.parse(t);
  const ant = d.antworten ?? [];
  const ids = new Set(ant.map((a) => a.id));
  let id = slugVon(name);
  for (let i = 2; ids.has(id); i++) id = `${slugVon(name)}-${i}`;
  const zadnja = ant.reduce((m, a) => Math.max(m, a.seltenheit_start ?? 0), 0);
  const s = Math.max(0.95, zadnja); // novi odgovor igrača ide na kraj (rijedak); redoslijed ostaje uzlazan
  const aliase = alias && norm(alias) !== norm(name) ? [alias] : [];
  const blok = [`  - id: ${id}`, `    name: ${quote(name)}`, `    aliase: ${flowListe(aliase)}`, `    seltenheit_start: ${s}`, `    quelle: "spieler ${heute()}"`].join("\n");
  fs.writeFileSync(pfad, t.replace(/\s*$/, "") + "\n" + blok + "\n");
}

function textAlias(pfad, canonical, alias) {
  const zeilen = fs.readFileSync(pfad, "utf8").split("\n");
  const start = zeilen.findIndex((z) => /^antworten:\s*$/.test(z));
  if (start < 0) throw new Error("u datoteci nema „antworten:“");
  // blokovi odgovora: od „  - id:“ do sljedećeg
  for (let i = start + 1; i < zeilen.length; i++) {
    if (!/^  - /.test(zeilen[i])) continue;
    let ende = i + 1;
    while (ende < zeilen.length && !/^  - /.test(zeilen[ende]) && !/^\S/.test(zeilen[ende])) ende++;
    const blok = zeilen.slice(i, ende);
    const nameZ = blok.find((z) => /^\s{2}(- |\s{2})name:/.test(z));
    const name = nameZ ? YAML.parse(nameZ.replace(/^\s*-?\s*name:/, "x:")).x : null;
    if (name != null && norm(name) === norm(canonical)) {
      const ai = blok.findIndex((z) => /^\s{4}aliase:/.test(z));
      if (ai >= 0) {
        const alt = YAML.parse(blok[ai].replace(/^\s*aliase:/, "x:")).x ?? [];
        if (!Array.isArray(alt)) throw new Error(`aliase kod „${name}“ nije popis u jednom retku`);
        zeilen[i + ai] = `    aliase: ${flowListe([...alt, alias])}`;
      } else {
        const ni = blok.indexOf(nameZ);
        zeilen.splice(i + ni + 1, 0, `    aliase: ${flowListe([alias])}`);
      }
      fs.writeFileSync(pfad, zeilen.join("\n"));
      return;
    }
    i = ende - 1;
  }
  throw new Error(`odgovor „${canonical}“ nije nađen`);
}

// ---------- upis: katalog ----------
function katalogUpis(pfad, r) {
  const d = lesenYaml(pfad);
  const ant = d.antworten ?? [];
  if (r.kind === "dauerhaft") {
    const max = ant.reduce((m, a) => Math.max(m, Number(String(a.code).slice(-3))), 0);
    const aliase = norm(r.display) !== norm(r.canonical) ? [r.display] : [];
    ant.push({ code: `${d.code}_${String(max + 1).padStart(3, "0")}`, name: r.canonical, aliase, pv_monat: null, status: `Spieler ${heute()}` });
  } else {
    const ziel = ant.find((a) => norm(a.name) === norm(r.canonical)) ?? ant.find((a) => (a.aliase ?? []).some((t) => norm(t) === norm(r.canonical)));
    if (!ziel) throw new Error(`odgovor „${r.canonical}“ nije nađen`);
    ziel.aliase = [...(ziel.aliase ?? []), r.display];
  }
  d.antworten = sortierenAntworten(ant);
  d.stand = heute();
  schreibenYaml(pfad, FRAGE_KOPF, d);
}

// ---------- preuzimanje jedne odluke ----------
export async function uebernehmen(id, { nurMarkieren = false } = {}) {
  const [r] = await rest(`answer_rules?select=id,question_id,kind,display,canonical,yaml_done_at&id=eq.${Number(id)}`);
  if (!r) throw new Error("odluka ne postoji");
  if (r.yaml_done_at) return { id: r.id, ergebnis: "već označeno" };
  let ergebnis = "samo označeno";
  if (!nurMarkieren) {
    const z = finden(r.question_id);
    if (!z) throw new Error(`pitanje ${r.question_id} nije nađeno u content/ – „Samo označi“ ako je namjerno`);
    const f = lesenFrage(z);
    const vec =
      r.kind === "dauerhaft" ? enthalten(f.antworten, r.canonical) : (() => {
        const ziel = antwortVon(f.antworten, r.canonical);
        return ziel && enthalten([ziel], r.display);
      })();
    if (vec) ergebnis = "već u YAML-u – označeno";
    else {
      if (z.art === "katalog") katalogUpis(z.pfad, r);
      else if (r.kind === "dauerhaft") textDauerhaft(z.pfad, r.canonical, r.display);
      else textAlias(z.pfad, r.canonical, r.display);
      ergebnis = `upisano u ${path.relative(CONTENT, z.pfad).replace(/\\/g, "/")}`;
    }
  }
  await rest(`answer_rules?id=eq.${r.id}`, { method: "PATCH", headers: { Prefer: "return=minimal" }, body: JSON.stringify({ yaml_done_at: new Date().toISOString() }) });
  return { id: r.id, ergebnis };
}

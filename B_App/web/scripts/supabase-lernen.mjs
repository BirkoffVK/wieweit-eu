// Sprint 52 / 55 (odluke Kresimira 2. 12. 2026): sadržaj modula „Lernen“ u Supabase – paket po šifri pojma (Master 0: njemački izvor, hr/en prijevodi).
// Izvor: content/lernen/ (begriffe.tsv, wortliste_de/hr.tsv, schreibweise_<jezik>.tsv, saetze_<jezik>.tsv, fragen.tsv + fragen_<jezik>.tsv)
// i public/daten/lernen.json (stanice i zone – npm run lernen). Upis = upsert (ponovno pokretanje samo osvježi retke).
//
// Pokretanje (Kresimir, iz B_App/web; najprije migracija 20261202120000_sprint52_lernen_inhalt.sql):
//   npm run supabase:lernen -- --trocken   ← samo pregled (broj redaka po tablici), ništa se ne šalje
//   npm run supabase:lernen                ← upis u lern_begriffe, lern_woerter, lern_saetze, lern_fragen, lern_fragen_text, lern_stationen
//
// Potrebno u .env.local (ne ide u git): NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const LERNEN = path.resolve(WEB, "..", "content", "lernen");
const TROCKEN = process.argv.includes("--trocken");
const SPRACHEN = ["de", "hr", "en"];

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
function tsv(datei) {
  const p = path.join(LERNEN, datei);
  if (!fs.existsSync(p)) return [];
  const [kopf, ...zeilen] = fs.readFileSync(p, "utf8").replace(/^﻿/, "").split(/\r?\n/).filter((z) => z.trim());
  const h = kopf.split("\t");
  return zeilen.map((z) => Object.fromEntries(z.split("\t").map((v, i) => [h[i], v.trim()])));
}
const liste = (s) => (s ?? "").split("|").map((v) => v.trim()).filter(Boolean);
const leer = (s) => (s === "" || s == null ? null : s);

// ---------- retci ----------
const daten = JSON.parse(fs.readFileSync(path.join(WEB, "public", "daten", "lernen.json"), "utf8"));
const zoneVon = new Map(daten.stationen.flatMap((s) => s.kods.map((k) => [k, s.zone])));
const gleichVon = new Map(daten.begriffe.map((b) => [b.kod, b.gleich ?? []])); // sinonimi + vidski par (migracija …150000)
const begriffe = tsv("begriffe.tsv").map((b) => ({
  kod: b.kod,
  vrsta: b.vrsta,
  podrucje: b.podrucje,
  zone: zoneVon.get(b.kod) ?? null,
  meaning: leer(b.meaning),
  znacenje_hr: leer(b.znacenje),
  napomena: leer(b.napomena),
  gleich: gleichVon.get(b.kod) ?? [],
}));
const kodSet = new Set(begriffe.map((b) => b.kod));

const woerter = [];
const liste_wort = { de: new Map(tsv("wortliste_de.tsv").map((x) => [x.kod, x])), hr: new Map(tsv("wortliste_hr.tsv").map((x) => [x.kod, x])) };
for (const sp of SPRACHEN) {
  for (const s of tsv(`schreibweise_${sp}.tsv`)) {
    if (!kodSet.has(s.kod)) continue;
    const w = liste_wort[sp]?.get(s.kod);
    woerter.push({
      kod: s.kod,
      sprache: sp,
      lema: w?.lema || s.lemma || s.anzeige,
      anzeige: s.anzeige,
      oblik: leer(w?.oblik),
      razina: leer(w?.razina),
      cestoca: w?.cestoca ? Number(w.cestoca) || null : null,
      falsch: liste(s.falsch),
      napomena: leer(w?.napomena),
    });
  }
}

const saetze = [];
for (const sp of SPRACHEN)
  for (const z of tsv(`saetze_${sp}.tsv`)) {
    if (!z.satz_id || !kodSet.has(z.kod)) continue;
    saetze.push({
      satz_id: z.satz_id,
      sprache: sp,
      kod: z.kod,
      satz: z.satz,
      loesung: z.loesung,
      ablenker: liste(z.ablenker).map((t) => {
        const i = t.indexOf(":");
        return i > 0 ? { kod: t.slice(0, i), form: t.slice(i + 1) } : { kod: null, form: t };
      }),
    });
  }

const fragen = tsv("fragen.tsv")
  .filter((f) => kodSet.has(f.kod))
  .map((f) => ({ frage_id: f.frage_id, kod: f.kod, ablenker: liste(f.ablenker) }));
const fragenSet = new Set(fragen.map((f) => f.frage_id));
const fragenText = [];
for (const sp of SPRACHEN)
  for (const t of tsv(`fragen_${sp}.tsv`)) {
    if (!fragenSet.has(t.frage_id)) continue;
    fragenText.push({ frage_id: t.frage_id, sprache: sp, text: t.text, ablenker: t.ablenker ? liste(t.ablenker) : null });
  }

const stationen = daten.stationen.map((s) => ({ id: s.id, linie: s.linie, zone: s.zone, nr: s.nr, kods: s.kods, orte: s.ort ?? {} }));

const TABELLEN = [
  ["lern_begriffe", "kod", begriffe],
  ["lern_woerter", "kod,sprache", woerter],
  ["lern_saetze", "satz_id,sprache", saetze],
  ["lern_fragen", "frage_id", fragen],
  ["lern_fragen_text", "frage_id,sprache", fragenText],
  ["lern_stationen", "id", stationen],
];
for (const [t, , rows] of TABELLEN) console.log(`supabase:lernen: ${t.padEnd(17)} ${rows.length} redaka`);
if (TROCKEN) {
  console.log("supabase:lernen: --trocken – ništa nije poslano");
  process.exit(0);
}

// ---------- upis (upsert po primarnom ključu, u paketima) ----------
const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("supabase:lernen: nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY u web/.env.local");
const PAKET = 500;
for (const [t, pk, rows] of TABELLEN) {
  for (let i = 0; i < rows.length; i += PAKET) {
    const teil = rows.slice(i, i + PAKET).map((r) => ({ ...r, geaendert: new Date().toISOString() }));
    const res = await fetch(`${URL_}/rest/v1/${t}?on_conflict=${pk}`, {
      method: "POST",
      headers: { apikey: KEY, Authorization: `Bearer ${KEY}`, "Content-Type": "application/json", Prefer: "resolution=merge-duplicates,return=minimal" },
      body: JSON.stringify(teil),
    });
    if (!res.ok) throw new Error(`supabase:lernen: ${t} ${res.status} ${await res.text()}`);
    process.stdout.write(`  ${t}: ${Math.min(i + PAKET, rows.length)}/${rows.length}\r`);
  }
  process.stdout.write("\n");
}
console.log("supabase:lernen: gotovo");

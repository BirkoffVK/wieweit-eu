// Sprint 59-04 (odluke Kresimira 3. i 4. 12. 2026): Katalog pitanja (njemački master) iz content/katalog/e<NN>/ u Supabase.
// Izvor: e<NN>/gruppen.yaml, e<NN>/klassifizierung.tsv (Sprint 54), e<NN>/GG/GG.PP.QQ.yaml. Upis = upsert po šifri (ponovno pokretanje samo osvježi retke).
// Ide sve sa statusom (entwurf / pruefen / bereit …); igra kasnije uzima samo bereit.
//
// Pokretanje (Kresimir, iz B_App/web; najprije migracija 20261204100000_sprint59_03_katalog.sql):
//   npm run supabase:katalog -- --trocken          ← samo broj redaka po tablici, ništa se ne šalje
//   npm run supabase:katalog                       ← sva izdanja (e01, e02 …)
//   npm run supabase:katalog -- --edition 02       ← samo jedno izdanje
//
// Potrebno u .env.local (ne ide u git): NEXT_PUBLIC_SUPABASE_URL i SUPABASE_SECRET_KEY (sb_secret_…).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import * as yaml from "js-yaml";

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const KATALOG = path.resolve(WEB, "..", "content", "katalog");
const TROCKEN = process.argv.includes("--trocken");
const i = process.argv.indexOf("--edition");
const NUR = i > 0 ? String(process.argv[i + 1]).replace(/^e/i, "").padStart(2, "0") : null;
const SPRACHE = "de";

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
const leer = (v) => (v === "" || v === undefined ? null : v);
const datum = (v) => (v instanceof Date ? v.toISOString().slice(0, 10) : leer(v) == null ? null : String(v));
const text = (v) => (v == null ? null : String(v));
const zahl = (v) => (v == null || v === "" ? null : Number(v));
const lesen = (p) => yaml.load(fs.readFileSync(p, "utf8"));

const T = { editionen: [], gruppen: [], fragen: [], fragen_text: [], antworten: [], antworten_text: [], objave: [] };
const editionen = fs.readdirSync(KATALOG).filter((e) => /^e\d\d$/.test(e) && (!NUR || e === `e${NUR}`)).sort();

for (const e of editionen) {
  const ed = e.slice(1);
  const dir = path.join(KATALOG, e);
  T.editionen.push({ edition: ed, name: `ed_${ed}` });

  // grupe i podgrupe
  const gr = fs.existsSync(path.join(dir, "gruppen.yaml")) ? lesen(path.join(dir, "gruppen.yaml")) ?? {} : {};
  const bereichVon = new Map();
  for (const [g, gv] of Object.entries(gr)) {
    T.gruppen.push({ edition: ed, kod: g, ober: null, name: text(gv?.name) ?? g, bereich: leer(gv?.bereich) });
    bereichVon.set(g, leer(gv?.bereich));
    for (const [ug, uv] of Object.entries(gv?.untergruppen ?? {}))
      T.gruppen.push({ edition: ed, kod: ug, ober: g, name: text(uv?.name ?? uv) ?? ug, bereich: leer(uv?.bereich) ?? leer(gv?.bereich) });
  }

  // pripadnost (Sprint 54)
  const kl = new Map();
  const klp = path.join(dir, "klassifizierung.tsv");
  if (fs.existsSync(klp))
    for (const z of fs.readFileSync(klp, "utf8").split(/\r?\n/).slice(1)) {
      const [code, geltung, art, vorlage] = z.split("\t");
      if (code) kl.set(code.trim(), { geltung: leer(geltung?.trim()), antworten_art: leer(art?.trim()), vorlage: leer(vorlage?.trim()) });
    }

  for (const g of fs.readdirSync(dir).filter((x) => /^\d\d$/.test(x)).sort())
    for (const f of fs.readdirSync(path.join(dir, g)).filter((x) => /^\d\d\.\d\d\.\d\d\.yaml$/.test(x)).sort()) {
      const q = lesen(path.join(dir, g, f));
      const code = String(q.code);
      const k = kl.get(code) ?? {};
      const meta = {};
      for (const key of ["entfernt", "umbenannt"]) if (q[key] != null) meta[key] = q[key];
      T.fragen.push({
        edition: ed,
        code,
        gruppe: String(q.gruppe ?? code.slice(0, 2)),
        untergruppe: String(q.untergruppe ?? code.slice(0, 5)),
        bereich: leer(q.bereich),
        typ: leer(q.typ),
        komplett: q.komplett == null ? null : !!q.komplett,
        kurzliste: !!q.kurzliste,
        modus: leer(q.modus),
        status: String(q.status ?? "entwurf"),
        freigabe: !!q.freigabe,
        status_katalog: leer(q.status_katalog),
        leichtigkeit: zahl(q.leichtigkeit),
        geltung: k.geltung ?? null,
        antworten_art: k.antworten_art ?? null,
        vorlage: k.vorlage ?? null,
        quelle: leer(q.quelle),
        stand: datum(q.stand),
        entstanden: q.entstanden ?? null,
        meta,
      });
      T.fragen_text.push({ edition: ed, code, sprache: SPRACHE, frage: String(q.frage), grenzen: text(leer(q.grenzen)), frage_quelle: text(leer(q.frage_quelle)) });
      for (const o of q.veroeffentlicht ?? [])
        T.objave.push({ edition: ed, code, spiel: String(o.spiel ?? "de"), tag: Number(o.tag), datum: datum(o.datum) });
      for (const a of q.antworten ?? []) {
        const ac = String(a.code);
        T.antworten.push({ edition: ed, code: ac, frage_code: code, status: String(a.status ?? "Aktivno"), jackpot: !!a.jackpot, neu: text(leer(a.neu)) });
        T.antworten_text.push({
          edition: ed,
          code: ac,
          sprache: SPRACHE,
          name: String(a.name),
          aliase: (a.aliase ?? []).map(String),
          artikel: text(leer(a.artikel)),
          pv_monat: zahl(a.pv_monat),
          pv_quelle: leer(a.pv_quelle),
          pv_hinweis: leer(a.pv_hinweis),
          pv_zeitraum: text(leer(q.pv_zeitraum)),
          pv_excel: zahl(a.pv_excel),
        });
      }
    }
}

// redoslijed zbog stranih ključeva; pk = on_conflict
const TABELLEN = [
  ["katalog_editionen", "edition", T.editionen],
  ["katalog_gruppen", "edition,kod", T.gruppen],
  ["katalog_fragen", "edition,code", T.fragen],
  ["katalog_fragen_text", "edition,code,sprache", T.fragen_text],
  ["katalog_antworten", "edition,code", T.antworten],
  ["katalog_antworten_text", "edition,code,sprache", T.antworten_text],
  ["katalog_objave", "edition,code,spiel,tag", T.objave],
];
for (const [t, , rows] of TABELLEN) console.log(`supabase:katalog: ${t.padEnd(23)} ${rows.length} redaka`);
if (TROCKEN) process.exit(0);

const env = envLaden();
const URL_ = env.NEXT_PUBLIC_SUPABASE_URL;
const KEY = env.SUPABASE_SECRET_KEY;
if (!URL_ || !KEY) throw new Error("supabase:katalog: u .env.local nedostaje NEXT_PUBLIC_SUPABASE_URL ili SUPABASE_SECRET_KEY");
const PAKET = 500;
const sada = new Date().toISOString();
for (const [t, pk, rows] of TABELLEN) {
  for (let n = 0; n < rows.length; n += PAKET) {
    const teil = t === "katalog_editionen" || t === "katalog_objave" ? rows.slice(n, n + PAKET) : rows.slice(n, n + PAKET).map((r) => ({ ...r, geaendert: sada }));
    const res = await fetch(`${URL_}/rest/v1/${t}?on_conflict=${pk}`, {
      method: "POST",
      headers: { apikey: KEY, Authorization: `Bearer ${KEY}`, "Content-Type": "application/json", Prefer: "resolution=merge-duplicates,return=minimal" },
      body: JSON.stringify(teil),
    });
    if (!res.ok) throw new Error(`supabase:katalog: ${t} ${res.status} ${await res.text()}`);
    process.stdout.write(`  ${t}: ${Math.min(n + PAKET, rows.length)}/${rows.length}\r`);
  }
  process.stdout.write("\n");
}
console.log("supabase:katalog: gotovo – provjera u SQL Editoru:");
console.log("  select edition, count(*) from katalog_fragen group by 1 order by 1;");
console.log("  select edition, count(*) from katalog_antworten group by 1 order by 1;");

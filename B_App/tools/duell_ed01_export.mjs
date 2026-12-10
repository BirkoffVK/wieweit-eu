// Sprint 77-01 (10. 12. 2026): duel ed_01 iz baze u datoteke prije brisanja iz baze.
// Izlaz: ../_arhiva/duell-ed01/duell_ed01_<tema>.json (korijen projekta) (pitanje + odgovori + tekstovi na svim jezicima) i kontrola.json.
// Čita bazu samo za čitanje: npx supabase db query --remote --read-only (iz B_App).
// Pokretanje (iz B_App): node tools/duell_ed01_export.mjs
import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const IZLAZ = "../_arhiva/duell-ed01"; // korijen projekta, ne ide u git
const DIO = 1500;
const tmp = join(tmpdir(), `duell_ed01_${process.pid}.sql`);

function upit(sql) {
  writeFileSync(tmp, sql);
  const out = execFileSync("npx", ["supabase", "db", "query", "--remote", "--read-only", "-f", tmp], {
    encoding: "utf8",
    maxBuffer: 512 * 1024 * 1024,
    shell: true,
    stdio: ["ignore", "pipe", "ignore"],
  });
  const red = JSON.parse(out).rows[0];
  return red[Object.keys(red)[0]];
}

const texte = (kod) =>
  `(select json_object_agg(t.sprache, json_build_object('text', t.text, 'erklaerung', t.erklaerung, 'qa', t.qa, 'version', t.version))
      from public.duell_texte t where t.code = ${kod})`;

const dio = (tema, zadnji) => `
select coalesce(json_agg(q order by q.id), '[]'::json) from (
  select f.id, f.liga, f.typ, f.bereich, f.schwierigkeit, f.thema, f.quelle, f.paket, f.katalog_code, f.sprache, f.aktiv, f.pruefung,
         ${texte("f.id")} as texte,
         (select json_agg(json_build_object('nr', o.nr, 'code', o.code, 'richtig', o.richtig, 'texte', ${texte("o.code")}) order by o.nr)
            from public.duell_optionen o where o.frage_id = f.id) as optionen
    from public.duell_fragen f
   where f.edition = 'ed_01' and f.thema = '${tema}' and f.id > '${zadnji}'
   order by f.id
   limit ${DIO}) q;`;

mkdirSync(IZLAZ, { recursive: true });
const baza = upit(`
select json_build_object(
  'teme', (select json_object_agg(thema, n) from (select thema, count(*) n from public.duell_fragen where edition = 'ed_01' group by 1) x),
  'optionen', (select count(*) from public.duell_optionen o join public.duell_fragen f on f.id = o.frage_id where f.edition = 'ed_01'),
  'texte', (select json_object_agg(sprache, n) from (select sprache, count(*) n from public.duell_texte where code like 'D-%' group by 1) x));`);

const kontrola = { izvezeno: new Date().toISOString(), baza, datoteke: {}, ukupno: { fragen: 0, optionen: 0, texte: {} } };
for (const tema of Object.keys(baza.teme).sort()) {
  const sve = [];
  let zadnji = "";
  for (;;) {
    const r = upit(dio(tema, zadnji));
    sve.push(...r);
    process.stdout.write(`tema ${tema}: ${sve.length}/${baza.teme[tema]}\r`);
    if (r.length < DIO) break;
    zadnji = r[r.length - 1].id;
  }
  const dat = `duell_ed01_${tema}.json`;
  writeFileSync(join(IZLAZ, dat), JSON.stringify(sve, null, 1));
  let opt = 0;
  for (const f of sve) {
    for (const s of Object.keys(f.texte ?? {})) kontrola.ukupno.texte[s] = (kontrola.ukupno.texte[s] ?? 0) + 1;
    for (const o of f.optionen ?? []) {
      opt++;
      for (const s of Object.keys(o.texte ?? {})) kontrola.ukupno.texte[s] = (kontrola.ukupno.texte[s] ?? 0) + 1;
    }
  }
  kontrola.datoteke[dat] = { fragen: sve.length, optionen: opt };
  kontrola.ukupno.fragen += sve.length;
  kontrola.ukupno.optionen += opt;
  console.log(`tema ${tema}: ${sve.length} pitanja, ${opt} odgovora`);
}
rmSync(tmp, { force: true });

const fr = Object.values(baza.teme).reduce((a, b) => a + b, 0);
kontrola.slaze_se =
  kontrola.ukupno.fragen === fr &&
  kontrola.ukupno.optionen === baza.optionen &&
  Object.entries(baza.texte).every(([s, n]) => kontrola.ukupno.texte[s] === n);
writeFileSync(join(IZLAZ, "kontrola.json"), JSON.stringify(kontrola, null, 1));
console.log(kontrola.slaze_se ? "KONTROLA OK" : "KONTROLA SE NE SLAŽE", JSON.stringify(kontrola.ukupno));

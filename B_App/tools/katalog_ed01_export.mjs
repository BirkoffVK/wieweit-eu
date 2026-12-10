// Sprint 77 (10. 12. 2026, Kresimir: „ed_01 van iz baze“): katalog Vožnje ed_01 iz baze u datoteke prije brisanja iz baze.
// Izlaz: ../_arhiva/katalog-ed01/katalog_ed01_<grupa>.json (korijen projekta) (pitanje + tekstovi + odgovori s tekstovima na svim jezicima),
// katalog_ed01_gruppen.json (nazivi grupa ed_01), kontrola.json. Čita bazu samo za čitanje (npx supabase db query --remote --read-only).
// Pokretanje (iz B_App): node tools/katalog_ed01_export.mjs
import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const IZLAZ = "../_arhiva/katalog-ed01"; // korijen projekta, ne ide u git
const tmp = join(tmpdir(), `katalog_ed01_${process.pid}.sql`);

function upit(sql) {
  writeFileSync(tmp, sql);
  const out = execFileSync("npx", ["supabase", "db", "query", "--remote", "--read-only", "-f", tmp], {
    encoding: "utf8",
    maxBuffer: 1024 * 1024 * 1024,
    shell: true,
    stdio: ["ignore", "pipe", "ignore"],
  });
  const red = JSON.parse(out).rows[0];
  return red[Object.keys(red)[0]];
}

// jedna grupa: pitanja s tekstovima, stupnjem težine i odgovorima (s tekstovima po jeziku)
const DIO = 20; // pitanja po upitu (veliki odgovor servera → 502)
const grupa = (g, zadnji) => `
select coalesce(json_agg(q order by q.code), '[]'::json) from (
  select to_jsonb(f) - 'edition' as frage,
         (select json_object_agg(t.sprache, to_jsonb(t) - 'edition' - 'zielgruppe' - 'code' - 'sprache')
            from public.katalog_fragen_text t where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code) as texte,
         (select to_jsonb(s) - 'kat_id' from public.katalog_stufen s where s.kat_id = f.kat_id) as stufe,
         (select json_agg(json_build_object('antwort', to_jsonb(a) - 'edition' - 'zielgruppe' - 'frage_code',
                   'texte', (select json_object_agg(x.sprache, to_jsonb(x) - 'edition' - 'zielgruppe' - 'code' - 'sprache')
                               from public.katalog_antworten_text x where x.edition = a.edition and x.zielgruppe = a.zielgruppe and x.code = a.code))
                 order by a.code)
            from public.katalog_antworten a where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code) as antworten,
         f.code
    from public.katalog_fragen f
   where f.edition = '01' and f.gruppe = '${g}' and f.code > '${zadnji}'
   order by f.code
   limit ${DIO}) q;`;

mkdirSync(IZLAZ, { recursive: true });
const baza = upit(`
select json_build_object(
  'grupe', (select json_object_agg(gruppe, n) from (select gruppe, count(*) n from public.katalog_fragen where edition = '01' group by 1) x),
  'antworten', (select count(*) from public.katalog_antworten where edition = '01'),
  'fragen_texte', (select json_object_agg(sprache, n) from (select sprache, count(*) n from public.katalog_fragen_text where edition = '01' group by 1) x),
  'antworten_texte', (select json_object_agg(sprache, n) from (select sprache, count(*) n from public.katalog_antworten_text where edition = '01' group by 1) x));`);

const kontrola = { izvezeno: new Date().toISOString(), baza, datoteke: {}, ukupno: { fragen: 0, antworten: 0, fragen_texte: {}, antworten_texte: {} } };
const plus = (o, k) => (o[k] = (o[k] ?? 0) + 1);
for (const g of Object.keys(baza.grupe).sort()) {
  const r = [];
  for (let zadnji = ""; ; ) {
    const dio = upit(grupa(g, zadnji));
    r.push(...dio);
    if (dio.length < DIO) break;
    zadnji = dio[dio.length - 1].code;
  }
  let odg = 0;
  for (const q of r) {
    for (const s of Object.keys(q.texte ?? {})) plus(kontrola.ukupno.fragen_texte, s);
    for (const a of q.antworten ?? []) {
      odg++;
      for (const s of Object.keys(a.texte ?? {})) plus(kontrola.ukupno.antworten_texte, s);
    }
    delete q.code;
  }
  const dat = `katalog_ed01_${g}.json`;
  writeFileSync(join(IZLAZ, dat), JSON.stringify(r, null, 1));
  kontrola.datoteke[dat] = { fragen: r.length, antworten: odg };
  kontrola.ukupno.fragen += r.length;
  kontrola.ukupno.antworten += odg;
  console.log(`grupa ${g}: ${r.length} pitanja, ${odg} odgovora`);
}
writeFileSync(join(IZLAZ, "katalog_ed01_gruppen.json"),
  JSON.stringify(upit(`select coalesce(json_agg(to_jsonb(g) order by g.kod), '[]'::json) from public.katalog_gruppen g where g.edition = '01';`), null, 1));
rmSync(tmp, { force: true });

const isto = (a, b) => Object.keys({ ...a, ...b }).every((k) => a[k] === b[k]);
kontrola.slaze_se =
  kontrola.ukupno.fragen === Object.values(baza.grupe).reduce((x, y) => x + y, 0) &&
  kontrola.ukupno.antworten === baza.antworten &&
  isto(kontrola.ukupno.fragen_texte, baza.fragen_texte) &&
  isto(kontrola.ukupno.antworten_texte, baza.antworten_texte);
writeFileSync(join(IZLAZ, "kontrola.json"), JSON.stringify(kontrola, null, 1));
console.log(kontrola.slaze_se ? "KONTROLA OK" : "KONTROLA SE NE SLAŽE", JSON.stringify(kontrola.ukupno));

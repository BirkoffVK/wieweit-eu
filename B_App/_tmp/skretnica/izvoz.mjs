// Sprint 99-02: izvoz izvornih duel pitanja za ocjenu Skretnice (po izvoru, izdanju i temi – nikad cijela tablica)
// node _tmp/skretnica/izvoz.mjs            → _tmp/skretnica/izvor/<IZVOR>.json
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const DIR = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Z]:)/, '$1'));
const IZVORI = [
  { izvor: 'GB3', zg: 'en-GB', ed: 'ed_03' },
  { izvor: 'GB', zg: 'en-GB', ed: 'ed_02' },
  { izvor: 'DE', zg: 'de-DE', ed: 'ed_02' },
  { izvor: 'HR', zg: 'hr-HR', ed: 'ed_02' },
];
const izlaz = path.join(DIR, 'izvor');
fs.mkdirSync(izlaz, { recursive: true });

function upit(sql) {
  const f = path.join(DIR, '_upit.sql');
  fs.writeFileSync(f, sql);
  const out = execFileSync('npx', ['supabase', 'db', 'query', '--remote', '--read-only', '-f', f],
    { encoding: 'utf8', maxBuffer: 256 * 1024 * 1024, shell: true });
  return JSON.parse(out.slice(out.indexOf('{'))).rows;
}

for (const { izvor, zg, ed } of IZVORI) {
  const cilj = path.join(izlaz, `${izvor}.json`);
  if (fs.existsSync(cilj)) { console.log(izvor, 'postoji – preskačem'); continue; }
  const sve = [];
  for (let tema = 1; tema <= 24; tema++) {
    const t = String(tema).padStart(2, '0');
    const rows = upit(`
      select f.id, f.bereich, f.thema, q.text frage,
        (select json_agg(json_build_object('nr', o.nr, 'r', o.richtig, 't', x.text) order by o.nr)
           from public.duell_optionen o join public.duell_texte x on x.code = o.code and x.sprache = f.sprache
          where o.frage_id = f.id) opt
        from public.duell_fragen f
        join public.weiche_fragen w on w.frage_id = f.id and w.grund is null
        join public.duell_texte q on q.code = f.id and q.sprache = f.sprache
       where f.zielgruppe = '${zg}' and f.edition = '${ed}' and f.aktiv and f.thema = '${t}'
       order by f.id;`);
    sve.push(...rows);
    process.stdout.write(`${izvor} ${t}: ${rows.length}  `);
  }
  fs.writeFileSync(cilj, JSON.stringify(sve));
  console.log(`\n${izvor}: ${sve.length} pitanja`);
}

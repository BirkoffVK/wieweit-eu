// Ukrajinska pitanja V4 (Haiku: prijevod/izlaz/ukpit__*.txt) → katalog_fragen_text sprache 'uk'.
import fs from 'fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/dopuna_ir/v4/prijevod/izlaz/';
const pit = JSON.parse(fs.readFileSync('C:/B_U_26/wieweit-eu/B_App/_tmp/dopuna_ir/v4/poznatost/ulaz.json', 'utf8')).map(p => p.code);
const red = {};
for (const f of fs.readdirSync(D).filter(f => f.startsWith('ukpit__')))
  for (const l of fs.readFileSync(D + f, 'utf8').split('\n')) { const s = l.split('\t'); if (s.length >= 3 && pit.includes(s[0].trim())) red[s[0].trim()] = { c: s[0].trim(), f: s[1].trim(), g: s[2].trim() }; }
const fali = pit.filter(c => !red[c]); console.log('pitanja', Object.keys(red).length, 'fali', fali);
const los = Object.values(red).filter(r => /[a-zA-Z]{4,}/.test(r.f) || !/[\u0400-\u04FF]/.test(r.f)); console.log('latinica u pitanju', los.map(r => r.c + ' ' + r.f));
const data = JSON.stringify(Object.values(red)).replace(/'/g, "''");
fs.writeFileSync('C:/B_U_26/wieweit-eu/B_App/supabase/migrations/20261216235400_ir_v4_pitanja_uk.sql',
 `-- IR pl-V4: pitanja na ukrajinskom (Haiku Batch, pregled Claude). Generira _tmp/dopuna_ir/v4/sql_uk_pitanja.mjs\nbegin;\n`
 + `insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, version, qa)\n`
 + `select '03', 'pl-V4', x.c, 'uk', x.f, x.g, 1, '00' from jsonb_to_recordset('${data}'::jsonb) as x(c text, f text, g text)\n`
 + `on conflict do nothing;\ncommit;\n`);

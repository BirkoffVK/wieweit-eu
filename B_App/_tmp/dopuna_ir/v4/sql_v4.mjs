// SQL za upis novih odgovora V4 (ciscenje/novo_claude+claude_ua.json) u ed 03, pl-V4, tekst pl. pv 400 (dugi rep).
import fs from 'fs';
const d = JSON.parse(fs.readFileSync('ciscenje/novo_claude+claude_ua.json', 'utf8'));
const mx = JSON.parse(fs.readFileSync('max.json', 'utf8'));
const MIG = 'C:/B_U_26/wieweit-eu/B_App/supabase/migrations/';
const PREF = '20261216233000_ir_v4_dopuna';
const HINW = 'Dopuna dugi rep (Sonnet + Ukrajina, Claude pregled), 2026-12-16';
const red = [];
for (const k of Object.keys(d).sort()) { let n = mx[k]; if (n == null) throw k;
  for (const a of d[k]) { n++; red.push({ c: `${k}_${String(n).padStart(3, '0')}`, f: k, n: a[0], a: a.slice(1, 6) }); } }
fs.writeFileSync('upis_novi.json', JSON.stringify(red));
let i = 0;
for (let s = 0; s < red.length; s += 2500) {
  const data = JSON.stringify(red.slice(s, s + 2500)).replace(/'/g, "''");
  const w = `with d as (select * from jsonb_to_recordset('${data}'::jsonb) as x(c text, f text, n text, a text[]))\n`;
  const q = `-- IR pl-V4: dopuna dugog repa, dio ${++i}. Generira _tmp/dopuna_ir/v4/sql_v4.mjs\nbegin;\n`
   + `insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, version, qa, aktiv, quelle_sprache)\n${w}select '03', 'pl-V4', c, f, 'Aktivno', false, 1, '00', true, 'pl' from d on conflict do nothing;\n`
   + `${w}insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)\n`
   + `select '03', 'pl-V4', d.c, 'pl', d.n, coalesce(d.a, '{}'), 400, 'schaetzung', '${HINW}', 1, '00' from d\n`
   + `join public.katalog_antworten k on k.edition = '03' and k.zielgruppe = 'pl-V4' and k.code = d.c\non conflict (edition, zielgruppe, code, sprache) do nothing;\ncommit;\n`;
  const p = `${MIG}${PREF}_${String(i).padStart(2, '0')}.sql`; fs.writeFileSync(p, q); console.log(p, (fs.statSync(p).size / 1024) | 0, 'KB');
}
console.log('novih', red.length);

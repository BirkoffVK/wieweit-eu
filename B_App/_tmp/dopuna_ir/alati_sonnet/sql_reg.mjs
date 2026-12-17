// 17. 12. 2026 (kopija jie/sql_jie.mjs, opće): <mapa>/ciscenje/novo_claude.json → SQL u migrations/, ed 03, pv 400; <mapa>/upis_novi.json.
// node sql_reg.mjs <mapa> <zielgruppe> <jezik> <prefiks>
import fs from 'fs';
const [mapa, ZG, JEZ, PREF] = process.argv.slice(2);
const M = `C:/B_U_26/wieweit-eu/B_App/_tmp/dopuna_ir/${mapa}`;
const d = JSON.parse(fs.readFileSync(`${M}/ciscenje/novo_claude.json`, 'utf8'));
const mx = JSON.parse(fs.readFileSync(`${M}/max.json`, 'utf8'));
const MIG = 'C:/B_U_26/wieweit-eu/B_App/supabase/migrations/';
const HINW = `Dopuna dugi rep (Sonnet, Claude pregled), 2026-12-17 ${ZG}`;
const red = [];
for (const k of Object.keys(d).sort()) { let n = mx[k]; if (n == null) throw k;
  for (const a of d[k]) { n++; red.push({ c: `${k}_${String(n).padStart(3, '0')}`, f: k, n: a[0], a: a.slice(1, 6) }); } }
fs.writeFileSync(`${M}/upis_novi.json`, JSON.stringify(red));
let i = 0;
for (let s = 0; s < red.length; s += 2500) {
  const data = JSON.stringify(red.slice(s, s + 2500)).replace(/'/g, "''");
  const w = `with d as (select * from jsonb_to_recordset('${data}'::jsonb) as x(c text, f text, n text, a text[]))\n`;
  const q = `-- IR ${ZG}: dopuna dugog repa, dio ${++i}. Generira _tmp/dopuna_ir/alati_sonnet/sql_reg.mjs\nbegin;\n`
   + `insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, version, qa, aktiv, quelle_sprache)\n${w}select '03', '${ZG}', c, f, 'Aktivno', false, 1, '00', true, '${JEZ}' from d on conflict do nothing;\n`
   + `${w}insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)\n`
   + `select '03', '${ZG}', d.c, '${JEZ}', d.n, coalesce(d.a, '{}'), 400, 'schaetzung', '${HINW}', 1, '00' from d\n`
   + `join public.katalog_antworten k on k.edition = '03' and k.zielgruppe = '${ZG}' and k.code = d.c\non conflict (edition, zielgruppe, code, sprache) do nothing;\ncommit;\n`;
  const p = `${MIG}${PREF}_${String(i).padStart(2, '0')}.sql`; fs.writeFileSync(p, q); console.log(p, (fs.statSync(p).size / 1024) | 0, 'KB');
}
console.log('novih', red.length);

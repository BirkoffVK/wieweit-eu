// en-GB ed_02 → provjera izmjena i SQL (jedna transakcija), po uzoru na hr-HR/alati/sql_hrhr.py.
// Ulaz: _izvoz/<g>.tsv (de-DE ed_02 + en), izmjene/<g>.txt (agenti, format u PROMPT_en-GB.md), max.json (alati/max.sql, samo čitanje).
// Izlaz: provjera.txt (nalazi; SQL se ne piše dok ima grešaka) i supabase/migrations/20261210100000_engb_ed02.sql
// Pokretanje: node alati/sql_engb.mjs [grupe…]   (bez grupa = sve s izmjenama)
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/content/klassifikation/en-GB';
const OUT = 'C:/B_U_26/wieweit-eu/B_App/supabase/migrations/20261210100000_engb_ed02_1_kopija.sql';
const OUT2 = 'C:/B_U_26/wieweit-eu/B_App/supabase/migrations/20261210100100_engb_ed02_2_dodaci.sql';
const TP = { A: 20000, B: 6000, C: 2000, D: 600, E: 150, F: 40 };
const ZG = 'en-GB';

const mt = fs.readFileSync(`${D}/max.json`, 'utf8');
const MAX = {};
for (const r of JSON.parse(mt.slice(mt.indexOf('{\n'))).rows) MAX[`${r.art}:${r.k}`] = Number(r.n);

const grupe = process.argv.slice(2).length ? process.argv.slice(2)
  : fs.readdirSync(`${D}/izmjene`).filter((f) => /^\d\d\.txt$/.test(f)).map((f) => f.slice(0, 2)).sort();

const fehler = [], hinweise = [];
const kopija = [], upd = [], aus = [], ftext = [], plus = [], neu = [];
const stat = {};
for (const g of grupe) {
  // izvoz
  const fragen = {}, antw = {};
  for (const l of fs.readFileSync(`${D}/_izvoz/${g}.tsv`, 'utf8').split('\n').slice(1)) {
    if (!l) continue;
    const p = l.split('\t');
    if (p[0] === '#') fragen[p[1]] = { ug: p[2], en: p[6], gr: p[8], antw: [] };
    else { antw[p[1]] = { frage: p[0], aktiv: p[2] === '1', de: p[3], en: p[6], al: p[7] ? p[7].split('|') : [] }; fragen[p[0]].antw.push(p[1]); }
  }
  const s = (stat[g] = { kept: 0, replaced: 0, neuQ: 0, neuA: 0, A: 0, X: 0, plus: 0 });
  const entscheid = {}; const geaendert = new Set(); let curQ = null;
  const lines = fs.readFileSync(`${D}/izmjene/${g}.txt`, 'utf8').split(/\r?\n/);
  lines.forEach((l, i) => {
    const wo = `${g}:${i + 1}`;
    if (!l.trim() || l.startsWith('//') || l.startsWith('```')) return;
    const p = l.split(' | ').map((x) => x.trim());
    const head = p[0];
    if (head.startsWith('# ')) {
      curQ = null; const fc = head.slice(2).trim();
      if (!fragen[fc]) return fehler.push(`${wo} nepoznato pitanje ${fc}`);
      if (p[1] === 'OK') entscheid[fc] = 'ok'; else if (p[1] === 'NE_KOPIRATI') entscheid[fc] = 'ne'; else fehler.push(`${wo} # bez OK/NE_KOPIRATI`);
    } else if (head.startsWith('F ')) {
      const fc = head.slice(2).trim();
      if (!fragen[fc] || !p[1]) return fehler.push(`${wo} F neispravno`);
      ftext.push({ fc, en: p[1], gr: p[2] ?? '' });
    } else if (head.startsWith('A ')) {
      const ac = head.slice(2).trim();
      if (!antw[ac] || !p[1]) return fehler.push(`${wo} A neispravno (${ac})`);
      upd.push({ ac, en: p[1], al: (p[2] ?? '').split(';').map((x) => x.trim()).filter(Boolean) }); geaendert.add(ac); s.A++;
    } else if (head.startsWith('X ')) {
      const ac = head.slice(2).trim();
      if (!antw[ac]) return fehler.push(`${wo} X nepoznat odgovor ${ac}`);
      if (antw[ac].aktiv) { aus.push(ac); s.X++; }
    } else if (head.startsWith('+ ')) {
      const fc = head.slice(2).trim();
      if (!fragen[fc] || !TP[p[1]] || !p[2]) return fehler.push(`${wo} + neispravno`);
      plus.push({ fc, lvl: p[1], en: p[2], al: (p[3] ?? '').split(';').map((x) => x.trim()).filter(Boolean), de: p[4] || p[2] }); s.plus++;
    } else if (head.startsWith('Q NEU')) {
      if (p.length < 7 || !/^\d{2}\.\d{2}$/.test(p[1]) || p[1].slice(0, 2) !== g) return fehler.push(`${wo} Q neispravno`);
      curQ = { g, ug: p[1], l: Number(p[2]) || 5, gelt: p[3], de: p[4], en: p[5], gr: p[6], a: [] }; neu.push(curQ); s.neuQ++;
    } else if (TP[head]) {
      if (!curQ) return fehler.push(`${wo} odgovor bez Q NEU`);
      if (!p[1]) return fehler.push(`${wo} odgovor bez naziva`);
      curQ.a.push({ lvl: head, en: p[1], al: (p[2] ?? '').split(';').map((x) => x.trim()).filter(Boolean), de: p[3] || p[1] }); s.neuA++;
    } else fehler.push(`${wo} nepoznat redak: ${l.slice(0, 60)}`);
  });
  for (const fc of Object.keys(fragen)) {
    if (!entscheid[fc]) fehler.push(`${g} pitanje ${fc} bez odluke (#)`);
    else if (entscheid[fc] === 'ok') {
      kopija.push(fc); s.kept++;
      for (const ac of fragen[fc].antw) if (antw[ac].aktiv && !aus.includes(ac) && !antw[ac].en && !geaendert.has(ac)) fehler.push(`${g} ${ac} aktivan bez en naziva`);
    } else s.replaced++;
  }
  const nNe = Object.values(entscheid).filter((x) => x === 'ne').length;
  if (s.neuQ !== nNe) hinweise.push(`${g}: NE_KOPIRATI ${nNe}, novih pitanja ${s.neuQ}`);
  for (const q of neu.filter((x) => x.g === g)) {
    if (q.a.length < 30) hinweise.push(`${g} ${q.en}: samo ${q.a.length} odgovora`);
    const n = q.a.map((a) => a.en.toLowerCase()); const dup = n.filter((x, i) => n.indexOf(x) !== i);
    if (dup.length) fehler.push(`${g} ${q.en}: dvostruki odgovori ${[...new Set(dup)].join(', ')}`);
  }
  // en naziv jednak drugom aktivnom odgovoru istog pitanja
  for (const fc of kopija.filter((c) => c.startsWith(g))) {
    const imena = {};
    for (const ac of fragen[fc].antw) {
      if (!antw[ac].aktiv || aus.includes(ac)) continue;
      const u = upd.find((x) => x.ac === ac); const nm = (u ? u.en : antw[ac].en || '').toLowerCase();
      if (imena[nm]) hinweise.push(`${fc}: isti en naziv „${nm}“ (${imena[nm]}, ${ac}) – jedan isključiti?`); else imena[nm] = ac;
    }
  }
}

const bericht = [`en-GB provjera ${new Date().toISOString().slice(0, 16)}`, ...Object.entries(stat).map(([g, s]) => `${g}: zadržano ${s.kept}, zamijenjeno ${s.replaced} (novih pitanja ${s.neuQ}, odgovora ${s.neuA}), nazivi ${s.A}, isključeno ${s.X}, dodano ${s.plus}`),
  '', `GREŠKE (${fehler.length}):`, ...fehler, '', `NAPOMENE (${hinweise.length}):`, ...hinweise];
fs.writeFileSync(`${D}/provjera.txt`, bericht.join('\n') + '\n');
console.log(bericht.slice(0, Object.keys(stat).length + 1).join('\n'));
console.log(`greške ${fehler.length}, napomene ${hinweise.length} → provjera.txt`);
if (fehler.length) process.exit(1);

// ───────── SQL ─────────
const q = (s) => `'${String(s).replace(/'/g, "''")}'`;
const arr = (a) => (a.length ? `array[${a.map(q).join(',')}]::text[]` : `'{}'::text[]`);
const L = []; const w = (...x) => L.push(...x);
w(`-- en-GB ed_02 (Claude + Sonnet agenti, 9./10. 12. 2026): ciljna skupina engleski / UK. Izvor: B_App/content/klassifikation/en-GB/ (PROMPT_en-GB.md, izmjene/).`);
w(`--   1) kopija ${kopija.length} pitanja de-DE ed_02 → en-GB (svi tekstovi i odgovori, bez odobrenja)`);
w(`--   2) en nazivi i aliasi: ${upd.length} odgovora; svi en tekstovi en-GB → qa claude_1; ${ftext.length} izmijenjenih en pitanja`);
w(`--   3) ${aus.length} odgovora isključeno u en-GB · ${plus.length} novih odgovora uz zadržana pitanja`);
w(`--   4) ${neu.length} novih pitanja samo za en-GB (britanska zamjena za njemačka pitanja), de + en, posjećenost = procjena A–F`);
w('begin;', '');
w('create temp table en_kopija (code text primary key) on commit drop;');
w(`insert into en_kopija values ${kopija.map((c) => `(${q(c)})`).join(',')};`);
w(`insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,
       status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, version, qa, aktiv, geaendert, quelle_sprache)
select f.edition, '${ZG}', f.code, f.gruppe, f.untergruppe, f.bereich, f.typ, f.komplett, f.kurzliste, f.modus, f.status, false,
       f.status_katalog, f.leichtigkeit, f.geltung, f.antworten_art, f.vorlage, f.quelle, f.stand, f.entstanden, f.meta, 1, 'neu', f.aktiv, now(), f.quelle_sprache
  from public.katalog_fragen f join en_kopija k on k.code = f.code where f.zielgruppe = 'de-DE' and f.edition = '02';
insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
select t.edition, '${ZG}', t.code, t.sprache, t.frage, t.grenzen, t.frage_quelle, 1, t.qa, now()
  from public.katalog_fragen_text t join en_kopija k on k.code = t.code where t.zielgruppe = 'de-DE' and t.edition = '02';
insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
select a.edition, '${ZG}', a.code, a.frage_code, a.status, a.jackpot, a.neu, 1, a.qa, a.aktiv, now(), a.quelle_sprache
  from public.katalog_antworten a join en_kopija k on k.code = a.frage_code where a.zielgruppe = 'de-DE' and a.edition = '02';
insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis,
       pv_zeitraum, pv_excel, version, qa, geaendert)
select t.edition, '${ZG}', t.code, t.sprache, t.name, t.aliase, t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, 1, t.qa, now()
  from public.katalog_antworten_text t
  join public.katalog_antworten a on a.edition = t.edition and a.zielgruppe = t.zielgruppe and a.code = t.code
  join en_kopija k on k.code = a.frage_code
 where a.zielgruppe = 'de-DE' and a.edition = '02';`, '');
w('create temp table en_upd (code text primary key, name text not null, aliase text[] not null) on commit drop;');
for (let i = 0; i < upd.length; i += 400) w(`insert into en_upd values\n${upd.slice(i, i + 400).map((u) => `(${q(u.ac)},${q(u.en)},${arr(u.al)})`).join(',\n')};`);
w(`insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, version, qa, geaendert)
select '02', '${ZG}', u.code, 'en', u.name, u.aliase, d.pv_monat, d.pv_quelle, d.pv_hinweis, d.pv_zeitraum, 1, 'claude_1', now()
  from en_upd u join public.katalog_antworten_text d on d.edition = '02' and d.zielgruppe = '${ZG}' and d.code = u.code and d.sprache = 'de'
on conflict (edition, zielgruppe, code, sprache) do update
   set name = excluded.name, aliase = excluded.aliase, qa = 'claude_1', version = t.version + 1, geaendert = now();
update public.katalog_antworten_text set qa = 'claude_1', geaendert = now() where edition = '02' and zielgruppe = '${ZG}' and sprache = 'en' and qa <> 'claude_1';`);
for (const f of ftext) w(`update public.katalog_fragen_text set frage = ${q(f.en)}, grenzen = ${f.gr ? q(f.gr) : 'grenzen'}, version = version + 1, geaendert = now() where edition = '02' and zielgruppe = '${ZG}' and code = ${q(f.fc)} and sprache = 'en';`);
w(`update public.katalog_fragen_text set qa = 'claude_1' where edition = '02' and zielgruppe = '${ZG}' and sprache = 'en';`, '');
w('commit;');
fs.writeFileSync(OUT, L.join('\n') + '\n'); console.log(`SQL 1: ${OUT} (${Math.round(fs.statSync(OUT).size / 1024)} KB)`);
L.length = 0;
w('-- en-GB ed_02, dio 2 (nakon dijela 1 _kopija): isključeni odgovori, novi odgovori uz zadržana pitanja, nova britanska pitanja.', 'begin;', '');
if (aus.length) w(`update public.katalog_antworten set aktiv = false, status = 'Neaktivno', version = version + 1, geaendert = now()\n where edition = '02' and zielgruppe = '${ZG}' and code = any (${arr(aus)});`, '');

const naechsteA = (fc) => { const k = `a:${fc}`; MAX[k] = (MAX[k] ?? 0) + 1; return `${fc}_${String(MAX[k]).padStart(3, '0')}`; };
const antwortRows = (fc, liste) => {
  const rows = [], trows = [];
  for (const a of liste) {
    const ac = naechsteA(fc);
    rows.push(`('02', '${ZG}', ${q(ac)}, ${q(fc)}, 'Aktivno', false, 'ed02', 1, 'neu', true, now(), 'de')`);
    trows.push(`('02', '${ZG}', ${q(ac)}, 'de', ${q(a.de)}, '{}'::text[], ${TP[a.lvl]}, 'claude', 1, 'neu', now())`);
    trows.push(`('02', '${ZG}', ${q(ac)}, 'en', ${q(a.en)}, ${arr(a.al)}, ${TP[a.lvl]}, 'claude', 1, 'claude_1', now())`);
  }
  w(`insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache) values\n  ${rows.join(',\n  ')};`);
  w(`insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert) values\n  ${trows.join(',\n  ')};`);
};
const plusPo = {}; for (const p of plus) (plusPo[p.fc] ??= []).push(p);
for (const [fc, liste] of Object.entries(plusPo)) { w(`-- novi odgovori uz ${fc}`); antwortRows(fc, liste); }
w('');
for (const f of neu) {
  const k = `f:${f.ug}`; MAX[k] = (MAX[k] ?? 0) + 1; const c = `${f.ug}.${String(MAX[k]).padStart(2, '0')}`;
  w(`-- novo pitanje ${c}: ${f.en.replace(/\n/g, ' ')}`);
  w(`insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, status, freigabe, status_katalog, leichtigkeit, geltung, antworten_art,
       quelle, stand, entstanden, meta, version, qa, aktiv, geaendert, quelle_sprache)
values ('02', '${ZG}', ${q(c)}, ${q(f.g)}, ${q(f.ug)}, 'bereit', false, 'Spremno', ${f.l}, ${q(f.gelt)}, 'universal',
        'claude 2026-12-10 en-GB', '2026-12-10', '{"skupina": "en-GB"}'::jsonb, '{}'::jsonb, 1, 'neu', true, now(), 'de');`);
  w(`insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert) values
  ('02', '${ZG}', ${q(c)}, 'de', ${q(f.de)}, null, ${q(f.de)}, 1, 'neu', now()),
  ('02', '${ZG}', ${q(c)}, 'en', ${q(f.en)}, ${f.gr ? q(f.gr) : 'null'}, null, 1, 'claude_1', now());`);
  antwortRows(c, f.a);
}
w('', 'select public.katalog_stufen_aktualisieren();', '', 'commit;');
fs.writeFileSync(OUT2, L.join('\n') + '\n');
console.log(`SQL 2: ${OUT2} (${Math.round(fs.statSync(OUT2).size / 1024)} KB)`);

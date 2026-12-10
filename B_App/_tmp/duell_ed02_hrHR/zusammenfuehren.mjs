// Duel ed_02 hr-HR: spaja generirana pitanja (aus/ + pilot_sonnet/) s ispravcima provjere (provjera/) u jednu konačnu datoteku.
// Ispravak (blok iza retka "#<TAB>šifra<TAB>razlog<TAB>napomena") zamjenjuje cijelo pitanje s istom šifrom odgovora.
// Ispis: final/duell_hr-HR_ed02.tsv (jedan redak po pitanju, sa zaglavljem) i final/ispravci.tsv (staro → novo, za pregled).
// Pokretanje: node zusammenfuehren.mjs  (ništa ne piše u bazu)
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_hrHR';
const txt = fs.readFileSync(`${D}/baza.json`, 'utf8');
const rows = JSON.parse(txt.slice(txt.indexOf('{'))).rows;
const byCode = Object.fromEntries(rows.map((r) => [r.code, r]));

function lesen(file) {
  const qs = []; let cur = null; let grund = null;
  for (const l of fs.readFileSync(file, 'utf8').split(/\r?\n/)) {
    if (!l.trim()) continue;
    const p = l.split('\t');
    if (p[0] === '#') grund = { razlog: p[2] || '', napomena: p[3] || '' };
    else if (p[0] === 'Q') { cur = { code: p[1], typ: p[2], vrsta: p[3], tez: p[4], frage: p[5], R: null, F: [], grund }; grund = null; qs.push(cur); }
    else if (p[0] === 'R' && cur) cur.R = { a: p[1], e: p[2] };
    else if (p[0] === 'F' && cur) cur.F.push({ a: p[1], e: p[2] });
  }
  return qs;
}

const dateien = (dir) => (fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.tsv')).map((f) => `${dir}/${f}`) : []);
const alle = new Map();
for (const f of [...dateien(`${D}/aus`), ...dateien(`${D}/pilot_sonnet`)]) for (const q of lesen(f)) alle.set(q.code, q);

const ispravci = [];
for (const f of dateien(`${D}/provjera`)) for (const q of lesen(f)) {
  const staro = alle.get(q.code);
  if (!staro || !q.R || q.F.length !== 3) { console.warn(`preskočeno (neispravan ili nepoznat blok): ${f} ${q.code}`); continue; }
  ispravci.push({ datoteka: f.split('/').pop(), staro, novo: q });
  alle.set(q.code, { ...q, ispravljeno: q.grund?.razlog || 'da' });
}

const sifra = (code) => `HR-${code.replace('_', '-')}`;
const z = (s) => (s ?? '').replace(/[\t\r\n]+/g, ' ');
const kopf = ['sifra', 'pitanje_kataloga', 'kod_odgovora', 'typ', 'vrsta', 'tezina', 'pitanje', 'tocan', 'tocan_obj',
  'distraktor_1', 'obj_1', 'distraktor_2', 'obj_2', 'distraktor_3', 'obj_3', 'ispravljeno'];
const izlaz = [kopf.join('\t')];
const ausschluss = new Set(fs.readFileSync(`${D}/ausschluss.tsv`, 'utf8').split(/\r?\n/).filter((l) => l && !l.startsWith('#')).map((l) => l.split('\t')[0]));
const sortirano = [...alle.values()].filter((q) => byCode[q.code] && !ausschluss.has(q.code)).sort((a, b) => a.code.localeCompare(b.code));
for (const q of sortirano) {
  izlaz.push([sifra(q.code), byCode[q.code].frage_code, q.code, q.typ, q.vrsta, q.tez, q.frage, q.R?.a, q.R?.e,
    ...[0, 1, 2].flatMap((i) => [q.F[i]?.a, q.F[i]?.e]), q.ispravljeno || ''].map(z).join('\t'));
}
fs.mkdirSync(`${D}/final`, { recursive: true });
fs.writeFileSync(`${D}/final/duell_hr-HR_ed02.tsv`, izlaz.join('\n') + '\n');
const zap = ['datoteka\tkod\trazlog\tnapomena\tstaro_pitanje\tstaro_tocan\tstari_distraktori\tnovo_pitanje\tnovo_tocan\tnovi_distraktori'];
for (const { datoteka, staro, novo } of ispravci) zap.push([datoteka, novo.code, novo.grund?.razlog, novo.grund?.napomena, staro.frage, staro.R?.a,
  staro.F.map((d) => d.a).join(' / '), novo.frage, novo.R?.a, novo.F.map((d) => d.a).join(' / ')].map(z).join('\t'));
const qrf = sortirano.flatMap((q) => [['Q', q.code, q.typ, q.vrsta, q.tez, q.frage], ['R', q.R?.a, q.R?.e], ...q.F.map((d) => ['F', d.a, d.e])].map((r) => r.map(z).join('\t')));
fs.writeFileSync(`${D}/final/fragen.tsv`, qrf.join('\n') + '\n'); // isti oblik kao aus/, za: node pruefen.mjs final
fs.writeFileSync(`${D}/final/ispravci.tsv`, zap.join('\n') + '\n');

const prazno = sortirano.filter((q) => [q.frage, q.R?.a, ...q.F.map((d) => d.a)].some((s) => !s || !s.trim() || /^(undefined|null)$/i.test(s.trim())) || q.F.length !== 3);
if (prazno.length) console.warn(`prazni ili "undefined" odgovori: ${prazno.map((q) => q.code).join(', ')}`);
const nepoznate =[...alle.keys()].filter((c) => !byCode[c]).length;
const poRazlogu = {};
for (const i of ispravci) poRazlogu[i.novo.grund?.razlog || '?'] = (poRazlogu[i.novo.grund?.razlog || '?'] || 0) + 1;
console.log(`pitanja u final: ${sortirano.length}/${rows.length} · ispravljeno: ${ispravci.length} ${JSON.stringify(poRazlogu)}${nepoznate ? ` · nepoznatih šifri: ${nepoznate}` : ''}`);

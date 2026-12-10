// Duel ed_02 hr-HR: provjera svih izlaza (aus/p_NNN.tsv + pilot_sonnet/<pitanje>.tsv) prema plan.json i baza.json
// Ispis: stanje.txt (po paketu), nalazi.tsv (pitanja s nalazom), fehlt.txt (paketi bez ili s nepotpunim izlazom)
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_hrHR';
const txt = fs.readFileSync(`${D}/baza.json`, 'utf8');
const rows = JSON.parse(txt.slice(txt.indexOf('{'))).rows;
const plan = JSON.parse(fs.readFileSync(`${D}/plan.json`, 'utf8'));
const norm = (s) => (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
const byCode = Object.fromEntries(rows.map((r) => [r.code, r]));
const termsOf = {};
for (const r of rows) (termsOf[r.frage_code] ??= new Set()).add(norm(r.name)), (r.aliase || []).forEach((a) => termsOf[r.frage_code].add(norm(a)));

export function lesen(file) {
  const qs = []; let cur = null; const fehler = [];
  for (const l of fs.readFileSync(file, 'utf8').split(/\r?\n/)) {
    if (!l.trim()) continue;
    const p = l.split('\t');
    if (p[0] === 'Q') { cur = { code: p[1], typ: p[2], vrsta: p[3], tez: p[4], frage: p[5], R: null, F: [] }; qs.push(cur); }
    else if (p[0] === 'R' && cur) cur.R = { a: p[1], e: p[2] };
    else if (p[0] === 'F' && cur) cur.F.push({ a: p[1], e: p[2] });
    else fehler.push(l.slice(0, 80));
  }
  return { qs, fehler };
}

function pruefeQ(q) {
  const n = [];
  const t = byCode[q.code];
  if (!t) return ['nepoznata šifra'];
  if (!q.R) n.push('nema R');
  if (q.F.length !== 3) n.push(`${q.F.length} distraktora`);
  if (!['dazu', 'nicht_dazu'].includes(q.typ)) n.push('typ?');
  if (!['cinjenica', 'kategorija'].includes(q.vrsta)) n.push('vrsta?');
  if (!['leicht', 'mittel', 'schwer'].includes(q.tez)) n.push('tezina?');
  if (!q.frage) n.push('prazno pitanje');
  if (q.R && !q.R.e) n.push('nema objašnjenja');
  if (q.F.some((d) => !d.a || !d.e)) n.push('distraktor bez teksta/objašnjenja');
  const svi = [t.name, ...(t.aliase || [])].map(norm);
  if (q.R && q.typ !== 'nicht_dazu' && !svi.includes(norm(q.R.a))) n.push(`točan ≠ pojam (${t.name})`);
  if (q.F.some((d) => norm(d.a) === norm(q.R?.a))) n.push('distraktor = točan');
  if (new Set(q.F.map((d) => norm(d.a))).size !== q.F.length) n.push('isti distraktor 2×');
  if (q.typ !== 'nicht_dazu' && q.vrsta !== 'cinjenica') for (const d of q.F) if (termsOf[t.frage_code].has(norm(d.a))) n.push(`kategorija: distraktor je točan odgovor pitanja (${d.a})`);
  if (norm(t.name).length > 3 && norm(q.frage).includes(norm(t.name))) n.push('pitanje sadrži odgovor');
  const sviTekstovi = [q.frage, q.R?.a, q.R?.e, ...q.F.flatMap((d) => [d.a, d.e])].filter(Boolean).join(' ');
  if (/[Ѐ-ӿ​-‏⁠﻿]/.test(sviTekstovi)) n.push('skriveni/ćirilični znak');
  return n;
}

const stanje = [], nalazi = [['paket', 'sifra', 'typ', 'vrsta', 'tezina', 'pitanje', 'tocan', 'd1', 'd2', 'd3', 'nalaz']], fehlt = [];
let gesamt = 0, ok = 0;
const zaehl = { leicht: 0, mittel: 0, schwer: 0, cinjenica: 0, kategorija: 0 };
function auswerten(id, file, codes) {
  if (!fs.existsSync(file)) { fehlt.push(`${id}\tnema izlaza`); stanje.push(`${id}: —`); return; }
  const { qs, fehler } = lesen(file);
  const dobiveni = qs.map((q) => q.code);
  const nedostaje = codes.filter((c) => !dobiveni.includes(c));
  const visak = dobiveni.filter((c) => !codes.includes(c));
  const dupl = dobiveni.filter((c, i) => dobiveni.indexOf(c) !== i);
  let s = 0;
  for (const q of qs) {
    if (!codes.includes(q.code)) continue;
    gesamt++; zaehl[q.tez] = (zaehl[q.tez] || 0) + 1; zaehl[q.vrsta] = (zaehl[q.vrsta] || 0) + 1;
    const n = pruefeQ(q);
    if (n.length) { s++; nalazi.push([id, q.code, q.typ, q.vrsta, q.tez, q.frage, q.R?.a ?? '', ...[0, 1, 2].map((i) => q.F[i]?.a ?? ''), n.join('; ')]); } else ok++;
  }
  if (nedostaje.length || fehler.length) fehlt.push(`${id}\tnedostaje ${nedostaje.length}${fehler.length ? `, neprepoznatih redaka ${fehler.length}` : ''}\t${nedostaje.join(',')}`);
  stanje.push(`${id}: ${qs.length}/${codes.length}, nedostaje ${nedostaje.length}, višak ${visak.length}, dvostruko ${dupl.length}, s nalazom ${s}`);
}
const FINAL = process.argv[2] === 'final'; // node pruefen.mjs final → provjera spojene datoteke final/fragen.tsv
const ausschluss = new Set(fs.readFileSync(`${D}/ausschluss.tsv`, 'utf8').split(/\r?\n/).filter((l) => l && !l.startsWith('#')).map((l) => l.split('\t')[0]));
if (FINAL) auswerten('final', `${D}/final/fragen.tsv`, rows.map((r) => r.code).filter((c) => !ausschluss.has(c)));
else {
  for (const p of plan) auswerten(p.id, `${D}/aus/${p.id}.tsv`, p.codes);
  for (const fc of ['01.02.12', '21.01.02', '13.02.06', '18.02.05']) auswerten(`pilot_${fc}`, `${D}/pilot_sonnet/${fc}.tsv`, rows.filter((r) => r.frage_code === fc).map((r) => r.code));
}
const sfx = FINAL ? '_final' : '';
fs.writeFileSync(`${D}/stanje${sfx}.txt`, stanje.join('\n') + '\n');
fs.writeFileSync(`${D}/nalazi${sfx}.tsv`, '\ufeff' + nalazi.map((r) => r.map((x) => String(x).replace(/\t/g, ' ')).join('\t')).join('\n') + '\n');
fs.writeFileSync(`${D}/fehlt${sfx}.txt`, fehlt.join('\n') + '\n');
const gotovo = plan.filter((p) => fs.existsSync(`${D}/aus/${p.id}.tsv`)).length;
console.log(`paketa s izlazom: ${gotovo}/${plan.length} (+4 pilot) · pitanja: ${gesamt}/${rows.length} · bez nalaza ${ok} · s nalazom ${gesamt - ok} · nepotpuni/bez izlaza: ${fehlt.length}`);
console.log(`leicht/mittel/schwer ${zaehl.leicht}/${zaehl.mittel}/${zaehl.schwer} · činjenica/kategorija ${zaehl.cinjenica}/${zaehl.kategorija}`);

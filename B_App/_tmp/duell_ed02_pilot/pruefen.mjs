// Pilot duel ed_02 hr-HR: provjera izlaza agenata + tablica za ocjenu (ocjena.tsv)
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_pilot';
const txt = fs.readFileSync(`${D}/baza.json`, 'utf8');
const rows = JSON.parse(txt.slice(txt.indexOf('{'))).rows;
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
const FRAGEN = ['01.02.12', '21.01.02', '13.02.06', '18.02.05'];
const out = [['model', 'pitanje_kataloga', 'sifra', 'typ', 'vrsta', 'tezina', 'pitanje', 'tocan_odgovor', 'distraktor_1', 'distraktor_2', 'distraktor_3', 'nalaz_skripte', 'ocjena (ok/lose)', 'napomena']];
const bericht = [];
for (const model of ['haiku', 'sonnet']) {
  for (const fc of FRAGEN) {
    const terms = rows.filter((r) => r.frage_code === fc);
    const termNorm = new Set(terms.flatMap((t) => [t.name, ...(t.aliase || [])].map(norm)));
    const f = `${D}/${model}/${fc}.tsv`;
    if (!fs.existsSync(f)) { bericht.push(`${model} ${fc}: NEMA DATOTEKE`); continue; }
    const lines = fs.readFileSync(f, 'utf8').split(/\r?\n/).filter((l) => l.trim());
    const qs = []; let cur = null; const fehler = [];
    for (const l of lines) {
      const p = l.split('\t');
      if (p[0] === 'Q') { cur = { code: p[1], typ: p[2], vrsta: p[3], tez: p[4], frage: p[5], R: null, F: [] }; qs.push(cur); }
      else if (p[0] === 'R' && cur) cur.R = { a: p[1], e: p[2] };
      else if (p[0] === 'F' && cur) cur.F.push({ a: p[1], e: p[2] });
      else fehler.push(`neprepoznat redak: ${l.slice(0, 60)}`);
    }
    const codes = qs.map((q) => q.code);
    const fehlt = terms.filter((t) => !codes.includes(t.code)).map((t) => t.code);
    const doppelt = codes.filter((c, i) => codes.indexOf(c) !== i);
    const tez = { leicht: 0, mittel: 0, schwer: 0 };
    for (const q of qs) {
      const n = [];
      tez[q.tez] = (tez[q.tez] || 0) + 1;
      const t = terms.find((x) => x.code === q.code);
      if (!t) n.push('nepoznata šifra');
      if (!q.R) n.push('nema R');
      if (q.F.length !== 3) n.push(`${q.F.length} distraktora`);
      if (q.F.some((d) => norm(d.a) === norm(q.R?.a ?? ''))) n.push('distraktor = točan');
      if (!['cinjenica', 'kategorija'].includes(q.vrsta)) n.push('vrsta?');
      if (t && q.R && q.typ !== 'nicht_dazu' && ![t.name, ...(t.aliase || [])].map(norm).includes(norm(q.R.a))) n.push(`točan ≠ pojam (${t.name})`);
      for (const d of q.F) if (q.typ !== 'nicht_dazu' && q.vrsta !== 'cinjenica' && termNorm.has(norm(d.a))) n.push(`distraktor je u popisu: ${d.a}`);
      if (new Set(q.F.map((d) => norm(d.a))).size !== q.F.length) n.push('isti distraktor 2×');
      if (t && q.R && norm(q.frage).includes(norm(t.name)) && norm(t.name).length > 3) n.push('pitanje sadrži odgovor');
      out.push([model, fc, `HR-${fc}-${q.code.split('_')[1] ?? ''}`, q.typ, q.vrsta, q.tez, q.frage, q.R?.a ?? '', ...[0, 1, 2].map((i) => q.F[i]?.a ?? ''), n.join('; '), '', '']);
    }
    const vr = qs.filter((q) => q.vrsta === 'cinjenica').length;
    bericht.push(`${model} ${fc}: činjenica ${vr}/${qs.length}, ${qs.length}/${terms.length} pitanja, nedostaje ${fehlt.length}${fehlt.length ? ' (' + fehlt.join(',') + ')' : ''}, dvostruko ${doppelt.length}, leicht/mittel/schwer ${tez.leicht}/${tez.mittel}/${tez.schwer}, ostalo ${fehler.length}`);
  }
}
fs.writeFileSync(`${D}/ocjena.tsv`, '\ufeff' + out.map((r) => r.map((x) => String(x).replace(/\t/g, ' ')).join('\t')).join('\n') + '\n', 'utf8');
fs.writeFileSync(`${D}/provjera.txt`, bericht.join('\n') + '\n', 'utf8');
console.log(bericht.join('\n'));
console.log('nalazi skripte:', out.slice(1).filter((r) => r[11]).length, 'od', out.length - 1);

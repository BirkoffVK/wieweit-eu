// Duel ed_02 hr-HR: final/fragen.tsv → SQL za upis (supabase/migrations/20261209300100_duel_ed02_hrHR_02_upis_NN.sql, svaka < 900 KB).
// Svaka datoteka: select public.duell_skupina_laden('hr-HR', 'ed_02', '<json>'::jsonb) – pitanja ulaze NEAKTIVNA (vidi 01_struktura).
// Pokretanje: node zusammenfuehren.mjs && node pruefen.mjs final && node upis_bauen.mjs
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_ed02_hrHR';
const OUT = 'C:/B_U_26/wieweit-eu/B_App/supabase/migrations';
const PREFIX = '20261209300100_duel_ed02_hrHR_02_upis_';
const MAX = 900_000;

// grupa Kataloga → područje (B_App/CLAUDE.md, „Katalog po područjima“, 27. 11. 2026)
const BEREICH = {};
for (const [b, gg] of Object.entries({
  geografie: ['01', '02', '05'], natur: ['04', '20', '21'], essen: ['08', '09', '11'], sport: ['15', '18', '19'],
  kultur: ['13', '14', '24'], wissenschaft: ['10', '16', '22'], alltag: ['06', '07', '12'], offen: ['03', '17', '23'],
})) for (const g of gg) BEREICH[g] = b;

const ispravljeno = {};
for (const l of fs.readFileSync(`${D}/final/duell_hr-HR_ed02.tsv`, 'utf8').split(/\r?\n/).slice(1)) {
  const p = l.split('\t');
  if (p[2]) ispravljeno[p[2]] = p[15] || '';
}

const fragen = []; let cur = null;
for (const l of fs.readFileSync(`${D}/final/fragen.tsv`, 'utf8').split(/\r?\n/)) {
  if (!l) continue;
  const p = l.split('\t');
  if (p[0] === 'Q') {
    const [kat, nnn] = p[1].split('_');
    const thema = kat.slice(0, 2);
    if (!BEREICH[thema]) throw new Error(`nepoznata grupa ${thema} (${p[1]})`);
    cur = { id: `HR-${kat}-${nnn}`, katalog_code: kat, thema, bereich: BEREICH[thema], typ: p[2], schwierigkeit: p[4], frage: p[5],
      pruefung: { vrsta: p[3], sonnet_gen: 'ok', sonnet_provjera: ispravljeno[p[1]] ? `ispravljeno:${ispravljeno[p[1]]}` : 'ok' }, optionen: [] };
    fragen.push(cur);
  } else if (p[0] === 'R') cur.optionen.unshift({ text: p[1], erklaerung: p[2], richtig: true });
  else if (p[0] === 'F') cur.optionen.push({ text: p[1], erklaerung: p[2], richtig: false });
}
for (const q of fragen) if (q.optionen.length !== 4 || q.optionen.filter((o) => o.richtig).length !== 1) throw new Error(`neispravno ${q.id}`);
if (new Set(fragen.map((q) => q.id)).size !== fragen.length) throw new Error('dvostruka šifra');

for (const f of fs.readdirSync(OUT)) if (f.startsWith(PREFIX)) fs.unlinkSync(`${OUT}/${f}`);   // stari izlaz ove skripte
const sql = (teil, n, gesamt) => {
  const json = JSON.stringify(teil);
  if (json.includes('$duel$')) throw new Error('oznaka $duel$ u tekstu');
  return `-- Duel ed_02 hr-HR – upis ${n}/${gesamt} (${teil.length} pitanja, NEAKTIVNA). Izvor: B_App/_tmp/duell_ed02_hrHR/upis_bauen.mjs – ne uređivati ručno.\n`
    + `select public.duell_skupina_laden('hr-HR', 'ed_02', $duel$${json}$duel$::jsonb);\n`;
};
const teile = []; let teil = [], groesse = 0;
for (const q of fragen) {
  const g = Buffer.byteLength(JSON.stringify(q)) + 1;
  if (groesse + g > MAX && teil.length) { teile.push(teil); teil = []; groesse = 0; }
  teil.push(q); groesse += g;
}
if (teil.length) teile.push(teil);
teile.forEach((t, i) => fs.writeFileSync(`${OUT}/${PREFIX}${String(i + 1).padStart(2, '0')}.sql`, sql(t, i + 1, teile.length)));
console.log(`${fragen.length} pitanja → ${teile.length} datoteka (${PREFIX}01…${String(teile.length).padStart(2, '0')}.sql)`);

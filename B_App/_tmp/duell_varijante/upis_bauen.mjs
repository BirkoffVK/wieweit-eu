// Duel ed_02 varijante (de-AT, de-CH, sr-RS, bs-BA): final/<skupina>/fragen.tsv → SQL za upis
// (supabase/migrations/20261210150000_duel_ed02_<skupina>_upis_NN.sql, svaka < 900 KB). Pitanja ulaze NEAKTIVNA (duell_skupina_laden).
// Šifre: <ZEMLJA>-GG.PP.QQ-NNN (AT, CH, RS, BA). Pokretanje: py prevedi.py spoji && node upis_bauen.mjs [skupine…]
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/_tmp/duell_varijante';
const OUT = 'C:/B_U_26/wieweit-eu/B_App/supabase/migrations';
const MAX = 900_000;
const ZEMLJA = { 'de-AT': 'AT', 'de-CH': 'CH', 'sr-RS': 'RS', 'bs-BA': 'BA' };

// grupa Kataloga → područje (B_App/CLAUDE.md, „Katalog po područjima“)
const BEREICH = {};
for (const [b, gg] of Object.entries({
  geografie: ['01', '02', '05'], natur: ['04', '20', '21'], essen: ['08', '09', '11'], sport: ['15', '18', '19'],
  kultur: ['13', '14', '24'], wissenschaft: ['10', '16', '22'], alltag: ['06', '07', '12'], offen: ['03', '17', '23'],
})) for (const g of gg) BEREICH[g] = b;

const skupine = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(ZEMLJA);
for (const sk of skupine) {
  const zem = ZEMLJA[sk];
  if (!zem) throw new Error(`nepoznata skupina ${sk}`);
  const ispravljeno = new Set();
  for (const l of fs.readFileSync(`${D}/final/${sk}/izvjestaj.tsv`, 'utf8').split(/\r?\n/).slice(1)) {
    const p = l.split('\t');
    if (p[1] === 'ispravljeno') ispravljeno.add(p[0]);
  }
  const fragen = []; let cur = null;
  for (const l of fs.readFileSync(`${D}/final/${sk}/fragen.tsv`, 'utf8').split(/\r?\n/)) {
    if (!l) continue;
    const p = l.split('\t');
    if (p[0] === 'Q') {
      const [kat, nnn] = p[1].split('_');
      const thema = kat.slice(0, 2);
      if (!BEREICH[thema]) throw new Error(`nepoznata grupa ${thema} (${p[1]})`);
      cur = { id: `${zem}-${kat}-${nnn}`, katalog_code: kat, thema, bereich: BEREICH[thema], typ: p[2], schwierigkeit: p[4], frage: p[5],
        pruefung: { vrsta: p[3], izvor: sk.startsWith('de') ? 'de-DE ed_02' : 'hr-HR ed_02', haiku: 'prijevod',
          sonnet_pregled: ispravljeno.has(p[1]) ? 'ispravljeno' : 'ok' }, optionen: [] };
      fragen.push(cur);
    } else if (p[0] === 'R') cur.optionen.unshift({ text: p[1], erklaerung: p[2] || '', richtig: true });
    else if (p[0] === 'F') cur.optionen.push({ text: p[1], erklaerung: p[2] || '', richtig: false });
  }
  for (const q of fragen) {
    if (q.optionen.length !== 4 || q.optionen.filter((o) => o.richtig).length !== 1) throw new Error(`neispravno ${q.id}`);
    if (!q.frage.trim() || q.optionen.some((o) => !o.text.trim())) throw new Error(`prazan tekst ${q.id}`);
  }
  if (new Set(fragen.map((q) => q.id)).size !== fragen.length) throw new Error(`dvostruka šifra (${sk})`);

  const PREFIX = `20261210150000_duel_ed02_${sk}_upis_`;
  for (const f of fs.readdirSync(OUT)) if (f.startsWith(PREFIX)) fs.unlinkSync(`${OUT}/${f}`);
  const sql = (teil, n, gesamt) => {
    const json = JSON.stringify(teil);
    if (json.includes('$duel$')) throw new Error('oznaka $duel$ u tekstu');
    return `-- Duel ed_02 ${sk} – upis ${n}/${gesamt} (${teil.length} pitanja, NEAKTIVNA). Izvor: B_App/_tmp/duell_varijante/upis_bauen.mjs – ne uređivati ručno.\n`
      + `select public.duell_skupina_laden('${sk}', 'ed_02', $duel$${json}$duel$::jsonb);\n`;
  };
  const teile = []; let teil = [], groesse = 0;
  for (const q of fragen) {
    const g = Buffer.byteLength(JSON.stringify(q)) + 1;
    if (groesse + g > MAX && teil.length) { teile.push(teil); teil = []; groesse = 0; }
    teil.push(q); groesse += g;
  }
  if (teil.length) teile.push(teil);
  teile.forEach((t, i) => fs.writeFileSync(`${OUT}/${PREFIX}${String(i + 1).padStart(2, '0')}.sql`, sql(t, i + 1, teile.length)));
  console.log(`${sk}: ${fragen.length} pitanja → ${teile.length} datoteka (${PREFIX}01…)`);
}

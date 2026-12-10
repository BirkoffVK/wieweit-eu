// JSON izvoz (npx supabase db query --read-only --file alati/izvoz.sql > x.json) → _izvoz/<grupa>.tsv
// Redak "#": frage_code · podgrupa · lakoća · geltung · de pitanje · en pitanje · de granice · en granice
// Redak odgovora: frage_code · antwort_code · aktiv · de · de_aliase · pv · en · en_aliase
import fs from 'node:fs';
const D = 'C:/B_U_26/wieweit-eu/B_App/content/klassifikation/en-GB';
const t = fs.readFileSync(process.argv[2], 'utf8');
const rows = JSON.parse(t.slice(t.indexOf('{\n'))).rows;
const G = {}; const seen = new Set();
const c = (x) => String(x ?? '').replace(/[\t\r\n]+/g, ' ');
for (const r of rows) {
  const g = r.frage_code.slice(0, 2);
  (G[g] ??= ['frage_code\tantwort_code\taktiv\tde\tde_aliase\tpv\ten\ten_aliase']);
  if (!seen.has(r.frage_code)) {
    seen.add(r.frage_code);
    G[g].push(['#', r.frage_code, r.untergruppe, r.leichtigkeit, r.geltung, r.de_frage, r.en_frage, r.de_grenzen, r.en_grenzen].map(c).join('\t'));
  }
  G[g].push([r.frage_code, r.code, r.aktiv ? 1 : 0, r.de_name, r.de_al, r.pv_monat, r.en_name, r.en_al].map(c).join('\t'));
}
for (const [g, L] of Object.entries(G)) fs.writeFileSync(`${D}/_izvoz/${g}.tsv`, L.join('\n') + '\n');
console.log(rows.length, 'redaka,', seen.size, 'pitanja,', Object.keys(G).length, 'grupa');

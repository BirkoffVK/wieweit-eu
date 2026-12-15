// Sučelje kratko – ostali jezici, radi Claude sam (Kresimir 12. 12. 2026: bez batcha).
// node jezik.mjs pripremi <jezik>  → rad/<jezik>.txt (ključ | EN novo | CUR sada) – samo ključevi gdje je CUR bitno dulji od novog EN
// node jezik.mjs upisi <jezik>     → provjera rad/<jezik>_novo.json, SQL u migrations/, izvođenje, Done/, brojke u rad/stanje.tsv
import fs from 'node:fs'; import path from 'node:path'; import { execSync } from 'node:child_process';
const D = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const WEB = path.join(D, '..', '..', 'web'), MIG = path.join(D, '..', '..', 'supabase', 'migrations');
const [, , cmd, j] = process.argv;
const de = JSON.parse(fs.readFileSync(path.join(D, 'de_prijedlog.json'), 'utf8'));
const en = JSON.parse(fs.readFileSync(path.join(D, 'en_prijedlog.json'), 'utf8'));
const izv = JSON.parse(fs.readFileSync(path.join(D, 'izvor', j + '.json'), 'utf8'));
const ref = k => en[k] ?? de[k];
const s = v => typeof v === 'string' ? v : JSON.stringify(v);
const ph = v => v === undefined ? "" : [...new Set(JSON.stringify(v).match(/\{\w+\}/g) || [])].sort().join(',');
const wc = v => typeof v === 'string' ? (v.match(/[\p{L}\p{N}{}]+\S*/gu) || []).length : Math.max(...Object.values(v).map(wc));
fs.mkdirSync(path.join(D, 'rad'), { recursive: true });
if (cmd === 'pripremi') {
  const L = [];
  for (const k of Object.keys(izv).sort()) {
    const r = ref(k), c = izv[k]; if (r === undefined) continue;
    const rl = s(r).length, cl = s(c).length;
    if (['bahnhof.bundesland','karte.nach_bundesland','stat.land_erobert','bilanz.land_erobert','stat2.t_karte','karte.felder_zuordnung'].includes(k) || cl > rl * 1.3 + 4 || ph(c) !== ph(r) || wc(c) > wc(r) + 1) L.push(`${k} | ${s(r)} | ${s(c)}`);
  }
  fs.writeFileSync(path.join(D, 'rad', j + '.txt'), L.join('\n') + '\n');
  console.log(j, L.length, 'od', Object.keys(izv).length);
} else if (cmd === 'upisi') {
  const N = JSON.parse(fs.readFileSync(path.join(D, 'rad', j + '_novo.json'), 'utf8'));
  const ok = {}; let a = 0, b = 0;
  for (const [k, v] of Object.entries(N)) {
    const c = izv[k];
    if (c === undefined) { console.log('NEPOZNAT', k); continue; }
    if (typeof v !== typeof c || (typeof v === 'object' && Object.keys(v).sort() + '' !== Object.keys(c).sort() + '')) { console.log('OBLIK', k); continue; }
    if (ph(v) !== ph(ref(k)) && ph(v) !== ph(c)) { console.log('OZNAKE', k, ph(v)); continue; }
    if (JSON.stringify(v) === JSON.stringify(c)) continue;
    ok[k] = v; a += wc(c); b += wc(v);
  }
  const n = Object.keys(ok).length; if (!n) { console.log('ništa'); process.exit(0); }
  const q = x => '$t$' + x + '$t$';
  const ime = `20261212${String(340000 + ['fr-FR','it-IT','es-ES','pt-PT','pt-BR','sr-RS','tr-TR','uk-UA','pl-PL','nl-NL','cs-CZ','sk-SK','sl-SI','hu-HU','ro-RO','bg-BG','mk-MK','sq-AL','sv-SE','da-DK','nb-NO','fi-FI','is-IS','et-EE','lv-LV','lt-LT','el-GR','ga-IE','mt-MT','la-VA','bs-BA','sr-ME','es-MX','es-AR','fr-CA','de-CH','en-US','en-CA'].indexOf(j) * 100)}_sucelje_${j}_kratko.sql`;
  const sql = `-- Sučelje ${j}: kraći tekstovi (${n}), isti rezovi kao hr-HR / de-DE / en-GB; Claude 12. 12. 2026 (Kresimir: „idemo“). Rad: B_App/_tmp/sucelje_kratko/rad/\n`
    + `update ui_texte u set wert = v.wert, geaendert = now()\nfrom (values\n` + Object.entries(ok).map(([k, v]) => `  (${q(k)}, ${q(JSON.stringify(v))}::jsonb)`).join(',\n')
    + `\n) as v(schluessel, wert)\nwhere u.bereich = 'spiel' and u.sprache = '${j}' and u.schluessel = v.schluessel;\n`;
  const f = path.join(MIG, ime); fs.writeFileSync(f, sql);
  const out = execSync(`npx supabase db query --remote --yes -f "${f.replace(/\\/g, '/')}"`, { cwd: WEB }).toString();
  if (!/"rows"/.test(out)) { console.log(out); process.exit(1); }
  fs.renameSync(f, path.join(MIG, 'Done', ime));
  fs.appendFileSync(path.join(D, 'rad', 'stanje.tsv'), `${j}\t${n}\t${a}\t${b}\n`);
  console.log(j, n, 'tekstova', a, '→', b, 'riječi; upisano, SQL u Done/');
}

// Varijante: izvor/<v>.json (sadašnji tekstovi varijante) + rad/<v>.txt (ključ | BAZA sada (lanac) | VARIJANTA sada)
import fs from 'node:fs'; import path from 'node:path'; import { execSync } from 'node:child_process';
const D = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const WEB = path.join(D, '..', '..', 'web');
const v = process.argv[2];
const q = sql => { const o = execSync(`npx supabase db query --remote --read-only "${sql}"`, { cwd: WEB, stdio: ['ignore', 'pipe', 'ignore'] }).toString(); return JSON.parse(o.slice(o.indexOf('{'))).rows; };
const tex = j => Object.fromEntries(q(`select schluessel, wert from ui_texte where bereich='spiel' and sprache='${j}' and aktiv and not coalesce(veraltet,false)`).map(r => [r.schluessel, r.wert]));
const basis = j => q(`select basis from ui_sprachen where code='${j}'`)[0]?.basis;
const izv = tex(v); delete izv._basis;
fs.writeFileSync(path.join(D, 'izvor', v + '.json'), JSON.stringify(izv, null, 1));
const lanac = []; for (let b = basis(v); b; b = basis(b)) lanac.unshift(b);
const B = Object.assign({}, ...lanac.map(tex));
const s = x => typeof x === 'string' ? x : JSON.stringify(x);
const L = Object.keys(izv).sort().map(k => `${k} | ${s(B[k])} | ${s(izv[k])}`);
fs.writeFileSync(path.join(D, 'rad', v + '.txt'), `# basis ${lanac.join(' > ')}\n` + L.join('\n') + '\n');
console.log(v, 'basis', lanac.join('>'), Object.keys(izv).length);

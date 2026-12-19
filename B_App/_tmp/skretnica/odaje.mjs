// Sprint 99-02: heuristika bez API-ja – pitanje odaje odgovor?
// Pogodak = korijen riječi iz pitanja (≥ 4 slova) nalazi se u točnom odgovoru, a ni u jednom distraktoru
// („ins Auge getropft“ → Augentropfen; „auf dem Kopf“ → Bluetooth-Kopfhörer). Samo nagovještaj za Haiku ocjenu (99-03).
// node _tmp/skretnica/odaje.mjs  → izvor/<IZVOR>.odaje.json + sažetak
import fs from 'node:fs';
import path from 'node:path';

const DIR = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Z]:)/, '$1'));
const norm = (s) => (s || '').toLowerCase().replace(/ß/g, 'ss').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
  .replace(/đ/g, 'd').replace(/[^a-z0-9]+/g, ' ').trim();
// česte riječi pitanja koje ne smiju same biti pogodak
const STOP = new Set(('which what where when known called name named often usually famous typical this that these from with into '
  + 'welche welcher welches wird werden wurde nennt heisst bekannt einer einem eines diese dieser dieses haben gehort '
  + 'koji koja koje kojeg kojem kako zove poznat poznata naziv nazivom jedan jedna ovaj ova ovo').split(' '));

const korijen = (w) => w.slice(0, Math.max(4, w.length - 3));

for (const f of fs.readdirSync(path.join(DIR, 'izvor')).filter((x) => /^[A-Z0-9]+\.json$/.test(x))) {
  const izvor = f.replace('.json', '');
  const pitanja = JSON.parse(fs.readFileSync(path.join(DIR, 'izvor', f), 'utf8'));
  const nalazi = [];
  for (const p of pitanja) {
    const tocan = p.opt.find((o) => o.r);
    if (!tocan) continue;
    const odg = norm(tocan.t).replace(/ /g, '');
    const dis = p.opt.filter((o) => !o.r).map((o) => norm(o.t).replace(/ /g, ''));
    const rijeci = [...new Set(norm(p.frage).split(' ').filter((w) => w.length >= 4 && !STOP.has(w)))];
    const pog = [];
    for (const w of rijeci) {
      const k = korijen(w);
      if (odg.includes(k) && !dis.some((d) => d.includes(k))) pog.push(k);
    }
    if (pog.length) nalazi.push({ id: p.id, k: pog, frage: p.frage, odg: tocan.t, dis: p.opt.filter((o) => !o.r).map((o) => o.t) });
  }
  fs.writeFileSync(path.join(DIR, 'izvor', `${izvor}.odaje.json`), JSON.stringify(nalazi, null, 1));
  console.log(`${izvor}: ${nalazi.length} / ${pitanja.length} (${(100 * nalazi.length / pitanja.length).toFixed(1)} %)`);
}

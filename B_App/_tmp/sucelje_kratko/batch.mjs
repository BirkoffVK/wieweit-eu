// Sučelje kratko – ostali jezici (Haiku 5.5 Batch). Metoda: A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md
// node batch.mjs izvoz            – iz baze: postojeći tekstovi ciljnih jezika za skraćene ključeve → izvor/<jezik>.json
// node batch.mjs posalji [--da]   – bez --da samo procjena; s --da šalje batch (batch_id.txt)
// node batch.mjs stanje | preuzmi – preuzmi → izlaz/<jezik>.json + provjera oznaka i oblika
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { execSync } from 'node:child_process';
const D = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Z]:)/, '$1');
const WEB = path.join(D, '..', '..', 'web');
const MODEL = 'claude-haiku-5-5', CIJENA_IN = 0.05, CIJENA_OUT = 0.25; // $ / M tokena, batch (kao ch_dopuna)
const arg = process.argv[2], DA = process.argv.includes('--da');
const jezici = (process.env.JEZICI || 'bg-BG cs-CZ da-DK el-GR es-ES et-EE fi-FI fr-FR ga-IE hu-HU is-IS it-IT la-VA lt-LT lv-LV mk-MK mt-MT nb-NO nl-NL pl-PL pt-BR pt-PT ro-RO sk-SK sl-SI sq-AL sr-RS sv-SE tr-TR uk-UA').split(/\s+/);
const de = JSON.parse(fs.readFileSync(path.join(D, 'de_prijedlog.json'), 'utf8'));
const en = JSON.parse(fs.readFileSync(path.join(D, 'en_prijedlog.json'), 'utf8'));
const kljucevi = [...new Set([...Object.keys(de), ...Object.keys(en)])].sort();
const q = s => "'" + s.replace(/'/g, "''") + "'";
function upit(sql) {
  const f = path.join(os.tmpdir(), 'sk_upit.sql'); fs.writeFileSync(f, sql);
  const t = execSync(`npx supabase db query --remote --read-only -f "${f.replace(/\\/g, '/')}"`, { cwd: WEB, maxBuffer: 1 << 28 }).toString();
  return JSON.parse(t.slice(t.indexOf('{'))).rows;
}
const kljuc = () => fs.readFileSync(path.join(os.homedir(), '.anthropic_wieweit_key'), 'utf8').trim();
const api = async (p, o = {}) => { const r = await fetch('https://api.anthropic.com/v1/' + p, { ...o, headers: { 'x-api-key': kljuc(), 'anthropic-version': '2023-06-01', 'content-type': 'application/json' } }); if (!r.ok) throw new Error(r.status + ' ' + await r.text()); return r; };

const UPUTA = (j) => `You shorten the user-interface texts of a mobile train quiz game (WieWeit?) in the language ${j}.
The German (DE) and English (EN) texts were already shortened radically. Shorten the current ${j} text (CUR) the same way.
Rules:
- Carry exactly the information of the new DE/EN text, nothing more. Remove explanations, second sentences, "please", "you can", descriptions of how the app works.
- As short as possible while clear on a small phone screen; 1–3 words are fine. Natural, idiomatic ${j}, same terminology as CUR (keep the game's established words for tickets, leagues, points, duel etc.).
- Keep every placeholder in braces exactly as in the new DE/EN text (e.g. {n}, {name}); never translate or add placeholders. Keep emojis and symbols (✓ ✕ 📸 🚀 › →) as in DE/EN.
- If CUR is a JSON object with plural forms, return an object with exactly the same keys as CUR.
- If CUR is already as short as the new DE/EN, return it unchanged.
Output only a JSON object: {"key": "new text" | {plural forms}, ...} for every key below, no comments.`;

function pakete(j, izvor) {
  const red = kljucevi.filter(k => izvor[k] !== undefined).map(k => ({ k, DE: de[k] ?? null, EN: en[k] ?? null, CUR: izvor[k] }));
  const P = []; for (let i = 0; i < red.length; i += 160) P.push(red.slice(i, i + 160));
  return P.map((p, n) => ({ custom_id: `${j}__${n}`, params: { model: MODEL, max_tokens: 16000,
    messages: [{ role: 'user', content: UPUTA(j) + '\n\n' + p.map(r => JSON.stringify(r)).join('\n') }] } }));
}

if (arg === 'izvoz') {
  fs.mkdirSync(path.join(D, 'izvor'), { recursive: true });
  const rows = upit(`select sprache, schluessel, wert from ui_texte where bereich='spiel' and not coalesce(veraltet,false) and sprache in (${jezici.map(q)}) and schluessel in (${kljucevi.map(q)})`);
  for (const j of jezici) { const o = {}; for (const r of rows) if (r.sprache === j) o[r.schluessel] = r.wert; fs.writeFileSync(path.join(D, 'izvor', j + '.json'), JSON.stringify(o, null, 1)); console.log(j, Object.keys(o).length); }
} else if (arg === 'posalji') {
  const Z = jezici.flatMap(j => pakete(j, JSON.parse(fs.readFileSync(path.join(D, 'izvor', j + '.json'), 'utf8'))));
  let tin = 0, tout = 0;
  for (const z of Z) { const c = z.params.messages[0].content; const cur = c.split('\n').slice(1).filter(l => l.startsWith('{')).map(l => JSON.stringify(JSON.parse(l).CUR)).join('').length;
    tin += c.length / 2.6; tout += cur * 0.6 / 2.2 + 200; }
  console.log(`${jezici.length} jezika, ${Z.length} zahtjeva, ${kljucevi.length} ključeva; ~${Math.round(tin / 1000)}k ulaz + ~${Math.round(tout / 1000)}k izlaz tokena ≈ ${(tin * CIJENA_IN / 1e6 + tout * CIJENA_OUT / 1e6).toFixed(2)} $ (${MODEL}, batch)`);
  if (DA) { const r = await (await api('messages/batches', { method: 'POST', body: JSON.stringify({ requests: Z }) })).json(); fs.writeFileSync(path.join(D, 'batch_id.txt'), r.id); console.log(r.id, r.processing_status); }
} else if (arg === 'stanje') {
  const r = await (await api('messages/batches/' + fs.readFileSync(path.join(D, 'batch_id.txt'), 'utf8').trim())).json(); console.log(r.processing_status, r.request_counts);
} else if (arg === 'preuzmi') {
  const b = await (await api('messages/batches/' + fs.readFileSync(path.join(D, 'batch_id.txt'), 'utf8').trim())).json();
  const t = await (await api(b.results_url.replace('https://api.anthropic.com/v1/', ''))).text();
  fs.mkdirSync(path.join(D, 'izlaz'), { recursive: true });
  const po = {}; let uin = 0, uout = 0;
  for (const l of t.split('\n').filter(Boolean)) { const r = JSON.parse(l); const [j] = r.custom_id.split('__');
    if (r.result.type !== 'succeeded') { console.log('GREŠKA', r.custom_id, r.result.type); continue; }
    const m = r.result.message; uin += m.usage.input_tokens; uout += m.usage.output_tokens;
    const x = m.content[0].text; try { Object.assign(po[j] ??= {}, JSON.parse(x.slice(x.indexOf('{'), x.lastIndexOf('}') + 1))); } catch (e) { console.log('JSON', r.custom_id, e.message); } }
  const ph = v => [...new Set(JSON.stringify(v).match(/\{\w+\}/g) || [])].sort().join(',');
  for (const [j, o] of Object.entries(po)) {
    const izv = JSON.parse(fs.readFileSync(path.join(D, 'izvor', j + '.json'), 'utf8')); const ok = {}; const loše = [];
    for (const [k, v] of Object.entries(o)) {
      const cur = izv[k], ref = de[k] ?? en[k] ?? cur;
      if (cur === undefined) { loše.push(k + ' nepoznat'); continue; }
      if (typeof v !== typeof cur || (typeof v === 'object' && Object.keys(v).sort() + '' !== Object.keys(cur).sort() + '')) { loše.push(k + ' oblik'); continue; }
      if (ph(v) !== ph(ref) && ph(v) !== ph(cur)) { loše.push(k + ' oznake ' + ph(v)); continue; }
      if (JSON.stringify(v) !== JSON.stringify(cur)) ok[k] = v;
    }
    fs.writeFileSync(path.join(D, 'izlaz', j + '.json'), JSON.stringify(ok, null, 1));
    console.log(j, Object.keys(ok).length, 'promjena', loše.length ? 'odbačeno: ' + loše.join('; ') : '');
  }
  console.log(`stvarno: ${uin} ulaz + ${uout} izlaz ≈ ${(uin * CIJENA_IN / 1e6 + uout * CIJENA_OUT / 1e6).toFixed(3)} $`);
}

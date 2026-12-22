"""Usporedba slijepog rješavanja s ključem: py -X utf8 tools/izdanje/duel_slijepo.py 04 ko"""
import json, random, re, sys
from pathlib import Path
d = Path(f'content/izdanja/ed_{sys.argv[1]}/duel/{sys.argv[2]}')
K = {q['c']: q for q in json.loads((d / 'kandidati.json').read_text(encoding='utf-8'))}
n, lose, vid = 0, [], set()
for f in sorted((d / 'slijepo').glob('[0-9]*.txt')):
    ul = {b.split('\n')[0].strip(): [x[2:] for x in b.split('\n')[2:6]] for b in f.read_text(encoding='utf-8').split('\n\n') if b.strip()}
    for l in (f.parent / f'o_{f.name}').read_text(encoding='utf-8').splitlines():
        s = [x.strip() for x in l.split('\t')]
        if s[0] not in ul or len(s) < 2: continue
        n += 1; vid.add(s[0]); q = K[s[0]]
        t = next(o['t'] for o in q['o'] if o['r'])
        o = ul[s[0]][int(s[1]) - 1] if s[1] in '1234' else '?'
        if o != t or len(s) > 2 and s[2].startswith('!'):
            lose.append((s[0], o != t, q['q'], ' / '.join(('*' if x['r'] else '') + x['t'] for x in q['o']), o, s[2] if len(s) > 2 else ''))
    if set(ul) - vid: print(f.name, 'fali', len(set(ul) - vid))
print('odgovora', n, 'krivo', sum(x[1] for x in lose), 'oznaka !', sum(bool(x[5]) for x in lose))
for x in lose: print(x[0], '| ' + x[2], '|', x[3], '| rekao:', x[4], x[5])

"""kandidati.json → gotovo_en-GB.json bez promjene redoslijeda odgovora (prijevodi se vežu po položaju); popis promjena → prijevod/izmijenjeno.txt.
py -X utf8 tools/izdanje/duel_gotovo.py [datoteka s kojom se uspoređuje popis, zadano gotovo_en-GB.json prije pisanja]"""
import json, sys
from pathlib import Path
d = Path(__file__).resolve().parents[2] / 'content/izdanja/ed_04/duel/ko'
L = lambda f: json.loads((d / f).read_text(encoding='utf-8'))
staro = L('gotovo_en-GB.json'); K = {q['c']: q for q in L('kandidati.json')}
baza = {q['c']: q for q in L(sys.argv[1] if len(sys.argv) > 1 else 'gotovo_en-GB.json')}
assert not L('problemi.json') and set(K) == {q['c'] for q in staro}, 'kandidati i gotovo nemaju ista pitanja'
G = []
for q in staro:
    k = K[q['c']]; novi = {o['t']: o for o in k['o']}; red = [None] * 4
    assert len(novi) == 4, q['c']
    for i, o in enumerate(q['o']):
        if o['r']: x = next(a for a in k['o'] if a['r'])
        else: x = novi.get(o['t']) if not novi.get(o['t'], {'r': 1})['r'] else None
        if x: red[i] = x; novi.pop(x['t'], None)
    ost = list(novi.values()); red = [x or ost.pop(0) for x in red]
    weiche = {o['t']: o['weiche'] for o in q['o']}
    G.append({**q, 'q': k['q'], 'o': [{'t': o['t'], 'e': o['e'], 'r': o['r'], 'weiche': None if o['r'] else o['w']} for o in red]})
    assert sum(o['r'] for o in G[-1]['o']) == 1
P = []
for i, q in enumerate(G):
    a = baza[q['c']]; r = []
    if a['q'] != q['q']: r.append('pitanje')
    r += [f"{n} {'odgovor i objašnjenje' if x['t'] != y['t'] else 'objašnjenje'}" for n, (x, y) in enumerate(zip(a['o'], q['o']), 1) if x['t'] != y['t'] or x['e'] != y['e']]
    if r: P.append(f"{i // 100 + 1:03d}\t{q['c']}\t{', '.join(r)}")
(d / 'gotovo_en-GB.json').write_text(json.dumps(G, ensure_ascii=False, indent=0), encoding='utf-8')
(d / 'prijevod/izmijenjeno.txt').write_text('\n'.join(P), encoding='utf-8')
from collections import Counter
print('gotovo', len(G), 'izmijenjenih pitanja', len(P), 'oznake drukčije', sum({o['t']: o['weiche'] for o in q['o']} != {o['t']: o['weiche'] for o in s['o']} for q, s in zip(G, staro)), 'položaj', Counter(next(i for i, o in enumerate(q['o']) if o['r']) for q in G))

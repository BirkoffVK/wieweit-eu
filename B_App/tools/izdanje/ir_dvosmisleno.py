# Drugi nazivi (aliasi) koji unutar istog pitanja pripadaju dvama odgovorima.  py -X utf8 tools/izdanje/ir_dvosmisleno.py 04 <R> [jezik]  (bez jezika: kandidati/poznatost.json)
import json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8'); ed, R = sys.argv[1:3]; M = Path(__file__).resolve().parents[2] / f'content/izdanja/ed_{ed}/ir/ir-{R}'
K = json.loads((M / (f'final/{sys.argv[3]}.json' if len(sys.argv) > 3 else 'kandidati/poznatost.json')).read_text(encoding='utf-8'))
n = lambda s: re.sub(r'[\W_]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)))
L = {}
for q in K:
    im = {n(a['name']): a['name'] for a in q['antworten']}; al = {}
    for a in q['antworten']:
        for x in a['aliase']: al.setdefault(n(x), {}).setdefault(a['name'], x)
    for k, d in al.items():
        s = set(d) | ({im[k]} if k in im else set())
        if len(s) > 1: L.setdefault(q.get('code') or q['id'], []).append((list(d.values())[0], ('= ' + im[k] + ' | ' if k in im else '') + ', '.join(x for x in d if x != im.get(k))))
print(R, sys.argv[3:] or '', sum(map(len, L.values())), 'dvosmislenih u', len(L), 'pitanja'); [print('  ', k, len(v), '; '.join(f'{a} → {b}' for a, b in v[:12])[:700]) for k, v in L.items()]

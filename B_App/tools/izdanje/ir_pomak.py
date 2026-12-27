# Traži pomaknute ocjene poznatosti (agent preskoči redak pa vrijednosti kasne): bolje slaganje sa stupnjem pisca (1–5) uz pomak ≤ 6 redaka = sumnja. Ispis: id, od retka, pomak, slaganje bez i s pomakom.
#   py -X utf8 tools/izdanje/ir_pomak.py 04 US-SE …
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
def rang(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and v[s[j + 1]] == v[s[i]]: j += 1
        for k in range(i, j + 1): r[s[k]] = (i + j) / 2
        i = j + 1
    return r
def kor(a, b):
    a, b = rang(a), rang(b); n = len(a); ma, mb = sum(a) / n, sum(b) / n
    x = sum((p - ma) * (q - mb) for p, q in zip(a, b)); y = (sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b)) ** .5
    return x / y if y else None
for R in sys.argv[2:]:
    M = Path(__file__).resolve().parents[2] / f'content/izdanja/ed_{sys.argv[1]}/ir/ir-{R}'
    K = json.loads((M / 'kandidati/poznatost.json').read_text(encoding='utf-8')); n = 0; lose = []
    for q in K:
        A = q['antworten']; b = [x.get('b', 1) for x in A]; v = [x.get('pv', 400) for x in A]
        for i in range(0, max(1, len(A) - 29), 30):
            j = min(len(A), i + 60)
            if len(set(b[i:j])) < 2 or j - i < 25: continue
            n += 1; r = {}
            for l in range(-6, 7):
                par = [(b[t], v[t + l]) for t in range(i, j) if 0 <= t + l < len(A)]
                r[l] = kor([x for x, _ in par], [y for _, y in par]) or 0
            l = max(r, key=r.get)
            if l and r[0] < .45 and r[l] - r[0] > .25 and r[l] > .4: lose.append((q['id'], i + 1, l, round(r[0], 2), round(r[l], 2), q['frage']))
    print(R, 'odsječaka', n, 'mogući pomak', len(lose))
    for x in lose: print('  ', *x)

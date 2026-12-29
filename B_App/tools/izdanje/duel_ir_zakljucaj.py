"""Zaključavanje IR izvora: ir-<R>/kandidati.json → ir-<R>/gotovo.json (oblik kao ko/gotovo_en-GB.json). Nakon toga se izvor ne mijenja; primjedbe idu u ir_napomene.md.
py -X utf8 tools/izdanje/duel_ir_zakljucaj.py 04 [mapa …]   (npr. nac-US ir-US-NE; bez mapa: sve ir-*)"""
import json, sys, unicodedata
from collections import Counter
from pathlib import Path
D = Path(__file__).resolve().parents[2] / f'content/izdanja/ed_{sys.argv[1]}/duel'; uk = 0; sve = {}
MAPE = [D / x for x in sys.argv[2:]] or sorted(D.glob('ir-*/'))
nc = lambda t: unicodedata.normalize('NFC', t).strip()
for d in MAPE:
    if (d / 'gotovo.json').exists(): sys.exit(f'{d.name} je već zaključan')
for d in MAPE:
    K = json.loads((d / 'kandidati.json').read_text(encoding='utf-8')); P = json.loads((d / 'problemi.json').read_text(encoding='utf-8')); lose = []; G = []
    dup = {c for c, r in P.items() if 'already exists' in str(r)}; K = [q for q in K if q['c'] not in dup]; P = {c: r for c, r in P.items() if c not in dup}   # već postoji u tom jeziku → preskače se
    for q in K:
        o = [{'t': nc(x['t']), 'e': nc(x['e'] or ''), 'r': x['r'], 'weiche': None if x['r'] else bool(x['w'])} for x in q['o']]
        if len(o) != 4 or sum(x['r'] for x in o) != 1 or len({x['t'].casefold() for x in o}) < 4 or not nc(q['q']) or any(not x['t'] for x in o): lose.append(q['c'])
        G.append({'c': q['c'], 'q': nc(q['q']), 'o': o, 'lista': q['lista'], 'gruppe': q['gruppe'], 'bereich': q['bereich'], 'stil': q['stil']})
    bez = sum(not x['e'] for q in G for x in q['o']); ist = [k for k, n in Counter(q['q'].casefold() for q in G).items() if n > 1]
    spom = sum(1 for q in G for x in q['o'] if not x['r'] and len(t := next(y['t'] for y in q['o'] if y['r'])) > 4 and t.casefold() in x['e'].casefold())
    assert not P and not lose and len({q['c'] for q in G}) == len(G), (d.name, P, lose)
    (d / 'gotovo.json').write_text(json.dumps(G, ensure_ascii=False, indent=0), encoding='utf-8'); uk += len(G)
    print(f"{d.name:11} {len(G)} (preskočeno {len(dup)}) položaj {[sum(q['o'][i]['r'] for q in G) for i in range(4)]} bez objašnjenja {bez} isto pitanje {len(ist)} objašnjenje spominje točan {spom} bez + {sum(not any(x['weiche'] for x in q['o']) for q in G)}")
print('ukupno', uk)

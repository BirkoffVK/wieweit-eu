# Pregled gotove IR regije za glavnu sesiju: sva pitanja, sve izbačeno (X) i vraćeno po pitanju.
#   py -X utf8 tools/izdanje/ir_pregled.py 04 US-PAC
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
M = Path(__file__).resolve().parents[2] / f'content/izdanja/ed_{sys.argv[1]}/ir/ir-{sys.argv[2]}'; v = M / 'kandidati/van_rucno.json'
van = json.loads(v.read_text(encoding='utf-8')) if v.exists() else {}; K = json.loads((M / 'kandidati/poznatost.json').read_text(encoding='utf-8'))
print(len(K), 'pitanja, van', van, 'rakete', {sum(bool(x['j']) for x in q['antworten']) for q in K}); print('; '.join(f"{q['id']} {q['frage']}" for q in K if q['id'] not in van))
U, F, O = {}, {}, {}
for f in sorted((M / 'ciscenje').glob('ulaz_*.txt')):
    k = None
    for r in f.read_text(encoding='utf-8').splitlines():
        if m := re.match(r'### (\S+) (.*)', r): k = m[1]; F[k] = m[2][:55]
        elif k and (m := re.match(r'(\d+)\t(.*)', r)): U[k, int(m[1])] = m[2]
for f in sorted((M / 'ciscenje').glob('izlaz_*.txt')):
    k = None
    for r in f.read_text(encoding='utf-8').splitlines():
        if m := re.match(r'#+\s*(\S+)', r): k = m[1]; continue
        m = re.match(r'\s*(\d+)\s+(X|\d+(?:[.,]\d+)?)\b(?:\t(.*))?', r)
        if m and k: O.setdefault((k, int(m[1])), []).append((m[2], m[3]))
print('IME NE ODGOVARA', [(k, U.get(k), x[-1]) for k, x in O.items() if x[-1][1] and U.get(k) and x[-1][1].strip().lower() != U[k].strip().lower()][:15])
print('IZBAČENO (* = ocijenjeno više puta)')
for p in F:
    x = [U[k] + ('*' if len(o) > 1 else '') for k, o in sorted(O.items()) if k[0] == p and k in U and o[-1][0] == 'X']
    w = [U[k] for k, o in sorted(O.items()) if k[0] == p and k in U and o[-1][0] != 'X' and any(a == 'X' for a, _ in o)]
    if x or w: print(' ', p, F[p], '::', ', '.join(x)[:700], '|| VRAĆENO: ' + ', '.join(w) if w else '')

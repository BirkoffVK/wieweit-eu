# Ručni ispravak IR liste po nazivu: vrati izbačeni odgovor (vrijednost) ili izbaci krivi (X), zatim spoji i ispiši što se promijenilo.
#   py -X utf8 tools/izdanje/ir_ispravi.py 04 US-MW ispravci.json      {"K0304_01": {"CVG": 12, "Krivi": "X"}}
import json, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ed, R, dat = sys.argv[1:4]; B = Path(__file__).resolve().parents[2]; M = B / f'content/izdanja/ed_{ed}/ir/ir-{R}'; z = M / 'kandidati/poznatost.json'
P = json.loads(Path(dat).read_text(encoding='utf-8')); U = {}
for f in sorted((M / 'ciscenje').glob('ulaz_*.txt')):
    k = None
    for r in f.read_text(encoding='utf-8').splitlines():
        if m := re.match(r'### (\S+)', r): k = m[1]
        elif k and (m := re.match(r'(\d+)\t(.*)', r)): U.setdefault((k, m[2]), set()).add(m[1])
lose = [(k, n) for k, d in P.items() for n in d if len(U.get((k, n), ())) != 1]
if lose: sys.exit(f'Nije jednoznačno u ulazu, ništa nije promijenjeno: {lose}')
zadnji = max(f.name for f in (M / 'ciscenje').glob('izlaz_*.txt'))   # abecedni red odlučuje što vrijedi
ime = next((x for x in [f'izlaz_{i}.txt' for i in range(90, 100)] + [f'izlaz_99z{i:02d}.txt' for i in range(1, 100)] if x > zadnji), None)
if not ime: sys.exit(f'Nema naziva iza {zadnji}')
(M / 'ciscenje' / ime).write_text(''.join(f'### {k}\n' + ''.join(f'{min(U[k, a])}\t{v}\t{a}\n' for a, v in d.items()) for k, d in P.items()), encoding='utf-8')
st = lambda: {q['id']: {x['name']: x['pv'] for x in q['antworten']} for q in json.loads(z.read_text(encoding='utf-8'))}
a = st(); r = subprocess.run([sys.executable, '-X', 'utf8', str(B / 'tools/izdanje/ir_agenti.py'), ed, R, 'spoji'], capture_output=True, text=True, encoding='utf-8'); print(r.stdout, r.stderr); b = st()
for k in b:
    if a.get(k) != b[k]: print(k, '+', sorted(b[k].keys() - a[k].keys()), '-', sorted(a[k].keys() - b[k].keys()), 'nova ocjena', [x for x in b[k] if x in a[k] and a[k][x] != b[k][x]][:10])

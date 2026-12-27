# Prijevod upisan na susjedni redak (i kad je većina redaka „=“): alias ili riječi prijevoda pripadaju retku ±1..3, a ne svojem.  py -X utf8 tools/izdanje/prijevod_susjed.py 04 US-MT mxs [nac]
import re, sys, unicodedata
from pathlib import Path
A = Path(__file__).resolve().parent; sys.path.insert(0, str(A)); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import citaj, igra_cfg, mapa  # noqa: E402
ed, igra, j = sys.argv[1:4]; c = igra_cfg(sys.argv[4] if len(sys.argv) > 4 else 'ir', igra); d = mapa(ed, c); T = {}; q = None
for r in (x for f in sorted((d / 'izlaz_prijevod').glob(f't__{j}__*.txt')) for x in f.read_text(encoding='utf-8').splitlines()):
    s = r.split('\t')
    if s[0] == 'Q': q = s[1]; T[q] = {}
    elif q and len(s) > 1: T[q][s[0]] = s[1:]
n = lambda s: ''.join(x for x in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(x))
rj = lambda s: {w for w in re.findall(r'\w+', n(s)) if len(w) > 3}
uk = 0
for x in citaj(d / 'final' / f'{c["jezik"]}.json'):
    A2 = x['antworten']; f = []; cesto = {}
    for y in A2:
        for w in rj(y['name']): cesto[w] = cesto.get(w, 0) + 1
    for k, y in enumerate(A2):
        w = T.get(x['code'], {}).get(y['nr'])
        if not w or w[0] == y['name']: continue
        al = [n(z.strip()) for z in (w[1] if len(w) > 1 else '').split(';')] + [n(w[0])]; svoj = [n(y['name'])] + [n(z) for z in y['aliase']]
        if any(z in svoj for z in al): continue
        vl = rj(' '.join(w[:2])); 
        if vl & rj(' '.join(svoj)): continue
        for l in (-1, 1, -2, 2, -3, 3):
            if 0 <= k + l < len(A2):
                o = A2[k + l]; zaj = {z for z in vl & rj(o['name']) if cesto[z] <= 2}
                if n(o['name']) in al or zaj: f.append((l, y['nr'], y['name'], w[0], o['name'], n(o['name']) in al)); break
    if f and (len(f) > 2 or any(z[5] for z in f)): uk += 1; print(igra, x['code'], len(f), 'od', len(A2), [z[:5] for z in f[:6]])
print(igra, 'sumnjivih pitanja', uk)

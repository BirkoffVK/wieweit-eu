"""Neprevedeni engleski odgovori u duelu.
  py -X utf8 tools/izdanje/duel_englesko.py 04 ko popis <j>      -> <j>/englesko.txt: rijec, sifre#polozaj, kako je drugdje
  py -X utf8 tools/izdanje/duel_englesko.py 04 ko primijeni <j>  <- <j>/englesko_zamjene.txt: rijec TAB zamjena [TAB sifra#polozaj, ...]
     (bez trece kolone vrijedi za sva mjesta s popisa) -> <j>/pregled/zzzzz_englesko.txt; poslije duel_prijevod.py spoji
  py -X utf8 tools/izdanje/duel_englesko.py 04 ko prosiri <j> [sifre koje se izuzimaju]   pokrenuti JEDNOM prije spoji (prepisuje svoju datoteku); ista zamjena i na mjestima kojih nema na popisu
     (samo rijeci s jednom zamjenom, bez mjesta gdje bi odala odgovor ili dala dva ista) -> <j>/pregled/zzzzzz_prosireno.txt
"""
import sys, json, re
from pathlib import Path
from collections import defaultdict
ed, igra, korak, j = sys.argv[1:5]
D = Path(f'content/izdanja/ed_{ed}/duel/{igra}')
ucitaj = lambda f: {q['c']: q for q in json.loads(f.read_text(encoding='utf-8'))}
EN = ucitaj(D / 'gotovo_en-GB.json'); F = {f.stem: ucitaj(f) for f in (D / 'prijevod/final').glob('*.json')}
LAT = [x for x in F if x not in ('bg', 'el', 'ru', 'uk', 'hy', 'ka', 'mk', 'at', 'chd', 'chf', 'chi', 'us', 'au', 'cae', 'sr', 'bs')]; T = D / 'prijevod' / j
if korak == 'popis':
    R = defaultdict(list); U = {}
    for c, q in EN.items():
        for i, o in enumerate(q['o'], 1):
            ista = lambda x: c in F[x] and F[x][c]['o'][i - 1]['t'].lower() == o['t'].lower()
            if c in F[j] and ista(j) and sum(map(ista, LAT)) <= len(LAT) // 2:
                R[o['t']].append(f"{c}#{i}{'*' if o['r'] else ''}")
                U.setdefault(o['t'], ' / '.join(f"{x} {F[x][c]['o'][i - 1]['t']}" for x in ('de', 'hr', 'fr', 'it', 'es', 'pl', 'sv') if x != j and x in F and not ista(x)))
    (T / 'englesko.txt').write_text('\n'.join(f"{w}\t{', '.join(m)}\t{U[w]}" for w, m in sorted(R.items())), encoding='utf-8')
    print(j, len(R), 'rijeci,', sum(map(len, R.values())), 'mjesta')
elif korak == 'prosiri':
    Z = {}; vise = set()
    for l in (T / 'englesko_zamjene.txt').read_text(encoding='utf-8').splitlines():
        p = [x.strip() for x in l.split('\t')]
        if len(p) < 2 or not p[1]: continue
        if len(p) > 2 and p[2] or Z.get(p[0], p[1]) != p[1]: vise.add(p[0])
        Z[p[0]] = p[1]
    B = {}
    for c, q in F[j].items():
        for i, o in enumerate(q['o']):
            w = EN[c]['o'][i]['t'] if c in EN else ''
            if w not in Z or w in vise or o['t'] != w or c in sys.argv[5:]: continue
            n = Z[w]
            if n.lower() in [x['t'].lower() for x in q['o']] or o['r'] and any(t in q['q'].lower() for t in re.findall(r'\w{4,}', n.lower())): print('  preskoceno', c, w, '->', n); continue
            o['t'] = n; B[c] = q; print('  ', c, ('*' if o['r'] else '') + w, '->', n, '|', q['q'][:110])
    (T / 'pregled/zzzzzz_prosireno.txt').write_text('\n\n'.join('\n'.join([f"Q\t{c}\t{q['q']}"] + [f"{i}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for i, o in enumerate(q['o'], 1)]) for c, q in B.items()), encoding='utf-8')
    print(j, 'prosireno', len(B), 'pitanja')
else:
    P = {l.split('\t')[0]: l.split('\t')[1] for l in (T / 'englesko.txt').read_text(encoding='utf-8').splitlines()}
    B = {}; n = 0
    for l in (T / 'englesko_zamjene.txt').read_text(encoding='utf-8').splitlines():
        p = [x.strip() for x in l.split('\t')]
        if len(p) < 2 or not p[1]: continue
        if p[0] not in P: print('NIJE NA POPISU', p[0]); continue
        for m in re.findall(r'(\d\d\.\d\d\.\d\d_\d+)#(\d)', p[2] if len(p) > 2 and p[2] else P[p[0]]):
            q = B.setdefault(m[0], json.loads(json.dumps(F[j][m[0]]))); o = q['o'][int(m[1]) - 1]
            if o['t'].lower() not in (p[0].lower(), p[1].lower()): print('DRUGI TEKST', m, o['t']); continue
            o['t'] = p[1]; n += 1
            if o['r'] and p[1].lower() in q['q'].lower(): print('ODAJE', m[0], q['q'], '->', p[1])
    for c, q in B.items():
        t = [o['t'].lower() for o in q['o']]
        if len(set(t)) < 4: print('DVA ISTA', c, t)
    (T / 'pregled/zzzzz_englesko.txt').write_text('\n\n'.join('\n'.join([f"Q\t{c}\t{q['q']}"] + [f"{i}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for i, o in enumerate(q['o'], 1)]) for c, q in B.items()), encoding='utf-8')
    print(j, n, 'zamjena u', len(B), 'pitanja')

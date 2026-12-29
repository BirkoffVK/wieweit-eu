"""Varijante duela (ista pitanja, prilagođen rječnik i pravopis): at chd (iz de), chf (fr), chi (it), us au cae (en), sr bs (hr), mxs (es), caf (fr).
  py -X utf8 tools/izdanje/duel_varijanta.py 04 ko pripremi <v> …   osnovni jezik -> prijevod/<v>/osnova/001-085.txt (chd: ß -> ss; caf: bez razmaka ispred ? ! ;)
  py -X utf8 tools/izdanje/duel_varijanta.py 04 ko spoji <v> …      osnova + prijevod/<v>/izmjene/*.txt -> prijevod/final/<v>.json
Nakon promjene osnovnog jezika dovoljno je ponoviti spoji: neizmijenjena pitanja uzima iz osnovnog jezika, a za izmijenjena javi ako se osnova promijenila.
"""
import sys, json, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
IZ = {'at': 'de', 'chd': 'de', 'chf': 'fr', 'chi': 'it', 'us': 'en', 'au': 'en', 'cae': 'en', 'sr': 'hr', 'bs': 'hr', 'mxs': 'es', 'caf': 'fr',
      **{v: 'mxs' for v in ('ars', 'cls', 'cos', 'pes', 'ves')}}   # 28. 12.: južnoamerički španjolski iz meksičkog (ustedes, latinoamerički naslovi filmova već su riješeni)
ed, igra, korak, *vv = sys.argv[1:]
D = Path(__file__).resolve().parents[2] / f'content/izdanja/ed_{ed}/duel/{igra}'; T = D / 'prijevod'
EN = json.loads((D / 'gotovo_en-GB.json').read_text(encoding='utf-8'))
def osnova(v):
    Q = EN if IZ[v] == 'en' else json.loads((T / f'final/{IZ[v]}.json').read_text(encoding='utf-8'))
    s = json.dumps([{'c': q['c'], 'q': q['q'], 'o': [{'t': o['t'], 'e': o['e'] or '', 'r': o['r']} for o in q['o']]} for q in Q], ensure_ascii=False)
    if v == 'caf': s = re.sub(r'[ \u00a0\u202f]+([?!;])', r'\1', s)
    M = {q['c']: q for q in json.loads(s.replace('ß', 'ss') if v == 'chd' else s)}
    return [M[q['c']] for q in EN]
blok = lambda q: '\n'.join([f"Q\t{q['c']}\t{q['q']}"] + [f"{i}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for i, o in enumerate(q['o'], 1)])
def citaj(f):
    R, q = {}, None
    for l in f.read_text(encoding='utf-8-sig').splitlines():
        s = [x.strip() for x in l.split('\t')]
        if s[0] == 'Q' and len(s) >= 3: q = {'c': s[1], 'q': s[2], 'o': []}; R[s[1]] = q
        elif q and s[0] in '1234' and s[0] and len(s) >= 3: q['o'].append({'t': s[2], 'e': s[3] if len(s) > 3 else '', 'r': s[1] == '*'})
    return R
for v in vv:
    Q = osnova(v); m = T / v
    if korak == 'pripremi':
        for x in ('osnova', 'izmjene'): (m / x).mkdir(parents=True, exist_ok=True)
        for i in range(0, len(Q), 100): (m / f'osnova/{i // 100 + 1:03d}.txt').write_text('\n\n'.join(map(blok, Q[i:i + 100])), encoding='utf-8')
        print(v, len(Q), 'pitanja iz', IZ[v]); continue
    S = {}; [S.update(citaj(f)) for f in sorted((m / 'osnova').glob('*.txt'))]
    Z = {}; [Z.update(citaj(f)) for f in sorted((m / 'izmjene').glob('*.txt'))]
    fali = [f'{i:03d}' for i in range(1, (len(Q) + 99) // 100 + 1) if not (m / f'izmjene/{i:03d}.txt').exists()]
    out, n, los, zast = [], 0, [], []
    for q in Q:
        z = Z.pop(q['c'], None)
        if z:
            if [o['r'] for o in z['o']] != [o['r'] for o in q['o']] or not z['q'] or any(not o['t'] for o in z['o']) or len({o['t'].casefold() for o in z['o']}) < 4: los.append(q['c'])
            else:
                if q['c'] in S and blok(S[q['c']]) != blok(q): zast.append(q['c'])
                q = z; n += 1
        out.append(q)
    (T / f'final/{v}.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
    print(v, len(out), 'pitanja, prilagođeno', n, '| paketi bez datoteke', fali, '| neispravni blokovi', los, '| nepoznate šifre', list(Z)[:5], '| osnova se promijenila', zast)

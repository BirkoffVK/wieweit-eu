# Izlaz batcha → prijedlozi/<oznaka>.json + pregled.txt. Provjere (Claude): alias samo ako je nov u cijelom pitanju; novi odgovor samo ako ga
# nema ni pod kojim nazivom; najviše 5 novih po pitanju; T i X idu u pregled.txt (ručna odluka u odluke.json).
import json, re, unicodedata, sys
from pathlib import Path
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D))
from var import VARIJANTE, izvor


def n(t):
    t = unicodedata.normalize('NFKD', (t or '').lower())
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[\W_]+', ' ', t).strip()


def parsiraj(v):
    out = defaultdict(lambda: {'A': [], 'N': [], 'T': [], 'X': []})
    for f in sorted((D / 'izlaz' / v).glob('*.txt')):
        q = None
        for red in f.read_text(encoding='utf-8').splitlines():
            red = red.replace('⇥', '\t').strip()
            if not red or red.startswith('```'):
                continue
            p = [x.strip() for x in red.split('\t')]
            if p[0] == 'Q' and len(p) > 1 and re.fullmatch(r'\d\d\.\d\d\.\d\d', p[1]):
                q = p[1]; out[q]; continue
            if p[0].startswith('=') or q is None or p[0] not in 'ANTX' or len(p) < 2:
                continue
            out[q][p[0]].append(p[1:])
    return out


def main():
    (D / 'prijedlozi').mkdir(exist_ok=True)
    pregled, izv = [], {}
    for v, (zg, *_r) in VARIJANTE.items():
        d = izv.setdefault(zg, izvor(zg))
        fr = {f['code']: f['frage'] for f in d['fragen']}
        po = defaultdict(dict)
        for a in d['antworten']:
            po[a['f']][a['code'].split('_')[1]] = a
        P = parsiraj(v)
        rez = {'A': {}, 'N': {}, 'T': {}, 'X': {}}
        st = defaultdict(int)
        for q, b in P.items():
            if q not in po:
                st['nepoznato pitanje'] += 1; continue
            zauzeto = {n(x) for a in po[q].values() for x in [a['n']] + a['a']}
            for r in b['A']:
                if len(r) < 2 or r[0] not in po[q]:
                    st['A krivi broj'] += 1; continue
                a = po[q][r[0]]
                for al in [x.strip() for x in r[1].split(';') if x.strip()]:
                    if n(al) in zauzeto or len(n(al)) < 3:
                        st['A već postoji'] += 1; continue
                    zauzeto.add(n(al)); rez['A'].setdefault(a['code'], []).append(al); st['A'] += 1
            novi = 0
            for r in b['N']:
                naziv = r[0]; al = [x.strip() for x in (r[1] if len(r) > 1 else '').split(';') if x.strip()]
                if not naziv or n(naziv) in zauzeto or any(n(x) in zauzeto for x in al) or novi >= 5:
                    st['N odbijen'] += 1; continue
                al = [x for x in al if n(x) != n(naziv)]
                zauzeto.update(n(x) for x in [naziv] + al); novi += 1
                rez['N'].setdefault(q, []).append([naziv] + al); st['N'] += 1
            if b['T']:
                rez['T'][q] = b['T'][0][0]; pregled.append(f'{v}\tT\t{q}\t{fr[q]}\t→\t{b["T"][0][0]}')
            for r in b['X']:
                if r[0] in po[q]:
                    rez['X'][po[q][r[0]]['code']] = r[1] if len(r) > 1 else ''
                    pregled.append(f'{v}\tX\t{po[q][r[0]]["code"]}\t{po[q][r[0]]["n"]}\t{r[1] if len(r) > 1 else ""}')
        nema = sorted(set(fr) - set(P))
        (D / 'prijedlozi' / f'{v}.json').write_text(json.dumps(rez, ensure_ascii=False, indent=0), encoding='utf-8')
        print(v, dict(st), 'T', len(rez['T']), 'X', len(rez['X']), 'pitanja bez izlaza', len(nema), nema[:8])
        for q, L in rez['N'].items():
            pregled.append(f'{v}\tN\t{q}\t{fr[q]}\t' + ' | '.join('; '.join(x) for x in L))
    (D / 'pregled.txt').write_text('\n'.join(pregled) + '\n', encoding='utf-8')


main()

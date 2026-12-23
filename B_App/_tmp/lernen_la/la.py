# Lernen na latinski (22. 12. 2026) - agenti iz pretplate, dva kruga: W (riječi) pa SF (rečenice + opisi).
#   py -X utf8 la.py ulaz_w | ulaz_sf | provjeri <W01|S01…> | dvojnici
import json, csv, re, sys, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
IZ = D.parent / 'lernen_svi' / 'izvor'
CO = D.parents[1] / 'content' / 'lernen'
r = lambda n: json.loads((IZ / f'{n}.json').read_text(encoding='utf-8'))
t = lambda n: list(csv.DictReader(open(CO / n, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
W = {x['kod']: x for x in r('woerter')}
B = {x['kod']: x for x in r('begriffe')}
EN = {x['kod']: x['en'] for x in t('begriffe.tsv')}
HRW = {}
for x in t('wortliste_hr.tsv'): HRW.setdefault(x['kod'], x['lema'])
S = collections.defaultdict(list)
for x in r('saetze'): S[x['kod']].append(x)
F = {x['kod']: x for x in r('fragen_novo')}
K = sorted(W)
DOZV = re.compile(r"^[A-Za-zëïöüäæœ ,.;:?!'’„“”\"()\-–—…0-9_{}/%&]*$")

def paketi(vel):
    out = []
    for p in sorted({k[2:4] for k in K}):
        kk = [k for k in K if k[2:4] == p]
        n = -(-len(kk) // vel)
        for i in range(n): out.append(kk[i * len(kk) // n:(i + 1) * len(kk) // n])
    return out
PW = {f'W{i:02d}': p for i, p in enumerate(paketi(320), 1)}
PS = {f'S{i:02d}': p for i, p in enumerate(paketi(125), 1)}

def tsv(p): return [l.split('\t') for l in p.read_text(encoding='utf-8').splitlines() if l.strip()] if p.exists() else []
def rijeci():
    w = {}
    for i in PW:
        for d in tsv(D / 'izlaz' / f'{i}.tsv'): w[d[0]] = d
    for i in PW:
        for d in tsv(D / 'ispravci' / f'{i}.tsv'): w[d[0]] = d
    for d in tsv(D / 'ispravci_W.tsv'): w[d[0]] = d
    return w

def ulaz_w():
    for i, kk in PW.items():
        (D / 'ulaz' / f'{i}.tsv').write_text('kod\tvrsta\trazina\tde\ten\thr\tmeaning\tnapomena\n' + '\n'.join('\t'.join([k, B[k]['vrsta'], B[k]['zone'] or '', W[k]['anzeige'], EN.get(k, ''), HRW.get(k, ''), B[k]['meaning'] or '', W[k]['napomena'] or '']) for k in kk) + '\n', encoding='utf-8')
        print(i, kk[0], kk[-1], len(kk))

def saetze_x(n): return {x['satz_id']: x for x in t(n)}
def ulaz_sf():
    w = rijeci(); lw = lambda k: w[k][1] if k in w else '?'
    en, hr = saetze_x('saetze_en.tsv'), saetze_x('saetze_hr.tsv')
    sk = next((c for c in ('satz', 'recenica') if c in next(iter(en.values()))), None)
    for i, kk in PS.items():
        o = []
        for k in kk:
            o.append(f"### {k} | {B[k]['vrsta']} | {B[k]['meaning']}\nLATIN: {lw(k)} | de: {W[k]['anzeige']} | en: {EN.get(k,'')}")
            for s in S[k]:
                sid = s['satz_id']
                o.append(f"S {sid} de: {s['satz']}\n  en: {en.get(sid, {}).get(sk, '')}\n  ablenker: " + ' | '.join(f"{a['kod']} de:{a['form']} LATIN:{lw(a['kod'])}" for a in s['ablenker']))
            if k in F: o.append(f"F {F[k]['frage_id']} de: {F[k]['de']}\n  en: {F[k]['en'] or ''}")
        (D / 'ulaz' / f'{i}.txt').write_text('\n'.join(o) + '\n', encoding='utf-8')
    print(len(PS), 'paketa')

def dvojnici():
    c = collections.defaultdict(list)
    for k, l in rijeci().items(): c[norm(l[1])].append(k)
    o = [f"{x} = " + ' ; '.join(f"{k} {EN.get(k,'')} [{B[k]['vrsta']}: {B[k]['meaning']}]" for k in kk) for x, kk in sorted(c.items()) if len(kk) > 1]
    (D / 'dvojnici.txt').write_text('\n'.join(o) + '\n', encoding='utf-8')
    print(len(rijeci()), 'rijeci,', len(o), 'latinskih rijeci s vise kodova')

def norm(x): return x.lower().strip()
def pw(i):
    g = []; d = {}
    for l in [l for k, l in rijeci().items() if k in PW[i]] + [l for l in tsv(D / 'izlaz' / f'{i}.tsv') if l[0] not in PW[i]]:
        if len(l) < 4: g.append(f'{l[0]}: manje od 4 stupca'); continue
        d[l[0]] = l; f = [x.strip() for x in l[3].split('|')]
        if len(f) != 3 or len({norm(x) for x in f}) != 3 or '' in f: g.append(f'{l[0]}: treba 3 razlicita kriva zapisa')
        if norm(l[2]) in map(norm, f) or norm(l[1]) in map(norm, f): g.append(f'{l[0]}: krivi zapis = tocna rijec')
        if any(not DOZV.match(x) or not x for x in l[1:3]) or re.search('[jJ]', l[1] + l[2]): g.append(f'{l[0]}: nedopusten znak ili j: {l[1]} / {l[2]}')
        if not DOZV.match(l[3].replace('|', '')): g.append(f'{l[0]}: krivi zapis s nedopustenim znakom: {l[3]}')
        if len(l[1].split()) > 4: g.append(f'{l[0]}: predugo ({l[1]})')
    g += [f'{k}: NEDOSTAJE' for k in PW[i] if k not in d] + [f'{k}: nije u paketu' for k in d if k not in PW[i]]
    c = collections.defaultdict(list)
    for k, l in d.items(): c[norm(l[1])].append(k)
    dv = {a: b for a, b in c.items() if len(b) > 1}
    return g, dv

def ps(i):
    g = []; w = rijeci(); s, f = {}, {}
    for l in tsv(D / 'izlaz' / f'{i}.tsv') + tsv(D / 'ispravci_S' / f'{i}.tsv'):
        if l[0] == 'S' and len(l) >= 4: s[l[1]] = l
        elif l[0] == 'F' and len(l) >= 3: f[l[1]] = l
        else: g.append('krivi redak: ' + ' '.join(l)[:80])
    for k in PS[i]:
        for x in S[k]:
            l = s.get(x['satz_id'])
            if not l: g.append(x['satz_id'] + ': NEDOSTAJE'); continue
            m = re.findall(r'\{([^{}]+)\}', l[2]); id_ = l[1]
            if len(m) != 1 or l[2].count('{') != 1: g.append(id_ + ': nije tocno jedna praznina'); continue
            if len(m[0].split()) > 4: g.append(id_ + ': praznina duza od 4 rijeci')
            a = [y.split(':', 1) for y in l[3].split('|')]
            if len(a) != 3 or any(len(y) != 2 or not y[1].strip() or y[0].strip() not in B for y in a): g.append(id_ + ': distraktori nisu 3 x kod:oblik'); continue
            ob = [norm(y[1]) for y in a]
            if len(set(ob + [norm(m[0])])) != 4: g.append(id_ + ': dva ista oblika medju odgovorima')
            if not DOZV.match(l[2] + ''.join(ob).replace('|', '')) : g.append(id_ + ': nedopusten znak')
            if re.search('j', l[2] + ' '.join(ob), re.I): g.append(id_ + ': slovo j')
        if k in F:
            l = f.get(F[k]['frage_id'])
            if not l: g.append(F[k]['frage_id'] + ': NEDOSTAJE'); continue
            if not DOZV.match(l[2]) or re.search('j', l[2], re.I): g.append(l[1] + ': nedopusten znak ili j')
            le = max((w[k][2] if k in w else '').split() or [''], key=len).lower()
            st = le[:max(4, len(le) - 3)]
            if len(le) >= 5 and re.search(r'(?<!\w)' + re.escape(st), l[2].lower()): g.append(f'{l[1]}: opis mozda sadrzi trazenu rijec ({le})')
    return g

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'provjeri':
        if a[1][0] == 'W':
            g, dv = pw(a[1]); print(f'{len(g)} gresaka'); print('\n'.join(g[:80])); print(f'{len(dv)} dvojnika (isti prikaz, vise kodova):')
            for x, kk in dv.items(): print(' ', x, '=', ' ; '.join(f"{k} {W[k]['anzeige']} ({EN.get(k,'')})" for k in kk))
        else:
            g = ps(a[1]); print(f'{len(g)} gresaka'); print('\n'.join(g[:80]))
    else: globals()[a[0]]()

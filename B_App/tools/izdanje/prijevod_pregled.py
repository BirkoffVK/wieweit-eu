# Pregled prijevoda (nakon spoji): opće riječi ostale na izvornom jeziku, početni glagol, regije u pitanju.  py -X utf8 tools/izdanje/prijevod_pregled.py 04 US-MT mxs
import collections, re, sys
from pathlib import Path
A = Path(__file__).resolve().parent; sys.path.insert(0, str(A)); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import citaj, igra_cfg, mapa  # noqa: E402
ed, igra, j = sys.argv[1:4]; c = igra_cfg('ir', igra); d = mapa(ed, c)
F = citaj(d / 'final' / f'{c["jezik"]}.json'); T = {}; q = None
for r in (d / 'izlaz_prijevod' / f't__{j}__001.txt').read_text(encoding='utf-8').splitlines():
    s = r.split('\t')
    if s[0] == 'Q': q = s[1]; T[q] = {'q': s[2], 'g': s[3], 'a': {}}
    elif q and len(s) > 1: T[q]['a'][s[0]] = s[1:]
print('GLAGOL', collections.Counter(t['q'].split()[0] for t in T.values()))
print('ENGLESKA REGIJA', [(k, t['q'][:110]) for k, t in T.items() if re.search(r'Mountain West|Southeast|Northeast|Midwest|West Coast|Pacific (Coast|States)|South Central|Southwest', t['q'] + t['g'])])
print('BEZ TOČKE', [k for k, t in T.items() if not t['q'].endswith('.')])
GEN = re.compile(r'\b(river|lake|creek|mount|mountains?|canyon|island|bay|falls|desert|valley|beach|forest|bridge|battle|war|church|museum|bird|snake|fish|tree|bread|cake|soup|salad|sauce|chicken|beef|pork|cheese|fries|apple|water|storm|snow|game|dance|dog|cat|horse|shoes?|hat|shirt|car|truck|house|kitchen|the|of|and)\b', re.I)
for x in F:
    t = T.get(x['code'])
    if not t: continue
    ist = [y['name'] for y in x['antworten'] if y['nr'] in t['a'] and t['a'][y['nr']][0] == y['name']]
    g = [n for n in ist if GEN.search(n)]; n = len(x['antworten'])
    if len(g) > max(6, .06 * n): print(f'{x["code"]} {len(ist)}/{n} isto, opće {len(g)} | {t["q"][:90]} | ' + '; '.join(g[:14]))

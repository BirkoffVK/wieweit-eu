# Popravak naslova (film, serija, knjiga, igra, lik): redci koji su ostali „=“ u prijevodu → prijevod_<j>/naslovi.txt za agenta; on piše izlaz_99_naslovi.txt (samo promjene), pa opet prijevod_agenti.py … spoji
#   py -X utf8 tools/izdanje/prijevod_naslovi.py 04 US-MT mxs 13.04.79,24.03.80
import sys
from pathlib import Path
A = Path(__file__).resolve().parent; sys.path.insert(0, str(A)); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import citaj, igra_cfg, mapa  # noqa: E402
ed, igra, j, kodovi = sys.argv[1:5]; c = igra_cfg('ir', igra); d = mapa(ed, c); T = {}; glava = {}; q = None
for r in (d / 'izlaz_prijevod' / f't__{j}__001.txt').read_text(encoding='utf-8').splitlines():
    s = r.split('\t')
    if s[0] == 'Q': q = s[1]; T[q] = {}; glava[q] = r
    elif q and len(s) > 1: T[q][s[0]] = s[1]
out, n = [], 0
for x in citaj(d / 'final' / f'{c["jezik"]}.json'):
    if x['code'] in kodovi.split(','):
        A2 = [y for y in x['antworten'] if T[x['code']][y['nr']] == y['name']]; n += len(A2)
        out.append(glava[x['code']] + '\n' + '\n'.join(f'{y["nr"]}\t{y["name"]}' for y in A2))
(d / f'prijevod_{j}' / 'naslovi.txt').write_text('\n\n'.join(out) + '\n', encoding='utf-8'); print(igra, len(out), 'pitanja', n, 'naslova')

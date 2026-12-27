# Usporedba SQL datoteka igre s final/*.json (broj, izvor, freigabe, tekst i poznatost po jeziku).  py -X utf8 tools/izdanje/sql_provjera.py 04 US-SC 20261227320300 [nac]
import collections, json, re, sys
from pathlib import Path
A = Path(__file__).resolve().parent; sys.path.insert(0, str(A)); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import citaj, igra_cfg, mapa  # noqa: E402
ed, igra, st = sys.argv[1:4]; c = igra_cfg(sys.argv[4] if len(sys.argv) > 4 else 'ir', igra); d = mapa(ed, c); n = collections.Counter(); zg = set(); fr = set(); raz = set(); T = collections.defaultdict(dict); Q = collections.defaultdict(dict)
for f in sorted((A.parents[1] / 'supabase/migrations').glob(f'{st}_*.sql')):
    t = f.read_text(encoding='utf-8'); m = re.search(r'insert into public\.(\w+)', t)
    if not m: continue
    D = json.loads(t[t.index('$j$') + 3:t.rindex('$j$')]); n[m[1]] += len(D)
    for x in D:
        zg.add(x['zielgruppe'])
        if m[1] == 'katalog_fragen': fr.add(x['freigabe']); raz.add(x['razina'])
        if m[1] == 'katalog_antworten_text': T[x['sprache']][x['code']] = (x['name'], x['pv_monat'])
        if m[1] == 'katalog_fragen_text': Q[x['sprache']][x['code']] = x['frage']
print(c['igra'], dict(n), zg, raz, 'freigabe', fr)
for j in [c['jezik']] + c['dodatni']:
    F = citaj(d / 'final' / f'{j}.json') or []; o = {f'{q["code"]}_{y["nr"]}': (y['name'], y['pv']) for q in F for y in q['antworten']}
    print(' ', j, len(F), 'pitanja', len(o), 'odgovora | jednako:', T[j] == o, Q[j] == {q['code']: q['frage'] for q in F})

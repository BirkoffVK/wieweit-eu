# Vlastite teme (tools/izdanje/teme/nac_izvan_europe.txt) → nac-<ISO>/dopuna/izvor/teme.json; postojeća pitanja = baza + već zadržana u ovom izdanju.  py -X utf8 tools/izdanje/teme_dopuna.py US CA AU MX
import json, shutil, sys
from pathlib import Path
A = Path(__file__).resolve().parent; B = A.parents[1] / 'content/izdanja/ed_04/nac'; T = {}; z = None
for r in (A / 'teme/nac_izvan_europe.txt').read_text(encoding='utf-8').splitlines():
    if r.startswith('## '): z = r[3:].strip()
    elif r.strip(): k, t = r.split(' ', 1); T.setdefault(z, {}).setdefault(k, []).append(t)
for z in sys.argv[1:]:                                    # „CA“ → pod dopuna; „CA/dopunae“ → pod dopunae (ime mora početi s „dopuna“, inače alat piše i ostala područja)
    iso, pod = (z.split('/') + ['dopuna'])[:2]; g = B / f'nac-{iso}'; d = g / pod; (d / 'izvor').mkdir(parents=True, exist_ok=True); shutil.copy(g / 'izvor/grupe.json', d / 'izvor/grupe.json')
    lose = [k for k in T[z] if k not in json.loads((g / 'izvor/grupe.json').read_text(encoding='utf-8'))]
    p = json.loads((g / 'izvor/pitanja.json').read_text(encoding='utf-8')); f = g / 'kandidati/pregledano.json'
    for q in json.loads((f if f.exists() else g / 'kandidati/provjereno.json').read_text(encoding='utf-8')):
        p.append({'code': q['id'], 'edition': '04', 'untergruppe': q['untergruppe'], 'bereich': None, 'frage': q['frage'], 'odg': [[a['name'], 0] for a in sorted(q['antworten'], key=lambda a: -a['b'])[:30]]})
    (d / 'izvor/pitanja.json').write_text(json.dumps(p, ensure_ascii=False), encoding='utf-8'); (d / 'izvor/teme.json').write_text(json.dumps(T[z], ensure_ascii=False, indent=1), encoding='utf-8')
    print(z, 'tema', sum(map(len, T[z].values())), 'nepoznate podgrupe', lose)

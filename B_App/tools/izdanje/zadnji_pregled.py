# Zadnji Sonnet pregled odabranih nac pitanja (sve liste, samo točnost).  py -X utf8 tools/izdanje/zadnji_pregled.py gradi|primijeni US CA …
# gradi: final/<jezik>.json → zadnji/ulaz_NN.md; agent piše zadnji/izlaz_NN.json {"<id>": ["naziv", …]}; primijeni: miče ih iz kandidati/dopunjeno.json (pa ponovno odabir)
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from zajednicko import igra_cfg, norm  # noqa: E402
B = Path(__file__).resolve().parents[2] / 'content/izdanja/ed_04/nac'
for z in sys.argv[2:]:
    c = igra_cfg('nac', z); d = B / f'nac-{z}'; o = d / 'zadnji'; o.mkdir(exist_ok=True)
    if sys.argv[1] == 'gradi':
        K = json.loads((d / 'final' / f"{c['jezik']}.json").read_text(encoding='utf-8')); pak, zn = [[]], 0
        for q in K:
            t = f"### {q['id']} – {q['frage']}\nGranice: {q['grenzen']}\n" + '; '.join(a['name'] for a in q['antworten']) + '\n'
            if zn + len(t) > 45000: pak.append([]); zn = 0
            pak[-1].append(t); zn += len(t)
        for i, p in enumerate(pak, 1): (o / f'ulaz_{i:02d}.md').write_text('\n'.join(p), encoding='utf-8')
        print(z, len(K), 'pitanja', len(pak), 'paketa')
    else:
        V = {}; [V.setdefault(k, set()).update(norm(x) for x in v) for f in sorted(o.glob('izlaz_*.json')) for k, v in json.loads(f.read_text(encoding='utf-8')).items()]
        p = d / 'kandidati/dopunjeno.json'; K = json.loads(p.read_text(encoding='utf-8')); n = 0; nema = []
        for q in K:
            s = V.get(q['id'], set()); ima = {norm(a['name']) for a in q['antworten']}; nema += [(q['id'], x) for x in s - ima]
            m = len(q['antworten']); q['antworten'] = [a for a in q['antworten'] if norm(a['name']) not in s]; n += m - len(q['antworten'])
        p.write_text(json.dumps(K, ensure_ascii=False, indent=1), encoding='utf-8'); print(z, 'maknuto', n, 'nenađenih naziva', len(nema), nema[:5])

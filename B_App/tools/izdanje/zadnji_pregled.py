# Zadnji Sonnet pregled odabranih nac pitanja (sve liste, samo točnost).  py -X utf8 tools/izdanje/zadnji_pregled.py gradi|primijeni US CA …
# gradi: final/<jezik>.json → zadnji/ulaz_NN.md; agent piše zadnji/izlaz_NN.json {"<id>": ["naziv", …]}; primijeni: miče ih iz kandidati/dopunjeno.json (pa ponovno odabir)
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from zajednicko import igra_cfg, norm  # noqa: E402
ED = sys.argv[sys.argv.index('--ed') + 1] if '--ed' in sys.argv else '04'     # 28. 12. 2026: --ed 03
B = Path(__file__).resolve().parents[2] / f'content/izdanja/ed_{ED}/nac'
IR = '--ir' in sys.argv                    # --ir: regija, sva ocijenjena pitanja iz kandidati/poznatost.json (bez van_rucno)
for z in [x for x in sys.argv[2:] if x not in ('--ir', '--ed', ED)]:
    c = igra_cfg('ir' if IR else 'nac', z); d = B.parent / 'ir' / f'ir-{z}' if IR else B / f'nac-{z}'; izv = d / 'kandidati' / ('poznatost.json' if IR else 'dopunjeno.json'); o = d / 'zadnji'; o.mkdir(exist_ok=True)
    if sys.argv[1] == 'gradi':
        K = json.loads((izv if IR else d / 'final' / f"{c['jezik']}.json").read_text(encoding='utf-8')); v = d / 'kandidati/van_rucno.json'
        if IR and v.exists(): K = [q for q in K if q['id'] not in json.loads(v.read_text(encoding='utf-8'))]
        pak, zn = [[]], 0
        for q in K:
            t = f"### {q['id']} – {q['frage']}\nGranice: {q['grenzen']}\n" + '; '.join(a['name'] for a in q['antworten']) + '\n'
            if zn + len(t) > 45000: pak.append([]); zn = 0
            pak[-1].append(t); zn += len(t)
        for i, p in enumerate(pak, 1): (o / f'ulaz_{i:02d}.md').write_text('\n'.join(p), encoding='utf-8')
        print(z, len(K), 'pitanja', len(pak), 'paketa')
    else:
        V = {}; [V.setdefault(k, set()).update(norm(x) for x in v) for f in sorted(o.glob('izlaz_*.json')) for k, v in json.loads(f.read_text(encoding='utf-8')).items()]
        p = izv; K = json.loads(p.read_text(encoding='utf-8')); n = 0; nema = []
        for q in K:
            s = V.get(q['id'], set()); ima = {norm(a['name']) for a in q['antworten']}; nema += [(q['id'], x) for x in s - ima]
            m = len(q['antworten']); q['antworten'] = [a for a in q['antworten'] if norm(a['name']) not in s]; n += m - len(q['antworten'])
        p.write_text(json.dumps(K, ensure_ascii=False, indent=1), encoding='utf-8'); print(z, 'maknuto', n, 'nenađenih naziva', len(nema), nema[:5])

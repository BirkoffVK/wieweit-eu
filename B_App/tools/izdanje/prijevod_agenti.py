# Prijevod IR liga preko agenata iz pretplate (umjesto Haiku Batcha).  py -X utf8 tools/izdanje/prijevod_agenti.py 04 <R> <jezik> paketi | spoji
#   paketi: final/<osnovni>.json → prijevod_<j>/ulaz_NN.txt (cijela pitanja, ~900 odgovora)
#   spoji:  prijevod_<j>/izlaz_NN.txt („=“ = isti naziv) → izlaz_prijevod/t__<j>__NNN.txt, ispis: fali / pomak / sumnjivo mnogo „=“; zatim izdanje.py … prijevod-spoji
import difflib, re, sys
from pathlib import Path
A = Path(__file__).resolve().parent; sys.path.insert(0, str(A)); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import citaj, igra_cfg, mapa  # noqa: E402
ed, igra, j, korak = sys.argv[1:5]; c = igra_cfg('ir', igra); d = mapa(ed, c); P = d / f'prijevod_{j}'; P.mkdir(exist_ok=True)
F = citaj(d / 'final' / f'{c["jezik"]}.json') or sys.exit('Prvo odabir')
if korak == 'paketi':
    if any(P.glob('ulaz_*.txt')): sys.exit('Paketi već postoje')
    pak, vel = [[]], 0
    for q in F:
        if pak[-1] and vel + len(q['antworten']) > 900: pak.append([]); vel = 0
        pak[-1].append(q); vel += len(q['antworten'])
    for n, dio in enumerate(pak, 1):
        (P / f'ulaz_{n:02d}.txt').write_text('\n\n'.join(f'Q\t{x["code"]}\t{x["frage"]}\t{x["grenzen"]}\n' + '\n'.join(f'{y["nr"]}\t{y["name"]}' + (f'\t{"; ".join(y["aliase"])}' if y['aliase'] else '')
                                                            for y in x['antworten']) for x in dio) + '\n', encoding='utf-8')
    print(c['igra'], j, len(pak), 'paketa,', len(F), 'pitanja,', sum(len(q['antworten']) for q in F), 'odgovora')
else:
    T, gdje = {}, {}
    for f in sorted(P.glob('izlaz_*.txt')):
        q = None
        for r in f.read_text(encoding='utf-8').splitlines():
            s = [x.strip() for x in r.split('\t')]
            if s[0] == 'Q' and len(s) >= 3: q = s[1]; T.setdefault(q, {'q': s[2], 'g': s[3] if len(s) > 3 else '', 'a': {}}); T[q].update(q=s[2], g=s[3] if len(s) > 3 else ''); gdje[q] = f.name
            elif q and re.fullmatch(r'\d{3}', s[0]) and len(s) > 1 and s[1]: T[q]['a'][s[0]] = s[1:]
    sl = lambda a, b: 1.0 if b == '=' else difflib.SequenceMatcher(None, a.casefold(), b.casefold()).ratio()
    fali, pomak, isto, dup, out = [], [], [], [], []
    for x in F:
        t = T.get(x['code'])
        if not t: fali.append(f'{x["code"]} cijelo'); continue
        A2 = x['antworten']; v = [t['a'].get(y['nr'], [''])[0] for y in A2]; n = sum(not k for k in v)
        if n: fali.append(f'{x["code"]} {n} odg. ({gdje[x["code"]]})')
        visak = set(t['a']) - {y['nr'] for y in A2}
        if visak: fali.append(f'{x["code"]} višak {sorted(visak)[:3]}')
        for i in range(0, len(A2), 25):
            par = [(k, A2[k]['name']) for k in range(i, min(i + 25, len(A2))) if v[k] and v[k] != '=']
            if len(par) < 8: continue
            r = {l: sum(sl(a, v[k + l]) if 0 <= k + l < len(v) and v[k + l] not in ('', '=') else 0 for k, a in par) / len(par) for l in range(-3, 4)}
            l = max(r, key=r.get)
            if l and r[l] > r[0] + .08: pomak.append((x['code'], i + 1, l, round(r[0], 2), round(r[l], 2), gdje[x['code']]))
        im = {}
        for k, y in enumerate(A2):
            if v[k]: im.setdefault((y['name'] if v[k] == '=' else v[k]).casefold(), []).append(y['name'])
        dup += [(x['code'], k, w) for k, w in im.items() if len(w) > 1]
        mala = [k for k, y in enumerate(A2) if y['name'][:1].islower()]; u = sum(v[k] == '=' for k in mala)
        if len(mala) > 15 and u > .5 * len(mala): isto.append((x['code'], x['frage'], f'{u}/{len(mala)}', gdje[x['code']]))
        if j == 'mxs':    # regija ostala na engleskom
            for k in 'qg':
                t[k] = re.sub(r'\b(de|en)(l| el| la)? Mountain West\b', lambda m: ('del' if m[1] == 'de' else 'en el') + ' Oeste Montañoso', t[k])
                t[k] = re.sub(r'\b(el )?Mountain West\b', 'el Oeste Montañoso', t[k])
        out.append(f'Q\t{x["code"]}\t{t["q"]}\t{t["g"]}\n' + '\n'.join('\t'.join([y['nr'], y['name'] if w[0] == '=' else w[0], '; '.join(y['aliase']) if w[0] == '=' and len(w) < 2 else ('; '.join(dict.fromkeys(z for v2 in w[1].split(';') for z in ([y['name']] + y['aliase'] if v2.strip() == '=' else [v2.strip()]) if z)) if len(w) > 1 else '')])
                                                                    for y in A2 if (w := t['a'].get(y['nr'])) and w[0]))
    (d / 'izlaz_prijevod').mkdir(exist_ok=True); (d / 'izlaz_prijevod' / f't__{j}__001.txt').write_text('\n\n'.join(out) + '\n', encoding='utf-8')
    print(c['igra'], j, 'prevedeno', len(out), '/', len(F), '| FALI', len(fali), fali[:12], '\n POMAK', pomak[:12], '\n MNOGO ISTIH (opće riječi)', isto[:12], '\n ISTI PRIJEVOD', len(dup), dup[:25])

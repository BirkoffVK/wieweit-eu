# IR regija cijela iz pretplate (bez Batcha): plan tema, čišćenje i poznatost preko agenata. Ostali koraci su u izdanje.py.
#   py -X utf8 tools/izdanje/ir_agenti.py <ed> <IGRA> priprema            → izvor/grupe.json, izvor/zabranjeno.txt, izvor/ponuda.tsv (radi Claude, jednom za sve regije)
#   … plan       izvor/plan.tsv (podgrupa<TAB>tema<TAB>granice) → provjera rasporeda + izvor/pisanje_<područje>.md za pisce
#   … paketi     kandidati/dopunjeno.json (ili pregledano) → ciscenje/ulaz_NN.txt; agent piše ciscenje/izlaz_NN.txt
#   … spoji      ciscenje/izlaz_NN.txt → kandidati/poznatost.json (pv = 400 + 1000 × %; X = van); ciscenje/fali.txt = što nije ocijenjeno
import json, random, re, sys
from collections import Counter
from pathlib import Path
A = Path(__file__).resolve().parent; sys.path.insert(0, str(A)); sys.stdout.reconfigure(encoding='utf-8')
from zajednicko import IZDANJA, BEREICHE, REGISTAR, citaj, pisi, igra_cfg, mapa  # noqa: E402
import izdanje  # noqa: E402
ed, igra, korak = sys.argv[1:4]
c = igra_cfg('ir', igra); d = mapa(ed, c); G = citaj(d / 'izvor' / 'grupe.json')
if korak == 'priprema':
    pisi(d / 'izvor' / 'grupe.json', citaj(IZDANJA / f'ed_{ed}' / 'ir' / 'ir-DACH' / 'izvor' / 'grupe.json')); pisi(d / 'izvor' / 'pitanja.json', [])
    ko = [q['frage'] for q in citaj(IZDANJA / f'ed_{ed}' / 'ko' / 'ko' / 'final' / 'en.json')]
    reg = lambda n: [r.split('\t')[5] for r in (REGISTAR / f'{n}.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    drz = c['gebiet'].split('-')[1]
    (d / 'izvor' / 'zabranjeno.txt').write_text('# Already in the continent game\n' + '\n'.join(sorted(set(reg('ko') + ko))) + f'\n\n# Already in the national game ({drz})\n'
                                               + '\n'.join(sorted(set(reg(f'nac-{drz}')))) + '\n', encoding='utf-8')
    B = [r.split('\t') for r in (IZDANJA / 'banka' / 'banka_ir.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    random.Random(ed + drz).shuffle(B); sve = [k for k in citaj(IZDANJA / 'lokalne_igre.json') if k.split('-')[1] == drz and not k.endswith('-SVE')]
    moje = sorted(B[sve.index(c['gebiet'])::len(sve)])
    (d / 'izvor' / 'ponuda.tsv').write_text('\n'.join('\t'.join([r[1], r[2].replace('{REGION}', c['opis']), r[3]]) for r in moje) + '\n', encoding='utf-8')
    print(c['igra'], 'ponuda', len(moje))
elif korak == 'plan':
    P = [r.split('\t') for r in (d / 'izvor' / 'plan.tsv').read_text(encoding='utf-8').splitlines() if r.strip()]
    lose = [r for r in P if len(r) < 2 or r[0] not in G]
    if lose: sys.exit(f'Loši retci (podgrupa<TAB>tema<TAB>granice): {lose[:5]}')
    ist = [t for t, n in Counter(r[1].casefold() for r in P).items() if n > 1]
    u = (A / 'upute' / 'ir_pisanje_agent.md').read_text(encoding='utf-8').replace('{OPSEG}', izdanje.opseg(c)).replace('{JEZIK}', c['jezik_naziv']).replace('{GLAGOL}', c['glagol'])
    for b in BEREICHE:
        R = sorted(r for r in P if G[r[0]]['bereich'] == b); cn = Counter(r[0] for r in R)
        print(f'{b:13} {len(R)} tema, {len(cn)} podgrupa, najviše {max(cn.values(), default=0)}' + ('  ← treba 28 tema u barem 12 podgrupa, najviše 3 po podgrupi' if len(R) < 28 or len(cn) < 12 or max(cn.values()) > 3 else ''))
        t = u.replace('{IZLAZ}', str(d / 'izlaz').replace('\\', '/')) + '\n## Topics\n'
        for k in sorted(cn): t += f'\nFile p__{k.replace(".", "_")}.txt (subgroup {k})\n' + ''.join(f'- {r[1]}' + (f' – {r[2]}' if len(r) > 2 and r[2] else '') + '\n' for r in R if r[0] == k)
        (d / 'izvor' / f'pisanje_{b}.md').write_text(t, encoding='utf-8')
    print('ukupno', len(P), 'isti tekst:', ist)
else:
    K = izdanje.faza(d, 'dopunjeno') or izdanje.faza(d, 'pregledano'); C = d / 'ciscenje'; C.mkdir(exist_ok=True)
    if korak == 'paketi':
        dio, vel, n = [], 0, 0
        def van():
            global dio, vel, n
            if dio: n += 1; (C / f'ulaz_{n:02d}.txt').write_text('\n'.join(dio) + '\n', encoding='utf-8'); dio, vel = [], 0
        for q in K:
            if vel + len(q['antworten']) > 900: van()
            dio.append(f"\n### {q['id']} {q['frage']} [{q['grenzen']}]"); vel += len(q['antworten'])
            dio += [f"{i}\t{x['name']}" for i, x in enumerate(q['antworten'], 1)]
        van(); print(n, 'paketa,', len(K), 'pitanja,', sum(len(q['antworten']) for q in K), 'odgovora')
    elif korak == 'spoji':
        O = {}
        for f in sorted(C.glob('izlaz_*.txt')):
            k = None
            for r in f.read_text(encoding='utf-8').splitlines():
                if m := re.match(r'#+\s*(\S+)', r): k = m[1]; continue
                m = re.match(r'\s*(\d+)\s+(X|\d+(?:[.,]\d+)?)\b', r)
                if m and k: O[k, int(m[1])] = m[2]
        fali, van, out = [], 0, []
        for q in K:
            A2 = []
            for i, x in enumerate(q['antworten'], 1):
                v = O.get((q['id'], i))
                if v is None: fali.append(f"{q['id']}\t{i}\t{x['name']}")
                elif v == 'X': van += 1; continue
                else: x['pv'] = round(400 + 1000 * min(100.0, float(v.replace(',', '.'))))
                A2.append(x)
            q['antworten'] = izdanje.j2(A2); out.append(q)
        (C / 'fali.txt').write_text('\n'.join(fali), encoding='utf-8'); pisi(d / 'kandidati' / 'poznatost.json', out)
        n = sorted(len(q['antworten']) for q in out)
        print(len(out), 'pitanja, odgovora', sum(n), 'medijan', n[len(n) // 2], 'izbačeno', van, 'neocijenjeno', len(fali), '· po području', dict(Counter(G[q['untergruppe']]['bereich'] for q in out)), '· kratkih (≤12)', sum(x <= 12 for x in n))

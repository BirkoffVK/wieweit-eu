"""Prijevod gotovih duel pitanja iz pretplate (Haiku agenti prevode, Sonnet pregledava). Iz B_App/:
  py -X utf8 tools/izdanje/duel_prijevod.py <ed> <igra> izvor            paketi po 100 + popis
  … pripremi <j,…>    upute po jeziku (prijevod/<j>/uputa.md, uputa_pregled.md)
  … spoji <j,…>       izlaz + pregled → final/<j>.json, nedostaje u <j>/fali.txt, strojne sumnje u <j>/sumnje.txt
  … slijepo <j> [n]   pitanja bez ključa u <j>/slijepo/NNN.txt (n po datoteci, zadano 350; upute/duel_slijepo.md)
  … usporedi <j>      odgovori o_NNN.txt prema ključu"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
B = Path(__file__).resolve().parents[2]
ed, igra, korak = sys.argv[1:4]
D = B / f'content/izdanja/ed_{ed}/duel/{igra}'; T = D / 'prijevod'
G = json.loads((D / 'gotovo_en-GB.json').read_text(encoding='utf-8')); S = {q['c']: q for q in G}
CIR = {'mk', 'bg', 'uk', 'ru'}
PISMO = {**{j: '[Ѐ-ӿ]' for j in CIR}, 'el': '[Ͱ-Ͽἀ-῿]', 'hy': '[԰-֏]', 'ka': '[Ⴀ-ჿ]'}


def jezici():
    sys.argv = sys.argv[:1]
    sys.path.insert(0, str(B / '_tmp/duel_152'))
    from tr import L
    return L


def citaj(f):
    out, cur = {}, None
    for l in f.read_text(encoding='utf-8-sig').replace('⇥', '\t').splitlines():
        m = re.match(r'\s*Q\s*(\d\d\.\d\d\.\d\d_\d+)\s+(\S.*)', l)  # i kad fali TAB iza sifre
        s = ['Q', m[1], m[2].strip()] if m else [x.strip() for x in l.split('\t')]
        if s[0][:1] == 'Q' and not m: print('  NECITLJIV REDAK', f.parent.parent.name, f.parent.name, f.name, l[:90]); cur = None
        elif s[0] == 'Q': cur = out[s[1]] = {'q': s[2], 'o': {}}
        elif s[0] == '?' and len(s) >= 2: out[s[1]] = {'nema': s[-1]}; cur = None
        elif cur and s[0] in ('1', '2', '3', '4') and len(s) >= 2:
            if s[1] in ('*', '-', '+') and len(s) >= 3: cur.setdefault('m', {})[int(s[0])] = s.pop(1)
            if int(s[0]) in cur['o']: print('  DVAPUT ISTI ODGOVOR', f.parent.parent.name, f.parent.name, f.name, l[:90])
            cur['o'][int(s[0])] = (s[1], s[2] if len(s) > 2 else '')
    return out


if korak == 'izvor':
    (T / 'izvor').mkdir(parents=True, exist_ok=True)
    for i in range(0, len(G), 100):
        (T / 'izvor' / f'{i // 100 + 1:03d}.txt').write_text('\n\n'.join('\n'.join([f"Q\t{q['c']}\t{q['q']}"] + [f"{n}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for n, o in enumerate(q['o'], 1)]) for q in G[i:i + 100]), encoding='utf-8')
    print('paketa', (len(G) + 99) // 100)
elif korak == 'pripremi':
    jj = sys.argv[4].split(','); L = jezici()
    for j in jj:
        zg, iso, jez, zem, grad, opis, pismo, mj = L[j]
        for m in ('izlaz', 'pregled'): (T / j / m).mkdir(parents=True, exist_ok=True)
        for a, b in (('duel_prijevod.md', 'uputa.md'), ('duel_prijevod_pregled.md', 'uputa_pregled.md')):
            t = (B / 'tools/izdanje/upute' / a).read_text(encoding='utf-8')
            for k, v in {'JEZIK': jez, 'ZEMLJA': zem, 'OPIS': opis, 'PISMO': pismo, 'MJESTA': mj, 'J': j}.items(): t = t.replace('{' + k + '}', v)
            (T / j / b).write_text(t, encoding='utf-8')
        print(j, zg, jez)
elif korak == 'spoji':
    (T / 'final').mkdir(exist_ok=True)
    for j in sys.argv[4].split(','):
        R, n = {}, {}
        for m in ('izlaz', 'pregled'):
            for f in sorted((T / j / m).glob('*.txt')):
                x = citaj(f); n[m] = n.get(m, 0) + len(x)
                R.update({c: v for c, v in x.items() if c in S})
        out, fali, nema, sum_ = [], [], {}, []
        for q in G:
            r = R.get(q['c'])
            if r and 'nema' in r: nema[q['c']] = r['nema']; continue
            if not r or len(r['o']) != 4 or not all(a for a, _ in r['o'].values()): fali.append(q['c']); continue
            m = r.get('m', {}); raz = []
            if m:
                tocan = next(i for i, x in enumerate(q['o'], 1) if x['r'])
                if [i for i, x in m.items() if x == '*'] != [tocan]: raz.append('KRIVA OZNAKA TOČNOG')
            elif j != 'de': raz.append('bez oznake točnog')
            o = [{**x, 't': r['o'][i][0], 'e': r['o'][i][1]} for i, x in enumerate(q['o'], 1)]
            if len({a['t'].lower() for a in o}) < 4: raz.append('dva ista odgovora')
            t = next(a['t'] for a in o if a['r'])
            kor = {w[:5] for w in re.findall(r'\w+', t.lower()) if len(w) > 4}
            if any(k in r['q'].lower() and not sum(k in a['t'].lower() for a in o if not a['r']) >= 2 for k in kor): raz.append('odgovor u pitanju')
            if sorted(re.findall(r'\d{3,}', re.sub(r'(?<=\d)[ .,\u00a0\u202f](?=\d{3}\b)', '', r['q']))) != sorted(re.findall(r'\d{3,}', re.sub(r'(?<=\d)[ .,](?=\d{3}\b)', '', q['q']))): raz.append('brojevi')
            if re.search(r'\b(which|what|the|of the|whose)\b', re.sub(r'["“„«»”\'].*?["“”»«\']', '', r['q']), re.I) and j not in ('us', 'au', 'cae'): raz.append('engleski')
            if j in PISMO and not re.search(PISMO[j], r['q']): raz.append('pismo')
            if any(not a['e'] for a in o): raz.append('bez objašnjenja')
            if raz: sum_.append(f"{q['c']}\t{', '.join(raz)}\t{q['q']}\t{r['q']}\t" + ' / '.join(('*' if a['r'] else '') + a['t'] for a in o))
            out.append({'c': q['c'], 'q': r['q'], 'o': o})
        (T / 'final' / f'{j}.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
        (T / j / 'fali.txt').write_text('\n'.join(fali), encoding='utf-8'); (T / j / 'sumnje.txt').write_text('\n'.join(sum_), encoding='utf-8')
        # popis po paketu koji pregled mora posebno pogledati: strojne sumnje + pitanja kojima se izvor mijenjao tijekom prijevoda
        (T / j / 'provjeri').mkdir(exist_ok=True); PR = {}; pak = {q['c']: f'{i // 100 + 1:03d}' for i, q in enumerate(G)}
        for l in sum_: PR.setdefault(pak[l.split('\t')[0]], []).append('sumnja\t' + '\t'.join(l.split('\t')[:2]))
        iz = T / j / 'izmijenjeno.txt'
        for l in iz.read_text(encoding='utf-8').splitlines() if iz.exists() else []: PR.setdefault(l.split('\t')[0], []).append('izvor izmijenjen\t' + '\t'.join(l.split('\t')[1:]))
        for k in set(pak.values()): (T / j / 'provjeri' / f'{k}.txt').write_text('\n'.join(PR.get(k, ['NONE'])), encoding='utf-8')
        print(j, 'prevedeno', len(out), '/', len(G), n, 'fali', len(fali), 'nema', len(nema), dict(list(nema.items())[:8]), 'sumnje', len(sum_))
elif korak in ('slijepo', 'usporedi'):
    j = sys.argv[4]; m = T / j / 'slijepo'; m.mkdir(exist_ok=True)
    F = json.loads((T / 'final' / f'{j}.json').read_text(encoding='utf-8'))
    if korak == 'slijepo':
        n = int(sys.argv[5]) if len(sys.argv) > 5 else 350
        for i in range(0, len(F), n):
            (m / f'{i // n + 1:03d}.txt').write_text('\n\n'.join('\n'.join([q['c'], q['q']] + [f"{k} {o['t']}" for k, o in enumerate(q['o'], 1)]) for q in F[i:i + n]), encoding='utf-8')
        print('datoteka', (len(F) + n - 1) // n)
    else:
        K = {q['c']: q for q in F}; vid = {}
        for f in sorted(m.glob('o_*.txt')):
            for l in f.read_text(encoding='utf-8-sig').splitlines():
                s = [x.strip() for x in l.split('\t')]
                if s[0] in K and len(s) > 1: vid[s[0]] = s[1:]
        L = [(c, not (v[0] in '1234' and v[0] and K[c]['o'][int(v[0]) - 1]['r']), v[1] if len(v) > 1 else '') for c, v in vid.items()]
        L = [x for x in L if x[1] or x[2].startswith('!')]
        print('odgovora', len(vid), '/', len(F), 'krivo', sum(x[1] for x in L), 'oznaka !', sum(bool(x[2]) for x in L))
        for c, k, o in L: print(c, 'KRIVO' if k else '', '| EN', S[c]['q'], [('*' if a['r'] else '') + a['t'] for a in S[c]['o']], '|', K[c]['q'], [('*' if a['r'] else '') + a['t'] for a in K[c]['o']], '| rekao', vid[c][0], o)

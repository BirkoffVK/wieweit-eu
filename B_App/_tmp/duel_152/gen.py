# Duel ed_03 iz 152 zajednička pitanja (Kresimir 15. 12. 2026): engleski izvor (en-GB, pv ≥ 2.000) → Haiku Batch piše pitanje s 4 odgovora
# po odgovoru liste (stil B = trag, stil A = pripadnost listi); zatim provjera, upis, prijevodi jezik po jezik.
#   py -X utf8 gen.py posalji <kodovi|sve> [--po N] [--pv 2000] [--da]   – procjena / slanje
#   py -X utf8 gen.py stanje | preuzmi
#   py -X utf8 gen.py spoji                       – izlaz/*.txt → final/en.json + izvjestaj.txt (automatska provjera)
import datetime, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent / 'ir_dach_pitanja'))
import ir  # noqa: E402
ir.D = D
CILJ = 40   # ciljnih odgovora po zahtjevu


def liste():
    t = (D / 'izvor' / 'liste.json').read_text(encoding='utf-8')
    return {x['code']: x for x in json.loads(t[t.index('{'):])['rows']}


def arg(a, k, d):
    return type(d)(a[a.index(k) + 1]) if k in a else d


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', re.sub(r'^(the|a|an) ', '', s))


def posalji(a):
    L = liste()
    kod = a[1]
    kodovi = list(L) if kod == 'sve' else kod.split(',')
    po, pv = arg(a, '--po', 10**6), arg(a, '--pv', 2000)
    up = (D / 'upute.md').read_text(encoding='utf-8')
    req = []
    for k in kodovi:
        x = L[k]
        ant = x['ant'] or []
        cilj = [y for y in ant if (y['pv'] or 0) >= pv][:po]
        sve = '\n'.join(y['n'] + (f" ({'; '.join(y['al'])})" if y['al'] else '') for y in ant)
        for i in range(0, len(cilj), CILJ):
            txt = (f"List question: {x['frage']}\n" + (f"Limits: {x['grenzen']}\n" if x['grenzen'] else '') +
                   f"\nComplete list of accepted answers ({len(ant)}):\n{sve}\n\nTargets (code<TAB>answer):\n" +
                   '\n'.join(f"{y['c']}\t{y['n']}" for y in cilj[i:i + CILJ]))
            req.append({'custom_id': f'{k.replace(".", "_")}__{i // CILJ + 1}', 'params': {'model': ir.MODEL, 'max_tokens': 32000,
                        'output_config': {'effort': 'low'}, 'system': up, 'messages': [{'role': 'user', 'content': txt}]}})
    n = sum(len([y for y in (L[k]['ant'] or []) if (y['pv'] or 0) >= pv][:po]) for k in kodovi)
    zn = sum(len(r['params']['system']) + len(r['params']['messages'][0]['content']) for r in req)
    tu, ti = zn / 3.5, n * 220
    usd = tu / 1e6 * ir.CIJENA[0] + ti / 1e6 * ir.CIJENA[1]
    print(f'Haiku duel ed_03 (en): {len(kodovi)} lista, {n} ciljeva, {len(req)} zahtjeva ≈ {tu / 1e6:.2f} M ulaz + {ti / 1e6:.2f} M izlaz ≈ {usd:.2f} $ (procjena; stvarno često 2–3 ×)')
    if '--da' not in a:
        print('Nije poslano (bez --da).'); return
    import anthropic
    b = anthropic.Anthropic(api_key=ir.kljuc()).messages.batches.create(requests=req)
    (D / 'batch').mkdir(exist_ok=True)
    st = ir.stanje_dat()
    st.append({'id': b.id, 'ime': f'duel152_{len(kodovi)}_{datetime.datetime.now():%Y%m%d_%H%M}', 'zahtjeva': len(req), 'procjena_usd': round(usd, 3),
               'poslano': datetime.datetime.now().isoformat(timespec='seconds'), 'preuzeto': False, 'izlaz': 'izlaz'})
    (D / 'batch' / 'stanje.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Poslano: {b.id}')


def spoji():
    L = liste()
    kod_liste = {y['c']: k for k, x in L.items() for y in (x['ant'] or [])}
    imena = {k: {norm(y['n']) for y in (x['ant'] or [])} | {norm(al) for y in (x['ant'] or []) for al in (y['al'] or [])} for k, x in L.items()}
    cilj_ime = {y['c']: y['n'] for x in L.values() for y in (x['ant'] or [])}
    out, izv, br = [], [], {}
    for f in sorted((D / 'izlaz').glob('*.txt')):
        cur = None
        bl = []
        for l in f.read_text(encoding='utf-8').splitlines() + ['']:
            s = l.rstrip('\r').split('\t')
            if s[0] == '?' and len(s) >= 2:
                br['?'] = br.get('?', 0) + 1; izv.append(f'{s[1]}\t?\t{s[2] if len(s) > 2 else ""}'); continue
            if s[0] == 'Q' and len(s) >= 4:
                cur = {'c': s[1].strip(), 'stil': s[2].strip(), 'q': s[3].strip(), 'o': []}; bl.append(cur); continue
            if cur and s[0].strip() in '1234' and s[0].strip() and len(s) >= 3:
                cur['o'].append({'nr': int(s[0]), 'r': s[1].strip() == '*', 't': s[2].strip(), 'e': s[3].strip() if len(s) > 3 else ''})
        for q in bl:
            k = kod_liste.get(q['c'])
            razlog = None
            if not k:
                razlog = 'nepoznata šifra'
            elif len(q['o']) != 4 or sum(o['r'] for o in q['o']) != 1:
                razlog = 'oblik'
            elif len({norm(o['t']) for o in q['o']}) < 4:
                razlog = 'dvostruki odgovor'
            elif norm(next(o['t'] for o in q['o'] if o['r'])) != norm(cilj_ime[q['c']]) and q['stil'] == 'A':
                razlog = 'točan ≠ cilj'
            elif q['stil'] == 'A' and any(norm(o['t']) in imena[k] for o in q['o'] if not o['r']):
                razlog = 'distraktor je na listi'
            elif norm(cilj_ime[q['c']]) and len(norm(cilj_ime[q['c']])) > 3 and norm(cilj_ime[q['c']]) in norm(q['q']):
                razlog = 'pitanje otkriva odgovor'
            if razlog:
                br[razlog] = br.get(razlog, 0) + 1; izv.append(f"{q['c']}\t{razlog}\t{q['q']}")
            else:
                br['ok'] = br.get('ok', 0) + 1
                out.append({**q, 'lista': k, 'gruppe': L[k]['gruppe']})
    (D / 'final').mkdir(exist_ok=True)
    (D / 'final' / 'en.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    (D / 'izvjestaj.txt').write_text('\n'.join(izv) + '\n', encoding='utf-8')
    print(br, '| stil B', sum(1 for q in out if q['stil'] == 'B'), 'A', sum(1 for q in out if q['stil'] == 'A'))


if __name__ == '__main__':
    a = sys.argv[1:]
    {'posalji': lambda: posalji(a), 'preuzmi': ir.preuzmi, 'stanje': ir.stanje, 'spoji': spoji}[a[0]]()

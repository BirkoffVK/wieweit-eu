"""Provjera odluka agenata (odluke/<šifra>.json) i slaganje konačnih lista (final/<šifra>.json).
Konačna lista = postojeći odgovori (šifra i pv ostaju; + prihvaćeni novi aliasi) + novi odgovori (ok) s pv iz poznatosti.
Pokretanje: py -X utf8 _tmp/dopuna_152_en/slozi.py   (iz B_App) – piše final/ i ispisuje greške i brojke."""
import json, glob, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from spoji import norm

OVDJE = Path(__file__).parent
PV = {5: 20000, 4: 6000, 3: 2000, 2: 600, 1: 150}   # ista ljestvica kao postojeće procjene u 152 listama


def main():
    (OVDJE / 'final').mkdir(exist_ok=True)
    greske, ukupno = [], {'pitanja': 0, 'postojeci': 0, 'novi': 0, 'van': 0, 'aliasi_postojecim': 0, 'sudari': 0}
    for f in sorted(glob.glob(str(OVDJE / 'spoj' / '*.json'))):
        s = json.loads(open(f, encoding='utf-8').read())
        k = s['question_code']
        fo = OVDJE / 'odluke' / f'{k}.json'
        if not fo.exists():
            continue
        try:
            o = json.loads(fo.read_text(encoding='utf-8'))
        except Exception as e:
            greske.append(f'{k}: JSON {e}'); continue
        kand = {c['i']: c for c in s['kandidati']}
        post = {a['code']: a for a in s['postojeci']}
        odl = {}
        for r in o['kandidati']:
            if not isinstance(r, list) or len(r) < 3:
                greske.append(f'{k}: redak {r}'); continue
            i, d, p = r[0], r[1], r[2]
            ime = r[3] if len(r) > 3 else ''
            if i in odl:
                greske.append(f'{k}: kandidat {i} dvaput')
            odl[i] = (d, p, ime)
        fali = sorted(set(kand) - set(odl))
        visak = sorted(set(odl) - set(kand))
        if fali or visak:
            greske.append(f'{k}: fali {len(fali)} {fali[:8]} · višak {visak[:8]}')
        van_al = {}
        for ref, al in o.get('aliasi_van', []):
            van_al.setdefault(ref, set()).add(norm(al))
        # konačni odgovori
        izlaz = []
        for a in s['postojeci']:
            izlaz.append({'code': a['code'], 'name': a['name'], 'aliases': list(a['aliases']), 'pv': a['pv'], 'novo': False,
                          'novi_aliasi': [x for x in a['novi_aliasi'] if norm(x) not in van_al.get(f'E:{a["code"]}', set())]})
        po_kodu = {a['code']: a for a in izlaz}
        for i in odl:
            d = odl[i][0]
            if isinstance(d, str) and re.fullmatch(r'[EK]:\S+', d):
                odl[i] = ('=' + d,) + odl[i][1:]
        novi = {}
        alias_of = lambda i, c: [x for x in [c['name']] + c['aliases'] if norm(x) not in van_al.get(f'K:{i}', set())]

        def cilj(i, put=()):
            """Kamo vodi kandidat: ('novi', j) / ('post', code) / None (otpada)."""
            d = odl[i][0]
            if d == 'ok':
                return ('novi', i)
            if isinstance(d, str) and d.startswith('=E:'):
                return ('post', d[3:]) if d[3:] in po_kodu else None
            if isinstance(d, str) and re.fullmatch(r'=K:\d+', d):
                j = int(d[3:])
                if j in put or j not in odl or j == i:
                    return None
                return cilj(j, put + (i,))
            return None
        for i in sorted(odl):
            if i not in kand:
                continue
            d, p, ime = odl[i]
            c = kand[i]
            if d == 'ok':
                if p not in PV:
                    greske.append(f'{k}: kandidat {i} poznatost {p}'); p = 1
                naziv = ime.strip() or c['name']
                al = alias_of(i, c)
                novi[i] = {'code': None, 'name': naziv, 'aliases': [x for x in al if norm(x) != norm(naziv)], 'pv': PV[p], 'poznatost': p,
                           'novo': True, 'novi_aliasi': []}
            elif d == 'van':
                ukupno['van'] += 1
            elif not (isinstance(d, str) and re.fullmatch(r'=(E:\S+|K:\d+)', d)):
                greske.append(f'{k}: {i} odluka „{d}“')
        for i in sorted(odl):
            d = odl[i][0]
            if i not in kand or not (isinstance(d, str) and d[:3] in ('=E:', '=K:')):
                continue
            c = cil = cilj(i)
            if cil is None:
                if d.startswith('=E:'):
                    greske.append(f'{k}: {i} → nepostojeći {d}')
                continue
            al = alias_of(i, kand[i])
            if cil[0] == 'novi':
                novi[cil[1]]['aliases'] += al
            else:
                po_kodu[cil[1]]['novi_aliasi'] += al
        izlaz += list(novi.values())
        # aliasi: bez dvojnika unutar odgovora, bez aliasa jednakog nazivu/aliasu drugog odgovora (ostaje kod poznatijeg = većeg pv)
        vlasnik = {}
        for a in sorted(izlaz, key=lambda x: -(x['pv'] or 0)):
            for x in [a['name']] + a['aliases']:
                vlasnik.setdefault(norm(x), id(a))
        for a in izlaz:
            vidjeno = {norm(x) for x in [a['name']] + a['aliases']}
            dodaj = []
            for x in a['novi_aliasi'] if not a['novo'] else []:
                n = norm(x)
                if not n or n in vidjeno:
                    continue
                if vlasnik.setdefault(n, id(a)) != id(a):
                    ukupno['sudari'] += 1; continue
                vidjeno.add(n); dodaj.append(x)
            a['novi_aliasi'] = dodaj
            ukupno['aliasi_postojecim'] += len(dodaj)
            if a['novo']:
                cist, vid = [], {norm(a['name'])}
                for x in a['aliases']:
                    n = norm(x)
                    if n in vid or vlasnik.get(n, id(a)) != id(a):
                        continue
                    vid.add(n); cist.append(x)
                a['aliases'] = cist[:5]
        # dvojnici naziva među novima i prema postojećima
        imena = {}
        for a in izlaz:
            n = norm(a['name'])
            if n in imena:
                greske.append(f'{k}: dvojnik naziva „{a["name"]}“')
            imena[n] = 1
        # šifre novih: nastavak iza najveće postojeće
        zadnja = max(int(c.split('_')[1]) for c in post)
        for a in izlaz:
            if a['novo']:
                zadnja += 1
                a['code'] = f'{k}_{zadnja:03d}'
        (OVDJE / 'final' / f'{k}.json').write_text(json.dumps({'question_code': k, 'question': s['question'], 'note': s['note'],
                                                               'napomena': o.get('napomena', ''), 'answers': izlaz},
                                                              ensure_ascii=False, indent=1), encoding='utf-8')
        ukupno['pitanja'] += 1
        ukupno['postojeci'] += len(post)
        ukupno['novi'] += len(novi)
    print(ukupno)
    print(f'{len(greske)} grešaka')
    for g in greske[:80]:
        print(' ', g)


if __name__ == '__main__':
    main()

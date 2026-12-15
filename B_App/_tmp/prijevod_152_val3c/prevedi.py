# Treći val (c) prijevoda 152 zajedničkih pitanja (Vožnja, razina `zajednicko`, ed_02) iz en-GB: et, lv, lt, ga, mt. 14. 12. 2026.
# Kresimir 14. 12.: Haiku agenti iz pretplate (ne Batch API); bez duela; granice se ne prevode (u pravilu se izbacuju).
#
#   py -X utf8 prevedi.py pripremi     – ulaz/NNN.txt (paketi ~1.300 odgovora) + ulaz/grupe.txt
#   py -X utf8 prevedi.py provjeri     – izlaz/NNN_*.jsonl → izvještaj (što nedostaje, krivo pismo) + spojeno.json
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')

D = Path(__file__).resolve().parent
JEZICI = ['et', 'lv', 'lt', 'ga', 'mt']
PAKET = 1300


def izvor():
    return json.load(open(D / 'izvor' / 'en.json', encoding='utf-8'))


def cisto(s):
    return (s or '').replace('\t', ' ').replace('\n', ' ').replace('|', '/').strip()


def paketi():
    out, cur, n = [], [], 0
    for r in izvor():
        if cur and n + len(r['ant']) > PAKET:
            out.append(cur); cur, n = [], 0
        cur.append(r); n += len(r['ant'])
    return out + ([cur] if cur else [])


def pripremi():
    p = D / 'ulaz'
    p.mkdir(exist_ok=True)
    for f in p.glob('*.txt'):
        f.unlink()
    pk = paketi()
    for i, d in enumerate(pk, 1):
        blok = []
        for r in d:
            blok.append(f'Q {r["code"]} | {cisto(r["frage"])}')
            blok += [f'{a[0]} | {cisto(a[1])} | {" / ".join(cisto(x) for x in (a[2] or []))}' for a in r['ant']]
            blok.append('')
        (p / f'{i:03d}.txt').write_text('\n'.join(blok), encoding='utf-8')
    g = json.load(open(D / 'izvor' / 'grupe_en.json', encoding='utf-8'))
    (p / 'grupe.txt').write_text('\n'.join(f'{x["kod"]} | {cisto(x["name"])}' for x in g) + '\n', encoding='utf-8')
    json.dump({f'{i:03d}': [r['code'] for r in d] for i, d in enumerate(pk, 1)}, open(D / 'paketi.json', 'w', encoding='utf-8'), indent=0)
    for i, d in enumerate(pk, 1):
        print(f'{i:03d}: {len(d)} pitanja, {sum(len(r["ant"]) for r in d)} odgovora')


# ---------- provjera ----------
CIR = re.compile('[Ѐ-ӿ]')
GRC = re.compile('[Ͱ-Ͽἀ-῿]')
LAT = re.compile('[A-Za-zÀ-ɏ]')


def pismo_ok(j, t):  # val 3: pisma po jeziku
    PISMO = {'uk': '[Ѐ-ӿ]', 'ru': '[Ѐ-ӿ]', 'hy': '[԰-֏]', 'ka': '[Ⴀ-ჿ]'}
    tuda = [rx for k, rx in {'c': '[Ѐ-ӿ]', 'g': '[Ͱ-Ͽ]', 'h': '[԰-֏]', 'k': '[Ⴀ-ჿ]'}.items() if rx != PISMO.get(j)]
    return not any(re.search(rx, t) for rx in tuda)


def provjeri():
    src = {r['code']: r for r in izvor()}
    sve, izv = {}, []
    for f in sorted((D / 'izlaz').glob('*.jsonl')):
        for k, l in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
            l = l.strip()
            if not l or l.startswith('```'):
                continue
            try:
                o = json.loads(l)
            except Exception:
                izv.append(f'{f.name}:{k}\tJSON'); continue
            c = o.get('c')
            if c in sve:
                izv.append(f'{f.name}:{k}\tdvaput {c}')
            sve[c] = o
    spoj, fali = {}, []
    for code, r in src.items():
        q = sve.get('Q:' + code)
        if not q or any(not (q.get(j) or [''])[0] for j in JEZICI):
            fali.append(('Q', code))
        for a in r['ant']:
            o = sve.get(a[0])
            if not o or any(not isinstance(o.get(j), list) or not o.get(j) or not str(o[j][0]).strip() for j in JEZICI):
                fali.append((code, a[0])); continue
            for j in JEZICI:
                for t in o[j]:
                    if not pismo_ok(j, str(t)):
                        izv.append(f'{a[0]}\tpismo {j}\t{t}')
        spoj[code] = {'frage': {j: (q or {}).get(j, [''])[0] for j in JEZICI} if q else None,
                      'ant': {a[0]: {j: sve[a[0]][j] for j in JEZICI} for a in r['ant'] if a[0] in sve and all(isinstance(sve[a[0]].get(j), list) and sve[a[0]][j] for j in JEZICI)}}
    pk = json.load(open(D / 'paketi.json', encoding='utf-8'))
    po_paketu = {}
    for q, a in fali:
        code = a if q == 'Q' else q
        p = next(k for k, v in pk.items() if code in v)
        po_paketu.setdefault(p, set()).add(code)
    json.dump(spoj, open(D / 'spojeno.json', 'w', encoding='utf-8'), ensure_ascii=False)
    (D / 'izvjestaj.tsv').write_text('\n'.join(izv) + '\n', encoding='utf-8')
    uk = sum(len(r['ant']) for r in src.values())
    print(f'odgovora {uk}, nedostaje {sum(1 for q, _ in fali if q != "Q")}, pitanja bez prijevoda {sum(1 for q, _ in fali if q == "Q")}, izvještaj {len(izv)}')
    for p, c in sorted(po_paketu.items()):
        print(f'  paket {p}: {len(c)} pitanja s rupama: {" ".join(sorted(c)[:12])}')


if __name__ == '__main__':
    {'pripremi': pripremi, 'provjeri': provjeri}[sys.argv[1]]()

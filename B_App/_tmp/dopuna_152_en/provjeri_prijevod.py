"""Strojna provjera prijevoda (prijevod/<šifra>[.N].jsonl) prema final/<šifra>.json.
Ispravlja što može sigurno (miješano pismo u riječi, 1–2 slovni aliasi, dvojnici), ostalo prijavi.
Piše prijevod_spojeno.json {šifra_odgovora: {jezik: [naziv, aliasi...]}}.
Pokretanje (iz B_App): py -X utf8 _tmp/dopuna_152_en/provjeri_prijevod.py"""
import json, glob, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from spoji import norm

OV = Path(__file__).parent
JEZ = ['de', 'hr', 'sr', 'bs', 'sl', 'mk', 'sq', 'fr', 'it']
CIR = re.compile(r'[Ѐ-ӿ]')
LAT = re.compile(r'[A-Za-zÀ-ɏ]')
# latinična slova koja izgledaju kao ćirilična i obrnuto
L2C = str.maketrans('aceopxyABCEHKMOPTX', 'асеорхуАВСЕНКМОРТХ')
C2L = str.maketrans('асеорхуАВСЕНКМОРТХ', 'aceopxyABCEHKMOPTX')


def popravi_pismo(s, jez):
    rijeci = []
    for w in s.split(' '):
        if CIR.search(w) and LAT.search(w):
            w = w.translate(L2C) if jez == 'mk' else w.translate(C2L)
        rijeci.append(w)
    return ' '.join(rijeci)


def main():
    izvor = {}
    for f in glob.glob(str(OV / 'final' / '*.json')):
        d = json.loads(open(f, encoding='utf-8').read())
        for a in d['answers']:
            if a['novo']:
                izvor[a['code']] = a
    pr, greske, stat = {}, [], Counter()
    for f in sorted(glob.glob(str(OV / 'prijevod' / '*.jsonl'))):
        for n, red in enumerate(open(f, encoding='utf-8'), 1):
            red = red.strip()
            if not red:
                continue
            try:
                r = json.loads(red)
            except Exception:
                greske.append(f'{Path(f).name}:{n} nije JSON'); continue
            c = r.get('c')
            if c not in izvor:
                greske.append(f'{Path(f).name}:{n} nepoznata šifra {c}'); continue
            if c in pr:
                stat['dvaput'] += 1
            pr[c] = r
    fali = sorted(set(izvor) - set(pr))
    po_pitanju = Counter(c.rsplit('_', 1)[0] for c in fali)
    out = {}
    engl = Counter()
    for c, r in pr.items():
        en = norm(izvor[c]['name'])
        o = {}
        for j in JEZ:
            v = r.get(j)
            if isinstance(v, str):
                v = [v]
            if not v or not isinstance(v, list) or not str(v[0]).strip():
                stat[f'prazno_{j}'] += 1
                v = [izvor[c]['name']]
            v = [popravi_pismo(str(x).strip(), j) for x in v if str(x).strip()]
            naziv, al, vid = v[0], [], {norm(v[0])}
            for x in v[1:]:
                nx = norm(x)
                if len(nx.replace(' ', '')) < 3 or nx in vid:
                    stat['alias_van'] += 1; continue
                vid.add(nx); al.append(x)
            if j == 'mk' and LAT.search(naziv) and not CIR.search(naziv):
                stat['mk_latinica'] += 1
            if j != 'mk' and CIR.search(naziv):
                stat[f'cirilica_{j}'] += 1
                greske.append(f'{c} {j} ćirilica: {naziv}')
            if norm(naziv) == en:
                engl[j] += 1
            o[j] = [naziv] + al[:3]
        out[c] = o
    (OV / 'prijevod_spojeno.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    print(f'izvor {len(izvor)} · prevedeno {len(pr)} · fali {len(fali)}')
    print('fali po pitanju:', dict(po_pitanju.most_common(40)))
    print('stat:', dict(stat))
    print('naziv = engleski:', {j: f'{engl[j]} ({100 * engl[j] / max(1, len(pr)):.0f} %)' for j in JEZ})
    for g in greske[:40]:
        print(' ', g)
    print(f'{len(greske)} grešaka')


if __name__ == '__main__':
    main()

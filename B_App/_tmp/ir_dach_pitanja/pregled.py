# 87-10: izlaz Haiku → pitanja.json + kratak popis za Claudeov pregled (oznake: jedna zemlja, malo odgovora, dvostruki odgovori, krivi oblik).
#   py -X utf8 pregled.py            – svi
#   py -X utf8 pregled.py 01         – samo grupa
import json
import re
import sys
from pathlib import Path

D = Path(__file__).parent
ZEMLJA = re.compile(r'\b(Deutschland|deutsche[mnrs]?|Österreich|österreichische[mnrs]?|Schweiz|schweizer(isch)?e?[mnrs]?|Liechtenstein)\b', re.I)


def citaj():
    pitanja = []
    for f in sorted((D / 'izlaz').glob('*.txt')):
        pod = f.stem.replace('_', '.')
        q = None
        for red in f.read_text(encoding='utf-8').splitlines():
            if not red.strip() or red.startswith('```'):
                continue
            p = red.split('\t')
            if p[0] == 'Q':
                q = {'pod': pod, 'kod_haiku': p[1].strip() if len(p) > 1 else '', 'frage': p[2].strip() if len(p) > 2 else '',
                     'grenzen': p[3].strip() if len(p) > 3 else '', 'antworten': [], 'greske': []}
                if len(p) < 4:
                    q['greske'].append('Q bez polja')
                pitanja.append(q)
            elif q is not None:
                ime = p[0].strip()
                if not ime:
                    continue
                al = [a.strip() for a in (p[1] if len(p) > 1 else '').split(';') if a.strip() and a.strip() != ime]
                try:
                    b = int((p[2] if len(p) > 2 else '').strip() or 0)
                except ValueError:
                    b = 0; q['greske'].append(f'bekanntheit: {ime}')
                q['antworten'].append({'name': ime, 'aliase': al, 'b': b, 'j': (p[3].strip().upper() == 'J') if len(p) > 3 else False})
    return pitanja


def oznake(q):
    o = list(q['greske'])
    if ZEMLJA.search(q['frage']):
        o.append('ZEMLJA u pitanju')
    if len(q['antworten']) < 10:
        o.append(f'MALO ({len(q["antworten"])})')
    imena = [a['name'].lower() for a in q['antworten']]
    dupl = {n for n in imena if imena.count(n) > 1}
    if dupl:
        o.append('DUPLO: ' + ', '.join(sorted(dupl)))
    j = sum(a['j'] for a in q['antworten'])
    if j != 2:
        o.append(f'J={j}')
    if q['kod_haiku'] and q['kod_haiku'] != q['pod']:
        o.append(f'kod {q["kod_haiku"]}')
    return o


if __name__ == '__main__':
    pit = citaj()
    (D / 'pitanja.json').write_text(json.dumps(pit, ensure_ascii=False, indent=1), encoding='utf-8')
    g = sys.argv[1] if len(sys.argv) > 1 else ''
    n = 0
    for i, q in enumerate(pit):
        if g and not q['pod'].startswith(g):
            continue
        n += 1
        o = oznake(q)
        print(f'{i:3d} {q["pod"]} [{len(q["antworten"])}] {q["frage"]}' + (f'   ⚠ {"; ".join(o)}' if o else ''))
    print(f'— {n} pitanja, {sum(len(q["antworten"]) for q in pit)} odgovora ukupno')

# IR-EXYU: izlaz Haiku → pitanja.json + popis za Claudeov pregled (oznake: jedna zemlja, malo odgovora, duplo, rakete).
import json
import re
import sys
from pathlib import Path

D = Path(__file__).parent
ZEMLJA = re.compile(r'\b(u Hrvatskoj|u Sloveniji|u Srbiji|u Bosni|u Crnoj Gori|u Makedoniji|na Kosovu|hrvatsk\w*|srpsk\w*|slovensk\w*|bosansk\w*|crnogorsk\w*|makedonsk\w*)\b', re.I)


def citaj():
    out = []
    for f in sorted((D / 'izlaz').glob('*.txt')):
        q = None
        for red in f.read_text(encoding='utf-8').splitlines():
            if not red.strip() or red.startswith('```'):
                continue
            p = red.split('\t')
            if p[0] == 'Q':
                q = {'code': p[1].strip() if len(p) > 1 else '', 'datoteka': f.stem, 'frage': p[2].strip() if len(p) > 2 else '',
                     'grenzen': p[3].strip() if len(p) > 3 else '', 'antworten': []}
                out.append(q)
            elif q is not None and p[0].strip():
                try:
                    b = int((p[2] if len(p) > 2 else '').strip() or 0)
                except ValueError:
                    b = 0
                ime = p[0].strip()
                q['antworten'].append({'name': ime, 'aliase': [a.strip() for a in (p[1] if len(p) > 1 else '').split(';') if a.strip() and a.strip() != ime],
                                       'b': b, 'j': len(p) > 3 and p[3].strip().upper() == 'J'})
    return out


if __name__ == '__main__':
    pit = citaj()
    (D / 'pitanja.json').write_text(json.dumps(pit, ensure_ascii=False, indent=1), encoding='utf-8')
    for i, q in enumerate(pit):
        o = []
        if ZEMLJA.search(q['frage']):
            o.append('ZEMLJA')
        if len(q['antworten']) < 10:
            o.append(f'MALO ({len(q["antworten"])})')
        imena = [a['name'].lower() for a in q['antworten']]
        if len(set(imena)) < len(imena):
            o.append('DUPLO')
        print(f'{i:3d} {q["code"]} [{len(q["antworten"])}] {q["frage"]}' + (f'   ⚠ {"; ".join(o)}' if o else ''))
    print(f'— {len(pit)} pitanja, {sum(len(q["antworten"]) for q in pit)} odgovora')

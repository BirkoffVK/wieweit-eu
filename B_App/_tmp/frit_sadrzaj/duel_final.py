# Konačni duel fr-FR / it-IT iz CH (chf/chi): Claudeov pregled Haiku prijedloga + švicarizmi skriptom.  py -X utf8 duel_final.py
import json, re
from pathlib import Path
D = Path(__file__).resolve().parent; I = D / 'izvor'
PRIHVACENO = {1,2,4,7,9,10,11,14,15,18,19,21,22,23,25,27,28,29,30,32,35,36,39,40,41,42,43,44,45,46,47,50,51,52,55,56,57,60,63,65,66,67,68,69,70,78,79,80,81,83,84,85,86,87,88,90,91,92,93,95,97,98,99,100,101,102,103,104,105,108,111,113,114,115,118,
 121,122,123,124,125,126,127,128,130,131,134,142,144,145,146,148,158,159,160,161,162,163,164,166,167,168,169,171,172,173,175,176,177,180,182,183,184,185,187,189,190,191,192,194,195,196,197,201,202,206,207,208,209,210,212,213,214,216,217,218,219,220,222,224,225,226,227,228,229,230,231,232,234,236,237,238,239,240,
 241,242,244,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,281,283,284,285,286,289,290,293,296,297,298,299,300,301,302,303,304,305,307,308,309,310,311,312,313,314,315,316,317,318,320,321,322,323,324,325,326,327,328,330,331,332,334,335,336,337,338,339,340,341,342,343,346,347,349,350,351,352,354,355,356,357,358}
K_U_D = {('chf', 'CH-05.01.02-055'), ('chi', 'CH-05.01.02-055'), ('chf', 'CH-05.01.02-060'), ('chi', 'CH-05.01.02-060'),
         ('chi', 'CH-05.01.02-001'), ('chi', 'CH-07.04.08-005'), ('chf', 'CH-05.01.08-013')}
ZAMJENE = {'chf': [(r'\bnatels\b', 'portables'), (r'\bnatel\b', 'portable'), (r'\bbancomats\b', 'distributeurs'), (r'\bbancomat\b', 'distributeur'),
                   (r'\bfoehn\b(?! (?:souffle|vent))', 'sèche-cheveux'), (r'\bsyndic\b', 'maire'), (r'\bgymnase\b', 'lycée'), (r'\bmaturants\b', 'lycéens'),
                   (r"\bexamens? de maturité\b", 'baccalauréat'), (r'\bmaturité\b', 'baccalauréat'), (r'\bvotation\b', 'référendum'),
                   (r'\bseptante\b', 'soixante-dix'), (r'\bnonante\b', 'quatre-vingt-dix'), (r'\bhuitante\b', 'quatre-vingts'), (r'\bfrancs\b', 'euros')],
           'chi': [(r'\bNatel\b', 'cellulare'), (r'\bnatel\b', 'cellulare'), (r'\blicenza di condurre\b', 'patente di guida'), (r'\bLicenza di condurre\b', 'Patente di guida'),
                   (r'\bfranchi\b', 'euro'), (r'\bFFS\b', 'FS')]}
def zamijeni(s, t):
    if not t: return t
    for a, b in ZAMJENE[s]:
        t = re.sub(a, lambda m: b[0].upper() + b[1:] if m.group(0)[0].isupper() and b[0].islower() else b, t)
    return t
def main():
    S = json.load(open(I / 'duel_struktura.json', encoding='utf-8'))
    akt = sorted({r['id'] for r in S if r['aktiv']})
    P = json.load(open(D / 'duel_prijedlozi.json', encoding='utf-8'))
    A = [l.split(' ', 2)[:2] for l in open(D / 'pregled_A.txt', encoding='utf-8').read().splitlines()]
    prihv = {(s, 'CH-' + c) for n, (s, c) in enumerate(A, 1) if n in PRIHVACENO}
    out = {}
    for s, g, p in (('chf', 'fr-FR', 'FR-'), ('chi', 'it-IT', 'IT-')):
        T = {r['code']: r for r in json.load(open(I / f'duel_{s}.json', encoding='utf-8'))}
        pitanja, st = [], {'zadrzano': 0, 'prilagodjeno': 0, 'izbaceno': 0, 'svicarizam': 0}
        for i in akt:
            v = P.get(f'{s}|{i}', ['K'])
            odl = v[0]
            if odl == 'A' and (s, i) not in prihv: odl = 'D'
            if (s, i) in K_U_D: odl = 'D'
            if odl == 'D' or i not in T: st['izbaceno'] += 1; continue
            if odl == 'A':
                q, o, r, e = v[1], v[2:6], int(v[6]), (v[7] if len(v) > 7 else '')
                pitanja.append({'id': p + i[3:], 'izvor': i, 'text': q, 'erklaerung': e or None,
                                'opcije': [{'nr': n, 'text': o[n - 1], 'richtig': n == r} for n in range(1, 5)], 'qa': 'ki'})
                st['prilagodjeno'] += 1; continue
            q = T[i]; tx = zamijeni(s, q['text']); ex = zamijeni(s, q.get('erklaerung'))
            ops = []
            for n in range(1, 5):
                k = f'{i}-{n}'; ot = T.get(k, {})
                ops.append({'nr': n, 'text': zamijeni(s, ot.get('text')), 'erklaerung': zamijeni(s, ot.get('erklaerung')),
                            'richtig': next(r['richtig'] for r in S if r['code'] == k) if False else None})
            if tx != q['text'] or ex != q.get('erklaerung') or any(ops[n - 1]['text'] != T.get(f'{i}-{n}', {}).get('text') for n in range(1, 5)): st['svicarizam'] += 1
            pitanja.append({'id': p + i[3:], 'izvor': i, 'text': tx, 'erklaerung': ex, 'opcije': ops, 'qa': None})
            st['zadrzano'] += 1
        R = {r['code']: r['richtig'] for r in S}
        for q in pitanja:
            for o in q['opcije']:
                if o['richtig'] is None: o['richtig'] = R[f"{q['izvor']}-{o['nr']}"]
            assert sum(o['richtig'] for o in q['opcije']) == 1 and all(o['text'] for o in q['opcije']), q['id']
        (D / 'final' / f'duel_{g}.json').write_text(json.dumps(pitanja, ensure_ascii=False, indent=0), encoding='utf-8')
        print(g, len(pitanja), st)
if __name__ == "__main__": main()

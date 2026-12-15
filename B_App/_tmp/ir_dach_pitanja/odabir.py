# 87-10: Claudeov odabir (13. 12. 2026) – iz 255 pitanja Haiku izlaza ≈ 180. Brojevi = indeks u pitanja.json (pregled.py).
# MALE: male zatvorene skupine (pravilo 1a uputa); DIO/DUPLO: samo dio regije ili ponavljanje; SLABO: slabija pitanja.
import json
from pathlib import Path

D = Path(__file__).parent
MALE = [4, 16, 17, 21, 24, 37, 58, 61, 62, 72, 73, 74, 77, 102, 105, 114, 117, 118, 119, 131, 142, 147, 149, 156, 157, 165, 170, 172, 173, 177,
        181, 188, 193, 195, 199, 211, 216, 221, 231, 245, 246, 247, 252]
DIO_DUPLO = [12, 22, 179, 185, 237, 210, 48, 55, 45, 194, 243, 8, 0, 39, 183, 13]
SLABO = [101, 95, 230, 241, 242, 186, 187, 248, 236, 47, 46, 98, 100, 113, 166, 19, 31, 244]  # 19 brojevi autocesta, 31 = 44, 244 = 128
# pregled odgovora (Claude): izbaci / ispravi
IZBACI = {3: ['Bad Schinznach'], 76: ['Rasen vertikutieren']}
ISPRAVI = {218: {'Oleander Engelstrompete': 'Engelstrompete'}, 254: {'Jemandem das Herz auf der Zunge tragen': 'Das Herz auf der Zunge tragen', 'Den Zahn der Zeit': 'Der Zahn der Zeit'}}
VAN = set(MALE + DIO_DUPLO + SLABO)

if __name__ == '__main__':
    pit = json.loads((D / 'pitanja.json').read_text(encoding='utf-8'))
    izbor = []
    for i, q in enumerate(pit):
        if i in VAN:
            continue
        vidjeno = set(); ant = []
        for a in q['antworten']:
            a = dict(a, name=ISPRAVI.get(i, {}).get(a['name'], a['name']))
            if a['name'] in IZBACI.get(i, []) or a['name'].lower() in vidjeno:
                continue
            vidjeno.add(a['name'].lower()); ant.append(a)
        # točno 2 rakete: prve dvije J; ako ih je manje, dopuni najpoznatijima od 3 naniže (bekannt, ali ne prvi izbor)
        j = [a for a in ant if a['j']][:2]
        for a in sorted((a for a in ant if not a['j']), key=lambda a: -a['b'] if a['b'] <= 3 else -1):
            if len(j) >= 2:
                break
            j.append(a)
        for a in ant:
            a['j'] = any(a is x for x in j)
        izbor.append(dict(q, idx=i, antworten=ant))
    (D / 'odabrana.json').write_text(json.dumps(izbor, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(pit), '→', len(izbor), 'pitanja,', sum(len(q['antworten']) for q in izbor), 'odgovora')

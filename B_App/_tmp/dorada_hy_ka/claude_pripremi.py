# Druga dorada hy/ka (15. 12. 2026, Kresimir: „engleski ne smije biti nigdje“): sve što je nakon Sonnet dorade ostalo latinicom
# prevodi Claude ručno u chatu (bez Batcha). Paketi: claude/ulaz/<j>_NN.txt (redni broj, engleski, ruski), mapa claude/mapa.json.
# Izlaz Claudea: claude/izlaz/<j>_NN.txt, redak „broj⇥naziv“ ili „broj⇥?“ (ne zna → lista sa strane).
import json, sys
from pathlib import Path
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
D = Path(__file__).resolve().parent
PAKET = 200
st = json.load(open(D / 'izvor/stavke.json', encoding='utf-8'))
r = json.load(open(D / 'rezultat.json', encoding='utf-8'))
mapa = {}
for j in ('hy', 'ka'):
    po = defaultdict(list)
    for x in st:
        if x['j'] == j and not r.get(j + '|' + x['c']): po[x['f']].append(x)
    pak, red, n = 0, [], 0
    def zatvori():
        global pak, red, n
        if red:
            pak += 1; (D / f'claude/ulaz/{j}_{pak:02d}.txt').write_text('\n'.join(red) + '\n', encoding='utf-8')
        red, n = [], 0
    for f in sorted(po):
        L = po[f]
        if n and n + len(L) > PAKET * 1.2: zatvori()
        red.append(f'# {L[0]["q"]}')
        for x in L:
            n += 1; k = f'{j}_{pak + 1:02d}_{n}'; mapa[k] = x['c']
            red.append(f'{n}|{x["en"]}' + (f'|{x["ru"]}' if x['ru'] and x['ru'] != x['en'] else ''))
            if n >= PAKET * 1.2: zatvori()
    zatvori(); print(j, pak, 'paketa')
json.dump(mapa, open(D / 'claude/mapa.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(mapa))

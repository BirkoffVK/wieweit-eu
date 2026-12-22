"""Ispis blokova: engleski izvor i sadasnji prijevod.  duel_blok.py 04 ko <j> <sifre...>"""
import json,sys
from pathlib import Path
i,k,j,*c=sys.argv[1:]; d=Path(f'content/izdanja/ed_{i}/duel/{k}')
G,F=({q['c']:q for q in json.loads(p.read_text(encoding='utf-8'))} for p in (d/'gotovo_en-GB.json',d/f'prijevod/final/{j}.json'))
for x in c:
    for ime,U in (('EN',G),(j,F)):
        q=U.get(x); print(f'[{ime}]')
        if q: print('\n'.join([f"Q\t{x}\t{q['q']}"]+[f"{n}\t{'*' if o['r'] else '-'}\t{o['t']}\t{o['e']}" for n,o in enumerate(q['o'],1)]))
    print()

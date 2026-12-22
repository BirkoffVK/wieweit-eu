"""Pomaknuti odgovori u prijevodu duela: ime iz izvora stoji u prijevodu na drugom mjestu.
py -X utf8 tools/izdanje/duel_pomak.py 04 ko <j> [usporedni jezik ...]"""
import json,sys
from pathlib import Path
i,k,j,*uz=sys.argv[1:]
d=Path(f'content/izdanja/ed_{i}/duel/{k}'); u=lambda p:{q['c']:[o['t'].lower() for o in q['o']] for q in json.loads(p.read_text(encoding='utf-8'))}
F=u(d/f'prijevod/final/{j}.json'); n=0
for ime,U in [('en',u(d/'gotovo_en-GB.json'))]+[(x,u(d/f'prijevod/final/{x}.json')) for x in uz]:
    for c,a in U.items():
        b=F.get(c)
        if b and any(t in b and b.index(t)!=x for x,t in enumerate(a)): n+=1; print(ime,c,' / '.join(a),'|',' / '.join(b))
print('pomak',n)

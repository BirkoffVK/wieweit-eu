import sys
V={'n':'nesvrs','s':'svrs','d':'dvovidni'}
rows=[];bad=[]
for ln in open(sys.argv[1],encoding='utf-8'):
    ln=ln.strip()
    if not ln: continue
    items=[x.strip().split('|') for x in ln.split(' ; ')]
    for it in items:
        if len(it)<5: it+=['']*(5-len(it))
        if it[1] not in V or it[2] not in('A1','A2','B1','B2') or it[3] not in '123' or len(it)!=5: bad.append(ln)
    for i,it in enumerate(items):
        par=items[1-i][0] if len(items)==2 else ''
        rows.append((it[0],'glagol',V.get(it[1],'?'),it[2],it[3],it[4],par))
seen=set();out=[]
for r in rows:
    k=(r[0],r[5])
    if k in seen: print('DUP',r); continue
    seen.add(k);out.append(r)
with open(sys.argv[2],'w',encoding='utf-8',newline='\n') as f:
    f.write('lema\tvrsta\toblik\trazina\tcestoca\tznacenje\tvidski_par\n')
    for r in out: f.write('\t'.join(r)+'\n')
print('bad',bad); print('rows',len(out))
# lemmas appearing with multiple rows but some w/o meaning
from collections import defaultdict
d=defaultdict(list)
for r in out: d[r[0]].append(r[5])
for k,v in d.items():
    if len(v)>1 and '' in v: print('MULTI-NOMEAN',k,v)

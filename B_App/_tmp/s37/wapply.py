# Sprint 37: zamjene u datoteci Workera (staro, novo[, broj]) + ključevi u web/texte/de-DE.json
import json,sys,collections
spec={}; exec(open(sys.argv[1],encoding='utf-8').read(),spec)
p=spec['DATEI']; s=open(p,encoding='utf-8').read()
err=[]
for x in spec['R']:
    a,b=x[0],x[1]; n=x[2] if len(x)>2 else 1
    c=s.count(a)
    if c!=n: err.append(f"x{c} (treba {n}): {a[:110]}"); continue
    s=s.replace(a,b)
if err: print("GREŠKE:\n"+"\n".join(err)); sys.exit(1)
jp=spec['JSON']; J=json.load(open(jp,encoding='utf-8'),object_pairs_hook=collections.OrderedDict)
for k,v in spec.get('K',{}).items():
    if k in J and J[k]!=v: print("SUKOB",k); sys.exit(1)
    J[k]=v
import re
miss=[k for k in set(re.findall(r'\bTn?\(\s*"([a-z0-9_.]+)"',s)) if k not in J]
if miss and not spec.get('NOCHECK'): print("NEDOSTAJU",miss); sys.exit(1)
open(p,'w',encoding='utf-8').write(s)
json.dump(J,open(jp,'w',encoding='utf-8'),ensure_ascii=False,indent=1); open(jp,'a').write('\n')
print(f"OK {p}: {len(spec['R'])} zamjena, ključeva ukupno {len(J)}")

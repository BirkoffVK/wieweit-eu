# Sprint 37: primjena zamjena u jednoj datoteci + dodavanje ključeva u texte/de-DE.json
# python3 apply.py spec.py   (spec: DATEI, R=[(redak, staro, novo)], K={ključ: tekst}, IMPORT="t, tn")
import json,sys,re,collections
spec={}; exec(open(sys.argv[1],encoding='utf-8').read(),spec)
datei=spec['DATEI']; R=spec.get('R',[]); K=spec.get('K',{}); IMP=spec.get('IMPORT','t')
L=open(datei,encoding='utf-8').read().split('\n')
fehler=[]
for (n,alt,neu) in R:
    z=L[n-1]
    c=z.count(alt)
    if c!=1: fehler.append(f"{n}: '{alt}' x{c} u: {z.strip()[:120]}"); continue
    L[n-1]=z.replace(alt,neu)
if fehler:
    print("GREŠKE – ništa nije zapisano:"); print("\n".join(fehler)); sys.exit(1)
s='\n'.join(L)
# import
if IMP and not re.search(r'from "(@/lib/texte|\./texte)";',s):
    pfad='@/lib/texte' if not datei.startswith('lib/') else './texte'
    imps=[m for m in re.finditer(r'^import[^\n]*\n',s,re.M)]
    # višeredni importi: zadnji import koji završava s ;
    last=0
    for m in re.finditer(r'^import[\s\S]*?;\s*\n',s,re.M): last=m.end()
    if last==0:
        m=re.match(r'\s*(["\'])use client\1;?\s*\n',s)
        if m: last=m.end()
    s=s[:last]+f'import {{ {IMP} }} from "{pfad}";\n'+s[last:]
elif IMP:
    m=re.search(r'import \{([^}]*)\} from "(@/lib/texte|\./texte)";',s)
    have={x.strip() for x in m.group(1).split(',')}
    need=[x.strip() for x in IMP.split(',')]
    neu=sorted(have|set(need),key=lambda x:(x not in('t','tn','tx'),x))
    s=s.replace(m.group(0),f'import {{ {", ".join(neu)} }} from "{m.group(2)}";')
# ključevi
jp='texte/de-DE.json'
try: J=json.load(open(jp,encoding='utf-8'),object_pairs_hook=collections.OrderedDict)
except FileNotFoundError: J=collections.OrderedDict()
for k,v in K.items():
    if k in J and J[k]!=v: print(f"SUKOB ključa {k}: '{J[k]}' vs '{v}'"); sys.exit(1)
    J[k]=v
# provjera da su svi korišteni ključevi u datoteci
used=set(re.findall(r'\bt[nx]?\(\s*"([a-z0-9_.]+)"',s))
miss=[k for k in used if k not in J]
if miss: print("NEDOSTAJU ključevi:",miss); sys.exit(1)
open(datei,'w',encoding='utf-8').write(s)
json.dump(J,open(jp,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(jp,'a').write('\n')
print(f"OK {datei}: {len(R)} zamjena, {len(K)} ključeva (ukupno {len(J)})")

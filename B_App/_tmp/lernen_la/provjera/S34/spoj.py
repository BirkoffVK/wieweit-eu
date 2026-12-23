import re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D=Path(__file__).resolve().parents[2]
for P in ('S34','S35','S36'):
    z={l.split('\t')[1]:l.split('\t') for l in (D/'izlaz'/f'{P}.tsv').read_text(encoding='utf-8').splitlines() if l.strip()}
    o=[];L=(D/'ulaz'/f'{P}.txt').read_text(encoding='utf-8').splitlines();i=0;cur=''
    while i<len(L):
        l=L[i]
        if l.startswith('### '):
            k=l[4:].split(' | ');la=re.match(r'LATIN: (.*?) \| de: (.*)',L[i+1]);o.append(f"# {k[0][2:]} {la[1]} | {la[2]} | {k[2]}");cur=k[0];i+=2;continue
        if l[:2] in('S ','F '):
            m=re.match(r'[SF] (\S+) de: (.*)',l);id_=m[1];en=L[i+1].strip()[3:].strip();r=z.get(id_)
            if l[0]=='S':
                src=dict(re.findall(r'(W-\S+) de:.*? LATIN:([^|]+?)(?= \||$)',L[i+2]))
                de=dict(re.findall(r'(W-\S+) de:(.*?) LATIN:',L[i+2]))
                ds=[]
                for x in r[3].split('|'):
                    c,f=x.split(':',1);ds.append((f if c in src else c+'!'+f)+('' if src.get(c,'').lower()==f.lower() else f"<{src.get(c,'?')}>")+f"/{de.get(c,'')}")
                o.append(f"{id_[-2:]} {m[2]} / {en}\n   {r[2]}  [{' | '.join(ds)}]");i+=3
            else: o.append(f"F {m[2]} / {en}\n   {r[2]}");i+=2
            continue
        i+=1
    (D/'provjera'/P/'spoj.txt').write_text('\n'.join(o)+'\n',encoding='utf-8')

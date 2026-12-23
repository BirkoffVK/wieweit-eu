import re
from pathlib import Path
for p in ('S25','S26','S27'):
    iz={l.split('\t')[1]:l.split('\t') for l in Path(f'izlaz/{p}.tsv').read_text(encoding='utf-8').splitlines() if l.strip()}
    o=[];L=Path(f'ulaz/{p}.txt').read_text(encoding='utf-8').splitlines();i=0
    while i<len(L):
        l=L[i]
        if l.startswith('###'):
            k,_,m=l[4:].split(' | ',2); la=L[i+1][7:].split(' | ')
            o.append(f'# {k[2:]} {la[0]} = {m}'); i+=2;continue
        if l[:2] in('S ','F '):
            id_=l.split()[1]; de=l.split('de: ',1)[1]; en=L[i+1].strip()[4:]
            x=iz.get(id_,['','','MISSING',''])
            ab=''
            if l[0]=='S':
                src=re.findall(r'LATIN:([^|]+)',L[i+2]); sc=re.findall(r'(W-\d\d-\d+) de',L[i+2])
                d=[a.split(':',1) for a in x[3].split('|')]
                ab=' >> '+' | '.join(f"{a[1]}<{('' if a[0]==(sc[j] if j<len(sc) else 0) else a[0]+'!')}{src[j].strip() if j<len(src) else '?'}>" for j,a in enumerate(d))
            o.append(f"{l[0]}{id_[-1] if l[0]=='S' else ''} {de} / {en if l[0]=='F' else ''}\n  {x[2]}{ab}")
        i+=1
    t='\n'.join(o); n=len(o)
    Path(f'provjera/{p}/view.txt').write_text(t+'\n',encoding='utf-8'); print(p,len(t))

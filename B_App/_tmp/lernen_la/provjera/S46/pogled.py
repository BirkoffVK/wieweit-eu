import re,sys
from pathlib import Path
D=Path('.')
for p in ['S46','S47','S48']:
    d={}
    for l in (D/'izlaz'/f'{p}.tsv').read_text(encoding='utf-8').splitlines():
        c=l.split('\t'); 
        if len(c)>1: d[c[1]]=c
    out=[];cur=None;ab={}
    L=(D/'ulaz'/f'{p}.txt').read_text(encoding='utf-8').splitlines()
    i=0
    while i<len(L):
        l=L[i]
        if l.startswith('###'): out.append('#'+l[3:]+' || '+L[i+1]); i+=2; continue
        m=re.match(r'([SF]) (\S+) de: (.*)',l)
        if m:
            en=L[i+1].strip(); x=d[m[2]]; i+=2
            sid=m[2][-2:] 
            out.append(f"{m[1]} {sid} {m[3]} / {en[4:]}")
            if m[1]=='S':
                a={k:w for k,w in re.findall(r'(W-\d\d-\d+) de:.*? LATIN:(.*?)(?: \| |$)',L[i])}; i+=1
                bits=[]
                for y in x[3].split('|'):
                    k,f=y.split(':',1); bits.append(f"{f}<{a.get(k,'?'+k)}")
                out.append('  = '+x[2]+'  ['+' | '.join(bits)+']')
            else: out.append('  = '+x[2])
            continue
        out.append('?? '+l); i+=1
    (D/'provjera'/'S46'/f'{p}_pogled.txt').write_text('\n'.join(out),encoding='utf-8')

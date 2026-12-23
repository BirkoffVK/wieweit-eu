import sys
sys.path.insert(0,'.')
from la import *
p=None;out={}
for l in open('provjera/S40/p.txt',encoding='utf-8').read().splitlines():
    if l[0]=='S': p=l; iz={x[1]:x for x in tsv(D/'izlaz'/f'{p}.tsv')}; out[p]=[]; continue
    a=l.split('|')
    if a[0].endswith('-F'):
        i=f'F-W-08-{a[0][:4]}-1'; assert i in iz; out[p].append(['F',i,a[1]]); continue
    i='W-08-'+a[0]; r=iz[i]; t=a[1] or r[2]; d=r[3]
    if len(a)>2: assert len(a)==5,l; d='|'.join('W-08-'+x for x in a[2:])
    out[p].append(['S',i,t,d])
w=rijeci()
for p,o in out.items():
    (D/'ispravci_S'/f'{p}.tsv').write_text('\n'.join('\t'.join(x) for x in o)+'\n',encoding='utf-8',newline='\n')
    print(p,len(o))
    for x in o:
        if x[0]=='S':
            gc=x[1][:9]
            for y in x[3].split('|'):
                c,f=y.split(':')
                if c==gc or w[c][1][:3].lower()!=f[:3].lower(): print('?',x[1],c,w[c][1],f)
                if B[c]['vrsta']!=B[gc]['vrsta']: print('vrsta',x[1],c)

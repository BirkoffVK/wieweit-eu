import re,sys
for p in ('S04','S05','S06'):
    T={}
    for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
        d=l.rstrip('\n').split('\t'); T[d[1]]=d
    o=[];cur=None
    L=open(f'ulaz/{p}.txt',encoding='utf-8').read().split('\n')
    i=0
    while i<len(L):
        l=L[i]
        if l.startswith('### '): o.append('#'+l[4:]+' || '+L[i+1][7:]); i+=2; continue
        m=re.match(r'([SF]) (\S+) de: (.*)',l)
        if m:
            d=T.get(m[2],['','','MISSING',''])
            if m[1]=='S':
                sid=m[2].split('-')[-1]
                src={a[0]:(a[1],a[2]) for a in re.findall(r'(W-\S+) de:(.*?) LATIN:(.*?)(?= \||$)',L[i+2])}
                ds=[]
                for x in d[3].split('|'):
                    c,f=x.split(':',1); s=src.get(c)
                    ds.append(f'{f}[{s[0]}'+(f'={s[1]}' if s[1].lower()!=f.lower() else '')+']' if s else f'{f}[NEW {c}]')
                o.append(f'{sid} {m[3]} / {L[i+1][6:]}\n  > {d[2]} | '+' | '.join(ds)); i+=3
            else:
                o.append(f'F {m[3]} / {L[i+1][6:]}\n  > {d[2]}'); i+=2
            continue
        i+=1
    open(f'provjera/S04/{p}.txt','w',encoding='utf-8').write('\n'.join(o))

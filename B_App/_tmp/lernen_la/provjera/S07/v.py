import re,sys
for p in ('S07','S08','S09'):
    z={}
    for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
        l=l.rstrip('\n').split('\t'); z[l[1]]=l
    o=[];L=open(f'ulaz/{p}.txt',encoding='utf-8').read().split('\n')
    for i,l in enumerate(L):
        if l.startswith('###'): o.append(l[4:])
        elif l.startswith('LATIN'): o[-1]+=' || '+l.split(' | de:')[0]
        elif re.match('[SF] ',l):
            k=l.split()[1]; de=l.split(' de: ',1)[1]; en=L[i+1].strip()[4:]
            x=z[k]
            if l[0]=='S':
                src=dict((a.strip().split(' ')[0],a.split('LATIN:')[1].strip()) for a in L[i+2].split('ablenker:')[1].split(' | '))
                d=[]
                for y in x[3].split('|'):
                    c,f=y.split(':',1); d.append((f+'<'+src[c]) if c in src else y+'!NEW')
                o.append(f"{k[-2:]} {de} / {en}\n   => {x[2]}  [{' | '.join(d)}]")
            else: o.append(f"F{k[-2:]} {de} / {en}\n   => {x[2]}")
    open(f'provjera/{p}/v.txt','w',encoding='utf-8').write('\n'.join(o)+'\n')
    print(p,len(o),sum(map(len,o)))

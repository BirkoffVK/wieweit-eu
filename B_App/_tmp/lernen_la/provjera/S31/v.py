import re,sys
sys.stdout.reconfigure(encoding='utf-8')
p=sys.argv[1]
z={}
for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
    a=l.rstrip('\n').split('\t'); z[a[1]]=a
lat=None;o=[];cur=None
for l in open(f'ulaz/{p}.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('###'): o.append(l[4:].replace(' | imenica','')) 
    elif l.startswith('LATIN'): o[-1]+=' => '+l[7:]
    elif l[:2] in('S ','F '):
        i=l.split()[1]; a=z.get(i,['','','MISSING',''])
        o.append(f"{i[-2:]} {l.split(' de: ',1)[1]}\n   {a[2]}"); cur=a
    elif l.startswith('  ablenker'):
        s=[(m[0],m[1]) for m in re.findall(r'(W-\d\d-\d+) de:.*?LATIN:([^|]*)',l)]
        f=dict(x.split(':',1) for x in cur[3].split('|')) if cur[3] else {}
        d=dict((k,v.strip()) for k,v in s)
        o[-1]+='\n   # '+' | '.join(f[k]+('' if f[k]==d.get(k) else ' <'+d.get(k,'NEW '+k)+'>') for k in f)
print('\n'.join(o))

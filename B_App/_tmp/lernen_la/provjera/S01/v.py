import sys,re
sys.stdout.reconfigure(encoding='utf-8')
for p in ('S01','S02','S03'):
    z={}
    for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
        l=l.rstrip('\n').split('\t')
        if len(l)>2: z[l[1]]=l
    o=[];cur=None
    L=open(f'ulaz/{p}.txt',encoding='utf-8').read().split('\n');i=0
    while i<len(L):
        x=L[i]
        if x.startswith('### '): h=x[4:]
        elif x.startswith('LATIN:'): o.append('## '+h+' || '+x[7:])
        elif x[:2] in('S ','F '):
            id=x.split()[1]; de=x.split('de: ',1)[1]; en=''
            if x[0]=='F':
                en=L[i+1].strip()[4:]
                r=z.get(id,['','','?']); o.append(f'F {id[2:]} {de} / {en}\n  = {r[2]}')
            else:
                r=z.get(id,['','','?','?'])
                a=dict((m[0],m[1]+'='+m[2]) for m in re.findall(r'(W-\d\d-\d{4}) de:(.*?) LATIN:(.*?)(?: \||$)',L[i+2]))
                d=' | '.join(q.split(':')[1]+'<'+a.get(q.split(':')[0],'NEW '+q.split(':')[0])+'>' for q in r[3].split('|')) if ':' in r[3] else r[3]
                o.append(f'S {id[2:]} {de}\n  = {r[2]}  [{d}]')
        i+=1
    open(f'provjera/S01/{p}.view','w',encoding='utf-8').write('\n'.join(o))

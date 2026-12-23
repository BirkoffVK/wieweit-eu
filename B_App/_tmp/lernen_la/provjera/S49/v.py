import re,sys
for p in ('S49','S50'):
    o={}
    for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
        l=l.rstrip('\n').split('\t'); o[l[1]]=l
    out=[];L=open(f'ulaz/{p}.txt',encoding='utf-8').read().splitlines()
    for i,x in enumerate(L):
        if x.startswith('###'): out.append('# '+x[4:].replace('W-10-','').replace(' | imenica','')+' ## '+L[i+1].split('| de')[0][7:]+'|'+L[i+1].split('de:')[1].split('|')[0])
        elif x[:2] in('S ','F '):
            id=x.split()[1]; r=o.get(id)
            de=x.split('de:',1)[1].strip(); en=L[i+1].replace('  en:','').strip()
            lat=re.findall(r'(W-\d\d-\d+) de:.*?LATIN:([^|]*)',L[i+2]) if x[0]=='S' else []
            d=dict(lat)
            out.append(x[0]+id[-1]+' '+de+' / '+en)
            if x[0]=='S': out.append('   > '+r[2]+'  ['+' | '.join((lambda c,f:(f if f.lower()==d.get(c,'?').strip().lower() else f+'('+(d[c].strip() if c in d else 'NEW '+c)+')'))(*a.split(':',1)) for a in r[3].split('|'))+']')
            else: out.append('   > '+r[2])
    open(f'provjera/{p}/v.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')

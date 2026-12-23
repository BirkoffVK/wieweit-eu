import re,sys
p=sys.argv[1]
iz={}
for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
    d=l.rstrip('\n').split('\t'); iz[d[1]]=d
o=[]
lat={}
L=open(f'ulaz/{p}.txt',encoding='utf-8').read().split('\n')
abl={}
cur=None
for x in L:
    if x.startswith('### '): h=x[4:]
    elif x.startswith('LATIN:'):
        a=x.split(' | ');k=h.split(' | ')[0]; o.append(f"# {k[2:]} {h.split(' | ',2)[2]} = {a[0][7:]}"); lat[k]=a[0][7:]
    elif x[:2] in('S ','F '):
        t,i,r=x.split(' ',2); cur=(t,i); o.append((t,i,r.replace('de: ','',1)))
    elif x.startswith('  en: '): o.append(('en',cur[1],x[6:]))
    elif x.startswith('  abl'):
        for b in x[12:].split(' | '):
            m=re.match(r'(\S+) de:(.*) LATIN:(.*)',b); lat[m[1]]=m[3]
out=[]
for e in o:
    if isinstance(e,str): out.append(e);continue
    t,i,r=e
    if t=='en':
        out[-1]+=' / '+r
        d=iz[i]
        out.append('>'+d[2])
        if d[0]=='S':
            out.append('  '+' | '.join(f"{y.split(':')[0][2:]} {y.split(':',1)[1]}"+('' if lat.get(y.split(':')[0])==y.split(':',1)[1] else f" <{lat.get(y.split(':')[0],'??')}>") for y in d[3].split('|')))
    else: out.append(i[-2:]+' '+r)
s='\n'.join(out)
open(f'provjera/{p}/m.txt','w',encoding='utf-8').write(s);print(len(s),len(out))

import sys,re
sys.stdout.reconfigure(encoding='utf-8')
for p in ('S19','S20','S21'):
    iz={l.split('\t')[1]:l.split('\t') for l in open(f'izlaz/{p}.tsv',encoding='utf-8').read().splitlines() if l.strip()}
    out=[];cur=None
    for l in open(f'ulaz/{p}.txt',encoding='utf-8').read().splitlines():
        if l.startswith('### '): out.append('#'+l[4:].split(' | ',1)[0][2:]+' '+l.split('|',2)[2].strip()[:70])
        elif l.startswith('LATIN'): out[-1]+=' == '+l[7:]
        elif l[:2] in('S ','F '):
            t,i,rest=l.split(' ',2); cur=(t,i); out.append(f'{i[-2:]} '+rest[4:])
        elif l.startswith('  en:'):
            out[-1]+=' / '+l[6:]
            if cur[0]=='F': out.append('  F> '+iz[cur[1]][2])
        elif l.startswith('  ablenker'):
            lat=dict((a.split()[0],a.split('LATIN:')[1].strip()) for a in l[12:].split(' | '))
            d=iz[cur[1]]; ab=[]
            for a in d[3].split('|'):
                k,f=a.split(':',1); ab.append((lat[k] if k in lat else k+'?NEW')+'>'+f)
            out.append('  > '+d[2]+'  ['+' | '.join(ab)+']')
    open(f'provjera/S19/{p}.v',  'w',encoding='utf-8').write('\n'.join(out)+'\n')

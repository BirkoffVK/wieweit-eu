import sys;sys.path.insert(0,'.')
import la
from pathlib import Path
w=la.rijeci()
for i in ('S10','S11','S12'):
    o=[]; d={l[1]:l for l in la.tsv(la.D/'izlaz'/f'{i}.tsv')}
    en=la.saetze_x('saetze_en.tsv'); sk='satz' if 'satz' in next(iter(en.values())) else 'recenica'
    for k in la.PS[i]:
        o.append(f"# {k[2:]} {w[k][1]} = {la.W[k]['anzeige']} / {la.B[k]['meaning']}")
        for x in la.S[k]:
            s=x['satz_id']; l=d.get(s,['']*4)
            o.append(f"{s[-2:]} {x['satz']}\n > {l[2]} || "+' | '.join(f"{a.split(':')[0][2:]}[{w[a.split(':')[0]][1]}] {a.split(':')[1]}" for a in l[3].split('|') if ':' in a))
        if k in la.F:
            f=la.F[k]; o.append(f"F {f['de']}\n > {d.get(f['frage_id'],['']*3)[2]}")
    p=[];n=0;c=1
    for z in o+[None]:
        if z is None or (n+len(z.encode())>27500 and z[0]=='#'):
            Path(f'provjera/S10/{i}_{c}.txt').write_text('\n'.join(p),encoding='utf-8');c+=1;p=[];n=0
        if z:p.append(z);n+=len(z.encode())+1

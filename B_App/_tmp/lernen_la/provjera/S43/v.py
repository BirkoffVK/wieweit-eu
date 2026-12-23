import sys,re
sys.path.insert(0,'C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la')
import la
w=la.rijeci()
for p in ('S43','S44','S45'):
    r={l[1]:l for l in la.tsv(la.D/'izlaz'/f'{p}.tsv')}
    o=[]
    sh=lambda k:k.replace('W-0','')
    for k in la.PS[p]:
        o.append(f"## {sh(k)} [{w[k][1]}] {la.W[k]['anzeige']} / {la.EN.get(k,'')} ({la.B[k]['vrsta'][:4]})")
        for s in la.S[k]:
            l=r[s['satz_id']]
            f=[]
            for y in l[3].split('|'):
                c,x=y.split(':',1); b=w[c][1]
                f.append(x+('' if x.lower()==b.lower() else f' <{b}>')+(''if c in {a['kod'] for a in s['ablenker']} else f' !{sh(c)}'))
            o.append(f"{s['satz_id'][-2:]} {s['satz']}\n   {l[2]} || "+' | '.join(f))
        if k in la.F:
            x=la.F[k]; o.append(f"F {x['de']} / {x['en'] or ''}\n   {r[x['frage_id']][2]}")
    t='\n'.join(o); 
    n=0;buf='';i=1
    for q in t.split('\n## '):
        q=('## ' if not q.startswith('## ') else '')+q+'\n'
        if len((buf+q))>28500: open(la.D/'provjera'/'S43'/f'{p}_{i}.txt','w',encoding='utf-8').write(buf);buf='';i+=1
        buf+=q
    open(la.D/'provjera'/'S43'/f'{p}_{i}.txt','w',encoding='utf-8').write(buf)

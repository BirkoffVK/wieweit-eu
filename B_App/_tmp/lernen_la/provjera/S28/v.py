import sys; sys.path.insert(0,'.')
import la
w=la.rijeci()
for i in sys.argv[1:]:
    T={l[1]:l for l in la.tsv(la.D/'izlaz'/f'{i}.tsv')}
    o=[]
    for k in la.PS[i]:
        o.append(f"# {k[2:]} {w[k][1]} [{w[k][2]}] = {la.W[k]['anzeige']} / {la.B[k]['meaning']}")
        for s in la.S[k]:
            l=T[s['satz_id']]
            src=[a['kod'] for a in s['ablenker']]
            d=[y.split(':',1) for y in l[3].split('|')]
            o.append(f"{s['satz_id'][-2:]} {s['satz']}\n   {l[2]}  <"+'; '.join(('' if a in src else '!'+a[2:]+' ')+(b if b==w[a][1] else f"{b}({w[a][1]})") for a,b in d)+'>')
        if k in la.F: f=la.F[k]; o.append(f"F {f['de']}\n   {T[f['frage_id']][2]}")
    (la.D/'provjera/S28'/f'{i}.txt').write_text('\n'.join(o),encoding='utf-8')

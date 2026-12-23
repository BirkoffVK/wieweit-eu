import sys,re
sys.path.insert(0,'.')
from la import *
w=rijeci()
for i in sys.argv[1:]:
    iz={l[1]:l for l in tsv(D/'izlaz'/f'{i}.tsv')}
    o=[]
    for k in PS[i]:
        o.append(f"# {k[2:]} {w[k][1]} [{'|'.join(w[k][2:3])}] | {W[k]['anzeige']} / {EN.get(k,'')} | {B[k]['meaning']}")
        for s in S[k]:
            l=iz[s['satz_id']]; a=[y.split(':',1) for y in l[3].split('|')]
            src=[x['kod'] for x in s['ablenker']]
            o.append(f"{s['satz_id'][-2:]} {s['satz']}\n   {l[2]}\n   "+' | '.join((('' if c in src else '*NEW ')+c[2:]+' '+(w[c][1] if norm(w[c][1])!=norm(f) else '=')+' > '+f) for c,f in a))
        if k in F:o.append(f"F {F[k]['de']}\n   {iz[F[k]['frage_id']][2]}")
    (D/'provjera'/'S40'/f'{i}.view').write_text('\n'.join(o),encoding='utf-8')

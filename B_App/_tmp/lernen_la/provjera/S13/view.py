import sys; sys.path.insert(0,'C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la'); sys.argv=['x','norm','a']
exec(open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la/la.py',encoding='utf-8').read().split("if __name__")[0].replace('__file__',"'C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la/la.py'"))
w=rijeci()
for i in ('S13','S14','S15'):
    R={l[1]:l for l in tsv(D/'izlaz'/f'{i}.tsv')}
    o=[]
    for k in PS[i]:
        o.append(f"# {k[2:]} {w[k][1]} | {W[k]['anzeige']} | {(B[k]['meaning'] or '')[:70]}")
        for s in S[k]:
            l=R[s['satz_id']]; a=[y.split(':',1) for y in l[3].split('|')]
            o.append(f"{s['satz']}\n> {l[2]}  // "+' | '.join(f"{y[1]}"+('' if w[y[0]][1]==y[1] else f" <{w[y[0]][1]}>")+f" ={W[y[0]]['anzeige']}" for y in a))
        if k in F: o.append(f"F {F[k]['de']}\n> {R[F[k]['frage_id']][2]}")
    (D/'provjera'/i/'v.txt').write_text('\n'.join(o),encoding='utf-8'); print(i,len('\n'.join(o)),len(PS[i]))

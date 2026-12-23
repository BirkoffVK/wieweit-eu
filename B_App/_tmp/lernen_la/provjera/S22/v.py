import sys;sys.path.insert(0,'.')
sys.argv=[sys.argv[0]]+sys.argv[1:]
import la
w=la.rijeci()
for i in ('S22','S23','S24'):
    s={l[1]:l for l in la.tsv(la.D/'izlaz'/f'{i}.tsv')}
    en=la.saetze_x('saetze_en.tsv') if i=='S22' else en
    sk='satz' if 'satz' in next(iter(en.values())) else 'recenica'
    o=[]
    for k in la.PS[i]:
        o.append(f"# {k[2:]} {w[k][1]} [{la.B[k]['vrsta'][:3]}] {la.W[k]['anzeige']} | {la.EN.get(k,'')} | {la.B[k]['meaning']}")
        for x in la.S[k]:
            d=s[x['satz_id']]
            old={a['kod'] for a in x['ablenker']}
            q=[]
            for y in d[3].split('|'):
                c,f=y.split(':',1); q.append(('*' if c not in old else '')+c[5:]+' '+w[c][1]+(' >'+f if f!=w[c][1] else ''))
            o.append(f"{x['satz_id'][-2:]} {x['satz']} / {en.get(x['satz_id'],{}).get(sk,'')}\n   = {d[2]}  [{'; '.join(q)}]")
        if k in la.F:
            f=la.F[k]; o.append(f"F {f['de']} / {f['en'] or ''}\n   = {s[f['frage_id']][2]}")
    (la.D/'provjera'/'S22'/f'{i}.v').write_text('\n'.join(o),encoding='utf-8')

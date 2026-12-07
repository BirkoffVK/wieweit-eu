# Kratki prikaz aktivnih odgovora: sufiks  de (de aliasi) → hr [hr aliasi nakon apply]   (argv: grupa [pitanja …])
import sys; sys.stdout.reconfigure(encoding="utf-8")
D='C:/B_U_26/wieweit-eu/B_App/content/klassifikation/hr-HR'
g=sys.argv[1]; only=set(sys.argv[2:])
deal={p.split('\t')[1]:p.split('\t')[4] for p in open(f'{D}/_izvoz/{g}.tsv',encoding='utf-8').read().splitlines()[1:] if not p.startswith('#')}
for l in open(f'{D}/{g}.tsv',encoding='utf-8').read().splitlines()[1:]:
    p=l.split('\t')
    if p[0]=='#':
        show=not only or p[1] in only
        if show: print(f'\n## {p[1]} | {p[2]} | {p[3]}'+(f' | gr: {p[4]}' if p[4] else ''))
        continue
    if not show or p[2]!='1': continue
    da=f' ({deal[p[1]]})' if deal[p[1]] else ''; ha=f' [{p[5]}]' if p[5] else ''
    hr='=' if p[4]==p[3] else (p[4] or '∅')
    print(f'{p[1][-3:]} {p[3]}{da} → {hr}{ha}')

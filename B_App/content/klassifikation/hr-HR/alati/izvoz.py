# JSON izvoz iz baze (npx supabase db query -o json) → _izvoz/<grupa>.tsv (samo čitanje, stanje de-DE ed_02 s hr tekstovima)
import sys,json,collections
D='C:/B_U_26/wieweit-eu/B_App/content/klassifikation/hr-HR'
txt=open(sys.argv[1],encoding='utf-8').read(); rows=json.loads(txt[txt.index('{'):])['rows']
G=collections.defaultdict(list); seen=set()
for r in rows:
    g=r['frage_code'][:2]
    if r['frage_code'] not in seen:
        seen.add(r['frage_code'])
        G[g].append(['#',r['frage_code'],r['de_frage'],r['hr_frage'],r['de_grenzen'] or '',r['hr_grenzen'] or ''])
    G[g].append([r['frage_code'],r['code'],'1' if r['aktiv'] else '0',r['de_name'],r['de_al'] or '',str(r['pv_monat'] or ''),r['hr_name'] or '',r['hr_al'] or ''])
for g,L in G.items():
    with open(f'{D}/_izvoz/{g}.tsv','w',encoding='utf-8',newline='\n') as f:
        f.write('frage_code\tantwort_code\taktiv\tde\tde_aliase\tpv\thr\thr_aliase\n')
        for l in L: f.write('\t'.join(x.replace('\t',' ').replace('\n',' ') for x in l)+'\n')
print(len(rows),'redaka,',len(G),'grupa')

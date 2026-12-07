import json,glob,collections,os
def load(p):
    t=open(p,encoding='utf-8').read(); return json.loads(t[t.index('{'):])['rows']
F={r['code']:r['frage'] for r in load('fragen.json')}
rows=[]
for p in sorted(glob.glob('exp_*.json')): rows+=load(p)
by=collections.defaultdict(list)
for r in rows: by[r['frage_code'][:2]].append(r)
out='/c/B_U_26/wieweit-eu/B_App/content/klassifikation/de-DE'.replace('/c/','C:/')
hdr='frage_code\tantwort_code\tname\taliase\tpv_monat\tpv_quelle\taenderung\tnapomena\n'
tot=collections.Counter()
for g,L in sorted(by.items()):
    with open(f'{out}/{g}.tsv','w',encoding='utf-8',newline='\n') as f:
        f.write(hdr)
        cur=None
        for r in sorted(L,key=lambda r:r['code']):
            if r['frage_code']!=cur:
                cur=r['frage_code']; f.write(f"#\t{cur}\t{F.get(cur,'')}\n")
            akt=(r['aktiv'] in (True,'true','t')) and r['status']!='Neaktivno'
            ae='bestand' if akt else 'inaktiv'
            tot[ae]+=1
            f.write('\t'.join([r['frage_code'],r['code'],r['name'],r['aliase'] or '',str(r['pv_monat'] if r['pv_monat'] is not None else ''),r['pv_quelle'] or '',ae,r['pv_hinweis'] or ''])+'\n')
print(len(rows),tot,len(by))

import csv,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K='../kod/'
hr={r['nr']:r for r in csv.DictReader(open(K+'G1_hr.tsv',encoding='utf-8'),delimiter='\t')}
de={r['nr']:r for r in csv.DictReader(open(K+'G1_de.tsv',encoding='utf-8'),delimiter='\t')}
out=[]
hrseen=collections.Counter();deseen=collections.Counter()
hrrows=[l.rstrip('\n').split('|') for l in open('map.txt',encoding='utf-8') if l.strip()]
order={k:i for i,k in enumerate(hr)}
hrrows.sort(key=lambda f:order[f[0]])
paired=dopde=0
for f in hrrows:
    f+=['']*(5-len(f))
    h=hr[f[0]];hrseen[f[0]]+=1
    sp=f[4]
    for s in filter(None,sp.split(',')):
        (hrseen if s[:3]=='hr:' else deseen)[s[3:]]+=1
    if f[1]:
        d=de[f[1]];deseen[f[1]]+=1;paired+=1
        dl,do=d['lema'],d['oblik']
    else:
        dl,do=f[2],f[3];dopde+=1
    out.append([h['nr'],f[1],h['lema'],h['oblik'],dl,do,h['vrsta'],h['en'],h['znacenje'],sp,''])
dophr=0
for l in open('de_only.txt',encoding='utf-8'):
    if not l.strip(): continue
    n,hl,ho,sp,zn=l.rstrip('\n').split('|')
    d=de[n];deseen[n]+=1;dophr+=1
    for s in filter(None,sp.split(',')):
        (hrseen if s[:3]=='hr:' else deseen)[s[3:]]+=1
    out.append(['',n,hl,ho,d['lema'],d['oblik'],d['vrsta'],d['en'],zn,sp,''])
# checks
assert all(hrseen[k]==1 for k in hr), [k for k in hr if hrseen[k]!=1]
assert set(hrseen)<=set(hr)
assert all(deseen[k]>=1 for k in de), [k for k in de if deseen[k]<1]
assert set(deseen)<=set(de)
# multi de only for aspect pairs
multi={k for k,v in deseen.items() if v>1}
for k in multi:
    rows=[r for r in out if r[1]==k]
    hs={r[0] for r in rows}
    ok=all(any(hr[a]['vidski_par']==hr[b]['lema'] or hr[b]['vidski_par']==hr[a]['lema'] for b in hs if b!=a) for a in hs) and len(rows)==deseen[k]
    if not ok: print('MULTI?',k,de[k]['lema'],[(r[0],r[2]) for r in rows],deseen[k])
for r in out:
    for c in r: assert '\t' not in c and '"' not in c and '\n' not in c
with open(K+'G1_izlaz.tsv','w',encoding='utf-8',newline='') as fo:
    fo.write('hr_nr\tde_nr\thr_lema\thr_oblik\tde_lema\tde_oblik\tvrsta\ten\tznacenje\tspoji_nr\tnapomena\n')
    for r in out: fo.write('\t'.join(r)+'\n')
print('rows',len(out),'pairs',paired,'dopis_de',dopde,'dopis_hr',dophr)

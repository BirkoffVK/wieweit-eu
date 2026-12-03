import csv,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K='../kod/'
hr={r['nr']:r for r in csv.DictReader(open(K+'G1_hr.tsv',encoding='utf-8'),delimiter='\t')}
de={r['nr']:r for r in csv.DictReader(open(K+'G1_de.tsv',encoding='utf-8'),delimiter='\t')}
m=[l.rstrip('\n').split('|') for l in open('map.txt',encoding='utf-8') if l.strip()]
seenhr=[];usedde=set()
for f in m:
  if f[0]: seenhr.append(f[0])
  if len(f)>1 and f[1]: usedde.add(f[1])
  if len(f)>4 and f[4]:
    for s in f[4].split(','):
      (seenhr.append(s[3:]) if s[:3]=='hr:' else usedde.add(s[3:]))
print('hr missing',[k for k in hr if k not in seenhr])
print('hr dup',sorted({k for k in seenhr if seenhr.count(k)>1}))
print('hr extra',[k for k in seenhr if k not in hr])
print('de extra',[k for k in usedde if k not in de])
for k,r in de.items():
  if k not in usedde: print(k,r['lema'],r['znacenje'],r['en'],sep='|')

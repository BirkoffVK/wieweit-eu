import sys, collections
rows=[];seen=set()
for ln in open(sys.argv[1],encoding='utf-8'):
    ln=ln.strip()
    if not ln: continue
    l,r,c,m=ln.split(';',3)
    k=(l,m)
    if k in seen: print('DUP',k); continue
    seen.add(k); rows.append((l,r,c,m))
cnt=collections.Counter(r[0] for r in rows)
for l,r,c,m in rows:
    if cnt[l]>1 and not m: print('NOMEAN',l)
rows.sort(key=lambda x:x[2])
with open(sys.argv[2],'w',encoding='utf-8',newline='\n') as f:
    f.write('lema\tvrsta\toblik\trazina\tcestoca\tznacenje\tvidski_par\n')
    for l,r,c,m in rows:
        f.write('\t'.join([l,'glagol','sich' if l.startswith('sich ') else '',r,c,m,''])+'\n')
print(len(rows), len(cnt))

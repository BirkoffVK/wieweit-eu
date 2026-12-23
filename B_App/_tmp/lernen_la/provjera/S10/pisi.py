import re
R={}
for l in open('provjera/S10/rucno.txt',encoding='utf-8'):
    f=l.rstrip('\n').split('~'); R[f[1]]=f
m={'est':'valet','esse':'valere','fuit':'valuit','fuerunt':'valuerunt'}
for p in ('S10','S11','S12'):
    o=[]
    for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if len(f)<3: continue
        if f[1] in R: g=R.pop(f[1])
        else: g=f[:3]+[re.sub(r'(W-02-0545:)alicuius momenti (\w+)',lambda x:x[1]+m[x[2]],f[3])] if len(f)>3 else f
        if g!=f: o.append('\t'.join(g))
    open(f'ispravci_S/{p}.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n'); print(p,len(o))
print('ostalo',list(R))

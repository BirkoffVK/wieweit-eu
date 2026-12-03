import re,sys
src=open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_10_B1_2.txt',encoding='utf-8').read().splitlines()
codes={};order=[]
for l in src:
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    c=p[0]; m=re.match(r'de: (\S+) \((.*?)\)',p[2])
    w,g=m.group(1),m.group(2); codes[c]=(w,g); order.append(c)
lem={}
for c,(w,g) in codes.items(): lem.setdefault(w,c)
art={'die':'die','der':'der','das':'das','':''}
data=open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_10_B1_2_de_data.txt',encoding='utf-8').read().splitlines()
out=[];seen=[]
for l in data:
    if not l.strip(): continue
    f=[x.strip() for x in l.split('~')]
    c='W-10-'+f[0]; w,g=codes[c]; seen.append(c)
    disp=(g+' '+w) if g else w
    out.append('\t'.join(['W',c,disp,f[1]]))
    for i,(s,d) in enumerate([(f[2],f[3]),(f[4],f[5])],1):
        assert '{' in s and s.count('{')==1,(c,s)
        ds=d.split(',');assert len(ds)==3,(c,d)
        dd=[]
        for x in ds:
            x=x.strip(); assert x in lem,(c,x); dd.append(lem[x]+':'+x)
        out.append('\t'.join(['S',f'{c}-S{i}',c,s,'|'.join(dd)]))
assert seen==order,[c for c in order if c not in seen]
open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_10_B1_2_de.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(sum(1 for o in out if o[0]=='W'),sum(1 for o in out if o[0]=='S'))

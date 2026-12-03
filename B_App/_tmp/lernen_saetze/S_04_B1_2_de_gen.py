import re
words = """0289 effektiv wörter""".split()
inp = open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_04_B1_2.txt',encoding='utf-8').read().splitlines()
codes=[]; base={}
for l in inp:
    if not l.strip(): continue
    p=[x.strip() for x in l.split('|')]
    c=p[0]; w=re.sub(r' \(.*\)','',p[2].replace('de: ',''))
    codes.append(c); base.setdefault(w.lower().rstrip('-'),c)
base['volks']=base.get('volks','W-04-0433'); base['liebes']='W-04-0436'
D = open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_04_B1_2_de_data.txt',encoding='utf-8').read().splitlines()
def dis(s):
    out=[]
    for t in s.split(','):
        t=t.strip()
        if '=' in t: f,k=t.split('=')
        elif '+' in t: k,suf=t.split('+'); f=k+suf
        else: f=k=t
        k=k.lower()
        out.append(base[k]+':'+f)
    assert len(out)==3,s
    return '|'.join(out)
res=[]; seen=[]
for l in D:
    if not l.strip(): continue
    f=l.split('~')
    code='W-04-'+f[0]; seen.append(code)
    res.append('\t'.join(['W',code,f[1],f[2]]))
    res.append('\t'.join(['S',code+'-S1',code,f[3],dis(f[4])]))
    res.append('\t'.join(['S',code+'-S2',code,f[5],dis(f[6])]))
assert seen==codes,(len(seen),len(codes),[c for c in codes if c not in seen])
open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_saetze/S_04_B1_2_de.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(res)+'\n')
print(len(seen), len(res)-len(seen))

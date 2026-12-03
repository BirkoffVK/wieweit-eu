import csv,sys
d=sys.argv[1]; m=sys.argv[2]
def load(p):
    with open(p,encoding='utf-8') as f:
        return {r['nr']:r for r in csv.DictReader(f,delimiter='\t')}
H=load(d+'/09_hr.tsv'); D=load(d+'/09_de.tsv')
out=['hr_nr\tde_nr\thr_lema\thr_oblik\tde_lema\tde_oblik\tvrsta\ten\tznacenje\tspoji_nr\tnapomena']
uh={};ud={};par=dh=dd=0
for line in open(m,encoding='utf-8'):
    line=line.rstrip('\n')
    if not line: continue
    p=line.split('|'); p+=['']*(8-len(p))
    h,de,lem,obl,en,zn,sp,nap=p[:8]
    for s in filter(None,sp.split(',')):
        l,n=s.split(':'); t=uh if l=='hr' else ud
        assert n in (H if l=='hr' else D),s
        t[n]=t.get(n,0)+1
    rh=H.get(h); rd=D.get(de)
    if h: assert rh,h; uh[h]=uh.get(h,0)+1
    if de: assert rd,de; ud[de]=ud.get(de,0)+1
    if rh and rd: par+=1; hl,ho,dl,do=rh['lema'],rh['oblik'],rd['lema'],rd['oblik']
    elif rh: dd+=1; hl,ho,dl,do=rh['lema'],rh['oblik'],lem,obl
    else: dh+=1; hl,ho,dl,do=lem,obl,rd['lema'],rd['oblik']
    assert (rh or rd) and (hl or nap) and (dl or nap), line
    v=(rh or rd)['vrsta']
    en=en or (rh['en'] if rh else rd['en'])
    zn=zn or (rh['znacenje'] if rh and rh['znacenje'] else (rd['znacenje'] if rd else ''))
    out.append('\t'.join([h,de,hl,ho,dl,do,v,en,zn,sp,nap]))
mh=set(H)-set(uh); md=set(D)-set(ud)
dup=[k for k,v in list(uh.items())+list(ud.items()) if v>1]
print('missing hr',sorted(mh),'missing de',sorted(md),'dup',dup)
assert all('"' not in x for x in out)
open(d+'/09_izlaz.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(out)-1,'redaka; parova',par,'dopisano hr',dh,'dopisano de',dd)

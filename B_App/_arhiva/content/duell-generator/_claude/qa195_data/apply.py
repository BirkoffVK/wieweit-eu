import sys,os,json,importlib.util
sys.path.insert(0,'_claude')
import batch_tool as b
D=sys.argv[1]
pk=sys.argv[2]; mod=sys.argv[3]
spec=importlib.util.spec_from_file_location('m',os.path.join(D,mod)); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
p,rows,_=b.load(pk)
beg={i[0]:i[2] for i in p['items']}
out=[]
for r in rows:
    n=json.loads(json.dumps(r)); code=n[0]; ch=False
    t=beg[code]
    if t in m.EXP: n[4]=m.EXP[t]; ch=True
    for w in n[5]:
        if w[0] in m.EXP: w[1]=m.EXP[w[0]]; ch=True
    if code in m.FQ: n[3]=m.FQ[code]; ch=True
    if code in m.NEW:
        typ,df,fq,wr=m.NEW[code]
        n[1]=typ;n[2]=df;n[3]=fq
        n[5]=[[x,m.EXP.get(x) or next(w[1] for rr in rows for w in rr[5] if w[0]==x)] for x in wr]; ch=True
    if ch: out.append(n)
missing=[t for t in set(beg.values()) if m.EXP and t not in m.EXP]
print(pk,'changed',len(out),'missing exp',missing)
json.dump(out,open(os.path.join(D,'fix_'+pk+'.json'),'w',encoding='utf-8'),ensure_ascii=False)

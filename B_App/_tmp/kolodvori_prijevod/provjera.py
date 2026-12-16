import glob,os,re,sys,collections
SKR={'mk':'cyr','bg':'cyr','ru':'cyr','uk':'cyr','el':'grc','hy':'arm','ka':'geo'}
R={'cyr':r'[Ѐ-ӿ]','grc':r'[Ͱ-Ͽἀ-῿]','arm':r'[԰-֏]','geo':r'[Ⴀ-ჿ]','cjk':r'[　-鿿가-힯]','ar':r'[؀-ۿ]'}
for c in sys.argv[1:]:
    miss=[]; bad=0; t=collections.Counter(); n=0; ist=0; prim=[]
    for p in sorted(glob.glob(f'ulaz/{c}/*.txt')):
        A=[l.split('\t') for l in open(p,encoding='utf-8').read().splitlines() if l]
        q=p.replace('ulaz','izlaz')
        try: B=[l.split('\t',1) for l in open(q,encoding='utf-8').read().splitlines() if l]
        except Exception as e: miss.append((q,str(e)[:40])); continue
        n+=len(B)
        if [x[0] for x in B]!=[a[0] for a in A]: miss.append(os.path.basename(p))
        src={a[0]:a[3] for a in A}
        for x in B:
            if len(x)<2 or not x[1].strip(): bad+=1; continue
            if x[1].strip()==src.get(x[0],'').strip(): ist+=1
            moje=SKR.get(c,'lat')
            for s,rx in R.items():
                if s!=moje and re.search(rx,x[1]): t[s]+=1; prim.append((x[0],s,re.findall(rx,x[1])[:3]))
            if moje!='lat':
                lat=len(re.findall(r'[A-Za-z]',x[1]))
                if lat>len(x[1])*0.25: t['lat']+=1; prim.append((x[0],'lat',x[1][:60]))
    print(c,n,'krive',miss,'prazne',bad,'neprevedene',ist,dict(t),prim[:6])

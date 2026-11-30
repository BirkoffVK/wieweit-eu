# Pokreni na svom racunalu (treba pristup de.wikipedia.org):  python _claude/slug_check.py [--apply]
# Normalizira slugove u odgovori_hydrogen/*/odgovor_*.json (indeks 6), provjerava ih preko MediaWiki API-ja
# (batch 50, prati redirecte); ako stranica ne postoji -> prazan slug. Bez --apply samo izvjestaj.
import json,glob,re,sys,time,urllib.request,urllib.parse,urllib.error
APPLY='--apply' in sys.argv
files=sorted(glob.glob('odgovori_hydrogen/[0-9]*/odgovor_*.json'))
def norm(s):
    s=(s or '').strip().strip('"').strip("'")
    if re.fullmatch(r'\d\d\.\d\d\.\d\d_\d+',s): return ''
    return re.sub(r'[ *]+','_',s).strip('_')
data={f:json.load(open(f,encoding='utf-8')) for f in files}
slugs=set()
for rows in data.values():
    for r in rows:
        r[6]=norm(r[6]) if len(r)>6 else ''
        if r[6]: slugs.add(r[6])
slugs=sorted(slugs); res={}
for i in range(0,len(slugs),50):
    b=slugs[i:i+50]
    q=urllib.parse.urlencode({'action':'query','format':'json','redirects':1,'titles':'|'.join(b).replace('_',' ')})
    for att in range(8):
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request('https://de.wikipedia.org/w/api.php?'+q,headers={'User-Agent':'wieweit-slugcheck/1.0 (wieweit.eu; dabrory.games@gmail.com) python-urllib'}),timeout=60))['query']; break
        except urllib.error.HTTPError as e:
            if e.code not in (429,503): raise
            w=int(e.headers.get('Retry-After') or 10*(att+1)); print('429, cekam',w,'s'); time.sleep(w)
    else: raise SystemExit('odustajem na paketu %d'%i)
    time.sleep(1.5)
    if (i//50)%20==0: print(i,'/',len(slugs),flush=True)
    mp={}
    for k in j.get('normalized',[])+j.get('redirects',[]): mp[k['from']]=k['to']
    ok={p['title'] for p in j['pages'].values() if 'missing' not in p and 'invalid' not in p}
    for s in b:
        t=s.replace('_',' ')
        for _ in range(3): t=mp.get(t,t)
        res[s]=t.replace(' ','_') if t in ok else ''
miss=[s for s,v in res.items() if not v]
print('slugova',len(slugs),'nepostojecih',len(miss)); open('_claude/slug_missing.txt','w',encoding='utf-8').write('\n'.join(miss))
if APPLY:
    for f,rows in data.items():
        for r in rows:
            if r[6]: r[6]=res.get(r[6],'')
        json.dump(rows,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('primijenjeno; ponovno izgradi Excele (rebuild)')

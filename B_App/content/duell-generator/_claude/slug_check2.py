# slug_check2.py – provjera i popravak wiki-slugova (verzija 2)
# Pokretanje iz mape duell-generator, na racunalu s pristupom de.wikipedia.org:
#   python _claude\slug_check2.py          -> samo izvjestaj _claude\slug_report.csv (nista ne mijenja)
#   python _claude\slug_check2.py --apply  -> primijeni (backup u _claude\backup_slug2\), zatim rebuild_excels.py
# Odgovori Wikipedije spremaju se u _claude\slug_cache.json: prekid (429, mreza) se nastavlja gdje je stao,
# a drugo pokretanje (--apply) traje sekunde.
#
# Pravila po retku (slug = indeks 6 u odgovor-JSON-u):
#  ok        slug postoji i nije razdvojba -> zadrzi (redirect se zamijeni ciljnim naslovom)
#  nema      slug ne postoji -> probaj: slug bez zagrade, ss/ß varijante, pojam, pojam bez zagrade; inace prazno
#  razdvojba slug je Begriffsklärung -> probaj pojam; inace prazno
#  pomak     slug je pojam DRUGOG retka iste datoteke (i nije dio vlastitog pojma) -> probaj pojam; inace prazno
#  opci      slug dijeli 5+ razlicitih pojmova -> probaj pojam; inace zadrzi opci slug
#  kod       slug je sifra retka -> probaj pojam; inace prazno
#  prazan    ostaje prazan
# Zamjena se prihvaca samo ako stranica postoji i NIJE razdvojba.
import json,glob,re,sys,os,time,csv,shutil,urllib.request,urllib.parse,urllib.error
APPLY='--apply' in sys.argv
CACHE='_claude/slug_cache.json'
API='https://de.wikipedia.org/w/api.php'
UA='wieweit-slugcheck/2.0 (wieweit.eu; dabrory.games@gmail.com) python-urllib'
BAD=re.compile(r'[#<>\[\]|{}]')
KOD=re.compile(r'\d\d\.\d\d\.\d\d_\d+')

def norm(s):
    s=str(s or '').strip().strip('"').strip("'")
    if KOD.fullmatch(s): return ''
    return re.sub(r'[ *]+','_',s).strip('_')
def t(s): return re.sub(r'\s+',' ',(s or '').replace('_',' ')).strip()
def key(s):
    s=re.sub(r'\(.*?\)','',s or '').replace('_',' ').replace('ß','ss').lower()
    return re.sub(r'\s+',' ',s).strip()
def nopar(s): return re.sub(r'\s*\(.*?\)\s*',' ',s).strip()
def variants(*xs):
    out=[]
    for x in xs:
        if not x: continue
        x=t(x)
        for v in (x,nopar(x),x.replace('ß','ss'),x.replace('ss','ß'),nopar(x).replace('ß','ss'),nopar(x).replace('ss','ß')):
            v=t(v)
            if v and len(v)<=250 and not BAD.search(v) and v not in out: out.append(v)
    return out

def fetch(titles):
    data=urllib.parse.urlencode({'action':'query','format':'json','redirects':1,'prop':'pageprops',
                                 'ppprop':'disambiguation','titles':'|'.join(titles)}).encode()
    for att in range(10):
        try:
            req=urllib.request.Request(API,data=data,headers={'User-Agent':UA})
            return json.load(urllib.request.urlopen(req,timeout=60))['query']
        except urllib.error.HTTPError as e:
            if e.code not in (429,500,502,503,504): raise
            w=int(e.headers.get('Retry-After') or 10*(att+1)); print('  HTTP',e.code,'- cekam',w,'s',flush=True); time.sleep(w)
        except (urllib.error.URLError,TimeoutError) as e:
            print('  mreza:',e,'- cekam 15 s',flush=True); time.sleep(15)
    return None

def resolve(titles,cache):
    todo=[x for x in dict.fromkeys(titles) if x not in cache]
    print('  naslova',len(set(titles)),'| u cacheu',len(set(titles))-len(todo),'| za upit',len(todo),flush=True)
    for i in range(0,len(todo),50):
        b=todo[i:i+50]; q=fetch(b)
        if q is None:
            json.dump(cache,open(CACHE,'w',encoding='utf-8'),ensure_ascii=False)
            raise SystemExit('Wikipedia ne odgovara. Cache je spremljen - pokreni ponovno kasnije.')
        mp={}
        for k in q.get('normalized',[])+q.get('redirects',[]): mp[k['from']]=k['to']
        pages={p.get('title'):p for p in q.get('pages',{}).values()}
        for x in b:
            y=x
            for _ in range(5): y=mp.get(y,y)
            p=pages.get(y)
            if p is None or 'missing' in p or 'invalid' in p: cache[x]=[None,False]
            else: cache[x]=[y,'disambiguation' in p.get('pageprops',{})]
        time.sleep(1.0)
        if (i//50)%20==19 or i+50>=len(todo):
            json.dump(cache,open(CACHE,'w',encoding='utf-8'),ensure_ascii=False)
            print('  ',min(i+50,len(todo)),'/',len(todo),flush=True)

def main():
    term={}
    for p in glob.glob('ulazni_paketi/*/paket_*.json'):
        for it in json.load(open(p,encoding='utf-8'))['items']: term[it[0]]=it[2]
    files=sorted(glob.glob('odgovori_hydrogen/[0-9]*/odgovor_*.json'))
    data={f:json.load(open(f,encoding='utf-8')) for f in files}
    cache=json.load(open(CACHE,encoding='utf-8')) if os.path.exists(CACHE) else {}
    def slug(r): return r[6] if len(r)>6 else ''
    def ok(x): v=cache.get(x); return bool(v and v[0] and not v[1])

    cur={t(norm(slug(r))) for rows in data.values() for r in rows if norm(slug(r))}
    cur={x for x in cur if not BAD.search(x)}
    print('Faza 1: postojeci slugovi',flush=True); resolve(sorted(cur),cache)

    use={}
    for rows in data.values():
        for r in rows:
            s=norm(slug(r))
            if s: use.setdefault(key(s),set()).add(key(term.get(r[0],'')))
    plan=[]; need=set()
    for f,rows in data.items():
        tk={key(term.get(r[0],'')):r[0] for r in rows}
        for i,r in enumerate(rows):
            old=slug(r); s=norm(old); ts=t(s); own=term.get(r[0],''); ks,ko=key(s),key(own)
            if not s: kind='kod' if KOD.fullmatch(str(old or '').strip()) else 'prazan'
            elif BAD.search(ts) or not cache.get(ts,[None])[0]: kind='nema'
            elif cache[ts][1]: kind='razdvojba'
            elif ks!=ko and ks in tk and tk[ks]!=r[0] and ks not in ko and ko not in ks: kind='pomak'
            elif ks!=ko and len(use.get(ks,()))>=5: kind='opci'
            else: kind='ok'
            vs=[] if kind in ('ok','prazan') else [v for v in (variants(s,own) if kind=='nema' else variants(own)) if v!=ts]
            plan.append((f,i,r[0],own,old,s,ts,kind,vs)); need.update(vs)
    print('Faza 2: zamjenski naslovi',flush=True); resolve(sorted(need),cache)

    rep=[]; cnt={}
    for f,i,code,own,old,s,ts,kind,vs in plan:
        if kind=='ok':
            new=cache[ts][0].replace(' ','_'); why='ok' if t(new)==ts else 'redirect'
        elif kind=='prazan': new=''; why='prazan'
        else:
            hit=next((cache[v][0] for v in vs if ok(v)),None)
            if hit: new=hit.replace(' ','_'); why=kind+'->zamjena'
            elif kind=='opci': new=cache[ts][0].replace(' ','_'); why='opci->zadrzan'
            else: new=''; why=kind+'->prazno'
        cnt[why]=cnt.get(why,0)+1
        if why not in ('ok','prazan'): rep.append([code,own,old,new,why])
        row=data[f][i]
        while len(row)<7: row.append('')
        row[6]=new
    with open('_claude/slug_report.csv','w',encoding='utf-8-sig',newline='') as fh:
        w=csv.writer(fh,delimiter=';'); w.writerow(['code','pojam','stari_slug','novi_slug','razlog']); w.writerows(sorted(rep,key=lambda x:(x[4],x[0])))
    print('\nRezultat po razlogu (redaka):')
    for k in sorted(cnt): print(f'  {k:20s} {cnt[k]}')
    print('Izvjestaj: _claude/slug_report.csv (',len(rep),'redaka)')
    if APPLY:
        bk='_claude/backup_slug2'
        if not os.path.exists(bk): shutil.copytree('odgovori_hydrogen',bk,ignore=shutil.ignore_patterns('_qa_backup','_kaputt'))
        for f,rows in data.items(): json.dump(rows,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
        print('PRIMIJENJENO (backup:',bk,'). Sada: python _claude\\rebuild_excels.py (ponavljaj dok PREOSTALO ne bude 0)')
    else:
        print('Nista nije mijenjano. Pregledaj izvjestaj, zatim pokreni s --apply.')

if __name__=='__main__': main()

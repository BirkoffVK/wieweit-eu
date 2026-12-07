# Primjena izmjena (izmjene/<g>.txt) na _izvoz/<g>.tsv → <g>.tsv (uvijek iz izvoza, može se ponavljati)
# Sintaksa izmjena (jedno pitanje počinje s Q):
#   Q <frage>
#   kratko <prefiks>         hr nazivi „<prefiks> X“ dobivaju alias „X“ (npr. Nacionalni park)
#   fq <tekst>               novi hr tekst pitanja
#   fg <tekst>               nove hr granice
#   = <s> <naziv> [| a;b]    hr naziv (i dodatni hr aliasi); vrijedi i za odgovore bez hr prijevoda
#   al <s> | a;b             dodaj hr aliase
#   - <s> [s …] : razlog     isključi u hr-HR (aktiv = false, šifra ostaje)
#   QX <frage> : razlog      pitanje se ne kopira u hr-HR (npr. K1 ne pokriva Hrvatsku)
# Automatski: ako je hr naziv = de naziv (vlastito ime), de aliasi koji su samo kraći oblik imena (riječi ⊆ riječi imena,
#   St. = Sankt) prepisuju se u hr; ostali de aliasi (njemački egzonimi) ne – bez miješanja jezika.
import sys,re,unicodedata
sys.stdout.reconfigure(encoding='utf-8')
D='C:/B_U_26/wieweit-eu/B_App/content/klassifikation/hr-HR'

def fold(s):
    t=s.lower().replace('ß','ss').replace('đ','d')
    t=unicodedata.normalize('NFD',t); t=''.join(c for c in t if not unicodedata.combining(c))
    t=re.sub(r"[-–—_/.,;:!?'\"„“”‚‘’«»()\[\]{}&*]",' ',t)
    return [('sankt' if w in('st','s') else w) for w in t.split()]

def auto_alias(name,al):
    nw=fold(name); out=[]
    for a in [x for x in al.split('|') if x]:
        aw=fold(a)
        if ''.join(aw)==''.join(nw): continue          # isti zapis nakon normalizacije (umlaut, kvačice)
        if aw and set(aw)<=set(nw): out.append(a)
    return out

def run(g):
    L=[l.split('\t') for l in open(f'{D}/_izvoz/{g}.tsv',encoding='utf-8').read().splitlines()[1:]]
    order=[]; Q={}
    for p in L:
        if p[0]=='#': order.append(p[1]); Q[p[1]]={'h':p,'r':{}}; continue
        de,deal,hr=p[3],p[4],p[6]
        hral=[a for a in p[7].split('|') if a]
        r={'code':p[1],'aktiv':p[2],'de':de,'deal':deal,'hr':hr,'al':hral,'ae':[],'nap':[]}
        Q[p[0]]['r'][p[1][-3:]]=r
    try: ed=open(f'{D}/izmjene/{g}.txt',encoding='utf-8').read().splitlines()
    except FileNotFoundError: ed=[]
    cur=None
    for l in ed:
        l=l.rstrip()
        if not l.strip() or l.startswith('//'): continue
        if l.startswith('QX '):
            c,_,why=l[3:].partition(':'); c=c.strip(); assert c in Q,c; Q[c]['x']=why.strip(); continue
        if l.startswith('Q '): cur=l[2:].strip(); assert cur in Q,cur; continue
        R=Q[cur]['r']
        if l.startswith('kratko '): Q[cur]['kratko']=l[7:].strip(); continue
        if l.startswith('fq '): Q[cur]['fq']=l[3:].strip(); continue
        if l.startswith('fg '): Q[cur]['fg']=l[3:].strip(); continue
        m=re.match(r'^=\s+(\d{3})\s+([^|]+?)\s*(?:\|\s*(.*))?$',l)
        if m:
            r=R[m.group(1)]; old=r['hr']; r['hr']=m.group(2)
            r['al']=[a for a in r['al'] if fold(a)!=fold(r['hr'])]
            if m.group(3):
                for a in m.group(3).split(';'):
                    a=a.strip()
                    if a and a not in r['al']: r['al'].append(a)
            r['ae'].append('naziv' if old else 'prijevod'); r['nap'].append(f'staro={old}' if old else ''); continue
        m=re.match(r'^al\s+(\d{3})\s*\|\s*(.*)$',l)
        if m:
            r=R[m.group(1)]
            for a in m.group(2).split(';'):
                a=a.strip()
                if a and a not in r['al']: r['al'].append(a)
            r['ae'].append('alias'); continue
        if l.startswith('- '):
            sx,_,why=l[2:].partition(':')
            for s in sx.split(): R[s]['aktiv']='0'; R[s]['ae'].append('iskljuceno'); R[s]['nap'].append(why.strip())
            continue
        raise SystemExit(f'{g}: nepoznat redak: {l}')
    for c in order:
        for r in Q[c]['r'].values():
            # kratko <prefiks>: „Nacionalni park Krka“ dobiva alias „Krka“
            pre=Q[c].get('kratko')
            if pre and r['hr'].startswith(pre+' '):
                k=r['hr'][len(pre)+1:]
                if k not in r['al']: r['al'].append(k); r['ae'].append('kratko')
            # veliko početno slovo kao u popisu (de imenice): „red vožnje“ → „Red vožnje“; iPhone, eBay ostaju
            if r['hr'] and r['de'][:1].isupper() and r['hr'][:1].islower(): r['hr']=r['hr'][0].upper()+r['hr'][1:]
            if r['hr'] and r['hr']==r['de']:
                add=[a for a in auto_alias(r['de'],r['deal']) if a not in r['al']]
                if add: r['al']+=add; r['ae'].append('auto_alias')
    # dupli unutar pitanja: isti kostur (bez kvačica i nastavaka) naziva ili aliasa kod dva aktivna odgovora
    E=re.compile(r'^(.{3,}?)(ovima|evima|ama|ima|ovi|evi|ova|eva|om|em|og|oj|a|e|i|o|u)$')
    def key(x):
        k=''.join(fold(x)).replace('ije','e').replace('je','e'); k=re.sub(r'(.)+',r'',k)
        m=E.match(k); return m.group(1) if m else k
    dup=[]
    for c in order:
        if 'x' in Q[c]: continue
        seen={}
        for s,r in Q[c]['r'].items():
            if r['aktiv']!='1' or not r['hr']: continue
            for x in [r['hr']]+r['al']:
                k=key(x)
                if k in seen and seen[k]!=s: dup.append(f'{c} {seen[k]}/{s} „{x}“')
                else: seen[k]=s
    for d in dup: print('  DUPLI',d)
    miss=0
    with open(f'{D}/{g}.tsv','w',encoding='utf-8',newline='\n') as f:
        f.write('frage_code\tantwort_code\taktiv\tde\thr\thr_aliase\taenderung\tnapomena\n')
        for c in order:
            h=Q[c]['h']; f.write('\t'.join(['#',c,h[2],Q[c].get('fq',h[3]),Q[c].get('fg',h[5]),('NE_KOPIRATI: '+Q[c]['x']) if 'x' in Q[c] else ''])+'\n')
            if 'x' in Q[c]: continue
            for s,r in Q[c]['r'].items():
                if r['aktiv']=='1' and not r['hr']: miss+=1
                f.write('\t'.join([c,r['code'],r['aktiv'],r['de'],r['hr'],'|'.join(r['al']),'+'.join(r['ae']) or 'bestand','; '.join(x for x in r['nap'] if x)])+'\n')
    return miss

for g in sys.argv[1:]:
    m=run(g); print(g,'ok' if not m else f'BEZ hr naziva: {m}')

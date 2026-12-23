import la,re,json,sys
SA=json.load(open('final/la_saetze.json',encoding='utf-8')); FR=json.load(open('final/la_fragen.json',encoding='utf-8'))
AKK={'W-01-0545-S1','W-02-0220-S2','W-03-0050-S1','W-04-0684-S1','W-05-0485-S2','W-09-0007-S2','W-09-0016-S2','W-09-0141-S1','F-W-03-0050-1'}
RUCNO={
'W-02-0068-S2':('Hamaxostichus Berolinensis saepe {moratur}.',None),
'W-03-0050-S1':('Ultimum hamaxostichum adhuc {assequi} volumus.',None),
'W-04-0022-S2':('Hamaxostichus {proximus} Berolinum versus quinque minutis adveniet.',['esuriens','sitiens','uxoratus']),
'W-04-0031-S2':('Hamaxostichus {velox} unam tantum horam requirit.',['esuriens','sitiens','uxoratus']),
'W-04-0171-S1':('Hamaxostichus {tardus} est, tres horas requirit.',['esuriens','sitiens','uxoratus']),
'W-04-0191-S1':('Est hamaxostichus {directus} Monachium versus.',['satur','mortuus','annuus']),
'W-04-0424-S1':('Hamaxostichus hodie valde {lentus} est.',['planus','maturus','caecus']),
'W-04-0762-S1':('Hamaxostichus, proh dolor, Hamburgum {retardatus} advenit.',['arduus','venenatus','liquidus']),
'W-05-0485-S2':('{Horrore} percussus vidit hamaxostichum iam profectum esse.',None),
'W-08-0286-S2':('Reus {affirmationem} suam apud custodes publicos postea mutavit.',None),
'W-05-0416-S2':('Post influentiam {odoratum} per complures hebdomadas amisit.',None),
'W-05-0435-S2':('{Diagnosis}: influentia cum febri alta.',None),
'F-W-05-0435-1':('Medicus tibi dicit: Influentia laboras.',None),
'F-W-05-0436-1':('Febris et tussis influentiam indicant.',None),
'W-04-0770-S1':('Vultus eius mihi statim {familiaris} visus est.',None),
'W-04-0770-S2':('Illi duo necessitudinem valde {familiarem} inter se habent.',None),
'W-05-0126-S1':('Hodie nihil {cupiditatis} habeo in cinematographeum eundi.',None),
'W-05-0126-S2':('Habesne aliquid {cupiditatis} glaciem dulcem edendi?',None)}
def vel(m,n): return n[:1].upper()+n[1:] if m.group(0)[:1].isupper() else n
def t(i,s):
    f={'tramen':'hamaxostichum' if i in AKK else 'hamaxostichus','tramine':'hamaxosticho','traminis':'hamaxostichi','traminum':'hamaxostichorum','laophorum':'laophorium','laophoro':'laophorio','cafea':'coffea','cafeam':'coffeam','cafeae':'coffeae','umbrella':'umbella','umbrellam':'umbellam'}
    if not i.startswith(('W-07-0321','W-09-0180','F-W-07-0321','W-04-0326','F-W-04-0326')): f.update(vigiles='custodes publici',vigilibus='custodibus publicis')
    # rijeci u praznini ne diramo osim pravopisa
    return re.sub(r'\w+',lambda m: vel(m,f[m.group(0).lower()]) if m.group(0).lower() in f else m.group(0),s)
D={'libidine':'cupiditate','libidinem':'cupiditatem','libidinis':'cupiditatis','libido':'cupiditas'}
D2={'umbrellam':'umbellam','cafea':'coffea','cafeam':'coffeam','cafeae':'coffeae'}
R=[]
for x in SA:
    i=x['satz_id']; s=x['satz']; a=[dict(y) for y in x['ablenker']]
    n,r=RUCNO.get(i,(None,None)); n=n or t(i,s)
    for j,y in enumerate(a):
        if r: y['form']=r[j]
        lo=y['form'].lower()
        if y['kod']=='W-05-0126': y['form']=D[lo]
        elif lo in D2: y['form']=D2[lo]
    if n!=s or a!=x['ablenker']: R.append(f"S\t{i}\t{n}\t"+'|'.join(y['kod']+':'+y['form'] for y in a))
for x in FR:
    i=x['frage_id']; n=RUCNO.get(i,(None,))[0] or t(i,x['text'])
    if n!=x['text']: R.append(f"F\t{i}\t{n}")
open('ispravci_SF.tsv','a',encoding='utf-8').write('\n'.join(R)+'\n'); print(len(R),'redaka')

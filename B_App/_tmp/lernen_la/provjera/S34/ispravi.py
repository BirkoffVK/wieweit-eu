import re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
D=Path(__file__).resolve().parents[2]
R=r'''
0002-S2|Politia iam in {loco} casus adest.
0010-S2|Ratio apud {argentariam} gratis constat.
0042-S1|{Vacatio} mea die Lunae incipit.
0051-1|In tabula geographica supra est. Si e Germania spectas, ibi Dania est.
0052-1|In tabula geographica infra est. Si e Germania spectas, ibi Italia est.
0053-1|Ibi sol mane surgit. Si e Germania spectas, ibi Polonia est.
0054-1|Ibi sol vespere abit. Si e Germania spectas, ibi Francogallia est.
0059-S1||pedem>peditem
0059-S2||pede>pedite
0067-S1|In litore in {sole} calenti iacemus.
0068-S1|{Luna} plena hac nocte clare fulget.
0069-S1||pedem>peditem
0086-1|Super eum sedentes vehimur. Magnus est et celeriter currit.
0094-S1||ovem>ovis,carcerem>carcer
0095-S1|Da mihi, quaeso, {plagulam} albam ad scribendum.
0095-S2|Numerum telephonicum suum in vacua {plagula} chartae scribit.
0108-S1|Ad {limitem} politia syngraphos inspicit.
0115-S2|{Ferrivia} celeris est et singulis horis homines vehit.
0116-S1|{Linea} sexta usque ad stationem ducit.
0116-S2|{Linea} decima ad mediam urbem pervenies.
0116-1|Numerum habet, velut sextum, et currus eius cotidie per easdem vias vehuntur.
0129-1|Quattuor rotas habet, et ea homines ad laborem vehuntur.
0135-1|In ludo vel in discendo altius ascendis: est primus, secundus, tertius.
0151-S2|Taberna cafearia proxime post {angulum} sita est.
0153-1|Si rubrum lumen est, autocineta consistunt; si viride, procedunt.
0167-1|In stadio athletae per id in orbem festinant.
0175-1|Autocineta et homines per aquam ad insulam fert.
0181-S1||apis>ape,desertum>deserto
0189-S2|{Periegeten} per museum sequimur.
0190-S2|{Campus tentorius} multa balnea pluvia habet.
0195-1|Hamaxostichus non tempore, sed serius venit.
0221-S1|{Fons} huius nuntii magnam fidem habet.
0221-S2|Scriptor in commentario {fontem} non nominat.
0239-S2||aeronauta>gubernator aeroplani
0250-S2|In villa rustica ovis {agnum} peperit.
0295-S1|{Gubernator aeroplani} machinam tuto in terram deducit.
0295-S2|Vectores {gubernatori aeroplani} pro bono volatu gratias agunt.
0295-1|In priore parte machinae volantis sedet et eam per caelum regit.
0300-S2|In {capite} terrae multi homines habitant.
0304-1|Hamaxostichus, qui in magnis urbibus non per vias, sed per cuniculos it.
0309-S1|{Ferrivia suburbana} decimo quoque minuto homines vehit.
0311-S2|{Nexus} interretialis inde ab hesterno die non operatur.
0324-S2|In {centro commerciali} multae tabernae et cinematographeum sunt.
0331-S2|In omni {tempore anni} suus color et suum caelum est.
0335-S2||umbraculo>umbra
'''
C={}
for l in R.strip().splitlines():
    a=l.split('|'); C[a[0]]=(a[1],a[2] if len(a)>2 else '')
used=set()
for P in ('S34','S35','S36'):
    o=[];nc=0
    for l in (D/'izlaz'/f'{P}.tsv').read_text(encoding='utf-8').splitlines():
        if not l.strip(): continue
        a=l.split('\t'); b=list(a); k=a[1].split('W-07-')[1]
        if k in C:
            used.add(k); t,d=C[k]
            if t: b[2]=t
            for x in filter(None,d.split(',')):
                u,v=x.split('>'); n=re.sub(r'(?i):'+re.escape(u)+r'(?=\||$)',':'+v,b[3]); assert n!=b[3],(k,x); b[3]=n
        if b[0]=='S':
            up=re.search(r'\{(.)',b[2])[1].isupper()
            b[3]='|'.join(c+':'+(f[0].upper() if up else f[0].lower())+f[1:] for c,f in (x.split(':',1) for x in b[3].split('|')))
        if b!=a:
            o.append('\t'.join(b)); nc+= k not in C
    (D/'ispravci_S'/f'{P}.tsv').write_text(''.join(x+'\n' for x in o),encoding='utf-8',newline='\n'); print(P,len(o),'samo veliko slovo:',nc)
print('neiskoristeno',set(C)-used)

exec(open('C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la/provjera/S13/view.py',encoding='utf-8').read().split('for i in (')[0])
R={};P={}
for i in ('S13','S14','S15'):
    for l in tsv(D/'izlaz'/f'{i}.tsv'): R[l[1]]=list(l);P[l[1]]=i
ch={}
def s(id,t):
    ch[id]=1;R[id][2]=t
def d(id,*reps):      # (stari broj, novi broj, oblik)
    ch[id]=1;a=[y.split(':',1) for y in R[id][3].split('|')]
    for o,n,f in reps:
        m=[x for x in a if x[0]==f'W-03-{o:04d}']
        assert len(m)==1,(id,o,a); assert not any(x[0]==f'W-03-{n:04d}' and n!=o for x in a),(id,n,a)
        m[0][0]=f'W-03-{n:04d}';m[0][1]=f
    R[id][3]='|'.join(':'.join(x) for x in a)
S=lambda n,k:f'W-03-{n:04d}-S{k}'
FF=lambda n:f'F-W-03-{n:04d}-1'
# S13
d(S(15,1),(238,123,'progredi'));d(S(15,2),(238,120,'hereditate accipit'))
s(S(17,1),'Pecuniam residuam, si vis, {retinere} potes.')
s(S(29,1),'Adhuc {deliberare} debet, quod munus suscipiat.')
s(FF(45),'Ad stationem veheris et amicum tecum domum ducis.')
s(S(50,2),'Illa laophorium vix {assecuta est}.')
d(S(78,1),(80,120,'hereditate accepit'),(54,95,'exegit'))
s(S(78,2),'Propter aestum pneumaticum {dirumpi} potest.');d(S(78,2),(54,95,'exigere'))
s(S(86,1),'Ille in partibus societatum regulariter {pecuniam locat}.')
s(S(86,2),'Parentes mei quoque mense in fundis pecuniariis {pecuniam locant}.')
d(S(90,2),(126,78,'dirumpi'),(127,120,'hereditate accipere'))
d(S(96,2),(126,78,'dirumpi'))
d(S(102,1),(10,120,'hereditate accepit'));d(S(102,2),(34,120,'hereditate accipient'))
d(S(105,1),(22,102,'ad irritum cecidimus'),(396,78,'dirupti sumus'));d(S(105,2),(22,102,'ad irritum cadere'),(396,78,'dirumpi'))
d(S(114,1),(126,102,'ad irritum cecidit'));d(S(114,2),(126,78,'dirumpi'))
# S14
d(S(149,1),(247,241,'remunerata est'))
s(FF(175),'Argentariae nummos Europaeos das et pro iis pecuniam alterius terrae accipis.')
s(FF(181),'Praefectus dicit: Hae sunt regulae. Ad omnes pertinent.')
s(S(186,1),'Novam televisionem cum foramine electrico {connexuit}.');d(S(186,1),(187,158,'alsit'))
s(S(186,2),'Impressorium cum computatro adhuc {connectere} debeo.');d(S(186,2),(187,158,'algere'))
s(FF(196),'Multum veheris, et postremo nihil benzini restat.')
s(S(212,1),'Nunc in eo est, ut adiutores sellas in aula {ponant}.')
s(S(213,1),'In locum bulbi electrici fracti novum {substituit}.')
s(S(213,2),'Societas in locum machinarum veterum novas {substituit}.')
C=lambda id,f:d(id,(187,158,f))   # condere (spremiti, sagraditi) bilo bi i tocno
for id,f in [(S(139,1),'alget'),(S(140,1),'alsit'),(S(145,1),'algent'),(S(145,2),'algere'),(S(154,1),'alsit'),(S(154,2),'alsit'),(S(156,1),'alsit'),(S(156,2),'algebit'),(S(168,1),'algeat'),(S(172,1),'alget'),(S(172,2),'alget'),(S(182,1),'alsimus'),(S(184,1),'alserunt'),(S(184,2),'algerent'),(S(185,1),'alserunt'),(S(185,2),'algere'),(S(189,1),'alsit'),(S(196,1),'alsimus'),(S(196,2),'alget'),(S(212,1),'algeant'),(S(212,2),'algere'),(S(213,1),'alsit'),(S(214,1),'algeat'),(S(214,2),'algere'),(S(216,1),'alget'),(S(219,1),'alsit'),(S(219,2),'alsit'),(S(220,2),'alget'),(S(223,1),'alsit'),(S(223,2),'algere'),(S(225,1),'alget'),(S(229,2),'alget'),(S(230,1),'alsit'),(S(231,1),'alsit'),(S(231,2),'algere'),(S(228,1),'alsit')]: C(id,f)
d(S(229,1),(187,161,'exauctorantur'))
d(S(228,1),(247,161,'exauctoravit'));d(S(228,2),(196,158,'algere'),(247,161,'exauctorare'))
d(S(146,2),(247,158,'alserunt'))
d(S(193,1),(188,158,'alsit'));d(S(193,2),(188,158,'algent'))
d(S(198,1),(196,247,'retardavit'));d(S(198,2),(196,247,'retardare'))
d(S(207,2),(396,196,'consumere'));d(S(208,1),(396,196,'consumpsit'))
# S15
d(S(235,1),(187,357,'fibulavit'));d(S(235,2),(187,315,'curvari'))
d(S(237,1),(191,252,'serpserunt'));d(S(237,2),(191,252,'serpere'))
d(S(239,2),(187,357,'fibulat'),(188,315,'curvat'))
s(FF(240),'Nimis celeriter autocinetum agis. Vigiles dicunt: Pecuniam solvere debes.')
d(S(243,1),(187,357,'fibulavit'),(188,315,'curvavit'));d(S(243,2),(187,357,'fibulatae sunt'),(188,315,'curvatae sunt'))
d(S(247,1),(187,357,'fibulavit'))
s(FF(247),'Signum sistendi vides et iam minus celeriter autocinetum agis.')
d(S(248,1),(247,357,'fibulavit'))
s(FF(249),'In schola singulis hebdomadibus plura discis et melior evadis.')
d(S(250,1),(187,357,'fibulaverunt'));d(S(250,2),(187,357,'fibulare'))
s(S(257,2),'Scriptum ad conventum superiorem {pertinebit}.')
s(FF(257),'Quaestio tibi ponitur. De te agitur.')
d(S(260,1),(292,339,'rixatur'));d(S(260,2),(238,339,'rixari'))
s(S(269,1),'In locum multorum operariorum mox novae machinae {substituentur}.');d(S(269,1),(313,313,'congelabuntur'),(274,274,'pendentur'),(321,321,'ventilabuntur'))
s(S(269,2),'In macello automata in locum eorum, qui pecuniam accipiunt, paulatim {substitui} debent.');d(S(269,2),(315,315,'curvari'),(311,311,'refrigerari'),(274,274,'pendi'))
s(S(279,1),'In foro nummulario partes societatum {mercari} vult.')
s(S(279,2),'Societas posthac caffeam Brasiliensem {mercari} vult.')
s(FF(279),'Partes societatum emit et vendit. Sic nummos lucratur.')
s(S(287,2),'Iamne parentes telephono {nactus es}?')
d(S(331,1),(349,328,'carior fieri'));d(S(331,2),(349,329,'vilior fieri'))
for i in ('S13','S14','S15'):
    r=['\t'.join(R[k]) for k in R if k in ch and P[k]==i]
    (D/'ispravci_S'/f'{i}.tsv').write_text(''.join(x+'\n' for x in r),encoding='utf-8',newline='\n'); print(i,len(r))

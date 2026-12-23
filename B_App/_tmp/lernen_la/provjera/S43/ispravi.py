import sys
sys.path.insert(0,'C:/B_U_26/wieweit-eu/B_App/_tmp/lernen_la')
import la
N={'S43':'''F 08-0437-1|In ea folia colliguntur. Anulos habet et in pluteo stat.
S 08-0443-S2|Olim in omni vestibulo {index telephonicus} magni ponderis iacebat.
S 08-0446-S2|Cum nova machina typographica crassum {enchiridion} datur.
S 08-0448-S2|In {quaestionario} sunt viginti interrogationes, quibus quaeritur, quam contenti simus.
S 08-0450-S1|Per {schedulam solutionis} electricitatem apud argentariam solvere possum.|navigatrum|tonstrinam|domum editoriam
S 08-0474-S2|In {indice mandatorum} supra ad sinistram bullam ad imprimendum invenies.
S 08-0478-S2|Beneficio {navigationis} deversorium statim invenimus.
S 08-0479-S2|{Codex} programmatis valde longus et implicatus est.
S 08-0495-S2|Cras {advocatam} de pacto meo conveniam.
S 08-0500-S2|Quidam {purgator} scalas in aedificio lavat.
F 08-0519-1|In eo scripta sunt, quae in magna taberna comparare vis.
F 08-0526-1|Eum amico das, ut tibi pecuniam mittere possit.
F 08-0539-1|Amici in computatro breves nuntios inter se celeriter scribunt.''',
'S44':'''F 09-0005-1|Id machina vel telephono facis; imago hominis aut loci est.
S 09-0039-S1|Custodes publici {publico} casum nuntiaverunt.|armis|partibus|defensioni
S 09-0042-S1|{Habitus animi} eius bonus eum in rebus difficilibus adiuvat.
S 09-0042-S2|{Habitum animi} eius apertum erga alienas culturas admiror.
S 09-0051-S2|Pugil {pugnam} in tertia parte certaminis vicit.
S 09-0053-S2|Multi vici {traditionem} suam festis hilaribus servant.
F 09-0056-1|Praeses eam habet. Ipse dicit, quid omnes facere debeant.
S 09-0075-S2|Exercitus prima luce {oppugnationem} incepit.
S 09-0080-S2|Iudicium heri {rationem agendi} omisit.
S 09-0088-S2|Familia magnas in vita eorum {partes} agit.|tempestates|arma|W-09-0121:regiones
F 09-0092-1|Musici modos edunt et multi homines adsunt et audiunt.
F 09-0100-1|Multi intersunt. Optimus praemium accipit.
S 09-0101-S1|Caterva nunc primum {certamen principale} vicit.
F 09-0103-1|Homines, qui idem studium habent, exempli gratia pediludium, in eo coniunguntur.
S 09-0111-S1|{Propositum} meum maximum est medicam fieri.
F 09-0113-1|Die Saturni in cauponam constituimus; ibi inter nos videbimus.''',
'S45':'''F 09-0125-1|In ludis id accipis, si bene ludis; tria pro victoria dantur.
S 09-0127-S1|Illa magnum {studium} musicae antiquae ostendit.
S 09-0135-S1|Prima {hora scholaris} hora octava incipit.
S 09-0141-S1|{Puncto temporis} ante discessum tramen assecutus est.
S 09-0163-S1|Parentes mei cras {diem anniversarium} cena celebrabunt.
S 09-0163-S2|In {die anniversario} rerum conversionis magna celebratio fuit.
F 09-0163-1|Olim matrimonium iniistis; hodie iterum gaudetis.
S 09-0169-S2|Urbs omnem {civem feminam} ad contionem invitavit.
S 09-0176-S2|In choro nostro natu minima {socia} sum.|poema|officium|retis violatio
S 09-0181-S1|{Reclamatio} in foro sine ulla vi habita est.
S 09-0182-S2|Multi homines in {rerum conversione} ante plus quam ducentos annos mortui sunt.
S 09-0183-S1|Hungarica {minor pars} in terra proprias scholas habet.
S 09-0184-S1|Lingua magna pars {identitatis} nostrae est.
S 09-0184-S2|Multi migrantes {identitatem} suam quaerunt.
S 09-0201-S1|Croatia inde ab anno 2013 socia {unionis} Europaeae est.
S 09-0204-S1|{Dux exercitus} militibus suis, ut oppugnarent, imperavit.
S 09-0206-S1|Schola in omni urbe magni momenti {institutio} est.
S 09-0207-S1|Nosocomium publicum {institutum} urbis est.
S 09-0207-S2|In hoc {instituto} senes curantur.
S 09-0212-S1|{Flagitium} praefecti urbis multos menses diurnarios occupavit.
S 09-0215-S2|{Commissio} nemini obnoxia casum investigat.
S 09-0231-S2|Argentaria de {fraude} chartarum furtivarum monet.
S 09-0232-S1|Custodes publici in autocineto periculosum {medicamentum stupefactivum} invenerunt.
S 09-0233-S2|Nimis celeriter vehi leve {delictum} est.
S 09-0235-S1|Omnia {bona} sua pauperibus donavit.
S 09-0235-S2|Familia magna {bona} possidet.
S 09-0236-S1|Frater meus {iurisconsultus} in argentaria est.'''}
old={}
for p in N:
    for l in la.tsv(la.D/'izlaz'/f'{p}.tsv'): old[l[1]]=(p,l)
w=la.rijeci()
out={p:[] for p in N}
for q in N.values():
    for z in q.splitlines():
        h,*r=z.split('|'); t,i=h.split(' ')
        i=('F-W-' if t=='F' else 'W-')+i
        p,l=old[i]
        if t=='F': n=['F',i,r[0]]
        else:
            a=[y.split(':',1) for y in l[3].split('|')]
            if len(r)>1: a=[f.split(':') if ':' in f else [c[0],f] for c,f in zip(a,r[1:])]
            # recapitalise sentence-initial distractors
            up=r[0].startswith('{')
            for c in a: 
                if not (w[c[0]][1][0].isupper()): c[1]=(c[1][0].upper() if up else c[1][0].lower())+c[1][1:]
            n=['S',i,r[0],'|'.join(':'.join(c) for c in a)]
        out[p].append(n); print(p,' | '.join(n))
for p,x in out.items(): (la.D/'ispravci_S'/f'{p}.tsv').write_text(''.join('\t'.join(n)+'\n' for n in x),encoding='utf-8',newline='\n')

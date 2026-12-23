import sys;sys.path.insert(0,'.')
import la
w=la.rijeci()
# id | nova recenica ili - | stari>novi:oblik ; ... ili =kod:oblik,... (sva tri)
T={'S22':('04','''
0577-S1|-|0600>0604:verecunda
0586-S2|-|0596>0604:verecundus
0601-S1|Puer {maestus} erat, quod canis eius mortuus erat.|
0601-S2|-|0575>0594:surda
0604-S1|-|0577>0591:aestuosa
0604-S2|Tam {verecundus} est, ut eam alloqui non audeat.|
0597-S1|-|0575>0641:crispus
0606-S1|-|0582>0574:Quadratum;0585>0585:Frixum;0576>0576:Tepidum
0606-S2|-|0577>0574:quadratus
0609-S2|-|0577>0572:vadosus
0612-S1|-|0575>0574:quadrata
0612-S2|-|0572>0572:Vadosum;0574>0574:Quadratum;0576>0576:Tepidum
0614-S1|-|0576>0576:Tepidum;0580>0580:Deliciosum;0586>0586:Congelatum
0619-S1|-|0580>0580:Deliciosum;0576>0576:Tepidum;0572>0572:Vadosum
0619-S2|-|0594>0641:crispus;0577>0572:vadosus
0620-S2|-|0575>0574:quadrati
0621-S1|-|0575>0574:quadrata
0623-S2|-|0577>0574:quadratus
0626-S2|-|0784>0802:spatialis
0629-S1|-|0575>0641:crispa
0630-S1|-|0576>0641:crispus
0631-S2|-|0577>0641:crispum
0633-S1|Non est {promptus} ad regulas mutandas.|
0633-S2|Esne {promptus} ad nos in migratione adiuvandos?|
0637-S2|Amicae suae {sponsus} est.|0668>0574:quadratus
0639-S1|Duodeviginti annos natus homo {maiorennis} fit.|
0649-S2|-|0577>0640:calvus
0656-S2|In mensa fasciculus florum {vernus} cum tulipis stat.|
0658-S2|-|0800>0800:Academicus;0801>0801:Industrialis;0802>0802:Spatialis
0685-S1|-|0694>0689:natalicio
F0621|Multum discit et inter condiscipulas optima esse vult.
'''),'S23':('04','''
0702-S2|-|0747>0696:ferreas
0704-S1|-|0747>0692:vitreum
0704-S2|-|0747>0796:liquida
0706-S1|-|0796>0692:vitreus
0706-S2|-|0696>0762:retardatus
0707-S1|-|0747>0692:vitreum
0707-S2|-|0696>0796:liquidus
0708-S1|-|0317>0461:ligneus;0324>0692:vitreus
0708-S2|-|0317>0461:ligneum;0324>0692:vitreum
0710-S2|-|0747>0692:vitreus
0711-S1|-|0047>0461:ligneus
0711-S2|-|0047>0461:lignea
0713-S1|-|0747>0758:mixtus
0713-S2|-|0747>0758:mixta
0715-S1|-|0747>0692:vitrea
0715-S2|Frustum placentae {clandestinum} sumpsit, nullo vidente.|
0716-S1|Status {praesens} regionis valde anceps est.|
0717-S1|-|0696>0758:mixtum
0718-S1|-|0747>0692:vitrea
0726-S1|Fore ut cras ningat {parum verisimile} est.|
0726-S2|-|0747>0696:ferrea
0731-S2|Ad colloquium de munere imprimis {comptus} videri voluit.|
0733-S1|-|0747>0696:ferreum
0733-S2|-|0747>0737:venenatus;0796>0692:vitreus
0734-S1|-|0796>0692:vitrea
0735-S2|-|0747>0692:vitrea
0739-S1|-|0747>0692:vitreum
0744-S1|-|0747>0696:ferreum;0796>0692:vitreum
0744-S2|-|0747>0692:vitrea
0745-S1|-|0747>0692:vitreum;0796>0696:ferreum
0755-S1|-|0747>0696:ferreum
0756-S1|-|0747>0692:vitream;0796>0696:ferream
0757-S1|-|0696>0697:Acuminatus
0764-S2|-|0747>0692:vitreus
0766-S2|-|0747>0692:vitreum
0769-S1|-|0747>0692:vitrea
0769-S2|-|0747>0692:vitreum
0770-S2|-|0747>0697:acuminatam
0774-S2|Illa {tenax} est et ne post multas quidem clades desistit.|
0776-S1|-|0737>0697:acuminatus
0776-S2|-|0796>0692:vitrea
0778-S2|-|0747>0692:Vitreum
0782-S1|-|0747>0692:vitreum
0783-S1|-|0796>0692:vitreum
0783-S2|-|0747>0692:vitrea;0796>0696:ferrea
0785-S1|-|0747>0692:vitrea;0796>0696:ferrea
0785-S2|-|0747>0692:vitreum;0796>0696:ferreum
0792-S2|-|0747>0692:vitreis
0793-S1|-|0747>0692:vitrea;0796>0696:ferrea;0737>0690:lapidea
0795-S1|-|0796>0697:acuminatum
0797-S1|-|0747>0692:vitrea
0798-S2|-|0796>0697:acuminate
0799-S1|In ordine {infinito} ante arcam nummariam stetimus.|
0799-S2|Pellicula taedium movebat et {infinita} videbatur.|0747>0692:vitrea
F0758|Lactuca, cucumis et lycopersica in una patina coniuncta sunt.
F0761|Talia instrumenta sunt computatra et telephona gestabilia.
F0767|Nullae tesserae iam supersunt; nullam iam accipies.
'''),'S24':('05','''
0004-S2|{Infans} noster iam in scholam it.|0049>0050:Nasus;0022>0055:Digitus
0007-S1|{Familia} mea in oppido maritimo habitat.|=0053:Lingua,0062:Vox,0011:Manus
0010-S2|In illo {amicum} habeo; iam a schola inter nos novimus.|
0013-S2|{Oculo} sinistro male video.|=0048:Capillo,0055:Digito,0114:Pupo
0014-S1|In autoraeda una tantum {persona} sedet.|0050>0049:auris
0017-S1|{Filius} meus sex annos natus est.|0054>0057:Venter
0017-S2|{Filius} noster ad scholam it.|=0050:Nasus,0055:Digitus,0057:Venter
0018-S1|{Filia} nostra clavichordio canit.|=0011:Manus,0053:Lingua,0062:Vox
0018-S2|{Filia} eorum tantum tres annos nata est.|=0011:Manus,0053:Lingua,0062:Vox
0019-S1|{Frater} meus maior natu Vindobonae studet.|0051>0057:Venter
0020-S1|{Soror} mea parva in hortum infantium it.|0050>0062:Vox
0026-S2|{Crus} sinistrum mihi dolet.|0114>0239:Pharmacopolium
0027-S1|{Puella} in domo proxima decem annos nata est.|=0053:Lingua,0049:Auris,0062:Vox
0033-S1|-|=0168:pensio,0053:lingua,0092:societas
0036-S1|Hodie {fortuna} mihi favit: laophorium adhuc assecutus sum.|
0039-S1|Optima {amica} mea Berolini habitat, nomine Ana.|0050>0062:vox;0243>0011:manus
0042-S1|{Avia} mea octoginta annos nata est.|=0053:Lingua,0062:Vox,0011:Manus
0043-S1|{Avus} meus olim magister fuit.|=0055:Digitus,0052:Dens,0057:Venter
0077-S2|Maximum {optatum} meum est iter in Italiam facere.|=0060:os,0184:osculum,0084:mendacium
0078-S1|Post laborem tantum paulum {quietis} requiro.|
0079-S2|Vir bona {anima} est et alios semper adiuvat.|=0168:pensione,0071:sectione chirurgica,0147:regia filia
0091-S2|Meus {grex amicorum} saepe una in cinema it.|=0064:dolor,0102:somnus,0080:risus
0104-S1|Multum curae {speciei} tribuit.|=0061:cerebro,0100:pari,0096:membro
F0085|Qui iis abundat, validus est et sarcinas graves portat.
''')}
for p,(n,t) in T.items():
    iz={l[1]:l for l in la.tsv(la.D/'izlaz'/f'{p}.tsv')}; o=[]
    for r in t.strip().splitlines():
        if r[0]=='F':
            a,b=r.split('|'); i=f'F-W-{n}-{a[1:]}-1'; assert i in iz,i
            o.append(f'F\t{i}\t{b}'); continue
        a,s,d=r.split('|'); i=f'W-{n}-{a}'; l=iz[i]
        s=l[2] if s=='-' else s
        ds=[x.split(':',1) for x in l[3].split('|')]
        if d.startswith('='): ds=[[f'W-{n}-'+x.split(':')[0],x.split(':')[1]] for x in d[1:].split(',')]
        elif d:
            for x in d.split(';'):
                u,v=x.split('>'); c,f=v.split(':'); k=[j for j,y in enumerate(ds) if y[0][5:]==u]; assert len(k)==1,(i,u)
                ds[k[0]]=[f'W-{n}-{c}',f]
        assert len({c for c,_ in ds})==3,(i,ds)
        for c,f in ds:
            if f[:3].lower()!=w[c][1][:3].lower(): print('?',i,c,w[c][1],f)
        o.append(f"S\t{i}\t{s}\t"+'|'.join(':'.join(x) for x in ds))
    (la.D/'ispravci_S'/f'{p}.tsv').write_text('\n'.join(o)+'\n',encoding='utf-8',newline='\n')
    print(p,len(o),sum(x[0]=='F' for x in o))

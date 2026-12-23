import sys
sys.stdout.reconfigure(encoding='utf-8')
C=dict(curvus='229',densus='267',nubilus='324',electricus='458',pluvius='325',caecus='328',maturus='322',amarus='320',pallidus='313',financiarius='449',iuridicus='448',callidus='468',aerius='457',musicus='441',marinus='454',umidus='467',nudus='469',gravida='497',ratus='472',salsus='317',ligneus='461',quadratus='',congelatus='')
import re
txt=''.join(open(f'ulaz/{p}.txt',encoding='utf-8').read() for p in('S19','S20','S21'))
for l in ('quadratus','congelatus'): C[l]=re.search(r'W-(\d\d-\d{4}) de:\S+ LATIN:'+l,txt).group(1)
code=lambda l:'W-'+(C[l] if '-' in C[l] else '04-0'+C[l])
# id | nova recenica ili '' | stari oblik=lema:novi oblik ...
E='''S19
0255-S1||carus=curvus:curvus
0255-S2||caro=curvus:curvo
0266-S2|Vetus pars urbis speciem {singularem} praebet.|curvum=curvus:curvam;technicum=*:technicam
0280-S1||gelidum=densus:densum
0327-S1|Tam {ebrius} erat, ut raedam agere non posset.|
0330-S1||rusticus=nubilus:nubilus
0336-S2|Propter exitum valde {spe deceptus} sum.|
0343-S1||rusticus=nubilus:nubilus
S20
0347-S1||
0350-S1||salsus=ligneus:ligneus
0350-S2||salsa=electricus:electrica
0352-S1||planum=electricus:electricum;amarum=pluvius:pluvium
0354-S1||planum=pluvius:pluvium;maturum=electricus:electricum
0355-S2||grato=caecus:caeco
0356-S2||rustica=pluvius:pluvia
0357-S2||rusticus=pluvius:pluvius
0359-S2||rustica=pluvius:pluvia
0361-S1||rusticus=pluvius:pluvius
0366-S1||rusticus=pluvius:pluvius
0369-S2||rusticum=pluvius:pluvium
0372-S1||salsus=electricus:electricus
0373-S1||rusticum=electricus:electricum
0374-S1||rusticus=pluvius:pluvius
0374-S2|Medicam {expertam} medicatrinae nostrae quaerimus.|rusticam=pluvius:pluviam
0375-S1||planum=electricus:electricum;rusticum=pluvius:pluvium
0375-S2||rusticus=pluvius:pluvius
0376-S2||rusticus=pluvius:pluvius
0377-S1||rustica=pluvius:pluvia
0377-S2||rusticus=pluvius:pluvius
0379-S1||rusticus=pluvius:pluvius
0380-S1||rusticus=pluvius:pluvius
0383-S1||rusticus=pluvius:pluvius
0383-S2||rusticam=pluvius:pluviam
0387-S1||rusticus=pluvius:pluvius
0390-S1||carus=pluvius:pluvius
0390-S2||carus=pluvius:pluvius
0393-S1||centralem=pluvius:pluvium;planum=amarus:amarum;rusticum=maturus:maturum
0394-S1||Rustici=pluvius:Pluvii
0396-S1||planum=pluvius:pluvium
0396-S2||planum=pluvius:pluvium
0398-S1||centralis=electricus:electricus;rusticus=pluvius:pluvius
0398-S2||rustica=pluvius:pluvia
0402-S1||planam=amarus:amaram;rusticam=caecus:caecam
0402-S2||plana=caecus:caeca
0403-S2||rusticum=pluvius:pluvium
0408-S1|Silentium {nocturnum} urbis miratus sum.|
0413-S1||rusticus=pluvius:pluvius
0414-S2||caecus=pluvius:pluvius
0415-S2|Ex mercede {praesenti} nihil reservare possum.|
0419-S1||planum=caecus:caecum
0419-S2||planum=pluvius:pluvium
0432-S2||planae=pallidus:pallidae
0433-S1||regionali=financiarius:financiario
0433-S2|Chorus carmen vetus {populare} canit.|regionale=financiarius:financiarium
0434-S1||amaros=caecus:caecos
0436-S2||regionalis=iuridicus:iuridica
0437-S1|Hoc anno progressus mei {scholares} meliores sunt.|
0442-S2||nuda=iuridicus:iuridica
0444-S1|Rationem {vitalem} salubrem suscepit.|
0446-S1|Non bene valet: difficultates {sanitarias} habet.|
0447-S1||religiosam=aerius:aeriam
0448-S1||Christiana=aerius:aeria
0448-S2||religiosa=musicus:musica
0449-S1||artificiosae=marinus:marinae
0449-S2||Christianum=marinus:marinum
0450-S2||elegantibus=nudus:nudis;callidis=umidus:umidis
0455-S1||artificiosis=callidus:callidis
0457-S1||viario=musicus:musico
0457-S2||viarius=musicus:musicus
S21
0484-S1|Horologium centum nummis Europaeis {dignum} est.|
0485-S1|Conclave {amoenum} cum candelis et lectulo habemus.|
F0485|Lectulus, candelae, potio calida: domi te esse putas.
0502-S2|Res illa in tempore futuro {distanti} posita est.|nuda=nudus:nudo;gravida=gravida:gravido;rata=ratus:rato
0513-S1|Quaeso, reservationem litteris {scriptis} confirma.|salsum=salsus:salsis;nubilum=nubilus:nubilis;ligneum=ligneus:ligneis
0526-S2|Consilium {individuale} vobis damus, quod vobis solis aptum est.|
0536-S2|Duas res {simultaneas} facere non possum: coquere et telephono loqui.|
0537-S2|Est amicus meus {sic dictus}, sed numquam adiuvat.|distans=nudus:nudus
0566-S1||cruda=congelatus:congelata
0569-S2||ambitiosa=quadratus:quadrata
'''
out={};p=None
for l in E.splitlines():
    if re.fullmatch(r'S\d\d',l):
        p=l;out[p]=[];iz={x.split('\t')[1]:x.split('\t') for x in open(f'izlaz/{p}.tsv',encoding='utf-8').read().splitlines() if x.strip()};continue
    if l[0]=='F':
        i,s=l.split('|');out[p].append(['F',f'F-W-04-{i[1:]}-1',s]);assert out[p][-1][1] in iz;continue
    i,s,sw=l.split('|')
    if not s and not sw: continue
    r=iz['W-04-'+i][:4];r[2]=s or r[2];a=[x.split(':',1) for x in r[3].split('|')]
    for q in filter(None,sw.split(';')):
        o,n=q.split('=');le,f=n.split(':');k=[x for x in a if x[1]==o];assert len(k)==1,(i,o,a)
        if le!='*':k[0][0]=code(le)
        k[0][1]=f
    assert len({x[0] for x in a})==3,(i,a)
    r[3]='|'.join(':'.join(x) for x in a);out[p].append(r)
for p,r in out.items():
    open(f'ispravci_S/{p}.tsv','w',encoding='utf-8',newline='\n').write(''.join('\t'.join(x)+'\n' for x in r));print(p,len(r))
for l,k in C.items():
    m=re.search('### '+code(l)+r' .*\nLATIN: ([^|]+)',txt);print(l,code(l),m.group(1) if m else re.search(code(l)+r' de:\S+ LATIN:(\S+)',txt).group(1),end='; ')

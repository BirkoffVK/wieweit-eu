P={'S49':r'''
F 0105 Post casum non iam vigilat. Eam amisit.
F 0116 Quot metra via a sinistra ad dextram habeat.
F 0120 Eam metris quadratis metimur, exempli gratia in habitatione.
D 0161-S1 0164=0167:debiliter
D 0161-S2 0164=0167:debiliter
F 0161 Sine clamore et sine timore: infans ___ dormit.
S 0163-S1 Licetne mihi te {breviter} per telephonum appellare?
F 0164 Longe supra terram: aeroplanum ___ volat.
D 0165-S2 0169=0167:debiliter
D 0168-S2 0165=0167:debiliter 0166=0292:retro
S 0172-S1 Theam libenter bibo, {praesertim} hieme.
S 0172-S2 Ius bene sapit, {praesertim} cum pane recenti.
F 0172 Magis quam alias: hic friget, ___ hieme.
D 0175-S1 0174=0290:confuse
D 0176-S1 0289=0184:in directo 0291=0290:confuse
D 0176-S2 0291=0240:invicem
D 0177-S2 0289=0290:confuse 0242=0184:in directo
D 0179-S2 0176=0184:in directo
D 0180-S1 0292=0290:confuse 0289=0185:perfecte
D 0182-S2 0242=0184:in directo
D 0183-S1 0289=0290:confuse
D 0185-S2 0242=0184:in directo
D 0190-S1 0277=0277:occasione
D 0190-S2 0277=0277:occasio
''','S50':r'''
D 0199-S2 0277=0277:occasionem
D 0201-S2 0277=0277:occasionem
S 0207-S2 Nihil refert, quae sit pensorum {successio}.
D 0207-S2 0244=0246:coniectura 0214=0275:perturbatio
F 0213 Quot metra domus ab humo usque ad summum habeat.
F 0216 "Umbellam tecum porta!" Hoc amicus dicit, ut te adiuvet.
D 0218-S1 0277=0196:magnum districtum
D 0218-S2 0277=0277:occasio
S 0219-S1 Medici saepe {hanc locutionem} adhibent.
D 0219-S1 0199=0199:hoc lucrum 0248=0248:hoc superfluum 0245=0245:hanc offensionem
S 0219-S2 {Qua locutione} in hac re utimur?
D 0219-S2 0215=0215:quo intervallo 0199=0199:quo lucro 0196=0196:quo districtu
F 0219 Plura verba, quae coniuncta sunt, exempli gratia "bene sapiat".
D 0221-S1 0277=0277:occasionem
D 0229-S1 0261=0208:proportio
D 0237-S1 0289=0176:profunde
D 0238-S1 0289=0290:confuse
D 0239-S2 0289=0177:firmiter
S 0240-S2 Saepius {invicem} loqui debemus.
D 0240-S2 0176=0177:firmiter
D 0242-S2 0291=0290:confuse
D 0243-S2 0289=0177:firmiter
D 0245-S1 0277=0277:occasionem
D 0248-S1 0277=0277:occasio
D 0248-S2 0277=0277:occasionem
D 0250-S1 0043=0208:magna proportio
D 0250-S2 0254=0244:ingens figura
D 0258-S1 0277=0277:occasionem
D 0258-S2 0277=0277:occasionem
D 0259-S1 0277=0277:occasio
D 0260-S1 0277=0277:occasionem
S 0261-S2 {Hoc principium} omnibus valet.
D 0261-S2 0272=0272:hoc chaos 0269=0269:hic sonus 0273=0273:haec falsa interpretatio
S 0265-S1 Inter eum et fratrem {discrepantia} est: ipse quietus est, frater non est.
D 0265-S1 0221=0253:exitus 0248=0248:superfluum 0196=0196:districtus
S 0266-S1 Portarii {permutatio} omnes obstupefecit.
S 0273-S1 Tu me non recte intellexisti: {falsa interpretatio} est.
D 0273-S1 0261=0208:proportio
S 0275-S2 Propter {perturbationem} hamaxostichi non currunt.
S 0277-S1 Ille {hac occasione} vestem sollemnem induit.
D 0277-S1 0215=0265:hac discrepantia 0248=0248:hoc superfluo 0280=0280:hac sectione
S 0277-S2 Sollicitudinis {nullam occasionem} habemus.
D 0280-S1 0277=0277:primam occasionem
D 0288-S2 0176=0240:invicem
D 0289-S2 0291=0242:maxime
D 0291-S1 0289=0290:confuse
D 0292-S1 0291=0240:invicem
D 0292-S2 0291=0242:maxime
D 0293-S1 0181=0240:invicem
'''}
import re
for p,t in P.items():
    o={}
    for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
        l=l.rstrip('\n').split('\t'); o[l[1]]=l
    ch={}
    for x in t.strip().splitlines():
        k,i,r=x.split(' ',2)
        id=f'F-W-10-{i}-1' if k=='F' else f'W-10-{i}'
        l=ch.setdefault(id,o[id])
        if k in 'FS': l[2]=r
        else:
            a=l[3].split('|')
            for m in re.findall(r'(\d{4})=(\d{4}:.*?)(?= \d{4}=|$)',r):
                j=[n for n,y in enumerate(a) if y.startswith('W-10-'+m[0]+':')]
                if len(j)!=1: print('??',id,m,l[3]); continue
                a[j[0]]='W-10-'+m[1]
            if len({y.split(':')[0] for y in a})<3: print('dup',id,a)
            l[3]='|'.join(a)
    open(f'ispravci_S/{p}.tsv','w',encoding='utf-8',newline='\n').write(''.join('\t'.join(v)+'\n' for k,v in o.items() if k in ch))
    print(p,len(ch))

import sys
sys.stdout.reconfigure(encoding='utf-8')
# id | sentence or '' (keep) | distractors 'code:form ...' or '' (keep)
T='''
1
0007-S1||0010:quid 0056:nihil 0038:quem
0007-S2||0010:quid 0038:quem 0057:aliquem
0030-S1||0094:quamquam 0087:quam 0243:verum
0030-S2||0094:quamquam 0087:quam 0243:verum
0031-S1|Hoc {vero} plane manifestum est, nonne ita est?|0083:en 0080:demum 0086:ne_quidem
0031-S2||0083:en 0080:demum 0086:ne_quidem
0033-S2||0154:heri 0073:valde 0066:hic
0036-S2||0087:quam 0029:aut 0095:vel_potius
0037-S1|Scisne {quinam} currus publicus Vindobonam eat?|
0047-S1||0039:meo 0046:suo 0275:quo
0047-S2||0046:suum 0039:meum 0275:quem
0048-S1|Puto {hanc} mensam, quae hic est, novam esse.|
0051-S1|{Omnem} pecuniam meam amisi, nihil mihi restat.|
0051-S2||0055:aliquid 0056:nihil 0058:neminem
0057-S1|Ut puto, {aliquis} ianuam pulsat.|0056:nihil 0059:unusquisque 0060:multi
0057-S2|Video {aliquem} procul: is mihi signum dat.|
0059-S1|Ut puto, {unusquisque} hoc iam scit.|0055:aliquid 0056:nihil 0060:multi
0059-S2||0055:aliquid 0056:nihil 0060:multi
0060-S1|In foro {multi} homines sunt.|
0060-S2|{Multos} amicos habeo.|0058:Neminem 0057:Aliquem 0055:Aliquid
0066-S2||0035:Quando 0069:Ubi 0154:Heri
0071-S1|Scisne {quantum} pretium huius rei sit?|
0072-S1|Caelum hodie {sic} splendet!|
0078-S1||0080:Demum 0086:Ne_quidem 0031:Vero
0078-S2||0086:ne_quidem 0083:en 0006:ita
0089-S1||0093:simul_ac 0087:quam @3
0091-S1||0087:quam 0029:aut 0095:vel_potius
0091-S2||0087:quam 0029:aut 0095:vel_potius
0092-S1||0085:Neque 0029:Aut 0087:Quam
0092-S2||0095:vel_potius 0029:aut 0087:quam
0093-S2||0087:quam 0095:vel_potius 0029:aut
0094-S2||0095:vel_potius 0029:aut 0087:quam
0096-S1||0261:vix 0035:quando 0154:heri
0096-S2||0035:quando 0154:heri 0070:cur
0099-S1||0268:initio 0262:haudquaquam 0035:quando
0100-S1||0154:heri 0069:ubi 0261:vix
0100-S2||0262:haudquaquam 0035:quando 0183:nunc_temporis
0115-S1||0099:namque 0035:quando 0154:heri
0115-S2||0069:ubi 0099:namque 0154:heri
0117-S1||0079:potissimum 0086:ne_quidem 0083:en
0123-S2||0139:propter 0133:circum 0131:inter
0124-S1||0136:contra 0139:propter 0131:inter
0124-S2||0136:Contra 0139:Propter 0131:Inter
F0071-1|Vocabulum interrogandi: ___ est pretium panis? – Duo nummi.
F0111-1|Omnes hoc statim vident: ille ___ fessus est.
F0113-1|Estne hoc ___ ita? – Ita, res sic se habet.
2
0129-S1||0022:cum 0025:ex 0023:ab
0129-S2||0022:cum 0025:ex 0023:ab
0131-S2||0022:cum 0025:ex 0023:ab
0133-S1||0123:per 0137:praeter 0131:inter
0133-S2||0131:inter 0137:praeter 0123:per
0135-S2||0022:Cum 0025:Ex 0023:Ab
0137-S1||0149:extra 0124:trans 0127:infra
0137-S2||0149:Extra 0124:Trans 0127:Infra
0140-S1||0025:Ex 0023:Ab 0022:Cum
0140-S2||0025:Ex 0023:Ab 0022:Cum
0141-S1||0124:Trans 0120:Versus 0127:Infra
0143-S1||0025:Ex 0023:Ab 0022:Cum
0143-S2||0022:cum 0025:ex 0023:ab
0145-S1||0127:Infra 0120:Versus 0124:Trans
0147-S1||0131:inter 0137:praeter 0145:per
0147-S2||0131:Inter 0137:Praeter 0145:Per
0154-S1||0153:Cras 0035:Quando 0069:Ubi
0154-S2||0153:Cras 0035:Quando 0069:Ubi
0144-S1||0153:Cras 0035:Quando 0069:Ubi
0167-S1||0195:sinistrorsum 0270:a_tergo 0188:supra
0168-S2||0188:supra @2 @3
0172-S2||@1 @2 0188:supra
0179-S1||@1 0188:supra @3
0183-S1||0154:Heri @3 !gänzlich:Funditus
0183-S2||@1 0154:Heri @3
0186-S2|{Quo} vidulum ferre debeo?|!vorgestern:Nudius_tertius @2 @3
0188-S1|Habitatio mea {supra} est, in tertio tabulato.|
0188-S2|Feles {supra} in armario sedet.|
0194-S2|Librum tibi cras {retro} feram.|
0195-S1||0188:supra @2 @3
0217-S1|{Paene} totam placentam edimus.|0191:Intrinsecus 0193:Prorsum 0150:Foras
0240-S1||@1 @2 0188:Supra
0243-S2||0087:quam 0094:quamquam 0092:dum
0244-S2||0087:quam 0029:aut 0095:vel_potius
F0190-1|Contrarium vocabuli „supra“: qui in cella est, ___ est.
F0224-1|Plus opus non est: temporis ___ habemus.
3
0250-S1||@1 @2 0375:illic
0250-S2||@1 0375:illic @3
0259-S2|Species eius hodie prorsus {aliter} se habet.|
0262-S1||!demnächst:propediem @2 @3
0262-S2|Valde esurio, nam {haudquaquam} cibum sumpsi.|0256:hactenus !jährlich:quotannis !woanders:alibi
0265-S1||@1 @2 0237:Bene_vale
0267-S1||0306:Ex 0302:De 0127:Infra
0267-S2||0306:ex 0302:de 0127:infra
0279-S1||@1 @2 0235:nullum
0279-S2||@1 @2 0235:nulla
0289-S1|Salvete, domine Meier, {vobis} pro omnibus gratias ago.|
0291-S1||@1 @2 0336:Quaeso
0291-S2||@1 @2 0336:Quaeso
0293-S2|{Cui} est haec birota? Nomen mihi dic.|
0294-S1|Visne {aliquid} edere aut bibere?|
0294-S2|Tibi adhuc {aliquid} dicere debeo.|
0295-S1|Feliciter nihil deest: {omnia} bene se habent.|
0297-S2||@1 @2 0294:aliqua
0299-S1|Heri {quidam} ex amicis meis telephonavit.|0300:plerique !paar:aliquot 0298:pauci
0299-S2|Iamne {quidam} ex eis tibi obviam venit?|0300:plerique !paar:aliquot 0298:pauci
0300-S1|{Plerosque} nummos meos in cibum impendo, pauci mihi restant.|0296:Ambos 0235:Nullos 0298:Paucos
0300-S2|{Plerique} homines in Europa in urbibus habitant, pauci ruri.|0296:Ambo 0235:Nulli 0298:Pauci
0302-S1||!entlang:secundum @2 @3
0302-S2||@1 @2 0252:iuxta
0315-S1||0319:num 0321:antequam @3
0317-S2||0319:num !entweder:vel 0316:attamen
0321-S1||0319:num 0087:quam !entweder:vel
0321-S2||0319:num 0087:quam !entweder:vel
0322-S2|In lecto maneo, {donec} lucescat.|
0323-S1||0087:Quam @2 @3
0323-S2||0087:quam @2 @3
0326-S1|Estne tibi {amplius} aliquid opus?|
0328-S1||0335:Sane @2 @3
0328-S2||0335:Sane @2 @3
0329-S2|Non esuris? – {Immo}, valde esurio.|
0335-S1||@1 @2 0328:minime
0335-S2||@1 @2 0328:minime
0337-S2|Hora octava conveniemus, nonne ita est? – {Recte}, tum te videbo.|0371:Pro_dolor @2 @3
0338-S2|{Eia}, age, iam sero est!|
0343-S2||@1 @2 0453:perquam
0347-S1|Ut {supra} dictum est, officium clausum est.|
0363-S1||0336:Quaeso @2 @3
0369-S1||@1 @2 0351:peractum
0369-S2||@1 @2 0351:peractum
0370-S1|{Omnino} urbs perpulchra est.|
0370-S2|Cibus hic {omnino} optimus est.|
0373-S1|Facies duorum fratrum {pariter} formatae sunt.|
0374-S1||@1 0086:Ne_quidem @3
0374-S2||@1 0086:Ne_quidem 0080:Demum
0375-S1|Aspice, {illic} est!|
0375-S2|{Illic} laophorium venit, propera!|@1 0336:Quaeso 0374:Numquid
0377-S1||0319:num @2 0087:quam
0377-S2||0319:num @2 0087:quam
0378-S1||0087:Quam @2 @3
0378-S2||0319:num 0087:quam @3
0379-S2||@1 0328:minime @3
F0258-1|Procul auditur: non summisse, sed ___ loquitur.
F0260-1|Uterque unum metrum et dimidium altus est: ___ alti sunt.
F0373-1|Gemini nihil inter se differunt: facies eorum ___ formatae sunt.
'''
import re
base={};p=None;out={}
al=''.join(open(f'ulaz/S0{i}.txt',encoding='utf-8').read() for i in(1,2,3))
def code(de):
    s=set(re.findall(r'(W-\d\d-\d{4}) de:'+re.escape(de)+r' LATIN',al,re.I)); 
    if len(s)!=1: print('?',de,s)
    return sorted(s)[0]
for l in T.strip().split('\n'):
    if l in '123':
        p=f'S0{l}'; out[p]=[]; base={r[1]:r for r in (x.rstrip('\n').split('\t') for x in open(f'izlaz/{p}.tsv',encoding='utf-8')) if len(r)>2}; continue
    if l[0]=='F':
        a,b=l.split('|'); i='F-W-01-'+a[1:]; assert i in base,i; out[p].append(['F',i,b]); continue
    a,s,d=l.split('|'); r=list(base['W-01-'+a]); old=r[3].split('|')
    if s: r[2]=s
    if d:
        n=[]
        for x in d.split():
            if x[0]=='@': n.append(old[int(x[1])-1]); continue
            c,f=x.split(':'); f=f.replace('_',' ')
            n.append((code(c[1:]) if c[0]=='!' else 'W-01-'+c)+':'+f)
        assert len(n)==3,(a,n); r[3]='|'.join(n)
    if r==base['W-01-'+a]: print('same',a)
    g=re.search(r'\{(.+?)\}',r[2])[1]
    for x in r[3].split('|'):
        if x.split(':')[1][0].isupper()!=g[0].isupper(): print('case',a,g,x)
    out[p].append(r)
for p,o in out.items():
    open(f'ispravci_S/{p}.tsv','w',encoding='utf-8',newline='\n').write(''.join('\t'.join(r)+'\n' for r in o)); print(p,len(o))

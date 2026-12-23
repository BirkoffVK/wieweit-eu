import sys,re
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R)); import la
C={}
for k,l in la.rijeci().items(): C.setdefault(l[1].lower(),[]).append(k)
A={'quantum':'quantus','quanta':'quantus','quantam':'quantus','ullam':'ullus','ullum':'ullus','quemquam':'quisquam','tantus':'tantus','lavor':'lavari','claudo':'claudere','claudit':'claudere','habito':'habitare','nonnullum':'nonnulli','tanta':'tantus','tantas':'tantus','inter se':'inter se'}
P={}
P['S04']='''0382-S1|{Utique} venire volui.|
0382-S2|Cinematographeum {utique} iam clausum est.|
0385-S1||in antecessum;quamdudum;passim
0387-S1|{Solum} ille veritatem novit.|
0387-S2|{Solum} illa viam sciebat.|
F0387|___ ille id scit, nemo alius.
0388-S1|Ille semper ad tempus venit: {neutiquam} sero veniet.|saltem;numquid;illic
0388-S2|Hoc magni momenti est: {neutiquam} id oblivisci debes.|saltem;quin etiam;illic
0398-S2||deorsum per;supra;non obstante
0401-S1|Iter Vindobonam {nudius tertius} confecit.|
0404-S1||perquam;peractum;sinistrorsum
0404-S2||sinistrorsum;peractum;retrorsum
0407-S2||perquam;peractum;sinistrorsum
0408-S1||peractum;sinistrorsum;illuc
0408-S2||peractum;sinistrorsum;illuc
0409-S1||peractum;funditus;illuc
0409-S2||peractum;funditus;illuc
0410-S1||peractum;funditus;perquam
0410-S2||peractum;funditus;illuc
0411-S1||passim;nimis parum;circum
0412-S1||circum;perquam;nimis parum
0412-S2||circum;perquam;nimis parum
0417-S1||perquam;illuc;funditus
0417-S2||perquam;illuc;funditus
0420-S1||quotannis;funditus;circum
0422-S2||in antecessum;hinc;retrorsum
0424-S1||funditus;similiter;perquam
0431-S1||in antecessum;nimis parum;perquam
0431-S2||in antecessum;nimis parum;perquam
0432-S2||in aeternum;perquam;quamdudum
0435-S1||funditus;circum;in summa
0435-S2||funditus;circum;in summa
0436-S1||funditus;peractum;illuc
0436-S2||funditus;peractum;illuc
0437-S1||procul hinc;peractum;perquam
0440-S1||perquam;peractum;in vicinia
0442-S1||perquam;peractum;funditus
0442-S2||perquam;peractum;funditus
0445-S1||funditus;circum;in summa
0445-S2||funditus;circum;in summa
0448-S1||perquam;peractum;funditus
0449-S1||serio;summisse;perquam
0450-S2||peractum;procul hinc;perquam
0453-S1||circum;peractum;illuc
0453-S2||circum;peractum;illuc
0457-S1||quantam;ullam;inter se
0457-S2||quantum;quisquam;inter se
0458-S1||quantus;ullus;inter se
0458-S2||quantum;ullum;inter se
0459-S1||quanta;tanta;inter se
0459-S2||inter se;tantas;quantas
0463-S1||quemquam;quantum;nonnullum
0463-S2||quisquam;quantum;nonnullum
0464-S2||inter se;nullius;quanta
0466-S2||vale;gratias ago;bene vale
0480-S1||huc;funditus;perquam
0480-S2||retrorsum;funditus;perquam
0483-S1||retrorsum;illuc;peractum
0483-S2||retrorsum;illuc;peractum
0491-S1||perquam;illuc;huc
0492-S1||de;in singulos;ex adverso
0495-S1||ita ut;ex quo;quamdiu
0495-S2||quamdiu;ita ut;necnon
0496-S1||in singulos;de;ex adverso
0497-S2||ex adverso;de;in singulos
0498-S2||et;ita ut;necnon'''
P['S05']='''0505-S2|Domum mutare volumus: dicisne {contra}?|
0511-S1|Ego {utique} iam abire volebam.|
0511-S2|Tempestas {utique} mala est, mane igitur hic.|
0512-S2|{Equidem} mediocriter me habeo, non male.|
F0520|Omni tempore, nulla exceptione. Exemplum: bonus erat heri, est hodie, erit cras.
0525-S2||funditus;peractum;huc
F0532|Domi non es, sed nondum in schola. Inter domum et scholam ambulas aut veheris.
0535-S2|Multi liberi in arbore sedebant, {subter} stabat filius sororis meae.|
0538-S1||unde;ex quo;de quo
0538-S2||quousque;ex quo;de quo
0539-S1||unde;de quo;ex quo
0539-S2||unde;ex quo;de quo
0540-S1|{Qua re} epistulam scribis, stilo an calamo?|
0540-S2|{Qua re} maculam delere possum, aqua an sapone?|
0541-S1|{Qua de re} heri tam diu locuti estis, de pila an de musica?|
0541-S2|{Qua de re} omnes ridetis, de me an de fabula?|
0542-S1||unde;de quo;ex quo
0542-S2||unde;ex quo;de quo
0543-S1||ad quid;qua de re;quorsum
0543-S2||ad quid;quorsum;de quo
0544-S1||unde;quorsum;ex quo
0544-S2||unde;quorsum;ex quo
0545-S1|{Quid} tam diu exspectas, tramen an laophorium?|
0545-S2|{Quid} est id, in quo vas ponere debeo?|quorsum;quamobrem;quousque
F0551|Credo, sed pro certo nescio. Ille hodie venit.
F0557|Non valde, sed plus quam paulum: cibus est ___ bonus.
0559-S2||quamdiu;ita ut;quo
0566-S1||invite;circumcirca;nullo ex loco
0570-S1||de;in singulos;ex adverso
0570-S2||de;in singulos;ex adverso
0575-S1|{Interdiu} in officina laboro, noctu dormio.|
0576-S2||undique;circumcirca;nullo ex loco
0582-S1||unde;ex quo;de quo
0582-S2||unde;de quo;ex quo
0585-S1||propius;memoriter;perinde
0585-S2||propius;memoriter;perinde
0586-S1||propius;memoriter;perinde
F0588|Multis abhinc annis, ut in fabulis narratur.
0594-S2||invite;paulisper;circumcirca
0596-S1|{Unde} tandem venis, Vindobona an Roma?|
0596-S2|Scisne, {unde} hic strepitus veniat, e via an ex horto?|
F0600|Pro certo nescio, qua ratione id fiat, sed perficiam.
0623-S1||quidquam;varia;nullius
0623-S2||quidquam;alicuius;nullius'''
P['S06']='''0014-S1||vendere;volare;habitare
0014-S2||vendere;volare;habitare
0028-S2|Illa vesperi quisquilias ad cistam {apportat}.|
0031-S1||claudit;volat;habitat
0031-S2||claudit;volat;praestolatur
0048-S1|Iter ex tempestate {pendere} potest.|
0048-S2|Quantum emamus, ex pretio {pendere} debet.|
F0048|Fortasse proficiscimur. Si pluit, non proficiscimur. Iter ex tempestate ___.
0070-S2|Post iurgium illa in officina non iam {apparere} volebat.|
0082-S2|In feriis quisque libere et beate {se habere} vult.|
0090-S2||claudo;lavor;habito
0102-S1||claudo;lavor;habito
0107-S2|{Speramus} fore ut cras sol luceat.|
F0123|Parentes eius semper "ita" dicunt: eum omnia agere ___.'''
A.update({'volat':'volare','habitat':'habitare','praestolatur':'praestolari','quantas':'quantus'})
for p,t in P.items():
    pre='W-02-' if p=='S06' else 'W-01-'
    T={d[1]:d for d in la.tsv(R/'izlaz'/f'{p}.tsv')}; kk=la.PS[p]; o=[]
    for l in t.split('\n'):
        a=l.split('|')
        if a[0][0]=='F':
            i='F-'+pre+a[0][1:]+'-1'; assert i in T,i; o.append(f'F\t{i}\t{a[1]}'); continue
        i=pre+a[0]; d=T[i]; s=a[1] or d[2]; dd=d[3]
        if a[2]:
            old={x.split(':',1)[1].lower():x.split(':',1)[0] for x in d[3].split('|')}; n=[]
            for f in a[2].split(';'):
                c=old.get(f)
                if not c:
                    q=C.get(A.get(f,f)); assert q,(i,f)
                    q=sorted(q,key=lambda k:(k not in kk,k[:4]!=pre[:4],k)); c=q[0]
                    if len(q)>1 or c not in kk: print(i,f,[(k,la.B[k]['vrsta']) for k in q][:4])
                n.append((c,f))
            dd='|'.join(f'{c}:{f[0].upper()+f[1:] if s[0]=="{" else f}' for c,f in n)
        o.append(f'S\t{i}\t{s}\t{dd}')
    (R/'ispravci_S'/f'{p}.tsv').write_text('\n'.join(o)+'\n',encoding='utf-8',newline='\n')
    print(p,len(o))

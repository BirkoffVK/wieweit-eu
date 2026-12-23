from pathlib import Path
C={
'S46':[
('W-09-0242-S1','Ultima pelliculae {scaena} valde tristis fuit.','W-09-0068:regula|W-09-0267:liga|W-09-0258:elegantia'),
('W-09-0245-S1','In nuptiis prima {saltatio} sponsorum est.','W-09-0251:fabula Romanensis|W-09-0267:liga|W-09-0270:clades'),
('W-09-0246-S1','Canisne {instrumento musico}, exempli gratia violina?',0),
('W-09-0271-S1','Sodalicium nostrum hoc anno {victor} evasit.',0),
('W-09-0282-S1',0,'W-09-0414:pugilatu|W-09-0416:pilamalleo|W-09-0277:manufollio'),
('W-09-0283-S1',0,'DELICTUM:Delictum|W-09-0255:Hereditas|W-09-0256:Designatio'),
('W-09-0317-S2','{Islamismus} religio est toto orbe diffusa, quam multi miliones hominum sequuntur.',0),
('W-09-0328-S1','Quota hora est? Dic mihi {horam diei}!',0),
('F-W-09-0328-1','Hoc rogas, cum scire vis, quod nunc tempus sit; respondetur, exempli gratia: Quinta.'),
('W-09-0339-S2','Quaeque terra {natio} est et longam historiam habet.',0),
('W-09-0350-S1','{Cognitio} apud tribunal in proximam hebdomadem dilata est.',0),
('W-09-0350-S2','Iudex {cognitionem} contra reum hora nona aperuit.',0)],
'S47':[
('W-09-0361-S1','{Argumentum} pelliculae ad annum millesimum nongentesimum vicesimum pertinet.',0),
('W-09-0361-S2','{Argumentum} libri animos tenet et exitus inopinatos habet.',0),
('W-09-0365-S1','{Opifex magister} tironi monstravit quomodo lignum recte secaretur.',0),
('W-09-0377-S2','Parochus {officium divinum} ad gratias pro frugibus agendas celebravit.',0),
('F-W-09-0380-1','Quarto decimo Februarii amantes alter alteri flores dant.'),
('W-09-0382-S1','In {bacchanalibus} pueri ut scurrae vestiuntur.',0),
('W-09-0430-S1','{Tesseram} iacimus et tria quadrata progredimur.',0),
('W-09-0454-S2',0,'W-09-0354:custodia|W-09-0378:aeternitate|W-09-0350:cognitione'),
('F-W-09-0455-1','Aliqui male tractantur, quia ab aliis diversi sunt; hoc iniustum est.'),
('W-09-0463-S2','Post {dimidium tempus} neutra turma adhuc punctum fecerat.',0)],
'S48':[
('W-10-0020-S2','Meae {res} iam in autoraeda sunt.','W-10-0067:excusationes|W-10-0006:interrogationes|W-10-0089:salutationes'),
('W-10-0035-S2','Hodie vesperi in theatro {frustum} fabulae Goethii spectabimus.',0),
('F-W-10-0037-1','Quae nunc circa te fiunt, exempli gratia: nec pecuniam nec munus habes.'),
('W-10-0040-S1','Quaeso, {passum} prorsum fac.',0),
('F-W-10-0040-1','Hoc facis, cum ambulans pedem ante pedem semel ponis.'),
('F-W-10-0064-1','Quid sibi verbum velit; in lexico scriptum est.')]}
import re
dl=re.search(r'(W-09-\d+) de:\S+ LATIN:delictum',Path('ulaz/S46.txt').read_text(encoding='utf-8'))[1]
for p,cc in C.items():
    d={l.split('\t')[1]:l.split('\t') for l in Path(f'izlaz/{p}.tsv').read_text(encoding='utf-8').splitlines() if l.strip()}
    o=[]
    for c in cc:
        x=d[c[0]][:]; print('-',*x[2:],sep=' ')
        if c[1]: x[2]=c[1]
        if len(c)>2 and c[2]: x[3]=c[2].replace('DELICTUM',dl)
        print('+',*x[2:]); o.append('\t'.join(x))
    Path(f'ispravci_S/{p}.tsv').write_text('\n'.join(o)+'\n',encoding='utf-8',newline='\n')

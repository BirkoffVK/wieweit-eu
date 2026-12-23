from pathlib import Path
# id: (sentence or None=keep, distractors or None=keep) / F: text
C={'S25':{
'F-W-05-0173-1':'Soror feminae quae me peperit.',
'W-05-0204-S2':('In sinistro {latere} cubabat neque dormire poterat.','W-05-0255:furore|W-05-0259:pudore|W-05-0210:nervo'),
'W-05-0228-S2':('Cadens levem {laesionem} in genu accepit.',None)},
'S26':{
'W-05-0235-S1':('{Vaccinum} recens nos contra influentiam bene tutatur.',None),
'W-05-0256-S1':('Propter fratrem {indignationem} graviter sensit.',None),
'F-W-05-0284-1':'Quomodo aliquis se gerat in schola aut apud hospites.',
'W-05-0287-S2':(None,'W-05-0406:carpo|W-05-0313:coniugibus|W-05-0306:vaccinatione'),
'W-05-0293-S2':('{Levamen} ei fuit quod hamaxostichus in tempore advenit.','W-05-0405:Coxa|W-05-0419:Ruga|W-05-0415:Supercilium'),
'W-05-0297-S1':('{Personalitatem} magni roboris et multum leporis habet.',None),
'F-W-05-0313-1':'Vir et uxor eius, ambo simul.',
'W-05-0345-S2':('{Originem} e Croatia se ducere gloriatur.',None)},
'S27':{
'W-05-0349-S1':('{Iuventus} vici singulis diebus Veneris ad lacum convenit.',None),
'F-W-05-0360-1':'Circiter tredecim aut quattuordecim annos natus puer paulatim adolescit et corpus eius mutatur.',
'W-05-0367-S2':('{Viduus} singulis diebus Solis flores in sepulcro uxoris ponit.',None),
'F-W-05-0378-1':'Puer quem germanus tuus genuit.',
'F-W-05-0379-1':'Puella quam germanus tuus genuit.',
'W-05-0386-S1':('Frater mariti mei mihi est {levir}.',None),
'W-05-0386-S2':('{Levir} cum marito meo, fratre suo, saepe pila ludit.',None),
'F-W-05-0386-1':'Frater mariti tui.',
'W-05-0387-S2':('{Glos} et maritus meus eosdem parentes habent.',None),
'F-W-05-0387-1':'Soror mariti tui.',
'W-05-0406-S1':(None,'W-05-0397:notitiam|W-05-0289:ingenium|W-05-0287:sui fiduciam'),
'W-05-0406-S2':(None,'W-05-0397:notitia|W-05-0347:memoria|W-05-0289:ingenium'),
'F-W-05-0418-1':'Medicus in bracchio sentit quam celeriter cor palpitet.',
'W-05-0421-S2':('Microscopio adhibito etiam minimi corporis {bacterium} cerni potest.',None)}}
for p,c in C.items():
    o=[]
    for l in Path(f'izlaz/{p}.tsv').read_text(encoding='utf-8').splitlines():
        a=l.split('\t')
        if len(a)>1 and a[1] in c:
            v=c.pop(a[1])
            if a[0]=='F': a[2]=v
            else:
                a[2]=v[0] or a[2]
                if v[1]: print(a[1],'old',a[3]); a[3]=v[1]
            o.append('\t'.join(a))
    assert not c,c
    Path(f'ispravci_S/{p}.tsv').write_text('\n'.join(o)+'\n',encoding='utf-8',newline='\n'); print(p,len(o))

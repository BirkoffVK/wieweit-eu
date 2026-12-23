import sys
# per row: (old, new) replacements inside the full row
R={'S31':{
'W-06-0240-S1':[('Cum pasta et pipere {embamma} apponitur','Cum pasta {embamma} acre apponitur')],
'W-06-0246-S2':[('} pono','} impono')],
'W-06-0251-S2':[('focum ponit','focum imponit')],
'W-06-0253-S2':[('Pone, quaeso','Impone, quaeso')],
'W-06-0255-S2':[('in eam ponimus','in eam imponimus')],
'F-W-06-0258-1':[('Sana vel insana esse potest','Salubria vel insalubria esse possunt')],
'W-06-0277-S1':[('Pone, quaeso, {operculum} in ollam','Impone, quaeso, {operculum} ollae')],
'F-W-06-0277-1':[('In ollam ponitur, ut claudatur','Ollae imponitur, ut ea claudatur')],
'W-06-0282-S1':[('Initio cenae in {missu} ius calidum erat','Primo {missu} ius calidum appositum est')],
'F-W-06-0290-1':[('rotas tendit.','rotas tenditur.')],
'W-06-0299-S1':[('clara voce initio epistulae {paragraphum}','clara voce primam epistulae {paragraphum}')],
'W-06-0299-S2':[('Post hunc','Post hanc')],
'F-W-06-0302-1':[('Quodque horum','Unumquidque horum')],
'F-W-06-0304-1':[('lac vel aqua metitur','lac vel aquam metimur')],
'W-06-0307-S1':[('vetera supellex','vetus supellex')],
'W-06-0314-S2':[('In culina tantum','In culina unum tantum')],
'W-06-0326-S1':[('} ponuntur','} imponuntur')],
'W-06-0340-S1':[('in machinam do','in machinam indo')],
'F-W-06-0340-1':[('In machinam datur','In machinam inditur')],
'F-W-06-0344-1':[('In id rosae cum aqua ponuntur','In eo rosae cum aqua ponuntur')],
},'S32':{
'W-06-0364-S2':[('ad parietem tabernaculi innititur','ad parietem casae stat')],
'W-06-0374-S1':[('E capsula {flammiferum} statim ardet','Nihil in capsula restat nisi {flammiferum}, et statim ardet')],
'F-W-06-0379-1':[('in faciem ponitur','faciei imponitur')],
'W-06-0439-S2':[('cum alio','cum allio')],
'F-W-06-0441-1':[('In cibum dantur, ut melius','Cibo adduntur, ut melius')],
'F-W-06-0442-1':[('in ius datur','iuri additur')],
'W-06-0445-S1':[('In acetaria solanorum','Acetariis solanorum'),('} do.','} addo.')],
'W-06-0455-S2':[('flavum pono','flavum conicio')],
'W-06-0457-S2':[('quaeso, adhuc','quaeso, etiam')],
'W-06-0471-S1':[('in libum posui','in libo posui')],
},'S33':{
'W-06-0490-S1':[('{mantele}','{manteli}')],
'F-W-06-0502-1':[('fuscus et crispus','fuscus et fragilis')],
'W-06-0510-S1':[('Post ludos corporis','Post exercitationem corporis')],
'F-W-06-0547-1':[('Parvum mobile iuxta lectum, in quo','Parva supellex iuxta lectum, in qua')],
'W-06-0551-S1':[('} pono','} impono')],
'W-06-0568-S2':[('oblita est','oblita reliquit')],
'W-06-0572-S1':[('oblitus est','oblitus reliquit')],
}}
for p,m in R.items():
    n=0
    with open(f'ispravci_S/{p}.tsv','w',encoding='utf-8',newline='\n') as o:
        for l in open(f'izlaz/{p}.tsv',encoding='utf-8'):
            l=l.rstrip('\r\n'); i=l.split('\t')[1]
            if i in m:
                for a,b in m[i]:
                    assert l.count(a)==1,(i,a,l); l=l.replace(a,b)
                o.write(l+'\n'); n+=1
    assert n==len(m); print(p,n)

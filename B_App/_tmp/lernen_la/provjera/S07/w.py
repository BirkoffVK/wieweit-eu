D={}
D['S07']='''F|F-W-02-0128-1|Avis alte in caelo est et ibi movetur.
S|W-02-0153-S2|Societas in regione novas occupationes {fingere} vult.|W-02-0403:sanare;W-02-0155:pulsare;W-02-0398:vestire
S|W-02-0155-S1|Cor eius propter perturbationem multo celerius {pulsare} debet.|=
S|W-02-0155-S2|Pugil adversarium pluries {pulsare} vult.|=
F|F-W-02-0155-1|Cor facit bum, bum, bum. Aut aliquem iterum atque iterum pugnis caedimus.
S|W-02-0156-S1|=|verberare>pulsare
S|W-02-0164-S2|=|verberabit>pulsabit
S|W-02-0167-S1|De errore {agi} videtur.|=
S|W-02-0175-S1|Heri valde fessus esse {videbatur}.|=
S|W-02-0175-S2|Imber mox venturus esse {videtur}.|=
F|F-W-02-0175-1|Caelum obscurum est. Imber mox venturus esse ___.
S|W-02-0186-S1|Cotidie in laophoro sedem {capit}.|=
S|W-02-0186-S2|Semper in ferrivia subterranea sedem {capimus}.|=
F|F-W-02-0186-1|Homo cotidie in laophoro sedem ___ aut mane cibum.
F|F-W-02-0190-1|Fenestram aperis. Aviculam, ut avolet, ___.'''
D['S08']='''S|W-02-0333-S1|=|W-02-0336:aderit>W-02-0237:dormiet
F|F-W-02-0336-1|Rogas: "Panis hic ___?" Quaeris num panem hoc loco invenire possis.'''
D['S09']='''S|W-02-0384-S1|Hodie vesperi, si vis, apud me {deverti} potes.|=
F|F-W-02-0413-1|Amicus te vocat. Apparatum manu capis et dicis: "Salve, Marcus adest!"
F|F-W-02-0417-1|Cotidie ais: Ave! cum aliquem vides.
S|W-02-0419-S1|Fratres et sorores de crepundiis continenter {altercantur}.|=
S|W-02-0430-S2|Ei {affirmare} volebat se nihil scire.|=
F|F-W-02-0482-1|Poculum vacuum erat. Nunc aqua ad marginem pervenit.
F|F-W-02-0489-1|Duo fila inter se nectit, tum instrumentum operatur.
S|W-02-0492-S2|Puer crepundia post lectulum {abscondit}.|=
S|W-02-0495-S1|=|W-02-0649:offendere>W-02-0625:commemorare
S|W-02-0498-S2|=|W-02-0693:servare>W-02-0642:paenitere'''
for p,t in D.items():
    z={l.split('\t')[1]:l.rstrip('\n').split('\t') for l in open(f'izlaz/{p}.tsv',encoding='utf-8')}
    o=[]
    for l in t.split('\n'):
        a=l.split('|'); x=z[a[1]][:]
        if a[2]!='=': x[2]=a[2]
        if a[0]=='S' and a[3]!='=':
            if '>' in a[3]:
                u,v=a[3].split('>'); assert u in x[3]; x[3]=x[3].replace(u,v)
            else: x[3]=a[3].replace(';','|')
        assert x!=z[a[1]],a
        o.append('\t'.join(x))
    open(f'ispravci_S/{p}.tsv','w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n')

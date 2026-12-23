import sys; sys.path.insert(0,'.')
import la
C={'S28':{
'W-05-0535-S1':'Medicus dicit me cotidie mane {pilulam} sumere debere.',
'W-05-0553-S2':'{Horis consultationis} cum unoquoque aegroto secreto loquitur.',
'W-05-0561-S1':'{Ira} plenus ianuam post se clausit.',
'W-05-0573-S2':'In colloquio {animum apertum} a socio magis desiderabat.',
},'S29':{
'W-06-0013-S1':'In tertio {tabulato} habitamus.',
'W-06-0013-S2':'Officina in primo {tabulato} est.',
'W-06-0016-S2':('Ad {mensam} sedeo et epistulam scribo.','W-06-0057:saccharum|W-06-0055:caseum|W-06-0053:piscem'),
'W-06-0018-S1':'Puer hora octava in {lectum} it.',
'W-06-0033-S2':('Die natali ab amicis {donum} accepi et valde gavisus sum.','W-06-0005:fenestram|W-06-0007:aedificium|W-06-0020:lucem'),
'W-06-0046-S1':'Infans {lac} tepidum bibit.',
'W-06-0067-S2':'{Prandium} edimus et deinde ambulamus.',
'W-06-0068-S1':('{Ientaculo} coffeam bibo et panem edo.','W-06-0005:Fenestra|W-06-0018:Lecto|W-06-0027:Cultro'),
'W-06-0069-S2':'{Cenam} edimus et deinde televisorium spectamus.',
'W-06-0101-S1':'Vinum in {cella} iacet.',
'W-06-0101-S2':'In {cella} frigus et tenebrae sunt.',
'F-W-06-0107-1':'Ibi est ianua, per quam e via in domum intramus. Scalis non egemus.',
},'S30':{
'F-W-06-0127-1':'Sub eo stamus, et aqua de alto venit.',
'W-06-0140-S1':'Ille gravem {saccum} solanorum tuberosorum in cellam portat.',
'F-W-06-0146-1':'Cum per montes ambulamus, in umeris a tergo eam portamus.',
'F-W-06-0161-1':'Liquor est in parva lagoena. In cutem aspergitur, ut naribus placeat.',
'W-06-0184-S1':'Hodie {lintea} lavare debeo.',
'W-06-0198-S1':'In Dalmatia {perna cruda} in aere siccatur.',
'W-06-0198-S2':'Ante cenam {pernam crudam} in segmentis tenuibus cum melone dederunt.',
'F-W-06-0201-1':'Albus est et a vacca venit. Super placentam vel in coffeam datur.',
'W-06-0207-S1':'Ad cenam {pastam} cum iure coquo.',
'W-06-0215-S2':'{Phaseoli} in horto ad altum palum crescunt.',
'F-W-06-0216-1':'In silva crescit et quasi pilleum habet. Nonnulli periculosi sunt.',
'W-06-0229-S2':'{Torta} cremorem lactis et fraga in summo habet.',
}}
w=la.rijeci()
for i,c in C.items():
    T={l[1]:l for l in la.tsv(la.D/'izlaz'/f'{i}.tsv')}; o=[]
    for k,v in c.items():
        l=T[k]; s,d=v if isinstance(v,tuple) else (v,l[3] if l[0]=='S' else None)
        if isinstance(v,str) and d and '{'==s[0]:
            d='|'.join(a+':'+b[0].upper()+b[1:] for a,b in (x.split(':') for x in d.split('|')))
        o.append('\t'.join([l[0],k,s]+([d] if d else [])))
        if d: print(o[-1],[w[x.split(':')[0]][1] for x in d.split('|')])
    (la.D/'ispravci_S'/f'{i}.tsv').write_text('\n'.join(o)+'\n',encoding='utf-8',newline='\n')

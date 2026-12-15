import json
R={}
def s(k,**kw):
    for j,v in kw.items(): R[f'{k}|{j}']=v if isinstance(v,list) else [v]
s('14.04.08_025',fi=['Frozen','Frozen – huurteinen seikkailu'],**{'is':['Frosinn','Frozen']})
for j in ('sv','nb','da','fi','is'): R[f'13.04.01_208|{j}']=['Ostern','Red Western']
s('24.03.08_576',sv=['Mickel Räv','Reineke Fuchs'],nb=['Mikkel Rev','Reinhart Rev'],da=['Mikkel Ræv','Reinike Ræv'],fi=['Repolainen','Reino Repolainen'],**{'is':['Refurinn Reinikki']})
s('14.02.07_325',sv=['överton','övertoner'])
json.dump(R,open('rucno.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(R))

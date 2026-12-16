import json
R=json.load(open('rezultati.json',encoding='utf-8'))
# glavna skupina po jeziku sadržaja (najviše odgovora)
po={}
for k,x in R.items():
    zg,j=k.split(':')
    if j not in po or x['n']>R[po[j]]['n']: po[j]=k
red=[]
for j,k in po.items():
    x=R[k]; v=max(x['vise'],1)
    red.append((x['vise_teilt']/v, j, k, x))
red.sort(reverse=True)
L=["# 92-01 Mjerenje razlikovne riječi (15. 12. 2026, samo čitanje)","",
 "Skripta `mjeri.py` → `rezultati.json` (sve skupine × jezik sadržaja; nazivi bez aliasa, aktivni odgovori). Riječ = niz slova/brojki, mala slova (bez skidanja dijakritike).",
 "Tablica: po jeziku sadržaja glavna skupina (najviše odgovora). Redoslijed = udio odgovora od više riječi koji dijele riječ s drugim odgovorom istog pitanja (najveća korist prva, O9).","",
 "| jezik | skupina | odgovora | više riječi | … dijele riječ | razlikovna ≥ 5 | samo 4 slova | bez razlikovne | najčešće kratke riječi | najčešći počeci |",
 "|---|---|---|---|---|---|---|---|---|---|"]
for t,j,k,x in red:
    v=max(x['vise'],1)
    kr=', '.join((x['kratke'] or [])[:12]); po_=', '.join((x['pocetci'] or [])[:8])
    L.append(f"| {j} | {k.split(':')[0]} | {x['n']} | {x['vise']} ({100*x['vise']/max(x['n'],1):.0f} %) | {x['vise_teilt']} ({100*t:.0f} %) | {x['r5']} | {x['r4']} | {x['bez']} | {kr} | {po_} |")
L+=["","Sve skupine izmjerene (es-PE, es-VE, fr-BE, ru-RU ponovljene 15. 12. uz `enable_nestloop = off` – nove skupine bez statistike).","",
    "Puni popisi (50 kratkih riječi, 20 početaka) po skupini i jeziku: `rezultati.json`."]
open('README.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
print('\n'.join(L[6:20]))

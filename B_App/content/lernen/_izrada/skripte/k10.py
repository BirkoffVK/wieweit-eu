import csv,sys,collections
D=sys.argv[1]
def rd(f):
    with open(f,encoding='utf-8') as h:
        return list(csv.DictReader(h,delimiter='\t'))
HR=rd(D+'/10_hr.tsv'); DE=rd(D+'/10_de.tsv')
hrd={r['nr']:r for r in HR}; ded={r['nr']:r for r in DE}
P="""1230|Glück,das,zadovoljstvo, radost (osjećaj)
1231|2825
1232|Traum,der
1233|Ort,der
1234|Ortschaft,die
1235|1081
1236|1088
1237|Gegenstand,der
1238|1084
1239|Frage,die
1240|Angelegenheit,die
1241|2822
1242|2823
1243|Einladung,die
1244|Anruf,der
1245|Gegend,die
1246|Recht,das
1247|2791
1248|1090
1249|1089
1250|1097
1251|2830|de:1094
1252|1092
1253|1091
1254|Sache,die
1255|1083
1256|1098
1257|2792
1258|1104
1259|2861
1260|1100
1261|2790
1262|1099
1263|Thema,das
1264|Lösung,die
1265|Erfolg,der
1266|2833
1267|Kreis,der
1268|Punkt,der
1269|Raum,der
1270|Stück,das
1271|1096
1272|1101|de:2781
1273|Zustand,der
1274|2854|de:2855
1275|1103
1276|1093
1277|Typ,der
1278|2865
1279|4284
1280|Sinn,der
1281|2808
1282|Interesse,das|hr:3209
1283|Bedürfnis,das
1284|2847
1285|2850|de:4269
1286|2820
1287|2811
1288|2868
1289|Prozess,der
1290|1102
1291|Kontrolle,die
1292|Macht,die
1293|2831
1294|Sprache,die
1295|2799
1296|ausgezeichnet,
1297|super,
3203|Unglück,das
3204|1079
3205|2849
3206|Grad,der
3207|Schlange,die
3208|Beruf,der
3210|Kurs,der
3211|Aktion,die
3212|Sonderangebot,das
3213|Zugang,der
3214|Ansatz,der
3215|Figur,die
3216|Glaube,der
3217|Vertrauen,das
3218|Seite,die
3219|Kreis,der
3220|Punkt,der
3221|Gedanke,der
3222|Rede,die
3223|2803
3224|2845
3225|Linie,die
3226|Winkel,der
3227|Probe,die
3228|2887
3229|Zeile,die
3230|2800
3231|1085
3232|2804
3233|Chance,die
3234|2869
3235|2802
3236|2858
3237|2796
3238|2795
3239|2793
3240|4301
3241|2881
3242|1086
3243|Erklärung,die
3244|2798
3245|Eindruck,der
3246|Bewusstsein,das
3247|2857
3248|Analyse,die
3249|Entdeckung,die
3250|Bezeichnung,die
3251|2815|de:4306
3252|2880
3253|2816
3254|Erscheinung,die
3255|2809|de:2810
3256|2817
3257|2844
3258|Kraft,die
3259|2840
3260|Boden,der
3261|2842
3262|2838
3263|2852
3264|Serie,die
3265|4299
3266|Gruppe,die
3267|Haufen,der
3268|2839
3269|2780
3270|Mangel,der|hr:4656
3271|2821
3272|Rahmen,der
3273|4282
3274|2814
3275|Phase,die
3276|Fortschritt,der
3277|Wachstum,das
3278|Rückgang,der
3279|Anstieg,der
3280|Erhöhung,die
3281|Kategorie,die
3282|Modell,das
3283|Option,die
3284|2818
3285|Funktion,die
3286|Verbot,das
3287|Umstand,der
3288|Anwendung,die
3289|4302
3290|Anstrengung,die
3291|2859
3292|Eröffnung,die
3293|2874
3294|Bewegung,die,kretanje (premještanje)
3295|Bewegung,die,pokret (tijela; društveni)
3296|Entschuldigung,die
3297|Versprechen,das
3298|2864
3299|Erlebnis,das
3300|Bau,der
3301|Fortsetzung,die
3302|2856
3303|4300
3304|Teilung,die
3305|2904
3306|2899|hr:3318
3307|kurz,
3308|hoch,
3309|niedrig,
3310|sanft,
3311|schwach,
3312|dringend,
3313|2910
3314|hervorragend,
3315|wunderbar,
3316|besonders,
3317|4322
3319|öffentlich,
3320|persönlich,
3321|tief,
3322|fest,
3323|stark,
3324|offen,
3325|möglicherweise,
3326|notwendigerweise,
3327|plötzlich,
3328|allmählich,
3329|live,
3330|perfekt,
3331|schrecklich,
3332|furchtbar,
4650|Figur,die
4651|Misserfolg,der
4652|Annahme,die
4653|Logik,die
4654|2835
4655|Überschuss,der
4657|2819
4658|2828
4659|2829
4660|Verringerung,die
4661|4293
4662|4307
4663|2813
4664|Einschränkung,die
4665|Erlaubnis,die
4666|Ausgang,der
4667|Dank,der
4668|Warten,das
4669|Umzug,der
4670|dauerhaft,"""
Q="""1076|upravo,,
1077|sreća,z,povoljan slučaj
1078|odnos,m,|de:2826
1080|prostorija,z,
1082|put,m,način, rješenje
1087|broj,m,oznaka (telefona, kuće)
1095|pomoć,z,
1105|brzo,,
1106|polako,,
1107|zapravo,,
1108|lako,,
1109|otprilike,,
1110|jednostavno,,
1111|naprosto,,
1112|glasno,,
1113|kasno,,
1114|rano,,
1115|,,(was ist los; los!)||nema
2778|tip,m,momak (razg.)
2779|dug,m,
2782|okrug,m,
2783|postignuće,s,
2784|usluga,z,
2785|nalog,m,
2786|dobit,z,
2787|dobitak,m,
2788|naslov,m,
2789|članarina,z,
2794|laž,z,
2797|epizoda,z,
2801|podsjetnik,m,
2805|slutnja,z,predosjećaj; (nemam) pojma
2806|mišljenje,s,
2807|teorija,z,
2812|preduvjet,m,
2824|redoslijed,m,
2827|omjer,m,
2832|lijek,m,
2834|količina,z,
2836|broj,m,ukupan broj (koliko ih ima)
2837|polovica,z,
2841|vrh,m,
2843|visina,z,
2846|dubina,z,
2848|stepenica,z,
2851|sadržaj,m,
2853|razmak,m,
2860|podrška,z,
2862|vijeće,s,
2863|savjet,m,praktična preporuka, mig
2866|opasnost,z,
2867|učinak,m,
2870|pritisak,m,
2871|izraz,m,
2872|znak,m,
2873|odabir,m,
2875|besmislica,z,|de:2876
2877|razumijevanje,s,
2878|osnova,z,
2879|suradnja,z,
2882|oprez,m,
2883|poštovanje,s,
2884|reakcija,z,
2885|dogovor,m,dogovoreni sastanak, spoj
2886|oproštaj,m,
2888|cjelina,z,
2889|sitnica,z,
2890|glavna stvar,z,
2891|sorta,z,vrsta (proizvoda, biljke)
2892|vidljivost,z,
2893|gledište,s,
2894|čestitka,z,
2895|žurba,z,
2896|često,,
2897|slučajno,,
2898|jasno,,
2900|posebno,,
2901|namjerno,,|de:4316
2902|međusobno,,
2903|oprezno,,
2905|tiho,,
2906|točno,,na vrijeme
2907|stalno,,|de:2908
2909|redovito,,
2911|iskreno,,
2912|uglavnom,,
2913|potpuno,,
4268|izgled,m,izgledi za uspjeh
4270|ravnica,z,
4271|titula,z,
4272|presuda,z,
4273|sud,m,mišljenje, prosudba
4274|pokus,m,
4275|tisak,m,
4276|ispis,m,
4277|načelo,s,
4278|uzorak,m,
4279|pregled,m,
4280|sudbina,z,
4281|kontrast,m,
4283|izmjena,z,
4285|djelatnost,z,
4286|djelo,s,
4287|zvuk,m,šum, buka
4288|koncentracija,z,
4289|kritika,z,
4290|povratak,m,
4291|nagrada,z,
4292|kaos,m,
4294|nesporazum,m,
4295|sudjelovanje,s,
4296|smetnja,z,
4297|izgovor,m,
4298|povod,m,
4303|argument,m,
4304|sažetak,m,
4305|odlomak,m,
4308|mješavina,z,
4309|obzir,m,
4310|susret,m,
4311|ponavljanje,s,
4312|prekid,m,
4313|razmišljanje,s,
4314|alternativa,z,
4315|potajno,,
4317|redom,,
4318|zbrkano,,
4319|srećom,,
4320|unatrag,,
4321|naprijed,,
4323|u međuvremenu,,"""
out=[['hr_nr','de_nr','hr_lema','hr_oblik','de_lema','de_oblik','vrsta','en','znacenje','spoji_nr','napomena']]
used_hr=[];used_de=[]
for line in P.split('\n'):
    p=line.split('|'); h=hrd[p[0]]; sp=p[2] if len(p)>2 else ''
    used_hr.append(p[0])
    for s in sp.split(','):
        if s: (used_hr if s.startswith('hr:') else used_de).append(s[3:])
    zn=h['znacenje']
    if p[1].isdigit():
        d=ded[p[1]]; used_de.append(p[1])
        out.append([h['nr'],d['nr'],h['lema'],h['oblik'],d['lema'],d['oblik'],h['vrsta'],h['en'],zn,sp,''])
    else:
        a=p[1].split(',',2)
        if len(a)>2 and a[2]: zn=a[2]
        out.append([h['nr'],'',h['lema'],h['oblik'],a[0],a[1],h['vrsta'],h['en'],zn,sp,''])
for line in Q.split('\n'):
    p=line.split('|'); d=ded[p[0]]; a=p[1].split(',',2)
    sp=p[2] if len(p)>2 else ''; nap=p[3] if len(p)>3 else ''
    used_de.append(p[0])
    for s in sp.split(','):
        if s: used_de.append(s[3:])
    zn=a[2] or d['znacenje']
    out.append(['',d['nr'],a[0],a[1],d['lema'],d['oblik'],d['vrsta'],d['en'],zn,sp,nap])
print('hr dup',[k for k,v in collections.Counter(used_hr).items() if v>1])
print('de dup',[k for k,v in collections.Counter(used_de).items() if v>1])
print('hr miss',set(hrd)-set(used_hr),'extra',set(used_hr)-set(hrd))
print('de miss',set(ded)-set(used_de),'extra',set(used_de)-set(ded))
with open(D+'/10_izlaz.tsv','w',encoding='utf-8',newline='') as f:
    for r in out: f.write('\t'.join(r)+'\n')
n=len(out)-1; pr=sum(1 for r in out[1:] if r[0] and r[1])
print('redaka',n,'parova',pr,'dopisano hr',sum(1 for r in out[1:] if not r[0]),'dopisano de',sum(1 for r in out[1:] if not r[1]))

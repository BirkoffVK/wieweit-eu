import random, statistics as st
random.seed(7)
N=2000
TAGE=[10,90,365,730]
P_TAG=0.86          # igra 6 od 7 dana
P_REGIO=0.70        # svoja Regio liga na igranom danu
KM=280; P_ZIEL=0.10; RAK=0.30; P_VOLL=0.50; P_RAR=0.15
DUELLE=2; P_SIEG=0.5; P_FENSTER=0.25; P_LTS=0.15; GRUPPE_TAG=0.3; P_GSIEG=0.25
F={ # pragovi (8 razina)
 'Fahrten':[5,25,75,150,300,500,750,1000],
 'Serie':[3,7,14,21,30,50,100,200],
 'Kilometer':[5000,15000,30000,60000,100000,150000,250000,400000],
 'Ziel erreicht':[1,5,10,20,35,50,75,100],
 'Raketen':[1,5,15,30,60,100,150,250],
 'Volltreffer':[5,20,40,75,125,200,300,500],
 'Rarität':[1,3,7,12,20,35,60,100],
 'Bahnhöfe':[25,50,81,120,160,200,260,333],
 'Duellsiege':[5,20,50,100,175,250,400,600],
 'Siegesserie':[3,4,5,6,7,8,10,12],
 'Duell-Rang':[1050,1100,1150,1200,1300,1400,1500,1600],
 'Liga-Tagessieger':[1,3,7,12,20,35,60,100],
 'Gruppensieg':[1,2,4,7,12,20,35,50],
 'Pünktlich':[1,3,7,15,30,50,75,100],
 'Andenken':[1,10,25,50,100,200,500,1000],
}
def poisson(l):
    import math
    L=math.exp(-l);k=0;p=1
    while True:
        p*=random.random()
        if p<L: return k
        k+=1
def igrac(T):
    s=dict(fahrten=0,km=0,ziel=0,rak=0,voll=0,rar=0,siege=0,lts=0,gs=0,fen=0)
    serie=0;smax=0;streak=0;wmax=0;elo=1000;emax=1000;nd=0
    bl=set();rg=set()
    items=set();cnt=[0];duels=0;groups=0;wins=0;heim=random.random()<0.6
    founder=random.random()<0.35; drei=random.random()<0.30
    for d in range(T):
        if random.random()>P_TAG: serie=0; continue
        serie+=1; smax=max(smax,serie)
        js=1+(random.random()<P_REGIO)
        if js==2:
            for _ in range(4): rg.add(random.randrange(50))
        for _ in range(6): bl.add(random.randrange(81))
        for j in range(js):
            s['fahrten']+=1; s['km']+=KM
            if random.random()<P_ZIEL: s['ziel']+=1
            r=poisson(RAK); s['rak']+=r
            if r>=2: (items.add('doppelrakete'),cnt.__setitem__(0,cnt[0]+1))
            if random.random()<P_VOLL: s['voll']+=1
            if random.random()<0.03: (items.add('geblitzt'),cnt.__setitem__(0,cnt[0]+1))
            if random.random()<0.01: (items.add('punktlandung'),cnt.__setitem__(0,cnt[0]+1))
            if random.random()<0.04: (items.add('knapp_daneben'),cnt.__setitem__(0,cnt[0]+1))
        if random.random()<P_RAR: s['rar']+=1
        if random.random()<0.10: (items.add('einsamer_wolf'),cnt.__setitem__(0,cnt[0]+1))
        if heim and random.random()<3/81: (items.add('heimspiel'),cnt.__setitem__(0,cnt[0]+1))
        if random.random()<0.005: (items.add('mitternacht'),cnt.__setitem__(0,cnt[0]+1))
        if random.random()<0.01: (items.add('fruehaufsteher'),cnt.__setitem__(0,cnt[0]+1))
        if random.random()<P_FENSTER: s['fen']+=1
        if random.random()<P_LTS: s['lts']+=1
        if random.random()<0.0005*6: (items.add('grosser_tag'),cnt.__setitem__(0,cnt[0]+1))
        if random.random()<0.002: (items.add('tagesbester'),cnt.__setitem__(0,cnt[0]+1))
        if random.random()<0.004: (items.add('antwort'),cnt.__setitem__(0,cnt[0]+1))
        for _ in range(DUELLE):
            duels+=1
            k=32 if duels<=20 else 16
            if random.random()<0.08:
                (items.add('gleichstand'),cnt.__setitem__(0,cnt[0]+1)); streak=0
            elif random.random()<P_SIEG:
                s['siege']+=1; streak+=1; wmax=max(wmax,streak); elo+=k/2
                if random.random()<0.15: (items.add('aufholjagd'),cnt.__setitem__(0,cnt[0]+1))
            else:
                streak=0; elo-=k/2
            emax=max(emax,elo)
            if random.random()<0.01: (items.add('perfektes_duell'),cnt.__setitem__(0,cnt[0]+1))
        if random.random()<GRUPPE_TAG:
            groups+=1
            if random.random()<0.6: (items.add('gruppe_gestartet'),cnt.__setitem__(0,cnt[0]+1))
            if random.random()<P_GSIEG*0.3: s['gs']+=1
            if random.random()<0.05: (items.add('volle_zehn'),cnt.__setitem__(0,cnt[0]+1))
        # kalendar: Weihnachten/Neujahr ~ 4 dana u godini
        if d%365==300: (items.add('feiertag'),cnt.__setitem__(0,cnt[0]+1))
        if founder and d==int(T*0.3): (items.add('gruender'),cnt.__setitem__(0,cnt[0]+1))
        if drei and d==int(T*0.6) and T>=90: (items.add('drei_ligen'),cnt.__setitem__(0,cnt[0]+1))
        if len(rg)>=48 and 'bundesland' not in items: (items.add('bundesland'),cnt.__setitem__(0,cnt[0]+1))   # mala regija u Regio ligi
        if (len(rg)>=50 or len(bl)>=81) and 'karte_komplett' not in items: (items.add('karte_komplett'),cnt.__setitem__(0,cnt[0]+1))
    s['serie']=smax; s['wmax']=wmax; s['emax']=emax; s['bahnhoefe']=len(bl)+len(rg); s['andenken']=cnt[0]
    return s
MAP={'Fahrten':'fahrten','Serie':'serie','Kilometer':'km','Ziel erreicht':'ziel','Raketen':'rak','Volltreffer':'voll','Rarität':'rar',
     'Bahnhöfe':'bahnhoefe','Duellsiege':'siege','Siegesserie':'wmax','Duell-Rang':'emax','Liga-Tagessieger':'lts','Gruppensieg':'gs',
     'Pünktlich':'fen','Andenken':'andenken'}
rez={}
for T in TAGE:
    stufen={k:[] for k in F}; werte={k:[] for k in F}; tot=[]
    for _ in range(N):
        s=igrac(T); t=0
        for k,pr in F.items():
            v=s[MAP[k]]; n=sum(1 for x in pr if v>=x); stufen[k].append(n); werte[k].append(v); t+=n
        tot.append(t)
    rez[T]=(stufen,werte,tot)
print(f"{'Erfolg':18} " + " | ".join(f"{T:>4} d: wert / stufe" for T in TAGE))
for k in F:
    row=[]
    for T in TAGE:
        stf,wer,_=rez[T]; row.append(f"{st.median(wer[k]):>8.0f} / {st.mean(stf[k]):.1f}")
    print(f"{k:18} " + " | ".join(row))
tot_n=len(F)*8
for T in TAGE:
    _,_,tot=rez[T]
    print(T, 'ukupno prosjek', round(st.mean(tot),1), 'od', tot_n, f"= {100*st.mean(tot)/tot_n:.0f} %", ' (10% najboljih:', round(sorted(tot)[int(0.9*N)],0),')')
    stf,_,_=rez[T]
    print('   s barem Holz:', round(st.mean([sum(1 for k in F if stf[k][i]>0) for i in range(N)]),1), 'od', len(F),
          '| Diamant:', round(st.mean([sum(1 for k in F if stf[k][i]==8) for i in range(N)]),2))

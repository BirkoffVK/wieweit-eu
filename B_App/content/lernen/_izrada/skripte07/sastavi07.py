import csv,sys
from collections import Counter
D=sys.argv[1]
def rd(f):
    with open(f,encoding='utf-8') as fh: return list(csv.DictReader(fh,delimiter='\t'))
HR=rd(D+'/07_hr.tsv'); DE=rd(D+'/07_de.tsv')
hrm={r['nr']:r for r in HR}; dem={r['nr']:r for r in DE}
M="""881 Unfall|der
882 835
883 842
884 Ortschaft|die
885 852
886 838
887 Straße|die
888 Weg|der
890 840
891 853
892 Bank|die
893 877
894 Post|die
895 855
896 Kirche|die
897 887
898 870
899 Büro|das
900 878
901 2325
902 Ausgang|der
903 Zeichen|das
904 888
905 859
906 836
907 892
908 2367
909 2282
910 2300
911 864
912 Transport|der
913 845
915 2283
916 847
917 2287
918 2284
919 2290
920 Fahrer|der
921 3791
922 2297
923 3772
924 846
925 868
926 2303
927 Rückkehr|die
928 2286
929 848
930 Gedränge|das
931 2321
932 862
933 2320
934 2277
935 2278
936 2279
937 2280
938 2316
939 851
940 2364
941 3855
942 3857
943 2374
944 2366
945 2375
946 2365
947 2362
948 2361
949 2368
950 895
951 2372
952 2373
953 896
954 897
955 849
956 Zeit|die
957 2383
958 2384
959 2385
960 2387
961 2392
962 2395
963 898
964 2396
965 899
966 850
967 902
968 2400
969 2401
970 2403
971 2404
972 3940
973 2402
974 2397
975 2398
976 Holz|das
978 900
979 901
980 2399
981 Blumen|pl
982 3906
983 885
984 884
985 879
986 Fakultät|die
987 2331
988 Gericht|das
989 Werbung|die
990 Gemeinde|die
991 890
992 858
993 Tourismus|der
994 Strafe|die
2628 3987
2629 Unglück|das
2631 Handel|der
2632 891
2633 Stufe|die
2634 2338
2635 882
2636 Geldautomat|der
2637 Friedhof|der
2638 883
2639 2341
2640 2345
2641 2334
2642 2335
2643 880
2644 Ferienwohnung|die
2645 2340
2646 Kindergarten|der
2647 2352
2648 2349
2649 3836
2650 Durchgang|der
2651 Toilette|die
2652 Ecke|die
2653 3804
2654 3803
2655 Übergang|der
2656 2355
2657 Siedlung|die
2659 2358
2660 3852
2661 2326
2662 2347
2663 2344
2664 Gelände|das
2665 4030
2666 2327
2667 2285
2669 2324
2670 2281
2671 2380
2672 Fahrzeug|das
2673 2293
2674 2292
2675 2296
2676 Motor|der
2677 3819
2679 3820
2680 2291
2681 Fußgänger|der
2682 Tourist|der
2683 Eintrittskarte|die
2684 Ausweis|der
2685 Genehmigung|die
2686 Gepäck|das
2687 Koffer|der
2688 2298
2689 Unterkunft|die
2690 3787
2691 3781
2692 Agentur|die
2693 3783
2694 3779
2695 3780
2696 2315
2697 2302
2698 Abreise|die
2699 2304
2700 865
2701 876
2702 Sitz|der
2703 Kasse|die
2704 Schalter|der
2705 3796
2706 2288
2707 3817
2708 Kraftstoff|der
2709 3816
2711 2318
2712 2370
2713 2371
2714 Boden|der
2715 Festland|das
2716 3867
2717 2376
2718 3858
2719 3853
2720 3874
2721 3873
2722 3854
2723 3860
2724 3862
2725 2369
2726 2379
2727 Tiefe|die
2728 2377
2729 2378
2730 3868
2731 3879
2732 3878
2733 2381
2734 Dunkelheit|die
2735 Morgendämmerung|die
2736 3905
2737 3902
2738 Brand|der
2739 Rauch|der
2740 3896
2741 2386
2742 3898
2743 3884
2744 3883
2745 Blitzschlag|der
2746 3889
2747 3885
2748 3886
2749 3892
2750 Tropfen|der
2751 2390
2752 2388
2753 2389
2754 2393
2755 3903
2756 4020
2757 4014
2758 4013
2759 3941
2760 3994
2761 Huhn|das
2762 Hahn|der
2763 4017
2764 3942
2765 3945
2766 3947
2767 3948
2768 3949
2769 3950
2770 3952
2771 3953
2772 3954
2773 3955
2774 3958
2775 3960
2776 3985
2777 3986
2778 3973
2779 3974
2780 3972
2782 3963
2783 3964
2784 3966
2785 3968
2786 3969
2787 3967
2788 3971
2789 Flügel|der
2790 4025
2791 3907
2792 3909
2793 3929
2794 3923
2795 Frucht|die
2796 3913
2797 3927
2798 3936
2799 3838
2800 2350
2801 3831
2802 3841
2803 Statue|die
2804 3793
4259 3782
4261 Moschee|die
4262 Lokal|das
4263 2353
4264 2330
4265 2332
4266 3811
4267 2351
4268 3840
4269 3839
4270 Palast|der
4271 Leuchtturm|der
4272 3825
4273 3826
4274 Säule|die
4275 Schaufenster|das
4276 3844
4277 3845
4278 2276
4279 Fitnessstudio|das
4280 Promenade|die
4281 Uferpromenade|die
4282 Allee|die
4283 2342
4284 Gut|das
4285 4031
4286 2299
4287 Maut|die
4288 2294
4289 Tretroller|der
4291 Kleinbus|der
4292 Hubschrauber|der
4293 Segelboot|das
4294 Seilbahn|die
4295 3790
4296 3795
4297 Kofferraum|der
4298 3799
4299 Besichtigung|die
4300 3784
4301 Übernachtung|die
4302 Kreuzfahrt|die
4303 3800
4304 3769
4305 2301
4306 Bahnstrecke|die
4307 867
4308 3788
4309 Wartesaal|der
4310 Wechselstube|die
4311 3802
4312 Stillstand|der
4313 Zusammenstoß|der
4314 Bremse|die
4315 Lenkrad|das
4316 873
4317 Wegweiser|der
4318 Grundstück|das
4320 Hang|der
4321 Ebene|die
4322 Tiefland|das
4323 Kies|der
4324 3930
4325 3866
4326 3865
4327 Bucht|die
4328 Kap|das
4329 3864
4331 Sumpf|der
4332 3859
4334 Grube|die
4335 3869
4336 3870
4337 Strahl|der
4338 Schatten|der
4339 Dämmerung|die
4340 3877
4341 3876
4342 3890
4343 Tau|der
4344 3900
4345 3875
4346 Niederschlag|der
4347 Brise|die
4348 Bora|die
4349 Schirokko|der
4350 Schwüle|die
4351 Kälteeinbruch|der
4352 3893
4353 Schneemann|der
4354 4022
4355 4012
4356 3943
4357 4011
4358 Kätzchen|das
4359 4019
4360 3946
4361 3944
4362 3951
4363 3997
4364 3996
4365 3956
4366 3957
4367 3995
4368 4001
4369 3983
4370 3962
4371 4000
4372 3961
4373 3989
4374 3976
4375 3978
4376 Schwalbe|die
4377 3975
4378 Krähe|die
4379 3977
4380 3979
4381 3980
4382 3981
4383 3992
4384 3970
4385 Marienkäfer|der
4386 Grille|die
4387 3991
4388 4024
4389 4027
4390 4028
4391 4026
4392 4029
4393 Herde|die
4394 3910
4395 Blütenblatt|das
4396 3916
4397 Moos|das
4398 Farn|der
4399 3924
4400 Alge|die
4401 3918
4402 Kiefer|die
4403 3919
4404 Linde|die
4405 Buche|die
4406 Birke|die
4407 Weide|die
4408 3921
4409 Rebe|die
4410 3914
4411 Lilie|die
4412 3915
4413 3935
4414 Mohn|der
4415 3933
4416 Löwenzahn|der
4417 Kamille|die
4418 Klee|der
4419 3928
4420 Obstgarten|der
4421 3937"""
SP={'924':'hr:889','913':'hr:914','891':'hr:4260','918':'hr:2678','2780':'hr:2781','2675':'hr:4290',
'4329':'hr:4330','4332':'hr:4333','975':'hr:977','904':'hr:2658','910':'hr:2668','922':'de:3768',
'923':'hr:2630','917':'de:2289','948':'de:2363','932':'hr:2710','941':'hr:4319','2645':'de:3833',
'2690':'de:3786','2696':'de:834','2731':'de:3880','2737':'de:3901','2757':'de:4016','2799':'de:3837','4396':'de:3917'}
ENX={'2690':'reservation, booking','991':'county, district','4311':'traffic jam, queue of traffic','4354':'beast, predator',
'2670':'track, path','4316':'destination','4298':'tour','4278':'capital (city)','4268':'skyscraper, high-rise'}
ZNX={'887':'cesta za vozila','4338':'hladovina','4327':'mala uvala','991':'upravna jedinica',
'4316':'cilj putovanja','2670':'staza, trkaća staza'}
DO="""832 prostor|m|prostor
833 prostorija|z|soba, prostorija
837 selo|s|selo kao suprotnost gradu (na selu)
839 svijet|m|
841 mjesto|s|slobodan prostor (ima mjesta)
843 mjesto|s|točno mjesto, točka
844 radno mjesto|s|radno mjesto
854 posao|m|posao, poslovanje
856 područje|s|
857 regija|z|
860 položaj|m|položaj, lokacija
861 situacija|z|situacija, stanje
863 blizina|z|
866 kola|s|auto, kola
869 praznici|m|školski praznici
871 veza|z|veza
872 adresa|z|
874 kontrola|z|
875 inozemstvo|s|
881 tržnica|z|tržnica
886 izložba|z|
889 krug|m|krug
893 nebo|s|nebo
894 raj|m|raj, nebesa
2270 veletok|m|velika rijeka, tok
2271 dvor|m|dvor (vladarski)
2272 gol|m|gol (sport)
2273 ulje|s|ulje
2274 nafta|z|nafta
2275 kraj|m|predio, kraj
2295 gradska željeznica|z|
2305 veza|z|presjedanje, prometna veza
2306 priključak|m|priključak
2307 boravak|m|
2308 vođeni obilazak|m|razgledavanje s vodičem
2309 vodstvo|s|vodstvo
2310 domovina|z|
2311 planinarenje|s|pješačka tura
2312 šetnja|z|
2313 sezona|z|
2314 pustolovina|z|
2317 izgled|m|izgled, izgledi (šansa)
2319 dionica|z|dionica, relacija
2322 trag|m|trag
2323 traka|z|prometna traka
2328 natpis|m|natpis, znak
2329 vatrogasci|m|vatrogasna postrojba
2333 poruka|z|poruka
2336 robna kuća|z|
2337 trgovački centar|m|
2339 opera|z|
2343 misa|z|misa
2346 bazen|m|
2348 zoološki vrt|m|
2354 logor|m|logor, kamp
2356 četvrtina|z|četvrtina
2357 okrug|m|
2359 savezna pokrajina|z|
2360 buka|z|
2382 plin|m|
2391 temperatura|z|
2394 godišnje doba|s|
2405 seljak|m|seljak, poljoprivrednik
3766 igla|z|igla
3767 prijevoj|m|planinski prijevoj
3770 polijetanje|s|polazak zrakoplova
3771 vozni red|m|
3773 plan grada|m|
3774 kućni broj|m|
3775 poštanski broj|m|
3776 pansion|m|pansion
3777 mirovina|z|mirovina
3778 hostel|m|omladinski hostel
3785 putnička agencija|z|
3789 automat|m|
3792 putnik|m|osoba koja putuje
3794 kapetan|m|
3797 povratna vožnja|z|
3798 vožnja u odlasku|z|
3801 kvar|m|kvar vozila
3805 zavoj|m|zavoj na cesti
3806 izlaz|m|izlaz za vozila, s autoceste
3807 ulaz|m|ulaz za vozila
3808 preusmjerenje|s|preusmjerenje prometa
3809 gradilište|s|
3810 lokalna cesta|z|cesta izvan naselja
3812 kružni tok|m|
3813 pješački prijelaz|m|
3814 garaža|z|javna garaža na više katova
3815 benzinska postaja|z|
3818 odmorište|s|odmorište uz autocestu
3821 prijevozno sredstvo|s|
3822 biciklist|m|
3823 automobilist|m|vozač automobila
3824 biciklistička staza|z|
3827 autobusno stajalište|s|
3828 dizalo|s|
3829 pokretne stepenice|z|
3830 mesnica|z|
3832 glavni trg|m|tržni trg
3834 cirkus|m|
3835 sportsko igralište|s|
3842 centar grada|m|
3843 stari grad|m|
3846 periferija|z|
3847 susjedstvo|s|
3848 uličica|z|
3849 glavna ulica|z|
3850 pješačka zona|z|
3851 velegrad|m|
3856 gorje|s|
3861 obala|z|rub rijeke ili jezera
3863 jezerce|s|
3871 džungla|z|
3872 prašuma|z|
3881 ugljen|m|
3882 grmljavinska oluja|z|
3887 klimatske promjene|z|
3888 sunčeva svjetlost|z|
3891 poledica|z|
3894 vremensko izvješće|s|
3895 vremenska prognoza|z|
3897 toplinski val|m|
3899 sitna kiša|z|
3904 lavina|z|
3908 grančica|z|
3911 pleme|s|pleme
3912 cvat|m|
3920 jela|z|
3922 kesten|m|
3925 bilje|s|začinsko, ljekovito bilje
3926 slama|z|
3931 gredica|z|
3932 živica|z|
3934 orhideja|z|
3938 buket|m|buket
3939 noj|m|noj
3959 red|m|red (za čekanje)
3965 leptir-mašna|z|leptir-mašna
3982 kukavica|z|ptica
3984 morski pas|m|
3988 školjka|z|
3990 lignja|z|
3993 krpelj|m|
3998 divlja svinja|z|
3999 šišmiš|m|
4002 panda|z|
4003 gorila|z|
4004 nosorog|m|
4005 nilski konj|m|
4006 leopard|m|
4007 hrčak|m|
4008 zamorac|m|
4009 poni|m|
4010 dinosaur|m|
4015 vol|m|
4018 mačak|m|
4021 stoka|z|
4023 sisavac|m|
4032 kavez|m|
4033 lov|m|
4034 lovac|m|"""
mp={}
for l in M.splitlines():
    a,b=l.split(' ',1); assert a not in mp,a; mp[a]=b
do={}
for l in DO.splitlines():
    a,b=l.split(' ',1); assert a not in do,a; do[a]=b.split('|')
out=[]; usedhr=[];usedde=[];par=0;dophr=0;dopde=0
for r in HR:
    n=r['nr']
    if n not in mp: continue
    v=mp[n]; usedhr.append(n)
    sp=SP.get(n,'')
    for s in sp.split(','):
        if s: (usedhr if s.startswith('hr:') else usedde).append(s[3:])
    zn=ZNX.get(n,r['znacenje']); en=ENX.get(n,r['en'])
    if v.isdigit():
        d=dem[v]; usedde.append(v); par+=1
        out.append([n,v,r['lema'],r['oblik'],d['lema'],d['oblik'],r['vrsta'],en,zn,sp,''])
    else:
        l,o=v.split('|'); dopde+=1
        out.append([n,'',r['lema'],r['oblik'],l,o,r['vrsta'],en,zn,sp,''])
for r in DE:
    n=r['nr']
    if n not in do: continue
    l,o,z=do[n]; usedde.append(n); dophr+=1
    out.append(['',n,l,o,r['lema'],r['oblik'],r['vrsta'],r['en'],z or r['znacenje'],'',''])
for nm,u,al in (('hr',usedhr,hrm),('de',usedde,dem)):
    c=Counter(u)
    print(nm,'dupl',[k for k,x in c.items() if x>1],'nedostaje',[k for k in al if k not in c],'visak',[k for k in c if k not in al])
with open(D+'/07_izlaz.tsv','w',encoding='utf-8',newline='') as f:
    f.write('hr_nr\tde_nr\thr_lema\thr_oblik\tde_lema\tde_oblik\tvrsta\ten\tznacenje\tspoji_nr\tnapomena\n')
    for o in out:
        assert not any(('\t' in x or '\n' in x or '"' in x) for x in o)
        f.write('\t'.join(o)+'\n')
print('redaka',len(out),'parova',par,'dopisano hr',dophr,'de',dopde)

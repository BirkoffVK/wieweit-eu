import csv,sys,collections
D0=sys.argv[1]
def rd(f):
    with open(D0+f,encoding='utf-8') as fh: return list(csv.DictReader(fh,delimiter='\t'))
hr=rd('/06_hr.tsv'); de=rd('/06_de.tsv')
H={int(r['nr']):r for r in hr}; G={int(r['nr']):r for r in de}
P="""804 747;805 748;806 749;807 751;808 752;809 750;810 772;811 2131;812 757;813 763;814 764;815 771;816 2123;818 759;819 753;820 754;821 755;822 756;823 758;825 784;826 785;827 783;828 788;829 3605;830 829;831 790;832 2191;833 798;834 799;835 800;836 801;837 802;838 803;839 804;840 805;841 2204;842 806;843 807;844 808;845 818;846 820;847 821;848 810;849 814;850 822;851 823;852 2257;853 824;854 825;855 811;856 812;857 813;858 2226;859 2234;860 2233;861 2238;862 815;863 816;864 2240;865 817;866 2247;867 2248;868 2249;869 2251;870 2222;871 809;872 2223;873 828;874 2259;875 826;876 830;877 781;878 782;880 2265;2435 2218;2437 775;2438 2115;2439 2116;2440 2119;2441 2120;2442 2121;2443 2127;2444 2122;2445 770;2446 766;2447 769;2449 2126;2451 3525;2452 3527;2453 2170;2454 3536;2455 778;2456 762;2457 2140;2458 2138;2459 2139;2460 3552;2461 2137;2462 3543;2463 2134;2464 3534;2465 2142;2466 2144;2467 767;2468 2133;2469 773;2471 3567;2472 2147;2473 2149;2475 2150;2476 2146;2477 3562;2478 2145;2479 2156;2480 3587;2481 2158;2482 3586;2483 3588;2484 3589;2486 2198;2487 3645;2488 3581;2489 2153;2490 2167;2491 2152;2492 3607;2493 2172;2494 2160;2495 779;2496 3628;2497 2179;2498 2180;2499 3629;2500 2176;2501 2185;2502 797;2503 2193;2504 2195;2505 3643;2507 2188;2508 3637;2509 2189;2510 2178;2511 3627;2513 2159;2514 3593;2515 3592;2516 2196;2517 2171;2518 2199;2519 2197;2521 2201;2522 2205;2523 2203;2524 2202;2525 2206;2526 3649;2527 2210;2528 2209;2529 2211;2530 2212;2531 2208;2532 2207;2533 3654;2534 3655;2535 3664;2536 3659;2537 2157;2538 2213;2540 791;2541 2161;2542 2200;2543 2215;2544 3744;2545 2258;2546 2229;2547 3684;2548 3683;2549 3681;2550 2227;2553 2225;2554 2231;2555 2232;2557 3691;2558 3725;2559 2235;2560 2236;2561 2237;2562 2241;2563 3702;2564 2242;2565 2243;2566 3699;2567 3700;2568 3703;2569 3707;2570 3708;2571 2135;2572 2244;2573 2245;2574 2246;2575 3713;2576 3711;2577 3712;2578 3716;2579 3714;2581 3710;2583 3720;2584 3721;2585 3722;2586 3723;2587 3735;2588 3731;2589 2224;2592 3730;2593 2252;2594 3729;2595 3736;2596 2221;2597 2250;2599 2219;2600 2168;2601 3726;2602 2260;2603 2261;2604 2262;2605 2263;2606 3755;2607 3756;2608 3754;2609 3764;2610 2268;2613 2264;2615 3738;2619 3696;2622 2136;2623 2166;2624 3644;2625 3709;2626 2269;4015 3522;4016 3529;4017 3528;4019 3551;4023 3538;4024 3539;4025 3540;4027 3561;4028 3559;4029 3560;4030 3557;4033 3533;4037 3571;4038 3564;4039 3563;4040 3590;4042 3591;4043 3594;4045 3576;4046 3577;4047 3582;4048 3584;4049 3583;4050 3585;4054 3578;4057 3518;4059 3546;4062 3545;4064 3537;4066 3610;4068 3611;4069 3612;4070 3613;4071 3614;4072 3615;4073 3616;4074 3617;4076 3516;4077 2162;4078 3600;4079 3622;4080 3602;4081 3542;4082 3618;4085 3609;4086 3608;4087 3638;4088 3639;4090 3597;4091 3596;4097 3653;4098 3652;4100 3669;4101 3670;4102 3668;4105 2155;4106 3651;4108 3650;4109 3657;4111 3672;4113 3674;4115 3671;4117 2216;4118 3676;4119 3675;4120 3677;4124 3682;4127 3686;4128 3687;4130 3688;4132 3728;4135 3697;4141 3679;4149 3689;4154 3694;4155 3695;4160 3692;4161 3693;4165 3698;4170 2165;4174 3739;4176 3758;4177 3706;4178 3704;4183 3705;4185 3718;4190 3715;4191 3717;4198 3745;4199 3747;4204 3749;4205 3761;4206 3762;4208 3763;4209 3753;4210 2169;4213 3759;4216 3573;4218 3752;4220 3574;4221 3575;4225 3732;4228 3748;4238 2111;4242 3620;4248 3662;4253 3599"""
P={int(a):int(b) for a,b in (x.split() for x in P.split(';'))}
A="""817 Adresse die;824 Uhr die;879 Ball der;2436 Rezept das;2470 Gas das;2506 Mappe die;2520 Schuhwerk das;2539 Gurt der;2551 Salami die;2552 Rohschinken der;2556 Öl das;2580 Wassermelone die;2582 Walnuss die;2590 Hörnchen das;2591 Pie der;2598 Geschmack der;2611 Kochen das;2612 Ernährung die;2614 Bestellung die;2616 Bäckerei die;2617 Hunger der;2618 Durst der;2620 Markt der;2621 Schwimmbad das;2627 Tablet das;4014 Schraubenschlüssel der;4018 Türklinke die;4020 Schränkchen das;4021 Tischchen das;4031 Heizkörper der;4032 Boiler der;4034 Alarm der;4035 Gefrierschrank der;4036 Wäschetrockner der;4041 Rasierklinge die;4044 Windel die;4051 Kleiderbügel der;4052 Wäscheklammer die;4053 Aschenbecher der;4055 Ferienhaus das;4056 Speisekammer die;4058 Diele die;4060 Parkett das;4061 Schwelle die;4063 Theke die;4065 Folie die;4067 Nagel der;4075 Rechen der;4083 Maßband das;4084 Fotoapparat der;4089 Anhänger der;4092 Radiergummi der;4093 Lineal das;4094 Federmäppchen das;4095 Filzstift der;4096 Buntstift der;4099 BH der;4103 Regenmantel der;4104 Umhang der;4107 Trainingsanzug der;4110 Stöckelschuh der;4112 Flip-Flops pl;4114 Schnalle die;4116 Brautkleid das;4121 Kalbfleisch das;4122 Lammfleisch das;4123 Putenfleisch das;4125 Würstchen das;4126 Pastete die;4129 Spieß der;4131 Gulasch das;4133 Kohlroulade die;4134 Hamburger der;4136 Börek der;4137 Krapfen der;4138 Strudel der;4139 Croissant das;4140 Pudding der;4142 Omelett das;4143 Rührei das;4144 Brei der;4145 Polenta die;4146 Risotto das;4147 Spaghetti pl;4148 Thunfisch der;4150 Tintenfisch der;4151 Krake der;4152 Sardine die;4153 Muschel die;4156 Petersilie die;4157 Zimt der;4158 Vanille die;4159 Mayonnaise die;4163 Mus das;4164 Schlagsahne die;4166 Popcorn das;4167 Erdnuss die;4168 Knabberzeug das;4169 Getreide das;4171 Getränkedose die;4172 Einmachglas das;4175 Krümel der;4179 Mangold der;4180 Zucchini die;4181 Aubergine die;4182 Brokkoli der;4184 Linse die;4186 Mandarine die;4187 Himbeere die;4188 Heidelbeere die;4189 Sauerkirsche die;4192 Feige die;4193 Haselnuss die;4194 Mandel die;4195 Kastanie die;4196 Avocado die;4197 Kiwi die;4200 Whisky der;4201 Champagner der;4202 Cocktail der;4203 Teelöffel der;4207 Geschirrtuch das;4211 Öffner der;4212 Korkenzieher der;4214 Schneidebrett das;4215 Kochlöffel der;4217 Teekanne die;4219 Thermoskanne die;4222 Strohhalm der;4223 Konditorei die;4224 Mensa die;4226 Bissen der;4227 Schluck der;4229 Ajvar der;4230 Fett das;4231 Hefe die;4232 Püree das;4233 Plätzchen das;4235 Metzgerei die;4236 Gasthaus das;4237 Tapete die;4239 Kissenbezug der;4240 Matte die;4241 Fußmatte die;4243 Schuppen der;4244 Haarnadel die;4245 Nagellack der;4246 Leggings pl;4247 Shorts pl;4249 Strickjacke die;4251 Unterhemd das;4252 Hosenbein das;4254 Nadel die;4255 Reibe die;4256 Nudelholz das;4257 Korken der;4258 Schälchen das"""
A={int(x.split()[0]):(x.split()[1],x.split()[2]) for x in A.split(';')}
S={816:'de:3523,de:3524',827:'hr:2485',836:'hr:2512',844:'de:2220',845:'de:2253',846:'hr:4234',872:'de:3678',2437:'de:2112',2438:'de:3521',2439:'de:2117',2447:'hr:2448',2449:'hr:2450,de:3526',2458:'de:3548',2463:'hr:4022',2464:'de:3535',2466:'de:3558',2467:'hr:4026',2473:'hr:2474',2499:'de:3630,de:3631,de:3632',2500:'de:2177',2501:'de:3634',2508:'de:3601',2523:'de:3648,hr:4250',2531:'de:3656',2535:'de:3665',2546:'de:2230',2567:'de:3701',2587:'de:3734',2600:'de:3606',2601:'hr:4162',2607:'de:3757',2613:'de:796',4038:'de:3565',4172:'hr:4173'}
Dz="""760|stvar|z||de:761
765|tlo|s||
768|kut|m|ugao|
774|najamnina|z||
776|kapija|z|vrata u ogradi|
777|gol|m|u sportu|
780|banka|z|novčana ustanova|
786|slika|z||
787|fotografija|z||
789|dvorac|m||
792|novac|m||
793|kartica|z|bankovna, plastična|
794|ulaznica|z|karta za ulaz ili vožnju|de:2187
795|karta|z|zemljovid|
819|sud|m|ustanova|
827|staklo|s|materijal|
831|račun|m|za platiti|
2110|tok|m|struja vode|
2113|spavaća soba|z||
2114|dnevni boravak|m||
2118|slijed|m|jela|
2124|štap|m||
2125|izlaz|m||
2128|zid|m|vanjski, zidani|
2129|kućanstvo|s||
2130|proračun|m||
2132|dom|m|ustanova|
2141|pisaći stol|m||
2143|okvir|m||
2148|peć|z||
2151|budilica|z||
2154|otpad|m||
2163|lanac|m||
2164|sanduk|m||de:3604
2173|drvo|s|materijal|
2174|predmet|m||
2175|stvari|z|razne stvari|
2181|prtljaga|z||
2182|kovanica|z||
2183|kreditna kartica|z||
2184|osobna iskaznica|z||
2186|vozačka dozvola|z||
2190|kemijska olovka|z||de:3641
2192|grafitna olovka|z||
2194|marka|z|poštanska|
2214|odlomak|m||
2217|tvar|z||
2228|kokoš|z|životinja|
2239|voćka|z|jedan plod voća|
2254|sastojak|m||
2255|kilogram|m||
2256|litra|z||
2266|krčma|z||
2267|konobar|m||
3517|dječja soba|z||
3519|radna soba|z||
3520|soba za goste|z||
3530|koliba|z||
3531|smještaj|m||
3532|klima-uređaj|m||
3541|šalter|m||
3544|tilna zavjesa|z||
3547|komad namještaja|m||
3549|polica za knjige|z||
3550|garderobni ormar|m||
3553|noćni ormarić|m||
3554|tabure|m||
3555|kuka|z||
3556|daska|z|ravan komad drva|
3566|pijetao|m||
3568|perilica posuđa|z||de:3569
3570|mikrovalna pećnica|z||
3572|aparat za kavu|m||
3579|kanta za smeće|z||de:3580
3595|krema za sunčanje|z||
3598|toaletni papir|m||
3603|karton|m|kartonska kutija|
3619|crijevo|s|za vodu|
3621|kanta za zalijevanje|z||
3623|ljepljiva traka|z||
3624|baterijska svjetiljka|z||
3625|plastika|z||
3626|dječja kolica|s||
3633|novčanica|z||
3635|sunčane naočale|z||
3636|ručni sat|m||
3640|svežanj ključeva|m||
3642|notes|m||
3646|odjevni predmet|m||
3647|rock|m|glazba|
3658|donje rublje|s||
3660|kupaći kostim|m||
3661|kupaće gaće|z||
3663|kućni ogrtač|m||
3666|kačket|m||
3667|pregača|z||
3673|potplat|m||
3680|perec|m||
3685|mljeveno meso|s||
3690|svježi sir|m||
3719|orašasti plod|m||
3724|žvakaća guma|z||
3727|musli|m||
3733|glavno jelo|s||
3737|zalogajnica|z||
3740|pakiranje|s||
3741|gram|m||
3742|mineralna voda|z||
3743|pjenušac|m||
3746|kola|z|piće|
3750|šalica|z|velika, bez tanjurića|
3751|bokal|m||
3760|vaga|z||
3765|kuharica|z|knjiga recepata|"""
Dd={}
for l in Dz.split('\n'):
    n,a,b,c,s=l.split('|'); Dd[int(n)]=(a,b,c,s)
skip_hr={int(x[3:]) for v in S.values() for x in v.split(',') if x.startswith('hr:')}
out=[]; cnt=collections.Counter()
for n,r in H.items():
    if n in skip_hr: continue
    if n in P:
        g=G[P[n]]; row=[n,P[n],r['lema'],r['oblik'],g['lema'],g['oblik'],r['vrsta'],r['en'],r['znacenje'],S.get(n,''),'']; cnt['par']+=1
    else:
        l,o=A[n]; row=[n,'',r['lema'],r['oblik'],l,o,r['vrsta'],r['en'],r['znacenje'],S.get(n,''),'']; cnt['de_dop']+=1
    out.append(row)
for n,g in G.items():
    if n in Dd:
        a,b,c,s=Dd[n]; out.append(['',n,a,b,g['lema'],g['oblik'],g['vrsta'],g['en'],c,s,'']); cnt['hr_dop']+=1
hu=collections.Counter(); du=collections.Counter()
for r in out:
    if r[0]!='': hu[r[0]]+=1
    if r[1]!='': du[r[1]]+=1
    for x in r[9].split(','):
        if x.startswith('hr:'): hu[int(x[3:])]+=1
        if x.startswith('de:'): du[int(x[3:])]+=1
print('hr miss',set(H)-set(hu),'dup',[k for k,v in hu.items() if v>1])
print('de miss',set(G)-set(du),'dup',[k for k,v in du.items() if v>1])
print('extra',set(du)-set(G),set(hu)-set(H))
print(len(out),cnt)
with open(D0+'/06_izlaz.tsv','w',encoding='utf-8',newline='') as f:
    f.write('hr_nr\tde_nr\thr_lema\thr_oblik\tde_lema\tde_oblik\tvrsta\ten\tznacenje\tspoji_nr\tnapomena\n')
    for r in out: f.write('\t'.join(str(x) for x in r)+'\n')

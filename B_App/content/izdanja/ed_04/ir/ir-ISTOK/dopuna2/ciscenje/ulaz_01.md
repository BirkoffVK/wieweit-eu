# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga ISTOK

Igra: Interrail liga ISTOK – igrači iz regije (AZ, GE, AM); odgovori na azerbajdžanskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na azerbajdžanskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna2\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D20102_04 – Adını çək Avropa və ya Asiya ölkəsinin əhalisinə görə ikinci ən böyük şəhərini.
Granice: Şəhər həmin ölkədə bələdiyyə sərhədləri daxilində əhalisinə görə ikinci yerdədir (birinci yerdəki şəhər ölkənin ən böyük şəhəridir). Ölkə Avropada və ya Asiyada olmalıdır; Azərbaycan, Ermənistan və Gürcüstan da daxil olmaqla.
Osnovni popis: Sankt-Peterburq; Barselona; Ankara; Hamburq; Birmingem; Milan; Marsel; Krakov; Xarkov; Solonik; Göteborq; Lahor; Məşhəd; Porto; Qrats; Brno; Aarhus; Bergen; Yokohama; Kork; Gümrü; Jeneva; Novi Sad; Plovdiv; Espoo; Debrecen; Homel
Novi:
1. Gəncə (Gandja)
2. Kutaisi (Kutaisi şəhəri)
3. Rotterdam
4. Banja Luka (Banyaluka)
5. Cluj-Napoca (Kluj; Kluj-Napoka)
6. Split (Split şəhəri)
7. Maribor
8. Koşitse (Košice; Kosice)
9. Tartu
10. Daugavpils (Dauqavpils)
11. Kaunas (Kaunas şəhəri)
12. Durres (Durrës; Dürres)
13. Limasol (Limassol)
14. Nikşiç (Nikšić)
15. Prizren
16. Bălți (Belts; Balti)
17. Esch-sur-Alzette (Esch)
18. Kopavogur (Kópavogur)
19. Çittaqonq (Chittagong)
20. Surabaya
21. Busan (Pusan)
22. Hanoy (Hanoi)
23. Cidde (Jeddah; Cədda)
24. Astana (Nur-Sultan)
25. Tel-Əviv (Tel Aviv)
26. Trablus (Tripoli)
27. Plzeň (Plzen)
28. Lodz (Łódź)

### D20104_01 – Adını çək Qafqazda (Ermənistan, Azərbaycan və ya Gürcüstanda) sönmüş və ya aktiv vulkanı və ya vulkanik ərazini.
Granice: Sayılır: vulkanlar, vulkanik yaylalar və palçıq vulkanları (Ermənistan, Azərbaycan və ya Gürcüstanda). Sayılmır: vulkanik olmayan dağlar və ölkə adları.
Osnovni popis: Qobustan palçıq vulkanları; Kazbek; Aragats; Cavaxeti vulkanik yaylası; Lökbatan palçıq vulkanı; Abşeron palçıq vulkanları
Novi:
1. Toraqay palçıq vulkanı (Turağay; Toragay)
2. Böyük Kənizdağ palçıq vulkanı (Kənizdağ)
3. Otmanbozdağ palçıq vulkanı (Otmanbozdağ)
4. Bəndovan palçıq vulkanı (Bəndovan)
5. Yanardağ (Yanar dağ)
6. Qəmqəm dağları (Gegham dağları; Gegam silsiləsi)
7. Azdahak vulkanı (Ajdahak; Əjdahak)
8. Armaqan vulkanı (Armaghan)
9. Qarqar dağı (Karkar)
10. Poraq vulkanı (Porak)
11. Spitakasar
12. Ara dağı
13. Samsari silsiləsi (Samsari dağı; Samsari vulkanik silsiləsi)
14. Abul-Samsari
15. Keli vulkanik yaylası (Keli yaylası)
16. Cavaxeti silsiləsi (Cavaxeti dağları)
17. Qarabağ vulkanik yaylası (Qarabağ vulkanik massivi)
18. Vardenis silsiləsi (Vardenis vulkanik yaylası)

### D20104_02 – Adını çək Asiyada tarixi və ya ənənəvi bölgəni.
Granice: Sayılır: Asiyada tarixi və ya ənənəvi regionlar. Sayılmır: ölkələr, şəhərlər və Qafqazın öz bölgələri.
Osnovni popis: Anadolu; Sibir; Mesopotamiya; Kürdüstan; Tibet; Şumer; Turan; Kiliksiya
Novi:
1. Maverənnəhr (Transoksiana)
2. Xorasan (Xorasan bölgəsi)
3. Fars (Persida)
4. Xarəzm (Xorəzm)
5. Fərqanə vadisi (Fərqanə)
6. Sind (Sindh)
7. Pəncab (Punjab)
8. Benqal (Bengal)
9. Mancuriya (Mançuriya)
10. İçki Monqolustan
11. Şincan (Sinszyan; Şərqi Türküstan)
12. Türküstan
13. Levant (Şam bölgəsi)
14. Hicaz (Hejaz)
15. Nəcd (Najd)
16. Babilistan (Babil)
17. Aşşur (Assuriya)
18. Elam
19. Baktriya
20. Soqdiana (Soğd)
21. Parfiya
22. Kapadokiya
23. Ioniya
24. Lidiya
25. Frigiya
26. Pont (Pontus)
27. Qalatiya
28. Kəşmir (Kashmir)
29. Racastan (Rajasthan)
30. Qucarat (Gujarat)
31. Dekan yaylası (Dekan)
32. Hind-Çin (Hindiçin)
33. Kamçatka
34. Uzaq Şərq
35. Altay
36. Bədəxşan (Badakhshan)
37. Pamir
38. Yakutiya
39. Qaşqar (Kaşqar)

### D20201_01 – Adını çək İpək Yolunun tarixi marşrutlarından keçən ölkələrdən birini, yəni Çin ilə Avropa arasında karvan yollarının üzərində olan ölkəni.
Granice: Sayılır: hər ölkə, tarixi İpək Yolu marşrutlarının (quru yolları, o cümlədən Qafqaz və Mərkəzi Asiya marşrutları) keçdiyi yer. Qafqazın üç ölkəsi də (Azərbaycan, Ermənistan, Gürcüstan) sayılır. Sayılmır: dəniz ticarət yolları üzərində olan, lakin quru İpək Yolu keçməyən ölkələr və şəhərlər.
Osnovni popis: Çin; Türkiyə; Özbəkistan; İran; Azərbaycan; Gürcüstan; Ermənistan; Qazaxıstan; Türkmənistan; Əfqanıstan; Suriyə; İtaliya; Monqolustan; Qırğızıstan; Tacikistan; İraq; Hindistan; Pakistan
Novi:
1. Rusiya
2. Ukrayna
3. Yaponiya
4. Cənubi Koreya
5. Nepal
6. Misir
7. İordaniya
8. Livan
9. İsrail
10. Yunanıstan
11. Fələstin

### D20205_01 – Adını deyin: Alp dağlarının tanınmış zirvələrindən biri.
Granice: Sayılır: Alp dağlarındakı adı olan tək zirvə, hansı ölkədə yerləşməsindən asılı olmayaraq. Sayılmır: dağ silsilələri, aşırımlar, şəhərlər.
Osnovni popis: Mont Blanc; Matterhorn; Eiger; Jungfrau; Monte Rosa; Zugspitze; Grossglockner; Triglav; Gran Paradiso; Ortler; Piz Bernina; Weisshorn; Finsteraarhorn; Dom; Dent Blanche
Novi:
1. Lyskamm (Liskamm)
2. Breithorn
3. Aletschhorn
4. Mönch
5. Piz Palü
6. Grandes Jorasses
7. Aiguille du Midi
8. Aiguille Verte
9. Dent du Géant
10. Barre des Écrins
11. Monte Viso
12. Großvenediger (Grossvenediger)
13. Wildspitze
14. Watzmann
15. Königspitze
16. Marmolada
17. Tre Cime di Lavaredo (Drei Zinnen)
18. Säntis
19. Pilatus
20. Titlis
21. Rigi
22. Schilthorn
23. Wetterhorn
24. Schreckhorn
25. Lauteraarhorn
26. Alphubel
27. Täschhorn
28. Nadelhorn
29. Castor
30. Pollux
31. Monte Pelmo
32. Civetta
33. Hochkönig
34. Dachstein
35. Hochalmspitze
36. Piz Buin
37. Piz Kesch
38. Tödi
39. Mont Pourri
40. Grand Combin
41. Mont Dolent
42. Mont Maudit
43. Hochvogel
44. Alpspitze
45. Hoher Göll
46. Presanella
47. Cevedale
48. Adamello

### D20205_02 – Adını deyin: Asiyada axan iri çaylardan biri.
Granice: Sayılır: Asiyadan axan və ya Avropa ilə ortaq olan adı olan böyük çay, xüsusilə uzun çaylar. Sayılmır: kiçik çaylar, çayların qolları, göllər.
Osnovni popis: Yantszı; Sarı çay; Mekonq; Qanq; İnd; Fərat; Dəclə; Yenisey; Ob; Lena; Amur; Brahmaputra; Ural; İrtış; İrravadi; Amudərya; Sırdərya; Salvin; Kolıma
Novi:
1. Kür (Kura)
2. Araz (Araks)
3. Çoruh (Coruh)
4. Tarim
5. İnci çayı (Perl çayı; Zhujiang)
6. Xan çayı (Han çayı)
7. Yalu
8. Tumen
9. Sunqari
10. Çenab
11. Sutlec (Sutlej)
12. Yamuna
13. Qodavari
14. Krişna
15. Narmada
16. Kaveri
17. Mahanadi
18. İndiqirka
19. Anadır
20. Pyandj (Pənc)
21. Vaxş
22. Kabil çayı
23. Hilmend
24. Karun
25. Kızılırmak (Qızılırmaq)
26. Sakarya
27. Yeşilırmak
28. Orontes (Asi çayı)
29. İordan (Jordan)
30. Tobol
31. Tom
32. Angara
33. Selenqa
34. Onon
35. İli
36. Çu
37. Zəravşan
38. Murğab

### D20206_01 – Adını çək Yaxın Şərqin ölkəsini.
Granice: Sayılır hər ölkə, ümumi qəbul olunmuş Yaxın Şərq siyahısında olan (Türkiyə, İran, ərəb ölkələri, İsrail və s.); Qafqaz ölkələri, Mərkəzi Asiya və Avropa sayılmır.
Osnovni popis: Türkiyə; İran; İraq; Misir; İsrail; Səudiyyə Ərəbistanı; Suriya; İordaniya; Livan; Birləşmiş Ərəb Əmirlikləri; Yəmən; Küveyt; Qətər; Oman; Fələstin; Bəhreyn
Novi:
1. Kipr (Kıbrıs)

### D20404_01 – Adını çək Qafqazda qorunan təbiət ərazisini (qoruq və ya milli park).
Granice: Adı ilə verilən qorunan təbiət ərazisi (qoruq, milli park, təbiət qoruğu) Ermənistanda, Azərbaycanda və ya Gürcüstanda; ümumi yer adı, dağ silsiləsi və ya tək ağac növü sayılmır.
Osnovni popis: Borjomi-Xaragauli Milli Parkı; Sevan Milli Parkı; Qazbegi Milli Parkı; Şahdağ Milli Parkı; Göygöl Milli Parkı; Hirkan Milli Parkı; Abşeron Milli Parkı; Zaqatala Dövlət Qoruğu; Tuşeti Milli Parkı; Dilican Milli Parkı; Kolxeti Milli Parkı; Mtirala Milli Parkı; Algeti Milli Parkı; Laqodexi Qoruğu; Satapliya Qoruğu; Xosrov Meşə Qoruğu; Ordubad Milli Parkı; Samur-Yalama Milli Parkı; Vaşlovani Milli Parkı; Gizilağac Dövlət Təbiət Qoruğu; Şirvan Milli Parkı; Şikahoğ Dövlət Qoruğu; Arevik Milli Parkı; Turyançay Təbiət Qoruğu; Altıağac Milli Parkı
Novi:
1. Ağgöl Milli Parkı (Ağgöl)
2. Xəzər Milli Parkı
3. Pirqulu Dövlət Təbiət Qoruğu (Pirqulu Qoruğu)
4. Ilisu Dövlət Təbiət Qoruğu (İlisu Qoruğu)
5. Bəsitçay Dövlət Təbiət Qoruğu (Bəsitçay Qoruğu)
6. Qarayazı Dövlət Təbiət Qoruğu (Qarayazı Qoruğu)
7. Eldar şamı Dövlət Təbiət Qoruğu (Eldar şamı Qoruğu)
8. Erebuni Dövlət Qoruğu (Erebuni Qoruğu)
9. Arpi Gölü Milli Parkı (Arpi Milli Parkı)
10. Javakheti Milli Parkı (Cavaxeti Milli Parkı)
11. Machakhela Milli Parkı (Maçaxela Milli Parkı)
12. Pşav-Xevsureti Milli Parkı (Pşavi-Xevsureti)
13. Tbilisi Milli Parkı
14. Kintrişi Qoruğu (Kintrishi Qoruğu)
15. Imereti Mağaraları Qoruğu
16. Liaxvi Qoruğu (Liakhvi Qoruğu)
17. Qardabani Qoruğu (Gardabani Qoruğu)
18. Tetrobi Qoruğu

### D20504_01 – Adını çək Qafqazda ən məşhur məscid, kilsə, sobor və ya sinaqoqu.
Granice: Ibadət binası olmalıdır, adı məlum və turistlərin ziyarət etdiyi olmalıdır; Gürcüstan, Ermənistan və ya Azərbaycanın istənilən şəhərindən ola bilər. Qədim xristian kilsə və monastırları, qala, qəsr və ümumi abidələr sayılmır.
Osnovni popis: Təzəpir məscidi; Bibiheybət məscidi; Gövhərağa məscidi; Cümə məscidi (Tbilisi); Yerevan Göy məscidi; Sameba (Müqəddəs Üçlük Katedrali, Tbilisi); Surb Qriqor Lusavoriç katedrali (Yerevan); Tbilisi Böyük sinaqoqu
Novi:
1. Svetitsxoveli katedrali (Svetitskhoveli; Mtsxeta katedrali)
2. Sioni katedrali (Tbilisi) (Sioni)
3. Metexi kilsəsi (Metekhi)
4. Ançisxati bazilikası (Anchiskhati)
5. Bagrati katedrali (Bagrati)
6. Eçmiadzin katedrali (Eçmiədzin; Echmiadzin)
7. Surb Sarkis kilsəsi (Müqəddəs Sarkis kilsəsi)
8. Kathoghike kilsəsi (Katoqike)
9. Şah Abbas məscidi (Gəncə) (Cümə məscidi (Gəncə))
10. Şah məscidi (Bakı)
11. Əcəmi məscidi
12. Müzəffəriyyə məscidi
13. Heydər məscidi (Heydər Əliyev məscidi)
14. Şəki Xan məscidi (Şəki Cümə məscidi)
15. Şamaxı Cümə məscidi (Şamaxı Cümə)
16. Kiş kilsəsi (Kiş Alban kilsəsi)
17. Bakı Alman kilsəsi (Kirhe)
18. Müqəddəs Qız Məryəm kilsəsi (Bakı)
19. Müqəddəs Mironosets qadınlar kilsəsi (Mironosets kilsəsi)
20. Batumi Orta məscidi (Batumi məscidi)
21. Cvari kilsəsi (Cvari)
22. Surb Zoravor kilsəsi
23. Mir Mövsüm Ağa ziyarətgahı
24. Ağa Mikayıl məscidi

### D20804_01 – Adını çək evlərdə istifadə olunan lampa və ya işıq qurğusunun növünü.
Granice: Yalnız lampalar və işıq qurğuları (çilçıraq, abajur, divar və tavan işıqları və s.); ampullar, açarlar və kabellər sayılmır.
Osnovni popis: Çilçıraq; Abajur; Torşer; Plafon; Divar lampası; Spot; Asma lampa; Gecə lampası; LED lent; Neon işıq; Qəndil
Novi:
1. Kerosin lampası (Neft lampası; Lampa)
2. Lüks lampası (Lüks)
3. Girlyand (İşıq zənciri)
4. Lava lampası
5. Tiffany lampası (Vitraj lampa)
6. Skonce
7. Duz lampası
8. Kitab lampası (Oxu lampası)
9. Klip lampa

### D20806_01 – Adını çək Qafqazda mağazalarda satılan makaron növlərinin adını, yəni makaronun formasını.
Granice: Yalnız makaron formasının (şəklinin) adı sayılır; sous, yemək adları və ümumi "makaron" sözü sayılmır.
Osnovni popis: Spagetti; Penne; Fusilli; Farfalle; Vermişel; Tagliatelle; Fettuccine; Linguine; Rigatoni; Rotini; Conchiglie; Orzo; Ravioli; Tortellini; Kapellini; Ziti
Novi:
1. Bucatini
2. Cannelloni (Kannelloni)
3. Lazanya (Lasagna)
4. Pappardelle
5. Tagliolini
6. Maltagliati
7. Cavatappi
8. Gemelli
9. Radiatori
10. Campanelle
11. Mafaldine
12. Orecchiette
13. Paccheri
14. Ditalini
15. Stelline
16. Strozzapreti
17. Trofie
18. Casarecce
19. Agnolotti
20. Cappelletti
21. Əriştə (Lapşa)
22. Şəhriyyə (Şehriye)
23. Buynuz makaron (Buynuz; Rojki)
24. Boru makaron (Boru)
25. Burğu makaron (Spiral; Burğu)
26. Yuva makaron (Yuva)
27. Ulduzcuq (Ulduz makaron)
28. Bantik (Kəpənək makaron)

### D20904_01 – Adını çək Qafqazda satılan tropik və ya isti iqlimli meyvəni.
Granice: Meyvə tropik və ya isti iqlimdə bitir və adətən idxal olunur; alma, nar, üzüm, armud, qarpız kimi yerli meyvələr sayılmır.
Osnovni popis: Banan; Ananas; Mango; Kivi; Papaya; Avokado; Kokos; Marakuya; Quava; Liçi; Pitaya; Tamarind; Karambol
Novi:
1. Durian
2. Rambutan
3. Mangostin
4. Pomelo
5. Qreypfrut (Qrapfrut)
6. Kakfrut (Cakfrut)
7. Fizalis
8. Kumkvat
9. Feyxoa
10. Qraviola
11. Lonqan
12. Salak
13. Noni
14. Çerimoya

### D20905_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda barlarda sifariş edilə bilən, stəkanda bir neçə tərkibin qarışdırılması ilə hazırlanan spirtli kokteyl və ya qarışıq içkini.
Granice: Yalnız tərkibində spirt olan və stəkanda qarışdırılan içkilər sayılır; təkcə spirtli içkilər (viski, konyak, araq, votka), pivə, şərab, qeyri-spirtli kokteyllər və kofe əsaslı içkilər sayılmır.
Osnovni popis: Mojito; Margarita; Gin tonic; Martini; Cosmopolitan; Pina colada; Bloody Mary; Aperol spritz; Sangria; Negroni; Daiquiri; Moscow Mule; Long Island; Cuba libre; Caipirinha; Whisky sour; Tequila sunrise; Old fashioned; Mimosa; Sex on the beach; Bellini
Novi:
1. Mai Tai
2. Manhattan
3. Tom Collins
4. Singapore Sling
5. Blue Lagoon
6. Paloma
7. Dark 'n' Stormy
8. Sazerac
9. Kamikaze
10. B-52
11. Screwdriver
12. Gimlet
13. Amaretto Sour
14. Zombie
15. Hurricane
16. Mint Julep
17. Kir Royal
18. Black Russian
19. White Russian
20. Gin fizz
21. Vodka tonic
22. Viski-kola (Viski kola)
23. Rom-kola (Rom kola)
24. Jägerbomb (Yaqerbomb)
25. Vodka Red Bull (Votka Red Bull)
26. Hugo (Hugo spritz)
27. Spritz
28. Americano
29. Boulevardier
30. Godfather
31. Rusty Nail
32. Bahama Mama
33. Sidecar
34. Aviation
35. Cosmo

### D20906_01 – Adını çək regionun bir neçə ölkəsində satılan duzlu qəlyanaltını – çips, qoz-fındıq, toxum və ya oxşar məhsulu.
Granice: Duzlu və ya ədviyyatlı qəlyanaltılar sayılır (kartof və qarğıdalı çipsləri, qovrulmuş və duzlanmış qoz-fındıq, toxumlar, popkorn). Şirniyyat, peçenye, kraker, şokolad və ya yemək sayılmır.
Osnovni popis: Kartof çipsi; Günəbaxan toxumu; Fıstıq; Fındıq; Badam; Qoz; Popkorn; Pistaçio; Qarğıdalı çipsi; Qovrulmuş noxud; Chipsy
Novi:
1. Pringles
2. Lay's (Lays)
3. Doritos
4. Cheetos (Çitos)
5. Suxarik (Suxariki)
6. Kaju (Keşyu)
7. Qoz-fındıq qarışığı (Qarışıq qozlar)
8. Balqabaq toxumu
9. Qarpız toxumu
10. Qarğıdalı çubuqları
11. Kartof çubuqları (Kartof saman)
12. Qurudulmuş balıq (Balıq qurusu)
13. Qurudulmuş kalmar (Kalmar qəlyanaltısı)
14. Soğan halqaları
15. Pendir çubuqları
16. Lavaş çipsi
17. Makadamiya
18. Pekan (Pekan qozu)
19. Kokos çipsi
20. Yerkökü çipsi
21. Duzlu fıstıq (Yer fıstığı)
22. Duzlu pistaçio
23. Duzlu badam
24. Küncüt toxumu

### D21002_01 – Adını çək Qafqazda tanınan idman avtomobilinin modelinin adını.
Granice: Sayılır: yol üçün istehsal olunmuş idman avtomobilinin konkret model adı (məsələn, "911"). Sayılmır: yarış və ralli maşınları, tək marka adı (məsələn, yalnız "Porsche").
Osnovni popis: Porsche 911; Ford Mustang; Chevrolet Corvette; Mazda MX-5; Nissan GT-R; Toyota Supra; BMW M3; Lamborghini Aventador; Chevrolet Camaro; Lamborghini Huracán; Ferrari F40; Audi R8; Dodge Challenger; Mercedes-AMG GT; Lotus Elise; Honda S2000; Dodge Viper; Alfa Romeo 4C; Subaru BRZ; Nissan 370Z; McLaren 720S; Ferrari 488
Novi:
1. Porsche Cayman (Cayman)
2. Porsche Boxster (Boxster)
3. Porsche 718
4. Porsche Carrera GT
5. Ferrari 458
6. Ferrari F8
7. Ferrari 812
8. Ferrari Enzo
9. LaFerrari
10. Ferrari California
11. Ferrari Testarossa
12. Ferrari F430
13. Ferrari 360
14. Lamborghini Gallardo
15. Lamborghini Murciélago (Murcielago)
16. Lamborghini Countach (Kountaç)
17. Lamborghini Diablo
18. Bugatti Veyron
19. Bugatti Chiron
20. Pagani Huayra
21. Pagani Zonda
22. McLaren P1
23. McLaren F1
24. Aston Martin DB9
25. Aston Martin DB11
26. Aston Martin Vantage
27. Jaguar F-Type
28. Jaguar E-Type
29. Audi TT
30. BMW Z4
31. BMW M4
32. BMW M5
33. BMW i8
34. Mercedes-Benz SLS AMG (Mercedes SLS)
35. Mercedes SL
36. Nissan 350Z
37. Nissan Skyline GT-R (Skyline)
38. Nissan 300ZX
39. Toyota GT86 (Toyota GR86)
40. Mazda RX-7
41. Mazda RX-8
42. Honda NSX
43. Ford GT
44. Shelby Cobra
45. Shelby GT500
46. Alfa Romeo 8C
47. Maserati GranTurismo
48. Maserati MC20
49. Lotus Evora
50. Lotus Exige
51. Tesla Roadster
52. Mitsubishi 3000GT
53. Lexus LFA
54. Pontiac Firebird
55. Plymouth Barracuda
56. Chevrolet Corvette Stingray
57. Dodge Charger
58. Koenigsegg Agera
59. Porsche 918 Spyder
60. Audi R8 V10

### D21101_01 – Adını çək: həkim kabinetində istifadə olunan tibbi alət və ya cihaz.
Granice: Yalnız alətlər və cihazlar sayılır; dərmanlar, məhlullar, sarğı materialları və insanlar sayılmır.
Osnovni popis: stetoskop; termometr; şprits; qayçı; tonometr; pinset; rentgen aparatı; ultrasəs aparatı; inhalyator; şpatel; elektrokardioqraf; otoskop; defibrilyator; pulsoksimetr; skalpel; glükometr; oftalmoskop; spirometr; avtoklav
Novi:
1. laringoskop
2. endoskop
3. kolposkop
4. dermatoskop
5. tibbi tərəzi (həkim tərəzisi)
6. boy ölçən (rostomer)
7. refleks çəkici (nevroloji çəkic)
8. maqnit-rezonans tomoqrafı (MRT)
9. kompüter tomoqrafı (KT)
10. elektroensefaloqraf (EEQ)
11. kateter
12. damcı sistemi (infuziya sistemi)
13. kvars lampası
14. mikroskop
15. klemm (hemostat)
16. turniket (jgut)
17. infuziya nasosu
18. ventilyator (süni tənəffüs aparatı)
19. oksigen konsentratoru
20. audiometr
21. diş güzgüsü
22. diş burğusu
23. ekskavator
24. tibbi lupa
25. kanül
26. kuvez
27. tibbi lampa
28. elektrokoaqulyator

### D21103_01 – Adını çək Qafqaz ölkələrində tanınan tibbi müalicə üsulunu və ya terapiyanı.
Granice: Yalnız müalicə üsulu, prosedur və ya terapiya sayılır. Dərman adları, xəstəlik adları, orqan adları, həkim ixtisasları və tibb peşələri sayılmır.
Osnovni popis: Akupunktur; Masaj; Cərrahiyyə; Fizioterapiya; Hijamə; Psixoterapiya; Homeopatiya; Radioterapiya; Kemoterapiya; Fitoterapiya; Balneoterapiya; Hemodializ; Osteopatiya; Hirudoterapiya; Lil terapiyası; Ozonoterapiya
Novi:
1. İnfuziya (damcı)
2. Transfuziya (qan köçürmə)
3. Peyvənd (vaksinasiya)
4. Lazer terapiyası
5. Elektroforez
6. UYT (UHF terapiya)
7. Maqnit terapiyası
8. Parafin terapiyası
9. Naftalan müalicəsi (Naftalan nefti ilə müalicə)
10. Kinezioterapiya
11. Müalicəvi bədən tərbiyəsi (MBT; LFK)
12. Ergoterapiya
13. Aromaterapiya
14. Apiterapiya
15. Kriyoterapiya
16. İmmunoterapiya
17. Hormonoterapiya
18. İnsulin terapiyası
19. Orqan transplantasiyası (transplantasiya)
20. Kök hüceyrə terapiyası
21. Hipnoterapiya
22. İnhalyasiya
23. Banka qoymaq (banka)
24. Hidroterapiya
25. Speleoterapiya (duz mağarası terapiyası)
26. Refleksoterapiya
27. Ultrasəs terapiyası
28. Hiperbarik oksigenləmə
29. Şok-dalğa terapiyası
30. Psixoanaliz

### D21302_01 – Adını çək Qafqazda, yəni Azərbaycanda, Gürcüstanda və Ermənistanda çox tanınan, əl ilə çəkilmiş klassik uşaq cizgi filminin adını.
Granice: Sayılır yalnız əl ilə çəkilmiş klassik uşaq cizgi filmləri (tam metrajlı və ya qısa). Kompüter animasiyası, cizgi serialları, kitablar və radio tamaşaları sayılmır.
Osnovni popis: Tom və Cerri; Ağqar və yeddi cırtdan; Pinokkio; Bambi; Dumbo; Vinni-Pux; Çeburaşka; Qarlı kraliça
Novi:
1. Bəli, indi gözlə! (Nu, pogodi; Nu pogodi)
2. Mauqli (Mowgli)
3. Karlson (Karlson damda yaşayır; Malış və Karlson)
4. Leopold pişik (Kot Leopold)
5. Üç Prostokvaşino (Prostokvaşinodan üç nəfər)
6. Krokodil Gena (Gena və Çeburaşka)
7. Çipollino
8. Çəkməli pişik
9. Bremen musiqiçiləri
10. Aslan Kral (Lion King)
11. Zoluşka (Sinderella)
12. Yatmış gözəl
13. Ələddin (Aladdin)
14. Gözəl və Heyvan
15. Balaca su pərisi (Ariel)
16. 101 Dalmatin
17. Alisa möcüzələr diyarında
18. Piter Pen
19. Robin Qud
20. Kolobok (Kalobok)
21. Kapitan Vrunqel (Vrungel)
22. Zolotoy klyuçik (Qızıl açar)
23. Neznayka (Bilməyən)
24. Mikki Mauz (Miki Maus)
25. Donald Dak

### D21306_01 – Adını çək Cənubi Qafqazda (Azərbaycan, Gürcüstan, Ermənistan) televiziyada göstərilmiş serialın adı, hansı əsasən xəstəxanada, məktəbdə, ofisdə, polis bölməsində və ya restoranda baş verir
Granice: Serial ən azı bir region ölkəsində televiziyada göstərilib və hadisələri iş yerində və ya məktəbdə cərəyan edir. Tək film, cizgi filmi və ya yalnız bir epizodun adı sayılmır; sezon nömrəsi və ya epizod adı da yararsızdır.
Osnovni popis: Qreyin anatomiyası; Ofis; Dr. Haus; Universitet; Scrubs; Brooklin 9-9; Interns
Novi:
1. Mətbəx (Kuxnya)
2. Mucize Doktor
3. Doktorlar
4. Arka Sokaklar
5. Hotel Eleon (Otel Eleon)
6. Zaytsevanın gündəliyi (Dnevnik doktora Zaytsevoy)
7. CSI (CSI: Kriminal)
8. Qanun və Nizam (Law & Order)
9. Təcili yardım (ER)
10. Kostyumlular (Suits)
11. Bones (Sümüklər)
12. NCIS
13. Yaxşı həkim (The Good Doctor)
14. Məktəb (Şkola)
15. Mentalist
16. Chicago Med
17. Mad Men
18. Parks and Recreation
19. Hekimoğlu

### D21404_01 – Adını çək festivala gedəndə özünlə gətirdiyin əşya.
Granice: Açıq havada festivalda və ya konsertdə lazım olan şəxsi əşyalar: çadır, yuxu ləvazimatı, geyim, işıq, gigiyena; yemək, içki və bilet sayılmır.
Osnovni popis: çadır; yuxu kisəsi; yataq döşəyi; fənər; baş fənəri; yağış plaşı; rezin çəkmə; günəş eynəyi; günəş kremi; papaq; termos; su butulkası; power bank; ilk yardım dəsti; dəsmal; tualet kağızı; ehtiyat paltar; katlanan stul; mini ventilyator; qulaq tıxacı; şişirilən balış
Novi:
1. arxa çantası (bel çantası)
2. yorğan
3. plaid
4. hamak
5. nəm salfetlər
6. diş fırçası
7. diş pastası
8. dezodorant
9. çətir
10. krossovka
11. sandal
12. bandana
13. sviter
14. kapüşonlu
15. ehtiyat batareyalar
16. su keçirməyən çanta
17. zibil torbası
18. çadır dirəkləri (çadır mıxları)
19. ağcaqanad spreyi (ağcaqanad əleyhinə vasitə)
20. şəxsi gigiyena vasitələri
21. fotoaparat
22. şəxsiyyət vəsiqəsi
23. şampun

### D22001_01 – Adını çək Qafqazda (Gürcüstan, Ermənistan, Azərbaycan) meşələrdə vəhşi yaşayan məməli, quş və ya sürünən heyvanı.
Granice: Yalnız təbii halda meşədə yaşayan vəhşi heyvanlar sayılır; ev heyvanları, şəhər quşları və açıq çöl heyvanları sayılmır.
Osnovni popis: Qonur ayı; Cır donuz; Qırmızı sincab; Maral; Cüyür; Vaşaq; Yabanı pişik; Ağacdələn; Fazan; Zağca
Novi:
1. Qurd (boz qurd)
2. Tülkü (dilkü)
3. Porsuq
4. Bəbir (Qafqaz bəbiri)
5. Yenot iti
6. Dovşan
7. Kirpi
8. Gəlincik
9. Yarasa
10. Qarğa
11. Quzğun
12. Bayquş
13. Ququ
14. Göyərçin (meşə göyərçini)
15. Qumru
16. Şahin
17. Qızılquş
18. Tərlan
19. Sığırçın
20. Qara leylək
21. Qafqaz qaraquşu
22. Mis ilan (adi mis ilan)
23. Yaşıl kərtənkələ
24. Yunan tısbağası
25. Meşə siçanı
26. Qafqaz dağ keçisi
27. Cəhrə

### D22001_02 – Adını çək Qafqazda (Gürcüstan, Ermənistan, Azərbaycan) quru çəmənlikdə (step) və ya səhrada vəhşi yaşayan heyvanı.
Granice: Yalnız təbii halda quru çəmənlikdə, step və ya səhrada yaşayan vəhşi heyvanlar sayılır; meşə, su və dağ heyvanları sayılmır.
Osnovni popis: Əqrəb; Kərtənkələ; Çöl dovşanı; Kirpi; Çöl qartalı; Gürzə; Tısbağa; Ceyran; Drofa
Novi:
1. Qurd (boz qurd)
2. Tülkü (dilkü)
3. Çaqqal
4. Susliq (yer dələsi)
5. Çöl siçanı
6. Tarla siçanı
7. Zolaqlı kaftar (zolaqlı hiyena)
8. Qulan
9. Çöl pişiyi
10. Kor siçan
11. Torağay
12. Kəklik
13. Bildirçin
14. Hüthüt
15. Arıquşu
16. Şahin
17. Qaraqurd hörümçəyi
18. Çəyirtkə
19. Qafqaz aqamı
20. Çöl kəkliyi

### D22002_01 – Adını çək ev və həyəti qorumaq üçün saxlanılan it cinsini.
Granice: Yalnız it cinsləri, qoruyucu it kimi tanınanlar. Qafqaz itləri və çoban itləri sayılmır.
Osnovni popis: Doberman; Rottweiler; Şnauzer; Boksyor; Mastif; Bulmastif; Fila Brasileiro; Dogo Argentino
Novi:
1. Alman dogu (dog)
2. Kane Korso (Cane Corso)
3. Neapolitan mastif (Mastino Napoletano)
4. Tibet mastifi
5. Boerboel
6. Bordo dogu (Dogue de Bordeaux)
7. Rus qara terrieri (Qara rus terrieri)
8. Risenşnauzer (Nəhəng şnauzer)
9. Buldoq (İngilis buldoqu)
10. Staffordşir terrier
11. Bullterrier
12. Moskva gözətçi iti
13. Tosa İnu
14. Presa Kanario
15. Hovawart
16. Leonberger
17. Eyredeyl terrier

### D22003_01 – Adını çək bayquş növünü.
Granice: Yalnız gecə ovlayan bayquşlar sayılır. Gündüz ovlayan qartal, şahin, tərlan və digər yırtıcılar sayılmır.
Osnovni popis: Qartal bayquş; Ağ bayquş; Qulaqlı bayquş; Kiçik bayquş; Meşə bayquşu; Ural bayquşu
Novi:
1. Qar bayquşu
2. Qısaqulaqlı bayquş
3. Balıq bayquşu
4. Cırtdan bayquş
5. Tüklüayaq bayquş
6. Boz bayquş

### D22004_03 – Adını çək Asiyada təbii yaşayan, regionun zooparklarında görə biləcəyin vəhşi heyvanı.
Granice: Sadəcə Asiyada təbii yaşayan vəhşi heyvanlar sayılır; Afrikadan və Amerikadan olan heyvanlar sayılmır.
Osnovni popis: Panda; Qaplan; Asiya fili; Asiya kərgədanı; Orangutan; Qibbon; Qırmızı panda; Qar pələngi; Hind tovuzu; Malayziya tapiri; Qar meymunu
Novi:
1. Bəbir (leopard)
2. Qara bəbir
3. Kral kobra
4. Kobra
5. Komodo varanı
6. Baktriya dəvəsi (iki donqarlı dəvə)
7. Yak
8. Himalay ayısı
9. Malay ayısı
10. Tənbəl ayı
11. Rezus meymunu
12. Makak
13. Buruntlu meymun
14. Siamang
15. Sika maralı
16. Muflon
17. Prjevalski atı
18. Saiqa
19. Qaviyal
20. Dəniz timsahı
21. Mandarin ördəyi
22. Qızıl qırqovul
23. Asiya aslanı
24. Qara ayı (Asiya qara ayısı)
25. Dəvə
26. Meymun

### D22005_02 – Adını çək Qafqazda çaylarda və göllərdə yaşayan balıq olmayan heyvanı.
Granice: Qurbağa, xərçəng, tısbağa, su samuru, qunduz, su ilanı və digər şirin su heyvanları sayılır; balıqlar və dəniz heyvanları sayılmır.
Osnovni popis: Su ayısı; Qunduz; Qurbağa; Çay xərçəngi; Su tısbağası; Su samuru; Su ilanı
Novi:
1. Göl qurbağası
2. Ağacqurbağası
3. Triton (taraqlı triton)
4. Zəli
5. Su ilbizi
6. Şirin su midiyası
7. Su siçanı
8. Nutriya
9. Bataqlıq tısbağası
10. Xəzər tısbağası
11. Qamış pişiyi
12. Su böcəyi
13. Üzmə böcəyi
14. Şirin su süngəri
15. Hidra
16. Planariya

### D22102_02 – Adını çək yeyildikdə insan üçün zəhərli olan bitkini.
Granice: Yalnız bitkilər, bitkinin bir hissəsi yeyildikdə və ya qəbul edildikdə zəhərli təsir göstərən növləri. Göbələklər, heyvanlar və tam zərərsiz bitkilər sayılmır.
Osnovni popis: Dəli ot; Qara ban; Mayıs zanbağı; Tis ağacı; Su şüyüdü
Novi:
1. Baldırğan (zəhərli baldırğan)
2. Oleandr
3. Qurdboğan (aconit)
4. Gənəgərçək
5. Tütün
6. Rəvənd yarpağı
7. Südləyən
8. Şümşad
9. Nərgiz (narcissus)
10. Digitalis
11. Sarmaşıq
12. Datura
13. Acı badam
14. Qara itüzümü

### D22103_01 – Adını çək yeyəndə zəhərlənməyə və ya ağır xəstələnməyə səbəb olan meşə göbələyini.
Granice: Sayılır yalnız yeyildikdə təhlükəli və ya ölümcül olan göbələk növləri; sadəcə yeyilməyən, acı və ya xoşagəlməz göbələklər və ümumi "zəhərli göbələk" ifadəsi sayılmır.
Osnovni popis: ölüm mələk göbələyi; qırmızı xallı milçək göbələyi; ağ mələk; panter göbələyi; şeytan göbələyi; yalançı morel; qusduran russula; qabıqlı galerina; lifli göbələk
Novi:
1. yalançı bal göbələyi
2. qalın donuz göbələyi
3. zəhərli çətir göbələyi
4. sarı dərili şampinyon
5. dağ hörümçək göbələyi
6. ağ klitosibe
7. pələng sıra göbələyi
8. limon rəngli mələk

### D22105_02 – Adını çək bostan ailəsinə aid olan bitkini və ya onun meyvəsini.
Granice: Sayılır: bostan ailəsinə (qarpız, balqabaq, xiyar və s.) aid olan bitkilər və onların meyvələri. Bu ailəyə aid olduğu tanınmayan bitkilər sayılmır.
Osnovni popis: qarpız; yemiş; balqabaq; xiyar; kabak; lif
Novi:
1. qovun
2. kabaçki
3. patisson
4. kornişon
5. kantalup
6. acı qovun
7. lufa
8. şüşə qabağı
9. ilan xiyarı
10. bal qovunu

### D22105_03 – Adını çək çay kimi dəmləmək üçün yarpağı və ya çiçəyi istifadə olunan bitkini.
Granice: Sayılır: qara və yaşıl çay kolunun yarpağı sayılmır; yalnız bitki mənşəli, dəmləmə üçün istifadə olunan bitkilər sayılır.
Osnovni popis: nanə; adaçayı; itburnu; qızılgül; papatya; kəklikotu; limon nanəsi; qarağat yarpağı; İvan çayı
Novi:
1. cökə çiçəyi (cökə)
2. gicitkən
3. dağ çayı
4. oreqano
5. hibiskus (karkade)
6. moruq yarpağı
7. çiyələk yarpağı
8. lavanda
9. rozmarin
10. əlteya
11. alıç
12. yasəmən
13. kalendula
14. yerba mate
15. rooibos

### D22105_04 – Adını çək Qafqazda ənənəvi olaraq xəstəliklərin müalicəsində istifadə olunan dərman bitkisini.
Granice: Sayılır: ənənəvi və ya bitki mənşəli dərman kimi tanınan bitkilər. Hazır dərman tabletləri və zəhərli bitkilər sayılmır.
Osnovni popis: alo; zəncəfil; ardıc; rəvənd
Novi:
1. papatya
2. nanə
3. adaçayı
4. kəklikotu
5. itburnu
6. gicitkən
7. sarımsaq
8. soğan
9. bağayarpağı
10. dəniz iydəsi
11. kalendula
12. evkalipt
13. lavanda
14. zerdeçal
15. biyan kökü
16. dəvətikanı
17. cökə
18. valeriana
19. zirinc
20. dəvədabanı

### D22106_01 – Adını çək Qafqazda yabanı kol və ağaclarda bitən meyvə növünü.
Granice: Yalnız yabanı bitən kol və ağacların meyvələri (itburnu, əzgil və s.). Bağda becərilən meyvələr (alma, armud, üzüm, gilas) və qoz-fındıq sayılmır.
Osnovni popis: itburnu; əzgil; dəniz itburnu; yabanı gavalı; böyürtkən; moruq; zirinc; üvəz; ardıc; yabanı armud; yabanı alma; zoğal; alça; tut
Novi:
1. qaragilə
2. yabanı çiyələk (meşə çiyələyi)
3. alıç (yemişan)
4. yabanı üzüm
5. əncir
6. nar
7. heyva
8. sumaq
9. qızılcıq
10. quş gilası
11. xurma

### D22203_01 – Adını çək məktəb fizikasında öyrənilən adlı qanunu, prinsipi və ya hadisəni.
Granice: Yalnız fizikada adı bir alimin və ya hadisənin adı ilə verilən qanun, prinsip və ya effekt sayılır; vahidlər, cihazlar və adsız anlayışlar (məsələn, sürtünmə, rezonans) sayılmır.
Osnovni popis: Om qanunu; Nyuton qanunları; Arximed qanunu; Kulon qanunu; Doppler effekti; Paskal prinsipi; Boyl-Mariott qanunu; Bernulli prinsipi; Huk qanunu; Faradey qanunu; Kirxhof qanunları; Fotoelektrik effekt; Kepler qanunları; Lenz qanunu; Snell qanunu; Ørsted effekti; Gey-Lüssak qanunu
Novi:
1. Amper qanunu
2. Coul-Lens qanunu (Coul qanunu)
3. Maksvell tənlikləri
4. Lorens qüvvəsi
5. Şarl qanunu
6. Dalton qanunu
7. Avoqadro qanunu
8. Qauss qanunu
9. Bio-Savar qanunu
10. Brown hərəkəti
11. Venturi effekti
12. Magnus effekti
13. Qalileyin nisbilik prinsipi
14. Hüygens prinsipi
15. Ümumdünya cazibə qanunu
16. Fuko sarkacı
17. Nyuton halqaları
18. Eynşteynin nisbilik nəzəriyyəsi
19. Heyzenberq qeyri-müəyyənlik prinsipi
20. Kompton effekti
21. Zeeman effekti
22. Xol effekti
23. Seebek effekti
24. Peltye effekti
25. Pauli prinsipi
26. Ferma prinsipi
27. Stefan-Bolsman qanunu
28. Vin qanunu
29. Henri qanunu
30. Raul qanunu
31. Fik qanunu
32. Furye qanunu
33. Hubl qanunu
34. Meysner effekti
35. Bor postulatları

### D22405_01 – Adını çək Asiya, Afrika və ya Amerikada yaranmış və Qafqazda tanınan dünya dilini.
Granice: Yalnız Asiya, Afrika və ya Amerikada yaranmış dillər sayılır. Avropa mənşəli dillər (ingilis, fransız, ispan, portuqal, rus və s.) və dialektlər sayılmır.
Osnovni popis: Ərəb dili; Fars dili; Çin dili; Hind dili; İvrit dili; Yapon dili; Koreya dili; Urdu dili; Vyetnam dili; Malay dili; Suahili dili; Bəngal dili
Novi:
1. Türk dili
2. İndoneziya dili
3. Sanskrit dili
4. Özbək dili
5. Qazax dili
6. Türkmən dili
7. Monqol dili
8. Tay dili
9. Tamil dili
10. Pəncab dili
11. Nepal dili
12. Kürd dili
13. Tibet dili
14. Kanton dili
15. Keçua dili
16. Qırğız dili
17. Tacik dili
18. Filippin dili (taqaloq dili)
19. Telugu dili
20. Marathi dili
21. Pəştu dili
22. Dari dili
23. Amhar dili
24. Hausa dili
25. Yoruba dili
26. Zulu dili
27. Somali dili
28. Quarani dili
29. Nahuatl dili
30. Maya dili
31. Birma dili
32. Kxmer dili
33. Lao dili
34. Sinhal dili
35. Aramey dili
36. Uyğur dili
37. Malaqasi dili
38. Navaxo dili

### D20401_02 – Adını çək Qafqazda yüksək dağlarda yerləşən və piyada yolla çatılan gölü.
Granice: Yüksək dağ gölləri, ora əsasən piyada yürüşlə və ya cığırla çatılır; avtomobil yolu ilə asan çatılan, şəhərin yanındakı göllər sayılmır.
Osnovni popis: Koruldi; Kari gölü; Gilli gölü
Novi:
1. Abudelauri gölləri (Abudelauri)
2. Keli gölü
3. Qaragöl
4. Böyük Alagöl

### D21006_01 – Adını çək Cənubi Qafqazda (Azərbaycan, Ermənistan, Gürcüstan) məişət elektronikası və ev texnikası satan tanınmış mağaza və ya mağaza şəbəkəsinin adını.
Granice: Yalnız konkret mağaza və ya mağaza şəbəkəsinin adı. Ümumi sözlər ("elektronika dükanı") və istehsalçı markaları (Samsung, Bosch) sayılmır.
Osnovni popis: Kontakt Home; İrşad
Novi:
1. Baku Electronics (Bakı Elektronika)
2. Soliton
3. Optimal Electronics (Optimal)
4. Zoomer
5. Elit Electronics (Elite Electronics)
6. Zigzag
7. VLV

### D21401_01 – Adını çəkin Qafqazda və rus dilli məkanda tanınan oğlan və qız pop qruplarını
Granice: Gənc müğənnilərdən ibarət pop qrupları (oğlan və ya qız qrupları) sayılır. Solo müğənnilər, qarışıq qruplar və tanınmayan yerli qruplar sayılmır.
Osnovni popis: Serebro; VIA Gra; Blestyashchie; Nu Virgos
Novi:
1. t.A.T.u. (Tatu)
2. Backstreet Boys
3. Spice Girls
4. One Direction
5. BTS
6. BLACKPINK
7. Ivanushki International (İvanuşki)
8. NSYNC
9. Take That
10. Westlife
11. Destiny's Child
12. Little Mix
13. Pussycat Dolls
14. Na-Na
15. Hi-Fi
16. Vintage
17. EXO
18. TWICE
19. Boyzone
20. Girls' Generation
21. Fifth Harmony
22. Jonas Brothers
23. MBAND
24. Super Junior
25. Red Velvet
26. Girls Aloud
27. Sugababes
28. Atomic Kitten
29. Karamel
30. Tekhnologiya

### D21804_01 – Adını çəkin: Armeniya, Azərbaycan və ya Gürcüstan milli komandasında oynamış qapıçılar.
Granice: Sayılır: qapıçı, ən azı bir oyunda Armeniya, Azərbaycan və ya Gürcüstan milli komandasında oynamış futbolçu. Sayılmır: yalnız klub səviyyəsində oynamış qapıçılar və başqa ölkə komandaları.
Osnovni popis: Roman Berezovski; Kamran Ağayev; Giorgi Loria
Novi:
1. Giorgi Mamardashvili (Gioqi Mamardaşvili)
2. Dmitri Kramarenko
3. Salahat Ağayev
4. Emil Balayev
5. Jahangir Hasanzadə
6. Nukri Revishvili
7. Zaza Revishvili
8. Giorgi Makaridze
9. Giorgi Lomaia
10. Roin Kvaskhvadze
11. Ognjen Čančarević
12. Gevorg Kasparov
13. Arsen Beglaryan
14. Zaven Badoyan

### D22003_02 – Adını çək kənd həyətlərində və bağlarda insanların yaxınlığında yaşayan vəhşi quşu.
Granice: Əhli quşlar (toyuq, ördək, hinduşka, ev göyərçini) sayılmır. Yalnız təbii yaşayan vəhşi quşlar sayılır.
Osnovni popis: Leylək; Qaranquş; Bülbül; Qaratoyuq
Novi:
1. Sərçə
2. Qumru
3. Qarğa
4. Ququ
5. Hüthüt
6. Ağacdələn
7. Zağca
8. Torağay
9. Bayquş
10. Quzğun
11. Qara qarğa
12. Dağ sərçəsi
13. Qara leylək

### D22005_03 – Adını çək Qafqazda rast gəlinən böcək növünü.
Granice: Hər hansı böcək növü (Coleoptera) sayılır, o cümlədən bağda və tarlada rast gəlinən böcəklər; qarışqa, arı, çəyirtkə və kəpənək sayılmır.
Osnovni popis: Peyin böcəyi; Mayıs böcəyi; Xallı böcək; Kolorado böcəyi
Novi:
1. Maral böcəyi
2. Uğur böcəyi (mələk böcəyi)
3. Qabıqyeyən böcək
4. Yarpaq böcəyi
5. Qara böcək
6. Kərgədan böcəyi
7. Işıq böcəyi
8. İyun böcəyi
9. Çuğundur böcəyi
10. Üzmə böcəyi
11. Taxıl böcəyi
12. Un böcəyi
13. Herkules böcəyi
14. Karabus

### D22102_01 – Adını çək taxıl və digər əkin tarlalarında vəhşi bitən çiçəyi.
Granice: Yalnız tarlalarda, əkinlərin arasında vəhşi bitən çiçəklər. Bağ çiçəkləri, çəmənlik çiçəkləri (dağ və ya yayla çəmənlikləri) və əkilmiş çiçəklər sayılmır.
Osnovni popis: Qırmızı xaşxaş; Papatya; Mavi peyğəmbərçiçəyi; Göy kəpənəkgülü
Novi:
1. Çöl sarmaşığı (Sarmaşıq; Tarla sarmaşığı)
2. Yabanı xardal (Çöl xardalı)
3. Yabanı turp (Çöl turpu)
4. Tarla bənövşəsi (Çöl bənövşəsi; Üçrəngli bənövşə)
5. Qırmızı adonis (Tarla adonisi; Adonis)
6. Çöl dəlfiniumu (Dəlfinium; Çöl qaratoxumu)
7. Qanqal (Çöl qanqalı)
8. Çobançantası
9. Südləyən (Çöl südləyəni)
10. Çöl noxudu (Vəhşi noxud)

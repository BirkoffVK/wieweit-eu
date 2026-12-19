# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga NORD

Igra: Interrail liga NORD – igrači iz regije (SE, NO, DK, FI, IS, EE, LV, LT, FO); odgovori na švedskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na švedskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0101_01 – Nämn floder som rinner genom minst två länder i Norden och Baltikum.
Granice: Floden måste passera minst en nationsgräns mellan två av regionens länder; floder som bara ligger i ett regionland eller bara rinner till Ryssland eller Vitryssland räknas inte.
Osnovni popis: Torneälven; Muonioälven; Tana älv; Klarälven; Näätämöjoki; Venta
Novi:
1. Kemijoki
2. Neman (Nemunas; Memel)
3. Lielupe
4. Mūša (Musa)
5. Daugava (Västra Dvina)
6. Gauja (Koiva)
7. Salaca (Salatsi)
8. Pededze (Pedetsi)
9. Narva älv (Narva; Narova)
10. Pasvikelva (Paatsjoki)
11. Svētė
12. Šventoji
13. Mēmele
14. Mūša-Nemunėlis
15. Nemunėlis
16. Iecava
17. Ogre

### D0103_01 – Nämn en ort i regionen vars namn innehåller ett ord för vatten, sjö, brunn eller källa på något av språken i regionen.
Granice: Räknas: städer, samhällen och byar. Ej sjöar, floder, berg eller länsnamn som bara är ett utvidgat namn för en sjö.
Osnovni popis: Järvenpää; Vesilahti; Søby; Søndersø; Sjöbo; Vattholma; Vandel; Vatne; Ezere; Vandžiogala; Järvakandi; Ežerėlis
Novi:
1. Vesanto
2. Vetil
3. Brunnby
4. Kaivola
5. Lähteenmäki
6. Källby
7. Kildebrønde
8. Vandsted
9. Vatnsleysa
10. Vestmanna
11. Ezerkalns
12. Vandenys
13. Tammisaari
14. Brønderslev
15. Järvsö
16. Järvelä
17. Järvikylä
18. Vatnsendi
19. Kaldbak

### D0106_01 – Nämn en stad vars historiska centrum eller gamla stad står på UNESCO:s världsarvslista.
Granice: Svaret ska vara en stad i Norden eller Baltikum (DK, EE, FI, FO, IS, LT, LV, NO, SE) där det historiska centrumet är världsarv. Hela staden behöver inte vara världsarv, men det historiska centrumet måste vara det. Världsarv som bara är ett fort, en kyrka, en gruva eller ett landskap utan stadskärna räknas inte.
Osnovni popis: Tallinn; Riga; Visby; Vilnius; Bergen; Røros; Rauma; Karlskrona; Christiansfeld
Novi:
1. Kuldīga (Kuldiga)

### D0201_01 – Nämn en ö som tillhör ett land i regionen.
Granice: Namngiven ö av valfri storlek i hav, sjö eller älv. Själva länderna räknas inte, inte Grönland och inte öar utanför regionen.
Osnovni popis: Gotland; Öland; Bornholm; Själland; Fyn; Åland; Saaremaa; Hiiumaa; Lolland; Falster; Møn; Ærø; Samsø; Fanø; Muhu; Ruhnu; Spetsbergen; Jan Mayen; Senja; Hinnøya; Andøya; Kemiönsaari; Hailuoto; Ruissalo; Kökar; Heimaey; Grímsey; Viðey; Flatey; Streymoy; Eysturoy; Vágar; Suðuroy; Kalsoy; Mykines
Novi:
1. Bornholms Christiansø (Christiansø)
2. Frederiksø
3. Anholt
4. Læsø
5. Endelave
6. Tunø
7. Sejerø
8. Omø
9. Langeland
10. Tåsinge
11. Femø
12. Fur
13. Mors
14. Rømø
15. Mandø
16. Sylt
17. Als
18. Amager
19. Saltholm
20. Ven (Hven)
21. Orust
22. Tjörn
23. Marstrand
24. Hisingen
25. Öckerö
26. Gotska Sandön
27. Fårö
28. Ornö
29. Utö
30. Dalarö
31. Värmdö
32. Vaxholm
33. Sandhamn
34. Möja
35. Blidö
36. Föglö
37. Kumlinge
38. Vårdö
39. Brändö
40. Lemland
41. Lumparland
42. Eckerö
43. Seili
44. Nagu (Nauvo)
45. Korpo (Korppoo)
46. Houtskär (Houtskari)
47. Iniö
48. Pargas
49. Kimitoön
50. Mainland (Fasta Åland)
51. Kihnu
52. Vormsi
53. Naissaar
54. Aegna
55. Prangli
56. Abruka
57. Vilsandi
58. Kassari
59. Osmussaar
60. Kuressaare
61. Piirissaar
62. Kuršių nerija
63. Rusnė
64. Juodkrantė
65. Mon
66. Vågsøy
67. Karmøy
68. Stord
69. Bømlo
70. Tysnes
71. Osterøy
72. Askøy
73. Sotra
74. Austevoll
75. Frøya
76. Hitra
77. Smøla
78. Tautra
79. Hvaler
80. Tjøme
81. Nøtterøy
82. Veierland
83. Lofoten
84. Austvågøya
85. Vestvågøya
86. Flakstadøya
87. Moskenesøya
88. Hadseløya
89. Langøya
90. Magerøya
91. Sørøya
92. Seiland
93. Kvaløya
94. Ringvassøya
95. Rolvsøy
96. Tromsøya
97. Bjørnøya
98. Hopen
99. Nordaustlandet
100. Edgeøya
101. Barentsøya
102. Prins Karls Forland
103. Vestmannaeyjar
104. Surtsey
105. Hrísey
106. Hjalteyri
107. Kolbeinsey
108. Vigur
109. Papey
110. Skúvoy
111. Sandoy
112. Hestur
113. Koltur
114. Nólsoy
115. Stóra Dímun
116. Svínoy
117. Viðoy
118. Fugloy
119. Borðoy
120. Nordøyar
121. Vaga
122. Lilla Karlsö
123. Stora Karlsö
124. Hanö
125. Visingsö
126. Svartö
127. Bjorkö
128. Ruotsinsalmi
129. Suomenlinna (Sveaborg)
130. Korkeasaari
131. Seurasaari
132. Lauttasaari
133. Santahamina
134. Vallisaari
135. Valko
136. Kotka
137. Hamina
138. Valamo

### D0202_01 – Nämn en sjö i Europa som ligger på gränsen mellan två eller flera länder.
Granice: Sjön ska delas av minst två länder; sjöar som bara ligger inom ett land räknas inte, och floder eller sjöar utanför Europa godkänns inte.
Osnovni popis: Bodensjön; Genèvesjön; Lago Maggiore; Luganosjön; Ohridsjön; Prespasjön; Neusiedlersjön; Skutarisjön; Peipsisjön; Doiransjön; Drūkšiai
Novi:
1. Pskovsjön (Pihkva järv)
2. Dridzis (Drisvjaty)
3. Treriksröset (Goldajärvi)

### D0203_01 – Nämn en huvudstad i Europa som ligger direkt vid en flod.
Granice: Ett europeiskt land med en nationell huvudstad som ligger vid en flod (t.ex. Donau, Seine, Themsen, Spree). Huvudstäder vid hav, sjö eller kanal räknas inte.
Osnovni popis: Wien; Budapest; Paris; London; Berlin; Prag; Rom; Belgrad; Bratislava; Warszawa; Moskva; Kiev; Riga; Dublin; Lissabon; Vilnius; Madrid; Bukarest; Bern; Luxemburg; Zagreb; Ljubljana; Sarajevo; Minsk; Skopje; Chișinău
Novi:
1. Vaduz
2. Podgorica
3. Tirana
4. Sofia
5. Kišinev
6. Oslo
7. Tórshavn
8. Vatikanstaten
9. Edinburgh
10. Cardiff
11. Amsterdam
12. Bryssel
13. Valletta

### D0204_01 – Nämn en grekisk ö som turister från Norden och Baltikum brukar resa till.
Granice: Alla grekiska öar som turister besöker räknas, stora som små; fastlandet och öar utanför Grekland räknas inte.
Osnovni popis: Kreta; Rhodos; Korfu; Santorini; Mykonos; Kos; Zakynthos; Lefkas; Kefalonia; Ithaka; Naxos; Paros; Samos; Lesbos; Chios; Skiathos; Skopelos; Hydra; Aegina; Milos; Ios; Thassos; Evia; Paxos; Symi; Patmos; Karpathos; Kalymnos; Syros; Antiparos; Folegandros; Sifnos; Serifos; Alonissos; Kythira; Leros; Poros; Spetses
Novi:
1. Amorgos
2. Andros
3. Tinos
4. Kea
5. Koufonisia
6. Lipsi
7. Nisyros
8. Tilos
9. Halki (Chalki)
10. Kastellorizo
11. Astypalea
12. Ikaria
13. Limnos
14. Samothraki
15. Skyros
16. Kimolos
17. Anafi
18. Donoussa
19. Schinoussa
20. Iraklia
21. Salamina
22. Agistri
23. Meganisi
24. Antipaxos
25. Kalamos
26. Gavdos
27. Spinalonga
28. Elafonisos
29. Dia
30. Delos
31. Pserimos

### D0205_01 – Nämn en av Europas längsta floder.
Granice: Namngivna floder som rinner i Europa, även om de bara delvis ligger där. Sjöar, kanaler och bäckar räknas inte.
Osnovni popis: Volga; Donau; Ural; Dnepr; Don; Pechora; Kama; Oka; Dnjestr; Rhen; Elbe; Visla; Oder; Loire; Tajo; Rhône; Ebro; Theiss
Novi:
1. Svir
2. Vjatka (Vyatka)
3. Belaja (Bjelaja)
4. Sura
5. Vetluga
6. Mezen
7. Nördliga Dvina (Severnaja Dvina)
8. Vytjegda (Vychegda)
9. Onega
10. Neva
11. Västra Dvina (Daugava)
12. Njemen (Nemunas; Neman)
13. Sjeverskij Donets (Donets)
14. Po
15. Garonne
16. Seine
17. Maas (Meuse)
18. Mosel
19. Main
20. Neckar
21. Inn
22. Drava
23. Sava
24. Morava
25. Maritsa (Evros)
26. Vardar
27. Prut
28. Siret
29. Olt
30. Douro (Duero)
31. Guadiana
32. Guadalquivir
33. Shannon
34. Severn
35. Themsen
36. Glomma
37. Göta älv
38. Klarälven
39. Dalälven
40. Ångermanälven
41. Kemijoki
42. Torne älv
43. Indalsälven
44. Ume älv
45. Luleälven
46. Kalix älv
47. Vuoksi
48. Samara
49. Tsna
50. Sosva
51. Ilek
52. Terek
53. Kuban
54. Sula
55. Desna
56. Pripjat
57. Bug
58. Sozh

### D0301_01 – Nämn ett vägmärke eller en vägmarkering som förare ser på vägarna i Norden eller Baltikum
Granice: Räknas: trafikmärken och vägmarkeringar, med betydelse eller vanligt namn. Räknas inte: vägnummer, ortnamnsskyltar och fordon.
Osnovni popis: Stopp; Väjningsplikt; Förbud mot infart; Övergångsställe; Cykelbana; Gångfartsområde; Varning för vilt; Vägarbete; Hastighetsbegränsning; Parkering förbjuden; Heldragen linje; Omkörningsförbud; Motorväg; Företrädesväg; Cirkulationsplats; Enkelriktad väg; Varning för halka; Renvarning; Vägbula
Novi:
1. Varning för älg (Älgvarning)
2. Varning för rådjur
3. Varning för fotgängare
4. Varning för barn
5. Varning för cyklister
6. Varning för korsning
7. Varning för farlig kurva (Farlig kurva)
8. Varning för slirig väg
9. Varning för järnvägskorsning (Järnvägskorsning)
10. Förbud mot lastbilar
11. Förbud mot trafik med motorfordon
12. Förbud mot cykel
13. Stannande förbjudet (Förbud att stanna)
14. Förbud mot U-sväng
15. Slut på hastighetsbegränsning
16. Påbjuden körriktning
17. Tättbebyggt område (Tätort)
18. Bussfil
19. Cykelfält
20. Gång- och cykelbana
21. Mittlinje
22. Kantlinje
23. Stopplinje
24. Väjningslinje
25. Hajtänder
26. Gågata
27. Rekommenderad hastighet
28. Rastplats
29. Cykelöverfart
30. Fartkamera
31. Dubbdäcksförbud

### D0302_01 – Nämn ett yrke som någon har på tåg eller på en järnvägsstation.
Granice: Yrken som arbetar direkt med tåg, stationer eller spåren; inte chefer på huvudkontor och inte företagsnamn.
Osnovni popis: Lokförare; Tågvärd; Trafikledare; Biljettförsäljare; Banarbetare; Biljettkontrollant; Stationsvärd; Signalmontör; Rangerare; Vagnstädare
Novi:
1. Spårvagnsförare
2. Tågklarerare
3. Växlare
4. Banvakt
5. Stationsmästare
6. Tågvärdinna
7. Tågpersonal
8. Reparatör av järnvägsfordon
9. Underhållstekniker
10. Rälsmontör
11. Kontaktledningsmontör
12. Vagnvärd
13. Städare
14. Informatör
15. Förare
16. Tågbiträde
17. Servicepersonal
18. Bangårdsarbetare
19. Tågkontrollant
20. Spårvakt
21. Lokvårdare
22. Rälssvetsare
23. Banmästare

### D0303_01 – Nämn en del till bilen, inuti eller utanför.
Granice: Vilken som helst del eller tillbehör till en personbil räknas, inne eller ute; bilmärken, modellnamn och förbrukningsvaror som bensin räknas inte.
Osnovni popis: Däck; Ratt; Motor; Broms; Backspegel; Sidospegel; Vindruta; Bakruta; Dörr; Säte; Säkerhetsbälte; Krockkudde; Strålkastare; Bakljus; Blinkers; Torkarblad; Växellåda; Växelspak; Gaspedal; Bromspedal; Handbroms; Koppling; Motorhuv; Bagagelucka; Dragkrok; Takräcke; Takbox; Avgasrör; Ljuddämpare; Katalysator; Fälg; Stötdämpare; Batteri; Radio; Tändstift; Kylare; Generator; Startmotor; Dörrhandtag; Dimljus; Stoppljus; Registreringsskylt; Soltak; Choke; Askkopp
Novi:
1. Spoiler
2. Kofångare
3. Skärm
4. Instrumentbräda
5. Hastighetsmätare
6. Varvräknare
7. Handskfack
8. Mittkonsol
9. Hatthylla
10. Solskydd
11. Nackstöd
12. Mugghållare
13. Cigarettändare
14. Baksäte
15. Bakrutetorkare
16. Tanklock
17. Bränsletank
18. Reservhjul
19. Domkraft
20. Varningstriangel
21. Hjulmutter
22. Navkapsel
23. Bromsskiva
24. Bromsbelägg
25. Bromsok
26. Kardanaxel
27. Differential
28. Backljus
29. Parkeringsljus
30. Helljus
31. Halvljus
32. Antenn
33. Rattlås
34. Barnstol
35. Fotmatta
36. Spolarvätska
37. Luftfilter
38. Oljefilter

### D0402_01 – Nämn bergspass i Norden och Baltikum som korsas av väg eller järnväg.
Granice: Namngivna bergspass (t.ex. fjällpass, heder, vägpass) i Norden eller Baltikum där väg eller järnväg går över. Inte hela bergskedjor (som Kölen) och inte enskilda toppar.
Osnovni popis: Storlien; Haukeli; Filefjell; Sognefjellet; Valdresflye; Hellisheiði; Holtavörðuheiði; Öxnadalsheiði; Kjölur
Novi:
1. Strynefjellet
2. Hemsedalsfjellet
3. Dovrefjell
4. Saltfjellet
5. Mosfellsheiði
6. Þrengslin
7. Lyngdalsheiði
8. Fjarðarheiði
9. Oddsskarð
10. Breiðdalsheiði
11. Dynjandisheiði
12. Hrafnseyrarheiði
13. Steingrímsfjarðarheiði
14. Vatnsskarð
15. Kvænangsfjellet
16. Sälen
17. Bjorli
18. Vikafjellet
19. Hardangervidda

### D0402_02 – Nämn namngivna glaciärer i Europa.
Granice: Namngivna glaciärer (isfält, iskupoler, utflöden) i valfritt europeiskt land, även Island, Norge, Svalbard, Schweiz, Österrike, Frankrike eller Italien. Inte bara isberg, inte fjäll och inte enbart glaciärsjöar.
Osnovni popis: Vatnajökull; Langjökull; Mýrdalsjökull; Hofsjökull; Aletschgletscher; Mer de Glace; Rhônegletscher; Pasterze; Jostedalsbreen; Folgefonna; Svartisen; Nigardsbreen; Austfonna; Breiðamerkurjökull
Novi:
1. Snæfellsjökull
2. Eyjafjallajökull
3. Drangajökull
4. Eiríksjökull
5. Þórisjökull
6. Tungnafellsjökull
7. Kaldaklofsjökull
8. Skaftafellsjökull
9. Svínafellsjökull
10. Falljökull
11. Fjallsjökull
12. Skeiðarárjökull
13. Engabreen
14. Briksdalsbreen
15. Kjenndalsbreen
16. Hardangerjøkulen
17. Okstindbreen
18. Storglaciären
19. Kebnekaise
20. Sulitelma
21. Rabots glaciär
22. Mikkaglaciären
23. Isfallsglaciären
24. Kronebreen
25. Monacobreen
26. Nordenskiöldbreen
27. Brasvellbreen
28. Gornergletscher
29. Fiescher
30. Unteraargletscher
31. Marmolada
32. Hintertuxer
33. Pitztaler
34. Stubaier
35. Presena
36. Vernagtferner
37. Hintereisferner

### D0403_01 – Nämn en ö i en sjö eller älv i Norden eller Baltikum.
Granice: Namngivna öar i sötvatten (sjöar eller floder); öar i havet, fjordar och kustöar räknas inte.
Osnovni popis: Visingsö; Ekerö; Frösön; Kållandsö; Hammarö; Adelsö; Björkö; Torsö; Färingsö; Selaön; Munsö; Piirissaar; Linnansaari
Novi:
1. Lovön
2. Kärsön
3. Sollerön
4. Helgøya
5. Ķīpsala
6. Zaķusala
7. Lucavsala
8. Trakai slottsö (Trakai ö)
9. Svartsjölandet

### D0404_01 – Nämn en känd kulle, klippa eller utsiktspunkt nära en stad i Norden eller Baltikum.
Granice: Namngiven kulle, klippa eller utsiktsplats som ligger i eller nära en stad; långa bergskedjor och skogsområden räknas inte.
Osnovni popis: Holmenkollen; Fløyen; Ulriken; Esja; Toompea; Gediminas-kullen; Öskjuhlíð; Ekeberg; Storsteinen; Toomemägi; Puijo; Žaliakalnis; Pyynikki
Novi:
1. Trijų Kryžių kalnas (Tre kors kulle)
2. Frognerseteren
3. Grefsenkollen
4. Vettakollen
5. Tryvann
6. Skinnarviksberget
7. Mosebacke
8. Vita bergen
9. Ramberget
10. Skansen Kronan
11. Vartiovuori
12. Observatoriekullen
13. Kohtuotsa
14. Patkuli
15. Aleksotas
16. Kalnų parkas
17. Himmelbjerget
18. Åreskutan

### D0405_01 – Nämn ett namngivet våtmarksområde, mosse, kärr eller flodmynningsdelta i regionen.
Granice: Ett konkret, namngivet område i ett av de nio länderna; inte bara allmänna ord som "våtmark", "mosse" eller "delta", och inte sjöar utan våtmarksdel.
Osnovni popis: Store Mosse; Hornborgasjön; Tåkern; Vejlerne; Vadehavet; Tipperne; Liminganlahti; Patvinsuo; Soomaa; Matsalu; Viru raba; Žuvintas; Čepkeliai; Nemunas delta; Teiči; Ķemeri; Lubāns; Þjórsárver; Sølendet; Torneälvens delta
Novi:
1. Hjälstaviken
2. Kvismaren
3. Getterön
4. Sjaunja
5. Kristianstads Vattenrike (Vattenriket)
6. Skjern Enge
7. Lille Vildmose
8. Nordre Øyeren
9. Åkersvika
10. Mývatn
11. Endla
12. Nigula
13. Alam-Pedja
14. Engure
15. Cenas tīrelis
16. Rėkyva
17. Aukštumala
18. Kuršių marios (Kuriska lagunen)
19. Nissum Fjord
20. Ulvedybet
21. Siikalahti
22. Hirvisuo
23. Kemerimossen
24. Ķemeru tīrelis
25. Pape

### D0406_01 – Nämn ett hav, en vik eller en bukt i Norden eller Baltikum.
Granice: Namngivna hav, vikar och bukter i regionen; sjöar, floder och fjordar räknas inte.
Osnovni popis: Östersjön; Nordsjön; Kattegatt; Skagerrak; Finska viken; Bottniska viken; Rigabukten; Bottenhavet; Norska havet; Barentshavet; Ålands hav; Pärnubukten; Hanöbukten; Faxaflói; Väinameri
Novi:
1. Öresund
2. Kvarken
3. Skärgårdshavet
4. Suur väin
5. Kalmarsund
6. Breiðafjörður
7. Húnaflói
8. Skjálfandi
9. Öxarfjörður
10. Limfjorden
11. Storebælt (Stora Bält)
12. Lillebælt (Lilla Bält)
13. Vestfjorden
14. Varangerfjorden
15. Grönlandshavet
16. Vita havet
17. Kielbukten
18. Gdanskbukten
19. Narvabukten

### D0501_01 – Nämn något man brukar packa i resväskan inför en strandsemester.
Granice: Föremål och kläder som man tar med sig för att bada eller ligga på stranden; mat och dryck räknas inte.
Osnovni popis: Badkläder; Bikini; Solkräm; Solglasögon; Handduk; Flip-flops; Solhatt; Shorts; T-shirt; Sandaler; Myggmedel; After sun; Laddare; Kamera; Hörlurar; Vattenflaska; Sommarklänning; Pareo; Strandväska; Simglasögon; Kortlek; Plastpåse för blöta kläder
Novi:
1. Badbyxor
2. Badrock
3. Strandlakan
4. Strandstol
5. Parasoll
6. Badboll
7. Badring
8. Armpuffar
9. Luftmadrass
10. Strandleksaker
11. Hink och spade
12. Strandtält
13. Kylväska
14. Termos
15. Läsplatta
16. Bok
17. Solstol
18. Sololja
19. Keps
20. Badskor
21. Snorkel
22. Dykmask
23. Fenor
24. Insektsspray
25. Strandkorg

### D0502_01 – Nämn ett land utanför Europa dit många från Norden och Baltikum reser på semester.
Granice: Ett helt land utanför Europa. Europeiska länder och europeiska öar, till exempel Turkiet, Cypern och Kanarieöarna, räknas inte. Regioner och delstater räknas inte.
Osnovni popis: Thailand; Egypten; Marocko; Förenade arabemiraten; Mexiko; Indonesien; USA; Dominikanska republiken; Kanada; Tunisien; Kenya; Sri Lanka; Vietnam; Japan; Kuba; Maldiverna; Tanzania; Australien; Indien; Jordanien; Kap Verde; Gambia; Sydafrika; Nya Zeeland; Brasilien; Peru; Oman; Costa Rica; Filippinerna; Israel; Nepal
Novi:
1. Argentina
2. Chile
3. Colombia
4. Ecuador
5. Bolivia
6. Panama
7. Guatemala
8. Kambodja
9. Laos
10. Malaysia
11. Singapore
12. Sydkorea
13. Kina
14. Taiwan
15. Seychellerna
16. Mauritius
17. Madagaskar
18. Uganda
19. Namibia
20. Botswana
21. Etiopien
22. Ghana
23. Senegal
24. Qatar
25. Saudiarabien
26. Libanon
27. Mongoliet
28. Uzbekistan
29. Kazakstan
30. Iran
31. Bhutan
32. Jamaica
33. Barbados
34. Bahamas
35. Fiji
36. Tonga
37. Samoa
38. Rwanda
39. Zambia
40. Zimbabwe
41. Mozambique
42. Mexico

### D0504_01 – Nämn ett känt torn i Norden eller Baltikum.
Granice: Namngivna torn av valfri typ, till exempel kyrktorn, tv-torn, utsiktstorn eller stadstorn; hela slott eller borgar räknas inte.
Osnovni popis: Turning Torso; Kaknästornet; Rundetaarn; Tallinnas teletorn; Stadshustornet; Gediminas torn; Vilnius tv-torn; Pikk Hermann; Kiek in de Kök; Riga Sankt Peters kyrka torn; Paks Margareeta; Riga radio- och tv-torn; Helsingfors Olympiastadions torn; Vilnius domkyrkas klocktorn
Novi:
1. Hallgrímskirkja
2. Vor Frelsers Kirke
3. Kärnan
4. Oleviste kyrka (Oleviste kirik)
5. Näsinneula
6. Puijotornet (Puijon torni)
7. Pulvertornet (Pulvertornet i Riga)
8. Gothia Towers
9. Perlan
10. Niguliste kyrka
11. Jungfrutornet (Neitsitorn)

### D0505_01 – Nämn en vattensport som man kan göra på semestern vid havet.
Granice: Aktiviteter i eller på vattnet vid havet eller kusten; räknas inte: vanlig badning, bassängsim och fiske.
Osnovni popis: Surfing; Snorkling; Dykning; Kajakpaddling; Segling; Vindsurfing; Paddleboarding; Vattenskidor; Vattenskoter; Kitesurfing; Wakeboard; Parasegling; Bananbåt; Rodd; Bodyboard; Fridykning; Flygbräda
Novi:
1. Rafting
2. Vattenpolo
3. Tubing
4. Segelbräda
5. Jollesegling
6. Kanotpaddling
7. Vattenjogging
8. Havskajak
9. Havsrodd

### D0506_01 – Nämn en stor flygplats i Europa som resenärer från Norden och Baltikum ofta använder.
Granice: Flygplatsen ska ligga i Europa och vara stor och välkänd. Namn på flygplatsen eller på staden räcker. Små regionala flygplatser och nedlagda flygplatser (t.ex. Tegel) räknas inte.
Osnovni popis: London Heathrow; Köpenhamn Kastrup; Stockholm Arlanda; Oslo Gardermoen; Helsingfors-Vanda; Reykjavik Keflavík; Riga; Vilnius; Tallinn; Amsterdam Schiphol; Paris Charles de Gaulle; Paris Orly; Frankfurt; München; Berlin Brandenburg; Zürich; Wien Schwechat; Genève; London Gatwick; London Stansted; Bryssel Zaventem; Bryssel Charleroi; Bergamo Orio al Serio; Milano Malpensa; Rom Fiumicino; Venedig Marco Polo; Barcelona El Prat; Madrid Barajas; Palma de Mallorca; Málaga; Lissabon Portela; Prag Václav Havel; Budapest Ferenc Liszt; Warszawa Chopin; Dublin; Athen Eleftherios Venizelos; Istanbul Airport; Hamburg; Düsseldorf; Nice Côte d'Azur
Novi:
1. Billund
2. Aalborg
3. Bergen Flesland
4. Stavanger Sola
5. Trondheim Værnes
6. Göteborg Landvetter
7. Malmö
8. Kaunas
9. Palanga
10. Manchester
11. Edinburgh
12. Birmingham
13. Luton
14. Eindhoven
15. Köln-Bonn
16. Hannover
17. Stuttgart
18. Nürnberg
19. Salzburg
20. Basel
21. Lyon
22. Marseille
23. Bologna
24. Pisa
25. Neapel
26. Valencia
27. Alicante
28. Sevilla
29. Bilbao
30. Ibiza
31. Tenerife
32. Gran Canaria
33. Faro
34. Porto
35. Larnaca
36. Kraków
37. Gdańsk
38. Zagreb
39. Split
40. Dubrovnik
41. Sofia
42. Antalya
43. Sabiha Gökçen

### D0603_01 – Nämn ett material som används för att täcka tak eller yttervägg på hus i Norden eller Baltikum.
Granice: Materialet ska täcka själva taket eller fasaden. Isolering under taket, färg, lim och rena träprodukter räknas inte.
Osnovni popis: Plåt; Tegelpannor; Takpapp; Betongpannor; Fibercement; Fasadputs; Skiffer; Fasadtegel; Vinylpanel; Torv; Zinkplåt; Gummiduk; Sedumtak
Novi:
1. Wellplåt
2. Kopparplåt
3. Aluminiumplåt
4. Träpanel
5. Liggande panel
6. Stående panel
7. Träspån
8. Spåntak
9. Halmtak
10. Vasstak (Vass)
11. Näver
12. Gräs
13. Glas
14. Tegelsten
15. Natursten
16. Granit
17. Betong
18. Cortenstål
19. Fibercementskiva
20. Lertegel
21. Solcellstak
22. Locklistpanel

### D0605_01 – Nämn en byggnadsdel i ett hus, till exempel ett tak eller en vägg.
Granice: Räknas: delar som ingår i husets konstruktion, klädsel eller öppningar. Räknas inte: rum (kök, badrum), möbler, installationer som rör eller ledningar och hela byggnadstyper.
Osnovni popis: Tak; Vägg; Golv; Grund; Fönster; Dörr; Trappa; Fasad; Balk; Pelare; Bjälklag; Skorsten; Balkong; Takränna; Stuprör; Takpanna; Räcke; Gavel; Nock; Syll; Takstol; Vindskiva
Novi:
1. Yttervägg
2. Innertak
3. Ytterdörr
4. Innerdörr
5. Takfönster
6. Veranda
7. Terrass
8. Burspråk
9. Frontespis
10. Takkupa
11. Källare
12. Vind
13. Regel
14. Takbjälke
15. Dörrkarm
16. Fönsterbåge
17. Fönsterbräde
18. Tröskel
19. Golvlist
20. Taklist
21. Takfot
22. Sockel

### D0606_01 – Nämn ett textilt föremål som används för att inreda ett rum i bostaden.
Granice: Textilier för inredning av bostadsrum, till exempel fönsterdekor, mattor och kuddar. Inte kläder och inte fast golvbeläggning som heltäckningsmatta eller parkett.
Osnovni popis: Gardin; Matta; Kudde; Filt; Överkast; Löpare; Duk; Rullgardin; Ryamatta; Bonad; Kelimmatta; Gobelän
Novi:
1. Gardinstång
2. Förhängen
3. Persienn
4. Plisségardin
5. Lamellgardin
6. Gardinkappa
7. Sängkappa
8. Sittdyna
9. Fårskinn
10. Fäll
11. Trasmatta
12. Flossamatta
13. Ullmatta
14. Persisk matta
15. Orientmatta

### D0702_01 – Nämn ett medicinskt instrument eller en utrustning som läkare eller sjuksköterskor använder.
Granice: Räknas: apparater, instrument och utrustning som används i vården av läkare eller sjuksköterskor. Räknas inte: undersökningar, avdelningar och sjukdomar.
Osnovni popis: Stetoskop; Termometer; Blodtrycksmätare; Pulsoximeter; Hjärtstartare; Spruta; Kanyl; Infusionspump; Kirurgisk sax; Pincett; Skalpell; Ventilator; Urinkateter; Inhalator; Blodsockermätare; Operationslampa; Otoskop; Sjukhussäng; Dropphållare; Handskar
Novi:
1. Reflexhammare
2. Ögonspegel
3. Laryngoskop
4. Endoskop
5. Ultraljudsapparat
6. Röntgenapparat
7. EKG-apparat
8. Syrgasmask
9. Sårsax
10. Nålhållare
11. Retraktor
12. Munspatel
13. Rullstol
14. Kryckor
15. Bårvagn
16. Operationsbord
17. Narkosapparat
18. Dialysapparat
19. Hjärt-lungmaskin
20. Magnetkamera
21. Datortomograf
22. Mikroskop
23. Autoklav

### D0803_01 – Nämn en blomma som man ofta odlar i en trädgård i Norden eller Baltikum.
Granice: Endast blommor som odlas i rabatter, krukor eller trädgårdsland, inga träd, buskar, grönsaker eller örter.
Osnovni popis: Ros; Tulpan; Narciss; Pion; Dahlia; Krokus; Liljekonvalj; Solros; Hyacint; Nejlika; Penséer; Pelargon; Petunia; Ringblomma; Akleja; Lupin; Riddarsporre; Stormhatt; Klematis; Blåklocka; Julros; Vallmo; Kungsljus; Iris; Gladiol; Flox; Sammetsblomma; Anemon; Kosmos; Lilja
Novi:
1. Vänderot
2. Aster
3. Ageratum
4. Salvia
5. Begonia
6. Fuchsia
7. Lobelia
8. Verbena
9. Zinnia
10. Lejongap
11. Daglilja
12. Funkia
13. Fingerborgsblomma
14. Stockros
15. Prästkrage
16. Gullviva
17. Snödroppe
18. Scilla
19. Pärlhyacint
20. Allium
21. Rudbeckia
22. Astilbe
23. Hortensia
24. Luktärt
25. Solhatt
26. Förgätmigej
27. Bergenia
28. Fetknopp

### D0804_01 – Nämn ett möbel eller sängtextil som typiskt finns i ett sovrum.
Granice: Det måste höra till sovrummet i ett vanligt hem; inga köksmöbler, badrumsartiklar eller märkesnamn.
Osnovni popis: Säng; Madrass; Täcke; Kudde; Lakan; Garderob; Nattduksbord; Kommod; Överkast; Påslakan; Örngott; Sänggavel; Sängram; Sänglampa; Ribbotten; Sminkbord
Novi:
1. Dubbelsäng
2. Enkelsäng
3. Våningssäng
4. Familjesäng
5. Kontinentalsäng
6. Skjutdörrsgarderob
7. Spegel
8. Sängkläder
9. Dunkudde
10. Madrasskydd
11. Resårmadrass
12. Sänglinne
13. Sängben
14. Läslampa
15. Fåtölj
16. Gardiner

### D0805_01 – Nämn ett föremål som man slänger i hushållssoporna eller lämnar till återvinning i Norden eller Baltikum.
Granice: Endast fysiska föremål som man kastar bort eller återvinner hemma eller på återvinningsstation; inte ämnen, matrester, tjänster eller städmedel.
Osnovni popis: Tidning; Glasflaska; Aluminiumburk; Plastflaska; Pappkartong; Mjölkkartong; Batteri; Glödlampa; Lysrör; Julgran; Kylskåp; Tvättmaskin; Bildäck; Soffa; Plastpåse; Frigolit; Konservburk; Mobiltelefon; Tidskrift; Kläder; Skor; Leksak
Novi:
1. Pizzakartong
2. Äggkartong
3. Toalettrulle
4. Plastförpackning
5. Plastburk
6. Metallock
7. Kapsyl
8. Pantflaska
9. Pantburk
10. Porslin
11. Elektronik
12. Datorskärm
13. Tv-apparat
14. Lågenergilampa
15. LED-lampa
16. Laddare
17. Sprayburk
18. Färgburk
19. Möbler
20. Madrass
21. Cykel
22. Knappcellsbatteri
23. Bilbatteri
24. Tonerkassett
25. Bläckpatron
26. Blöja
27. Kaffekapsel
28. Kaffefilter
29. Tandborste
30. Cigarettfimp
31. Servett
32. Aluminiumfolie
33. Bakplåtspapper
34. Pappmugg
35. Pizzalåda
36. Reklam
37. Dagstidning
38. Plastbestick

### D0806_01 – Nämn en råvara som behövs för att baka en sockerkaka eller tårta.
Granice: Räknas: råvaror som ingår i kakan, fyllningen eller grädden; räknas inte: redskap som form eller visp och färdiga produkter som kakmix.
Osnovni popis: Vetemjöl; Socker; Ägg; Smör; Mjölk; Vispgrädde; Bakpulver; Salt; Kakao; Honung; Sirap; Kvarg; Potatismjöl
Novi:
1. Farinsocker
2. Vaniljsocker
3. Vaniljextrakt
4. Vaniljstång
5. Kanel
6. Kardemumma
7. Mandel
8. Mandelmassa
9. Marsipan
10. Mandelmjöl
11. Nötter
12. Hasselnötter
13. Kokos
14. Kokosflingor
15. Chokladbitar
16. Choklad
17. Mörk choklad
18. Äppelmos
19. Sylt
20. Hallonsylt
21. Jordgubbar
22. Hallon
23. Blåbär
24. Vaniljkräm
25. Vaniljsås
26. Crème fraîche
27. Gräddfil
28. Filmjölk
29. Vegetabilisk olja
30. Rapsolja
31. Margarin
32. Bikarbonat
33. Hjorthornssalt
34. Maizena
35. Majsstärkelse
36. Gelatin
37. Gelatinblad
38. Vaniljpulver
39. Citron
40. Citronsaft
41. Citronskal
42. Apelsinskal
43. Apelsinjuice
44. Rom
45. Konjak
46. Kaffe
47. Havregryn
48. Rågmjöl
49. Dinkelmjöl
50. Grahamsmjöl
51. Gräddfärg
52. Yoghurt
53. Äggula
54. Äggvita

### D0901_01 – Nämn en frukostmat eller frukostdryck som man äter eller dricker på morgonen i Norden eller Baltikum.
Granice: Räknas: mat och drycker som är vanliga på frukosten i minst ett land i regionen. Bröd och bakverk räknas inte.
Osnovni popis: Gröt; Yoghurt; Müsli; Kaffe; Te; Mjölk; Ägg; Filmjölk; Ost; Cornflakes; Lingonsylt; Leverpastej; Sill; Kefir; Kakao; Apelsinjuice
Novi:
1. Havregrynsgröt
2. Risgrynsgröt
3. Mannagrynsgröt
4. Keso
5. Skinka
6. Salami
7. Bacon
8. Stekt ägg
9. Kokt ägg
10. Omelett
11. Marmelad
12. Sylt
13. Honung
14. Jordnötssmör
15. Messmör
16. Pannkakor
17. Våfflor
18. Blini
19. Skyr
20. Hytteost
21. Smoothie
22. Chokladmjölk
23. Fruktjuice
24. Fruktsallad
25. Granola
26. Latte
27. Cappuccino
28. Gravad lax
29. Rökt lax
30. Kaviar

### D0903_01 – Nämn en mat som säljs på gatan eller som take away i Norden eller Baltikum.
Granice: Maträtter som säljs i kiosker, gatukök, pizzeriior, kebabställen eller take away-lokaler i länderna. Inte rätter som serveras vid bord på restaurang eller hemlagad husmanskost.
Osnovni popis: Korv med bröd; Pommes frites; Hamburgare; Pizza; Kebab; Gyros; Sushi; Falafel; Tacos; Grillimakkara; Munkki; Lahmacun; Lihapiirakka; Karjalanpiirakka; Pirukas; Pīrāgi; Pølse i lompe; Pylsa
Novi:
1. Hot dog
2. Kebabtallrik
3. Wrap
4. Burrito
5. Nachos
6. Ramen
7. Vårrullar
8. Nuggets
9. Kycklingspett
10. Fish and chips
11. Räkmacka
12. Baguette
13. Croissant
14. Våffla
15. Glass
16. Softglass
17. Kanelbulle
18. Chebureki
19. Rød pølse
20. Pølsevogn
21. Dönerkebab
22. Souvlaki
23. Bao
24. Poke bowl
25. Bubble tea
26. Pad thai
27. Currywurst
28. Bratwurst
29. Sandwich
30. Panini

### D0905_01 – Nämn ett alkoholfritt läskmärke som säljs i Norden eller Baltikum.
Granice: Endast märkesnamn på alkoholfria läskedrycker (kolsyrade, sötade eller fruktdrycker); inte vatten, öl, kaffe eller generiska ord som "läsk" eller "cola".
Osnovni popis: Coca-Cola; Pepsi; Fanta; Sprite; 7 Up; Schweppes; Pommac; Loka; Vitamin Well; Faxe Kondi; Egils Appelsín; Solo
Novi:
1. Mountain Dew
2. Dr Pepper
3. Mirinda
4. Orangina
5. Fuze Tea
6. Nestea
7. Red Bull
8. Monster Energy
9. Pepsi Max
10. Coca-Cola Zero
11. Trocadero
12. Julmust
13. Ramlösa
14. Zingo
15. Powerade
16. Gatorade
17. Canada Dry
18. Cherry Coke
19. Irn-Bru
20. Burn

### D1001_01 – Nämn ett märke som tillverkar bilradio, högtalare eller förstärkare till bilar.
Granice: Räknas bara märken som säljer billjud (radio, högtalare eller förstärkare för bil); bilmärken, hemmastereo och hörlurar räknas inte.
Osnovni popis: Pioneer; Sony; JVC; Kenwood; Alpine; Clarion; Blaupunkt; Becker; Panasonic; Philips; Bose; Harman Kardon; JBL; Focal; Hertz; Infinity; Rockford Fosgate; Kicker; Crunch; Helix; Morel; Audison; Mac Audio; Denon
Novi:
1. Bosch
2. Grundig
3. Medion
4. Nakamichi
5. Eton
6. Dynaudio
7. Boston Acoustics
8. Polk Audio
9. Hifonics
10. Ground Zero
11. Match
12. Brax
13. Mosconi
14. Magnat
15. Caliber
16. Pyle
17. JL Audio
18. Eclipse
19. Vibe

### D1003_01 – Nämn en del som sitter i eller direkt på motorn.
Granice: Delen ska sitta inuti motorn eller fästas direkt på motorblocket; karossdelar, däck och delar i växellåda, chassi eller bromsar räknas inte.
Osnovni popis: Kolv; Cylinder; Tändstift; Oljefilter; Turbo; Vevaxel; Topplock; Ventil; Motorblock; Kamaxel; Insprutare; Generator; Startmotor; Kamrem; Vattenpump; Insugsrör; Tändspole; Oljesump; Bränslepump; Termostat; Svänghjul; Vevstake; Kolvring; Grenrör; Ventilkåpa; Oljepump
Novi:
1. Vevlager
2. Kamkedja
3. Ventilfjäder
4. Ventillyftare
5. Kolvbult
6. Topplockspackning
7. Oljemätsticka
8. Oljekylare
9. Insugsventil
10. Avgasventil
11. Förgasare
12. Gasspjäll
13. Laddluftkylare
14. Kompressor
15. Lambdasond
16. Balansaxel
17. Drivrem
18. Cylinderlopp
19. Vevhus
20. Tändkablar
21. Tändfördelare
22. Glödstift

### D1004_01 – Nämn ett företag eller en klubb som erbjuder vägassistans eller biluthyrning i Norden eller Baltikum.
Granice: Namn på bilhjälpsföretag, bilklubbar eller biluthyrningsföretag; bilmärken räknas inte.
Osnovni popis: Falck; Hertz; Avis; Sixt; Europcar; Budget; NAF; FDM; Enterprise; Assistancekåren; Lava Car Rental; FÍB
Novi:
1. Viking Redningstjeneste
2. Motormännen
3. Autoliitto
4. KNA
5. Alamo
6. Thrifty
7. Dollar
8. Green Motion
9. Sunfleet
10. Zipcar
11. Bílaleiga Akureyrar
12. Höldur
13. Geysir Car Rental

### D1006_01 – Nämn ett varumärke av hörlurar eller högtalare som säljs i Norden eller Baltikum.
Granice: Endast varumärkets namn räknas, inte modellnamn, butiker eller allmänna ord som "hörlurar" eller "högtalare".
Osnovni popis: Sennheiser; Bose; Sony; JBL; Jabra; Bang & Olufsen; Marshall; Beats; Apple; Logitech; Philips; Samsung; Harman Kardon; Audio-Technica; Skullcandy; Anker; Panasonic; Yamaha; Pioneer; Denon; Klipsch; Sonos; Tannoy; Dali; Genelec; Ortofon; Teufel; Focal; Libratone
Novi:
1. Bowers & Wilkins (B&W)
2. Beyerdynamic
3. AKG
4. Shure
5. Plantronics
6. Huawei
7. Xiaomi
8. OnePlus
9. Edifier
10. Razer
11. HyperX
12. SteelSeries
13. Cambridge Audio
14. KEF
15. Monitor Audio
16. Wharfedale
17. Polk
18. Naim
19. Marantz
20. Onkyo
21. Technics
22. Audio Pro
23. Urbanears
24. Jays
25. House of Marley
26. Grado
27. Etymotic

### D1104_01 – Nämn en aktivitet som människor i Norden eller Baltikum gör för att koppla av och minska stressen.
Granice: Räknas är en vardaglig aktivitet för avkoppling eller lugn, till exempel något man gör ensam eller tillsammans på fritiden. Tävlingsidrott, mediciner och växter räknas inte.
Osnovni popis: Bastu; Läsa en bok; Friluftsliv; Hygge; Yoga; Meditation; Plocka svamp; Badning i sjön; Fiske; Lyssna på musik; Lägga pussel; Sjunga i kör; Paddla kanot; Stickning
Novi:
1. Promenad
2. Skogspromenad
3. Gå ut i skogen
4. Vandring
5. Långpromenad
6. Fika
7. Ta en fika
8. Bada bastu
9. Isbad
10. Vinterbad
11. Bada i havet
12. Trädgårdsarbete
13. Pyssla i trädgården
14. Baka
15. Laga mat
16. Måla
17. Teckna
18. Virka
19. Brodera
20. Sy
21. Lyssna på podd
22. Titta på film
23. Se på tv
24. Ta ett bad
25. Bubbelbad
26. Massage
27. Spa
28. Cykla
29. Simma
30. Löpning
31. Jogga
32. Tai chi
33. Andningsövningar
34. Sova
35. Ta en tupplur
36. Sjunga
37. Spela instrument
38. Spela gitarr
39. Dansa
40. Gå på konsert
41. Besöka vänner
42. Umgås med familjen
43. Gå i kyrkan
44. Meditera
45. Fågelskådning
46. Plocka bär
47. Sitta vid brasan
48. Elda i spisen
49. Tända ljus
50. Grilla
51. Kolla på stjärnor
52. Segla
53. Paddla
54. Åka skridskor
55. Åka skidor
56. Spela kort
57. Spela brädspel
58. Lösa korsord
59. Sudoku
60. Spela spel

### D1202_01 – Nämn ett plagg för överkroppen.
Granice: Tröjor, skjortor, t-shirts, blusar och toppar som man bär ovanpå kroppen, från halsen till midjan; inte jackor, byxor, kjolar eller underkläder.
Osnovni popis: T-shirt; Skjorta; Tröja; Blus; Linne; Sweatshirt; Pikétröja; Tunika; Top; Hoodie
Novi:
1. Polotröja
2. Poloskjorta
3. Flanellskjorta
4. Linneskjorta
5. Jeansskjorta
6. Kofta
7. Cardigan
8. Fleecetröja
9. Munktröja
10. Collegetröja
11. Långärmad tröja
12. Kortärmad tröja
13. Linnetopp
14. Croptop
15. Body
16. Funktionströja
17. Träningströja
18. Fotbollströja
19. Hockeytröja
20. Blusskjorta
21. Kaftan

### D1204_01 – Nämn ett klädmärke eller klädföretag med ursprung i ett av länderna i Norden eller Baltikum.
Granice: Räknas: märken eller tillverkare av kläder, även sport- och friluftskläder, med ursprung i ett av regionens länder. Räknas inte: skor, smycken, väskor och märkesfria butiker.
Osnovni popis: H&M; Fjällräven; Marimekko; Helly Hansen; Lindex; Gina Tricot; Jack & Jones; Vero Moda; Hummel; Bik Bok; Norrøna; 66°North; Reima; Peak Performance; Houdini; Nudie Jeans; Acne Studios; Filippa K; Bestseller; Dressmann; KappAhl; Ganni; Tiger of Sweden; Odd Molly; Weekday; Bergans; Haglöfs; Rains; Samsøe Samsøe; Wood Wood; Halti; Devold; Dale of Norway; Moods of Norway; Ulvang; Cubus; Cintamani; Geysir; Ivo Nikkolo; Cheap Monday; Audimas
Novi:
1. Craft
2. Björn Borg
3. Sail Racing
4. Röhnisch
5. Dagmar
6. By Malene Birger
7. Day Birger et Mikkelsen
8. Stine Goya
9. Munthe
10. Ichi
11. Only
12. Selected
13. Name It
14. Mads Nørgaard
15. Norse Projects
16. Libertine-Libertine
17. Soulland
18. Henrik Vibskov
19. Won Hundred
20. Minimum
21. Part Two
22. Soaked in Luxury
23. Vila
24. Pieces
25. Hope
26. Our Legacy
27. J.Lindeberg
28. Tenson
29. Didriksons
30. Lundhags
31. Klättermusen
32. Luhta
33. Nanso
34. Vimma
35. Makia
36. Finlayson
37. Ivana Helsinki
38. Samuji
39. Swix
40. Stormberg
41. Gudrun Sjödén
42. Gant
43. Lexington
44. Morris
45. Eton
46. Monki
47. Tretorn

### D1205_01 – Nämn en ädelsten som används i smycken.
Granice: Ädelstenar och halvädelstenar (även bärnsten) som används i smycken; inte metaller, inte pärlor och inte färgnamn utan sten.
Osnovni popis: diamant; rubin; safir; smaragd; ametist; topas; granat; opal; turkos; akvamarin; citrin; jade; lapis lazuli; onyx; agat; månsten; bergkristall; peridot; tanzanit; bärnsten; jaspis; aventurin; malakit
Novi:
1. Rosenkvarts (rosa kvarts)
2. Rökkvarts
3. Tigeröga (tigeröga)
4. Karneol
5. Kalcedon
6. Turmalin
7. Morganit
8. Zirkon
9. Spinell
10. Alexandrit
11. Labradorit
12. Hematit
13. Obsidian
14. Sodalit
15. Rodonit
16. Iolit
17. Heliotrop (blodsten)
18. Kunzit
19. Tsavorit
20. Ametrin
21. Fluorit
22. Larimar
23. Solsten
24. Korall
25. Gagat
26. Kattöga
27. Smaragdgrön beryll
28. Kyanit

### D1305_01 – Nämn en låt som blev känd genom en film.
Granice: Räknas: sånger som ingår i en film och blev stora tack vare den. Räknas inte: låtar som blev hits utan filmen, eller instrumental filmmusik utan sång.
Osnovni popis: Over the Rainbow; Let It Go; Hakuna Matata; My Heart Will Go On; Moon River; Stayin' Alive; Singin' in the Rain; I Will Always Love You; Can You Feel the Love Tonight; Eye of the Tiger; Ghostbusters; Mrs. Robinson; Take My Breath Away; Under the Sea; What a Feeling
Novi:
1. A Whole New World
2. Circle of Life
3. Beauty and the Beast
4. Do-Re-Mi
5. My Favourite Things
6. Raindrops Keep Fallin' on My Head
7. Footloose
8. Danger Zone
9. Lose Yourself
10. Skyfall
11. Shallow
12. City of Stars
13. Remember Me
14. Into the Unknown
15. How Far I'll Go
16. You've Got a Friend in Me
17. Kiss from a Rose
18. Everything I Do I Do It for You
19. (I've Had) The Time of My Life (The Time of My Life)
20. Grease Is the Word
21. You're the One That I Want
22. Summer Nights
23. Born to Be Wild
24. Gonna Fly Now
25. Bibbidi-Bobbidi-Boo
26. Colors of the Wind
27. When You Wish Upon a Star
28. Supercalifragilisticexpialidocious
29. Live and Let Die
30. Goldfinger
31. Hallelujah
32. I'm a Believer
33. Happy
34. We Don't Talk About Bruno
35. Gangsta's Paradise
36. Streets of Philadelphia
37. Purple Rain
38. Falling Slowly
39. Everybody's Talkin'
40. Nobody Does It Better
41. Chim Chim Cher-ee
42. Reflection

### D1401_01 – Nämn ett rockband som är känt i Norden och Baltikum.
Granice: Endast grupper räknas, inga soloartister; band från vilket land som helst i världen räknas, även band från regionen.
Osnovni popis: Queen; The Beatles; Led Zeppelin; The Rolling Stones; AC/DC; Pink Floyd; U2; Metallica; Guns N' Roses; Nirvana; Deep Purple; Scorpions; Iron Maiden; Bon Jovi; Kiss; Rammstein; Red Hot Chili Peppers; Radiohead; Oasis; Green Day; Linkin Park; The Doors; Eagles; Dire Straits; Foo Fighters; Europe; Muse; Pearl Jam; Motörhead; Ramones; Sex Pistols; The Clash; The Cure; Blur; Arctic Monkeys; Status Quo; Mudhoney
Novi:
1. Black Sabbath
2. Aerosmith
3. Van Halen
4. The Who
5. System of a Down
6. Coldplay
7. Kent
8. Roxette
9. Nightwish
10. HIM
11. Volbeat
12. Ghost
13. Sabaton
14. Prāta Vētra (BrainStorm)
15. ZZ Top
16. Genesis
17. The Kinks
18. Fleetwood Mac
19. Creedence Clearwater Revival (CCR)
20. Lynyrd Skynyrd
21. Slipknot
22. Nickelback
23. Evanescence
24. Kings of Leon
25. The Killers
26. Placebo
27. Gyllene Tider
28. The Hives
29. Lordi
30. Apocalyptica
31. The Rasmus
32. Children of Bodom
33. Madrugada
34. Kaizers Orchestra
35. D-A-D
36. Gasolin'
37. Hanoi Rocks
38. Leningrad Cowboys
39. Eppu Normaali
40. Hammerfall
41. Opeth
42. In Flames
43. Mando Diao
44. Thin Lizzy
45. Bix
46. Rush
47. Yes
48. The Hellacopters (Hellacopters)
49. Sonata Arctica
50. Stratovarius
51. Amorphis
52. Gluecifer
53. Turbonegro
54. DumDum Boys
55. Kashmir
56. Mew
57. Foje
58. Skamp
59. Ruja
60. Smilers
61. Hevisaurus
62. Dingo
63. Popeda
64. Mokoma
65. Bring Me the Horizon
66. Entombed
67. Backyard Babies
68. Sator

### D1404_01 – Nämn en artist eller gatuartist som man kan se på cirkus eller på gatan i Norden eller Baltikum.
Granice: Artister och akter från cirkus eller gatuframträdanden. Musikgrupper, teaterpjäser och musikfestivaler räknas inte.
Osnovni popis: Jonglör; Clown; Eldslukare; Akrobat; Mim; Trapetsartist; Linjedansare; Magiker; Gatumusikant; Buktalare; Ballongkonstnär; Knivkastare; Stiltgångare; Djurtämjare; Kontorsionist; Enhjuling; Levande staty
Novi:
1. Luftakrobat
2. Cirkusdirektör
3. Fakir
4. Svärdslukare
5. Starke man (kraftkarl)
6. Karikatyrtecknare
7. Hästvoltigör
8. Gycklare
9. Lejontämjare
10. Kanonmänniska
11. Silkesakrobat
12. Hulahoppartist
13. Eldjonglör
14. Ridartist
15. Hypnotisör
16. Dockspelare
17. Marionettspelare
18. Trottoarkonstnär
19. Ansiktsmålare
20. Elefanttränare
21. Diabolo-artist
22. Tankeläsare
23. Cykelartist
24. Gatuteaterskådespelare
25. Silhuettklippare

### D1501_01 – Nämn en känd målare vars tavlor man lär sig om på bild- eller konstlektionerna i skolan.
Granice: Endast personer som målat tavlor (olja, akvarell, fresk o.liknande); inga skulptörer eller arkitekter; alla nationaliteter och epoker räknas.
Osnovni popis: Leonardo da Vinci; Vincent van Gogh; Pablo Picasso; Claude Monet; Rembrandt van Rijn; Edvard Munch; Salvador Dalí; Johannes Vermeer; Gustav Klimt; Frida Kahlo; Henri Matisse; Paul Cézanne; Pierre-Auguste Renoir; Edgar Degas; Carl Larsson; Akseli Gallen-Kallela; Anders Zorn; Vilhelm Hammershøi; Theodor Kittelsen; Mikalojus Čiurlionis; Helene Schjerfbeck; Albert Edelfelt; Hugo Simberg; Peder Severin Krøyer; Christen Købke; Bruno Liljefors; Ernst Josephson; Harald Sohlberg; Jóhannes Kjarval; Erró; Sámal Joensen-Mikines; Janis Rozentāls; Johann Köler; Konrad Mägi; Wassily Kandinsky; Kazimir Malevich; Piet Mondrian; Jackson Pollock; Andy Warhol; Francisco Goya; Diego Velázquez; El Greco; Sandro Botticelli; Caravaggio; Albrecht Dürer; J. M. W. Turner; John Constable; Ilja Repin; Ivan Aivazovsky
Novi:
1. Michelangelo
2. Paul Gauguin
3. René Magritte
4. John Bauer
5. Raphael (Rafael)
6. Édouard Manet (Manet)
7. Georges Seurat
8. Henri de Toulouse-Lautrec (Toulouse-Lautrec)
9. Egon Schiele
10. Marc Chagall
11. Joan Miró
12. Edward Hopper
13. Roy Lichtenstein
14. Hieronymus Bosch
15. Pieter Bruegel den äldre (Pieter Bruegel)
16. Peter Paul Rubens (Rubens)
17. Katsushika Hokusai (Hokusai)
18. Anna Ancher
19. Nikolai Astrup
20. Titian (Tizian)
21. Jan van Eyck
22. Anthony van Dyck
23. Frans Hals
24. Camille Pissarro
25. Henri Rousseau
26. Paul Klee
27. Georgia O'Keeffe
28. Jean-Michel Basquiat
29. Mark Rothko
30. Francis Bacon
31. Amedeo Modigliani
32. Giotto
33. Caspar David Friedrich
34. Eugène Delacroix
35. Jacques-Louis David
36. Gustave Courbet
37. Jean-François Millet
38. Artemisia Gentileschi
39. Keith Haring
40. Eero Järnefelt
41. Pekka Halonen
42. Tyko Sallinen
43. Michael Ancher
44. Asger Jorn
45. Per Kirkeby
46. Nils Dardel
47. Prins Eugen
48. Frits Thaulow
49. Christian Krohg
50. Odd Nerdrum
51. Vilhelms Purvītis
52. Alfred Sisley
53. Lucian Freud
54. Jan Steen
55. Hans Holbein
56. Lucas Cranach
57. Tintoretto
58. Paolo Veronese
59. Giorgio de Chirico
60. Yayoi Kusama
61. Magnus Enckell
62. Richard Bergh
63. Carl Fredrik Hill
64. Ivan Aguéli
65. Kitty Kielland
66. Erik Werenskiold
67. Lars Hertervig
68. Jakob Weidemann
69. Kristjan Raud
70. Antanas Žmuidzinavičius

### D1502_01 – Nämn ett material eller verktyg som används på bildlektionen i skolan.
Granice: Vanliga saker från skolans bildundervisning; inte färdiga konstverk, ämnesnamn eller märkesnamn.
Osnovni popis: Akvarellfärg; Tempera; Akrylfärg; Oljefärg; Pastellkrita; Vaxkrita; Kol; Pensel; Palett; Färgpenna; Tuschpenna; Blyertspenna; Sudd; Lim; Sax; Papper; Kartong; Lera; Gips; Staffli; Linoleumplatta
Novi:
1. Krita
2. Fingerfärg
3. Plakatfärg
4. Täckfärg
5. Filtpenna
6. Förkläde
7. Skissbok
8. Plastelina
9. Palettkniv
10. Skärjärn
11. Schablon
12. Tidningspapper
13. Linjal
14. Vattenburk
15. Wellpapp
16. Tyg
17. Garn
18. Glitter
19. Pärlor
20. Tejp
21. Häftmassa
22. Silkespapper
23. Fineliner
24. Tryckfärg
25. Tryckrulle
26. Hobbykniv
27. Kalligrafipenna
28. Passare

### D1502_02 – Nämn ett märke på skolväskor eller ryggsäckar.
Granice: Riktiga märken som säljs i Norden eller Baltikum; inte modellnamn, butiker eller vanliga ord som "ryggsäck" eller "skolväska".
Osnovni popis: Fjällräven; Eastpak; Nike; Adidas; Puma; JanSport; Herlitz; Kipling; Thule; Bergans; Ergobag; Deuter; Haglöfs; Samsonite; Jack Wolfskin; Vaude; Tatonka; Osprey
Novi:
1. The North Face (North Face)
2. Under Armour
3. Hummer
4. Helly Hansen
5. Converse
6. Reebok
7. Fila
8. Vans
9. Karrimor
10. Mammut
11. Salomon
12. Peak Performance
13. Lundhags
14. Quiksilver
15. Herschel
16. Satch
17. Scout
18. Step by Step
19. Coocazoo
20. Rains
21. Craft
22. Marimekko
23. Lego
24. Lowe Alpine
25. Gregory
26. Norrøna
27. Rip Curl
28. Volcom
29. Dakine
30. DerDieDas
31. Tommy Hilfiger
32. Calvin Klein
33. Lacoste
34. Napapijri

### D1504_01 – Nämn ett leksaksfordon som barn i Norden och Baltikum lekte med.
Granice: Räknas: leksaksbilar, leksakståg, leksakflygplan och liknande leksaksfordon, både som typ (t.ex. brandbil) och som märke (t.ex. Matchbox); inte riktiga fordon eller bilar från filmer.
Osnovni popis: Leksaksbil; Tåg; Lastbil; Brandbil; Polisbil; Ambulans; Traktor; Flygplan; Helikopter; Trehjuling; Pedalbil; Brio; Märklin; Matchbox; Hot Wheels; Corgi; Dinky Toys; Majorette; Siku; Tekno
Novi:
1. Racerbil
2. Buss
3. Grävmaskin (grävare)
4. Fjärrstyrd bil (radiostyrd bil)
5. Scalextric
6. Carrera
7. Lego-bil
8. Kranbil
9. Sopbil
10. Cementbil
11. Hjullastare
12. Bulldozer
13. Rallybil
14. Motorcykel
15. Sparkcykel
16. Leksaksbåt (båt)
17. Raket (rymdskepp)
18. Modellbil
19. Playmobil
20. Tonka
21. Bruder
22. Hornby
23. Lego Technic
24. Ubåt
25. Spårvagn
26. Bärgningsbil
27. Segelbåt
28. Wiking
29. Bburago
30. Welly
31. Tomica
32. Lesney
33. Fleischmann
34. Roco
35. Piko
36. Trix

### D1504_02 – Nämn en elektronisk leksak eller pryl från barndomen som många i Norden och Baltikum hade.
Granice: Räknas: batteridrivna eller elektroniska leksaker och handhållna prylar från barndomen; inte datorer, mobiltelefoner eller leksaker utan el.
Osnovni popis: Tamagotchi; Game Boy; Furby; Walkman; Discman; Game & Watch; Digitalklocka; Simon; Speak & Spell; Nintendo DS
Novi:
1. Nintendo Entertainment System (NES)
2. Nintendo 64
3. Super Nintendo (SNES)
4. Sega Mega Drive
5. PlayStation
6. Tetris
7. Walkie-talkie (walkietalkie)
8. Kassettspelare
9. MP3-spelare
10. iPod
11. Miniräknare
12. Game Boy Color
13. Game Boy Advance
14. Sega Master System
15. Atari
16. Radio
17. Talande docka
18. Robotleksak
19. Lego Mindstorms
20. Karaokemaskin
21. Bandspelare
22. Pokémon-spel
23. Radiostyrd bil
24. Lasersvärd
25. Giga Pet
26. Bop It
27. Game Boy Pocket
28. Atari 2600
29. Tonie-låda
30. Lasertag
31. Elektronisk hund

### D1505_01 – Nämn ett salt mellanmål som barn äter på skolraster i Norden eller Baltikum.
Granice: Räknas: salta eller sprö snacks, nötter och grönsaker som äts som mellanmål; räknas inte: sötsaker, smörgåsar, bröd och frukt.
Osnovni popis: Chips; Popcorn; Jordnötter; Ostbågar; Nachos; Morotsstavar; Salta pinnar; Kräkor; Torkad fisk
Novi:
1. Riskakor
2. Gurkstavar (gurka)
3. Cashewnötter
4. Ostkex
5. Kabanoss
6. Cheez Doodles
7. Cherrytomater (tomater)
8. Paprikastavar (paprika)
9. Kringlor (pretzels)
10. Pringles
11. Ostpopcorn
12. Kokta ägg
13. Oliver
14. Mandlar (mandel)
15. Solrosfrön
16. Pumpafrön
17. Majskakor
18. Majssnacks
19. Ritz
20. Torkat kött (beef jerky)
21. Salami
22. Ostbitar (ost)
23. Rågchips (rågbrödschips)
24. Pistagenötter
25. Hasselnötter
26. Grissini
27. Rökt ost
28. Fläskkrisp

### D1506_02 – Nämn något som barn brukar göra under sommarlovet.
Granice: Aktiviteter som barn ägnar sig åt under skolans sommarlov, utomhus eller hemma. Sommarjobb, vuxnas semesterresor och organiserade tävlingar på elitnivå räknas inte.
Osnovni popis: Bada; Simma; Cykla; Fiska; Bygga sandslott; Plocka bär; Plocka svamp; Bygga kojor; Spela fotboll; Tälta; Åka på sommarläger; Klättra i träd; Leka med vattenballonger; Rida; Vandra; Paddla kanot
Novi:
1. Träffa kompisar (hänga med kompisar)
2. Äta glass
3. Sola
4. Leka ute
5. Spela spel
6. Spela tv-spel (spela datorspel)
7. Åka till stranden
8. Åka till sommarstugan
9. Spela brännboll
10. Spela kubb
11. Hoppa studsmatta
12. Hoppa från brygga
13. Spela kurragömma
14. Leka tagen (leka kull)
15. Pyssla
16. Plocka blommor
17. Plocka jordgubbar
18. Sova över hos kompisar
19. Gå på tivoli (gå på nöjesfält)
20. Åka vattenrutschkana
21. Gå på badhus
22. Fiska krabbor
23. Åka båt
24. Fira midsommar
25. Gunga
26. Sova länge
27. Läsa (läsa böcker)
28. Besöka mor- och farföräldrar (vara hos mormor)
29. Åka skateboard
30. Åka inlines (åka rullskridskor)
31. Hoppa hopprep
32. Rita
33. Baka
34. Fånga fjärilar
35. Fånga grodor
36. Titta på stjärnor
37. Titta på film
38. Ha picknick
39. Gå på cirkus
40. Bygga damm
41. Samla snäckor
42. Samla stenar
43. Segla
44. Spela volleyboll
45. Spela basket
46. Spela tennis
47. Spela badminton
48. Leka i sandlådan
49. Åka ut på landet
50. Hjälpa till på gården
51. Åka berg-och-dalbana
52. Spela pesäpallo

### D1703_01 – Nämn sysslor i trädgården eller på gården som man gör på våren i Norden eller Baltikum.
Granice: Arbeten i trädgård, odling eller på åker och gård under våren; inte vinter- eller höstarbete och inte djur.
Osnovni popis: Så; Plantera potatis; Plöja; Harva; Gödsla; Beskära träd och buskar; Rensa ogräs; Kratta bort löv; Plantera ut plantor; Plantera sommarblommor; Vattna; Förodla tomater; Lufta växthuset; Täcka plantorna mot frost; Ta ut krukväxter; Sopa bort vintersmuts; Vårgödsla gräsmattan; Ympa frukträd; Dela perenner; Sätta sättlök; Köra ut stallgödsel; Lägga ut kompost; Dela rabarberrötter
Novi:
1. Klippa gräsmattan (klippa gräset)
2. Rensa rabatter
3. Städa trädgården
4. Plantera träd
5. Förkultivera grönsaker
6. Måla staket
7. Ta fram trädgårdsmöbler (ställa fram utemöbler)
8. Ta bort vinterskydd (ta bort granris)
9. Gräva (gräva rabatter)
10. Tvätta fönster
11. Kalka gräsmattan (kalka)
12. Trimma häck
13. Räfsa gräsmattan (räfsa)
14. Vertikalskära gräsmattan
15. Rensa dikena
16. Plantera tomater
17. Plantera dahliaknölar (plantera dahlior)
18. Plantera jordgubbsplantor
19. Sätta ärtor
20. Plantera buskar
21. Förgro potatis
22. Sätta upp fågelholkar
23. Måla trädgårdsmöbler
24. Tvätta uteplatsen
25. Högtrycksspola altan
26. Olja altan
27. Reparera staket
28. Sätta ut krukor
29. Byta jord i krukor
30. Klippa ner perenner
31. Beskära rosor
32. Sprida bark (täcka med bark)
33. Sprida konstgödsel
34. Valsa åkern (valsa)
35. Så vårsäd
36. Så korn
37. Så havre
38. Plocka sten
39. Reparera stängsel
40. Röja sly
41. Städa gården
42. Mylla
43. Tillföra jord
44. Plantera häck
45. Plantera rabarber
46. Dibbla
47. Binda upp
48. Sätta spaljé
49. Slipa redskap
50. Städa redskap
51. Rengöra fågelholkar
52. Täckodla
53. Vitkalka fruktträd
54. Kalka åkern
55. Dika
56. Stenplocka åkern
57. Dela gräslök

### D1704_01 – Nämn en typisk fritidsaktivitet som folk i Norden eller Baltikum ägnar sig åt på en helgdag.
Granice: Gäller aktiviteter på fritiden som man gör när man är ledig; arbete, shopping och resor i arbetet räknas inte.
Osnovni popis: Grilla; Vandra; Bastu; Plocka svamp; Plocka bär; Fiska; Bada; Cykla; Picknick; Åka till sommarstugan; Umgås med familjen; Besöka släktingar; Sova ut; Åka skidor; Åka skridskor; Segla; Spela mölkky; Bada i isvak
Novi:
1. Fika
2. Ta en promenad (promenera; gå på promenad)
3. Träffa vänner
4. Sola
5. Läsa bok
6. Åka på utflykt (utflykt)
7. Gå på café
8. Gå på bio
9. Gå på marknad
10. Gå på loppis
11. Spela brädspel
12. Trädgårdsarbete
13. Baka
14. Laga mat
15. Gå i skogen (skogspromenad; naturpromenad)
16. Åka pulka
17. Åka snöskoter
18. Åka båt
19. Paddla
20. Elda brasa
21. Grilla korv
22. Träna
23. Vila
24. Slappa
25. Lyssna på musik
26. Ha kul med vänner
27. Hänga på stranden (gå på stranden)
28. Spela fotboll
29. Spela kubb
30. Titta på tv
31. Jogga (springa)
32. Åka på dagsutflykt
33. Gå på restaurang
34. Besöka museum
35. Gå på konsert
36. Spela kort
37. Odla
38. Pyssla
39. Åka kälke
40. Isfiske
41. Åka långfärdsskridskor
42. Besöka gravar (besöka kyrkogård)
43. Tända ljus
44. Spela schack
45. Spela golf
46. Spela tennis
47. Spela brännboll
48. Bowla
49. Gå på gym
50. Yoga
51. Åka på weekend
52. Sova middag
53. Ligga i hängmatta
54. Plocka blommor
55. Fågelskådning
56. Fotografera
57. Sticka
58. Dansa
59. Gå på spa
60. Gå på gudstjänst
61. Ha middagsbjudning
62. Åka motorcykel
63. Besöka nationalpark
64. Spela padel
65. Spela boule
66. Spela krocket
67. Meditera
68. Virka

### D1706_01 – Nämn en gröda som odlas på åkrar eller i frukthagar i Norden eller Baltikum och skördas på sommaren eller hösten.
Granice: Växter för människor eller foder som odlas på åker eller i frukthage och skördas sommar eller höst; inte färdiga rätter, konserver, vilda växter eller djur.
Osnovni popis: Potatis; Havre; Vete; Råg; Korn; Äpple; Päron; Plommon; Körsbär; Jordgubbar; Morötter; Rödbetor; Kålrot; Vitkål; Lök; Raps; Sockerbetor; Majs; Ärter; Timotej; Lin
Novi:
1. Tomat (tomater)
2. Gurka
3. Pumpa
4. Squash (zucchini)
5. Sallat
6. Rädisor
7. Broccoli
8. Blomkål
9. Rödkål
10. Brysselkål
11. Purjolök
12. Palsternacka
13. Hallon
14. Svarta vinbär
15. Röda vinbär
16. Krusbär
17. Havtorn
18. Surkörsbär
19. Rabarber
20. Bondbönor (åkerbönor)
21. Klöver
22. Vårvete
23. Höstvete
24. Rödlök
25. Vitlök
26. Selleri
27. Rotselleri
28. Savojkål
29. Grönkål
30. Spetskål
31. Spenat
32. Rättika
33. Kålrabbi
34. Sparris
35. Björnbär
36. Aronia
37. Odlade blåbär
38. Tranbär
39. Bruna bönor
40. Gula ärtor
41. Foderärter
42. Hampa
43. Humle
44. Foderbetor
45. Vårkorn
46. Höstråg
47. Rågvete
48. Bovete
49. Dill
50. Persilja
51. Gräslök
52. Kummin
53. Senap
54. Solros
55. Mandelpotatis
56. Jordärtskocka
57. Schalottenlök
58. Gräs
59. Kinakål
60. Majrova
61. Lupin
62. Foderkål
63. Hasselnöt
64. Valnöt
65. Sötpotatis
66. Koriander
67. Fänkål
68. Aprikos
69. Vindruvor
70. Kronärtskocka
71. Svartrot

### D1801_01 – Nämn utländska fotbollsklubbar där kända spelare från Norden eller Baltikum har spelat.
Granice: Klubben ska ligga i ett annat land än spelarens hemland. Klubbar i samma land som spelarens hemland räknas inte, även om de ligger utomlands för andra spelare.
Osnovni popis: Ajax; Barcelona; Real Madrid; Manchester United; Liverpool; Juventus; Inter; AC Milan; Paris Saint-Germain; Arsenal; Chelsea; Tottenham Hotspur; Manchester City; Borussia Dortmund; Celtic; Feyenoord; Everton; Aston Villa; Sporting CP; Parma; Bolton Wanderers; Norwich City; LA Galaxy; Swansea City
Novi:
1. Bayern München (Bayern)
2. Roma
3. Lazio
4. Atlético Madrid
5. Valencia
6. Olympique Marseille
7. Olympique Lyon
8. AS Monaco
9. Benfica
10. Porto
11. Anderlecht
12. Club Brugge
13. PSV Eindhoven (PSV)
14. Rangers
15. Newcastle United
16. West Ham United
17. Schalke 04
18. Hamburger SV
19. Werder Bremen
20. Bayer Leverkusen
21. Napoli
22. Fiorentina
23. Bologna
24. Sevilla
25. Real Sociedad
26. Lille
27. Bordeaux
28. Standard Liège
29. AZ Alkmaar
30. FC Twente
31. Heerenveen
32. Utrecht
33. Leeds United
34. Leicester City
35. Southampton
36. Fulham
37. Crystal Palace
38. Wolverhampton Wanderers
39. Brighton
40. West Bromwich Albion
41. Blackburn Rovers
42. Galatasaray
43. Fenerbahçe
44. Olympiacos
45. Red Bull Salzburg
46. FC Basel
47. Dinamo Zagreb
48. VfL Wolfsburg
49. Eintracht Frankfurt
50. RB Leipzig
51. Torino
52. Atalanta
53. Genoa
54. Sampdoria
55. Udinese
56. Villarreal
57. Espanyol
58. Deportivo La Coruña
59. Málaga
60. Rennes
61. Nantes
62. Braga
63. Gent
64. Genk
65. Hearts
66. Aberdeen
67. Burnley
68. Stoke City
69. Sunderland
70. Middlesbrough
71. Birmingham City
72. Wigan Athletic
73. Cardiff City
74. Reading
75. Nottingham Forest
76. Brentford
77. Beşiktaş
78. Panathinaikos
79. AEK Aten
80. Zenit
81. Spartak Moskva
82. CSKA Moskva
83. Dynamo Kyiv
84. Shakhtar Donetsk
85. Rapid Wien
86. Young Boys
87. Grasshoppers
88. Legia Warszawa
89. Lech Poznań
90. Sparta Prag
91. Slavia Prag
92. Ferencváros
93. Hajduk Split
94. Röda stjärnan
95. Seattle Sounders
96. New York Red Bulls
97. Inter Miami
98. LAFC
99. Vancouver Whitecaps
100. Al-Nassr
101. Al-Hilal

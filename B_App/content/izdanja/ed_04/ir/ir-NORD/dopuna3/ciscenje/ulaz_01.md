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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna3\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D30102_01 – Nämn en stad i Europa eller Asien med mer än en miljon invånare.
Granice: Räknas är städer i Europa eller Asien med över en miljon invånare, även storstadsregioner; städer med en miljon eller färre räknas inte.
Osnovni popis: Moskva; London; Paris; Berlin; Madrid; Rom; Istanbul; Wien; Peking; Shanghai; Tokyo; Mumbai; Delhi; Seoul; Bangkok; Jakarta; Manila; Singapore; Hongkong; Sankt Petersburg; Barcelona; Hamburg; München; Milano; Neapel; Budapest; Warszawa; Bukarest; Kiev; Minsk; Lissabon; Aten; Belgrad; Prag; Köln; Amsterdam; Bryssel; Dublin; Ankara; Teheran; Bagdad; Riad; Dubai; Kabul; Dhaka; Karachi; Lahore; Kalkutta; Chennai; Bengaluru; Hyderabad; Hanoi; Ho Chi Minh-staden; Kuala Lumpur; Taipei; Pyongyang; Guangzhou; Shenzhen; Chongqing; Tianjin; Chengdu; Xi'an; Hangzhou; Wuhan; Nanjing; Osaka; Yokohama; Nagoya; Sapporo; Busan; Taschkent; Almaty; Astana; Ulan Bator; Baku; Tbilisi; Jerevan; Charkiv; Odessa; Sofia; Novosibirsk; Jekaterinburg; Kazan; Nizjnij Novgorod; Samara; Ufa; Perm; Volgograd; Voronezj; Rostov vid Don; Tjeljabinsk; Omsk; Krasnojarsk; Lyon; Marseille; Toulouse; Lille; Manchester; Birmingham; Rotterdam; Antwerpen; Valencia; Sevilla; Turin; Stockholm; Köpenhamn; Helsingfors
Novi:
1. Zürich (Zurich)
2. Frankfurt (Frankfurt am Main)
3. Stuttgart
4. Düsseldorf (Dusseldorf)
5. Dortmund
6. Essen
7. Leipzig
8. Dresden
9. Bremen
10. Hannover
11. Nürnberg (Nuremberg)
12. Genua
13. Bologna
14. Florens (Firenze)
15. Palermo
16. Málaga (Malaga)
17. Bilbao
18. Zagreb
19. Riga
20. Thessaloniki (Saloniki)
21. Kraków (Krakow; Krakå)
22. Łódź (Lodz)
23. Katowice
24. Nice (Nizza)
25. Nantes
26. Bordeaux
27. Strasbourg (Strasbourg)
28. Glasgow
29. Liverpool
30. Leeds
31. Sheffield
32. Newcastle
33. Dnipro (Dnipropetrovsk)
34. Donetsk
35. Krasnodar
36. Saratov
37. Toljatti (Togliatti)
38. Izjevsk
39. Barnaul
40. Irkutsk
41. Chabarovsk (Khabarovsk)
42. Jaroslavl
43. Uljanovsk
44. Wladiwostok (Vladivostok)
45. Bursa
46. Adana
47. Gaziantep
48. Konya
49. Kayseri
50. Mersin
51. Diyarbakır (Diyarbakir)
52. Antalya
53. Damaskus
54. Aleppo
55. Beirut
56. Amman
57. Tel Aviv
58. Jerusalem
59. Kuwait City (Kuwait)
60. Doha
61. Abu Dhabi
62. Mecka
63. Medina
64. Jeddah (Jidda)
65. Mashhad (Mashad)
66. Isfahan
67. Shiraz
68. Tabriz
69. Karaj
70. Islamabad
71. Rawalpindi
72. Faisalabad
73. Peshawar
74. Multan
75. Pune (Poona)
76. Ahmedabad
77. Surat
78. Jaipur
79. Lucknow
80. Kanpur
81. Nagpur
82. Indore
83. Bhopal
84. Patna
85. Vadodara
86. Ludhiana
87. Agra
88. Nashik
89. Visakhapatnam
90. Coimbatore
91. Kochi (Cochin)
92. Chittagong
93. Rangoon (Yangon)
94. Mandalay
95. Phnom Penh
96. Da Nang
97. Haiphong
98. Harbin
99. Shenyang
100. Dalian
101. Qingdao
102. Jinan
103. Zhengzhou
104. Changsha
105. Kunming
106. Fuzhou
107. Xiamen
108. Suzhou
109. Wuxi
110. Ningbo
111. Dongguan
112. Foshan
113. Hefei
114. Nanchang
115. Taiyuan
116. Shijiazhuang
117. Ürümqi (Urumqi)
118. Lanzhou
119. Guiyang
120. Nanning
121. Changchun
122. Kobe
123. Kyoto
124. Fukuoka
125. Kawasaki
126. Saitama
127. Hiroshima
128. Sendai
129. Kitakyushu
130. Incheon
131. Daegu
132. Daejeon
133. Gwangju
134. Ulsan
135. Davao
136. Cebu
137. Quezon City
138. Surabaya
139. Bandung
140. Medan
141. Semarang
142. Palembang
143. Makassar
144. Bischkek (Bishkek)
145. Dusjanbe (Duschanbe)
146. Asjchabad (Ashgabat; Asjchabat)
147. Shymkent
148. Colombo
149. Kathmandu

### D30205_01 – Nämn en av Asiens längsta floder.
Granice: Floden ska helt eller delvis rinna genom Asien; floder som delas med Europa räknas, men Volga räknas inte eftersom den ligger helt i Europa.
Osnovni popis: Yangtze; Ganges; Huang He; Mekong; Indus; Brahmaputra; Tigris; Eufrat; Amur; Lena; Jenisej; Ob; Irtysh; Amu Darja; Syr Darja; Ural
Novi:
1. Salween (Salween-floden)
2. Irrawaddy (Irawadi; Irrawaddyfloden)
3. Chao Phraya
4. Songhua (Sungari)
5. Pärlfloden (Zhujiang; Pearl River)
6. Tarim
7. Narmada
8. Godavari
9. Krishna
10. Kaveri (Cauvery)
11. Yamuna (Jumna)
12. Sutlej
13. Chenab
14. Jhelum
15. Ravi
16. Kabulfloden
17. Helmand
18. Jordanfloden (Jordan)
19. Orontes
20. Kura (Kuraflod)
21. Aras (Araxes)
22. Kızılırmak (Kizilirmak; Halys)
23. Selenga
24. Kolyma
25. Indigirka
26. Angara
27. Jana
28. Tobol
29. Ishim
30. Pjandzj (Panj)
31. Karun
32. Ili
33. Chu
34. Yalu (Amnok)
35. Tumen
36. Han
37. Huai
38. Liao
39. Xi Jiang (Västfloden)
40. Han Jiang
41. Kapuas
42. Barito
43. Mahakam
44. Musi
45. Vita Nilen
46. Kuban
47. Terek
48. Mahanadi
49. Tapti
50. Kosi
51. Gandak
52. Sone
53. Teesta
54. Meghna
55. Padma

### D30401_01 – Nämn en bergssjö i Norden eller Baltikum som man når till fots.
Granice: Sjöar högt uppe i fjäll eller berg som man når genom att vandra. Sjöar på låglandet, i städer och sjöar som bara nås med båt, bil eller flyg räknas inte.
Osnovni popis: Gjende; Bessvatnet; Sitojaure; Tjaktjajaure; Alesjaure; Álftavatn; Langisjór; Veiðivötn; Ljótipollur
Novi:
1. Abiskojaure
2. Kaitumjaure
3. Teusajaure
4. Virihaure
5. Vastenjaure
6. Laitaure
7. Tarfalasjön (Tarfala sjö)
8. Rondvatnet
9. Russvatnet
10. Öskjuvatn (Askja)
11. Hvítárvatn
12. Frostastaðavatn
13. Kerlingarfjöll
14. Bygdin
15. Gjendebu

### D30403_01 – Nämn en ö i ett hav som många semesterfirare från Norden eller Baltikum reser till.
Granice: Ön ska ligga i ett hav eller en havsdel, t.ex. Östersjön, Nordsjön, Medelhavet eller Atlanten, och vara ett känt resmål; öar i sjöar och älvar räknas inte.
Osnovni popis: Mallorca; Kreta; Rhodos; Korfu; Malta; Gotland; Bornholm; Öland; Teneriffa; Gran Canaria; Ibiza; Sicilien; Sardinien; Cypern; Santorini; Mykonos; Åland; Lanzarote; Fuerteventura; Madeira; Menorca; Kos; Kefalonia; Zakynthos; Capri; Saaremaa; Gozo; Krk; Hvar; Formentera; Samos; Lesbos; Djerba; Hiiumaa
Novi:
1. Thassos
2. Skiathos
3. Skopelos
4. Naxos
5. Paros
6. Ios
7. Milos
8. Kalymnos
9. Karpathos
10. Symi
11. Lefkas (Lefkada)
12. Paxos
13. Ithaka
14. Alonissos
15. Chios
16. Egina (Aegina)
17. Poros
18. Hydra
19. Spetses
20. Euboea (Evia)
21. Korčula (Korcula)
22. Brač (Brac)
23. Vis
24. Mljet
25. Pag
26. Lošinj (Losinj)
27. Cres
28. Rab
29. Elba
30. Ischia
31. Procida
32. Lampedusa
33. Pantelleria
34. Stromboli
35. Lipari
36. Vulcano
37. Favignana
38. Korsika
39. Cabrera
40. La Palma
41. La Gomera
42. El Hierro
43. Porto Santo
44. Azorerna (Sao Miguel; São Miguel)
45. Kerkennah
46. Phuket
47. Koh Samui (Samui)
48. Koh Phi Phi (Phi Phi)
49. Koh Lanta
50. Koh Chang
51. Koh Tao
52. Koh Phangan (Koh Pha Ngan)
53. Bali
54. Lombok
55. Langkawi
56. Penang
57. Zanzibar
58. Mauritius
59. Réunion
60. Mahé
61. Kuba
62. Barbados
63. Jamaica
64. Aruba
65. Curaçao (Curacao)
66. Fanø
67. Rømø
68. Læsø
69. Anholt
70. Samsø
71. Ærø
72. Sylt
73. Rügen
74. Usedom
75. Föhr
76. Amrum
77. Fehmarn
78. Ven (Hven)
79. Orust
80. Tjörn
81. Marstrand
82. Fårö
83. Gotska Sandön
84. Utö
85. Kökar
86. Ruhnu
87. Kihnu
88. Muhu
89. Lofoten
90. Senja
91. Hitra
92. Spetsbergen (Svalbard)
93. Heimaey (Vestmannaeyjar)
94. Streymoy
95. Eysturoy
96. Orkneyöarna (Orkney)
97. Shetlandsöarna (Shetland)
98. Skye
99. Isle of Wight
100. Jersey
101. Guernsey
102. Isle of Man (Man)
103. Irland
104. Samothraki
105. Kythira
106. Kastellorizo
107. Andros
108. Tinos
109. Syros

### D30406_01 – Nämn en kanal i Norden eller Baltikum.
Granice: Räknas: konstgjorda vattenvägar med eget namn i ett land i regionen. Räknas inte: floder, sjöar, vikar och kanaler utanför regionen (t.ex. Kielkanalen).
Osnovni popis: Göta kanal; Trollhätte kanal; Saimaa kanal; Telemarkskanalen; Södertälje kanal; Strömsholmskanalen; Dalslands kanal; Christianshavns Kanal; Kinda kanal; Hjälmare kanal
Novi:
1. Hammarbykanalen (Hammarby kanal)
2. Djurgårdsbrunnskanalen (Djurgårdsbrunns kanal)
3. Vääksyn kanava (Vääksy kanal)
4. Taipaleen kanava (Taipale kanal)
5. Haldenkanalen (Halden kanal)
6. Frederiksholms Kanal
7. Slottskanalen
8. Falsterbokanalen (Falsterbo kanal)
9. Säffle kanal
10. Lilla Edets kanal
11. Odense Kanal
12. Nyhavn
13. Rosenlundskanalen
14. Karls grav (Karlsgraven)

### D30803_01 – Nämn ett djur som man ofta hittar i en trädgård i Norden eller Baltikum.
Granice: Insekter, spindlar, maskar, snäckor, groddjur, ödlor, fåglar och däggdjur som lever i eller regelbundet besöker en vanlig trädgård; inte tamdjur som hålls som husdjur och inte stora djur som älg eller björn.
Osnovni popis: Mask; Snigel; Nyckelpiga; Humla; Honungsbi; Fjäril; Kålfjäril; Myra; Spindel; Mullvad; Igelkott; Groda; Padda; Gräshoppa; Syrsa; Blomfluga; Trollslända; Kopparorm; Ödla; Fladdermus; Ekorre; Sparv; Rödhake; Koltrast; Talgoxe; Blåmes; Stare; Skata; Kråka; Mus; Myggor
Novi:
1. Hackspett (Större hackspett)
2. Gärdsmyg
3. Bofink
4. Grönfink
5. Pilfink
6. Grönsiska
7. Domherre
8. Steglits
9. Rödstjärt
10. Björktrast
11. Taltrast
12. Trast
13. Sidensvans
14. Svarthätta
15. Trädgårdssångare
16. Nötskrika
17. Nötväcka
18. Ringduva
19. Turkduva
20. Duva
21. Geting (Getingar)
22. Bålgeting
23. Skalbagge
24. Dagpåfågelöga (Påfågelöga)
25. Citronfjäril
26. Nässelfjäril
27. Tistelfjäril
28. Amiral
29. Aurorafjäril
30. Rapsfjäril
31. Nattfjäril
32. Mal
33. Tvestjärt
34. Bladlus
35. Tusenfoting
36. Gråsugga
37. Korsspindel
38. Hoppspindel
39. Vedbock
40. Skogssnigel
41. Spansk skogssnigel
42. Vinbergssnigel
43. Skogsödla
44. Snok
45. Huggorm
46. Vanlig groda
47. Åkergroda
48. Vattensalamander
49. Lökpadda
50. Hare (Skogshare; Fälthare)
51. Räv
52. Rådjur
53. Vildkanin (Kanin)
54. Mård
55. Vessla
56. Hermelin
57. Näbbmus
58. Sork (Åkersork)
59. Råtta
60. Jordhumla (Stenhumla; Trädgårdshumla)
61. Murarbi
62. Vedbi
63. Grävbi
64. Jordlöpare
65. Guldbagge
66. Rosenskalbagge
67. Bärfis
68. Flickslända
69. Husfluga (Fluga)
70. Knott
71. Fästing
72. Skorpionfluga
73. Silverfisk
74. Bäver
75. Hjorthumla
76. Mosshumla
77. Sandbi
78. Gökbi

### D30804_01 – Nämn ett dekorationsföremål som man hänger på väggen eller ställer fram som prydnad i hemmet.
Granice: Räknas: dekorativa föremål för hemmet. Räknas inte: möbler, textilier som mattor, gardiner och sängkläder, och vanlig belysning.
Osnovni popis: Tavla; Spegel; Vas; Ljusstake; Väggklocka; Fotoram; Affisch; Dala-häst; Rosemålad tallrik; Porslinsfigur; Glasskulptur; Makramé-vägghänge
Novi:
1. Skulptur (Statyett)
2. Ljuslykta (Lykta)
3. Litografi
4. Fototavla (Fotografi)
5. Prydnadsfat (Väggtallrik; Prydnadstallrik)
6. Dekorationsskål (Skål)
7. Adventsljusstake (Adventsstjärna; Julstjärna)
8. Tomtefigur (Tomte)
9. Gökur (Väggur; Pendyl)
10. Skeppsmodell (Flaskskepp)
11. Globus
12. Snöglob
13. Torkade blommor (Konstgjorda blommor)
14. Bokstöd
15. Väggdekoration (Väggdekor; Dekorativ skylt)
16. Spegelram
17. Trollfigur (Troll)
18. Julgranskula
19. Kristall (Kristallskål)
20. Stearinljus (Ljus)
21. Doftljus
22. Trädekoration
23. Kuckuksur
24. Rökelsehållare
25. Fågelfigur
26. Keramikfigur
27. Väggskulptur
28. Mobil (Tak mobil)
29. Porslinshund
30. Horn
31. Hjorthorn
32. Hjorthuvud (Älghuvud)
33. Gobelängram
34. Väggtavla
35. Brevlåda dekor
36. Julkrubba (Krubba)
37. Midsommarstång
38. Sommarblommor i vas

### D31002_02 – Nämn en familjebil, kombi eller minibil (MPV) som är vanlig i Norden eller Baltikum.
Granice: Modellnamn med tillverkare (till exempel "Volvo V90") av kombi, familjebil eller minibil (MPV) som säljs i regionen; småbilar, SUV:ar och djurnamn räknas inte.
Osnovni popis: Volkswagen Passat; Skoda Octavia; Volvo V90; Ford Mondeo; Toyota Avensis; Renault Scénic; Opel Zafira; Ford Galaxy; Volkswagen Touran; Renault Espace; Seat Alhambra; Volkswagen Sharan; Dacia Logan MCV; Mercedes-Benz E-klass Kombi; Audi A4 Avant; BMW 5-serien Touring; Peugeot 308 SW; Kia Ceed Sportswagon
Novi:
1. Volvo V70
2. Volvo V60
3. Volvo V50
4. Volvo 240 Kombi (Volvo 240)
5. Volvo 850 Kombi
6. Ford Focus Kombi
7. Ford S-Max
8. Ford C-Max
9. Opel Insignia Sports Tourer
10. Opel Astra Sports Tourer
11. Opel Meriva
12. Skoda Superb Kombi
13. Toyota Corolla Touring Sports
14. Toyota Verso
15. Toyota Prius+
16. Volkswagen Golf Variant
17. Volkswagen Passat Variant
18. Audi A6 Avant
19. BMW 3-serien Touring
20. Mercedes-Benz C-klass Kombi
21. Mercedes-Benz B-klass
22. Mercedes-Benz V-klass
23. Peugeot 407 SW
24. Peugeot 508 SW
25. Citroën C4 Picasso
26. Citroën Grand C4 Picasso
27. Citroën Xsara Picasso
28. Citroën C5 Tourer
29. Citroën Berlingo
30. Renault Mégane Grandtour
31. Renault Laguna Grandtour
32. Renault Grand Scénic
33. Seat Leon ST
34. Seat Altea XL
35. Hyundai i30 Kombi
36. Hyundai i40 Kombi
37. Kia Optima Sportswagon
38. Kia Carens
39. Mazda 6 Kombi
40. Mazda 5
41. Honda Civic Tourer
42. Honda Accord Tourer
43. Saab 9-3 SportCombi
44. Saab 9-5 SportCombi
45. Fiat Multipla
46. Fiat Tipo Kombi
47. Dacia Jogger
48. Volkswagen Caddy Maxi
49. Skoda Roomster
50. Peugeot 5008
51. Skoda Octavia Combi

### D31006_01 – Nämn en butikskedja eller välkänd butik för elektronik och vitvaror i något land i Norden eller Baltikum.
Granice: Räknas: butikskedjor och kända butiker för elektronik och vitvaror, även nätbutiker, i vilket land som helst i regionen. Räknas inte: märken på produkterna och allmänna varuhus.
Osnovni popis: Elgiganten; Elkjøp; Gigantti; Clas Ohlson; Power; Expert; Kjell & Company; Komplett; Webhallen; Pigu
Novi:
1. MediaMarkt (Media Markt)
2. Netonnet
3. Inet
4. Dustin
5. Proshop
6. Euronics
7. Elko (ELKO)
8. Tölvutek
9. Siba
10. Verkkokauppa.com (Verkkokauppa)
11. Hifi Klubben
12. Coolshop
13. Computersalg
14. Whiteaway
15. Lefdal
16. Ksenukai
17. Topo Centras
18. Arvutitark
19. Klick
20. Photopoint
21. 220.lv
22. RD Electronics
23. Cyberphoto
24. Elon
25. Onoff
26. Telia
27. Multitronic
28. Euronics Estonia
29. Mobilbutikken
30. Cdon
31. Elektroskandia
32. Hobbyhall
33. Gigantti Finland

### D31303_01 – Nämn en tv-programledare från något land i Norden eller Baltikum.
Granice: Räknas personer som leder tv-program, nyhetssändningar eller quiz i tv i ett land i regionen; skådespelare, musiker och programnamn räknas inte.
Osnovni popis: Fredrik Skavlan; Harald Eia; Carina Bergfeldt; Robert Aschberg; Logi Bergmann; Marko Reikop
Novi:
1. Filip Hammar
2. Fredrik Wikingsson
3. Fredrik Lindström
4. Anders Lundin
5. Kristian Luuk
6. Peter Jihde
7. Petra Mede
8. Gina Dirawi
9. Sarah Dawn Finer
10. Christer Björkman
11. Janne Josefsson
12. Jesper Rönndahl
13. Jessica Almenäs
14. Gry Forssell
15. Anne Lindmo
16. Ivar Dyrhaug
17. Jon Almaas
18. Thomas Giertsen
19. Nadia Hasnaoui
20. Lise Rønne
21. Sofie Linde
22. Mikael Bertelsen
23. Anders Breinholt
24. Jes Dorph-Petersen
25. Tuomas Enbuske
26. Heikki Paasonen
27. Jaajo Linnonmaa
28. Sanna Kojo
29. Gísli Marteinn Baldursson (Gísli Marteinn)
30. Egill Helgason
31. Þóra Arnórsdóttir
32. Sigmar Guðmundsson
33. Anu Välba
34. Mihkel Raud
35. Hannes Võrno
36. Andrius Tapinas
37. Edmundas Jakilaitis

### D31405_01 – Nämn en opera av en tonsättare från Norden eller Baltikum.
Granice: Tonsättaren ska vara född i Norden eller Baltikum; man ska ange operans titel, inte tonsättarens namn, och musikaler och operetter räknas inte.
Osnovni popis: Maskarade; Drot og Marsk; Saul og David; Birutė; Uguns un nakts; Kronbruden; Juha; Estrella de Soria; Barbara von Tisenhusen
Novi:
1. Antikrist
2. Tjenerindens fortælling (The Handmaid's Tale)
3. Gilgamesh
4. Tirfing
5. Arnljot
6. Ran
7. Fanal
8. Bäckahästen
9. Aladdin
10. Holländarn
11. Tintomara
12. Drömmen om Thérèse
13. Backanterna
14. Medea
15. Marionetter
16. Der heilige Berg (Det heliga berget)
17. Pohjalaisia (Österbottningar)
18. Ratsumies (Ryttaren)
19. Punainen viiva (Den röda linjen)
20. Kuningas lähtee Ranskaan (Kungen far till Frankrike)
21. Kullervo
22. Thomas
23. Vincent
24. Aleksis Kivi
25. Rasputin
26. L'amour de loin (Kärlek på avstånd)
27. Adriana Mater
28. Émilie
29. Viimeiset kiusaukset (De sista frestelserna)
30. Jungfrun i tornet
31. Aino
32. Kung Karls jakt
33. Pohjan neiti
34. Vikerlased
35. Cyrano de Bergerac
36. Baņuta
37. Pilėnai
38. Fra gamle dage

### D31406_01 – Nämn ett världskänt studioalbum av en internationell artist eller grupp.
Granice: Endast albumets titel räknas, inte artisten; singlar, EP-skivor och samlingsalbum räknas inte.
Osnovni popis: Thriller; Abbey Road; The Dark Side of the Moon; Nevermind; Back in Black; Rumours; Sgt. Pepper's Lonely Hearts Club Band; Let It Be; Purple Rain; Led Zeppelin IV; Born in the U.S.A.; Hotel California; The Wall; Appetite for Destruction; Bad; Off the Wall; Back to Black; 21; Brothers in Arms; Achtung Baby; OK Computer; Lemonade; Random Access Memories; Pet Sounds; Graceland; Born to Run; What's Going On; Exile on Main St.; Songs in the Key of Life; Meteora; Parachutes; Kind of Blue; Arrival
Novi:
1. Revolver
2. Rubber Soul
3. The White Album (Vita albumet; White Album)
4. Sticky Fingers
5. Let It Bleed
6. Physical Graffiti
7. Houses of the Holy
8. Machine Head
9. Paranoid
10. Master of Puppets
11. Metallica (Svarta albumet; Black Album)
12. Highway to Hell
13. Blood on the Tracks
14. Highway 61 Revisited
15. Blonde on Blonde
16. The Freewheelin' Bob Dylan
17. Horses
18. Tapestry
19. Blue
20. Harvest
21. After the Gold Rush
22. The Rise and Fall of Ziggy Stardust and the Spiders from Mars (Ziggy Stardust)
23. Hunky Dory
24. Low
25. Heroes
26. Let's Dance
27. London Calling
28. Never Mind the Bollocks
29. The Joshua Tree
30. War
31. The Unforgettable Fire
32. The Queen Is Dead
33. Unknown Pleasures
34. Closer
35. Is This It
36. Definitely Maybe
37. (What's the Story) Morning Glory? (Morning Glory)
38. Parklife
39. The Bends
40. Kid A
41. In Rainbows
42. Ten
43. Siamese Dream
44. Superunknown
45. In Utero
46. Bleach
47. Dookie
48. American Idiot
49. The Marshall Mathers LP
50. The Eminem Show
51. The Chronic
52. Illmatic
53. The Miseducation of Lauryn Hill
54. Dangerous
55. Like a Virgin
56. Like a Prayer
57. Ray of Light
58. 1989
59. Teenage Dream
60. Fearless
61. Folklore
62. Midnights
63. Lover
64. Reputation
65. Red
66. 19
67. 25
68. 30
69. ÷ (Divide)
70. x (Multiply)
71. + (Plus)
72. A Rush of Blood to the Head
73. X&Y
74. Viva la Vida or Death and All His Friends (Viva la Vida)
75. Mylo Xyloto
76. Anti
77. Loud
78. My Beautiful Dark Twisted Fantasy
79. The College Dropout
80. Graduation
81. Yeezus
82. Discovery
83. Homework
84. Sign o' the Times
85. 1999
86. Slippery When Wet
87. Use Your Illusion
88. The Number of the Beast
89. Powerslave
90. Wish You Were Here
91. Animals
92. A Night at the Opera
93. News of the World
94. Eagles
95. Waterloo
96. Voulez-Vous
97. Super Trouper
98. The Visitors
99. Look Sharp!
100. Joyride
101. Happy Nation (The Sign)
102. The Final Countdown
103. Debut
104. Post
105. Homogenic
106. Vespertine
107. Ágætis byrjun
108. Body Talk
109. True
110. Stories
111. Dangerously in Love
112. Beyoncé
113. Tragic Kingdom
114. Jagged Little Pill
115. Thank U, Next
116. Whitney Houston
117. Music Box
118. Spice
119. Fine Line
120. Future Nostalgia
121. Hit Me Hard and Soft
122. Sour
123. Frank

### D31506_01 – Nämn en tecknad figur från barnprogram som visades i minst två av regionens länder under 1970- till 2000-talet.
Granice: Gäller animerade figurer från barn-tv eller tecknade barnserier; figurer från filmer för vuxna, leksaker och tecknade serier utan tv-visning räknas inte.
Osnovni popis: Kalle Anka; Mickey Mouse; Tom; Jerry; Smurfarna; Mumintrollen; Bamse; Nalle Puh; Chip och Chap; Fred Flintstone; Ninja Turtles; Pikachu; Vovk; Tintin
Novi:
1. Långben (Goofy)
2. Pluto
3. Bugs Bunny (Snurre Sprätt)
4. Daffy Duck
5. Tweety (Pipi)
6. Sylvester
7. Road Runner
8. Wile E. Coyote
9. Rosa pantern (Pink Panther)
10. Scooby-Doo
11. Alfons Åberg
12. Pelle Svanslös
13. Rasmus Klump (Rasmus Nalle)
14. Pettson och Findus (Pettson; Findus)
15. Barbapapa
16. Biet Maja (Maja)
17. Pingu
18. Snobben (Snoopy)
19. Charlie Brown
20. Garfield
21. He-Man
22. Skeletor
23. Peppa Gris (Peppa Pig)
24. Bob Byggaren
25. Bolibompadraken (Bolibompa)
26. Asterix (Obelix)
27. Lucky Luke
28. Heidi
29. Nils Holgersson
30. Sailor Moon
31. Goku (Son Goku)
32. Lilla My
33. Snusmumriken
34. Babar
35. Tjeburasjka (Cheburashka)
36. Vinni-Pukh
37. Gummibjörnarna
38. Dumbo
39. Kalle Anka och hans vänner
40. Knatte (Kalle Ankas brorsöner)
41. Farbror Joakim (Joakim von Anka)
42. Fantomen
43. Mighty Mouse
44. Popeye (Karl-Alfred)
45. Heman
46. Transformers
47. Digimon
48. Dragon Ball
49. Spindelmannen
50. Stålmannen
51. Batman

### D31604_01 – Nämn ett internet- eller teknikföretag som grundades efter 1975 och är känt för tjänster, appar, spel eller teknik.
Granice: Företaget ska ha grundats efter 1975. Äldre bolag och rena hårdvarutillverkare räknas inte.
Osnovni popis: Google; Amazon; Netflix; Facebook; Spotify; Klarna; Skype; Rovio; Bolt; Uber; Airbnb; Booking.com; Zalando; Wolt; Supercell; Vinted; Truecaller; Opera; Mojang
Novi:
1. Microsoft
2. Oracle
3. Adobe
4. Electronic Arts (EA)
5. Activision
6. Twitter (X)
7. Instagram
8. WhatsApp
9. YouTube
10. TikTok
11. Snapchat
12. Pinterest
13. LinkedIn
14. eBay
15. PayPal
16. Dropbox
17. Slack
18. Zoom
19. Discord
20. Reddit
21. Twitch
22. Steam (Valve)
23. Epic Games
24. Blizzard
25. Ubisoft
26. Paradox Interactive
27. DICE
28. King (Candy Crush)
29. Tinder
30. Foodora
31. Just Eat
32. Glovo
33. Revolut
34. Stripe
35. SoundCloud
36. Tidal
37. Voi
38. Tink
39. iZettle
40. Trustly
41. Wise (TransferWise)
42. Pipedrive
43. Veriff
44. Playtech
45. Kahoot!
46. Vipps
47. Finn.no
48. Funcom
49. Trustpilot
50. Zendesk
51. Unity
52. IO Interactive
53. MobilePay
54. Vivino
55. NordVPN (Nord Security)
56. Surfshark
57. Paysera
58. Eneba
59. Hostinger
60. Printful
61. Mintos
62. CCP Games
63. Yahoo
64. Netscape
65. AOL
66. Craigslist
67. Alibaba
68. Tencent
69. Baidu
70. Roblox
71. Zynga
72. Starship Technologies
73. Fortumo
74. Cognite

### D31604_02 – Nämn ett programmeringsspråk.
Granice: Ett språk man skriver program i. Ramverk, bibliotek, programvara och märkspråk som HTML och CSS räknas inte.
Osnovni popis: Python; Java; JavaScript; C; C++; C#; PHP; Ruby; Swift; Kotlin; Go; Rust; TypeScript; Perl; R; Scala; Visual Basic; Dart; BASIC; Haskell; Lua; Pascal; COBOL; Fortran; Erlang; Elixir; Lisp; Prolog; Objective-C; Julia; Groovy; F#; Ada; Smalltalk; Clojure; Brainfuck; Whitespace
Novi:
1. SQL
2. Assembler (Assembly)
3. Matlab
4. Delphi
5. Scratch
6. Bash
7. PowerShell
8. Awk
9. Scheme
10. Racket
11. OCaml
12. ML
13. Nim
14. Crystal
15. Zig
16. D
17. Tcl
18. Logo
19. ALGOL
20. APL
21. Forth
22. PL/I
23. RPG
24. VBA
25. Solidity
26. Eiffel
27. Simula
28. Modula-2
29. Oberon
30. Occam
31. Self
32. Raku
33. CoffeeScript
34. Elm
35. PureScript
36. Hack
37. Apex
38. ABAP
39. GDScript
40. Verilog
41. VHDL
42. SAS
43. Rexx
44. J
45. K
46. Chapel
47. Visual Basic .NET (VB.NET)
48. Transact-SQL
49. Processing
50. Wolfram
51. Mercury
52. Pike
53. Ceylon

### D31904_01 – Nämn en friidrottsgren, till exempel löpning, hopp eller kast.
Granice: Räknas alla grenar i friidrott: banlöpning, hoppgrenar, kastgrenar, mångkamp och landsvägslöpning. Inte simning eller andra sporter.
Osnovni popis: 100 meter; 200 meter; 400 meter; 800 meter; 1500 meter; 5000 meter; 10 000 meter; Maraton; Halvmaraton; Häcklöpning; Hinderlöpning; Stafettlöpning; Längdhopp; Höjdhopp; Stavhopp; Tresteg; Kulstötning; Diskuskastning; Släggkastning; Spjutkastning; Tiokamp; Sjukamp; Gång; Terränglöpning; Landsvägslöpning
Novi:
1. 60 meter
2. 300 meter
3. 600 meter
4. 1000 meter
5. 2000 meter
6. 3000 meter
7. 60 meter häck
8. 100 meter häck
9. 110 meter häck
10. 400 meter häck
11. 50 km gång
12. 35 km gång
13. 4x100 meter stafett
14. 4x400 meter stafett
15. Mixed stafett
16. Femkamp
17. Mil (Engelsk mil)
18. 10 km landsväg
19. 5 km landsväg
20. Viktkastning
21. Hammarkastning
22. Disk
23. Stav
24. Höjd
25. Backlöpning
26. Ultramaraton
27. Maratongång

### D32103_01 – Nämn en giftig svamp som ofta förväxlas med en ätlig svamp.
Granice: Svampen ska vara giftig för människor och det ska finnas en vanlig ätlig svamp som den lätt kan förväxlas med; ätliga svampar och svampar som bara är oangenäma att äta räknas inte.
Osnovni popis: Grön flugsvamp; Vit flugsvamp; Falsk kantarell; Galenskivling
Novi:
1. Röd flugsvamp (Flugsvamp)
2. Panterflugsvamp
3. Toppig giftspindling
4. Stenmurkla

### D32203_01 – Nämn ett mätinstrument eller en mätapparat som används för att mäta något, till exempel längd, temperatur, tid eller vikt.
Granice: Ett redskap eller en apparat som mäter en storhet. Själva måttenheterna (meter, grad, kilo) räknas inte, och inte heller mätningen eller storheten.
Osnovni popis: Termometer; Barometer; Våg; Linjal; Måttband; Kompass; Stoppur; Hastighetsmätare; Vägmätare; Blodtrycksmätare; Mätglas; Alkometer; Pulsmätare; Stegräknare; Voltmeter; Amperemeter; Multimeter; Skjutmått; Regnmätare; Elmätare; Vattenmätare; Gasmätare; Ekolod; Seismograf; Geigerräknare; Hygrometer; Mikrometer; Oscilloskop; Anemometer; Manometer; pH-mätare; Decibelmätare; Sextant; Lod; Teodolit; Hydrometer; Luxmeter
Novi:
1. Vattenpass (Vatten pass)
2. Tumstock
3. Rullmått
4. Gradskiva
5. Timglas
6. Klocka
7. Armbandsur (Ur)
8. Solur
9. Äggklocka (Timer; Kökstimer)
10. Metronom
11. Analysvåg
12. Pipett
13. Byrett
14. Höjdmätare (Altimeter)
15. Radar
16. Lidar
17. Laseravståndsmätare (Avståndsmätare)
18. Varvräknare
19. Bränslemätare (Bensinmätare)
20. Taxameter
21. Wattmätare
22. Ohmmeter
23. Spektrometer
24. Refraktometer
25. Densitometer
26. Areometer
27. Dosimeter
28. Radonmätare
29. Koldioxidmätare
30. Blodsockermätare (Glukometer)
31. Pulsoximeter
32. Spirometer
33. Lutningsmätare (Klinometer)
34. Accelerometer
35. Magnetometer
36. Seismometer
37. Planimeter
38. Kurvimeter
39. Bladmått
40. Mätklocka
41. Totalstation
42. Nivellerinstrument
43. Mätkedja
44. Oljesticka
45. Däcktrycksmätare
46. Pyranometer
47. Barograf
48. Termograf
49. Tidvattenmätare
50. Pegel (Vattenståndsmätare)
51. Aneroidbarometer
52. Fartmätare
53. Dopplerradar
54. Mikrometerskruv
55. Passare
56. Vinkelhake
57. Lasermätare

### D32401_01 – Nämn kända filosofer och essäister
Granice: Filosofer och essäister från alla tider och länder räknas; rena romanförfattare och poeter räknas bara om de är kända för filosofiska eller essäistiska verk.
Osnovni popis: Sokrates; Platon; Aristoteles; Epikuros; Seneca; Marcus Aurelius; Augustinus; Thomas av Aquino; Machiavelli; Montaigne; Erasmus av Rotterdam; Francis Bacon; Descartes; Pascal; Spinoza; Locke; Hobbes; Hume; Berkeley; Leibniz; Voltaire; Rousseau; Diderot; Montesquieu; Adam Smith; Kant; Hegel; Schopenhauer; Kierkegaard; Marx; John Stuart Mill; Nietzsche; Tocqueville; Emerson; Thoreau; Husserl; Heidegger; Wittgenstein; Sartre; Simone de Beauvoir; Camus; Hannah Arendt; Adorno; Habermas; Foucault; Deleuze; Popper; Bertrand Russell; Konfucius; Laozi; Swedenborg; Holberg; Arne Næss; Georg Henrik von Wright; Emmanuel Levinas; Isaiah Berlin
Novi:
1. Thales (Thales från Miletos)
2. Anaximander
3. Parmenides
4. Herakleitos
5. Pythagoras
6. Demokritos
7. Zenon
8. Diogenes
9. Epiktetos
10. Plotinos
11. Boëthius
12. Anselm av Canterbury
13. Peter Abelard (Abelard)
14. Duns Scotus
15. William av Ockham (Ockham)
16. Averroës (Ibn Rushd)
17. Avicenna (Ibn Sina)
18. Al-Farabi
19. Al-Ghazali
20. Maimonides
21. Giordano Bruno
22. Thomas More
23. Hugo Grotius
24. Giambattista Vico
25. Condorcet
26. d'Alembert
27. Edmund Burke
28. Jeremy Bentham
29. Fichte
30. Schelling
31. Herder
32. Auguste Comte
33. Feuerbach
34. Friedrich Engels (Engels)
35. Dilthey
36. Henri Bergson (Bergson)
37. Gottlob Frege (Frege)
38. Charles Sanders Peirce (Peirce)
39. William James
40. John Dewey
41. Alfred North Whitehead (Whitehead)
42. G.E. Moore (Moore)
43. Rudolf Carnap (Carnap)
44. A.J. Ayer (Ayer)
45. Willard Van Orman Quine (Quine)
46. Thomas Kuhn
47. Paul Feyerabend
48. John Rawls (Rawls)
49. Robert Nozick
50. Peter Singer
51. Martha Nussbaum
52. John Searle
53. Hilary Putnam
54. Richard Rorty
55. Saul Kripke
56. Donald Davidson
57. Jacques Derrida (Derrida)
58. Jean-François Lyotard (Lyotard)
59. Jean Baudrillard (Baudrillard)
60. Roland Barthes
61. Claude Lévi-Strauss
62. Maurice Merleau-Ponty
63. Simone Weil
64. Hans-Georg Gadamer
65. Walter Benjamin
66. Max Horkheimer (Horkheimer)
67. Herbert Marcuse (Marcuse)
68. Erich Fromm
69. Slavoj Žižek (Zizek)
70. Giorgio Agamben
71. Byung-Chul Han
72. Peter Sloterdijk
73. Zygmunt Bauman
74. José Ortega y Gasset (Ortega y Gasset)
75. Miguel de Unamuno
76. Emil Cioran (Cioran)
77. Cicero
78. Plutarchos
79. Lucretius
80. Mengzi (Mencius)
81. Zhuangzi
82. Mozi
83. Han Feizi
84. Nagarjuna
85. George Orwell
86. Susan Sontag
87. Joan Didion
88. James Baldwin
89. William Hazlitt
90. Samuel Johnson
91. Thomas Carlyle
92. John Ruskin
93. Matthew Arnold
94. G.K. Chesterton (Chesterton)
95. Christopher Hitchens (Hitchens)
96. Stefan Zweig
97. Harald Høffding (Høffding)
98. Poul Martin Møller
99. Georg Brandes
100. Peter Wessel Zapffe (Zapffe)
101. Knud Ejler Løgstrup (Løgstrup)
102. Axel Hägerström (Hägerström)
103. Ingemar Hedenius (Hedenius)
104. Anders Wedberg
105. Jaakko Hintikka
106. Edvard Westermarck (Westermarck)
107. Eino Kaila
108. Jaan Kaplinski
109. Alf Ross
110. Johan Gottlieb Fichte
111. Aristippos
112. Anaxagoras
113. Empedokles
114. Protagoras
115. Gorgias

### D32404_01 – Nämn ett typsnitt eller en typsnittsklass.
Granice: Namn på ett enskilt typsnitt (t.ex. Arial) eller en typsnittsklass (t.ex. antikva, grotesk); inte program, operativsystem eller filformat.
Osnovni popis: Arial; Times New Roman; Helvetica; Calibri; Verdana; Comic Sans; Georgia; Garamond; Futura; Courier New; Tahoma; Segoe UI; Roboto; Impact; Baskerville; Cambria; Palatino; Bodoni; Didot; Frutiger; Univers; Gill Sans; Franklin Gothic; Open Sans; Consolas; Papyrus; Wingdings; Antikva; Grotesk; Skrivstil; Fast bredd; Egyptienne; Fraktur
Novi:
1. Bookman Old Style (Bookman)
2. Century Gothic
3. Lucida Sans (Lucida)
4. Trebuchet MS (Trebuchet)
5. Candara
6. Corbel
7. Constantia
8. Rockwell
9. Optima
10. Myriad
11. Minion
12. Sabon
13. Caslon
14. Bembo
15. Perpetua
16. Cooper Black
17. Lato
18. Montserrat
19. Poppins
20. Raleway
21. Oswald
22. Playfair Display
23. Merriweather
24. Source Sans
25. Noto Sans
26. Ubuntu
27. Inter
28. Fira Sans
29. PT Sans
30. San Francisco
31. Avenir
32. Gotham
33. Proxima Nova
34. DIN
35. Akzidenz-Grotesk
36. Neue Haas Grotesk
37. Clarendon
38. Rotis
39. Trajan
40. Copperplate
41. Brush Script
42. Lucida Handwriting
43. Zapfino
44. Bauhaus
45. Edwardian Script
46. Old English Text
47. Curlz
48. Jokerman
49. Chiller
50. Stencil
51. OCR-A
52. Webdings
53. Symbol
54. Monaco
55. Menlo
56. Lucida Console
57. Source Code Pro
58. Fira Code
59. JetBrains Mono
60. Inconsolata
61. Kursiv
62. Renässansantikva (Garalde)
63. Nyklassicistisk antikva (Didone)
64. Mekanisk antikva
65. Gotisk skrift (Blackletter)
66. Dekorativt typsnitt
67. Sabon Next
68. Frutiger Next
69. Segoe Script
70. Century Schoolbook
71. Book Antiqua
72. Lucida Bright
73. Arial Black
74. Arial Narrow
75. Nimbus
76. Liberation Sans
77. DejaVu Sans
78. Droid Sans

### D32405_01 – Nämn ett språk med ursprung i Asien, Afrika eller Amerika som många i Norden eller Baltikum känner till.
Granice: Språk som har sitt ursprung utanför Europa och som talas av många människor; europeiska språk som spanska, portugisiska och ryska räknas inte, inte heller små lokala språk.
Osnovni popis: Arabiska; Kinesiska; Japanska; Hindi; Koreanska; Hebreiska; Thailändska; Vietnamesiska; Persiska; Indonesiska; Swahili; Tagalog; Amhariska; Yoruba; Quechua; Hausa
Novi:
1. Kantonesiska (Kantonesisk)
2. Bengali (Bengaliska)
3. Urdu
4. Panjabi (Punjabi)
5. Tamil
6. Telugu
7. Malayalam
8. Marathi
9. Gujarati
10. Kannada
11. Nepali
12. Sanskrit
13. Pashto (Pashtu)
14. Dari
15. Kurdiska
16. Somaliska
17. Tigrinja
18. Zulu
19. Xhosa
20. Berberspråk (Berbiska; Tamazight)
21. Malajiska
22. Burmesiska
23. Khmer
24. Lao (Laotiska)
25. Mongoliska
26. Tibetanska
27. Uiguriska
28. Kazakiska
29. Uzbekiska
30. Turkiska
31. Azerbajdzjanska
32. Maori
33. Navajo
34. Guarani
35. Nahuatl
36. Mayaspråk
37. Grönländska (Kalaallisut)
38. Inuktitut
39. Arameiska
40. Syriska
41. Sinhala (Singalesiska)
42. Hmong
43. Javanesiska
44. Lingala
45. Wolof
46. Igbo
47. Oromo
48. Fulani (Fula)
49. Hawaiianska
50. Cherokee
51. Sioux (Lakota)
52. Aymara
53. Kreolspråk
54. Tigre
55. Afar
56. Kinyarwanda
57. Shona
58. Mandingo
59. Twi
60. Malagassiska

### D32406_01 – Nämn bröllopsseder, steg eller föremål som är traditionella vid bröllop i Norden eller Baltikum.
Granice: Räknas seder, steg eller föremål som är en traditionell del av bröllop i minst ett land i regionen. Moderna påfund och allmänna saker utan särskild bröllopstradition räknas inte.
Osnovni popis: Vigselringar; Brudslöja; Brudbukett; Brudvals; Bunad; Brudkrona; Bröllopstårta; Skåltal; Morgongåva; Brudrov
Novi:
1. Brudkrans (Myrtenkrans)
2. Brudtärnor (Tärnor)
3. Marskalk
4. Brudskor
5. Kasta ris (Risregn)
6. Första dansen (Brudparsdans)
7. Skära tårtan (Skära bröllopstårtan)
8. Svensexa (Möhippa)
9. Bröllopsresa
10. Gästbok
11. Bröllopsmarsch (Bröllopsmarschen)
12. Fadern leder bruden (Fadern leder bruden till altaret)
13. Kyssa bruden (Brudkyss)
14. Brudgummens skål (Brudgumsskål)
15. Bröllopspresent (Bröllopsgåva)
16. Bordsplacering
17. Bröllopsinbjudan (Inbjudan)
18. Bröllopsfest
19. Bröllopsnatt
20. Sølje (Brudbrosch; Silversölja)
21. Brudebelte (Brudbälte)
22. Brudestol
23. Polterabend
24. Brudekys
25. Gulvvals
26. Pulmalaulud (Bröllopssånger)
27. Kāzu vainags (Bröllopskrans)
28. Rūtų vainikėlis (Rutakrans)
29. Hääkakku
30. Kaappaus
31. Brudgummens bukett (Nålblomma)
32. Ringbärare
33. Brudparets vigsel (Vigsel)
34. Brudens bröd
35. Brudgubbar
36. Sockerbröd
37. Bröllopsgalopp

# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga JIE

Igra: Interrail liga JIE – igrači iz regije (RO, MD, BG, GR, AL); odgovori na rumunjskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na rumunjskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\dopuna3\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D30102_01 – Numește un oraș din Europa sau Asia cu peste un milion de locuitori.
Granice: Se acceptă doar orașul propriu-zis cu peste un milion de locuitori, nu doar aglomerarea urbană din jur; orașele mai mici de un milion nu contează.
Osnovni popis: Londra; Paris; Moscova; Istanbul; Berlin; Madrid; Roma; Bucureşti; Sofia; Barcelona; Milano; Viena; Budapesta; Varşovia; Praga; Hamburg; München; Köln; Kiev; Harkov; Minsk; Kazan; Samara; Ekaterinburg; Novosibirsk; Ufa; Ulan Bator; Tokyo; Osaka; Yokohama; Beijing; Shanghai; Guangzhou; Shenzhen; Chongqing; Tianjin; Wuhan; Chengdu; Xi'an; Hangzhou; Nanjing; Harbin; Seul; Busan; Delhi; Mumbai; Kolkata; Chennai; Bangalore; Hyderabad; Karachi; Lahore; Dhaka; Bangkok; Jakarta; Manila; Hanoi; Ho Chi Minh; Singapore; Kuala Lumpur; Taipei; Hong Kong; Teheran; Bagdad; Riad; Dubai; Abu Dhabi; Tașkent; Baku; Tbilisi; Erevan; Almatî; Bişkek; Kabul; Damasc; Amman; Phnom Penh; Yangon
Novi:
1. Alep
2. Amsterdam
3. Ankara
4. Atena
5. Beirut
6. Belgrad
7. Birmingham
8. Bruxelles
9. Copenhaga
10. Cracovia
11. Dnipro (Nipru)
12. Donețk
13. Ierusalim
14. Isfahan
15. Islamabad
16. Izmir
17. Jaipur
18. Jeddah
19. Kyoto
20. Lisabona
21. Lvov (Liov)
22. Lyon
23. Marsilia
24. Mashhad
25. Mecca
26. Nagoya
27. Napoli
28. Odesa (Odessa)
29. Porto
30. Poznań
31. Pune
32. Rostov pe Don (Rostov)
33. Salonic
34. Sankt Petersburg (Sankt-Petersburg)
35. Sevilla
36. Stockholm
37. Tel Aviv
38. Torino
39. Valencia
40. Volgograd
41. Wrocław
42. Zaporijia
43. Bursa
44. Adana
45. Antalya
46. Konya
47. Gaziantep
48. Voronej
49. Perm
50. Krasnoiarsk
51. Omsk
52. Celeabinsk
53. Krasnodar
54. Pyongyang
55. Mosul
56. Basra
57. Shenyang
58. Dalian
59. Qingdao
60. Zhengzhou
61. Jinan
62. Hefei
63. Kunming
64. Taiyuan
65. Dongguan
66. Foshan
67. Suzhou
68. Changsha
69. Surat
70. Lucknow
71. Ahmedabad
72. Kanpur
73. Fukuoka
74. Sapporo
75. Kobe
76. Kaohsiung
77. Surabaya
78. Bandung
79. Medan
80. Davao
81. Quezon City
82. Peshawar
83. Faisalabad
84. Multan
85. Rawalpindi
86. Tabriz
87. Shiraz

### D30103_01 – Numește o localitate din regiune al cărei nume conține cuvântul pentru „alb” sau „negru”.
Granice: Contează localitățile din AL, BG, GR, MD și RO al căror nume conține cuvântul din limba locală pentru alb sau negru (ex. Alba Iulia, Byala, Negru Vodă). Nu contează orașele din afara regiunii, precum Belgrad sau Blackpool.
Osnovni popis: Alba Iulia; Lefkada; Belogradchik; Byala; Byala Slatina; Byala Cherkva; Chernomorets; Aspropyrgos; Aspra Spitia; Negru Vodă; Negrești; Albești
Novi:
1. Albești de Argeș
2. Albești de Muscel
3. Albești-Paleologu
4. Aspropotamos
5. Asprovalta
6. Bela Slatina
7. Belene
8. Beloslav
9. Belovo
10. Cherven Bryag
11. Lefkimmi
12. Mavromati
13. Mavrovouni
14. Albina
15. Negureni
16. Mavrolithari
17. Cherni Lom

### D30201_01 – Numește o țară prin care treceau rutele istorice ale Drumului Mătăsii între China și Europa.
Granice: Se acceptă țările pe al căror teritoriu au trecut efectiv rute comerciale ale Drumului Mătăsii; nu contează orașele, regiunile sau țările care au avut doar comerț ocazional cu China.
Osnovni popis: China; Iran; Afganistan; Uzbekistan; Turcia; Kazahstan; Turkmenistan; Kârgâzstan; Tadjikistan; Siria; Irak; Pakistan; India; Georgia; Armenia; Azerbaidjan; Mongolia
Novi:
1. Italia
2. Egipt
3. Nepal
4. Rusia
5. Israel
6. Liban

### D30204_01 – Numește o mare, un golf sau o strâmtoare din Europa sau Asia.
Granice: Corect este orice mare, golf, baie sau strâmtoare cu nume din Europa sau Asia, inclusiv Marea Mediterană; râuri, lacuri, insule și orașe nu contează.
Osnovni popis: Marea Neagră; Marea Egee; Marea Adriatică; Marea Mediterană; Bosfor; Dardanele; Marea Ionică; Marea Marmara; Marea Caspică; Marea Baltică; Marea Roșie; Golful Persic; Golful Corint; Strâmtoarea Gibraltar; Marea Nordului; Golful Bengal; Golful Oman; Golful Biscaya; Golful Finlandei; Golful Saronic; Golful Vlorë; Golful Taranto; Strâmtoarea Kerci; Strâmtoarea Messina; Strâmtoarea Ormuz; Strâmtoarea Malacca; Strâmtoarea Dover; Strâmtoarea Bering; Marea Azov; Strâmtoarea Bonifacio; Marea Tireniană; Marea Ligurică; Marea Creței; Marea Barents; Marea Japoniei; Marea Arabă; Marea Ochotsk; Golful Botnic; Golful Burgas; Strâmtoarea Otranto; Marea Kara
Novi:
1. Marea Galbenă
2. Marea Chinei de Est
3. Marea Chinei de Sud
4. Marea Filipinelor
5. Marea Andaman
6. Marea Laptev
7. Marea Siberiei de Est
8. Marea Ciukotka
9. Marea Bering
10. Marea Albă
11. Marea Aral
12. Marea Moartă
13. Marea Celtică
14. Marea Irlandei
15. Marea Mânecii
16. Golful Lion
17. Golful Kotor
18. Golful Termaic
19. Golful Argolic
20. Golful Aqaba
21. Golful Suez
22. Golful Aden
23. Golful Thailandei
24. Golful Tonkin
25. Golful Riga
26. Golful Gdańsk
27. Strâmtoarea Kattegat
28. Strâmtoarea Skagerrak
29. Strâmtoarea Øresund
30. Strâmtoarea Sund
31. Strâmtoarea Mânecii
32. Strâmtoarea Bab el-Mandeb
33. Strâmtoarea Sunda
34. Strâmtoarea Taiwan

### D30205_01 – Numește un vârf din Alpi.
Granice: Doar vârfuri individuale cu nume din Alpi, din orice țară; nu lanțuri montane, masive, pasuri sau munți din alte regiuni.
Osnovni popis: Mont Blanc; Matterhorn; Eiger; Jungfrau; Zugspitze; Grossglockner; Triglav; Monte Rosa; Ortler; Dachstein; Piz Bernina; Großvenediger; Finsteraarhorn; Gran Paradiso; Dufourspitze
Novi:
1. Dom
2. Lyskamm
3. Breithorn
4. Piz Palü
5. Piz Roseg
6. Allalinhorn
7. Alphubel
8. Täschhorn
9. Nadelhorn
10. Rimpfischhorn
11. Weissmies
12. Lagginhorn
13. Aiguille du Midi
14. Aiguille Verte
15. Grandes Jorasses
16. Dent du Géant
17. Barre des Écrins
18. La Meije
19. Mont Pelvoux
20. Civetta
21. Antelao
22. Tofana di Mezzo
23. Cima Tosa
24. Königspitze
25. Zuckerhütl
26. Similaun
27. Weißkugel
28. Hochfeiler
29. Sass Rigais
30. Langkofel
31. Sassolungo
32. Schlern
33. Großer Priel
34. Hoher Göll
35. Untersberg
36. Wendelstein
37. Hochvogel
38. Säuling
39. Pilatus
40. Rigi
41. Tödi
42. Wetterhorn
43. Blüemlisalp
44. Niesen
45. Mont Blanc de Cheilon
46. Piz Kesch
47. Piz Ela
48. Piz Linard
49. Fluchthorn
50. Parseierspitze
51. Schesaplana
52. Skrlatica
53. Jalovec
54. Stol
55. Grintovec

### D30301_01 – Numește semne rutiere sau marcaje de pe drum pe care le vezi în toată regiunea
Granice: Corect este orice semn rutier sau marcaj de pe drum, numit după sensul lui sau denumirea uzuală; semafoarele, vehiculele și tipurile de drumuri nu contează.
Osnovni popis: Stop; Trecere de pietoni; Limită de viteză; Cedează trecerea; Sens interzis; Drum cu prioritate; Linie continuă; Linie discontinuă; Depășire interzisă; Sens giratoriu; Curbă periculoasă; Pantă periculoasă; Trecere la nivel cu calea ferată; Lucrări pe drum; Parcare; Staționare interzisă; Drum fără ieșire; Sens unic; Direcție obligatorie; Animale sălbatice; Carosabil alunecos; Denivelare; Drum îngust; Interzis accesul vehiculelor cu tonaj mare; Interzis accesul bicicletelor; Interzis accesul motocicletelor; Stație de autobuz; Zonă pietonală; Săgeți de direcție pe carosabil; Bandă rezervată; Copii în trafic
Novi:
1. Interzis întoarcerea
2. Interzis virajul la stânga
3. Interzis virajul la dreapta
4. Interzis oprirea
5. Depășirea interzisă camioanelor
6. Sfârșitul interdicției de depășire
7. Sfârșitul limitării de viteză
8. Sfârșit de localitate
9. Încrucișare cu drum fără prioritate
10. Intersecție cu sens giratoriu
11. Intersecție cu drum cu prioritate
12. Cădere de pietre
13. Vânt lateral
14. Trecere pentru biciclete
15. Pistă pentru biciclete
16. Stație de tramvai
17. Stație de taxi
18. Spital
19. Benzinărie
20. Restaurant
21. Autostradă
22. Drum expres
23. Drum european
24. Bornă kilometrică
25. Marcaj pietonal
26. Linie de oprire
27. Linie de margine
28. Linie de ghidare
29. Marcaj pentru biciclete
30. Marcaj parcare
31. Marcaj loc de parcare handicapați
32. Ochi de pisică
33. Zonă de odihnă
34. Zonă de parcare
35. Fotoradar
36. Limită de înălțime
37. Limită de lățime
38. Limită de greutate
39. Interzis camioane
40. Cruce a Sf. Andrei
41. Atenție școală
42. Atenție animale
43. Atenție tramvai
44. Indicator kilometric
45. Interzis claxonatul

### D30303_01 – Numește o piesă sau un accesoriu al unei mașini, din interior sau din exterior.
Granice: Orice componentă sau accesoriu al unei mașini, din interior sau din exterior, cu nume general (fără marcă, model sau denumire de firmă); nu contează detaliile tehnice foarte specifice.
Osnovni popis: volan; roată; anvelopă; frână; disc de frână; far; oglindă; ștergător; motor; portbagaj; scaun; centură de siguranță; claxon; cutie de viteze; ambreiaj; eșapament; radiator; baterie; alternator; amortizor; parbriz; geam; capotă; ușă; bară de protecție; pedală; bujie; chiulasă; tetieră; scrumieră; brichetă; airbag; tablou de bord; caroserie; roată de rezervă; cric; jantă; semnalizator
Novi:
1. rezervor de combustibil (rezervor)
2. filtru de aer
3. filtru de ulei
4. filtru de combustibil
5. filtru de polen
6. pompă de apă
7. pompă de benzină
8. injector
9. carburator
10. turbină (turbosuflantă)
11. intercooler
12. colector de admisie
13. colector de evacuare
14. catalizator
15. tobă de eșapament (toba de eșapament)
16. filtru de particule
17. sondă lambda
18. curea de distribuție (distribuție)
19. lanț de distribuție
20. arbore cu came
21. arbore cotit
22. piston
23. bielă
24. bloc motor
25. diferențial
26. cardan (arbore cardanic)
27. semiaxă
28. bară stabilizatoare
29. arc (arcuri)
30. rulment de roată
31. butuc
32. cremalieră
33. servodirecție
34. pompă de frână
35. plăcuțe de frână
36. saboți de frână
37. tambur de frână
38. etrier
39. frână de mână
40. servofrână
41. ABS
42. stop (stopuri)
43. lumină de ceață (proiector de ceață)
44. lumină de marșarier
45. becuri
46. siguranțe (cutie de siguranțe)
47. demaror (electromotor)
48. bobină de inducție
49. delcou (distribuitor)
50. aer condiționat (climatizare)
51. torpedo (torpedou)
52. cotieră
53. husă (huse)
54. covorașe (covoraș)
55. plafon
56. parasolar
57. geam electric
58. închidere centralizată
59. cheie
60. telecomandă
61. alarmă
62. imobilizator
63. radio
64. casetofon
65. boxe (difuzoare)
66. antenă
67. hayon
68. portieră
69. aripă
70. spoiler
71. grilă radiator
72. emblemă (siglă)
73. număr de înmatriculare (plăcuță de înmatriculare)
74. capac de roată (capace roți)
75. cabluri de pornire
76. triunghi reflectorizant
77. trusă de prim ajutor
78. extinctor
79. vestă reflectorizantă
80. cablu de remorcare
81. lanțuri de zăpadă
82. portbagaj de acoperiș (bară portbagaj)
83. cârlig de remorcare
84. volant
85. schimbător de viteze (manetă de viteze)
86. pedală de accelerație (accelerație)
87. pedală de ambreiaj
88. pedală de frână
89. girofar
90. suport pahare
91. cuier
92. plafonieră
93. navigație (GPS)
94. camera de mers înapoi
95. senzori de parcare
96. husă volan
97. acoperiș panoramic
98. trapă
99. cutie de transfer

### D30305_01 – Numește un obiect pe care pasagerii îl duc cu ei în autobuz sau tramvai în această regiune.
Granice: Obiecte pe care călătorii le poartă sau le duc cu ei în vehicul (bagaje, cumpărături, echipament); nu sunt activități, animale sau vehicule.
Osnovni popis: Rucsac; Geantă; Ziar; Valiză; Sac de cumpărături; Cărucior; Ghiozdan; Cască; Umbrelă; Sticlă de apă; Laptop; Coș de piață; Buchet de flori; Colet; Chitară
Novi:
1. Pungă de plastic
2. Plasă de cumpărături
3. Sacoșă de rafie
4. Sac
5. Cutie
6. Portofel
7. Telefon mobil
8. Căști wireless
9. Tabletă
10. Carte
11. Revistă
12. Bilet
13. Abonament
14. Card de transport
15. Legitimație
16. Ochelari
17. Baston
18. Cârje
19. Cărucior pentru copii
20. Scaun cu rotile
21. Trotinetă
22. Bicicletă
23. Cutie de transport pentru animale
24. Rucsac de școală
25. Rucsac turistic
26. Geantă de sport
27. Geantă de mână
28. Geantă de laptop
29. Servietă
30. Geantă de umăr
31. Termos
32. Pahar de cafea
33. Sandviș
34. Flori
35. Cadou
36. Instrument muzical
37. Bagaje
38. Bagaj de mână
39. Cumpărături

### D30306_01 – Numește o parte a unei nave, din interior sau din exterior.
Granice: Orice parte a unui vas sau a unei bărci, din interior sau din exterior, este corectă; nu se acceptă tipuri de nave, persoane sau echipamente care nu sunt parte a corpului sau a dotării fixe.
Osnovni popis: Prova; Pupa; Punte; Cârmă; Elice; Catarg; Ancoră; Carenă; Coș; Motor; Cabină; Bucătărie; Salon; Scară; Bordaj; Babord; Tribord; Cală; Hublou; Balustradă; Pasarelă; Velă; Ventilator; Lanț; Chilă; Timonă; Cabestan; Bită; Rezervor; Coastă; Vergă; Bompres; Dunetă
Novi:
1. Etravă (Etrava)
2. Coca
3. Roata cârmei
4. Bară de cârmă
5. Linie de plutire
6. Sirenă
7. Troș
8. Parâmă
9. Frânghie
10. Odgon
11. Greement
12. Vele
13. Spinaker
14. Genoa
15. Cambuză
16. Cabina căpitanului
17. Puntea de comandă
18. Puntea superioară
19. Puntea inferioară
20. Sală mașini
21. Pompa de santină
22. Santină
23. Rezervor de balast
24. Balast
25. Ruder
26. Palan
27. Vinci
28. Troliu
29. Bolard
30. Ușă etanșă
31. Perete etanș
32. Barcă de salvare

### D30403_01 – Numește o insulă pe care turiștii din Europa de Sud-Est o cunosc ca destinație de vacanță
Granice: Orice insulă din Marea Mediterană, Marea Neagră, Marea Adriatică sau din Oceanul Atlantic unde turiștii din regiune merg în vacanță; nu contează dacă se ajunge pe pod sau nu; peninsulele nu contează.
Osnovni popis: Creta; Mallorca; Corfu; Santorini; Rodos; Mykonos; Cipru; Malta; Sicilia; Sardinia; Ibiza; Zakynthos; Kos; Hvar; Brač; Krk; Lefkada; Kefalonia; Paros; Naxos; Corsica; Capri; Gozo; Lanzarote; Tenerife; Madeira; Menorca; Formentera; Skiathos; Ischia; Burano; Milos; Ithaka; Samos; Korčula; Lesbos; Chios; Aegina; Thassos; Pag; Vis; Mljet; Lošinj; Cres; Rab; Elba; Paxos
Novi:
1. Skopelos
2. Alonissos
3. Skyros
4. Evia
5. Tinos
6. Syros
7. Sifnos
8. Folegandros
9. Antiparos
10. Ios
11. Amorgos
12. Kythira (Cythera)
13. Kalymnos
14. Karpathos
15. Symi
16. Patmos
17. Astypalea
18. Ikaria
19. Samothraki
20. Hydra
21. Spetses
22. Procida
23. Ponza
24. Giglio
25. Pantelleria
26. Lampedusa
27. Favignana
28. Ustica
29. Stromboli
30. Vulcano
31. Lipari
32. Salina
33. Panarea
34. Murano
35. Lido

### D30405_01 – Numește o pasăre de pradă care trăiește în munții din regiune.
Granice: Se acceptă păsările care vânează alte animale (ziua sau noaptea) și au populații în munții din regiune; nu se acceptă mamiferele și nici păsările care nu sunt de pradă.
Osnovni popis: Vultur auriu; Șoimul pelerin; Bufnița mare; Vultur negru; Gipetul
Novi:
1. Hoitar (Vultur alb; Vulturul egiptean)
2. Vultur pleșuv (Vultur grifon; Vulturul grifon)
3. Acvila țipătoare mare
4. Acvila țipătoare mică
5. Acvila de stâncă (Acvila lui Bonelli)
6. Acvila șerpar (Șerparul)
7. Acvila de munte (Acvila regală)
8. Acvila pitică (Acvila mică)
9. Acvila de câmp
10. Uliu păsărar
11. Uliu porumbar
12. Șorecar comun
13. Șorecar mare
14. Șorecar încălțat
15. Vânturel roșu
16. Vânturel de seară
17. Șoimul rândunelelor
18. Șoimul dunărean
19. Șoimul de munte
20. Cucuvea
21. Huhurez mare
22. Huhurez mic
23. Ciuf de pădure
24. Ciuf pitic

### D30503_01 – Numește un munte sau un lanț montan din regiune, unde se fac drumeții.
Granice: Se acceptă munți și lanțuri montane din Albania, Bulgaria, Grecia, Moldova sau România; nu se acceptă dealuri, văi, orașe sau stațiuni fără munte.
Osnovni popis: Carpați; Olimp; Făgăraș; Bucegi; Balcani; Apuseni; Rila; Pirin; Rodopi; Retezat; Piatra Craiului; Ceahlău; Vitoșa; Pind; Parnas; Pelion; Prokletije; Rodna; Maja e Jezercës; Musala; Tomorr; Parnitha
Novi:
1. Belasitsa
2. Bezbog
3. Cindrel
4. Ciucaș
5. Cozia
6. Dajti
7. Gamila
8. Giona
9. Giumalău
10. Kaimaktsalan
11. Korab
12. Lefka Ori
13. Mali i Korabit
14. Malyovitsa
15. Moldoveanu
16. Mytikas
17. Negoiu
18. Ossogovo
19. Parnassus
20. Parângul Mare
21. Parâng
22. Perelik
23. Poiana Ruscă
24. Postăvarul
25. Psiloritis
26. Rarău
27. Semenic
28. Siriu
29. Slavyanka
30. Smolikas
31. Sredna Gora
32. Stefani
33. Taygetos
34. Theth
35. Trascău
36. Tymfi
37. Valbona
38. Vihren
39. Vlădeasa
40. Voras
41. Vârful Omu
42. Călimani
43. Gutâi
44. Hășmaș
45. Penteleu
46. Piatra Mare
47. Țarcu
48. Godeanu
49. Lotru
50. Căpățânii
51. Iezer-Păpușa
52. Leaota
53. Bucșoiu
54. Buila-Vânturarița
55. Țibleș
56. Suhard
57. Oaș
58. Gilău
59. Muntele Mare
60. Metaliferi
61. Padiș
62. Parnonas
63. Menalo
64. Killini
65. Chelmos
66. Erymanthos
67. Panachaiko
68. Idi
69. Dikti
70. Vermio
71. Falakro
72. Orvilos
73. Peristeri
74. Kissavos
75. Ossa
76. Oita
77. Kallidromo
78. Vardousia
79. Imitos
80. Astraka
81. Dirfi
82. Strandzha
83. Balcanii Centrali
84. Rodopii
85. Golyam Perelik
86. Mala Musala
87. Dhëmbel
88. Gramoz
89. Nemërçka
90. Çika
91. Llogara
92. Bjeshkët e Nemuna
93. Karaburun
94. Pashtrik

### D30605_01 – Numește o parte a unei case sau a unei clădiri (structură sau element de construcție, de exemplu acoperiș, perete sau grindă)
Granice: Se acceptă elemente de construcție ale clădirii, interioare sau exterioare, ca acoperiș, perete, grindă, fundație. Nu se acceptă încăperi (bucătărie, cameră), mobilă, materiale (cărămidă, beton) sau unelte.
Osnovni popis: acoperiș; perete; fundație; grindă; stâlp; tavan; podea; fereastră; ușă; scară; balcon; terasă; coș de fum; subsol; fațadă; mansardă; balustradă; prag; șarpantă; pervaz; cornișă; fronton; streașină; soclu
Novi:
1. acoperiș în patru ape
2. acoperiș în două ape
3. acoperiș plat
4. învelitoare
5. țiglă
6. olane
7. șindrilă
8. șiță
9. jgheab
10. burlan
11. scurgere
12. luminator
13. lucarnă
14. pod
15. placă de beton
16. pivniță
17. parter
18. etaj
19. casa scării
20. treaptă
21. trepte
22. mână curentă
23. pridvor
24. cerdac
25. prispă
26. foișor
27. verandă
28. șemineu
29. toc
30. toc de ușă
31. toc de fereastră
32. tâmplărie
33. perete despărțitor
34. zidărie
35. zid portant
36. atic
37. plintă
38. dușumea
39. brâu
40. tirant
41. contravântuire
42. fermă

### D30801_01 – Numește alimente sau băuturi pe care le poți încălzi sau găti în cuptorul cu microunde, cunoscute în mai multe țări din Europa de Sud-Est.
Granice: Doar alimente și băuturi, nu vase sau aparate; trebuie să fie obișnuit să fie preparate sau reîncălzite la microunde în mai multe țări ale regiunii.
Osnovni popis: Popcorn; Pizza; Supă; Lapte; Cafea; Ceai; Orez; Cartofi; Ciorbă; Cârnați; Sarmale; Mămăligă; Fasole; Pui; Omletă; Pâine; Ciocolată; Terci de ovăz; Vin fiert; Brânză topită
Novi:
1. Supă la plic (Supă instant)
2. Paste (Paste făinoase)
3. Spaghete
4. Macaroane
5. Lasagna
6. Tăiței
7. Pizza congelată
8. Mâncare la pachet (Mâncare de ieri)
9. Mâncare gătită
10. Fasole boabe
11. Fasole bătută
12. Gulaș
13. Chiftele
14. Șnițel
15. Mug cake
16. Cacao
17. Lapte cald
18. Supă de pui
19. Ciorbă de perișoare
20. Hot dog
21. Hotdog
22. Crenvurști
23. Tortilla
24. Mâncare pentru bebeluși
25. Piure pentru copii

### D30804_01 – Numește un obiect de mobilier sau de lenjerie care se găsește de obicei în dormitor
Granice: Doar lucruri specifice dormitorului, pentru dormit sau odihnă (mobilier și lenjerie de pat); nu bucătărie, baie, decor sau obiecte care sunt și în alte camere.
Osnovni popis: Pat; Saltea; Dulap; Noptieră; Comodă; Pernă; Față de pernă; Cearșaf; Pătură; Plapumă; Cuvertură; Pătuț; Perdea; Măsuță de toaletă; Somieră; Cufăr
Novi:
1. Pat dublu
2. Pat matrimonial
3. Pat suprapus (Pat etajat)
4. Canapea extensibilă
5. Cadru de pat
6. Tăblie de pat
7. Lada de pat
8. Ladă de lenjerie
9. Saltea ortopedică
10. Topper
11. Plapumă de puf
12. Pernă ortopedică
13. Pernă decorativă
14. Lenjerie de pat
15. Cearceaf cu elastic
16. Husă de plapumă
17. Pled
18. Lampă de noptieră
19. Lampă de veghe
20. Dulap de haine
21. Saltea gonflabilă
22. Lada de zestre

### D30906_01 – Numește o gustare sărată (chipsuri, nuci, semințe sau similar) vândută în cel puțin două țări ale regiunii.
Granice: Acceptat este orice tip sau marcă de gustare sărată (chipsuri, nuci, semințe, floricele, biscuiți sărați) vândută în cel puțin două țări ale regiunii; dulciuri, ciocolată și prăjituri nu contează.
Osnovni popis: Lay's; Pringles; Doritos; Cheetos; Chio; Floricele de porumb; Alune sărate; Fistic; Semințe de floarea-soarelui; Pufuleți; Nachos; Tuc; Covrigi sărați; Semințe de dovleac
Novi:
1. Ruffles
2. Estrella
3. Lorenz
4. Pom-Bear
5. Chipsuri din cartofi
6. Grisine
7. Bețișoare sărate
8. Biscuiți sărați
9. Crackers
10. Salatini
11. Cips
12. Caju (Nuci caju)
13. Migdale
14. Pretzel
15. Cornulețe sărate
16. Alune de pădure
17. Alune de pământ
18. Biscuiți cu brânză
19. Pufuleți cu brânză
20. Porumb prăjit
21. Nuci pecan
22. Semințe de pepene

### D31202_01 – Numește o piesă de îmbrăcăminte sau încălțăminte purtată la sport sau la sala de fitness.
Granice: Se acceptă doar articole concepute pentru antrenament, alergare sau sport, nu articole de plajă și nu tricouri, cămăși sau bluze generale.
Osnovni popis: Pantaloni de trening; Adidași; Șort sportiv; Helanci; Costum de trening; Șosete sport; Mănuși de fitness; Bandană; Geacă de trening
Novi:
1. Tricou de alergare
2. Bustieră sport
3. Bustieră
4. Colanți sport
5. Pantaloni scurți
6. Hanorac sport
7. Fustă de tenis
8. Ghete de fotbal
9. Crampoane
10. Pantofi de alergare
11. Pantofi de sală
12. Mănuși de portar
13. Genunchiere
14. Ochelari de înot
15. Cască de înot

### D31303_01 – Numește o telenovelă sau o soap opera (serial dramatic de lungă durată, difuzat zilnic sau săptămânal), care a fost difuzată în această regiune.
Granice: Contează serialele dramatice de lungă durată difuzate la televiziune în regiune. Nu contează sitcom-urile și emisiunile de divertisment.
Osnovni popis: Dallas; Santa Barbara; Dinastia; Rubí; Marimar; Esmeralda
Novi:
1. Cassandra
2. Kassandra
3. Maria Mercedes
4. Betty la fea
5. Betty cea urâtă
6. Pasión de gavilanes
7. Salvajul
8. Wild at Heart
9. Rebelde
10. Rebelde Way
11. Maria Isabel
12. Beverly Hills 90210
13. Melrose Place
14. Falcon Crest
15. Sunset Beach
16. Sclava Isaura (Isaura)

### D31305_01 – Numește un cântec care a devenit celebru datorită unui film.
Granice: Se acceptă melodii scrise special pentru un film sau făcute celebre în lume prin coloana sonoră a unui film; nu se acceptă cântece care erau deja celebre înainte de film.
Osnovni popis: Hakuna Matata; Let It Go; My Heart Will Go On; Over the Rainbow; Eye of the Tiger; Moon River; Take My Breath Away; Gonna Fly Now; Flashdance... What a Feeling; (I've Had) The Time of My Life; Unchained Melody; Shallow; Never on Sunday; Zorba's Dance
Novi:
1. I Will Always Love You
2. A Whole New World
3. Circle of Life
4. Can You Feel the Love Tonight
5. Under the Sea
6. Colors of the Wind
7. Into the Unknown
8. We Don't Talk About Bruno
9. Skyfall
10. Live and Let Die
11. Goldfinger
12. Nobody Does It Better
13. Mrs. Robinson
14. (Everything I Do) I Do It for You (Everything I Do)
15. Lose Yourself
16. Ghostbusters
17. Footloose
18. Danger Zone
19. Stayin' Alive
20. Fame
21. You're the One That I Want
22. Summer Nights
23. I Don't Want to Miss a Thing
24. Singin' in the Rain
25. Edelweiss
26. Do-Re-Mi
27. My Favorite Things
28. The Bare Necessities
29. Be Our Guest
30. Beauty and the Beast (Tale as Old as Time)
31. Kiss the Girl
32. When You Wish Upon a Star
33. Zorba (Sirtaki)
34. Misirlou
35. Raindrops Keep Fallin' on My Head
36. Streets of Philadelphia
37. Do You Want to Build a Snowman
38. No Time to Die
39. Supercalifragilisticexpialidocious

### D31502_01 – Numește materiale și instrumente folosite la ora de arte plastice în școală.
Granice: Contează obiecte și materiale concrete folosite la desen, pictură, modelaj sau lucrări manuale; nu contează opere de artă, artiști, tehnici sau mărci comerciale.
Osnovni popis: creion colorat; acuarele; pensulă; paletă; guașă; hârtie de desen; carioca; lipici; foarfecă; plastilină; argilă; cărbune; șablon; creion de grafit; gumă de șters; cretă pastelată; carton; hârtie crepp; hârtie origami; șevalet; burete de pictură
Novi:
1. creioane cerate
2. creion cerat
3. cretă colorată
4. cretă
5. tuș
6. peniță
7. acuarelă lichidă
8. pahar pentru apă
9. planșetă
10. planșă
11. hârtie colorată
12. hârtie de calc
13. caiet de desen
14. clei alb
15. ace cu gămălie
16. mărgele
17. sclipici
18. bețișoare de înghețată
19. bețe de înghețată
20. sfoară
21. lut
22. gips

### D31701_01 – Numește o activitate sau un sport de iarnă practicat afară, în zăpadă sau pe ger, în această regiune.
Granice: Contează activități și sporturi făcute în aer liber pe timp rece sau în zăpadă sau gheață; nu contează activitățile de interior și nu contează simpla plimbare fără niciun echipament sau scop special.
Osnovni popis: Schi; Snowboard; Patinaj; Hochei pe gheață; Sanie; Schi de fond; Biatlon; Bob; Bătălie cu bulgări de zăpadă; Om de zăpadă; Îngeri în zăpadă; Escaladă pe cascade de gheață
Novi:
1. Sărituri cu schiurile
2. Sărituri de la trambulină
3. Patinaj artistic
4. Patinaj viteză
5. Curling
6. Plimbare cu sania
7. Plimbare cu sania trasă de cai
8. Snowmobil
9. Mers cu rachete de zăpadă
10. Rachete de zăpadă
11. Drumeție pe zăpadă
12. Schi de tură
13. Freeride
14. Pescuit la copcă
15. Pescuit pe gheață
16. Hochei cu mingea
17. Sănii (Săniuță; Sania)
18. Skeleton
19. Luge
20. Bandy
21. Iglu

### D31702_01 – Numește un costum sau un personaj pe care îl poartă oamenii la carnaval sau la un bal mascat în această regiune.
Granice: Contează orice costum sau personaj purtat la carnaval, la un bal mascat sau la obiceiurile de iarnă (de Anul Nou, de Crăciun); nu contează orașe, sărbători fără costum sau măști ca atare.
Osnovni popis: Pirat; Vrăjitoare; Zână; Prințesă; Clovn; Supererou; Om-Păianjen; Dracula; Scufița Roșie; Cowboy; Ursul; Capra; Kukeri
Novi:
1. Vampir
2. Fantomă
3. Schelet
4. Mumie
5. Zombi
6. Magician
7. Diavol
8. Drac
9. Înger
10. Cleopatra
11. Gladiator
12. Viking
13. Cavaler
14. Rege
15. Bufon
16. Arlechin
17. Pierrot
18. Colombină
19. Zorro
20. Robin Hood
21. Indian
22. Ninja
23. Samurai
24. Gheișă
25. Spiridușul
26. Spiriduș
27. Elf
28. Moș Crăciun
29. Mireasă
30. Doctor
31. Asistentă
32. Polițist
33. Pompier
34. Soldat
35. Marinar
36. Astronaut
37. Extraterestru
38. Robot
39. Detectiv
40. Gangster
41. Mafiot
42. Hoț
43. Hippie
44. Rocker
45. Pisică
46. Câine
47. Leu
48. Tigru
49. Urs
50. Lup
51. Vulpe
52. Iepuraș
53. Panda
54. Dinozaur
55. Dragon
56. Unicorn
57. Sirenă
58. Fluture
59. Buburuză
60. Wonder Woman
61. Hulk
62. Iron Man
63. Captain America
64. Harry Potter
65. Elsa
66. Anna
67. Minnie
68. Mickey
69. Mickey Mouse
70. Minnie Mouse
71. Peter Pan
72. Alice în Țara Minunilor
73. Albă ca Zăpada
74. Cenușăreasa
75. Frumoasa din pădurea adormită
76. Jasmine
77. Aladdin
78. Pinocchio
79. Pikachu
80. Minion
81. Minioni
82. Shrek
83. Baba Cloanța
84. Haiduc
85. Haiducul
86. Cioban
87. Vânător
88. Călușar
89. Surva
90. Evzonas
91. Evzon
92. Dionis
93. Dionysos
94. Satiri
95. Satir
96. Menade
97. Menadă
98. Spartan
99. Hoplit
100. Faraon

### D31704_01 – Numește un fel de mâncare pe care oamenii îl pregătesc sau îl duc cu ei la grătar ori la picnic în țările regiunii.
Granice: Se acceptă un preparat sau aliment concret, tipic pentru grătar sau picnic; nu se acceptă băuturi, nume generale precum „carne” sau „grătar”.
Osnovni popis: Mici; Souvlaki; Pui la grătar; Cârnați la grătar; Ceafă de porc la grătar; Kebapche; Frigărui; Tzatziki; Zacuscă; Salată de vinete; Salată shopska; Porumb fiert; Burek; Qofte; Ajvar; Pastramă; Lukanka; Kokoretsi
Novi:
1. Ciolan la grătar
2. Ardei copt
3. Vinete coapte
4. Roșii
5. Castraveți
6. Salată de roșii
7. Ceapă verde
8. Ridichi
9. Pâine prăjită
10. Lipie
11. Pâine de casă
12. Brânză de burduf
13. Telemea
14. Caș
15. Slănină
16. Slănină afumată
17. Șuncă
18. Salam
19. Salam de Sibiu
20. Friptură de porc
21. Grătar de porc
22. Cotlet de porc
23. Coaste de porc
24. Ceafă
25. Ficat la grătar
26. Rinichi la grătar
27. Pulpă de pui
28. Aripioare de pui
29. Șnițel
30. Pește la grătar
31. Crap la grătar
32. Păstrăv la grătar
33. Salată grecească
34. Murături
35. Castraveți murați
36. Gogonele
37. Gogoșari
38. Varză murată
39. Ardei iuți
40. Salată de ardei copți
41. Ciuperci la grătar
42. Cartofi la cuptor
43. Cartofi copți
44. Cartofi prăjiți
45. Porumb copt
46. Pepene verde
47. Tartine
48. Banitsa (Banița)
49. Kyufte (Kyufteta; Chiftele la grătar)
50. Ljutenița (Lyutenitsa)
51. Gyuveci
52. Halloumi
53. Souvlaki de porc
54. Calamari la grătar
55. Chifteluțe
56. Frigărui de porc
57. Frigărui de pui
58. Cartofi noi
59. Plăcintă cu brânză
60. Ouă umplute

### D31706_01 – Numește o plantă cultivată pe câmp sau în livadă, care se recoltează vara sau toamna în această regiune.
Granice: Contează plantele alimentare sau furajere cultivate pe câmp, în livadă sau în vie și recoltate vara ori toamna; nu contează buruienile, plantele de interior, produsele gata făcute și felurile de mâncare.
Osnovni popis: porumb; grâu; orz; ovăz; secară; floarea-soarelui; cartof; sfeclă de zahăr; rapiță; soia; fasole; mazăre; tomate; ardei; vinete; pepene verde; pepene galben; dovleac; varză; ceapă; usturoi; morcov; sfeclă roșie; sorg; tutun; cânepă; in; lucernă; măr; păr; prun; cireș; cais; piersic; viță de vie
Novi:
1. orez
2. lămâi
3. măsline
4. smochin
5. smochine
6. rodie
7. rodii
8. migdal
9. alun
10. linte
11. năut
12. bob
13. praz
14. vișin
15. gutui
16. corcoduș
17. măslini
18. bumbac
19. mac
20. trifoi
21. levănțică
22. castraveți
23. dovlecei
24. conopidă
25. portocali
26. mandarini
27. sfeclă furajeră

### D31801_01 – Numește cluburi de fotbal cunoscute pentru tricourile lor cu dungi
Granice: Cluburi de orice țară al căror echipament principal are dungi colorate (verticale sau orizontale); nu contează culoarea dungilor, nu se acceptă echipele cu carouri și nici cele care au doar o dungă pe mâneci.
Osnovni popis: Juventus; AC Milan; Newcastle United; Atlético Madrid; Celtic; Sporting Lisabona; Partizan Belgrad; Steaua Roșie Belgrad; Athletic Bilbao; Sunderland; Southampton; Sheffield Wednesday
Novi:
1. Inter Milano (Inter)
2. FC Barcelona (Barcelona)
3. Olympiacos (Olympiacos Pireu)
4. Beșiktaș
5. Fenerbahçe
6. PSV Eindhoven
7. Udinese
8. Atalanta
9. Bologna
10. Sassuolo
11. Cremonese
12. Lecce
13. Real Sociedad
14. Deportivo Alavés
15. Sporting Gijón
16. Girona
17. Espanyol
18. Levante
19. Botev Plovdiv
20. Lokomotiv Plovdiv
21. Cracovia
22. Jagiellonia Białystok
23. Stoke City
24. Brentford
25. Bournemouth
26. Brighton (Brighton & Hove Albion)
27. Notts County
28. Grimsby Town
29. Sheffield United
30. West Bromwich Albion
31. Queens Park Rangers
32. Reading
33. Racing Club
34. Estudiantes
35. Peñarol
36. Botafogo
37. Grêmio
38. Atlético Mineiro
39. Flamengo
40. Chivas
41. Atlas
42. Lens (Racing Club de Lens)
43. OGC Nice (Nice)
44. Sivasspor
45. Vojvodina

### D31901_01 – Numește un sportiv din Albania, Bulgaria, Grecia, Republica Moldova sau România care a câștigat o medalie olimpică.
Granice: Contează orice sportiv care a câștigat aur, argint sau bronz la Jocurile Olimpice pentru una dintre aceste țări, în orice sport și din orice epocă; nu contează medaliile paralimpice, antrenorii sau sportivii care au câștigat pentru alte țări.
Osnovni popis: Nadia Comăneci; Spyridon Louis; Elisabeta Lipă; Ivan Patzaichin; Iolanda Balaș; Lia Manoliu; Kostas Kenteris; Pyrros Dimas; Nikolaos Andriakopoulos
Novi:
1. Simona Amânar
2. Daniela Silivaș
3. Teodora Ungureanu
4. Ecaterina Szabo
5. Lavinia Miloșovici
6. Cătălina Ponor
7. Andreea Răducan
8. Sandra Izbașa
9. Larisa Iordache
10. Paula Ivan
11. Gabriela Szabo
12. Maricica Puică
13. Georgeta Damian
14. Camelia Potec
15. Anișoara Cușmir-Stanciu
16. Doina Ignat
17. Rodica Arba
18. Leon Rotman
19. Stefka Kostadinova
20. Yordan Yovchev
21. Voula Patoulidou
22. Konstantinos Tsiklitiras
23. Katerina Thanou
24. Fani Halkia
25. Ioannis Melissanidis
26. Dimitrios Loundras
27. Nikolaos Siranidis
28. Miltiadis Tentoglou
29. Katerina Stefanidi
30. Eleftherios Petrounias
31. Anna Korakaki
32. Sofia Bekatorou
33. Ioannis Georgiadis
34. Romela Begaj

### D31906_01 – Numește un constructor sau o echipă de curse auto (Formula 1, raliu, turism, GT) cunoscut în Europa de Sud-Est.
Granice: Contează mărcile de automobile și echipele oficiale care participă la competiții de motorsport, indiferent de țară. Nu contează piloții, circuitele, competițiile sau mărcile care doar vând mașini fără participare la curse.
Osnovni popis: Ferrari; Mercedes; Red Bull Racing; McLaren; Renault; BMW; Audi; Porsche; Toyota; Ford; Peugeot; Subaru; Honda; Williams; Aston Martin; Lancia; Alpine; Lamborghini; Hyundai; Skoda; Citroën; Dacia; Opel; Jaguar; Alfa Romeo; Sauber; Haas; Maserati; Dallara
Novi:
1. Mitsubishi
2. Nissan
3. Mini
4. Fiat
5. Abarth
6. Seat
7. Saab
8. Volvo
9. Bugatti
10. Lotus
11. Brabham
12. Cooper
13. Jordan
14. Minardi
15. Toro Rosso
16. AlphaTauri
17. Force India
18. Racing Point
19. Caterham
20. Marussia
21. HRT
22. Brawn GP
23. Stewart
24. Arrows
25. Lola
26. Chevrolet
27. Cadillac
28. Suzuki
29. Spyker
30. Midland
31. Super Aguri

### D32006_01 – Numește un animal de companie.
Granice: Animale ținute în casă sau în apartament pentru companie și plăcere; nu contează animalele de fermă, animalele sălbatice sau cele folosite la muncă.
Osnovni popis: Câine; Pisică; Hamster; Papagal; Iepure pitic; Pește de acvariu; Broască țestoasă; Canar; Cobai; Șobolan; Arici; Gecko; Furet; Porumbel
Novi:
1. Iepure
2. Chinchilla
3. Șoarece
4. Gerbil
5. Șobolan de companie
6. Degu
7. Hamster sirian
8. Hamster pitic
9. Iguana
10. Dragon barbos
11. Cameleon
12. Șarpe
13. Piton
14. Boa
15. Broască țestoasă de apă
16. Axolotl
17. Tarantulă
18. Papagal peruș
19. Peruș
20. Nimfă
21. Ara
22. Agapornis
23. Pește Beta
24. Guppy
25. Koi
26. Pisică persană
27. Pisică siameză
28. Maine Coon
29. Sphynx
30. Dihor
31. Cacadu
32. Papagal cenușiu
33. Pește Betta
34. Scalar
35. Cățeluș

### D32103_01 – Numește o ciupercă sălbatică din pădurile regiunii care este otrăvitoare și poate fi periculoasă de mâncat.
Granice: Valid sunt doar specii sălbatice toxice sau mortale pentru om; nu contează ciupercile comestibile, cele de cultură și nici otrăvurile care nu sunt ciuperci.
Osnovni popis: Pălăria-morții; Înger distrugător; Amanita pantherina; Amanita muscaria; Burete satanic; Galerina marginata; Gyromitra; Omphalotus olearius; Inocybe; Cortinarius orellanus
Novi:
1. Amanita citrina
2. Amanita porphyria
3. Entoloma sinuatum (Burete plumbuit)
4. Hebeloma crustuliniforme
5. Paxillus involutus (Burete răsucit)
6. Cortinarius speciosissimus
7. Lepiota brunneoincarnata
8. Lepiota helveola
9. Conocybe filaris
10. Agaricus xanthodermus (Ciupercă galbenă de câmp)
11. Scleroderma citrinum
12. Tricholoma pardinum (Burete tigrat)
13. Russula emetica
14. Hypholoma fasciculare
15. Inocybe patouillardii
16. Clitocybe dealbata

### D32301_01 – Numește un palat, castel sau cetate care a fost reședința unui rege, țar, domnitor sau prinț în România, Bulgaria, Grecia sau Albania.
Granice: Se acceptă clădiri care au fost reședința oficială sau de vară a unui monarh sau domnitor; nu se acceptă clădiri vizitate doar pentru scurt timp sau fără nicio legătură cu o domnie.
Osnovni popis: Peleș; Bran; Cotroceni; Palatul Regal București; Curtea Veche; Mogoșoaia; Palatul Regal din Atena; Tatoi; Vrana; Țarevets; Euxinograd
Novi:
1. Cetatea Poenari (Poienari)
2. Palatul Pella (Pella)
3. Castelul Pelișor (Pelișor)
4. Castelul Foișor
5. Palatul Elisabeta
6. Palatul Potlogi (Curtea Brâncovenească de la Potlogi)
7. Curtea Domnească din Târgoviște (Turnul Chindiei)
8. Curtea Domnească din Suceava (Cetatea de Scaun a Sucevei)
9. Castelul Huniazilor (Castelul Corvinilor)
10. Palatul Domnesc din Iași
11. Cetatea Baba Vida (Baba Vida)
12. Palatul Achilleion (Achilleion)
13. Palatul Mon Repos (Mon Repos)
14. Palatul din Knossos (Knossos)
15. Palatul din Micene (Micene)
16. Palatul din Vergina (Vergina)
17. Palatul Marelui Maestru din Rodos (Palatul Marelui Maestru)

### D32302_01 – Numește o armă sau o piesă de armură folosită în trecut de războinicii din Balcani și Europa de Sud-Est.
Granice: Arme albe, arme de foc vechi sau piese de protecție din secolele trecute, folosite în regiune; nu arme moderne din secolul XX, nu tunuri și nu vehicule.
Osnovni popis: Sabie; Paloș; Iatagan; Hangiar; Buzdugan; Arc; Arbaletă; Suliță; Scut; Pavăză; Zale; Coif; Platoșă; Pumnal; Halebardă; Topor de luptă; Muschetă; Falx; Cnemidă
Novi:
1. Sică
2. Jungher
3. Bardă
4. Secure
5. Ciocan de luptă
6. Săgeată
7. Tolbă
8. Balistă
9. Catapultă
10. Praștie
11. Scut rotund
12. Coif tracic
13. Coif corintic
14. Greavă
15. Pistol
16. Pistol cu cremene
17. Pușcă
18. Archebuză
19. Spatha
20. Gladius
21. Xiphos
22. Kopis
23. Dory
24. Sarissa
25. Pilum
26. Scutum

### D32402_01 – Numește un ziar sau o revistă, cunoscut(ă) în mai multe țări din Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Titlul trebuie să apară în cel puțin două dintre aceste țări, ca ediție locală sau ca publicație cunoscută acolo; titluri care există doar într-o singură țară nu se acceptă.
Osnovni popis: National Geographic; Cosmopolitan; Playboy; Reader's Digest; Elle; Glamour; Men's Health
Novi:
1. Forbes
2. Vogue
3. Harper's Bazaar
4. Marie Claire
5. FHM
6. Maxim
7. GQ
8. Auto Bild
9. Top Gear
10. Focus
11. Chip
12. PC World
13. Hello!
14. OK!
15. Grazia
16. The Economist
17. Financial Times
18. Time
19. Newsweek
20. The New York Times
21. Euronews
22. Lonely Planet

### D32404_01 – Numește un instrument sau un material pentru scris ori desenat.
Granice: Se acceptă obiecte concrete folosite pentru a scrie sau a desena (de exemplu creion, pix, hârtie). Nu se acceptă verbe, locuri, programe de calculator sau persoane.
Osnovni popis: creion; pix; stilou; cerneală; hârtie; caiet; radieră; cretă; tablă; pensulă; vopsea; acuarelă; cărbune; creioane colorate; marker; pastel; ceară; tuș; peniță; pană de gâscă; tăbliță de ardezie
Novi:
1. evidențiator (Textmarker)
2. stilou cu cerneală
3. pix cu gel
4. condei
5. călimară
6. tuș chinezesc
7. agendă
8. carnețel
9. caiet dictando
10. ascuțitoare
11. riglă
12. compas
13. echer
14. raportor
15. tablă neagră
16. tablă albă
17. tempera
18. grafit
19. tabletă grafică
20. flipchart
21. foaie de hârtie
22. markere
23. marker permanent

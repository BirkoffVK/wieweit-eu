# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga EXYU

Igra: Interrail liga EXYU – igrači iz regije (HR, SI, BA, RS, ME, MK, XK); odgovori na hrvatskom (srpski/bosanski oblici istog imena su aliasi, ne novi odgovori). Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na hrvatskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\dopuna3\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D30203_01 – Navedi glavni grad neke azijske države.
Granice: Nacionalni glavni grad države koja se nalazi u Aziji; regionalni centri i gradovi koji nisu glavni grad ne računaju se, a Turska, Rusija, Gruzija, Izrael i Jeruzalem se ne računaju.
Osnovni popis: Tokio; Peking; Seul; Pjongjang; Delhi; Islamabad; Kabul; Teheran; Bagdad; Damask; Bejrut; Amman; Rijad; Kuvajt; Doha; Manama; Abu Dhabi; Maskat; Sana; Baku; Erevan; Taškent; Biškek; Dušanbe; Ašhabad; Astana; Ulan Bator; Hanoj; Vijentjan; Phnom Penh; Bangkok; Kuala Lumpur; Singapur; Džakarta; Manila; Tajpej; Dili; Katmandu; Thimphu; Dakka; Kolombo; Male; Naypyidaw; Bandar Seri Begawan
Novi:
1. Šri Džajavardenepura Kote (Kotte)
2. Putrajaya
3. Rangun (Yangon)

### D30204_01 – Navedi more, zaljev ili tjesnac u Europi ili Aziji.
Granice: Ubrajaju se nazivi mora, zaljeva, uvala i tjesnaca koji leže u Europi ili Aziji ili su njihov dio; ne ubrajaju se oceani, jezera, rijeke, otoci ni države.
Osnovni popis: Jadransko more; Crno more; Egejsko more; Jonsko more; Tirensko more; Baltičko more; Sjeverno more; Sredozemno more; Azovsko more; Mramorno more; Bospor; Dardaneli; Otrantska vrata; Gibraltarski tjesnac; Kvarner; Kotorski zaljev; Tršćanski zaljev; Venecijanski zaljev; Perzijski zaljev; Biskajski zaljev; Finski zaljev; Botnijski zaljev; Bijelo more; Barentsovo more
Novi:
1. Crveno more
2. Arapsko more
3. Japansko more
4. Žuto more
5. Južnokinesko more (Južno kinesko more)
6. Istočnokinesko more
7. Filipinsko more
8. Ohotsko more
9. Beringovo more
10. Laptevsko more
11. Karsko more
12. Čukotsko more
13. Andamansko more
14. Javansko more
15. Celebeško more
16. Timorsko more
17. Sulu more
18. Kaspijsko more
19. Irsko more
20. Keltsko more
21. Hebridsko more
22. Norveško more
23. Wadensko more
24. Ligursko more
25. Balearsko more
26. Alboransko more
27. Kretsko more
28. Trakijsko more
29. Mirtojsko more
30. Levantsko more
31. Libijsko more
32. Sardinsko more
33. Bengalski zaljev
34. Omanski zaljev
35. Adenski zaljev
36. Akabski zaljev
37. Sueski zaljev
38. Tajlandski zaljev
39. Tonkinški zaljev
40. Hormuški tjesnac
41. Malajski tjesnac (Malaka)
42. Sundski tjesnac
43. Korejski tjesnac
44. Tajvanski tjesnac
45. Beringov tjesnac
46. Doverski tjesnac
47. La Manche (Engleski kanal)
48. Skagerrak
49. Kattegat
50. Sund (Øresund)
51. Veliki Belt
52. Mali Belt
53. Riječki zaljev
54. Bakarski zaljev
55. Pagski zaljev
56. Piranski zaljev
57. Koprski zaljev
58. Pulski zaljev
59. Raški zaljev
60. Malostonski zaljev
61. Limski zaljev (Limski kanal)
62. Neretvanski kanal
63. Pelješki kanal
64. Viški kanal
65. Hvarski kanal
66. Braški kanal
67. Splitski kanal
68. Srednji kanal
69. Maslenički kanal
70. Zadarski kanal
71. Velebitski kanal
72. Vinodolski kanal
73. Tjesnac Bonifacio (Bonifacijski tjesnac)
74. Mesinski tjesnac
75. Kerčki tjesnac
76. Genovski zaljev
77. Napuljski zaljev
78. Tarantski zaljev
79. Lionski zaljev
80. Korintski zaljev
81. Saronski zaljev
82. Solunski zaljev
83. Riški zaljev
84. Gdanjski zaljev

### D30205_01 – Navedi najdulje rijeke Azije.
Granice: Navode se nazivi rijeka koje većim dijelom teku u Aziji, uključujući i rijeke koje teku i kroz Europu (npr. Ural); ne broje se rijeke koje su u Aziji samo pritoke ili kratki dijelovi drugih rijeka.
Osnovni popis: Jangce; Ganges; Mekong; Eufrat; Tigris; Indus; Brahmaputra; Žuta rijeka; Lena; Amur; Jenisej; Ob; Irtiš; Irawadi; Ural; Amu Darja; Salven; Syr Darja; Kolyma; Tarim
Novi:
1. Biserna rijeka (Zhujiang; Pearl)
2. Crvena rijeka
3. Chao Phraya
4. Godavari
5. Krishna
6. Yamuna (Jamuna)
7. Narmada
8. Kaveri
9. Mahanadi
10. Sutlej
11. Jhelum
12. Čenab (Chenab)
13. Ravi
14. Helmand
15. Kura
16. Aras (Araks)
17. Ili
18. Tobol
19. Išim
20. Angara
21. Viljuj
22. Aldan
23. Indigirka
24. Anadir
25. Jalu
26. Tumen
27. Han
28. Orontes (Asi)
29. Jordan
30. Šatt el Arab
31. Karun
32. Kizilirmak
33. Sakarya
34. Harirud
35. Zeravšan
36. Kapuas
37. Mahakam
38. Barito
39. Čindvin
40. Sittang
41. Rajang
42. Xi Jiang
43. Han Shui
44. Minjiang
45. Weihe
46. Huaihe
47. Liaohe
48. Sungari (Songhua)
49. Usuri (Ussuri)
50. Selenga
51. Argun
52. Jarlung Cangpo (Yarlung Tsangpo)
53. Hooghly
54. Kosi
55. Gandak
56. Tapti
57. Olenjok
58. Kamčatka
59. Heilongjiang

### D30206_01 – Navedi države Bliskog istoka.
Granice: Samostalne države koje se uobičajeno ubrajaju u Bliski istok (zapadna Azija, uključujući Tursku, Iran, Izrael i arapske države, te Egipat); Maghreb i bivše jugoslavenske države se ne računaju.
Osnovni popis: Turska; Iran; Izrael; Irak; Saudijska Arabija; Egipat; Sirija; Libanon; Jordan; Ujedinjeni Arapski Emirati; Katar; Kuvajt; Bahrein; Oman; Jemen; Palestina
Novi:
1. Cipar (Kipar)
2. Armenija
3. Azerbajdžan
4. Gruzija
5. Afganistan
6. Libija
7. Pakistan
8. Sudan
9. Turkmenistan

### D30301_01 – Navedi prometni znak ili oznaku na cesti, po značenju ili uobičajenom nazivu, koju vozači u cijeloj bivšoj Jugoslaviji vide na kolniku, uz cestu ili na semaforu.
Granice: Dopušten je svaki znak, crta na kolniku ili svjetlosni signal koji se koristi na cestama bivše Jugoslavije; ne računaju se marke vozila, registarske oznake ni pojedinačni propisi bez naziva ili oblika.
Osnovni popis: STOP; Ograničenje brzine; Pješački prijelaz; Semafor; Isprekidana linija; Puna linija; Kružni tok; Prednost prolaska; Radovi na cesti; Zabranjen ulaz; Jednosmjerna ulica; Oštra krivina; Klizav kolnik; Djeca na cesti; Zabrana trubljenja; Zaustavna linija
Novi:
1. Zabrana pretjecanja (Zabranjeno pretjecanje)
2. Zabrana zaustavljanja
3. Zabrana parkiranja (Zabranjeno parkiranje)
4. Zabrana skretanja ulijevo
5. Zabrana skretanja udesno
6. Zabrana okretanja
7. Ustupanje prvenstva prolaza (Yield; Ustupi prvenstvo)
8. Cesta s prvenstvom prolaza (Glavna cesta)
9. Raskrižje (Križanje)
10. Opasnost od odrona (Odron)
11. Opasnost od leda (Poledica)
12. Zavojita cesta (Serpentine)
13. Suženje ceste (Sužena cesta)
14. Neravan kolnik
15. Pružni prijelaz s branicima (Pružni prijelaz)
16. Pružni prijelaz bez branika
17. Andrijin križ (Andrejin križ)
18. Pješačka zona
19. Biciklistička staza
20. Autocesta (Autoput)
21. Cesta za motorna vozila
22. Parkiralište (Parking)
23. Benzinska crpka
24. Bolnica
25. Početak naselja (Naselje)
26. Kraj naselja
27. Obavezni smjer (Obvezni smjer)
28. Obilazak
29. Autobusno stajalište
30. Tunel
31. Treptajuće žuto svjetlo (Žuto treptanje)
32. Zeleno svjetlo
33. Crveno svjetlo
34. Žuto svjetlo
35. Žuta crta
36. Rubna crta
37. Središnja crta (Razdjelna crta)
38. Strelice na kolniku (Usmjerivačke strelice)
39. Zona 30 (Zona smirenog prometa)
40. Zabrana za kamione (Zabrana prometa za teretna vozila)
41. Zabrana za bicikle
42. Zabrana za traktore
43. Najveća dopuštena masa (Ograničenje težine)
44. Najveća dopuštena visina (Ograničenje visine)
45. Divljač na cesti (Divljač)
46. Nailazak stoke (Stoka na cesti)
47. Dvosmjerni promet
48. Ležeći policajac (Prag za usporavanje; Ležeći policajci)
49. Biciklistički prijelaz
50. Zaustavna traka (Trak za zaustavljanje)
51. Zabrana prometa u oba smjera (Zabranjen promet)
52. Zabrana za mopede
53. Zabrana kretanja pješaka
54. Slijepa ulica (Slijepa cesta)
55. Naplata cestarine (Cestarina)
56. Odmorište

### D30302_01 – Navedi robu koju su teretni vlakovi prevozili na prugama bivše Jugoslavije.
Granice: Navode se vrste robe (npr. ugljen, žito), a ne pojedinačni proizvodi ili imena tvornica; vrijedi samo teret koji se stvarno prevozio željeznicom na području bivše Jugoslavije.
Osnovni popis: Ugljen; Željezna ruda; Drvo; Žito; Kukuruz; Cement; Šljunak; Nafta; Čelik; Automobili; Sol; Stoka; Koks; Boksit; Vapnenac; Gnojivo
Novi:
1. Pijesak
2. Šećerna repa
3. Šećer
4. Brašno
5. Kemikalije (Kemijski proizvodi)
6. Ukapljeni plin (Plin)
7. Kontejneri
8. Bakar (Ruda bakra)
9. Ruda olova i cinka (Olovo)
10. Aluminij
11. Glinica
12. Kamen (Kamen za gradnju)
13. Cijevi
14. Strojevi
15. Papir
16. Celuloza
17. Ruda mangana
18. Nikal (Ferronikal)
19. Magnezit
20. Gips
21. Vapno (Kreč)
22. Bitumen (Asfalt)
23. Mineralna gnojiva
24. Voće
25. Povrće
26. Krumpir
27. Vino
28. Poštanske pošiljke (Pošta)
29. Traktori
30. Građevinski materijal
31. Opeka (Cigla)
32. Staklo
33. Tekstil
34. Ulje
35. Mineralna voda

### D30303_01 – Navedi dio ili pribor automobila, unutarnji ili vanjski.
Granice: Svaki sastavni dio ili oprema automobila, iznutra ili izvana; marke, modeli i cijela vozila se ne računaju.
Osnovni popis: Motor; Volan; Guma; Kočnica; Mjenjač; Akumulator; Far; Retrovizor; Brisač; Branik; Vrata; Prozor; Auspuh; Sigurnosni pojas; Zračni jastuk; Svjećica; Hladnjak; Amortizer; Felna; Vjetrobransko staklo; Kuka za vuču; Krovni nosač; Lanci za snijeg; Autoradio; Kvačilo; Sjedalo; Prtljažnik; Karoserija; Dizalica; Rezervni kotač; Pedala gasa; Maglenke; Suncobran; Rezervoar; Osigurač; Navigacija; Tempomat; Remen; Kvaka; Trokut
Novi:
1. Alternator (Dinamo)
2. Anlaser (Starter)
3. Klinasti remen
4. Ležaj kotača
5. Kuglasti zglob (Kugla)
6. Spona
7. Stabilizator
8. Opruga (Spiralna opruga)
9. Kardan (Kardansko vratilo)
10. Diferencijal
11. Poluosovina
12. Kočione pločice (Kočnice pločice)
13. Kočione čeljusti
14. Kočioni bubanj
15. Ručna kočnica
16. ABS
17. Servo upravljač
18. Zupčasta letva
19. Katalizator
20. Lambda sonda
21. Filter zraka
22. Filter ulja
23. Filter goriva
24. Filter kabine (Polenski filter)
25. Pumpa goriva
26. Brizgaljka
27. Turbo (Turbopuhalo)
28. Intercooler
29. Zamašnjak
30. Bregasta osovina
31. Koljenasta osovina
32. Klip (Klipovi)
33. Cilindar
34. Glava motora
35. Brtva glave
36. Ventil
37. Karter
38. Prigušivač (Lonac)
39. Žmigavac
40. Stop svjetlo
41. Dugo svjetlo
42. Dnevna svjetla
43. Prskalica
44. Hauba (Poklopac motora)
45. Blatobran
46. Šasija
47. Prag
48. Brzinomjer
49. Brojač okretaja
50. Ručica mjenjača
51. Klima uređaj (Klima)
52. Grijanje
53. Naslon za glavu
54. Naslon za ruku
55. Gumeni tepisi (Patosnice)
56. Navlake za sjedala
57. Dječja sjedalica
58. Isofix
59. Sirena (Truba)
60. Alarm
61. Centralno zaključavanje
62. Električni podizači stakala
63. Vučno uže
64. Kabeli za startanje
65. Pumpa za gume
66. Ratkapna (Kapa kotača)
67. Maska hladnjaka
68. Spojler
69. Antena
70. Krovni prozor
71. Park senzori
72. Kamera za vožnju unatrag
73. Aparat za gašenje požara (Aparat za gašenje)
74. Prva pomoć (Kutija prve pomoći)
75. Ploča s instrumentima (Armatura)
76. Ručica
77. Nosač za bicikle
78. Nosač skija
79. Hladnjak ulja

### D30502_01 – Navedi državu izvan Europe u koju ljudi iz ovog područja rado putuju na odmor.
Granice: Samo države izvan Europe; ne računaju se europske zemlje (uključujući Tursku), europski otoci i gradovi, te regije unutar država.
Osnovni popis: Egipat; Tunis; Maroko; Tajland; Dominikanska Republika; Kuba; Meksiko; Sjedinjene Američke Države; Ujedinjeni Arapski Emirati; Maldivi; Indija; Šri Lanka; Kenija; Tanzanija; Mauricijus; Sejšeli; Kostarika; Izrael; Jordan; Japan; Kina; Indonezija; Vijetnam; Malezija; Kanada; Jamajka; Bahami; Zelenortska Republika; Katar; Oman; Alžir
Novi:
1. Singapur
2. Južna Koreja
3. Australija
4. Novi Zeland
5. Brazil
6. Argentina
7. Čile
8. Peru
9. Kolumbija
10. Ekvador
11. Panama
12. Barbados
13. Trinidad i Tobago
14. Antigva i Barbuda
15. Sveta Lucija
16. Grenada
17. Haiti
18. Južnoafrička Republika (Južna Afrika)
19. Namibija
20. Bocvana
21. Zambija
22. Zimbabve
23. Uganda
24. Ruanda
25. Madagaskar
26. Senegal
27. Gambija
28. Gana
29. Etiopija
30. Libanon
31. Saudijska Arabija
32. Bahrein
33. Kambodža
34. Laos
35. Nepal
36. Butan
37. Mjanmar (Burma)
38. Filipini
39. Fidži
40. Pakistan
41. Uzbekistan
42. Kazahstan
43. Mongolija
44. Brunej
45. Bolivija
46. Urugvaj
47. Gvatemala
48. Belize
49. Honduras
50. Nikaragva
51. Salvador
52. Komori
53. Mozambik
54. Gabon
55. Libija
56. Tajvan
57. Hong Kong

### D30504_01 – Navedi poznatu palaču, dvorac, citadelu ili tvrđavu u Europi ili Aziji.
Granice: Vrijede palače, dvorci, citadele i tvrđave u Europi i Aziji izvan prostora bivše Jugoslavije; ne vrijede gradovi, crkve, samostani ni muzeji bez zgrade.
Osnovni popis: Versailles; Buckinghamska palača; Kremlj; Alhambra; Topkapı; Neuschwanstein; Edinburški dvorac; Tower of London; Zimska palača; Schönbrunn; Hofburg; Hradčani; Wawel; Malbork; Bran; Zabranjeni grad; Windsor; Peterhof; Belvedere; Real Alcázar; Potala; Dolmabahçe; Himeji; Crveni fort; Chambord; Castel Sant'Angelo; Kronborg; Gyeongbokgung; Chenonceau; Hohenzollern; Eltz; Amer
Novi:
1. Blenheim
2. Hampton Court
3. Kensington (Kensingtonska palača)
4. Balmoral
5. Holyroodhouse
6. Stirling
7. Warwick
8. Caernarfon
9. Dover
10. Alcázar u Segoviji (Segovia)
11. Escorial (El Escorial)
12. Kraljevska palača u Madridu (Palacio Real)
13. Pena (Palácio da Pena)
14. Fontainebleau
15. Carcassonne
16. Chantilly
17. Vaux-le-Vicomte
18. Amboise
19. Azay-le-Rideau
20. Chillon (Château de Chillon)
21. Castel del Monte
22. Dužev dvorac (Palazzo Ducale)
23. Palazzo Pitti
24. Palazzo Vecchio
25. Reggia di Caserta (Caserta)
26. Castello Sforzesco
27. Heidelberg
28. Sanssouci
29. Charlottenburg
30. Nymphenburg
31. Herrenchiemsee
32. Linderhof
33. Wartburg
34. Lichtenstein
35. Hohensalzburg
36. Karlštejn
37. Český Krumlov
38. Budimski dvorac (Budimska tvrđava)
39. Gödöllő
40. Esterházy
41. Spišski dvorac
42. Bojnice
43. Devín
44. Orava
45. Pavlovsk
46. Katarinina palača (Carskoje Selo)
47. Gatčina
48. Livadija
49. Mir
50. Nesviž
51. Munkač (Mukačevo)
52. Trakai
53. Rundale
54. Turaida
55. Toompea
56. Akershus
57. Frederiksborg
58. Amalienborg
59. Rosenborg
60. Stockholmska palača
61. Drottningholm
62. Gripsholm
63. Kalmar
64. Turku
65. Olavinlinna
66. Suomenlinna
67. Dublinski dvorac
68. Blarney
69. Bunratty
70. Kilkenny
71. Carrickfergus
72. Alcazaba
73. Belémska kula (Torre de Belém)
74. Óbidos
75. Guimarães
76. Mikena (Mycenae)
77. Akropola
78. Beylerbeyi
79. Rumeli Hisarı
80. Yedikule
81. Narikala
82. Osaka (Dvorac Osaka)
83. Matsumoto
84. Nijo
85. Carska palača Tokio
86. Changdeokgung
87. Mehrangarh
88. Jaisalmer
89. Palača Mysore (Mysore)
90. Hawa Mahal
91. Agra Fort (Crveni fort Agra)
92. Golconda
93. Sigiriya
94. Velika palača (Grand Palace)
95. Istana Nurul Iman
96. Hue (Carska citadela Hue)
97. Kraljevska palača Phnom Penh
98. Golestan
99. Aleppska citadela (Alep)
100. Krak des Chevaliers
101. Masada
102. Kerak
103. Kremlj u Novgorodu
104. Nürnberška tvrđava (Kaiserburg)

### D30702_01 – Navedi medicinski instrument ili uređaj koji liječnici ili medicinske sestre koriste pri radu s pacijentima.
Granice: Ubraja se samo predmet ili uređaj koji se koristi u bolnici ili ambulanti; ne ubrajaju se lijekovi, dijagnostički postupci ni nazivi pretraga (npr. EKG, ultrazvuk, rendgen).
Osnovni popis: Stetoskop; Štrcaljka; Termometar; Tlakomjer; Skalpel; Pinceta; Kirurške makaze; Igla; Inhalator; Kanila; Defibrilator; Pulsni oksimetar; Kateter; Respirator; Monitor; Špatula; Neurološki čekić; Otoskop; Oftalmoskop; Infuzijska pumpa; Autoklav
Novi:
1. Laringoskop
2. Hemostat (Peang; Klema)
3. Retraktor (Razmicač)
4. Sonda
5. Dren
6. Trokar
7. Endoskop
8. Spekulum (Ginekološki spekulum)
9. Dermatoskop
10. Dijapazon (Štimajuća vilica)
11. Epruveta
12. Petrijeva zdjelica
13. Mikroskop
14. Centrifuga
15. Bubrežasta zdjelica (Bubrežasta zdjela)
16. Maska za kisik (Kisikova maska)
17. Boca s kisikom
18. Ambu balon
19. Nosila
20. Invalidska kolica
21. Štake
22. Udlaga
23. Ovratnik (Vratna ovratnica)
24. Povoj (Zavoj)
25. Flaster
26. Gaza (Kompresa)
27. Šivaća igla
28. Držač igle
29. Kirurški konac
30. Elektrokauter
31. Aspirator (Odsisavač)
32. Stalak za infuziju
33. Infuzija
34. Leptir igla
35. Vakutajner
36. Lanceta (Lancet)
37. Glukometar
38. Inzulinska olovka
39. Peak flow metar
40. Spirometar
41. Nebulizator
42. Kireta
43. Porodnički forceps (Forceps)
44. Vakuum ekstraktor
45. Operacijska lampa
46. Čeona lampa
47. Operacijski stol
48. Bolnički krevet
49. Vaga za dojenčad
50. Visinomjer
51. Audiometar
52. Tonometar
53. Očni tlakomjer
54. Pumpica za tlakomjer
55. Sterilne rukavice (Rukavice)
56. Kirurška maska (Maska)
57. Zaštitne naočale
58. Ordinacijska svjetiljka
59. Lupa

### D30706_01 – Navedi dio ili uređaj računala ili mobitela.
Granice: Računa se fizički dio ili uređaj koji je sastavni dio ili pribor računala ili mobitela (hardver). Ne računaju se programi, aplikacije, datoteke ni marke i modeli.
Osnovni popis: monitor; tipkovnica; miš; procesor; matična ploča; radna memorija; tvrdi disk; SSD disk; grafička kartica; baterija; punjač; zaslon na dodir; zvučnik; slušalice; kamera; mikrofon; pisač; skener; kućište; napajanje; ventilator; termalna pasta; hladnjak procesora; ruter; USB memorija; memorijska kartica; SIM kartica
Novi:
1. optički pogon (DVD uređaj; CD-ROM)
2. disketna jedinica (disketa)
3. zvučna kartica
4. mrežna kartica
5. Wi-Fi kartica
6. Bluetooth modul
7. joystick
8. gamepad (upravljač za igre)
9. grafički tablet
10. podloga za miša
11. touchpad
12. trackball
13. projektor
14. 3D pisač
15. vanjski disk
16. powerbank (vanjska baterija)
17. USB kabel
18. USB hub
19. dock stanica
20. čitač kartica
21. čitač otiska prsta
22. žiroskop
23. akcelerometar
24. GPS prijemnik
25. NFC čip
26. vibracijski motor
27. antena
28. bljeskalica
29. objektiv
30. LCD zaslon
31. OLED zaslon
32. switch
33. access point
34. UPS
35. sabirnica
36. kondenzator
37. čip
38. PCI kartica
39. M.2 disk (NVMe)
40. microSD kartica
41. eSIM
42. BIOS baterija
43. priključak za slušalice
44. USB-C priključak
45. tipka za uključivanje
46. senzor blizine
47. utor za SIM karticu
48. USB priključak
49. HDMI priključak
50. laptop punjač

### D30801_01 – Navedi marke kućanskih aparata koje se prodaju u cijeloj bivšoj Jugoslaviji.
Granice: Samo nazivi marki kućanskih aparata, ne trgovine, ne servisi i ne pojedini modeli.
Osnovni popis: Gorenje; Bosch; Siemens; Samsung; LG; Philips; Beko; Whirlpool; Indesit; Electrolux; Ariston; Tefal; Braun; Moulinex; Zanussi; Candy; Hisense; Sharp; Hotpoint; Liebherr; AEG; Miele; Kenwood; Rowenta; Delonghi; Haier; Obod; Iskra; Vestel; Teka; Zelmer; Krups
Novi:
1. Smeg
2. Neff
3. Bauknecht
4. Vox
5. Ardo
6. Hoover
7. Midea
8. Daewoo
9. Panasonic
10. Toshiba
11. Zanker
12. Severin
13. Bomann
14. Clatronic
15. Tesla
16. Grundig
17. Vivax
18. Black+Decker
19. Dyson
20. Vorwerk (Kobold)
21. Kärcher (Karcher)
22. Nilfisk
23. Russell Hobbs
24. Morphy Richards
25. KitchenAid
26. Ufesa
27. Taurus
28. Cecotec
29. Sencor
30. ETA
31. Fagor
32. Franke
33. Elica
34. Faber
35. Bertazzoni
36. Hansa
37. Amica
38. Alfa Plam (Alfa)
39. Metalac
40. Končar (Rade Končar)
41. EI Niš (Elektronska industrija Niš)
42. Elektrokovina
43. Mora
44. Gaggenau
45. Quigg
46. Domo
47. Frigidaire
48. Saeco

### D31002_01 – Navedi nazive modela obiteljskih automobila, karavana (limuzina s velikim prtljažnikom), kombija i minivanova (MPV) koji su bili poznati na području bivše Jugoslavije.
Granice: Navodi se samo naziv modela (ne proizvođač). Ne računaju se gradski automobili, sportski automobili, terenska vozila (SUV) ni kamioni.
Osnovni popis: Passat; Golf Variant; Octavia; Transit; Sprinter; Ducato; Kombi; Peugeot 504; Felicia; Renault Espace; Renault Kangoo; Opel Zafira; Ford Galaxy; Fiat Doblò; Berlingo; Logan MCV; Peugeot 406; Opel Vectra
Novi:
1. Zastava 101 (Stojadin)
2. Zastava 128
3. Zastava 1100
4. Zastava 1300
5. Zastava Florida (Florida)
6. Zastava Skala
7. Zastava Koral (Yugo Koral)
8. Zastava 125 PZ
9. Opel Kadett Caravan
10. Opel Astra Caravan
11. Opel Omega Caravan
12. Opel Combo
13. Opel Meriva
14. Opel Vivaro
15. Opel Movano
16. Renault 16
17. Renault 18 Break
18. Renault 21 Nevada (Nevada)
19. Renault Laguna Grandtour
20. Renault Mégane Grandtour (Megane Grandtour)
21. Renault Scénic (Scenic)
22. Renault Trafic
23. Renault Master
24. Citroën Xsara Picasso (Xsara Picasso)
25. Citroën C4 Picasso
26. Citroën C8
27. Citroën Jumpy
28. Citroën Jumper
29. Citroën Evasion
30. Citroën BX Break
31. Peugeot 405 Break
32. Peugeot 307 SW
33. Peugeot 206 SW
34. Peugeot Partner
35. Peugeot Expert
36. Peugeot Boxer
37. Peugeot 807
38. Peugeot 5008
39. Ford Focus Karavan (Focus Turnier)
40. Ford Mondeo Karavan
41. Ford Escort Karavan
42. Ford Tourneo Connect
43. Ford S-Max
44. Ford C-Max
45. Volkswagen Touran (Touran)
46. Volkswagen Sharan (Sharan)
47. Volkswagen Caddy (Caddy)
48. Volkswagen T4 (Transporter T4)
49. Volkswagen T5 (Transporter T5)
50. Volkswagen Multivan
51. Volkswagen Caravelle
52. Škoda Fabia Combi
53. Škoda Octavia Combi
54. Škoda Superb Combi
55. Škoda Roomster
56. Škoda Felicia Combi
57. Fiat Multipla
58. Fiat Ulysse
59. Fiat Scudo
60. Fiat Marea Weekend
61. Fiat Stilo Multiwagon
62. Fiat Croma
63. Fiat Idea
64. Toyota Corolla Verso
65. Toyota Avensis Wagon
66. Toyota Previa
67. Honda Odyssey
68. Honda FR-V
69. Mazda 5
70. Hyundai Trajet
71. Hyundai H-1
72. Hyundai Matrix
73. Kia Carens
74. Kia Carnival
75. Nissan Primera Wagon
76. Nissan Primastar
77. Nissan Serena
78. Mitsubishi Space Wagon
79. Mercedes V-klasa (Mercedes Vito)
80. Mercedes Vaneo
81. Mercedes 207 D
82. BMW serije 3 Touring
83. BMW serije 5 Touring
84. Audi A4 Avant
85. Audi A6 Avant
86. Audi 80 Avant
87. Volvo V70
88. Volvo 245 (Volvo 240 Kombi)
89. Volvo V50
90. Saab 9-5 Estate
91. Dacia Dokker
92. Dacia Lodgy
93. Ford Granada Turnier
94. Ford Sierra Turnier
95. Lada Karavan (Lada 2104)
96. Wartburg Tourist
97. Trabant Kombi

### D31004_01 – Navedi naziv autokluba, servisa pomoći na cesti ili tvrtke za najam automobila koja radi u regiji.
Granice: Upisuje se naziv kluba, servisa ili tvrtke, a ne marka automobila. Vrijede organizacije i tvrtke koje rade u barem nekoliko zemalja regije ili su u njima poznate.
Osnovni popis: HAK; AMSS; AMZS; Hertz; Avis; Europcar; Sixt; Budget; Europ Assistance
Novi:
1. BIHAMK
2. AMSCG (Auto-moto savez Crne Gore)
3. AMSM (Auto-moto sojuz na Makedonija)
4. AMD Beograd (AMDB)
5. Enterprise
6. Alamo
7. Goldcar
8. Green Motion
9. Oryx Rent a Car
10. Allianz Assistance
11. Mondial Assistance
12. Auto Europe
13. Rent a Car
14. Thrifty
15. Dollar
16. National

### D31006_01 – Navedi marku slušalica ili zvučnika koja se prodaje u bivšoj Jugoslaviji.
Granice: Samo nazivi marki (proizvođača) slušalica i zvučnika; ne nazivi pojedinih modela, trgovina ili vrsta proizvoda.
Osnovni popis: JBL; Sony; Philips; Samsung; Panasonic; LG; Bose; Beats; Marshall; Logitech; Yamaha; Pioneer; Xiaomi; Huawei; Apple; Sharp; Toshiba; Sennheiser; Harman Kardon; AKG; Jabra; Creative; Technics; Kenwood; Grundig; Telefunken; Hitachi; Akai; Bang & Olufsen; Audio-Technica; Skullcandy; Klipsch; Edifier; Genius; Trust; Blaupunkt; Teufel
Novi:
1. Bowers & Wilkins
2. Sonos
3. Anker (Soundcore)
4. Tronsmart
5. Aiwa
6. Denon
7. Onkyo
8. Harman
9. Behringer
10. Monster
11. Razer
12. SteelSeries
13. HyperX
14. Corsair
15. Turtle Beach
16. Plantronics (Poly)
17. Shure
18. Beyerdynamic
19. Focal
20. Polk Audio
21. A4Tech
22. Havit
23. Hama
24. Sencor
25. Tesla
26. Vivax
27. Realme
28. OnePlus
29. Oppo
30. Nothing
31. Honor
32. Motorola
33. Lenovo
34. JVC
35. Alpine
36. Orion
37. 1More
38. QCY
39. Sudio
40. Urbanista
41. House of Marley
42. JLab
43. Mpow
44. Cambridge Audio
45. Dali
46. Elac
47. Thomson

### D31202_01 – Navedi donje rublje i odjeću za spavanje koju nose ljudi u zemljama bivše Jugoslavije.
Granice: Ubrajaju se komadi odjeće koji se nose ispod vanjske odjeće ili za spavanje; ne ubrajaju se majice, gornji dijelovi odjeće ni sportska odjeća.
Osnovni popis: Pidžama; Gaće; Gaćice; Bokserice; Grudnjak; Spavaćica; Termo gaće; Tange; Steznik; Korzet; Podsuknja; Noćna kapa
Novi:
1. Potkošulja (Potkošulja na bretele)
2. Slip (Muške gaćice)
3. Brazilke
4. Hipster gaćice
5. Sportski grudnjak
6. Push-up grudnjak
7. Hlačne čarape (Najlonke)
8. Kućni ogrtač (Ogrtač)
9. Jutarnji ogrtač
10. Kratka pidžama (Šorc pidžama)
11. Spavaće hlače
12. Dugo rublje (Dugo donje rublje)
13. Body (Bodi)
14. Shapewear (Oblikujuće rublje)
15. Pojas za čarape
16. Podvezice
17. Gaće s visokim strukom
18. Spavaća majica
19. Onesie
20. Pidžama dvodijelna
21. Kućne papuče
22. Triko
23. Majica bez rukava
24. Podhaljina (Halter)
25. Spavaći ogrtač

### D31405_01 – Navedi operne pjevače i pjevačice s prostora bivše Jugoslavije.
Granice: Pjevač mora biti poznat po operi i rođen je ili je djelovao u BA, HR, ME, MK, RS, SI ili XK, iz bilo kojeg razdoblja; ne računaju se pjevači koji su se bavili samo popularnom glazbom.
Osnovni popis: Zinka Milanov; Milka Trnina; Radmila Bakočević; Ruža Pospiš-Baldani; Biserka Cvejić
Novi:
1. Sena Jurinac
2. Dunja Vejzović
3. Anton Dermota
4. Marjana Lipovšek
5. Miroslav Čangalović
6. Radmila Smiljanić
7. Vladimir Ruždjak
8. Josip Kašman
9. Dubravka Zubović
10. Nada Puttar-Gold
11. Tomislav Mužek
12. Julij Betetto
13. Ladko Korošec
14. Josip Gostič
15. Lidija Horvat-Dunjko
16. Valerija Heybal
17. Marko Rothmüller
18. Adela Golac Rilović
19. Milka Stojanović
20. Zlata Gjungjenac

### D31604_01 – Navedi internetsku ili tehnološku tvrtku osnovanu nakon 1975. koju poznaju ljudi u cijeloj regiji bivše Jugoslavije.
Granice: Računa se ime tvrtke ili poznate internetske usluge, aplikacije ili igre te tvrtke; osnovana mora biti nakon 1975.; proizvođači računala i prijenosnih računala ne računaju se.
Osnovni popis: Google; Facebook; Amazon; YouTube; Instagram; WhatsApp; Netflix; Twitter; TikTok; Spotify; Viber; Telegram; Booking.com; eBay; Yahoo; LinkedIn; Skype; Snapchat; Uber; Airbnb; Nvidia; Adobe; Oracle; Zoom; Dropbox; Infobip; Nordeus; Outfit7; Photomath
Novi:
1. Apple
2. Tesla
3. SpaceX
4. PayPal
5. Twitch
6. Pinterest
7. Reddit
8. Discord
9. Steam (Valve)
10. Epic Games
11. Electronic Arts (EA)
12. Activision
13. Ubisoft
14. Blizzard
15. Rockstar
16. Cisco
17. Dell
18. Qualcomm
19. Garmin
20. Xiaomi
21. Huawei
22. Alibaba
23. Tencent
24. Shopify
25. Slack
26. Stripe
27. Wix
28. Revolut
29. Wise
30. Klarna
31. N26
32. Bolt
33. Glovo
34. Wolt
35. Rimac (Rimac Automobili)
36. Greyp
37. Microblink
38. Gideon Brothers
39. Yandex
40. VK
41. Vimeo
42. Etsy
43. GitHub
44. GitLab
45. Cloudflare
46. Atlassian
47. Mozilla
48. Opera
49. Duolingo
50. Canva
51. Figma
52. OpenAI (ChatGPT)
53. Roblox
54. Minecraft (Mojang)
55. Supercell
56. Rovio (Angry Birds)
57. King (Candy Crush)
58. Zynga
59. Gameloft
60. CD Projekt
61. Shazam
62. Waze
63. Tinder

### D31704_01 – Navedi aktivnost kojom se ljudi uobičajeno bave na slobodan dan za vrijeme državnog praznika u zemljama bivše Jugoslavije.
Granice: Vrijede samo aktivnosti za slobodno vrijeme; ne vrijede nazivi praznika, mjesta ni poslovne obaveze.
Osnovni popis: roštiljanje; izlet u prirodu; odlazak na more; posjet rodbini; šetnja gradom; izlazak u kafić; planinarenje; ribolov; gledanje nogometa; vožnja biciklom; posjet muzeju; kupanje na jezeru; pranje auta; spavanje do podne
Novi:
1. odmaranje (odmor)
2. čitanje knjiga
3. gledanje televizije
4. gledanje filmova
5. društvene igre
6. kartanje
7. šah
8. odlazak u kino
9. odlazak u kazalište
10. kuhanje
11. pečenje janjetine (ražanj)
12. nedjeljni ručak
13. odlazak na tržnicu
14. shopping (odlazak u shopping centar)
15. druženje s prijateljima
16. zabava (feštanje)
17. odlazak na koncert
18. odlazak na utakmicu
19. igranje nogometa
20. trčanje
21. šetnja psa
22. odlazak u toplice (wellness)
23. bazen (kupanje)
24. sunčanje
25. branje gljiva
26. branje šumskog voća
27. vrtlarenje (rad u vrtu)
28. rad u vinogradu
29. čišćenje kuće
30. popravci u kući
31. odlazak na selo
32. posjet baki i djedu
33. putovanje
34. vikend izlet
35. skijanje
36. sanjkanje
37. klizanje
38. gledanje vatrometa
39. odlazak na paradu
40. paljenje svijeća (posjet groblju)
41. igranje videoigara
42. surfanje internetom
43. dremanje
44. joga
45. fitness
46. domjenak

### D31706_01 – Navedi odjevni predmet ili dodatak koji se u jesen nosi kad je hladno ili kišovito.
Granice: Mogu se navesti samo predmeti koje čovjek nosi na sebi (odjeća, obuća, kape, rukavice, šalovi); kišobrani, torbe i ljetna odjeća ne vrijede.
Osnovni popis: jakna; kaput; kabanica; vjetrovka; bunda; šal; kapa; rukavice; čarape; čizme; gumenjaci; pulover; prsluk; kardigan; dolčevita; pelerina; gabardin; šešir
Novi:
1. kišna jakna (kabanica s kapuljačom)
2. kišni ogrtač
3. parka
4. duksa (duksica; majica s kapuljačom)
5. majica dugih rukava
6. traperice (farmerke)
7. hlače dugih nogavica
8. termo majica
9. termo čarape
10. beanie
11. beretka
12. marama
13. cipele
14. tenisice
15. gležnjače
16. čizmice
17. kožne cipele
18. planinarske cipele
19. vodootporne cipele
20. kišne čizme
21. kožna jakna
22. kapuljača
23. sako
24. blejzer
25. flis (flis jakna)
26. vuneni kaput
27. trenč kaput (trenč)
28. pernata jakna (perjana jakna)
29. kišne hlače
30. panču
31. rukavice bez prstiju
32. tajice
33. šilterica
34. vesta

### D31801_01 – Navedi nogometne klubove izvan domovine u kojima su igrali poznati igrači iz bivše Jugoslavije.
Granice: Računaju se klubovi u drugoj zemlji od igračeve domovine (npr. hrvatski igrač u Španjolskoj ili srpski igrač u Italiji). Reprezentacije i domaći klubovi se ne računaju.
Osnovni popis: Real Madrid; AC Milan; Juventus; FC Barcelona; Inter Milano; Bayern München; Arsenal; Olympique Marseille; Sevilla FC; SS Lazio; Chelsea; Schalke 04; Sampdoria
Novi:
1. Manchester United
2. Manchester City
3. Liverpool
4. Tottenham Hotspur (Tottenham)
5. Everton
6. Newcastle United
7. West Ham United
8. Aston Villa
9. Leicester City
10. Fulham
11. Southampton
12. Brighton
13. Leeds United
14. Crystal Palace
15. Stoke City
16. Sunderland
17. AS Roma (Roma)
18. Napoli
19. Fiorentina
20. Atalanta
21. Parma
22. Torino
23. Bologna
24. Genoa
25. Udinese
26. Cagliari
27. Hellas Verona
28. Lecce
29. Sassuolo
30. Empoli
31. Atlético Madrid (Atletico Madrid)
32. Valencia
33. Villarreal
34. Real Sociedad
35. Athletic Bilbao
36. Real Betis
37. Celta Vigo
38. Getafe
39. Osasuna
40. Espanyol
41. Deportivo La Coruña
42. Borussia Dortmund (Dortmund)
43. Bayer Leverkusen
44. Borussia Mönchengladbach
45. VfB Stuttgart
46. Hamburger SV
47. Werder Bremen
48. Eintracht Frankfurt
49. VfL Wolfsburg
50. Hertha BSC
51. FC Köln
52. Hoffenheim
53. SC Freiburg
54. Mainz 05
55. 1. FC Nürnberg
56. Hannover 96
57. Kaiserslautern
58. Paris Saint-Germain (PSG)
59. AS Monaco (Monaco)
60. Olympique Lyon (Lyon)
61. Lille
62. Nice
63. Bordeaux
64. Nantes
65. Rennes
66. Saint-Étienne
67. Lens
68. Toulouse
69. Ajax
70. PSV Eindhoven (PSV)
71. Feyenoord
72. AZ Alkmaar
73. Twente
74. Benfica
75. FC Porto (Porto)
76. Sporting CP (Sporting Lisabon)
77. Braga
78. Galatasaray
79. Fenerbahçe
80. Beşiktaş
81. Trabzonspor
82. Olympiacos
83. Panathinaikos
84. AEK Atena
85. PAOK
86. Celtic
87. Rangers
88. Anderlecht
89. Club Brugge
90. Standard Liège
91. Genk
92. Gent
93. FC Basel
94. Young Boys
95. Grasshoppers
96. Zürich
97. Red Bull Salzburg (Salzburg)
98. Rapid Beč
99. Austria Beč
100. Sturm Graz
101. CSKA Moskva
102. Spartak Moskva
103. Zenit (Zenit Sankt Peterburg)
104. Lokomotiv Moskva
105. Dinamo Kijev
106. Šahtar Donjeck
107. Sparta Prag
108. Slavia Prag
109. Legia Varšava
110. Ferencváros
111. Steaua Bukurešt (FCSB)
112. Al-Hilal
113. Al-Nassr
114. Al-Ittihad
115. Al-Ahli
116. Los Angeles Galaxy (LA Galaxy)
117. Inter Miami
118. New York Red Bulls
119. Montpellier
120. Strasbourg

### D31901_01 – Navedi olimpijske medaljaše iz zemalja bivše Jugoslavije, bez obzira na sport i razdoblje.
Granice: Računa se svaki sportaš koji je s olimpijskom medaljom (zlato, srebro ili bronca) nastupao za Jugoslaviju ili jednu od njezinih nasljednica (BA, HR, ME, MK, RS, SI, XK); dovoljna je jedna medalja, a članovi osvojenih ekipa se također računaju.
Osnovni popis: Janica Kostelić; Dražen Petrović; Vlade Divac; Blanka Vlašić; Sandra Perković; Tina Maze; Iztok Čop; Luka Špik
Novi:
1. Toni Kukoč (Kukoc)
2. Dino Rađa (Radja)
3. Krešimir Ćosić (Kresimir Cosic)
4. Mirza Delibašić (Delibasic)
5. Dražen Dalipagić (Dalipagic)
6. Zoran Slavnić
7. Rajko Žižić
8. Andro Knego
9. Žarko Paspalj
10. Aleksandar Đorđević (Saša Đorđević)
11. Predrag Danilović (Saša Danilović)
12. Dejan Bodiroga
13. Stojko Vranković
14. Zlatko Saračević
15. Veselin Vujović
16. Iztok Puc
17. Ivano Balić
18. Mirza Džomba
19. Petar Metličić
20. Slavko Goluža
21. Blaženko Lacković
22. Nikša Kaleb
23. Vedran Zrnić
24. Venio Losert
25. Igor Vori
26. Domagoj Duvnjak
27. Luka Cindrić
28. Martin Sinković (Sinković)
29. Valent Sinković
30. Damir Martin
31. Sara Kolak
32. Goran Ivanišević (Ivanisevic)
33. Mario Ančić (Ancic)
34. Marin Čilić (Cilic)
35. Nikola Mektić (Mektic)
36. Mate Pavić (Pavic)
37. Ivan Dodig
38. Novak Đoković (Djokovic)
39. Jasna Šekarić (Sekaric)
40. Damir Mikec
41. Jure Franko
42. Primož Kozmus
43. Rajmond Debevec
44. Urška Žolnir
45. Tina Trstenjak
46. Peter Kauzer
47. Sara Isaković
48. Peter Prevc
49. Žan Košir
50. Leon Štukelj
51. Miroslav Cerar
52. Mate Parlov
53. Milica Mandić
54. Ivana Španović
55. Majlinda Kelmendi
56. Nora Gjakova
57. Maro Joković
58. Sandro Sukno
59. Andro Bušlje
60. Damir Burić
61. Filip Filipović
62. Vanja Udovičić
63. Dušan Mandić
64. Andrija Prlainović
65. Stefan Mitrović
66. Slobodan Nikić
67. Perica Bukić
68. Igor Milanović
69. Katarina Bulatović
70. Majda Mehmedović
71. Bojana Popović

### D32101_01 – Navedi drvo ili grm koji je u proljeće poznat po svom cvjetanju.
Granice: Ubrajaju se drveće i grmlje čiji je proljetni cvijet upadljiv i poznat; ne ubrajaju se cvjetnice (zeljasto bilje) i cvjetanje koje nije u proljeće.
Osnovni popis: Trešnja; Jabuka; Breskva; Kruška; Šljiva; Badem; Magnolija; Forsizija; Jorgovan; Marelica; Višnja; Glog; Lijeska; Bagrem; Vrba; Dren; Crni trn
Novi:
1. Divlja trešnja (Čremza)
2. Rašeljka
3. Judino drvo
4. Glicinija (Wisteria)
5. Japanska trešnja (Sakura)
6. Tulipanovac
7. Divlji kesten (Kesten)
8. Žutilovka
9. Kalina
10. Azaleja
11. Rododendron
12. Kamelija
13. Spireja
14. Kerija
15. Mahonija
16. Zova (Bazga)
17. Ribizl
18. Ogrozd
19. Naranča (Limun)
20. Maslina
21. Mimoza
22. Nektarina
23. Divlja jabuka
24. Divlja kruška
25. Paulovnija
26. Cvjetni dren
27. Tamaris
28. Pajasmin (Jasmin)

### D32103_01 – Navedi otrovnu gljivu koju ljudi u šumi često zamijene s jestivom.
Granice: Odgovor mora biti gljiva koja raste divlje u šumama država regije i koja je otrovna za čovjeka; jestive gljive i gljive koje su otrovne samo za životinje ne računaju se.
Osnovni popis: Zelena pupavka; Bijela pupavka; Lažna smrčka; Crvena muhara; Pantersna muhara; Sumporna trudnjača; Lažna lisičarka
Novi:
1. Šiljasta pupavka
2. Proljetna pupavka
3. Karbolni šampinjon (Otrovni šampinjon)

### D32306_01 – Navedi kućni uređaj ili tehnologiju koja je od 1945. promijenila svakodnevni život u domovima u bivšoj Jugoslaviji.
Granice: Dozvoljeni su uređaji i tehnologije koji su se nakon 1945. raširili u domaćinstvima bivše Jugoslavije; ne računaju se igračke, namještaj, hrana, automobili i strojevi za tvornice.
Osnovni popis: Hladnjak; Perilica rublja; Televizor; Mobitel; Usisavač; Mikrovalna pećnica; Fen; Ručni mikser; Električni tostер; Video-rekorder; Računalo; Tranzistorski radio; Kasetofon; Električni brijač
Novi:
1. Perilica posuđa (Perilica suđa)
2. Štednjak (Električni štednjak)
3. Plinski štednjak
4. Električna pećnica (Pećnica)
5. Sušilica rublja
6. Glačalo (Pegla)
7. Električni bojler (Bojler)
8. Centralno grijanje
9. Klima uređaj (Klima)
10. Zamrzivač (Škrinja)
11. Blender (Štapni mikser)
12. Sokovnik
13. Kuhalo za vodu (Električno kuhalo)
14. Aparat za kavu (Espresso aparat)
15. Ekspres lonac (Lonac pod tlakom)
16. Friteza
17. Mlin za kavu
18. Telefon (Fiksni telefon)
19. Bežični telefon
20. Telefaks (Faks)
21. Gramofon
22. Radiokasetofon
23. Walkman
24. CD player (CD uređaj)
25. Satelitska antena
26. Kabelska televizija
27. Daljinski upravljač
28. Internet
29. Wi-Fi
30. Pametni telefon
31. Tablet
32. Laptop
33. Pisač
34. Digitalni fotoaparat (Fotoaparat)
35. Konzola za igre (PlayStation)
36. Štedna žarulja (LED rasvjeta)
37. TA peć (Termoakumulacijska peć)
38. Električna grijalica (Radijator)
39. Interfon
40. Kuhinjska napa
41. Električna četkica za zube
42. Epilator
43. Aparat za šišanje
44. Ovlaživač zraka
45. Ventilator
46. Robot usisavač
47. Pametni televizor
48. DVD player (DVD uređaj)
49. Teflonska tava (Teflon)
50. Električni otvarač za konzerve
51. Električni nož
52. Solarni kolektori
53. Toplinska pumpa

### D32401_01 – Navedi pisca znanstvene fantastike ili fantasy književnosti čija se djela čitaju u bivšoj Jugoslaviji.
Granice: Svaki pisac romana ili kratkih priča znanstvene fantastike ili fantasyja, bez obzira na zemlju i jezik, čija su djela objavljena ili prevedena u bivšoj Jugoslaviji; ne računaju se filmski redatelji ni autori samo stripova.
Osnovni popis: Stanisław Lem; Isaac Asimov; J. R. R. Tolkien; H. G. Wells; Jules Verne; Arthur C. Clarke; Ray Bradbury; Frank Herbert; George R. R. Martin; Terry Pratchett; Andrzej Sapkowski; Ursula K. Le Guin; Philip K. Dick; Robert A. Heinlein; Arkadij i Boris Strugacki; Douglas Adams; Michael Ende; C. S. Lewis; Mary Shelley; George Orwell; Aldous Huxley; Zoran Živković
Novi:
1. Orson Scott Card
2. Dan Simmons
3. Neil Gaiman
4. Brandon Sanderson
5. Robert Jordan
6. Patrick Rothfuss
7. J. K. Rowling
8. Roger Zelazny
9. Clifford D. Simak
10. A. E. van Vogt
11. Poul Anderson
12. Larry Niven
13. Harlan Ellison
14. Karel Čapek
15. Jevgenij Zamjatin
16. Ivan Jefremov
17. Aleksandar Beljajev
18. Kir Buličov
19. Joe Haldeman
20. William Gibson
21. Neal Stephenson
22. Bruce Sterling
23. Iain M. Banks
24. Peter F. Hamilton
25. Alastair Reynolds
26. John Wyndham
27. Brian Aldiss
28. Michael Moorcock
29. Robert Silverberg
30. Gene Wolfe
31. Octavia Butler
32. Margaret Atwood
33. Kurt Vonnegut
34. Michael Crichton
35. Andy Weir
36. Cixin Liu (Liu Cixin)
37. Suzanne Collins
38. Veronica Roth
39. Cassandra Clare
40. Rick Riordan
41. Christopher Paolini
42. Cornelia Funke
43. Eoin Colfer
44. Philip Pullman
45. Marion Zimmer Bradley
46. Anne McCaffrey
47. Raymond E. Feist
48. Terry Brooks
49. Stephen King
50. Clive Barker
51. H. P. Lovecraft
52. Edgar Rice Burroughs
53. Robert E. Howard
54. Fritz Leiber
55. Jack Vance
56. Lewis Carroll
57. Aleksej Tolstoj
58. Aleksandar Žiljak
59. Goran Skrobonja
60. Vladimir Obručev

### D32402_01 – Navedi geste rukama i tijelom koje se u svakodnevnoj komunikaciji koriste na području bivše Jugoslavije.
Granice: Traže se geste rukama, prstima ili tijelom s jasnim značenjem; ne računaju se izrazi lica, riječi, zvukovi ni geste koje su iste u cijelom svijetu (npr. kimanje glavom).
Osnovni popis: Palac gore; Palac dolje; Vrtjenje prsta uz sljepoočnicu; Kucanje prstom po čelu; Prst preko usana; Trljanje palca o kažiprst; Pokazivanje na zapešće; Mahanje dlanom; Slijeganje ramenima; Figa (palac između kažiprsta i srednjeg prsta); Povlačenje donjeg kapka prstom; Podignut lakat sa stisnutom šakom; Dlan spušten i pomicanje prema dolje; Prelazak dlanom preko vrata
Novi:
1. Srednji prst
2. Tri prsta (Srpski pozdrav)
3. Znak mira (V znak)
4. Znak pobjede
5. Dođi (Prstom zvati)
6. Mahanje prstom (Prijeteći prst)
7. Prekrižiti se (Znak križa)
8. Poljubac vrhova prstiju (Savršeno)
9. Pljeskanje
10. Pesnica na stol (Udarac šakom o stol)
11. OK znak (Krug prstima)
12. Ruka na srcu (Zahvala)
13. Rukovanje
14. Zagrljaj
15. Tapšanje po ramenu (Tapšanje po leđima)
16. Tri poljupca (Ljubljenje u obraz)
17. Mahnuti rukom (Odmahivanje rukom)
18. Malo (Razmak među prstima)
19. Puno (Širenje ruku)
20. Udarac dlanom po čelu
21. Pucketanje prstima
22. Vlak pokazivanje na sat
23. Šaka u zrak
24. Pokazivanje pištolja prstom
25. Dva prsta na usnama (Pušenje)
26. Brisanje čela
27. Stisnuti šaka
28. Pokazivanje prstom
29. Dlan u dlan (Pljesak)

### D31204_01 – Navedi odjevnu marku ili proizvođača odjeće nastalog ili poznatog u bivšoj Jugoslaviji.
Granice: Ubrajaju se tvrtke i robne marke odjeće iz bivše Jugoslavije (bez obuće i tekstila za kuću); svjetske marke koje su samo prodavane u regiji se ne računaju.
Osnovni popis: Varteks; Kamensko; Jumko; Mura
Novi:
1. Tivar
2. Arena (Arena Pula)
3. Beko (Beogradska konfekcija)
4. Labod
5. Rašica
6. Jutranjka
7. Beti
8. Pletenina
9. Sljeme
10. Croata (Croata kravate)

### D31303_01 – Navedi TV voditelje ili voditeljice koji su bili poznati na području cijele bivše Jugoslavije.
Granice: Računaju se osobe koje su vodile emisije, vijesti ili kvizove na televiziji i bile poznate u više zemalja regije. Ne računaju se glumci koji su samo gostovali i lokalni voditelji poznati samo u jednoj zemlji.
Osnovni popis: Nikola Kojo; Oto Pestner; Lado Leskovar
Novi:
1. Helga Vlahović
2. Oliver Mlakar
3. Zoran Modli
4. Mira Adanja Polak
5. Ismeta Dervoz

### D32106_01 – Navedi bobicu koja raste divlje u šumama, na livadama ili u planinama.
Granice: Samo bobice koje rastu divlje u prirodi; ne ubrajaju se bobice iz vrta, plantaže ili trgovine.
Osnovni popis: Borovnica; Malina; Kupina; Jagoda; Šipak; Brusnica; Crni trn; Drijen; Gloginja
Novi:
1. Divlji ribizl (Planinski ribizl)
2. Kalina
3. Crna zova (Bazga; Zova)
4. Brekinja
5. Jarebika
6. Oskoruša
7. Žutika
8. Kleka (Borovica)
9. Planinska borovnica
10. Divlji ogrozd
11. Mahonija
12. Močvarna brusnica
13. Rakitovina
14. Divlja ruža (Pasja ruža)

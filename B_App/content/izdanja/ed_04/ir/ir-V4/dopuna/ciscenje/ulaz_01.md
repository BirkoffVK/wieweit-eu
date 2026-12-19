# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga V4

Igra: Interrail liga V4 – igrači iz regije (PL, CZ, SK, HU, UA); odgovori na poljskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na poljskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0205_01 – Wymień długie rzeki Europy
Granice: Liczy się każda rzeka płynąca w Europie (także w Rosji, na Ukrainie, w Polsce i innych krajach), która ma co najmniej ok. 800 km długości; nie liczą się jeziora, kanały ani rzeki pozaeuropejskie.
Osnovni popis: Wołga; Dunaj; Ural; Dniepr; Don; Kama; Peczora; Oka; Dniestr; Ren; Łaba; Wisła; Odra; Cisa; Prut; Dźwina Zachodnia; Niemen; Sawa; Loara; Warta
Novi:
1. Tag (Tejo; Tajo)
2. Ebro
3. Duero (Douro)
4. Gwadiana
5. Rodan (Rhône)
6. Wiatka (Wiatka (rzeka))
7. Wyczegda
8. Biała (Belaja)
9. Ufa
10. Desna
11. Siewierski Doniec (Doniec)
12. Boh Południowy (Boh; Bug Południowy)
13. Sura
14. Choper
15. Mezeń
16. Kuban
17. Kuma
18. Dźwina Północna (Północna Dwina)

### D0303_01 – Podaj część samochodu lub jego wyposażenia.
Granice: Liczy się każda część lub element wyposażenia samochodu, wewnątrz lub na zewnątrz; nie liczą się marki, modele, nazwy samochodów ani materiały eksploatacyjne, takie jak paliwo czy olej.
Osnovni popis: Koło; Opona; Felga; Silnik; Skrzynia biegów; Kierownica; Hamulec; Tarcza hamulcowa; Klocek hamulcowy; Reflektor; Lusterko; Wycieraczka; Szyba; Zderzak; Maska; Bagażnik; Drzwi; Dach; Fotel; Pas bezpieczeństwa; Poduszka powietrzna; Akumulator; Alternator; Rozrusznik; Świeca zapłonowa; Filtr powietrza; Filtr oleju; Tłumik; Katalizator; Sprzęgło; Amortyzator; Sprężyna zawieszenia; Chłodnica; Pompa wody; Pasek rozrządu; Zbiornik paliwa; Pompa paliwa; Wtryskiwacz; Gaźnik; Hak holowniczy; Reling dachowy; Spoiler; Gaśnica; Trójkąt ostrzegawczy; Apteczka; Klimatyzacja; Radio; Deska rozdzielcza; Kierunkowskaz; Hamulec ręczny; Dźwignia zmiany biegów; Pedał gazu; Zagłówek; Zapalniczka; Popielniczka
Novi:
1. Koło zapasowe (Zapas)
2. Wycieraczka tylna
3. Szyberdach (Dach otwierany)
4. Klakson (Sygnał dźwiękowy)
5. Licznik (Prędkościomierz)
6. Obrotomierz
7. Wskaźnik paliwa
8. Lampa tylna (Światło tylne)
9. Światła przeciwmgłowe (Halogeny)
10. Światła postojowe (Pozycje)
11. Światła cofania
12. Światło stop
13. Podnośnik (Lewarek; Lewarek samochodowy)
14. Klucz do kół
15. Kołpak (Kołpaki)
16. Nakrętka koła (Śruba koła)
17. Wał korbowy
18. Wałek rozrządu
19. Głowica (Głowica silnika)
20. Tłok
21. Cylinder
22. Korbowód
23. Miska olejowa
24. Uszczelka pod głowicę
25. Turbosprężarka (Turbina; Turbo)
26. Intercooler
27. Dyfuzor
28. Wydech (Układ wydechowy; Rura wydechowa)
29. Przepustnica
30. Rozdzielacz zapłonu
31. Cewka zapłonowa
32. Przewody zapłonowe
33. Świece żarowe
34. Filtr paliwa
35. Filtr kabinowy (Filtr pyłkowy)
36. Wentylator
37. Termostat
38. Zbiornik płynu chłodniczego (Wyrównawczy)
39. Spryskiwacze (Spryskiwacz)
40. Zbiornik płynu do spryskiwaczy
41. Wspomaganie kierownicy
42. Drążek kierowniczy
43. Przekładnia kierownicza
44. Wahacz
45. Stabilizator
46. Półoś (Wał napędowy)
47. Mostek (Dyferencjał; Mechanizm różnicowy)
48. Dwumasowe koło zamachowe (Koło zamachowe)
49. Tarcza sprzęgła
50. Łożysko koła
51. Piasta
52. Zacisk hamulcowy
53. Bęben hamulcowy
54. Szczęki hamulcowe
55. Pompa hamulcowa
56. Serwo hamulca
57. ABS
58. ESP
59. Pedał hamulca (Pedał sprzęgła)
60. Drążek zmiany biegów
61. Konsola środkowa
62. Schowek (Schowek podręczny)
63. Podłokietnik
64. Kanapa (Tylna kanapa)
65. Osłona przeciwsłoneczna (Daszek przeciwsłoneczny)
66. Szyba tylna (Tylna szyba)
67. Podnośnik szyb (Elektryczne szyby; Szyby elektryczne)
68. Centralny zamek
69. Klamka
70. Zamek
71. Kluczyk (Klucz)
72. Immobilizer
73. Alarm
74. Czujniki parkowania (Czujnik parkowania)
75. Kamera cofania
76. Nawigacja (GPS)
77. Tempomat
78. Ogrzewanie (Nawiew)
79. Ogrzewanie szyby tylnej
80. Podgrzewane fotele
81. Dywaniki (Dywanik)
82. Pokrowce (Pokrowiec na fotel)
83. Uchwyt na kubek
84. Uchwyt na telefon
85. Isofix (Mocowanie fotelika)
86. Fotelik dziecięcy
87. Bagażnik dachowy
88. Box dachowy
89. Błotnik
90. Progi (Próg)
91. Nadkole (Nadkola)
92. Błotochron (Błotochrony)
93. Grill (Atrapa chłodnicy)
94. Znaczek (Logo; Emblemat)
95. Antena
96. Klapa bagażnika (Klapa)
97. Pokrywa silnika
98. Podłoga
99. Rama pomocnicza
100. Zawieszenie
101. Układ kierowniczy
102. Czujnik tlenu (Sonda lambda)
103. Komputer pokładowy
104. Skrzynka bezpieczników (Bezpiecznik)
105. Przewody rozruchowe (Kable rozruchowe)
106. Lina holownicza
107. Kamizelka odblaskowa (Kamizelka)
108. Koło dojazdowe

### D0402_01 – Podaj przełęcz górską, przez którą prowadzi droga lub linia kolejowa w regionie (Czechy, Polska, Słowacja, Węgry, Ukraina).
Granice: Liczy się nazwana przełęcz, przez którą przebiega droga lub tor kolejowy; nie liczą się całe pasma górskie ani pojedyncze szczyty.
Osnovni popis: Przełęcz Dukielska; Przełęcz Łupkowska; Przełęcz Użocka; Przełęcz Jabłonicka; Przełęcz Wyszkowska; Przełęcz Kocierska; Przełęcz Salmopolska; Przełęcz Tylicka; Przełęcz Ramzowska; Przełęcz Červenohorská
Novi:
1. Przełęcz Jabłonkowska (Jablunkov; Jablunkovský průsmyk)
2. Przełęcz Barwinek (Barwinek)
3. Przełęcz Kubalonka (Kubalonka)
4. Przełęcz Krowiarki (Krowiarki)
5. Przełęcz Okraj (Okraj)
6. Przełęcz Lubawska (Lubawka)
7. Przełęcz Kłodzka
8. Przełęcz Spalona
9. Przełęcz Karkonoska
10. Przełęcz Szklarska (Szklarska Poręba)
11. Przełęcz Przegibek
12. Przełęcz Glinne
13. Przełęcz Łapszanka (Przełęcz nad Łapszanką)
14. Przełęcz Donovaly (Donovaly)
15. Przełęcz Čertovica (Čertovica)
16. Przełęcz Štrbské (Štrbské sedlo)
17. Przełęcz Wereckie (Przełęcz Wereczke; Veretskyi)
18. Przełęcz Beskid (Przełęcz Beskidzka)
19. Przełęcz Lupkov (Lupkovský priesmyk)
20. Przełęcz Semmering (Semmering)
21. Przełęcz Brenner (Brenner)
22. Przełęcz Gotarda (Gotard)
23. Przełęcz Arlberg (Arlberg)
24. Przełęcz Simplon (Simplon)

### D0405_01 – Wymień podmokły obszar – bagno, torfowisko, mokradło lub deltę rzeki – w Czechach, Słowacji, Polsce, Węgrzech lub na Ukrainie.
Granice: Liczy się nazwana, konkretna kraina wodno-błotna (bagna, torfowiska, mokradła, delty, rozlewiska, laguny); nie liczą się ogólne typy terenu, pojedyncze stawy ani parki narodowe określane tylko jako parki.
Osnovni popis: Biebrzańskie Bagna; Delta Dunaju; Fertő; Kis-Balaton; Třeboňskie rybníky; Soos; Šúr; Senné rybníky; Hanság; Dunajské luhy; Delta Dniestru; Syvash
Novi:
1. Polesie (Polesie Poleskie; Błota Poleskie)
2. Pińskie Błota
3. Narwiańskie Bagna (Bagna Narwi)
4. Bagna Rospuda (Dolina Rospudy)
5. Ujście Warty (Park Narodowy Ujście Warty)
6. Żuławy Wiślane (Żuławy)
7. Hortobágy (Bagna Hortobágy)
8. Litovelské Pomoraví
9. Poodří
10. Szumawskie torfowiska (Torfowiska Szumawy)
11. Šumavská rašeliniště
12. Latorica
13. Žitný ostrov (Wyspa Żytnia)
14. Parížske močiare
15. Szacki Park Narodowy (Jeziora Szackie)
16. Ecsedi-láp
17. Sárrét
18. Delta Wisły
19. Jezioro Świteź
20. Torfowiska Wysokie Wysoczyzny Jizerskiej (Torfowiska Izerskie)
21. Rozlewiska Biebrzy
22. Bagno Całowanie

### D0406_01 – Wymień morze lub zatokę, nad którą ludzie z naszego regionu spędzają wakacje.
Granice: Liczy się nazwa morza, zatoki lub zalewu morskiego; jeziora (także Bałaton) i rzeki się nie liczą.
Osnovni popis: Morze Bałtyckie; Morze Czarne; Morze Adriatyckie; Morze Śródziemne; Morze Egejskie; Morze Jońskie; Morze Tyrreńskie; Morze Ligurskie; Morze Marmara; Morze Północne; Morze Azowskie; Zatoka Gdańska; Zatoka Pucka; Zatoka Wenecka; Zatoka Triesteńska; Zatoka Kvarnerska; Zatoka Kotorska; Zatoka Neapolitańska; Zatoka Biskajska; Zatoka Saronicka; Zalew Szczeciński
Novi:
1. Morze Alborańskie
2. Morze Balearskie (Morze Bałearskie)
3. Morze Kreteńskie
4. Morze Trackie
5. Morze Irlandzkie
6. Morze Celtyckie
7. Morze Wschodniosyberyjskie
8. Morze Czerwone (Morze Czerwone (Egipt))
9. Morze Karaibskie
10. Morze Kantabryjskie
11. Morze Lewantyńskie
12. Morze Martwe
13. Zatoka Fińska
14. Zatoka Ryska
15. Zatoka Botnicka
16. Zatoka Genueńska
17. Zatoka Lwia (Zatoka Lyońska)
18. Zatoka Taranto
19. Zatoka Salernitańska
20. Zatoka Antalyjska (Zatoka Antalya)
21. Zatoka Burgaska (Zatoka Burgas)
22. Zatoka Koryncka
23. Zatoka Termajska (Zatoka Salonicka)
24. Zatoka Pomorska
25. Zatoka Lubecka
26. Zatoka Kilońska
27. Zalew Wiślany
28. Zalew Kuroński (Zalew Kurski)
29. Zalew Wielki
30. Zatoka Piraneńska
31. Zatoka Meksykańska
32. Zatoka Perska
33. Zatoka Akaba (Zatoka Aqaba)
34. Kanał La Manche (Kanał Angielski)
35. Ocean Atlantycki (Atlantyk)
36. Ocean Indyjski
37. Zatoka Hammamet
38. Zatoka Bengalska
39. Morze Arabskie

### D0505_01 – Podaj wodny sport lub zajęcie, które uprawia się nad morzem podczas wakacji.
Granice: Liczy się sport lub zajęcie na wodzie albo pod wodą, które można uprawiać na wakacjach nad morzem; nie liczy się sama kąpiel, plażowanie ani pływanie w basenie.
Osnovni popis: surfing; windsurfing; kitesurfing; żeglarstwo; nurkowanie; snorkeling; skuter wodny; parasailing; banana boat; paddleboard; kajakarstwo morskie; rower wodny; wakeboarding; bodyboarding; freediving; flyboard; narty wodne
Novi:
1. Rejs statkiem (Rejs; Rejs łodzią)
2. Wycieczka łodzią (Wycieczka statkiem)
3. Jazda motorówką (Motorówka)
4. Wędkarstwo morskie (Wędkowanie z łodzi)
5. Podwodne polowanie (Spearfishing)
6. Wingfoil (Wing foil)
7. Hydrofoil (Foilboard)
8. Jachting (Wynajem jachtu)
9. Regaty (Żeglarstwo regatowe)
10. Katamaran (Żeglowanie na katamaranie)
11. Skoki do wody (Skoki z klifu; Cliff jumping)
12. Pontony (Ponton)
13. Jazda na bananie
14. Łódź ze szklanym dnem
15. Pływanie z płetwami
16. Pływanie z delfinami
17. Wiosłowanie (Wioślarstwo)
18. Aqua aerobik
19. Piłka wodna
20. Fly fish (Latająca ryba; Flying fish)
21. Jazda na oponie holowanej

### D0506_01 – Wymień duże, międzynarodowe lotniska w Europie, które znają podróżni z Polski, Czech, Słowacji, Węgier i Ukrainy.
Granice: Liczy się nazwa lotniska lub miasto, w którym leży, np. „Okęcie” albo „Warszawa”. Nie liczą się małe lotniska regionalne, lotniska wojskowe ani lotniska spoza Europy.
Osnovni popis: Warszawa-Chopin; Praga-Ruzyně; Budapeszt-Ferenc Liszt; Kraków-Balice; Wiedeń-Schwechat; Berlin-BER; Frankfurt nad Menem; Monachium; Londyn-Heathrow; Londyn-Gatwick; Londyn-Stansted; Paryż-Charles de Gaulle; Paryż-Orly; Amsterdam-Schiphol; Rzym-Fiumicino; Mediolan-Malpensa; Mediolan-Bergamo; Madryt-Barajas; Barcelona-El Prat; Lizbona-Portela; Zurych; Genewa; Kopenhaga-Kastrup; Sztokholm-Arlanda; Bruksela-Zaventem; Dublin; Ateny-Eleftherios Venizelos; Kijów-Boryspil; Lwów-Danyło Halicki
Novi:
1. Wrocław-Strachowice (Wrocław)
2. Gdańsk-Lech Wałęsa (Gdańsk)
3. Katowice-Pyrzowice (Katowice)
4. Poznań-Ławica (Poznań)
5. Warszawa-Modlin (Modlin)
6. Lublin (Lublin)
7. Rzeszów-Jasionka (Rzeszów)
8. Szczecin-Goleniów (Szczecin)
9. Bydgoszcz (Bydgoszcz)
10. Łódź-Lublinek (Łódź)
11. Ostrawa (Ostrava)
12. Brno-Tuřany (Brno)
13. Bratysława (Bratysława-Štefánik)
14. Koszyce (Košice)
15. Debreczyn (Debrecen)
16. Kijów-Żuliany (Żuliany)
17. Odessa (Odessa)
18. Charków (Charków)
19. Dniepr (Dniepropetrowsk)
20. Berlin-Tegel (Tegel)
21. Hamburg (Hamburg)
22. Düsseldorf
23. Kolonia-Bonn (Kolonia)
24. Stuttgart
25. Norymberga
26. Bazylea
27. Rzym-Ciampino (Ciampino)
28. Wenecja-Marco Polo (Wenecja)
29. Bolonia
30. Neapol
31. Katania
32. Palermo
33. Piza
34. Turyn
35. Verona
36. Treviso
37. Triest
38. Walencja
39. Alicante
40. Malaga
41. Palma de Mallorca (Majorka)
42. Sewilla
43. Porto
44. Faro
45. Paryż-Beauvais (Beauvais)
46. Nicea
47. Marsylia
48. Lyon
49. Bruksela-Charleroi (Charleroi)
50. Eindhoven (Eindhoven)
51. Rotterdam
52. Londyn-Luton (Luton)
53. Londyn-City
54. Manchester
55. Edynburg
56. Liverpool
57. Birmingham
58. Bristol
59. Oslo-Gardermoen (Oslo)
60. Oslo-Torp (Torp)
61. Sztokholm-Skavsta (Skavsta)
62. Göteborg
63. Helsinki-Vantaa (Helsinki)
64. Ryga (Ryga)
65. Wilno
66. Tallinn
67. Saloniki
68. Stambuł (Stambuł-Atatürk; Sabiha Gökçen)
69. Bukareszt-Otopeni (Bukareszt)
70. Sofia
71. Belgrad (Belgrad-Nikola Tesla)
72. Zagrzeb
73. Split
74. Dubrownik
75. Lublana
76. Reykjavik-Keflavik (Keflavík)
77. Malta (Luqa)
78. Larnaka (Pafos)

### D0801_01 – Podaj potrawę lub napój, który można podgrzać lub przygotować w kuchence mikrofalowej w regionie Europy Środkowej i Ukrainy.
Granice: Liczy się tylko jedzenie lub napój, a nie naczynia ani sprzęt; musi być typowo podgrzewany lub gotowany w mikrofalówce.
Osnovni popis: zupa; herbata; kawa; mleko; kakao; popcorn; ziemniaki; ryż; makaron; kasza; pierogi; gołąbki; bigos; barszcz; rosół; kiełbasa; parówki; pizza; naleśniki; owsianka; budyń; fasola; groch; bułka; sos; zupa chińska; pianki
Novi:
1. kotlet (kotlet schabowy)
2. kotlet mielony (mielone)
3. gulasz
4. zapiekanka (zapiekanka makaronowa)
5. lasagne
6. spaghetti
7. kluski (kluski śląskie)
8. kopytka
9. placki ziemniaczane
10. omlet
11. kanapka (tosty; toast)
12. tost (grzanka)
13. frytki
14. nuggetsy
15. kebab
16. hamburger
17. hot dog
18. zupa pomidorowa (zupa jarzynowa)
19. krupnik
20. żurek
21. kapuśniak
22. flaki
23. chłodnik
24. knedle (knedlíky)
25. mleko z miodem
26. grzane wino (grzaniec)
27. czekolada na gorąco (gorąca czekolada)
28. kisiel
29. kasza manna
30. płatki owsiane
31. mrożonki (dania gotowe)
32. obiad z wczoraj (resztki z obiadu)
33. jabłko pieczone
34. bryndzové halušky (halušky)
35. lángos
36. wareniki
37. holubci

### D0806_01 – Wymień składnik potrzebny do upieczenia ciasta.
Granice: Liczy się produkt, który wchodzi do masy ciasta (np. mąka, nabiał, tłuszcz, jajka, cukier, środek spulchniający); nie liczą się przybory kuchenne, gotowe ciasta ani przyprawy.
Osnovni popis: Mąka; Jajka; Cukier; Masło; Mleko; Proszek do pieczenia; Śmietana; Olej; Kakao; Drożdże; Rodzynki; Miód; Twaróg; Kefir; Mak; Orzechy; Soda oczyszczona; Bakalie; Piwo; Majonez
Novi:
1. Sól (Szczypta soli)
2. Cukier brązowy
3. Skrobia ziemniaczana (Mąka ziemniaczana)
4. Skrobia kukurydziana (Mąka kukurydziana; Maizena)
5. Mąka żytnia
6. Mąka razowa
7. Mąka kokosowa
8. Mąka migdałowa
9. Mleko w proszku
10. Mleko skondensowane (Mleko skondensowane słodzone)
11. Masło orzechowe
12. Jogurt (Jogurt naturalny)
13. Maślanka
14. Serek mascarpone (Mascarpone)
15. Ricotta
16. Margaryna (Margaryna do pieczenia)
17. Smalec
18. Olej rzepakowy
19. Olej kokosowy
20. Tłuszcz kokosowy
21. Czekolada (Czekolada gorzka; Czekolada mleczna)
22. Kawałki czekolady (Chipsy czekoladowe)
23. Kakao (proszek)
24. Kawa (Kawa rozpuszczalna)
25. Cynamon
26. Imbir
27. Goździki
28. Kardamon
29. Gałka muszkatołowa
30. Skórka pomarańczowa (Skórka z cytryny; Skórka cytrynowa)
31. Sok z cytryny (Sok cytrynowy)
32. Sok pomarańczowy
33. Jabłka (Jabłko)
34. Gruszki
35. Śliwki
36. Wiśnie (Wisienki)
37. Maliny
38. Truskawki
39. Jagody (Borówki)
40. Banany (Banan)
41. Marchewka (Marchew)
42. Dynia
43. Cukinia
44. Buraki
45. Ziemniaki
46. Wiórki kokosowe
47. Płatki migdałowe
48. Migdały
49. Orzechy pekan
50. Pestki dyni
51. Siemię lniane
52. Sezam
53. Daktyle
54. Żurawina
55. Śliwki suszone (Suszone śliwki)
56. Suszone morele (Morele suszone)
57. Powidła (Dżem)
58. Marmolada
59. Syrop klonowy
60. Melasa
61. Śmietana kremówka (Śmietanka; Śmietana 30%)
62. Śmietana 18%
63. Żółtka (Białka)
64. Aromat waniliowy (Aromat)
65. Aromat migdałowy (Aromat cytrynowy)
66. Amoniak do pieczenia (Amoniak)
67. Kwasek cytrynowy
68. Ocet (Octem)
69. Rum (Alkohol)
70. Likier
71. Woda (Woda mineralna)
72. Woda gazowana (Woda sodowa)
73. Cukier trzcinowy
74. Wanilia w laskach

### D1001_01 – Wymień markę sprzętu audio do samochodu (radia, głośniki, wzmacniacze, subwoofery), którą można kupić w Europie Środkowej i na Ukrainie.
Granice: Liczy się nazwa marki produkującej elektronikę lub głośniki samochodowe; nazwy modeli, sklepy i marki wyłącznie domowego sprzętu audio bez wersji samochodowych się nie liczą.
Osnovni popis: Pioneer; Sony; JVC; Kenwood; Alpine; Blaupunkt; Clarion; Panasonic; Philips; JBL; Bose; Focal; Hertz; Rockford Fosgate; Kicker; Audison; Helix; Mac Audio; Gladen; Crunch; Ground Zero; Nakamichi; Caliber; Lanzar; Phonocar; Hifonics; Morel; JL Audio; Audio System; Infinity; Eton; Macrom; Dension; Kruger & Matz
Novi:
1. Magnat
2. Eclipse
3. Zenec
4. Dual
5. Jensen
6. Polk Audio (Polk)
7. MTX Audio (MTX)
8. Boss Audio (Boss)
9. Dynaudio
10. Axton
11. Blam (Blam Audio)
12. Sundown Audio
13. DLS
14. Cadence
15. MB Quart
16. Vibe (Vibe Audio)
17. Audiobahn
18. Phoenix Gold
19. Mosconi
20. Brax
21. Match (Match Audio)
22. Emphaser
23. Beyma
24. Skar Audio
25. Pyle
26. Grundig
27. Medion
28. Sencor
29. Becker
30. Bosch
31. Delphi
32. Visteon
33. Pyle Audio
34. Xzent
35. Peiying
36. Digital Designs (DD Audio)
37. Audio Technica
38. Sound Storm (SoundStorm Laboratories)
39. Lark
40. Hyundai

### D1002_01 – Wymień model kombi, vana lub minivana, który jest znany w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się nazwa modelu (np. Octavia Combi, nie sama marka), a także kombi, vany dostawcze i minivany; sedany i hatchbacki bez wersji kombi się nie liczą.
Osnovni popis: Ford Transit; Volkswagen Transporter; Škoda Octavia Combi; Volkswagen Passat Variant; Škoda Superb Combi; Volkswagen Caddy; Mercedes-Benz Sprinter; Renault Kangoo; Opel Zafira; Renault Espace; Ford Galaxy; Citroën Berlingo; Ford Mondeo Turnier; Renault Scénic; Volkswagen Sharan; Dacia Logan MCV; Škoda Roomster; Škoda Felicia Combi; Dacia Dokker
Novi:
1. Volkswagen Touran (Touran)
2. Volkswagen Golf Variant (Golf Variant)
3. Volkswagen Golf Sportsvan
4. Volkswagen Multivan (Multivan)
5. Volkswagen Crafter (Crafter)
6. Volkswagen T4 (T4)
7. Volkswagen Touran Cross
8. Volkswagen Passat B5 Variant (Passat B5)
9. Volkswagen Caravelle (Caravelle)
10. Škoda Fabia Combi (Fabia Combi)
11. Škoda Octavia Combi (I) (Octavia I Combi)
12. Škoda Rapid Spaceback
13. Škoda Yeti
14. Škoda Praktik (Praktik)
15. Škoda Scala
16. Škoda Kodiaq
17. Škoda Superb Combi (II)
18. Škoda Octavia Scout (Octavia Scout)
19. Opel Astra Kombi (Astra Sports Tourer)
20. Opel Vectra Caravan (Vectra Kombi)
21. Opel Omega Caravan
22. Opel Combo (Combo)
23. Opel Vivaro (Vivaro)
24. Opel Meriva (Meriva)
25. Opel Zafira Tourer
26. Opel Movano (Movano)
27. Opel Corsa Van
28. Peugeot Partner (Partner)
29. Peugeot Expert (Expert)
30. Peugeot Boxer (Boxer)
31. Peugeot 307 SW (307 SW)
32. Peugeot 308 SW (308 SW)
33. Peugeot 406 Break (406 Break)
34. Peugeot 5008
35. Peugeot Rifter
36. Peugeot 806
37. Citroën Jumpy (Jumpy)
38. Citroën Jumper (Jumper)
39. Citroën C4 Picasso (C4 Picasso)
40. Citroën Xsara Picasso (Xsara Picasso)
41. Citroën C3 Picasso
42. Citroën C5 Tourer
43. Citroën Nemo
44. Citroën SpaceTourer
45. Citroën Evasion
46. Renault Megane Grandtour (Megane Combi)
47. Renault Laguna Grandtour (Laguna Combi)
48. Renault Master (Master)
49. Renault Trafic (Trafic)
50. Renault Kangoo (I)
51. Renault Modus
52. Renault Grand Scénic (Grand Scénic)
53. Fiat Doblò (Doblò)
54. Fiat Ducato (Ducato)
55. Fiat Multipla (Multipla)
56. Fiat Scudo
57. Fiat Panda Van
58. Fiat Stilo Multi Wagon
59. Fiat Marea Weekend
60. Fiat Punto Van
61. Fiat Albea Weekend
62. Fiat Tipo Station Wagon
63. Fiat 125p Kombi
64. Ford Focus Turnier (Focus Kombi)
65. Ford Fiesta Van
66. Ford Transit Connect (Transit Connect)
67. Ford Transit Custom (Transit Custom)
68. Ford S-Max (S-Max)
69. Ford C-Max (C-Max)
70. Ford Tourneo (Tourneo)
71. Ford Orion Turnier
72. Ford Escort Kombi (Escort Turnier)
73. Ford Courier
74. Toyota Corolla Touring (Corolla Kombi)
75. Toyota Avensis Combi (Avensis Kombi)
76. Toyota Verso (Verso)
77. Toyota Proace (Proace)
78. Toyota HiAce (HiAce)
79. Toyota Previa (Previa)
80. Honda Civic Tourer
81. Honda Accord Tourer (Accord Kombi)
82. Honda FR-V
83. Hyundai i30 CW (i30 kombi)
84. Hyundai i40 kombi
85. Hyundai H-1 (H-1)
86. Hyundai Starex
87. Kia Ceed Sportswagon (Ceed SW)
88. Kia Carens (Carens)
89. Kia Sedona
90. Kia Venga
91. Mazda 6 Kombi (Mazda 6 Wagon)
92. Mazda 5
93. Mazda 323 Kombi
94. Mercedes-Benz Vito (Vito)
95. Mercedes-Benz Viano (Viano)
96. Mercedes-Benz Klasa V (V-Klasse)
97. Mercedes-Benz Klasy C T-Modell (C-Klasse Kombi)
98. Mercedes-Benz Klasy E T-Modell (E-Klasse Kombi)
99. Mercedes-Benz Klasy B (B-Klasse)
100. Mercedes-Benz Citan (Citan)
101. BMW 3 Touring (Seria 3 Touring)
102. BMW 5 Touring (Seria 5 Touring)
103. BMW Seria 2 Active Tourer
104. Audi A4 Avant (A4 Avant)
105. Audi A6 Avant (A6 Avant)
106. Audi A3 Sportback
107. Audi 80 Avant
108. Audi 100 Avant
109. Volvo V70 (V70)
110. Volvo V60 (V60)
111. Volvo V50 (V50)
112. Volvo V40 (V40)
113. Volvo V90 (V90)
114. Volvo 850 Kombi
115. Seat Alhambra (Alhambra)
116. Seat Altea XL
117. Seat Leon ST (Leon ST)
118. Seat Ibiza ST
119. Seat Inca
120. Seat Toledo
121. Dacia Lodgy (Lodgy)
122. Dacia Logan MCV (II)
123. Dacia Jogger (Jogger)
124. Dacia Duster
125. Lancia Phedra
126. Lancia Voyager
127. Chrysler Voyager (Voyager)
128. Chrysler Grand Voyager
129. Chevrolet Orlando
130. Chevrolet Aveo kombi
131. Daewoo Nubira Kombi
132. Daewoo Lublin (Lublin)
133. Daewoo Lanos
134. Polonez Caro Kombi (Polonez Truck)
135. Fiat 125p
136. FSO Polonez
137. FSO Warszawa
138. Żuk (Żuk)
139. Nysa (Nysa)
140. Syrena
141. Tarpan
142. Praga V3S
143. Škoda 1202 (Škoda 1202 STW)
144. Škoda 105 Combi
145. Škoda 120 Combi
146. Škoda Octavia Combi (II)
147. Skoda Tudor
148. Wartburg 353 Tourist (Wartburg Tourist)
149. Trabant 601 Kombi (Trabant Kombi)
150. Moskwicz 412 Kombi (Moskwicz Kombi)
151. Łada 2104 (Łada Kombi; Łada Niva)
152. Łada Largus
153. Łada Priora Kombi
154. Łada Kalina Kombi
155. Łada 2102
156. Łada Wesna
157. RAF-2203 (RAF)
158. UAZ 452 (Buchanka; Buchanka)
159. UAZ Patriot
160. GAZ Gazela (Gazela)
161. GAZ Sobol (Sobol)
162. ZAZ Tavria
163. ZAZ Sens
164. ZAZ Slavuta

### D1003_01 – Wymień marki stacji paliw lub olejów silnikowych znane w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się nazwa sieci stacji paliw albo marka oleju silnikowego lub paliwa dostępna w tym regionie; nie liczą się marki samochodów ani ogólne nazwy (np. benzyna, diesel, olej).
Osnovni popis: Orlen; Shell; BP; Mobil; Castrol; Total; Lukoil; MOL; Slovnaft; Circle K; OKKO; WOG; Lotos; Avia; Benzina; Motul; Liqui Moly; Valvoline; Helix; Elf; Bardahl; Fuchs; ANWIM
Novi:
1. Aral
2. Esso
3. Texaco
4. Agip
5. Eni
6. OMV
7. Neste
8. Statoil
9. Tamoil
10. Gazprom
11. Moya
12. Amic
13. Bliska
14. Tank ONO (Tank Ono)
15. EuroOil
16. SOCAR
17. UPG
18. Ukrnafta
19. Total Quartz
20. Orlen Oil (Platinum)
21. Lotos Oil
22. Ravenol
23. Mannol
24. Gulf
25. Petronas (Petronas Syntium)
26. Havoline
27. Wolf Oil
28. Pennzoil
29. Eurol
30. Selenia
31. Q8
32. Lukoil Genesis
33. Verva (Orlen Verva)
34. Efecta

### D1004_01 – Wymień firmę pomocy drogowej, klub motoryzacyjny lub wypożyczalnię samochodów, która działa w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwa firmy lub klubu, a nie marka samochodu. Firma musi działać w co najmniej jednym z tych pięciu krajów.
Osnovni popis: Avis; Hertz; Europcar; Sixt; Budget; Falck; Europ Assistance; PZM; Allianz Assistance; ÚAMK; AČR; Magyar Autóklub; Panek; Express Rent a Car
Novi:
1. Enterprise (Enterprise Rent-A-Car)
2. National
3. Alamo
4. Thrifty
5. Dollar
6. Goldcar
7. Green Motion
8. OK Rent a Car
9. Rentalcars.com
10. Traficar
11. FreeNow (Free Now)
12. Bolt
13. Uber
14. AXA Assistance
15. Mondial Assistance
16. ADAC
17. ÖAMTC
18. Automobilklub Polski
19. Slovenský autoklub (SAK)
20. Mazowiecki Klub Motorowy
21. Interrent
22. Buchbinder
23. Sunny Cars

### D1301_01 – Wymień film lub serial szpiegowski, który jest znany w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się tytuł filmu lub serialu szpiegowskiego, także zagranicznego, który był grany lub emitowany w tych krajach. Same postacie, np. sam James Bond albo sam Agent 007, się nie liczą.
Osnovni popis: Siedemnaście mgnień wiosny; Goldfinger; Casino Royale; Szpieg, który mnie kochał; Mission: Impossible; Tożsamość Bourne'a; Most szpiegów; Kingsman: Tajne służby; Chuck; Alias; Mata Hari
Novi:
1. Skyfall
2. Spectre
3. Quantum of Solace
4. Dr No (Doktor No)
5. Pozdrowienia z Rosji (Z Rosji z miłością)
6. Operacja Piorun (Thunderball)
7. Żyje się tylko dwa razy
8. Moonraker
9. Tylko dla twoich oczu
10. Ośmiorniczka (Octopussy)
11. Zabójczy widok
12. GoldenEye
13. Jutro nie umiera nigdy
14. Świat to za mało
15. Śmierć nadejdzie jutro
16. Nie czas umierać
17. Szpieg wyszedł z zimna (Szpieg, który przyszedł z zimna)
18. Druciarz, krawiec, żołnierz, szpieg (Szpieg)
19. Homeland
20. Nikita
21. Agenci T.A.R.C.Z.Y. (Agents of S.H.I.E.L.D.)
22. Johnny English
23. Austin Powers
24. Pan i pani Smith (Mr. i Mrs. Smith)
25. Prawdziwe kłamstwa (True Lies)
26. Atomic Blonde
27. Czerwona jaskółka (Red Sparrow)
28. Salt
29. Gra szpiegów (Spy Game)
30. Stawka większa niż życie (Kapitan Kloss; Kloss)
31. Jason Bourne (Krucjata Bourne'a; Ultimatum Bourne'a)
32. Mission: Impossible - Fallout (Rogue Nation)
33. Agent XXL
34. Szpiedzy tacy jak my
35. Słoneczna Anglia
36. The Americans (Amerykanie)
37. Fargo
38. Tinker Tailor
39. 24 godziny (24)
40. Strike Back
41. Archer

### D1306_01 – Wymień zagraniczny serial z ostatnich 15 lat, dostępny na platformie streamingowej, który oglądano w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się serial zagraniczny (nie z Polski, Czech, Słowacji, Węgier ani Ukrainy), wyprodukowany od 2010 roku i dostępny na platformie streamingowej; filmy i seriale lokalne oraz seriale starsze niż 2010 rok nie liczą się.
Osnovni popis: Gra o tron; Stranger Things; Dom z papieru; Gra o przetrwanie; Korona; Żywe trupy; Sherlock; Peaky Blinders; Czarne lustro; Narcos; Bridgerton; Emily w Paryżu; Czarnobyl; Wednesday; Better Call Saul; Ozark; Wikingowie; Downton Abbey; Dark; Lupin; Ted Lasso
Novi:
1. The Witcher (Wiedźmin)
2. House of Cards
3. The Last of Us
4. The Mandalorian
5. Westworld
6. The Boys
7. Lucyfer (Lucifer)
8. Riverdale
9. 13 powodów (13 Reasons Why)
10. Élite (Elita)
11. Sex Education
12. Euforia (Euphoria)
13. Dom smoka (House of the Dragon)
14. Pierścienie Władzy
15. Sukcesja (Succession)
16. Homeland
17. Teoria wielkiego podrywu (The Big Bang Theory)
18. Brooklyn 99 (Brooklyn Nine-Nine)
19. True Detective (Detektyw)
20. Fargo
21. Mindhunter
22. Mr. Robot
23. The Expanse
24. Cobra Kai
25. Gambit królowej (The Queen's Gambit)
26. Outlander
27. Opowieść podręcznej (The Handmaid's Tale)
28. Loki
29. WandaVision
30. Daredevil
31. Jessica Jones
32. Arrow (Strzała)
33. Flash
34. Fleabag
35. After Life
36. Heartstopper
37. Narcos: Meksyk
38. Altered Carbon
39. Foundation
40. Wielkie kłamstewka (Big Little Lies)
41. Peacemaker
42. The Americans (Amerykanie)
43. Sherlock Holmes
44. Legion
45. Bates Motel
46. Hannibal
47. American Horror Story
48. Shameless
49. Suits (Szkoła prawa)
50. Dr. Stone
51. Death Note
52. Atak Tytanów (Attack on Titan)
53. Terror
54. Dzień zero
55. Slow Horses
56. Severance (Rozdzielenie)
57. Silo
58. Fallout
59. Shōgun (Shogun)
60. Baby Reindeer (Mały renifer)
61. Beef
62. Wiking

### D1501_01 – Wymień malarza, którego uczniowie poznają na lekcjach plastyki lub historii sztuki.
Granice: Liczy się każdy znany malarz dowolnej epoki i narodowości; rzeźbiarze, architekci i graficy bez malarstwa się nie liczą.
Osnovni popis: Leonardo da Vinci; Vincent van Gogh; Pablo Picasso; Claude Monet; Rembrandt van Rijn; Michał Anioł; Salvador Dalí; Gustav Klimt; Jan Matejko; Rafael Santi; Sandro Botticelli; Caravaggio; Peter Paul Rubens; Pierre-Auguste Renoir; Edvard Munch; Frida Kahlo; Francisco Goya; Albrecht Dürer; Alfons Mucha; Marc Chagall; Andy Warhol; Jan Vermeer; Wassily Kandinsky; Taras Szewczenko; Stanisław Wyspiański; Ilja Repin; Iwan Aiwazowski; Józef Chełmoński; Josef Mánes; Max Švabinský; Edouard Manet; Edgar Degas; Paul Cézanne; Henri Matisse; Paul Gauguin; Hieronim Bosch; Pieter Bruegel; Tycjan; Giotto; Canaletto; Caspar David Friedrich; Hans Holbein; Egon Schiele; Amedeo Modigliani; Jackson Pollock; Diego Velázquez; Piet Mondrian; Jan van Eyck
Novi:
1. Jacek Malczewski
2. Olga Boznańska
3. Tamara Łempicka (Tamara de Łempicka)
4. Witkacy (Stanisław Ignacy Witkiewicz)
5. Józef Mehoffer
6. Leon Wyczółkowski
7. Wojciech Kossak
8. Juliusz Kossak
9. Piotr Michałowski
10. Aleksander Gierymski
11. Maksymilian Gierymski
12. Jan Cybis
13. Wlastimil Hofman
14. Zdzisław Beksiński
15. Wojciech Fangor
16. Tadeusz Makowski
17. Henryk Siemiradzki
18. Artur Grottger
19. Jacek Yerka
20. František Kupka (Frantisek Kupka)
21. Josef Lada
22. Mikoláš Aleš
23. Jan Zrzavý
24. Jakub Schikaneder
25. Antonín Slavíček
26. Toyen
27. Jozef Hanula
28. Martin Benka
29. Ľudovít Fulla
30. Mikuláš Galanda
31. Miklós Barabás
32. Mihály Munkácsy (Munkácsy Mihály)
33. Pál Szinyei Merse (Szinyei Merse)
34. Tivadar Csontváry Kosztka (Csontváry)
35. József Rippl-Rónai
36. Mykoła Pymonenko
37. Kazimir Malewicz (Malewicz)
38. Kasimir Malewitsch
39. Katerina Biłokur (Kateryna Bilokur)
40. Marija Prymaczenko (Maria Prymachenko)
41. Ołeksandr Murasko
42. Wasyl Krychewski
43. Iwan Kramskoj
44. Wasilij Wierieszczagin
45. Wiktor Wasniecow
46. Michaił Wrubel
47. Karl Briułłow
48. Wasilij Surikow
49. Iwan Szyszkin
50. Walentin Sierow
51. Isaak Lewitan
52. Wasilij Pieronow
53. Giorgio de Chirico
54. Giorgione
55. Paolo Veronese
56. Tintoretto
57. Piero della Francesca
58. Fra Angelico
59. Masaccio
60. Andrea Mantegna
61. Parmigianino
62. Correggio
63. Michelangelo Merisi
64. Artemisia Gentileschi
65. El Greco
66. Murillo
67. Zurbarán
68. Joan Miró (Miró)
69. Juan Gris
70. Georges Braque (Braque)
71. Fernand Léger (Léger)
72. Joaquín Sorolla
73. Auguste Rodin
74. Camille Pissarro (Pissarro)
75. Alfred Sisley (Sisley)
76. Berthe Morisot
77. Mary Cassatt
78. Gustave Courbet (Courbet)
79. Eugène Delacroix (Delacroix)
80. Théodore Géricault (Géricault)
81. Jacques-Louis David (David)
82. Jean-Auguste-Dominique Ingres (Ingres)
83. Jean-François Millet (Millet)
84. Henri de Toulouse-Lautrec (Toulouse-Lautrec)
85. Georges Seurat (Seurat)
86. Paul Signac
87. Henri Rousseau (Celnik Rousseau)
88. Gustave Moreau
89. Odilon Redon
90. Egon Schiele (rysownik)
91. Oskar Kokoschka
92. Franz Marc
93. August Macke
94. Ernst Ludwig Kirchner
95. Emil Nolde
96. Paul Klee (Klee)
97. Max Ernst
98. René Magritte (Magritte)
99. Marcel Duchamp
100. Joseph Mallord William Turner (William Turner)
101. John Constable (Constable)
102. William Blake
103. Thomas Gainsborough
104. Joshua Reynolds
105. Francis Bacon
106. Lucian Freud
107. David Hockney
108. Edward Hopper
109. Georgia O'Keeffe
110. Roy Lichtenstein
111. Mark Rothko
112. Jean-Michel Basquiat (Basquiat)
113. Banksy
114. Frans Hals
115. Jan Steen
116. Jacob van Ruisdael
117. Hans Memling
118. Lucas Cranach (Cranach)
119. Matthias Grünewald
120. Albrecht Altdorfer
121. Anton Mauve
122. Johan Barthold Jongkind
123. Anders Zorn
124. Carl Larsson
125. Akseli Gallen-Kallela
126. Hilma af Klint
127. Wilhelm Leibl
128. Arnold Böcklin
129. Ferdinand Hodler
130. Angelika Kauffmann
131. Rosalba Carriera
132. Marc Rothko
133. Wojciech Weiss
134. Włodzimierz Tetmajer
135. Władysław Podkowiński
136. Tadeusz Kantor
137. Rafał Olbiński
138. Wilhelm Sasnal

### D1502_01 – Wymień rzecz, którą uczeń zwykle zabiera w torbie na lekcję wychowania fizycznego.
Granice: Liczy się wszystko, co uczeń zwykle zabiera ze sobą na wf w torbie lub worku; nie liczą się przybory szkolne ani jedzenie.
Osnovni popis: Strój gimnastyczny; Obuwie na salę; Skarpetki sportowe; Ręcznik; Butelka z wodą; Dres; Gumka do włosów; Dezodorant; Chusteczki higieniczne; Kłódka do szafki; Opaska na włosy; Szczotka do włosów; Szampon; Plaster
Novi:
1. Koszulka (T-shirt; Koszulka sportowa)
2. Spodenki (Krótkie spodenki; Szorty)
3. Legginsy (Getry)
4. Buty sportowe (Adidasy; Tenisówki)
5. Strój na basen (Kąpielówki; Kostium kąpielowy)
6. Czepek
7. Klapki
8. Czapka
9. Piłka (Własna piłka)
10. Zapasowa koszulka (Koszulka na zmianę)
11. Zapasowe skarpetki
12. Bielizna na zmianę (Czysta bielizna)
13. Woreczek na buty (Worek)
14. Kosmetyczka
15. Chusteczki nawilżane
16. Perfumy
17. Okulary sportowe
18. Opaska na nadgarstek
19. Zwolnienie z wf (Usprawiedliwienie)
20. Wiza wf
21. Napój izotoniczny (Izotonik)
22. Telefon
23. Plecak (Torba sportowa; Worek na buty)
24. Spinki do włosów (Wsuwki)
25. Buty na zmianę (Obuwie zamienne)
26. Buty halowe
27. Spodnie do kolan
28. Strój kąpielowy
29. Okularki pływackie
30. Szlafrok

### D1504_01 – Wymień zabawkowy pojazd (samochód, pociąg, samolot lub podobny), którym bawiły się dzieci w tym regionie.
Granice: Liczy się każdy zabawkowy model lub typ pojazdu: marka samochodzików, rodzaj kolejki, samolotu, helikoptera lub podobnego pojazdu. Nie liczą się prawdziwe pojazdy, gry planszowe ani zabawki, które nie są pojazdami.
Osnovni popis: Matchbox; Hot Wheels; Majorette; kolejka elektryczna; Märklin; Siku; tor wyścigowy Carrera; samolot na gumkę; helikopter zdalnie sterowany; auto na pedały; ciężarówka zabawkowa; Corgi
Novi:
1. Lego (Lego Technic; Klocki Lego)
2. Dinky Toys
3. Tomica
4. Welly
5. Maisto
6. Bburago (Burago)
7. Schuco
8. Wiking
9. Brio (Kolejka Brio)
10. Piko
11. Roco
12. Fleischmann (Fleischmann)
13. Lima
14. Tillig
15. Kolejka Tillig
16. Kolejka PIKO
17. Kolejka TT
18. Kolejka H0 (Kolejka HO)
19. Kolejka Ibertren
20. Lokomotywa parowa (Parowozik)
21. Pociąg drewniany (Drewniany pociąg)
22. Pociąg Thomas (Tomek i przyjaciele; Tomek)
23. Samochód na baterie (Samochód zdalnie sterowany)
24. Samochód na kluczyk (Autko na sprężynę; Autko nakręcane)
25. Resorak (Resoraki)
26. Samochodzik Mazda
27. Polonez resorak
28. Autko Smyk
29. Koparka (Koparka zabawkowa)
30. Traktor zabawkowy (Traktor)
31. Wóz strażacki (Zabawkowy wóz strażacki)
32. Karetka zabawkowa
33. Radiowóz zabawkowy
34. Autobus zabawkowy
35. Statek zabawkowy (Łódka zabawkowa)
36. Model samolotu (Samolot zabawkowy)
37. Helikopter zabawkowy
38. Rakieta zabawkowa
39. Pojazd Tonka (Tonka)
40. Tor Hot Wheels
41. Tor samochodowy (Tor wyścigowy)
42. Autotor (Autodrom)
43. Tor Matchbox
44. Pojazd Playmobil (Playmobil)
45. Rower trójkołowy (Rowerek; Rowerek biegowy)
46. Hulajnoga (Hulajnoga zabawkowa)
47. Wózek (Wózek dla lalek)
48. Pojazd Mega Bloks (Mega Bloks)
49. Trabant zabawkowy (Trabant)
50. Škoda zabawkowa
51. Ikarus zabawkowy (Ikarus)
52. Žuk zabawkowy
53. Autko Kaelble
54. Rakieta
55. Pociąg parowy
56. Kolejka Pikoo
57. Kolejka PIKO H0
58. Lokomotywa Tillig

### D1506_01 – Wymień zajęcia, którymi dzieci zajmowały się w czasie letnich wakacji.
Granice: Liczy się każde typowe zajęcie lub zabawa dzieci w letnie wakacje w krajach regionu; nie liczą się wakacyjne wyjazdy dorosłych ani ogólne pojęcia, np. „odpoczynek”.
Osnovni popis: Pływanie; Gra w piłkę nożną; Jazda na rowerze; Budowanie zamków z piasku; Gra w chowanego; Gra w berka; Zbieranie jagód; Zbieranie grzybów; Wspinanie się na drzewa; Gra w gumę; Puszczanie latawca; Jazda na hulajnodze; Jazda na rolkach; Gra w klasy; Obóz lub kolonie letnie; Pieczenie kiełbasek przy ognisku; Łapanie żab; Wędkowanie; Zabawa w ciuciubabkę; Kąpiel w rzece; Wizyta u dziadków na wsi
Novi:
1. Gra w kapsle (Wyścig pokoju; Kapsle)
2. Gra w kamyki (Kamyki)
3. Gra w piłkę (Piłka nożna na podwórku; Podwórkowa piłka)
4. Gra w dwa ognie (Dwa ognie)
5. Gra w zbijaka (Zbijak)
6. Gra w kółko i krzyżyk
7. Gra w szczypiorka (Palant)
8. Gra w badmintona (Badminton)
9. Gra w karty (Karty)
10. Gra w piłkę siatkową (Siatkówka)
11. Gra w kręgle
12. Gra w warcaby (Warcaby)
13. Gra w szachy (Szachy)
14. Gra w makao
15. Gra w państwa-miasta (Państwa i miasta)
16. Gra w skakankę (Skakanka)
17. Gra w zgadywanki
18. Gra w kowboje i indian (Kowboje i Indianie)
19. Gra w wojnę (Zabawa w wojnę)
20. Zabawa w sklep (Sklep)
21. Zabawa w dom (Dom)
22. Zabawa w lekarza (Lekarz)
23. Zabawa w policjantów (Złodzieje i policjanci)
24. Budowanie szałasu (Budowa szałasu; Szałas)
25. Budowanie bazy (Baza na drzewie; Domek na drzewie)
26. Zabawa w piasku (Piaskownica)
27. Rysowanie kredą (Kreda na chodniku)
28. Bańki mydlane (Puszczanie baniek)
29. Skakanie na trampolinie (Trampolina)
30. Skakanie przez skakankę
31. Huśtawka (Huśtanie się)
32. Zjeżdżalnia (Plac zabaw)
33. Karuzela
34. Chodzenie po drzewach
35. Zbieranie kasztanów (Kasztanowe ludziki)
36. Zbieranie malin (Zbieranie poziomek; Zbieranie truskawek)
37. Zbieranie kwiatów (Wianki; Plecenie wianków)
38. Zbieranie owadów (Zbieranie motyli; Łapanie motyli)
39. Łapanie świetlików
40. Nocne granie w ciuciubabkę
41. Zabawa w chowanego z latarkami (Latarki)
42. Spanie pod namiotem (Namiot)
43. Wspólne grillowanie (Grill)
44. Pływanie w rzece (Rzeka)
45. Pływanie w basenie (Basen)
46. Chodzenie na basen
47. Chodzenie na lody (Lody)
48. Jedzenie lodów
49. Jedzenie arbuza (Arbuz)
50. Oglądanie bajek (Bajki)
51. Czytanie książek (Czytanie komiksów; Lektury)
52. Granie na komputerze (Granie w gry; Granie w konsolę)
53. Wyścigi na rowerze (Wyścigi rowerowe)
54. Jazda na deskorolce (Deskorolka)
55. Jazda na koniu (Konie; Jazda konna)
56. Praca w polu (Żniwa; Pomoc przy żniwach)
57. Pomoc w ogrodzie (Pielenie; Pielenie grządek)
58. Karmienie zwierząt (Opieka nad zwierzętami)
59. Kąpiel w morzu
60. Chodzenie po górach (Wędrówki; Wycieczki w góry)
61. Wycieczki rowerowe
62. Zwiedzanie
63. Harcerstwo
64. Półkolonie (Półkolonie w mieście)
65. Rodzinne wyjazdy (Wyjazd nad morze)
66. Czytanie
67. Odwiedziny u babci (Babcia)
68. Chodzenie do kina (Kino)
69. Granie w ping-ponga (Ping-pong; Tenis stołowy)
70. Rzucanie kamieniami do wody (Kaczki; Puszczanie kaczek)
71. Granie w piłkę plażową

### D1704_01 – Wymień rodzaje miejsc i sklepów, które w dni świąteczne są zwykle zamknięte.
Granice: Liczy się rodzaj placówki lub sklepu (np. urzędy, banki), a nie konkretna firma czy marka; apteki, stacje benzynowe i restauracje, które często są otwarte, się nie liczą.
Osnovni popis: Urzędy; Banki; Poczta; Supermarkety; Hipermarkety; Centra handlowe; Sklepy spożywcze; Szkoły; Sądy; Kancelarie notarialne; Biblioteki; Przedszkola; Zakłady przemysłowe; Warsztaty samochodowe; Giełda papierów wartościowych
Novi:
1. Urzędy skarbowe (Urzędy gminy; Urzędy miast; Urząd skarbowy)
2. Sklepy odzieżowe (Sklepy z ubraniami)
3. Sklepy meblowe (Sklepy z meblami)
4. Sklepy elektroniczne (Sklepy z elektroniką)
5. Sklepy budowlane (Markety budowlane)
6. Sklepy sportowe
7. Sklepy zoologiczne
8. Kwiaciarnie (Sklepy ze kwiatami)
9. Księgarnie (Księgarnia)
10. Drogerie (Drogeria)
11. Sklepy obuwnicze (Sklepy z butami)
12. Sklepy jubilerskie (Jubilerzy)
13. Sklepy z zabawkami
14. Sklepy rtv agd
15. Sklepy ogrodnicze
16. Salony samochodowe (Komisy samochodowe)
17. Salony fryzjerskie (Fryzjerzy)
18. Salony kosmetyczne
19. Zakłady fryzjerskie
20. Kantory (Kantory wymiany walut)
21. Urzędy pracy
22. Urzędy stanu cywilnego
23. Prokuratury
24. Komisariaty
25. Uczelnie (Uniwersytety; Szkoły wyższe)
26. Szkoły podstawowe (Szkoły średnie)
27. Muzea (Muzea państwowe)
28. Teatry
29. Kina
30. Targowiska (Bazary; Targi)
31. Hurtownie (Hurtownie spożywcze)
32. Biura (Biura firm; Przedsiębiorstwa)
33. Banki spółdzielcze
34. Biura podróży
35. Agencje nieruchomości
36. Biura rachunkowe (Księgowi)
37. Kancelarie adwokackie (Kancelarie prawne)
38. Gabinety lekarskie (Przychodnie; Poradnie specjalistyczne)
39. Lecznice weterynaryjne (Gabinety weterynaryjne)
40. Place budowy (Budowy)
41. Pralnie (Pralnie chemiczne; Pralnie samoobsługowe)
42. Myjnie samochodowe (Myjnie)
43. Siłownie
44. Baseny (Pływalnie)

### D1801_01 – Podaj klub piłkarski, którego koszulki są w pasy.
Granice: Liczy się klub z dowolnego kraju, który na co dzień gra w pasiastych koszulkach (pionowe lub poziome pasy). Klub, który grał w pasach tylko sporadycznie lub w jednym sezonie, się nie liczy.
Osnovni popis: Juventus Turyn; AC Milan; Atlético Madryt; Ajax Amsterdam; Celtic Glasgow; Newcastle United; Athletic Bilbao; Sporting CP; Sunderland AFC; Southampton FC; Sheffield United; Bologna FC; Genoa CFC; Cracovia Kraków
Novi:
1. Inter Mediolan (Inter)
2. Udinese
3. Atalanta Bergamo (Atalanta)
4. Real Sociedad
5. Deportivo Alavés (Alavés)
6. Sporting Gijón
7. Brentford
8. AFC Bournemouth (Bournemouth)
9. Stoke City
10. West Bromwich Albion
11. Crvena Zvezda (Red Star Belgrad)
12. Raków Częstochowa
13. Jagiellonia Białystok (Jagiellonia)
14. Racing Club (Racing Avellaneda)
15. Estudiantes La Plata (Estudiantes)

### D1803_01 – Wymień rzecz lub element, który można zobaczyć na stadionie piłkarskim w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się stały lub ruchomy element budowli albo wyposażenia stadionu, widoczny z trybun lub z boiska. Nie liczą się ludzie, wydarzenia, nazwy klubów ani firm.
Osnovni popis: Bramka; Murawa; Trybuna; Reflektor; Tablica wyników; Telebim; Ławka rezerwowych; Szatnia; Tunel dla zawodników; Chorągiewka narożna; Siatka; Poprzeczka; Słupek; Ogrodzenie; Banda reklamowa; Dach; Zegar; Sektor; Loża VIP; Linie boiska; Bieżnia lekkoatletyczna; Kasa biletowa; Brama wejściowa
Novi:
1. Kibice
2. Flagi (Flaga; Flagi klubowe)
3. Szaliki
4. Maszty flagowe (Maszt)
5. Maskotka klubowa (Maskotka)
6. Sektor gości (Sektor kibiców gości)
7. Sektor rodzinny
8. Kotwica
9. Murawa hybrydowa (Murawa sztuczna; Sztuczna murawa)
10. Nawierzchnia
11. Linia środkowa (Linia boczna; Linia końcowa)
12. Koło środkowe (Punkt środkowy)
13. Pole karne (Pole bramkowe; Szesnastka)
14. Punkt karny (Jedenastka)
15. Łuk pola karnego
16. Pomieszczenie dla sędziów (Szatnia sędziów)
17. Strefa techniczna (Strefa trenerska)
18. Budka trenerska (Ławka trenerska)
19. Studio telewizyjne (Kabina komentatorska)
20. Loża prasowa (Sektor prasowy)
21. Stoisko z jedzeniem (Bufet; Kiosk; Stoisko z piwem)
22. Sklep klubowy (Fan shop; Sklep z pamiątkami)
23. Toalety (Toaleta)
24. Schody
25. Krzesełka (Plastikowe krzesełka; Siedzenia)
26. Wejście dla kibiców (Bramki wejściowe; Kołowrotki)
27. Turnikiety (Bramka obrotowa)
28. Kamery (Monitoring; Kamery CCTV)
29. Kamera telewizyjna
30. Skybox
31. Głośniki (Nagłośnienie)
32. Spiker (Komentator stadionowy)
33. Hymn
34. Rozgrzewka
35. Muzeum klubu (Gablota z pucharami; Gablota)
36. Mur (Mur kibiców)
37. Stadionowe oświetlenie (Maszty oświetleniowe; Jupitery)
38. Bramki przenośne (Bramki treningowe)
39. Piłki (Piłka)
40. Chorągiewki
41. Miejsca dla niepełnosprawnych (Miejsca dla osób niepełnosprawnych)
42. Parking (Parking przy stadionie)
43. Stanowisko VAR (VAR; Monitor VAR)
44. Kosz na śmieci
45. Ekran LED (LED)
46. Fosa
47. Drzwi do szatni
48. Poidło
49. Pas
50. Napisy (Logo klubu)
51. Murale (Graffiti; Mural)
52. Sprzęt do pielęgnacji murawy (Kosiarka)
53. Zraszacze (Zraszacz)
54. Podgrzewanie murawy
55. Muzeum
56. Herb klubu (Herb)

### D1902_01 – Wymień znanego sportowca lub sportsmenkę ze sportów zimowych na śniegu lub lodzie, którzy zdobyli sukcesy międzynarodowe.
Granice: Liczy się zawodnik lub zawodniczka z Czech, Polski, Słowacji, Węgier lub Ukrainy, który lub która uprawia lub uprawiał lub uprawiała sport zimowy na śniegu lub lodzie i osiągnął lub osiągnęła medal lub zwycięstwo w zawodach międzynarodowych; trenerzy i sportowcy z innych krajów się nie liczą.
Osnovni popis: Adam Małysz; Kamil Stoch; Justyna Kowalczyk; Martina Sáblíková; Petra Vlhová; Ester Ledecká; Zbigniew Bródka; Natalia Maliszewska; Dawid Kubacki; Piotr Żyła; Veronika Velez-Zuzulová; Vita Semerenko; Oleksandr Abramenko; Olena Pidhrushna; Ondřej Moravec; Lukáš Bauer
Novi:
1. Stefan Hula
2. Maciej Kot
3. Jakub Wolny
4. Andrzej Stękała
5. Katarzyna Bachleda-Curuś
6. Luiza Złotkowska
7. Konrad Niedźwiedzki
8. Monika Hojnisz-Staręga
9. Tomasz Sikora
10. Weronika Nowakowska
11. Magdalena Gwizdoń
12. Eva Samková
13. Kateřina Neumannová
14. Gabriela Koukalová
15. Michal Krčmář
16. Jakub Janda
17. Roman Koudelka
18. Veronika Vítková
19. Anastasiya Kuzmina
20. Jana Gantnerová (Janka Gantnerová)
21. Shaolin Sándor Liu
22. Shaoang Liu
23. Wita Semerenko
24. Walentyna Semerenko
25. Oksana Bajuł (Oksana Baiul)
26. Wiktor Petrenko
27. Dmytro Pidruchnyj
28. Stanisław Marusarz
29. Wojciech Fortuna
30. Helena Marusarzówna
31. Bronisław Czech

### D2006_01 – Wymień rasę kota.
Granice: Liczy się każda rasa kota, także rasy z dalekich krajów i rzadkie; nie liczą się ogólne określenia, np. kot domowy, dachowiec czy kot długowłosy.
Osnovni popis: Perski; Syjamski; Maine coon; Brytyjski krótkowłosy; Sfinks; Birmański; Ragdoll; Bengalski; Rosyjski niebieski; Scottish fold; Abisyński; Norweski leśny; Syberyjski; Himalajski; Manx; Egipski mau; Turecka angora; Ekzotyczny krótkowłosy; Kartuski; Somalijski; Cornish rex; Devon rex; Korat; Tonkijski; Bombajski; Munchkin; Balijski; Japoński bobtail; Ocicat; Turecki van; Ukraiński lewkoj; Peterbald; Donskoy; Selkirk rex; Lykoi; Savannah; Toyger; Burmilla; Nebelung; Pixie-bob; Snowshoe; Ragamuffin; Chantilly-Tiffany; Kurylski bobtail; Sokoke; Hawański; Thai; Chausie
Novi:
1. Amerykański krótkowłosy (American Shorthair)
2. Amerykański curl (American Curl)
3. Amerykański bobtail
4. Bambino
5. Święty kot birmański (Birma)
6. Brytyjski długowłosy
7. Burmese (Burmski)
8. Cymric
9. Europejski krótkowłosy
10. German rex
11. Highland fold
12. Jawajski
13. Karelski bobtail
14. Khao manee
15. Laperm
16. Mau arabski
17. Mekong bobtail
18. Minskin
19. Neva masquerade (Newski maskaradowy)
20. Orientalny (Orientalny krótkowłosy)
21. Rosyjski czarny
22. Scottish straight
23. Serengeti
24. Singapurski
25. Skookum
26. Bobtail
27. Highlander
28. Napoleon
29. Siamski

### D2103_01 – Wymień trującego grzyba, który rośnie w lesie.
Granice: Liczy się grzyb rosnący dziko w lesach regionu, który jest trujący lub śmiertelnie trujący; nie liczą się grzyby jadalne ani grzyby, które rosną wyłącznie w ogrodach lub na uprawach.
Osnovni popis: Muchomor sromotnikowy; Muchomor czerwony; Muchomor jadowity; Muchomor plamisty; Muchomor wiosenny; Gołąbek wymiotny; Szatanek; Łuseczka obrzeżona
Novi:
1. Muchomor królewski
2. Muchomor cytrynowy (Muchomor biały)
3. Muchomor szary
4. Borowik szatański (Szatan)
5. Borowik purpurowy
6. Czubajeczka ostrołuskowata (Czubajeczka ciemnotrzonowa)
7. Pieczarka żółtawa (Pieczarka karbolowa)
8. Lejkówka bielejąca (Lejkówka)
9. Strzępiak ceglasty (Strzępiak Patouillarda)
10. Zasłonak rudy (Zasłonak pomarańczowy)
11. Zasłonak górski
12. Hełmówka jadowita (Hełmówka)
13. Piestrzenica kasztanowata (Piestrzenica)
14. Czernidłak pstry
15. Tęgoskór pospolity
16. Mleczaj wełnianka
17. Gąska tygrysia
18. Bedłka ostrołuskowata
19. Zasłonak Orellanus
20. Wieruszka
21. Gołąbek zielonawy

### D2402_01 – Wymień tytuły gazet lub czasopism (drukowanych lub internetowych), które są znane w Polsce, na Słowacji, w Czechach, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwa tytułu wydawnictwa informacyjnego lub magazynu z tych krajów. Nie liczą się wydawcy, dziennikarze, programy telewizyjne, książki ani tytuły działające tylko poza regionem.
Osnovni popis: Gazeta Wyborcza; Fakt; Super Express; Rzeczpospolita; Polityka; Newsweek; Tygodnik Powszechny; Przekrój; Wprost; Lidové noviny; Mladá fronta DNES; Hospodářské noviny; Blesk; Právo; Respekt; Týden; Aktuálně.cz; Seznam Zprávy; Deník N; SME; Nový Čas; Plus jeden deň; Denník N; Trend; Pravda; Népszava; HVG; Blikk; Index; 24.hu; Magyar Nemzet; Népszabadság; Nemzeti Sport; Élet és Irodalom; Ukrainska Pravda; Kyiv Post; Dzerkalo Tyzhnia; Segodnya; Ekonomichna Pravda; Den; Kyiv Independent
Novi:
1. Gość Niedzielny
2. Do Rzeczy
3. Gazeta Polska
4. Nasz Dziennik
5. Dziennik Gazeta Prawna
6. Puls Biznesu
7. Forbes Polska
8. Przegląd Sportowy
9. Angora
10. Dziennik Polski
11. Gazeta Krakowska
12. Dziennik Zachodni
13. Głos Wielkopolski
14. Gazeta Pomorska
15. Przyjaciółka
16. Życie na Gorąco
17. Twój Styl
18. Viva!
19. Gala
20. Cosmopolitan
21. Focus
22. Wiedza i Życie
23. Auto Świat
24. Onet
25. Wirtualna Polska (WP)
26. Interia
27. Gazeta.pl
28. Business Insider Polska
29. Money.pl
30. Bankier.pl
31. Pudelek
32. iDNES (iDnes.cz)
33. Novinky.cz
34. Reflex
35. Echo24
36. Lidovky.cz
37. Květy
38. Vlasta
39. Story
40. Šport
41. Život
42. Origo
43. Telex
44. 444
45. Mandiner
46. Nők Lapja
47. Kiskegyed
48. Bors
49. Korrespondent
50. Unian
51. Obozrevatel
52. Liga.net
53. Nowoje Wremia (Novoye Vremya)
54. Krytyka
55. Tyzhden
56. Holos Ukrainy
57. Fakty

### D2403_01 – Wymień znane serie komiksowe i powieści graficzne, które są popularne w Polsce, na Słowacji, Węgrzech, w Czechach lub na Ukrainie
Granice: Liczy się tytuł serii komiksowej, powieści graficznej lub mangi; nie liczą się nazwiska autorów, pojedyncze zeszyty ani filmy i seriale na ich podstawie.
Osnovni popis: Asteriks; Tintin; Kaczor Donald; Myszka Miki; Smerfy; Garfield; Lucky Luke; Batman; Superman; Spider-Man; Fistaszki; Kajko i Kokosz; Thorgal; Tytus, Romek i A'Tomek; Mafalda; Strażnicy; Maus; Persepolis; Żywe trupy; Naruto; One Piece; Calvin i Hobbes; Gaston; Blake i Mortimer; Valerian i Laureline; Hellboy; Miasto grzechu; Čtyřlístek
Novi:
1. Spirou i Fantasio (Spirou)
2. Yoko Tsuno
3. XIII
4. Largo Winch
5. Blueberry (Porucznik Blueberry)
6. Corto Maltese
7. V jak Vendetta
8. Sandman
9. X-Men
10. Avengers (Mściciele)
11. Iron Man
12. Kapitan Ameryka
13. Thor
14. Hulk
15. Daredevil
16. Deadpool
17. Wolverine
18. Punisher
19. Fantastyczna Czwórka (Fantastic Four)
20. Doktor Strange
21. Spawn
22. Preacher
23. Saga
24. Dragon Ball
25. Czarodziejka z Księżyca (Sailor Moon)
26. Pokémon
27. Atak Tytanów (Attack on Titan)
28. Death Note
29. Fullmetal Alchemist
30. Bleach
31. Tokyo Ghoul
32. My Hero Academia
33. Demon Slayer
34. Detektyw Conan (Case Closed)
35. Yu-Gi-Oh!
36. Hunter x Hunter
37. Berserk
38. Fairy Tail
39. Sword Art Online
40. One Punch Man
41. Funky Koval
42. Kapitan Żbik
43. Jeż Jerzy
44. Mikołajek (Mały Mikołajek)
45. Tex (Tex Willer)
46. Zagor
47. Dylan Dog
48. Diabolik
49. Reksio
50. Bolek i Lolek
51. Pat i Mat
52. Rychlé šípy (Rychlé šípy)
53. Fantomas
54. Mikulášovy patálie
55. Kozioł Matołek

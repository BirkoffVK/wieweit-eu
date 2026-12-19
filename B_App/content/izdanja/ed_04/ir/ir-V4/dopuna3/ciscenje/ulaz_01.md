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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\dopuna3\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D30101_01 – Wymień miasta leżące bezpośrednio nad morzem w krajach regionu.
Granice: Liczy się miasto lub miejscowość leżąca bezpośrednio na brzegu morza (Bałtyku, Morza Czarnego lub Azowskiego). Miasta nad jeziorami, rzekami i w głębi lądu się nie liczą.
Osnovni popis: Gdańsk; Gdynia; Sopot; Hel; Władysławowo; Łeba; Ustka; Darłowo; Kołobrzeg; Świnoujście; Międzyzdroje; Krynica Morska; Odessa; Mariupol; Berdiańsk; Sewastopol; Jałta; Feodosja; Kerczt; Ałuszta; Sudak; Jewpatoria; Czarnomorsk
Novi:
1. Rewal
2. Mielno
3. Jastarnia
4. Jurata
5. Puck
6. Rewa
7. Karwia
8. Jastrzębia Góra
9. Rozewie
10. Chałupy
11. Kuźnica
12. Dźwirzyno
13. Mrzeżyno
14. Pobierowo
15. Niechorze
16. Trzęsacz
17. Dziwnów
18. Dziwnówek
19. Międzywodzie
20. Łukęcin
21. Ustronie Morskie
22. Sarbinowo
23. Jarosławiec
24. Rowy
25. Dąbki
26. Gąski
27. Unieście
28. Stegna
29. Sztutowo
30. Jantar
31. Kąty Rybackie
32. Mikoszewo
33. Mechelinki
34. Chłopy
35. Zatoka
36. Karolino-Bugaz
37. Oczaków
38. Skadowsk
39. Heniczesk
40. Kyrylivka
41. Jużne
42. Koktebel
43. Partenit
44. Simeiz
45. Gurzuf
46. Ałupka
47. Liwadia
48. Foros
49. Gaspra
50. Nowy Świat
51. Czornomorske

### D30204_01 – Wymień morze, zatokę lub cieśninę w Europie lub Azji.
Granice: Liczą się nazwy własne mórz, zatok i cieśnin leżących w Europie lub Azji. Nie liczą się jeziora, oceany, rzeki ani państwa.
Osnovni popis: Morze Śródziemne; Bałtyk; Morze Czarne; Morze Północne; Morze Adriatyckie; Morze Egejskie; Morze Azowskie; Morze Jońskie; Morze Tyrreńskie; Morze Kaspijskie; Morze Marmara; Morze Barentsa; Morze Norweskie; Morze Irlandzkie; Morze Białe; Zatoka Gdańska; Zatoka Fińska; Zatoka Perska; Zatoka Biskajska; Zatoka Odeska; Zatoka Bengalska; Zatoka Pucka; Cieśnina Gibraltarska; Bosfor; Dardanele; Cieśnina Kerczeńska; Cieśnina Ormuz; Cieśnina Messyńska; Cieśnina Duńska
Novi:
1. Morze Wschodniosyberyjskie
2. Morze Łaptiewów
3. Morze Karskie
4. Morze Czukockie
5. Morze Beringa
6. Morze Ochockie
7. Morze Japońskie
8. Morze Żółte
9. Morze Wschodniochińskie
10. Morze Południowochińskie
11. Morze Filipińskie
12. Morze Celebes
13. Morze Jawajskie
14. Morze Andamańskie
15. Morze Arabskie
16. Morze Czerwone
17. Morze Martwe
18. Morze Aralskie
19. Morze Liguryjskie
20. Morze Balearskie
21. Morze Alborańskie
22. Morze Kreteńskie
23. Morze Libijskie
24. Morze Lewantyńskie
25. Morze Wewnętrzne Seto
26. Zatoka Ryska
27. Zatoka Botnicka
28. Zatoka Adeńska
29. Zatoka Omańska
30. Zatoka Tonkińska
31. Zatoka Tajlandzka
32. Zatoka Genueńska
33. Zatoka Neapolitańska
34. Zatoka Kotorska
35. Zatoka Triesteńska
36. Zatoka Wenecka
37. Zatoka Tarancka
38. Zatoka Koryncka
39. Zatoka Sueska
40. Zatoka Akaba
41. Zatoka Szczecińska
42. Zatoka Pomorska
43. Zatoka Meklemburska
44. Zatoka Kilońska
45. Zatoka Lwa
46. Zatoka Św. Michała
47. Cieśnina Bab el-Mandeb
48. Cieśnina Malakka
49. Cieśnina Beringa
50. Cieśnina Dover
51. Cieśnina Kaletańska
52. Cieśnina Sund
53. Cieśnina Tsugaru
54. Cieśnina Koreańska
55. Cieśnina Tajwańska
56. Cieśnina Tatarska
57. Cieśnina Otranto
58. Cieśnina Bonifacio
59. Cieśnina Kattegat
60. Skagerrak
61. Kattegat
62. Sund
63. Wielki Bełt
64. Mały Bełt
65. Cieśnina Palk

### D30205_01 – Wymień nazwane pojedyncze szczyty w Alpach
Granice: Liczy się pojedynczy, nazwany szczyt w Alpach w dowolnym kraju; nie liczą się przełęcze, miasta, pasma ani same nazwy regionów.
Osnovni popis: Mont Blanc; Matterhorn; Eiger; Jungfrau; Großglockner; Zugspitze; Ortler; Monte Rosa; Triglav; Mönch; Dachstein; Watzmann; Piz Bernina; Dom; Weisshorn; Finsteraarhorn; Großvenediger; Wildspitze; Mont Viso; Gran Paradiso; Marmolada; Tre Cime di Lavaredo; Titlis; Schilthorn; Säntis; Hochkönig; Mangart; Piz Buin; Ankogel; Bietschhorn; Schreckhorn; Grand Combin; Aletschhorn; Dent Blanche; Hochalmspitze; Monte Disgrazia; Pizzo Badile; Civetta; Presanella; Adamello
Novi:
1. Piz Palü
2. Piz Kesch
3. Piz Morteratsch
4. Piz Nair
5. Piz Corvatsch
6. Piz Lagrev
7. Piz Ela
8. Lyskamm
9. Nadelhorn
10. Lenzspitze
11. Täschhorn
12. Alphubel
13. Allalinhorn
14. Rimpfischhorn
15. Strahlhorn
16. Zinalrothorn
17. Ober Gabelhorn
18. Dent d'Hérens
19. Dent du Géant
20. Aiguille Verte
21. Aiguille du Midi
22. Grandes Jorasses
23. Aiguille du Dru
24. Barre des Écrins
25. La Meije
26. Grande Casse
27. Mont Pourri
28. Punta Gnifetti
29. Punta Dufour
30. Signalkuppe
31. Monte Leone
32. Blüemlisalp
33. Gspaltenhorn
34. Wetterhorn
35. Lauteraarhorn
36. Gletscherhorn
37. Tödi
38. Glärnisch
39. Pilatus
40. Rigi
41. Niesen
42. Stockhorn
43. Hoher Kasten
44. Ofenhorn
45. Rheinwaldhorn
46. Weissmies
47. Lagginhorn
48. Fletschhorn
49. Gross Fiescherhorn
50. Hinter Fiescherhorn
51. Gross Grünhorn
52. Ebnefluh
53. Mittaghorn
54. Hochfeiler
55. Zuckerhütl
56. Similaun
57. Weißkugel
58. Hochgall
59. Zufallspitze
60. Cevedale
61. Königspitze
62. Langkofel
63. Sassolungo
64. Catinaccio
65. Schlern
66. Sciliar
67. Cima Tosa
68. Cimon della Pala
69. Antelao
70. Monte Pelmo
71. Tofana
72. Cristallo
73. Marmarole
74. Sorapiss
75. Croda da Lago
76. Hochkalter
77. Untersberg
78. Hoher Göll
79. Schneibstein
80. Großer Priel
81. Traunstein
82. Hochschwab
83. Rax
84. Schneeberg
85. Ötscher
86. Hochtor
87. Schesaplana
88. Piz Linard
89. Fluchthorn
90. Parseierspitze
91. Hochvogel
92. Nebelhorn
93. Großer Daumen
94. Mädelegabel
95. Hoher Ifen
96. Säuling
97. Herzogstand
98. Wendelstein
99. Benediktenwand
100. Karwendelspitze
101. Birkkarspitze
102. Škrlatica
103. Jalovec
104. Razor
105. Stol
106. Grintovec
107. Mangrt
108. Breithorn
109. Piz Roseg
110. Altmann

### D30206_01 – Wymień państwo Bliskiego Wschodu.
Granice: Liczy się państwo, które zwykle zalicza się do Bliskiego Wschodu; regiony, miasta i terytoria bez statusu państwa nie liczą się.
Osnovni popis: Arabia Saudyjska; Iran; Irak; Syria; Izrael; Turcja; Jordania; Liban; Katar; Zjednoczone Emiraty Arabskie; Kuwejt; Egipt; Jemen; Oman; Bahrajn
Novi:
1. Palestyna (Państwo Palestyna)
2. Autonomia Palestyńska
3. Cypr (Republika Cypru)

### D30301_01 – Wymień znaki drogowe i oznaczenia na jezdni, które kierowca widzi na drogach w Czechach, na Węgrzech, w Polsce, na Słowacji i na Ukrainie
Granice: Liczy się każdy znak drogowy lub oznaczenie na jezdni rozpoznawalne po znaczeniu lub popularnej nazwie; nie liczą się przepisy, sygnały świetlne pojazdów, sygnały dźwiękowe ani wyposażenie samochodu.
Osnovni popis: Znak STOP; Znak ustąp pierwszeństwa; Znak droga z pierwszeństwem; Znak zakaz wjazdu; Znak ograniczenie prędkości; Znak zakaz wyprzedzania; Znak koniec zakazu wyprzedzania; Znak zakaz parkowania; Znak zakaz zatrzymywania się; Znak zakaz postoju; Znak przejście dla pieszych; Znak uwaga na dzieci; Znak uwaga zwierzęta dzikie; Znak roboty drogowe; Znak objazd; Znak niebezpieczny zakręt; Znak zwężenie jezdni; Znak ruch jednokierunkowy; Znak droga bez przejazdu; Znak sygnalizacja świetlna; Znak przejazd kolejowy; Znak autostrada; Znak parking; Znak drogowskaz; Znak ograniczenie wysokości; Znak zakaz skrętu w lewo; Znak droga dla rowerów; Znak koniec wszystkich zakazów; Linia ciągła; Linia przerywana; Podwójna linia ciągła; Linia zatrzymania; Strzałki na jezdni; Żółta kratka na skrzyżowaniu; Słupki odblaskowe
Novi:
1. Znak zakaz zawracania
2. Znak zakaz skrętu w prawo
3. Znak nakaz jazdy prosto
4. Znak nakaz skrętu w prawo
5. Znak nakaz skrętu w lewo
6. Znak zakaz wjazdu samochodów ciężarowych
7. Znak zakaz wjazdu rowerów
8. Znak zakaz wjazdu motocykli
9. Znak zakaz wjazdu ciągników rolniczych
10. Znak zakaz ruchu pieszych
11. Znak ruch okrężny (Znak rondo)
12. Znak śliska jezdnia
13. Znak nierówna droga
14. Znak próg zwalniający
15. Znak niebezpieczne zakręty
16. Znak niebezpieczny zakręt w prawo
17. Znak niebezpieczny zakręt w lewo
18. Znak stromy spadek
19. Znak stromy podjazd
20. Znak oszronienie jezdni
21. Znak spadające kamienie
22. Znak boczny wiatr
23. Znak tramwaj
24. Znak skrzyżowanie równorzędne
25. Znak skrzyżowanie z drogą podporządkowaną
26. Znak szkoła
27. Znak przejazd dla rowerzystów
28. Znak ograniczenie masy
29. Znak koniec ograniczenia prędkości
30. Znak strefa ograniczonej prędkości
31. Znak strefa zamieszkania
32. Znak obszar zabudowany
33. Znak koniec obszaru zabudowanego
34. Znak droga ekspresowa
35. Znak pierwszeństwo na zwężeniu
36. Znak stacja paliw
37. Znak szpital
38. Znak hotel
39. Znak przystanek autobusowy
40. Znak przystanek tramwajowy
41. Znak pas dla autobusów
42. Znak miejsce dla niepełnosprawnych
43. Znak numer drogi europejskiej
44. Znak zakaz używania sygnałów dźwiękowych
45. Znak uwaga rowerzyści
46. Znak uwaga na pieszych
47. Znak zakaz ruchu w obu kierunkach
48. Znak koniec drogi z pierwszeństwem
49. Znak zakaz wyprzedzania przez samochody ciężarowe
50. Znak punkt poboru opłat
51. Znak pas ruchu dla rowerów
52. Znak ścieżka rowerowa
53. Znak kemping
54. Znak punkt informacji turystycznej
55. Znak wjazd na autostradę
56. Znak koniec autostrady
57. Znak ostrzeżenie o dzikich zwierzętach
58. Znak zbliżanie się do przejazdu kolejowego
59. Linie krawędziowe
60. Podwójna linia przerywana
61. Linia ciągła z przerywaną
62. Kocie oczka
63. Pas dla rowerów na jezdni
64. Strzałka kierunkowa na jezdni
65. Napis STOP na jezdni
66. Trójkąt ustąp pierwszeństwa na jezdni
67. Koperta parkingowa
68. Strefa płatnego parkowania

### D30303_01 – Podaj wykroczenie drogowe, za które kierowca może dostać mandat albo zostać zatrzymany przez policję.
Granice: Liczy się każdy błąd lub przewinienie za kierownicą w krajach regionu, za które grozi mandat lub kontrola; nie liczą się wypadki bez winy kierowcy ani przestępstwa niezwiązane z ruchem drogowym.
Osnovni popis: Przekroczenie prędkości; Jazda pod wpływem alkoholu; Przejazd na czerwonym świetle; Rozmowa przez telefon trzymany w ręku; Jazda bez pasów bezpieczeństwa; Jazda pod wpływem narkotyków; Brak prawa jazdy; Nieustąpienie pierwszeństwa; Parkowanie w miejscu zabronionym; Jazda bez ważnych badań technicznych; Brak ubezpieczenia OC; Wyprzedzanie w niedozwolonym miejscu; Jazda pod prąd; Brak fotelika dla dziecka; Jazda bez włączonych świateł; Jazda po chodniku; Brak winiety; Brak trójkąta ostrzegawczego; Wjazd w strefę zakazu wjazdu; Zbyt bliska jazda za pojazdem; Ucieczka z miejsca wypadku
Novi:
1. Brak ważnego dowodu rejestracyjnego
2. Brak dokumentów przy sobie
3. Hałaśliwy wydech
4. Jazda bez tablic rejestracyjnych
5. Zbyt ciemne szyby
6. Jazda na gumach zimowych latem
7. Zużyte opony
8. Wyłączone światła mijania
9. Niesprawne światła
10. Zły stan techniczny pojazdu
11. Nieprawidłowe przewożenie dziecka
12. Przewożenie pasażerów bez pasów
13. Przewożenie nieprawidłowo zabezpieczonego ładunku
14. Przeciążenie pojazdu
15. Jazda motocyklem bez kasku
16. Jazda rowerem po pijanemu
17. Zmiana pasa bez kierunkowskazu
18. Niezastosowanie się do znaku zakazu
19. Zawracanie w niedozwolonym miejscu
20. Cofanie na autostradzie
21. Jazda po pasie awaryjnym
22. Jazda po poboczu
23. Zatrzymanie na autostradzie
24. Nieustąpienie pieszemu na przejściu
25. Wyprzedzanie na przejściu dla pieszych
26. Wyprzedzanie na skrzyżowaniu
27. Wyprzedzanie na podwójnej ciągłej
28. Przejazd przez przejazd kolejowy przy czerwonym świetle
29. Nieudzielenie pomocy
30. Brak przeglądu
31. Przekroczenie dozwolonego czasu pracy kierowcy
32. Wjazd do strefy niskiej emisji
33. Parkowanie na miejscu dla niepełnosprawnych
34. Parkowanie na chodniku
35. Parkowanie przed bramą
36. Parkowanie na przejściu dla pieszych
37. Parkowanie w pobliżu skrzyżowania
38. Blokowanie skrzyżowania
39. Agresywna jazda
40. Jazda z wyłączonymi światłami w dzień
41. Brak apteczki
42. Nieużywanie opon zimowych
43. Prowadzenie pojazdu mimo zakazu sądowego
44. Prowadzenie bez uprawnień
45. Spowodowanie kolizji
46. Niedostosowanie prędkości do warunków
47. Przekroczenie liczby punktów karnych

### D30305_01 – Wymień czynność, którą pasażerowie często wykonują podczas jazdy autobusem, tramwajem lub metrem.
Granice: Liczy się to, co pasażer robi w pojeździe lub przy wsiadaniu i wysiadaniu. Nie liczą się rodzaje biletów, zachowania kierowcy ani czynności poza środkiem transportu.
Osnovni popis: Spanie; Rozmawianie przez telefon; Słuchanie muzyki; Czytanie; Przeglądanie telefonu; Trzymanie się poręczy; Kasowanie biletu; Ustępowanie miejsca; Naciskanie przycisku stop; Patrzenie przez okno; Przesiadanie się; Jazda na gapę; Jedzenie; Robienie zdjęć; Granie na instrumencie
Novi:
1. Rozmawianie ze znajomymi
2. Kupowanie biletu
3. Doładowanie karty miejskiej
4. Skanowanie kodu QR
5. Dawanie miejsca starszym
6. Przepychanie się do wyjścia
7. Przepuszczanie wysiadających
8. Stanie przy drzwiach
9. Pokazywanie biletu kontrolerowi
10. Sprawdzanie rozkładu jazdy
11. Sprawdzanie aplikacji z trasą
12. Oglądanie filmów na telefonie
13. Granie w gry na telefonie
14. Odrabianie lekcji
15. Malowanie się
16. Wnoszenie wózka
17. Wnoszenie roweru
18. Otwieranie okna
19. Czekanie na swój przystanek
20. Przeciskanie się przez tłum
21. Zdejmowanie plecaka
22. Przykładanie karty do czytnika
23. Ustępowanie miejsca kobiecie w ciąży
24. Picie wody
25. Zdrzemnięcie się

### D30402_01 – Podaj szczyt górski o wysokości powyżej 2000 m n.p.m. w regionie (Czechy, Polska, Słowacja, Węgry, Ukraina).
Granice: Liczy się nazwa pojedynczego szczytu o wysokości powyżej 2000 m n.p.m. na tym obszarze; pasma, przełęcze i szczyty poniżej 2000 m się nie liczą.
Osnovni popis: Gerlachovský štít; Rysy; Łomnica; Kriváň; Kieżmarski Szczyt; Howorla; Świnica; Pop Iwan; Petros; Ładowy Szczyt; Mięguszowiecki Szczyt
Novi:
1. Zadni Gerlach
2. Sławkowski Szczyt
3. Baranie Rogi
4. Wysoka
5. Lodowy Szczyt
6. Durny Szczyt
7. Mnich
8. Kozi Wierch
9. Granaty
10. Kościelec
11. Mała Wysoka
12. Płaczliwa Skała
13. Koprowy Szczyt
14. Satan
15. Hrubý štít
16. Rohacze
17. Ostry Rohacz
18. Bystra
19. Ďumbier (Dumbier)
20. Chopok
21. Cubryna
22. Czarny Mięguszowiecki Szczyt (Mięguszowiecki Szczyt Czarny)
23. Żabi Szczyt Wyżni
24. Jastrzębia Turnia
25. Zawratowa Turnia
26. Brebeneskul
27. Gutyn Tomnatyk
28. Rebra

### D30501_01 – Wymień coś, co pakujesz do walizki na wyjazd na plażę.
Granice: Liczą się przedmioty i ubrania, które zabierasz na wakacje nad morzem lub nad jeziorem; jedzenie i napoje się nie liczą.
Osnovni popis: Strój kąpielowy; Krem z filtrem; Ręcznik plażowy; Okulary przeciwsłoneczne; Klapki; Szczoteczka do zębów; Bielizna; Kapelusz; Czapka z daszkiem; Sandały; Szorty; Koszulki; Sukienka; Skarpetki; Kosmetyczka; Szampon; Dezodorant; Torba plażowa; Bluza; Ładowarka do telefonu; Powerbank; Apteczka; Balsam po opalaniu; Parasol plażowy; Okulary do pływania; Pareo; Lekka kurtka; Książka; Aparat fotograficzny; Materac dmuchany; Nadmuchiwany flaming
Novi:
1. Piłka plażowa
2. Koc plażowy
3. Mata plażowa
4. Leżak
5. Namiot plażowy
6. Wiatrochron
7. Okulary do nurkowania
8. Maska do nurkowania
9. Fajka do nurkowania
10. Płetwy
11. Rakietki plażowe
12. Frisbee
13. Zabawki do piasku
14. Wiaderko i łopatka
15. Rękawki do pływania
16. Dmuchane koło
17. Lodówka turystyczna
18. Termos
19. Spódnica plażowa
20. Tunika plażowa
21. Szlafrok kąpielowy
22. Żel pod prysznic
23. Szczotka do włosów
24. Grzebień
25. Gumki do włosów
26. Krem nawilżający
27. Środek na komary
28. Olejek do opalania
29. Piżama
30. Spodnie
31. Jeansy
32. Sweter
33. Kurtka przeciwdeszczowa
34. Buty sportowe
35. Trampki
36. Okulary korekcyjne
37. Soczewki kontaktowe
38. Płyn do soczewek
39. Dokumenty
40. Paszport
41. Portfel
42. Karta płatnicza
43. Gotówka
44. Tablet
45. Słuchawki
46. Kabel do ładowarki
47. Głośnik bluetooth
48. Maszynka do golenia
49. Pasta do zębów
50. Mydło
51. Chusteczki
52. Chusteczki nawilżane
53. Torba termiczna
54. Karty do gry

### D30803_01 – Wymień zwierzę, które żyje lub często pojawia się w przydomowym ogrodzie.
Granice: Liczy się każdy owad, pajęczak, ślimak, dżdżownica, płaz, gad lub mały ssak, który regularnie bywa w ogrodzie; nie liczą się ptaki, zwierzęta domowe ani zwierzęta hodowlane.
Osnovni popis: Dżdżownica; Biedronka; Ślimak; Pszczoła; Jeż; Kret; Żaba; Trzmiel; Mrówka; Konik polny; Pająk krzyżak; Chrabąszcz; Jaszczurka zwinka; Ropucha; Motyl bielinek
Novi:
1. Nornica
2. Mysz polna
3. Ryjówka
4. Wiewiórka
5. Wąż zaskroniec
6. Zaskroniec
7. Padalec
8. Traszka
9. Żaba trawna
10. Rzekotka drzewna
11. Ślimak winniczek
12. Ślimak nagi
13. Ślinik
14. Pomrów
15. Stonoga
16. Krocionóg
17. Pająk
18. Osa
19. Szerszeń
20. Mucha
21. Bzyg
22. Komar
23. Mszyca
24. Chrząszcz
25. Biegacz
26. Złotook
27. Gąsienica
28. Kapustnik
29. Rusałka pawik
30. Cytrynek
31. Modraszek
32. Pchełka ziemna
33. Turkuć podjadek
34. Świerszcz
35. Pasikonik
36. Świetlik świętojański
37. Robaczek świętojański
38. Kleszcz
39. Ćma

### D30804_01 – Wymień meble lub przedmioty do spania, które w sypialniach domów w naszym regionie są typowe.
Granice: Liczą się tylko meble i tekstylia, które zwykle znajdują się w sypialni (łóżka, materace, pościel, szafy, komody, zasłony). Nie liczą się przedmioty z kuchni, łazienki ani salonu.
Osnovni popis: Łóżko; Materac; Kołdra; Poduszka; Pościel; Prześcieradło; Poszewka; Koc; Narzuta; Szafa; Komoda; Szafka nocna; Toaletka; Zasłony; Dywan; Kufer; Fotel; Wieszak na ubrania; Kołyska; Łóżko wodne
Novi:
1. Łóżko piętrowe
2. Tapczan
3. Wersalka
4. Stelaż
5. Stelaż do łóżka
6. Zagłówek
7. Nakładka na materac
8. Poduszka dekoracyjna
9. Jasiek
10. Poszwa
11. Poszwa na kołdrę
12. Koc polarowy
13. Szafa wnękowa
14. Szafa przesuwna
15. Lampka nocna
16. Lampa nocna
17. Żaluzje
18. Rolety
19. Firanki
20. Zasłony zaciemniające
21. Dywanik
22. Kocyk
23. Łóżeczko

### D30901_01 – Wymień dodatek, który popularnie kładzie się na pizzę w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się tylko składnik położony na pizzy. Nazwy gotowych pizz, rodzaje ciasta i sosy się nie liczą.
Osnovni popis: Szynka; Pieczarki; Salami; Ser mozzarella; Kukurydza; Ananas; Cebula; Papryka; Oliwki; Kurczak; Boczek; Kiełbasa; Pomidory; Tuńczyk; Kebab; Pepperoni; Krewetki; Rukola; Jajko; Brokuły; Szpinak; Ser feta; Parówki; Mięso mielone; Bazylia
Novi:
1. Kabanos
2. Parmezan
3. Gorgonzola
4. Ser pleśniowy
5. Ser cheddar
6. Ser gouda
7. Ser edamski
8. Ser żółty
9. Camembert
10. Łosoś
11. Anchois
12. Owoce morza
13. Kurczak z grilla
14. Kurczak BBQ
15. Wołowina
16. Papryczki jalapeno
17. Oregano
18. Suszone pomidory
19. Zielone oliwki
20. Czarne oliwki
21. Grzyby leśne
22. Borowiki
23. Kurki
24. Boczek wędzony
25. Salami pikantne
26. Czosnek
27. Cukinia
28. Bakłażan
29. Chorizo
30. Papryczka chili (Chili)
31. Szparagi
32. Karczochy
33. Kapary
34. Tymianek
35. Rozmaryn
36. Ser kozi
37. Szynka parmeńska (Prosciutto)
38. Sardynki
39. Ricotta
40. Burrata
41. Szynka serrano
42. Ogórek kiszony

### D31002_01 – Wymień model samochodu, który już nie jest produkowany i jest znany w Polsce, Czechach, na Słowacji, Węgrzech lub na Ukrainie.
Granice: Liczy się tylko nazwa modelu, który zakończył produkcję. Nie liczą się marki, aktualne modele ani samochody spoza regionu.
Osnovni popis: Fiat 126p; Polonez; Polski Fiat 125p; Syrena; Zaporożec; Żiguli; Warszawa; Škoda 1000 MB; Škoda Favorit; Škoda 120; Moskvič 408; Tatra 603; Tatra 87; Škoda 110 R
Novi:
1. FSO Syrena
2. Żuk
3. FSO Żuk
4. Nysa
5. Daewoo Tico
6. Daewoo Lanos
7. Daewoo Matiz
8. Škoda Favorit 136
9. Škoda Felicia
10. Tatra 613
11. Trabant 601
12. Trabant
13. Wartburg
14. Wartburg 353
15. Łada
16. Łada Niva
17. Lada 2105
18. Lada Samara
19. Moskwicz
20. Moskwicz 412
21. Wołga
22. GAZ-24 Wołga
23. GAZ Wołga
24. ZAZ Tawria
25. UAZ
26. Tawria
27. Dacia 1300
28. Dacia 1310
29. Dacia
30. Jawa
31. Škoda 100
32. Škoda 105
33. Škoda 120L
34. Škoda 1202
35. Škoda Octavia I
36. Ikarus 280
37. FSC Lublin

### D31006_01 – Wymień sieć lub znany sklep z elektroniką albo sprzętem AGD w krajach regionu.
Granice: Liczy się nazwa konkretnej sieci lub znanego sklepu stacjonarnego albo internetowego z elektroniką lub AGD w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie; nie liczą się ogólne określenia (np. „sklep RTV”) ani nazwy spoza regionu.
Osnovni popis: MediaMarkt; RTV Euro AGD; Media Expert; Alza; Datart; Okay; Euronics; Electro World; x-kom; Foxtrot; Komputronik; Comfy; Allo; Citrus; MOYO; Expert; Neonet; Morele.net
Novi:
1. Saturn
2. Conrad
3. Mall.cz
4. CZC.cz
5. TSBohemia
6. Mironet
7. Planeo Elektro
8. Nay (Nay Elektrodom)
9. Avans
10. Oleole
11. Electro.pl
12. Vobis
13. Rozetka
14. Eldorado
15. Epicentr
16. Telemart
17. Stylus
18. Brain
19. Extreme Digital
20. eMAG
21. Datacomp
22. Hej.sk
23. Mall.sk
24. Datart.sk
25. Alza.hu
26. Ceneo

### D31202_01 – Wymień rodzaje koszulek, bluzek i koszul noszonych na górną część ciała.
Granice: Liczy się każdy rodzaj odzieży na tułów z rękawami lub bez, np. koszulka, bluzka, koszula, top; nie liczą się spodnie, sukienki, bluzy, swetry i kurtki.
Osnovni popis: T-shirt; Koszula; Bluzka; Koszulka polo; Top; Longsleeve; Top na ramiączkach; Tunika; Crop top; Podkoszulek; Koszula hawajska; Wyszywanka
Novi:
1. Koszula flanelowa
2. Koszula w kratę
3. Koszula jeansowa
4. Koszula wizytowa
5. Koszula z krótkim rękawem
6. Koszula z długim rękawem
7. Koszulka bez rękawów
8. Koszulka sportowa
9. Koszulka termoaktywna
10. Koszulka z nadrukiem
11. Bluzka z falbanką
12. Bluzka koszulowa
13. Bokserka
14. Bluzka bez rękawów
15. Bluzka z dekoltem w serek
16. Bluzka z dekoltem łódka
17. Bluzka wiązana
18. Body
19. Gorset
20. Top sportowy
21. Top koronkowy
22. Top z odkrytymi ramionami
23. Bluzka z odkrytymi ramionami
24. Bluzka typu hiszpanka
25. Hiszpanka
26. Koszulka typu oversize
27. Koszulka w paski
28. Bluzka folkowa
29. Bluzka ludowa
30. Koszula ludowa
31. Bluzka z baskinką
32. Bluzka z bufiastymi rękawami
33. Bluzka z wiązaniem
34. Bluzka kopertowa
35. Koszula lniana
36. Koszulka bawełniana

### D31205_01 – Wymień kamień szlachetny lub półszlachetny, z którego robi się biżuterię.
Granice: Liczy się naturalny minerał lub kamień, który szlifuje się lub poleruje do biżuterii, oraz bursztyn; nie liczą się perły, koral, metale, szkło ani sztuczne tworzywa.
Osnovni popis: Diament; Szmaragd; Rubin; Szafir; Bursztyn; Ametyst; Granat; Topaz; Opal; Turkus; Akwamaryn; Jaspis; Agat; Onyks; Kwarc; Lazuryt; Malachit; Nefryt; Cytryn; Morion; Tygrysie oko; Chalcedon; Hematyt
Novi:
1. Aleksandryt
2. Almandyn
3. Amazonit
4. Ametrin
5. Beryl
6. Chryzopraz
7. Cyrkon
8. Demantoid
9. Fluoryt
10. Gagat
11. Heliodor
12. Kamień księżycowy
13. Kamień słoneczny
14. Karneol
15. Kocie oko
16. Kwarc dymny
17. Kwarc różowy
18. Labradoryt
19. Larimar
20. Morganit
21. Obsydian
22. Oliwin
23. Opal ognisty
24. Peridot
25. Pirop
26. Prasiolit
27. Serpentyn
28. Sokole oko
29. Spinel
30. Tanzanit
31. Topaz imperialny
32. Turmalin

### D31303_01 – Wymień prezentera lub prezenterkę telewizyjną, który prowadził programy, wiadomości lub teleturnieje w telewizji w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwisko osoby, która prowadziła program telewizyjny (talk show, wiadomości, teleturniej, program rozrywkowy) w jednym z tych krajów. Nie liczą się aktorzy, którzy tylko grali w serialach, ani prezenterzy wyłącznie radiowi.
Osnovni popis: Kuba Wojewódzki; Karol Strasburger; Ewa Drzyzga; Krzysztof Ibisz; Tomasz Kammel; Marek Eben; Václav Moravec; Ivana Christová; Savik Shuster; Adela Banášová; Gábor Gundel Takács
Novi:
1. Andrij Danylko
2. Beata Tadla
3. Bogusław Wołoszański
4. Daniel Dangl
5. Danuta Holecka
6. Dmytro Komarov
7. Dorota Wellman
8. Grażyna Torbicka
9. Hanna Lis
10. Hubert Urbański
11. Jan Kraus
12. Jarosław Gugała
13. Jarosław Kuźniar
14. Kamil Durczok
15. Katarzyna Skrzynecka
16. Kinga Rusin
17. Krzysztof Materna
18. Leoš Mareš
19. Libor Bouček
20. Lucie Borhyová
21. Maciej Kurzajewski
22. Maciej Orłoś
23. Magda Mołek
24. Marcin Prokop
25. Marek Sierocki
26. Monika Olejnik
27. Piotr Kraśko
28. Szymon Hołownia
29. Szymon Majewski
30. Tereza Kostková
31. Tomasz Lis
32. Tomasz Wolny
33. Wojciech Cejrowski
34. Zuzana Roithová
35. Zygmunt Chajzer

### D31306_01 – Wymień tytuł serialu, filmu lub cyklu książkowego z gatunku fantasy albo science fiction, znany w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się konkretny tytuł serialu, filmu, cyklu książek lub świata fikcji z fantastyki lub science fiction, znany w co najmniej jednym kraju regionu; nie liczą się same gatunki, pojedyncze postacie ani gry komputerowe.
Osnovni popis: Gwiezdne wojny; Harry Potter; Władca Pierścieni; Wiedźmin; Gra o tron; Star Trek; Matrix; Obcy – ósmy pasażer; Terminator; Powrót do przyszłości; Opowieści z Narnii; Hobbit; Czarnoksiężnik z Krainy Oz; Doktor Who; Diuna; Blade Runner; Gwiezdna Brama; Solaris; Stalker
Novi:
1. Silmarillion
2. Kroniki Narnii
3. Pan Lodowego Ogrodu
4. Pieśń Lodu i Ognia
5. Koło Czasu
6. Ziemiomorze
7. Opowieści z Ziemiomorza
8. Fundacja
9. Fundacja Isaaca Asimova
10. Ja, robot
11. Autostopem przez galaktykę (Autostopem przez Galaktykę)
12. Avengers (Mścicieli)
13. Iron Man
14. Spider-Man
15. Batman
16. Superman
17. Liga Sprawiedliwości
18. Strażnicy Galaktyki
19. Thor
20. Kapitan Ameryka
21. Czarna Pantera
22. X-Men
23. Pogromcy duchów
24. Gwiezdne wrota
25. Gwiezdne Wrota: Atlantyda
26. Battlestar Galactica
27. Firefly
28. Babylon 5
29. Terminator 2
30. Mad Max
31. Robocop
32. Predator
33. Jestem legendą
34. Mroczna Wieża
35. Niekończąca się opowieść
36. Alicja w Krainie Czarów
37. Piotruś Pan
38. Percy Jackson
39. Igrzyska śmierci
40. Zmierzch
41. Eragon
42. Złoty kompas
43. Mroczne materie
44. Cykl o Pilocie Pirxie
45. Cyberiada
46. Niezwyciężony
47. Dzienniki gwiazdowe
48. Bajki robotów
49. Ijon Tichy
50. Ród smoka
51. Pierścienie Władzy
52. Stranger Things
53. Czarne Lustro
54. Interstellar
55. Incepcja
56. Avatar
57. Planeta małp
58. Park Jurajski
59. Dzień Niepodległości
60. Człowiek z Marsa
61. Marsjanin
62. Grawitacja
63. Z Archiwum X
64. Archiwum X

### D31502_01 – Wymień markę plecaków lub tornistrów szkolnych, którą znają dzieci w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się tylko nazwa marki producenta toreb lub plecaków (np. Coolpack); nie liczą się nazwy modeli, sklepów ani rodzaje toreb.
Osnovni popis: Nike; Adidas; Puma; The North Face; Eastpak; Herlitz; Coolpack; Jansport; Kipling; Samsonite; Topgal; Astra; Fjällräven; Target; Derform; Belmil
Novi:
1. Reebok
2. Under Armour
3. New Balance
4. Converse
5. Vans
6. Satch
7. Deuter
8. Ergobag
9. Scout
10. Step by Step
11. Majewski
12. St. Majewski
13. Paso
14. Patio
15. Karton P+P
16. Presco
17. Bagmaster
18. Walker
19. Jetbag
20. Jeva
21. Nikidom
22. Kite
23. Tiger Family
24. Olli

### D31505_01 – Wymień słoną przekąskę, którą jedzą uczniowie na przerwie w szkole.
Granice: Liczy się słona przekąska do jedzenia w przerwie; słodycze, kanapki i napoje się nie liczą.
Osnovni popis: Chipsy; Precelki; Paluszki słone; Orzeszki ziemne; Krakersy; Prażynki; Pestki słonecznika; Sucharki; Lupinowe ziarna
Novi:
1. Chrupki ziemniaczane
2. Frytki
3. Paluszki serowe
4. Orzechy nerkowca
5. Migdały solone
6. Pistacje
7. Nachosy
8. Popcorn solony
9. Ciastka słone
10. Chrupki serowe
11. Chipsy warzywne
12. Pestki dyni
13. Fistaszki

### D31506_01 – Wymień choroby, na które dzieci w dzieciństwie najczęściej chorowały.
Granice: Liczą się choroby i dolegliwości typowe dla dzieci; nie liczą się leki, zabiegi ani choroby typowe głównie dla dorosłych.
Osnovni popis: ospa wietrzna; świnka; angina; katar; odra; różyczka; grypa; zapalenie ucha; biegunka; krztusiec; szkarlatyna; zapalenie oskrzeli; zapalenie spojówek; opryszczka; grzybica; astma; błonica; świerzb; owsica; wszawica
Novi:
1. AZS
2. RSV
3. alergia
4. atopowe zapalenie skóry
5. borelioza
6. brodawki
7. choroba bostońska
8. choroba lokomocyjna
9. egzema
10. gorączka
11. gradówka
12. grypa żołądkowa
13. infekcje górnych dróg oddechowych
14. jęczmień
15. kaszel
16. kleszczowe zapalenie mózgu
17. kolka niemowlęca
18. krup
19. kurzajki
20. liszajec
21. liszaj
22. mięczak zakaźny
23. mononukleoza
24. paraliż dziecięcy
25. pleśniawki
26. pokrzywka
27. przeziębienie
28. próchnica zębów
29. próchnica
30. rotawirus
31. rumień zakaźny
32. trzydniówka
33. zapalenie gardła
34. zapalenie krtani
35. zapalenie płuc
36. zapalenie zatok
37. zaparcia
38. zatrucie pokarmowe
39. żółtaczka noworodkowa
40. żółtaczka

### D31604_01 – Wymień język programowania, czyli język, w którym pisze się programy komputerowe.
Granice: Liczy się nazwa języka programowania (np. Python, Java); nie liczy się framework, biblioteka, edytor ani język znaczników i stylów (np. HTML, CSS).
Osnovni popis: Python; Java; JavaScript; C; C++; C#; PHP; Ruby; Swift; Go; Rust; Kotlin; TypeScript; Pascal; Delphi; Visual Basic; Basic; Perl; Fortran; COBOL; Scala; R; Dart; Lua; Haskell; Objective-C; Prolog; Lisp; Algol; Erlang; Elixir; Julia; Clojure; Ada; Smalltalk; Brainfuck; Malbolge
Novi:
1. Assembler
2. Asembler
3. Matlab
4. Groovy
5. Bash
6. PowerShell
7. SQL
8. Scratch
9. Logo
10. Raku
11. Visual Basic .NET
12. VBA
13. ABAP
14. Zig
15. Nim
16. Crystal
17. OCaml
18. F#
19. Racket
20. Scheme
21. Common Lisp
22. Forth
23. APL
24. Modula-2
25. Oberon
26. Eiffel
27. PL/I
28. RPG
29. Rexx
30. Tcl
31. AWK
32. sed
33. Solidity
34. Mojo
35. QBasic
36. Turbo Pascal
37. Free Pascal
38. GW-BASIC
39. CoffeeScript
40. Elm
41. PureScript
42. ReScript
43. Ballerina
44. Gleam
45. Vala
46. LOLCODE
47. Befunge
48. Intercal
49. Verilog
50. VHDL
51. GDScript

### D31706_01 – Wymień ubranie lub dodatek, który ludzie noszą na sobie w chłodną lub deszczową pogodę w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się rzecz noszona na ciele (ubranie, nakrycie głowy, obuwie, rękawiczki, dodatek); parasol, torba i inne przedmioty, których się nie zakłada, się nie liczą.
Osnovni popis: płaszcz; kurtka; trencz; parka; pelerynka; szalik; czapka; kapelusz; rękawiczki; kozaki; botki; kalosze; sweter; bluza; golf; polar; kamizelka; kardigan; wiatrówka; rajstopy; nauszniki
Novi:
1. peleryna przeciwdeszczowa
2. kurtka zimowa
3. kurtka puchowa
4. puchówka
5. kożuch
6. futro
7. płaszcz zimowy
8. kurtka skórzana
9. kurtka jeansowa
10. softshell
11. ciepła czapka
12. czapka zimowa
13. czapka z pomponem
14. beret
15. kaszkiet
16. mitenki
17. wełniane skarpety
18. skarpety
19. getry
20. legginsy
21. ciepłe spodnie
22. spodnie przeciwdeszczowe
23. kombinezon zimowy
24. kombinezon przeciwdeszczowy
25. buty zimowe
26. śniegowce
27. trapery
28. sztyblety
29. buty gumowe
30. walonki
31. bluza polarowa
32. termoaktywna bielizna
33. bielizna termoaktywna
34. kalesony

### D31803_01 – Wymień przedmiot, który kibic zakłada na siebie lub zabiera ze sobą na mecz piłkarski.
Granice: Liczy się rzecz osobista, którą kibic nosi lub przynosi na mecz; nie liczą się elementy stadionu, jedzenie ani stroje piłkarzy.
Osnovni popis: szalik; koszulka; czapka; flaga; transparent; bęben; trąbka; grzechotka; rękawiczki; bluza z kapturem; kurtka klubowa; megafon; maskotka; opaska na rękę; chorągiewka; kubek; peruka w barwach klubu; parasolka w barwach klubu
Novi:
1. koszulka klubowa (Koszulka klubowa)
2. bluza klubowa
3. czapka klubowa
4. pelerynka przeciwdeszczowa
5. poncho przeciwdeszczowe
6. race
7. raca
8. wuwuzela
9. sektorówka
10. farba do twarzy

### D31804_01 – Wymień bramkarza, który bronił bramki reprezentacji Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Liczy się bramkarz, który w co najmniej jednym oficjalnym meczu tej reprezentacji (lub Czechosłowacji) stał w bramce; nie liczą się trenerzy, zawodnicy z pola ani reprezentacje młodzieżowe.
Osnovni popis: Jan Tomaszewski; Jerzy Dudek; Artur Boruc; Wojciech Szczęsny; Łukasz Fabiański; Józef Młynarczyk; Petr Čech; Gábor Király; Gyula Grosics; Oleksandr Szowkowskyj; Andrij Pjatow; Ján Mucha; Pavel Srníček; Jaroslav Drobný; Ivo Viktor
Novi:
1. Wojciech Kowalewski
2. Radosław Majdan
3. Tomasz Kuszczak
4. Przemysław Tytoń
5. Łukasz Skorupski
6. Bartłomiej Drągowski
7. Marcin Bułka
8. Kamil Grabara
9. Grzegorz Szamotulski
10. Radosław Cierzniak
11. Edward Szymkowiak
12. Piotr Mowlik
13. Jacek Kazimierski
14. Tomáš Vaclík
15. Tomáš Koubek
16. Jan Stejskal
17. Petr Kouba
18. František Plánička
19. Viliam Schrojf
20. Martin Dúbravka
21. Matúš Kozáčik
22. Dušan Kuciak
23. Marián Kelemen
24. Péter Gulácsi
25. Dénes Dibusz
26. Ádám Bogdán
27. István Géczi
28. Antal Szentmihályi
29. Péter Disztl
30. Zsolt Petry
31. Gábor Babos
32. Balázs Megyeri
33. Andrij Łunin
34. Anatolij Trubin
35. Heorhij Buszczan
36. Jurij Wirt
37. Dmytro Riznyk

### D31901_01 – Wymień państwo, które zdobyło medal na letnich igrzyskach olimpijskich.
Granice: Liczy się każde państwo (obecne lub dawne), które zdobyło przynajmniej jeden medal na letnich igrzyskach olimpijskich w dowolnej dyscyplinie. Nie liczą się miasta, pojedynczy sportowcy ani zimowe igrzyska.
Osnovni popis: Polska; Czechy; Węgry; Słowacja; Ukraina; Niemcy; Francja; Włochy; Hiszpania; Wielka Brytania; Stany Zjednoczone; Kanada; Meksyk; Brazylia; Argentyna; Chile; Kolumbia; Peru; Ekwador; Wenezuela; Urugwaj; Kuba; Jamajka; Trynidad i Tobago; Bahamy; Grenada; Dominikana; Portoryko; Panama; Kostaryka; Australia; Nowa Zelandia; Fidżi; Japonia; Chiny; Korea Południowa; Korea Północna; Tajwan; Indie; Pakistan; Iran; Turcja; Izrael; Irak; Indonezja; Tajlandia; Filipiny; Singapur; Sri Lanka; Mongolia; Kazachstan; Uzbekistan; Kirgistan; Azerbejdżan; Armenia; Gruzja; Białoruś; Rosja; Związek Radziecki; Drużyna Zjednoczona (1992); Czechosłowacja; Jugosławia; Niemiecka Republika Demokratyczna; Republika Federalna Niemiec (1949–1990); Austria; Szwajcaria; Belgia; Holandia; Dania; Szwecja; Norwegia; Finlandia; Islandia; Irlandia; Luksemburg; Grecja; Portugalia; Rumunia; Bułgaria; Chorwacja; Słowenia; Serbia; Bośnia i Hercegowina; Litwa; Łotwa; Estonia; Mołdawia; Kosowo; Algieria; Maroko; Tunezja; Egipt; Etiopia; Kenia; Uganda; Nigeria; Republika Południowej Afryki; Botswana; Bahrajn
Novi:
1. Wietnam
2. Malezja
3. Tadżykistan
4. Afganistan
5. Syria
6. Arabia Saudyjska
7. Katar
8. Zjednoczone Emiraty Arabskie
9. Kuwejt
10. Jordania
11. Hongkong
12. Zambia
13. Zimbabwe
14. Tanzania
15. Mozambik
16. Burundi
17. Ghana
18. Wybrzeże Kości Słoniowej
19. Kamerun
20. Niger
21. Gabon
22. Namibia
23. Mauritius
24. Haiti
25. Gwatemala
26. Surinam
27. Gujana
28. Saint Lucia
29. Dominika
30. Bermudy
31. Tonga
32. Cypr
33. Czarnogóra
34. Zjednoczona Drużyna Niemiec (Wspólna Drużyna Niemiec)
35. Austro-Węgry
36. Cesarstwo Rosyjskie
37. Bohemia
38. Australazja
39. Federacja Indii Zachodnich
40. Antyle Holenderskie
41. Serbia i Czarnogóra
42. Rosyjski Komitet Olimpijski
43. Niezależni Sportowcy
44. Drużyna Uchodźców

### D31903_01 – Wymień sprzęt ochronny, który sportowcy zakładają, aby uniknąć urazu.
Granice: Liczy się wyłącznie sprzęt noszony na ciele podczas uprawiania sportu, który ma chronić przed urazem; nie liczą się sprzęt treningowy ani zwykła odzież sportowa.
Osnovni popis: Kask; Ochraniacze na piszczele; Ochraniacz na zęby; Nakolanniki; Ochraniacze na łokcie; Kamizelka ratunkowa; Gogle ochronne; Rękawice bokserskie; Ochraniacz na nadgarstki; Ochraniacze na barki; Ochraniacz piersi; Muszla ochronna; Maska szermiercza
Novi:
1. Ochraniacz na stawy skokowe
2. Ochraniacze na plecy
3. Ochraniacz kręgosłupa
4. Stabilizator kolana
5. Okulary narciarskie
6. Gogle narciarskie
7. Kask narciarski
8. Kask hokejowy
9. Kask jeździecki
10. Kask wspinaczkowy
11. Kask bokserski
12. Ochraniacz na kość ogonową
13. Ochraniacz na szczękę
14. Ochraniacz na głowę
15. Ochraniacz na szyję

### D31904_01 – Wymień konkurencje lekkoatletyczne.
Granice: Liczy się każda konkurencja lekkoatletyczna: biegi na bieżni, skoki, rzuty, chód, biegi uliczne i wielobojów. Nie liczą się pływanie, kolarstwo, przełaj ani sporty drużynowe.
Osnovni popis: bieg na 100 m; bieg na 200 m; bieg na 400 m; bieg na 800 m; bieg na 1500 m; bieg na 5000 m; bieg na 10 000 m; bieg na 110 m przez płotki; bieg na 400 m przez płotki; bieg z przeszkodami na 3000 m; sztafeta 4x100 m; sztafeta 4x400 m; maraton; półmaraton; bieg uliczny na 10 km; chód sportowy; skok wzwyż; skok o tyczce; skok w dal; trójskok; pchnięcie kulą; rzut dyskiem; rzut młotem; rzut oszczepem; siedmiobój; dziesięciobój
Novi:
1. bieg na 60 m
2. bieg na 60 m przez płotki
3. bieg na 100 m przez płotki
4. bieg na 300 m
5. bieg na 600 m
6. bieg na 1000 m
7. bieg na 2000 m
8. bieg na 3000 m
9. sztafeta 4x200 m
10. sztafeta 4x800 m
11. sztafeta 4x1500 m
12. sztafeta szwedzka
13. sztafeta mieszana 4x400 m
14. bieg na 1 milę
15. bieg na milę
16. pięciobój
17. chód na 20 km
18. chód na 50 km
19. chód na 10 km
20. rzut ciężarkiem

### D31906_01 – Wymień konstruktora samochodów wyścigowych lub zespół wyścigowy, który jest znany kibicom w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się marka lub zespół, który startuje lub startował w wyścigach (Formuła 1, rajdy, wyścigi długodystansowe, serie GT); nie liczą się kierowcy, tory ani nazwy serii wyścigowych.
Osnovni popis: Ferrari; Mercedes; Red Bull; McLaren; Porsche; Audi; BMW; Williams; Renault; Toyota; Honda; Ford; Peugeot; Škoda; Subaru; Hyundai; Citroën; Alpine; Aston Martin; Alfa Romeo; Lancia; Opel; Volkswagen; Lamborghini; Mazda; Dallara; Lotus; Jaguar; Haas; Tyrrell; Ligier; Benetton
Novi:
1. Mitsubishi
2. Nissan
3. Mini
4. MG
5. Saab
6. Volvo
7. Fiat
8. Abarth
9. Seat
10. Maserati
11. Bugatti
12. Brabham
13. Cooper
14. BRM
15. Matra
16. Jordan
17. Minardi
18. Arrows
19. Lola
20. Toro Rosso
21. AlphaTauri
22. Sauber
23. Force India
24. Racing Point
25. Spyker
26. Caterham
27. Marussia
28. Manor
29. HRT
30. Virgin Racing
31. Brawn GP
32. Stewart
33. Prost
34. Zakspeed
35. Super Aguri
36. Midland
37. Auto Union
38. Bentley
39. Oreca
40. Ginetta
41. Suzuki
42. Ralliart
43. Prodrive
44. Dacia
45. Kamaz
46. Kamaz Master
47. Iveco
48. Tatra
49. Lada

### D32002_01 – Wymień rasę psa, którą w Polsce, Czechach, na Słowacji, Węgrzech i na Ukrainie często trzyma się jako psa domowego lub rodzinnego.
Granice: Liczy się każda rasa czystej krwi, którą w tych krajach często spotyka się jako psa domowego; kundle, mieszańce i rasy bardzo rzadkie się nie liczą.
Osnovni popis: Labrador retriever; Golden retriever; Owczarek niemiecki; Jamnik; Yorkshire terrier; Chihuahua; Pudel; Buldog francuski; Mops; Beagle; Dobermann; Rottweiler; Bokser; Husky syberyjski; Cocker spaniel; Maltańczyk; Shih tzu; Pekińczyk; Sznaucer; Bernardyn; Dog niemiecki; Cavalier King Charles spaniel; Bichon frise; Pinczer; Shiba inu; Chow chow
Novi:
1. Owczarek belgijski
2. Owczarek australijski
3. Owczarek szetlandzki
4. Owczarek podhalański
5. Border collie
6. Collie
7. Welsh corgi
8. Corgi
9. Berneński pies pasterski
10. Nowofundland
11. Akita inu
12. Samojed
13. Alaskan malamute
14. Wilczak czechosłowacki
15. Seter irlandzki
16. Seter angielski
17. Seter szkocki
18. Pointer
19. Wyżeł weimarski
20. Wyżeł węgierski (Vizsla)
21. Wyżeł niemiecki
22. Springer spaniel
23. Cocker amerykański
24. Cocker angielski
25. Basset
26. Gończy polski
27. Jack Russell terrier
28. Fox terrier
29. Terrier szkocki
30. West highland white terrier
31. Airedale terrier
32. Staffordshire bull terrier
33. Amstaff
34. American Staffordshire terrier
35. Bulterier
36. Buldog angielski
37. Boston terrier
38. Mastif
39. Kane corso
40. Cane corso
41. Rhodesian ridgeback
42. Owczarek kaukaski
43. Whippet
44. Greyhound
45. Pudel toy
46. Szpic miniaturowy
47. Szpic
48. Szpic niemiecki
49. Lhasa apso
50. Chin japoński
51. Bolończyk
52. Hawańczyk
53. Papillon
54. Gryfonik brukselski
55. Sznaucer olbrzymi
56. Sznaucer średni
57. Pinczer średni
58. Dalmatyńczyk
59. Bobtail
60. Puli
61. Komondor
62. Kuvasz

### D32101_01 – Wymień drzewo lub krzew, którego kwiaty wiosną są charakterystyczną ozdobą lasu, parku lub ogrodu.
Granice: Liczy się tylko drzewo lub krzew, którego kwitnienie w marcu, kwietniu lub maju jest wyraźnie widoczne. Nie liczą się zioła, kwiaty łąkowe ani krzewy kwitnące tylko latem lub jesienią.
Osnovni popis: Wiśnia; Czereśnia; Jabłoń; Grusza; Śliwa; Migdałowiec; Tarnina; Głóg; Kasztanowiec; Lilak; Forsycja; Magnolia; Leszczyna; Wierzba; Olcha; Dereń jadalny; Mahonia; Kalina
Novi:
1. Czeremcha
2. Jabłoń dzika
3. Grusza dzika
4. Brzoskwinia
5. Morela
6. Ałycza
7. Migdałek trójklapowy
8. Pigwowiec (Pigwowiec japoński)
9. Złotokap pospolity (Złotokap)
10. Mirabelka
11. Wawrzynek wilczełyko (Wilczełyko)
12. Rododendron (Różanecznik)
13. Azalia
14. Glicynia (Wisteria)
15. Kalina hordowina

### D32106_01 – Wymień dziko rosnącą jagodę, którą zbiera się w lasach, na polanach lub na torfowiskach.
Granice: Liczą się jagody rosnące dziko w lasach i na łąkach regionu. Owoce uprawiane w ogrodach (np. truskawka ogrodowa, porzeczka, uprawna malina) się nie liczą.
Osnovni popis: Jagoda czarna (borówka czarna); Poziomka (truskawka leśna); Jeżyna; Malina leśna; Borówka brusznica (czerwona borówka); Jarzębina; Czarny bez (owoc); Żurawina błotna; Dereń jadalny
Novi:
1. Borówka bagienna (Łochynia)
2. Moroszka
3. Jałowiec (Jagody jałowca)
4. Tarnina (Tarnina kolczasta)
5. Dzika róża (Owoce dzikiej róży)
6. Rokitnik (Rokitnik zwyczajny)
7. Bażyna czarna
8. Mącznica lekarska
9. Głóg (Owoce głogu)
10. Kalina koralowa (Kalina)
11. Czeremcha

### D32203_01 – Wymień fizyka lub chemika, który urodził się albo głównie pracował w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwisko naukowca związanego z jednym z tych pięciu krajów przez urodzenie lub główną pracę badawczą; nie liczą się badacze z innych krajów, nawet jeśli mieli w regionie krótki pobyt.
Osnovni popis: Maria Skłodowska-Curie; Loránd Eötvös; Albert Szent-Györgyi; John von Neumann; Ernst Mach; Jaroslav Heyrovský; Otto Wichterle; Ignacy Mościcki; Marian Smoluchowski; Theodore von Kármán; Dennis Gabor; Ányos Jedlik; Jozef Murgaš; Ignacy Łukasiewicz; Jan Czochralski; George Gamow; Ivan Puluj; Edward Teller; Leo Szilard; Aurel Stodola; Prokop Diviš; Kazimierz Funk
Novi:
1. Zygmunt Wróblewski
2. Karol Olszewski
3. Wojciech Świętosławski
4. Michał Sędziwój
5. Jan Śniadecki
6. Jędrzej Śniadecki
7. Leopold Infeld
8. Józef Rotblat
9. Aleksander Wolszczan
10. Stefan Pieńkowski
11. Czesław Białobrzeski
12. Kazimierz Fajans
13. Stanisław Mrozowski
14. Mieczysław Bekker
15. Bohuslav Brauner
16. Antonín Holý
17. Václav Dolejšek
18. František Běhounek
19. Josef Loschmidt
20. Ján Andrej Segner
21. Dionýz Ilkovič
22. Jozef Maximilián Petzval
23. Zoltán Bay
24. Kálmán Tihanyi
25. Ottó Bláthy
26. Donát Bánki
27. János Irinyi
28. György Hevesy (George de Hevesy)
29. George Olah (György Oláh)
30. Mihály Polányi (Michael Polanyi)
31. Eugene Wigner (Jenő Wigner)
32. Imre Bródy
33. Károly Simonyi
34. Pál Selényi
35. Philipp Lenard
36. Egon Orowan
37. Valentine Telegdi
38. Wacław Szybalski

### D32402_01 – Wymień gesty rąk lub ciała, którymi ludzie w Polsce, na Słowacji, w Czechach, na Węgrzech lub na Ukrainie porozumiewają się na co dzień i które mają wyraźne, powszechnie znane znaczenie.
Granice: Liczy się gest rąk lub ciała używany w codziennych rozmowach w co najmniej kilku krajach regionu, o jasnym znaczeniu (np. kiwanie głową). Nie liczą się ogólne określenia mimiki, gesty znane tylko z filmów, sportu lub z jednego kraju, ani zwykłe ruchy bez znaczenia.
Osnovni popis: kiwanie głową na tak; kręcenie głową na nie; wzruszenie ramionami; uniesiony kciuk; kciuk w dół; machanie ręką na pożegnanie; palec przyłożony do ust; kręcenie palcem przy skroni; palec wskazujący przywołujący; dłoń wyciągnięta przed siebie; gest OK z kółkiem z palców; przesunięcie palcem po gardle; rozkładanie rąk; pocieranie kciuka o palce; skrzyżowane palce; dotknięcie nosa palcem
Novi:
1. bezradne rozłożenie rąk
2. bicie brawo
3. całowanie w rękę
4. całus w rękę
5. chwytanie się za głowę
6. dmuchanie buziaka
7. drapanie się po głowie
8. dłoń do ucha
9. dłoń na sercu
10. dłoń przy uchu
11. facepalm
12. grożenie palcem
13. kiwanie palcem
14. kiwnięcie głową
15. klaskanie
16. klepnięcie po ramieniu
17. liczenie na palcach
18. machanie ręką na powitanie
19. modlitewne złożenie rąk
20. mrugnięcie okiem
21. objęcie
22. oklaski
23. piątka
24. pocałunek w policzek
25. pocieranie dłoni
26. podanie ręki
27. podniesiona ręka
28. pogrożenie palcem
29. pokazywanie liczby palcami
30. pokazywanie środkowego palca
31. poklepanie po plecach
32. poklepywanie po ramieniu
33. postukiwanie w zegarek
34. posyłanie buziaka
35. przeżegnanie się
36. przybicie piątki
37. pstrykanie palcami
38. pukanie się palcem w czoło
39. pukanie w drewno
40. pukanie w stół
41. puszczenie oka
42. robienie znaku krzyża
43. rozłożone ręce
44. ręka do góry
45. salutowanie
46. skinienie głową
47. skrzyżowane palce na szczęście
48. trzymanie kciuków za kogoś
49. ucałowanie dłoni
50. uderzenie pięścią w stół
51. ukłon
52. uniesienie brwi
53. unoszenie brwi
54. uścisk dłoni
55. wskazywanie na zegarek
56. zacieranie rąk
57. zaciśnięta pięść
58. znak V
59. znak krzyża
60. złapanie się za głowę
61. złożone dłonie
62. środkowy palec
63. żółwik

### D32403_01 – Wymień powieści, które uczniowie w szkołach w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie czytają jako lektury.
Granice: Liczą się tytuły powieści (także historycznych lub młodzieżowych), które w co najmniej jednym z tych krajów są czytane na lekcjach jako lektura obowiązkowa lub zalecana; nie liczą się nowele, opowiadania, wiersze, dramaty ani książki czytane tylko prywatnie.
Osnovni popis: Lalka; Quo vadis; Krzyżacy; Ogniem i mieczem; Nad Niemnem; Wojna i pokój; Anna Karenina; Zbrodnia i kara; Mistrz i Małgorzata; Madame Bovary; Robinson Crusoe; Ania z Zielonego Wzgórza; Babička; Chłopcy z Placu Broni; Zachar Berkut
Novi:
1. Chłopi
2. Faraon
3. Potop
4. Pan Wołodyjowski
5. W pustyni i w puszczy
6. Kamienie na szaniec
7. Przedwiośnie
8. Ziemia obiecana
9. Syzyfowe prace
10. Ferdydurke
11. Hrabia Monte Christo
12. Trzej muszkieterowie
13. Mały Książę
14. Przygody Tomka Sawyera
15. Przygody Hucka Finna
16. Oliver Twist
17. Przygody dobrego wojaka Szwejka (Szwejk)
18. Egri csillagok (Gwiazdy Egeru)
19. A kőszívű ember fiai
20. Az arany ember
21. Légy jó mindhalálig
22. Abigél
23. Tüskevár
24. Szent Péter esernyője
25. A Pál utcai fiúk
26. Tini zabutych predkiv
27. Cienie zapomnianych przodków

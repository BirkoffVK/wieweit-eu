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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0805_02 – Wymień przedmiot, który w domu wyrzuca się do śmieci lub oddaje do recyklingu w Europie Środkowej i na Ukrainie.
Granice: Tylko konkretne przedmioty, które trafiają do domowego kosza na odpady lub do pojemnika na surowce wtórne (w tym do punktów zbiórki). Nie liczą się materiały (np. plastik, szkło), pojemniki na śmieci, usługi wywozu ani odpady budowlane.
Osnovni popis: Butelka plastikowa; Puszka aluminiowa; Gazeta; Karton; Słoik szklany; Słoik po przecierze; Opakowanie po jogurcie; Zużyta bateria; Torebka foliowa; Puszka stalowa; Zakrętka plastikowa; Rolka po papierze toaletowym
Novi:
1. Słoik
2. Pudełko po pizzy
3. Worek po cemencie
4. Opakowanie po mleku
5. Karton po mleku
6. Karton po soku
7. Papier
8. Papier pakowy
9. Ulotka
10. Reklama
11. Czasopismo
12. Kubek jednorazowy
13. Kubek papierowy
14. Kubek plastikowy
15. Talerzyk jednorazowy
16. Sztućce plastikowe
17. Słomka
18. Woreczek foliowy
19. Folia
20. Folia bąbelkowa
21. Styropian
22. Tacka styropianowa
23. Opakowanie po chipsach
24. Opakowanie po makaronie
25. Opakowanie po płatkach
26. Obierki
27. Skorupki jajek
28. Fusy z kawy
29. Resztki jedzenia
30. Torebka po herbacie
31. Fusy po herbacie
32. Kości
33. Zepsuta żarówka
34. Świetlówka
35. Żarówka energooszczędna
36. Zużyte baterie
37. Akumulator
38. Telefon komórkowy
39. Kabel
40. Zepsuty sprzęt
41. Elektroodpady
42. Stary telewizor
43. Lekarstwa po terminie
44. Przeterminowane leki
45. Strzykawka
46. Chusteczki higieniczne
47. Pieluchy
48. Waciki
49. Maszynka do golenia
50. Szczoteczka do zębów
51. Gąbka do mycia
52. Worek do odkurzacza
53. Odzież
54. Stare ubrania
55. Buty
56. Zabawka
57. Opona
58. Olej jedzeniowy
59. Puszka po farbie
60. Spray
61. Dezodorant w sprayu
62. Kapsułki do kawy
63. Opakowanie po kawie
64. Nakrętka
65. Butelka po napoju
66. Karton po jajkach
67. Opakowanie po jajkach
68. Czasopisma
69. Zeszyt
70. Tektura
71. Zniczy szkło
72. Znicz
73. Opakowanie po lekach
74. Kosz
75. Rolka po ręczniku papierowym
76. Torba papierowa
77. Pudełko po butach
78. Koperta
79. Książka
80. Wkład do filtra
81. Torebka po zupie
82. Kartonik po soku
83. Tubka

### K0901_01 – Wymień potrawę lub napój, który na śniadanie je lub pije się w krajach regionu (Polska, Czechy, Słowacja, Węgry, Ukraina).
Granice: Liczy się to, co je lub pije się rano na śniadanie; nie liczy się pieczywo ani rodzaje chleba.
Osnovni popis: Kawa; Herbata; Jajecznica; Jajko na twardo; Owsianka; Twaróg; Masło; Dżem; Powidła; Szynka; Mleko; Jogurt; Kefir; Ryażanka; Sok pomarańczowy; Kakao; Płatki kukurydziane; Musli; Kasza manna; Naleśniki; Syrniki; Bryndza
Novi:
1. Kanapka
2. Kanapki z szynką
3. Kanapki z serem
4. Tost
5. Parówki
6. Jajka na miękko
7. Jajko sadzone
8. Jajecznica na boczku
9. Omlet
10. Placki ziemniaczane
11. Ser żółty
12. Ser biały
13. Twarożek
14. Wędlina
15. Kiełbasa
16. Pasztet
17. Pasztetowa
18. Pomidor
19. Ogórek
20. Papryka
21. Rzodkiewka
22. Miód
23. Nutella
24. Marmolada
25. Konfitura
26. Pasta kanapkowa
27. Pasta jajeczna
28. Serek wiejski
29. Serek topiony
30. Serek homogenizowany
31. Jogurt owocowy
32. Jogurt naturalny
33. Jogurt grecki
34. Śmietana
35. Maślanka
36. Serwatka
37. Owoce
38. Banany
39. Jabłko
40. Sok
41. Smoothie
42. Kawa z mlekiem
43. Kawa rozpuszczalna
44. Cappuccino
45. Latte
46. Espresso
47. Herbata z cytryną
48. Zielona herbata
49. Croissant
50. Bułka z masłem
51. Rogal
52. Drożdżówka
53. Pączek
54. Rogalik
55. Racuchy
56. Gofry
57. Kasza jaglana
58. Ryż na mleku
59. Płatki owsiane
60. Płatki śniadaniowe
61. Płatki czekoladowe
62. Granola
63. Chia
64. Pudding chia
65. Awokado
66. Tosty z awokado
67. Smalec
68. Kiszone ogórki
69. Śledź
70. Śledzie
71. Wędzony łosoś
72. Fasola po bretońsku
73. Kiełbaski
74. Boczek
75. Deruny
76. Bliny
77. Oladki
78. Kasza z mlekiem
79. Kasza gryczana
80. Syrniki z jagodami
81. Kompot
82. Lángos
83. Pogácsa
84. Kifli

### K0902_01 – Wymień nazwę części mięsa wołowego, wieprzowego lub drobiowego, którą kupuje się w sklepie mięsnym w krajach regionu.
Granice: Liczy się tylko nazwa konkretnej części lub kawałka mięsa (np. schab); nie liczy się zwierzę, gotowe danie ani wędlina.
Osnovni popis: Schab; Karkówka; Boczek; Golonka; Łopatka; Polędwica; Antrykot; Rostbef; Udziec; Żeberka; Mostek; Pręga; Ogon wołowy; Słonina; Karbonada; Nóżka; Udko; Pałka; Skrzydełko; Filet z piersi
Novi:
1. Szynka
2. Szynka wieprzowa
3. Rumsztyk
4. Mięso mielone
5. Karczek
6. Kark
7. Szponder
8. Goleń
9. Podgardle
10. Polędwiczka
11. Polędwiczka wieprzowa
12. Szynka wołowa
13. Stek
14. Policzki wieprzowe
15. Policzki wołowe
16. Wątroba
17. Wątróbka
18. Serce
19. Nerki
20. Płucka
21. Ozór
22. Jęzor
23. Flaki
24. Mostek wieprzowy
25. Żeberko
26. Żebra wołowe
27. Zrazowa
28. Cielęcina
29. Lędźwie
30. Schab bez kości
31. Schab z kością
32. Kotlet
33. Karczek wieprzowy
34. Skrzydło z kurczaka
35. Pierś z kurczaka
36. Podudzie
37. Udo
38. Podroby
39. Żołądki
40. Żołądek
41. Wątróbka drobiowa
42. Szyjka
43. Kark z kurczaka
44. Łopatka cielęca
45. Rolada wołowa

### K0904_01 – Wymień owoc lub warzywo, z którego w regionie robi się sok, nektar albo smoothie.
Granice: Liczy się owoc lub warzywo, z którego typowo wyciska się sok, robi nektar albo smoothie; nie liczą się marki napojów ani drinki alkoholowe.
Osnovni popis: Pomarańcza; Jabłko; Marchew; Pomidor; Burak; Truskawka; Banan; Ananas; Grejpfrut; Cytryna; Malina; Czarna porzeczka; Morela; Wiśnia; Kiwi; Żurawina; Borówka; Aronia; Rokitnik
Novi:
1. Gruszka
2. Brzoskwinia
3. Śliwka
4. Winogrono
5. Arbuz
6. Melon
7. Mango
8. Papaja
9. Granat
10. Marakuja
11. Kokos
12. Limonka
13. Mandarynka
14. Jeżyna
15. Agrest
16. Porzeczka
17. Czerwona porzeczka
18. Czereśnia
19. Czarny bez
20. Dzika róża
21. Rzodkiewka
22. Seler
23. Seler naciowy
24. Szpinak
25. Jarmuż
26. Ogórek
27. Dynia
28. Kapusta
29. Kapusta kiszona
30. Kalafior
31. Papryka
32. Rabarbar
33. Pigwa
34. Pigwowiec
35. Czarna jagoda
36. Jagoda
37. Poziomka
38. Jagoda goji
39. Burak ćwikłowy
40. Pietruszka
41. Imbir
42. Kurkuma
43. Aloes
44. Brzoskwinie
45. Nektarynka
46. Morwa
47. Kukurydza
48. Sok grejpfrutowy
49. Sok z czarnej porzeczki
50. Sok z aronii
51. Sok z rokitnika
52. Sok multiwitamina
53. Sok owocowy
54. Sok warzywny
55. Smoothie zielone
56. Gruszka williams

### K0905_01 – Wymień markę napoju bezalkoholowego, który można kupić lub zamówić w Europie Środkowej i na Ukrainie.
Granice: Liczy się tylko nazwa marki napoju bezalkoholowego (np. gazowany napój, sok, woda, napój energetyczny lub napój herbaciany). Nie liczą się piwo, wino, kawa ani ogólne nazwy typu „cola” czy „sok”.
Osnovni popis: Coca-Cola; Pepsi; Fanta; Sprite; Red Bull; Schweppes; Lipton Ice Tea; Tymbark; Kubuś; Kofola; Mirinda; Oshee; Nestea; Mattoni; Borjomi; Hoop Cola; Żywiec Zdrój; Kinley; Tiger; Sandora; Morshynska; Nałęczowianka; Cisowianka; Fuzetea; Rich
Novi:
1. 7UP
2. Mountain Dew
3. Dr Pepper
4. Pepsi Max
5. Coca-Cola Zero
6. Nestea Ice Tea
7. Cappy
8. Hortex
9. Fortuna
10. Bobo Frut
11. Maaza
12. Caprio
13. Jupi
14. Prigat
15. Rauch
16. Happy Day
17. Granini
18. Pfanner
19. Dobry
20. Jupík
21. Top Topic
22. Römerquelle
23. Vincentka
24. Poděbradka
25. Korunní
26. Evian
27. Volvic
28. Vittel
29. Vlasta
30. Aqua Minerale
31. Muszynianka
32. Staropolanka
33. Kryniczanka
34. Jurajska
35. Mazowszanka
36. Borsec
37. Truskawiecka
38. Luzhanska
39. Svalyava
40. Nabeglavi
41. Monster
42. Burn
43. Tiger Energy
44. Rockstar
45. Kinley Tonic
46. Orangina
47. Sinalco
48. Almdudler
49. Obolon
50. Chernigivske
51. Kvas
52. Kvass
53. Bonaqua

### K0906_01 – Wymień gumę do żucia, lizaka albo cukierka twardego lub żelkowego, który kupi się w co najmniej dwóch krajach regionu (Polska, Czechy, Słowacja, Węgry, Ukraina).
Granice: Tylko słodycze bez czekolady; nie liczą się batoniki i tabliczki czekolady.
Osnovni popis: Chupa Chups; Haribo; Mentos; Orbit; Wrigley's Extra; Skittles; Tic Tac; Werther's Original; Fruittella; Mamba; Trolli; Hubba Bubba; Pez
Novi:
1. Fisherman's Friend
2. Halls
3. Ricola
4. Lizaki
5. Michałki
6. Haribo Złote Misie
7. Haribo Goldbären
8. Haribo Maoam
9. Maoam
10. Tic Tac Mint
11. Skittles Fruits
12. Starburst
13. Airheads
14. Airwaves
15. Mentos Pure Fresh
16. Stimorol
17. Trident
18. Dirol
19. Hubba Bubba Bubble Tape
20. Fruit-tella
21. Katjes
22. Jelly Belly
23. Jellybeans
24. Bonbony
25. Cukierki
26. Cukierki Michałki
27. Trolli Glotzer
28. Nimm2
29. Werther's Echte
30. Smint
31. Sugus

### K1001_01 – Wymień rzecz, którą kierowcy zwykle trzymają w schowku w desce rozdzielczej samochodu.
Granice: Tylko przedmioty fizyczne (także dokumenty jako przedmioty), nie szczegóły prawne dokumentów; liczą się rzeczy typowe dla schowka, nie bagażnik ani silnik.
Osnovni popis: dowód rejestracyjny; mapa; chusteczki; polisa OC; ładowarka; okulary przeciwsłoneczne; długopis; latarka; kluczyk zapasowy; rękawiczki; pilot od bramy; smoczek
Novi:
1. instrukcja obsługi
2. książeczka serwisowa
3. dowód ubezpieczenia
4. dokumenty samochodu
5. karta pojazdu
6. prawo jazdy
7. ubezpieczenie
8. płyty CD
9. płyta
10. parasolka
11. żel antybakteryjny
12. atlas
13. zeszyt
14. telefon
15. kable USB
16. słuchawki
17. radio
18. bilet parkingowy
19. karta parkingowa
20. tarcza parkingowa
21. karta paliwowa
22. karta Viatoll
23. winiety
24. winieta
25. paragon z tankowania
26. rachunki
27. karty płatnicze
28. gotówka
29. drobne
30. monety
31. woda
32. cukierki
33. miętówki
34. gumy do żucia
35. guma do żucia
36. apteczka
37. tabletki
38. leki
39. krople do oczu
40. czyścik
41. ściereczka
42. ściereczka do szyb
43. pocztówka
44. szczoteczka
45. perfumy
46. dezodorant
47. kosmetyki
48. szminka
49. grzebień
50. lusterko
51. nożyk
52. scyzoryk
53. śrubokręt
54. zapalniczka
55. zapałki
56. papierosy
57. bateria
58. smycz
59. zabawka
60. miś
61. karta kredytowa
62. zdjęcia
63. dowód osobisty
64. paszport
65. dokumenty
66. kopia dowodu
67. karta zielona
68. rachunki za paliwo

### K1001_02 – Wymień akcesorium, które w sklepach w Europie Środkowej i na Ukrainie kupuje się, by wyposażyć lub dodatkowo urządzić wnętrze samochodu.
Granice: Tylko przedmioty montowane lub dokładane we wnętrzu samochodu; nie części zamienne do silnika ani rzeczy na zewnątrz auta.
Osnovni popis: pokrowce na fotele; dywaniki; uchwyt na telefon; ładowarka samochodowa; gaśnica; apteczka; organizer; osłona przeciwsłoneczna; poduszka lędźwiowa; wideorejestrator; odświeżacz powietrza; nakładka na kierownicę; odkurzacz samochodowy; roletki boczne; lodówka samochodowa
Novi:
1. mata do bagażnika
2. siatka na bagażnik
3. kosz do bagażnika
4. siatka dzielona
5. fotelik dziecięcy
6. pas bezpieczeństwa
7. nakładka na pas
8. lusterko dla dziecka
9. lusterko wsteczne
10. lusterko panoramiczne
11. zasłonka
12. zasłonki
13. nawigacja GPS
14. nawigacja
15. radio samochodowe
16. głośniki samochodowe
17. subwoofer
18. wzmacniacz
19. zestaw głośnomówiący
20. transmiter FM
21. uchwyt na kubek
22. uchwyt na kubki
23. uchwyt magnetyczny
24. uchwyt na tablet
25. uchwyt na napoje
26. wieszak na zagłówek
27. wieszak na ubrania
28. organizer na fotel
29. organizer na zagłówek
30. tacka na fotel
31. stolik
32. poduszka na szyję
33. koc samochodowy
34. koc
35. podgrzewane siedzenia
36. nakładka grzewcza
37. podgrzewacz
38. oświetlenie LED
39. oświetlenie wnętrza
40. listwy LED
41. ozdoby
42. zawieszka
43. zawieszka zapachowa
44. choinka zapachowa
45. zapach samochodowy
46. pochłaniacz zapachów
47. pojemnik na śmieci
48. kosz na śmieci
49. pokrowiec na dźwignię
50. gałka zmiany biegów
51. nakładki na pedały
52. nakładki na pedały aluminiowe
53. dywaniki gumowe
54. dywaniki welurowe
55. folia na szyby
56. folia przyciemniająca
57. osłona na deskę rozdzielczą
58. mata antypoślizgowa
59. mata na deskę
60. kamera cofania
61. czujniki parkowania
62. czujnik parkowania
63. alarm
64. ładowarka indukcyjna
65. rozdzielacz gniazda zapalniczki
66. rozgałęźnik zapalniczki
67. gniazdo USB
68. adapter USB
69. kamerka
70. trójkąt ostrzegawczy
71. nawilżacz powietrza
72. jonizator
73. parasol
74. pokrowiec na zagłówek
75. organizer na drzwi

### K1002_01 – Wymień model małego miejskiego samochodu, znany w Europie Środkowej i na Ukrainie
Granice: Tylko modele kompaktowe (segment A/B); jeden model na odpowiedź; nie marki i nie nazwy wersji wyposażenia
Osnovni popis: Fiat Panda; Škoda Citigo; Volkswagen up!; Renault Twingo; Smart Fortwo; Toyota Aygo; Kia Picanto; Hyundai i10; Ford Ka; Peugeot 107; Citroën C1; Daewoo Matiz; ZAZ Sens; Fiat 500; Seat Mii; Suzuki Alto
Novi:
1. Fiat 126p
2. Fiat Uno
3. Fiat Punto
4. Škoda Fabia
5. Škoda Favorit
6. Škoda Felicia
7. Škoda Rapid
8. Volkswagen Lupo
9. Volkswagen Polo
10. Opel Corsa
11. Opel Agila
12. Opel Adam
13. Ford Fiesta
14. Renault Clio
15. Peugeot 106
16. Peugeot 206
17. Peugeot 208
18. Citroën C2
19. Citroën C3
20. Citroën Saxo
21. Citroën AX
22. Daewoo Tico
23. Daewoo Lanos
24. Chevrolet Spark
25. Chevrolet Aveo
26. Suzuki Swift
27. Suzuki Splash
28. Suzuki Ignis
29. Suzuki Wagon R
30. Toyota Yaris
31. Toyota iQ
32. Mazda 2
33. Honda Jazz
34. Hyundai Getz
35. Hyundai i20
36. Hyundai Atos
37. Kia Rio
38. Nissan Micra
39. Mitsubishi Colt
40. Mitsubishi Space Star
41. Dacia Sandero
42. Dacia Logan
43. Lada Kalina
44. Lada Samara
45. ZAZ 1102 Tavria
46. ZAZ Zaporożec
47. ZAZ 965
48. ZAZ 968
49. ZAZ Lanos
50. Syrena
51. Polski Fiat 126p
52. Maluch
53. Smart Forfour
54. Seat Ibiza
55. Seat Arosa
56. Mini Cooper
57. Mini One
58. Volkswagen Fox
59. Alfa Romeo MiTo
60. Lancia Ypsilon
61. Daihatsu Cuore
62. Daihatsu Charade
63. Peugeot 108
64. Opel Karl
65. Opel Viva
66. Fiat Seicento (Seicento)

### K1003_01 – Wymień części silnika samochodowego.
Granice: Części wewnątrz silnika lub bezpośrednio na nim; nie części nadwozia, nie płyny i nie elementy skrzyni biegów.
Osnovni popis: Tłok; Świeca zapłonowa; Zawór; Wał korbowy; Głowica; Blok silnika; Pasek rozrządu; Turbosprężarka; Wtryskiwacz; Alternator; Rozrusznik; Cylinder; Korbowód; Wał rozrządu; Miska olejowa; Kolektor wydechowy; Gaźnik; Koło zamachowe; Pompa wody; Uszczelka pod głowicę; Pasek wielorowkowy; Kolektor dolotowy; Pompa oleju; Popychacz; Pierścień tłokowy
Novi:
1. Tulejka cylindrowa (Tuleja cylindrowa)
2. Zawór dolotowy
3. Sprężyna zaworowa
4. Dźwignia zaworowa
5. Koło pasowe
6. Napinacz paska rozrządu
7. Rolka napinająca
8. Łańcuch rozrządu
9. Koło zębate rozrządu
10. Pokrywa zaworów
11. Uszczelka pokrywy zaworów
12. Czujnik położenia wału
13. Cewka zapłonowa
14. Przewody zapłonowe
15. Aparat zapłonowy
16. Rozdzielacz zapłonu
17. Wtrysk
18. Listwa wtryskowa
19. Pompa wtryskowa
20. Pompa wysokiego ciśnienia
21. Pompa paliwa
22. Filtr oleju
23. Chłodnica oleju
24. Termostat
25. Przepustnica
26. Przepływomierz
27. Sonda lambda
28. Zawór EGR
29. Filtr cząstek stałych (DPF)
30. Katalizator
31. Intercooler
32. Koło dwumasowe
33. Dwumasowe koło zamachowe
34. Panewki
35. Panewka
36. Tłoczysko
37. Sworzeń tłokowy
38. Smok oleju
39. Miska oleju
40. Odma
41. Odmy
42. Wtryskiwacz pompowy
43. Świeca żarowa
44. Komora spalania
45. Łożysko wału
46. Pokrywa silnika
47. Poduszka silnika
48. Przewód dolotowy
49. Tłumik drgań
50. Obudowa termostatu
51. Czujnik temperatury
52. Czujnik ciśnienia oleju
53. Zawór odmy
54. Mechanizm korbowy
55. Korek wlewu oleju
56. Miernik oleju
57. Zawór sterujący
58. Sprężarka
59. Kompresor klimatyzacji
60. Pompa podciśnienia
61. Pompa wspomagania

### K1003_02 – Wymień części samochodowe, które się zużywają i trzeba je wymieniać.
Granice: Części o ograniczonej trwałości, wymieniane podczas eksploatacji; nie płyny (olej, płyn chłodniczy, płyn hamulcowy) i nie opony.
Osnovni popis: Klocki hamulcowe; Amortyzator; Filtr powietrza; Filtr oleju; Filtr paliwa; Filtr kabinowy; Wycieraczki; Akumulator; Żarówka; Sprzęgło; Tarcze hamulcowe; Szczęki hamulcowe; Pasek rozrządu; Pasek wielorowkowy; Tłumik; Łożysko koła; Przegub; Wahacz; Końcówka drążka kierowniczego; Sprężyna; Tuleja wahacza; Łącznik stabilizatora; Pompa paliwa
Novi:
1. Piórka wycieraczek (Piórko wycieraczki)
2. Odbój amortyzatora
3. Górne mocowanie amortyzatora (Poduszka amortyzatora)
4. Łożysko amortyzatora
5. Sworzeń wahacza
6. Sworzeń kulowy
7. Drążek stabilizatora
8. Półoś
9. Osłona przegubu
10. Łożysko oporowe
11. Koło dwumasowe
12. Linka sprzęgła
13. Linka hamulcowa
14. Przewód hamulcowy
15. Zacisk hamulcowy
16. Pompa hamulcowa
17. Cylinderek hamulcowy
18. Świeca zapłonowa
19. Świeca żarowa
20. Cewka zapłonowa
21. Przewody zapłonowe
22. Sonda lambda
23. Katalizator
24. Filtr DPF
25. Rozrusznik
26. Alternator
27. Pompa wody
28. Termostat
29. Chłodnica
30. Rolka rozrządu
31. Napinacz paska
32. Zestaw rozrządu
33. Łańcuch rozrządu
34. Poduszka silnika
35. Poduszka skrzyni biegów
36. Bezpiecznik
37. Przekaźnik
38. Wąż chłodnicy
39. Rura wydechowa
40. Tłumik końcowy
41. Czujnik ABS
42. Gumy stabilizatora
43. Tuleje stabilizatora
44. Piasta koła

### K1004_01 – Wymień przedmiot, który ludzie często trzymają w bagażniku samochodu.
Granice: Liczy się rzecz leżąca zwykle w bagażniku; nie liczą się części samochodu ani wyposażenie awaryjne (trójkąt, apteczka, gaśnica, koło zapasowe, kable rozruchowe).
Osnovni popis: Wózek dziecięcy; Walizka; Plecak; Zakupy; Parasol; Koc; Zabawki; Torba sportowa; Kalosze; Śpiwór; Namiot; Krzesło turystyczne; Transporter dla psa; Skrzynka piwa; Rower składany
Novi:
1. Torba na zakupy
2. Siatka z zakupami
3. Skrzynka z narzędziami
4. Kanister
5. Skrobaczka do szyb
6. Szczotka do śniegu
7. Łopata
8. Linka holownicza
9. Ręcznik
10. Torba termiczna
11. Lodówka turystyczna
12. Termos
13. Zgrzewka wody
14. Rower
15. Hulajnoga
16. Narty
17. Sanki
18. Piłka
19. Wędka
20. Stolik turystyczny
21. Karimata
22. Materac dmuchany
23. Pompka do roweru
24. Parasol plażowy
25. Wózek spacerowy
26. Fotelik dziecięcy
27. Poduszka
28. Plecak turystyczny
29. Grill turystyczny
30. Kuchenka turystyczna
31. Łańcuchy śniegowe
32. Ubrania na zmianę
33. Buty na zmianę
34. Zimowe opony
35. Kurtka przeciwdeszczowa
36. Wiadro
37. Szmata
38. Rękawiczki robocze
39. Płyn do spryskiwaczy
40. Olej silnikowy
41. Gry planszowe
42. Skrzynka z owocami
43. Worek z ziemniakami
44. Doniczki
45. Rośliny
46. Rzeczy dziecka
47. Pieluchy
48. Piłka nożna
49. Kije golfowe
50. Sprzęt wędkarski
51. Torba z ubraniami

### K1004_02 – Wymień narzędzie, które często znajdziemy w domowym garażu lub warsztacie.
Granice: Liczy się ręczne narzędzie lub elektronarzędzie; nie liczą się części samochodowe, materiały (farba, kleje, śruby) ani meble.
Osnovni popis: Młotek; Śrubokręt; Wiertarka; Miara zwijana; Szlifierka kątowa; Piła ręczna; Kombinerki; Klucz nastawny; Poziomica; Piła tarczowa; Wyrzynarka; Imadło; Dłuto; Pilnik; Lutownica; Pistolet do kleju; Zszywacz; Odkurzacz warsztatowy; Strugarka ręczna; Kątownik; Gwintownik; Zacisk stolarski
Novi:
1. Frezarka
2. Heblarka
3. Strugarka elektryczna
4. Szlifierka taśmowa
5. Szlifierka oscylacyjna
6. Szlifierka stołowa
7. Wkrętarka
8. Wkrętarka akumulatorowa
9. Młotowiertarka
10. Młot udarowy
11. Kombinerki nastawne
12. Szczypce
13. Szczypce tnące
14. Obcęgi
15. Nożyce do blachy
16. Nożyk do tapet
17. Nóż traserski
18. Klucz płaski
19. Klucz oczkowy
20. Klucz nasadowy
21. Klucz imbusowy
22. Klucz torx
23. Klucz dynamometryczny
24. Zestaw kluczy
25. Grzechotka
26. Rašpla (Raszpla)
27. Przecinak
28. Punktak
29. Młotek gumowy
30. Młotek ślusarski
31. Młotek stolarski
32. Topór
33. Łom
34. Piła do metalu
35. Piła łukowa
36. Brzeszczot
37. Piła szablasta
38. Piła stołowa
39. Piła ukośnica
40. Ukośnica
41. Pilarka łańcuchowa
42. Pilarka
43. Zszywacz tapicerski
44. Nitownica
45. Spawarka
46. Spawarka inwerterowa
47. Opalarka
48. Pistolet do silikonu
49. Pistolet do pianki
50. Pistolet lakierniczy
51. Kompresor
52. Sprężarka powietrza
53. Podnośnik
54. Lewarek
55. Podnośnik hydrauliczny
56. Przedłużacz
57. Stół warsztatowy
58. Stół roboczy
59. Imadło stolarskie
60. Ścisk
61. Świder
62. Wiertło
63. Zestaw wierteł
64. Otwornica
65. Frez
66. Gwintownica
67. Ściągacz
68. Ściągacz do łożysk
69. Miernik
70. Multimetr
71. Suwmiarka
72. Mikrometr
73. Kątomierz
74. Liniał
75. Przymiar
76. Przymiar zwijany
77. Poziomnica
78. Szpachelka
79. Szpachla
80. Packa
81. Wałek
82. Pędzel
83. Cążki
84. Cążki boczne
85. Szczypce do zdejmowania izolacji
86. Zaciskarka
87. Tester napięcia
88. Próbnik napięcia
89. Polerka
90. Wiertarka stołowa
91. Wiertarka akumulatorowa
92. Wkrętak krzyżakowy
93. Wkrętak płaski
94. Bity
95. Zestaw bitów
96. Ostrzałka
97. Osełka
98. Kowadło
99. Przecinarka
100. Tarczówka

### K1005_02 – Podaj urządzenia, które w domu ładuje się lub zasila przez USB.
Granice: Liczy się urządzenie w gospodarstwie domowym, które jest ładowane lub zasilane przez złącze USB. Nie liczą się same złącza USB, kable ani ładowarki sieciowe.
Osnovni popis: Smartfon; Tablet; Powerbank; Słuchawki bezprzewodowe; Głośnik Bluetooth; Smartwatch; Opaska fitness; Czytnik e-booków; Mysz bezprzewodowa; Klawiatura bezprzewodowa; Pad do konsoli; Latarka akumulatorowa; Lampka LED na USB; Szczoteczka elektryczna; Golarka akumulatorowa; Aparat fotograficzny; Kamera sportowa; Konsola przenośna; Niania elektroniczna; Wentylator USB; Ręczny odkurzacz; Ramka do zdjęć cyfrowa; Podgrzewacz do kubka; Mini lodówka USB
Novi:
1. Słuchawki (Słuchawki douszne; Słuchawki nauszne)
2. Odtwarzacz MP3
3. Zegarek sportowy
4. Pulsometr
5. Termometr elektroniczny
6. Lampka nocna
7. Lampka biurkowa
8. Lampka do czytania
9. Latarka
10. Taśma LED
11. Mini wentylator (Wentylator)
12. Nawilżacz powietrza
13. Ogrzewacz do rąk
14. Irygator
15. Depilator
16. Maszynka do golenia
17. Maszynka do włosów
18. Trymer
19. Dyktafon
20. Radio przenośne
21. Mini projektor
22. Kamera internetowa
23. Wideorejestrator
24. Dron
25. Okulary VR
26. Pendrive
27. Dysk zewnętrzny
28. Drukarka przenośna
29. Mikrofon USB
30. Głośnik przenośny
31. Głośniki komputerowe
32. Hub USB
33. Modem USB
34. Laptop
35. Monitor przenośny
36. Lampa do paznokci
37. Konsola do gier
38. Joystick
39. Kierownica do gier
40. Kubek podgrzewany
41. Elektroniczny notatnik
42. Zabawka elektroniczna
43. Termometr bezdotykowy
44. Ładowarka bezprzewodowa
45. Elektroniczny papieros
46. E-papieros
47. Rower elektryczny
48. Hulajnoga elektryczna
49. Tablet graficzny
50. Czytnik kart
51. Mysz do laptopa
52. Pióro cyfrowe
53. Kamera cofania
54. Elektryczny grzejnik USB
55. Mata grzewcza
56. Nawigacja GPS
57. Dziecięca zabawka interaktywna

### K1006_01 – Wymień urządzenie elektryczne, które typowo stoi w salonie lub pokoju dziennym.
Granice: Liczy się sprzęt RTV, audio i inne urządzenia elektryczne typowe dla salonu w Polsce, Czechach, na Słowacji, Węgrzech lub na Ukrainie; nie liczą się meble, lampy ani urządzenia kuchenne i do pielęgnacji.
Osnovni popis: Telewizor; Głośnik; Radio; Konsola do gier; Soundbar; Odtwarzacz Blu-ray; Dekoder; Router; Wzmacniacz; Projektor; Gramofon; Oczyszczacz powietrza
Novi:
1. Smart TV
2. Zestaw kina domowego (Kino domowe)
3. Magnetowid
4. Odtwarzacz CD
5. Wieża hi-fi (Wieża stereo)
6. Zestaw stereo
7. Radiomagnetofon
8. Magnetofon
9. Radiomagnetofon kasetowy
10. Kolumny głośnikowe (Kolumny)
11. Subwoofer
12. Dekoder telewizji kablowej (Dekoder DVB-T)
13. Dekoder satelitarny
14. Tuner
15. Nintendo Switch
16. Chromecast
17. Apple TV
18. Telewizor 4K
19. Zestaw karaoke
20. Odtwarzacz sieciowy
21. Odtwarzacz multimedialny
22. Wieża

### K1103_01 – Wymień badanie diagnostyczne lub obrazowanie medyczne, które wykonuje się w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się konkretne badanie lub obrazowanie (np. EKG, USG, rezonans), nie lekarz, nie specjalizacja, nie lek i nie część ciała.
Osnovni popis: EKG; USG; RTG; Tomografia komputerowa; Rezonans magnetyczny; Morfologia krwi; Mammografia; Gastroskopia; Kolonoskopia; Spirometria; Badanie EEG; Cytologia; Biopsja; Elektromiografia; Densytometria
Novi:
1. Scyntygrafia
2. PET (Pozytonowa tomografia emisyjna)
3. Angiografia
4. Koronarografia
5. Echo serca (Echokardiografia)
6. Holter (Holter EKG)
7. Holter ciśnieniowy
8. Próba wysiłkowa (Test wysiłkowy)
9. Bronchoskopia
10. Cystoskopia
11. Artroskopia
12. Laparoskopia
13. Endoskopia
14. Rektoskopia
15. Badanie krwi
16. Badanie moczu
17. Badanie kału
18. Posiew
19. Krzywa cukrowa (OGTT)
20. Lipidogram (Poziom cholesterolu)
21. OB (Odczyn Biernackiego)
22. CRP
23. Próby wątrobowe
24. Kreatynina
25. TSH (Badanie tarczycy)
26. Poziom witaminy D
27. Ferrytyna
28. Test ciążowy
29. Test PCR (PCR)
30. Test antygenowy
31. Audiometria (Badanie słuchu)
32. Badanie wzroku
33. Badanie dna oka
34. Tonometria
35. Perymetria
36. OCT
37. USG Doppler (Doppler)
38. Pantomogram (Pantomografia)
39. Punkcja lędźwiowa (Nakłucie lędźwiowe)
40. Badanie genetyczne
41. Amniopunkcja (Amniocenteza)
42. KTG (Kardiotokografia)
43. Kolposkopia
44. Histeroskopia
45. Badanie PSA (PSA)
46. Urografia
47. Polisomnografia (Badanie snu)
48. Elektroneurografia (ENG)
49. Dermatoskopia
50. Wymaz (Wymaz z gardła)
51. Test na alergię (Testy skórne)
52. Rozmaz krwi
53. Grupa krwi
54. INR (Koagulogram)
55. D-dimery
56. Troponina
57. HbA1c (Hemoglobina glikowana)
58. Glukoza (Glikemia)
59. Badanie ciśnienia (Pomiar ciśnienia)
60. Badanie Helicobacter pylori
61. Test oddechowy
62. Test na nietolerancję laktozy

### K1104_01 – Wymień czynność, dzięki której ludzie w tym regionie się odprężają lub redukują stres.
Granice: Liczą się czynności wykonywane w wolnym czasie, w domu lub na zewnątrz, służące uspokojeniu. Nie liczą się sporty wyczynowe, używki ani leki.
Osnovni popis: Kąpiel; Herbata ziołowa; Joga; Medytacja; Spacer; Słuchanie muzyki; Czytanie książek; Drzemka; Ćwiczenia oddechowe; Krzyżówki; Robótki ręczne; Gotowanie; Praca w ogrodzie; Malowanie; Układanie puzzli; Oglądanie ognia w kominku; Patrzenie na rybki w akwarium
Novi:
1. Wędkowanie
2. Zbieranie grzybów
3. Grzybobranie
4. Jazda na rowerze
5. Rower
6. Pływanie
7. Sauna
8. Masaż
9. Spa
10. Wizyta w saunie
11. Relaksacyjna kąpiel
12. Kąpiel z solami
13. Aromaterapia
14. Olejki eteryczne
15. Zapalanie świec
16. Ciepła herbata
17. Oglądanie filmów
18. Oglądanie telewizji
19. Oglądanie seriali
20. Seriale
21. Granie w gry
22. Gry komputerowe
23. Rozmowa z przyjacielem
24. Rozmowa z bliskimi
25. Spotkanie ze znajomymi
26. Spotkanie z przyjaciółmi
27. Zabawa z psem
28. Zabawa z kotem
29. Głaskanie kota
30. Spacer z psem
31. Pisanie dziennika
32. Pisanie
33. Kolorowanki dla dorosłych
34. Dziergania
35. Haftowanie
36. Szycie
37. Majsterkowanie
38. Modelarstwo
39. Zbieranie znaczków
40. Gra na gitarze
41. Gra na instrumencie
42. Gra na pianinie
43. Śpiewanie
44. Taniec
45. Tańczenie
46. Słuchanie radia
47. Słuchanie podcastów
48. Słuchanie audiobooków
49. Tai-chi
50. Pilates
51. Rozciąganie
52. Stretching
53. Relaksacja
54. Trening autogenny
55. Joga nidra
56. Spacer nad rzeką
57. Spacer nad morzem
58. Wyjazd na wieś
59. Wyjazd za miasto
60. Odpoczynek na działce
61. Pobyt na działce
62. Grillowanie
63. Ognisko
64. Piknik
65. Wyjście do kina
66. Wyjście do teatru
67. Wyjście na koncert
68. Wyjście do kawiarni
69. Spotkanie na kawie
70. Wizyta w muzeum
71. Sen
72. Leżenie
73. Leżenie na kanapie
74. Leżenie na łące
75. Obserwowanie ptaków
76. Obserwowanie gwiazd
77. Obserwowanie chmur
78. Pieczenie
79. Pieczenie ciast
80. Wędrówki górskie (Wędrówki; Wycieczki)
81. Wędrówka
82. Wycieczka
83. Turystyka
84. Czas z rodziną
85. Zabawa z dziećmi
86. Rozwiązywanie sudoku
87. Sudoku
88. Gry planszowe
89. Szachy
90. Warcaby
91. Gra w karty
92. Origami
93. Lepienie z gliny
94. Ceramika
95. Ogrodnictwo
96. Opieka nad roślinami
97. Pielęgnacja roślin
98. Opieka nad kwiatami

### K1105_01 – Wymień ochronny sprzęt, który sportowcy zakładają na ciało lub głowę, aby chronić je przed urazami.
Granice: Liczy się wyposażenie noszone na ciele lub głowie. Nie liczy się sprzęt sportowy, np. piłka, kij czy rakieta, ani ubrania i buty.
Osnovni popis: Kask; Ochraniacze na piszczele; Ochraniacz na zęby; Rękawice bokserskie; Rękawice bramkarskie; Nakolanniki; Łokcienniki; Suspensorium; Ochraniacz na klatkę piersiową; Kamizelka ochronna; Okulary ochronne; Maska bramkarska; Ochraniacze na ramiona
Novi:
1. Ochraniacze na nadgarstki (Ochraniacz na nadgarstek)
2. Ochraniacz na kostkę (Stabilizator kostki)
3. Ochraniacz na szczękę (Ochraniacz szczęki)
4. Ochraniacz na szyję (Kołnierz)
5. Ochraniacz na kręgosłup (Żółw)
6. Ochraniacz pleców
7. Ochraniacz na biodra
8. Ochraniacz na uda
9. Ochraniacze na przedramiona
10. Rękawice ochronne
11. Rękawice rowerowe
12. Rękawice motocyklowe
13. Rękawice kolarskie
14. Rękawice hokejowe
15. Rękawice do MMA
16. Rękawice do sztuk walki
17. Rękawice narciarskie
18. Kask rowerowy
19. Kask narciarski
20. Kask motocyklowy
21. Kask hokejowy
22. Kask jeździecki
23. Kask bokserski
24. Kask wspinaczkowy
25. Kask snowboardowy
26. Kask do futbolu amerykańskiego
27. Kask do baseballu
28. Kask do rolek
29. Maska szermiercza
30. Maska do szermierki
31. Maska baseballowa
32. Maska łapacza
33. Gogle narciarskie
34. Gogle snowboardowe
35. Gogle pływackie
36. Gogle motocyklowe
37. Gogle ochronne
38. Okulary sportowe
39. Okulary squashowe
40. Okulary do squasha
41. Ochraniacz na piersi
42. Ochraniacz na tors
43. Kamizelka kajakowa
44. Kamizelka asekuracyjna
45. Kamizelka ratunkowa
46. Kamizelka żeglarska
47. Kamizelka do jazdy konnej
48. Kamizelka ochronna jeździecka
49. Kombinezon ochronny
50. Kombinezon motocyklowy
51. Stabilizator kolana
52. Orteza
53. Orteza kolana
54. Orteza na kostkę
55. Orteza na nadgarstek
56. Taping (Kinesiotaping)
57. Ochraniacz na barki
58. Ochraniacz na łydki
59. Ochraniacze do rolek
60. Ochraniacze rolkarskie
61. Ochraniacze do deskorolki
62. Ochraniacze na deskorolkę
63. Ochraniacze do snowboardu
64. Ochraniacze snowboardowe
65. Ochraniacze na kolana i łokcie

### K1105_02 – Wymień nazwane ćwiczenie rozciągające lub kondycyjne, które wykonuje się na treningu lub w rozgrzewce.
Granice: Liczy się konkretna nazwa ćwiczenia. Nie liczą się ogólne określenia, np. rozciąganie, bieg, trening siłowy czy rozgrzewka.
Osnovni popis: Przysiad; Pompka; Brzuszki; Deska; Wykrok; Pajacyki; Podciąganie; Skłon w przód; Burpees; Mostek; Wspięcia na palce; Przysiad bułgarski; Pozycja dziecka; Kot-krowa
Novi:
1. Wypady (Wypady w przód)
2. Wypad w bok
3. Przysiad z wyskokiem
4. Przysiad sumo
5. Przysiad ze sztangą
6. Martwy ciąg
7. Wyciskanie
8. Wyciskanie leżąc (Wyciskanie sztangi)
9. Wiosłowanie
10. Unoszenie nóg
11. Unoszenie ramion
12. Unoszenie na palcach
13. Rozciąganie czworogłowego
14. Rozciąganie łydki
15. Rozciąganie kolana do klatki
16. Skłon boczny
17. Skłony
18. Skłon do przodu
19. Skłon w tył
20. Krążenie ramion
21. Krążenie bioder
22. Krążenie głowy
23. Krążenie nadgarstków
24. Krążenie kostek
25. Skip A (Skip)
26. Skip C
27. Skip B
28. Wysokie kolana
29. Bieg w miejscu
30. Wymachy nóg
31. Wymachy ramion
32. Wymachy rąk
33. Pompki diamentowe
34. Pompki na pięściach
35. Pompki damskie
36. Pompki na poręczach (Dipy)
37. Spięcia brzucha
38. Russian twist
39. Nożyce (Nożyce poziome)
40. Scyzoryki
41. Wspięcia
42. Wspięcie na palce
43. Plank boczny (Deska boczna)
44. Wznosy nóg
45. Wznosy bioder
46. Skakanka (Skakanie na skakance)
47. Przeskoki (Przeskoki przez linę)
48. Skoki na skrzynię
49. Pozycja kobry (Kobra)
50. Pies z głową w dół
51. Pozycja wojownika
52. Drzewo (Pozycja drzewa)
53. Mostek jogi
54. Świeca (Świeczka)
55. Rozciąganie motyla (Motylek)
56. Szpagat
57. Szpagat poprzeczny
58. Rozciąganie w siadzie
59. Skłon w siadzie
60. Rozciąganie pleców
61. Rozciąganie karku
62. Rozciąganie ramion
63. Rozciąganie bioder
64. Rozciąganie ud
65. Rozciąganie pośladków
66. Wykroki chodzone
67. Wykroki w miejscu
68. Przysiady na jednej nodze (Pistolet)
69. Chodzenie na czworakach (Niedźwiedź)
70. Kaczy chód
71. Chód kraba
72. Żabka (Skok żaby)
73. Rolowanie (Rolowanie piankowe)
74. Skręty tułowia (Skręty)
75. Skłony w bok
76. Swing kettlebell (Swing)
77. Przysiad goblet

### K1106_01 – Wymień kosmetyk do makijażu twarzy.
Granice: Liczy się każdy produkt do makijażu na twarzy, także oczu i ust (np. podkład, puder, szminka, tusz). Nie liczą się kosmetyki do włosów, paznokci i ciała ani narzędzia, jak pędzle czy gąbki.
Osnovni popis: Podkład; Puder; Szminka; Tusz do rzęs; Korektor; Róż; Cień do powiek; Eyeliner; Błyszczyk; Rozświetlacz; Bronzer; Baza pod makijaż; Krem BB; Kredka do brwi; Cień do brwi; Mgiełka utrwalająca; Konturówka do ust
Novi:
1. Podkład w pudrze
2. Puder transparentny
3. Podkład mineralny
4. Podkład w płynie
5. Podkład w sztyfcie
6. Korektor w sztyfcie
7. Różowy róż
8. Konturowanie
9. Paletka do konturowania
10. Rozświetlacz w sztyfcie
11. Eyeliner w pisaku
12. Pomadka matowa
13. Pomadka w płynie
14. Szminka w płynie
15. Balsam do ust koloryzujący
16. Tusz do brwi
17. Żel do brwi
18. Henna do brwi
19. Maskara wydłużająca
20. Paletka cieni
21. Cień w kremie
22. Cień w kredce
23. Baza pod cienie
24. Baza pod oczy
25. Sztuczne rzęsy
26. Rzęsy
27. Klej do rzęs
28. Brokat
29. Brokat do ust
30. Tint do ust
31. Tint do policzków
32. Krem CC
33. Fluid (Fluid do twarzy)
34. Podkład kryjący
35. Matujący puder
36. Bibułki matujące
37. Spray utrwalający (Spray do makijażu)
38. Utrwalacz makijażu
39. Bronzing powder
40. Zestaw do makijażu

### K1106_02 – Podaj markę perfum.
Granice: Liczy się nazwa marki (firmy) produkującej perfumy lub wody toaletowe. Nie liczą się nazwy konkretnych zapachów ani marki kosmetyków bez zapachów.
Osnovni popis: Chanel; Dior; Gucci; Versace; Hugo Boss; Calvin Klein; Armani; Dolce & Gabbana; Yves Saint Laurent; Lancôme; Prada; Ralph Lauren; Estée Lauder; Burberry; Lacoste; Avon; Paco Rabanne; Davidoff; Adidas; Givenchy; Guerlain; Hermès; Kenzo; Carolina Herrera; Bvlgari; Tom Ford; Jean Paul Gaultier; Valentino; Escada; Azzaro; Lalique; Nina Ricci; Mugler; Armaf; Montale; Initio
Novi:
1. Louis Vuitton
2. Cartier
3. Chloé
4. Marc Jacobs
5. Mont Blanc
6. Montblanc
7. Michael Kors
8. Jimmy Choo
9. Dsquared2
10. Moschino
11. Roberto Cavalli
12. Salvatore Ferragamo
13. Trussardi
14. Cacharel
15. Clinique
16. Clarins
17. Elizabeth Arden
18. Shiseido
19. Issey Miyake
20. Narciso Rodriguez
21. Viktor&Rolf (Viktor & Rolf)
22. Bottega Veneta
23. Balenciaga
24. Byredo
25. Le Labo
26. Creed
27. Maison Margiela
28. Penhaligon's
29. Jo Malone
30. Diptyque
31. Acqua di Parma
32. Xerjoff
33. Parfums de Marly
34. Amouage
35. Nishane
36. Zadig & Voltaire
37. Joop! (Joop)
38. Jil Sander
39. Rochas
40. Chopard
41. Lanvin
42. Max Mara
43. Oriflame
44. Yves Rocher
45. Tommy Hilfiger
46. Lolita Lempicka
47. Lattafa
48. Al Haramain
49. Guess
50. Elie Saab
51. Puma
52. Mancera
53. S.T. Dupont
54. Miraculum
55. Pani Walewska
56. Pierre Cardin

### K1201_01 – Wymień rodzaj kurtki lub płaszcza, który nosi się zimą.
Granice: Tylko nazwy rodzajów kurtek i płaszczy; nie marki, nie materiały i nie ogólne określenia typu „ciepła kurtka”.
Osnovni popis: Kurtka puchowa; Parka; Anorak; Kurtka narciarska; Kożuch; Futro; Płaszcz zimowy; Kufajka; Pikówka; Softshell
Novi:
1. Płaszcz wełniany
2. Płaszcz puchowy
3. Płaszcz zimowy z kapturem
4. Kurtka zimowa
5. Kurtka zimowa z kapturem
6. Kurtka puchowa długa
7. Kurtka z futerkiem
8. Kurtka snowboardowa
9. Kurtka turystyczna
10. Kurtka trekkingowa
11. Kurtka motocyklowa
12. Kurtka skórzana
13. Kurtka ocieplana
14. Kurtka bomber
15. Kurtka puchowa krótka
16. Kurtka z membraną
17. Półkożuszek
18. Futro naturalne
19. Futro sztuczne
20. Futro z lisa
21. Futro z norek
22. Futro norkowe
23. Futro z królika
24. Futro z nutrii
25. Kamizelka puchowa
26. Kamizelka ocieplana
27. Kamizelka futrzana
28. Płaszcz kaszmirowy
29. Płaszcz z kapturem
30. Płaszcz trencz (Trencz)
31. Płaszcz dwurzędowy
32. Płaszcz zimowy męski
33. Płaszcz zimowy damski
34. Palto
35. Dyplomatka
36. Bekesza
37. Polarowa kurtka (Polar)
38. Flis
39. Szuba
40. Waciak (Waciak ocieplany)

### K1202_01 – Wymień ubrania lub obuwie do uprawiania sportu i ćwiczeń fitness.
Granice: Liczy się odzież i obuwie sportowe; nie liczy się sprzęt (piłka, rakieta, hantle) ani zwykłe ubrania na co dzień.
Osnovni popis: Dres; Spodenki sportowe; Koszulka sportowa; Legginsy; Bluza sportowa; Adidasy; Stanik sportowy; Skarpety sportowe; Kurtka wiatrówka; Trykot; Opaska na pot
Novi:
1. Koszulka termoaktywna
2. Koszulka kompresyjna
3. Koszulka do biegania
4. Koszulka piłkarska
5. Koszulka rowerowa
6. Koszulka kolarska
7. Top fitness
8. Bluza dresowa
9. Spodnie treningowe
10. Spodnie sportowe
11. Spodnie do biegania
12. Spodenki kolarskie
13. Spodenki piłkarskie
14. Spodenki kompresyjne
15. Getry piłkarskie
16. Kolarki (Spodenki kolarki)
17. Kombinezon sportowy
18. Strój sportowy
19. Strój do jogi
20. Strój do aerobiku
21. Body gimnastyczne
22. Body sportowe
23. Trykot gimnastyczny
24. Buty sportowe
25. Buty treningowe
26. Buty halowe
27. Buty piłkarskie (Korki)
28. Halówki
29. Buty do koszykówki
30. Buty tenisowe
31. Buty do siatkówki
32. Buty górskie
33. Buty trekkingowe
34. Buty do wspinaczki
35. Buty kolarskie
36. Buty do tańca
37. Buty do boksu
38. Buty zapaśnicze
39. Skarpetki kompresyjne
40. Podkolanówki
41. Opaska na nadgarstek
42. Rękawiczki treningowe
43. Kamizelka sportowa
44. Kurtka przeciwwiatrowa
45. Spódniczka tenisowa
46. Spódnica tenisowa
47. Sukienka tenisowa
48. Strój koszykarza
49. Strój siatkarski
50. Strój narciarski
51. Kombinezon narciarski
52. Spodnie narciarskie
53. Bluza narciarska
54. Bielizna termoaktywna
55. Bielizna termiczna

### K1202_02 – Wymień stroje i przedmioty zabierane na plażę lub basen.
Granice: Liczy się to, co nosi się lub zabiera na plażę albo basen; nie liczą się zwykłe ubrania letnie ani sprzęt sportowy typu piłka do piłki nożnej.
Osnovni popis: Kostium kąpielowy; Kąpielówki; Bikini; Klapki; Ręcznik plażowy; Krem do opalania; Okulary przeciwsłoneczne; Parasol plażowy; Leżak; Pareo; Kapelusz słomkowy; Piłka plażowa; Materac dmuchany; Koło do pływania; Rękawki do pływania; Makaron do pływania; Parawan plażowy
Novi:
1. Okulary do pływania (Gogle)
2. Strój jednoczęściowy
3. Strój dwuczęściowy
4. Pareo plażowe
5. Tunika plażowa
6. Sukienka plażowa
7. Kapelusz
8. Kapelusz przeciwsłoneczny
9. Torba plażowa
10. Torba na basen
11. Torba termiczna
12. Mata plażowa (Mata na plażę)
13. Koc plażowy
14. Parasol przeciwsłoneczny
15. Namiot plażowy
16. Balsam do opalania (Olejek do opalania)
17. Balsam po opalaniu
18. Spray do opalania
19. Okulary pływackie (Gogle pływackie)
20. Maska do nurkowania (Maska)
21. Fajka do nurkowania (Fajka)
22. Płetwy
23. Płetwy do nurkowania
24. Zatyczki do uszu
25. Klips na nos
26. Klapki basenowe
27. Buty do wody (Buty do pływania)
28. Dmuchane skrzydełka (Skrzydełka)
29. Kółko do pływania (Koło dmuchane)
30. Deska do pływania
31. Dmuchane zabawki
32. Zabawki do piasku (Wiaderko)
33. Łopatka
34. Foremki
35. Lodówka turystyczna
36. Wodoodporne etui
37. Woreczek wodoodporny
38. Bilet na basen
39. Karnet na basen
40. Żel pod prysznic
41. Kosmetyczka
42. Gumka do włosów
43. Pokrowiec na telefon
44. Ręcznik z mikrofibry
45. Szlafrok
46. Szlafrok kąpielowy
47. Koszulka UV
48. Koszulka z filtrem UV

### K1203_01 – Wymień markę obuwia, która jest znana w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwa marki lub producenta obuwia (także sportowego); nie liczą się rodzaje butów, sklepy obuwnicze ani sieci handlowe.
Osnovni popis: Bata; Adidas; Nike; Puma; Crocs; Converse; Vans; Reebok; New Balance; Skechers; Timberland; Dr. Martens; Clarks; Geox; Ecco; Birkenstock; Asics; Fila; Ugg; Salamander; Lasocki; Gino Rossi; Mustang; Lotto; Botas 66; Kazar
Novi:
1. Wojas
2. CCC
3. Deichmann
4. Ryłko
5. Gabor
6. Rieker
7. Remonte
8. Caprice
9. Josef Seibel
10. Lloyd
11. Tamaris
12. Marco Tozzi
13. Jenny Fairy
14. Venezia
15. Badura
16. Bartek
17. Camper
18. Palladium
19. Hush Puppies
20. Merrell
21. Salomon
22. Columbia
23. Hanwag
24. Lowa
25. Meindl
26. Alpina
27. Scarpa
28. Alpinus
29. Hi-Tec
30. Elbrus
31. Martes
32. Diadora
33. Umbro
34. Hummel
35. Joma
36. Mizuno
37. Saucony
38. Brooks
39. Hoka
40. On Running
41. Under Armour
42. Jordan
43. Steve Madden
44. Aldo
45. Vagabond
46. Legero
47. Superfit
48. Ricosta
49. Froddo
50. Wittchen
51. Scholl
52. Sorel
53. Helly Hansen
54. Baffin
55. Viking
56. Havaianas
57. Ipanema
58. Carinii

### K1204_01 – Wymień markę lub firmę produkującą ubrania, znaną w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie.
Granice: Liczy się nazwa marki lub producenta odzieży, nie sklep wielobranżowy, nie nazwa kolekcji ani materiał.
Osnovni popis: Zara; H&M; Adidas; Nike; Puma; Levi's; Tommy Hilfiger; Calvin Klein; Guess; Diesel; Benetton; Bershka; Reserved; Lacoste; Lee; Wrangler; Tom Tailor; Bonprix; Cropp; Kappa; Hugo Boss; Gant; Pull&Bear; Stradivarius; Massimo Dutti
Novi:
1. C&A
2. Mohito
3. House
4. Sinsay
5. Diverse
6. Top Secret
7. Tatuum
8. Quiosque
9. Monnari
10. Vistula
11. Wólczanka
12. Bytom
13. Simple
14. Medicine
15. Orsay
16. Esprit
17. Jack & Jones
18. Vero Moda
19. Only
20. Mango
21. Terranova
22. Camaieu
23. Promod
24. Pimkie
25. New Yorker
26. Takko
27. Cecil
28. Street One
29. Marc O'Polo
30. Gerry Weber
31. Peek & Cloppenburg
32. Lindex
33. Replay
34. Pepe Jeans
35. Cross Jeans
36. Big Star
37. Mustang Jeans
38. Carhartt
39. Champion
40. Fila
41. Ellesse
42. Reebok
43. New Balance
44. Under Armour
45. The North Face
46. Columbia
47. Fjällräven
48. Jack Wolfskin
49. Regatta
50. Alpinus
51. Brugi
52. 4F
53. Outhorn
54. Max Mara
55. Burberry
56. Armani
57. Versace
58. Dolce & Gabbana
59. Moncler
60. Hollister
61. Coccodrillo
62. 5.10.15
63. S.Oliver (s.Oliver)

### K1204_02 – Wymień wzór na tkaninie lub ubraniu, np. w paski albo w kratkę.
Granice: Liczy się nazwa wzoru powtarzającego się na materiale lub ubraniu, nie kolor, nie nazwa tkaniny ani sam krój.
Osnovni popis: Paski; Kratka; Kwiaty; Groszki; Kropki; Cętki; Panterka; Moro; Pepitka; Jodełka; Szachownica; Serduszka; Gwiazdki; Zebra; Tartan; Paisley
Novi:
1. Pasy poziome (Poziome paski)
2. Pasy pionowe (Pionowe paski)
3. Cienkie paski
4. Marynarskie paski (Paski marynarskie)
5. Kratka vichy (Vichy)
6. Kratka Burberry
7. Maki
8. Róże
9. Liście
10. Palmy
11. Tropikalny (Wzór tropikalny)
12. Zwierzęcy wzór (Animal print)
13. Wzór węża
14. Romby
15. Trójkąty
16. Zygzaki (Zygzak)
17. Fale
18. Meander
19. Wzór geometryczny (Geometria)
20. Geometryczny
21. Wzór orientalny
22. Ornament (Wzór ornamentalny)
23. Wzór etniczny (Etno)
24. Aztecki
25. Azteckie wzory
26. Wzór góralski (Parzenice)
27. Folkowy (Wzór ludowy)
28. Kwiaty polne
29. Haft
30. Haft ludowy (Haft ukraiński)
31. Wyszywanka (Wzór wyszywanki)
32. Batik
33. Tie-dye (Farbowanie)
34. Ombre (Cieniowanie)
35. Gradient
36. Cętki dalmatyńczyka (Dalmatyńczyk)
37. Krówka (Wzór krowy)
38. Choinki
39. Reniferki (Renifery)
40. Śnieżynki
41. Płatki śniegu
42. Norweski wzór (Wzór norweski)
43. Jacquard
44. Żakard
45. Argyle (Romby argyle)
46. Koty
47. Psy
48. Misie
49. Jednorożce
50. Motyle
51. Ptaszki
52. Rybki
53. Owoce
54. Cytryny
55. Wiśnie
56. Truskawki
57. Jabłka
58. Ananasy
59. Arbuzy
60. Sówki
61. Kaktusy
62. Flamingi
63. Chmurki
64. Tęcza
65. Księżyce
66. Kotwice
67. Dinozaury
68. Monogram

### K1302_01 – Wymień magiczną istotę z baśni lub legend opowiadanych w Polsce, Czechach, na Słowacji, na Węgrzech albo na Ukrainie.
Granice: Liczy się rodzaj istoty (np. wiedźma, krasnal), nie konkretna postać z jednej książki, filmu ani serialu; nie liczą się postacie historyczne ani religijne (np. święci, anioły).
Osnovni popis: czarownica; krasnal; wróżka; wilkołak; smok; olbrzym; wampir; syrena; Baba Jaga; rusałka; skrzat; upiór; wodnik; tündér; jezibaba; leszy; utopiec; boginka; boszorkány; táltos; mavka; kikimora
Novi:
1. diabeł (czart; bies)
2. południca
3. płanetnik
4. strzyga (strzygoń)
5. licho
6. zmora (mara)
7. dziwożona
8. bogunka
9. świtezianka
10. skarbnik
11. duch (zjawa)
12. błędny ognik (ognik)
13. Koszczej Nieśmiertelny (kościej)
14. Żar-ptak (żar ptak)
15. Liczyrzepa (Rübezahl; Krakonoš)
16. gnom
17. elf
18. troll
19. ork
20. ogr
21. cyklop
22. centaur
23. minotaur
24. harpia
25. gryf
26. feniks
27. jednorożec
28. pegaz
29. chimera
30. hydra
31. bazyliszek
32. golem (Golem praski)
33. śmierć (kostucha)
34. wąpierz
35. nimfa
36. driada
37. panna wodna
38. polewik
39. Wij (Viy)
40. Dziad Mróz (Ded Moroz; Morozko)
41. Baba Marzanna (Marzanna)
42. Smok Wawelski

### K1303_02 – Wymień serial komediowy (sitcom), który był znany w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się serial z humorem, z podobnymi bohaterami i sytuacjami w kolejnych odcinkach. Nie liczą się dramaty, seriale kryminalne, wiadomości ani programy rozrywkowe z quizem.
Osnovni popis: Przyjaciele; Simpsonowie; Mr. Bean; Teoria wielkiego podrywu; Frasier; Seinfeld; Świat według Kiepskich; Dwóch i pół; Miodowe lata; Sługa narodu
Novi:
1. Ranczo
2. 13 posterunek
3. Rodzinka.pl
4. Świat według Bundych (Rodzina Bundych)
5. Jak poznałem waszą matkę
6. Brooklyn Nine-Nine
7. Zwariowany świat Malcolma (Malcolm)
8. Modern Family (Współczesna rodzina)
9. Biuro (The Office)
10. South Park (Miasteczko South Park)
11. Family Guy (Głowa rodziny)
12. Wszyscy kochają Raymonda (Kocham Raymonda)
13. Pełna chata (Pełny dom)
14. Alf (Alf Kosmita)
15. Sabrina nastoletnia czarownica (Sabrina)
16. Will i Grace
17. Roseanne
18. Cheers
19. Allo Allo
20. Fawlty Towers (Hotel Zacisze)
21. Czarna Żmija (Blackadder)
22. Alternatywy 4
23. Czterdziestolatek
24. Zmiennicy
25. Daleko od noszy
26. Spadkobiercy
27. Kasia i Tomek
28. Hela w opałach
29. Hannah Montana
30. Dharma i Greg
31. Rodzina zastępcza
32. Dad's Army
33. Szpital na peryferiach (Nemocnice na kraji města)
34. A mi kis falunk
35. Swaty (Svaty)

### K1304_01 – Wymień potwora, demona, ducha lub czarny charakter z filmu grozy, którego znasz.
Granice: Liczą się postacie z filmów grozy i horrorów; nie liczą się bohaterowie z innych gatunków ani postacie z książek czy gier, które nie pojawiły się w filmie.
Osnovni popis: Drakula; Frankenstein; Zombie; Wampir; Wilkołak; Mumia; Freddy Krueger; Jason Voorhees; Michael Myers; Laleczka Chucky; Pennywise; Ghostface; Leatherface; Nosferatu; Sadako; Jigsaw; Gremliny; Potwór z Czarnej Laguny; Zakonnica; Cenobita
Novi:
1. Norman Bates (Bates)
2. Candyman (Człowiek z hakiem)
3. Annabelle (Lalka Annabelle)
4. Damien (Omen)
5. Pazuzu (Demon z Egzorcysty)
6. Regan (Regan MacNeil)
7. Carrie White (Carrie)
8. Babadook (Pan Babadook)
9. Kayako (Toshio)
10. Xenomorph (Obcy; Kosmita)
11. Narzeczona Frankensteina (Bride of Frankenstein)
12. Upiór w operze (Fantom opery)
13. Doktor Jekyll i pan Hyde (Pan Hyde)
14. Hannibal Lecter (Lecter)
15. Art the Clown (Klaun Art)
16. M3GAN (Megan)
17. Slender Man (Slenderman)

### K1304_02 – Wymień serię filmową z co najmniej trzema częściami, znanymi w Polsce, na Słowacji, w Czechach, na Węgrzech lub na Ukrainie.
Granice: Liczy się seria filmów z co najmniej trzema częściami (kontynuacje lub sequele o tych samych bohaterach lub świecie); pojedyncze filmy i tytuły bez kontynuacji się nie liczą.
Osnovni popis: Gwiezdne wojny; Harry Potter; Władca Pierścieni; James Bond; Piraci z Karaibów; Szybcy i wściekli; Mission: Impossible; Matrix; Indiana Jones; Jurassic Park; Terminator; Rocky; Rambo; Shrek; Toy Story; Avengers; Obcy; Król Lew; Epoka lodowcowa; Piła; Kac Vegas; Mad Max
Novi:
1. Hobbit (Hobbit: Niezwykła podróż)
2. Opowieści z Narnii (Narnia)
3. Igrzyska śmierci (Hunger Games)
4. Zmierzch (Twilight)
5. Transformers (Transformery)
6. X-Men (Ludzie X)
7. Spider-Man (Człowiek-Pająk)
8. Batman (Mroczny Rycerz)
9. Madagaskar (Madagascar)
10. Auta (Cars)
11. Kung Fu Panda (Panda)
12. Jak wytresować smoka (Dragon Trainer)
13. Gru, Dru i Minionki (Minionki; Jak ukraść księżyc)
14. Szklana pułapka (Die Hard)
15. Zabójcza broń (Lethal Weapon)
16. Powrót do przyszłości (Back to the Future)
17. Gliniarz z Beverly Hills (Beverly Hills Cop)
18. Akademia Policyjna (Policyjna Akademia)
19. Piątek trzynastego (Friday the 13th)
20. Koszmar z ulicy Wiązów (Nightmare on Elm Street)
21. Halloween (Noc Halloween)
22. Krzyk (Scream)
23. Szczęki (Jaws)
24. Ocean's Eleven (Ocean's)
25. Bourne (Tożsamość Bourne'a)
26. Uprowadzona (Taken)
27. Fantastyczne zwierzęta (Fantastic Beasts)
28. Sami swoi (Nie ma mocnych; Kochaj albo rzuć)
29. Kogel-mogel (Kogel Mogel)
30. Vabank (Vabank II)
31. Czterej pancerni i pies (Czterej pancerni)
32. Nu, pogodi! (Wilk i zając; Ну, погоди)
33. Pippi Pończoszanka (Pippi Langstrumpf)
34. Slunce, seno (Slunce, seno, erotika)
35. Pan Kleks
36. Muminki
37. Gwiezdne wrota (Stargate)
38. Star Trek (Star Trek: Następne pokolenie)
39. RoboCop (Robocop)
40. Predator (Predator – Drapieżca)
41. Ojciec chrzestny (Godfather)
42. Austin Powers
43. Resident Evil
44. American Pie
45. Straszny film (Scary Movie)
46. Gdzie jest Nemo (Gdzie jest Dory; Nemo)
47. Hotel Transylwania
48. Asterix (Asterix i Obelix)

### K1305_01 – Wymień piosenkę z filmu, która stała się przebojem dzięki temu filmowi.
Granice: Liczy się utwór, który stał się znany głównie dzięki filmowi (w tym jego ścieżce dźwiękowej). Nie liczą się piosenki znane przede wszystkim z radia, ani filmy nazwane od własnego tytułu piosenki.
Osnovni popis: My Heart Will Go On; Let It Go; Eye of the Tiger; Unchained Melody; Take My Breath Away; (I've Had) The Time of My Life; Stand by Me; Hakuna Matata; Axel F; Lambada; Danger Zone
Novi:
1. I Will Always Love You (Bodyguard)
2. A Whole New World (Aladyn)
3. Under the Sea (Mała Syrenka)
4. Beauty and the Beast (Piękna i Bestia)
5. Colors of the Wind (Pocahontas)
6. Hallelujah (Shrek)
7. Streets of Philadelphia (Filadelfia)
8. Lose Yourself (8 Mila)
9. Flashdance... What a Feeling (What a Feeling)
10. Gonna Fly Now (Rocky; Temat z Rocky'ego)
11. Mrs. Robinson (Absolwent)
12. Raindrops Keep Fallin' on My Head (Butch Cassidy)
13. Moon River (Śniadanie u Tiffany'ego)
14. Over the Rainbow (Czarnoksiężnik z Oz)
15. Do-Re-Mi (Dźwięki muzyki)
16. Skyfall (James Bond)
17. Live and Let Die (Żyj i pozwól umrzeć)
18. Nobody Does It Better (Szpieg, który mnie kochał)
19. Stayin' Alive (Gorączka sobotniej nocy)
20. You're the One That I Want (Grease)
21. Kiss from a Rose (Batman Forever)
22. (Everything I Do) I Do It for You (Robin Hood)
23. Gangsta's Paradise (Szkoła dla przywódców)
24. Chariots of Fire (Rydwany ognia)
25. Wind Beneath My Wings (Wiatr pod skrzydłami)
26. Glory of Love (Karate Kid)
27. Together in Electric Dreams (Nieskończona historia)
28. The NeverEnding Story (Niekończąca się opowieść)
29. Bella Notte (Zakochany kundel)
30. Remember Me (Coco)
31. We Don't Talk About Bruno (Encanto)
32. How Far I'll Go (Vaiana)
33. You've Got a Friend in Me (Toy Story)
34. Evergreen (Narodziny gwiazdy)

### K1305_02 – Wymień supermodelkę lub ikonę stylu, znaną na całym świecie.
Granice: Liczą się modelki i ikony stylu, których sława wykracza poza jeden kraj. Nie liczą się projektanci mody ani aktorki znane wyłącznie z ról.
Osnovni popis: Naomi Campbell; Kate Moss; Cindy Crawford; Heidi Klum; Audrey Hepburn; Claudia Schiffer; Tyra Banks; Gisele Bündchen; Twiggy; Adriana Lima; Kendall Jenner; Gigi Hadid; Linda Evangelista; Christy Turlington; Iman; Eva Herzigová; Anja Rubik; Karlie Kloss; Bella Hadid; Jerry Hall; Milla Jovovich; Lauren Hutton; Helena Christensen
Novi:
1. Sophia Loren (Loren)
2. Marilyn Monroe (Monroe)
3. Grace Kelly (Kelly)
4. Brigitte Bardot (Bardot)
5. Jackie Kennedy (Jackie O; Jacqueline Kennedy)
6. Coco Chanel (Chanel)
7. Elizabeth Taylor (Taylor)
8. Catherine Deneuve (Deneuve)
9. Kate Middleton (Księżna Kate)
10. Księżna Diana (Diana; Lady Di)
11. Victoria Beckham (Posh Spice)
12. Rosie Huntington-Whiteley
13. Cara Delevingne (Delevingne)
14. Miranda Kerr (Kerr)
15. Candice Swanepoel (Swanepoel)
16. Alessandra Ambrosio (Ambrosio)
17. Elle Macpherson (Macpherson)
18. Carla Bruni (Bruni)
19. Paulina Porizkova (Pořížková; Paulína Porizková)
20. Petra Němcová (Nemcova)
21. Karolina Kurková (Kurkova)
22. Daniela Peštová (Pestova)
23. Veronika Varekova (Veronika Vařeková)
24. Adriana Karembeu (Karembeu)
25. Tereza Maxová (Maxova)
26. Barbara Palvin (Palvin)
27. Małgorzata Rozenek (Rozenek)
28. Joanna Krupa (Krupa)
29. Magdalena Frąckowiak (Frackowiak)
30. Kasia Struss (Struss)
31. Monika Jagaciak (Jagaciak)
32. Natalia Vodianova (Wodianowa)
33. Irina Shayk (Szajk)
34. Natasha Poly
35. Olga Kurylenko (Kurylenko)
36. Lily Cole (Cole)
37. Jourdan Dunn (Dunn)
38. Winnie Harlow (Harlow)
39. Chiara Ferragni (Ferragni)
40. Emily Ratajkowski (Ratajkowski)
41. Hailey Bieber (Hailey Baldwin)
42. Kaia Gerber (Gerber)
43. Brooke Shields (Shields)
44. Grace Jones (Jones)
45. Paris Hilton
46. Kim Kardashian (Kardashian)
47. Jennifer Lopez (J.Lo)

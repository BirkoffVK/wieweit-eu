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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0101_02 – Wymień znane wodospady naturalne w Czechach, Polsce, na Węgrzech, Słowacji lub Ukrainie.
Granice: Tylko naturalne wodospady na rzekach lub potokach. Nie liczą się zapory, fontanny ani sztuczne kaskady.
Osnovni popis: Siklawa; Wodospad Szklarki; Kamieńczyk; Mumlava; Pančava; Fátyol; Szypit; Probij
Novi:
1. Wodospad Wilczki (Wilczka; Wodospad Wilczka)
2. Wodospad Podgórnej (Podgórna)
3. Wodospad Kwisy (Kwisa)
4. Siklawica (Wodospad Siklawica)
5. Wodogrzmoty Mickiewicza (Wodospad Mickiewicza)
6. Szumy na Tanwi (Szumy; Wodospad Szum)
7. Wodospad Łaby (Labský vodopád; Labe waterfall)
8. Wodospady Bílé Opavy (Bílá Opava; Vodopády Bílé Opavy)
9. Rešovské vodopády (Wodospady Rešov)
10. Skok (Wodospad Skok; Vodopád Skok)
11. Studenovodské vodopády (Studenovodské)
12. Kmeťov vodopád (Wodospad Kmetia)
13. Šútovský vodopád (Wodospad Szutowo)
14. Ilona-vízesés (Wodospad Ilona)
15. Wodospad Dżuryński (Dżurynski; Dzhuryn)
16. Wodospad Maniawski (Maniawski; Manyavskyi)
17. Wodospad Hukowski (Hukiv; Gukiv)
18. Wodospad Trufanec (Trufanets)

### K0102_03 – Wymień miasto w Europie Środkowej i na Ukrainie, którego stare miasto (historyczne centrum) jest znaną atrakcją turystyczną.
Granice: Liczy się tylko miasto, a jego stare miasto musi być znaną atrakcją. Nie liczy się wieś ani miasto bez rozpoznawalnego zabytkowego centrum.
Osnovni popis: Kraków; Praga; Lwów; Bratysława; Toruń; Zamość; Budapeszt; Kamieniec Podolski; Czerniowce; Sandomierz; Telč; Bardejów; Lewocza; Kutná Hora; Cieszyn
Novi:
1. Wrocław
2. Gdańsk
3. Poznań
4. Warszawa
5. Lublin
6. Kazimierz Dolny
7. Przemyśl
8. Tarnów
9. Gniezno
10. Chełmno
11. Elbląg
12. Kłodzko
13. Świdnica
14. Ołomuniec (Olomouc)
15. Czeski Krumlow (Český Krumlov)
16. Brno
17. Pilzno (Plzeň)
18. Czeskie Budziejowice (České Budějovice)
19. Kromieryż (Kroměříž)
20. Třebíč (Trzebicz)
21. Tábor (Tabor)
22. Cheb
23. Litomyšl
24. Mikulov
25. Znojmo
26. Jindřichův Hradec
27. Mělník
28. Hradec Králové
29. Banská Štiavnica (Bańska Szczawnica)
30. Kremnica
31. Trnava
32. Nitra
33. Koszyce (Košice)
34. Preszów (Prešov)
35. Kieżmark (Kežmarok)
36. Eger
37. Peczuj (Pécs; Pecz)
38. Szeged
39. Győr
40. Sopron
41. Veszprém
42. Ostrzyhom (Esztergom)
43. Szentendre
44. Kőszeg
45. Debreczyn (Debrecen)
46. Tokaj
47. Kijów (Kyjiw)
48. Odessa
49. Łuck
50. Żółkiew (Żowkwa)
51. Użhorod
52. Iwano-Frankiwsk

### K0103_01 – Wymień miejscowości, których nazwa zawiera imię świętego.
Granice: Miasta i wsie w CZ, HU, PL, SK i UA, których nazwa zawiera imię świętego albo słowo Sankt, San, Sveti, Szent, Svatý lub Święty; góry, klasztory i rzeki się nie liczą.
Osnovni popis: Szentendre; Szentes; Szentlőrinc; Szentgotthárd; Svätý Jur; Svatý Jan pod Skalou; Svatý Kopeček
Novi:
1. Szentgál
2. Szentistván
3. Szentkirályszabadja
4. Szentmártonkáta
5. Szentpéterfa
6. Szentantalfa
7. Szentgyörgyvár
8. Szentbékkálla
9. Svätý Anton (Sväty Anton)
10. Liptovský Mikuláš
11. Martin
12. Święta Lipka
13. Svatý Jan nad Malší
14. Svatobořice-Mistřín
15. Mikołajów (Mykolaiw)

### K0103_02 – Wymień miejscowości, których nazwa zawiera słowo oznaczające górę lub wzgórze.
Granice: Miasta i wsie w CZ, HU, PL, SK i UA, których nazwa zawiera słowo góra, hora, hegy, vrch lub podobne (np. Kutná Hora); nazwy samych gór się nie liczą.
Osnovni popis: Kutná Hora; Jelenia Góra; Zielona Góra; Góra Kalwaria; Góra Świętej Anny; Hegyeshalom; Vrchlabí; Swiatohirsk; Zlaté Hory
Novi:
1. Białogóra
2. Czarna Góra
3. Góra
4. Górowo Iławeckie
5. Górzno
6. Chełm
7. Hora Svaté Kateřiny
8. Horka nad Moravou
9. Horažďovice
10. Hegykő
11. Hegymagas
12. Mezőhegyes
13. Nagyhegyes
14. Hegyfalu
15. Hegyhátsál
16. Hirske

### K0103_03 – Wymień miejscowości, których nazwa oznacza „nowe”.
Granice: Miasta i wsie w CZ, HU, PL, SK i UA, których nazwa zawiera słowo nowy, nowa, nová, nové, nový, új lub Novo- w znaczeniu „nowe” (np. Nowy Sącz); nazwy z innych słów się nie liczą.
Osnovni popis: Nowy Sącz; Nowy Targ; Nowa Sól; Nový Jičín; Nové Zámky; Újszász; Nowy Dwór Mazowiecki; Nové Město nad Metují; Nové Mesto nad Váhom; Nowy Rozdół
Novi:
1. Nowa Ruda
2. Nowe Miasto Lubawskie
3. Nowe Miasto nad Pilicą
4. Nowogard
5. Nowogrodziec
6. Nowa Dęba
7. Nowa Słupia
8. Nowy Tomyśl
9. Nowy Wiśnicz
10. Nowy Dwór Gdański
11. Nowe Skalmierzyce
12. Nowy Staw
13. Nové Město na Moravě
14. Nové Hrady
15. Nová Paka
16. Nový Bor
17. Nový Bydžov
18. Nové Strašecí
19. Nové Město pod Smrkem
20. Nová Bystřice
21. Nová Dubnica
22. Nová Baňa
23. Nováky
24. Újpest
25. Újfehértó
26. Újkígyós
27. Újszentiván
28. Nowa Kachowka (Nova Kakhovka)
29. Nowomoskowsk (Novomoskovsk)
30. Nowowołyńsk (Novovolynsk)
31. Nowohrad Wołyński (Novohrad-Volynskyi)
32. Nowa Odessa (Nova Odesa)
33. Nowoukrainka (Novoukrainka)
34. Nowogród Siewierski (Novhorod-Siverskyi)
35. Nowi Sanżary (Novi Sanzhary)
36. Nowoazowsk (Novoazovsk)

### K0104_01 – Wymień najwyższe pojedyncze szczyty w Europie Środkowej i na Ukrainie.
Granice: Liczą się tylko pojedyncze, nazwane szczyty, które są znane lub bardzo wysokie; nie liczą się pasma górskie, przełęcze ani szczyty spoza tego regionu.
Osnovni popis: Gerlach; Łomnica; Kriváň; Rysy; Hoverla; Śnieżka; Babia Góra; Ďumbier; Kékes; Pip Iwan; Świnica
Novi:
1. Lodowy Szczyt (Ľadový štít)
2. Sławkowski Szczyt (Slavkovský štít)
3. Mnich
4. Giewont
5. Kasprowy Wierch
6. Mięguszowiecki Szczyt (Mięguszowiecki Szczyt Wielki)
7. Wysoka
8. Koprowy Wierch
9. Jagnięcy Szczyt
10. Wołowiec
11. Starorobociański Wierch
12. Ciemniak
13. Kominiarski Wierch
14. Krzesanica
15. Barania Góra
16. Skrzyczne
17. Pilsko
18. Radziejowa
19. Turbacz
20. Tarnica
21. Halicz
22. Łysica
23. Ślęża
24. Szrenica
25. Śnieżnik (Králický Sněžník)
26. Szczeliniec Wielki
27. Rozsutec (Wielki Rozsutec)
28. Chopok
29. Veľký Choč (Wielki Choc)
30. Kráľova hoľa
31. Končistá
32. Praděd (Pradziad)
33. Lysá hora (Łysa Góra)
34. Radhošť (Radhoszcz)
35. Říp (Rzip)
36. Ještěd (Jeszted)
37. Milešovka
38. Klínovec
39. Petros
40. Brebeneskul (Breskul)
41. Hutyn Tomnatyk
42. Pikuj
43. Dobogókő
44. Csóványos
45. Galya-tető

### K0104_02 – Wymień parki narodowe w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Granice: Liczą się tylko oficjalnie ustanowione parki narodowe; nie liczą się parki krajobrazowe, rezerwaty przyrody ani obszary chronione o innym statusie.
Osnovni popis: Tatrzański Park Narodowy; Białowieski Park Narodowy; Karkonoski Park Narodowy; Bieszczadzki Park Narodowy; Słowiński Park Narodowy; Pieniński Park Narodowy; Babiogórski Park Narodowy; Národní park Šumava; Národní park České Švýcarsko; Hortobágyi Nemzeti Park; Bükki Nemzeti Park; Aggteleki Nemzeti Park; Kiskunsági Nemzeti Park; Słowacki Raj; Niżne Tatry; Połoniny; Szacki Park Narodowy; Karpacki Park Narodowy
Novi:
1. Ojcowski Park Narodowy
2. Wielkopolski Park Narodowy
3. Woliński Park Narodowy
4. Wigierski Park Narodowy
5. Biebrzański Park Narodowy
6. Narwiański Park Narodowy
7. Poleski Park Narodowy
8. Roztoczański Park Narodowy
9. Świętokrzyski Park Narodowy
10. Magurski Park Narodowy
11. Gorczański Park Narodowy
12. Kampinoski Park Narodowy
13. Drawieński Park Narodowy
14. Park Narodowy Ujście Warty
15. Park Narodowy Bory Tucholskie
16. Park Narodowy Gór Stołowych
17. Národní park Podyjí
18. Národní park Krkonoše
19. Národný park Malá Fatra (Park Narodowy Mała Fatra)
20. Národný park Veľká Fatra
21. Národný park Muránska planina
22. Národný park Slovenský kras
23. Fertő-Hanság Nemzeti Park
24. Őrségi Nemzeti Park
25. Duna-Ipoly Nemzeti Park
26. Duna-Dráva Nemzeti Park
27. Körös-Maros Nemzeti Park
28. Balaton-felvidéki Nemzeti Park
29. Synewyr (Park Narodowy Synewyr)
30. Huculszczyzna Park Narodowy (Gucułszczyzna)
31. Podilski Tovtry
32. Uzhanskyi (Park Narodowy Użański)
33. Czeremoski Park Narodowy (Cheremosh)
34. Park Narodowy Skolewskie Beskidy (Skole Beskids)

### K0104_03 – Wymień historyczne krainy i prowincje w Europie Środkowej i na Ukrainie.
Granice: Liczą się tylko tradycyjne nazwy regionów (np. Śląsk, Morawy), nie całe państwa ani obecne województwa, kraje związkowe czy komitaty; region musi leżeć przynajmniej częściowo w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Osnovni popis: Śląsk; Morawy; Wielkopolska; Małopolska; Galicja; Mazowsze; Pomorze; Podlasie; Kujawy; Spisz; Orawa; Liptów; Felvidék; Dunántúl; Podole; Wołyń; Bukowina; Zakarpacie; Huculszczyzna
Novi:
1. Bohemia (Czechy)
2. Lubelszczyzna
3. Warmia
4. Mazury
5. Kaszuby
6. Kociewie
7. Kurpie
8. Podhale
9. Górny Śląsk
10. Dolny Śląsk
11. Śląsk Cieszyński
12. Łużyce
13. Ziemia Kłodzka
14. Ziemia Lubuska
15. Ziemia Dobrzyńska
16. Powiśle
17. Polesie
18. Roztocze
19. Podkarpacie
20. Łemkowszczyzna
21. Bojkowszczyzna
22. Pokucie
23. Ruś Czerwona
24. Ruś Kijowska
25. Czernihowszczyzna
26. Słobożańszczyzna
27. Donbas
28. Krym
29. Tawria
30. Budziak
31. Marmarosz
32. Alföld
33. Kisalföld
34. Őrség
35. Jászság
36. Palócföld
37. Szatmár
38. Zemplín
39. Šariš (Szaryš)
40. Gemer
41. Turiec
42. Záhorie
43. Tekov
44. Hont
45. Kysuce
46. Valašsko
47. Haná
48. Kladsko
49. Chodsko
50. Pałuki
51. Sudety

### K0105_01 – Wymień nadmorską miejscowość, do której jeździ się latem na plażę.
Granice: Miejscowość nad Bałtykiem (Polska) lub nad Morzem Czarnym (Ukraina), znana z plaż i letniego wypoczynku; nie wyspy i nie uzdrowiska w górach.
Osnovni popis: Sopot; Międzyzdroje; Świnoujście; Łeba; Ustka; Hel; Kołobrzeg; Mielno; Władysławowo; Rewal; Darłowo; Dźwirzyno; Jastrzębia Góra; Stegna; Dąbki; Trzęsacz; Odessa; Zatoka; Czarnomorsk; Skadowsk
Novi:
1. Gdynia
2. Orłowo
3. Jurata
4. Chałupy
5. Jastarnia
6. Karwia
7. Chłapowo
8. Rewa
9. Białogóra
10. Sarbinowo
11. Ustronie Morskie
12. Pobierowo
13. Pustkowo
14. Niechorze
15. Pogorzelica
16. Łazy
17. Unieście
18. Jarosławiec
19. Rowy
20. Dziwnów
21. Dziwnówek
22. Łukęcin
23. Międzywodzie
24. Wisełka
25. Mrzeżyno
26. Gąski
27. Sztutowo
28. Jantar
29. Krynica Morska
30. Jelitkowo
31. Brzeźno
32. Cetniewo
33. Koblewo (Koblevo)
34. Kyrylivka (Kirylówka)
35. Berdiańsk (Berdiansk)
36. Arkadia (Arcadia)
37. Łanżeron
38. Jałta
39. Eupatoria
40. Aluszta
41. Teodozja
42. Sudak
43. Koktebel
44. Lebedivka

### K0105_02 – Wymień miejscowość w górach, znaną z nart i zimowego wypoczynku.
Granice: Miejscowość w górach lub na wzgórzach regionu, znana z tras narciarskich lub sportów zimowych; nie sztuczne hale i nie pojedyncze wyciągi.
Osnovni popis: Zakopane; Szczyrk; Wisła; Karpacz; Krynica-Zdrój; Szklarska Poręba; Szpindlerowy Młyn; Jasna; Szczyrbskie Pleso; Bukowel; Białka Tatrzańska; Harrachov; Pec pod Śnieżką; Tatrzańska Łomnica; Sławskie; Drahobrat
Novi:
1. Ustroń
2. Korbielów
3. Zawoja
4. Bukowina Tatrzańska
5. Kościelisko
6. Zieleniec
7. Dolní Morava
8. Czarna Góra
9. Jaworzyna Krynicka
10. Wierchomla
11. Szczawnica
12. Kluszkowce
13. Świeradów-Zdrój
14. Janské Lázně
15. Rokytnice nad Jizerou
16. Boží Dar
17. Klínovec
18. Ramzová
19. Kouty nad Desnou
20. Karlov pod Pradědem
21. Černá hora
22. Černý Důl
23. Lipno nad Vltavou
24. Starý Smokovec
25. Donovaly
26. Tále
27. Zuberec
28. Roháče-Spálená
29. Skalka
30. Martinky
31. Vrátna (Terchová)
32. Telgárt
33. Mátraszentimre
34. Mátraháza
35. Jaremcze
36. Worochta
37. Pylypiec
38. Wołosianka
39. Jasinia
40. Podobowiec

### K0105_03 – Wymień małą miejscowość portową lub rybacką nad morzem.
Granice: Małe miasteczko lub wieś z portem albo przystanią rybacką nad morzem lub zatoką; nie duże miasta i nie typowe kurorty plażowe.
Osnovni popis: Puck; Jastarnia; Kuźnica; Krynica Morska; Frombork; Tolkmicko; Kąty Rybackie; Oczaków; Hola Prystań
Novi:
1. Hel
2. Wicie
3. Rowy
4. Darłówko
5. Jarosławiec
6. Łeba
7. Mrzeżyno
8. Rewa
9. Mechelinki
10. Oksywie
11. Swarzewo
12. Dziwnów
13. Trzebież
14. Stepnica
15. Nowe Warpno
16. Mikoszewo
17. Zaliznyj Port
18. Bałakława
19. Białogród nad Dniestrem

### K0106_01 – Wymień miasto w Czechach, na Węgrzech, w Polsce, na Słowacji lub Ukrainie, znane z ciężkiego przemysłu (hutnictwo, chemia, stocznie, maszyny) lub górnictwa.
Granice: Liczy się całe miasto w CZ, HU, PL, SK lub UA, a nie region, kopalnia czy pojedyncza fabryka. Miasta z przemysłem lekkim lub turystyką bez ciężkiej produkcji się nie liczą.
Osnovni popis: Katowice; Donieck; Ostrawa; Kraków; Dniepr; Zaporoże; Mariupol; Krzywy Róg; Charków; Ługańsk; Gdańsk; Szczecin; Košice; Miszkolc; Tatabánya; Dunaújváros; Kladno; Most; Karwina; Chorzów; Gliwice; Zabrze; Bytom; Sosnowiec; Dąbrowa Górnicza; Płock; Tarnów; Kędzierzyn-Koźle; Lubin; Wałbrzych
Novi:
1. Rybnik
2. Jastrzębie-Zdrój
3. Ruda Śląska
4. Siemianowice Śląskie
5. Mysłowice
6. Tychy
7. Świętochłowice
8. Piekary Śląskie
9. Knurów
10. Wodzisław Śląski
11. Żory
12. Zawiercie
13. Jaworzno
14. Oświęcim
15. Trzebinia
16. Chrzanów
17. Stalowa Wola
18. Mielec
19. Starachowice
20. Ostrowiec Świętokrzyski
21. Skarżysko-Kamienna
22. Konin
23. Bełchatów
24. Bogatynia
25. Legnica
26. Głogów
27. Polkowice
28. Police
29. Gdynia
30. Włocławek
31. Puławy
32. Tarnobrzeg
33. Tarnowskie Góry
34. Třinec
35. Havířov
36. Orlová
37. Frýdek-Místek
38. Kopřivnice
39. Mladá Boleslav
40. Litvínov
41. Chomutov
42. Sokolov
43. Plzeň
44. Příbram
45. Žiar nad Hronom
46. Podbrezová
47. Považská Bystrica
48. Šaľa
49. Nováky
50. Prievidza
51. Handlová
52. Martin
53. Komárno
54. Ózd
55. Salgótarján
56. Várpalota
57. Ajka
58. Százhalombatta
59. Tiszaújváros
60. Kazincbarcika
61. Oroszlány
62. Dorog
63. Komló
64. Pécs
65. Csepel
66. Győr
67. Kramatorsk
68. Słowiańsk
69. Horliwka
70. Makiejewka
71. Ałczewsk
72. Kadijewka
73. Nikopol
74. Kamieńskie (Dniprodzerżyńsk)
75. Krzemieńczuk
76. Lisiczańsk
77. Siewierodonieck
78. Mikołajów
79. Pokrowsk
80. Czerwonohrad
81. Pawłohrad
82. Kałusz

### K0201_02 – Wymień nazwę jednostki pierwszego stopnia podziału administracyjnego w jednym z państw regionu.
Granice: Liczy się konkretna nazwa kraju związkowego, kraju, województwa, megye lub obwodu w CZ, HU, PL, SK lub UA (także Wiedeń i Budapeszt jako osobne jednostki). Nie liczą się ogólne określenia typu „województwo” ani nazwy powiatów i gmin.
Osnovni popis: Praga; Środkowoczeski; Południowomorawski; Morawsko-Śląski; Pilzneński; Ustecki; Liberecki; Królewskohradecki; Pardubicki; Karlowarski; Vysočina; Ołomuniecki; Zlínski; Bratysławski; Trnawski; Trenczyński; Nitrzański; Żyliński; Banskobystrzycki; Preszowski; Koszycki; Budapeszt; Pest; Baranya; Zala; Veszprém; Somogy; Vas; Győr-Moson-Sopron; Komárom-Esztergom; Fejér; Tolna; Bács-Kiskun; Békés; Csongrád-Csanád; Heves; Nógrád; Borsod-Abaúj-Zemplén; Hajdú-Bihar; Jász-Nagykun-Szolnok; Szabolcs-Szatmár-Bereg; Dolnośląskie; Małopolskie; Śląskie; Mazowieckie; Wielkopolskie; Pomorskie; Łódzkie; Lubelskie; Podkarpackie; Podlaskie; Warmińsko-mazurskie; Zachodniopomorskie; Lubuskie; Opolskie; Świętokrzyskie; Kujawsko-pomorskie; Kijów; Lwów; Odessa; Charków; Dniepropetrowsk; Donieck; Zaporoże; Zakarpacie; Połtawa; Winnica; Czerniowce; Iwano-Frankiwsk; Ługańsk; Chersoń; Mikołajów; Żytomierz; Czernihów; Sumy; Wołyń; Tarnopol; Czerkasy; Chmielnicki; Równe; Kirowohrad
Novi:
1. Południowoczeski (Jihočeský kraj; Kraj Południowoczeski)
2. Autonomiczna Republika Krymu (Krym; ARK)
3. Sewastopol (Miasto Sewastopol)

### K0202_01 – Wymień stolicę województwa, kraju, megye lub obwodu w Europie Środkowej i na Ukrainie, która nie jest stolicą państwa.
Granice: Liczą się siedziby władz województw (PL), krajów (CZ, SK), megye (HU) i obwodów (UA). Nie liczą się stolice państw, czyli Warszawa, Praga, Bratysława, Budapeszt i Kijów.
Osnovni popis: Kraków; Wrocław; Poznań; Gdańsk; Łódź; Szczecin; Lublin; Białystok; Katowice; Olsztyn; Rzeszów; Kielce; Opole; Gorzów Wielkopolski; Zielona Góra; Toruń; Bydgoszcz; Brno; Ostrawa; Plzeň; Ústí nad Labem; Liberec; Hradec Králové; Pardubice; Jihlava; České Budějovice; Karlovy Vary; Olomouc; Zlín; Trnava; Trenčín; Nitra; Žilina; Banská Bystrica; Preszów; Koszyce; Debreczyn; Szeged; Pecz; Győr; Miszkolc; Nyíregyháza; Kecskemét; Székesfehérvár; Veszprém; Szombathely; Zalaegerszeg; Eger; Szolnok; Tatabánya; Salgótarján; Kaposvár; Szekszárd; Békéscsaba; Lwów; Iwano-Frankowsk; Tarnopol; Łuck; Równe; Użhorod; Czerniowce; Chmielnicki; Winnica; Żytomierz; Czerkasy; Połtawa; Charków; Sumy; Czernihów; Dniepr; Zaporoże; Odessa; Mikołajów; Chersoń; Kropywnicki
Novi:
1. Donieck
2. Ługańsk
3. Symferopol
4. Sewastopol

### K0202_03 – Wymień nazwaną przełęcz górską w Europie Środkowej i na Ukrainie.
Granice: Liczą się nazwane przełęcze i siodła górskie w Tatrach, Karpatach lub na granicach regionu. Nie liczą się same szczyty, drogi ani tunele.
Osnovni popis: Zawrat; Świnicka; Krzyżne; Kondracka; Liliowe; Priečne sedlo; Dukla; Łupków; Jabłonica; Wereckie
Novi:
1. Szpiglasowa Przełęcz (Szpiglasowa)
2. Przełęcz pod Chłopkiem (Chłopek)
3. Karb (Przełęcz Karb)
4. Kozia Przełęcz (Kozia)
5. Przełęcz Waksmundzka
6. Przełęcz Salatyńska
7. Przełęcz Tylicka
8. Krowiarki (Przełęcz Krowiarki)
9. Salmopolska (Przełęcz Salmopolska)
10. Kocierska (Przełęcz Kocierska)
11. Przełęcz Przegibek
12. Przełęcz Jaworzynka
13. Okraj (Przełęcz Okraj)
14. Przełęcz Kowarska
15. Przełęcz Lubawska
16. Przełęcz Jugowska
17. Przełęcz Wyżna
18. Przełęcz Orłowicza
19. Barwinek (Przełęcz Barwinek)
20. Przełęcz Duszatyńska
21. Przełęcz Małastowska
22. Przełęcz Hałbowska
23. Przełęcz Szklarska
24. Przełęcz Ożenna
25. Červenohorské sedlo (Przełęcz Czerwonogórska)
26. Kopské sedlo
27. Čertovica
28. Šturec
29. Donovaly
30. Przełęcz Użocka (Użok)
31. Przełęcz Wyszkowska
32. Przełęcz Torunska

### K0203_01 – Wymień stolice państw spoza Europy, które są znane podróżnikom z Europy Środkowej i Ukrainy.
Granice: Liczy się stolica każdego państwa leżącego w całości poza Europą. Nie liczą się miasta, które nie są stolicami, ani stolice państw leżących w Europie i Azji, jak Turcja czy Rosja.
Osnovni popis: Waszyngton; Pekin; Tokio; Kair; Seul; Ottawa; Meksyk; Buenos Aires; Brasília; Bangkok; Dżakarta; Nowe Delhi; Teheran; Bagdad; Rijad; Hawana; Nairobi; Kinszasa; Abudża; Akra; Addis Abeba; Algier; Rabat; Lima; Santiago; Bogota; Caracas; Manila; Hanoi; Kabul; Damaszek; Bejrut; Taszkent; Ułan Bator; Kuala Lumpur; Singapur; Canberra; Wellington; Kuwejt; Doha; Abu Zabi
Novi:
1. Pretoria
2. Lusaka
3. Harare
4. Maputo
5. Luanda
6. Windhuk (Windhoek)
7. Kampala
8. Dodoma
9. Kigali
10. Dakar
11. Tunis
12. Trypolis
13. Chartum
14. Mogadiszu
15. Antananarywa
16. Port Louis
17. Male
18. Katmandu
19. Dhaka
20. Islamabad
21. Biszkek
22. Duszanbe
23. Aszchabad
24. Phnom Penh
25. Wientian
26. Pjongjang
27. Jerozolima
28. Amman
29. Maskat
30. Sana
31. Manama
32. Kolombo
33. Tajpej
34. Montevideo
35. Asunción
36. La Paz
37. Sucre
38. Quito
39. Georgetown
40. Paramaribo
41. Panama
42. San José
43. Managua
44. Tegucigalpa
45. San Salvador
46. Gwatemala (Ciudad de Guatemala)
47. Kingston
48. Port-au-Prince
49. Santo Domingo
50. Nassau
51. Bridgetown
52. Jamusukro (Yamoussoukro)
53. Lilongwe
54. Wagadugu
55. Bamako
56. Niamey
57. Nawakszut
58. Monrovia
59. Brazzaville
60. Libreville
61. Jaunde
62. Ndżamena
63. Juba
64. Asmara
65. Port Moresby
66. Suva
67. Naypyidaw

### K0301_01 – Wymień rzeczy, miejsca lub sytuacje, które kierowca spotyka na długiej trasie autostradą w Europie Środkowej i na Ukrainie
Granice: Liczą się obiekty, miejsca i sytuacje na autostradzie lub drodze ekspresowej; nie liczą się miasta, kraje ani marki pojazdów.
Osnovni popis: Bramka poboru opłat; Stacja paliw; MOP; Korek; Wypadek drogowy; Fotoradar; Roboty drogowe; Objazd; Pas awaryjny; Zjazd awaryjny dla ciężarówek; Zwierzęta na drodze; Most; Tunel; Punkt kontroli granicznej; Kontrola policyjna; Znak ograniczenia prędkości; Tablica zmiennej treści; Waga samochodowa; Winieta
Novi:
1. Ekrany akustyczne
2. Bariery ochronne (Barierki energochłonne)
3. Pas rozdziału
4. Węzeł autostradowy
5. Ekodukt (Przejście dla zwierząt)
6. Parking dla ciężarówek (Parking TIR)
7. TIR-y (Ciężarówki)
8. Drogowskaz (Tablica kierunkowa)
9. Słupek hektometrowy
10. Telefon alarmowy
11. Odcinkowy pomiar prędkości
12. Karetka pogotowia
13. Pomoc drogowa
14. Mgła
15. Oblodzenie jezdni
16. Zwężenie jezdni
17. Restauracja przy autostradzie
18. Motel
19. Stacja ładowania (Ładowarka elektryczna)
20. Dziura w jezdni
21. Koleiny
22. Kocie oczy
23. Słupki prowadzące
24. Latarnie
25. Bramownica
26. Ogrodzenie
27. Pas włączania
28. Wyprzedzanie ciężarówek
29. Kolejka do bramek
30. Wjazd na autostradę
31. Zjazd z autostrady

### K0301_02 – Wymień znane tunele drogowe w Europie Środkowej i na Ukrainie
Granice: Liczą się nazwane tunele dla samochodów w krajach regionu, także górskie; nie liczą się tunele kolejowe ani tunele poza regionem.
Osnovni popis: Tunel Blanka; Tunel Mrázovka; Tunel Ejpovice; Tunel Višňové; Tunel Ľubochňa; Tunel Branisko
Novi:
1. Tunel Klimkovice
2. Tunel Lochkov
3. Tunel Pisárky
4. Tunel Komořany
5. Tunel Panenská
6. Tunel Dobrovského
7. Královopolský tunel
8. Tunel Jablunkov
9. Tunel Sitina
10. Tunel Horelica
11. Tunel Čebrať
12. Tunel Poľana
13. Tunel Bôrik
14. Tunel Svrčinovec
15. Tunel Turecký vrch
16. Tunel Dubná Skala
17. Tunel Ovčiarsko
18. Tunel pod Martwą Wisłą
19. Tunel pod Świną
20. Tunel Emilia
21. Tunel Laliki
22. Tunel pod Ursynowem
23. Tunel Trasy W-Z
24. Tunel Lubień (Tunel w Lubniu)
25. Tunel Naprawa
26. Budai Vár-alagút (Tunel Zamkowy w Budapeszcie)

### K0302_01 – Wymień część wagonu lub lokomotywy, którą można zobaczyć w pociągach w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się każda część wagonu lub lokomotywy, wewnątrz lub na zewnątrz; nie liczą się nazwy pociągów, stacji ani przewoźników.
Osnovni popis: Okno; Drzwi; Koło; Pantograf; Siedzenie; Uchwyt; Dach; Podłoga; Bufer; Sprzęg; Półka bagażowa; Stolik; Toaleta; Klimatyzator; Gaśnica; Wycieraczka; Reflektor; Hamulec; Wózek; Oś; Stopień; Kabina maszynisty; Wyświetlacz; Głośnik; Lusterko; Tarcza hamulcowa; Popielniczka; Nastawnik; Piaskownica
Novi:
1. Przedział
2. Korytarz
3. Hamulec bezpieczeństwa
4. Rama
5. Nadwozie
6. Łożysko
7. Resor
8. Amortyzator
9. Silnik trakcyjny
10. Transformator
11. Sprężarka
12. Zbiornik powietrza
13. Hamulec ręczny
14. Gwizdek
15. Syrena (Sygnał dźwiękowy)
16. Światła pozycyjne
17. Prędkościomierz
18. Manometr
19. Pulpit maszynisty
20. Fotel maszynisty
21. Czuwak
22. Radiotelefon
23. Wieszak
24. Zasłona
25. Roleta
26. Oświetlenie
27. Gniazdko elektryczne
28. Przycisk otwierania drzwi
29. Pomost
30. Przejście międzywagonowe
31. Miech (Harmonijka)
32. Kosz na śmieci
33. Grzejnik
34. Ogrzewanie
35. Wentylator
36. Szyba czołowa
37. Okno awaryjne
38. Pług odgarniający

### K0304_01 – Wymień linię lotniczą, która obsługuje loty do Polski, Czech, Słowacji, Węgier lub Ukrainy albo w obrębie tych krajów, także tanią linię.
Granice: Liczy się każda linia z regularnymi lub sezonowymi lotami pasażerskimi do tych krajów albo między nimi (także tanie linie). Nie liczą się sojusze, lotniska ani samoloty.
Osnovni popis: LOT; Ryanair; Wizz Air; Lufthansa; easyJet; Austrian Airlines; Turkish Airlines; Eurowings; Czech Airlines; Ukraine International Airlines; Swiss; KLM; Air France; Qatar Airways; Smartwings; SAS; Norwegian; Brussels Airlines; Air Serbia; Enter Air
Novi:
1. airBaltic
2. Aegean Airlines
3. ITA Airways (Alitalia)
4. Iberia
5. Vueling
6. TAP Air Portugal
7. Finnair
8. Aer Lingus
9. British Airways
10. Emirates
11. Etihad
12. Air Canada
13. Delta Air Lines
14. United Airlines
15. American Airlines
16. El Al
17. Pegasus
18. Croatia Airlines
19. Belavia
20. Tarom
21. Bulgaria Air
22. Condor
23. TUI fly
24. Jet2
25. Travel Service
26. SunExpress
27. Volotea
28. Transavia
29. Luxair
30. Air Europa
31. Tunisair
32. EgyptAir
33. Air Arabia
34. flydubai
35. Singapore Airlines
36. Korean Air
37. Air India
38. Windrose
39. SkyUp
40. Bees Airline
41. Azur Air Ukraine
42. Air Astana
43. Uzbekistan Airways
44. Laudamotion
45. Discover Airlines
46. Edelweiss
47. Neos
48. SmartLynx
49. Icelandair
50. Play
51. Buzz
52. Eurolot
53. Malév
54. Centralwings
55. Aeroflot
56. Royal Air Maroc

### K0304_02 – Wymień producenta lub model samolotu, którym lata się nad Europą Środkową lub Ukrainą.
Granice: Liczy się producent samolotów (firma) albo konkretny model samolotu pasażerskiego lub sławny samolot, widziany w tym regionie. Nie liczą się linie lotnicze ani lotniska.
Osnovni popis: Airbus; Boeing; Airbus A320; Boeing 737; Airbus A321; Airbus A330; Airbus A350; Airbus A380; Boeing 777; Boeing 787; Boeing 767; Boeing 757; Embraer; Embraer E190; ATR; Bombardier; Bombardier Q400; Antonov; Antonov An-2; Antonov An-225 Mriya; Tupolev; Tupolev Tu-154; Iljuszyn; Sukhoi Superjet; Jakowlew
Novi:
1. Boeing 737 MAX
2. Airbus A319
3. Airbus A220
4. Airbus A321neo
5. Airbus A320neo
6. Airbus A340
7. Boeing 747
8. Boeing 737-800
9. Embraer 175
10. Embraer 195
11. Fokker 100
12. Fokker
13. Cessna
14. Cessna Citation
15. Piper
16. Learjet
17. Gulfstream
18. PZL
19. PZL-104 Wilga (Wilga)
20. PZL M28
21. Antonov An-24 (An-24)
22. Antonov An-26 (An-26)
23. Antonov An-124 Rusłan (An-124)
24. Antonov An-148 (An-148)
25. Tupolev Tu-134 (Tu-134)
26. Iljuszyn Ił-62 (Ił-62)
27. Iljuszyn Ił-76 (Ił-76)
28. Iljuszyn Ił-18 (Ił-18)
29. Jakowlew Jak-40 (Jak-40)
30. Let L-410 (L-410 Turbolet)
31. Aero L-39 Albatros (L-39)
32. Aero Vodochody
33. Zlín (Zlín Z-142)
34. Concorde
35. Airbus Beluga
36. McDonnell Douglas
37. McDonnell Douglas MD-80 (MD-80)
38. Douglas DC-3 (DC-3)
39. Douglas DC-9 (DC-9)
40. Douglas DC-10 (DC-10)
41. Lockheed
42. BAe 146
43. Dassault Falcon
44. Pilatus
45. Saab 340
46. Dornier 328
47. Comac C919

### K0402_02 – Podaj wąwóz, kanion lub jaskinię turystyczną w regionie (Czechy, Polska, Słowacja, Węgry, Ukraina).
Granice: Naturalne wąwozy, kaniony i jaskinie, które są udostępnione turystom. Sztuczne tunele, kopalnie i podziemia wykute przez ludzi się nie liczą.
Osnovni popis: Dobšinská ľadová jaskyňa; Demänovská jaskyňa; Domica; Belianska jaskyňa; Baradla; Macocha; Punkevní jeskyně; Optymistychna; Przełom Dunajca; Wąwóz Homole; Wąwóz Ojcowski; Edmundova soutěska; Hornádska tiesňava; Suchá Belá; Szalajka-völgy; Ochtinská aragonitová jaskyňa; Jasovská jaskyňa; Pál-völgyi-barlang
Novi:
1. Jaskinia Raj
2. Jaskinia Niedźwiedzia
3. Jaskinia Mroźna
4. Jaskinia Wierzchowska
5. Jaskinia Łokietka
6. Jaskinia Ciemna
7. Jaskinia Mylna
8. Jaskinia Nietoperzowa
9. Korzeniowy Dół
10. Kateřinská jeskyně
11. Sloupsko-šošůvské jeskyně
12. Balcarka
13. Býčí skála
14. Javoříčské jeskyně
15. Mladečské jeskyně
16. Koněpruské jeskyně
17. Zbrašovské aragonitové jeskyně
18. Chýnovská jeskyně
19. Divoká soutěska
20. Harmanecká jaskyňa
21. Važecká jaskyňa
22. Bystrianska jaskyňa
23. Gombasecká jaskyňa
24. Jánošíkove diery
25. Piecky
26. Sokolia dolina
27. Kláštorská roklina
28. Veľký Sokol
29. Zejmarská roklina
30. Szemlő-hegyi-barlang
31. Anna-barlang
32. Szent István-barlang
33. Vass Imre-barlang
34. Rám-szakadék
35. Tapolcai-tavasbarlang
36. Mátyás-hegyi-barlang
37. Jaskinia Kryształowa (Krystalna)
38. Verteba (Jaskinia Verteba)
39. Kanion Dniestru
40. Kanion Smotryczański (Smotrych)
41. Kanion Bukski (Buky)

### K0403_02 – Wymień półwysep lub przylądek na terenie Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Tylko nazwane półwyspy i przylądki. Wyspy się nie liczą. Mierzeje (wąskie piaszczyste pasy lądu) się nie liczą.
Osnovni popis: Krym; Półwysep Helski; Półwysep Kerczeński; Przylądek Rozewie; Tihany; Półwysep Tarchankut; Przylądek Kazantyp; Przylądek Chersonez; Przylądek Fiolent
Novi:
1. Półwysep Oksywski
2. Cypel Rewski
3. Przylądek Sarycz (Sarych)
4. Przylądek Aja (Aya)
5. Przylądek Meganom
6. Przylądek Opuk
7. Przylądek Chauda
8. Półwysep Czonharski

### K0404_01 – Wymień znany las lub obszar leśny (nazwany) w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczą się nazwane lasy, puszcze i regiony leśne; pojedyncze drzewa i parki (także parki narodowe) się nie liczą.
Osnovni popis: Puszcza Białowieska; Puszcza Kampinoska; Puszcza Augustowska; Puszcza Notecka; Bory Tucholskie; Puszcza Knyszyńska; Křivoklátsko; Třeboňsko; Gemenci-erdő; Ipolyerdő
Novi:
1. Puszcza Piska
2. Puszcza Solska
3. Puszcza Zielonka
4. Puszcza Bukowa
5. Puszcza Goleniowska
6. Puszcza Wkrzańska
7. Puszcza Drawska
8. Puszcza Darżlubska
9. Puszcza Borecka
10. Puszcza Romincka
11. Puszcza Niepołomicka
12. Puszcza Sandomierska
13. Puszcza Biała
14. Puszcza Rzepińska
15. Lasy Janowskie
16. Las Wolski
17. Las Bielański
18. Las Kabacki
19. Lasy Spalskie
20. Český les
21. Brdy
22. Bakony
23. Zselic
24. Pilis
25. Börzsöny
26. Stužica
27. Havešová
28. Rožok
29. Dobročský prales
30. Badínsky prales
31. Uholka-Szyrokyj Łuh (Uholka)
32. Las Hołosiejewski
33. Czarny Las
34. Szacka Puszcza

### K0404_02 – Wymień nazwaną dolinę (rzeczną lub górską) w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczą się tylko nazwane doliny; całe regiony i pasma górskie się nie liczą.
Osnovni popis: Dolina Wisły; Dolina Odry; Dolina Wełtawy; Dolina Łaby; Dolina Dunaju; Dolina Tisy; Dolina Kościeliska; Dolina Chochołowska; Dolina Strążyska; Dolina Prądnika; Dolina Dunajca; Dolina Vrátna; Dolina Demänovská; Dolina Hornádu; Dolina Tichá; Dolina Szalajka
Novi:
1. Dolina Pięciu Stawów Polskich
2. Dolina Rybiego Potoku
3. Dolina Białego
4. Dolina Jaworzynka
5. Dolina Suchej Wody
6. Dolina Gąsienicowa
7. Dolina Waksmundzka
8. Dolina Miętusia
9. Dolina Małej Łąki
10. Dolina Lejowa
11. Dolina Kondratowa
12. Dolina Roztoki
13. Dolina Starorobociańska
14. Dolina Pańszczycy
15. Dolina Za Bramką
16. Dolina Tomanowa
17. Dolina Jarząbcza
18. Dolina Białki
19. Dolina Popradu
20. Dolina Sanu
21. Dolina Dniestru
22. Dolina Bugu
23. Dolina Narwi
24. Dolina Biebrzy
25. Dolina Warty
26. Dolina Nysy
27. Dolina Pilicy
28. Dolina Bobru
29. Dolina Noteci
30. Dolina Morawy
31. Dolina Ohře
32. Dolina Berounki
33. Dolina Sázavy
34. Dolina Hronu
35. Dolina Váhu
36. Dolina Nitry
37. Veľká Studená dolina (Dolina Wielka Zimna)
38. Mlynická dolina (Dolina Młynicka)
39. Dolina Kôprová (Dolina Kopowa)
40. Dolina Furkotská
41. Dolina Mengusovská
42. Velická dolina (Dolina Wielicka)
43. Dunakanyar (Zakole Dunaju)
44. Szépasszony-völgy (Dolina Pięknych Pań)
45. Dolina Prutu
46. Dolina Czeremoszu
47. Dolina Dniepru
48. Dolina Desny
49. Dolina Doniecka
50. Dolina Narcyzów

### K0405_02 – Wymień chroniony obszar w tym regionie, który nie jest parkiem narodowym.
Granice: Nazwa parku krajobrazowego, obszaru chronionego krajobrazu (CHKO), rezerwatu biosfery lub podobnego obszaru; nie park narodowy.
Osnovni popis: Biele Karpaty; Malé Karpaty; Beskidy; Jeseníky; Český kras; Křivoklátsko; Park Krajobrazowy Orlich Gniazd; Mazurski Park Krajobrazowy; Karpacki Rezerwat Biosfery; Park Krajobrazowy Puszczy Knyszyńskiej; Ponitrie; Strážovské vrchy; Blanský les
Novi:
1. Suwalski Park Krajobrazowy
2. Wdzydzki Park Krajobrazowy
3. Kaszubski Park Krajobrazowy
4. Trójmiejski Park Krajobrazowy
5. Nadmorski Park Krajobrazowy
6. Park Krajobrazowy Dolina Baryczy
7. Park Krajobrazowy Gór Sowich
8. Nadnidziański Park Krajobrazowy (Ponidzie)
9. Park Krajobrazowy Beskidu Małego
10. Żywiecki Park Krajobrazowy
11. Park Krajobrazowy Beskidu Śląskiego
12. Park Krajobrazowy Doliny Dolnej Wisły
13. Park Krajobrazowy Doliny Sanu
14. Park Krajobrazowy Gór Słonnych
15. Park Krajobrazowy Cisna-Wetlina
16. Rezerwat Biosfery Polesie Zachodnie
17. Rezerwat Biosfery Tatry
18. Rezerwat Biosfery Babia Góra
19. CHKO Český ráj (Czeski Raj)
20. CHKO Jizerské hory (Góry Izerskie)
21. CHKO Orlické hory (Góry Orlickie)
22. CHKO Žďárské vrchy
23. CHKO Pálava (Pálava)
24. CHKO Blaník
25. CHKO Kokořínsko
26. CHKO Lužické hory
27. CHKO Poodří
28. CHKO Litovelské Pomoraví
29. CHKO Moravský kras (Morawski Kras)
30. CHKO Labské pískovce
31. CHKO České středohoří
32. CHKO Slavkovský les
33. CHKO Broumovsko
34. CHKO Poľana
35. CHKO Cerová vrchovina
36. CHKO Dunajské luhy
37. CHKO Horná Orava
38. CHKO Kysuce
39. CHKO Latorica
40. CHKO Vihorlat
41. CHKO Štiavnické vrchy
42. CHKO Záhorie
43. Pilis Bioszféra Rezervátum
44. Rezerwat Biosfery Czarnomorski (Black Sea Biosphere Reserve)
45. Rezerwat Biosfery Askania Nowa (Askania-Nova)
46. Rezerwat Biosfery Delta Dunaju
47. Rezerwat Kaniw
48. Rezerwat Medobory

### K0502_01 – Wymień miasto w Europie, do którego ludzie z Polski, Czech, Słowacji, Węgier lub Ukrainy chętnie jeżdżą na weekendowy wyjazd (city break).
Granice: Nie kraje, tylko miasta. Liczy się każde miasto w Europie, również w krajach regionu, jeśli ludzie stamtąd jeżdżą tam na weekend.
Osnovni popis: Wiedeń; Budapeszt; Praga; Kraków; Berlin; Paryż; Rzym; Barcelona; Londyn; Amsterdam; Kijów; Lwów; Bratysława; Wenecja; Lizbona; Ateny; Florencja; Madryt; Monachium; Drezno; Brno; Kopenhaga; Lublana; Dubrownik
Novi:
1. Gdańsk
2. Wrocław
3. Poznań
4. Warszawa
5. Wilno
6. Ryga
7. Tallin
8. Sztokholm
9. Oslo
10. Helsinki
11. Edynburg
12. Dublin
13. Manchester
14. Bruksela
15. Brugia
16. Antwerpia
17. Rotterdam
18. Hamburg
19. Kolonia
20. Frankfurt
21. Norymberga
22. Zurych
23. Genewa
24. Mediolan
25. Neapol
26. Turyn
27. Bolonia
28. Werona
29. Piza
30. Palermo
31. Walencja
32. Sewilla
33. Porto
34. Malaga
35. Palma
36. Walleta (Valletta)
37. Split
38. Zagrzeb
39. Sarajewo
40. Belgrad
41. Sofia
42. Bukareszt
43. Stambuł
44. Saloniki
45. Nicea
46. Lyon
47. Marsylia
48. Bordeaux
49. Strasburg
50. Luksemburg
51. Salzburg
52. Innsbruck
53. Graz
54. Košice
55. Ołomuniec
56. Český Krumlov (Czeski Krumlow)
57. Karlowe Wary
58. Pilzno
59. Sopot
60. Odessa
61. Eger
62. Szeged
63. Debreczyn
64. Pecz
65. Sopron

### K0601_01 – Wymień ręczne narzędzie ogrodowe lub polowe, którym się kopie, grabi, tnie lub zbiera.
Granice: Liczy się narzędzie używane ręcznie w ogrodzie lub na polu. Nie liczą się narzędzia z silnikiem (kosiarka, kosa spalinowa, piła spalinowa) ani maszyny rolnicze.
Osnovni popis: Łopata; Motyka; Grabie; Szpadel; Widły; Sekator; Kosa; Sierp; Nożyce do żywopłotu; Grabki; Łopatka ogrodnicza; Rydel; Cep
Novi:
1. Kilof
2. Siekiera
3. Piła ręczna
4. Piła do gałęzi
5. Nożyce do gałęzi
6. Nożyce do trawy
7. Kultywator ręczny
8. Pielnik
9. Szufla
10. Motyczka
11. Wyrywacz chwastów
12. Sadzarka
13. Kosiarka ręczna
14. Widły amerykańskie
15. Krawędziarka
16. Sztychówka
17. Pikownik
18. Pazur ogrodowy
19. Haczka
20. Łopata do śniegu

### K0602_02 – Wymień maszynę rolniczą.
Granice: pojazdy i maszyny używane w gospodarstwie rolnym; bez narzędzi ręcznych
Osnovni popis: Traktor; Kombajn; Pług; Siewnik; Opryskiwacz; Przyczepa rolnicza; Brona; Sieczkarnia; Dojarka; Prasa do słomy; Kosiarka rolnicza; Rozrzutnik obornika; Beczkowóz; Kopaczka do ziemniaków
Novi:
1. Kultywator
2. Glebogryzarka
3. Talerzówka
4. Agregat uprawowy
5. Siewnik punktowy
6. Sadzarka do ziemniaków
7. Kosiarka dyskowa
8. Przetrząsacz
9. Zgrabiarka
10. Owijarka do balotów
11. Ładowacz czołowy
12. Ładowacz teleskopowy
13. Wóz paszowy
14. Wał uprawowy
15. Opielacz
16. Rozsiewacz nawozów
17. Młocarnia
18. Kombajn do buraków
19. Kombajn do kukurydzy
20. Wialnia
21. Śrutownik
22. Przyczepa samozbierająca
23. Mulczer
24. Snopowiązałka
25. Sieczkarnia samojezdna
26. Przenośnik ślimakowy
27. Ciągnik gąsienicowy

### K0603_01 – Wymień materiał, którym pokrywa się dach lub zewnętrzną ścianę budynku.
Granice: Materiały pokrycia dachu lub elewacji, np. dachówka, blacha, tynk; nie liczą się farby wewnętrzne, tapety ani konstrukcja nośna.
Osnovni popis: dachówka; blacha trapezowa; blachodachówka; blacha falista; papa; eternit; tynk; cegła klinkierowa; blacha cynkowa; gont; łupek; siding; deska elewacyjna; strzecha; onduline; szkło elewacyjne
Novi:
1. drewno
2. blacha stalowa
3. blacha miedziana
4. blacha powlekana
5. dachówka karpiówka
6. dachówka bitumiczna
7. płyta OSB
8. styropian
9. tynk mineralny
10. tynk silikonowy
11. tynk akrylowy
12. tynk mozaikowy
13. płyta elewacyjna
14. kamień naturalny
15. piaskowiec
16. beton
17. beton architektoniczny
18. cegła
19. panel elewacyjny
20. panele winylowe
21. folia dachowa
22. blacha na rąbek stojący
23. płyty warstwowe
24. dach zielony
25. modrzew

### K0604_01 – Wymień element okuć, zamka lub mechanizmu drzwi albo okna.
Granice: Liczy się każda część okuć, zamka lub mechanizmu drzwi i okien (np. zawias, klamka, wkładka). Nie liczą się całe drzwi, okno, szyba ani narzędzia do montażu.
Osnovni popis: zawias; klamka; gałka; zamek; wkładka; zasuwa; rygiel; zatrzask; łańcuch; wizjer; domykacz; rozwórka
Novi:
1. klucz
2. uszczelka
3. rozeta
4. szyld
5. zaczep
6. blokada
7. zamek patentowy
8. zamek wpuszczany
9. zasuwnica
10. trzpień
11. sprężyna
12. okucia
13. okucie rozwierno-uchylne
14. ogranicznik
15. odbojnik
16. stoper drzwiowy
17. rączka okienna
18. zawias ukryty
19. zapadka
20. zamek elektryczny
21. elektrozaczep
22. kłódka
23. haczyk
24. kołatka
25. antaba
26. skobel

### K0605_01 – Wymień rodzaj budynku według przeznaczenia lub kształtu.
Granice: Liczy się ogólny rodzaj budynku (np. dom, kościół, fabryka); nie liczy się konkretny obiekt z nazwą własną ani część budynku.
Osnovni popis: dom; kościół; fabryka; szkoła; szpital; sklep; hotel; cerkiew; zamek; pałac; dworzec; ratusz; magazyn; garaż; teatr; stadion; blok; kamienica; willa; stodoła; młyn; biurowiec; synagoga; chata; schronisko; kapliczka; wiatrak
Novi:
1. meczet
2. kaplica
3. klasztor
4. katedra
5. bazylika
6. muzeum
7. biblioteka
8. kino
9. przedszkole
10. uniwersytet
11. urząd
12. poczta
13. bank
14. remiza
15. elektrownia
16. huta
17. wieża
18. latarnia morska
19. wieżowiec
20. dom jednorodzinny
21. bliźniak
22. szeregowiec
23. apartamentowiec
24. pawilon
25. hala
26. hangar
27. stajnia
28. obora
29. chlewnia
30. kurnik
31. szopa
32. spichlerz
33. browar
34. piekarnia
35. hala targowa
36. galeria handlowa
37. supermarket
38. stacja benzynowa
39. więzienie
40. sąd
41. twierdza
42. fort
43. bunkier
44. baszta
45. szklarnia
46. altana
47. domek letniskowy
48. leśniczówka
49. basen
50. hala sportowa
51. filharmonia
52. opera
53. motel
54. hostel
55. akademik
56. dom opieki
57. przychodnia
58. apteka
59. dwór

### K0605_02 – Wymień część budynku, z której zbudowany jest dom.
Granice: Liczy się część konstrukcyjna lub element budynku (np. dach, ściana, belka); nie liczą się pomieszczenia, meble ani materiały budowlane.
Osnovni popis: dach; ściana; fundament; okno; drzwi; podłoga; sufit; komin; schody; balkon; belka; rynna; parapet; strop; filar; kolumna; taras; okap; próg; krokiew; nadproże; ganek; framuga; kalenica; gzyms
Novi:
1. ściana działowa
2. fasada
3. elewacja
4. więźba dachowa
5. mur
6. poręcz
7. balustrada
8. podest
9. okiennica
10. ościeżnica
11. wykusz
12. lukarna
13. okno dachowe
14. świetlik
15. rura spustowa
16. attyka
17. weranda
18. ława fundamentowa
19. płyta fundamentowa
20. izolacja
21. wylewka
22. wieniec
23. podciąg
24. płyta stropowa
25. cokół
26. arkada
27. łuk
28. sklepienie
29. kopuła
30. jętka
31. murłat
32. płatew
33. winda
34. szyb windowy
35. stropodach

### K0606_01 – Wymień kolor farby, którą często maluje się ściany w mieszkaniu.
Granice: Liczy się nazwa koloru lub odcienia używana w sklepach z farbami i w domach; nie liczy się nazwa marki ani rodzaj farby (np. lateks, emulsja).
Osnovni popis: biały; szary; beżowy; kremowy; niebieski; zielony; żółty; czerwony; brązowy; czarny; różowy; miętowy; pomarańczowy; kawowy; oliwkowy; musztardowy; turkusowy; łososiowy; grafitowy; ecru
Novi:
1. kość słoniowa
2. waniliowy
3. szałwiowy
4. pistacjowy
5. lawendowy
6. fioletowy
7. liliowy
8. śliwkowy
9. granatowy
10. seledynowy
11. pudrowy róż
12. brzoskwiniowy
13. morelowy
14. złamana biel
15. piaskowy
16. cappuccino
17. czekoladowy
18. karmelowy
19. terakota
20. bordowy
21. wiśniowy
22. malinowy
23. koralowy
24. antracytowy
25. stalowy
26. cytrynowy
27. limonkowy
28. jasnoszary
29. perłowy
30. morski
31. khaki
32. szampański
33. alabaster
34. biel alpejska
35. lniany
36. szarobeżowy
37. greige
38. taupe
39. beton
40. lazurowy
41. szafirowy

### K0606_02 – Wymień tekstylny przedmiot, którym dekoruje się lub wyposaża pokój w domu.
Granice: Liczy się przedmiot z tkaniny do ozdabiania lub wyposażania pomieszczenia; nie liczą się pościel, ręczniki i ubrania.
Osnovni popis: zasłona; firana; dywan; poduszka; obrus; koc; narzuta; chodnik; pled; makata; kapa; serweta; bieżnik; lambrekin; portiera
Novi:
1. roleta rzymska
2. draperia
3. kilim
4. wycieraczka
5. pokrowiec na fotel
6. pokrowiec na sofę
7. zasłona zaciemniająca
8. kotara
9. makrama
10. serwetka koronkowa
11. podkładka pod talerz
12. baldachim
13. dywan shaggy
14. tkanina obiciowa
15. poducha
16. jasiek
17. obicia ścienne

### K0701_01 – Nazwij zawody, których wzywa się do domu, żeby coś naprawić lub zamontować.
Granice: Liczą się rzemieślnicy, którzy przychodzą do mieszkania lub domu naprawić albo zainstalować sprzęt, instalacje lub elementy budynku; nie liczą się sprzedawcy, kurierzy ani pracownicy fabryk.
Osnovni popis: Hydraulik; Elektryk; Kominiarz; Stolarz; Szklarz; Ślusarz; Złota rączka; Dekarz; Murarz; Konserwator; Serwisant AGD; Instalator gazowy; Płytkarz; Spawacz; Montażysta okien; Instalator klimatyzacji; Tynkarz; Zamkarz; Cieśla; Instalator anten
Novi:
1. Malarz
2. Parkieciarz
3. Posadzkarz
4. Monter kuchni
5. Monter mebli
6. Monter drzwi
7. Instalator CO
8. Serwisant kotłów gazowych
9. Serwisant komputerów
10. Informatyk
11. Serwisant telewizorów
12. Monter alarmów
13. Monter domofonów
14. Monter ogrodzeń
15. Brukarz
16. Zdun
17. Blacharz
18. Tapicer
19. Monter rolet
20. Docieplacz
21. Instalator fotowoltaiki
22. Monter pomp ciepła
23. Gipsiarz
24. Elektronik

### K0702_01 – Wymień chorobę lub dolegliwość, na którą wiele osób choruje lub cierpi.
Granice: Liczy się nazwa choroby lub powszechnej dolegliwości znana w całym regionie; nie liczą się objawy same w sobie (np. kaszel, gorączka), rzadkie zespoły ani nazwy z medycyny specjalistycznej.
Osnovni popis: Grypa; Przeziębienie; Angina; Zapalenie oskrzeli; Zapalenie płuc; Astma; Cukrzyca; Nadciśnienie; Migrena; Alergia; Zapalenie ucha; Zapalenie pęcherza; Kamica nerkowa; Choroba wrzodowa; Refluks; Anemia; Zapalenie wyrostka robaczkowego; Ospa wietrzna; Odra; Świnka; Różyczka; Opryszczka; Zapalenie spojówek; Hemoroidy; Depresja; Zapalenie zatok; Podagra; Reumatyzm; Udar; Zawał serca; Nowotwór; Półpasiec; Żółtaczka; Biegunka; Kurza ślepota
Novi:
1. Katar
2. Zapalenie gardła
3. Zapalenie krtani
4. Zapalenie stawów
5. Artroza (Choroba zwyrodnieniowa stawów)
6. Osteoporoza
7. Rwa kulszowa
8. Dyskopatia
9. Skolioza
10. Nadczynność tarczycy
11. Niedoczynność tarczycy
12. Choroba Hashimoto
13. Otyłość
14. Miażdżyca
15. Arytmia
16. Niewydolność serca
17. Choroba wieńcowa
18. Żylaki
19. Zakrzepica
20. COVID-19 (Covid)
21. Zapalenie wątroby
22. Salmonelloza
23. Zatrucie pokarmowe
24. Nietolerancja laktozy
25. Celiakia
26. Zespół jelita drażliwego
27. Zapalenie trzustki
28. Kamica żółciowa
29. Zapalenie żołądka
30. Grypa żołądkowa
31. Szkarlatyna
32. Krztusiec (Koklusz)
33. Tężec
34. Borelioza
35. Kleszczowe zapalenie mózgu
36. Gruźlica
37. Trądzik
38. Łuszczyca
39. Egzema (Atopowe zapalenie skóry)
40. Grzybica
41. Świerzb
42. Wszawica
43. Owsica
44. Pleśniawki
45. Próchnica
46. Paradontoza
47. Zapalenie dziąseł
48. Jaskra
49. Zaćma
50. Krótkowzroczność
51. Dalekowzroczność
52. Astygmatyzm
53. Przerost prostaty
54. Zapalenie nerek
55. Infekcja dróg moczowych
56. Bezsenność
57. Zespół cieśni nadgarstka
58. Stwardnienie rozsiane
59. Choroba Parkinsona
60. Choroba Alzheimera
61. Padaczka
62. Nerwica
63. Zaburzenia lękowe
64. Zapalenie opon mózgowych
65. Wścieklizna
66. Sepsa
67. HIV (AIDS)
68. Białaczka
69. Rak płuc
70. Rak piersi

### K0702_02 – Wymień przyrząd lub urządzenie, którego używa lekarz lub pielęgniarka.
Granice: Liczy się konkretne narzędzie lub aparat medyczny; nie liczą się leki, materiały opatrunkowe, meble ani nazwy badań.
Osnovni popis: Stetoskop; Termometr; Strzykawka; Skalpel; Ciśnieniomierz; Pęseta; Nożyczki chirurgiczne; Inhalator; Wenflon; Respirator; Defibrylator; Pulsoksymetr; Glukometr; Laryngoskop; Otoskop; Oftalmoskop; Młoteczek neurologiczny; Ssak
Novi:
1. Elektrokardiograf (EKG)
2. Ultrasonograf (USG)
3. Aparat rentgenowski (Rentgen)
4. Tomograf
5. Rezonans magnetyczny
6. Kroplówka
7. Stojak na kroplówkę
8. Igła
9. Cewnik
10. Pompa infuzyjna
11. Kleszczyki
12. Peany
13. Lampa operacyjna
14. Maska tlenowa
15. Aparat do znieczulenia
16. Koncentrator tlenu
17. Butla tlenowa
18. Ambu (Worek samorozprężalny)
19. Rurka intubacyjna
20. Aspirator
21. Spirometr
22. Dermatoskop
23. Endoskop
24. Gastroskop
25. Kolonoskop
26. Igła chirurgiczna
27. Lancetka
28. Wziernik
29. Szpatułka
30. Kamerton
31. Audiometr
32. Lampa szczelinowa
33. Waga lekarska
34. Wzrostomierz
35. Nosze
36. Kardiomonitor
37. Monitor funkcji życiowych
38. Inkubator
39. Sterylizator
40. Autoklaw
41. Probówka
42. Holter

### K0703_01 – Wymień zawód, który dawniej był bardzo powszechny, a dziś prawie zniknął lub jest rzadki.
Granice: Zawód wykonywany powszechnie na tych terenach dawniej, dziś rzadki lub nieistniejący; nie liczą się zawody, które nadal są powszechne.
Osnovni popis: Woźnica; Lampiarz; Kat; Telegrafista; Praczka; Flisak; Nocny stróż; Cyrulik; Szmaciarz; Lodziarz
Novi:
1. Kowal
2. Szewc
3. Kołodziej
4. Bednarz
5. Garncarz
6. Powroźnik
7. Młynarz
8. Dróżnik
9. Palacz
10. Mleczarz
11. Woziwoda
12. Pastuch
13. Pocztylion
14. Goniec
15. Maszynistka
16. Telefonistka
17. Stenotypistka
18. Zecer
19. Introligator
20. Litograf
21. Pucybut
22. Szlifierz noży
23. Druciarz
24. Domokrążca
25. Latarnik
26. Stróż domowy
27. Służąca
28. Mamka
29. Guwernantka
30. Lokaj
31. Kamerdyner
32. Skryba
33. Kopista

### K0703_02 – Wymień rzemiosło, którego zawód polega na wytwarzaniu, szyciu lub naprawie tkanin, ubrań lub dywanów.
Granice: Zawód rzemieślniczy związany z tkaniną, odzieżą, nakryciami głowy lub dywanami; nie liczą się zawody fabryczne ani sprzedaż gotowych wyrobów.
Osnovni popis: Krawiec; Tkacz; Kuśnierz; Hafciarz; Kapelusznik; Farbiarz; Dywaniarz; Pończosznik; Koronkarka; Filcarz; Rękawiczkarz; Sukiennik
Novi:
1. Bieliźniarka
2. Gorseciarz
3. Czapnik
4. Pasamonik
5. Dziewiarz
6. Dziewiarka
7. Prządka
8. Folusznik
9. Tapicer
10. Haftarka
11. Szydełkarka
12. Krojczy
13. Reperator odzieży
14. Kożusznik

### K0705_01 – Wymień dział lub stanowisko, które istnieje w firmie.
Granice: Działy firmy i nazwy stanowisk w firmie (np. kadry, sprzedaż, prezes); nie liczą się zawody, których główną pracą są pieniądze lub rachunki.
Osnovni popis: dział kadr; dział sprzedaży; marketing; dział IT; dział prawny; prezes; dyrektor; kierownik; sekretarka; asystent; recepcjonista; dział obsługi klienta; logistyka; magazynier; dział zakupów; dział produkcji; dział jakości; kierownik projektu; handlowiec; rzecznik prasowy; zarząd; rada nadzorcza; praktykant; portier; woźny
Novi:
1. dział finansowy (finanse)
2. dział księgowości (księgowość)
3. dział HR (zasoby ludzkie)
4. dział badań i rozwoju (R&D)
5. dział administracji (administracja)
6. dział kontroli jakości
7. dział reklamacji
8. dział eksportu
9. dział planowania
10. dział serwisu (serwis)
11. dział bezpieczeństwa
12. dział windykacji
13. dział nieruchomości
14. dział zaopatrzenia
15. dział transportu
16. dział szkoleń
17. dział projektowy
18. dział technologiczny
19. dział controllingu (controlling)
20. dział zgodności (compliance)
21. dział BHP (BHP)
22. dyrektor handlowy
23. dyrektor finansowy (CFO)
24. dyrektor techniczny (CTO)
25. wiceprezes (wicedyrektor)
26. właściciel
27. kierownik zmiany
28. brygadzista
29. specjalista
30. konsultant
31. koordynator
32. analityk
33. księgowy
34. inspektor
35. administrator
36. pracownik biurowy
37. kierowca
38. operator maszyn
39. dział innowacji
40. dział sprzedaży zagranicznej
41. dział PR
42. kontroler jakości
43. koordynator projektu
44. dział obsługi prawnej

### K0705_02 – Wymień dokument lub formularz, którego firmy lub ludzie używają w sprawach biznesowych.
Granice: Dokumenty i formularze w firmach oraz w kontaktach handlowych i pracowniczych; nie liczą się przedmioty biurowe ani zawody.
Osnovni popis: faktura; umowa; paragon; zamówienie; oferta; CV; list motywacyjny; pełnomocnictwo; protokół; zaświadczenie; wniosek; potwierdzenie przelewu; proforma; aneks; umowa o pracę; wyciąg bankowy; list przewozowy; weksel
Novi:
1. dowód wpłaty
2. umowa o dzieło
3. umowa najmu
4. umowa sprzedaży
5. umowa kredytowa
6. umowa spółki
7. regulamin
8. polecenie przelewu
9. nota księgowa
10. faktura korygująca
11. rachunek za usługę
12. oświadczenie
13. deklaracja podatkowa (PIT)
14. formularz PIT
15. zeznanie podatkowe
16. zwolnienie lekarskie
17. świadectwo pracy
18. karta wynagrodzeń
19. lista płac
20. pasek wypłaty
21. wypowiedzenie
22. podanie
23. reklamacja
24. zgłoszenie reklamacyjne
25. gwarancja (karta gwarancyjna)
26. protokół zdawczo-odbiorczy
27. dowód dostawy
28. WZ (wydanie zewnętrzne)
29. zapytanie ofertowe
30. kosztorys
31. zlecenie
32. delegacja (polecenie wyjazdu służbowego)
33. rozliczenie delegacji
34. notatka służbowa
35. sprawozdanie finansowe
36. bilans
37. KRS (wypis z KRS)
38. NIP
39. list intencyjny
40. referencje
41. akt notarialny
42. oświadczenie o dochodach
43. formularz zgłoszeniowy
44. rachunek-faktura
45. nota odsetkowa
46. karta czasu pracy

### K0706_01 – Wymień część lub urządzenie komputera albo telefonu.
Granice: Liczy się fizyczna część sprzętu (wewnętrzna lub zewnętrzna) komputera albo telefonu. Nie liczą się programy, systemy operacyjne, marki ani usługi.
Osnovni popis: procesor; pamięć RAM; dysk twardy; dysk SSD; karta graficzna; płyta główna; zasilacz; wentylator; monitor; klawiatura; mysz; głośniki; karta dźwiękowa; bateria; wyświetlacz; aparat; karta SIM; mikrofon; napęd optyczny; karta sieciowa; touchpad; bateria pastylkowa; kondensator
Novi:
1. kamera internetowa (kamerka)
2. port USB (USB)
3. słuchawki
4. drukarka
5. skaner
6. router
7. pendrive
8. dysk zewnętrzny
9. radiator
10. obudowa
11. gniazdo słuchawkowe
12. gniazdo ładowania
13. złącze HDMI (HDMI)
14. przycisk zasilania
15. czytnik kart
16. czytnik linii papilarnych
17. karta pamięci (microSD)
18. modem
19. karta Wi-Fi
20. moduł Bluetooth
21. BIOS
22. pamięć flash
23. tacka na kartę SIM
24. kamera przednia
25. flesz (lampa błyskowa)
26. czujnik zbliżeniowy
27. żyroskop
28. akcelerometr
29. NFC (moduł NFC)
30. antena
31. joystick
32. gamepad
33. tablet graficzny
34. projektor
35. zawias
36. pad dotykowy
37. przycisk głośności
38. wtyk jack
39. pasta termoprzewodząca
40. karta wideo
41. pamięć podręczna (cache)

### K0706_02 – Wymień typ pliku komputerowego (rozszerzenie lub rodzaj pliku).
Granice: Liczy się nazwa lub rozszerzenie typu pliku, np. dokument, obraz, dźwięk, film, archiwum. Nie liczą się nazwy programów, marki ani pojedyncze wersje oprogramowania.
Osnovni popis: PDF; DOCX; DOC; XLSX; XLS; JPG; PNG; GIF; MP3; MP4; WAV; ZIP; RAR; TXT; EXE; HTML; CSV; PPTX; AVI; MKV; SVG; BMP; MOV; ISO; APK
Novi:
1. ODT
2. RTF
3. PPT
4. ODS
5. TIFF
6. WEBP
7. HEIC
8. RAW
9. PSD
10. AI
11. WMA
12. FLAC
13. OGG
14. AAC
15. M4A
16. MIDI (MID)
17. WMV
18. FLV
19. WEBM
20. MPEG (MPG)
21. 3GP
22. 7Z
23. TAR
24. GZ
25. JSON
26. XML
27. CSS
28. JS
29. PHP
30. PY
31. BAT
32. DLL
33. DMG
34. MSI
35. INI
36. LOG
37. DAT
38. SQL
39. TMP
40. EPUB
41. MOBI
42. TTF
43. DWG
44. STL
45. OBJ
46. PPS
47. MSG
48. EML
49. DOCM
50. XLSM
51. BIN
52. DOT

### K0801_02 – Podaj markę sprzętu AGD, która jest sprzedawana w całym regionie Europy Środkowej i Ukrainy.
Granice: Tylko nazwy marek urządzeń gospodarstwa domowego (np. pralki, lodówki, odkurzacze); nie liczą się sklepy ani sieci handlowe.
Osnovni popis: Bosch; Samsung; LG; Philips; Siemens; Electrolux; Whirlpool; Beko; Tefal; Zelmer; Amica; Gorenje; Zanussi; Indesit; Ariston; Hansa; Candy; Miele; AEG; Kenwood; Braun; Rowenta; Moulinex; Sharp; Panasonic; Mora; Hotpoint; Smeg; Scarlett; Vitek; Sencor; Ardesto
Novi:
1. Bauknecht
2. De'Longhi (DeLonghi)
3. Krups
4. Dyson
5. Karcher (Kärcher)
6. Thomas
7. Vorwerk (Kobold)
8. Severin
9. Russell Hobbs
10. Remington
11. Babyliss
12. Hoover
13. Daewoo
14. Haier
15. Hisense
16. Midea
17. Xiaomi
18. Roborock
19. iRobot (Roomba)
20. Concept
21. ETA
22. Tesla
23. Liebherr
24. Franke
25. Teka
26. Bomann
27. Clatronic
28. Black+Decker (Black&Decker)
29. Nilfisk
30. Neff
31. Grundig
32. Blaupunkt
33. WMF
34. Nutribullet
35. Atlant
36. Bergner
37. Polaris
38. Redmond
39. Vestel
40. Orava
41. Lauben

### K0802_01 – Wymień potrawę, którą smażysz na patelni.
Granice: Liczy się jedzenie (danie lub składnik), które typowo smaży się na patelni; nie liczą się całe przepisy, sposoby obróbki ani naczynia kuchenne.
Osnovni popis: jajka; kotlet schabowy; naleśniki; placki ziemniaczane; cebula; boczek; kiełbasa; sznycel; omlet; pieczarki; kotlet mielony; ryba; kurczak; grzanki; syrniki; cukinia; papryka
Novi:
1. kotlet drobiowy
2. filet z ryby
3. dorsz
4. łosoś
5. panierowany dorsz
6. frytki
7. placki z cukinii
8. placki drożdżowe
9. racuchy
10. pancakes
11. tosty
12. parówki
13. kaszanka
14. mięso mielone
15. bitki
16. kotlety z indyka
17. indyk
18. nuggetsy
19. krokiety
20. leczo
21. smażone ziemniaki
22. smażony ser
23. camembert
24. halloumi
25. oscypek
26. fasolka szparagowa
27. bakłażan
28. wątróbka
29. żeberka
30. kurki
31. borowiki
32. grzyby
33. sadzone
34. tortilla
35. czeburieki
36. langosz
37. placki kartoflane
38. smažený sýr
39. kurczak w panierce
40. steki
41. stek
42. krewetki
43. mielone
44. pulpety
45. kotlet pożarski
46. kotlet po kijowsku
47. kotlet de volaille

### K0802_02 – Wymień potrawę, którą gotujesz w wodzie.
Granice: Liczy się jedzenie (składnik lub danie), które gotuje się w wodzie lub na wolnym ogniu; nie liczą się całe przepisy, sposoby gotowania ani naczynia.
Osnovni popis: ziemniaki; jajka; makaron; ryż; pierogi; rosół; fasola; kluski; kopytka; barszcz; kasza gryczana; owsianka; groch; pyzy; wareniki; buraki; kapusta; kiełbasa; szynka; wołowina; kasza manna
Novi:
1. makaron penne
2. kluski leniwe
3. uszka
4. kasza jaglana
5. kasza jęczmienna
6. kasza pęczak
7. kukurydza
8. kalafior
9. brokuły
10. marchew
11. szparagi
12. groszek
13. fasolka szparagowa
14. bób
15. soczewica
16. ciecierzyca
17. żurek
18. krupnik
19. flaki
20. zupa ogórkowa
21. zupa pomidorowa
22. zupa grzybowa
23. kapuśniak
24. grochówka
25. jarzynowa
26. botwinka
27. chłodnik
28. barszcz ukraiński
29. kasza bulgur
30. kuskus
31. komosa ryżowa (quinoa)
32. ziemniaki w mundurkach
33. jajka na miękko
34. jajka w koszulkach
35. kukurydza w kolbie
36. barszcz biały

### K0803_01 – Wymień warzywo, które często uprawia się w przydomowym ogródku.
Granice: Liczą się warzywa w kuchennym znaczeniu; nie liczą się zioła (np. pietruszka liściowa, bazylia, koperek) ani owoce drzew i krzewów.
Osnovni popis: marchew; ziemniak; cebula; czosnek; pomidor; ogórek; papryka; cukinia; dynia; kapusta; kalafior; brokuł; sałata; szpinak; fasola; groszek; burak; rzodkiewka; seler; por; pietruszka korzeniowa; kapusta pekińska; botwinka; jarmuż; bakłażan; kukurydza cukrowa; kalarepa; bób; topinambur
Novi:
1. ogórek gruntowy
2. cebula dymka
3. szczypiorek
4. szparagi
5. brukselka
6. kapusta czerwona
7. kapusta włoska
8. rzepa
9. brukiew
10. pasternak
11. chrzan
12. endywia
13. roszponka
14. rukola
15. sałata lodowa
16. sałata rzymska
17. szczaw
18. rabarbar
19. patison
20. dynia piżmowa
21. dynia hokkaido
22. batat
23. fasola wielokwiatowa
24. seler naciowy
25. fenkuł
26. koper włoski
27. pietruszka naciowa
28. marchew karotka
29. cebula szalotka
30. papryka ostra
31. papryczka chilli
32. ziemniak młody
33. pomidor koktajlowy
34. pomidor cherry
35. ogórek szklarniowy

### K0803_02 – Wymień drzewo owocowe lub krzew jagodowy, który rośnie w ogrodzie.
Granice: Liczą się tylko drzewa i krzewy z jadalnymi owocami; nie liczą się warzywa, zioła ani zielne rośliny (np. truskawka).
Osnovni popis: jabłoń; grusza; śliwa; wiśnia; czereśnia; porzeczka czarna; porzeczka czerwona; malina; agrest; morela; brzoskwinia; orzech włoski; jeżyna; leszczyna; porzeczka biała; aronia; borówka wysoka; mirabelka; czarny bez; pigwa; morwa; dereń jadalny; figa
Novi:
1. śliwa mirabelka
2. renklody (renkloda)
3. śliwa węgierka (węgierka)
4. nektarynka
5. winorośl (winogrono)
6. kiwi
7. aktinidia
8. borówka brusznica
9. żurawina
10. jagoda kamczacka
11. jagoda goji
12. rokitnik
13. głóg
14. jarzębina
15. dzika róża
16. róża jabłkowata
17. bez czarny
18. kasztan jadalny
19. migdałowiec (migdał)
20. pigwowiec
21. japońska pigwa
22. derenie
23. tarnina
24. porzeczka złota
25. porzeczka
26. malina jesienna
27. jeżyna bezkolcowa
28. borówka
29. aronia czarnoowocowa
30. rokitnik zwyczajny
31. śliwa ałycza
32. ałycza

### K0804_01 – Wymień meble lub stałe elementy wyposażenia kuchni albo jadalni w domach w naszym regionie.
Granice: Tylko meble i stałe elementy kuchni lub jadalni; bez sprzętów AGD, naczyń i tekstyliów.
Osnovni popis: stół; krzesło; szafka kuchenna; blat; zlewozmywak; kredens; witryna; wyspa kuchenna; okap; stolik; ława; taboret; spiżarnia
Novi:
1. regał
2. półka
3. szafka stojąca
4. szafka pod zlewem
5. szuflada
6. komoda
7. barek
8. stołek barowy
9. krzesło barowe
10. ławka
11. narożnik
12. kanapa kuchenna
13. sofa
14. fotel
15. stół rozkładany
16. stół okrągły
17. witryna szklana
18. serwantka
19. gablota
20. zabudowa kuchenna
21. kuchnia na wymiar
22. szafa spiżarniana
23. wieszak
24. lada
25. półwysep
26. szafka narożna
27. bateria kuchenna
28. kran
29. ława kuchenna

### K0804_02 – Wymień przedmioty, które w domach w naszym regionie wiesza się na ścianach albo stawia jako ozdoby.
Granice: Tylko przedmioty dekoracyjne; nie meble, nie sprzęty użytkowe i nie rośliny.
Osnovni popis: obraz; lustro; wazon; zegar ścienny; plakat; figurka; świecznik; fotografia w ramce; gobelin; poduszka dekoracyjna; talerz dekoracyjny; rushnyk; pisanka
Novi:
1. rzeźba
2. obraz olejny
3. ikona
4. krzyż
5. krucyfiks
6. różaniec
7. święty obrazek
8. kwietnik
9. ramka
10. ramka na zdjęcia
11. kolaż
12. mapa
13. globus
14. kalendarz ścienny
15. zegar kuchenny
16. zegar kominkowy
17. zegar z kukułką
18. bibelot
19. pamiątka
20. magnes na lodówkę
21. świeczka
22. świece
23. lampion
24. kandelabr
25. rzeźba z drewna
26. ceramika
27. figurka porcelanowa
28. porcelana
29. kryształ
30. kryształowy wazon
31. koronka
32. serweta
33. dywanik ścienny
34. dywan ścienny
35. kilim
36. gobelin ścienny
37. wianek
38. wieniec
39. girlanda
40. łapacz snów
41. maska
42. poroże
43. trofeum
44. trofea myśliwskie
45. haftowany obrazek
46. haft
47. szopka
48. wycinanka
49. malowanka
50. kraszanka
51. obraz na płótnie
52. zdjęcie rodzinne
53. portret
54. obrazek
55. witraż
56. tryptyk
57. rozeta
58. mozaika

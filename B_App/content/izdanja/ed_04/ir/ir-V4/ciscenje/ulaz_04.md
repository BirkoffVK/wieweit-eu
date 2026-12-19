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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\ciscenje\izlaz_04.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K2304_01 – Wymień reformatora lub rewolucjonistę, który zmienił społeczeństwo lub politykę na obszarze dzisiejszej Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Nie liczą się władcy (królowie, cesarze, książęta). Liczy się osoba, która przeprowadziła reformy, prowadziła powstanie, ruch religijny lub rewolucję.
Osnovni popis: Jan Hus; Jan Amos Komeński; Tadeusz Kościuszko; Józef Piłsudski; Lajos Kossuth; István Széchenyi; Ferenc Deák; Sándor Petőfi; Václav Havel; Alexander Dubček; Hugo Kołłątaj; Stanisław Staszic; Jan Žižka; Ľudovít Štúr
Novi:
1. Piotr Chelčický
2. Cyryl i Metody (Cyryl; Metody)
3. Ignacy Daszyński
4. Wincenty Witos
5. Roman Dmowski
6. Lech Wałęsa
7. Jacek Kuroń
8. Adam Michnik
9. Bronisław Geremek
10. Anna Walentynowicz
11. Tadeusz Mazowiecki
12. Karol Modzelewski
13. Jan Palach
14. Imre Nagy
15. Lajos Batthyány
16. György Dózsa (Jerzy Dózsa)
17. Mihály Táncsics
18. József Eötvös
19. Bertalan Szemere
20. Bohdan Chmielnicki
21. Symon Petlura
22. Mychajło Hruszewski
23. Nestor Machno
24. Stepan Bandera
25. Wołodymyr Wynnyczenko
26. Mychajło Drahomanow
27. Stanisław Konarski
28. Stanisław Małachowski
29. Andrzej Frycz Modrzewski
30. Róża Luksemburg
31. Ludwik Waryński
32. Karel Havlíček Borovský
33. František Palacký
34. Tomáš Garrigue Masaryk
35. Edvard Beneš
36. Karel Kramář
37. Jozef Miloslav Hurban
38. Andrej Hlinka
39. Hieronim z Pragi

### K2305_01 – Wymień boga lub boginię ze starożytnej mitologii (grecką, rzymską, nordycką, egipską lub inną).
Granice: Liczy się bóstwo, a nie bohater, półbóg ani postać ludzka z mitu.
Osnovni popis: Zeus; Hera; Posejdon; Hades; Ares; Afrodyta; Atena; Apollo; Artemida; Hermes; Hefajstos; Demeter; Dionizos; Hestia; Persefona; Kronos; Eros; Jowisz; Junona; Neptun; Mars; Wenus; Minerwa; Merkury; Wulkan; Saturn; Janus; Kupidyn; Pluton; Odyn; Tor; Loki; Frigga; Freja; Baldr; Tyr; Freyr; Njord; Heimdall; Hel; Idun; Ra; Ozyrys; Izyda; Set; Horus; Anubis; Thot; Ptah; Hathor; Amon; Bastet
Novi:
1. Gaja (Gaja)
2. Uranos (Uran)
3. Nyks
4. Eol
5. Hypnos
6. Tanatos
7. Nemezis
8. Hekate
9. Pan
10. Helios
11. Selene
12. Eos
13. Iris
14. Nike
15. Hebe
16. Asklepios
17. Prometeusz
18. Atlas
19. Rea
20. Okeanos
21. Temida
22. Mnemozyne
23. Westa
24. Ceres
25. Diana
26. Bachus
27. Flora
28. Fortuna
29. Aurora
30. Wiktoria
31. Bellona
32. Faun
33. Latona
34. Kybele
35. Sif
36. Bragi
37. Ull
38. Widar (Vidar)
39. Aegir
40. Ran
41. Skadi
42. Forseti
43. Mimir
44. Sekhmet
45. Sobek
46. Nut
47. Geb
48. Szu
49. Tefnut
50. Neftyda
51. Neit
52. Maat
53. Apis
54. Chnum
55. Aton
56. Chonsu
57. Mut
58. Montu
59. Bes
60. Atum
61. Nefertem
62. Hapi
63. Perun
64. Swarog
65. Weles
66. Mokosz
67. Dadźbóg
68. Swarożyc
69. Światowid
70. Łada
71. Dziewanna
72. Marzanna
73. Jarowit
74. Marduk
75. Isztar
76. Enlil
77. Enki
78. Anu
79. Tiamat
80. Nergal
81. Inanna
82. Lugh
83. Dagda
84. Morrigan
85. Brigid
86. Cernunnos
87. Wisznu
88. Siwa
89. Brahma
90. Kali
91. Ganeśa (Ganesha)
92. Lakszmi
93. Kryszna
94. Durga
95. Quetzalcoatl
96. Huitzilopochtli
97. Tlaloc
98. Inti
99. Wirakocza
100. Amaterasu
101. Baal
102. Dagon
103. Asztarte
104. Mitra
105. Ahura Mazda
106. Erebos
107. Priapos
108. Eris
109. Tyche

### K2305_02 – Wymień rodzaj przedmiotu, który archeolodzy wykopują na stanowiskach w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Granice: Liczy się typ przedmiotu, a nie nazwa konkretnego stanowiska, muzeum ani sławnego znaleziska.
Osnovni popis: Ceramika; Monety; Groty strzał; Narzędzia krzemienne; Siekiery kamienne; Fibule; Koraliki; Bransolety; Szkło; Amfory; Miecze; Ostrogi; Ozdoby z bursztynu; Kości zwierzęce; Figurki z gliny; Pierścienie; Hełmy; Sierpy; Igły kostne; Odważniki; Szkielety ludzkie; Kości mamuta; Żarna
Novi:
1. Przęśliki
2. Grzebienie
3. Gwoździe
4. Klucze
5. Noże
6. Sztylety
7. Topory
8. Kolczyki
9. Naszyjniki
10. Zawieszki
11. Amulety
12. Skarby monet (Skarby)
13. Konstrukcje drewniane
14. Fragmenty ceramiki (Skorupy)
15. Lampki oliwne
16. Kafle piecowe
17. Cegły
18. Dachówki
19. Muszle
20. Wisiorki
21. Ziarna zbóż
22. Kły
23. Flety kostne
24. Figurki Wenus (Wenus paleolityczne)
25. Posągi
26. Kamienne baby
27. Rdzenie krzemienne
28. Szpile (Szpile brązowe)
29. Brosze
30. Sprzączki
31. Okucia
32. Kotły
33. Tarcze
34. Kolczugi
35. Łyżwy kościane
36. Narzędzia kościane
37. Narzędzia rolnicze
38. Grzechotki
39. Gwizdki
40. Urny popielnicowe (Popielnice)
41. Biżuteria
42. Pochówki
43. Zbroje
44. Mozaiki
45. Pieczęcie
46. Tkaniny
47. Posążki
48. Idole
49. Maski
50. Kamienie młyńskie
51. Ciężarki tkackie
52. Włócznie

### K2306_01 – Wymień zespół lub wykonawcę muzyki pop lub rock, który był popularny od 1960 roku w Europie Środkowej lub na Ukrainie
Granice: Liczy się zespół lub solista znany w kilku krajach regionu (CZ, HU, PL, SK, UA), nie tylko w jednym kraju.
Osnovni popis: The Beatles; Rolling Stones; Queen; Boney M.; ABBA; Led Zeppelin; Deep Purple; Pink Floyd; Modern Talking; Scorpions; Karel Gott; Olympic; Omega; Ruslana; Okean Elzy; Elán
Novi:
1. Czerwone Gitary
2. Skaldowie
3. Czesław Niemen (Niemen)
4. Krzysztof Krawczyk
5. Maryla Rodowicz
6. Perfect
7. Lady Pank
8. Budka Suflera
9. Republika
10. Dżem
11. Kult
12. Myslovitz
13. Kayah
14. Doda
15. Helena Vondráčková
16. Marta Kubišová
17. Waldemar Matuška
18. Lucie Bílá
19. Michal David
20. Petr Janda
21. Miro Žbirka
22. Team
23. Marika Gombitová
24. Pavol Habera
25. IMT Smile
26. Richard Müller
27. Locomotiv GT
28. Illés
29. Metró
30. Edda Művek
31. Hungária
32. Neoton Família
33. Republic
34. Bikini
35. Tankcsapda
36. Charlie
37. Vopli Vidopliassova
38. Verka Serduczka
39. Tina Karol
40. Jamala
41. Kalush Orchestra
42. Go_A
43. DakhaBrakha
44. Sofia Rotaru
45. Elvis Presley
46. Michael Jackson
47. Madonna
48. Jimi Hendrix
49. The Doors
50. AC/DC
51. Metallica
52. Nirvana
53. Bee Gees
54. Sweet
55. Smokie
56. Elton John
57. David Bowie
58. Eric Clapton
59. Dire Straits
60. U2
61. Depeche Mode
62. Iron Maiden
63. Black Sabbath
64. Kiss
65. Bon Jovi
66. Guns N' Roses
67. Europe
68. Roxette
69. Sandra
70. Bad Boys Blue
71. C.C. Catch
72. Rammstein
73. Eros Ramazzotti
74. Toto Cutugno
75. Adriano Celentano
76. Julio Iglesias
77. Gipsy Kings
78. Chris Rea
79. Status Quo
80. Pet Shop Boys
81. Wham!
82. Falco
83. Nena
84. Puhdys
85. City
86. Karat

### K2306_02 – Wymień ruch społeczny, reformę lub przemianę kulturową po 1945 roku, która miała miejsce w co najmniej jednym kraju Europy Środkowej lub na Ukrainie
Granice: Liczy się nazwa ruchu, reformy lub przemiany, a nie opis, data czy pojedyncza osoba.
Osnovni popis: Solidarność; Aksamitna rewolucja; Praska wiosna; Pomarańczowa rewolucja; Rewolucja Godności; Węgierska rewolucja 1956; Transformacja ustrojowa 1989; Wejście do Unii Europejskiej 2004; Ruch hipisowski; Ruch feministyczny; Ruch ekologiczny; Punk; Prywatyzacja; Reforma rolna; Dekomunizacja; Rewolucja obyczajowa
Novi:
1. Sierpień 1980 (Porozumienia sierpniowe)
2. Stan wojenny
3. Karta 77
4. Okrągły Stół (Obrady Okrągłego Stołu)
5. Marzec 1968 (Wydarzenia marcowe)
6. Poznański Czerwiec 1956
7. Polski Październik (Odwilż październikowa)
8. Grudzień 1970
9. Czerwiec 1976 (Radom 1976)
10. Rewolucja na granicie
11. Ruch Rukh (Ruch Narodowy Ukrainy)
12. Niepodległość Ukrainy 1991
13. Rozpad Czechosłowacji (Aksamitny rozwód)
14. Rozpad ZSRR
15. Piknik Paneuropejski
16. Jesień Narodów (Jesień Ludów)
17. Gulaszowy komunizm
18. Forum Obywatelskie (Občanské fórum)
19. Publiczność przeciw Przemocy
20. Demonstracja ze świecami
21. Normalizacja
22. Odbudowa po wojnie
23. Industrializacja
24. Kolektywizacja
25. Nacjonalizacja
26. Żołnierze wyklęci
27. Pomarańczowa Alternatywa
28. Ruch LGBT
29. Czarny protest (Strajk Kobiet)
30. Protesty przeciwko ACTA
31. Za slušné Slovensko
32. Plan Balcerowicza (Terapia szokowa)
33. Przystąpienie do NATO
34. Przystąpienie do strefy Schengen
35. Odwilż

### K2401_01 – Podaj filozofa, myśliciela lub eseistę z dowolnej epoki i kraju, którego dzieła są znane w Europie Środkowej i na Ukrainie.
Granice: Liczy się nazwisko filozofa, myśliciela lub eseisty z dowolnej epoki; nie liczą się pisarze znani głównie z powieści lub poezji oraz politycy bez filozoficznego dorobku.
Osnovni popis: Sokrates; Platon; Arystoteles; Konfucjusz; Kant; Hegel; Nietzsche; Schopenhauer; Kierkegaard; Marks; Engels; Rousseau; Voltaire; Kartezjusz; Spinoza; Locke; Hume; Monteskiusz; Montaigne; Pascal; Sartre; Camus; Heidegger; Husserl; Wittgenstein; Popper; Kołakowski; Masaryk; Patočka; Skoworoda; Diogenes; Seneka; Marek Aureliusz; Epikur; Arendt
Novi:
1. Tomasz z Akwinu
2. Augustyn z Hippony (Św. Augustyn)
3. Leibniz
4. Francis Bacon
5. Hobbes
6. Machiavelli
7. Erazm z Rotterdamu
8. Tomasz Morus
9. Giordano Bruno
10. Epiktet
11. Plotyn
12. Parmenides
13. Heraklit
14. Demokryt
15. Tales z Miletu
16. Pitagoras
17. Zenon z Elei
18. Cyceron
19. Awicenna
20. Laozi (Lao Tzu)
21. Sun Tzu
22. Habermas
23. Foucault
24. Derrida
25. Deleuze
26. Adorno
27. Marcuse
28. Bertrand Russell
29. John Stuart Mill
30. Bentham
31. Comte
32. Bergson
33. Simone de Beauvoir
34. Simone Weil
35. Ortega y Gasset
36. Unamuno
37. Slavoj Žižek
38. Zygmunt Bauman
39. Roman Ingarden
40. Tadeusz Kotarbiński
41. Kazimierz Twardowski
42. Władysław Tatarkiewicz
43. Józef Tischner
44. Karel Kosík
45. Václav Havel
46. Jan Amos Komeński
47. Mikołaj Bierdiajew
48. Lew Szestow
49. Włodzimierz Sołowjow
50. György Lukács
51. Ágnes Heller
52. Ľudovít Štúr
53. Maimonides
54. Martin Buber
55. Erich Fromm
56. Sigmund Freud
57. Carl Gustav Jung
58. Emil Cioran
59. Alexis de Tocqueville
60. Edmund Burke
61. Mircea Eliade
62. Walter Benjamin

### K2401_02 – Podaj poetę z dowolnej epoki i kraju, którego wiersze są znane i czytane w Europie Środkowej i na Ukrainie.
Granice: Liczy się poeta, którego wiersze są znane i czytane; nie liczą się autorzy znani wyłącznie z prozy, dramatu lub tekstów piosenek.
Osnovni popis: Homer; Dante; Szekspir; Goethe; Heine; Rilke; Petrarka; Byron; Puszkin; Mickiewicz; Słowacki; Szewczenko; Łesia Ukrainka; Franko; Petőfi; József; Seifert; Nezval; Miłosz; Szymborska; Baudelaire; Rimbaud; Verlaine; Whitman; Neruda; Lorca; Tagore; Rumi; Safona; Horacy; Wergiliusz; Owidiusz; Chajjam; Hölderlin; Celan; Kochanowski; Norwid; Tuwim; Herbert; Gałczyński; Lermontow
Novi:
1. Bolesław Leśmian
2. Jan Brzechwa
3. Tadeusz Różewicz
4. Jan Twardowski
5. Krzysztof Kamil Baczyński
6. Julian Przyboś
7. Leopold Staff
8. Kazimierz Przerwa-Tetmajer
9. Jan Lechoń
10. Adam Asnyk
11. Maria Konopnicka
12. Ewa Lipska
13. Halina Poświatowska
14. Stanisław Barańczak
15. Karel Hynek Mácha
16. Karel Jaromír Erben
17. Jaroslav Vrchlický
18. Jiří Wolker
19. Jan Skácel
20. Vladimír Holan
21. František Halas
22. Jiří Orten
23. Petr Bezruč
24. Pavol Országh Hviezdoslav (Hviezdoslav)
25. Janko Kráľ
26. Andrej Sládkovič
27. Ivan Krasko
28. Milan Rúfus
29. Miroslav Válek
30. Ján Botto
31. Samo Chalupka
32. Endre Ady
33. Mihály Babits
34. Dezső Kosztolányi
35. János Arany
36. Mihály Vörösmarty
37. Sándor Weöres
38. Miklós Radnóti
39. Ferenc Kölcsey
40. János Pilinszky
41. Gyula Illyés
42. Lőrinc Szabó
43. Dániel Berzsenyi
44. Mihály Csokonai Vitéz
45. Lina Kostenko
46. Pawło Tyczyna
47. Wasyl Stus
48. Wasyl Symonenko
49. Maksym Rylski
50. Wołodymyr Sosiura
51. Serhij Żadan
52. Bohdan-Ihor Antonycz
53. Oleksandr Oles
54. Władimir Majakowski
55. Siergiej Jesienin
56. Anna Achmatowa
57. Marina Cwietajewa
58. Osip Mandelsztam
59. Borys Pasternak
60. Aleksandr Błok
61. Josif Brodski
62. Edgar Allan Poe
63. John Keats
64. Percy Bysshe Shelley
65. William Wordsworth
66. Rudyard Kipling
67. T. S. Eliot
68. William Butler Yeats
69. Guillaume Apollinaire
70. Jacques Prévert
71. Fernando Pessoa
72. Miron Białoszewski
73. Zygmunt Krasiński
74. Maria Pawlikowska-Jasnorzewska
75. Adam Zagajewski
76. Ágnes Nemes Nagy
77. Jurij Andruchowycz

### K2404_01 – Wymień klawisze, znaki i symbole, które znajdziesz na klawiaturze komputera.
Granice: Liczy się klawisz lub znak drukowany na standardowej klawiaturze (także klawisze funkcyjne i strzałki). Nie liczą się skróty klawiszowe ani nazwy programów.
Osnovni popis: Enter; Shift; Esc; Tab; Backspace; Ctrl; Alt; Caps Lock; Spacja; Delete; Insert; Home; End; Page Up; Page Down; F1–F12; Print Screen; Pause/Break; Num Lock; Scroll Lock; Klawisz menu; Windows; Fn; AltGr; Strzałki; Kropka; Przecinek; Myślnik; Znak zapytania; Wykrzyknik; Dwukropek; Średnik; Apostrof; Cudzysłów; #; _; +
Novi:
1. Pionowa kreska (Pipe)
2. Cyfry (Klawisze numeryczne)
3. Litery (Klawisze literowe)
4. Blok numeryczny (Numpad)
5. Klawisze multimedialne (Głośność)
6. Enter numeryczny
7. Polskie znaki diakrytyczne

### K2404_02 – Wymień popularne rodzaje emotikonów lub emoji, których używa się w Polsce, na Węgrzech, na Słowacji, w Czechach i na Ukrainie.
Granice: Liczy się typ emotikonu zapisanego znakami lub jako emoji (np. uśmiech, smutek, serce). Nie liczą się konkretne pakiety obrazków ani nazwy aplikacji.
Osnovni popis: Uśmiech; Smutek; Mrugnięcie; Serce; Kciuk w górę; Kciuk w dół; Śmiech do łez; Płacz; Zaskoczenie; Buziak; Okulary; Szeroki uśmiech; Ogień; Gniew; Zakochany; Język; Spocony uśmiech; Zamyślenie; Proszę/dziękuję; Błagalne oczy; Klaskanie; Facepalm; Wzruszenie ramionami; Zmęczenie; Pocałunek; Wesoły; Pocałunek na odległość
Novi:
1. Uścisk (Przytulenie)
2. Zawstydzony (Rumieniec)
3. Przestraszony (Strach)
4. Krzyk
5. Diabełek (Uśmiechnięty diabeł)
6. Aniołek
7. Kupka (Kupa)
8. Czaszka
9. Duch
10. Klaun
11. Trzy małpki (Małpka zasłaniająca oczy)
12. Chory (Termometr)
13. Mdłości (Rzyganie)
14. Bicepsy (Mocne ramię)
15. Znak pokoju (Victory)
16. Znak OK
17. Rogi (Rock)
18. Machanie ręką (Pozdrowienie)
19. Uścisk dłoni
20. Oczy
21. Złamane serce
22. Gwiazdy w oczach
23. Maseczka
24. Kujon (Nerd)
25. Cisza (Zamknięte usta)
26. Chichot
27. Bez wyrazu (Obojętność)
28. Impreza (Konfetti)
29. Szalony (Szalony język)
30. Pieniądze w oczach
31. Pokazanie środkowego palca
32. Łzy szczęścia
33. Mózg wybuchający
34. Zawiedziony
35. Niewinny (Aniołek z aureolą)
36. Pot (Zimny pot)
37. Podejrzliwy (Uniesiona brew)

### K2405_01 – Wymień międzynarodowe słowo, które w Polsce, Czechach, na Słowacji, na Węgrzech i na Ukrainie brzmi lub wygląda niemal tak samo i ma to samo znaczenie.
Granice: Liczy się słowo o tym samym znaczeniu i podobnej formie w większości tych krajów; nie liczą się nazwy własne ani słowa znane tylko w jednym kraju.
Osnovni popis: taxi; pizza; hotel; telefon; film; park; auto; sport; banan; kawa; kino; metro; stadion; problem; bar
Novi:
1. internet
2. radio
3. kamera
4. kakao
5. czekolada
6. muzeum
7. cyrk
8. atom
9. alkohol
10. klub
11. opera
12. mikrofon
13. aspiryna
14. tabletka
15. laptop
16. kemping
17. koncert
18. festiwal
19. fotografia
20. ananas
21. tenis
22. hamburger
23. bank
24. stres
25. turysta

### K2406_01 – Podaj przesąd lub przedmiot przynoszący szczęście albo pecha, znany w regionie Europy Środkowej i Ukrainy.
Granice: Liczy się wierzenie lub przedmiot związany ze szczęściem albo pechem; nie liczą się modlitwy, święte obrazy ani religijne rytuały.
Osnovni popis: Podkowa; Czterolistna koniczyna; Czarny kot; Rozbite lustro; Kominiarz; Rozsypana sól; Przechodzenie pod drabiną; Trzynastka; Stukanie w drewno; Splunięcie przez lewe ramię; Gwizdanie w teatrze
Novi:
1. Biedronka
2. Pająk
3. Znaleziony grosz (Moneta na szczęście)
4. Szczęśliwa siódemka (Siódemka)
5. Kot przebiegający drogę
6. Piątek trzynastego
7. Stłuczone szkło na szczęście (Szkło)
8. Kruk
9. Skarbonka w kształcie świni (Świnka)
10. Trzymanie kciuków (Kciuki)
11. Gwizdanie w domu
12. Podawanie rąk przez próg (Podawanie przez próg)
13. Siadanie na rogu stołu
14. Buty na stole
15. Otwarty parasol w domu (Parasol w domu)
16. Guzik kominiarza
17. Bocian na dachu
18. Jaskółka pod dachem
19. Upuszczony chleb (Chleb)
20. Amulet (Talizman)
21. Swędząca dłoń
22. Lanie wosku (Andrzejki)
23. Puste wiadra (Baba z pustymi wiadrami)
24. Znalezienie podkowy
25. Gwiazdka z nieba (Spadająca gwiazda)
26. Życzenie przy spadającej gwieździe
27. Zapomniana rzecz w drodze (Powrót po zapomnianą rzecz)
28. Plucie trzy razy (Plucie przez ramię)

### K2406_02 – Podaj zwierzę, które występuje jako bohater w bajkach z morałem w regionie Europy Środkowej i Ukrainy.
Granice: Liczy się zwierzę, które gra rolę bohatera lub ważnej postaci bajki z morałem (np. Ezop, Krasicki, Krylow); nie liczą się ludzie, bogowie ani zwierzęta bez roli w morale.
Osnovni popis: Lis; Wilk; Mysz; Mrówka; Lew; Żaba; Wrona; Żółw; Zając; Osioł; Koza; Kogut; Baranek; Pies; Niedźwiedź; Konik polny; Żuraw; Bocian; Jaskółka; Świnia; Mucha
Novi:
1. Kruk
2. Sroka
3. Kot
4. Kura
5. Kaczka
6. Gęś
7. Pszczoła
8. Wąż
9. Sowa
10. Orzeł
11. Paw
12. Słowik
13. Wróbel
14. Gołąb
15. Jeleń
16. Ślimak
17. Komar
18. Rak
19. Ryba
20. Szczupak
21. Wielbłąd
22. Koń
23. Małpa
24. Słoń
25. Byk
26. Wół
27. Krowa
28. Owca
29. Jeż
30. Dzik
31. Kukułka
32. Indyk

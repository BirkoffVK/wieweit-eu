# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Central Europe and Ukraine" (countries: CZ, HU, PL, SK, UA). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Polski.

Pregledaj svako pitanje i odluči. Izbaci pitanje ako:
- nije u opsegu igre (KO: vezano uz jednu zemlju ili jezik; IR: samo jedna zemlja regije ili vezano uz jezik; nac: ne pripada toj zemlji ili bi
  Nijemac / Francuz / Amerikanac dao iste odgovore);
- je mali zatvoreni skup (manje od ~15 mogućih odgovora) a nije dobra kratka lista;
- je isto pitanje kao postojeće ili kao drugo u paketu (redak „Sumnjivo“) – dvojbeno se izbacuje, rezerva to pokriva;
- granice nisu jasne ili je pitanje stručno / zbunjujuće.

Za zadržana pitanja:
- **odgovori_van**: netočni odgovori, izmišljeni nazivi, odgovori izvan pitanja ili izvan opsega, duplikati pod drugim imenom.
  Ne izbacuj pojmove samo zato što su iz drugog dijela svijeta (odgovori vrijede za Europu i obje Amerike) – mjerilo je pogled igrača.
- **rakete**: točno 2 odgovora (točni, poznati, ali neočekivani ili duhoviti) – samo ako trenutne (🚀) nisu dobre.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0205_01 – Wymień długie rzeki Europy
Granice: Liczy się każda rzeka płynąca w Europie (także w Rosji, na Ukrainie, w Polsce i innych krajach), która ma co najmniej ok. 800 km długości; nie liczą się jeziora, kanały ani rzeki pozaeuropejskie.
Odgovori: Wołga; Dunaj; Ural; Dniepr; Don; Kama; Peczora; Ob; Oka; Dniestr; Ren; Łaba; Wisła; Odra; Cisa; Prut; Dźwina Zachodnia; Niemen; Sawa 🚀; Loara; Biała 🚀; Warta

### D0303_01 – Podaj część samochodu lub jego wyposażenia.
Granice: Liczy się każda część lub element wyposażenia samochodu, wewnątrz lub na zewnątrz; nie liczą się marki, modele, nazwy samochodów ani materiały eksploatacyjne, takie jak paliwo czy olej.
Odgovori: Koło; Opona; Felga; Silnik; Skrzynia biegów; Kierownica; Hamulec; Tarcza hamulcowa; Klocek hamulcowy; Reflektor; Lusterko; Wycieraczka; Szyba; Zderzak; Maska; Bagażnik; Drzwi; Dach; Fotel; Pas bezpieczeństwa; Poduszka powietrzna; Akumulator; Alternator; Rozrusznik; Świeca zapłonowa; Filtr powietrza; Filtr oleju; Tłumik; Katalizator; Sprzęgło; Amortyzator; Sprężyna zawieszenia; Chłodnica; Pompa wody; Pasek rozrządu; Zbiornik paliwa; Pompa paliwa; Wtryskiwacz; Gaźnik; Wydech; Hak holowniczy; Reling dachowy; Spoiler; Gaśnica; Trójkąt ostrzegawczy; Apteczka; Klimatyzacja; Radio; Deska rozdzielcza; Kierunkowskaz; Hamulec ręczny; Dźwignia zmiany biegów; Pedał gazu; Zagłówek; Zapalniczka 🚀; Popielniczka 🚀

### D0402_01 – Podaj przełęcz górską, przez którą prowadzi droga lub linia kolejowa w regionie (Czechy, Polska, Słowacja, Węgry, Ukraina).
Granice: Liczy się nazwana przełęcz, przez którą przebiega droga lub tor kolejowy; nie liczą się całe pasma górskie ani pojedyncze szczyty.
Odgovori: Przełęcz Dukielska; Przełęcz Łupkowska 🚀; Przełęcz Użocka; Przełęcz Jabłonicka; Przełęcz Wyszkowska; Przełęcz Kocierska; Przełęcz Salmopolska; Przełęcz Tylicka; Przełęcz Ramzowska; Przełęcz Červenohorská 🚀

### D0403_01 – Wymień wyspę na rzece lub jeziorze w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie.
Granice: Liczy się nazwana wyspa na rzece lub jeziorze (słodka woda); wyspy morskie, także na Bałtyku i Adriatyku, się nie liczą.
Sumnjivo: malo odgovora (8)
Odgovori: Wyspa Małgorzaty; Wyspa Kampa; Ostrów Tumski 🚀; Wyspa Csepel; Wyspa Żitny 🚀; Chortycja; Wyspa Štvanice; Ostrów Lednicki

### D0405_01 – Wymień podmokły obszar – bagno, torfowisko, mokradło lub deltę rzeki – w Czechach, Słowacji, Polsce, Węgrzech lub na Ukrainie.
Granice: Liczy się nazwana, konkretna kraina wodno-błotna (bagna, torfowiska, mokradła, delty, rozlewiska, laguny); nie liczą się ogólne typy terenu, pojedyncze stawy ani parki narodowe określane tylko jako parki.
Odgovori: Biebrzańskie Bagna; Delta Dunaju; Fertő; Kis-Balaton; Třeboňskie rybníky; Soos 🚀; Šúr; Senné rybníky; Hanság; Dunajské luhy; Ujście Warty; Delta Dniestru; Syvash 🚀

### D0406_01 – Wymień morze lub zatokę, nad którą ludzie z naszego regionu spędzają wakacje.
Granice: Liczy się nazwa morza, zatoki lub zalewu morskiego; jeziora (także Bałaton) i rzeki się nie liczą.
Odgovori: Morze Bałtyckie; Morze Czarne; Morze Adriatyckie; Morze Śródziemne; Morze Egejskie; Morze Jońskie; Morze Tyrreńskie; Morze Ligurskie; Morze Marmara; Morze Północne; Morze Azowskie 🚀; Zatoka Gdańska; Zatoka Pucka; Zatoka Wenecka; Zatoka Triesteńska; Zatoka Kvarnerska; Zatoka Kotorska 🚀; Zatoka Neapolitańska; Zatoka Biskajska; Zatoka Saronicka; Zalew Szczeciński

### D0505_01 – Podaj wodny sport lub zajęcie, które uprawia się nad morzem podczas wakacji.
Granice: Liczy się sport lub zajęcie na wodzie albo pod wodą, które można uprawiać na wakacjach nad morzem; nie liczy się sama kąpiel, plażowanie ani pływanie w basenie.
Odgovori: surfing; windsurfing; kitesurfing; żeglarstwo; nurkowanie; snorkeling; skuter wodny; parasailing; banana boat 🚀; paddleboard; kajakarstwo morskie; rower wodny; wakeboarding; bodyboarding; freediving; flyboard 🚀; narty wodne

### D0506_01 – Wymień duże, międzynarodowe lotniska w Europie, które znają podróżni z Polski, Czech, Słowacji, Węgier i Ukrainy.
Granice: Liczy się nazwa lotniska lub miasto, w którym leży, np. „Okęcie” albo „Warszawa”. Nie liczą się małe lotniska regionalne, lotniska wojskowe ani lotniska spoza Europy.
Odgovori: Warszawa-Chopin; Praga-Ruzyně; Budapeszt-Ferenc Liszt; Kraków-Balice; Wiedeń-Schwechat; Berlin-BER; Frankfurt nad Menem; Monachium; Londyn-Heathrow; Londyn-Gatwick; Londyn-Stansted 🚀; Paryż-Charles de Gaulle; Paryż-Orly; Amsterdam-Schiphol; Rzym-Fiumicino; Mediolan-Malpensa; Mediolan-Bergamo 🚀; Madryt-Barajas; Barcelona-El Prat; Lizbona-Portela; Zurych; Genewa; Kopenhaga-Kastrup; Sztokholm-Arlanda; Bruksela-Zaventem; Dublin; Ateny-Eleftherios Venizelos; Kijów-Boryspil; Lwów-Danyło Halicki

### D0801_01 – Podaj potrawę lub napój, który można podgrzać lub przygotować w kuchence mikrofalowej w regionie Europy Środkowej i Ukrainy.
Granice: Liczy się tylko jedzenie lub napój, a nie naczynia ani sprzęt; musi być typowo podgrzewany lub gotowany w mikrofalówce.
Odgovori: zupa; herbata; kawa; mleko; kakao; woda; popcorn; ziemniaki; ryż; makaron; kasza; pierogi; gołąbki; bigos; barszcz; rosół; kiełbasa; parówki; pizza; naleśniki; owsianka; budyń; czekolada; masło; miód; ser; warzywa; fasola; groch; kurczak; ryba; chleb; bułka; sos; zupa chińska; pianki 🚀; orzechy 🚀

### D0806_01 – Wymień składnik potrzebny do upieczenia ciasta.
Granice: Liczy się produkt, który wchodzi do masy ciasta (np. mąka, nabiał, tłuszcz, jajka, cukier, środek spulchniający); nie liczą się przybory kuchenne, gotowe ciasta ani przyprawy.
Odgovori: Mąka; Jajka; Cukier; Masło; Mleko; Proszek do pieczenia; Śmietana; Olej; Kakao; Drożdże; Rodzynki; Miód; Twaróg; Kefir; Mak; Orzechy; Soda oczyszczona; Bakalie; Piwo 🚀; Majonez 🚀

### D1001_01 – Wymień markę sprzętu audio do samochodu (radia, głośniki, wzmacniacze, subwoofery), którą można kupić w Europie Środkowej i na Ukrainie.
Granice: Liczy się nazwa marki produkującej elektronikę lub głośniki samochodowe; nazwy modeli, sklepy i marki wyłącznie domowego sprzętu audio bez wersji samochodowych się nie liczą.
Odgovori: Pioneer; Sony; JVC; Kenwood; Alpine; Blaupunkt; Clarion; Panasonic; Philips; JBL; Bose; Focal; Hertz; Rockford Fosgate; Kicker; Audison; Helix; Mac Audio; Gladen; Crunch; Ground Zero; Nakamichi 🚀; Caliber; Lanzar; Phonocar; Hifonics; Morel; JL Audio; Audio System; Infinity; Eton; Macrom; Dension 🚀; Kruger & Matz

### D1002_01 – Wymień model kombi, vana lub minivana, który jest znany w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się nazwa modelu (np. Octavia Combi, nie sama marka), a także kombi, vany dostawcze i minivany; sedany i hatchbacki bez wersji kombi się nie liczą.
Odgovori: Ford Transit; Volkswagen Transporter; Škoda Octavia Combi; Volkswagen Passat Variant; Škoda Superb Combi; Volkswagen Caddy; Mercedes-Benz Sprinter; Renault Kangoo; Opel Zafira; Renault Espace; Ford Galaxy; Citroën Berlingo; Ford Mondeo Turnier; Renault Scénic; Volkswagen Sharan; Dacia Logan MCV; Škoda Roomster; Škoda Felicia Combi 🚀; Dacia Dokker 🚀

### D1003_01 – Wymień marki stacji paliw lub olejów silnikowych znane w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się nazwa sieci stacji paliw albo marka oleju silnikowego lub paliwa dostępna w tym regionie; nie liczą się marki samochodów ani ogólne nazwy (np. benzyna, diesel, olej).
Odgovori: Orlen; Shell; BP; Mobil; Castrol; Total; Lukoil; MOL; Slovnaft; Circle K; OKKO; WOG; Lotos; Avia; Benzina; Motul; Liqui Moly; Valvoline; Helix; Elf; Bardahl 🚀; Fuchs 🚀; ANWIM

### D1004_01 – Wymień firmę pomocy drogowej, klub motoryzacyjny lub wypożyczalnię samochodów, która działa w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwa firmy lub klubu, a nie marka samochodu. Firma musi działać w co najmniej jednym z tych pięciu krajów.
Odgovori: Avis; Hertz; Europcar; Sixt; Enterprise; Budget; Falck; Europ Assistance; PZM; Allianz Assistance; ÚAMK 🚀; AČR; Magyar Autóklub 🚀; Panek; Express Rent a Car; Automobile Club of Ukraine

### D1301_01 – Wymień film lub serial szpiegowski, który jest znany w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się tytuł filmu lub serialu szpiegowskiego, także zagranicznego, który był grany lub emitowany w tych krajach. Same postacie, np. sam James Bond albo sam Agent 007, się nie liczą.
Odgovori: Siedemnaście mgnień wiosny; Goldfinger; Casino Royale; Szpieg, który mnie kochał; Mission: Impossible; Tożsamość Bourne'a; Most szpiegów 🚀; Kingsman: Tajne służby; Chuck; Alias; Mata Hari 🚀

### D1303_01 – Wymień program kulinarny, pieczenia lub remontu domu albo mieszkania (tytuł lub prowadzącego), który był emitowany w telewizji w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczą się tytuły programów o gotowaniu, pieczeniu lub remontach oraz nazwiska prowadzących takie programy, o ile były emitowane w jednym z tych krajów. Nie liczą się książki kucharskie, restauracje, strony z przepisami ani teleturnieje.
Sumnjivo: malo odgovora (6)
Odgovori: MasterChef; Kuchenne rewolucje; Magda Gessler; Gordon Ramsay; Ano, šéfe! 🚀; Robert Makłowicz 🚀

### D1306_01 – Wymień zagraniczny serial z ostatnich 15 lat, dostępny na platformie streamingowej, który oglądano w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się serial zagraniczny (nie z Polski, Czech, Słowacji, Węgier ani Ukrainy), wyprodukowany od 2010 roku i dostępny na platformie streamingowej; filmy i seriale lokalne oraz seriale starsze niż 2010 rok nie liczą się.
Odgovori: Gra o tron; Stranger Things; Dom z papieru; Gra o przetrwanie; Korona; Żywe trupy; Sherlock; Peaky Blinders; Czarne lustro; Narcos; Bridgerton; Emily w Paryżu; Czarnobyl; Wednesday; Better Call Saul; Ozark; Wikingowie; Downton Abbey; Dark; Lupin 🚀; Ted Lasso 🚀

### D1501_01 – Wymień malarza, którego uczniowie poznają na lekcjach plastyki lub historii sztuki.
Granice: Liczy się każdy znany malarz dowolnej epoki i narodowości; rzeźbiarze, architekci i graficy bez malarstwa się nie liczą.
Odgovori: Leonardo da Vinci; Vincent van Gogh; Pablo Picasso; Claude Monet; Rembrandt van Rijn; Michał Anioł; Salvador Dalí; Gustav Klimt; Jan Matejko; Rafael Santi; Sandro Botticelli; Caravaggio; Peter Paul Rubens; Pierre-Auguste Renoir; Edvard Munch; Frida Kahlo; Francisco Goya; Albrecht Dürer; Alfons Mucha; Marc Chagall; Andy Warhol; Jan Vermeer; Wassily Kandinsky; Taras Szewczenko 🚀; Stanisław Wyspiański 🚀; Ilja Repin; Iwan Aiwazowski; Józef Chełmoński; Josef Mánes; Max Švabinský; Edouard Manet; Edgar Degas; Paul Cézanne; Henri Matisse; Paul Gauguin; Hieronim Bosch; Pieter Bruegel; Tycjan; Giotto; Canaletto; Caspar David Friedrich; Hans Holbein; Egon Schiele; Amedeo Modigliani; Jackson Pollock; Diego Velázquez; Piet Mondrian; Jan van Eyck

### D1502_01 – Wymień rzecz, którą uczeń zwykle zabiera w torbie na lekcję wychowania fizycznego.
Granice: Liczy się wszystko, co uczeń zwykle zabiera ze sobą na wf w torbie lub worku; nie liczą się przybory szkolne ani jedzenie.
Odgovori: Strój gimnastyczny; Obuwie na salę; Skarpetki sportowe; Ręcznik; Butelka z wodą; Dres; Gumka do włosów; Dezodorant; Chusteczki higieniczne; Kłódka do szafki 🚀; Opaska na włosy; Szczotka do włosów; Szampon; Plaster 🚀

### D1504_01 – Wymień zabawkowy pojazd (samochód, pociąg, samolot lub podobny), którym bawiły się dzieci w tym regionie.
Granice: Liczy się każdy zabawkowy model lub typ pojazdu: marka samochodzików, rodzaj kolejki, samolotu, helikoptera lub podobnego pojazdu. Nie liczą się prawdziwe pojazdy, gry planszowe ani zabawki, które nie są pojazdami.
Odgovori: Matchbox; Hot Wheels; Majorette; kolejka elektryczna; Märklin 🚀; Siku; tor wyścigowy Carrera; samolot na gumkę; helikopter zdalnie sterowany; auto na pedały; ciężarówka zabawkowa; Corgi 🚀
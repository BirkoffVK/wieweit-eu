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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1506_01 – Wymień zajęcia, którymi dzieci zajmowały się w czasie letnich wakacji.
Granice: Liczy się każde typowe zajęcie lub zabawa dzieci w letnie wakacje w krajach regionu; nie liczą się wakacyjne wyjazdy dorosłych ani ogólne pojęcia, np. „odpoczynek”.
Odgovori: Pływanie; Gra w piłkę nożną; Jazda na rowerze; Budowanie zamków z piasku; Gra w chowanego; Gra w berka; Zbieranie jagód; Zbieranie grzybów; Wspinanie się na drzewa; Gra w gumę; Puszczanie latawca; Jazda na hulajnodze; Jazda na rolkach; Gra w klasy; Obóz lub kolonie letnie; Pieczenie kiełbasek przy ognisku; Łapanie żab 🚀; Wędkowanie; Zabawa w ciuciubabkę; Kąpiel w rzece; Wizyta u dziadków na wsi 🚀

### D1704_01 – Wymień rodzaje miejsc i sklepów, które w dni świąteczne są zwykle zamknięte.
Granice: Liczy się rodzaj placówki lub sklepu (np. urzędy, banki), a nie konkretna firma czy marka; apteki, stacje benzynowe i restauracje, które często są otwarte, się nie liczą.
Odgovori: Urzędy; Banki; Poczta; Supermarkety; Hipermarkety; Centra handlowe; Sklepy spożywcze; Szkoły; Sądy; Kancelarie notarialne; Biblioteki; Przedszkola 🚀; Zakłady przemysłowe; Warsztaty samochodowe; Giełda papierów wartościowych 🚀

### D1801_01 – Podaj klub piłkarski, którego koszulki są w pasy.
Granice: Liczy się klub z dowolnego kraju, który na co dzień gra w pasiastych koszulkach (pionowe lub poziome pasy). Klub, który grał w pasach tylko sporadycznie lub w jednym sezonie, się nie liczy.
Odgovori: Juventus Turyn; AC Milan; Atlético Madryt; Ajax Amsterdam; Celtic Glasgow; Newcastle United; Athletic Bilbao 🚀; Sporting CP; Sunderland AFC; Southampton FC; Sheffield United; Bologna FC; Genoa CFC; Cracovia Kraków 🚀

### D1801_02 – Podaj klub piłkarski, który grał w Lidze Mistrzów.
Granice: Liczy się każdy europejski klub, który choć raz wystąpił w Lidze Mistrzów (także w jej poprzedniku, Pucharze Europy Mistrzów). Kluby z innych kontynentów, rozgrywki ligowe i Liga Europy się nie liczą.
Sumnjivo: preklapanje 0.36
Odgovori: Real Madryt; FC Barcelona; Bayern Monachium; Manchester United; Liverpool FC; Juventus Turyn; AC Milan; Inter Mediolan; Chelsea FC; Arsenal FC; Borussia Dortmund; Benfica Lizbona; FC Porto; Paris Saint-Germain; Ajax Amsterdam; PSV Eindhoven; Feyenoord Rotterdam; Atlético Madryt; Celtic Glasgow; Olympique Marsylia; Olympique Lyon; Dynamo Kijów; Szachtar Donieck; Legia Warszawa; Wisła Kraków; Sparta Praga; Red Star Belgrad 🚀; Dinamo Zagrzeb 🚀; Steaua Bukareszt

### D1803_01 – Wymień rzecz lub element, który można zobaczyć na stadionie piłkarskim w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się stały lub ruchomy element budowli albo wyposażenia stadionu, widoczny z trybun lub z boiska. Nie liczą się ludzie, wydarzenia, nazwy klubów ani firm.
Odgovori: Bramka; Murawa; Trybuna; Reflektor; Tablica wyników; Telebim; Ławka rezerwowych; Szatnia; Tunel dla zawodników 🚀; Chorągiewka narożna; Siatka; Poprzeczka; Słupek; Ogrodzenie; Banda reklamowa; Dach; Zegar; Sektor; Loża VIP; Linie boiska; Bieżnia lekkoatletyczna 🚀; Kasa biletowa; Brama wejściowa

### D1901_01 – Wymień miasto, które było gospodarzem igrzysk olimpijskich (letnich lub zimowych).
Granice: Liczy się miasto, które faktycznie zorganizowało igrzyska olimpijskie w którejkolwiek edycji; nie liczą się miasta, które tylko ubiegały się o organizację, ani państwa.
Sumnjivo: preklapanje 0.30
Odgovori: Ateny; Paryż; Londyn; Los Angeles; Tokio; Rzym; Berlin; Moskwa; Monachium; Barcelona; Atlanta; Sydney; Pekin; Rio de Janeiro; Seul; Meksyk; Montreal; Helsinki; Melbourne; Sztokholm; Amsterdam; Antwerpia 🚀; Saint Louis; Chamonix 🚀; Sankt Moritz; Lake Placid; Oslo; Garmisch-Partenkirchen; Cortina d'Ampezzo; Innsbruck; Grenoble; Sapporo; Sarajewo; Calgary; Albertville; Lillehammer; Nagano; Salt Lake City; Turyn; Vancouver; Soczi; PyeongChang; Mediolan

### D1902_01 – Wymień znanego sportowca lub sportsmenkę ze sportów zimowych na śniegu lub lodzie, którzy zdobyli sukcesy międzynarodowe.
Granice: Liczy się zawodnik lub zawodniczka z Czech, Polski, Słowacji, Węgier lub Ukrainy, który lub która uprawia lub uprawiał lub uprawiała sport zimowy na śniegu lub lodzie i osiągnął lub osiągnęła medal lub zwycięstwo w zawodach międzynarodowych; trenerzy i sportowcy z innych krajów się nie liczą.
Odgovori: Adam Małysz; Kamil Stoch; Justyna Kowalczyk; Martina Sáblíková; Petra Vlhová; Ester Ledecká 🚀; Zbigniew Bródka; Natalia Maliszewska; Dawid Kubacki; Piotr Żyła; Veronika Velez-Zuzulová; Vita Semerenko; Oleksandr Abramenko 🚀; Olena Pidhrushna; Ondřej Moravec; Lukáš Bauer

### D1903_01 – Wymień marki odzieży lub sprzętu sportowego, które są znane w Polsce, na Węgrzech, w Czechach, na Słowacji lub na Ukrainie.
Granice: Liczą się prawdziwe marki odzieży lub sprzętu sportowego, także zagraniczne, znane w regionie; nie liczą się sklepy sportowe, sieci handlowe ani ogólne nazwy dyscyplin.
Sumnjivo: preklapanje 0.36
Odgovori: Adidas; Nike; Puma; Reebok; Under Armour; Asics; New Balance; Kappa; Fila; Lotto; Hummel; Umbro; Champion; Diadora; Head; Wilson; Speedo; Mizuno; Spalding; Babolat; Joma 🚀; Salomon 🚀

### D1904_01 – Wymień lekkoatletów i lekkoatletki, którzy biegają sprinty lub biegi średnie i długie, a których znają kibice w całym regionie.
Granice: Liczą się prawdziwi zawodnicy lub zawodniczki lekkoatletyki, którzy startowali w biegach, z dowolnego kraju regionu. Nie liczą się trenerzy, komentatorzy, postacie fikcyjne ani skoczkowie, oszczepnicy i wieloboiści bez biegów.
Sumnjivo: malo odgovora (5)
Odgovori: Emil Zátopek; Irena Szewińska; Justyna Święty-Ersetic; Adam Kszczot 🚀; Marcin Lewandowski 🚀

### D1905_01 – Wymień sport z piłką, który uprawia się na piasku, bez kija i rakiety.
Granice: Liczy się dyscyplina rozgrywana z piłką na piasku plaży (także na piaszczystym boisku); sporty halowe, na trawie i z rakietą lub kijem się nie liczą.
Sumnjivo: malo odgovora (7)
Odgovori: Siatkówka plażowa; Piłka nożna plażowa; Piłka ręczna plażowa; Koszykówka plażowa; Rugby plażowe; Footvolley 🚀; Bossaball 🚀

### D2002_01 – Wymień dużą rasę psa, którą uważa się za dużą lub olbrzymią.
Granice: Liczy się każda rasa powszechnie uznawana za dużą lub olbrzymią, z dowolnego kraju regionu lub spoza niego. Nie liczą się mieszańce ani rasy małe i miniaturowe.
Sumnjivo: preklapanje 0.30
Odgovori: Dog niemiecki; Bernardyn; Nowofundland; Mastif angielski; Rottweiler; Leonberger; Owczarek kaukaski; Borzoj; Irlandzki wilkołak; Berneński pies pasterski; Komondor 🚀; Kuvasz; Kangal; Bullmastiff; Dog de Bordeaux; Cane corso; Mastino napoletano; Tosa 🚀; Mastif tybetański; Boerboel

### D2006_01 – Wymień rasę kota.
Granice: Liczy się każda rasa kota, także rasy z dalekich krajów i rzadkie; nie liczą się ogólne określenia, np. kot domowy, dachowiec czy kot długowłosy.
Odgovori: Perski; Syjamski; Maine coon; Brytyjski krótkowłosy; Sfinks; Birmański; Ragdoll; Bengalski; Rosyjski niebieski; Scottish fold; Abisyński; Norweski leśny; Syberyjski; Himalajski; Manx; Egipski mau; Turecka angora; Ekzotyczny krótkowłosy; Kartuski; Somalijski; Cornish rex; Devon rex; Korat; Tonkijski; Bombajski; Munchkin; Balijski; Japoński bobtail; Ocicat; Turecki van; Ukraiński lewkoj 🚀; Czeski rex 🚀; Peterbald; Donskoy; Selkirk rex; Lykoi; Savannah; Toyger; Burmilla; Nebelung; Pixie-bob; Snowshoe; Ragamuffin; Chantilly-Tiffany; Kurylski bobtail; Sokoke; Hawański; Thai; Chausie

### D2103_01 – Wymień trującego grzyba, który rośnie w lesie.
Granice: Liczy się grzyb rosnący dziko w lesach regionu, który jest trujący lub śmiertelnie trujący; nie liczą się grzyby jadalne ani grzyby, które rosną wyłącznie w ogrodach lub na uprawach.
Sumnjivo: malo odgovora (8)
Odgovori: Muchomor sromotnikowy; Muchomor czerwony; Muchomor jadowity; Muchomor plamisty; Muchomor wiosenny; Gołąbek wymiotny 🚀; Szatanek 🚀; Łuseczka obrzeżona

### D2402_01 – Wymień tytuły gazet lub czasopism (drukowanych lub internetowych), które są znane w Polsce, na Słowacji, w Czechach, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwa tytułu wydawnictwa informacyjnego lub magazynu z tych krajów. Nie liczą się wydawcy, dziennikarze, programy telewizyjne, książki ani tytuły działające tylko poza regionem.
Odgovori: Gazeta Wyborcza; Fakt; Super Express; Rzeczpospolita; Polityka; Newsweek; Tygodnik Powszechny; Przekrój; Wprost; Lidové noviny; Mladá fronta DNES; Hospodářské noviny; Blesk; Právo; Respekt; Týden; Aktuálně.cz; Seznam Zprávy; Deník N; SME; Nový Čas; Plus jeden deň; Denník N; Trend; Pravda 🚀; Népszava; HVG; Blikk; Index; 24.hu; Magyar Nemzet; Népszabadság; Nemzeti Sport; Élet és Irodalom; Ukrainska Pravda; Kyiv Post; Dzerkalo Tyzhnia; Segodnya; Ekonomichna Pravda; Den; Kyiv Independent; Playboy 🚀

### D2403_01 – Wymień znane serie komiksowe i powieści graficzne, które są popularne w Polsce, na Słowacji, Węgrzech, w Czechach lub na Ukrainie
Granice: Liczy się tytuł serii komiksowej, powieści graficznej lub mangi; nie liczą się nazwiska autorów, pojedyncze zeszyty ani filmy i seriale na ich podstawie.
Odgovori: Asteriks; Tintin; Kaczor Donald; Myszka Miki; Smerfy; Garfield; Lucky Luke; Batman; Superman; Spider-Man; Fistaszki; Kajko i Kokosz 🚀; Thorgal; Tytus, Romek i A'Tomek; Mafalda; Strażnicy; Maus; Persepolis; Żywe trupy; Naruto; One Piece; Calvin i Hobbes; Gaston; Blake i Mortimer; Valerian i Laureline; Hellboy; Miasto grzechu; Čtyřlístek 🚀; Vuk
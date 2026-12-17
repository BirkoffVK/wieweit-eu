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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_02 – Wymień znane wodospady naturalne w Czechach, Polsce, na Węgrzech, Słowacji lub Ukrainie.
Granice: Tylko naturalne wodospady na rzekach lub potokach. Nie liczą się zapory, fontanny ani sztuczne kaskady.
Sumnjivo: malo odgovora (8)
Odgovori: Siklawa 🚀; Wodospad Szklarki; Kamieńczyk; Mumlava; Pančava; Fátyol; Szypit 🚀; Probij

### K0102_03 – Wymień miasto w Europie Środkowej i na Ukrainie, którego stare miasto (historyczne centrum) jest znaną atrakcją turystyczną.
Granice: Liczy się tylko miasto, a jego stare miasto musi być znaną atrakcją. Nie liczy się wieś ani miasto bez rozpoznawalnego zabytkowego centrum.
Sumnjivo: preklapanje 0.40
Odgovori: Kraków; Praga; Lwów; Bratysława; Toruń; Zamość; Budapeszt; Kamieniec Podolski; Czerniowce; Sandomierz; Telč 🚀; Bardejów 🚀; Lewocza; Kutná Hora; Cieszyn

### K0103_01 – Wymień miejscowości, których nazwa zawiera imię świętego.
Granice: Miasta i wsie w CZ, HU, PL, SK i UA, których nazwa zawiera imię świętego albo słowo Sankt, San, Sveti, Szent, Svatý lub Święty; góry, klasztory i rzeki się nie liczą.
Sumnjivo: malo odgovora (7)
Odgovori: Szentendre; Szentes; Szentlőrinc; Szentgotthárd 🚀; Svätý Jur; Svatý Jan pod Skalou 🚀; Svatý Kopeček

### K0103_02 – Wymień miejscowości, których nazwa zawiera słowo oznaczające górę lub wzgórze.
Granice: Miasta i wsie w CZ, HU, PL, SK i UA, których nazwa zawiera słowo góra, hora, hegy, vrch lub podobne (np. Kutná Hora); nazwy samych gór się nie liczą.
Sumnjivo: malo odgovora (9)
Odgovori: Kutná Hora; Jelenia Góra; Zielona Góra; Góra Kalwaria; Góra Świętej Anny; Hegyeshalom; Vrchlabí 🚀; Swiatohirsk 🚀; Zlaté Hory

### K0103_03 – Wymień miejscowości, których nazwa oznacza „nowe”.
Granice: Miasta i wsie w CZ, HU, PL, SK i UA, których nazwa zawiera słowo nowy, nowa, nová, nové, nový, új lub Novo- w znaczeniu „nowe” (np. Nowy Sącz); nazwy z innych słów się nie liczą.
Odgovori: Nowy Sącz; Nowy Targ; Nowa Sól; Nový Jičín; Nové Zámky; Újszász; Nowy Dwór Mazowiecki; Nové Město nad Metují 🚀; Nové Mesto nad Váhom; Nowy Rozdół 🚀

### K0104_01 – Name najwyższe pojedyncze szczyty w Europie Środkowej i na Ukrainie.
Granice: Liczą się tylko pojedyncze, nazwane szczyty, które są znane lub bardzo wysokie; nie liczą się pasma górskie, przełęcze ani szczyty spoza tego regionu.
Odgovori: Gerlach; Łomnica 🚀; Kriváň; Rysy; Hoverla; Śnieżka; Babia Góra; Ďumbier; Kékes 🚀; Pip Iwan; Świnica

### K0104_02 – Name parki narodowe w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Granice: Liczą się tylko oficjalnie ustanowione parki narodowe; nie liczą się parki krajobrazowe, rezerwaty przyrody ani obszary chronione o innym statusie.
Odgovori: Tatrzański Park Narodowy; Białowieski Park Narodowy; Karkonoski Park Narodowy 🚀; Bieszczadzki Park Narodowy; Słowiński Park Narodowy; Pieniński Park Narodowy; Babiogórski Park Narodowy; Národní park Šumava; Národní park České Švýcarsko; Hortobágyi Nemzeti Park 🚀; Bükki Nemzeti Park; Aggteleki Nemzeti Park; Kiskunsági Nemzeti Park; Słowacki Raj; Niżne Tatry; Połoniny; Szacki Park Narodowy; Karpacki Park Narodowy

### K0104_03 – Name historyczne krainy i prowincje w Europie Środkowej i na Ukrainie.
Granice: Liczą się tylko tradycyjne nazwy regionów (np. Śląsk, Morawy), nie całe państwa ani obecne województwa, kraje związkowe czy komitaty; region musi leżeć przynajmniej częściowo w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Odgovori: Śląsk; Morawy; Wielkopolska; Małopolska; Galicja; Mazowsze; Pomorze; Podlasie; Kujawy; Spisz; Orawa; Liptów; Felvidék; Dunántúl; Nizina Węgierska; Podole; Wołyń; Bukowina; Zakarpacie 🚀; Huculszczyzna 🚀

### K0105_01 – Name nadmorską miejscowość, do której jeździ się latem na plażę.
Granice: Miejscowość nad Bałtykiem (Polska) lub nad Morzem Czarnym (Ukraina), znana z plaż i letniego wypoczynku; nie wyspy i nie uzdrowiska w górach.
Sumnjivo: preklapanje 0.35
Odgovori: Sopot; Międzyzdroje; Świnoujście; Łeba; Ustka; Hel; Kołobrzeg; Mielno; Władysławowo; Rewal; Darłowo; Dźwirzyno; Jastrzębia Góra; Stegna; Dąbki; Trzęsacz 🚀; Odessa; Zatoka; Czarnomorsk; Skadowsk 🚀

### K0105_02 – Name miejscowość w górach, znaną z nart i zimowego wypoczynku.
Granice: Miejscowość w górach lub na wzgórzach regionu, znana z tras narciarskich lub sportów zimowych; nie sztuczne hale i nie pojedyncze wyciągi.
Odgovori: Zakopane; Szczyrk; Wisła; Karpacz; Krynica-Zdrój; Szklarska Poręba; Szpindlerowy Młyn; Jasna; Szczyrbskie Pleso; Bukowel; Białka Tatrzańska; Harrachov 🚀; Pec pod Śnieżką; Tatrzańska Łomnica; Sławskie; Drahobrat 🚀

### K0105_03 – Name małą miejscowość portową lub rybacką nad morzem.
Granice: Małe miasteczko lub wieś z portem albo przystanią rybacką nad morzem lub zatoką; nie duże miasta i nie typowe kurorty plażowe.
Sumnjivo: malo odgovora (9)
Odgovori: Puck; Jastarnia; Kuźnica; Krynica Morska; Frombork; Tolkmicko; Kąty Rybackie 🚀; Oczaków 🚀; Hola Prystań

### K0106_01 – Wymień miasto w Czechach, na Węgrzech, w Polsce, na Słowacji lub Ukrainie, znane z ciężkiego przemysłu (hutnictwo, chemia, stocznie, maszyny) lub górnictwa.
Granice: Liczy się całe miasto w CZ, HU, PL, SK lub UA, a nie region, kopalnia czy pojedyncza fabryka. Miasta z przemysłem lekkim lub turystyką bez ciężkiej produkcji się nie liczą.
Sumnjivo: preklapanje 0.33
Odgovori: Katowice; Donieck; Ostrawa; Kraków; Dniepr; Zaporoże; Mariupol; Krzywy Róg; Charków; Ługańsk; Gdańsk; Szczecin; Košice; Miszkolc; Tatabánya; Dunaújváros 🚀; Kladno; Most; Karwina; Chorzów; Gliwice; Zabrze; Bytom; Sosnowiec; Dąbrowa Górnicza; Tychy; Płock; Tarnów; Kędzierzyn-Koźle; Lubin 🚀; Wałbrzych

### K0201_02 – Wymień nazwę jednostki pierwszego stopnia podziału administracyjnego w jednym z państw regionu.
Granice: Liczy się konkretna nazwa kraju związkowego, kraju, województwa, megye lub obwodu w CZ, HU, PL, SK lub UA (także Wiedeń i Budapeszt jako osobne jednostki). Nie liczą się ogólne określenia typu „województwo” ani nazwy powiatów i gmin.
Odgovori: Wiedeń; Dolna Austria; Górna Austria; Salzburg; Tyrol; Vorarlberg 🚀; Burgenland; Praga; Środkowoczeski; Południowomorawski; Morawsko-Śląski; Pilzneński; Ustecki; Liberecki; Królewskohradecki; Pardubicki; Karlowarski; Vysočina; Ołomuniecki; Zlínski; Bratysławski; Trnawski; Trenczyński; Nitrzański; Żyliński; Banskobystrzycki; Preszowski; Koszycki; Budapeszt; Pest; Baranya; Zala; Veszprém; Somogy; Vas; Győr-Moson-Sopron; Komárom-Esztergom; Fejér; Tolna; Bács-Kiskun; Békés; Csongrád-Csanád; Heves; Nógrád; Borsod-Abaúj-Zemplén; Hajdú-Bihar; Jász-Nagykun-Szolnok; Szabolcs-Szatmár-Bereg; Dolnośląskie; Małopolskie; Śląskie; Mazowieckie; Wielkopolskie; Pomorskie; Łódzkie; Lubelskie; Podkarpackie; Podlaskie; Warmińsko-mazurskie; Zachodniopomorskie; Lubuskie; Opolskie; Świętokrzyskie; Kujawsko-pomorskie; Kijów; Lwów; Odessa; Charków; Dniepropetrowsk; Donieck; Zaporoże; Zakarpacie 🚀; Połtawa; Winnica; Czerniowce; Iwano-Frankiwsk; Ługańsk; Chersoń; Mikołajów; Żytomierz; Czernihów; Sumy; Wołyń; Tarnopol; Czerkasy; Chmielnicki; Równe; Kirowohrad

### K0202_01 – Wymień stolicę województwa, kraju, megye lub obwodu w Europie Środkowej i na Ukrainie, która nie jest stolicą państwa.
Granice: Liczą się siedziby władz województw (PL), krajów (CZ, SK), megye (HU) i obwodów (UA). Nie liczą się stolice państw, czyli Warszawa, Praga, Bratysława, Budapeszt i Kijów.
Sumnjivo: preklapanje 0.47
Odgovori: Kraków; Wrocław; Poznań; Gdańsk; Łódź; Szczecin; Lublin; Białystok; Katowice; Olsztyn; Rzeszów; Kielce; Opole; Gorzów Wielkopolski 🚀; Zielona Góra; Toruń; Bydgoszcz; Brno; Ostrawa; Plzeň; Ústí nad Labem; Liberec; Hradec Králové; Pardubice; Jihlava; České Budějovice; Karlovy Vary; Olomouc; Zlín 🚀; Trnava; Trenčín; Nitra; Žilina; Banská Bystrica; Preszów; Koszyce; Debreczyn; Szeged; Pecz; Győr; Miszkolc; Nyíregyháza; Kecskemét; Székesfehérvár; Veszprém; Szombathely; Zalaegerszeg; Eger; Szolnok; Tatabánya; Salgótarján; Kaposvár; Szekszárd; Békéscsaba; Lwów; Iwano-Frankowsk; Tarnopol; Łuck; Równe; Użhorod; Czerniowce; Chmielnicki; Winnica; Żytomierz; Biała Cerkiew; Czerkasy; Połtawa; Charków; Sumy; Czernihów; Dniepr; Zaporoże; Odessa; Mikołajów; Chersoń; Kropywnicki

### K0202_03 – Wymień nazwaną przełęcz górską w Europie Środkowej i na Ukrainie.
Granice: Liczą się nazwane przełęcze i siodła górskie w Tatrach, Karpatach lub na granicach regionu. Nie liczą się same szczyty, drogi ani tunele.
Odgovori: Zawrat; Świnicka; Krzyżne; Kondracka; Liliowe; Priečne sedlo 🚀; Dukla; Łupków; Jabłonków; Jabłonica; Wereckie 🚀

### K0203_01 – Name stolice państw spoza Europy, które są znane podróżnikom z Europy Środkowej i Ukrainy.
Granice: Liczy się stolica każdego państwa leżącego w całości poza Europą. Nie liczą się miasta, które nie są stolicami, ani stolice państw leżących w Europie i Azji, jak Turcja czy Rosja.
Odgovori: Waszyngton; Pekin; Tokio; Kair; Seul; Ottawa; Meksyk; Buenos Aires; Brasília; Bangkok; Dżakarta; Nowe Delhi; Teheran; Bagdad; Rijad; Hawana; Nairobi; Kinszasa; Abudża; Akra; Addis Abeba; Algier; Rabat; Lima; Santiago; Bogota; Caracas; Manila; Hanoi; Kabul; Damaszek; Bejrut; Taszkent; Ułan Bator; Kuala Lumpur; Singapur; Canberra 🚀; Wellington 🚀; Kuwejt; Doha; Abu Zabi

### K0301_01 – Name rzeczy, miejsca lub sytuacje, które kierowca spotyka na długiej trasie autostradą w Europie Środkowej i na Ukrainie
Granice: Liczą się obiekty, miejsca i sytuacje na autostradzie lub drodze ekspresowej; nie liczą się miasta, kraje ani marki pojazdów.
Odgovori: Bramka poboru opłat; Stacja paliw; MOP; Korek; Wypadek drogowy; Fotoradar; Roboty drogowe; Objazd; Pas awaryjny; Zjazd awaryjny dla ciężarówek 🚀; Zwierzęta na drodze; Most; Tunel; Punkt kontroli granicznej; Kontrola policyjna; Znak ograniczenia prędkości; Tablica zmiennej treści; Waga samochodowa 🚀; Winieta

### K0301_02 – Name znane tunele drogowe w Europie Środkowej i na Ukrainie
Granice: Liczą się nazwane tunele dla samochodów w krajach regionu, także górskie; nie liczą się tunele kolejowe ani tunele poza regionem.
Sumnjivo: malo odgovora (6)
Odgovori: Tunel Blanka; Tunel Mrázovka; Tunel Ejpovice 🚀; Tunel Višňové; Tunel Ľubochňa; Tunel Branisko 🚀

### K0302_01 – Wymień część wagonu lub lokomotywy, którą można zobaczyć w pociągach w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się każda część wagonu lub lokomotywy, wewnątrz lub na zewnątrz; nie liczą się nazwy pociągów, stacji ani przewoźników.
Odgovori: Okno; Drzwi; Koło; Pantograf; Siedzenie; Uchwyt; Dach; Podłoga; Bufer; Sprzęg; Półka bagażowa; Stolik; Toaleta; Klimatyzator; Gaśnica; Wycieraczka; Reflektor; Hamulec; Wózek; Oś; Stopień; Kabina maszynisty; Wyświetlacz; Głośnik; Lusterko; Tarcza hamulcowa; Popielniczka; Nastawnik 🚀; Piaskownica 🚀

### K0303_02 – Name eine Automarke, die in Mittel- und Osteuropa sowie in der Ukraine bekannt ist.
Granice: Nur Marken von Personenkraftwagen, die in Europa verkauft oder gebaut werden; keine Modellnamen, keine Lkw-, Bus- oder Motorradmarken.
Odgovori: Volkswagen; Škoda; Opel; Ford; Renault; Peugeot; Citroën; Fiat; Toyota; Mercedes-Benz; BMW; Audi; Seat; Dacia; Lada; ZAZ; Kia; Hyundai; Volvo; Mazda; Honda; Suzuki; Nissan; Tatra 🚀; Syrena 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0303_03 – Name einen Fahrzeugtyp, der auf Straßen in Mittel- und Osteuropa sowie in der Ukraine fährt.
Granice: Nur Fahrzeuge, die auf der Straße fahren; keine Züge, Straßenbahnen, Schiffe oder Flugzeuge.
Odgovori: Personenkraftwagen; Lkw; Bus; Motorrad; Roller; Moped; Fahrrad; Transporter; Kleinbus; Pick-up; Sattelzugmaschine; Traktor; Trolleybus 🚀; Quad 🚀; Krankenwagen; Feuerwehrauto; Polizeiwagen; Taxi; Wohnmobil; Elektroroller; Anhänger; Kombi; Geländewagen

### K0304_01 – Name linię lotniczą, która obsługuje loty do Polski, Czech, Słowacji, Węgier lub Ukrainy albo w obrębie tych krajów, także tanią linię.
Granice: Liczy się każda linia z regularnymi lub sezonowymi lotami pasażerskimi do tych krajów albo między nimi (także tanie linie). Nie liczą się sojusze, lotniska ani samoloty.
Odgovori: LOT; Ryanair; Wizz Air; Lufthansa; easyJet; Austrian Airlines; Turkish Airlines; Eurowings; Czech Airlines; Ukraine International Airlines; Swiss; KLM; Air France; Qatar Airways; Smartwings; SAS; Norwegian; Brussels Airlines; Air Serbia 🚀; Enter Air 🚀

### K0304_02 – Name producenta lub model samolotu, którym lata się nad Europą Środkową lub Ukrainą.
Granice: Liczy się producent samolotów (firma) albo konkretny model samolotu pasażerskiego lub sławny samolot, widziany w tym regionie. Nie liczą się linie lotnicze ani lotniska.
Odgovori: Airbus; Boeing; Airbus A320; Boeing 737; Airbus A321; Airbus A330; Airbus A350; Airbus A380; Boeing 777; Boeing 787; Boeing 767; Boeing 757; Embraer; Embraer E190; ATR; Bombardier; Bombardier Q400; Antonov; Antonov An-2; Antonov An-225 Mriya 🚀; Tupolev; Tupolev Tu-154; Iljuszyn; Sukhoi Superjet; Jakowlew 🚀

### K0402_02 – Podaj wąwóz, kanion lub jaskinię turystyczną w regionie (Czechy, Polska, Słowacja, Węgry, Ukraina).
Granice: Naturalne wąwozy, kaniony i jaskinie, które są udostępnione turystom. Sztuczne tunele, kopalnie i podziemia wykute przez ludzi się nie liczą.
Odgovori: Dobšinská ľadová jaskyňa; Demänovská jaskyňa; Domica; Belianska jaskyňa; Baradla; Macocha; Punkevní jeskyně; Optymistychna 🚀; Dniester-Schlucht; Przełom Dunajca; Wąwóz Homole; Wąwóz Ojcowski; Edmundova soutěska 🚀; Hornádska tiesňava; Suchá Belá; Szalajka-völgy; Ochtinská aragonitová jaskyňa; Jasovská jaskyňa; Pál-völgyi-barlang

### K0403_02 – Wymień półwysep lub przylądek na terenie Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Tylko nazwane półwyspy i przylądki. Wyspy się nie liczą. Mierzeje (wąskie piaszczyste pasy lądu) się nie liczą.
Sumnjivo: malo odgovora (9)
Odgovori: Krym; Półwysep Helski; Półwysep Kerczeński; Przylądek Rozewie; Tihany 🚀; Półwysep Tarchankut; Przylądek Kazantyp; Przylądek Chersonez; Przylądek Fiolent 🚀

### K0404_01 – Wymień znany las lub obszar leśny (nazwany) w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczą się nazwane lasy, puszcze i regiony leśne; pojedyncze drzewa i parki (także parki narodowe) się nie liczą.
Odgovori: Puszcza Białowieska; Puszcza Kampinoska 🚀; Puszcza Augustowska; Puszcza Notecka; Bory Tucholskie 🚀; Puszcza Knyszyńska; Křivoklátsko; Třeboňsko; Gemenci-erdő; Ipolyerdő

### K0404_02 – Wymień nazwaną dolinę (rzeczną lub górską) w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczą się tylko nazwane doliny; całe regiony i pasma górskie się nie liczą.
Odgovori: Dolina Wisły; Dolina Odry 🚀; Dolina Wełtawy; Dolina Łaby; Dolina Dunaju; Dolina Tisy; Dolina Kościeliska; Dolina Chochołowska; Dolina Strążyska; Dolina Prądnika; Dolina Dunajca; Dolina Vrátna; Dolina Demänovská; Dolina Hornádu; Dolina Tichá 🚀; Dolina Szalajka

### K0405_01 – Name dziko żyjące zwierzę, które w tym regionie jest objęte ochroną jako zagrożone lub chronione gatunkowo.
Granice: Tylko dziko żyjące zwierzęta objęte ochroną gatunkową lub uznane za zagrożone; nie zwierzęta domowe ani hodowlane; nie liczy się samo występowanie w parku narodowym.
Sumnjivo: preklapanje 0.43
Odgovori: żubr; wilk; ryś; niedźwiedź brunatny; sokół wędrowny; rosomak; orlik krzykliwy; wydra; bocian czarny; traszka grzebieniasta; nietoperz podkowiec mały; orzeł przedni; kumak nizinny 🚀; pachnica dębowa 🚀

### K0405_02 – Name chroniony obszar w tym regionie, który nie jest parkiem narodowym.
Granice: Nazwa parku krajobrazowego, obszaru chronionego krajobrazu (CHKO), rezerwatu biosfery lub podobnego obszaru; nie park narodowy.
Odgovori: Biele Karpaty; Malé Karpaty; Beskidy; Jeseníky; Český kras; Křivoklátsko; Park Krajobrazowy Orlich Gniazd; Mazurski Park Krajobrazowy; Karpacki Rezerwat Biosfery; Park Krajobrazowy Puszczy Knyszyńskiej; Ponitrie; Strážovské vrchy; Velencei-tó 🚀; Blanský les 🚀

### K0406_02 – Wymień znany wodospad w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwany wodospad; nie liczą się progi wodne, fontanny ani kaskady bez nazwy.
Sumnjivo: malo odgovora (8)
Odgovori: Wielka Siklawa; Wodospad Szklarki 🚀; Mumlavský vodopád; Pančavský vodopád; Studenovodské vodopády; Fátyol-vízesés; Szypit 🚀; Probij

### K0502_01 – Name miasto w Europie, do którego ludzie z Polski, Czech, Słowacji, Węgier lub Ukrainy chętnie jeżdżą na weekendowy wyjazd (city break).
Granice: Nie kraje, tylko miasta. Liczy się każde miasto w Europie, również w krajach regionu, jeśli ludzie stamtąd jeżdżą tam na weekend.
Sumnjivo: preklapanje 0.33
Odgovori: Wiedeń; Budapeszt; Praga; Kraków; Berlin; Paryż; Rzym; Barcelona; Londyn; Amsterdam; Kijów; Lwów; Bratysława; Wenecja; Lizbona; Ateny; Florencja; Madryt; Monachium; Drezno; Brno; Kopenhaga; Lublana 🚀; Dubrownik 🚀

### K0601_01 – Wymień ręczne narzędzie ogrodowe lub polowe, którym się kopie, grabi, tnie lub zbiera.
Granice: Liczy się narzędzie używane ręcznie w ogrodzie lub na polu. Nie liczą się narzędzia z silnikiem (kosiarka, kosa spalinowa, piła spalinowa) ani maszyny rolnicze.
Odgovori: Łopata; Motyka; Grabie; Szpadel; Widły; Sekator; Kosa; Sierp; Nożyce do żywopłotu; Grabki; Łopatka ogrodnicza; Rydel 🚀; Cep 🚀

### K0602_02 – Wymień maszynę rolniczą.
Granice: pojazdy i maszyny używane w gospodarstwie rolnym; bez narzędzi ręcznych
Odgovori: Traktor; Kombajn; Pług; Siewnik; Opryskiwacz; Przyczepa rolnicza; Brona; Sieczkarnia; Dojarka; Prasa do słomy; Kosiarka rolnicza; Rozrzutnik obornika 🚀; Beczkowóz 🚀; Kopaczka do ziemniaków

### K0603_01 – Wymień materiał, którym pokrywa się dach lub zewnętrzną ścianę budynku.
Granice: Materiały pokrycia dachu lub elewacji, np. dachówka, blacha, tynk; nie liczą się farby wewnętrzne, tapety ani konstrukcja nośna.
Odgovori: dachówka; blacha trapezowa; blachodachówka; blacha falista; papa; eternit; tynk; cegła klinkierowa; blacha cynkowa; gont; łupek; siding; deska elewacyjna; strzecha 🚀; onduline 🚀; membrana dachowa; szkło elewacyjne

### K0603_02 – Wymień metal lub stop metalu, który używa się w budownictwie do rur, dachów lub narzędzi.
Granice: Czysty metal lub stop; nie liczą się gotowe produkty (np. gwoździe, śruby) ani konkretne przedmioty.
Sumnjivo: preklapanje 0.33
Odgovori: stal; aluminium; miedź; stal nierdzewna; cynk; mosiądz; żelazo; żeliwo; brąz; ołów 🚀; cyna; tytan 🚀

### K0604_01 – Wymień element okuć, zamka lub mechanizmu drzwi albo okna.
Granice: Liczy się każda część okuć, zamka lub mechanizmu drzwi i okien (np. zawias, klamka, wkładka). Nie liczą się całe drzwi, okno, szyba ani narzędzia do montażu.
Odgovori: zawias; klamka; gałka; zamek; wkładka; zasuwa; rygiel; zatrzask; łańcuch; wizjer 🚀; ościeżnica; uszczelka; próg; domykacz 🚀; rozwórka

### K0605_01 – Wymień rodzaj budynku według przeznaczenia lub kształtu.
Granice: Liczy się ogólny rodzaj budynku (np. dom, kościół, fabryka); nie liczy się konkretny obiekt z nazwą własną ani część budynku.
Odgovori: dom; kościół; fabryka; szkoła; szpital; sklep; hotel; cerkiew; zamek; pałac; dworzec; ratusz; magazyn; garaż; teatr; stadion; blok; kamienica; willa; stodoła; młyn; biurowiec; synagoga; chata; schronisko; kapliczka 🚀; wiatrak 🚀

### K0605_02 – Wymień część budynku, z której zbudowany jest dom.
Granice: Liczy się część konstrukcyjna lub element budynku (np. dach, ściana, belka); nie liczą się pomieszczenia, meble ani materiały budowlane.
Odgovori: dach; ściana; fundament; okno; drzwi; podłoga; sufit; komin; schody; balkon; belka; rynna; dachówka; parapet; strop; filar; kolumna; taras; okap; próg; krokiew; nadproże; ganek; framuga; kalenica 🚀; gzyms 🚀

### K0606_01 – Wymień kolor farby, którą często maluje się ściany w mieszkaniu.
Granice: Liczy się nazwa koloru lub odcienia używana w sklepach z farbami i w domach; nie liczy się nazwa marki ani rodzaj farby (np. lateks, emulsja).
Odgovori: biały; szary; beżowy; kremowy; niebieski; zielony; żółty; czerwony; brązowy; czarny 🚀; różowy; miętowy; pomarańczowy; kawowy; oliwkowy; musztardowy; turkusowy; łososiowy; grafitowy; ecru 🚀

### K0606_02 – Wymień tekstylny przedmiot, którym dekoruje się lub wyposaża pokój w domu.
Granice: Liczy się przedmiot z tkaniny do ozdabiania lub wyposażania pomieszczenia; nie liczą się pościel, ręczniki i ubrania.
Odgovori: zasłona; firana; dywan; poduszka; obrus; koc; narzuta; chodnik; pled 🚀; makata 🚀; kapa; serweta; bieżnik; lambrekin; portiera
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31504_01 – Wymień pluszowe zwierzę lub postać z bajki, z którymi dzieci w tym regionie chętnie się bawiły i spały jako miękkie zabawki; liczy się rodzaj zwierzęcia lub bohatera, nie konkretna marka czy sklep.
Granice: 
Odgovori: Miś; Zajączek; Piesek; Kotek; Krecik; Kubuś Puchatek; Słonik 🚀; Żyrafa; Pingwin; Czeburaszka 🚀

### D31505_01 – Wymień słoną przekąskę, którą jedzą uczniowie na przerwie w szkole.
Granice: Liczy się słona przekąska do jedzenia w przerwie; słodycze, kanapki i napoje się nie liczą.
Sumnjivo: malo odgovora (9)
Odgovori: Chipsy; Precelki; Paluszki słone; Orzeszki ziemne; Krakersy; Prażynki; Pestki słonecznika; Sucharki 🚀; Lupinowe ziarna 🚀

### D31506_01 – Wymień choroby, na które dzieci w dzieciństwie najczęściej chorowały.
Granice: Liczą się choroby i dolegliwości typowe dla dzieci; nie liczą się leki, zabiegi ani choroby typowe głównie dla dorosłych.
Sumnjivo: preklapanje 0.35
Odgovori: ospa wietrzna; świnka; angina; katar; odra; różyczka; grypa; zapalenie ucha; biegunka; krztusiec; szkarlatyna; zapalenie oskrzeli; zapalenie spojówek; opryszczka; grzybica; astma; błonica; świerzb; owsica 🚀; wszawica 🚀

### D31604_01 – Wymień język programowania, czyli język, w którym pisze się programy komputerowe.
Granice: Liczy się nazwa języka programowania (np. Python, Java); nie liczy się framework, biblioteka, edytor ani język znaczników i stylów (np. HTML, CSS).
Odgovori: Python; Java; JavaScript; C; C++; C#; PHP; Ruby; Swift; Go; Rust; Kotlin; TypeScript; Pascal; Delphi; Visual Basic; Basic; Perl; Fortran; COBOL; Scala; R; Dart; Lua; Haskell; Objective-C; Prolog; Lisp; Algol; Erlang; Elixir; Julia; Clojure; Ada; Smalltalk; Brainfuck 🚀; Malbolge 🚀

### D31706_01 – Wymień ubranie lub dodatek, który ludzie noszą na sobie w chłodną lub deszczową pogodę w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się rzecz noszona na ciele (ubranie, nakrycie głowy, obuwie, rękawiczki, dodatek); parasol, torba i inne przedmioty, których się nie zakłada, się nie liczą.
Odgovori: płaszcz; kurtka; trencz 🚀; parka; pelerynka; szalik; czapka; kapelusz; rękawiczki; kozaki; botki; kalosze; sweter; bluza; golf; polar; kamizelka; kardigan; wiatrówka 🚀; rajstopy; nauszniki

### D31803_01 – Wymień przedmiot, który kibic zakłada na siebie lub zabiera ze sobą na mecz piłkarski.
Granice: Liczy się rzecz osobista, którą kibic nosi lub przynosi na mecz; nie liczą się elementy stadionu, jedzenie ani stroje piłkarzy.
Odgovori: szalik; koszulka; czapka; flaga; transparent; bęben; trąbka; grzechotka; rękawiczki; bluza z kapturem; kurtka klubowa; megafon; maskotka; opaska na rękę; chorągiewka; kubek; peruka w barwach klubu 🚀; parasolka w barwach klubu 🚀

### D31804_01 – Wymień bramkarza, który bronił bramki reprezentacji Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Liczy się bramkarz, który w co najmniej jednym oficjalnym meczu tej reprezentacji (lub Czechosłowacji) stał w bramce; nie liczą się trenerzy, zawodnicy z pola ani reprezentacje młodzieżowe.
Sumnjivo: preklapanje 0.40
Odgovori: Jan Tomaszewski; Jerzy Dudek; Artur Boruc; Wojciech Szczęsny; Łukasz Fabiański; Józef Młynarczyk; Petr Čech; Gábor Király; Gyula Grosics 🚀; Oleksandr Szowkowskyj; Andrij Pjatow; Ján Mucha; Pavel Srníček; Jaroslav Drobný 🚀; Ivo Viktor

### D31901_01 – Wymień państwo, które zdobyło medal na letnich igrzyskach olimpijskich.
Granice: Liczy się każde państwo (obecne lub dawne), które zdobyło przynajmniej jeden medal na letnich igrzyskach olimpijskich w dowolnej dyscyplinie. Nie liczą się miasta, pojedynczy sportowcy ani zimowe igrzyska.
Odgovori: Polska; Czechy; Węgry; Słowacja; Ukraina; Niemcy; Francja; Włochy; Hiszpania; Wielka Brytania; Stany Zjednoczone; Kanada; Meksyk; Brazylia; Argentyna; Chile; Kolumbia; Peru; Ekwador; Wenezuela; Urugwaj; Kuba; Jamajka; Trynidad i Tobago; Bahamy; Grenada 🚀; Dominikana; Portoryko; Panama; Kostaryka; Australia; Nowa Zelandia; Fidżi 🚀; Japonia; Chiny; Korea Południowa; Korea Północna; Tajwan; Indie; Pakistan; Iran; Turcja; Izrael; Irak; Indonezja; Tajlandia; Filipiny; Singapur; Sri Lanka; Mongolia; Kazachstan; Uzbekistan; Kirgistan; Azerbejdżan; Armenia; Gruzja; Białoruś; Rosja; Związek Radziecki; Drużyna Zjednoczona (1992); Czechosłowacja; Jugosławia; Niemiecka Republika Demokratyczna; Republika Federalna Niemiec (1949–1990); Austria; Szwajcaria; Belgia; Holandia; Dania; Szwecja; Norwegia; Finlandia; Islandia; Irlandia; Luksemburg; Grecja; Portugalia; Rumunia; Bułgaria; Chorwacja; Słowenia; Serbia; Bośnia i Hercegowina; Litwa; Łotwa; Estonia; Mołdawia; Kosowo; Algieria; Maroko; Tunezja; Egipt; Etiopia; Kenia; Uganda; Nigeria; Republika Południowej Afryki; Botswana; Bahrajn

### D31903_01 – Wymień sprzęt ochronny, który sportowcy zakładają, aby uniknąć urazu.
Granice: Liczy się wyłącznie sprzęt noszony na ciele podczas uprawiania sportu, który ma chronić przed urazem; nie liczą się sprzęt treningowy ani zwykła odzież sportowa.
Sumnjivo: preklapanje 0.46
Odgovori: Kask; Ochraniacze na piszczele; Ochraniacz na zęby; Nakolanniki; Ochraniacze na łokcie; Kamizelka ratunkowa; Gogle ochronne; Rękawice bokserskie; Ochraniacz na nadgarstki; Ochraniacze na barki; Ochraniacz piersi; Muszla ochronna 🚀; Maska szermiercza 🚀

### D31904_01 – Wymień konkurencje lekkoatletyczne.
Granice: Liczy się każda konkurencja lekkoatletyczna: biegi na bieżni, skoki, rzuty, chód, biegi uliczne i wielobojów. Nie liczą się pływanie, kolarstwo, przełaj ani sporty drużynowe.
Odgovori: bieg na 100 m; bieg na 200 m; bieg na 400 m; bieg na 800 m; bieg na 1500 m; bieg na 5000 m; bieg na 10 000 m; bieg na 110 m przez płotki; bieg na 400 m przez płotki; bieg z przeszkodami na 3000 m; sztafeta 4x100 m; sztafeta 4x400 m; maraton; półmaraton; bieg uliczny na 10 km; chód sportowy 🚀; skok wzwyż; skok o tyczce; skok w dal; trójskok; pchnięcie kulą; rzut dyskiem; rzut młotem; rzut oszczepem; siedmiobój 🚀; dziesięciobój

### D31906_01 – Wymień konstruktora samochodów wyścigowych lub zespół wyścigowy, który jest znany kibicom w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się marka lub zespół, który startuje lub startował w wyścigach (Formuła 1, rajdy, wyścigi długodystansowe, serie GT); nie liczą się kierowcy, tory ani nazwy serii wyścigowych.
Odgovori: Ferrari; Mercedes; Red Bull; McLaren; Porsche; Audi; BMW; Williams; Renault; Toyota; Honda; Ford; Peugeot; Škoda; Subaru; Hyundai; Citroën; Alpine; Aston Martin; Alfa Romeo; Lancia; Opel; Volkswagen; Lamborghini; Mazda 🚀; Dallara 🚀; Lotus; Jaguar; Haas; Tyrrell; Ligier; Benetton

### D32002_01 – Wymień rasę psa, którą w Polsce, Czechach, na Słowacji, Węgrzech i na Ukrainie często trzyma się jako psa domowego lub rodzinnego.
Granice: Liczy się każda rasa czystej krwi, którą w tych krajach często spotyka się jako psa domowego; kundle, mieszańce i rasy bardzo rzadkie się nie liczą.
Odgovori: Labrador retriever; Golden retriever; Owczarek niemiecki; Jamnik; Yorkshire terrier; Chihuahua; Pudel; Buldog francuski; Mops; Beagle; Dobermann; Rottweiler; Bokser; Husky syberyjski; Cocker spaniel; Maltańczyk; Shih tzu; Pekińczyk; Sznaucer; Bernardyn; Dog niemiecki; Cavalier King Charles spaniel; Bichon frise; Pinczer; Shiba inu 🚀; Chow chow 🚀

### D32101_01 – Wymień drzewo lub krzew, którego kwiaty wiosną są charakterystyczną ozdobą lasu, parku lub ogrodu.
Granice: Liczy się tylko drzewo lub krzew, którego kwitnienie w marcu, kwietniu lub maju jest wyraźnie widoczne. Nie liczą się zioła, kwiaty łąkowe ani krzewy kwitnące tylko latem lub jesienią.
Sumnjivo: preklapanje 0.33
Odgovori: Wiśnia; Czereśnia; Jabłoń; Grusza; Śliwa; Migdałowiec; Tarnina; Głóg; Kasztanowiec; Lilak; Forsycja; Magnolia; Leszczyna; Wierzba; Olcha; Dereń jadalny 🚀; Mahonia 🚀; Kalina

### D32106_01 – Wymień dziko rosnącą jagodę, którą zbiera się w lasach, na polanach lub na torfowiskach.
Granice: Liczą się jagody rosnące dziko w lasach i na łąkach regionu. Owoce uprawiane w ogrodach (np. truskawka ogrodowa, porzeczka, uprawna malina) się nie liczą.
Sumnjivo: malo odgovora (9)
Odgovori: Jagoda czarna (borówka czarna); Poziomka (truskawka leśna); Jeżyna; Malina leśna; Borówka brusznica (czerwona borówka); Jarzębina; Czarny bez (owoc); Żurawina błotna 🚀; Dereń jadalny 🚀

### D32203_01 – Wymień fizyka lub chemika, który urodził się albo głównie pracował w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwisko naukowca związanego z jednym z tych pięciu krajów przez urodzenie lub główną pracę badawczą; nie liczą się badacze z innych krajów, nawet jeśli mieli w regionie krótki pobyt.
Odgovori: Maria Skłodowska-Curie; Loránd Eötvös; Albert Szent-Györgyi; John von Neumann; Ernst Mach; Jaroslav Heyrovský; Otto Wichterle; Ignacy Mościcki; Marian Smoluchowski; Theodore von Kármán; Dennis Gabor; Ányos Jedlik 🚀; Jozef Murgaš 🚀; Ignacy Łukasiewicz; Jan Czochralski; George Gamow; Ivan Puluj; Edward Teller; Leo Szilard; Ludwik Hirszfeld; Jan Evangelista Purkyně; Aurel Stodola; Prokop Diviš; Kazimierz Funk

### D32402_01 – Wymień gesty rąk lub ciała, którymi ludzie w Polsce, na Słowacji, w Czechach, na Węgrzech lub na Ukrainie porozumiewają się na co dzień i które mają wyraźne, powszechnie znane znaczenie.
Granice: Liczy się gest rąk lub ciała używany w codziennych rozmowach w co najmniej kilku krajach regionu, o jasnym znaczeniu (np. kiwanie głową). Nie liczą się ogólne określenia mimiki, gesty znane tylko z filmów, sportu lub z jednego kraju, ani zwykłe ruchy bez znaczenia.
Odgovori: kiwanie głową na tak; kręcenie głową na nie; wzruszenie ramionami; uniesiony kciuk; kciuk w dół; machanie ręką na pożegnanie; palec przyłożony do ust; kręcenie palcem przy skroni; palec wskazujący przywołujący; dłoń wyciągnięta przed siebie; gest OK z kółkiem z palców; przesunięcie palcem po gardle; rozkładanie rąk; pocieranie kciuka o palce; skrzyżowane palce 🚀; dotknięcie nosa palcem 🚀

### D32403_01 – Wymień powieści, które uczniowie w szkołach w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie czytają jako lektury.
Granice: Liczą się tytuły powieści (także historycznych lub młodzieżowych), które w co najmniej jednym z tych krajów są czytane na lekcjach jako lektura obowiązkowa lub zalecana; nie liczą się nowele, opowiadania, wiersze, dramaty ani książki czytane tylko prywatnie.
Odgovori: Lalka; Quo vadis; Krzyżacy; Ogniem i mieczem; Nad Niemnem; Wojna i pokój; Anna Karenina; Zbrodnia i kara; Mistrz i Małgorzata; Madame Bovary; Robinson Crusoe; Ania z Zielonego Wzgórza; Babička 🚀; Chłopcy z Placu Broni 🚀; Zachar Berkut

### D32103_01 – Wymień trującego grzyba, który rośnie na pniakach lub martwym drewnie.
Granice: Liczy się grzyb trujący lub śmiertelnie trujący, który rośnie na drewnie (pniaki, martwe pnie, korzenie drzew), a nie na ziemi wśród mchu i ściółki.
Sumnjivo: kratak popis (3) – dugi rep ga dopunjuje
Odgovori: Osłonak ceglastozłotny; Łuskwiak obrzeżony 🚀; Ostrygówka oliwkowa 🚀
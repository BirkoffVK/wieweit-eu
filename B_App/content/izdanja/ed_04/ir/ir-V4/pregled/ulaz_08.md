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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1905_01 – Wymień koszykarza, którego znają kibice w Czechach, na Węgrzech, w Polsce, na Słowacji i na Ukrainie.
Granice: Zawodnik koszykówki dowolnej ligi i narodowości; nie kluby, nie trenerzy ani działacze.
Odgovori: Michael Jordan; LeBron James; Kobe Bryant; Stephen Curry; Shaquille O'Neal; Magic Johnson; Larry Bird; Kareem Abdul-Jabbar; Hakeem Olajuwon; Giannis Antetokounmpo; Nikola Jokić; Luka Dončić; Dirk Nowitzki; Dražen Petrović 🚀; Vlade Divac; Pau Gasol; Tony Parker; Yao Ming; Marcin Gortat; Šarūnas Jasikevičius 🚀; Tomáš Satoranský

### K1906_01 – Wymień kolarza z Polski, Czech, Słowacji, Węgier lub Ukrainy, który startował w Tour de France.
Granice: Liczy się każdy kolarz urodzony w jednym z tych krajów, który przynajmniej raz wystartował w Tour de France; kolarze innych narodowości się nie liczą.
Sumnjivo: malo odgovora (8)
Odgovori: Peter Sagan; Michał Kwiatkowski; Rafał Majka; Roman Kreuziger; Yaroslav Popovych 🚀; Petr Vakoč; Peter Velits; Jan Svorada 🚀

### K2001_01 – Wymień rybę żyjącą na wolności w rzekach, jeziorach lub morzu w Europie Środkowej i na Ukrainie.
Granice: Liczy się gatunek ryby żyjącej dziko; ryby akwariowe nie liczą się.
Odgovori: Szczupak; Sum; Karp; Okoń; Pstrąg; Łosoś; Węgorz; Płoć; Leszcz; Lin; Sandacz; Ciernik; Krąp; Kleń; Brzana; Troć; Jesiotr; Jaź; Certa; Strzebla; Lipień; Głowacz 🚀; Minóg 🚀

### K2001_02 – Wymień małego dzikiego ssaka, którego można spotkać w ogrodach lub parkach w Europie Środkowej i na Ukrainie.
Granice: Tylko małe dzikie ssaki; ptaki i zwierzęta domowe (np. kot, pies, chomik) nie liczą się, duże zwierzęta też nie.
Odgovori: Jeż; Wiewiórka; Kret; Szczur wędrowny; Mysz domowa; Mysz leśna; Mysz polna; Karlik; Łasica; Gronostaj; Kuna domowa; Nornik; Nornica ruda; Karczownik; Ryjówka aksamitna; Ryjówka malutka; Popielica 🚀; Soń orzeszek 🚀

### K2003_01 – Wymień ptaka wodnego, który żyje na jeziorach lub rzekach w Polsce, Czechach, na Słowacji, Węgrzech lub na Ukrainie.
Granice: Liczy się ptak żyjący na słodkiej wodzie (jezioro, staw, rzeka) w regionie; ptaki morskie oraz ptaki z zoo, hodowli i z domowych klatek się nie liczą.
Odgovori: Kaczka krzyżówka; Łabędź niemy; Gęś gęgawa; Czapla siwa; Kormoran czarny 🚀; Perkoz dwuczuby 🚀; Łyska; Kokoszka wodna; Czernica; Głowienka; Gągoł; Cyraneczka; Płaskonos; Łabędź krzykliwy; Mewa śmieszka; Rybitwa rzeczna; Czapla biała; Czapla purpurowa; Bąk; Perkozek; Gęś białoczelna; Gęś zbożowa

### K2003_02 – Wymień kolorowego dzikiego ptaka, który żyje w Polsce, Czechach, na Słowacji, Węgrzech lub na Ukrainie.
Granice: Liczą się dzikie ptaki znane z jaskrawych barw w regionie; ptaki z zoo, hodowli oraz domowe (np. ptaki w klatkach) się nie liczą.
Odgovori: Zimorodek; Szczygieł; Sikora modraszka; Rudzik; Dudek; Wilga 🚀; Gil; Dzięcioł zielony; Sójka; Kopciuszek 🚀; Zięba; Pliszka żółta; Muchołówka żałobna; Makolągwa

### K2004_01 – Name małpę lub człekokształtną (naczelną), którą odwiedzający może zobaczyć w ogrodzie zoologicznym w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczą się wszystkie gatunki małp i człekokształtnych; nie liczą się lemury ani inne półmałpy, a także zwierzęta, które nie są naczelnymi.
Odgovori: Szympans; Goryl; Orangutan; Makak; Gibon; Pawian; Makak magot; Bonobo; Kapucyn; Koczkodan; Mandryl; Sajmiri; Tamaryna; Marmozeta; Makak japoński 🚀; Dżelada 🚀; Mangabej; Langur; Gwenon; Kolobus; Siamang; Wyjec; Aotus; Saki

### K2005_01 – Wymień chrząszcza, który występuje w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Granice: Liczy się każdy gatunek chrząszcza żyjącego w tym regionie, także pospolite chrząszcze z ogrodu i lasu. Nie liczą się inne owady (np. pszczoły, muchy, motyle), nawet jeśli nazywane są „robakami”.
Odgovori: Biedronka siedmiokropka; Stonka ziemniaczana; Chrabąszcz majowy; Jelonek rogacz; Żuk gnojowy; Kornik drukarz; Biegacz ogrodowy; Złotnik; Świetlik 🚀; Majka 🚀; Ryjkowiec zbożowy; Kozioróg dębosz

### K2006_01 – Wymień rasę konia lub kuca.
Granice: Liczy się nazwa rasy konia lub kuca, także zagranicznej, o ile znana jest w tym regionie. Nie liczy się maść, płeć, typ użytkowy (np. koń pociągowy) ani samo słowo „koń”.
Odgovori: Koń huculski; Koń lipicański; Koń arabski; Pełnej krwi angielskiej; Koń śląski; Konik polski; Koń małopolski; Koń wielkopolski; Koń trakeński; Koń hanowerski; Koń holsztyński; Koń oldenburski; Koń fryzyjski; Koń andaluzyjski; Koń nonius; Koń szagija; Koń kladrubski 🚀; Koń ardeński; Koń belgijski; Koń haflinger; Kuc szetlandzki; Kuc walijski; Kuc islandzki; Koń connemara; Koń appaloosa 🚀; Koń mustang; Koń quarter horse; Kłusak orłowski; Koń ukraiński jeździecki; Koń sztumski

### K2102_01 – Wymień dziko rosnącą roślinę, która sama pojawia się na polach, przydrożach lub w ogrodach.
Granice: Liczy się każda roślina, która wyrasta sama, bez siewu i sadzenia, na polu, poboczu drogi lub w ogrodzie. Nie liczą się rośliny uprawne ani celowo posadzone kwiaty.
Odgovori: Mak polny; Rumianek pospolity; Mniszek lekarski; Pokrzywa zwyczajna; Chaber modry; Babka lancetowata; Łopian większy; Szczaw zwyczajny; Koniczyna biała; Perz właściwy 🚀; Komosa biała; Fiołek polny; Przetacznik; Rdest ptasi; Kąkol polny 🚀

### K2104_01 – Wymień kaktus lub sukulent, który hoduje się w domu w doniczce.
Granice: Liczy się nazwa rośliny (rodzaj lub popularna nazwa kaktusa albo sukulenta). Ogólne hasła typu „kaktus“ albo „sukulent“ się nie liczą.
Odgovori: Aloes; Kaktus bożonarodzeniowy; Wielkanocnik; Opuncja; Agawa; Grubosz; Kalanchoe; Echeweria; Wężownica 🚀; Rojnik; Rozchodnik; Korona cierniowa 🚀; Mammillaria; Gymnocalycium; Haworcja; Żywe kamienie; Eonium

### K2106_01 – Wymień jagodę, którą je się świeżą lub w dżemie.
Granice: Miękkie owoce jagodowe z krzewów i roślin runa, jedzone na surowo lub przetworzone; nie liczą się orzechy z drzew i krzewów.
Sumnjivo: preklapanje 0.43
Odgovori: Truskawka; Malina; Jeżyna; Borówka czernica; Porzeczka czerwona; Porzeczka czarna; Agrest; Borówka brusznica; Żurawina; Poziomka; Aronia; Ostrężyna; Rokitnik 🚀; Jagoda kamczacka 🚀

### K2106_02 – Wymień krzew, który sadzi się jako żywopłot lub ozdobę ogrodu.
Granice: Krzewy ozdobne lub żywopłotowe w ogrodach, parkach i na skwerach; nie liczą się drzewa, krzewy owocowe ani rośliny zielne.
Odgovori: Tuja; Forsycja; Lilak; Róża; Hortensja; Berberys; Ligustr; Bukszpan; Irga; Rododendron; Cis; Jałowiec; Jaśminowiec; Dereń; Kalina; Śnieguliczka; Pigwowiec; Azalia; Tawuła; Pęcherznica 🚀; Laurowiśnia 🚀

### K2202_01 – Wymień astronoma lub kosmonautę z Polski, Czech, Słowacji, Węgier lub Ukrainy.
Granice: Liczy się astronom lub kosmonauta, który urodził się w jednym z tych pięciu krajów albo tam pracował; nie liczą się astronauci bez takiego związku.
Odgovori: Mikołaj Kopernik; Milan Rastislav Štefánik 🚀; Vladimír Remek; Mirosław Hermaszewski; Jan Heweliusz; Pavel Popovych 🚀; Miklós Konkoly-Thege; Bertalan Farkas; Ľudmila Pajdušáková; Leonid Kadenyuk

### K2203_01 – Wymień prawo, zasadę lub zjawisko fizyczne nazwane od nazwiska jego odkrywcy, które omawia się w szkolnej fizyce.
Granice: Liczy się prawo, zasada lub efekt z nazwiskiem twórcy, omawiany w szkole podstawowej lub średniej w regionie; nie liczą się jednostki miary, prawa chemiczne ani pojęcia bez nazwiska.
Odgovori: Prawo Ohma; Zasada Archimedesa; Prawa Newtona; Prawo Hooke'a; Prawo Pascala; Prawo Coulomba; Efekt Dopplera; Prawo indukcji Faradaya; Prawo Boyle'a-Mariotte'a; Prawo Snelliusa; Prawo Lenza; Prawo Ampère'a; Prawo Gay-Lussaca; Prawo Kirchhoffa; Zasada Bernoulliego 🚀; Prawo Joule'a-Lenza; Efekt Magnusa 🚀; Prawo Torricellego

### K2204_01 – Wymień laureata Nagrody Nobla (dowolna kategoria, dowolny kraj), którego znają ludzie w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się nazwisko osoby, która otrzymała Nagrodę Nobla. Nie liczy się sama nagroda, instytucja ani kraj.
Odgovori: Maria Skłodowska-Curie; Albert Einstein; Lech Wałęsa; Wisława Szymborska; Czesław Miłosz; Henryk Sienkiewicz; Olga Tokarczuk; Matka Teresa; Thomas Mann; Erwin Schrödinger; Iwan Pawłow; Hermann Hesse; Elie Wiesel; Bertha von Suttner; Albert Szent-Györgyi; Katalin Karikó; Imre Kertész; György Hevesy; Ferenc Krausz; Lew Landau; Ilja Miecznikow; Roald Hoffmann 🚀; Józef Rotblat 🚀; Tadeusz Reichstein

### K2205_01 – Wymień klęski żywiołowe, które zapisały się w pamięci w Czechach, na Słowacji, w Polsce, na Węgrzech lub na Ukrainie.
Granice: Podaj nazwy znanych wydarzeń (np. konkretnej powodzi) albo rodzaje klęsk żywiołowych. Nie liczą się katastrofy technologiczne, np. awarie elektrowni.
Odgovori: Powódź; Lawina; Susza; Powódź 1997; Powódź w Pradze 2002; Gradobicie 🚀; Trąba powietrzna; Trzęsienie ziemi; Pożar lasu; Wielka powódź w Szegedzie 1879 🚀

### K2205_02 – Wymień nazwane wiatry oraz znane nazwane burze (orkany), które dotknęły Czechy, Słowację, Polskę, Węgry lub Ukrainę.
Granice: Podaj regionalne nazwy wiatrów z tego obszaru albo nazwane burze, którym nadano imię i które przeszły nad regionem. Nie liczą się wiatry z innych regionów, np. bora czy mistral.
Sumnjivo: malo odgovora (7)
Odgovori: Halny; Fén; Suchowiej 🚀; Kyrill; Xaver; Ciara; Eunice 🚀

### K2206_01 – Wymień figurę geometryczną płaską (dwuwymiarową), z którą spotykasz się w życiu codziennym lub w szkole.
Granice: Tylko figury płaskie (2D), nie bryły (np. sześcian, kula) i nie linie czy punkty. Każda figura liczy się raz, także w odmianie (np. trójkąt równoboczny to trójkąt).
Odgovori: kwadrat; prostokąt; trójkąt; koło; trapez; owal; serce; gwiazda; romb; równoległobok; pięciokąt; sześciokąt; ośmiokąt; elipsa; krzyż; deltoid 🚀; półksiężyc 🚀; łza

### K2301_01 – Name tytuł szlachecki lub królewski (rangę) używany w krajach regionu.
Granice: Liczy się tytuł lub ranga szlachecka, rycerska albo książęca czy arcyksiążęca (np. hrabia, baron); nie liczą się konkretne osoby, urzędy państwowe (np. prezydent, premier) ani król i cesarz.
Odgovori: Hrabia; Książę; Baron; Szlachcic; Rycerz; Markiz; Margrabia; Arcyksiążę; Palatyn 🚀; Burgrabia 🚀; Bojar
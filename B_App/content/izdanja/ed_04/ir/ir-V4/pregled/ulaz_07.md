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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1701_01 – Wymień sport lub zajęcie zimowe, które ludzie uprawiają na zewnątrz, na śniegu lub lodzie, w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się aktywność na śniegu lub lodzie, także na świeżym powietrzu; nie liczą się sporty letnie ani zajęcia odbywające się bez śniegu i lodu.
Odgovori: Narciarstwo zjazdowe; Snowboarding; Jazda na sankach; Jazda na łyżwach; Hokej na lodzie; Biegi narciarskie; Skoki narciarskie; Kulig; Bitwa na śnieżki; Biathlon; Curling; Łyżwiarstwo figurowe; Bobsleje; Morsowanie 🚀; Wędkarstwo na lodzie 🚀; Rakiety śnieżne; Tubing

### K1702_01 – Wymień kostiumy, w które przebierają się ludzie na karnawał lub bal przebierańców w krajach regionu.
Granice: Liczą się postacie, stroje i maski na przebierańców oraz karnawałowe przebrania, także zwierząt i tradycyjne postacie maskowe. Nie liczą się tradycyjne stroje ludowe ani nazwy imprez.
Odgovori: Pierrot; Arlekin; Klaun; Zorro; Batman; Superman; Spiderman; Czarownica; Czarodziej; Diabeł; Wampir; Szkielet; Duch; Pirat; Kowboj; Królewna Śnieżka; Kopciuszek; Syrenka; Kot w butach; Kot; Miś; Rycerz; Wiking; Kozak; Anioł; Jednorożec; Kominiarz; Turoń; Busó 🚀; Medvěd 🚀

### K1702_02 – Wymień elementy i dodatki tradycyjnych strojów ludowych w krajach regionu.
Granice: Liczą się ubrania, nakrycia głowy, obuwie, pasy, fartuchy i biżuteria noszone w stroju ludowym. Nie liczą się same wzory haftu, techniki zdobienia ani kostiumy karnawałowe.
Odgovori: Chusta; Fartuch; Wianek; Wyszywanka; Spódnica; Kamizelka; Korale; Monisto 🚀; Kierpce; Kożuch; Szűr 🚀; Kapelusz; Pas; Koronka; Rushnyk; Wstążka

### K1703_01 – Podaj młode zwierzę, które wiosną widać na wsi lub w przyrodzie w tym regionie.
Granice: Liczy się nazwa młodego zwierzęcia gospodarskiego lub dzikiego (np. jagnię, cielę). Nie liczą się dorosłe zwierzęta ani ogólne słowa typu „młode zwierzę”.
Odgovori: jagnię; cielę; prosię; źrebię; kurczę; kaczątko; gąsiątko; indyczątko; szczenię; kocię; zajączek; koźlę; lisiątko; wilczątko; niedźwiadek; kijanka 🚀; warchlak 🚀

### K1703_02 – Podaj czynność w ogrodzie, na działce lub w polu, którą wykonuje się wiosną.
Granice: Liczy się konkretna czynność (np. siew, sadzenie, cięcie). Nie liczą się ogólne określenia typu „praca w ogrodzie” ani nazwy narzędzi.
Odgovori: sadzenie ziemniaków; siew; sadzenie kwiatów; cięcie drzew; przycinanie krzewów; grabienie; pielenie; nawożenie; przekopywanie ziemi; orka; wysadzanie rozsady; szczepienie drzew; cięcie winorośli; podlewanie; zakładanie grządek; bronowanie 🚀; bielenie drzew 🚀

### K1704_01 – Name potrawy, które ludzie jedzą lub zabierają ze sobą na piknik albo grilla.
Granice: Liczy się jedzenie, które je się lub przynosi na zewnątrz (piknik, grill, ognisko); nie liczą się przepisy, restauracje ani napoje.
Odgovori: kiełbasa; szaszłyk; karkówka; kukurydza; sałatka ziemniaczana; hamburger; hot dog; arbuz; jajka na twardo; ogórek kiszony; pianki do pieczenia 🚀; oscypek z grilla 🚀

### K1704_02 – Name chrześcijańskie, żydowskie lub muzułmańskie święta religijne obchodzone w krajach regionu.
Granice: Liczą się nazwane święta i uroczystości religijne dowolnej wiary; nie liczą się zwykłe dni wolne bez religijnego znaczenia ani posty.
Odgovori: Wielkanoc; Boże Narodzenie; Wszystkich Świętych; Boże Ciało; Zielone Świątki; Trzech Króli; Boże Narodzenie prawosławne; Wniebowzięcie NMP; Chanuka 🚀; Id al-Fitr 🚀

### K1705_01 – Wymień postanowienie noworoczne, czyli cel lub obietnicę, które ludzie w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie sobie stawiają na nadchodzący rok.
Granice: Liczy się cel lub obietnica na przyszły rok (np. zdrowie, pieniądze, nauka). Nie liczą się zwyczaje, potrawy ani przesądy z nocy sylwestrowej.
Odgovori: Schudnąć; Rzucić palenie; Więcej ćwiczyć; Oszczędzać pieniądze; Mniej pić alkoholu; Nauczyć się języka obcego; Zdrowiej się odżywiać; Więcej czytać; Podróżować więcej; Spędzać więcej czasu z rodziną; Mniej czasu przy telefonie; Wstawać wcześniej; Zacząć biegać; Znaleźć lepszą pracę; Spłacić długi; Kupić mieszkanie; Pić więcej wody; Lepiej się wysypiać; Zapisać się na kurs; Medytować lub dbać o psychikę; Zrobić prawo jazdy 🚀; Zostać wegetarianinem 🚀; Nauczyć się grać na instrumencie; Prowadzić dziennik; Działać w wolontariacie; Chodzić na badania profilaktyczne

### K1706_01 – Wymień roślinę uprawną, która jest zbierana z pola lub sadu latem albo jesienią i służy jako pożywienie dla ludzi lub zwierząt.
Granice: Liczy się roślina uprawna (zboże, warzywo, owoc, roślina przemysłowa lub pastewna) zbierana w regionie z pola lub sadu latem albo jesienią. Nie liczą się gotowe potrawy, przetwory, zioła z doniczki ani rośliny ozdobne.
Sumnjivo: preklapanje 0.31
Odgovori: Pszenica; Żyto; Jęczmień; Owies; Kukurydza; Ziemniak; Burak cukrowy; Buraki pastewne; Rzepak; Słonecznik; Soja; Groch; Fasola; Gryka; Proso; Len; Chmiel 🚀; Lucerna 🚀; Jabłko; Grusza; Śliwka; Wiśnia; Czereśnia; Morela; Brzoskwinia; Winogrono; Orzech włoski; Marchew; Kapusta; Cebula; Pomidor; Ogórek; Papryka; Dynia; Arbuz; Melon

### K1801_01 – Name piłkarskie kluby, które grają w czerwonych koszulkach.
Granice: Liczy się klub, którego podstawowy strój jest czerwony lub w przeważającej części czerwony, z dowolnego kraju. Trzecie stroje, sponsorskie warianty i epizody nie liczą się.
Odgovori: Manchester United; Liverpool FC; Bayern Monachium; AC Milan; Benfica Lizbona; Arsenal Londyn; Sevilla FC; Spartak Moskwa; Widzew Łódź; Flamengo; Sparta Praga; Athletic Bilbao; Crvena zvezda Belgrad 🚀; 1. FC Kaiserslautern 🚀

### K1801_02 – Name zagraniczne kluby piłkarskie, w których grali znani piłkarze z Czech, Węgier, Polski, Słowacji lub Ukrainy.
Granice: Klub musi leżeć w innym kraju niż kraj zawodnika. Kluby w jego ojczyźnie się nie liczą.
Sumnjivo: preklapanje 0.43
Odgovori: Bayern Monachium; Real Madryt; Juventus Turyn; AC Milan; Borussia Dortmund; Chelsea Londyn; Liverpool FC; Manchester United; SSC Napoli; Arsenal Londyn; AS Roma; Tottenham Hotspur; Manchester City; Lazio Rzym; Sevilla FC; ACF Fiorentina; Stade Rennais 🚀; Celtic Glasgow 🚀; Atalanta Bergamo

### K1802_01 – Wymień rozgrywkę piłkarską, czyli ligę lub puchar (krajowy albo międzynarodowy), znaną w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się nazwa ligi lub pucharu, w którym grają kluby albo reprezentacje z tych krajów. Nazwy klubów, stadionów i pojedynczych meczów się nie liczą.
Odgovori: Ekstraklasa; Puchar Polski; I liga; Superpuchar Polski; Fortuna:Liga; Pohár ČMFS; Niké liga; Puchar Słowacji; NB I; Magyar Kupa; Premjer-liha; Puchar Ukrainy; Liga Mistrzów; Liga Europy; Liga Konferencji Europy; Liga Narodów; Puchar UEFA; Puchar Zdobywców Pucharów; Puchar Mitropa 🚀; Puchar Intertoto 🚀

### K1803_01 – Wymień potrawę lub napój, który kibice jedzą lub piją podczas meczu piłkarskiego na stadionie lub tuż przy nim w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie.
Granice: Liczy się to, co jest typowo sprzedawane lub spożywane na meczu; nie liczą się dania zamawiane w restauracji ani ogólne nazwy typu „przekąska” czy „jedzenie”.
Sumnjivo: preklapanje 0.31
Odgovori: Piwo; Kiełbasa z grilla; Parówka; Hot dog; Hamburger; Popcorn; Chipsy; Pierogi; Kawa; Orzeszki ziemne; Zapiekanka; Lemoniada; Herbata; Szaurma; Lángos 🚀; Utopenec 🚀

### K1804_01 – Wymień kraj, którego reprezentacja narodowa zagrała choć raz w finałach mistrzostw świata w piłce nożnej.
Granice: Liczy się każdy kraj z dowolnego kontynentu, którego drużyna wystąpiła w finałach MŚ (także drużyny historyczne, np. Czechosłowacja, ZSRR, Jugosławia, Zair). Nie liczą się eliminacje, kluby ani kraje, które nigdy nie awansowały do finałów.
Sumnjivo: preklapanje 0.47
Odgovori: Argentyna; Australia; Austria; Belgia; Boliwia; Bośnia i Hercegowina; Brazylia; Bułgaria; Chile; Chiny; Chorwacja; Czechy; Czechosłowacja; Dania; Egipt; Ekwador; Anglia; Francja; Niemcy; Ghana; Grecja; Haiti; Holandia; Honduras; Irak; Iran; Irlandia; Irlandia Północna; Japonia; Jamajka; Jugosławia; Kamerun; Kanada; Kolumbia; Korea Południowa; Korea Północna; Kostaryka; Kuba 🚀; Maroko; Meksyk; Nigeria; Norwegia; Nowa Zelandia; Paragwaj; Peru; Polska; Portugalia; Katar; Rumunia; Rosja; Arabia Saudyjska; Szkocja; Senegal; Serbia; Słowacja; Słowenia; Hiszpania; Szwecja; Szwajcaria; RPA; Stany Zjednoczone; Togo; Trynidad i Tobago; Tunezja; Turcja; Urugwaj; Walia; Algieria; Włochy; Wybrzeże Kości Słoniowej; Zair 🚀; ZSRR

### K1805_01 – Name trenerów, którzy prowadzili klub lub reprezentację w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Granice: Tylko trenerzy pierwszego szczebla klubów lub reprezentacji; asystenci, trenerzy młodzieżowi i dyrektorzy sportowi się nie liczą.
Odgovori: Valeriy Lobanovskyi; Kazimierz Górski; Mircea Lucescu 🚀; Gusztáv Sebes 🚀; Leo Beenhakker; Oleg Blokhin; Marco Rossi; Lajos Baróti; Karel Brückner; Antoni Piechniczek; Franciszek Smuda; Adam Nawałka; Jozef Vengloš

### K1805_02 – Name obrońców lub pomocników, którzy grali w reprezentacji Polski, Czech, Węgier, Słowacji lub Ukrainy.
Granice: Tylko obrońcy i pomocnicy (bez napastników i bramkarzy); liczą się zawodnicy, którzy zagrali w meczu reprezentacji.
Sumnjivo: preklapanje 0.42
Odgovori: Antonín Panenka; Pavel Nedvěd; Kazimierz Deyna; Władysław Żmuda 🚀; Józef Bozsik 🚀; Łukasz Piszczek; Marek Hamšík; Martin Škrtel; Anatolij Tymoszczuk; Oleksandr Zinczenko; Karel Poborský; Zoltán Gera

### K1806_01 – Name konkretne finty i zwody z piłką, które piłkarze wykonują podczas gry.
Granice: Tylko nazwy konkretnych ruchów i zwodów z piłką (np. zwrot, przepuszczenie, zwód); nie nazwiska zawodników, nie ogólne pojęcia jak drybling czy podanie, nie strzały i wykończenia.
Odgovori: Ruletka; Zwrot Cruyffa; Nożyce; Tunel; Rabona; Elastico; Zwrot marsylski; Sombrero 🚀; Zwód Matthewsa 🚀; Drag-back

### K1901_01 – Wymień olimpijczyka, który zdobył medal igrzysk olimpijskich dla Czech, Węgier, Polski, Słowacji lub Ukrainy – dowolna dyscyplina i epoka; liczy się tylko medal igrzysk olimpijskich (letnich lub zimowych), nie mistrzostwa świata ani Europy.
Granice: 
Odgovori: Emil Zátopek; Věra Čáslavská; Adam Małysz; Irena Szewińska; Anita Włodarczyk; Kamil Stoch; Robert Korzeniowski; Otylia Jędrzejczak; Serhij Bubka; Oksana Baiul; Jaromír Jágr; Dominik Hašek; Krisztina Egerszegi; Ondřej Nepela; Michal Martikán; Yana Klochkova; Ágnes Keleti 🚀; Aladár Gerevich 🚀; Dezső Gyarmati; Waldemar Baszanowski

### K1902_02 – Name zimową zabawę lub zajęcie na śniegu albo mrozie, które ludzie wykonują dla przyjemności.
Granice: Zajęcie dla przyjemności, nie dyscyplina sportowa ani zawody; zimowe sporty (np. narciarstwo, łyżwiarstwo) się nie liczą.
Odgovori: Zjeżdżanie na sankach; Lepienie bałwana; Bitwa na śnieżki; Kulig; Robienie aniołów na śniegu; Budowanie śnieżnej fortecy; Grzanie się przy ognisku; Spacer po śniegu; Dokarmianie ptaków zimą; Rzeźbienie w lodzie 🚀; Kolędowanie 🚀

### K1904_01 – Name rodzaje miejsc, w których ludzie pływają.
Granice: Podawaj typy miejsc (np. jezioro, rzeka), nie konkretne nazwy basenów, jezior ani kąpielisk.
Odgovori: basen kryty; basen odkryty; jezioro; rzeka; morze; plaża nad morzem; plaża nad jeziorem; staw; zalew; kąpielisko; aquapark; termy; basen sportowy; zatoka; zbiornik żwirowni 🚀; przerębel 🚀
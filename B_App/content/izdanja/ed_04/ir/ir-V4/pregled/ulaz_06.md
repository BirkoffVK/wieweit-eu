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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1403_01 – Wymień taniec lub styl tańca, który jest znany w wielu krajach Europy Środkowej i na Ukrainie.
Granice: Liczy się nazwa konkretnego tańca lub stylu tanecznego (towarzyskiego, ludowego, klubowego lub scenicznego), znana w co najmniej kilku krajach regionu; nie liczą się ogólne określenia, np. „taniec” czy „muzyka”, ani pojedyncze kroki.
Odgovori: walc; tango; polka; hip-hop; balet; disco; breakdance; rumba; cha-cha; salsa; czardasz; hopak; rock and roll; twist; samba; fokstrot; mazur; krakowiak; oberek; kołomyjka; jive; lindy hop; trepak 🚀; kujawiak 🚀

### K1404_01 – Wymień rzecz, którą ludzie zabierają ze sobą na festiwal pod gołym niebem w Polsce, na Węgrzech, w Czechach, na Słowacji lub na Ukrainie.
Granice: Liczy się sprzęt kempingowy, odzież i akcesoria na imprezę na zewnątrz; nie liczą się bilety, jedzenie, napoje ani dokumenty.
Sumnjivo: preklapanje 0.37
Odgovori: Namiot; Śpiwór; Karimata; Materac dmuchany; Latarka czołowa; Kurtka przeciwdeszczowa; Kalosze; Krem z filtrem; Okulary przeciwsłoneczne; Czapka z daszkiem; Kapelusz; Powerbank; Kubek; Menażka; Kuchenka turystyczna; Butelka na wodę; Termos; Parasolka; Koc piknikowy; Plecak; Buty trekkingowe; Krzesło kempingowe; Apteczka; Zatyczki do uszu; Ręcznik szybkoschnący; Poduszka dmuchana; Hamak; Bluza polarowa; Chusteczki nawilżane; Papier toaletowy 🚀; Worek na śmieci 🚀

### K1405_01 – Wymień operę, której twórca pochodzi z Czech, Słowacji, Polski, Węgier lub Ukrainy albo której akcja dzieje się na terenie tych krajów.
Granice: Liczy się tytuł opery (nie operetka, nie musical). Twórca musi pochodzić z regionu albo akcja musi dziać się na jego terenie. Nie liczą się opery obcych kompozytorów bez takiego związku z regionem.
Odgovori: Halka; Straszny dwór; Flis; Manru; Król Roger; Sprzedana narzeczona; Dalibor; Libusza; Pocałunek; Rusałka; Jakobin; Jenufa; Kátia Kabanowa; Sprytna lisiczka; Z domu umarłych; Sprawa Makropulos; Bánk bán; Hunyadi László; Stefan Święty; Háry János; Zamek Sinobrodego; Wesele w Székely; Jánošík; Natalka Połtawka; Zaporożec za Dunajem 🚀; Taras Bulba; Katarzyna; Mazepa; Jarmark sorociński 🚀

### K1406_01 – Wymień słynny album muzyczny, który jest znany na całym świecie.
Granice: Liczy się tytuł albumu, nie nazwa zespołu ani wykonawcy; album musi być znany także w Czechach, Polsce, na Słowacji, Węgrzech i na Ukrainie.
Odgovori: Thriller; Abbey Road; The Dark Side of the Moon; Hotel California; Back in Black; Nevermind; Sgt. Pepper's Lonely Hearts Club Band; The Wall; Purple Rain; Wish You Were Here; Rumours; Born in the U.S.A.; Led Zeppelin IV 🚀; Kind of Blue 🚀; Appetite for Destruction; The Joshua Tree; Brothers in Arms; Metallica; Random Access Memories; Revolver; Graceland; 21; 1989

### K1501_01 – Wymień instrument muzyczny, na którym uczniowie grają lub który poznają na lekcjach muzyki.
Granice: Liczy się każdy instrument, który uczniowie znają lub na którym grają; śpiew się nie liczy.
Odgovori: flet; fortepian; gitara; skrzypce; pianino; wiolonczela; kontrabas; trąbka; perkusja; bęben; dzwonki; ksylofon; akordeon; harmonijka ustna; klarnet; saksofon; puzon; flet poprzeczny; obój; fagot; waltornia; tuba; altówka; gitara basowa; ukulele; mandolina; harfa; syntezator; tamburyn; trójkąt 🚀; gong; marakasy; dudy 🚀; okaryna; cajon; bandura; cymbały; lira korbowa

### K1502_01 – Wymień materiał lub przybór, którego używa się na lekcji plastyki w szkole.
Granice: Liczą się materiały i narzędzia używane na lekcjach plastyki w szkole; nie liczą się przybory tylko dla zawodowych artystów ani przybory do pisania (ołówki, długopisy, kredki).
Sumnjivo: preklapanje 0.30
Odgovori: Farby plakatowe; Pędzel; Papier do rysowania; Plastelina; Klej; Pastele 🚀; Węgiel 🚀; Tusz; Gąbka; Nożyczki

### K1502_02 – Wymień rzecz, którą dzieci nosią w szkolnym plecaku oprócz przyborów do pisania.
Granice: Liczą się rzeczy noszone do szkoły przez dzieci; nie liczą się przybory do pisania ani podręczniki i zeszyty.
Odgovori: Kanapka; Butelka na wodę; Kapcie; Strój na WF; Chusteczki higieniczne; Telefon; Klucze; Portfel 🚀; Pudełko na śniadanie; Parasolka; Szczoteczka do zębów 🚀; Maskotka

### K1503_01 – Wymień klasyczną grę wideo lub konsolę, w którą grały dzieci w latach 80. i 90. w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczą się tytuły gier, postacie z gier i konsole z lat 80. i 90., znane w regionie; nie liczą się gry współczesne ani gry mobilne.
Sumnjivo: preklapanje 0.33
Odgovori: Super Mario; Tetris; Pac-Man; Sonic; Game Boy; Sega Mega Drive; Atari; Commodore 64; ZX Spectrum; Donkey Kong; Contra; Space Invaders; Nintendo Entertainment System; Pegasus 🚀; Duck Hunt 🚀

### K1503_02 – Wymień grę planszową znaną w całej Europie Środkowej i na Ukrainie: gra rozgrywana na planszy, nie karciana i nie komputerowa.
Granice: Liczą się gry planszowe, w które grano w regionie; nie liczą się gry karciane, gry wideo ani gry sportowe.
Odgovori: Szachy; Warcaby; Monopoly; Chińczyk; Scrabble; Gra w życie; Osadnicy z Catanu; Ryzyko; Backgammon; Trivial Pursuit; Wsiąść do pociągu; Carcassonne; Chińskie warcaby 🚀; Młynek 🚀

### K1504_01 – Wymień elektroniczną zabawkę lub kieszonkowy gadżet z dzieciństwa, którym bawiły się dzieci w tym regionie.
Granice: Liczy się zabawka lub gadżet z elektroniką, działający na baterie (np. gra kieszonkowa, zabawka ze światłem lub dźwiękiem, krótkofalówki). Nie liczy się komputer, konsola stacjonarna ani zabawka bez prądu i baterii.
Odgovori: Tamagotchi; Game Boy; Snake w telefonie Nokia; Furby; Game & Watch; Krótkofalówki zabawkowe; Zegarek elektroniczny Casio; Kalkulator Casio; Bop It; Simon 🚀; Elektronika 60 🚀; Lalka Barbie z dźwiękiem; Zabawkowy telefon z dźwiękiem; Pac-Man na kieszonkowej grze LCD; Laserowe pistolety zabawkowe; Yo-yo ze światełkami

### K1505_01 – Wymień napój, który dzieci w regionie zabierają do szkoły albo kupują w szkole.
Granice: Tylko napoje bezalkoholowe, które dziecko ma w plecaku lub kupuje w szkole; nie liczą się nazwy marek ani alkohol.
Sumnjivo: preklapanje 0.40
Odgovori: Woda; Sok; Mleko; Kakao; Herbata; Kefir; Jogurt pitny; Kompot 🚀; Syrop 🚀; Lemoniada

### K1506_01 – Wymień postacie z kreskówek dla dzieci, które były emitowane w telewizji w krajach regionu
Granice: Liczą się postacie z animowanych serialów i filmów dla dzieci; nie liczą się postacie z programów lalkowych, reklam ani gier komputerowych.
Sumnjivo: preklapanje 0.45
Odgovori: Krecik; Smerf; Kubuś Puchatek; Tom i Jerry; Bolek i Lolek; Reksio; Miś Uszatek; Krokodyl Gena; Cheburashka; Pat i Mat 🚀; Wilk i Zając 🚀

### K1506_02 – Wymień przedmioty, które dzieci w krajach regionu zbierały i wymieniały między sobą
Granice: Kolekcjonerskie przedmioty do wymiany, np. naklejki, karty lub figurki; nie liczą się kolekcje dorosłych ani przedmioty przeznaczone tylko do oglądania.
Sumnjivo: malo odgovora (7)
Odgovori: Naklejki; Karty Pokémon; Figurki z Kinder niespodzianki; Znaczki pocztowe; Karty Yu-Gi-Oh; Kapsle 🚀; Tazos 🚀

### K1601_01 – Wymień marki smartfonów, które są lub były sprzedawane w Czechach, na Węgrzech, w Polsce, na Słowacji lub na Ukrainie.
Granice: Producenci telefonów z systemem smartfonowym, obecni lub dawni; nie liczą się operatorzy, sklepy ani pojedyncze modele.
Sumnjivo: preklapanje 0.33
Odgovori: Samsung; Apple; Xiaomi; Huawei; Honor; Motorola; Nokia; Sony; Google; LG; OnePlus; Oppo; Vivo; Realme; Asus; Lenovo; HTC; BlackBerry 🚀; Alcatel; Meizu; ZTE; Nothing; Microsoft; Fairphone; Nomi 🚀; Prestigio; Tecno; Sharp; Palm; Kyocera; Doogee; Ulefone; Blackview

### K1601_02 – Wymień nazwy aplikacji do płatności lub bankowości mobilnej, z których korzystają klienci banków lub dostawców płatności w tym regionie.
Granice: Nazwy aplikacji lub usług mobilnych; nie liczą się same banki, karty ani strony internetowe.
Odgovori: BLIK; Apple Pay; Google Pay; Samsung Pay; PayPal; Revolut; Wise; N26; mBank; Monobank; PrivatBank; Oschadbank; George; MojeBanka; Air Bank; Twisto 🚀; PeoPay; IKO; MBH SmartBank; OTP SmartBank; SimplePay; Barion 🚀

### K1603_01 – Wymień tytuł gry wideo, który zna większość graczy w krajach regionu.
Granice: Dowolna epoka; liczy się tytuł gry, nie bohater, firma ani konsola.
Odgovori: Minecraft; Tetris; Grand Theft Auto; Counter-Strike; Wiedźmin; S.T.A.L.K.E.R.; Fortnite; Angry Birds; Candy Crush; Mafia; Half-Life; Saper 🚀; Pong 🚀

### K1604_01 – Wymień program do pisania i edycji tekstów (np. dokumentów, notatek lub kodu tekstowego).
Granice: Liczy się nazwa programu do pisania lub edycji tekstu; nie liczą się gry, przeglądarki internetowe ani systemy operacyjne.
Odgovori: Microsoft Word; Notatnik; Dokumenty Google; WordPad; LibreOffice Writer; Visual Studio Code; OpenOffice Writer; Notepad++; Pages; TextEdit; Sublime Text; WordPerfect 🚀; Vim 🚀; Emacs; nano; gedit; Kate

### K1605_01 – Wymień serial telewizyjny, który znają widzowie w kilku krajach regionu (np. w Polsce, na Węgrzech, w Czechach, na Słowacji lub na Ukrainie).
Granice: Liczy się tytuł serialu (nie film, nie program rozrywkowy, nie teleturniej); serial musi być znany w co najmniej kilku krajach regionu, także w dubbingu lub jako wersja oryginalna.
Sumnjivo: preklapanje 0.30
Odgovori: Przyjaciele; Simpsonowie; Gra o tron; Dynastia; Dallas; Derrick; Teoria wielkiego podrywu; Dr House; Wiedźmin; Stranger Things; Breaking Bad; Columbo; Dark; Ordinacja w różowym ogrodzie 🚀; Sąsiedzi 🚀

### K1605_02 – Wymień stację telewizyjną lub kanał, który nadaje w co najmniej jednym kraju regionu (np. w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie).
Granice: Liczy się nazwa kanału lub nadawcy telewizyjnego; nie liczą się stacje radiowe ani serwisy streamingowe.
Odgovori: TVP; Polsat; TVN; Eurosport; MTV; Česká televize; TV Nova; Markíza; RTL Klub; TVN24; Cartoon Network; Nickelodeon; Disney Channel; Inter; 1+1; M1; Duna; Polsat News; Prima; Telewizja Polonia 🚀; Nowy Kanał 🚀; STV; JOJ; Suspilne

### K1606_01 – Wymień rodzaj oszustwa internetowego lub cyberataku, o którym mówi się w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się nazwa typu oszustwa lub ataku (np. phishing, ransomware). Nie liczą się konkretne firmy, marki, pojedyncze wiadomości ani strony internetowe.
Odgovori: Phishing; Malware; Wirus komputerowy; Ransomware; Trojan; Oszustwo na fałszywe sklepy internetowe; Oszustwo matrymonialne; Spyware; Smishing; Atak DDoS; Robak internetowy; Skimming; Oszustwo inwestycyjne; Oszustwo „Cześć mamo” 🚀; Cryptojacking 🚀; Keylogger; Man-in-the-middle; Botnet; Brute force; Fałszywy antywirus
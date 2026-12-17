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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0701_01 – Nazwij zawody, których wzywa się do domu, żeby coś naprawić lub zamontować.
Granice: Liczą się rzemieślnicy, którzy przychodzą do mieszkania lub domu naprawić albo zainstalować sprzęt, instalacje lub elementy budynku; nie liczą się sprzedawcy, kurierzy ani pracownicy fabryk.
Odgovori: Hydraulik; Elektryk; Kominiarz; Stolarz; Szklarz; Ślusarz; Złota rączka 🚀; Dekarz; Murarz; Konserwator; Serwisant AGD; Instalator gazowy; Płytkarz; Spawacz 🚀; Montażysta okien; Instalator klimatyzacji; Tynkarz; Zamkarz; Cieśla; Instalator anten

### K0702_01 – Wymień chorobę lub dolegliwość, na którą wiele osób choruje lub cierpi.
Granice: Liczy się nazwa choroby lub powszechnej dolegliwości znana w całym regionie; nie liczą się objawy same w sobie (np. kaszel, gorączka), rzadkie zespoły ani nazwy z medycyny specjalistycznej.
Odgovori: Grypa; Przeziębienie; Angina; Zapalenie oskrzeli; Zapalenie płuc; Astma; Cukrzyca; Nadciśnienie; Migrena; Alergia; Zapalenie ucha; Zapalenie pęcherza; Kamica nerkowa; Choroba wrzodowa; Refluks; Anemia; Zapalenie wyrostka robaczkowego; Ospa wietrzna; Odra; Świnka; Różyczka; Opryszczka; Zapalenie spojówek; Hemoroidy; Depresja; Zapalenie zatok; Podagra; Reumatyzm; Udar; Zawał serca; Nowotwór; Półpasiec; Żółtaczka; Biegunka; Czkawka 🚀; Kurza ślepota 🚀

### K0702_02 – Wymień przyrząd lub urządzenie, którego używa lekarz lub pielęgniarka.
Granice: Liczy się konkretne narzędzie lub aparat medyczny; nie liczą się leki, materiały opatrunkowe, meble ani nazwy badań.
Odgovori: Stetoskop; Termometr; Strzykawka; Skalpel; Ciśnieniomierz; Pęseta; Nożyczki chirurgiczne; Inhalator; Wenflon; Respirator; Defibrylator; Pulsoksymetr; Glukometr; Laryngoskop; Otoskop; Oftalmoskop; Młoteczek neurologiczny 🚀; Ssak 🚀

### K0703_01 – Wymień zawód, który dawniej był bardzo powszechny, a dziś prawie zniknął lub jest rzadki.
Granice: Zawód wykonywany powszechnie na tych terenach dawniej, dziś rzadki lub nieistniejący; nie liczą się zawody, które nadal są powszechne.
Odgovori: Woźnica; Lampiarz 🚀; Kat; Telegrafista; Praczka; Flisak 🚀; Nocny stróż; Cyrulik; Szmaciarz; Lodziarz

### K0703_02 – Wymień rzemiosło, którego zawód polega na wytwarzaniu, szyciu lub naprawie tkanin, ubrań lub dywanów.
Granice: Zawód rzemieślniczy związany z tkaniną, odzieżą, nakryciami głowy lub dywanami; nie liczą się zawody fabryczne ani sprzedaż gotowych wyrobów.
Odgovori: Krawiec; Tkacz; Kuśnierz; Hafciarz; Kapelusznik; Farbiarz; Dywaniarz; Pończosznik 🚀; Koronkarka 🚀; Filcarz; Rękawiczkarz; Sukiennik; Pralnik

### K0705_01 – Wymień dział lub stanowisko, które istnieje w firmie.
Granice: Działy firmy i nazwy stanowisk w firmie (np. kadry, sprzedaż, prezes); nie liczą się zawody, których główną pracą są pieniądze lub rachunki.
Odgovori: dział kadr; dział sprzedaży; marketing; dział IT; dział prawny; prezes; dyrektor; kierownik; sekretarka; asystent; recepcjonista; dział obsługi klienta; logistyka; magazynier; dział zakupów; dział produkcji; dział jakości; kierownik projektu; handlowiec; rzecznik prasowy; zarząd; rada nadzorcza; praktykant; portier 🚀; woźny 🚀

### K0705_02 – Wymień dokument lub formularz, którego firmy lub ludzie używają w sprawach biznesowych.
Granice: Dokumenty i formularze w firmach oraz w kontaktach handlowych i pracowniczych; nie liczą się przedmioty biurowe ani zawody.
Odgovori: faktura; umowa; paragon; zamówienie; oferta; CV; list motywacyjny; pełnomocnictwo; protokół; zaświadczenie; wniosek; potwierdzenie przelewu; proforma; aneks; umowa o pracę; wyciąg bankowy; list przewozowy 🚀; weksel 🚀

### K0706_01 – Wymień część lub urządzenie komputera albo telefonu.
Granice: Liczy się fizyczna część sprzętu (wewnętrzna lub zewnętrzna) komputera albo telefonu. Nie liczą się programy, systemy operacyjne, marki ani usługi.
Odgovori: procesor; pamięć RAM; dysk twardy; dysk SSD; karta graficzna; płyta główna; zasilacz; wentylator; monitor; klawiatura; mysz; głośniki; karta dźwiękowa; bateria; wyświetlacz; aparat; karta SIM; mikrofon; napęd optyczny; karta sieciowa; touchpad; bateria pastylkowa 🚀; kondensator 🚀

### K0706_02 – Wymień typ pliku komputerowego (rozszerzenie lub rodzaj pliku).
Granice: Liczy się nazwa lub rozszerzenie typu pliku, np. dokument, obraz, dźwięk, film, archiwum. Nie liczą się nazwy programów, marki ani pojedyncze wersje oprogramowania.
Odgovori: PDF; DOCX; DOC; XLSX; XLS; JPG; PNG; GIF; MP3; MP4; WAV; ZIP; RAR; TXT; EXE; HTML; CSV; PPTX; AVI; MKV; SVG; BMP; MOV; ISO 🚀; APK 🚀

### K0801_01 – Podaj danie pieczone lub zapiekane w piekarniku, znane w krajach Europy Środkowej i Ukrainy.
Granice: Tylko gotowe dania, które piecze się lub zapieka w piekarniku; pojedyncze składniki (np. mąka, ser, mięso surowe) się nie liczą.
Sumnjivo: preklapanje 0.31
Odgovori: Pizza; Lasagne; Gołąbki; Pieczony kurczak; Strudel; Pieczone ziemniaki; Szarlotka; Sernik; Pieczona gęś; Makowiec 🚀; Żeberka pieczone; Kulebiak 🚀; Musaka

### K0801_02 – Podaj markę sprzętu AGD, która jest sprzedawana w całym regionie Europy Środkowej i Ukrainy.
Granice: Tylko nazwy marek urządzeń gospodarstwa domowego (np. pralki, lodówki, odkurzacze); nie liczą się sklepy ani sieci handlowe.
Odgovori: Bosch; Samsung; LG; Philips; Siemens; Electrolux; Whirlpool; Beko; Tefal; Zelmer; Amica; Gorenje; Zanussi; Indesit; Ariston; Hansa; Candy; Miele; AEG; Kenwood; Braun; Rowenta; Moulinex; Sharp; Panasonic; Mora 🚀; Hotpoint; Smeg; Scarlett 🚀; Vitek; Sencor; Ardesto

### K0802_01 – Wymień potrawę, którą smażysz na patelni.
Granice: Liczy się jedzenie (danie lub składnik), które typowo smaży się na patelni; nie liczą się całe przepisy, sposoby obróbki ani naczynia kuchenne.
Odgovori: jajka; kotlet schabowy; naleśniki; placki ziemniaczane; cebula; boczek; kiełbasa; sznycel; omlet; pieczarki; kotlet mielony; ryba; kurczak; grzanki 🚀; syrniki 🚀; cukinia; papryka

### K0802_02 – Wymień potrawę, którą gotujesz w wodzie.
Granice: Liczy się jedzenie (składnik lub danie), które gotuje się w wodzie lub na wolnym ogniu; nie liczą się całe przepisy, sposoby gotowania ani naczynia.
Odgovori: ziemniaki; jajka; makaron; ryż; pierogi; rosół; fasola; kluski; kopytka; barszcz; kasza gryczana; owsianka; groch; pyzy 🚀; wareniki 🚀; buraki; kapusta; kiełbasa; szynka; wołowina; kasza manna

### K0803_01 – Wymień warzywo, które często uprawia się w przydomowym ogródku.
Granice: Liczą się warzywa w kuchennym znaczeniu; nie liczą się zioła (np. pietruszka liściowa, bazylia, koperek) ani owoce drzew i krzewów.
Odgovori: marchew; ziemniak; cebula; czosnek; pomidor; ogórek; papryka; cukinia; dynia; kapusta; kalafior; brokuł; sałata; szpinak; fasola; groszek; burak; rzodkiewka; seler; por; pietruszka korzeniowa; kapusta pekińska; botwinka; jarmuż; bakłażan; kukurydza cukrowa; kalarepa 🚀; bób; topinambur 🚀

### K0803_02 – Wymień drzewo owocowe lub krzew jagodowy, który rośnie w ogrodzie.
Granice: Liczą się tylko drzewa i krzewy z jadalnymi owocami; nie liczą się warzywa, zioła ani zielne rośliny (np. truskawka).
Odgovori: jabłoń; grusza; śliwa; wiśnia; czereśnia; porzeczka czarna; porzeczka czerwona; malina; agrest; morela; brzoskwinia; orzech włoski; jeżyna; leszczyna; porzeczka biała; aronia; borówka wysoka; mirabelka; czarny bez; pigwa 🚀; morwa 🚀; dereń jadalny; figa; </br>

### K0804_01 – Name meble lub stałe elementy wyposażenia kuchni albo jadalni w domach w naszym regionie.
Granice: Tylko meble i stałe elementy kuchni lub jadalni; bez sprzętów AGD, naczyń i tekstyliów.
Odgovori: stół; krzesło; szafka kuchenna; blat; zlewozmywak; kredens; witryna; wyspa kuchenna; okap; stolik; ława 🚀; taboret; spiżarnia 🚀

### K0804_02 – Name przedmioty, które w domach w naszym regionie wiesza się na ścianach albo stawia jako ozdoby.
Granice: Tylko przedmioty dekoracyjne; nie meble, nie sprzęty użytkowe i nie rośliny.
Odgovori: obraz; lustro; wazon; zegar ścienny; plakat; figurka; świecznik; fotografia w ramce; gobelin; poduszka dekoracyjna; talerz dekoracyjny; rushnyk 🚀; pisanka 🚀

### K0805_01 – Name powtarzającą się pracę domową, którą w gospodarstwie domowym wykonuje się regularnie w Europie Środkowej i na Ukrainie.
Granice: Tylko cykliczne prace domowe wykonywane w domu (codziennie, co tydzień lub co pewien czas). Nie liczą się jednorazowe remonty, praca zawodowa ani czynności czysto sprzątające, które wymagają konkretnego środka czystości lub narzędzia.
Odgovori: Odkurzanie; Zmywanie naczyń; Pranie; Prasowanie; Wynoszenie śmieci; Ścielenie łóżek; Gotowanie obiadu; Zakupy spożywcze; Zamiatanie; Mycie podłóg; Wieszanie prania 🚀; Podlewanie kwiatów; Karmienie zwierząt; Czyszczenie toalety; Odszranianie lodówki 🚀

### K0805_02 – Name przedmiot, który w domu wyrzuca się do śmieci lub oddaje do recyklingu w Europie Środkowej i na Ukrainie.
Granice: Tylko konkretne przedmioty, które trafiają do domowego kosza na odpady lub do pojemnika na surowce wtórne (w tym do punktów zbiórki). Nie liczą się materiały (np. plastik, szkło), pojemniki na śmieci, usługi wywozu ani odpady budowlane.
Odgovori: Butelka plastikowa; Puszka aluminiowa; Gazeta; Karton; Słoik szklany; Słoik po przecierze; Opakowanie po jogurcie; Zużyta bateria; Torebka foliowa; Puszka stalowa; Zakrętka plastikowa 🚀; Rolka po papierze toaletowym 🚀

### K0806_01 – Name orzech lub nasiono, które jada się jako przekąskę albo dodaje do pieczywa i ciast.
Granice: Tylko jadalne orzechy i nasiona (także pestki), które w Polsce, na Węgrzech, Słowacji, w Czechach lub na Ukrainie kupuje się w sklepie lub używa w kuchni; nie liczą się suszone owoce, przyprawy ani zioła.
Sumnjivo: preklapanje 0.39
Odgovori: orzech włoski; orzech laskowy; migdał; orzech ziemny; słonecznik; pistacja; orzech nerkowca; pestki dyni; sezam; mak; kokos; kasztan jadalny 🚀; orzech pekan; orzech makadamia; orzech brazylijski; len; chia; konopie 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30101_01 – Wymień miasta leżące bezpośrednio nad morzem w krajach regionu.
Granice: Liczy się miasto lub miejscowość leżąca bezpośrednio na brzegu morza (Bałtyku, Morza Czarnego lub Azowskiego). Miasta nad jeziorami, rzekami i w głębi lądu się nie liczą.
Sumnjivo: preklapanje 0.48
Odgovori: Gdańsk; Gdynia; Sopot; Hel; Władysławowo; Łeba; Ustka; Darłowo; Kołobrzeg; Świnoujście; Międzyzdroje; Krynica Morska 🚀; Odessa; Mariupol; Berdiańsk; Sewastopol; Jałta; Feodosja; Kerczt; Ałuszta; Sudak 🚀; Jewpatoria; Czarnomorsk

### D30106_01 – Wymień stolicę jednego z 15 państw, które powstały po rozpadzie ZSRR.
Granice: Liczy się stolica dowolnego z 15 dawnych republik radzieckich (także Rosji); nie liczą się inne miasta ani stolice regionów wewnątrz państw.
Odgovori: Kijów; Moskwa; Mińsk; Wilno; Ryga; Tallin; Kiszyniów; Tbilisi; Erywań; Baku; Astana; Taszkent; Aszchabad 🚀; Duszanbe; Biszkek 🚀

### D30204_01 – Wymień morze, zatokę lub cieśninę w Europie lub Azji.
Granice: Liczą się nazwy własne mórz, zatok i cieśnin leżących w Europie lub Azji. Nie liczą się jeziora, oceany, rzeki ani państwa.
Sumnjivo: preklapanje 0.38
Odgovori: Morze Śródziemne; Bałtyk; Morze Czarne; Morze Północne; Morze Adriatyckie; Morze Egejskie; Morze Azowskie; Morze Jońskie; Morze Tyrreńskie; Morze Kaspijskie 🚀; Morze Marmara; Morze Barentsa; Morze Norweskie; Morze Irlandzkie; Morze Białe; Zatoka Gdańska; Zatoka Fińska; Zatoka Perska; Zatoka Biskajska; Zatoka Odeska; Zatoka Bengalska 🚀; Zatoka Pucka; Cieśnina Gibraltarska; Bosfor; Dardanele; Cieśnina Kerczeńska; Cieśnina Ormuz; Cieśnina Messyńska; Cieśnina Duńska

### D30205_01 – Wymień nazwane pojedyncze szczyty w Alpach
Granice: Liczy się pojedynczy, nazwany szczyt w Alpach w dowolnym kraju; nie liczą się przełęcze, miasta, pasma ani same nazwy regionów.
Odgovori: Mont Blanc; Matterhorn; Eiger; Jungfrau; Großglockner; Zugspitze; Ortler; Monte Rosa; Triglav 🚀; Mönch; Dachstein; Watzmann; Piz Bernina; Dom; Weisshorn; Finsteraarhorn; Großvenediger; Wildspitze; Mont Viso; Gran Paradiso; Marmolada; Tre Cime di Lavaredo; Titlis; Schilthorn; Säntis; Hochkönig; Mangart 🚀; Piz Buin; Ankogel; Bietschhorn; Schreckhorn; Grand Combin; Aletschhorn; Dent Blanche; Hochalmspitze; Monte Disgrazia; Pizzo Badile; Civetta; Presanella; Adamello

### D30206_01 – Wymień państwo Bliskiego Wschodu.
Granice: Liczy się państwo, które zwykle zalicza się do Bliskiego Wschodu; regiony, miasta i terytoria bez statusu państwa nie liczą się.
Odgovori: Arabia Saudyjska; Iran; Irak; Syria; Izrael; Turcja; Jordania; Liban; Katar; Zjednoczone Emiraty Arabskie; Kuwejt; Egipt; Jemen; Oman 🚀; Bahrajn 🚀

### D30301_01 – Wymień znaki drogowe i oznaczenia na jezdni, które kierowca widzi na drogach w Czechach, na Węgrzech, w Polsce, na Słowacji i na Ukrainie
Granice: Liczy się każdy znak drogowy lub oznaczenie na jezdni rozpoznawalne po znaczeniu lub popularnej nazwie; nie liczą się przepisy, sygnały świetlne pojazdów, sygnały dźwiękowe ani wyposażenie samochodu.
Odgovori: Znak STOP; Znak ustąp pierwszeństwa; Znak droga z pierwszeństwem; Znak zakaz wjazdu; Znak ograniczenie prędkości; Znak zakaz wyprzedzania; Znak koniec zakazu wyprzedzania; Znak zakaz parkowania; Znak zakaz zatrzymywania się; Znak zakaz postoju; Znak przejście dla pieszych; Znak uwaga na dzieci; Znak uwaga zwierzęta dzikie; Znak roboty drogowe; Znak objazd; Znak niebezpieczny zakręt; Znak zwężenie jezdni; Znak ruch jednokierunkowy; Znak droga bez przejazdu; Znak sygnalizacja świetlna; Znak przejazd kolejowy; Znak autostrada; Znak parking; Znak drogowskaz; Znak ograniczenie wysokości; Znak zakaz skrętu w lewo; Znak droga dla rowerów; Znak koniec wszystkich zakazów 🚀; Linia ciągła; Linia przerywana; Podwójna linia ciągła; Linia zatrzymania; Strzałki na jezdni; Żółta kratka na skrzyżowaniu 🚀; Słupki odblaskowe

### D30303_01 – Podaj wykroczenie drogowe, za które kierowca może dostać mandat albo zostać zatrzymany przez policję.
Granice: Liczy się każdy błąd lub przewinienie za kierownicą w krajach regionu, za które grozi mandat lub kontrola; nie liczą się wypadki bez winy kierowcy ani przestępstwa niezwiązane z ruchem drogowym.
Odgovori: Przekroczenie prędkości; Jazda pod wpływem alkoholu; Przejazd na czerwonym świetle; Rozmowa przez telefon trzymany w ręku; Jazda bez pasów bezpieczeństwa; Jazda pod wpływem narkotyków; Brak prawa jazdy; Nieustąpienie pierwszeństwa; Parkowanie w miejscu zabronionym; Jazda bez ważnych badań technicznych; Brak ubezpieczenia OC; Wyprzedzanie w niedozwolonym miejscu; Jazda pod prąd; Brak fotelika dla dziecka; Jazda bez włączonych świateł; Jazda po chodniku 🚀; Brak winiety 🚀; Brak trójkąta ostrzegawczego; Wjazd w strefę zakazu wjazdu; Zbyt bliska jazda za pojazdem; Ucieczka z miejsca wypadku

### D30305_01 – Wymień czynność, którą pasażerowie często wykonują podczas jazdy autobusem, tramwajem lub metrem.
Granice: Liczy się to, co pasażer robi w pojeździe lub przy wsiadaniu i wysiadaniu. Nie liczą się rodzaje biletów, zachowania kierowcy ani czynności poza środkiem transportu.
Odgovori: Spanie; Rozmawianie przez telefon; Słuchanie muzyki; Czytanie; Przeglądanie telefonu; Trzymanie się poręczy; Kasowanie biletu; Ustępowanie miejsca; Naciskanie przycisku stop; Patrzenie przez okno; Przesiadanie się; Jazda na gapę 🚀; Jedzenie; Robienie zdjęć; Granie na instrumencie 🚀

### D30402_01 – Podaj szczyt górski o wysokości powyżej 2000 m n.p.m. w regionie (Czechy, Polska, Słowacja, Węgry, Ukraina).
Granice: Liczy się nazwa pojedynczego szczytu o wysokości powyżej 2000 m n.p.m. na tym obszarze; pasma, przełęcze i szczyty poniżej 2000 m się nie liczą.
Sumnjivo: preklapanje 0.45
Odgovori: Gerlachovský štít; Rysy; Łomnica; Kriváň; Kieżmarski Szczyt; Howorla; Świnica 🚀; Pop Iwan 🚀; Petros; Ładowy Szczyt; Mięguszowiecki Szczyt

### D30501_01 – Wymień coś, co pakujesz do walizki na wyjazd na plażę.
Granice: Liczą się przedmioty i ubrania, które zabierasz na wakacje nad morzem lub nad jeziorem; jedzenie i napoje się nie liczą.
Odgovori: Strój kąpielowy; Krem z filtrem; Ręcznik plażowy; Okulary przeciwsłoneczne; Klapki; Szczoteczka do zębów; Bielizna; Kapelusz; Czapka z daszkiem; Sandały; Szorty; Koszulki; Sukienka; Skarpetki; Kosmetyczka; Szampon; Dezodorant; Torba plażowa; Bluza; Ładowarka do telefonu; Powerbank; Apteczka; Balsam po opalaniu; Parasol plażowy; Okulary do pływania; Pareo; Lekka kurtka; Książka; Aparat fotograficzny; Materac dmuchany 🚀; Nadmuchiwany flaming 🚀

### D30803_01 – Wymień zwierzę, które żyje lub często pojawia się w przydomowym ogrodzie.
Granice: Liczy się każdy owad, pajęczak, ślimak, dżdżownica, płaz, gad lub mały ssak, który regularnie bywa w ogrodzie; nie liczą się ptaki, zwierzęta domowe ani zwierzęta hodowlane.
Odgovori: Dżdżownica; Biedronka; Ślimak; Pszczoła; Jeż; Kret; Żaba; Trzmiel; Mrówka; Konik polny; Pająk krzyżak; Chrabąszcz 🚀; Jaszczurka zwinka 🚀; Ropucha; Motyl bielinek

### D30804_01 – Wymień meble lub przedmioty do spania, które w sypialniach domów w naszym regionie są typowe.
Granice: Liczą się tylko meble i tekstylia, które zwykle znajdują się w sypialni (łóżka, materace, pościel, szafy, komody, zasłony). Nie liczą się przedmioty z kuchni, łazienki ani salonu.
Odgovori: Łóżko; Materac; Kołdra; Poduszka; Pościel; Prześcieradło; Poszewka; Koc; Narzuta; Szafa; Komoda; Szafka nocna; Toaletka; Zasłony; Dywan; Kufer; Fotel; Wieszak na ubrania; Kołyska 🚀; Łóżko wodne 🚀

### D30901_01 – Wymień dodatek, który popularnie kładzie się na pizzę w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się tylko składnik położony na pizzy. Nazwy gotowych pizz, rodzaje ciasta i sosy się nie liczą.
Sumnjivo: preklapanje 0.32
Odgovori: Szynka; Pieczarki; Salami; Ser mozzarella; Kukurydza; Ananas 🚀; Cebula; Papryka; Oliwki; Kurczak; Boczek; Kiełbasa; Pomidory; Tuńczyk; Kebab; Pepperoni; Krewetki; Rukola; Jajko; Brokuły; Szpinak; Ser feta; Parówki 🚀; Mięso mielone; Bazylia

### D31002_01 – Wymień model samochodu, który już nie jest produkowany i jest znany w Polsce, Czechach, na Słowacji, Węgrzech lub na Ukrainie.
Granice: Liczy się tylko nazwa modelu, który zakończył produkcję. Nie liczą się marki, aktualne modele ani samochody spoza regionu.
Odgovori: Fiat 126p; Polonez; Polski Fiat 125p; Syrena; Zaporożec; Żiguli; Warszawa; Škoda 1000 MB; Škoda Favorit; Škoda 120; Moskvič 408; Tatra 603; Tatra 87 🚀; Škoda 110 R 🚀

### D31006_01 – Wymień sieć lub znany sklep z elektroniką albo sprzętem AGD w krajach regionu.
Granice: Liczy się nazwa konkretnej sieci lub znanego sklepu stacjonarnego albo internetowego z elektroniką lub AGD w Czechach, na Słowacji, na Węgrzech, w Polsce lub na Ukrainie; nie liczą się ogólne określenia (np. „sklep RTV”) ani nazwy spoza regionu.
Odgovori: MediaMarkt; RTV Euro AGD; Media Expert; Alza; Datart; Okay; Euronics; Electro World; x-kom; Foxtrot; Komputronik 🚀; Comfy; Allo; Citrus; MOYO 🚀; Expert; Neonet; Morele.net

### D31202_01 – Wymień rodzaje koszulek, bluzek i koszul noszonych na górną część ciała.
Granice: Liczy się każdy rodzaj odzieży na tułów z rękawami lub bez, np. koszulka, bluzka, koszula, top; nie liczą się spodnie, sukienki, bluzy, swetry i kurtki.
Odgovori: T-shirt; Koszula; Bluzka; Koszulka polo; Top; Longsleeve; Top na ramiączkach; Tunika; Crop top; Podkoszulek; Koszula hawajska 🚀; Wyszywanka 🚀

### D31205_01 – Wymień kamień szlachetny lub półszlachetny, z którego robi się biżuterię.
Granice: Liczy się naturalny minerał lub kamień, który szlifuje się lub poleruje do biżuterii, oraz bursztyn; nie liczą się perły, koral, metale, szkło ani sztuczne tworzywa.
Odgovori: Diament; Szmaragd; Rubin; Szafir; Bursztyn; Ametyst; Granat; Topaz; Opal; Turkus; Akwamaryn; Jaspis; Agat; Onyks; Kwarc; Lazuryt; Malachit; Nefryt; Cytryn; Morion 🚀; Tygrysie oko 🚀; Chalcedon; Hematyt

### D31303_01 – Wymień prezentera lub prezenterkę telewizyjną, który prowadził programy, wiadomości lub teleturnieje w telewizji w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się nazwisko osoby, która prowadziła program telewizyjny (talk show, wiadomości, teleturniej, program rozrywkowy) w jednym z tych krajów. Nie liczą się aktorzy, którzy tylko grali w serialach, ani prezenterzy wyłącznie radiowi.
Odgovori: Kuba Wojewódzki; Karol Strasburger 🚀; Ewa Drzyzga; Krzysztof Ibisz; Tomasz Kammel; Marek Eben; Václav Moravec; Ivana Christová; Savik Shuster 🚀; Adela Banášová; Gábor Gundel Takács

### D31306_01 – Wymień tytuł serialu, filmu lub cyklu książkowego z gatunku fantasy albo science fiction, znany w Polsce, Czechach, na Słowacji, Węgrzech lub Ukrainie.
Granice: Liczy się konkretny tytuł serialu, filmu, cyklu książek lub świata fikcji z fantastyki lub science fiction, znany w co najmniej jednym kraju regionu; nie liczą się same gatunki, pojedyncze postacie ani gry komputerowe.
Sumnjivo: preklapanje 0.37
Odgovori: Gwiezdne wojny; Harry Potter; Władca Pierścieni; Wiedźmin; Gra o tron; Star Trek; Matrix; Obcy – ósmy pasażer; Terminator; Powrót do przyszłości; Opowieści z Narnii; Hobbit; Czarnoksiężnik z Krainy Oz; Doktor Who; Diuna; Blade Runner; Gwiezdna Brama; Solaris 🚀; Stalker 🚀

### D31502_01 – Wymień markę plecaków lub tornistrów szkolnych, którą znają dzieci w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się tylko nazwa marki producenta toreb lub plecaków (np. Coolpack); nie liczą się nazwy modeli, sklepów ani rodzaje toreb.
Odgovori: Nike; Adidas; Puma; The North Face; Eastpak; Herlitz; Coolpack; Jansport; Kipling; Samsonite; Topgal; Astra; Fjällräven 🚀; Target; Derform; Belmil 🚀
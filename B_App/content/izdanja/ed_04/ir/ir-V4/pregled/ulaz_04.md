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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-V4\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0901_01 – Wymień potrawę lub napój, który na śniadanie je lub pije się w krajach regionu (Polska, Czechy, Słowacja, Węgry, Ukraina).
Granice: Liczy się to, co je lub pije się rano na śniadanie; nie liczy się pieczywo ani rodzaje chleba.
Odgovori: Kawa; Herbata; Jajecznica; Jajko na twardo; Owsianka; Twaróg; Masło; Dżem; Powidła; Szynka; Mleko; Jogurt; Kefir; Ryażanka 🚀; Sok pomarańczowy; Kakao; Płatki kukurydziane; Musli; Kasza manna; Naleśniki; Syrniki 🚀; Bryndza

### K0902_01 – Wymień nazwę części mięsa wołowego, wieprzowego lub drobiowego, którą kupuje się w sklepie mięsnym w krajach regionu.
Granice: Liczy się tylko nazwa konkretnej części lub kawałka mięsa (np. schab); nie liczy się zwierzę, gotowe danie ani wędlina.
Odgovori: Schab; Karkówka; Boczek; Golonka; Łopatka; Polędwica; Antrykot; Rostbef; Udziec; Żeberka; Mostek; Pręga 🚀; Ogon wołowy; Słonina; Karbonada 🚀; Nóżka; Udko; Pałka; Skrzydełko; Filet z piersi

### K0903_01 – Wymień danie z ryby lub owoców morza z kuchni Europy Środkowej lub Ukrainy.
Granice: Liczy się ugotowane, smażone, pieczone lub duszone danie; nie liczą się nazwy samych ryb ani dania surowe, marynowane lub wędzone.
Sumnjivo: malo odgovora (7)
Odgovori: Smażony karp; Halászlé; Zupa rybna; Rybny kotlet; Harcsapaprikás 🚀; Pstrąg smażony; Faszerowana ryba 🚀

### K0904_01 – Wymień owoc lub warzywo, z którego w regionie robi się sok, nektar albo smoothie.
Granice: Liczy się owoc lub warzywo, z którego typowo wyciska się sok, robi nektar albo smoothie; nie liczą się marki napojów ani drinki alkoholowe.
Odgovori: Pomarańcza; Jabłko; Marchew; Pomidor; Burak; Truskawka; Banan; Ananas; Grejpfrut; Cytryna; Malina; Czarna porzeczka; Morela 🚀; Wiśnia; Kiwi; Żurawina; Borówka; Aronia; Rokitnik 🚀

### K0905_01 – Wymień markę napoju bezalkoholowego, który można kupić lub zamówić w Europie Środkowej i na Ukrainie.
Granice: Liczy się tylko nazwa marki napoju bezalkoholowego (np. gazowany napój, sok, woda, napój energetyczny lub napój herbaciany). Nie liczą się piwo, wino, kawa ani ogólne nazwy typu „cola” czy „sok”.
Odgovori: Coca-Cola; Pepsi; Fanta; Sprite; Red Bull; Schweppes; Lipton Ice Tea; Tymbark; Kubuś 🚀; Kofola 🚀; Mirinda; Oshee; Nestea; Mattoni; Borjomi; Hoop Cola; Żywiec Zdrój; Kinley; Tiger; Sandora; Morshynska; Nałęczowianka; Cisowianka; Fuzetea; Rich

### K0906_01 – Wymień gumę do żucia, lizaka albo cukierka twardego lub żelkowego, który kupi się w co najmniej dwóch krajach regionu (Polska, Czechy, Słowacja, Węgry, Ukraina).
Granice: Tylko słodycze bez czekolady; nie liczą się batoniki i tabliczki czekolady.
Odgovori: Chupa Chups; Haribo; Mentos; Orbit; Wrigley's Extra; Skittles; Tic Tac; Werther's Original; Fruittella; Mamba; Trolli; Hubba Bubba 🚀; Pez 🚀

### K1001_01 – Wymień rzecz, którą kierowcy zwykle trzymają w schowku w desce rozdzielczej samochodu.
Granice: Tylko przedmioty fizyczne (także dokumenty jako przedmioty), nie szczegóły prawne dokumentów; liczą się rzeczy typowe dla schowka, nie bagażnik ani silnik.
Odgovori: dowód rejestracyjny; mapa; chusteczki; polisa OC; ładowarka; okulary przeciwsłoneczne; długopis; latarka; kluczyk zapasowy; rękawiczki; pilot od bramy 🚀; smoczek 🚀

### K1001_02 – Wymień akcesorium, które w sklepach w Europie Środkowej i na Ukrainie kupuje się, by wyposażyć lub dodatkowo urządzić wnętrze samochodu.
Granice: Tylko przedmioty montowane lub dokładane we wnętrzu samochodu; nie części zamienne do silnika ani rzeczy na zewnątrz auta.
Odgovori: pokrowce na fotele; dywaniki; uchwyt na telefon; ładowarka samochodowa; gaśnica; apteczka; organizer; osłona przeciwsłoneczna; poduszka lędźwiowa; wideorejestrator; odświeżacz powietrza; nakładka na kierownicę; odkurzacz samochodowy; roletki boczne 🚀; lodówka samochodowa 🚀

### K1002_01 – Wymień model małego miejskiego samochodu, znany w Europie Środkowej i na Ukrainie
Granice: Tylko modele kompaktowe (segment A/B); jeden model na odpowiedź; nie marki i nie nazwy wersji wyposażenia
Odgovori: Fiat Panda; Škoda Citigo; Volkswagen up!; Renault Twingo; Smart Fortwo; Toyota Aygo; Kia Picanto; Hyundai i10; Ford Ka; Peugeot 107; Citroën C1; Daewoo Matiz 🚀; ZAZ Sens 🚀; Fiat 500; Seat Mii; Suzuki Alto

### K1003_01 – Name części silnika samochodowego.
Granice: Części wewnątrz silnika lub bezpośrednio na nim; nie części nadwozia, nie płyny i nie elementy skrzyni biegów.
Odgovori: Tłok; Świeca zapłonowa; Zawór; Wał korbowy; Głowica; Blok silnika; Pasek rozrządu; Turbosprężarka; Wtryskiwacz; Alternator; Rozrusznik; Cylinder; Korbowód; Wał rozrządu; Miska olejowa; Kolektor wydechowy; Gaźnik; Koło zamachowe; Pompa wody; Uszczelka pod głowicę; Pasek wielorowkowy; Kolektor dolotowy; Pompa oleju; Popychacz 🚀; Pierścień tłokowy 🚀

### K1003_02 – Name części samochodowe, które się zużywają i trzeba je wymieniać.
Granice: Części o ograniczonej trwałości, wymieniane podczas eksploatacji; nie płyny (olej, płyn chłodniczy, płyn hamulcowy) i nie opony.
Odgovori: Klocki hamulcowe; Amortyzator; Filtr powietrza; Filtr oleju; Filtr paliwa; Filtr kabinowy; Wycieraczki; Akumulator; Żarówka; Sprzęgło; Tarcze hamulcowe; Szczęki hamulcowe; Pasek rozrządu; Pasek wielorowkowy; Tłumik; Łożysko koła; Przegub; Wahacz; Końcówka drążka kierowniczego; Sprężyna; Tuleja wahacza; Łącznik stabilizatora 🚀; Pompa paliwa 🚀

### K1004_01 – Name przedmiot, który ludzie często trzymają w bagażniku samochodu.
Granice: Liczy się rzecz leżąca zwykle w bagażniku; nie liczą się części samochodu ani wyposażenie awaryjne (trójkąt, apteczka, gaśnica, koło zapasowe, kable rozruchowe).
Odgovori: Wózek dziecięcy; Walizka; Plecak; Zakupy; Parasol; Koc; Zabawki; Torba sportowa; Kalosze; Śpiwór; Namiot; Krzesło turystyczne; Transporter dla psa; Skrzynka piwa 🚀; Rower składany 🚀

### K1004_02 – Name narzędzie, które często znajdziemy w domowym garażu lub warsztacie.
Granice: Liczy się ręczne narzędzie lub elektronarzędzie; nie liczą się części samochodowe, materiały (farba, kleje, śruby) ani meble.
Odgovori: Młotek; Śrubokręt; Wiertarka; Miara zwijana; Szlifierka kątowa; Piła ręczna; Kombinerki; Klucz nastawny; Poziomica; Piła tarczowa; Wyrzynarka; Imadło; Dłuto; Pilnik; Lutownica; Pistolet do kleju; Zszywacz; Odkurzacz warsztatowy; Strugarka ręczna; Kątownik; Gwintownik 🚀; Zacisk stolarski 🚀

### K1005_01 – Podaj urządzenia, które w domu podłącza się do gniazdka elektrycznego.
Granice: Liczy się urządzenie zasilane z sieci 230 V w gospodarstwie domowym. Nie liczą się same wtyczki, kable, przedłużacze ani urządzenia bez zasilania sieciowego.
Sumnjivo: preklapanje 0.37
Odgovori: Czajnik elektryczny; Lodówka; Zamrażarka; Pralka; Suszarka do włosów; Żelazko; Odkurzacz; Zmywarka; Piekarnik; Kuchenka mikrofalowa; Toster; Ekspres do kawy; Blender; Mikser; Robot kuchenny; Sokowirówka; Frytkownica; Telewizor; Komputer; Drukarka; Router; Konsola do gier; Radio; Lampa; Suszarka do ubrań; Grzejnik elektryczny; Wentylator; Klimatyzator; Nawilżacz powietrza; Oczyszczacz powietrza; Golarka elektryczna; Maszynka do strzyżenia; Wiertarka; Ładowarka do telefonu; Kocyk elektryczny 🚀; Grzałka do akwarium 🚀

### K1005_02 – Podaj urządzenia, które w domu ładuje się lub zasila przez USB.
Granice: Liczy się urządzenie w gospodarstwie domowym, które jest ładowane lub zasilane przez złącze USB. Nie liczą się same złącza USB, kable ani ładowarki sieciowe.
Odgovori: Smartfon; Tablet; Powerbank; Słuchawki bezprzewodowe; Głośnik Bluetooth; Smartwatch; Opaska fitness; Czytnik e-booków; Mysz bezprzewodowa; Klawiatura bezprzewodowa; Pad do konsoli; Latarka akumulatorowa; Lampka LED na USB; Szczoteczka elektryczna; Golarka akumulatorowa; Aparat fotograficzny; Kamera sportowa; Konsola przenośna; Niania elektroniczna; Wentylator USB; Ręczny odkurzacz; Ramka do zdjęć cyfrowa; Podgrzewacz do kubka 🚀; Mini lodówka USB 🚀

### K1006_01 – Wymień urządzenie elektryczne, które typowo stoi w salonie lub pokoju dziennym.
Granice: Liczy się sprzęt RTV, audio i inne urządzenia elektryczne typowe dla salonu w Polsce, Czechach, na Słowacji, Węgrzech lub na Ukrainie; nie liczą się meble, lampy ani urządzenia kuchenne i do pielęgnacji.
Sumnjivo: preklapanje 0.33
Odgovori: Telewizor; Głośnik; Radio; Konsola do gier; Soundbar; Odtwarzacz Blu-ray; Dekoder; Router; Wzmacniacz; Projektor; Gramofon 🚀; Oczyszczacz powietrza 🚀

### K1101_02 – Name znane marki tabletek i kremów z apteki, które kupuje się w kilku krajach regionu.
Granice: Tylko znane marki i nazwy handlowe tabletek oraz kremów/maści; bez nazw substancji czynnych (np. paracetamol, ibuprofen), bez syropów, sprayów, żeli, suplementów i ziół.
Odgovori: Aspirin; Nurofen; Panadol; Ibuprom; No-Spa; Bepanthen; Zyrtec; Theraflu; Gripex; Rutinoscorbin; Gaviscon; Alka-Seltzer 🚀; Fenistil; Hirudoid 🚀

### K1103_01 – Wymień badanie diagnostyczne lub obrazowanie medyczne, które wykonuje się w Polsce, Czechach, na Słowacji, na Węgrzech lub na Ukrainie.
Granice: Liczy się konkretne badanie lub obrazowanie (np. EKG, USG, rezonans), nie lekarz, nie specjalizacja, nie lek i nie część ciała.
Sumnjivo: preklapanje 0.33
Odgovori: EKG; USG; RTG; Tomografia komputerowa; Rezonans magnetyczny; Morfologia krwi; Mammografia; Gastroskopia; Kolonoskopia; Spirometria; Badanie EEG; Cytologia; Biopsja; Elektromiografia 🚀; Densytometria 🚀

### K1104_01 – Wymień czynność, dzięki której ludzie w tym regionie się odprężają lub redukują stres.
Granice: Liczą się czynności wykonywane w wolnym czasie, w domu lub na zewnątrz, służące uspokojeniu. Nie liczą się sporty wyczynowe, używki ani leki.
Odgovori: Kąpiel; Herbata ziołowa; Joga; Medytacja; Spacer; Słuchanie muzyki; Czytanie książek; Drzemka; Ćwiczenia oddechowe; Krzyżówki; Robótki ręczne; Gotowanie; Praca w ogrodzie; Malowanie; Układanie puzzli; Oglądanie ognia w kominku 🚀; Patrzenie na rybki w akwarium 🚀

### K1105_01 – Name ochronny sprzęt, który sportowcy zakładają na ciało lub głowę, aby chronić je przed urazami.
Granice: Liczy się wyposażenie noszone na ciele lub głowie. Nie liczy się sprzęt sportowy, np. piłka, kij czy rakieta, ani ubrania i buty.
Odgovori: Kask; Ochraniacze na piszczele; Ochraniacz na zęby; Rękawice bokserskie; Rękawice bramkarskie; Nakolanniki; Łokcienniki; Suspensorium 🚀; Ochraniacz na klatkę piersiową; Kamizelka ochronna 🚀; Okulary ochronne; Maska bramkarska; Ochraniacze na ramiona
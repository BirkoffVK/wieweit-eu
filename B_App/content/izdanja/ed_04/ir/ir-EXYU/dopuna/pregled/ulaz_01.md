# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Former Yugoslavia" (countries: BA, HR, ME, MK, RS, SI, XK). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Hrvatski.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0203_01 – Imenuj europske glavne gradove koji leže na rijeci.
Granice: Glavni grad europske države, kroz koji teče ili uz koji se nalazi rijeka; pokrajinski i drugi regionalni gradovi se ne broje, a rijeka se može navesti kao alias.
Sumnjivo: preklapanje 0.40
Odgovori: Beograd; Zagreb; Budimpešta; Beč; Bratislava; Prag; Pariz; London; Rim; Berlin; Varšava; Moskva; Kijev; Lisabon; Madrid 🚀; Dublin; Amsterdam; Bern; Ljubljana; Sarajevo; Skopje; Podgorica; Bukurešt; Riga; Luksemburg 🚀

### D0204_01 – Navedi grčki otok koji su turisti iz zemalja bivše Jugoslavije često posjećivali na odmoru.
Granice: Traži se bilo koji grčki otok koji turisti posjećuju (jonski, egejski, Kreta, Dodekanez itd.); ne računaju se otoci drugih država, grčki gradovi na kopnu ni poluotoci poput Halkidike.
Odgovori: Krf; Kreta; Rodos; Zakintos; Santorini; Mikonos; Kos; Kefalonija; Lefkada; Naksos; Paros; Egina; Hidra; Kalimnos; Samos; Lezbos; Tasos; Skijatos; Skopelos 🚀; Hios; Ithaka; Milos; Tinos; Sifnos; Ios; Alonisos; Kitira; Limnos; Karpatos; Andros; Serifos; Megisti 🚀

### D0205_01 – Navedi najdulje rijeke Europe.
Granice: Ubrajaju se sve rijeke koje teku kroz Europu, uključujući Volgu i Dunav. Ne broje se rijeke koje teku samo u Aziji ili Africi.
Odgovori: Volga; Dunav; Ural; Dnjepar; Don; Kama 🚀; Pečora 🚀; Sava; Tisa; Dnjestar; Rajna; Elba; Visla; Odra; Loara; Tajo; Neman; Ebro; Drava

### D0302_01 – Navedi zanimanja ljudi koji rade na željezničkim kolodvorima ili u vlakovima.
Granice: Ubrajaju se uloge osoblja na kolodvorima i u vlakovima (vozni, prodajni, kontrolni i uslužni radnici); ne ubrajaju se radnici u radionicama, tvornicama vagona ili uredima.
Odgovori: strojovođa; kondukter; blagajnik; načelnik stanice; otpravnik vlakova; skretničar; konobar u vagon-restoranu; nosač prtljage; signalist; pomoćnik strojovođe; prometnik; manevrist 🚀; ložač 🚀

### D0501_01 – Navedi nešto što u koferu za odmor na plaži moraš imati pri ruci.
Granice: Samo predmeti i odjeća za plažu i kupanje; ne računaju se hrana, piće ni stvari za kišu ili skijanje.
Sumnjivo: preklapanje 0.31
Odgovori: Kupaći kostim; Ručnik; Krema za sunčanje; Sunčane naočale; Japanke; Šešir; Kapa sa šiltom; Plažna torba; Majica kratkih rukava; Kratke hlače; Suncobran; Pareo; Maska za ronjenje; Nadmuhani madrac 🚀; Kantica i lopatica 🚀; Vodootporna torbica za mobitel

### D0504_01 – Navedi poznati toranj na prostoru bivše Jugoslavije.
Granice: Svaki poznati toranj, bez obzira na namjenu (crkveni, TV, gradski sat, obrambeni, promatračnica), u bilo kojoj zemlji regije; ne računaju se obične zgrade ni tornjevi bez vlastitog naziva.
Sumnjivo: malo odgovora (9)
Odgovori: Avalski toranj; Zagrebački TV toranj; Ljubljanski TV stolp; Lotrščak 🚀; Minčeta; Sahat-kula (Sarajevo); Zvonik katedrale sv. Duje; Sahat-kula Kotor; Avaz Twist Tower 🚀

### D0505_01 – Navedi vodeni sport ili aktivnost koju se na moru može obavljati na površini ili pod vodom.
Granice: Zanima nas sport ili aktivnost koja se radi na vodi ili u vodi; ne računaju se obično plivanje, kupanje, sunčanje, plažna odbojka i putovanje brodom kao putnik.
Odgovori: Surfanje; Jedrenje; Ronjenje; Kajak; Windsurfing; Ronjenje na dah 🚀; Snorkeling; Vodeni skuter; Skijanje na vodi; Kitesurfing; Wakeboarding; Padobransko jedrenje; Stand up paddle; Gumenjak za vuču; Pedalina 🚀; Kanu; Veslanje; Ronilački izlet

### D0506_01 – Navedi velike zračne luke u Europi koje su putnicima iz zemalja bivše Jugoslavije poznate.
Granice: Zračne luke po nazivu ili po gradu, bilo gdje u Europi; priznaju se veće međunarodne zračne luke, a ne male regionalne ni aerodromi za privatne letove; kod gradova s više zračnih luka treba navesti koja je u pitanju.
Sumnjivo: preklapanje 0.36
Odgovori: Beč; Zagreb; Beograd; Frankfurt; München; Zürich; London Heathrow; London Gatwick; London Stansted; Pariz Charles de Gaulle; Pariz Orly; Amsterdam Schiphol; Rim Fiumicino; Milano Malpensa; Milano Bergamo 🚀; Venecija Marco Polo; Prag; Budimpešta; Varšava; Atena; Ljubljana; Skoplje; Sarajevo; Madrid; Barcelona; Lisabon; Kopenhagen; Oslo 🚀; Berlin Brandenburg; Moskva Šeremetjevo; Bruxelles; Ženeva; Split

### D0603_01 – Navedi materijal kojim se pokriva krov ili vanjski zid kuće.
Granice: Svaki građevinski materijal koji čini pokrov krova ili vanjsku oblogu zida; ne računaju se unutarnje obloge, drvena građa, ljepila te konstrukcijski materijali kao beton ili opeka.
Odgovori: Crijep; Lim; Trapezni lim; Eternit; Bitumenska ljepenka; Fasadna žbuka; Fasadna pločica; Stiropor 🚀; Trska 🚀; PVC fasadna obloga

### D0605_01 – Navedi vrstu zgrade prema namjeni ili obliku.
Granice: Vrsta zgrade po tome za što služi ili kako izgleda (npr. kuća, crkva, tvornica); ne dijelovi zgrade, ne strojevi, ne mostovi, ceste ni brane.
Odgovori: Kuća; Crkva; Tvornica; Škola; Bolnica; Hotel; Džamija; Sinagoga; Katedrala; Kapela; Samostan; Vrtić; Dom zdravlja; Trgovina; Restoran; Kino; Kazalište; Muzej; Galerija; Stadion; Sportska dvorana; Garaža; Skladište; Silos; Hangar; Pošta; Vila; Tvrđava; Kula; Kiosk; Vodenica; Hambar 🚀; Golubnjak 🚀

### D1001_01 – Navedi marku autoradija, zvučnika ili pojačala za automobil koju su ljudi u Hrvatskoj, Srbiji, BiH, Sloveniji ili Crnoj Gori poznavali ili kupovali.
Granice: Računa se samo naziv proizvođača (marke), ne pojedini modeli, trgovine ni serviseri.
Odgovori: Pioneer; Sony; Blaupunkt; JVC; Kenwood; Alpine; Philips; Panasonic; JBL; Bosch; Becker; Clarion; Sharp; Sanyo; Grundig 🚀; Nakamichi; Hertz 🚀; Focal; Rockford Fosgate; Kicker; Mac Audio; Crunch; Dynaudio; Toshiba; Ground Zero; Gladen; Phoenix Gold

### D1002_01 – Navedi sportske automobile (nazive modela ili poznate sportske modele proizvođača) koji su bili poznati na području bivše Jugoslavije.
Granice: Važe nazivi sportskih modela i poznati sportski automobili proizvođača; ne računaju se automobili za utrke (Formula 1, reli, trkaći automobili) ni opći pojmovi tipa „sportski auto“.
Odgovori: Porsche 911; Ferrari Testarossa; Lamborghini Countach; Chevrolet Corvette; Ford Mustang; BMW M3; VW Golf GTI; Ford Capri; Opel Manta; Alfa Romeo GTV; Alfa Romeo Spider; Fiat Abarth; Toyota Supra; Mazda RX-7; Nissan Skyline GT-R; Lotus Esprit; Fiat X1/9 🚀; Renault 5 Turbo 🚀

### D1003_01 – Navedi marku motornog ulja ili goriva koja se prodaje na benzinskim postajama u regiji bivše Jugoslavije.
Granice: Samo marke ulja, maziva ili goriva koje se mogu kupiti na benzinskoj postaji ili u trgovini uz nju; ne marke automobila, ne trgovine i ne dijelovi vozila.
Odgovori: Shell; INA; Castrol; Mobil; Petrol; OMV 🚀; MOL; NIS; Lukoil; Liqui Moly; Motul; Crodux 🚀

### D1205_01 – Navedi dragi ili poludragi kamen koji se koristi u nakitu ili se skuplja.
Granice: Računaju se minerali, kristali i fosilne smole koji se koriste u nakitu ili kao kolekcionarski primjerci. Ne računaju se metali (zlato, srebro, bakar), biseri i opći pojmovi poput „kamen“ ili „kristal“ bez konkretnog naziva.
Odgovori: Dijamant; Safir; Rubin; Smaragd; Ametist; Opal; Jantar 🚀; Granat; Topaz; Akvamarin; Jadit; Ahat; Oniks; Tirkiz; Kvarc; Lazurit 🚀; Turmalin; Citrin; Malahit; Karneol; Olivin; Cirkon; Jaspis

### D1303_01 – Navedi humoristične serije (sitcome) koje su se gledale na području cijele bivše Jugoslavije.
Granice: Samo humoristične serije s istim glumcima i epizodama, domaće ili strane; ne drame, vijesti, kvizovi ni pojedinačni filmovi.
Sumnjivo: malo odgovora (8)
Odgovori: Prijatelji; Simpsoni; Teorija velikog praska; Seinfeld; Kako sam upoznao vašu majku; Dva i pol muškarca; Mr. Bean 🚀; Obitelj Addams 🚀

### D1401_01 – Navedi strani rock bend koji je bio poznat i popularan u bivšoj Jugoslaviji.
Granice: Bend mora biti rock bend iz bilo koje zemlje svijeta, osim iz zemalja bivše Jugoslavije; solo izvođači, pop i disco grupe se ne računaju.
Sumnjivo: preklapanje 0.30
Odgovori: The Rolling Stones; The Beatles; Queen; AC/DC; Metallica; U2; Bon Jovi; Led Zeppelin; Pink Floyd; Deep Purple; Iron Maiden; Guns N' Roses; Scorpions; Kiss; Nirvana; Eagles; Dire Straits; The Who; Black Sabbath; The Doors; Red Hot Chili Peppers; Creedence Clearwater Revival; Judas Priest; Motörhead; Genesis; Europe; The Cure; Radiohead; Oasis; Def Leppard; Sex Pistols 🚀; Smokie 🚀; Ramones

### D1406_01 – Navedi svjetski poznat glazbeni album čiji naslov poznaju ljudi u cijeloj bivšoj Jugoslaviji.
Granice: Upisuje se naslov albuma međunarodnog izvođača, ne ime izvođača ni naziv pjesme; singlovi i EP-ovi ne vrijede.
Odgovori: Thriller; Abbey Road; Dark Side of the Moon; Hotel California; Back in Black; Nevermind; Bad; Rumours; Led Zeppelin IV; The Wall; Sgt. Pepper's Lonely Hearts Club Band; Purple Rain; Kind of Blue; Brothers in Arms; Born in the U.S.A.; Violator; Tubular Bells 🚀; The Velvet Underground & Nico 🚀

### D1704_01 – Navedi jelo koje se tradicionalno priprema na roštilju ili nosi na piknik u barem dvjema zemljama bivše Jugoslavije.
Granice: Ograničenje: traži se jelo ili namirnica tipična za roštilj ili izlet na otvorenom, a ne svakodnevni obrok u kuhinji; svejedno je je li pripremljeno kod kuće ili kupljeno.
Sumnjivo: preklapanje 0.32
Odgovori: ćevapi; pljeskavica; ajvar; janjetina s ražnja; ražnjići; kobasica s roštilja; svinjski vrat; pileći batak; burek; kajmak; pečena paprika; kukuruz na žaru; kranjska klobasa; šopska salata; lepinja; zeljanica 🚀; lignje na žaru 🚀; sardine na žaru; pršut

### D2002_01 – Navedi pasminu psa koja je vrlo velika i odrasla težina joj je veća od otprilike 40 kg.
Granice: Priznaju se pasmine koje su poznate kao velike ili divovske; ne priznaju se mješanci, male ni srednje pasmine.
Odgovori: Njemačka doga; Bernardinac; Rottweiler; Engleski mastiff; Bernski planinski pas; Akita; Novofundlandski pas; Leonberger; Irski vučji hrt 🚀; Napuljski mastiff 🚀; Bullmastiff; Borzoj; Kuvasz; Kangal; Tibetanski mastiff; Moskovski čuvar

### D2006_01 – Navedi pasminu mačke.
Granice: Svaka priznata pasmina mačke se broji, bez obzira na državu porijekla; ne broje se opisi kao „domaća mačka“, „mačka s ulice“ ili boja i uzorak dlake.
Odgovori: Perzijska; Sijamska; Maine coon; Ragdoll; Britanska kratkodlaka; Bengalska; Sfinga; Abesinska; Burmanska; Ruska plava; Norveška šumska; Škotska preklopljena; Egipatska mau; Turska angora; Manx; Sibirska; Savannah; Devon rex; Cornish rex; Turska van; Ocicat; Balinežanska; Singapurska; Bombay; Chartreux; Japanski bobtail; Havana brown; Korat; Tonkinska; Munchkin 🚀; Laperm; Nebelung; Peterbald; Lykoi 🚀; Somalijska
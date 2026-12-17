# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Southeast Europe" (countries: AL, BG, GR, MD, RO). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Română.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1704_01 – Numește un tip de afacere sau instituție care, de regulă, este închis în zilele de sărbătoare legală în majoritatea țărilor regiunii.
Granice: Tip de loc (de ex. bancă, școală), nu un anumit magazin sau o anumită instituție; trebuie să fie închis de sărbători în cel puțin trei țări ale regiunii.
Odgovori: Bănci; Școli; Universități; Primării; Tribunale; Oficii poștale; Biblioteci; Notariate 🚀; Bursa de valori 🚀; Birouri de cadastru

### K1705_01 – Numește un cadou material pe care îl primesc tinerii căsătoriți de la invitați la nuntă în această regiune. Nu contează banii sau ritualul de a le prinde de haine, doar obiectele și cadourile concrete.
Granice: 
Odgovori: Bani în plic; Set de cafea; Set de pahare de cristal; Set de farfurii; Set de prosoape; Lenjerie de pat; Covor 🚀; Plapumă; Electrocasnic; Tablou; Vază; Tacâmuri de argint; Ibric de cafea 🚀; Monede de aur

### K1706_01 – Name un fel de haină, încălțăminte sau accesoriu pe care oamenii le poartă toamna pe vreme răcoroasă sau ploioasă în această regiune.
Granice: Haine, încălțăminte și accesorii purtate toamna pe vreme răcoroasă sau ploioasă; nu contează materialul, prețul sau dacă sunt tradiționale; nu se numără umbrelele de soare, costumele de baie sau alimentele.
Sumnjivo: preklapanje 0.31
Odgovori: Geacă; Pardesiu; Pulover; Cardigan; Hanorac; Fular; Șal; Căciulă; Mănuși; Cizme; Umbrelă; Impermeabil; Vestă; Cojoc 🚀; Pălărie de pâslă 🚀; Ciorapi de lână; Galoșe; Bocanci; Haină de piele; Basma

### K1801_01 – Numește cluburi de fotbal cunoscute pentru tricourile lor roșii
Granice: Orice club din orice țară al cărui tricou principal este în mare parte roșu; nu contează tricourile de rezervă, cluburile cu tricou alb-negru sau albastru-roșu unde roșul nu domină
Odgovori: Manchester United; Liverpool; Arsenal; Bayern München; Benfica Lisabona; Olympiacos Pireu; CSKA Sofia; Sevilla; Spartak Moscova 🚀; Universitatea Cluj 🚀

### K1801_02 – Numește cluburi de fotbal din străinătate în care au jucat jucători celebri din Albania, Bulgaria, Grecia, Moldova sau România
Granice: Doar cluburi din afara țării jucătorului; jucătorul trebuie să fi jucat efectiv pentru club; nu se acceptă cluburi din Europa de Sud-Est în care jucătorul a evoluat la el acasă
Odgovori: Real Madrid; FC Barcelona; Chelsea; Inter Milano; Tottenham Hotspur; Manchester United; Fiorentina; Parma; PSV Eindhoven; Fulham; Brescia; CSKA Moscova 🚀; Sheffield Wednesday 🚀

### K1802_01 – Numește o competiție de fotbal (campionat, cupă sau competiție europeană) din România, Moldova, Bulgaria, Grecia sau Albania.
Granice: Contează competițiile oficiale ale cluburilor sau ale federațiilor naționale, actuale sau istorice; nu contează competițiile de juniori, de femei sau amicalele.
Odgovori: Liga Campionilor; Liga 1; Cupa României; Liga Europei; Super League; Cupa Greciei; Divizia Națională; Kategoria Superiore; Parva liga; Cupa Bulgariei; Cupa Moldovei; Cupa Albaniei; Supercupa României; Liga 2; Liga 3; Conference League; Kategoria e Parë 🚀; Cupa Balcanică 🚀

### K1803_01 – Name o mâncare sau o băutură pe care fanii o consumă la meciurile de fotbal din România, Moldova, Bulgaria, Grecia sau Albania.
Granice: Contează produsele pe care fanii le mănâncă sau beau la meci sau în fața stadionului. Nu contează numele restaurantelor, lanțurile de fast-food și mărcile de firmă.
Odgovori: Bere; Semințe de floarea-soarelui; Floricele de porumb; Covrigi; Mici; Hot dog; Covrigi cu susan; Suvlaki; Kebab; Șaorma; Țuică; Rakija 🚀; Burek; Ceai fierbinte 🚀

### K1803_02 – Name un obiect pe care fanii îl poartă, țin în mână sau aduc la meciurile de fotbal din România, Moldova, Bulgaria, Grecia sau Albania.
Granice: Contează obiectele folosite pentru a susține echipa: haine, steaguri, accesorii, instrumente și pancarte. Nu contează biletele, echipamentul jucătorilor și numele echipelor.
Odgovori: Tricou; Fular; Steag; Șapcă; Pancartă; Tobă 🚀; Cască; Hanorac; Fumigenă 🚀; Megafon; Insignă; Bandană

### K1804_01 – Numește o țară care a jucat cel puțin un meci la un turneu final al Cupei Mondiale de fotbal (echipa masculină)
Granice: Contează echipele naționale care au jucat măcar un meci în turneul final, indiferent de anul sau de rezultatul lor. Nu contează calificările ratate și echipele de club.
Sumnjivo: preklapanje 0.43
Odgovori: Brazilia; Argentina; Germania; Italia; Franța; Anglia; Spania; Olanda; Portugalia; Belgia; Croația; Uruguay; Mexic; Statele Unite; Japonia; Elveția; Danemarca; Suedia; Polonia; România; Bulgaria; Grecia; Coreea de Sud; Coreea de Nord 🚀; Australia; Arabia Saudită; Iran; Maroc; Senegal; Nigeria; Camerun; Ghana; Coasta de Fildeș; Africa de Sud; Tunisia; Algeria; Egipt; Norvegia; Uniunea Sovietică; Rusia; Serbia; Iugoslavia; Cehia; Cehoslovacia; Ungaria; Turcia; Austria; Irlanda; Scoția; Țara Galilor; Irlanda de Nord; Columbia; Chile; Peru; Ecuador; Paraguay; Bolivia; Costa Rica; Honduras; El Salvador; Haiti 🚀; Cuba; Jamaica; Trinidad și Tobago; Canada; Panama; Noua Zeelandă; Republica Democrată Congo; Angola; Togo; Qatar; Irak; Kuweit; China; Slovenia; Slovacia; Bosnia și Herțegovina

### K1804_02 – Numește un fotbalist care a fost căpitanul echipei naționale de fotbal a unei țări
Granice: Trebuie să fi fost căpitan la meciuri oficiale ale echipei naționale mari (nu la juniori sau la echipele de tineret). Antrenorii, echipele de club și căpitanii de la alte sporturi nu contează.
Odgovori: Gheorghe Hagi; Hristo Stoichkov; Theodoros Zagorakis; Lorik Cana; Luka Modrić; Diego Maradona; Franz Beckenbauer; Lionel Messi; Cristiano Ronaldo; Iker Casillas; Zinedine Zidane; Bobby Moore; Dino Zoff; Fabio Cannavaro; Harry Kane; Robert Lewandowski; Ferenc Puskás 🚀; Nemanja Vidić 🚀

### K1805_01 – Name antrenori germani de fotbal, de cluburi sau ai echipelor naționale.
Granice: Contează antrenorii germani de cluburi și de echipe naționale, în orice perioadă. Nu contează jucătorii și nu contează antrenorii de alte naționalități.
Odgovori: Otto Rehhagel 🚀; Franz Beckenbauer; Jürgen Klopp; Joachim Löw; Ottmar Hitzfeld; Jupp Heynckes; Jürgen Klinsmann; Hansi Flick; Thomas Tuchel; Helmut Schön; Sepp Herberger; Berti Vogts; Julian Nagelsmann; Felix Magath; Ralf Rangnick 🚀

### K1805_02 – Name fotbaliști germani din linia de apărare sau de mijloc (fundași, libero, mijlocași).
Granice: Contează jucătorii germani care au jucat ca fundași, libero sau mijlocași, la club sau la națională. Nu contează atacanții, portarii și antrenorii.
Odgovori: Franz Beckenbauer; Philipp Lahm; Lothar Matthäus; Toni Kroos; Bastian Schweinsteiger; Michael Ballack; Andreas Brehme; Jérôme Boateng; Mats Hummels; Joshua Kimmich; Ilkay Gündoğan; Paul Breitner 🚀; Thomas Häßler 🚀; Berti Vogts; Jürgen Kohler; Matthias Sammer; Stefan Effenberg; Sami Khedira; Per Mertesacker

### K1806_01 – Numește o driblare sau o fentă cu mingea din fotbal.
Granice: Tehnici individuale cu mingea, executate de un jucător; nu reguli, nu tactici, nu formații.
Odgovori: Tunel; Bicicletă; Panenka; Rabona; Cruyff; Ruletă; Foarfeca; Elastico; Sombrero; Pedala; Călcâi 🚀; Tăietura 🚀

### K1904_01 – Numește alergători și sprinteri cunoscuți în Europa de Sud-Est.
Granice: Atleți reali la probe de alergare (sprint, garduri, semifond, fond, maraton) din AL, BG, GR, MD sau RO; activi sau foști; nu sărituri și aruncări.
Sumnjivo: malo odgovora (7)
Odgovori: Gabriela Szabo; Ekaterini Thanou; Spyridon Louis; Costas Kenteris; Ionela Tîrlea; Ivet Lalova-Collio 🚀; Luiza Gega 🚀

### K1904_02 – Numește locuri unde oamenii merg să înoate în Europa de Sud-Est.
Granice: Tipuri de locuri (de ex. piscină, mare, lac), nu piscine, plaje sau ape cu nume concrete; valabil pentru toată regiunea.
Odgovori: piscină; mare; lac; râu; plajă; strand; aquapark; bazin termal; carieră inundată 🚀; lagună 🚀

### K1905_01 – Numește un jucător de baschet cunoscut în toată Europa de Sud-Est.
Granice: Orice jucător real de baschet, din orice ligă sau naționalitate; nu se acceptă cluburi, antrenori sau echipe naționale.
Odgovori: Michael Jordan; LeBron James; Kobe Bryant; Stephen Curry; Shaquille O'Neal; Magic Johnson; Giannis Antetokounmpo; Luka Dončić; Dirk Nowitzki; Nikola Jokić; Dražen Petrović 🚀; Vlade Divac; Peja Stojaković; Larry Bird; Hakeem Olajuwon; Kareem Abdul-Jabbar; Manu Ginóbili 🚀; Vassilis Spanoulis; Tony Parker; Nikola Vučević; Yao Ming; Dennis Rodman

### K2001_01 – Numește un pește care trăiește sălbatic în râurile, lacurile sau marea din Europa de Sud-Est.
Granice: Peștii de acvariu nu contează; contează doar speciile care trăiesc liber în natură.
Odgovori: Crap; Știucă; Păstrăv; Biban; Somn; Șalău; Sturion 🚀; Hamsie; Scrumbie; Calcan; Mreană; Chefal; Clean; Lipan; Morun 🚀; Rechin

### K2001_02 – Numește un mamifer mic sălbatic care poate fi văzut în grădini sau parcuri din Europa de Sud-Est.
Granice: Doar mamifere mici și sălbatice; fără păsări și fără animale de companie.
Sumnjivo: preklapanje 0.40
Odgovori: Arici; Veveriță; Cârtiță; Șobolan; Șoarece de casă; Șoarece de câmp 🚀; Iepure; Liliac; Popândău; Jder 🚀

### K2003_01 – Numește o pasăre care trăiește pe lacuri, râuri sau bălți, nu pe mare.
Granice: Păsări de apă dulce (rațe, lebede, gâște, stârci și altele). Nu păsări marine și nu păsări de coastă.
Odgovori: Rață mare; Lebădă mută; Gâscă cenușie; Stârc cenușiu; Egretă mare; Cormoran mare; Lișiță; Cufundar mare 🚀; Rață cârâitoare; Buhai de baltă 🚀

### K2003_02 – Numește o pasăre care trăiește pe malul mării, pe coastă sau deasupra apei sărate.
Granice: Pescăruși, chire și alte păsări de coastă și de mare. Nu păsări care trăiesc doar pe apă dulce.
Sumnjivo: malo odgovora (8)
Odgovori: Pescăruș argintiu; Pescăruș râzător; Chiră; Pescăruș mediteranean; Corcodel; Pescăruș mic; Chirighiță 🚀; Furtunar 🚀
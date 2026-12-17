# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Apennines and Malta" (countries: CH, IT, MT, SM, VA). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Italiano.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1903_01 – Cita un marchio di abbigliamento o attrezzatura sportiva.
Granice: Solo marchi di articoli sportivi (abbigliamento, scarpe, attrezzi); non contano negozi come Decathlon, squadre o società sportive.
Sumnjivo: preklapanje 0.33
Odgovori: Nike; Adidas; Puma; Reebok; Asics; Under Armour; New Balance; Kappa; Lotto; Diadora; Ellesse; Fila; Umbro; Macron; Champion; Speedo; Salomon; The North Face; Columbia; Head; Wilson; Shimano; Bianchi; Oakley; Errea; Joma; Hummel; Le Coq Sportif; Mizuno; Arena; Helly Hansen; Patagonia; Mammut 🚀; Babolat; Yonex; Campagnolo; Colnago; Pinarello; Specialized; Dainese; Alpinestars; Sergio Tacchini; Atomic; Scott 🚀; Erima; Kelme; Jako; Uhlsport; Dynafit; Ziener; Fischer

### K1904_01 – Nomina un oggetto usato in piscina o in spiaggia per nuotare o per rilassarsi
Granice: Solo oggetti concreti da piscina, mare o spiaggia; non sport di squadra, non luoghi e non attività
Odgovori: occhialini; cuffia; ciabatte; ombrellone; sdraio; asciugamano; costume da bagno; pinne; salvagente; tavoletta; materassino; boccaglio; accappatoio; crema solare; tappi per le orecchie 🚀; palette; pullboy 🚀; galleggianti per corsia

### K1904_02 – Nomina un nuotatore o una nuotatrice agonista (attivo o ritirato) di uno dei Paesi della regione
Granice: Solo atleti del nuoto agonistico di Italia, Svizzera, Malta, San Marino o Città del Vaticano; non allenatori e non nuotatori amatoriali
Odgovori: Federica Pellegrini; Filippo Magnini; Gregorio Paltrinieri; Massimiliano Rosolino; Domenico Fioravanti; Simona Quadarella 🚀; Nicolò Martinenghi; Benedetta Pilato; Thomas Ceccon; Alessandro Miressi; Novella Calligaris; Stefano Battistelli; Emiliano Brembilla; Martina De Memme; Leonardo Deplano; Jérémy Desplanches 🚀

### K1905_01 – Cita un cestista famoso (giocatore di basket).
Granice: Giocatori reali di basket di qualsiasi lega o nazionalità; non squadre, non allenatori né arbitri.
Odgovori: Michael Jordan; LeBron James; Kobe Bryant; Stephen Curry; Shaquille O'Neal; Magic Johnson; Larry Bird; Kareem Abdul-Jabbar; Bill Russell; Wilt Chamberlain; Hakeem Olajuwon; Kevin Durant; Dirk Nowitzki; Giannis Antetokounmpo; Luka Dončić; Nikola Jokić; Tony Parker; Manu Ginóbili 🚀; Dražen Petrović; Pau Gasol; Arvydas Sabonis; Dino Meneghin; Danilo Gallinari; Marco Belinelli; Gianmarco Pozzecco 🚀; Gigi Datome; Oscar Schmidt

### K1906_01 – Cita un pilota di motociclismo su strada o in pista.
Granice: Pilota reale che corre o ha corso in gare di moto su strada o in pista (MotoGP, Superbike, Moto2, Moto3 ecc.); non conta il motocross né altri sport.
Odgovori: Valentino Rossi; Giacomo Agostini; Marco Simoncelli; Francesco Bagnaia; Max Biaggi; Loris Capirossi; Andrea Dovizioso; Marco Melandri; Andrea Iannone; Franco Morbidelli; Luca Marini; Fausto Gresini; Andrea Locatelli; Michele Pirro; Walter Villa; Thomas Lüthi 🚀; Dominique Aegerter; Carlo Ubbiali 🚀

### K2001_01 – Name un pesce selvatico che vive in fiumi, laghi o mare in Italia, Svizzera o Malta.
Granice: Solo pesci che vivono allo stato selvatico; pesci d'acquario non contano.
Odgovori: Trota; Carpa; Anguilla; Acciuga; Sardina; Branzino; Orata; Tonno; Pesce spada; Luccio; Sgombro; Persico; Cavedano; Barbo; Cefalo; Temolo 🚀; Coregone 🚀

### K2003_01 – Name un uccello d'acqua dolce che vive su laghi, stagni o fiumi di questa regione.
Granice: Solo uccelli legati ad acque dolci (anatre, cigni, oche, aironi, folaghe e simili); non uccelli marini o costieri, non gabbiani.
Odgovori: Germano reale; Cigno reale; Martin pescatore; Airone cenerino; Folaga; Gallinella d'acqua; Alzavola; Mestolone; Moretta; Svasso maggiore; Tuffetto 🚀; Garzetta; Cormorano; Fischione; Moriglione; Marzaiola; Airone bianco maggiore; Nitticora; Smergo maggiore; Porciglio; Tarabuso 🚀

### K2003_02 – Name un uccello migratore che in autunno lascia la regione per svernare e torna in primavera.
Granice: Uccelli che lasciano questa regione in autunno e tornano in primavera per nidificare; non uccelli che restano tutto l'anno, non rapaci diurni, non semplici uccelli di passaggio senza nidificazione qui.
Odgovori: Rondine; Cicogna bianca; Rondone 🚀; Cuculo 🚀; Usignolo; Balestruccio; Upupa; Rigogolo; Quaglia; Succiacapre; Pigliamosche; Balia nera; Culbianco; Luì verde; Averla capirossa; Beccafico

### K2004_01 – Name un felino selvatico che si può vedere in uno zoo o parco faunistico della regione (anche europeo); non contano gatti domestici, animali estinti o altri mammiferi.
Granice: 
Sumnjivo: preklapanje 0.42
Odgovori: Leone; Tigre; Leopardo; Giaguaro; Puma; Lince; Ghepardo; Gatto selvatico; Leopardo delle nevi; Giaguarondi; Caracal 🚀; Gatto di Pallas 🚀

### K2005_01 – Cita una farfalla o una falena (nome comune o specie) che si incontra nella regione.
Granice: Conta solo una farfalla o falena precisa, con nome comune o nome di specie; non valgono solo il genere o la famiglia (es. "lepidotteri") né insetti di altro tipo.
Odgovori: Macaone; Cavolaia; Vanessa io; Vanessa del cardo; Cleopatra; Cedronella; Podalirio; Falena tigre; Sfinge testa di morto 🚀; Sfinge colibrì 🚀; Bombice del gelso; Falena dell'edera; Grande pavone di notte; Licena rame

### K2006_01 – Name una razza di cavallo o di pony.
Granice: Vale solo il nome di una razza specifica (non "cavallo" o "pony" da soli); ogni razza di cavallo o pony va bene, anche straniera.
Odgovori: Haflinger; Lipizzano; Maremmano; Murgese; Purosangue inglese; Arabo; Frisone; Shetland; Appaloosa; Quarter horse; Percheron; Anglo-arabo; Welsh pony; Connemara; Sarda; Franches-Montagnes 🚀; Sanfratellano 🚀; Bardigiano; Salernitano; Persano

### K2101_02 – Nomina un albero che viene piantato nei parchi, nei giardini pubblici o lungo le strade delle città in Italia, Svizzera, Malta o San Marino.
Granice: Conta ogni albero (non arbusto) piantato come alberatura o nel verde pubblico; alberi da frutto e piante del bosco selvatico non contano.
Sumnjivo: preklapanje 0.33
Odgovori: Platano; Tiglio; Ippocastano; Pino domestico; Pino marittimo 🚀; Pino d'Aleppo; Magnolia; Cipresso; Palma; Olmo; Bagolaro; Robinia; Leccio; Cedro; Sofora; Ficus 🚀; Catalpa; Jacaranda

### K2102_01 – Name una pianta selvatica comune che cresce da sola nei campi, ai bordi delle strade o negli orti.
Granice: Solo piante spontanee di campi, margini di strade e orti (erbacce e piante selvatiche comuni); non piante coltivate, non alberi, non fiori di prato o di montagna.
Odgovori: Papavero; Tarassaco; Ortica; Cicoria; Gramigna; Malva; Camomilla selvatica; Cardo campestre; Convolvolo 🚀; Equiseto 🚀; Romice; Farinello; Grespino; Veccia

### K2104_01 – Cita un cactus o una pianta grassa (succulenta) che si tiene come pianta da appartamento.
Granice: Solo specie concrete di cactus o piante succulente, cioè con foglie o fusti carnosi, tenute in casa; non il termine generico «cactus» e non le piante da balcone in vaso in generale.
Odgovori: Aloe vera; Sansevieria; Crassula ovata; Opuntia; Kalanchoe; Echeveria; Mammillaria; Sedum; Agave; Euphorbia milii; Schlumbergera; Yucca; Haworthia; Echinocactus grusonii; Adenium obesum; Senecio rowleyanus; Lithops 🚀; Stapelia 🚀; Gasteria; Aeonium; Rhipsalis; Ferocactus; Pachyphytum

### K2105_01 – Cita un legume o un seme di pianta coltivata per l'alimentazione o per l'olio.
Granice: Legumi (fagioli, piselli, ceci, lenticchie, fave ecc.) e semi oleosi o alimentari (girasole, sesamo ecc.); cereali non contano.
Odgovori: fagiolo; lenticchia; pisello; cece; fava; girasole; soia; sesamo; lino; arachide; colza; canapa; cicerchia 🚀; lupino 🚀

### K2106_02 – Cita un arbusto piantato come siepe o come pianta ornamentale nei giardini.
Granice: Arbusti da siepe o da giardino; non sono alberi ad alto fusto, non sono fiori erbacei e non sono piante coltivate solo per il frutto.
Odgovori: bosso; ligustro; alloro; lauroceraso; oleandro 🚀; lavanda 🚀; ortensia; rododendro; azalea; pittosporo; photinia; tuia; viburno; forsizia; agrifoglio; mirto; ginestra; camelia; berberis

### K2202_01 – Cita un astronomo o un esploratore dello spazio famoso, nato o attivo in Italia, in Svizzera, a Malta, a San Marino o in Vaticano.
Granice: Conta solo una persona reale con ricerche astronomiche documentate o con un volo spaziale o stratosferico; non contano personaggi di fantasia né divulgatori senza osservazioni o voli.
Odgovori: Galileo Galilei; Samantha Cristoforetti; Margherita Hack; Giovanni Domenico Cassini; Luca Parmitano; Giovanni Virginio Schiaparelli; Paolo Nespoli; Franco Malerba; Claude Nicollier; Umberto Guidoni; Maurizio Cheli; Roberto Vittori; Giuseppe Piazzi 🚀; Auguste Piccard 🚀

### K2203_01 – Cita un fisico o un chimico famoso nato in Svizzera, Italia, Malta, San Marino o Città del Vaticano.
Granice: Conta solo chi è nato in uno di questi paesi e è noto per ricerche in fisica o chimica. Non contano ingegneri, matematici puri, biologi, medici e scrittori, anche se hanno studiato chimica. Non contano persone nate altrove che hanno solo lavorato in questi paesi.
Odgovori: Alessandro Volta; Galileo Galilei; Enrico Fermi; Guglielmo Marconi; Evangelista Torricelli; Amedeo Avogadro; Emilio Segrè; Carlo Rubbia; Giulio Natta; Ettore Majorana; Kurt Wüthrich; Richard R. Ernst; Heinrich Rohrer; Jacques Dubochet; Felix Bloch; Stanislao Cannizzaro; Augusto Righi; Antonio Pacinotti; Bruno Pontecorvo; Auguste Piccard 🚀; Ascanio Sobrero 🚀

### K2204_01 – Name un vincitore del premio Nobel (persona, con nome e cognome, di qualsiasi paese) che è noto nella nostra regione.
Granice: Conta solo il premio Nobel per una persona (fisica, chimica, medicina, letteratura, pace, economia); non contano altri premi, né premi a organizzazioni.
Odgovori: Albert Einstein; Marie Curie; Rita Levi-Montalcini; Madre Teresa di Calcutta; Ernest Hemingway; Nelson Mandela; Martin Luther King; Barack Obama; Dario Fo; Guglielmo Marconi; Enrico Fermi; Luigi Pirandello; Grazia Deledda; Alexander Fleming; Hermann Hesse; Winston Churchill; Malala Yousafzai; Henri Dunant 🚀; Bob Dylan 🚀; Eugenio Montale; Salvatore Quasimodo; Carlo Rubbia; Giulio Natta; Gabriel García Márquez; Pablo Neruda; Albert Schweitzer; Ernest Rutherford; Aung San Suu Kyi

### K2205_01 – Nomina un disastro naturale o un tipo di disastro naturale che ha colpito l'Italia, Malta o la Svizzera.
Granice: Eventi naturali concreti (terremoti, eruzioni, alluvioni, frane) o tipi di disastro naturale. Non contano incidenti tecnici, disastri causati dall'uomo e guerre.
Odgovori: Eruzione del Vesuvio (79 d.C.); Terremoto dell'Aquila; Terremoto di Messina; Alluvione di Firenze; Terremoto del Friuli; Terremoto dell'Irpinia; Terremoto del Centro Italia; Terremoto dell'Emilia; Alluvione di Genova; Alluvione del Polesine; Eruzione dell'Etna del 1669; Terremoto della Val di Noto; Tsunami di Stromboli 🚀; Frana di Elm 🚀; Terremoto; Alluvione; Eruzione vulcanica; Valanga; Frana; Mareggiata; Tromba d'aria; Grandinata; Siccità
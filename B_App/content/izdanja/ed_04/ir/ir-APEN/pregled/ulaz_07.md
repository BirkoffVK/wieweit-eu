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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1605_01 – Nomina una serie TV nota in tutta la regione dell'Appennino e di Malta.
Granice: Solo titoli di serie TV, non film né documentari; serie conosciute in più paesi della regione.
Sumnjivo: preklapanje 0.40
Odgovori: Don Matteo; Il commissario Montalbano; Gomorra; La casa di carta; Game of Thrones; Friends; Breaking Bad; Squid Game; Stranger Things; I Soprano; Narcos; Un medico in famiglia; Sherlock; Lupin; Rocco Schiavone; Squadra antimafia - Palermo oggi; Il paradiso delle signore; Mare fuori; Boris 🚀; Der Bestatter 🚀

### K1605_02 – Nomina un canale televisivo o un'emittente TV della regione.
Granice: Solo canali o emittenti televisive, non radio, non singoli programmi né siti web.
Odgovori: Rai; Mediaset; Canale 5; Rai 1; Italia 1; Rete 4; La7; Sky Italia; RSI; SRF; Euronews; Net TV; TVM; PBS Malta; San Marino RTV 🚀; Telepace 🚀

### K1606_01 – Nomina un tipo di truffa o di attacco informatico che si incontra online (email, SMS, telefono, siti web, social network).
Granice: Vale: nomi di tipi di truffa o di attacco informatico. Non vale: singoli programmi antivirus, nomi di aziende o consigli generali sulla password.
Odgovori: Phishing; Ransomware; Malware; Virus informatico; Trojan; Spyware; Smishing; Vishing; Truffa del falso corriere; Truffa degli investimenti in criptovalute; Truffa sentimentale; Truffa del falso supporto tecnico; Truffa degli affitti falsi; Sextortion; Furto d'identità; DDoS; Attacco man-in-the-middle; Frode del CEO; Truffa del principe nigeriano 🚀; Catfishing 🚀; Brute force; Keylogger; Botnet; Cryptojacking; Pharming; Worm

### K1701_01 – Cita un film o una serie TV che si guarda ogni anno a Natale in questa zona.
Granice: Conta solo titoli di film o serie TV trasmessi o guardati regolarmente intorno a Natale in Italia, Svizzera, Malta, San Marino o Vaticano; non contano canzoni, film di Natale non trasmessi in questa zona o singoli episodi.
Odgovori: Mamma ho perso l'aereo; Love Actually; Il Grinch; La vita è meravigliosa; Canto di Natale; Elf; Rudolph la renna dal naso rosso; Miracolo nella 34ª strada; Il Natale di Charlie Brown; Il Polar Express; Die Hard – Trappola di cristallo 🚀; Gremlins 🚀

### K1702_01 – Cita una maschera o una figura tipica del carnevale o dei travestimenti in Italia, Svizzera, Malta o San Marino.
Granice: Solo maschere o personaggi tradizionali con nome proprio; non costumi generici come strega, pirata o fantasma.
Odgovori: Arlecchino; Pulcinella; Pierrot; Colombina; Pagliaccio; Pantalone; Brighella; Bauta; Moretta; Balanzone 🚀; Gianduja; Meneghino; Rugantino; Waggis 🚀; Stenterello; Burlamacco; Rabadan

### K1702_02 – Cita un festival annuale di musica, folk o cultura di strada che si tiene in Italia, Svizzera, Malta o San Marino.
Granice: Solo festival annuali con nome proprio; non singoli concerti, sagre paesane senza nome o eventi una tantum.
Sumnjivo: preklapanje 0.36
Odgovori: Festival di Sanremo; Montreux Jazz Festival; Umbria Jazz; Notte della Taranta; Lucerne Festival; Festival dei Due Mondi; Ravenna Festival; Festa della Musica; Zürich Street Parade 🚀; Festival di Castrocaro; Gstaad Menuhin Festival; Estival Jazz Lugano; Taormina Arte; Festa de Noantri 🚀

### K1703_01 – Name un animale giovane che si vede in primavera in campagna o in natura.
Granice: Cuccioli o piccoli di animali da fattoria o selvatici, di solito nati in primavera. Non animali adulti, non insetti, non uccelli adulti.
Odgovori: Pulcino; Agnello; Maialino; Vitellino; Capretto; Puledro; Anatroccolo; Cerbiatto; Leprotto; Cinghialino; Cucciolo d'orso; Gattino; Volpacchiotto; Lupacchiotto; Camoscino 🚀; Rondinotto 🚀

### K1703_02 – Name un dolce o un prodotto da forno tipico della Pasqua.
Granice: Dolci e prodotti da forno fatti o mangiati soprattutto a Pasqua nell'area. Non piatti salati, non dolci comuni tutto l'anno, non il panettone.
Sumnjivo: malo odgovora (9)
Odgovori: Colomba pasquale; Uovo di cioccolato; Pastiera napoletana; Coniglietto di cioccolato; Agnellino di pasta di mandorla 🚀; Pizza di Pasqua; Figolla 🚀; Cuddura; Crescia di Pasqua

### K1704_01 – Name un tipo di attività o istituzione che nei giorni festivi resta chiuso.
Granice: Conta solo il tipo di esercizio o servizio (es. banche, negozi), non un singolo locale; non contano i servizi che per legge restano aperti, come ospedali o farmacie di turno.
Odgovori: Banche; Uffici postali; Uffici pubblici; Scuole; Supermercati; Negozi; Biblioteche; Uffici governativi; Tribunali 🚀; Fabbriche 🚀; Mercati rionali; Notai; Borsa valori

### K1705_01 – Name un proposito che molte persone si prefiggono per l'anno nuovo.
Granice: Obiettivi o promesse personali per l'anno che inizia (non tradizioni, cibi o riti di Capodanno); vale ogni proposito comune, anche se non è tipico di un solo paese.
Odgovori: Dimagrire; Fare più sport; Smettere di fumare; Risparmiare denaro; Imparare una lingua; Mangiare più sano; Bere meno alcol; Viaggiare di più; Leggere più libri; Trovare un lavoro migliore; Passare più tempo con la famiglia; Dormire meglio; Ridurre il tempo sui social; Meno stress; Cambiare casa; Meditare; Fare ordine in casa 🚀; Non fare più promesse di Capodanno 🚀

### K1706_01 – Name una pianta coltivata in questa regione nei campi o nei frutteti, il cui raccolto avviene in estate o in autunno.
Granice: Conta la pianta coltivata per cibo o foraggio, anche come materia prima. Non contano piatti pronti, prodotti trasformati come vino, olio o pane, né piante selvatiche.
Odgovori: Grano; Mais; Uva; Pomodoro; Patata; Mela; Olivo; Riso; Girasole; Orzo; Fagiolo; Zucca; Castagna; Nocciola; Pesca; Fico; Peperone; Melanzana; Zucchina; Cocomero; Melone; Pera; Noce; Prugna; Ciliegia; Barbabietola da zucchero; Soia; Segale; Avena; Cipolla; Carota; Cavolo; Cece; Lenticchia; Albicocca; Kiwi; Zafferano 🚀; Pistacchio 🚀; Sorgo; Erba medica; Lupino

### K1801_01 – Nomina squadre di calcio famose per la maglia rossa.
Granice: Club di qualsiasi paese che giocano con la maglia da gara principale rossa; non contano le maglie da trasferta o i colori secondari.
Odgovori: Liverpool FC; Manchester United; Bayern Monaco; Arsenal; AS Roma; SL Benfica; Bayer Leverkusen; Olympiacos; Spartak Mosca; Olympique Lione; Red Bull Salisburgo; Nottingham Forest 🚀; Standard Liegi 🚀

### K1801_02 – Nomina squadre di calcio famose per la maglia a strisce.
Granice: Club di qualsiasi paese la cui maglia da gara principale è a strisce verticali o orizzontali; non contano le maglie da trasferta o le varianti occasionali.
Sumnjivo: preklapanje 0.46
Odgovori: Juventus; Inter; AC Milan; Atalanta; Bologna; Genoa; Sampdoria; Cagliari; Newcastle United; Ajax; Athletic Bilbao; Celtic 🚀; Stoke City 🚀

### K1802_01 – Name una coppa o un campionato di calcio con nome proprio, per club o per nazionali.
Granice: Competizioni ufficiali con nome proprio (anche europee o mondiali); non contano singole partite, trofei senza torneo né nomi di squadre.
Odgovori: Serie A; Serie B; Serie C; Serie D; Coppa Italia; Supercoppa italiana; Super League; Challenge League; Coppa Svizzera; Premier League maltese; FA Trophy; Coppa Titano 🚀; Campionato sammarinese; Champions League; Europa League; Conference League; Campionato europeo; Coppa del mondo; Coppa del mondo per club; Campionato Primavera; Mitropa Cup 🚀; Intertoto Cup

### K1803_01 – Nomina un oggetto che i tifosi indossano, tengono in mano o portano allo stadio per la partita.
Granice: Oggetti da tifo e da tifosi, portati o usati durante la partita; non cibi, biglietti o parti dello stadio.
Sumnjivo: malo odgovora (9)
Odgovori: Sciarpa; Bandiera; Maglia; Striscione; Tamburo; Megafono; Cappello; Vuvuzela 🚀; Fumogeno 🚀

### K1803_02 – Nomina un cibo o una bevanda che i tifosi mangiano o bevono durante una partita di calcio allo stadio.
Granice: Cibi e bevande consumati dai tifosi allo stadio durante la partita, acquistati lì o portati; non pasti al ristorante.
Sumnjivo: preklapanje 0.46
Odgovori: Panino con la salsiccia; Birra; Patatine fritte; Popcorn; Arachidi; Pizza; Hot dog; Coca-Cola; Caffè; Piadina; Panino con la porchetta; Cervelat 🚀; Pastizzi 🚀

### K1804_01 – Name un portiere che ha giocato almeno una partita con la nazionale di calcio di Italia, Svizzera, Malta o San Marino.
Granice: Solo portieri con almeno una presenza in nazionale maggiore di uno di questi quattro paesi; non contano portieri solo di club, nazionali giovanili o altri sport.
Odgovori: Gianluigi Buffon; Dino Zoff 🚀; Diego Benaglio; Yann Sommer; Gianluca Pagliuca; Walter Zenga; Gianluigi Donnarumma; Francesco Toldo 🚀; Angelo Peruzzi; Enrico Albertosi; Marco Pascolo; Pascal Zuberbühler; Salvatore Sirigu; Marco Amelia; Federico Marchetti

### K1805_01 – Nomina un allenatore di calcio di club o di nazionale
Granice: Allenatori reali, anche commissari tecnici; non giocatori e non dirigenti.
Odgovori: Giovanni Trapattoni; Arrigo Sacchi; Marcello Lippi; Carlo Ancelotti; Fabio Capello; Enzo Bearzot; Vittorio Pozzo; Massimiliano Allegri; Antonio Conte; Luciano Spalletti; Roberto Mancini; Ottmar Hitzfeld 🚀; Vujadin Boškov 🚀; Köbi Kuhn; Roy Hodgson

### K1806_01 – Name una finta o un tocco di palla con cui un giocatore supera l'avversario o tira/passa (solo tecniche individuali col pallone, non regole, schemi di squadra o calci piazzati)
Granice: Esclusi: regole, schemi tattici e calci piazzati; solo tecniche individuali col pallone
Odgovori: Elastico; Doppio passo; Tunnel 🚀; Rabona 🚀; Rovesciata; Bicicletta; Pallonetto; Cucchiaio; Colpo di tacco; Sombrero; Cruyff; Trivela; Ruleta; Sforbiciata; Controllo di suola

### K1902_02 – Nomina un'attività invernale non sportiva che si fa sulla neve o con il freddo.
Granice: Attività per divertimento o gioco sulla neve o nel gelo; non sport (no sci, pattinaggio, hockey); niente cibi, bevande o mercatini.
Sumnjivo: malo odgovora (8)
Odgovori: Slittino; Pupazzo di neve; Battaglia di palle di neve; Fare angeli nella neve 🚀; Pesca sul ghiaccio 🚀; Costruire un igloo; Snow tubing; Scultura di ghiaccio
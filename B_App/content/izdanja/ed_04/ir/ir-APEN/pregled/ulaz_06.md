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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1305_01 – Cita una supermodella o un'icona di stile conosciuta in tutto il mondo.
Granice: Persone famose come modelle o per il loro stile personale; non stilisti, non marchi e non personaggi di una sola nazione.
Odgovori: Naomi Campbell; Kate Moss; Cindy Crawford; Claudia Schiffer; Linda Evangelista; Christy Turlington; Heidi Klum; Gisele Bündchen; Bella Hadid; Gigi Hadid; Monica Bellucci; Carla Bruni; Isabella Rossellini; Jerry Hall 🚀; Twiggy; Iman; Audrey Hepburn; Grace Kelly; Brigitte Bardot; Veruschka 🚀; Ines de la Fressange; Elle Macpherson; Adriana Lima

### K1306_01 – Cita una serie televisiva o un cartone animato per bambini, di qualsiasi epoca.
Granice: Titoli di serie o cartoni animati pensati per un pubblico infantile, anche anime o serie straniere trasmesse in Italia, Svizzera o Malta; no film, no programmi per adulti, no singoli episodi.
Odgovori: Heidi; I Puffi; Sesamo apriti; Dragon Ball; Sailor Moon; Pippi Calzelunghe; Remì; UFO Robot Goldrake; Calimero 🚀; Pimpa 🚀; Le avventure di Pinocchio; Ulisse 31; Winx Club; Doraemon; Kiss Me Licia; Mila e Shiro; Gigi la trottola; Gli Orsetti del cuore

### K1401_01 – Name una cantante solista donna famosa in uno dei paesi della regione.
Granice: Solo cantanti femminili che lavorano da solista; non contano gruppi né cantanti uomini. Vale qualsiasi paese della regione.
Sumnjivo: preklapanje 0.41
Odgovori: Laura Pausini; Mina; Giorgia; Elisa; Ornella Vanoni; Gianna Nannini; Patty Pravo; Raffaella Carrà; Malika Ayane; Annalisa; Irene Grandi; Carmen Consoli; Sophie Hunger 🚀; Ira Losco; Chiara; Valentina Monetta 🚀; Milva

### K1402_01 – Cita uno strumentista famoso in tutto il mondo (violinista, pianista, chitarrista o altro strumentista) nato in Italia o in Svizzera.
Granice: Conta solo chi suona come esecutore; non conta chi è solo compositore, direttore d'orchestra o cantante. Non contano i gruppi.
Odgovori: Niccolò Paganini; Maurizio Pollini; Paolo Fresu; Ludovico Einaudi; Arturo Benedetti Michelangeli; Uto Ughi; Salvatore Accardo; Stefano Bollani; Enrico Rava; Giovanni Allevi; Mario Brunello; Irène Schweizer 🚀; Maurice Steger 🚀; Giovanni Sollima; Thomas Demenga

### K1403_01 – Cita uno stile di ballo (da sala, popolare, da discoteca o da palcoscenico) noto in più paesi della regione.
Granice: Vale un ballo con nome proprio (stile o danza) noto in più paesi della regione. Non valgono termini generici come "ballo liscio", "ballo di gruppo" o "danza popolare".
Odgovori: Valzer; Tango; Polka; Mazurka; Tarantella; Foxtrot; Charleston; Swing; Rumba; Salsa; Samba; Cha-cha-cha; Mambo; Bachata; Balletto; Can-can; Twist; Flamenco; Quadriglia; Minuetto; Bolero; Break dance; Hip hop; Ländler 🚀; Furlana 🚀; Saltarello; Pizzica; Rock'n'roll; Galop; Gavotta

### K1404_01 – Cita un oggetto che si porta con sé a un festival all'aperto (campeggio, abbigliamento o accessori).
Granice: Conta solo oggetti che chi partecipa porta con sé, come attrezzatura da campeggio, vestiti e accessori; non contano cibo, bevande, biglietti, documenti e nomi di marche.
Odgovori: Tenda; Sacco a pelo; Materassino; Torcia; Poncho; Stivali di gomma; Crema solare; Cappello; Occhiali da sole; Borraccia; Zaino; Power bank; Tappi per le orecchie; Ombrello; Sedia pieghevole; Fornello da campo; Coltellino multiuso; Bandana; Repellente per insetti; Carta igienica 🚀; Nastro adesivo 🚀; Sacco per i rifiuti; Telo in microfibra; Scarpe da trekking; Pile; Salviettine umidificate

### K1405_01 – Cita un cantante d'opera famoso.
Granice: Solo cantanti di musica lirica (tenori, baritoni, bassi, soprani, mezzosoprani) di qualsiasi epoca e nazionalità; non cantanti pop o leggeri, né direttori d'orchestra.
Odgovori: Luciano Pavarotti; Enrico Caruso; Maria Callas; Plácido Domingo; Andrea Bocelli; Cecilia Bartoli; Mirella Freni; Renata Tebaldi; Beniamino Gigli; Mario Del Monaco; Franco Corelli; Joan Sutherland; Montserrat Caballé; Renée Fleming; Anna Netrebko; Jonas Kaufmann; Juan Diego Flórez; Katia Ricciarelli; Angela Gheorghiu; Leo Nucci; Ruggero Raimondi; Tito Gobbi; Carlo Bergonzi; Ettore Bastianini; Giacomo Lauri-Volpi; Adelina Patti; Nellie Melba 🚀; Fëdor Chaliapin; Francesco Tamagno; Rolando Villazón; Joseph Calleja 🚀; Mariella Devia; Cecilia Gasdia

### K1406_01 – Name musicisti famosi che sono morti giovani, tra i 20 e i 39 anni.
Granice: Conta solo chi è morto a 20–39 anni; non contano i musicisti morti più anziani, né i gruppi, né chi è morto in età infantile.
Odgovori: Jimi Hendrix; Janis Joplin; Jim Morrison; Kurt Cobain; Amy Winehouse; Wolfgang Amadeus Mozart; Tupac Shakur; Bob Marley; Buddy Holly; Sid Vicious; Brian Jones; Ian Curtis; Jeff Buckley; Franz Schubert; Notorious B.I.G.; Avicii; Vincenzo Bellini 🚀; Giovanni Battista Pergolesi 🚀

### K1501_01 – Cita un pittore famoso studiato durante le lezioni di arte.
Granice: Pittori di qualsiasi epoca e nazionalità; non scultori né architetti (opere pittoriche contano anche se l'autore è noto per altro)
Odgovori: Leonardo da Vinci; Michelangelo; Raffaello; Tiziano; Caravaggio; Botticelli; Giotto; Giovanni Bellini; Tintoretto; Paolo Veronese; Canaletto; Morandi; Modigliani; Piero della Francesca; Masaccio; Andrea Mantegna; Giuseppe Arcimboldo 🚀; Van Gogh; Monet; Renoir; Cézanne; Gauguin; Matisse; Picasso; Dalí; Chagall; Magritte; Mondrian; Kandinsky; Klee; Ferdinand Hodler 🚀; Giovanni Segantini; Klimt; Munch; Rembrandt; Vermeer; Rubens; Bruegel; Dürer; Goya; Velázquez; El Greco; Bosch; Frida Kahlo; Edward Hopper; Warhol; Pollock; Rothko

### K1502_01 – Name un materiale o uno strumento usato nell'ora di arte a scuola.
Granice: Conta ciò che si usa per disegnare, dipingere o plasmare in classe; non contano opere d'arte né oggetti che di solito stanno nell'astuccio.
Odgovori: Tempera; Acquerelli; Pennelli; Plastilina; Cartoncino; Carta crespa; Pastelli a cera; Argilla; Gessetti; Tavolozza; Spugna; Carboncino 🚀; Gomma pane 🚀

### K1502_02 – Name un oggetto, diverso da penne, matite, quaderni, libri e astucci, che si porta ogni giorno nello zaino per la scuola.
Granice: Conta ciò che si porta nello zaino per uso quotidiano a scuola; non contano penne, matite, quaderni, libri né astucci.
Odgovori: Merendina; Panino; Borraccia; Cellulare; Fazzoletti; Ombrello; Chiavi; Portafoglio; Cuffie; Mela; Pettine; Pupazzetto portachiavi 🚀; Yo-yo 🚀

### K1503_01 – Name un gioco da tavolo che si gioca su una scacchiera o un tabellone.
Granice: Giochi da tavolo con scacchiera o tabellone; non giochi di carte e non videogiochi.
Odgovori: Scacchi; Dama; Monopoli; Gioco dell'oca; Risiko; Cluedo; Scarabeo; Ludo; Forza 4; Battaglia navale; Tris; Trivial Pursuit; Backgammon; Go; Stratego; Filetto 🚀; Pachisi 🚀

### K1503_02 – Name un videogioco, un personaggio di videogioco o una console che i bambini hanno giocato.
Granice: Titoli, personaggi o console di videogiochi molto noti; non giochi da tavolo o di carte.
Odgovori: Super Mario; Tetris; Pac-Man; Sonic; Pokémon; Game Boy; PlayStation; Minecraft; Donkey Kong; The Legend of Zelda; Space Invaders; Nintendo 64; Sega Mega Drive; Super Nintendo; Nintendo NES; Nintendo Wii; Xbox; Tomb Raider; Street Fighter; Crash Bandicoot; Final Fantasy; Atari 2600; Commodore 64; Pong 🚀; Lemmings 🚀

### K1504_01 – Cita una bambola, una figura o un personaggio di giocattolo che i bambini di questa regione hanno posseduto, reale o di fantasia.
Granice: Bambole, action figure, pupazzi e personaggi di giocattolo, anche tratti da fumetti, cartoni o film. Non contano animali di peluche generici, giochi da tavolo e videogiochi.
Odgovori: Barbie; Cicciobello; Action Man; Pinocchio; Topolino; Playmobil; Lego minifigure; Pikachu; Puffi; Gormiti; Hello Kitty; Tartarughe Ninja; Transformers; Peppa Pig; Ken; Pulcinella 🚀; Sylvanian Families 🚀

### K1505_01 – Name uno snack salato che si mangia durante la ricreazione a scuola, come spuntino durante la pausa.
Granice: Snack salati da sgranocchiare o mangiare con le mani, confezionati o da forno, durante la pausa a scuola; non panini, non dolci.
Odgovori: Patatine; Grissini; Cracker; Pop corn salati; Taralli; Pizzetta; Noccioline salate; Salatini; Pastizzi; Gallette di riso; Pretzel; Rustici; Bastoncini al formaggio; Ceci tostati 🚀; Pane carasau 🚀

### K1506_02 – Name una figurina o una carta da collezione con cui i bambini facevano scambi, venduta in almeno due paesi della regione.
Granice: Figurine o carte collezionabili con cui i bambini si scambiavano i doppioni. Non contano carte da gioco per adulti o videogiochi.
Sumnjivo: malo odgovora (6)
Odgovori: Figurine Panini; Carte Pokémon; Yu-Gi-Oh! carte; Topps Match Attax; Top Trumps 🚀; Tazos 🚀

### K1601_01 – Nomina i produttori di smartphone (marche di telefoni) venduti in Italia, Svizzera, Malta, San Marino o Città del Vaticano, attuali o passati.
Granice: Non contano i modelli (es. iPhone), né i sistemi operativi (es. Android), né i singoli prodotti.
Sumnjivo: preklapanje 0.33
Odgovori: Apple; Samsung; Nokia; Xiaomi; Huawei; Google; Sony; Motorola; LG; Oppo; OnePlus; Vivo; Asus; BlackBerry; Lenovo; Honor; Realme; HTC; Alcatel; Wiko; Nothing; ZTE; Microsoft; Palm 🚀; Tecno; Infinix; Meizu; Fairphone 🚀; Gigaset; Siemens

### K1603_01 – Cita il titolo di un videogioco.
Granice: Vale ogni epoca e ogni piattaforma (console, PC, cellulare). Non contano nomi di personaggi, console o case produttrici.
Sumnjivo: preklapanje 0.42
Odgovori: Tetris; Super Mario Bros.; Pac-Man; Minecraft; FIFA; Fortnite; Call of Duty; Candy Crush Saga; Angry Birds; Space Invaders; Pong; Mario Kart; The Legend of Zelda; Final Fantasy; Grand Theft Auto; Pokémon; Tomb Raider; Doom; Assassin's Creed; The Sims; Among Us; Rocket League; Lemmings 🚀; Untitled Goose Game 🚀

### K1603_02 – Cita un gioco da tavolo o di carte.
Granice: Solo giochi da tavolo o di carte, tradizionali o moderni. Non contano videogiochi, sport, giocattoli, marche o singole regole.
Sumnjivo: preklapanje 0.47
Odgovori: Scopa; Briscola; Tressette; Scacchi; Dama; Monopoly; Risiko; Cluedo; Scarabeo; Trivial Pursuit; Uno; Tombola; Gioco dell'oca; Ramino; Sette e mezzo; Backgammon; Jass 🚀; Mercante in Fiera 🚀

### K1604_01 – Cita un programma per computer che quasi tutti in Italia, Svizzera, Malta, San Marino o Vaticano hanno già usato.
Granice: Solo nomi di programmi o applicazioni per computer (anche usati nel browser); non sistemi operativi, non marche di computer, non siti web in generale.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Google Chrome; Mozilla Firefox; Microsoft Edge; Internet Explorer; Microsoft Outlook; Adobe Reader; Blocco note; Calcolatrice; Paint; Skype; Zoom; Microsoft Teams; Solitario 🚀; Campo minato 🚀; VLC media player; Windows Media Player; WinRAR; Adobe Photoshop; Google Earth; Dropbox; Spotify; Safari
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2205_02 – Nomina un vento o una tempesta con nome proprio che si conosce in Italia, Malta o Svizzera.
Granice: Venti regionali con nome proprio o tempeste famose con nome proprio. Non contano nomi di venti di altre regioni del mondo né nomi generici come "vento forte".
Odgovori: Scirocco; Bora; Maestrale; Tramontana; Libeccio; Ponente; Levante; Grecale; Ostro; Garbino 🚀; Föhn 🚀; Bise; Vaia; Lothar

### K2206_01 – Name una figura geometrica piana che si trova su oggetti di uso quotidiano.
Granice: Solo figure piane (2D), non solidi come cubo, sfera o cilindro; conta la forma, non il nome dell'oggetto.
Sumnjivo: preklapanje 0.33
Odgovori: Cerchio; Quadrato; Rettangolo; Triangolo; Esagono; Ottagono; Rombo; Croce; Stella; Trapezio; Ovale; Semicerchio; Pentagono; Mezzaluna 🚀; Cuore 🚀

### K2301_01 – Name un partito politico che esiste o è esistito in Svizzera, Italia, Malta o San Marino.
Granice: Vale ogni partito politico nazionale di questi Paesi, attuale o storico, e anche partiti regionali come la Lega dei Ticinesi; non contano movimenti senza forma di partito, coalizioni né partiti di altri Paesi.
Odgovori: Partito Democratico; Movimento 5 Stelle; Forza Italia; Lega; Fratelli d'Italia; Democrazia Cristiana; Partito Comunista Italiano; Partito Socialista Italiano; Movimento Sociale Italiano; Alleanza Nazionale; Rifondazione Comunista; Italia Viva; Italia dei Valori; Partito Repubblicano Italiano; Partito Liberale Italiano; Partito Socialista Democratico Italiano; Partito Radicale; Più Europa; Azione; Partito d'Azione; Margherita; Partito Popolare Italiano; Partito dell'Amore 🚀; Svizzerische Volkspartei; Sozialdemokratische Partei der Schweiz; FDP.Die Liberalen; Die Mitte; Grüne Schweiz; Grünliberale Partei; Lega dei Ticinesi 🚀; Partit Laburista; Partit Nazzjonalista; Alternattiva Demokratika; Partito Democratico Cristiano Sammarinese; Partito Socialista Sammarinese

### K2302_01 – Name un'arma o una protezione del corpo usata in passato (fino circa al 1900) in Italia, Svizzera, Malta, San Marino o Vaticano; non contano armi o armature moderne né termini generici come "arma" o "armatura"
Granice: 
Odgovori: Spada; Lancia; Arco; Balestra; Alabarda; Picca; Elmo; Scudo; Pavese 🚀; Cotta di maglia; Armatura a piastre; Brigantina; Pugnale; Stiletto; Rapiera; Archibugio; Mazza ferrata; Gladio; Falcione 🚀; Bombarda

### K2303_01 – Cita un mestiere svolto come dipendente dello Stato, di una regione o di un comune.
Granice: Conta solo il mestiere (la professione), non il nome di un ministero o di un ufficio. Non contano i lavori in aziende private, le cariche elettive come sindaco o deputato e i ruoli dei dipendenti di imprese statali di tipo commerciale.
Odgovori: Insegnante; Medico; Infermiere; Carabiniere; Vigile del fuoco; Poliziotto; Vigile urbano; Finanziere; Militare; Giudice; Professore universitario; Netturbino; Bibliotecario; Assistente sociale; Doganiere; Ostetrica; Ricercatore universitario; Cantoniere 🚀; Bidello 🚀; Cancelliere; Guardia forestale; Guardia di frontiera; Segretario comunale; Gendarme; Impiegato comunale; Ufficiale giudiziario

### K2304_01 – Name un santo o una figura religiosa storica (fondatore, riformatore, papa o vescovo) venerata in questa regione.
Granice: Solo persone realmente vissute che sono state canonizzate, beatificate o riconosciute come fondatori o riformatori; non santi leggendari, non figure di fantasia e non persone viventi.
Odgovori: San Francesco d'Assisi; Sant'Antonio da Padova; San Benedetto da Norcia; San Giovanni Bosco; Padre Pio; San Pietro; San Paolo; San Carlo Borromeo; San Nicola di Bari; San Giovanni XXIII; San Giovanni Paolo II; Santa Chiara d'Assisi; Santa Caterina da Siena; San Marino; Sant'Ambrogio; Sant'Agostino d'Ippona; San Gregorio Magno; San Filippo Neri; Sant'Ignazio di Loyola; Santa Rita da Cascia; Giovanni Calvino; Huldrych Zwingli; Sant'Ambrogio di Milano; San Gerolamo; San Gallo 🚀; San Publio 🚀; Dun Gorg Preca; Pietro Valdo; Santa Giuseppina Bakhita

### K2305_01 – Nomina un eroe, una divinità o un mostro di un mito antico.
Granice: Personaggi e creature di miti antichi (greci, romani, etruschi, maltesi); non santi, non personaggi biblici, non figure di fiabe moderne.
Odgovori: Ulisse; Enea; Ercole; Perseo; Achille; Medusa; Minotauro; Cerbero; Polifemo; Cariddi 🚀; Icaro; Dedalo; Teseo; Sisifo 🚀; Sfinge; Chimera; Pegaso; Orfeo; Tantalo

### K2305_02 – Nomina un oggetto che gli archeologi trovano spesso negli scavi di antiche civiltà dell'area mediterranea.
Granice: Oggetti mobili di epoca antica (ceramica, monete, attrezzi, gioielli, armi), trovati in scavi in Italia, Malta, Svizzera o San Marino/Vaticano; no edifici, no resti umani, no opere d'arte monumentali.
Odgovori: Anfora; Moneta; Lucerna; Punta di freccia; Ceramica; Fibula; Ascia 🚀; Lama d'ossidiana; Statuetta di Venere; Peso da telaio 🚀

### K2306_01 – Name un giocattolo, un gioco o una moda infantile diffusa dal 1960 in Italia, Svizzera, Malta, San Marino o Città del Vaticano
Granice: Solo giocattoli, giochi da tavolo, videogiochi, collezioni e mode per bambini; non libri, film, cartoni animati o personaggi TV.
Odgovori: Lego; Barbie; Figurine Panini; Monopoli; Cubo di Rubik; Playmobil; Tamagotchi; Game Boy; Trottola; Subbuteo 🚀; Cicciobello 🚀

### K2306_02 – Name un movimento sociale, una riforma di legge o un cambiamento culturale avvenuto dopo il 1945 in Italia, Svizzera, Malta, San Marino o Città del Vaticano
Granice: Solo nomi di movimenti, riforme o svolte culturali con data o periodo; non singole persone, non partiti e non eventi di politica estera.
Odgovori: Sessantotto; Legge sul divorzio; Movimento femminista; Legge 194 sull'aborto; Movimento hippie; Movimento ecologista; Pride; Statuto dei lavoratori; Riforma sanitaria; Movimento pacifista; Fridays for Future; Me Too; Movimento No Global; Marcia Perugia-Assisi 🚀; Diritto di voto femminile in Svizzera 🚀

### K2401_01 – Nomina autori di fantascienza o fantasy
Granice: Autori che scrivono prevalentemente fantascienza o fantasy, di qualsiasi Paese ed epoca; conta anche chi è morto; non conta chi ha scritto solo occasionalmente un libro di genere.
Odgovori: J. R. R. Tolkien; J. K. Rowling; Jules Verne; H. G. Wells; Isaac Asimov; George R. R. Martin; Mary Shelley; Michael Ende; Frank Herbert; Arthur C. Clarke; Ray Bradbury; Douglas Adams; Ursula K. Le Guin; Philip K. Dick; Stanisław Lem; Terry Pratchett; Neil Gaiman; Aldous Huxley; Robert A. Heinlein; Anne McCaffrey; Andrzej Sapkowski; Licia Troisi; Karel Čapek 🚀; William Gibson 🚀

### K2401_02 – Nomina poeti famosi
Granice: Poeti la cui opera principale è la poesia o il poema in versi, di qualsiasi Paese ed epoca; non contano cantautori né drammaturghi puri.
Odgovori: Dante Alighieri; William Shakespeare; Omero; Virgilio; Ovidio; Orazio; Catullo; Saffo 🚀; Francesco Petrarca; Giacomo Leopardi; Ugo Foscolo; Alessandro Manzoni; Giosuè Carducci; Giovanni Pascoli; Giuseppe Ungaretti; Eugenio Montale; Trilussa; Johann Wolfgang von Goethe; Friedrich Schiller; Friedrich Hölderlin; Heinrich Heine; Rainer Maria Rilke; Lord Byron; John Keats; Percy Bysshe Shelley; William Wordsworth; William Blake; Walt Whitman; Emily Dickinson; Edgar Allan Poe; Charles Baudelaire; Arthur Rimbaud; Paul Verlaine; Stéphane Mallarmé; Fernando Pessoa 🚀; Federico García Lorca; Antonio Machado; Pablo Neruda; Aleksandr Puškin; Michail Lermontov; T. S. Eliot; William Butler Yeats; Rumi; Hafez; Omar Khayyam; Rabindranath Tagore; Li Bai; Matsuo Bashō

### K2402_01 – Nomina un soprannome noto di una città o di una regione della zona.
Granice: Solo soprannomi d'uso comune (es. "La Superba"); non nomi ufficiali, non nomi di Stati, province o cantoni.
Odgovori: La Città Eterna; La Superba; La Serenissima; Capitale morale; La Dotta; La Grassa 🚀; Partenope; Fior del Mediterraneo; Isola dei Cavalieri; Città del Giglio; Città del Santo; Cuore verde d'Italia 🚀; Città Umilissima

### K2402_02 – Nomina una varietà dialettale o una lingua di minoranza locale della zona.
Granice: Solo dialetti e lingue regionali o di minoranza (es. "Friulano"); non le lingue ufficiali nazionali come italiano, francese, tedesco, inglese o maltese.
Odgovori: Sardo; Napoletano; Siciliano; Veneto; Friulano; Romancio; Ladino; Romanesco; Genovese; Piemontese; Lombardo; Schwiizerdütsch; Romagnolo; Emiliano; Franco-provenzale; Occitano; Sloveno; Ticinese; Arbëresh 🚀; Walser 🚀; Grico; Cimbro; Mòcheno; Alguerese; Tabarchino

### K2403_01 – Nomina tipi di libri o pubblicazioni (non titoli singoli)
Granice: Conta un genere o tipo di pubblicazione stampata o digitale, come atlante o fumetto; non contano titoli singoli, autori o generi letterari come giallo o fantasy.
Odgovori: Atlante; Libro di cucina; Enciclopedia; Fumetto; Romanzo; Dizionario; Guida turistica; Libro di testo; Diario; Biografia; Rivista; Quotidiano; Catalogo; Antologia; Libro illustrato; Manga; Saggio 🚀; Raccolta di poesie; Libretto d'istruzioni; Messale; Guida telefonica; Bugiardino 🚀

### K2403_02 – Nomina libri che sono diventati film
Granice: Conta solo il titolo del libro come opera letteraria, non il titolo del film; il libro deve essere stato adattato come film noto e l'adattamento deve esistere.
Odgovori: Pinocchio; Il Signore degli Anelli; Dracula; Il nome della rosa; Gomorra; Don Camillo; Il conte di Montecristo; Heidi 🚀; Piccole donne; Cuore; Il Gattopardo; Il Decameron 🚀; Io non ho paura

### K2404_01 – Nomina un tipo di emoji o di emoticon molto diffuso (faccina, gesto, cuore o simbolo)
Granice: Conta solo il nome di un tipo di faccina, gesto o simbolo emoji/emoticon; non app, tastiere, marchi o singole versioni grafiche.
Odgovori: Faccina sorridente; Pollice in su; Cuore; Faccina che piange dalle risate; Occhiolino; Faccina con occhi a cuore; Faccina che piange; Faccina arrabbiata; Pollice in giù; Fuoco; Stella; Bacio; Cacca sorridente 🚀; Faccina con monocolo 🚀

### K2404_02 – Nomina un tasto o un simbolo stampato su una tastiera
Granice: Conta un tasto (anche di funzione) o un segno presente su una tastiera; non i nomi di singole lettere o cifre e non le funzioni dei programmi.
Odgovori: Invio; Maiuscole; Barra spaziatrice; Tabulazione; Chiocciola; Cancelletto; Euro; Canc; Backspace; Blocco maiuscole; Esc; Ctrl; Alt; Tasto Windows; E commerciale; Asterisco; Percento; Dollaro; Barra; Barra rovesciata; Trattino basso; Virgolette; Apostrofo; Punto esclamativo; Punto interrogativo; Sterlina; Alt Gr; Parentesi graffe; Parentesi quadre; Tilde; Accento circonflesso; Pagina su; Pagina giù; Home; Fine; Stamp; Tasto Menu 🚀; Pausa 🚀

### K2405_02 – Nomina una parola internazionale che si capisce quasi ovunque senza doverla tradurre
Granice: Parole uguali o quasi uguali in molte lingue del mondo, come taxi o hotel; non contano parole che esistono solo in italiano
Odgovori: Taxi; Hotel; Pizza; Computer; Sport; Bus; Film; Tram; Caffè; Espresso; Pasta; Bar; Stop 🚀; OK 🚀

### K2406_01 – Nomina una superstizione o un oggetto portafortuna diffuso in Italia, Svizzera, Malta, San Marino o Città del Vaticano.
Granice: Conta solo credenze e oggetti legati alla fortuna o alla sfortuna, come un gesto, un animale, un numero o un amuleto. Non contano riti religiosi, santi, preghiere o proverbi.
Odgovori: Corno; Ferro di cavallo; Quadrifoglio; Malocchio; Mano di Fatima; Gatto nero; Venerdì 17; Numero 17 🚀; Specchio rotto; Sale rovesciato; Ombrello aperto in casa; Passare sotto una scala; Toccare ferro; Fare le corna; Occhio di Osiride 🚀
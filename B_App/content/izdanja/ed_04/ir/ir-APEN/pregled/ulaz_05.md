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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1101_02 – Name ein Medikament-Markenname für Tabletten oder Creme.
Granice: Nur bekannte Marken von Tabletten oder Cremes, die in mehreren Ländern der Region verkauft werden; keine Wirkstoffe wie Paracetamol oder Ibuprofen und keine lokalen Nischenmarken.
Odgovori: Tachipirina; Aspirina; Brufen; Nurofen; Voltaren; Panadol; Maalox; Gaviscon; Imodium 🚀; Bepanthen; Moment; Vicks VapoRub 🚀

### K1103_01 – Nomina una professione sanitaria non medica, cioè un lavoro nella cura o nell'assistenza alla salute delle persone; non contano le specialità mediche né i medici.
Granice: Solo professioni sanitarie non mediche (anche di assistenza o diagnostica), non le specialità mediche e non i medici.
Odgovori: infermiere; farmacista; dentista; ostetrica; fisioterapista; operatore socio-sanitario; logopedista; psicologo; soccorritore; igienista dentale 🚀; tecnico di radiologia; dietista; tecnico di laboratorio biomedico; podologo 🚀; ortottista; tecnico ortopedico

### K1103_02 – Nomina un medico o uno scienziato della medicina famoso per le sue scoperte o per la sua attività, che ha studiato o lavorato in Italia, Malta, Svizzera, San Marino o Vaticano; non contano infermieri né altre professioni.
Granice: Solo medici o ricercatori medici che hanno studiato o lavorato in Italia, Malta, Svizzera, San Marino o Vaticano; non infermieri, non altre discipline scientifiche.
Odgovori: Andrea Vesalio; Rita Levi-Montalcini; Galeno; Camillo Golgi; Luigi Galvani; Giuseppe Moscati; Maria Montessori 🚀; Theodor Kocher; Girolamo Fracastoro; Marcello Malpighi; Giovanni Battista Morgagni; Gabriele Falloppio; Bartolomeo Eustachio; Giovanni Maria Lancisi; Carlo Forlanini; Themistocles Zammit; Paracelsus 🚀; Antonio Scarpa; Ugo Cerletti

### K1104_01 – Name un'attività con cui ci si rilassa o si riduce lo stress nella regione.
Granice: Attività concrete del tempo libero; no farmaci, no terapie mediche.
Odgovori: Yoga; Meditazione; Passeggiare; Leggere; Ascoltare musica; Massaggio; Sauna; Terme; Giardinaggio; Nuotare; Esercizi di respirazione; Correre; Andare in bicicletta; Siesta; Pesca 🚀; Lavorare a maglia 🚀; Dipingere; Cucinare; Ballare; Bagno caldo; Tai chi

### K1104_02 – Name un alimento considerato sano nella regione.
Granice: Solo cibi naturali; no integratori, no farmaci.
Odgovori: Olio d'oliva; Verdura; Frutta; Mele; Pesce; Legumi; Pomodori; Yogurt; Noci; Avena; Spinaci; Broccoli; Arance; Mandorle; Ceci; Lenticchie; Carciofi; Pane integrale; Castagne; Aglio; Pesce azzurro; Cavolo nero 🚀; Fichi d'India 🚀

### K1105_01 – Cita un'attrezzatura di protezione che si indossa sul corpo durante lo sport.
Granice: Solo protezioni indossate sul corpo contro infortuni durante l'attività sportiva; non palle, racchette né altri attrezzi di gioco.
Odgovori: casco; parastinchi; paradenti; ginocchiere; gomitiere; guanti da portiere; maschera da scherma; conchiglia 🚀; paraschiena 🚀; paraspalle; occhiali protettivi

### K1105_02 – Cita un esercizio di stretching o di allenamento fisico conosciuto con un nome preciso.
Granice: Solo esercizi con un nome riconosciuto (es. squat, plank); non sport interi e non descrizioni generiche come "correre" o "fare stretching".
Odgovori: squat; plank; flessioni; affondi; addominali; trazioni; burpee 🚀; jumping jack; saluto al sole; ponte; mountain climber; gatto-mucca 🚀; cobra

### K1106_01 – Cita un taglio o un'acconciatura di capelli con un nome preciso e riconosciuto, usato in Italia, Svizzera, Malta, San Marino o Vaticano.
Granice: Solo nomi di tagli o acconciature (es. caschetto, codino); non colori, prodotti, tecniche di tintura né nomi di celebrità.
Odgovori: Caschetto; Undercut; Codino; Chignon; Treccia; Frangia; Pixie; Mullet; Taglio a zero; Mohawk; Afro; Dreadlocks; Taglio militare; Fade; Pompadour 🚀; Taglio a scodella 🚀; Treccine africane

### K1201_01 – Nomina un tipo di cappotto o di giacca.
Granice: Solo nomi di tipi di cappotti e giacche (anche da esterno o da lavoro); non marche, non materiali (come pelle o pile), non scarpe, guanti o cappelli.
Odgovori: Piumino; Cappotto; Giubbotto; Giaccone; Impermeabile; Trench; Parka; Piumino smanicato; Gilet; Bomber; Chiodo 🚀; Eskimo; Anorak; Giacca a vento; Softshell; Hardshell; Blazer; Giacca di jeans; Montgomery; Loden; Duffle coat; Pastrano; Spolverino; Caban; Trapper; Giacca sahariana 🚀; Giacca militare; Mackintosh; Giacca da sci; Pelliccia; Redingote

### K1202_01 – Name un capo da mare o da piscina, cioè qualcosa che si indossa o si porta in spiaggia o in piscina.
Granice: Solo capi o oggetti da spiaggia e piscina (indossati o portati con sé); non creme, asciugamani da bagno domestici o ombrelloni fissi.
Odgovori: Costume da bagno; Bikini; Costume intero; Boxer da mare; Slip da mare; Pareo 🚀; Infradito; Occhiali da sole; Cappello di paglia; Cuffia; Occhialini da nuoto; Telo mare; Materassino; Secchiello 🚀; Pinne

### K1202_02 – Name un capo di abbigliamento per la parte superiore del corpo, come maglia, camicia o top.
Granice: Capi per il busto e le braccia (maglie, camicie, top, maglioni, felpe); giacche, cappotti e pantaloni esclusi.
Odgovori: Maglietta; Camicia; Polo; Canottiera; Top; Camicetta; Maglione; Felpa; Camicia hawaiana; Dolcevita 🚀; Body 🚀; Gilet

### K1203_01 – Cita una marca di scarpe, stivali o sneakers che si vende in Italia, a San Marino, in Vaticano, a Malta o nel Canton Ticino.
Granice: Solo il nome del marchio o dell'azienda produttrice. Non contano tipi di calzatura, negozi o catene di vendita.
Odgovori: Nike; adidas; Puma; Geox; Converse; Superga; Diadora; Lotto; Clarks; Bata; Birkenstock; Dr. Martens; Timberland; Tod's; Ferragamo; Hogan; Fila; Vans; Crocs; ECCO; Camper; Reebok; New Balance; ASICS; Kappa; Gucci; Prada; Valentino; Scarpa; La Sportiva; Saucony; Hush Puppies; Bally 🚀; Lowa 🚀; Mephisto

### K1204_02 – Name un motivo o una fantasia tipica di stoffe e vestiti.
Granice: Un disegno che si ripete su tessuti o capi; non un colore da solo, non il tessuto stesso.
Odgovori: Righe; Quadri; Pois; Fiori; Scozzese; Leopardato; Zebrato; Paisley; Pied-de-poule 🚀; Vichy; Arlecchino 🚀; Batik; Tie-dye; Mimetico; Damascato; Cuori; Stelle

### K1205_01 – Name una valigia o una borsa da viaggio.
Granice: Conta solo bagagli e borse per viaggiare (valigie, trolley, zaini, borsoni); non conta la borsa da donna o da mano.
Odgovori: Valigia; Trolley; Zaino; Borsone; Valigia da cabina; Borsa da weekend; Zaino da trekking; Beauty case; Baule 🚀; Necessaire 🚀; Porta abiti

### K1301_01 – Cita il titolo di un film o di una serie TV di spionaggio, con agenti segreti o spie come protagonisti.
Granice: Conta solo il titolo di un film o di una serie TV; i soli nomi dei personaggi (per esempio James Bond o Jason Bourne) non contano, così come libri, fumetti e videogiochi.
Odgovori: Mission: Impossible; Agente 007 – Casino Royale; Skyfall; Spectre; Agente 007 – Dalla Russia con amore; Homeland; Killing Eve 🚀; The Americans; Kingsman – Secret Service; The Bourne Identity; Nikita; Spy Game – Gioco di spie; La talpa; La spia che venne dal freddo; Il prigioniero 🚀; Agente Carter

### K1302_01 – Name un essere magico o fantastico che compare in fiabe o leggende.
Granice: Sono validi solo creature o esseri magici o fantastici (es. streghe, orchi, fate, draghi), non personaggi umani, animali comuni né personaggi concreti di una singola storia.
Odgovori: strega; orco; fata; drago; gigante; nano; gnomo; folletto; lupo mannaro; troll; elfo; sirena; mago; diavolo; ninfa; ondina; basilisco; befana; Krampus 🚀; Tatzelwurm 🚀

### K1303_01 – Cita una sitcom o una serie comica che è andata in onda in Italia, San Marino, Malta o nel Canton Ticino.
Granice: Solo serie comiche con l'umorismo al centro; no drama, no telenovele, no programmi di attualità o telegiornali.
Odgovori: Friends; The Big Bang Theory; I Simpson; How I Met Your Mother; Seinfeld; Frasier; Mr. Bean; Casa Vianello 🚀; Due uomini e mezzo; Cheers; Happy Days; Modern Family; Boris 🚀; Camera Café

### K1303_02 – Cita una soap opera o una telenovela di lunga durata che è stata trasmessa in Italia, San Marino, Malta o nel Canton Ticino.
Granice: Solo serie drammatiche a puntate lunghe, quotidiane o settimanali; non sitcom, non serie a stagione unica e non film.
Sumnjivo: malo odgovora (8)
Odgovori: Beautiful; Dallas; Dynasty; Un posto al sole; Centovetrine 🚀; Sentieri; Santa Barbara 🚀; Incantesimo

### K1304_01 – Name un mostro, un assassino, uno spirito o un altro cattivo di un film horror.
Granice: Solo personaggi o creature di film horror; non attori, non titoli di film e non cattivi di altri generi.
Odgovori: Dracula; Frankenstein; Freddy Krueger; Uomo lupo; Mummia; Nosferatu; Jason Voorhees; Michael Myers; Chucky; Pennywise; Samara 🚀; Sadako; Ghostface; Cenobita; Xenomorfo; Leatherface; Annabelle; Candyman; Pazuzu 🚀; Mostro della laguna nera

### K1304_02 – Name una saga cinematografica composta da almeno tre film.
Granice: Film collegati tra loro (sequel, prequel, stessi personaggi) con almeno tre titoli; non singoli film e non serie TV.
Odgovori: Star Wars; Il Padrino; Il signore degli anelli; Harry Potter; 007; Indiana Jones; Ritorno al futuro; Matrix; Terminator; Jurassic Park; Pirati dei Caraibi; Mission: Impossible; Fast & Furious; Rocky; Die Hard; Toy Story; Shrek; Il Re Leone; Alien 🚀; Scream; Ocean's; Mad Max 🚀
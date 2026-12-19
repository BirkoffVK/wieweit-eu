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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30106_01 – Cita un comune o un quartiere che fa parte dell'area urbana di una città della regione.
Granice: Conta un comune vicino o un quartiere che fa parte dell'agglomerato urbano di una città; non conta la città principale stessa.
Odgovori: Sliema; Birkirkara; St. Julian's; Mosta; Qormi; Gżira; Ħamrun; Msida 🚀; Marsa; Ostia; Pozzuoli; Ercolano; Torre del Greco; Moncalieri; Sesto San Giovanni; Monza; Cinisello Balsamo; Scandicci; Carouge; Lancy; Köniz; Massagno 🚀; Borgo Maggiore

### D30202_01 – Cita un lago che è condiviso da due o più Paesi europei
Granice: Conta un lago attraversato da un confine o bagnato da almeno due Paesi europei; laghi che si trovano interamente in un solo Paese non contano.
Odgovori: Lago di Ginevra; Lago Maggiore; Lago di Costanza; Lago di Lugano; Lago di Neusiedl 🚀; Lago di Scutari 🚀; Lago di Ocrida; Lago di Prespa; Lago Peipus; Lago di Doiran

### D30203_01 – Nomina un'ex capitale di un paese asiatico che oggi non è più capitale.
Granice: Conta solo una città che in passato è stata capitale di uno Stato asiatico attuale e oggi non lo è più; le capitali attuali non contano.
Odgovori: Kyoto; Nanchino; Karachi; Yangon; Almaty; Kolkata; Nara 🚀; Ayutthaya 🚀; Xi'an; Hue; Mandalay

### D30206_01 – Nenna un paese del Medio Oriente che si affaccia sul Mar Mediterraneo.
Granice: Stati sovrani del Medio Oriente con una costa sul Mar Mediterraneo; non contano i paesi senza costa mediterranea come Giordania, Iraq, Iran o Arabia Saudita.
Sumnjivo: malo odgovora (7)
Odgovori: Turchia; Libano; Israele; Siria; Egitto; Palestina 🚀; Cipro 🚀

### D30401_01 – Cita un lago di montagna che si raggiunge a piedi.
Granice: Lago naturale o glaciale in alta quota (circa sopra 1000 m), raggiungibile con un sentiero; non bacini artificiali e non laghi di pianura o costieri.
Sumnjivo: malo odgovora (8)
Odgovori: Lago di Braies; Lago di Carezza 🚀; Lago di Sorapiss; Oeschinensee; Lago di Sils; Lago di Pilato 🚀; Lago Scaffaiolo; Lago Santo Modenese

### D30402_01 – Nomina una vetta alpina più alta di 3000 metri in Svizzera o in Italia.
Granice: Sono valide solo cime con nome proprio che superano i 3000 metri sul livello del mare; non contano passi, valichi, nomi di gruppi montuosi o cime più basse.
Sumnjivo: preklapanje 0.45
Odgovori: Monte Bianco; Cervino; Monte Rosa; Jungfrau; Eiger; Gran Paradiso; Weisshorn; Dom; Finsteraarhorn; Aletschhorn; Piz Bernina 🚀; Ortles; Gran Zebrù; Monte Disgrazia; Adamello; Presanella; Monte Viso 🚀; Grand Combin; Breithorn; Lyskamm; Mönch; Piz Palü; Dent Blanche; Zinalrothorn; Alphubel; Schreckhorn; Wetterhorn; Piz Roseg; Monte Cevedale

### D30605_01 – Cita un tipo di edificio, secondo il suo uso o la sua forma.
Granice: Conta un tipo generico di edificio, per uso o per forma (per esempio casa, chiesa, fabbrica). Non conta un singolo edificio con nome proprio, né una parte di edificio.
Odgovori: Casa; Chiesa; Fabbrica; Scuola; Ospedale; Teatro; Stazione; Municipio; Castello; Torre; Villa; Palazzo; Capanna; Magazzino; Garage; Cappella; Biblioteca; Museo; Negozio; Monastero; Cattedrale; Mulino; Stalla; Serra; Trullo 🚀; Palafitta 🚀; Grattacielo; Albergo; Caserma; Carcere; Faro; Stadio; Chalet; Masseria; Nuraghe; Bunker; Rifugio; Capannone; Ristorante

### D31001_01 – Cita un marchio di autoradio, altoparlanti o amplificatori per auto.
Granice: Conta solo il nome del marchio (anche di un'azienda produttrice di apparecchi audio per auto); non contano nomi di modelli, tipi di prodotto né accessori.
Odgovori: Pioneer; Sony; JVC; Kenwood; Alpine; Blaupunkt; JBL; Bose; Focal; Hertz 🚀; Audison 🚀; Clarion; Panasonic; Kicker; Rockford Fosgate; Harman Kardon; Infinity; Crunch; Pyle; Ground Zero; Mac Audio; Nakamichi; Mosconi; Grundig

### D31002_01 – Cita un modello di automobile sportiva molto noto nei paesi della lega.
Granice: Conta solo un modello di auto sportiva stradale; non valgono marche da sole, auto da corsa né modelli con nome di animale.
Odgovori: Ferrari F40; Ferrari Testarossa; Ferrari 308 GTB; Ferrari 488; Ferrari LaFerrari; Ferrari Enzo; Ferrari Dino; Ferrari 250 GTO; Lamborghini Countach; Lamborghini Diablo; Lamborghini Aventador; Porsche 911; Porsche Boxster; Porsche 918 Spyder; Porsche Taycan; Alfa Romeo Spider; Alfa Romeo 33 Stradale 🚀; Alfa Romeo 8C; Lancia Stratos 🚀; Maserati GranTurismo; Maserati MC20; Fiat 124 Spider; Aston Martin DB5; Aston Martin Vantage; Lotus Elise; Mazda MX-5; Chevrolet Corvette; BMW M3; Audi R8; Nissan GT-R

### D31003_01 – Cita una parte dell'auto che si consuma con l'uso e va sostituita dopo un certo tempo o chilometraggio.
Granice: Parti con durata limitata che si sostituiscono periodicamente o alla rottura; non sono liquidi (olio, carburante, liquido dei freni) e non sono pneumatici.
Odgovori: Pastiglie dei freni; Dischi dei freni; Ganasce dei freni; Tergicristalli; Batteria; Filtro dell'aria; Filtro dell'abitacolo; Filtro dell'olio; Filtro del carburante; Frizione; Ammortizzatori; Lampadine; Marmitta; Cinghia dell'alternatore; Giunto omocinetico 🚀; Silent-block 🚀; Cuscinetti delle ruote

### D31004_01 – Cita un'azienda di noleggio auto o di assistenza stradale che opera in più paesi della regione (Svizzera, Italia, Malta, San Marino, Vaticano). Conta solo il nome dell'azienda o del club, non le marche di auto.
Granice: 
Odgovori: Hertz; Avis; Europcar; Sixt; Budget; Enterprise; ACI; TCS; ACS 🚀; Europ Assistance 🚀

### D31006_01 – Cita un negozio di elettronica o di elettrodomestici conosciuto in Italia, Svizzera, Malta o San Marino.
Granice: Contano catene e marchi di negozi noti di elettronica o elettrodomestici con punti vendita nella regione; non contano singoli negozi di quartiere, marche di prodotti né siti di vendita senza negozio fisico.
Sumnjivo: malo odgovora (8)
Odgovori: MediaWorld; Unieuro; Euronics; Expert; Interdiscount; Fust 🚀; Melectronics 🚀; Digitec

### D31202_01 – Cita un capo di abbigliamento sportivo, cioè un indumento che si indossa per fare sport, allenarsi o andare in palestra.
Granice: Conta ogni indumento indossato per praticare sport o allenamento fisico; non contano scarpe, accessori, costumi da bagno e capi da passeggio o tempo libero.
Odgovori: Tuta; Pantaloncini; Leggings; Felpa; Pantaloni della tuta; Giacca a vento; Canottiera; Maglia da calcio; Tuta da sci; Gonnellina da tennis 🚀; Kimono da judo 🚀; Calzamaglia; Pantaloncini da ciclismo; Reggiseno sportivo; Maglia termica

### D31204_01 – Nomina un marchio di abbigliamento conosciuto in tutta la regione (Italia, Svizzera, Malta, San Marino, Vaticano).
Granice: Conta marchi e case di moda di vestiti e abbigliamento sportivo; non conta negozi generici, tipi di capi, né marchi di sole scarpe, borse o profumi.
Odgovori: Benetton; Gucci; Armani; Prada; Versace; Zara; Diesel; Dolce & Gabbana; Max Mara; Moncler; Stone Island; Fila; Kappa; Valentino; Missoni; Moschino; Fendi; Lacoste; Nike; Adidas; Levi's; H&M; Calzedonia 🚀; Intimissimi; OVS; Ellesse; Sergio Tacchini; Trussardi; Pinko; Liu Jo; Yamamay; Replay; Brunello Cucinelli; Roberto Cavalli; Sisley; Mammut 🚀; Tally Weijl; Akris; Calida

### D31506_01 – Nomina uno sport o un gioco all'aperto che i bambini praticavano durante le vacanze estive (anni '70–2000).
Granice: Conta solo uno sport o un gioco praticato all'aperto da bambini durante le vacanze estive; non contano luoghi di vacanza (mare, campeggio), attività scolastiche né giochi al chiuso.
Odgovori: Calcio; Nuoto; Bicicletta; Pallavolo; Beach volley; Ping pong; Pattinaggio; Nascondino; Pesca; Corsa; Tennis 🚀; Tuffi; Skateboard; Canoa; Surf; Palla prigioniera 🚀; Tiro alla fune

### D31801_01 – Cita squadre di calcio di Svizzera, Italia, Malta o San Marino che hanno giocato in Champions League.
Granice: Conta ogni club di questi quattro Paesi che ha disputato almeno una partita di Champions League, anche nei turni preliminari; non contano Coppa UEFA, Europa League o Coppa delle Coppe.
Sumnjivo: preklapanje 0.44
Odgovori: Juventus; Milan; Inter; Roma; Lazio; Napoli; Atalanta 🚀; Sampdoria; Parma; Basilea; Young Boys; Grasshoppers; Valletta; Floriana; Birkirkara; La Fiorita 🚀

### D31803_01 – Cita una parte fisica o una struttura di uno stadio di calcio.
Granice: Contano solo elementi fissi dello stadio o del campo (per esempio tribune, porte, tabellone); non contano persone, cibi, oggetti portati dai tifosi, né nomi di squadre o città.
Odgovori: tribuna; curva; gradinata 🚀; distinti; anello; porta; traversa; palo; rete; area di rigore; cerchio di centrocampo; bandierina del calcio d'angolo; panchina; spogliatoi; tunnel; sala stampa; tabellone; maxischermo; torre faro; seggiolino; prato; pista d'atletica; recinzione; tornello; biglietteria; fossato 🚀; gabbia

### D31804_01 – Cita una nazionale di calcio che ha giocato almeno una partita in una fase finale dei Mondiali maschili.
Granice: Conta ogni nazionale maschile che ha disputato almeno una partita in una fase finale dei Mondiali, anche una sola volta e anche se oggi non esiste più (es. Unione Sovietica). Non contano squadre di club, Mondiali femminili né semplici qualificazioni.
Sumnjivo: preklapanje 0.40
Odgovori: Brasile; Germania; Italia; Argentina; Francia; Spagna; Inghilterra; Paesi Bassi; Uruguay; Messico; Belgio; Portogallo; Svizzera; Svezia; Stati Uniti; Giappone; Corea del Sud; Croazia; Danimarca; Polonia; Russia; Unione Sovietica; Austria; Cile; Colombia; Camerun; Marocco; Nigeria; Senegal; Ghana; Costa d'Avorio; Egitto; Arabia Saudita; Iran; Australia; Canada; Costa Rica; Ecuador; Perù; Paraguay; Bolivia; Cecoslovacchia; Repubblica Ceca; Ungheria; Romania; Bulgaria; Jugoslavia; Serbia; Serbia e Montenegro; Bosnia ed Erzegovina; Slovenia; Slovacchia; Grecia; Turchia; Norvegia; Scozia; Galles; Irlanda del Nord; Tunisia; Algeria; Honduras; El Salvador; Cuba; Giamaica; Trinidad e Tobago; Panama; Haiti 🚀; Zaire 🚀; Corea del Nord; Cina; Kuwait; Iraq; Qatar; Nuova Zelanda; Togo; Indie Orientali Olandesi

### D31902_01 – Cita un atleta di uno sport invernale sulla neve o sul ghiaccio.
Granice: Conta il nome di un atleta reale che pratica o ha praticato uno sport sulla neve o sul ghiaccio (sci alpino, sci di fondo, biathlon, salto con gli sci, pattinaggio, curling, bob ecc.); non contano squadre, allenatori o atleti di sport non invernali.
Odgovori: Alberto Tomba; Deborah Compagnoni; Federica Brignone; Sofia Goggia; Manuela Di Centa; Giorgio Di Centa; Dorothea Wierer; Arianna Fontana; Carolina Kostner; Lara Gut-Behrami; Marco Odermatt; Dario Cologna; Didier Cuche; Beat Feuz; Michelle Gisin; Vreni Schneider; Stefania Belmondo; Lisa Vittozzi; Simon Ammann 🚀; Amos Mosaner 🚀; Carlo Janka; Erika Hess; Maria Walliser; Christof Innerhofer; Peter Fill; Alex Insam

### D30201_01 – Nomina città della regione che furono punti d'arrivo o grandi porti commerciali delle rotte della Via della Seta verso l'Europa.
Granice: Conta solo le città dei paesi della lega (Italia, Malta, Svizzera, San Marino, Città del Vaticano) che furono capolinea o porti di scambio delle rotte della Via della Seta verso l'Europa; città asiatiche o di altri paesi non contano.
Sumnjivo: kratak popis (4), preklapanje 0.75 sa 03.06.130 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Venezia; Genova; Amalfi 🚀; Ancona 🚀
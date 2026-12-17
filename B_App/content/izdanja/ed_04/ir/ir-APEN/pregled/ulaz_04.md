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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0804_02 – Name un oggetto decorativo che si appende a una parete o si espone in casa
Granice: Solo oggetti puramente decorativi, appesi a una parete o posati in casa; niente mobili, lampade né oggetti d'uso quotidiano.
Sumnjivo: preklapanje 0.31
Odgovori: Quadro; Specchio; Vaso; Orologio a muro; Cornice; Candela; Mensola; Arazzo 🚀; Statuetta; Centrotavola; Stampa; Pannello decorativo; Maschera veneziana 🚀

### K0806_01 – Cita un ingrediente che si usa per fare una torta.
Granice: Solo ingredienti da mettere nell'impasto o nella farcia e nella copertura; non utensili, teglie, forni, piatti già pronti né marche; le spezie non contano.
Odgovori: farina; zucchero; uova; burro; latte; lievito; sale; olio; cacao; cioccolato; miele; mandorle; nocciole; panna; ricotta; mascarpone; yogurt; limone; arancia; uvetta; frutta candita; mele; pere; fragole; frutti di bosco; marmellata; ricotta di pecora; amido di mais; bicarbonato 🚀; zucca 🚀; pinoli; pistacchi; noci; albicocche; ciliegie; pesche

### K0901_01 – Nomina una crema o una salsa da spalmare sul pane, diffusa in almeno due paesi della regione.
Granice: Solo prodotti da spalmare direttamente sul pane (creme, confetture, burro, formaggi spalmabili); non piatti cotti, non pani o prodotti da forno.
Sumnjivo: preklapanje 0.33
Odgovori: Nutella; Burro; Marmellata; Miele; Formaggio spalmabile; Hummus; Patè; Gianduia 🚀; Burro di arachidi; Nocciolata; Lardo; Kunserva 🚀

### K0901_02 – Nomina un piatto preparato con il pane come ingrediente principale, diffuso in almeno due paesi della regione.
Granice: Solo piatti cotti o preparati in cui il pane è l'ingrediente principale; non tipi di pane, non semplice pane con un condimento.
Odgovori: Panzanella; Ribollita; Pappa al pomodoro; Pancotto; Acquacotta 🚀; Canederli; Pan perduto; Bruschetta; Crostini; Ħobż biż-żejt; Ftattat ħobż 🚀; Brotsuppe; Budino di pane

### K0902_01 – Name un piatto in cui l'uovo è l'ingrediente principale.
Granice: Solo piatti in cui l'uovo è l'ingrediente principale. Non contano la pasta all'uovo, i dolci o le torte in cui l'uovo è un ingrediente secondario, né le salse come la maionese.
Sumnjivo: malo odgovora (8)
Odgovori: Frittata; Uova al tegame; Uova strapazzate; Uova sode; Uova alla coque; Uova ripiene; Uova in camicia 🚀; Uova alla benedettina 🚀

### K0903_01 – Cita un piatto legato a una festa o a una ricorrenza, tradizionale in Italia, Malta, Svizzera, San Marino o Vaticano.
Granice: Solo piatti legati a una festività religiosa o civile o a una ricorrenza (Natale, Capodanno, Pasqua, Carnevale, San Giuseppe, Ognissanti ecc.). Non contano piatti di tutti i giorni, ingredienti singoli né prodotti industriali.
Sumnjivo: preklapanje 0.32
Odgovori: Panettone; Pandoro; Colomba pasquale; Pastiera napoletana; Agnello pasquale; Cotechino con lenticchie; Torrone; Baccalà alla vigilia; Capitone 🚀; Chiacchiere; Zeppole di San Giuseppe; Torta pasqualina; Cuccìa; Fave dei morti; Pan co' santi; Figolla; Prinjolata 🚀; Imbuljuta tal-kawkaw; Brunsli

### K0904_01 – Cita un frutto intero fresco che si trova nei supermercati di Italia, Svizzera, Malta e San Marino.
Granice: Frutti interi freschi venduti al supermercato; non succhi, non macedonie, non verdure, non varietà di mela.
Odgovori: Arancia; Banana; Mela; Pera; Limone; Mandarino; Clementina; Kiwi; Fragola; Uva; Pesca; Albicocca; Ciliegia; Prugna; Anguria; Melone; Ananas; Mango; Avocado 🚀; Papaia; Fico; Fico d'India 🚀; Cachi; Melograno; Lampone; Mirtillo; Lime; Pompelmo

### K0905_02 – Cita una marca di acqua minerale o da tavola che si trova in questa regione. Solo nomi di marchi, non tipi di acqua o località.
Granice: 
Odgovori: San Pellegrino; Acqua Panna; San Benedetto; Levissima; Ferrarelle; Sant'Anna; Rocchetta; Recoaro; Fiuggi; Boario; Sangemini 🚀; Henniez; Valser; Rhäzüns 🚀; Passugger; Aproz; Eptinger

### K0906_01 – Nomina un marchio di biscotti o cookie venduto in almeno due paesi della regione.
Granice: Solo nomi di marchi (es. Mulino Bianco), non tipi di biscotto come frollini, digestive o cookie; il marchio deve essere venduto in almeno due paesi della regione.
Sumnjivo: malo odgovora (8)
Odgovori: Oreo; Lotus; McVitie's; Mulino Bianco; Loacker 🚀; Pavesi; Balocco; Bahlsen 🚀

### K1001_01 – Name un accessorio per auto che si monta o si aggiunge dentro l'auto e si compra nei negozi.
Granice: Solo oggetti fisici da montare o aggiungere all'interno dell'auto, venduti nei negozi. Non contano ricambi del motore, comandi dell'abitacolo né servizi o abbonamenti.
Odgovori: Tappetini; Navigatore GPS; Copri-sedili; Tendina parasole; Supporto per smartphone; Caricatore da auto; Profumatore per auto; Seggiolino per bambini; Coprivolante; Cuscino lombare; Telecamera di bordo; Portabicchieri; Specchietto per bambini; Frigorifero portatile 🚀; Rete divisoria per cani 🚀

### K1001_02 – Name un oggetto fisico che si tiene di solito nel vano portaoggetti davanti al passeggero.
Granice: Solo oggetti fisici tenuti comunemente nel vano portaoggetti del cruscotto. Non contano documenti né i loro dati legali, né oggetti che stanno di norma nel bagagliaio.
Odgovori: Occhiali da sole; Fazzoletti di carta; Caricabatterie; Carta stradale; Caramelle; Occhiali da vista; Accendino; Pacchetto di sigarette; Gomma da masticare; Torcia; Guanti; Monete per il parcheggio; Salviettine umidificate; Penna; Cerotti; Crema per le mani; Ombrellino pieghevole; Coltellino multiuso 🚀; Giocattolo per bambini 🚀

### K1002_02 – Name un modello di auto piccola da città o compatta, molto diffuso nei paesi della lega.
Granice: Nome del modello con la marca (non solo la marca). Ogni modello conta una volta. Modelli con nome di animale non contano.
Odgovori: Fiat 500; Fiat Punto; Fiat Uno; Fiat Seicento; Autobianchi A112 🚀; Smart ForTwo; Renault Twingo; Renault Clio; Renault 5; Toyota Aygo; Toyota Yaris; Volkswagen Polo; Ford Ka; Ford Fiesta; Opel Corsa; Peugeot 208; Citroën C1; Hyundai i10; Hyundai i20; Kia Picanto; Dacia Sandero; SEAT Ibiza; Škoda Fabia; Lancia Ypsilon; Suzuki Alto 🚀; MINI Cooper; Honda Jazz

### K1003_01 – Nomina un componente del motore che i conducenti conoscono per nome.
Granice: Solo parti dentro il motore o montate direttamente su di esso; non carrozzeria, non cambio, non freni, non tubi di scarico o marmitte.
Odgovori: Pistone; Candela; Valvola; Turbo; Albero motore; Biella; Carburatore; Alternatore; Filtro dell'olio; Iniettore; Testata; Cinghia di distribuzione; Termostato; Bobina; Pompa dell'acqua; Volano; Motorino di avviamento; Coppa dell'olio 🚀; Bilanciere 🚀; Collettore di aspirazione; Collettore di scarico

### K1003_02 – Nomina una marca di olio motore o di carburante venduta nei distributori di benzina.
Granice: Solo marche di olio motore o di carburante venduti alle pompe di benzina; non case automobilistiche, non marche di pneumatici.
Odgovori: Eni; Shell; Esso; Castrol; Mobil; Q8; IP; TotalEnergies; Tamoil; Agip; Erg; Api; Valvoline; Avia; Liqui Moly 🚀; Migrol 🚀; Pennzoil; Fuchs; Elf

### K1004_01 – Nomina un attrezzo che si trova di solito in un garage o in un'officina domestica.
Granice: Solo attrezzi a mano o elettrici; non contano pezzi di ricambio o componenti per auto, né materiali come vernice, colla o viti.
Odgovori: martello; cacciavite; trapano; chiave inglese; pinza; seghetto; sega; metro a nastro; livella; flessibile; avvitatore; lima; compressore; morsa 🚀; tenaglia; pialla; scalpello; chiave a brugola; squadra; levigatrice; filo a piombo 🚀

### K1004_02 – Nomina un oggetto che si tiene di solito nel bagagliaio dell'auto.
Granice: Oggetti di uso quotidiano o da viaggio; non contano attrezzi per guasti o forature (triangolo, cric, ruota di scorta, kit di emergenza) né oggetti fissi come il tappetino di serie.
Odgovori: valigia; passeggino; borsa della spesa; bottiglie d'acqua; ombrello; borsone; zaino; coperta 🚀; ombrellone; racchette da tennis; giacca; scatole di cartone; giochi per bambini; pallone; mazze da golf; sedia da campeggio 🚀; pinne e maschera; sacchi della spazzatura

### K1005_01 – Nomina un apparecchio che in casa si ricarica o funziona tramite USB.
Granice: Conta ogni dispositivo che si ricarica o si alimenta tramite una porta USB, anche con un caricabatterie USB. Non contano cavi, adattatori e caricabatterie in sé.
Odgovori: Smartphone; Tablet; Auricolari wireless; Power bank; Smartwatch; Altoparlante bluetooth; E-reader; Mouse wireless; Fotocamera digitale; Action cam; Fitness tracker; Spazzolino elettrico; Rasoio elettrico; Torcia LED; Lampada da scrivania USB; Ventilatore USB; Radio portatile; Navigatore portatile; Scaldamani USB 🚀; Tazza riscaldante USB 🚀

### K1005_02 – Nomina un apparecchio che in casa si collega a una presa di corrente.
Granice: Conta gli apparecchi elettrici alimentati dalla rete di casa, anche tramite un alimentatore. Non contano le prese, le spine, le prolunghe e gli apparecchi a batteria.
Sumnjivo: preklapanje 0.40
Odgovori: Frigorifero; Lavatrice; Lavastoviglie; Forno elettrico; Forno a microonde; Bollitore elettrico; Tostapane; Asciugacapelli; Ferro da stiro; Aspirapolvere; Televisore; Computer; Lampada da tavolo; Macchina per il caffè elettrica; Frullatore; Frullatore a immersione; Robot da cucina; Asciugatrice; Ventilatore; Condizionatore; Radiatore elettrico; Congelatore; Cappa aspirante; Piano a induzione; Scaldabagno elettrico; Stampante; Router Wi-Fi; Console da gioco; Piastra per capelli; Friggitrice ad aria; Deumidificatore; Purificatore d'aria; Termoventilatore; Macchina per il pane; Griglia elettrica; Scaldasalviette; Impianto stereo; Scaldabiberon 🚀; Gelatiera 🚀

### K1006_01 – Cita un apparecchio elettronico che si trova di solito in un soggiorno.
Granice: Conta un apparecchio elettronico tipico del soggiorno (TV, audio, gioco, streaming); non contano lampade, mobili, elettrodomestici da cucina né apparecchi per la cura personale.
Sumnjivo: malo odgovora (9)
Odgovori: Televisore; Console per videogiochi; Casse acustiche; Impianto stereo; Lettore DVD; Soundbar; Decoder; Giradischi 🚀; Videoregistratore 🚀

### K1101_01 – Name eine verbreitete Krankheit.
Granice: Häufige Krankheiten, die fast jeder kennt, auch als Infektion oder Dauerleiden; keine seltenen Erkrankungen und keine bloßen Symptome wie Kopfschmerz oder Fieber.
Odgovori: influenza; raffreddore; Covid-19; cancro; diabete; infarto; asma; polmonite; bronchite; otite; cistite; gastroenterite; morbillo; varicella; orecchioni; emicrania; allergia; carie; ipertensione; ictus; depressione; artrosi; osteoporosi; epatite; herpes; congiuntivite; calcoli renali; afte 🚀; verruche 🚀
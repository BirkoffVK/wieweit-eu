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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0604_01 – Nomina un ferramento di porte o finestre (cerniera, serratura, maniglia e simili).
Granice: Solo pezzi di ferramenta di porte e finestre; non porte o finestre intere, non vetri e non mobili.
Odgovori: Cerniera; Serratura; Maniglia; Pomolo; Catenaccio; Spioncino; Scrocco; Cilindro; Fermaporta; Paletto; Guarnizione; Maniglione antipanico; Cremonese 🚀; Nottolino 🚀; Compasso

### K0605_01 – Cita una parte strutturale o un elemento costruttivo di un edificio.
Granice: Elementi portanti o costruttivi di una casa o di un palazzo, come tetto, muro, trave o solaio. Non arredi, non impianti (tubi, cavi) e non tipi di finestre o porte.
Odgovori: tetto; muro; fondamenta; pilastro; colonna; trave; solaio; arco; volta 🚀; capriata 🚀; cupola; facciata; scala; architrave; cordolo; balcone

### K0605_02 – Cita un tipo di grande opera stradale o infrastrutturale.
Granice: Tipi di opere come ponte, galleria o diga, non nomi di singole opere (es. un ponte con nome proprio). Non edifici normali e non macchine da cantiere.
Sumnjivo: preklapanje 0.40
Odgovori: ponte; galleria; diga; strada; autostrada; viadotto; cavalcavia; sottopasso; svincolo; rotatoria; tangenziale; acquedotto 🚀; argine; ferrovia; casello 🚀

### K0606_01 – Cita un tessile che si usa per arredare e decorare una stanza.
Granice: Tessili per decorare e arredare la casa (tende, tappeti, cuscini, copritavoli ecc.); non abiti, non biancheria da letto o da bagno.
Odgovori: tenda; tendina; tendaggio; tappeto; passatoia; cuscino; plaid; copridivano; arazzo 🚀; drappo; tovaglia; runner; portiera 🚀; copritavolo

### K0606_02 – Cita un tipo di lampada o di apparecchio di illuminazione presente in una casa.
Granice: Tipi di lampade e corpi illuminanti per interni; non lampioni stradali, non lampadine come singolo componente, non candele.
Odgovori: lampadario; lampada da tavolo; abat-jour; applique; faretto; plafoniera; piantana; lampada a sospensione; lanterna; lampada da comodino; lampada a braccio 🚀; lampada a stelo ad arco 🚀

### K0701_01 – Name Handwerker, die zu dir nach Hause kommen, um etwas zu reparieren oder einzubauen.
Granice: Nur Berufe, die bei Privatleuten zu Hause arbeiten (Reparatur oder Installation vor Ort); keine Geschäfte, Fabriken oder Berufe in Kliniken und Büros.
Odgovori: idraulico; elettricista; imbianchino; falegname; muratore; fabbro; tecnico della caldaia; riparatore di elettrodomestici; installatore di condizionatori; piastrellista; vetraio; antennista; giardiniere; spazzacamino 🚀; arrotino 🚀; lattoniere; serramentista; tapparellista; parquettista; cartongessista; tappezziere; fumista

### K0702_02 – Cita uno strumento o un apparecchio medico usato da medici e infermieri.
Granice: Solo strumenti e apparecchi per la diagnosi o la cura; non contano farmaci, materiali di consumo come guanti o garze, esami e reparti.
Odgovori: stetoscopio; termometro; siringa; ago; bisturi; defibrillatore; sfigmomanometro 🚀; ossimetro; respiratore; forbici chirurgiche; pinza emostatica; sonda; otoscopio; flebo; cannula; pompa infusionale; laringoscopio; oftalmoscopio; lampada scialitica 🚀

### K0703_01 – Name un mestiere antico che oggi è scomparso o quasi.
Granice: Solo mestieri che erano diffusi in passato e oggi sono rari o spariti; non i mestieri artigianali ancora comuni (per esempio falegname o fabbro).
Odgovori: lavandaio; acquaiolo; carbonaio 🚀; arrotino; lampionaio 🚀; impagliatore; vetturino; scrivano pubblico; cerusico; cenciaiolo; ghiacciaiolo

### K0703_02 – Name un mestiere artigianale che fa, lavora o ripara tessuti, abiti, maglieria, ricami o tappeti.
Granice: Solo mestieri legati a stoffa, abiti, maglia, ricamo, merletto e tappeti; non calzature, pelle o lavori in legno e metallo.
Odgovori: sarto; tessitore; ricamatrice; modista 🚀; cappellaio; tintore; merlettaia 🚀; maglierista; rammendatrice; tappezziere; arazziere; filatore; pellicciaio; tappetaio

### K0705_01 – Name un documento che un'azienda o una persona usa per registrare, offrire o confermare una vendita, un acquisto o un lavoro.
Granice: Documenti commerciali e amministrativi legati a vendita, acquisto, lavoro o fisco; non sono mezzi di pagamento, né oggetti da ufficio, né professioni.
Odgovori: Fattura; Contratto; Preventivo; Ricevuta; Ordine d'acquisto 🚀; Nota di credito; Fattura pro forma 🚀; Bolla di consegna; Busta paga; Estratto conto; Dichiarazione dei redditi

### K0705_02 – Name un modo di pagare o un servizio per gestire denaro, per esempio con carta, contanti o app.
Granice: Modi di pagare e servizi di gestione del denaro usati da privati o aziende; non sono professioni né singole banche.
Odgovori: Contanti; Carta di credito; Carta di debito; Bancomat; Bonifico; Assegno; PayPal; Apple Pay; Google Pay; Revolut; TWINT 🚀; Satispay; Bancomat Pay; Addebito diretto; Vaglia postale 🚀

### K0706_01 – Name un componente o un dispositivo di un computer o di uno smartphone.
Granice: Solo parti fisiche e dispositivi (hardware) di computer o telefono; non programmi, non marche, non servizi.
Odgovori: Processore; Memoria RAM; Hard disk; SSD; Scheda madre 🚀; Scheda video; Tastiera; Mouse; Schermo; Batteria; Altoparlante; Microfono; Fotocamera; Webcam; Ventola; Alimentatore; Scheda SIM; Porta USB; Touchpad; Sensore di impronte; Pasta termica 🚀

### K0706_02 – Name un tipo di file del computer o del telefono, con estensione o tipo di contenuto.
Granice: Solo formati di file (estensione o tipo di file) usati su computer o telefono; non programmi, non siti web, non nomi di software.
Odgovori: PDF; DOCX; DOC; XLSX; XLS 🚀; PPTX; TXT; JPG; PNG; GIF; MP3; MP4; WAV; ZIP; RAR; EXE; HTML; CSV; MOV; AVI; MKV; SVG; ISO; APK; DMG 🚀

### K0801_01 – Nomina un marchio di elettrodomestici per la casa venduto in Italia, Svizzera, Malta, San Marino o Vaticano
Granice: Solo nomi di marchi di apparecchi per la casa; non negozi, catene di vendita o marche di alimenti e caffè.
Odgovori: Bosch; Siemens; Miele; Electrolux; AEG 🚀; Zanussi; Whirlpool; Indesit; Ariston; Candy; Hoover; Smeg; De'Longhi; Philips; Braun; Kenwood; Moulinex; Rowenta; Tefal; Krups; Hotpoint; Beko; Haier; Samsung; LG; Thermomix; Vorwerk; Ariete; Girmi 🚀; Russell Hobbs; Dyson; Gorenje; Bauknecht; Liebherr; Neff; Sharp; Panasonic; Nespresso; Gaggia; Imetec; Hisense; Grundig; Ignis; Rex

### K0801_02 – Nomina un alimento o una bevanda che si può scaldare o cuocere nel microonde in Italia, Svizzera, Malta, San Marino o Vaticano
Granice: Solo cibi e bevande; non stoviglie, contenitori o apparecchi.
Odgovori: Pasta; Latte; Acqua; Caffè; Zuppa; Minestra; Brodo; Pizza; Riso; Risotto; Patate; Verdure; Popcorn; Uova; Pesce; Pollo; Carne; Pane; Focaccia; Lasagne; Tortellini; Gnocchi; Polenta; Cioccolato; Burro; Formaggio; Avena; Tè; Castagne 🚀; Vino 🚀

### K0802_01 – Name un alimento che si cuoce in acqua bollente.
Granice: Cibi che si lessano o cuociono in acqua bollente o sobbollente, anche come ingrediente; non intere ricette.
Sumnjivo: preklapanje 0.35
Odgovori: Pasta; Riso; Uova; Patate; Gnocchi; Tortellini; Ravioli; Fagioli; Ceci 🚀; Lenticchie; Broccoli; Cavolfiore; Carote; Spinaci; Asparagi; Polpo; Cotechino 🚀

### K0802_02 – Name un alimento che si cucina in padella.
Granice: Solo cibi da friggere, rosolare o saltare in padella; non intere ricette e non piatti composti.
Odgovori: Uova; Patate; Bistecca; Salsiccia; Pancetta; Cipolla; Funghi; Zucchine; Melanzane; Peperoni; Gamberi; Calamari; Pollo; Crêpe; Würstel; Spinaci 🚀; Tofu; Pomodori verdi 🚀

### K0803_01 – Cita un fiore che si coltiva in giardino in Svizzera, Italia, Malta o San Marino.
Granice: Solo fiori da giardino (anche in vaso); non alberi, non ortaggi, non erbe aromatiche.
Sumnjivo: preklapanje 0.43
Odgovori: Rosa; Tulipano; Girasole; Margherita; Garofano; Geranio; Petunia; Dalia; Begonia; Gerbera; Lavanda; Giglio; Peonia; Ortensia; Crisantemo; Viola del pensiero; Ciclamino; Iris; Narciso; Calendula; Papavero; Salvia; Anemone; Gladiolo; Fiordaliso; Verbena; Primula; Bocca di leone 🚀; Nasturzio 🚀; Zinnia; Surfinia

### K0803_02 – Cita un albero da frutto o un arbusto da bacche coltivato in Svizzera, Italia, Malta o San Marino.
Granice: Solo piante da frutto da giardino: alberi, arbusti e piccoli frutti che danno frutti commestibili; non ortaggi, non fiori.
Odgovori: Melo; Pero; Fragola; Ciliegio; Pesco; Fico; Vite; Olivo; Arancio; Limone; Albicocco; Susino; Melograno; Mandorlo; Noce; Lampone; Mirtillo; Ribes; Mora; Castagno; Nocciolo; Melo cotogno; Mandarino; Fico d'India 🚀; Nespolo 🚀; Uva spina; Sambuco

### K0804_01 – Name un mobile o un oggetto che si trova in una camera da letto
Granice: Solo mobili e biancheria da letto che si trovano in una camera da letto; niente oggetti da bagno o da cucina.
Odgovori: Letto; Armadio; Comodino; Materasso; Cuscino; Lenzuolo; Coperta; Federa; Piumone; Trapunta; Cassettiera; Testiera; Copriletto; Letto a castello; Tappeto; Specchio 🚀; Lampada da comodino; Coprimaterasso; Rete del letto; Baule ai piedi del letto 🚀
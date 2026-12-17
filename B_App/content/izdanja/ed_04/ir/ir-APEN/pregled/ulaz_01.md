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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_02 – Nomina una cascata naturale nell'area di Svizzera, Italia, San Marino, Vaticano o Malta.
Granice: Conta solo cascate naturali (non dighe, fontane o cascate artificiali); Malta non ha cascate naturali note.
Sumnjivo: malo odgovora (8)
Odgovori: Cascate delle Marmore; Cascate del Reno; Cascate di Reichenbach 🚀; Staubbachfälle; Giessbachfälle; Cascate del Toce; Cascata di Varone 🚀; Cascate del Lillaz

### K0101_03 – Nomina un canale navigabile artificiale o un corso d'acqua canalizzato nell'area di Svizzera, Italia, San Marino, Vaticano o Malta.
Granice: Conta solo canali artificiali o corsi d'acqua canalizzati su cui si può navigare; non contano fiumi naturali, canali solo per irrigazione né il Canal Grande di Venezia.
Sumnjivo: malo odgovora (6)
Odgovori: Naviglio Grande; Naviglio Pavese; Naviglio della Martesana; Canale Milano-Cremona-Po; Canale del Brenta 🚀; Litoranea Veneta 🚀

### K0102_01 – Cita una città con un centro storico famoso, che sia una delle attrazioni più note del suo paese.
Granice: Solo città, non paesi o villaggi; il centro storico deve essere una nota attrazione turistica.
Sumnjivo: preklapanje 0.38
Odgovori: Roma; Firenze; Venezia; Napoli; Siena; Verona; La Valletta; Bologna; Lucca; Assisi; Bergamo; Berna; Lucerna; Lecce; Matera 🚀; Mdina 🚀; San Marino; Ravenna; Urbino; Ferrara; Perugia; Ginevra; Zurigo; Basilea

### K0103_01 – Nomina località il cui nome contiene il nome di un santo.
Granice: Valgono paesi e frazioni in CH, IT, MT, SM con un nome di santo (San, Santa, Sant', Saint, Sankt). Non valgono città senza nome di santo né nomi di santi da soli.
Odgovori: San Gallo; Sanremo; San Marino; San Gimignano; Santa Margherita Ligure; San Benedetto del Tronto; Santa Marinella; Santa Maria di Leuca 🚀; Santa Maria Capua Vetere; San Giovanni Rotondo; San Moritz; San Bernardino; Santa Venera; San Ġiljan; San Pawl il-Baħar; Santa Luċija; San Ġwann; Saint-Vincent 🚀

### K0103_02 – Nomina località il cui nome contiene una parola per «ponte».
Granice: Valgono località in CH, IT, MT, SM il cui nome contiene una parola per ponte in una lingua locale (ponte, pont, Brugg, Brücke ecc.). Non valgono nomi di ponti famosi o di quartieri senza questa parola nel nome.
Sumnjivo: malo odgovora (8)
Odgovori: Ponte di Legno; Ponte Tresa 🚀; Pontedera; Ponte San Pietro; Ponte di Piave; Ponte Valtellina; Ponte San Giovanni; Brugg 🚀

### K0103_03 – Nomina località il cui nome contiene una parola per «montagna» o «collina».
Granice: Valgono località in CH, IT, MT, SM il cui nome contiene una parola per montagna, monte, colle, collina o mont (in qualsiasi lingua locale). Non valgono nomi di montagne o colline da sole, né località senza tale parola nel nome.
Odgovori: Montepulciano; Montecatini Terme; Montevarchi; Colle Val d'Elsa; Montreux; Montagnola 🚀; Montegiardino 🚀; Monte San Savino; Montana; Montecarlo; Monte Carasso

### K0103_04 – Nomina località il cui nome significa «nuovo».
Granice: Valgono località in CH, IT, SM il cui nome contiene una parola per nuovo in una lingua locale (nuovo, nova, nuova, neu, nouveau, novi ecc.). Non valgono località il cui nome ha altra origine, anche se suona simile.
Sumnjivo: malo odgovora (9)
Odgovori: Neuchâtel; Neuhausen am Rheinfall 🚀; Novi Ligure; Nova Milanese; Villanova d'Asti; Castelnuovo Don Bosco; Castelnuovo di Garfagnana; Nova Siri; Novacella 🚀

### K0104_01 – Nomina una montagna o una vetta molto alta di questa area.
Granice: Solo singole vette con nome proprio, non catene montuose, passi o colli; non vale una vetta fuori dall'area.
Odgovori: Monte Bianco; Cervino; Etna 🚀; Monte Rosa; Jungfrau; Eiger; Gran Sasso; Gran Paradiso; Piz Bernina; Ortles; Monviso; Dom 🚀; Weisshorn; Finsteraarhorn; Piz Palü; Adamello

### K0104_02 – Nomina una regione storica o una provincia tradizionale di questa area.
Granice: Solo nomi tradizionali di regioni o territori (anche italiane, come Toscana, o svizzere, come Vallese); non interi Stati, non singole città e non province amministrative moderne senza nome proprio.
Sumnjivo: preklapanje 0.43
Odgovori: Toscana; Lombardia; Piemonte; Sicilia; Sardegna; Veneto; Liguria; Emilia; Romagna; Marche; Umbria; Lazio; Abruzzo; Puglia; Calabria; Campania; Basilicata; Molise; Friuli; Trentino; Alto Adige; Valle d'Aosta; Ticino; Grigioni; Vallese 🚀; Tirolo 🚀; Brianza; Lunigiana

### K0104_03 – Nomina un parco nazionale ufficiale di questa area.
Granice: Solo parchi nazionali ufficialmente istituiti in Italia o in Svizzera; non parchi regionali, riserve naturali, parchi marini o aree protette locali.
Odgovori: Gran Paradiso; Cinque Terre; Stelvio; Gargano; Abruzzo, Lazio e Molise; Vesuvio; Pollino; Majella; Aspromonte; Circeo; Arcipelago Toscano; Asinara 🚀; La Maddalena; Parco nazionale svizzero; Sila; Dolomiti Bellunesi; Foreste Casentinesi; Val Grande 🚀; Appennino Tosco-Emiliano

### K0105_01 – Nomina una località con impianti per sport invernali (sci o neve) frequentata dai turisti.
Granice: Località alpine o appenniniche in Svizzera o Italia; non Malta, San Marino o Città del Vaticano; non singole piste o impianti.
Odgovori: Cortina d'Ampezzo; St. Moritz; Zermatt; Cervinia; Davos; Madonna di Campiglio; Sestriere; Livigno 🚀; Bormio; Verbier; Crans-Montana; Val Gardena; Arosa; Corvara; Courmayeur; Campo Imperatore 🚀; Roccaraso; Engelberg; Lenzerheide

### K0105_02 – Nomina una località costiera di Italia o Malta nota per spiagge e vacanze estive.
Granice: Città o località sul mare in Italia o Malta, conosciute per spiagge e turismo estivo; non singole spiagge, baie o isole.
Odgovori: Rimini; Sorrento; Positano; Amalfi; Riccione; Jesolo; Sliema; Sanremo; Viareggio; Taormina; Alassio; Lignano Sabbiadoro; Forte dei Marmi; Mellieħa; Bugibba; Cesenatico 🚀; Diano Marina; Marsalforn 🚀

### K0105_03 – Nomina una spiaggia, baia o caletta famosa con nome proprio in Italia o Malta.
Granice: Spiagge, baie o calette con nome proprio in Italia o Malta; non intere città o località; non isole intere.
Odgovori: Blue Lagoon; Spiaggia dei Conigli; La Pelosa; Scala dei Turchi 🚀; Baia delle Zagare; Cala Goloritzé; Cala Luna; Mondello; Paradise Bay; Golden Bay; Ramla Bay 🚀; Cala Mariolu

### K0106_01 – Name una città della regione nota per la sua industria pesante o per l'attività mineraria.
Granice: Conta solo città con siderurgia, chimica pesante, cantieri, meccanica pesante o storica attività estrattiva; non contano poli solo commerciali, turistici o di servizi.
Odgovori: Taranto; Terni; Genova; Piombino; Carrara; Sesto San Giovanni; Gela; Augusta; Priolo Gargallo; Ravenna; Iglesias; Carbonia 🚀; Winterthur 🚀; Dalmine; Baden

### K0202_01 – Name una località di montagna, di solito piccola o media, in Svizzera o Italia, nota ai turisti che fanno vacanza in montagna
Granice: Solo villaggi o piccole località in zona alpina o appenninica. Non contano le città di pianura né le grandi città.
Sumnjivo: preklapanje 0.47
Odgovori: Zermatt; St. Moritz; Cortina d'Ampezzo; Grindelwald; Courmayeur; Madonna di Campiglio; Breuil-Cervinia; Davos; Saas-Fee; Wengen; Mürren 🚀; Lauterbrunnen; Arosa; Pontresina; Bormio; Livigno; Selva di Val Gardena; Ortisei; Canazei; Champoluc; Gressoney-Saint-Jean; Castelluccio di Norcia 🚀; Rocca Calascio; Scanno; Pietracamela; Santo Stefano di Sessanio

### K0202_02 – Name un passo di montagna con nome proprio in Svizzera o Italia
Granice: Un valico o passo stradale con nome proprio. Le montagne, i villaggi e le città non contano.
Odgovori: Passo del San Gottardo; Passo del Brennero; Passo dello Stelvio; Passo del Sempione; Passo della Furka; Passo della Grimsel; Passo del Bernina; Passo del Gran San Bernardo; Passo del Pordoi; Passo dello Spluga; Passo del San Bernardino; Passo del Giulia; Passo dell'Albula; Passo della Maloja; Passo del Lucomagno; Passo del Tonale; Passo di Gavia; Passo del Mortirolo 🚀; Passo Sella; Passo di Giau; Passo di Falzarego; Passo della Cisa; Passo del Turchino; Passo della Futa; Passo del Furlo 🚀; Passo dei Giovi; Passo di Resia

### K0203_01 – Nomina una capitale di uno Stato sovrano al di fuori dell'Europa.
Granice: Conta la capitale di uno Stato sovrano la cui sede si trova fuori dall'Europa (es. Washington, Pechino). Non contano Mosca, Ankara e Nicosia né città che non sono capitali (es. New York, Istanbul).
Odgovori: Washington; Ottawa; Città del Messico; Brasilia; Buenos Aires; Santiago del Cile; Lima; Bogotà; Caracas; Quito; La Paz; Sucre; Montevideo; Asunción; Il Cairo; Rabat; Algeri; Tunisi; Tripoli; Abuja; Nairobi; Addis Abeba; Pretoria; Città del Capo; Kinshasa; Dakar; Accra; Dodoma; Kampala; Khartum; Luanda; Maputo; Harare; Lusaka; Antananarivo; Tokyo; Pechino; Nuova Delhi; Islamabad; Dacca; Kabul; Teheran; Baghdad; Riad; Damasco; Beirut; Amman; Doha; Abu Dhabi; Kuwait; Manama; Mascate; Sanaa; Bangkok; Hanoi; Manila; Giacarta; Kuala Lumpur; Singapore; Seul; Pyongyang; Ulan Bator; Astana; Tashkent; Bishkek; Dushanbe; Ashgabat; Kathmandu; Thimphu 🚀; Colombo; Malé; Naypyidaw; Phnom Penh; Vientiane; Canberra; Wellington; Port Moresby; Funafuti 🚀; Suva; Nuku'alofa; Honiara; Port Vila; Apia

### K0301_01 – Nomina cose o situazioni che un automobilista incontra durante un lungo viaggio in autostrada.
Granice: Oggetti, luoghi o situazioni lungo la strada; niente paesi, città o marche.
Odgovori: Casello; Autogrill; Area di servizio; Area di sosta; Galleria; Svincolo; Corsia di emergenza; Corsia di sorpasso; Autovelox; Tutor; Ingorgo; Cantiere; Guardrail; Viadotto; Cavalcavia; Vignetta; Pedaggio; Colonnina SOS; Rotatoria; Pannello a messaggio variabile; Cinghiale 🚀; Autostoppista 🚀

### K0301_02 – Nomina gallerie stradali note nella regione, percorse in automobile.
Granice: Solo gallerie stradali (non ferroviarie) con nome proprio; niente ponti né viadotti.
Sumnjivo: malo odgovora (5)
Odgovori: Galleria del San Gottardo; Galleria del San Bernardino; Galleria del Gran San Bernardo; Galleria del Sempione 🚀; Traforo del Gran Sasso 🚀

### K0302_01 – Name un mestiere o una funzione del personale che lavora sulle ferrovie in Svizzera o in Italia, in stazione o a bordo treno.
Granice: Conta solo il ruolo professionale (es. macchinista, capotreno); non contano aziende, uffici direzionali, nomi di persone o generiche professioni non legate alla ferrovia.
Odgovori: Macchinista; Capotreno; Controllore; Capostazione; Ferroviere; Manovratore; Assistente di bordo; Bigliettaio; Deviatore; Casellante 🚀; Fuochista 🚀
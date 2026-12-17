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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0302_02 – Name una linea ferroviaria panoramica o di montagna con un nome proprio, molto amata dai turisti, in Svizzera o in Italia (anche a cremagliera o storica).
Granice: Conta solo linee ferroviarie con nome proprio, aperte al pubblico; non contano singole stazioni, funivie, cabinovie né treni turistici su strada.
Odgovori: Bernina Express; Glacier Express; Gornergratbahn; Jungfraubahn; Rigi Bahn; Wengernalpbahn; Centovallina; Trenino Genova–Casella; Pilatusbahn 🚀; Monte Generoso Bahn 🚀

### K0303_01 – Nomina un marchio di automobili.
Granice: Marchi di auto per passeggeri venduti o costruiti in Europa; non moto, camion, né singoli modelli.
Odgovori: Fiat; Volkswagen; Mercedes-Benz; BMW; Audi; Ferrari; Alfa Romeo; Renault; Peugeot; Citroën; Toyota; Ford; Opel; Tesla; Lancia; Lamborghini; Maserati; Porsche; Škoda; SEAT; Dacia; Hyundai; Kia; Volvo; Jaguar; Honda; Nissan; Mazda; Suzuki; Mini; Smart; Abarth; Bugatti; Pagani 🚀; Lada 🚀

### K0303_02 – Nomina un tipo di veicolo che circola su strada.
Granice: Veicoli stradali; non treni, tram, navi o aerei.
Odgovori: Automobile; Motocicletta; Bicicletta; Autobus; Camion; Furgone; Motorino; Camper; Trattore; Ambulanza; Ape 🚀; Risciò 🚀; Quad; Monopattino; Tuk-tuk

### K0304_01 – Name una compagnia aerea che vola verso la regione o al suo interno, anche low-cost.
Granice: Compagnie con voli regolari o charter da/per un aeroporto della regione o tra due sue località; non contano aerei o compagnie che solo sorvolano la regione.
Odgovori: Ryanair; easyJet; ITA Airways; Lufthansa; Swiss; Air France; KLM; British Airways; Wizz Air; Vueling; Air Malta; Emirates; Turkish Airlines; Qatar Airways; Volotea; Austrian Airlines; Iberia; Air Dolomiti; Edelweiss Air 🚀; Aegean Airlines 🚀; Neos; Blue Panorama

### K0304_02 – Name un tipo di aereo di linea o un costruttore di aerei che vola sopra la regione.
Granice: Modelli di aerei di linea o charter e famosi aerei passeggeri, oppure i costruttori; non contano nomi di compagnie.
Odgovori: Airbus; Boeing; Airbus A320; Boeing 737; Airbus A321; Airbus A319; Airbus A330; Airbus A350; Airbus A380; Boeing 777; Boeing 787 Dreamliner; Boeing 767; Boeing 757; Boeing 747 🚀; ATR 72; Embraer; Bombardier; De Havilland Canada Dash 8 🚀

### K0305_01 – Name un oggetto che i passeggeri portano con sé su un autobus o un tram.
Granice: Solo oggetti che il passeggero porta con sé (in mano, in spalla o su un carrello); non animali, non biglietti, non veicoli interi.
Odgovori: zaino; ombrello; valigia; borsa; smartphone; portafoglio; passeggino; sacchetto della spesa; bottiglia d'acqua; giornale; libro; borsone; carrello della spesa; mazzo di chiavi; sacchetto di cibo; mazzo di fiori; custodia per strumento musicale; chitarra 🚀; pianta in vaso 🚀; contrabbasso

### K0306_01 – Name un fiume della regione con traffico di navi o battelli.
Granice: Solo fiumi veri (no laghi, no canali artificiali); conta un tratto del fiume con navi da carico o battelli turistici.
Sumnjivo: malo odgovora (5)
Odgovori: Po; Reno 🚀; Tevere 🚀; Arno; Aare

### K0401_02 – Cita un bacino artificiale creato da una diga.
Granice: Solo laghi artificiali creati da una diga; i laghi naturali non contano.
Odgovori: Lago di Resia 🚀; Lago di Campotosto; Lago di Vogorno; Lago di Luzzone; Lago di Cancano; Lac de Moiry; Lac de Dix; Lago di Ridracoli 🚀; Lac de Emosson; Lago di Santa Giustina; Lago di Lei; Lac de Mauvoisin; Lago del Salto

### K0402_02 – Name eine Schlucht, einen Canyon oder eine natürliche Tropfsteinhöhle, die Touristen besuchen.
Granice: Natürliche Schluchten, Canyons und Höhlen mit eigenem Namen; Stollen, Tunnel, Minen und Steinbrüche zählen nicht.
Odgovori: Via Mala; Verzasca-Schlucht; Aareschlucht; Grotte di Castellana; Grotta Blu; Grotta Gigante; Grotta Azzurra; Ruinaulta; Gole dell'Alcantara 🚀; Grotta di Nettuno; Gola della Rossa e di Frasassi; Hölloch 🚀; Ghar Dalam; Grotte di Toirano; Gola del Furlo; Gola del Raganello; Taminaschlucht; Grotte di Pertosa; Vallorbe-Höhlen; Gole del Sagittario

### K0403_02 – Nomina una penisola, un capo o un promontorio della regione.
Granice: Solo penisole, capi e promontori con nome proprio; isole non contano.
Odgovori: Penisola Salentina; Gargano; Penisola Sorrentina; Promontorio del Circeo; Monte Argentario; Monte Conero; Punta Ala 🚀; Punta Campanella; Capo Palinuro; Capo Colonna; Santa Maria di Leuca; Capo d'Otranto; Capo Passero; Capo Spartivento; Capo Carbonara; Capo Caccia; Capo Testa; Penisola del Sinis; Capo Sant'Elia; Capo Peloro; Capo Milazzo; Capo Vaticano; Capo Mele; Delimara 🚀

### K0404_01 – Name una valle o vallata con nome proprio della regione.
Granice: Valli e vallate con nome proprio, anche fluviali, in Italia, Svizzera, San Marino o Vaticano. Intere regioni, catene montuose e singoli fiumi senza valle non contano.
Odgovori: Valtellina; Engadina; Valcamonica; Val d'Orcia 🚀; Valdarno; Valdichiana; Val di Susa; Val Venosta; Val Pusteria; Val Gardena; Valle del Serchio; Valtrompia; Val Brembana; Valseriana; Valsesia; Val d'Ossola; Val di Non; Val di Sole; Valnerina; Val Poschiavo; Val Bregaglia; Val Maggia; Val Verzasca 🚀; Valle Leventina; Valle Intelvi; Val Müstair; Val Bedretto

### K0404_02 – Name una grande foresta o un bosco esteso con nome proprio della regione.
Granice: Foreste, boschi e pinete con nome proprio in Italia, Svizzera, Malta, San Marino o Vaticano. Singoli alberi, parchi e giardini cittadini non contano.
Odgovori: Foresta Casentinesi 🚀; Sila; Vallombrosa; Foresta Umbra; Bosco della Mesola; Bosco Fontana; Pineta di Classe; Cansiglio; Pineta di Tombolo; Foresta di Tarvisio; Sihlwald; Bois de Finges; Buskett Gardens 🚀; Selva di Fasano; Foresta di Monte Arcosu

### K0405_01 – Name un animale selvatico minacciato o protetto nella regione.
Granice: Animali selvatici noti come minacciati o protetti; niente animali domestici né da allevamento.
Sumnjivo: preklapanje 0.32
Odgovori: Lupo; Orso bruno marsicano; Stambecco; Lince euroasiatica; Gipeto; Lontra; Tartaruga Caretta; Falco pellegrino; Aquila reale; Grifone; Camoscio appenninico; Gatto selvatico; Gufo reale; Cicogna bianca; Foca monaca 🚀; Vipera dell'Orsini 🚀; Lepre appenninica; Aquila di Bonelli; Capovaccaio

### K0405_02 – Name un parco naturale o una riserva naturale della regione che non sia un parco nazionale.
Granice: Aree naturali protette con nome proprio (parchi naturali o regionali, riserve, riserve della biosfera) che non sono parchi nazionali.
Odgovori: Parco Ela; Parco del Ticino; Parco del Conero; Parco Adamello Brenta; Parco delle Alpi Apuane; Parco dei Colli Euganei; Riserva della biosfera Appennino Tosco-Emiliano; Riserva della biosfera Valle del Ticino; Majjistral Nature and History Park; Buskett Gardens 🚀; Parc Adula 🚀; Parc Jura vaudois; Parc Chasseral; Parco del Monte Cucco; Parco Naturale Paneveggio Pale di San Martino

### K0406_02 – Nomina una cascata famosa nella regione.
Granice: Solo cascate con nome proprio; fontane, rapide e cascatelle senza nome non contano.
Odgovori: Cascata delle Marmore; Rheinfall; Cascata del Toce; Cascata di Varone; Giessbachfälle; Staubbachfall; Reichenbachfall; Cascata di Foroglio 🚀; Trümmelbachfälle 🚀; Cascata del Pisciarello

### K0502_01 – Nomina una città europea che molte persone della regione visitano per un weekend di city break.
Granice: Conta solo una città, non uno Stato o una regione. Valgono anche città italiane, svizzere, maltesi o sammarinesi, se sono una meta tipica per un weekend.
Odgovori: Parigi; Londra; Barcellona; Vienna; Praga; Roma; Berlino; Amsterdam; Budapest; Lisbona; Firenze; Venezia; Milano; Monaco di Baviera; Madrid; Atene; Bruxelles; Copenaghen; Dublino; Edimburgo; Salisburgo; Zurigo; Ginevra; Napoli; Cracovia 🚀; Lubiana 🚀; Porto

### K0601_01 – Name un attrezzo a mano, senza motore, usato in giardino o nei campi per lavorare la terra o tagliare piante.
Granice: Attrezzi azionati a mano in giardino o nei campi, come zappa o forbici. Esclusi attrezzi a motore (tosaerba, motosega, motozappa) e strumenti di misura.
Odgovori: Zappa; Vanga; Rastrello; Badile; Forbici da potatura; Cesoie; Forca; Innaffiatoio; Carriola 🚀; Piccone; Falce; Falcetto; Roncola; Sarchiello; Paletta da giardino; Seghetto; Bidente 🚀

### K0602_01 – Name una macchina agricola usata in un'azienda agricola.
Granice: Veicoli e macchine usati in un'azienda agricola; nessun attrezzo a mano.
Odgovori: Trattore; Mietitrebbia; Trebbiatrice; Aratro; Seminatrice; Falciatrice; Rimorchio agricolo; Rotoballe 🚀; Irroratrice; Motocoltivatore; Erpice; Spandiconcime; Mungitrice 🚀; Trinciatrice; Carrello elevatore

### K0603_01 – Cita un materiale che copre il tetto o la facciata esterna di un edificio.
Granice: Conta il materiale che forma il rivestimento esterno di tetto o muro; non contano le strutture portanti, gli infissi e i materiali da interno.
Odgovori: Tegola; Coppo; Ardesia; Intonaco; Lamiera; Travertino; Fibrocemento; Tegola in cemento; Mattone a vista; Rame 🚀; Canna palustre 🚀

### K0603_02 – Cita un materiale che isola dal freddo, dal caldo, dai rumori o dall'acqua negli edifici.
Granice: Conta il materiale usato per isolare o impermeabilizzare un edificio; non contano le vernici, gli intonaci e gli impianti di riscaldamento.
Odgovori: Polistirolo; Lana di roccia; Lana di vetro; Guaina bituminosa; Silicone; Poliuretano espanso; Sughero; Mastice; Argilla espansa 🚀; Lana di pecora; Canapa 🚀
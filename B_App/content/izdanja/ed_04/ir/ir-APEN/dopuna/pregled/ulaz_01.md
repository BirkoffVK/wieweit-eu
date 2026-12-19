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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0203_01 – Nomina una capitale europea che si trova sulle rive di un fiume.
Granice: Solo capitali nazionali di Stati europei, bagnate o attraversate da un fiume. Il nome del fiume non è una risposta valida, ma può comparire come alias.
Sumnjivo: preklapanje 0.48
Odgovori: Parigi; Londra; Vienna; Budapest; Roma; Praga; Mosca; Berna; Belgrado; Berlino; Varsavia; Bratislava; Lisbona; Kiev; Dublino; Madrid 🚀; Lubiana; Zagabria; Riga; Bucarest; Skopje 🚀

### D0205_01 – Elenca i fiumi più lunghi d'Europa
Granice: Fiumi con nome proprio che scorrono in Europa, compresa la Russia europea; ammessi anche fiumi che segnano il confine con l'Asia; non laghi, canali o fiumi asiatici.
Odgovori: Volga; Danubio; Ural 🚀; Dnepr; Don; Pečora; Kama 🚀; Dnestr; Oka; Reno; Elba; Vistola; Loira; Tago

### D0402_01 – Nomina un ghiacciaio europeo con nome proprio.
Granice: Conta ogni ghiacciaio europeo con nome proprio, in qualsiasi paese. Non contano vette, laghi glaciali né ghiacciai senza nome.
Odgovori: Ghiacciaio dell'Aletsch; Mer de Glace; Marmolada; Vatnajökull 🚀; Ghiacciaio del Rodano; Ghiacciaio del Morteratsch; Ghiacciaio dei Forni; Pasterze 🚀; Jostedalsbreen; Ghiacciaio del Gorner; Ghiacciaio del Miage; Ghiacciaio di Hintereis; Ghiacciaio del Presena; Ghiacciaio del Basodino; Ghiacciaio del Pizol; Nigardsbreen; Ghiacciaio di Unteraar; Breiðamerkurjökull; Svartisen

### D0403_01 – Cita un'isola situata in un fiume o in un lago della regione.
Granice: Solo isole in acque dolci (fiumi, laghi) di Svizzera, Italia, Malta, San Marino o Vaticano; isole di mare, coste o lagune non contano.
Odgovori: Isola Tiberina; Isola Bella; Isola Madre; Isola dei Pescatori; Isola Comacina 🚀; Monte Isola 🚀; Isola di San Giulio; Isola Maggiore; Isola Polvese; Isola Minore; Isola Bisentina; Isola del Garda; Isolino Virginia; Isola di Loreto; Isola di Peilz

### D0406_01 – Cita un fiume noto per rafting, canoa o kayak.
Granice: Solo corsi d'acqua reali di Svizzera, Italia, San Marino o Città del Vaticano; non valgono sport, tratti di fiume, località o centri sportivi.
Odgovori: Tevere; Piave; Adige; Ticino; Noce; Sesia; Dora Baltea; Tagliamento; Brenta; Serchio; Nera; Saane; Lao 🚀; Sagittario 🚀

### D0505_01 – Nomina uno sport o un'attività in acqua praticati in vacanza al mare
Granice: Solo sport o attività in o sull'acqua di mare praticati come svago in vacanza; non valgono il bagno semplice, il nuoto in piscina né le gare agonistiche.
Odgovori: Surf; Windsurf; Kitesurf; Snorkeling; Immersione subacquea; Sci nautico; Wakeboard; Canoa; Paddle surf; Parasailing; Moto d'acqua; Banana boat; Bodyboard; Vela; Pesca subacquea; Flyboard 🚀; Pedalò 🚀

### D0506_01 – Nomina un grande aeroporto internazionale in Europa.
Granice: Conta ogni grande scalo internazionale europeo, indicato con il nome o con la città; non contano piccoli aeroporti regionali né scali fuori dall'Europa.
Odgovori: Roma Fiumicino; Milano Malpensa; Milano Linate; Venezia Marco Polo; Bologna; Napoli Capodichino; Malta International; Zurigo; Ginevra; Basilea-Mulhouse 🚀; Lussemburgo 🚀; Londra Heathrow; Londra Gatwick; Parigi Charles de Gaulle; Parigi Orly; Francoforte sul Meno; Monaco di Baviera; Amburgo; Berlino Brandeburgo; Amsterdam Schiphol; Bruxelles Zaventem; Madrid Barajas; Barcellona El Prat; Lisbona Portela; Nizza Côte d'Azur; Vienna Schwechat; Praga Ruzyně; Budapest Ferenc Liszt; Copenaghen Kastrup; Stoccolma Arlanda; Atene Eleftherios Venizelos; Istanbul; Dublino; Mosca Šeremetʹevo; Varsavia Chopin; Porto Francisco Sá Carneiro

### D2103_01 – Cita un fungo velenoso che cresce nei boschi.
Granice: Conta solo una specie di fungo che cresce spontaneamente nei boschi della regione ed è velenosa o mortale se mangiata; funghi commestibili, funghi coltivati e funghi che crescono solo su piante coltivate non contano.
Odgovori: Tignosa verde; Ovolo malefico; Angelo distruttore; Ovolo panterino; Porcino di Satana 🚀; Falso gallinaccio 🚀; Vescia gialla; Falsa spugnola; Entoloma lividio; Cortinario; Galerina marginata
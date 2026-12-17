# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Benelux" (countries: BE, LU, NL). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Nederlands.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0906_01 – Name een zoute snack of chipsmerk die je in de Benelux overal kunt kopen.
Granice: Zoute hapjes om uit de zak te eten, zoals chips, nootjes, crackers en popcorn. Geen zoete snacks, gebak of chocolade.
Odgovori: Lay's; Pringles; Doritos; Cheetos; Chio; Croky; Tuc 🚀; Popcorn; Gezouten pinda's; Cashewnoten; Tortillachips; Kroepoek; Bitterballen 🚀

### K1001_01 – Noem een accessoire voor in de auto dat je in een winkel kunt kopen en in of op het interieur kunt aanbrengen of toevoegen.
Granice: Alleen spullen die in of op het interieur van de auto komen en in winkels verkocht worden; geen reserveonderdelen van de motor, geen onderdelen van het chassis en geen auto zelf.
Odgovori: Autostoelhoes; Automatten; Autogeurtje; Telefoonhouder; Zonnescherm; Dashcam; Navigatiesysteem; Autolader; Stuurhoes 🚀; Achteruitrijcamera; Parkeersensoren; Autokoelbox 🚀; Stoelverwarming

### K1001_02 – Noem een voorwerp dat veel mensen in het handschoenenkastje van hun auto bewaren.
Granice: Alleen losse, tastbare voorwerpen die vaak in het handschoenenkastje liggen; geen documenten en geen juridische gegevens daarover.
Odgovori: Zonnebril; Pen; Zakdoekjes; Snoepjes; Parkeerschijf 🚀; Reservesleutel; Wegenkaart; Zaklamp; Oplaadkabel; Ijskrabber; Notitieblokje; Lippenbalsem; Pleisters 🚀

### K1002_01 – Noem een compact stadsautomodel dat in België, Luxemburg of Nederland verkocht wordt of is.
Granice: Alleen modelnamen van kleine stadsauto's, één antwoord per model; geen merknamen en geen modellen met de naam van een dier.
Odgovori: Smart ForTwo; Renault Twingo; Fiat 500; Volkswagen up!; Citroën C1; Peugeot 108; Toyota Aygo; Kia Picanto; Hyundai i10; Ford Ka; Mini; Nissan Micra; Opel Karl; Seat Mii; Skoda Citigo; Suzuki Alto; Honda Jazz; Volkswagen Lupo; Peugeot 107; Fiat Seicento; Hyundai Atos; Citroën C2; Dacia Spring; Citroën Ami 🚀; Toyota iQ 🚀

### K1003_01 – Name een onderdeel van de motor.
Granice: Onderdelen die in of direct op de motor zitten; geen carrosseriedelen, geen vloeistoffen.
Odgovori: Cilinder; Bougie; Turbo; Zuiger; Klep; Injector; Startmotor; Waterpomp; Dynamo; Distributieriem; Motorblok; Krukas; Nokkenas; Oliepomp; Uitlaatspruitstuk; Inlaatspruitstuk; Cilinderkop; Distributieketting; Thermostaat; Carter 🚀; Vliegwiel 🚀

### K1003_02 – Name een onderdeel van de auto dat versleet en vervangen moet worden.
Granice: Onderdelen met een beperkte levensduur; geen vloeistoffen, geen banden.
Odgovori: Remblokken; Accu; Ruitenwissers; Remschijven; Schokdemper; Luchtfilter; Pollenfilter; Oliefilter; Uitlaat; Gloeilamp; Wiellager; Spoorstang; Draagarm; Koppelingsplaat 🚀; Roetfilter 🚀

### K1004_01 – Noem gereedschap dat je vaak vindt in een thuisgarage of werkplaats.
Granice: Handgereedschap of elektrisch gereedschap; geen auto-onderdelen en geen gewone huishoudspullen.
Odgovori: Hamer; Schroevendraaier; Boormachine; Zaag; Tang; Moersleutel; Inbussleutel; Waterpas; Haakse slijper; Schuurmachine; Cirkelzaag; Beitel; Rolmaat; Decoupeerzaag; Vijl; Lijmpistool; Bankschroef 🚀; Tafelzaag; Kettingzaag; Lasapparaat 🚀

### K1004_02 – Noem iets wat mensen vaak in hun kofferbak bewaren.
Granice: Gewone spullen voor dagelijks of vrijetijdsgebruik; geen pech- of noodgevalspullen zoals gevarendriehoek, reflectievest, startkabels of krik, en geen gereedschap.
Odgovori: Boodschappentassen; Kinderwagen; Paraplu; Picknickkleed; Sporttas; Speelgoed; Ijskrabber; Strandstoel 🚀; Sneeuwschep; Hondenmand; Regenjas; Rugzak; Wasmand; Parasol; Kattenbak 🚀

### K1005_01 – Name een apparaat dat in een huishouden in Nederland, België of Luxemburg via een USB-kabel wordt opgeladen of gevoed.
Granice: Telt: het apparaat zelf, dat via USB wordt opgeladen of gevoed. Telt niet: de lader of adapter, de stekker en de USB-kabel.
Odgovori: smartphone; tablet; powerbank; smartwatch; draadloze oordopjes; e-reader; Bluetooth-speaker; fitnesstracker; Nintendo Switch; oplaadbare zaklamp; elektrische tandenborstel; USB-kopjeswarmer 🚀; USB-ventilator 🚀

### K1005_02 – Name een apparaat dat in een huishouden in Nederland, België of Luxemburg in het stopcontact wordt gestoken en op netstroom werkt.
Granice: Telt: elektrische apparaten die op het lichtnet werken via een stekker. Telt niet: losse laders, adapters, stekkerdozen en kabels; apparaten die alleen op batterijen of via USB werken.
Sumnjivo: preklapanje 0.43
Odgovori: koelkast; wasmachine; vaatwasser; magnetron; oven; koffiezetapparaat; stofzuiger; föhn; broodrooster; waterkoker; strijkijzer; televisie; wasdroger; staafmixer; heteluchtfriteuse; espressomachine; router; ventilator; lamp; wijnkoelkast 🚀; aquariumverwarmer 🚀

### K1006_01 – Noem een merk van tv's, audio- of huishoudelijke elektronica dat in België, Luxemburg én Nederland verkocht wordt.
Granice: Alleen merknamen van elektronica voor thuis (tv, audio, kleine huishoudelektronica); geen winkelketens, geen modelnamen, geen merken die alleen in één land bekend zijn.
Sumnjivo: preklapanje 0.32
Odgovori: Philips; Samsung; Sony; LG; Panasonic; Sharp; Grundig; Bang & Olufsen; Yamaha; Bose; JBL; Toshiba; Hisense; TCL; Thomson; Pioneer; Technics; Blaupunkt; Loewe 🚀; Marantz 🚀; Denon; Onkyo

### K1006_02 – Noem een elektronisch apparaat dat in een typische Belgische, Luxemburgse of Nederlandse woonkamer staat of hangt.
Granice: Alleen apparaten die gewoonlijk in de woonkamer staan of hangen (ook als ze in een andere kamer kunnen); geen apparaten uit keuken, badkamer of slaapkamer en geen lampen.
Odgovori: Televisie; Luidspreker; Spelcomputer; Settopbox; Soundbar; Dvd-speler; Blu-ray-speler; Versterker; Subwoofer; Laptop; Tablet; Mediastreamer; Apple TV; Slimme speaker; Wifi-router; Platenspeler 🚀; Elektrische haard 🚀

### K1101_02 – Name een bekend merk van tabletten of zalven/crèmes dat in België, Luxemburg of Nederland in de apotheek of drogist verkrijgbaar is; geen werkzame stoffen (zoals paracetamol), geen generieke namen en geen winkelketens.
Granice: 
Odgovori: Panadol; Nurofen; Aspirin; Voltaren; Bepanthen; Dafalgan; Advil; Canesten; Imodium; Strepsils; Alka-Seltzer; Rennie; Eucerin; Daktarin; Hirudoid; Clarityne; Dulcolax; Sinutab; Smecta; Tiger Balm 🚀; Fenistil 🚀

### K1104_01 – Noem een voedingsmiddel dat algemeen als gezond geldt.
Granice: Gewoon voedingsmiddel uit de winkel of keuken; geen supplementen, pillen, poeders of vitamine-dranken.
Sumnjivo: preklapanje 0.30
Odgovori: Spinazie; Broccoli; Boerenkool; Wortel; Tomaat; Paprika; Komkommer; Sla; Andijvie; Spruitjes; Prei; Rode biet; Knoflook; Ui; Champignons; Courgette; Bloemkool; Appel; Peer; Banaan; Sinaasappel; Kiwi; Aardbei; Blauwe bessen; Framboos; Druif; Citroen; Mandarijn; Avocado; Vijg; Zalm; Haring; Makreel; Sardine; Tonijn; Linze; Kikkererwt; Witte boon; Bruine boon; Tofu; Walnoot; Amandel; Hazelnoot; Pinda; Pompoenpit; Lijnzaad; Chiazaad; Havermout; Volkorenbrood; Bruine rijst; Quinoa; Volkorenpasta; Yoghurt; Kwark; Ei; Kefir; Olijfolie; Zuurkool 🚀; Edamame 🚀

### K1105_01 – Name een beschermingsmiddel dat sporters dragen om hun lichaam te beschermen.
Granice: Uitrusting die het lichaam beschermt tegen blessures bij het sporten. Geen gewone sportkleding of sportschoenen zonder beschermende functie.
Odgovori: Helm; Scheenbeschermer; Kniebeschermer; Elleboogbeschermer; Mondbeschermer; Bokshandschoen; Enkelbandage; Sporttape; Borstbeschermer; Schouderbeschermer; Liesbeschermer 🚀; Fechtmasker 🚀

### K1105_02 – Name een bekende rek- of conditie-oefening.
Granice: Een benoemde oefening zelf (bijvoorbeeld een specifieke houding of beweging). Geen algemene begrippen zoals stretchen, cardio of krachttraining en geen sporten als geheel.
Odgovori: Plank; Squat; Burpee; Push-up; Uitvalpas; Sit-up; Crunch; Jumping jack; Kuitrek; Spreidzit; Vlinderzit; Heupbrug; Wandzit; Dip; Kat-koe; Neerwaartse hond; Kobra; Superman; Bergbeklimmer 🚀; Kinderhouding 🚀

### K1106_01 – Name een kapselstijl of kapselnaam die in België, Luxemburg of Nederland populair is.
Granice: Alleen benoemde kapsels en kapselstijlen (zoals bob of mullet); geen kleuren, lengtes of gewone beschrijvingen als "kort haar" of "lang haar".
Odgovori: Bob; Pony; Undercut; Mullet; Irokeze; Afro; Dreadlocks; Pixiecut; Quiff; Pompadour; Buzzcut; Crew cut; Potkap; Cornrows; Knot; Man bun; Paardenstaart; Shag; Lob; Franse bob; Gordijnpony; Fade; Marcelgolf 🚀; Bantoe-knoopjes 🚀

### K1106_02 – Name een parfum- of geurmerk dat in België, Luxemburg en Nederland verkocht wordt.
Granice: Alleen merknamen van parfums of geuren (het huis of label, bijvoorbeeld Chanel); geen namen van losse geuren, productlijnen of winkels.
Odgovori: Chanel; Dior; Calvin Klein; Hugo Boss; Giorgio Armani; Versace; Yves Saint Laurent; Gucci; Lancôme; Givenchy; Dolce & Gabbana; Paco Rabanne; Burberry; Estée Lauder; Prada; Ralph Lauren; Guerlain; Hermès; Jo Malone; Tom Ford; Thierry Mugler; Jean Paul Gaultier; Kenzo; Lacoste; Davidoff; Carolina Herrera; Bvlgari; Cartier; Michael Kors; Montblanc; Yves Rocher; Moschino; Chloé; Nina Ricci; 4711 🚀; Tabac 🚀; Diesel; Escada; Azzaro; Byredo; Le Labo; Creed; Kilian; Maison Margiela; Viktor&Rolf; Penhaligon's; Jil Sander; Rochas; Bruno Banani; Mexx; Boucheron

### K1201_01 – Name een soort jas of jack.
Granice: Alleen namen van soorten jassen en jacks; geen truien, vesten, broeken, schoenen of accessoires.
Odgovori: Winterjas; Regenjas; Donsjas; Parka; Anorak; Spijkerjas; Leren jas; Blazer; Trenchcoat; Bomberjack; Duffelcoat; Windjack; Softshelljack; Fleecejack; Pufferjack; Mantel; Skijas; Trainingsjack; Motorjas; Pilotenjas; Waxjas; Harringtonjack; Overshirt; Matrozenjas 🚀; Mackintosh 🚀

### K1202_01 – Name een kledingstuk dat vooral voor sport of fitness gedragen wordt.
Granice: Kledingstuk voor sport of training (ook als je het dagelijks draagt); geen schoenen, geen sokken, geen sporthorloges en geen tassen.
Odgovori: Legging; Sportshort; Joggingbroek; Trainingspak; Sportshirt; Trainingsjack; Sportbh; Hardloopshort; Turnpakje 🚀; Rashguard 🚀
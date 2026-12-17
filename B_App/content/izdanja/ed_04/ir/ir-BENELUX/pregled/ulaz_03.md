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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0703_01 – Noem een beroep dat vroeger heel gewoon was, maar nu nauwelijks nog voorkomt of verdwenen is.
Granice: Alleen beroepen die vroeger veel voorkwamen en nu zeldzaam of verdwenen zijn. Geen moderne beroepen, geen ambachten die vooral met hout of metaal werken.
Sumnjivo: malo odgovora (9)
Odgovori: lantaarnopsteker; melkboer; scharensliep 🚀; ketellapper; nachtwaker; turfsteker; leerlooier; stoelenmatter; rattenvanger 🚀

### K0703_02 – Noem een ambacht dat stoffen, kleding, breisel of tapijten maakt of herstelt.
Granice: Alleen ambachten die met textiel, kleding, breiwerk of tapijten te maken hebben. Geen ambachten die vooral met hout of metaal werken, en geen leer- of schoenberoepen.
Sumnjivo: malo odgovora (9)
Odgovori: kleermaker; naaister; wever; breister 🚀; borduurder; kantklosser; modiste; tapijtknoper; kousenstopster 🚀

### K0705_01 – Noem een document dat bedrijven of particulieren gebruiken bij een koop, betaling of afspraak.
Granice: Telt: schriftelijke of digitale stukken die horen bij verkoop, betaling, huur, werk of verzekering. Telt niet: losse kantoorspullen, wetten en gewone brieven zonder zakelijke functie.
Odgovori: factuur; offerte; contract; bon; pakbon; bestelbon; polis; garantiebewijs; aanmaning; begroting; jaarrekening; machtiging; kwitantie 🚀; creditnota 🚀

### K0705_02 – Noem een afdeling of functie die je in een bedrijf kunt tegenkomen.
Granice: Telt: afdelingen en functienamen binnen een bedrijf. Telt niet: bedrijfsnamen, beroepen die buiten bedrijven bestaan zoals arts of leraar, en functies die alleen bij de overheid voorkomen.
Odgovori: personeelsafdeling; marketing; verkoop; inkoop; klantenservice; ICT; logistiek; productie; kwaliteitscontrole; research en development; juridische afdeling; communicatie; directie; algemeen directeur; manager; secretaresse; receptionist; magazijnier; facilitaire dienst; conciërge 🚀; postkamer 🚀

### K0706_01 – Noem een onderdeel of apparaat van een computer of telefoon.
Granice: Alleen hardware, dus geen programma's, merknamen of bestandstypen. Ook geen beroepen en geen diensten.
Odgovori: Processor; Harde schijf; SSD; Moederbord; Werkgeheugen; Videokaart; Voeding; Koelpasta 🚀; Ventilator; Toetsenbord; Muis; Touchpad; Monitor; Touchscreen; Webcam; Microfoon; Luidspreker; Koptelefoon; Accu; Oplader; Simkaart; Geheugenkaart; USB-stick; Camera; Printer; Modem; Jumper 🚀

### K0706_02 – Noem een bestandstype of bestandsextensie dat je vaak op een computer of telefoon tegenkomt.
Granice: Alleen de extensie of het bestandstype (bijv. PDF, JPG), geen programmanamen en geen mapnamen.
Odgovori: PDF; JPG; PNG; GIF; MP3; MP4; TXT; DOCX; XLSX; PPTX; ZIP; CSV; HTML; AVI; MOV; WAV; FLAC; EXE; APK; EPUB; SVG; ICS 🚀; BAT 🚀

### K0801_01 – Name iets wat je in de magnetron kunt verwarmen of bereiden.
Granice: Alleen eten en drinken tellen, geen voorwerpen of verpakkingen; ook bereide gerechten en dranken tellen mee.
Odgovori: Popcorn; Soep; Pizza; Water; Melk; Koffie; Thee; Rijst; Pasta; Havermout; Aardappel; Patat; Lasagne; Roerei; Stamppot; Broccoli; Kip; Spek; Boter; Chocolade 🚀; Kastanjes 🚀; Chocolademelk; Babyvoeding

### K0801_02 – Name een merk van huishoudelijke apparaten, zoals wasmachines, koelkasten of stofzuigers, dat in de Benelux verkocht wordt.
Granice: Alleen merknamen van apparaten; geen winkels, ketens of productnamen van één apparaat.
Odgovori: Bosch; Siemens; Miele; AEG; Philips; Electrolux; Whirlpool; Samsung; LG; Dyson; Tefal; Braun; Krups; Moulinex; Rowenta; De'Longhi; Smeg; Beko; Indesit; Gorenje; Candy; Hoover; Bauknecht; Liebherr; Panasonic; Kenwood; Grundig; Hotpoint; Ariston; Sharp; Zanussi 🚀; Vorwerk 🚀

### K0802_01 – Noem een voedingsmiddel dat je in kokend water kookt of pocht.
Granice: Alleen voedsel dat je in water gaart (ook pasta, groente, eieren, vis, vlees); geen complete gerechten, geen soepen, geen dranken.
Odgovori: Aardappel; Spaghetti; Pasta; Rijst; Ei; Broccoli; Macaroni; Worst; Wortel; Bloemkool; Spruitjes; Doperwten; Snijbonen; Asperge; Kreeft; Garnaal; Zalm; Ham; Schorseneer 🚀; Artisjok 🚀

### K0802_02 – Noem een voedingsmiddel dat je in een koekenpan bakt.
Granice: Alleen voedsel dat je in de pan bakt of braadt; geen complete gerechten, geen recepten; ook in een pan gebakken vlees, vis, groente en eieren tellen.
Odgovori: Ei; Biefstuk; Kipfilet; Hamburger; Champignon; Spek; Ui; Courgette; Aubergine; Gehaktbal; Gebakken aardappel; Zalm; Tofu; Paprika; Halloumi; Lever; Sint-jakobsschelp 🚀; Zwezerik 🚀

### K0803_01 – Noem een klein dier of insect dat je vaak in een tuin ziet.
Granice: Alleen insecten, spinnen, slakken, wormen, kikkers, padden en kleine zoogdieren die in of rond een gewone tuin leven. Geen vogels, geen huisdieren en geen grote dieren.
Odgovori: regenworm; lieveheersbeestje; slak; mol; egel; bij; hommel; mier; spin; wolfsspin 🚀; oorworm 🚀; pissebed; muis; kikker; pad; vlinder; rups; libel; bladluis; sprinkhaan

### K0803_02 – Noem een kamerplant of balkonplant die je in een pot kweekt.
Granice: Alleen planten die in een pot, bak of bloembak staan, binnenshuis of op een balkon of terras. Geen planten die in de volle grond van een tuin staan, geen bomen en geen moestuingroenten.
Sumnjivo: preklapanje 0.35
Odgovori: geranium; petunia; begonia; fuchsia; lobelia; orchidee; cactus; vetplant; aloë; vrouwentongen; graslelie; monstera; ficus; drakenboom; kerstcactus; hibiscus; lavendel; hortensia; wasplant 🚀; zamioculcas 🚀

### K0804_01 – Noem een meubel of vast onderdeel van een keuken of eetkamer.
Granice: Alleen meubels en vaste onderdelen van keuken of eetkamer; geen apparaten (zoals oven, koelkast of vaatwasser) en geen losse spullen zoals servies.
Odgovori: Keukenkast; Aanrecht; Eettafel; Eetkamerstoel; Spoelbak; Kookeiland; Barkruk; Hoekbank; Dressoir; Vitrinekast; Buffetkast; Bovenkast; Onderkast; Keukenla; Provisiekast 🚀; Schaprek 🚀

### K0805_01 – Noem een voorwerp dat je in België, Luxemburg of Nederland weggooit of laat recyclen via de vuilnis- of recyclingbak.
Granice: Alleen voorwerpen die als afval of recyclage worden weggegooid; geen afvalsoorten (restafval, GFT), geen bakken of containers, geen diensten.
Odgovori: Glazen fles; Plastic fles; Blikje; Kartonnen doos; Krant; Tijdschrift; Drinkpak; Plastic zak; Glazen pot; Batterij; Eierdoos; Yoghurtbeker; Aluminium folie; Oude kleding; Gloeilamp; Oude telefoon; Kerstboom 🚀; Matras 🚀

### K0806_01 – Noem een ingrediënt dat je nodig hebt om een cake te bakken.
Granice: Alleen eetbare ingrediënten die in het beslag of de topping gaan; geen gereedschap, geen kant-en-klaar gebak en geen merknamen.
Odgovori: Bloem; Ei; Boter; Suiker; Melk; Bakpoeder; Margarine; Zout; Vanille; Room; Yoghurt; Kwark; Karnemelk 🚀; Citroen; Chocolade; Cacao; Rozijnen; Appel; Honing; Maizena; Walnoten; Amandelspijs 🚀

### K0901_02 – Name een gerecht waarbij brood het belangrijkste ingrediënt is en dat je in België, Nederland of Luxemburg kunt bereiden of eten.
Granice: Een bereid of gebakken gerecht waarin brood de hoofdrol speelt; geen broodsoorten en geen gewone boterhammen of broodjes met beleg.
Sumnjivo: malo odgovora (7)
Odgovori: Wentelteefjes; Broodpudding; Bruschetta; Tosti; Croque monsieur; Arme ridders 🚀; Panade 🚀

### K0902_01 – Noem een gerecht waarin ei de belangrijkste ingrediënt is en dat je in België, Luxemburg of Nederland kunt eten.
Granice: Alleen gerechten waarin ei de hoofdrol speelt (ei is het hoofdbestanddeel). Geen gebak, geen pannenkoeken, geen sauzen zoals mayonaise.
Sumnjivo: malo odgovora (9)
Odgovori: Omelet; Roerei; Spiegelei; Gepocheerd ei 🚀; Eiersalade; Gevulde eieren 🚀; Ovenei; Frittata; Eggs Benedict

### K0903_01 – Name een gerecht met vis of schaal- en schelpdieren dat gekookt, gebakken, gestoofd of gegrild is.
Granice: Alleen gerechten waarin vis of schaal- of schelpdieren de hoofdingrediënt zijn; geen rauwe of gerookte vis, geen haring, geen losse vissoorten, geen gerechten waarin aardappel de hoofdrol speelt.
Sumnjivo: malo odgovora (8)
Odgovori: Mosselen in witte wijn; Kibbeling; Garnaalkroket; Lekkerbekje; Visserswaterzooi; Paling in het groen 🚀; Tong meunière; Visstamppot 🚀

### K0904_01 – Noem een tropische of exotische vrucht die je in de Benelux in de winkel kunt kopen.
Granice: Vruchten uit warme streken die in supermarkten of op markten in België, Luxemburg of Nederland verkocht worden; geen gewone Europese fruitsoorten (appel, peer, aardbei enz.), geen sappen of gedroogd fruit.
Odgovori: Banaan; Ananas; Mango; Avocado; Kokosnoot; Papaja; Limoen; Dadel; Granaatappel; Passievrucht; Lychee; Physalis; Dragonfruit; Guave; Rambutan; Jackfruit; Durian 🚀; Sterfruit 🚀; Mangostan; Chirimoya; Tamarinde

### K0905_01 – Noem een theesoort of kruidenthee die je in Nederland, België of Luxemburg kunt drinken.
Granice: Alleen soorten thee, kruidenthee en hun smaken; geen merken, toebehoren of bereidingswijzen (zoals ijsthee of latte).
Odgovori: Zwarte thee; Groene thee; Witte thee; Oolong; Earl Grey; English Breakfast; Rooibos; Kamillethee; Pepermuntthee; Vruchtenthee; Hibiscusthee; Gemberthee; Citroenthee; Chai; Jasmijnthee; Matcha; Sencha; Pu-erh; Yerba mate; Lindebloesemthee 🚀; Brandnetelthee 🚀; Rozenbottelthee; Darjeeling; Assam; Ceylon; Lapsang souchong
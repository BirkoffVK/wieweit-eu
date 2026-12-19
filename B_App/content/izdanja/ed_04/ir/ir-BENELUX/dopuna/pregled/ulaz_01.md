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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0104_01 – Noem een vlak laagland, polder of moeras in de Benelux.
Granice: Telt: een benoemd vlak of laaggelegen landschap (polder, vlakte, veenmoeras, moeras of kustvlakte). Telt niet: bergketens, heuvelgebieden en gewone provincies of steden.
Odgovori: Kempen; Zeeuws-Vlaanderen; Flevopolder; Biesbosch; Groene Hart 🚀; Veenkoloniën; De Peel; Maasvlakte; Noordoostpolder; Wieringermeer 🚀; Antwerpse Polders

### D0105_01 – Noem een bedevaartsoord of kerk waar pelgrims naartoe trekken in België, Nederland of Luxemburg.
Granice: Telt elke plaats, basiliek, kapel of heiligdom in de Benelux die bekendstaat als bedevaartsoord (pelgrimsdoel). Gewone parochiekerken zonder bedevaarttraditie en steden die alleen om andere redenen bekend zijn, tellen niet.
Odgovori: Scherpenheuvel; Banneux; Beauraing; Halle; Hanswijk; Brugge; Maastricht; Echternach 🚀; Sint-Odiliënberg 🚀; Luxemburg-Stad; Heiloo

### D0201_01 – Noem een eiland dat bij Nederland of België hoort.
Granice: Elk eiland telt, groot of klein, in zee, op een meer of in een rivier; kunstmatige en voormalige eilanden tellen mee; Luxemburg heeft geen eilanden.
Sumnjivo: preklapanje 0.47
Odgovori: Texel; Vlieland; Terschelling; Ameland; Schiermonnikoog; Walcheren; Goeree-Overflakkee; Schouwen-Duiveland; Tholen; Voorne-Putten; Rottumeroog; Pampus 🚀; Neeltje Jans 🚀; Griend; Schokland

### D0203_01 – Noem een Europese hoofdstad die aan een rivier ligt.
Granice: Telt alleen als de stad de hoofdstad is van een Europees land en direct aan een rivier ligt (niet alleen aan zee of meer); de naam van de rivier mag als alias.
Sumnjivo: preklapanje 0.38
Odgovori: Parijs; Londen; Berlijn; Wenen; Boedapest; Praag; Rome; Moskou; Amsterdam; Brussel; Luxemburg; Lissabon; Dublin; Belgrado; Bratislava; Warschau; Kiev; Riga; Madrid; Zagreb; Boekarest 🚀; Bern 🚀; Vilnius; Sarajevo; Ljubljana; Skopje

### D0204_01 – Noem een Grieks eiland waar veel toeristen uit België, Luxemburg of Nederland op vakantie gaan.
Granice: Elk Grieks eiland dat door toeristen wordt bezocht telt, ook kleinere eilanden; eilanden van andere landen en plaatsen op het Griekse vasteland tellen niet.
Sumnjivo: preklapanje 0.47
Odgovori: Kreta; Korfoe; Rhodos; Santorini; Mykonos; Kos; Zakynthos; Kefalonia; Lesbos; Samos; Naxos; Paros; Skiathos; Skopelos 🚀; Lefkas; Chios; Thassos; Aegina; Hydra; Poros; Spetses; Ithaka; Patmos; Milos; Ios; Evia; Karpathos; Symi; Kalymnos; Lemnos; Ikaria; Sifnos; Folegandros; Kythira; Andros; Tinos; Syros; Kastelorizo 🚀

### D0205_01 – Noem een rivier in Europa die tot de langste van het werelddeel behoort.
Granice: Rivier die (deels) in Europa ligt en minstens ongeveer 1000 km lang is. Ook rivieren die door meerdere landen stromen tellen mee. Beken, kortere rivieren en rivieren die alleen in Azië liggen tellen niet mee.
Sumnjivo: preklapanje 0.36
Odgovori: Wolga; Donau; Ural 🚀; Dnjepr; Don; Kama 🚀; Pechora; Oka; Dnjestr; Rijn; Elbe; Weichsel; Loire; Tajo

### D0301_01 – Noem dingen of plekken die je op een lange autosnelwegreis door de Benelux tegenkomt.
Granice: Fysieke voorwerpen, plekken of verkeerssituaties op of langs de snelweg; geen tunnels, geen wegnummers, geen steden en geen merknamen.
Odgovori: Rustplaats; Tankstation; File; Wegwerkzaamheden; Ongeval; Afrit; Vluchtstrook; Snelheidscamera; Brug; Parkeerplaats; Mist; Spitsstrook; Knooppunt; Matrixbord; Vangrail; Wegrestaurant; Grensovergang; Klaverblad 🚀; Wildrooster 🚀; Middenberm

### D0302_01 – Noem een functie van iemand die op een station of in een trein van de spoorwegen werkt in Nederland, België of Luxemburg.
Granice: Een functienaam of beroep, geen bedrijfsnaam en geen reiziger. Ook functies die alleen op het perron of in het loket werken tellen mee.
Odgovori: Conducteur; Machinist; Stationschef; Loketbeambte; Kaartjescontroleur; Schoonmaker; Steward; Rangeerder 🚀; Bistromedewerker 🚀; Stationsbeveiliger

### D0303_01 – Noem een onderdeel of accessoire van een auto.
Granice: Elk onderdeel of accessoire van een auto, binnen of buiten; geen automerk, geen voertuigsoort en niet de hele auto.
Odgovori: Stuurwiel; Band; Velg; Ruitenwisser; Achteruitkijkspiegel; Zijspiegel; Koplamp; Achterlicht; Motorkap; Kofferbak; Bumper; Dashboard; Veiligheidsgordel; Airbag; Schokbreker; Remschijf; Remblok; Handrem; Gaspedaal; Rempedaal; Koppelingspedaal; Versnellingspook; Claxon; Accu; Motor; Uitlaat; Katalysator; Radiateur; Trekhaak; Dakdrager; Schuifdak; Voorruit; Deur; Stoel; Kinderzitje; Richtingaanwijzer; Turbo; Bougie; Oliefilter; Tank; Kentekenplaat; Handschoenenkastje 🚀; Sigarettenaansteker 🚀; Spoiler; Versnellingsbak; Autoradio; Carrosserie

### D0305_01 – Noem een voorwerp dat reizigers meenemen aan boord van een bus of tram in België, Nederland of Luxemburg.
Granice: Telt elk voorwerp dat een reiziger bij zich heeft of meeneemt in de bus of tram; geen tickets of pasjes, geen personen, geen dieren en geen vervoermiddelen zelf.
Odgovori: rugzak; gsm; paraplu; koffer; kinderwagen; boodschappentas; laptop; boek; sporttas; drinkfles; krant; boeket; rollator; gitaar; schoudertas; viool 🚀; potplant 🚀

### D0306_01 – Noem een onderdeel van een schip.
Granice: Elk onderdeel van een schip, binnen of buiten, zoals een deel van de romp, de inrichting of de uitrusting. Geen scheepstypes, geen bemanningsfuncties en geen vaarmanoeuvres.
Odgovori: Roer; Boeg; Achtersteven; Kiel; Romp; Dek; Mast; Zeil; Anker; Schroef; Reling; Stuurhut; Kajuit; Schoorsteen; Kapstander 🚀; Spant 🚀

### D0405_01 – Noem een moeras, veengebied, ven of riviermonding (delta) in België, Luxemburg of Nederland.
Granice: Telt: concrete, benoemde natuurgebieden of waterrijke gebieden in de Benelux. Telt niet: algemene begrippen zonder naam (zoals "moeras" of "delta") en plekken buiten de Benelux.
Odgovori: Biesbosch; Oostvaardersplassen; Zwin; Hoge Venen; De Peel; Zeeuwse Delta; Rijn-Maas-delta; Weerribben-Wieden; Naardermeer; Wormer- en Jisperveld; Turnhouts Vennengebied 🚀; Lippenbroek 🚀

### D0406_01 – Noem een zee, baai of golf die vakantiegangers uit de Benelux kennen.
Granice: Telt: benoemde zeeën, baaien en golven, ook als deel van een grotere zee of oceaan. Meren, rivieren en kanalen tellen niet.
Odgovori: Noordzee; Middellandse Zee; Engelse Kanaal; Adriatische Zee; Waddenzee; Oostzee; Rode Zee; Caribische Zee; Egeïsche Zee; Golf van Biskaje 🚀; Zwarte Zee; Ionische Zee; Tyrreense Zee; Ligurische Zee; Golf van Napels; Golf van Lyon; Golf van Mexico; Dollard 🚀

### D0501_01 – Noem iets wat je voor een strandvakantie in je koffer stopt.
Granice: Spullen en kleding die je meeneemt voor het strand of het zwemmen; geen eten en geen drinken.
Sumnjivo: preklapanje 0.30
Odgovori: Badpak; Bikini; Zwembroek; Zonnebrandcrème; Zonnebril; Zonnehoed; Handdoek; Strandlaken; Slippers; Badjas 🚀; Strandtas; Pareo; Snorkel; Zwemvleugels; Aftersun; Muggenspray; Pet; Waterfles; Luchtmatras; Opblaasflamingo 🚀

### D0503_01 – Noem een natuurgebied of nationaal park in België, Luxemburg of Nederland waar je goed kunt wandelen of kamperen.
Granice: Telt: een bekend natuurgebied of nationaal park met een eigen naam. Telt niet: alleen een stad, gemeente, provincie of land.
Sumnjivo: preklapanje 0.31
Odgovori: Veluwe; Ardennen; Hoge Veluwe; Biesbosch; Hoge Kempen; Hohes Venn; Zwin; Schiermonnikoog; Dwingelderveld; De Groote Peel; Lauwersmeer; Kalmthoutse Heide 🚀; Müllerthal 🚀

### D0504_01 – Noem een bekende toren in Nederland, België of Luxemburg.
Granice: Elke bekende toren telt, van welk type dan ook (kerk-, belfort-, uitzicht-, zend- of kasteeltoren). Een kasteel als geheel, een kerk zonder herkenbare toren en andere bouwwerken tellen niet.
Odgovori: Domtoren; Euromast; Westertoren; Belfort van Brugge; Belfort van Gent; Lange Jan; Martinitoren; Onze-Lieve-Vrouwetoren; A'DAM Toren; Sint-Romboutstoren; Belfort van Ieper; Oldehove 🚀; Peperbus 🚀; Pulverturm

### D0505_01 – Noem een watersport die je op vakantie aan zee kunt doen.
Granice: Sport of activiteit die in of op het water wordt beoefend, bijvoorbeeld aan de Noordzee of een zeestrand in België of Nederland. Zwemmen zonder meer, strandsporten op het zand en activiteiten aan de wal tellen niet.
Odgovori: surfen; windsurfen; kitesurfen; zeilen; waterskiën; wakeboarden; jetskiën; duiken; snorkelen; kanoën; suppen; banaanboot; parasailen; waterfietsen; sportvissen; bodyboarden 🚀; flyboarden 🚀

### D0506_01 – Noem een grote luchthaven in Europa die reizigers uit België, Luxemburg en Nederland vaak gebruiken, op naam of op stad.
Granice: Telt elke grote luchthaven in Europa met veel passagiersverkeer, ook in de Benelux zelf; kleine regionale velden en luchthavens buiten Europa tellen niet.
Odgovori: Schiphol; Brussels Airport; Luxemburg-Findel; Eindhoven Airport; Rotterdam The Hague Airport; Brussels South Charleroi; Liège Airport; Düsseldorf; Keulen/Bonn; Weeze 🚀; Frankfurt; Berlijn BER; München; Hamburg; Parijs Charles de Gaulle; Parijs Orly; Parijs-Beauvais 🚀; Londen Heathrow; London Gatwick; London Stansted; Dublin; Madrid-Barajas; Barcelona-El Prat; Málaga; Palma de Mallorca; Faro; Lissabon; Rome Fiumicino; Milaan Malpensa; Milaan Linate; Venetië Marco Polo; Nice; Zürich; Genève; Wenen; Praag; Boedapest; Warschau Chopin; Kopenhagen; Stockholm Arlanda; Athene; Istanbul

### D0605_01 – Noem een onderdeel van een huis of gebouw.
Granice: Gaat om vaste delen van het gebouw zelf, zoals constructie- of afwerkingsonderdelen; geen machines, geen soorten gebouwen en geen meubels of apparaten.
Odgovori: Dak; Muur; Vloer; Plafond; Fundering; Kelder; Zolder; Gevel; Raam; Deur; Trap; Schoorsteen; Dakgoot; Dakpan; Balk; Kolom; Pilaar; Vensterbank; Kozijn; Dorpel; Latei 🚀; Spant 🚀; Plint; Balkon; Hal; Gang; Dakkapel; Erker; Veranda; Stoep

### D0801_01 – Noem een gerecht dat in de oven gebakken of gegaard wordt en in de hele Benelux bekend is.
Granice: Alleen complete gerechten (ook taarten en gebak) die in de oven bereid worden; losse ingrediënten zoals kaas, groente of vlees alleen tellen niet.
Odgovori: Lasagne; Pizza; Appeltaart; Ovenschotel; Kip uit de oven; Quiche; Gehaktbrood; Aardappelgratin; Witloof met ham 🚀; Saucijzenbroodje; Gepofte aardappel; Kalkoen; Kwarktaart; Boterkoek 🚀; Cheesecake; Moussaka; Pasta al forno; Vol-au-vent; Croque monsieur; Brownie; Clafoutis; Tarte flambée
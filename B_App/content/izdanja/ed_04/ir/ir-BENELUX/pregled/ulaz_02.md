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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0304_02 – Noem een beroep of functie in de luchtvaart die je bij een vliegveld of vliegtuig tegenkomt, zoals bemanning, grondpersoneel of verkeersleiding.
Granice: Beroepen en functies die direct met vliegen of een luchthaven te maken hebben; geen vliegtuigbouwers, ontwerpers of administratieve functies op kantoor.
Odgovori: Piloot; Stewardess; Verkeersleider; Co-piloot; Vliegtuigmonteur; Grondpersoneel; Check-in medewerker; Beveiliger; Bagageafhandelaar; Brandweer luchthaven; Douanier; Vluchtdispatcher; Marshaller 🚀; Vogelbestrijder 🚀

### K0401_01 – Noem een kunstmatig meer of stuwmeer in de Benelux.
Granice: Alleen meren die door een dam of afsluiting zijn gemaakt; natuurlijke meren tellen niet.
Sumnjivo: preklapanje 0.33
Odgovori: IJsselmeer; Markermeer; Veluwemeer; Lauwersmeer; Ketelmeer; Lac de la Gileppe; Lac de Bütgenbach; Lac de Robertville; Lac d'Eau d'Heure; Lac de la Haute-Sûre; Lac de Vianden 🚀; Blankaart 🚀

### K0402_02 – Name een natuurlijke grot in België, Nederland of Luxemburg die voor toeristen opengesteld is
Granice: Alleen natuurlijke grotten; mergelgrotten, mijnen en andere door mensen gegraven gangen tellen niet; grotten buiten de Benelux tellen niet
Sumnjivo: malo odgovora (5)
Odgovori: Grotten van Han; Grotten van Remouchamps; Grotten van Hotton 🚀; Grotten van Comblain-au-Pont; Grotten van Walzin 🚀

### K0404_01 – Noem een bekend groot bos of bosgebied in België, Luxemburg of Nederland.
Granice: Genoemd bos, woud of bosgebied (ook bosrijke streek); losse bomen, onbenoemde bospercelen en parken tellen niet mee.
Odgovori: Zoniënwoud; Veluwe; Hallerbos; Drents-Friese Wold; Bambësch 🚀; Forêt d'Anlier 🚀; Forêt de Saint-Hubert; Oisterwijkse Bossen; Meerdaalwoud; Speulderbos

### K0404_02 – Noem een benoemde vallei of rivierdal in België, Luxemburg of Nederland.
Granice: Alleen benoemde valleien en rivierdalen (ook riviervallei); hele regio's, bergketens en heuvelruggen tellen niet mee.
Odgovori: Maasdal; Ourtevallei; Geuldal; Amblèvevallei; Vesdredal; Lessevallei; Scheldevallei; Leievallei; Demervallei; Dendervallei; Dommeldal 🚀; Attertal 🚀

### K0405_01 – Name een wild dier dat in de Benelux beschermd is of als bedreigd geldt.
Granice: Alleen wilde dieren, geen huisdieren of landbouwdieren. Telt als het dier in minstens één van BE, LU of NL wettelijk beschermd is of op een Rode Lijst als bedreigd staat.
Odgovori: Wolf; Otter; Europese bever; Gewone zeehond; Grijze zeehond 🚀; Zeearend; IJsvogel; Patrijs; Zandhagedis; Hazelworm; Kamsalamander; Rugstreeppad; Blauwe kiekendief; Grote hoefijzerneus; Ortolaan; Vroedmeesterpad 🚀

### K0405_02 – Name een beschermd natuurgebied, natuurpark of biosfeerreservaat in de Benelux dat geen nationaal park is.
Granice: Benoemde gebieden in BE, LU of NL. Geen nationale parken en geen brede regio's zoals "de Ardennen" of "de Veluwe".
Sumnjivo: malo odgovora (8)
Odgovori: Zwin 🚀; Kalmthoutse Heide; Hallerbos; Zuid-Limburg; Naturpark Mëllerdall 🚀; Drentsche Aa; Naturpark Our; Naturpark Öewersauer

### K0502_01 – Noem een stad buiten de Benelux in Europa die veel mensen uit België, Nederland of Luxemburg graag bezoeken voor een citytrip of weekendje weg.
Granice: Europese stad buiten België, Nederland en Luxemburg; geen land, geen regio en geen stad in de Benelux; alleen steden die als citytrip of weekendbestemming populair zijn.
Odgovori: Parijs; Londen; Berlijn; Barcelona; Rome; Praag; Wenen; Kopenhagen; Lissabon; Venetië; Madrid; Boedapest; Krakau 🚀; Dublin; Milaan; Florence; Keulen; Hamburg; München; Edinburgh; Stockholm; Porto; Athene; Sevilla; Valencia; Dubrovnik; Riga; Bordeaux; Nice; Lyon; Ljubljana 🚀

### K0601_01 – Noem een handgereedschap dat je in de tuin of op het veld gebruikt.
Granice: Alleen met de hand bediend; geen motorgereedschap of machines (ook geen tuinfrees, grasmaaier of bosmaaier). Geen tuinmeubels, slangen of kruiwagens.
Odgovori: schep; hark; spade; schoffel; snoeischaar; tuinschaar; troffel; gieter; handvork; zeis; sikkel; houweel; heggenschaar; handzaag; plantstok 🚀; wiedijzer 🚀

### K0602_02 – Noem een machine of voertuig dat op een boerderij of in de landbouw wordt gebruikt.
Granice: Voertuig of machine voor het werk op een landbouwbedrijf, zoals trekker, ploeg of maaidorser; geen handgereedschap.
Odgovori: Trekker; Maaidorser; Ploeg; Eg; Maaier; Veldspuit; Hooibalenpers; Vorkheftruck; Zaaimachine; Hooiwender 🚀; Mestschuiver 🚀

### K0603_01 – Noem een isolatie- of afdichtingsmateriaal dat in gebouwen in België, Nederland of Luxemburg wordt gebruikt om kou, warmte, geluid of water tegen te houden.
Granice: Alleen het materiaal zelf (geen merknaam, geen product zoals een raam of dakpan, geen gereedschap). Materiaal moet in minstens één van de drie landen in de bouw gebruikt worden.
Odgovori: Glaswol; Steenwol; Piepschuim; PUR-schuim; Siliconenkit; Bitumen; Cellulose; Kurk; Hennep; Perliet 🚀; Schapenwol 🚀

### K0603_02 – Noem een metaal of metaallegering die in de bouw, voor leidingen, daken of gereedschap wordt gebruikt.
Granice: Alleen het metaal of de legering als materiaal (geen kant-en-klaar product zoals een radiator, kozijn of dakgoot). Het moet in minstens één van de drie landen in de bouw, bij leidingen, daken of gereedschap gebruikt worden.
Sumnjivo: preklapanje 0.45
Odgovori: Staal; Koper; Zink; Aluminium; Lood; Gietijzer; Roestvrij staal; Messing; Brons; Chroomvanadium 🚀; Corten-staal 🚀

### K0604_01 – Noem een onderdeel van een deur of een raam.
Granice: Losse onderdelen van deuren en ramen (beslag, slot, kozijn, glas e.d.); niet de hele deur of het hele raam als geheel, ook geen muur of bevestigingsmateriaal.
Odgovori: Scharnier; Slot; Deurklink; Raamkruk; Glas; Kozijn; Brievenbus; Dorpel; Deurdranger; Cilinder; Sluitplaat; Rozet; Deurspion 🚀; Tochtstrip 🚀; Raamstijl; Glaslat; Deurblad; Veiligheidsketting; Raamsluiting

### K0605_01 – Name een soort gebouw, naar gebruik of vorm (bijv. woonhuis, kerk, fabriek).
Granice: Geen namen van één specifiek gebouw, geen bouwmaterialen en geen bouwplaatsmachines.
Odgovori: woonhuis; kerk; fabriek; school; ziekenhuis; kasteel; molen; station; kantoorgebouw; winkelpand; boerderij; stadhuis; museum; theater; hotel; garage; flatgebouw; loods; silo; abdij; watertoren; bibliotheek; markthal; kazerne; kubuswoning 🚀; grachtenpand 🚀

### K0605_02 – Name een brug, tunnel, dam, kering of grote weg die in België, Luxemburg of Nederland ligt.
Granice: Alleen grote bouwwerken zoals bruggen, tunnels, dammen, keringen en snelwegen; geen gewone straten en geen treinlijnen.
Sumnjivo: preklapanje 0.42
Odgovori: Erasmusbrug; Afsluitdijk; Oosterscheldekering; Maeslantkering; Zeelandbrug; Kennedytunnel; Brusselse Ring; E40; Coentunnel; IJtunnel; Waalbrug; Moerdijkbrug; Haringvlietdam; Sint-Annatunnel; Adolphebrug; A2; Liefkenshoektunnel; Leopold II-tunnel; Brouwersdam 🚀; Rode Brug 🚀

### K0606_01 – Noem een soort lamp of verlichtingsarmatuur die je in een woning kunt hebben.
Granice: Lampen en armaturen voor binnen in een woning (vaste en losse). Geen merknamen, geen lampen voor auto, straat of buiten, geen losse lampsoorten zonder functie in de woning.
Odgovori: Hanglamp; Plafondlamp; Plafonnière; Spot; Tafellamp; Vloerlamp; Wandlamp; Bureaulamp; Leeslamp; Kroonluchter; Gloeilamp; Halogeenlamp; Spaarlamp; TL-buis; Ledstrip; Nachtlampje; Schemerlamp; Lavalamp 🚀; Olielamp; Papieren lampion 🚀

### K0606_02 – Noem een soort wandafwerking of wanddecoratie die je op muren of plafonds in een woning kunt aanbrengen.
Granice: Afwerkingen en decoraties op muren en plafonds in woningen, zoals behang, pleisters, verf en wandkunst. Geen vloerbedekking, geen kleuren, geen losse meubels.
Odgovori: Behang; Fotobehang; Vinylbehang; Glasvezelbehang; Stucwerk; Spuitpleister; Spachtelputz; Sierpleister; Travertinstuc; Kalkverf; Muurverf; Structuurverf; Wandtegels; Lambrisering; Wandpaneel; Schilderij; Muurschildering; Wandkleed; Gobelin; Poster; Tadelakt 🚀; Trompe-l'oeil 🚀

### K0701_01 – Name een vakman die thuis iets komt repareren of installeren.
Granice: Beroepen waarbij iemand bij de klant thuis werkt aan reparatie of installatie van iets in of aan het huis; geen bedrijven, geen werk in fabriek of kantoor, geen schoonmakers of tuinmannen.
Odgovori: Loodgieter; Elektricien; Klusjesman; Schilder; Timmerman; Slotenmaker; Cv-monteur; Dakdekker; Tegelzetter; Glaszetter; Installateur; Ontstopper; Parketlegger; Stukadoor; Airco-monteur; Keukenmonteur; Apparatuurmonteur; Zonnepaneelinstallateur; Behanger 🚀; Rolluikenmonteur 🚀

### K0702_01 – Noem een veelvoorkomende ziekte of aandoening.
Granice: Bekende, alledaagse ziekten en aandoeningen, ook chronische; geen zeldzame syndromen, geen verwondingen en geen klachten zoals hoest of hoofdpijn.
Odgovori: griep; verkoudheid; diabetes; hoge bloeddruk; astma; migraine; hartinfarct; beroerte; kanker; depressie; hooikoorts; eczeem; maagzweer; reuma; artrose; longontsteking; bronchitis; oorontsteking; blindedarmontsteking; gordelroos 🚀; voetschimmel; hielspoor 🚀

### K0702_02 – Noem een medisch specialist, genoemd naar zijn vakgebied.
Granice: Artsen met een specialisatie, bijvoorbeeld hartarts; geen verpleegkundigen, geen huisarts en geen tandarts.
Odgovori: cardioloog; kinderarts; gynaecoloog; neuroloog; oogarts; huidarts; psychiater; uroloog; chirurg; orthopeed; KNO-arts; longarts; internist; anesthesist; radioloog; oncoloog; plastisch chirurg; orthodontist; reumatoloog; endocrinoloog; nefroloog; geriater 🚀; kaakchirurg 🚀
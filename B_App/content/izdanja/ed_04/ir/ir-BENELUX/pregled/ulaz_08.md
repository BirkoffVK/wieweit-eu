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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2003_02 – Noem een wilde vogel uit de vrije natuur in België, Nederland of Luxemburg die felle, opvallende kleuren heeft.
Granice: Vogels die vrij in de natuur leven; kooi-, volière-, zoo- en huisdiervogels tellen niet. Alleen de kleuren van de vogel zelf tellen, niet van zijn omgeving.
Odgovori: IJsvogel; Blauwe mees; Roodborst; Goudvink; Putter; Gaai; Bonte specht; Groene specht; Pimpelmees; Geelgors; Groenling; Roodstaart; Gele kwikstaart 🚀; Kruisbek; Appelvink; Blauwborst; Pestvogel 🚀

### K2004_01 – Noem een grote of wilde kat die je in een dierentuin in België, Nederland of Luxemburg kunt zien; geen huiskatten en geen andere roofdieren als hyena, hond of marterachtige.
Granice: 
Sumnjivo: preklapanje 0.31
Odgovori: Leeuw; Tijger; Luipaard; Jachtluipaard; Jaguar; Puma; Lynx; Sneeuwluipaard; Wildkat; Caracal; Ocelot; Manul 🚀; Serval 🚀

### K2005_01 – Noem een vlinder of nachtvlinder die je in de Benelux in de natuur of in een tuin kunt zien.
Granice: Telt alleen als soortnaam van een vlinder of nachtvlinder die in België, Nederland of Luxemburg voorkomt; geen geslachtsnaam, geen rupsen en geen andere insecten.
Odgovori: Koolwitje; Dagpauwoog; Kleine vos; Atalanta; Citroenvlinder; Distelvlinder; Koninginnenpage; Rouwmantel; Oranjetipje; Zwaluwstaart 🚀; Groot avondpauwoog 🚀; Icarusblauwtje; Keizersmantel; Nachtpauwoog; Hooibeestje

### K2006_01 – Noem een paardenras of pony die je in België, Luxemburg of Nederland kunt tegenkomen.
Granice: Elk erkend ras van paard of pony telt, ook als het maar in één van de drie landen wordt gefokt. Algemene namen zoals "paard" of "pony", kruisingen en andere dieren tellen niet.
Odgovori: Friese paard; Shetlander; Arabier; Appaloosa; Welsh pony; Haflinger; Ardenner; Belgisch trekpaard; Lipizzaner; Andalusiër; Engels volbloed; IJslander; Quarter Horse; Connemara; Gelderse paard; Hannoveraan; Oldenburger; Trakehner; Fjord; Percheron; Clydesdale; Shire; Mustang; Camargue 🚀; Suffolk Punch 🚀; Noriker; Holsteiner; Westfaler; Dartmoor; New Forest; Groninger paard; Zeeuws trekpaard; Boulonnais

### K2101_01 – Noem een fruitboom die in België, Luxemburg of Nederland in tuinen, boomgaarden of langs wegen groeit
Granice: Alleen bomen die eetbaar fruit geven; noten- en bessenstruiken en notenbomen tellen niet.
Odgovori: appelboom; perenboom; kersenboom; pruimenboom; abrikozenboom; perzikboom; moerbeiboom 🚀; kweepeerboom; mispelboom 🚀; vijgenboom

### K2102_01 – Noem een onkruid of wilde plant die vanzelf groeit in akkers, langs wegen en bermen of in tuinen in België, Luxemburg of Nederland.
Granice: Telt: plant die zonder inzaai opduikt in akkers, bermen, wegkanten of tuinen. Telt niet: bewust gekweekte tuinplanten, bloemen van bloemrijke weilanden en planten van heide, veen of moeras.
Odgovori: Paardenbloem; Brandnetel; Breedbladige weegbree; Klaproos; Canadese distel; Ridderzuring; Herderstasje; Zevenblad; Echte kamille; Wilde cichorei; Dovenetel; Kweek; Vogelmuur 🚀; Kleefkruid 🚀; Heermoes; Melganzenvoet; Straatgras; Bijvoet

### K2104_01 – Name een cactus of vetplant die mensen thuis als kamerplant houden.
Granice: Alleen cactussen en vetplanten (dikbladige, wateropslaande planten) die binnen of op het balkon worden gehouden; geen gewone bloemen, kruiden of planten die alleen buiten in de volle grond groeien.
Odgovori: Aloë vera; Vetplant; Kerstcactus; Vrouwentong; Opuntia; Echeveria; Agave; Kalanchoe; Paascactus; Mammillaria; Cereus; Echinopsis; Astrophytum; Sedum morganianum; Haworthia; Aloë variegata; Lithops 🚀; Ariocarpus 🚀; Gasteria

### K2105_01 – Name een peulvrucht of zaad dat in de Benelux als voedsel wordt geteeld of gebruikt.
Granice: Telt: peulvruchten, bonen, erwten, linzen en zaden van oliezaden of zaadgewassen die als voedsel dienen. Granen tellen niet mee.
Odgovori: Erwten; Bonen; Linzen; Kikkererwten; Witte bonen; Tuinbonen; Spliterwten; Sojabonen; Pinda's; Zonnebloempitten; Koolzaad; Lijnzaad; Pompoenpitten; Sesamzaad; Chiazaad; Lupinen 🚀; Hennepzaad 🚀; Mungbonen; Limabonen

### K2106_01 – Name een zachte bes die je vers eet of in jam verwerkt.
Granice: Zachte bessen en andere zachte vruchten die in België, Luxemburg of Nederland vers gegeten of tot jam verwerkt worden; geen noten en geen harde vruchten zoals appels of peren.
Sumnjivo: preklapanje 0.30
Odgovori: aardbei; framboos; druif; braam; bosbes; zwarte bes; rode bes; kruisbes 🚀; aalbes; moerbei 🚀

### K2106_02 – Name een struik die als haag of sierstruik in de tuin gebruikt wordt.
Granice: Struiken die in België, Luxemburg of Nederland als haag of sierstruik in tuinen en parken geplant worden; geen bomen, geen klimplanten en geen bloemen zonder houtige stam.
Odgovori: liguster; buxus; hulst 🚀; meidoorn; rododendron; hortensia; sering; roos; camellia; kardinaalsmuts 🚀; vuurdoorn; spierstruik

### K2202_01 – Noem een sterrenkundige of ruimtevaarder die in België, Luxemburg of Nederland geboren is of daar gewerkt heeft.
Granice: Alleen personen (geen instellingen, observatoria of ruimtevaartuigen); de band met de Benelux moet duidelijk zijn (geboorte, werk of studie daar).
Odgovori: Christiaan Huygens; Georges Lemaître; Jan Oort; Gerard Kuiper; Wubbo Ockels; André Kuipers; Frank De Winne; Jacobus Kapteyn; Willem de Sitter; Adolphe Quetelet; Maarten Schmidt; Dirk Frimout; Antonie Pannekoek; Eugène Delporte 🚀; Auguste Piccard 🚀; Pol Swings; Adriaan Blaauw; Ewine van Dishoeck

### K2203_01 – Noem een meetinstrument dat in de natuurkunde of het dagelijks leven gebruikt wordt om iets te meten.
Granice: Het moet een apparaat zijn dat een grootheid meet (zoals temperatuur, lengte, tijd, druk of stroom). Geen eenheid, geen meetwaarde en geen meetmethode.
Odgovori: thermometer; weegschaal; liniaal; meetlint; kompas; stopwatch; snelheidsmeter; kilometerteller; watermeter; gasmeter; elektriciteitsmeter; barometer; manometer; hygrometer; voltmeter; ampèremeter; multimeter; oscilloscoop; seismograaf; anemometer; regenmeter; tachometer; gradenboog; schuifmaat; micrometer; maatbeker; hoogtemeter; echolood; ademtester; Geigerteller 🚀; stappenteller 🚀

### K2204_01 – Name een Nobelprijswinnaar die bij mensen in de Benelux bekend is.
Granice: Telt: de naam van een persoon die ooit een Nobelprijs heeft gewonnen, in elke categorie, uit elk land; niet: alleen het jaar, de prijs of het land.
Odgovori: Albert Einstein; Marie Curie; Ernest Hemingway; Nelson Mandela; Martin Luther King; Moeder Teresa; Alexander Fleming; Barack Obama; Bob Dylan; Albert Camus; Gabriel García Márquez; Hermann Hesse; Dalai Lama; Aung San Suu Kyi; Albert Schweitzer; Al Gore; Malala Yousafzai; Pierre Curie; Max Planck; Niels Bohr; Erwin Schrödinger; Thomas Mann; Rudyard Kipling; Maurice Maeterlinck; Willem Einthoven; Hendrik Lorentz; Pieter Zeeman; Jan Tinbergen; Kofi Annan; Toni Morrison; Winston Churchill 🚀; Tobias Asser 🚀; Heike Kamerlingh Onnes; Jacobus van 't Hoff; Christiaan Eijkman; Gerard 't Hooft; Simon van der Meer; Tjalling Koopmans; Frits Zernike; Christian de Duve; Ilya Prigogine; Werner Heisenberg; Jules Bordet; Corneille Heymans; Auguste Beernaert; Henri La Fontaine; Martinus Veltman

### K2205_01 – Noem een natuurramp uit de Benelux die vele mensen nog kennen
Granice: Telt: benoemde gebeurtenis (vloed, aardbeving, droogte) of een natuurrampsoort die in België, Luxemburg of Nederland heeft plaatsgevonden. Telt niet: brand door mensen, ongeval, oorlog of een gewone storm, die bij de andere vraag hoort.
Sumnjivo: malo odgovora (8)
Odgovori: Watersnoodramp; Sint-Elisabethsvloed; Allerheiligenvloed 🚀; Sint-Felixvloed; Droogte 1976; Maas-hoogwater 1995; Overstroming Vesdre 2021; Aardbeving Roermond 1992 🚀

### K2205_02 – Noem een storm of wind uit de Benelux die bij de mensen bekend is door zijn naam
Granice: Telt: een door een weerdienst of de media gegeven naam van een storm die in België, Luxemburg of Nederland heeft huisgehouden, of een regionale windnaam uit deze landen. Telt niet: gewone weersomstandigheden zoals regen, mist of vorst, en stormen zonder eigen naam.
Sumnjivo: malo odgovora (8)
Odgovori: Storm Kyrill; Storm Lothar 🚀; Storm Xaver; Storm Eunice; Storm Ciara; Storm Herwart 🚀; Storm Ciaran; Oostenwind

### K2206_01 – Noem een vlakke meetkundige figuur (tweedimensionaal), zoals je die op papier tekent of in alledaagse vormen ziet.
Granice: Alleen platte figuren met een omtrek; geen 3D-figuren zoals kubus, bol of piramide, en geen losse lijnen, punten of hoeken.
Odgovori: vierkant; cirkel; driehoek; rechthoek; ruit; ovaal; hart; ster; parallellogram; trapezium; vijfhoek; zeshoek; achthoek; halve cirkel; kruis; ellips; halve maan 🚀; negenhoek 🚀

### K2301_01 – Name een minister van Buitenlandse Zaken van Nederland, België of Luxemburg uit de twintigste eeuw. Ook wie later premier werd telt; alleen de functie van minister van Buitenlandse Zaken telt, niet van andere ministeries.
Granice: 
Odgovori: Paul-Henri Spaak; Joseph Luns; Joseph Bech; Max van der Stoel; Hans van den Broek; Hans van Mierlo; Pierre Harmel; Gaston Thorn; Willy Claes; Karel De Gucht; Johan Willem Beyen 🚀; Jacques Poos 🚀

### K2302_01 – Name een oorlog, slag of beleg uit de geschiedenis die in België, Luxemburg of Nederland plaatsvond of de regio direct trof.
Granice: Benoemde oorlog, slag of beleg met vaste naam; op het grondgebied van de Benelux of met directe gevolgen voor de regio. Geen algemene begrippen zonder naam (bijv. "de oorlog") en gevechten die de regio niet raakten.
Odgovori: Tweede Wereldoorlog; Eerste Wereldoorlog; Slag bij Waterloo; Tachtigjarige Oorlog; Slag bij Ieper; Ardennenoffensief; Slag om Arnhem; Napoleontische Oorlogen; Guldensporenslag; Frans-Hollandse Oorlog; Engels-Nederlandse Oorlogen; Beleg van Leiden; Duitse inval in Nederland, België en Luxemburg; Spaanse Successieoorlog; Slag bij Nieuwpoort; Slag om de Schelde; Slag bij Oudenaarde; Slag bij Passendale; Slag bij Heiligerlee; Slag bij Ramillies; Slag bij Neerwinden; Slag bij Fleurus; Slag bij Scheveningen; Beleg van Antwerpen; Boerenkrijg; Dertigjarige Oorlog; Slag bij Woeringen 🚀; Tiendaagse Veldtocht 🚀

### K2303_01 – Name een officieel document of vergunning die een overheid in België, Luxemburg of Nederland afgeeft.
Granice: Uitgegeven door een overheidsinstantie (staat, gemeente, provincie, regio, kadaster); geen privédocumenten, contracten of facturen en geen ministeries zelf.
Odgovori: Paspoort; Identiteitskaart; Rijbewijs; Geboorteakte; Huwelijksakte; Uittreksel uit het bevolkingsregister; Bouwvergunning; Omgevingsvergunning; Verblijfsvergunning; Visum; Parkeervergunning; Kapvergunning 🚀; Kentekenbewijs; Kiezerskaart; Verklaring omtrent gedrag; Kadastraal uittreksel 🚀

### K2304_01 – Noem een hervormer of revolutionair die de samenleving of de politiek in de Benelux heeft veranderd.
Granice: Telt: historische personen die met hun ideeën, beweging, wetgeving of politieke omwenteling de maatschappij of het staatsbestel van (een deel van) de Benelux hebben veranderd, ook als ze elders geboren zijn. Telt niet: heersers (koningen, hertogen, graven, enz.), vrouwen als aparte categorie zijn wel toegestaan, en personen die alleen kunst, wetenschap of sport beoefenden.
Odgovori: Desiderius Erasmus; Multatuli; Robert Schuman; Johan Rudolph Thorbecke; Pieter Jelles Troelstra; Ferdinand Domela Nieuwenhuis; Paul-Henri Spaak; Hugo de Groot; Adolf Daens; Émile Vandervelde; Louis de Potter 🚀; Joan Derk van der Capellen tot den Pol 🚀; Pieter Cort van der Linden
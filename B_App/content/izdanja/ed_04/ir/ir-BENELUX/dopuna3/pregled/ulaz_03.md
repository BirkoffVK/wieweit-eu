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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\dopuna3\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31902_01 – Noem een bekende wintersporter uit Nederland, België of Luxemburg.
Granice: Echte, bekende topsporters uit de sneeuw- of ijssport (zoals schaatsen, shorttrack, skiën, snowboarden of biatlon); geen trainers, teams of bonden en geen sporters die alleen in het buitenland bekend zijn.
Odgovori: Sven Kramer; Ireen Wüst; Ard Schenk; Marianne Timmer; Suzanne Schulting; Bart Swings; Yara van Kerkhof; Kjeld Nuis; Irene Schouten; Erben Wennemars 🚀; Sjinkie Knegt; Jorien ter Mors; Hanne Desmet 🚀; Jan Blokhuijsen; Thijs Govaerts

### D31904_01 – Noem een atletiekonderdeel (baan, veld of weg) dat je kent.
Granice: Elke gangbare loop-, sprong-, worp- of wegdiscipline van de atletiek, ook binnenshuis of als estafette; geen specifieke wedstrijd, persoon of record.
Odgovori: 100 meter; marathon; hoogspringen; speerwerpen; polsstokhoogspringen; tienkamp; kogelstoten; 400 meter horden; 4x100 meter estafette; snelwandelen 🚀; hamerslingeren 🚀

### D31904_02 – Noem een zwemmer of zwemster die op de Olympische Spelen of een groot internationaal toernooi heeft gezwommen.
Granice: Echte wedstrijdzwemmers die uit België, Luxemburg of Nederland komen of daar sterk vertegenwoordigd waren; geen trainers, commentatoren of recreatieve zwemmers.
Sumnjivo: preklapanje 0.40
Odgovori: Pieter van den Hoogenband; Inge de Bruijn; Ranomi Kromowidjojo; Sharon van Rouwendaal; Fred Deburghgraeve 🚀; Femke Heemskerk; Fanny Lecluyse; Kira Toussaint; Arno Kamminga; Raphaël Stacchiotti 🚀

### D31906_01 – Noem een motorcoureur uit Nederland, België of Luxemburg die in de wegrace of circuitrace is uitgekomen.
Granice: Renners in wegrace of circuitrace (zoals WK-, GP- of Superbike-races). Motorcross, enduro en auto- of rallycoureurs tellen niet.
Sumnjivo: malo odgovora (5)
Odgovori: Michael van der Mark 🚀; Joël Smets 🚀; Hans Spaan; Boet van Dulmen; Jasper Iwema

### D31906_02 – Noem een wielrenner uit Nederland, België of Luxemburg die de Tour de France heeft gereden.
Granice: Renners met een Benelux-nationaliteit die minstens één keer aan de Tour de France hebben deelgenomen. Renners uit andere landen tellen niet.
Odgovori: Eddy Merckx; Joop Zoetemelk; Jan Janssen; Philippe Gilbert; Tom Boonen; Wout van Aert; Remco Evenepoel; Andy Schleck; Charly Gaul 🚀; Lucien Van Impe; Roger De Vlaeminck; Gerrie Knetemann; Bauke Mollema; Freddy Maertens; Wim van Est 🚀

### D32002_01 – Noem een groot hondenras.
Granice: Elk hondenras dat bekendstaat als groot of reusachtig telt; kruisingen en mixen tellen niet, en kleine of middelgrote rassen tellen niet.
Odgovori: Sint-Bernard; Duitse dog; Rottweiler; Duitse herder; Newfoundlander; Engelse mastiff; Berner sennenhond; Bordeauxdog; Leonberger; Bullmastiff; Cane corso; Pyreneese berghond; Ierse wolfshond; Bloodhound; Schotse hertshond; Russische wolfshond; Grote Zwitserse sennenhond; Neapolitaanse mastiff; Spaanse mastiff; Tibetaanse mastiff; Kuvasz; Anatolische herder; Kangal; Komondor 🚀; Boerboel 🚀; Dogo Argentino; Groenlandse hond; Beauceron; Hovawart

### D32004_01 – Noem een vogel die in het wild in Afrika leeft en die je in een dierentuin in België, Nederland of Luxemburg kunt zien.
Granice: Alleen vogels die in het wild in Afrika voorkomen; ook vogels die in Afrika én elders voorkomen tellen mee; geen huisdieren als kip of kanarie.
Sumnjivo: preklapanje 0.36
Odgovori: Struisvogel; Flamingo; Afrikaanse pinguïn; Nijlgans; Kroonkraanvogel; Toerako; Heilige ibis; Marabou; Neushoornvogel; Secretarisvogel 🚀; Hamerkop 🚀

### D32101_01 – Noem een boom of struik die in het voorjaar bloeit en bekend is om zijn bloesem.
Granice: Telt elke boom of struik die in het voorjaar (maart tot en met mei) opvallend bloeit; geen kruiden, geen losse bloemen en geen bomen die vooral in de zomer of herfst bloeien.
Odgovori: Kersenboom; Appelboom; Pereboom; Paardenkastanje; Magnolia; Rododendron; Seringen; Meidoorn; Forsythia; Amandelboom; Pruimenboom; Abrikozenboom; Perzikboom; Sleedoorn; Hazelaar; Wilg; Sneeuwbal; Vogelkers; Sierappel; Goudenregen; Spierstruik; Kornoelje 🚀; Judasboom 🚀; Els; Sneeuwbes

### D32103_01 – Noem een giftige wilde paddenstoel die in het bos groeit.
Granice: Telt elke wilde paddenstoel die in het bos van België, Luxemburg of Nederland groeit en giftig is bij eten, ook als die dodelijk is; niet: eetbare paddenstoelen, gekweekte paddenstoelen of paddenstoelen die alleen onsmakelijk zijn.
Sumnjivo: malo odgovora (7)
Odgovori: Groene knolzwam; Vliegenzwam; Witte knolamaniet; Panthercap 🚀; Zwavelkopje; Duivelsboleet 🚀; Rosse vezelkop

### D32106_01 – Noem een wild fruit dat aan een wilde struik of boom in de natuur groeit.
Granice: Telt: bessen, pruimen, appels, peren en andere vruchten van wilde of half-wilde struiken en bomen in België, Luxemburg of Nederland, ook de wilde soorten van bekende vruchten. Telt niet: noten, gekweekt fruit uit de tuin of fruitteelt en vruchten van kruiden.
Sumnjivo: preklapanje 0.35
Odgovori: Braam; Vlierbes; Rozenbottel; Blauwe bosbes; Framboos; Meidoorn; Sleedoorn; Duindoorn; Lijsterbes; Wilde appel; Kornoelje; Vogelkers; Wilde peer; Veenbes; Liguster; Gelderse roos 🚀; Sporkenhout 🚀

### D32203_01 – Noem een beroemde natuurkundige of scheikundige uit België, Nederland of Luxemburg.
Granice: Tellen mee: wetenschappers die in natuurkunde of scheikunde werkten en in België, Nederland of Luxemburg geboren zijn of er het grootste deel van hun werk deden. Niet mee tellen: wiskundigen of sterrenkundigen zonder natuurkundig werk en buitenlandse wetenschappers zonder band met de Benelux.
Odgovori: Christiaan Huygens; Hendrik Lorentz; Simon Stevin; Johannes Diderik van der Waals; Heike Kamerlingh Onnes; Pieter Zeeman; Jacobus van 't Hoff; Peter Debye; Gerard 't Hooft; Martinus Veltman; François Englert; Ernest Solvay; Ilya Prigogine 🚀; Hendrik Casimir 🚀; Frits Zernike; Samuel Goudsmit; George Uhlenbeck

### D32301_01 – Noem een politieke partij uit België, Luxemburg of Nederland, nu of vroeger.
Granice: Telt elke partij die in een van de drie landen actief is of was; geen politieke bewegingen, personen of coalities.
Odgovori: VVD; PvdA; CDA; D66; PVV; SP; GroenLinks; N-VA; Vlaams Belang; CD&V; Open Vld; Vooruit; Groen; PS; MR; PTB; Ecolo; Les Engagés; CSV; LSAP; DP; Déi Gréng; ADR; Déi Lénk; CHU; ARP; SDAP; CPN; LPF; ChristenUnie; SGP; PvdD 🚀; BBB; Volt; DENK; JA21; Forum voor Democratie; 50PLUS; Piratenpartij 🚀; Volksunie; Rassemblement Wallon; Centrumdemocraten

### D32305_01 – Noem iets dat voor het eerst in de Oudheid is gemaakt of gebouwd.
Granice: Alleen dingen die voor het eerst in de Oudheid (ruwweg tot ca. 500 na Chr.) zijn gemaakt of gebouwd; geen uitvindingen uit latere eeuwen en geen begrippen of gebeurtenissen zoals democratie of de Olympische Spelen.
Odgovori: Piramide; Colosseum; Wiel; Aquaduct; Romeinse weg; Munt; Papyrus; Kalender; Spijkerschrift; Watermolen; Thermen; Riool; Vloerverwarming 🚀; Antikythera-mechanisme 🚀

### D32306_01 – Noem een speelgoed, spel of kinderrage die sinds 1960 in België, Luxemburg of Nederland bekend of populair was.
Granice: Telt: speelgoed, gezelschapsspellen, handspellen of kindermodes die sinds 1960 in de Benelux populair waren. Telt niet: sporten, boeken, tv-programma's, films en figuren uit strips.
Odgovori: Lego; Duplo; Playmobil; Barbie; Rubik's kubus; Tamagotchi; Pokémonkaarten; Fidget spinner; Yoyo; Knikkers; Hoelahoep; Monopoly; Stratego; Sjoelen 🚀; Furby 🚀; Loom-bandjes

### D32402_01 – Noem gebaren die in de Benelux dagelijks gebruikt worden om iets duidelijk te maken.
Granice: Alleen handen- of lichaamsgebaren met een vaste, duidelijke betekenis die in België, Luxemburg of Nederland gewoon gebruikt worden; geen gesproken woorden en geen gebarentaal van dove mensen.
Odgovori: Duim omhoog; Schouderophalen; Knikken; Hoofd schudden; Zwaaien; Wijsvinger op de lippen; Duim omlaag; Handen gevouwen; Wenken met de vinger; Hand opsteken als stopteken; Vinger tegen het voorhoofd tikken; Gekruiste vingers; Duim en wijsvinger tot een cirkel; Hand achter het oor; Hand op de borst; Hand voor het hoofd slaan; Hand langs de keel 🚀; Op het horloge tikken; Middelvinger opsteken; Oog naar oog wijzen met twee vingers; Neus aantikken 🚀

### D32405_01 – Noem een internationaal woord dat in Nederland, België en Luxemburg op dezelfde manier wordt gebruikt.
Granice: Telt: een woord dat in alle drie Benelux-landen begrepen wordt en ook in veel andere landen vrijwel hetzelfde klinkt of geschreven wordt; telt niet: Nederlandse woorden die alleen in het Nederlands bestaan, of woorden die in een van de landen een andere betekenis hebben.
Odgovori: taxi; hotel; pizza; bus; restaurant; computer; metro; camping; museum; film; café; internet; sofa 🚀; okay 🚀

### D30104_01 – Noem een bergketen of heuvelrug in de Benelux.
Granice: Alleen namen van bergketens, heuvelruggen of stuwwallen (zoals de Ardennen of de Utrechtse Heuvelrug); geen losse toppen, heuvels of polders.
Sumnjivo: kratak popis (4), preklapanje 0.75 sa 04.04.205 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Ardennen; Utrechtse Heuvelrug; Veluwe 🚀; Hertogenwald 🚀
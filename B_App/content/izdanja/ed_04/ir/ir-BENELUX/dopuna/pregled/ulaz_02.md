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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0804_01 – Noem een meubel of beddengoed dat in een slaapkamer hoort.
Granice: Telt: meubels en beddengoed die in een slaapkamer thuishoren. Telt niet: keukenmeubels, woonkamermeubels, badkamerspullen en winkelketens.
Odgovori: Bed; Matras; Dekbed; Kussen; Laken; Hoeslaken; Dekbedovertrek; Kussensloop 🚀; Kledingkast; Nachtkastje; Ladekast; Boxspring; Lattenbodem; Hemelbed 🚀; Kinderbed; Stapelbed; Ledikant; Sprei; Deken

### D0901_01 – Noem een pizzatopping die in België, Luxemburg of Nederland populair is.
Granice: Alleen ingrediënten die op een pizza worden gelegd. Geen pizzanamen, gerechten of sauzen als basis (zoals tomatensaus).
Odgovori: Champignons; Ham; Salami; Mozzarella; Ananas; Paprika; Ui; Olijven; Pepperoni; Tonijn; Spek; Kip; Döner; Gehakt; Tomaat; Ansjovis; Gorgonzola; Feta; Rucola; Kappertjes; Artisjok; Maïs; Broccoli; Spinazie; Chorizo; Ricotta; Basilicum; Oregano; Jalapeño; Knoflook; Frieten 🚀; Sambal 🚀

### D0902_01 – Noem een vleesstuk of vleesdeel van rund, varken of gevogelte.
Granice: Alleen benoemde stukken of delen die je bij de slager of in de supermarkt kunt kopen (bijvoorbeeld biefstuk of kipfilet); geen gerechten, geen worst of vleeswaren, geen lams-, kalfs- of wildvlees.
Sumnjivo: preklapanje 0.33
Odgovori: Biefstuk; Kipfilet; Kippenvleugel; Ossenhaas; Entrecote; Rosbief; Varkenshaas; Karbonade; Kotelet; Spareribs; Kipdij; Kippenbout; Kalkoenfilet; Ribstuk; Lende; Buikspek; Ossenstaart 🚀; Onglet 🚀

### D0903_01 – Noem een traditioneel stoof- of vleesgerecht uit België, Nederland of Luxemburg.
Granice: Hoofdgerechten met vlees of een stoofpot die traditioneel zijn in een van de drie landen; geen snacks en geen gerechten waarin aardappel de hoofdingrediënt is.
Odgovori: Stoverij; Carbonade; Waterzooi; Gehaktballen in tomatensaus; Gehaktbal; Filet américain; Vol-au-vent; Boulettes liégeoises; Hazenpeper 🚀; Judd mat Gaardebounen 🚀

### D1002_01 – Noem een sportwagenmodel dat in België, Luxemburg en Nederland bekend is.
Granice: Alleen straatlegale sportwagens, als modelnaam of als merk met model. Geen racewagens zoals Formule 1-auto's of Le Mans-prototypes, en geen merknaam zonder model.
Odgovori: Porsche 911; Chevrolet Corvette; Mazda MX-5; Ford Mustang; Ferrari Testarossa; Toyota Supra; Nissan GT-R; Lamborghini Countach; Lamborghini Aventador; Ferrari F40; BMW M3; Audi R8; Lotus Elise; Mercedes-AMG GT; Porsche 718 Cayman; Alpine A110 🚀; Honda NSX 🚀

### D1101_01 – Noem medische instrumenten of apparaten die je in een artsenpraktijk kunt tegenkomen.
Granice: Alleen instrumenten en apparaten. Geen medicijnen, verbandmiddelen, behandelingen, meubels of ruimtes.
Odgovori: Stethoscoop; Bloeddrukmeter; Thermometer; Otoscoop; Oftalmoscoop; Reflexhamer 🚀; Stemvork 🚀; Tongspatel; Pincet; Scalpel; Spiegel; Elektrocardiograaf; Echoapparaat; Pulsoximeter; Spirometer; Bloedglucosemeter; Defibrillator; Infuuspomp; Autoclaaf; Weegschaal; Naaldhouder

### D1103_01 – Noem een beroep in de gezondheidszorg, zoals een arts of verpleegkundige.
Granice: Alleen beroepen van mensen die in de zorg werken. Geen medische specialismen (zoals cardiologie), geen instellingen (zoals ziekenhuis) en geen beroepen buiten de zorg.
Odgovori: Arts; Verpleegkundige; Tandarts; Apotheker; Fysiotherapeut; Verloskundige; Psycholoog; Logopedist; Diëtist; Osteopaat; Ergotherapeut; Radiograaf; Optometrist; Podoloog; Chiropractor; Zorgkundige; Ambulancemedewerker; Praktijkassistente; Cardiotechnicus 🚀; Mondhygiënist 🚀; Oefentherapeut; Audicien; Biomedisch analist

### D1502_01 – Noem iets dat leerlingen in hun gymtas meenemen voor de gymles.
Granice: Spullen die een leerling bij zich heeft voor de gymles op school, in de gymtas of sporttas; geen schoolboeken of schrijfspullen en geen kleding die iemand al draagt.
Sumnjivo: preklapanje 0.30
Odgovori: Gymschoenen; Gymkleding; Sportshirt; Sportbroek; Sportsokken; Handdoek; Drinkfles; Deodorant; Douchegel 🚀; Zweetbandje 🚀

### D1701_01 – Noem een kerstlied dat je in Nederland, België of Luxemburg rond kerst hoort.
Granice: Titel van een lied dat met Kerstmis gezongen of gespeeld wordt; geen artiestennamen, albums of kerstfilms. Vertalingen van dezelfde titel tellen als alias.
Sumnjivo: malo odgovora (9)
Odgovori: Stille Nacht; Jingle Bells; All I Want for Christmas Is You; White Christmas; O Denneboom; Last Christmas 🚀; Rudolf het rode rendier; We Wish You a Merry Christmas; Kling, klokje, kling 🚀

### D1703_01 – Noem een jong dier dat je in het voorjaar in België, Luxemburg of Nederland kunt zien.
Granice: Telt zijn jonge dieren van boerderij- of wilde dieren die in het voorjaar geboren worden of dan te zien zijn; volwassen dieren en andere dieren of dingen tellen niet.
Odgovori: Lammetje; Kalfje; Veulen; Biggetje; Kuiken; Eendje; Gansje; Konijntje; Haasje 🚀; Reekalf; Vosje; Dasje 🚀; Ooievaarsjong; Kikkervisje; Merelkuiken; Duiventje; Hertenkalf; Geitenjong; Katje; Hondje; Jonge mus; Vogelkuiken

### D1801_01 – Noem voetbalclubs uit België, Nederland of Luxemburg die bekend zijn om hun gestreepte shirts.
Granice: Alleen clubs waarvan het wedstrijdshirt duidelijke strepen heeft als kenmerk; de clubnaam tellen, geen losse kleuren of sponsorshirts zonder strepen.
Sumnjivo: malo odgovora (8)
Odgovori: Ajax; Club Brugge; Willem II; Sparta Rotterdam; FC Utrecht; FC Groningen; Cercle Brugge 🚀; NAC Breda 🚀

### D1803_01 – Noem een eten of drinken dat fans tijdens een voetbalwedstrijd in België, Luxemburg of Nederland kopen of nuttigen.
Granice: Telt: eten of drinken dat in of rond het stadion verkocht of door fans meegenomen wordt in een van de drie landen; telt niet: restaurantgerechten, maaltijden die alleen thuis worden gegeten en algemene categorieën zonder concreet product.
Sumnjivo: preklapanje 0.31
Odgovori: Friet; Frikandel; Bitterbal; Kroket; Hamburger; Hotdog; Worst; Bier; Frisdrank; Koffie; Chips; Saucijzenbroodje; Gehaktbal; Stoofvleesbroodje 🚀; Gromperekichelcher 🚀; Mayonaise

### D1804_01 – Noem een land waarvan het nationale voetbalelftal ooit op een WK-eindronde heeft gespeeld.
Granice: Telt elk land (of historisch land) waarvan het nationale team minstens één WK-eindronde voor mannen heeft gehaald. Alleen eindrondes tellen, geen kwalificaties en geen clubteams.
Sumnjivo: preklapanje 0.43
Odgovori: Brazilië; Duitsland; Argentinië; Italië; Frankrijk; Engeland; Spanje; Nederland; België; Uruguay; Mexico; Portugal; Verenigde Staten; Japan; Zuid-Korea; Zweden; Zwitserland; Oostenrijk; Kroatië; Denemarken; Polen; Chili; Colombia; Marokko; Kameroen; Nigeria; Ghana; Senegal; Australië; Canada; Rusland; Tsjechië; Tsjechoslowakije; Joegoslavië; Servië; Hongarije; Roemenië; Bulgarije; Griekenland; Schotland; Noorwegen; Ierland; Saoedi-Arabië; Iran; China; Egypte; Algerije; Tunesië; Ivoorkust; Zuid-Afrika; Togo; Qatar; Costa Rica; Honduras; El Salvador; Haïti; Jamaica; Trinidad en Tobago; Cuba 🚀; Ecuador; Peru; Paraguay; Bolivia; Noord-Korea; Nieuw-Zeeland; Bosnië en Herzegovina; Nederlands-Indië 🚀; Congo (DR)

### D1901_01 – Noem een Olympische medaillewinnaar uit België, Luxemburg of Nederland.
Granice: Elke sporter uit België, Luxemburg of Nederland die ooit een medaille won op de Olympische Spelen (zomer of winter, in elk jaar). Paralympische medailles en wereldkampioenschappen tellen niet mee.
Odgovori: Fanny Blankers-Koen; Anton Geesink; Epke Zonderland; Pieter van den Hoogenband; Inge de Bruijn; Marianne Vos; Sven Kramer; Ireen Wüst; Dorian van Rijsselberghe; Nafi Thiam; Anky van Grunsven 🚀; Josy Barthel 🚀; Ranomi Kromowidjojo

### D1903_01 – Noem een kledingstuk of accessoire dat je specifiek bij het sporten draagt.
Granice: Telt elk kledingstuk of accessoire dat vooral bij sport hoort, ook schoenen en beschermers. Geen merknamen en geen gewone kleding die je ook buiten het sporten draagt, zoals een spijkerbroek of een gewone trui.
Sumnjivo: preklapanje 0.30
Odgovori: Sportschoenen; Sportbroek; Trainingspak; Sportshirt; Sportbeha; Zweetband; Polsband; Sportsokken; Zwembroek; Badmuts; Zwembril; Fietshelm; Wielrenshirt; Windjack; Skibroek; Compressiekousen; Kniebrace; Handschoenen; Hoofdband; Suspensoir 🚀; Handbandage 🚀

### D1904_01 – Noem een soort plek waar je in België, Nederland of Luxemburg kunt zwemmen.
Granice: Het gaat om soorten plekken, zoals zwembad of meer. Namen van specifieke zwembaden, meren of stranden tellen niet.
Odgovori: zwembad; strand; zee; meer; rivier; plas; openluchtzwembad; zwemhal; natuurzwembad; zwemvijver; waterpark; stuwmeer 🚀; zandwinplas 🚀

### D1905_01 – Noem een balsport die je op het strand of in het zand speelt.
Granice: Telt alleen balsporten die op zand gespeeld worden; sporten met racket, batje, stick, club of slagstok tellen niet mee.
Sumnjivo: malo odgovora (5)
Odgovori: Beachvolleybal; Beachvoetbal; Beachhandbal 🚀; Beachrugby 🚀; Beachbasketbal

### D2001_01 – Noem een reptiel of amfibie die in het wild leeft in België, Luxemburg of Nederland.
Granice: Telt elke kikker, pad, salamander, slang of hagedis die blijvend in de natuur van België, Luxemburg of Nederland voorkomt; geen dieren uit dierentuinen, terraria of huishoudens.
Odgovori: Gewone pad; Bruine kikker; Groene kikker; Ringslang; Adder; Zandhagedis; Hazelworm 🚀; Alpenwatersalamander; Vroedmeesterpad 🚀; Boomkikker; Rugstreeppad; Gladde slang; Levendbarende hagedis; Kamsalamander; Vuursalamander; Poelkikker; Meerkikker; Heikikker; Knoflookpad; Kleine watersalamander

### D2006_01 – Noem een kattenras.
Granice: Elk erkend kattenras telt, alleen de rasnaam. Een gewone huiskat zonder ras of een kruising telt niet.
Odgovori: Perzische kat; Siamees; Maine Coon; Britse korthaar; Ragdoll; Sphynx 🚀; Bengaal; Scottish Fold 🚀; Noorse boskat; Abessijn; Birmaan; Russisch blauw; Devon Rex; Exotische korthaar; Cornish Rex; Burmees; Somalische; Chartreux; Turkse Van; Balinees; Oriëntaalse korthaar

### D2103_01 – Noem een giftige wilde paddenstoel die in het bos groeit.
Granice: Alleen wilde paddenstoelen die giftig of dodelijk giftig zijn en in de bossen van België, Luxemburg of Nederland voorkomen; geen eetbare soorten en geen gekweekte champignons.
Sumnjivo: malo odgovora (6)
Odgovori: Vliegenzwam; Groene knolamaniet; Witte knolamaniet; Panterzwam; Duivelsboleet 🚀; Gewone zwavelkop 🚀
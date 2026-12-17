# Pregled kandidata (Sonnet agent) – korak 5

Igra: the WHOLE continent game "Europe and the Americas": questions must work for players from every European and American country in every language – never about one country, region or language. Answers come from all of Europe and both Americas.
Jezik igre: English.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_01 – Name a city or large town that lies directly on a river
Granice: Only cities or large towns that lie directly on a river; not villages, regions or countries, and not cities near a river without touching it
Sumnjivo: preklapanje 0.43
Odgovori: London; Paris; Vienna; Budapest; Rome; Prague; Cologne; Saint Petersburg; Moscow; Lisbon; New Orleans; Berlin; Hamburg; Frankfurt; Florence; Seville; Lyon; Warsaw; Kyiv; Belgrade; Glasgow; Dublin; Quebec City; Montreal; Ottawa; St. Louis; Antwerp; Porto; Dresden 🚀; Basel; Bordeaux; Zaragoza; Kraków; Zagreb; Bratislava; Newcastle upon Tyne; Oxford; Memphis; Pittsburgh; Cincinnati; Louisville; Detroit; Sacramento; Portland; Manaus; Asunción; Rosario; Koblenz; Verona; Pisa; Turin; Ghent; Rotterdam; Bremen; Mainz; Volgograd; Kazan; Rostov-on-Don; Riga; Sarajevo; Kaliningrad 🚀; Edmonton; Calgary; Winnipeg; Mannheim; Magdeburg; Regensburg; Passau; Linz; Ulm; Limerick; Santa Fe; Hanover; Nizhny Novgorod; Samara; Astrakhan; Dnipro; Ljubljana; Bucharest; Vilnius; Shreveport

### K0101_02 – Name a river in North, Central or South America
Granice: Any river in North, Central or South America, any size; not lakes, canals, straits or rivers in Europe, Asia or Africa
Odgovori: Amazon; Mississippi; Ohio; Rio Grande; Missouri; Yukon; St. Lawrence; Orinoco; Colorado; Columbia; Hudson; Mackenzie; Paraná; Paraguay; Uruguay; Magdalena; Río Negro; Madeira; São Francisco; Tennessee; Arkansas; Potomac; Delaware; Fraser; Red River; Illinois; Xingu; Yellowstone; Snake 🚀; Tocantins; Susquehanna; Platte; Connecticut; Nelson; Churchill; Peace; Athabasca; Usumacinta; San Juan; Cauca; Caroní; Essequibo; Marañón; Ucayali; Tapajós; Putumayo; Meta; Pilcomayo; Biobío; Chubut; Brazos; Pecos; Cumberland; Sacramento; Willamette; Doce; Saint John; Suriname; Porcupine 🚀; Kuskokwim; Purus; Japurá; Napo; Guaviare; Bermejo; Salado; Maule; Atrato; Oyapock; Maroni; Parnaíba; Paraíba do Sul

### K0102_01 – Name a city in North, Central or South America (Caribbean included) with more than 500,000 inhabitants; the city's metropolitan area counts as the city, and smaller towns do not count.
Granice: 
Odgovori: New York City; Los Angeles; Chicago; Houston; Phoenix; Philadelphia; San Antonio; San Diego; Dallas; San Jose; San Francisco; Austin; Jacksonville; Fort Worth; Columbus; Charlotte; Indianapolis; Seattle; Denver; Washington, D.C.; Boston; Nashville; Detroit; Oklahoma City; Las Vegas; Memphis; Louisville; Portland; Baltimore; Milwaukee; Albuquerque; Tucson; Fresno; Sacramento; Mesa 🚀; Kansas City; Toronto; Montreal; Vancouver; Calgary; Edmonton; Ottawa; Winnipeg; Quebec City; Mexico City; Guadalajara; Monterrey; Puebla; Tijuana; Ciudad Juárez; León; Ecatepec 🚀; Guatemala City; Tegucigalpa; Managua; Panama City; Havana; Santo Domingo; Port-au-Prince; São Paulo; Rio de Janeiro; Brasília; Salvador; Belo Horizonte; Fortaleza; Recife; Porto Alegre; Curitiba; Manaus; Belém; Buenos Aires; Córdoba; Rosario; Bogotá; Medellín; Cali; Barranquilla; Lima; Santiago; Caracas; Maracaibo; Guayaquil; Quito; La Paz; Santa Cruz de la Sierra; Montevideo; Asunción

### K0102_02 – Name a city that has hosted a Summer or Winter Olympic Games (any year); the country name does not count.
Granice: 
Sumnjivo: preklapanje 0.30
Odgovori: Athens; Paris; London; Los Angeles; Beijing; Tokyo; Rio de Janeiro; Sydney; Atlanta; Seoul; Barcelona; Moscow; Munich; Montreal; Mexico City; Melbourne; Rome; Amsterdam; Berlin; Innsbruck; Calgary; Salt Lake City; Turin; Vancouver; Sochi; Helsinki; Stockholm; Oslo; Sapporo; Grenoble; Sarajevo; Nagano; PyeongChang; Milan; Lake Placid; Garmisch-Partenkirchen; St. Moritz; Chamonix 🚀; Antwerp; St. Louis 🚀; Albertville; Lillehammer; Cortina d'Ampezzo

### K0103_01 – Name a town or city whose name starts with Saint, St, San, Santa, Santo, São, Sankt, Sint or a similar saint word
Granice: Only towns and cities in Europe or the Americas; the name must begin with a saint title; saint names that do not start the place name (e.g. Pittsburgh, Pushkin) do not count; no countries, regions or islands as a whole
Odgovori: Saint Petersburg; San Francisco; San Diego; São Paulo; Santiago; Saint Louis; San José; Santo Domingo; San Juan; San Antonio; Santa Fe; Santa Monica; Saint John; Saint Paul; Saint Andrews; Saint-Tropez; Saint-Malo; Santiago de Compostela; Sankt Gallen; Sankt Moritz; San Sebastián; Santander; Santa Cruz; Santa Barbara; Santa Clara; Santa Rosa; San Remo; San Gimignano; Saint-Étienne; Saint Albans; Saint-Denis; San Luis Potosí; Saint Helens 🚀; Santa Claus 🚀; São Luís; Sint-Truiden; San Pedro Sula; San Lorenzo; Saint-Raphaël

### K0103_02 – Name a town or city whose name honours a real person
Granice: Only towns and cities in Europe or the Americas; the person must be a real historical or living person who gave the place its name (founder, ruler, politician, explorer, cosmonaut); no saints (see the saint question), no countries, no fictional or mythical figures
Odgovori: Washington; Charlotte; Columbus; Houston; Austin; Lincoln; Pittsburgh; Dallas; Denver; Bismarck; Victoria; Kaliningrad; Sucre; Hamilton; Jefferson City; Kirov; Engels; Pushkin; Petrópolis; Ciudad Juárez; Gagarin 🚀; Joinville 🚀; Tolyatti; Ulyanovsk; Ivano-Frankivsk; Teresópolis; Ciudad Obregón; Ciudad Victoria; Ciudad Bolívar

### K0104_01 – Name a wine region known worldwide for its wine
Granice: A named region (country-level regions count only if they are a famous wine area) in Europe or the Americas where wine is a main product; not a single winery, town, grape variety or wine brand.
Odgovori: Bordeaux; Burgundy; Champagne; Napa Valley; Tuscany; Rioja; Chianti; Alsace; Loire Valley; Mendoza; Sonoma; Rhône Valley; Piedmont; Douro Valley; Mosel; Chablis; Languedoc; Provence; Veneto; Jerez; Vinho Verde; Willamette Valley; Rheingau; Priorat; Ribera del Duero; Tokaj; Finger Lakes; Maipo Valley; Casablanca Valley; Niagara Peninsula; Paso Robles; Walla Walla Valley 🚀; Okanagan Valley 🚀; Colchagua Valley; Uco Valley

### K0104_02 – Name a national park in Europe or the Americas
Granice: A named national park with official national park status located in Europe or the Americas; not nature reserves, forests, parks of other continents or other protected areas without this status.
Odgovori: Yellowstone; Yosemite; Grand Canyon; Galápagos; Everglades; Banff; Torres del Paine; Lake District; Plitvice Lakes; Denali; Glacier; Grand Teton; Zion; Great Smoky Mountains; Acadia; Snowdonia; Triglav; Tatra; Teide; Doñana; Picos de Europa; Ordesa y Monte Perdido; Peneda-Gerês; Iguazú; Corcovado; Gros Morne 🚀; Vatnajökull 🚀; Hohe Tauern; Cairngorms; Berchtesgaden; Biebrza; Białowieża; Durmitor; Pirin; Retezat; Olympus; Gran Paradiso; Abel Tasman

### K0105_01 – Name a coastal town or city known for beach holidays.
Granice: Towns or cities on the sea or ocean coast that are known as beach holiday destinations; not whole countries, regions or islands as such.
Odgovori: Benidorm; Cancún; Nice; Rimini; Sopot 🚀; Varna; Punta del Este; Mar del Plata; Myrtle Beach; Miami Beach; Puerto Vallarta; Cabo San Lucas; Acapulco; Mazatlán; Cartagena; Montego Bay; Negril; Bridgetown; Varadero; Punta Cana; Nassau; Rio de Janeiro; Fortaleza; Natal; Viña del Mar; Cascais; Albufeira; Portimão; Marbella; Sitges; Lloret de Mar; Salou; Ibiza Town; Saint-Tropez; Cannes; Biarritz; Ostend; Zandvoort; Brighton; Blackpool; Bournemouth; Sorrento; Positano; Dubrovnik; Opatija; Makarska; Sopot Beach Resort; Nessebar; Antalya; Bodrum; Marmaris; Hersonissos; Mamaia; Ilhabela 🚀

### K0105_02 – Name a ski resort.
Granice: Towns or places known for winter sports holidays with skiing or snowboarding; not whole countries, mountain ranges or single ski lifts.
Odgovori: Zermatt; St. Moritz; Chamonix; Davos; Kitzbühel; St. Anton am Arlberg; Ischgl; Val d'Isère; Courchevel; Méribel 🚀; Verbier; Cortina d'Ampezzo; Courmayeur; Cervinia; Val Gardena; Madonna di Campiglio; Garmisch-Partenkirchen; Oberstdorf; Zell am See; Sölden; Lech; Bansko; Borovets; Zakopane; Kranjska Gora; Aspen; Vail; Park City; Breckenridge; Whistler; Banff; Lake Louise; Mont-Tremblant; Jackson Hole; Sun Valley; Telluride; Palisades Tahoe; Mammoth Mountain; Portillo; Valle Nevado; Las Leñas; Bariloche; Sierra Nevada; Baqueira-Beret; Grandvalira; Sestriere; Åre; Hemsedal; Gstaad; Crans-Montana; Engelberg; Laax; Andermatt; Saas-Fee; Lenzerheide; Jasná 🚀; Sochi

### K0106_01 – Name a city with an underground railway system (metro, subway).
Granice: Cities with an underground railway (metro, subway, U-Bahn, tube); tram, bus or commuter-rail-only networks do not count.
Sumnjivo: preklapanje 0.40
Odgovori: London; Paris; New York; Moscow; Mexico City; Berlin; Madrid; Barcelona; Toronto; Montreal; Washington D.C.; Chicago; São Paulo; Rio de Janeiro; Buenos Aires; Saint Petersburg; Boston; Philadelphia; Los Angeles; Santiago; Caracas; Lisbon; Rome; Milan; Vienna; Budapest; Prague; Warsaw; Amsterdam; Brussels; Istanbul; Athens; Stockholm; Copenhagen; Kyiv; Bucharest; Hamburg; Munich; Oslo; Helsinki; Kharkiv; Minsk; Naples; Turin; Lyon; Marseille; Bilbao; Valencia; Seville; Frankfurt; Sofia; Medellín; Guadalajara; Monterrey; Lima; Panama City; Santo Domingo; Brasília; Quito; Newcastle upon Tyne; Glasgow 🚀; Rennes 🚀

### K0201_01 – Name a city that lies directly on the shore of a lake.
Granice: The city itself must touch a lake shore; cities that only lie near a lake, on a river, or on the sea do not count.
Odgovori: Geneva; Zurich; Toronto; Chicago; Cleveland; Buffalo; Milwaukee; Lucerne; Lausanne; Como; Montreux; Lugano; Constance; Bregenz; Neuchâtel; Hamilton; Rochester; Toledo; Burlington; Duluth; Puno; Maracaibo; Annecy; Bled; Ohrid; Évian-les-Bains; Lindau 🚀; Bowness-on-Windermere 🚀; Thun; Zug; Nyon; Vevey; Biel; Gmunden; Friedrichshafen; Starnberg; Prien am Chiemsee; Zell am See; Neusiedl am See; Siófok; Keszthely; Balatonfüred; Desenzano del Garda; Riva del Garda; Salò; Stresa; Locarno; Kingston; Thunder Bay; Erie; Green Bay; Marquette; Racine; Muskegon; Petrozavodsk; Karlstad; Västerås; Granada; Managua; Chapala; Copacabana; Van; Struga; Ajijic; Pogradec; Sortavala; Kastoria; Balloch; Cholpon-Ata

### K0203_02 – Name a national capital in North, Central, or South America or the Caribbean
Granice: Capital city of a sovereign country in North, Central or South America or the Caribbean; capitals of states, provinces, territories or dependencies and former capitals do not count
Odgovori: Washington; Mexico City; Ottawa; Havana; Guatemala City; Panama City; San José; Managua; Tegucigalpa; San Salvador; Belmopan 🚀; Kingston; Nassau; Santo Domingo; Port-au-Prince; Bridgetown; Port of Spain; Caracas; Bogotá; Quito; Lima; La Paz; Sucre 🚀; Santiago; Buenos Aires; Montevideo; Asunción; Brasília; Georgetown; Paramaribo; Castries; Kingstown; Basseterre; St. John's; Roseau; St. George's

### K0204_01 – Name a Caribbean island.
Granice: Any island in the Caribbean Sea or the Antilles, large or small, including islands of Caribbean countries and territories and islands off the Caribbean coasts of Mexico, Central America and South America. Islands of the Bahamas, Bermuda and the Florida Keys do not count.
Odgovori: Cuba; Jamaica; Puerto Rico; Barbados; Hispaniola; Trinidad; Tobago; Grenada; Saint Lucia; Dominica; Antigua; Barbuda; Saint Vincent; Saint Kitts; Nevis; Martinique; Guadeloupe; Aruba; Curaçao; Bonaire; Grand Cayman; Montserrat; Anguilla; Sint Maarten 🚀; Saint Barthélemy; Tortola; Saint Thomas; Saint Croix; Isla de Margarita; Cozumel; Isla Mujeres; Roatán; San Andrés; Providencia; Saba; Sint Eustatius; Bequia; Carriacou; Little Corn Island; Navassa Island 🚀

### K0205_01 – Name a lake in Europe.
Granice: Any lake located in Europe, of any size, natural or named; not seas, rivers or artificial reservoirs.
Odgovori: Lake Geneva; Lake Constance; Lake Como; Lake Garda; Lake Ladoga; Lake Onega; Lake Balaton; Lake Vänern; Lake Vättern; Lake Saimaa; Lake Peipus; Lake Ohrid; Lake Lucerne; Lake Zurich; Lake Maggiore; Lake Lugano; Lake Neusiedl; Lake Prespa; Lake Skadar; Loch Ness; Loch Lomond; Lake Windermere; Lake Bled; Lake Bohinj; Lake Hallstatt; Lake Mondsee; Lake Chiemsee; Lake Starnberg; Lake Tegernsee; Lake Thun; Lake Biel; Lake Annecy; Lake Iseo; Lake Orta; Lake Trasimeno; Lake Bolsena; Lake Balaton's neighbour Lake Velence; Lake Mjøsa; Lake Päijänne; Lake Mälaren; Lake Siljan; Lake Storsjön; Lake Inari; Lake Oulujärvi; Lake Pielinen; Lake Ilmen; Lake Seliger; Lake Vygozero; Lake Kallavesi; Lake Hornindalsvatnet 🚀; Lough Neagh 🚀; Lough Corrib; Lough Derg; Lough Ree; Lough Erne; Lake Bala; Lake Coniston; Lake Ullswater; Lake Wigry; Lake Śniardwy; Lake Müritz; Lake Schwerin; Lake Kerkini; Lake Vrana; Lake Bohinj's neighbour Lake Doiran; Lake Shkodra's neighbour Lake Mikri Prespa

### K0206_01 – Name a country in Europe.
Granice: Any sovereign country in Europe, including partly-Asian Russia and Turkey; no regions, territories or unrecognised states.
Odgovori: Germany; France; United Kingdom; Spain; Italy; Russia; Ukraine; Poland; Greece; Turkey; Sweden; Norway; Netherlands; Switzerland; Austria; Portugal; Ireland; Iceland; Denmark; Finland; Belgium; Hungary; Czechia; Romania; Croatia; Serbia; Bulgaria; Slovakia; Slovenia; Lithuania; Latvia; Estonia; Belarus; Moldova; Albania; Bosnia and Herzegovina; Montenegro; North Macedonia; Luxembourg; Malta; Cyprus; Monaco; Vatican City; Georgia; Azerbaijan; Armenia; Liechtenstein 🚀; San Marino 🚀

### K0301_01 – Name something you can see along a motorway or highway
Granice: Physical things on or beside the road itself; not whole towns, countries or places; not traffic signs or road markings (see the next question)
Odgovori: Crash barrier; Hard shoulder; Central reservation; Service station; Toll booth; Overpass; Underpass; Slip road; Noise barrier; Street light; Grass verge; Embankment; Emergency telephone; Petrol station; Speed camera; Cat's eye 🚀; Snow pole 🚀; Milestone; Lay-by; Rumble strip

### K0301_02 – Name a road sign or a painted road marking
Granice: Any traffic sign (shape, symbol or text) or painted marking on the road surface; not traffic lights, not road or place names, not vehicles
Odgovori: Stop sign; Give way sign; Speed limit sign; No entry sign; One way sign; Zebra crossing; Roundabout sign; Level crossing sign; No overtaking sign 🚀; No parking sign; Dead end sign; Keep left sign; Men at work sign; Children crossing sign; Priority road sign; Double yellow lines; Dashed white line; Solid white line; Box junction; Bus lane marking; Cycle lane marking; Hatched area; Stop line; Road arrow; Bicycle symbol; Hazard chevron 🚀

### K0302_01 – Name a visible part of a train or railway track.
Granice: Physical parts you can see on a locomotive, carriage, wagon or on the track; not whole vehicles, station buildings, staff or sounds.
Odgovori: Wheel; Rail; Window; Door; Roof; Cab; Headlight; Buffer; Coupling; Chimney; Pantograph; Catenary; Sleeper; Ballast; Points; Frog; Guard rail; Fishplate; Bogie; Axle; Wheelset; Tender; Boiler; Dome; Cylinder; Connecting rod; Handrail; Step; Gangway; Bell; Destination board; Drawbar; Brake block; Cowcatcher 🚀; Sandbox 🚀

### K0303_01 – Name a part of a car
Granice: Any named component of a car, inside or outside; not a whole car, brand or model.
Sumnjivo: preklapanje 0.47
Odgovori: engine; gearbox; clutch; brake; brake pad; brake disc; wheel; tyre; steering wheel; windscreen; bumper; headlight; indicator; rear-view mirror; wing mirror; dashboard; seatbelt; airbag; radiator; exhaust; battery; alternator; spark plug; fuel tank; boot; bonnet; door; window; windscreen wiper; horn; handbrake; accelerator; sun visor; glovebox; axle; suspension; shock absorber; differential; catalytic converter; muffler; carburettor; piston; crankshaft; camshaft; cylinder; gear stick; speedometer; odometer; hubcap; spoiler; grille; roof rack; sunroof; tow bar; number plate; oil filter; dipstick; timing belt; fan belt; steering column; wishbone 🚀; sump 🚀
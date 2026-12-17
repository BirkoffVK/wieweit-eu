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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0303_02 – Name a traffic offence
Granice: A driving or road-traffic rule violation a driver can be fined or punished for; not general crimes such as theft unless done while driving.
Odgovori: speeding; drink driving; running a red light; using a mobile phone while driving; not wearing a seatbelt; parking illegally; parking on yellow lines; parking in a disabled bay; driving without a licence; driving without insurance; dangerous driving; careless driving; tailgating; failing to stop at a stop sign; ignoring a give-way sign; driving the wrong way; driving on the wrong side of the road; illegal U-turn; overtaking on a double white line; using the hard shoulder illegally; driving in a bus lane; failing to indicate; driving without lights at night; driving under the influence of drugs; hit and run; driving while disqualified; racing on public roads; driving with expired registration; driving an unregistered vehicle; driving with a defective vehicle; overloading a vehicle; failing to give way to pedestrians; jumping a level crossing; driving with tinted windows too dark 🚀; driving off without paying for fuel 🚀

### K0304_01 – Name a type of aircraft or flying machine
Granice: Any machine that flies in the air, from gliders to jets. Does not count: birds, flying animals, spacecraft.
Odgovori: Airplane; Helicopter; Jet; Glider; Hot air balloon; Airship; Zeppelin; Blimp; Drone; Seaplane; Flying boat; Biplane; Monoplane; Airliner; Fighter jet; Bomber; Cargo plane; Concorde; Hang glider; Paraglider; Microlight; Turboprop; Tiltrotor; Autogyro 🚀; Ornithopter 🚀

### K0304_02 – Name an item that is not allowed in hand luggage on a flight
Granice: Items forbidden or restricted in carry-on bags on commercial flights. Does not count: items only forbidden in checked luggage, or items allowed without restriction.
Odgovori: Knife; Gun; Ammunition; Explosives; Fireworks; Liquids over 100 ml; Pepper spray; Machete; Axe; Sword; Baseball bat; Lighter; Matches; Flammable liquid; Aerosol; Spare lithium battery; Power bank; Stun gun; Replica gun; Hammer; Bleach; Flare; Tear gas; Dry ice 🚀; Camping gas cartridge 🚀

### K0305_01 – Name something people do while travelling on a bus, tram or train.
Granice: Activities of passengers during the journey; not the jobs of drivers or staff, not things at stops or stations, not the vehicle itself.
Odgovori: Read a book; Use a smartphone; Listen to music; Sleep; Look out of the window; Read a newspaper; Play a game; Chat with a friend; Scroll through social media; Send a text message; Make a phone call; Eat a snack; Drink a coffee; Work on a laptop; Do homework; Watch a video; Listen to a podcast; Do a crossword; Draw or sketch; Daydream; Check the timetable; Knit 🚀; Apply make-up 🚀

### K0306_01 – Name a famous canal or man-made waterway.
Granice: Only artificial canals or rivers and waterways made navigable by people (locks, dams, cuts). Not natural rivers, lakes, coasts or harbours, and not types of ships.
Odgovori: Suez Canal; Panama Canal; Kiel Canal; Erie Canal; Corinth Canal; Manchester Ship Canal; Caledonian Canal; Grand Union Canal; Canal du Midi; Göta Canal 🚀; Rideau Canal; Welland Canal; Volga-Don Canal 🚀; Main-Danube Canal; Albert Canal; Chicago Sanitary and Ship Canal; Dortmund-Ems Canal; Mittelland Canal; Intracoastal Waterway; Cape Cod Canal; Trent-Severn Waterway; Soo Locks

### K0306_02 – Name a famous tunnel.
Granice: Named road, rail or underwater tunnels in Europe or the Americas. Not bridges, bridge-tunnel combinations, mines, caves or pedestrian walkways.
Odgovori: Channel Tunnel; Gotthard Base Tunnel; Gotthard Road Tunnel; Mont Blanc Tunnel; Lincoln Tunnel; Holland Tunnel; Simplon Tunnel; Arlberg Tunnel; Fréjus Road Tunnel; Laerdal Tunnel; Eisenhower Tunnel; Thames Tunnel 🚀; Blackwall Tunnel; Mersey Tunnel; Severn Tunnel; Lötschberg Base Tunnel; Furka Base Tunnel; Vereina Tunnel; Guadarrama Tunnel; Cristo Redentor Tunnel 🚀; Hoosac Tunnel; Ted Williams Tunnel; Windsor–Detroit Tunnel; Brooklyn-Battery Tunnel; Rotherhithe Tunnel; Karawanken Tunnel; Tauern Tunnel; Ärmelkanaltunnel

### K0401_01 – Name a boat or craft used on lakes.
Granice: Types of boat or craft only, not brand names or single named vessels.
Sumnjivo: preklapanje 0.48
Odgovori: Canoe; Rowing boat; Kayak; Sailboat; Motorboat; Speedboat; Dinghy; Catamaran; Houseboat; Jet ski; Ferry; Raft; Pontoon boat; Pedalo 🚀; Paddle steamer; Hovercraft; Windsurfer; Punt; Dragon boat; Gondola; Coracle 🚀

### K0401_02 – Name a dam or reservoir anywhere in the world.
Granice: Named dams or reservoirs only; one answer per named place; not just a river, town or natural lake.
Odgovori: Hoover Dam; Lake Mead; Three Gorges Dam; Itaipu Dam; Aswan High Dam; Lake Nasser; Lake Powell; Glen Canyon Dam; Grand Coulee Dam; Lake Roosevelt; Kariba Dam; Lake Kariba; Lake Volta; Akosombo Dam; Atatürk Dam; Lake Atatürk; Tarbela Dam; Guri Dam; Oroville Dam; Lake Oroville; Kielder Water 🚀; Serre-Ponçon Lake; Vajont Dam; Kremasta Dam; Tucuruí Dam; Xiluodu Dam; Sayano-Shushenskaya Dam; Mangla Dam; Lake Gariep 🚀; Lake Cahora Bassa; Garrison Dam; Lake Lanier; Lake Texoma; Mohne Dam; Rybinsk Reservoir; Bhakra Dam; Lake Vyrnwy

### K0402_01 – Name something to take on a mountain hike.
Granice: A physical item you pack for a hike: equipment, clothing, food or drink. No places, activities or people.
Odgovori: Water bottle; Backpack; Hiking boots; Rain jacket; First aid kit; Hat; Map; Compass; Headlamp; Sunscreen; Sunglasses; Trekking poles; Energy bar; Fleece jacket; Gloves; Whistle; Insect repellent; Pocket knife; Smartphone; Sandwiches; Nuts; Chocolate bar; Wool socks; Trail mix; Dried fruit; Thermos; Emergency blanket; Hiking trousers; Hiking shorts; Down jacket; Thermal base layer; Poncho; Bandana; Lighter; Power bank; Binoculars; Camera; GPS watch; Hydration pack; Duct tape 🚀; Bear spray 🚀; Tent; Camping stove; Water filter; Gaiters; Neck gaiter; Ice axe; Crampons; Climbing rope

### K0403_01 – Name a typical seaside holiday activity
Granice: Something people do at the sea or on the beach while on holiday; not a sport competition, not a place, not food or drink
Odgovori: Swimming; Sunbathing; Building sandcastles; Paddleboarding; Surfing; Snorkelling; Kayaking; Windsurfing 🚀; Parasailing; Beach volleyball; Rock pooling; Crabbing 🚀; Boat trips; Jet skiing; Fishing; Beachcombing; Kite surfing; Scuba diving; Collecting shells; Playing on the beach

### K0403_02 – Name an island group or archipelago in Europe or the Americas
Granice: A named group of several islands in Europe or the Americas; not a single island and not a country itself
Odgovori: Hebrides; Orkney Islands; Shetland Islands; Scilly Isles; Channel Islands; Aran Islands; Balearic Islands; Cyclades; Dodecanese; Ionian Islands; Faroe Islands; Åland Islands; Frisian Islands; Lofoten; Svalbard; Azores; Madeira; Galápagos Islands; Bahamas; Greater Antilles; Lesser Antilles; Windward Islands; Leeward Islands; Virgin Islands; Aleutian Islands; Tierra del Fuego; Chiloé; Thousand Islands 🚀; Dry Tortugas 🚀; Florida Keys; San Juan Islands; Haida Gwaii; Magdalen Islands; Dalmatian Islands

### K0404_01 – Name an activity people do in the woods for fun or work
Granice: Only things people do in a forest (fun, sport, or job); not animals, trees or plants that grow there
Odgovori: Hiking; Camping; Mushroom picking; Hunting; Logging; Bird watching; Mountain biking; Orienteering; Geocaching; Horse riding; Picnicking; Foraging; Berry picking; Cross-country skiing; Snowshoeing; Trail running; Wildlife photography; Tree planting; Charcoal burning 🚀; Truffle hunting 🚀; Forest bathing; Canopy walking; Survival training; Tree climbing; Maple sap collecting; Sledging

### K0404_02 – Name a forest, jungle or woodland with its own proper name, anywhere in the world
Granice: Only a place with its own name (e.g. Black Forest); one place per answer; generic words like "rainforest" or "woods" alone do not count
Odgovori: Black Forest; Amazon Rainforest; Sherwood Forest; Congo Basin; New Forest; Ardennes; Białowieża Forest; Sundarbans; Daintree Rainforest; Epping Forest; Fontainebleau Forest; Muir Woods; Atlantic Forest; Forest of Dean 🚀; Bwindi Impenetrable Forest 🚀; Black Forest of Bavaria; Teutoburg Forest; Thuringian Forest; Bohemian Forest; Tongass National Forest; Tijuca Forest; Monteverde Cloud Forest; Chocó Rainforest; Darién Gap Rainforest; Gran Chaco; Soignes Forest; Kakamega Forest; Spessart; Odenwald; Hoh Rainforest

### K0405_01 – Name a natural wonder or scenic sight
Granice: A named natural attraction anywhere in the world, such as a waterfall, cave, canyon, rock formation, geyser or lake; not a national park, town, or man-made site
Odgovori: Niagara Falls; Victoria Falls; Grand Canyon; Iguazu Falls; Angel Falls; Mammoth Cave; Giant's Causeway; Cliffs of Moher; Halong Bay; Uluru; Old Faithful; Plitvice Lakes; Carlsbad Caverns; Antelope Canyon; Blue Hole; Pamukkale; Salar de Uyuni; Gullfoss; Geysir; Preikestolen; Trolltunga; Horseshoe Bend; Milford Sound; Darvaza crater 🚀; Lake Hillier 🚀

### K0406_01 – Name a river in Europe or the Americas.
Granice: Any named river in Europe or the Americas; canals, streams and creeks do not count.
Sumnjivo: preklapanje 0.37
Odgovori: Thames; Amazon; Danube; Rhine; Mississippi; Volga; Seine; Loire; Rhône; Elbe; Missouri; Ohio; Hudson; St. Lawrence; Rio Grande; Colorado; Yukon; Orinoco; Tagus; Douro; Po; Tiber; Vistula; Oder; Dnieper; Ebro; Shannon; Severn; Paraná; Clyde; Mackenzie; Magdalena; Wye 🚀; Pripyat 🚀

### K0501_01 – Name an item of clothing or footwear you would pack for a trip, any season
Granice: Bags, toiletries, electronics and other accessories do not count.
Sumnjivo: preklapanje 0.33
Odgovori: T-shirt; Shirt; Trousers; Jeans; Shorts; Skirt; Dress; Underwear; Socks; Bra; Jumper; Sweatshirt; Hoodie; Cardigan; Jacket; Coat; Raincoat; Fleece; Blazer; Suit; Chinos; Polo shirt; Vest; Swimsuit; Bikini; Swim trunks; Sundress; Pyjamas; Dressing gown; Onesie 🚀; Hat; Beanie; Scarf; Gloves; Tights; Leggings; Sandals; Flip-flops; Trainers; Boots; Tracksuit; Jumpsuit; Poncho; Kaftan; Shawl; Thermal underwear; Sarong 🚀

### K0503_01 – Name a piece of camping equipment
Granice: Things you take along on a camping trip (gear, tools, containers); not places, activities or food.
Sumnjivo: preklapanje 0.30
Odgovori: tent; sleeping bag; backpack; water bottle; camping stove; lantern; cooler; hammock; flashlight; camp chair; tent pegs; compass; first aid kit; pocket knife; cooking pot; air mattress; insect repellent; matches; rope; sleeping mat; headlamp; map; multitool; water filter; hatchet; kettle; gas canister; cot; tarp; trekking poles; cooking utensils; thermos; binoculars; trowel; camping table; whistle; tent poles; camp shower 🚀; bear canister 🚀

### K0503_02 – Name an outdoor sport
Granice: Sports done outdoors in nature (on land, water, snow or in the air); not indoor sports and not sports played in stadiums.
Odgovori: surfing; skiing; snowboarding; mountain biking; rock climbing; kayaking; canoeing; sailing; mountaineering; fishing; stand-up paddleboarding; white-water rafting; windsurfing; kitesurfing; paragliding; trail running; horse riding; cross-country skiing; wakeboarding; water skiing; rowing; sledding; skydiving; orienteering; hang gliding; ice climbing; canyoning; caving; bodyboarding; sandboarding 🚀; bog snorkelling 🚀; coasteering

### K0504_01 – Name a famous tower or bridge in Europe or the Americas.
Granice: Any well-known tower or bridge located in Europe or the Americas. Cities, districts, and other structures such as stadiums or aqueducts do not count.
Odgovori: Eiffel Tower; Leaning Tower of Pisa; Big Ben; Tower of London; CN Tower; Space Needle; Tower Bridge; Golden Gate Bridge; Brooklyn Bridge; London Bridge; Charles Bridge; Rialto Bridge; Bridge of Sighs; Ponte Vecchio; Pont Neuf; Pont Alexandre III; Millau Viaduct; Chain Bridge; Stari Most; Galata Bridge; Forth Bridge; Millennium Bridge; Ponte Dom Luís I; Ponte 25 de Abril; Øresund Bridge; George Washington Bridge; Verrazzano-Narrows Bridge; Sears Tower; Berlin TV Tower; Gherkin 🚀; Tower of Hercules 🚀; Torre de Belém; Ostankino Tower; Bay Bridge; Mackinac Bridge; Confederation Bridge; Quebec Bridge; Humber Bridge; Pont de Normandie; Vasco da Gama Bridge; Montparnasse Tower; Torre del Oro; Blackpool Tower; Spinnaker Tower; Torre Agbar; Galata Tower

### K0505_01 – Name a sea animal.
Granice: Any animal that lives in the sea or ocean, such as fish, mammals, crustaceans or molluscs; not birds, land animals, or animals that live only in rivers or lakes
Sumnjivo: preklapanje 0.40
Odgovori: Shark; Dolphin; Whale; Octopus; Jellyfish; Starfish; Crab; Lobster; Seal; Sea turtle; Clownfish; Seahorse; Stingray; Squid; Sea urchin; Orca; Walrus; Sea lion; Sea otter; Pufferfish; Cod; Herring; Tuna; Sardine; Anchovy; Mackerel; Swordfish; Great white shark; Hammerhead shark; Manta ray; Eel; Mussel; Oyster; Scallop; Clam; Shrimp; Hermit crab; Cuttlefish; Nudibranch; Sea anemone; Coral; Narwhal; Beluga; Blue whale; Humpback whale; Hake; Haddock; Plaice; Flounder; Turbot; Sea bass; Angler fish; Sea cucumber 🚀; Mantis shrimp 🚀; Krill; Manatee; Sea snail; Lamprey; Angelfish
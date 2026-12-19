# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "British Isles" (countries: GB, IE). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0203_01 – Name European capital cities that lie on a river.
Granice: Only national capitals of European countries that lie directly on a river or on one of its banks; regional capitals (e.g. Edinburgh, Cardiff, Belfast) and cities that are only near a river do not count.
Sumnjivo: preklapanje 0.33
Odgovori: London; Paris; Vienna; Budapest; Berlin; Prague; Rome; Moscow; Kyiv; Dublin; Lisbon; Warsaw; Belgrade; Bratislava; Amsterdam; Brussels; Luxembourg; Bucharest; Zagreb; Ljubljana; Riga; Vilnius; Minsk; Sarajevo; Skopje; Tirana; Chișinău; Podgorica; Andorra la Vella; Bern 🚀; Madrid 🚀

### D0205_01 – Name a long river in Europe.
Granice: Any named river that flows through Europe (e.g. Volga, Danube). Rivers outside Europe, streams, canals and lakes do not count.
Odgovori: Volga; Danube; Rhine; Thames; Elbe; Loire; Rhône; Seine; Po; Shannon 🚀; Dnieper; Don; Ural; Severn; Vistula; Oder; Tagus; Ebro; Vltava; Dniester; Pechora; Kama; Oka; Garonne; Tisza; Sava; Daugava; Neva; Glomma 🚀; Drava; Torne

### D0206_01 – Name a small territory outside the UK and Ireland that lies in the British Isles.
Granice: Counts: Crown dependencies and other small islands or island groups in the British Isles that are not part of the UK or Ireland. Does not count: Scottish, Welsh, English or Irish islands (e.g. Scilly, Lundy, Anglesey, Arran) and other countries.
Sumnjivo: preklapanje 0.42
Odgovori: Jersey; Guernsey; Isle of Man; Alderney; Sark 🚀; Herm 🚀; Jethou; Brecqhou; Lihou; Ecrehou; Minquiers; Burhou

### D0301_01 – Name a road sign or road marking you see on the roads of Great Britain and Ireland – by its meaning or common name
Granice: Any traffic sign or painted road marking drivers see on public roads in the UK or Ireland counts, including shapes and colours; not vehicles, place names, traffic rules or roadside features such as bridges, services or lay-bys
Odgovori: Stop sign; Give way sign; Speed limit sign; Roundabout sign; No entry sign; Roadworks sign; Parking sign; Zebra crossing; Pedestrian crossing sign; Double yellow lines; Broken white line; Double white lines; Single yellow line; Yellow box junction; Bend warning sign; Chevron boards 🚀; Cat's eyes 🚀; Level crossing sign; Animal warning sign; Children sign; Slippery road sign; Steep hill sign; Priority road sign; Motorway sign; Keep left sign; Cycle lane sign; Bus lane marking; Disabled parking sign; Hazard warning sign

### D0403_01 – Name an island in a lake or river in the British Isles
Granice: Named islands in fresh water (lakes, loch, loughs, rivers) in Great Britain or Ireland; sea, coastal and tidal-sea islands do not count
Odgovori: Belle Isle; Inchmurrin; Devenish Island; Holy Island; Innisfallen; Ram's Island; Boa Island; St Herbert's Island; Eel Pie Island 🚀; Monkey Island 🚀; Ross Island; Inchagoill; Inchcailloch; Inchconnachan; Isle Maree; St Serf's Island; Fraoch Eilean; Church Island; Coney Island; Lord's Island

### D0406_01 – Name a river in the British Isles known for rafting, canoeing or kayaking.
Granice: Only rivers that are known for water sports such as whitewater rafting, kayaking or canoeing. Any river that is merely canoeable without being a known sports river does not count.
Odgovori: River Spey; River Tryweryn 🚀; River Dart 🚀; River Tummel; River Garry; River Findhorn; River Dee; River Conwy; River Wye; River Tay; River Eden

### D0501_01 – Name something you pack in your suitcase for a beach holiday.
Granice: Objects and clothing only, no food or drink; anything you would normally take on a beach holiday counts, wherever you travel from.
Odgovori: Swimsuit; Bikini; Swim shorts; Flip-flops; Sunscreen; Sunglasses; Sun hat; Beach towel; T-shirt; Shorts; Sarong; Cover-up; Flip-flop sandals; Goggles; Snorkel; Beach bag; Book; E-reader; Passport; Travel adaptor; Phone charger; Camera; Lip balm; After-sun; Insect repellent; Sun umbrella; Water bottle; Inflatable ring; Inflatable flamingo 🚀; Ukulele 🚀

### D0503_01 – Name a long-distance walking trail in Britain or Ireland.
Granice: Named, waymarked long-distance footpaths or hiking routes in Great Britain or Ireland; not single mountains, roads or national parks.
Odgovori: Pennine Way; South West Coast Path; West Highland Way; Coast to Coast Walk; Hadrian's Wall Path; Thames Path; Pembrokeshire Coast Path; Cotswold Way; South Downs Way; Offa's Dyke Path 🚀; Ridgeway; Cleveland Way; Wicklow Way; Kerry Way; Wales Coast Path; Cambrian Way 🚀; Great Glen Way; Causeway Coast Way; Glyndŵr's Way; Dales Way; Speyside Way; North Downs Way; Southern Upland Way; Cumbria Way; Ulster Way

### D0505_01 – Mention water sports people do on a seaside holiday
Granice: Only activities done in or on the sea (also on the coast or in shallow surf); not beach games like volleyball or frisbee, not sightseeing boat trips, and not swimming in a pool.
Odgovori: Surfing; Snorkelling; Scuba diving; Windsurfing; Kitesurfing; Bodyboarding; Paddleboarding; Jet skiing; Water skiing; Wakeboarding; Sailing; Kayaking; Canoeing; Parasailing; Banana boat riding; Pedalo; Sea swimming; Rowing; Flyboarding 🚀; Coasteering 🚀

### D0901_01 – Name a food or drink people have for breakfast in Britain or Ireland.
Granice: Breakfast foods and drinks only; bread and bread rolls do not count, and the item must be commonly eaten or drunk at breakfast in both countries or in one of them.
Odgovori: full English breakfast; porridge; cornflakes; muesli; tea; coffee; orange juice; bacon; sausages; fried eggs; scrambled eggs; baked beans; black pudding; Ulster fry; white pudding; kippers; kedgeree 🚀; grilled tomatoes; mushrooms; yoghurt; granola; Weetabix; Rice Krispies; hot chocolate; smoothie; fruit salad; boiled egg; hash browns; hot cross buns 🚀

### D1001_01 – Name a brand that makes car radios, car speakers or car amplifiers.
Granice: Only brand names of car audio equipment (head units, speakers, amplifiers) that are sold in Great Britain or Ireland; not car makers' own names, shops, or generic terms like "car stereo".
Odgovori: Pioneer; Sony; JVC; Kenwood; Alpine; Blaupunkt; JBL; Clarion; Panasonic; Harman Kardon; Focal; Rockford Fosgate; Bose; Infinity; Kicker; Hertz; Audison; JL Audio; Boss Audio; Mac Audio; Nakamichi 🚀; Grundig 🚀; Ground Zero; Hifonics; Phoenix Gold; Morel

### D1002_01 – Name a car make that was founded in Great Britain or Ireland.
Granice: Only brands founded in Great Britain or Ireland (including Northern Ireland) count, wherever the brand is owned or built today; car models, makes founded abroad, and brands from other countries do not count.
Odgovori: Rolls-Royce; Jaguar; Land Rover; Aston Martin; Bentley; Mini; MG; Rover; Vauxhall; Austin; Morris; Triumph; Lotus; Morgan; TVR; Bristol; Caterham; Ariel; Jensen; Alvis; Riley; Hillman; Humber; Singer; Sunbeam; Standard; Daimler; Lanchester; AC Cars; Frazer Nash; Invicta; Marcos; Westfield; Noble; Radical; Reliant 🚀; Bond 🚀

### D1003_01 – Name a motor oil or fuel brand sold in Great Britain or Ireland.
Granice: Brands sold at petrol stations or car shops in GB or IE; car makes do not count, and neither do shop names or supermarkets.
Odgovori: Shell; BP; Esso; Castrol; Mobil; Texas; Total; Valvoline; Gulf; Jet; Maxol; Circle K; Topaz; Applegreen; Duckhams 🚀; Comma 🚀; Motul; Liqui Moly; Quaker State; Murco; Millers Oils; Silkolene; Fuchs

### D1004_01 – Name a roadside assistance or car rental company in Britain or Ireland.
Granice: Company or club names only, not car makes; breakdown services and car hire firms both count, provided they operate in Great Britain or Ireland.
Odgovori: AA; RAC; Green Flag; National Breakdown; Britannia Rescue 🚀; Autoaid; Hertz; Avis; Enterprise; Europcar; Sixt; Budget; Thrifty; Alamo; National Car Rental; Dollar 🚀; Easirent; Holiday Autos; Dan Dooley; Argus

### D1101_01 – Name a vitamin or mineral the human body needs
Granice: Only vitamins and minerals that the body needs as nutrients; not foods, drugs, brand names, fibre, protein or fats.
Sumnjivo: preklapanje 0.44
Odgovori: Vitamin C; Vitamin D; Calcium; Iron; Magnesium; Vitamin A; Vitamin B12; Vitamin E; Zinc; Potassium; Sodium; Vitamin B1; Vitamin B2; Vitamin B3; Vitamin B6; Vitamin B9; Phosphorus; Iodine; Copper; Vitamin K 🚀; Vitamin B5; Biotin 🚀; Selenium; Manganese; Chloride

### D1502_01 – Name a material or tool used in school art class
Granice: Materials and tools a pupil uses to make art at school; not finished artworks, art styles or furniture.
Odgovori: Paint; Watercolour paints; Pencil; Coloured pencils; Crayon; Oil pastel; Chalk pastel; Charcoal; Paintbrush; Palette; Easel; Sketchbook; Watercolour paper; Cartridge paper; Scissors; Glue stick; PVA glue; Modelling clay; Playdough; Papier-mâché; Felt-tip pen; Fineliner; Eraser; Sponge; Masking tape; Tissue paper; Cardboard; Lino; Brayer; Mahl stick 🚀; Pipe cleaner 🚀

### D1703_01 – Name a young animal born or hatched in spring on a British or Irish farm or in the wild
Granice: Only the young form of an animal (its baby name, e.g. "lamb"); adult animals and pets do not count, and the animal must be typically born or hatched in spring in Britain or Ireland.
Sumnjivo: preklapanje 0.35
Odgovori: Lamb; Calf; Piglet; Chick; Duckling; Gosling; Kid; Foal; Fawn; Fox cub; Badger cub; Cygnet; Owlet; Fledgling; Tadpole; Leveret 🚀; Hoglet 🚀

### D1704_01 – Name a food that people commonly eat or bring for a picnic, barbecue or garden party in Britain or Ireland.
Granice: Dishes or ingredients eaten outdoors or taken along to eat outdoors. Drinks, restaurants, brand names and one-off recipes do not count.
Odgovori: Sausages; Burgers; Hot dogs; Chicken drumsticks; Chicken wings; Kebabs; Pork ribs; Prawns; Halloumi; Corn on the cob; Potato salad; Coleslaw; Green salad; Fruit salad; Sandwiches; Sausage rolls; Scotch eggs 🚀; Pork pies; Cornish pasties; Crisps; Bread rolls; Bacon rolls; Hummus; Crudités; Strawberries; Brownies; Flapjacks; Victoria sponge; Eton mess 🚀; Ploughman's lunch; Jacket potatoes; Cheese and pickle sandwiches

### D1903_01 – Name a piece of clothing worn for sport.
Granice: Garments and accessories worn on the body while playing or training a sport; balls, rackets and other equipment you hold or use do not count.
Sumnjivo: preklapanje 0.45
Odgovori: Tracksuit; Trainers; Shorts; Football shirt; Socks; T-shirt; Sports bra; Leggings; Hoodie; Sweatshirt; Polo shirt; Cap; Headband; Wristband; Boxing gloves; Swimming costume; Wetsuit; Shin pads; Gum shield; Cycling shorts; Cycling jersey; Waterproof jacket; Swimming goggles; Cricket whites; Golf glove; Golf visor; Tennis skirt; Leotard; Swim cap; Football boots; Kneepads; Jockstrap; Cricket box 🚀; Judo gi; Ski jacket; Running spikes; Boxing vest 🚀

### D1904_01 – Name a runner or sprinter from Great Britain or Ireland
Granice: Only track or road athletes (sprints, middle and long distance, marathon) who are from or represented Great Britain or Ireland; no hurdlers, jumpers, throwers, swimmers or team players
Odgovori: Roger Bannister; Mo Farah; Sebastian Coe; Paula Radcliffe; Linford Christie; Eric Liddell; Kelly Holmes; Dina Asher-Smith; Steve Ovett; Steve Cram; Sonia O'Sullivan; Derek Redmond 🚀; Eamonn Coghlan; Ronnie Delany 🚀; Jo Pavey; Christine Ohuruogu; Dwain Chambers; Ian Stewart
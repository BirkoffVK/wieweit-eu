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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0805_02 – Name an object that people throw away or recycle at home in the British Isles
Granice: Only objects put into the household waste bin, the recycling bin or the food/garden waste bin; not bin types, materials in general or items taken to special collection points
Odgovori: Plastic bottle; Glass bottle; Cardboard box; Newspaper; Magazine; Aluminium can; Tin can; Food waste; Milk carton; Yoghurt pot; Egg box; Cereal box; Printer paper; Kitchen foil; Nappy; Tetra Pak; Chewing gum 🚀; Tea bag 🚀

### K0806_01 – Name a nut or seed that people eat.
Granice: Edible nuts and seeds as food (snacks, muesli, baking, cooking); not spices or herbs, not fruit stones, not oils.
Sumnjivo: preklapanje 0.47
Odgovori: Almond; Walnut; Hazelnut; Peanut; Cashew; Pistachio; Pecan; Brazil nut 🚀; Macadamia; Pine nut; Chestnut; Sunflower seed; Pumpkin seed; Sesame seed; Chia seed; Flaxseed; Hemp seed; Poppy seed; Watermelon seed 🚀

### K0901_02 – Name a dish made mainly from bread in the British Isles.
Granice: Cooked or prepared dishes where bread is the main ingredient; not bread types, not sandwiches or toast with a topping, not croutons or breadcrumb coatings on other foods.
Sumnjivo: malo odgovora (8)
Odgovori: Bread and butter pudding; French toast; Summer pudding 🚀; Bread sauce; Stuffing; Bread pudding; Welsh rarebit 🚀; Apple charlotte

### K0902_01 – Name a named cut of beef, pork or poultry sold in butchers or supermarkets in the British Isles.
Granice: Only named cuts or parts of beef, pork, chicken or turkey meat. Not whole animals, dishes, cured or processed meats, sausages or offal.
Odgovori: Sirloin; Rump; Fillet; Ribeye; Brisket; Topside; Silverside; Chuck; T-bone; Oxtail; Flank; Skirt; Shin; Short rib; Porterhouse; Forerib; Hanger; Feather blade; Chateaubriand 🚀; Loin; Pork shoulder; Pork belly; Chop; Spare rib; Pork leg; Pork fillet; Collar; Hock; Trotter; Pork cheek; Chicken breast; Chicken thigh; Drumstick; Wing; Turkey crown; Leg quarter; Supreme; Chicken oyster 🚀

### K0903_01 – Name a food sold at a takeaway, chip shop or street stall across Britain and Ireland.
Granice: Ready-to-eat food or snack sold at takeaways, chippers, food vans or street stalls. Not restaurant-only dishes, drinks, or packaged supermarket products.
Odgovori: Fish and chips; Doner kebab; Pizza; Burger; Hot dog; Chicken tikka masala; Balti; Chow mein; Egg fried rice; Spring roll; Sweet and sour chicken; Samosa; Onion bhaji; Pakora; Sausage roll; Cornish pasty; Scotch egg; Chicken wings; Chicken nuggets; Fried chicken; Shawarma; Gyros; Falafel; Toastie; Bacon roll; Chip butty; Crepe; Waffle; Doughnut; Churros; Sushi; Taco; Burrito; Nachos; Popcorn; Roast chestnuts; Candyfloss; Corn on the cob; Dim sum; Chicken satay; Scotch pie; Haggis supper; Deep-fried Mars bar 🚀; Pickled egg 🚀

### K0904_01 – Name a fruit that is sold whole in supermarkets across the British Isles.
Granice: Fresh, whole fruits only; no juices, dried fruit, tinned fruit, fruit snacks or fruit used only as an ingredient.
Odgovori: Apple; Banana; Orange; Pear; Grape; Strawberry; Lemon; Lime; Kiwi; Mango; Pineapple; Melon; Watermelon; Plum; Cherry; Peach; Nectarine; Apricot; Raspberry; Blackberry; Blueberry; Avocado 🚀; Clementine; Mandarin; Grapefruit; Pomegranate; Papaya; Passion fruit; Coconut; Gooseberry; Cranberry; Tomato 🚀; Fig; Cantaloupe

### K0905_01 – Name a mineral or bottled water brand that is sold in Britain or Ireland.
Granice: Only brand names of still or sparkling water; not tap water, not flavoured drinks, not generic terms like "spring water".
Odgovori: Evian 🚀; Volvic; Perrier; San Pellegrino; Highland Spring; Buxton; Malvern; Ballygowan; Vittel; Badoit; Fiji; Smartwater; Dasani; Ty-Nant 🚀; Radnor Hills; Harrogate Spa; Abbey Well; Tipperary; Spa; Gerolsteiner; Voss

### K0906_01 – Name a biscuit or cookie brand sold in Britain and Ireland.
Granice: Only brand names (e.g. McVitie's, Oreo), not types of biscuit (e.g. digestive, custard cream, shortbread); the brand must be sold in Great Britain or Ireland.
Odgovori: McVitie's; Oreo; Jacob's; Ritz; Walkers; Penguin; Hobnobs; Biscoff; Chips Ahoy!; Wagon Wheels; Jammie Dodgers; Burton's; Fox's; Carr's; Club; Maryland Cookies; Huntley & Palmers; Tunnock's; Nairn's 🚀; Cadbury Fingers; Tuc; Bahlsen 🚀; Milano; Crawford's; Peek Freans

### K1001_01 – Name an object that people commonly keep in the glove compartment of their car.
Granice: Physical objects only, not documents or legal papers; the object must be something many drivers keep in the glovebox, not a rare or one-off item.
Odgovori: Sunglasses; Tissues; Road map; Pen; Torch; Parking disc 🚀; Chewing gum; Mints; Wet wipes; Phone charger; Plasters; Lip balm; Hand sanitiser; Coins; Spare fuses; Sat nav; Car manual; Hair bobble 🚀; Spare light bulbs

### K1001_02 – Name a car accessory that people buy in shops to fit or add inside their car.
Granice: Items fitted or placed inside the car for comfort, convenience or safety; not spare parts of the engine, not car covers or items used outside the car.
Odgovori: Seat covers; Floor mats; Air freshener; Phone holder; Sat nav; Dash cam; Sun shade; Steering wheel cover; Car charger; Booster seat; Child car seat; Boot organiser 🚀; Headrest pillow; Car rug; Cup holder; Seat belt cover; Back seat organiser; Portable vacuum cleaner; Sheepskin seat cover 🚀; Sunshade blind; Car hooks

### K1002_01 – Name a car make sold in the British Isles.
Granice: Manufacturer brand only (e.g. Ford, Toyota), current or past. Not a single model, not a model name alone.
Odgovori: Ford; Vauxhall; Toyota; Volkswagen; Nissan; Honda; Mercedes-Benz; BMW; Audi; Renault; Peugeot; Citroën; Fiat; Skoda; Seat; Volvo; Mazda; Suzuki; Subaru; Hyundai; Kia; Jaguar; Land Rover; Rover; Austin; Morris; MG; Triumph; Rolls-Royce; Bentley; Aston Martin; Mini; Lexus; Tesla; Dacia; Opel; Alfa Romeo; Jeep; Chevrolet; Saab; Lotus; Lada 🚀; Reliant 🚀; Hillman; Sunbeam

### K1002_02 – Name a small, compact car model (supermini or city car) sold in the British Isles.
Granice: One answer per model, written as brand plus model name (e.g. Ford Fiesta). Not large family cars, estates, SUVs or vans.
Odgovori: Fiat 500; Mini; Vauxhall Corsa; Ford Fiesta; Renault Clio; Ford Ka; Smart ForTwo; Volkswagen Polo; Volkswagen Up!; Renault Twingo; Toyota Aygo; Toyota Yaris; Citroën C1; Peugeot 108; Hyundai i10; Kia Picanto; Nissan Micra; Suzuki Swift; Suzuki Alto; Honda Jazz; Skoda Citigo; Seat Mii; Dacia Sandero; Daihatsu Charade; Vauxhall Agila 🚀; Austin Metro 🚀

### K1003_01 – Name a car part that wears out and has to be replaced.
Granice: Parts with a limited lifetime that are replaced during normal use or servicing, e.g. brake pads or wiper blades. Not fluids (oil, coolant, brake fluid), not tyres, not complete systems or whole engines.
Odgovori: Brake pads; Brake discs; Wiper blades; Clutch; Battery; Spark plugs; Air filter; Oil filter; Fuel filter; Cabin filter 🚀; Drive belt; Timing belt; Shock absorbers; Wheel bearings; Light bulbs; Exhaust; Catalytic converter; Dual-mass flywheel 🚀; Ball joints; Track rod ends; Glow plugs; Brake shoes; Engine mounts

### K1003_02 – Name a part inside or directly on a car engine that drivers know by name.
Granice: Parts inside or mounted directly on the engine itself, e.g. pistons or the turbocharger. Not body parts, not fluids, not the whole engine, not parts of the cooling or exhaust system that are not attached to the engine.
Odgovori: Piston; Crankshaft; Camshaft; Cylinder head; Engine block; Connecting rod; Valve; Spark plug; Timing belt; Timing chain; Turbocharger; Supercharger; Alternator; Starter motor; Water pump; Fuel injector; Carburettor; Distributor 🚀; Flywheel; Head gasket; Oil pump; Sump; Intake manifold; Exhaust manifold; Piston rings; Throttle body; Gudgeon pin 🚀; Rocker arm; Tappet; Ignition coil; Glow plug; Engine mount; Thermostat; Cooling fan; Crankcase; Oil filter

### K1004_01 – Name something people typically keep in their car boot.
Granice: Everyday items carried in the boot; not breakdown or safety gear such as spare wheels, jump leads, warning triangles or first aid kits.
Odgovori: Shopping bags; Umbrella; Pushchair; Suitcase; Picnic blanket; Water bottles; Ice scraper; Sports bag; Golf clubs; Cool box 🚀; Dog bed; Folding chair; Football; Wellies; Folded bicycle 🚀

### K1004_02 – Name a tool found in a home garage or workshop.
Granice: Hand or power tools for DIY and woodwork; not car parts, car tools or garden tools.
Odgovori: Hammer; Screwdriver; Spanner; Pliers; Drill; Saw; Hacksaw; Tape measure; Spirit level; Jigsaw; Angle grinder; Sander; Utility knife; Allen key; Chisel 🚀; Mallet; Clamp; Vice; Soldering iron; Circular saw; Plumb line 🚀

### K1005_01 – Name a device that is charged by USB in a household in the British Isles
Granice: Devices charged or powered through a USB cable (phone, tablet, earbuds, e-reader, power bank, etc.); not mains-only appliances or battery-only devices without USB charging
Odgovori: Smartphone; Wireless earbuds; Tablet; E-reader; Power bank; Smartwatch; Fitness tracker; Portable speaker; Handheld games console; Digital camera; Electric toothbrush 🚀; Vape 🚀

### K1005_02 – Name an appliance you plug into a mains socket in a household in the British Isles
Granice: Electrical appliances or devices that run on mains power from a wall socket; not battery-only devices and not USB charging alone
Sumnjivo: preklapanje 0.41
Odgovori: Kettle; Toaster; Washing machine; Fridge; Microwave; Television; Hairdryer; Vacuum cleaner; Dishwasher; Tumble dryer; Iron; Electric oven; Lamp; Electric heater; Hair straighteners; Electric blanket 🚀; Bread maker 🚀

### K1006_02 – Name an electronic device that is typically found in a living room.
Granice: Electronic devices normally used in or kept in a living room; not kitchen appliances, not grooming devices, not phones or computers.
Odgovori: Television; Radio; Speaker; Stereo system; Soundbar; Subwoofer; Games console; PlayStation; Xbox; Nintendo Switch; DVD player; Blu-ray player; Set-top box; Streaming stick; Smart speaker; Amplifier; Projector; Turntable 🚀; Video recorder; Digital photo frame 🚀

### K1101_02 – Name a well-known over-the-counter tablet or cream sold in pharmacies
Granice: Only tablets and creams sold without prescription in pharmacies in Britain and Ireland; no syrups, sprays, drops, lozenges or prescription-only medicines
Odgovori: Nurofen; Ibuprofen; Paracetamol; Aspirin; Panadol; Anadin; Sudocrem; Savlon; Germolene; E45; Canesten; Hydrocortisone; Piriton; Clarityn; Zirtek; Cetirizine; Gaviscon; Rennie; Imodium; Bepanthen; Daktarin; Anusol 🚀; Preparation H 🚀; Hedex; Migraleve; Nytol; Feminax; Lamisil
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0706_01 – Name a computer hardware part or device.
Granice: Physical components and devices of computers (inside or attached); not software, not files, not whole computers or phones
Sumnjivo: preklapanje 0.43
Odgovori: Keyboard; Mouse; Monitor; Printer; Scanner; Speakers; Headphones; Microphone; Webcam; Hard drive; Solid-state drive; RAM; Processor; Graphics card; Motherboard; Power supply; Cooling fan; Heat sink; Sound card; Network card; Router; Modem; USB stick; Touchpad; Trackball; Joystick; Gamepad; DVD drive; CD drive; Floppy disk drive; Tape drive 🚀; Card reader; Graphics tablet; Stylus; Projector; Plotter; Barcode scanner; Docking station; Dongle; Light pen 🚀

### K0801_01 – Name an ingredient for a smoothie or blended drink
Granice: Fruits, vegetables or liquids that are blended into a drink; not appliances, recipes or brands
Odgovori: Banana; Strawberry; Mango; Spinach; Blueberry; Pineapple; Peach; Avocado; Apple; Orange juice; Milk; Coconut water; Almond milk; Kale; Carrot; Raspberry; Kiwi; Papaya; Pear; Cucumber; Celery 🚀; Beetroot 🚀; Lemon; Lime; Cherry; Watermelon; Grape; Ginger

### K0801_02 – Name a brand of household appliances
Granice: Company or brand names of kitchen or home appliances sold in both Europe and the Americas; not shops, not appliance types
Odgovori: Bosch; Philips; Samsung; LG; Whirlpool; Electrolux; Siemens; KitchenAid; Braun; Tefal; Hoover; Dyson; Cuisinart; Black+Decker; GE; Haier; De'Longhi; Panasonic; Sharp; Toshiba; Hitachi; Miele; Kenwood; Moulinex; Beko; Hotpoint; Ariston; Smeg; Russell Hobbs; Breville; Oster; Hamilton Beach; Sunbeam; Mr. Coffee; Frigidaire; Maytag; Rowenta; Krups; Nespresso; Thermomix; Indesit; Candy 🚀; Zanussi 🚀; Gorenje

### K0802_01 – Name a food or dish that is usually eaten with a spoon.
Granice: Food or dish mainly eaten with a spoon, not mainly with a fork or knife; not the utensil itself
Odgovori: soup; porridge; yogurt; ice cream; pudding; risotto; custard; crème brûlée; mousse; sorbet; stew; mashed potatoes; chowder; borscht; rice pudding; tiramisu; applesauce; grits; pho; congee; gruel; pozole; caviar 🚀; Eton mess 🚀

### K0802_02 – Name a food typically fried in a frying pan.
Granice: Food usually cooked in a shallow pan on the stovetop with a little fat; not oven-baked dishes, not deep-fried in a deep fryer
Odgovori: fried egg; bacon; pancake; sausage; hamburger patty; steak; pork chop; omelette; hash browns; fish fillet; mushrooms; shrimp; schnitzel; chicken breast; onions; garlic; halloumi; tofu; French toast; crêpe; courgette; plantain; salmon fillet; tortilla española; arepa; Spam 🚀; fried green tomatoes 🚀

### K0803_02 – Name a tree or shrub commonly found in gardens or parks.
Granice: Woody plant (tree or bush) planted in gardens or parks for shade, hedges or looks; not flowers, herbs, crops, fruit trees or berry bushes.
Odgovori: Oak; Birch; Maple; Pine; Willow; Beech; Horse chestnut; Lime tree; Plane tree; Ash; Spruce; Fir; Cedar; Cypress; Magnolia; Holly; Boxwood; Privet; Hydrangea; Lilac; Rhododendron; Forsythia; Elm 🚀; Larch; Poplar; Hornbeam; Rowan; Yew; Juniper; Azalea; Cherry laurel; Hazel; Buddleja; Camellia; Viburnum; Dogwood; Hawthorn; Heather; Hibiscus; Ginkgo; Monkey puzzle tree 🚀; Oleander; Spiraea; Mahonia; Witch hazel; Broom; Gorse

### K0804_01 – Name an object or fixture usually found in a bathroom.
Granice: Anything typically installed or kept in a bathroom (fixtures, fittings, appliances, accessories, toiletries); not the room itself and not furniture from other rooms.
Odgovori: toilet; bathtub; shower; sink; mirror; towel; toothbrush; shower curtain; tap; toilet paper; bath mat; soap; medicine cabinet; towel rail; bidet; plunger; hair dryer; bathroom scale; loofah 🚀; shower head; bath sponge; toothpaste; shampoo; cistern; drain plug; wash cloth 🚀

### K0804_02 – Name a material that furniture is made of.
Granice: Materials used to make furniture (woods, metals, plastics, fabrics, leathers, stone, glass, etc.); not specific furniture pieces, brands or finished products.
Odgovori: oak; pine; wood; metal; steel; glass; leather; plastic; cotton; velvet; wool; linen; beech; walnut; mahogany; teak; birch; maple; cherry wood; ash wood; MDF; particleboard; plywood; aluminium; iron; chrome; rattan; wicker; bamboo; marble; granite; cork 🚀; polyester; silk; foam; rubber wood 🚀

### K0805_01 – Name a cleaning tool or product used to clean a home
Granice: Items used to clean rooms, floors, surfaces or toilets; laundry items such as detergent, fabric softener and ironing items do not count.
Odgovori: Broom; Mop; Vacuum cleaner; Sponge; Bucket; Dustpan; Scrubbing brush; Toilet brush; Toilet plunger 🚀; Duster; Dishcloth; Microfibre cloth; Chamois leather 🚀; Rubber gloves; Squeegee; Steel wool; Scouring pad; All-purpose cleaner; Glass cleaner; Disinfectant; Furniture polish; Dishwashing liquid; Oven cleaner; Limescale remover; Carpet cleaner; Cleaning wipes

### K0806_01 – Name a nut or seed.
Granice: Edible nuts and seeds eaten as food or used as ingredients; not oils, butters, milks or spices.
Odgovori: Almond; Walnut; Peanut; Cashew; Hazelnut; Pistachio; Pecan; Macadamia; Brazil nut; Pine nut; Chestnut; Coconut; Sesame; Sunflower seed; Pumpkin seed; Chia; Flaxseed; Hemp seed; Poppy seed; Watermelon seed; Mustard seed; Acorn; Kola nut; Pili nut; Beechnut; Ginkgo nut 🚀; Lotus seed 🚀

### K0901_01 – Name a pastry or baked good sold in a bakery
Granice: baked items other than bread; not desserts or ice cream
Odgovori: Croissant; Pain au chocolat; Danish pastry; Muffin; Scone; Quiche; Sausage roll; Cornish pasty; Empanada; Turnover; Börek; Spanakopita; Bear claw; Kouign-amann; Gougère; Vol-au-vent; Palmier 🚀; Sfogliatella 🚀

### K0901_02 – Name a type of bread or roll
Granice: any kind of bread, bun or roll
Odgovori: Baguette; Sourdough; Ciabatta; Focaccia; Rye bread; Whole wheat bread; White bread; Brioche; Bagel; Pretzel; Challah; Pita; Naan; Tortilla; Chapati; Hamburger bun; Hot dog bun; Kaiser roll; Soda bread; Pumpernickel; Cornbread; Matzo; Panettone; Lavash; Arepa; Simit; Bolillo; Pandesal 🚀; Injera 🚀

### K0902_01 – Name a pickled or preserved food from the deli or grocery shelf.
Granice: Food preserved in vinegar, brine, salt or smoke. Not fish or seafood, not cheese, not cured meats (ham, salami, bacon); not fresh, frozen or dried foods.
Odgovori: Pickle; Sauerkraut; Olives; Kimchi; Capers; Pickled onions; Pickled beetroot; Cornichon; Giardiniera; Pickled red cabbage; Pickled eggs; Chutney; Piccalilli; Relish; Pickled ginger; Umeboshi; Tsukemono; Miso; Preserved lemon 🚀; Pickled walnuts 🚀

### K0903_01 – Name a fast food or street food item popular in British and Irish takeaways and chip shops
Granice: Sweet desserts and cakes do not count; the item must be sold at a fast food chain, takeaway or street stall
Odgovori: Fish and chips; Chips; Kebab; Chicken tikka masala; Pizza; Burger; Fried chicken; Cornish pasty; Sausage roll; Scotch egg; Meat pie; Bacon butty; Chicken nuggets; Jacket potato; Chicken curry; Samosa; Onion bhaji; Pie and mash; Mushy peas; Haggis supper; Battered Mars bar 🚀; Chip butty 🚀; Hot dog; Ice cream van ice cream

### K0903_02 – Name a savoury traditional food eaten at Christmas, Easter, Burns Night or St Patrick's Day in Britain or Ireland
Granice: Sweet desserts, cakes and puddings do not count; the dish must be savoury and tied to one of these occasions
Odgovori: Roast turkey; Pigs in blankets; Roast potatoes; Stuffing; Cranberry sauce; Brussels sprouts; Bread sauce; Christmas ham; Roast goose; Yorkshire pudding; Roast parsnips; Smoked salmon; Haggis; Neeps and tatties; Roast lamb; Corned beef and cabbage; Irish stew; Irish coddle; Bubble and squeak 🚀; Stilton 🚀

### K0904_01 – Name a salad ingredient
Granice: Items you commonly put in a salad; not dressings or whole dishes
Sumnjivo: preklapanje 0.30
Odgovori: Lettuce; Tomato; Cucumber; Carrot; Onion; Red onion; Spring onion; Spinach; Arugula; Kale; Red cabbage; Bell pepper; Avocado; Egg; Croutons; Olives; Feta; Mozzarella; Parmesan; Chickpeas; Sweetcorn; Radish; Beetroot; Celery; Chicken; Tuna; Bacon; Mushrooms; Apple; Grapes; Mango; Pomegranate seeds; Walnuts; Pine nuts; Pumpkin seeds; Sunflower seeds; Raisins; Quinoa; Pasta; Bean sprouts; Parsley; Basil; Mint; Dandelion leaves 🚀; Nasturtium flowers 🚀

### K0905_01 – Name a hot drink or type of coffee.
Granice: Any hot beverage (coffee, tea, chocolate, etc.) or a named coffee preparation; not spirits or liqueurs, not cold drinks, not brand names.
Odgovori: Espresso; Cappuccino; Latte; Americano; Black coffee; Tea; Hot chocolate; Green tea; Black tea; Mocha; Macchiato; Flat white; Cortado; Ristretto; Lungo; Filter coffee; Turkish coffee; Café au lait; Café con leche; Vienna coffee 🚀; Irish coffee; Chai; Matcha; Mate; Rooibos; Chamomile tea; Peppermint tea; Earl Grey; English breakfast tea; Mulled wine; Hot toddy 🚀; Cocoa; Instant coffee; Decaf coffee; Greek coffee; Ginger tea; Lemon tea

### K0906_01 – Name a product made from chocolate.
Granice: Any sweet or food product made mainly from chocolate, e.g. bars, drinks, spreads, cakes, sweets; not plain cocoa beans or products that only taste of chocolate.
Odgovori: Chocolate bar; Hot chocolate; Chocolate spread; Truffle; Praline; Chocolate mousse; Brownie; Chocolate chip cookie; Chocolate egg; Chocolate cake; Cocoa powder; Ganache; Chocolate chips; Chocolate fondue; Chocolate orange; Mendiant; Chocolate-covered nuts; Chocolate salami 🚀; Chocolate-covered bacon 🚀

### K1001_01 – Name a car safety feature.
Granice: Only safety equipment or systems built into a car; not general car parts or driving comfort features
Odgovori: Seat belt; Airbag; Anti-lock brakes; Electronic stability control; Crumple zone; Child seat anchors; Head restraint; Traction control; Rear view camera; Parking sensors; Tyre pressure monitoring system; Automatic emergency braking; Blind spot warning; Lane departure warning; Brake assist; Pedestrian airbag; Collapsible steering column 🚀; Padded dashboard 🚀

### K1001_02 – Name a control inside a car that the driver or a passenger can operate.
Granice: Only controls inside the car, such as switches, levers, knobs and pedals; not engine parts or exterior lights
Odgovori: Steering wheel; Horn; Indicator stalk; Windscreen wiper switch; Hazard warning button; Gear lever; Handbrake; Accelerator pedal; Brake pedal; Clutch pedal; Radio; Volume knob; Air conditioning button; Heater control; Demister button; Power window switch; Central locking button; Ignition switch; Cruise control switch; Headlight switch; Sunroof switch; Seat heating button; Cigarette lighter 🚀; Fuel flap release 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1905_01 – Name a famous baseball player (past or present).
Granice: Any professional baseball player known worldwide, from MLB or any other league, past or present; not coaches, managers, teams or fictional players.
Odgovori: Babe Ruth; Lou Gehrig; Jackie Robinson; Ichiro Suzuki; Shohei Ohtani; Hank Aaron; Willie Mays; Joe DiMaggio; Derek Jeter; Mickey Mantle; Barry Bonds; Ken Griffey Jr.; Alex Rodriguez; Mike Trout; Aaron Judge; Roberto Clemente; Nolan Ryan; Yogi Berra 🚀; Pete Rose; Cal Ripken Jr.; Roger Clemens; Mariano Rivera; Bryce Harper; David Ortiz; Ted Williams; Albert Pujols; Ty Cobb; Cy Young; Randy Johnson; Sandy Koufax; Pedro Martinez; Stan Musial; Johnny Bench; Reggie Jackson; Rickey Henderson; Greg Maddux; Vladimir Guerrero; Miguel Cabrera; Juan Soto; Ronald Acuña Jr.; Yadier Molina; Manny Ramirez; Hideki Matsui; Satchel Paige; Mike Schmidt; George Brett; Tom Seaver; Ozzie Smith; Mike Piazza; José Altuve; Ernie Banks; Sadaharu Oh; Hideo Nomo; Tony Gwynn; Fernando Valenzuela; Mookie Betts; Yu Darvish; Masahiro Tanaka; Hyun-Jin Ryu; Park Chan-ho; Wang Chien-ming; Yoshinobu Yamamoto; Yasiel Puig; Freddie Freeman; Christy Mathewson; Honus Wagner; Walter Johnson; Joe Morgan; Rod Carew; Hank Greenberg; Jimmie Foxx; Bob Feller; Warren Spahn; Juan Marichal; Orlando Cepeda; Tony Perez; Ryne Sandberg; Bartolo Colón 🚀; Mel Ott; Lefty Grove

### K1906_01 – Name a Formula 1 driver.
Granice: Any driver who has started at least one Formula 1 World Championship race, current or past, and is from a European or American country.
Odgovori: Lewis Hamilton; Michael Schumacher; Ayrton Senna; Max Verstappen; Sebastian Vettel; Fernando Alonso; Niki Lauda; Alain Prost; Juan Manuel Fangio; Stirling Moss; Nelson Piquet; Emerson Fittipaldi; Jackie Stewart; Jim Clark; Mika Häkkinen; Kimi Räikkönen; Nigel Mansell; Jenson Button; Felipe Massa; Rubens Barrichello; Mario Andretti; Gilles Villeneuve; Sergio Pérez; Carlos Sainz; Charles Leclerc; Lando Norris; George Russell; Graham Hill 🚀; Damon Hill; Jacques Villeneuve; Nico Rosberg; Keke Rosberg; Alberto Ascari; Giuseppe Farina; Jochen Rindt; Gerhard Berger; Ronnie Peterson; Jean Alesi; Riccardo Patrese; Jarno Trulli; Alex Zanardi; Michele Alboreto; David Coulthard; Mike Hawthorn; Dan Gurney; Phil Hill; Juan Pablo Montoya; Lance Stroll; Kevin Magnussen; Valtteri Bottas; Nico Hülkenberg; Pierre Gasly; Esteban Ocon; Mick Schumacher; Jules Bianchi; Carlos Reutemann; Pedro Rodríguez; Carlos Pace; Clay Regazzoni; Jo Siffert; Ricardo Rodríguez 🚀; Pastor Maldonado; Stoffel Vandoorne; Marcus Ericsson; Antonio Giovinazzi; Franco Colapinto; Jacques Laffite; Wolfgang von Trips; Hans-Joachim Stuck; Eddie Cheever; Michael Andretti; Peter Revson; Eddie Irvine; Johnny Herbert; Alexander Wurz; Didier Pironi

### K2001_01 – Name the young of an animal.
Granice: The name of a baby or young animal of any kind, wild or domestic; not a group name such as herd, flock or pride.
Odgovori: Calf; Foal; Puppy; Kitten; Lamb; Kid; Piglet; Chick; Duckling; Gosling; Cub; Fawn; Leveret; Cygnet; Eaglet; Owlet; Tadpole; Caterpillar; Cria 🚀; Elver 🚀

### K2001_02 – Name a wild animal that lives in forests.
Granice: A wild land animal typical of forests in Europe or the Americas; not a pet, farm animal, insect or water animal.
Odgovori: Wolf; Red deer; Wild boar; Brown bear; Moose; Lynx; Red fox; Badger; Pine marten; Roe deer; White-tailed deer; Black bear; Bobcat; Cougar; Raccoon; Opossum; Skunk; Porcupine; Hedgehog; Red squirrel; Grey squirrel; Weasel; Hazel dormouse 🚀; Fisher 🚀

### K2002_01 – Name a herding or working dog breed.
Granice: Breeds originally bred for guarding, herding or pulling (sleds, carts or loads). Hunting, retrieving, companion-only and very large breeds count only if they were also bred for one of these jobs.
Odgovori: German Shepherd; Border Collie; Siberian Husky; Rottweiler; Doberman Pinscher; Australian Cattle Dog; Australian Shepherd; Pembroke Welsh Corgi; Shetland Sheepdog; Alaskan Malamute; Belgian Malinois; Old English Sheepdog; Rough Collie; Samoyed; Great Pyrenees; Dutch Shepherd; Australian Kelpie; Briard; Cardigan Welsh Corgi; Kangal; Anatolian Shepherd Dog; Maremma Sheepdog; Komondor 🚀; Schipperke 🚀; Bouvier des Flandres; Beauceron; Belgian Tervuren; Puli; Greenland Dog

### K2003_01 – Name a water bird.
Granice: A bird that lives on or near lakes, rivers, marshes, coasts or the open sea. Does not count birds that live only in woods, fields or towns.
Sumnjivo: preklapanje 0.33
Odgovori: Mallard; Duck; Swan; Goose; Seagull; Heron; Penguin; Pelican; Puffin; Cormorant; Flamingo; Kingfisher; Albatross; Egret; Ibis; Gannet; Tern; Coot; Moorhen; Loon 🚀; Dipper 🚀

### K2003_02 – Name a bird that migrates with the seasons.
Granice: A bird that flies south or north every year with the changing seasons to find food or warmth. Does not count birds that only move locally or stay in the same place all year.
Odgovori: Swallow; Swift; Cuckoo; Stork; Crane; Sandhill crane; Whooping crane 🚀; Goose; Osprey; Hummingbird; Arctic tern 🚀; Nightingale; Turtle dove; Oriole; Bobolink; Quail; Warbler; Redstart; Wheatear; Pied flycatcher; Sandpiper; Peregrine falcon

### K2004_01 – Name an animal that lives in the polar regions
Granice: Land animals and birds living in the Arctic or Antarctic; sea mammals and fish do not count
Odgovori: Polar bear; Arctic fox; Emperor penguin; Snowy owl; Arctic wolf; Reindeer; Musk ox; Arctic hare; Lemming; Arctic tern; Gentoo penguin; Chinstrap penguin; Rockhopper penguin; Rock ptarmigan; Stoat; Arctic ground squirrel 🚀; Snow bunting 🚀

### K2005_01 – Name a small creepy-crawly that lives in gardens
Granice: Small invertebrate (insect, spider, worm, snail, slug, woodlouse or similar) living in or around gardens; not birds, mammals, reptiles or plants
Odgovori: Ladybird; Earthworm; Snail; Slug; Spider; Ant; Beetle; Woodlouse; Centipede; Millipede; Earwig; Caterpillar; Aphid; Cricket; Grasshopper; Mole cricket 🚀; Pill millipede 🚀

### K2006_01 – Name a product or animal you can buy at a pet shop
Granice: Food, equipment or animals sold for pets; not services such as grooming or vet visits
Odgovori: Dog food; Cat food; Fish food; Bird seed; Cat litter; Dog leash; Dog collar; Cat toy; Dog bed; Aquarium; Hamster wheel; Scratching post; Pet carrier; Chew toy; Dental chew; Flea collar; Pet shampoo; Nail clippers; Bird cage; Reptile heat lamp; Hay; Catnip; Aquarium filter; Live feeder crickets 🚀; Pet hair dryer 🚀; Goldfish; Hamster; Guinea pig; Budgerigar; Puppy; Kitten

### K2006_02 – Name a small pet other than a dog or cat
Granice: Animals kept in homes, including fish and birds; not farm animals and not wild animals
Odgovori: Hamster; Guinea pig; Rabbit; Goldfish; Budgerigar; Canary; Parrot; Cockatiel; Gerbil; Mouse; Rat; Ferret; Chinchilla; Hedgehog; Turtle; Tortoise; Corn snake; Bearded dragon; Leopard gecko; Betta fish; Axolotl; Hermit crab 🚀; Sugar glider 🚀; Degu; Hamster Roborovski; Tetra fish; Zebra finch; Cat-like pet ferret

### K2101_01 – Name a type of wood used for making furniture.
Granice: Name a tree or its wood that is commonly used for furniture. Not a manufactured board (plywood, MDF, chipboard), not a finish, glue or tool.
Sumnjivo: preklapanje 0.47
Odgovori: Oak; Pine; Teak; Mahogany; Walnut; Beech; Cherry; Maple; Birch; Ash; Cedar; Rosewood; Ebony; Elm; Spruce; Poplar; Chestnut; Fir; Hickory; Sapele; Iroko; Wenge; Padauk; Sycamore; Alder; Larch; Yew; Willow; Olive wood; Redwood; Zebrawood 🚀; Kauri 🚀; Bubinga; Jarrah; Satinwood

### K2102_01 – Name a tool used for gardening.
Granice: Hand tools or small powered tools used to dig, cut, rake, water or mow in a garden or on a lawn; not whole vehicles, buildings or plants.
Sumnjivo: preklapanje 0.43
Odgovori: Spade; Shovel; Garden fork; Rake; Hoe; Trowel; Pruning shears; Loppers; Hedge trimmer; Garden hose; Watering can; Sprinkler; Wheelbarrow; Lawn mower; Scythe; Sickle; String trimmer; Leaf blower; Rotavator; Cultivator; Lawn edger; Aerator; Spreader; Sprayer; Dibber 🚀; Hori hori 🚀; Mattock; Pick; Sieve; Pitchfork; Chainsaw

### K2103_01 – Name a dish made with mushrooms.
Granice: A meal or recipe where mushrooms are a main ingredient. Not a single mushroom species, not mushrooms alone, and not a dish where mushrooms are only a minor garnish.
Odgovori: Mushroom risotto; Mushroom soup; Mushroom omelette; Garlic mushrooms; Stuffed mushrooms; Beef stroganoff; Mushroom pizza; Garlic mushrooms on toast; Mushroom gravy; Mushroom croquettes; Mushroom quiche; Mushroom stew; Chicken and mushroom pie; Pierogi with mushrooms; Polish mushroom soup; Matsutake rice 🚀; Songi bulgogi 🚀

### K2103_02 – Name an edible mushroom.
Granice: A mushroom species that people eat, wild or cultivated, after correct preparation. Not poisonous species, not dishes, and not other fungi such as yeasts or moulds.
Odgovori: Button mushroom; Porcini; Chanterelle; Oyster mushroom; Shiitake; Morel; Enoki; Shimeji; Maitake; Honey fungus; Giant puffball; Parasol mushroom; Wood ear; Chicken of the woods; Lion's mane; Field blewit; Saffron milk cap; Hedgehog mushroom 🚀; Black trumpet 🚀

### K2104_01 – Name an item used to look after plants.
Granice: Counts: tools, products and equipment for watering, feeding, protecting or pruning plants. Not: the plants themselves, seeds, places or services.
Odgovori: Watering can; Garden hose; Pruning shears; Fertilizer; Potting soil; Plant pot; Spray bottle; Garden gloves; Trowel; Compost; Mulch; Grow light; Moisture meter; Pesticide; Neem oil; Insecticidal soap; Fungicide; Plant stakes; Garden twine; Loppers; Hori hori knife 🚀; Rain barrel 🚀; Soaker hose; Perlite; Vermiculite; Saucer; Self-watering pot; Heat mat; Soil test kit; Humidifier; Rooting hormone; Sphagnum moss; Plant labels; Garden fork; Shovel; Hedge trimmer; Slug pellets; Copper tape; Insect netting; Cloche

### K2105_01 – Name a seed used in cooking or baking
Granice: Seeds eaten as food, e.g. sprinkled on bread or used in dishes or baking; not nuts, not cereal grains, not spices made from leaves or herbs
Sumnjivo: preklapanje 0.33
Odgovori: Sesame seed; Poppy seed; Sunflower seed; Pumpkin seed; Mustard seed; Flaxseed; Chia seed; Caraway seed; Fennel seed; Cumin seed; Coriander seed; Quinoa; Buckwheat; Anise seed; Dill seed; Celery seed; Hemp seed; Nigella seed 🚀; Amaranth 🚀; Psyllium seed; Watermelon seed

### K2201_01 – Name a mineral, rock or gemstone.
Granice: Any specific named mineral, rock or gemstone (e.g. quartz, granite, ruby). No general terms like "stone", "crystal" or "rock"; no chemical elements or gases.
Odgovori: Quartz; Granite; Diamond; Ruby; Emerald; Sapphire; Amethyst; Marble; Limestone; Basalt; Sandstone; Slate; Obsidian 🚀; Pumice 🚀; Jade; Opal; Topaz; Turquoise; Lapis lazuli; Agate; Onyx; Jasper; Chalcedony; Feldspar; Mica; Calcite; Gypsum; Halite; Talc; Fluorite; Apatite; Corundum; Beryl; Garnet; Tourmaline; Zircon; Peridot; Spinel; Malachite; Azurite; Hematite; Magnetite; Pyrite; Galena; Cinnabar; Graphite; Gneiss; Shale; Quartzite; Gabbro; Andesite; Rhyolite; Dolomite; Chert; Flint; Kaolinite; Bauxite; Serpentine; Kyanite; Labradorite; Sodalite; Cassiterite; Rutile; Selenite; Rose quartz; Smoky quartz; Citrine; Moonstone; Tanzanite; Alexandrite; Pegmatite; Tuff; Travertine; Diorite; Syenite; Dolerite

### K2202_01 – Name a real astronaut or space pioneer
Granice: Real people who flew in space or shaped spaceflight through science or engineering; no fictional characters, no animals
Odgovori: Neil Armstrong; Buzz Aldrin; Yuri Gagarin; Valentina Tereshkova; Alan Shepard; John Glenn; Sally Ride; Michael Collins; Chris Hadfield; Sergei Korolev; Wernher von Braun; Konstantin Tsiolkovsky; Robert Goddard; Hermann Oberth; Yuri Kondratyuk; Gus Grissom; Jim Lovell; Gene Cernan; Alexei Leonov; Gherman Titov; Svetlana Savitskaya; Christa McAuliffe; Kalpana Chawla; Mae Jemison; Helen Sharman; Marc Garneau; Rakesh Sharma; Yang Liwei; Peggy Whitson; Sunita Williams; Scott Kelly; Samantha Cristoforetti; Thomas Pesquet; Katherine Johnson; Ellen Ochoa; Franklin Chang-Díaz 🚀; Dennis Tito 🚀; Ed White; Pete Conrad; Deke Slayton; Theodore von Kármán; Sergei Krikalev; Eileen Collins; Kathryn Sullivan; Marcos Pontes

### K2203_01 – Name a branch of science.
Granice: Only named fields of science (e.g. physics, biology). Not single theories, scientists, tools, or discoveries.
Odgovori: Physics; Chemistry; Biology; Astronomy; Geology; Mathematics; Psychology; Sociology; Economics; Anthropology; Archaeology; Meteorology; Ecology; Genetics; Botany; Zoology; Neuroscience; Biochemistry; Astrophysics; Cosmology; Paleontology; Oceanography; Seismology; Climatology; Epidemiology; Pharmacology; Immunology; Virology; Microbiology; Mineralogy; Hydrology; Glaciology; Toxicology; Mycology; Entomology; Volcanology; Ornithology; Speleology 🚀; Dendrochronology 🚀
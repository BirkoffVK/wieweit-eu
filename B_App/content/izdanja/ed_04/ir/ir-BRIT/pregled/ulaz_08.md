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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1902_01 – Name a winter activity in snow or cold weather that is not a sport.
Granice: Recreational fun in snow or cold weather; not competitive sports and not winter sports on ice or skis.
Sumnjivo: malo odgovora (9)
Odgovori: Sledging; Building a snowman; Snowball fight; Snow angel 🚀; Christmas Day swim 🚀; Snow sculpture; Igloo building; Sleigh riding; Snow fort

### K1904_01 – Name a type of place where people go swimming across the British Isles
Granice: Types of places only (e.g. lake, sea); not a named pool, beach, lake or lido; no swimming styles or activities
Odgovori: swimming pool; sea; beach; lake; river; public baths; lido; reservoir; quarry 🚀; rock pool 🚀; harbour; cove; estuary

### K1904_02 – Name a swimming accessory or pool item used at a pool or beach across the British Isles
Granice: Things used at a pool or beach for swimming, relaxing or safety; not swimwear or clothing; not named brands
Odgovori: swimming goggles; towel; swimming cap; armbands; swim fins; snorkel; lifebuoy; rubber ring; pool noodle; kickboard; lifeguard chair; sun lounger; beach umbrella; lane rope 🚀; pull buoy 🚀

### K1905_01 – Name a team sport played with a ball.
Granice: Team sport in which the ball is not hit with a bat, racket, stick or cue; individual sports and ball games without teams do not count.
Sumnjivo: preklapanje 0.35
Odgovori: Football; Rugby union; Basketball; Volleyball; Netball; Handball; Water polo; American football; Gaelic football; Rugby league; Australian rules football; Canadian football; Rugby sevens; Futsal; Beach volleyball; Dodgeball; Kickball; Korfball 🚀; Goalball 🚀; Sepak takraw

### K1906_01 – Name a cyclist from Great Britain or Ireland who has ridden the Tour de France.
Granice: Count only riders who started at least one Tour de France and hold British or Irish nationality. Riders from other countries and riders who never started the Tour do not count.
Odgovori: Bradley Wiggins; Chris Froome 🚀; Geraint Thomas; Mark Cavendish; Sean Kelly; Stephen Roche; Tom Simpson; Robert Millar; David Millar; Sam Bennett; Simon Yates; Adam Yates; Dan Martin; Nicolas Roche; Barry Hoban 🚀

### K2001_01 – Name a small wild mammal seen in gardens and parks in Britain or Ireland.
Granice: Small wild mammals only (up to rabbit size); no birds, no pets, no reptiles or insects; no large animals such as deer or foxes.
Odgovori: Hedgehog; European rabbit; Grey squirrel; Red squirrel; Wood mouse; House mouse; Brown rat; European mole; Bank vole; Field vole; Common shrew; Pygmy shrew 🚀; Water shrew; Stoat; Weasel; Common pipistrelle; Soprano pipistrelle; Brown long-eared bat; Harvest mouse 🚀

### K2001_02 – Name a fish that lives wild in rivers, lakes or the sea around Britain and Ireland.
Granice: Fish species that live wild in these waters; aquarium and ornamental fish do not count.
Odgovori: Atlantic salmon; Brown trout; European eel; Atlantic cod; Haddock; Atlantic mackerel; Atlantic herring; European seabass; Plaice; Northern pike; European perch; Roach; Chub; Common carp; Three-spined stickleback; Minnow; Pollock; Rainbow trout; Ocean sunfish 🚀; Short-snouted seahorse 🚀

### K2003_01 – Name a water bird that lives on fresh water (lakes, rivers, ponds) in Britain or Ireland.
Granice: Counts: ducks, swans, geese, herons and other birds that live on fresh water in Britain or Ireland. Does not count: seabirds that mainly live at sea, and birds kept in zoos or as pets.
Odgovori: Mallard; Mute Swan; Grey Heron; Canada Goose; Greylag Goose; Tufted Duck; Eurasian Coot; Moorhen; Great Crested Grebe; Little Grebe; Whooper Swan; Teal; Wigeon; Gadwall; Pintail; Shoveler; Pochard; Goldeneye; Goosander; Water Rail; Little Egret; Bewick's Swan; Egyptian Goose 🚀; Dipper 🚀

### K2003_02 – Name a wild bird in Britain or Ireland that is known for its bright colours.
Granice: Counts: birds living wild in Britain or Ireland (including long-established feral birds) that are known for bright or striking colours. Does not count: zoo birds, pet birds and birds only seen as rare, one-off visitors.
Odgovori: Kingfisher; Goldfinch; Robin; Puffin; Blue Tit; Bullfinch; Greenfinch; Yellowhammer; Chaffinch; Siskin; Stonechat; Great Spotted Woodpecker; Green Woodpecker; Jay; Pheasant; Nuthatch; Redstart; Yellow Wagtail; Grey Wagtail; Hawfinch; Goldcrest 🚀; Mandarin Duck 🚀

### K2004_01 – Name a monkey or ape you could see in a zoo in Britain or Ireland.
Granice: Any monkey or ape species a visitor could see in a zoo in Britain or Ireland. Lemurs, lorises and bushbabies do not count.
Odgovori: Chimpanzee; Gorilla; Orangutan; Gibbon; Siamang; Bonobo; Barbary macaque 🚀; Rhesus macaque; Japanese macaque; Mandrill; Drill; Capuchin; Squirrel monkey; Common marmoset; Golden lion tamarin; Tamarin; Spider monkey; Howler monkey; Proboscis monkey 🚀; Colobus; Hamadryas baboon; Olive baboon; Vervet monkey; Owl monkey; Woolly monkey; Langur; Patas monkey; Mangabey; Talapoin; Mona monkey; Diana monkey; Titi monkey; Uakari; Saki; Emperor tamarin; Cotton-top tamarin; Gelada; Douc langur

### K2005_01 – Name a butterfly or moth found in Britain or Ireland.
Granice: Named species or well-known common name of a wild butterfly or moth in GB or IE; no generic words like "moth" or "butterfly", no caterpillars.
Odgovori: Red Admiral; Peacock; Small Tortoiseshell; Painted Lady; Comma; Brimstone; Orange-tip; Large White; Small White; Green-veined White; Meadow Brown; Gatekeeper; Ringlet; Speckled Wood; Small Copper; Common Blue; Holly Blue; Adonis Blue; Swallowtail; Clouded Yellow; Purple Emperor; Camberwell Beauty 🚀; Garden Tiger; Hummingbird Hawk-moth 🚀; Elephant Hawk-moth; Privet Hawk-moth; Death's-head Hawk-moth; Peppered Moth; Emperor Moth; Cinnabar; Six-spot Burnet; Magpie Moth; Lackey Moth; Silver Y; Kentish Glory; Ghost Moth; Poplar Hawk-moth; Lime Hawk-moth; Eyed Hawk-moth; Goat Moth; Mother Shipton; Buff-tip; Angle Shades; Brown-tail; Oak Eggar; Pale Tussock

### K2006_01 – Name a horse or pony breed known in the British Isles.
Granice: Any recognised horse or pony breed (draught, riding, racing, native or imported); not single named horses, colours or crossbreeds.
Odgovori: Shetland pony; Shire horse; Clydesdale; Thoroughbred; Arab; Connemara pony; Welsh Cob; Exmoor pony; New Forest pony; Dartmoor pony; Suffolk Punch; Irish Draught; Hackney; Highland pony; Fell pony; Dales pony; Welsh Mountain pony; Cleveland Bay 🚀; Eriskay pony 🚀; Irish Sport Horse; Hanoverian; Percheron; Lipizzaner; Andalusian; Friesian; Appaloosa; Mustang; Quarter Horse; Haflinger; Icelandic horse

### K2102_01 – Name a weed or common wild plant that grows by itself in fields, verges or gardens in Britain or Ireland.
Granice: Any plant that grows wild without being sown or planted, found in fields, roadsides, hedgerows or gardens. No trees, no crops and no garden plants that were planted on purpose.
Odgovori: Dandelion; Stinging nettle; Creeping thistle; Broad-leaved dock; Field bindweed; Common chickweed; Groundsel; Couch grass; Common ragwort; Ribwort plantain; Cleavers; Shepherd's purse; Common sorrel; Ground elder; Japanese knotweed; Scarlet pimpernel 🚀; Himalayan balsam 🚀; Common field speedwell; Red dead-nettle; Mayweed; Common poppy; Bramble; Creeping buttercup; Ox-eye daisy; White clover; Cow parsley; Rosebay willowherb; Hogweed; Common horsetail; Yarrow; Hairy bittercress; Cat's-ear; Dove's-foot cranesbill; Herb Robert; Sow thistle; Charlock; Fat hen; Redshank; Knotgrass

### K2104_01 – Name a cactus or succulent plant that people commonly keep as an indoor houseplant in the British Isles.
Granice: Cacti and succulents (plants with thick, water-storing leaves or stems) kept indoors as houseplants. Not plants grown only outdoors, not cut flowers, not general garden shrubs.
Odgovori: Aloe vera; Christmas cactus; Snake plant; Jade plant; Echeveria; Golden barrel cactus; Crown of thorns; Kalanchoe; Haworthia; Agave; Stonecrop; Zebra plant; Mammillaria; Burro's tail 🚀; Lithops 🚀; Desert rose; Aeonium; Ponytail palm; Easter cactus; Rhipsalis; Star cactus; Gasteria; Epiphyllum; Rat tail cactus; Echinopsis; Stapelia

### K2106_01 – Name a berry that is eaten raw or made into jam or preserves in Britain or Ireland.
Granice: Berries eaten raw or as jam or preserves; no tree nuts and no berries used only as medicine or in drinks.
Odgovori: Strawberry; Raspberry; Blackberry; Blueberry; Gooseberry; Redcurrant; Blackcurrant; Whitecurrant; Bilberry; Cranberry; Elderberry; Mulberry; Loganberry 🚀; Tayberry 🚀; Cloudberry

### K2106_02 – Name a shrub that is planted as a hedge or as an ornamental bush in gardens in Britain or Ireland.
Granice: Woody shrubs planted as hedges or ornamental bushes in gardens; no trees, no herbs, no climbers.
Odgovori: Privet; Holly; Hawthorn; Blackthorn; Hazel; Box; Laurel; Rhododendron; Hydrangea; Lavender; Buddleia; Forsythia; Fuchsia 🚀; Escallonia; Hebe; Viburnum; Berberis; Cotoneaster; Gorse; Elder; Dogwood; Sea buckthorn 🚀; Camellia; Lilac; Mock orange

### K2202_01 – Name an astronomer or space explorer who was born or worked in Great Britain or Ireland.
Granice: Real people only, living or dead, who were born or worked in Great Britain or Ireland; not fictional characters; not the place or institution alone.
Odgovori: Isaac Newton; Edmond Halley; Stephen Hawking; William Herschel; Caroline Herschel; John Herschel; Patrick Moore; Brian Cox; Arthur C. Clarke; Tim Peake; Helen Sharman; Jocelyn Bell Burnell; Martin Rees; Fred Hoyle; William Parsons; Agnes Clerke; Annie Maunder; Robert Ball; Nevil Maskelyne; John Flamsteed; Margaret Burbidge; Piers Sellers; Michael Foale 🚀; Howard Grubb; Mary Somerville 🚀

### K2203_01 – Name a measuring instrument – a device that measures a quantity such as temperature, length, time, pressure or electricity
Granice: Not units of measurement (metre, degree); not the quantity itself; not general tools like a hammer or a spade
Odgovori: Thermometer; Ruler; Tape measure; Clock; Watch; Stopwatch; Speedometer; Barometer; Scales; Spirit level; Protractor; Fuel gauge; Rain gauge; Odometer; Rev counter; Electricity meter; Gas meter; Water meter; Pedometer 🚀; Breathalyser 🚀; Voltmeter; Micrometer; Vernier caliper; Hygrometer; Anemometer; Ammeter; Oscilloscope; Geiger counter; pH meter; Altimeter; Sextant; Seismometer; Sound level meter; Sphygmomanometer; Hydrometer; Manometer; Galvanometer; Theodolite

### K2204_01 – Name a Nobel Prize winner in physics, chemistry or medicine.
Granice: Any nationality who won a Nobel Prize in Physics, Chemistry, or Physiology or Medicine; not Nobel prizes in literature, peace or economics; not scientists without a Nobel Prize.
Odgovori: Ernest Rutherford; Alexander Fleming; Francis Crick; James Watson; J. J. Thomson; Peter Higgs; Lawrence Bragg; William Henry Bragg; Dorothy Hodgkin; Frederick Sanger; Howard Florey; Paul Dirac; Maurice Wilkins; Ernest Walton; William Campbell; Godfrey Hounsfield; Alan Hodgkin; Andrew Huxley; Max Born 🚀; Abdus Salam 🚀; Ernst Chain; Hans Krebs; Max Perutz; John Kendrew; Paul Nurse; John Gurdon; Andre Geim; Konstantin Novoselov; Brian Josephson; Richard Roberts; Derek Barton; Harold Kroto; John Walker; Peter Mitchell; Anthony Leggett; Peter Mansfield; Tim Hunt; Ronald Ross; Patrick Blackett; Cecil Powell; Martin Ryle; Antony Hewish; Nevill Mott; Edward Appleton; Charles Barkla; Dennis Gabor

### K2205_01 – Name a natural disaster that has hit Great Britain or Ireland
Granice: Named events (specific floods, earthquakes, storms of the past) or types of natural disaster that have occurred there. Not man-made disasters, wars, epidemics or named storms.
Odgovori: Flood; Great Irish Famine; Lynmouth flood; Boscastle flood; Bristol Channel flood of 1607 🚀; Dogger Bank earthquake 🚀; Drought; Landslide; Wildfire; Earthquake; Tornado; Blizzard
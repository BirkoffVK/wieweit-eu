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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1103_01 – Name a doctor or medical scientist who is famous across the British Isles.
Granice: Only real people who were doctors or medical scientists (physicians, surgeons, researchers); not nurses, fictional TV doctors or characters.
Odgovori: Alexander Fleming; Edward Jenner; Joseph Lister; John Snow; William Harvey; Howard Florey; Ronald Ross 🚀; Joseph Bell 🚀; James Young Simpson; William Withering; Patrick Manson; Hugh Owen Thomas; Kathleen Lynn

### K1104_01 – Name an activity people do to relax and calm down.
Granice: Any everyday hobby, pastime or habit done to unwind or reduce stress. Not medicines, drugs, alcohol, or specific products or places.
Odgovori: Walking; Reading; Gardening; Yoga; Listening to music; Swimming; Meditation; Baking; Knitting; Having a bath; Cycling; Jigsaw puzzles; Painting 🚀; Fishing; Birdwatching; Singing in a choir; Wild swimming; Crosswords; Sauna; Tai chi; Forest bathing; Pottering in the shed 🚀; Cooking; Playing an instrument; Watching the sea

### K1105_01 – Name a stretching or fitness exercise.
Granice: Only named exercises or stretches done for fitness or flexibility count; general terms like "stretching" or "cardio" and sport skills like a kick or serve do not count.
Odgovori: Squat; Push-up; Sit-up; Lunge; Plank; Burpee; Jumping jack; Crunch; Pull-up; Bench press; Deadlift; Calf raise; Hamstring stretch; Quad stretch; Child's pose; Downward dog; Glute bridge; Wall sit; Mountain climber; Side plank; Superman 🚀; Bear crawl 🚀; Butterfly stretch; Hip flexor stretch; Shoulder stretch; Chest stretch; Triceps stretch; Russian twist; Leg raise; Dip; Bicep curl; Shoulder press; Kettlebell swing; Step-up; Sumo squat; Sit and reach

### K1105_02 – Name a piece of protective gear worn in sport.
Granice: Only equipment worn on the body to protect it from injury counts; balls, rackets, bikes, boats and clothing that is not protective do not count.
Odgovori: Helmet; Mouthguard; Shin pads; Knee pads; Elbow pads; Shoulder pads; Goggles; Goalkeeper gloves; Boxing gloves; Chest protector; Wrist guards; Knee brace; Ankle brace; Face mask; Visor; Eye guard; Body armour; Back protector; Neck guard; Cricket box 🚀; Scrum cap 🚀; Life jacket

### K1106_01 – Name an object you find in a bathroom.
Granice: Objects found in a bathroom in ordinary homes; not toiletries or products such as soap, toothpaste or shampoo.
Odgovori: Toothbrush; Bath; Shower; Towel; Toilet; Sink; Mirror; Toilet roll; Bath mat; Shower curtain; Plunger 🚀; Flannel; Hairdryer; Razor; Medicine cabinet; Bathroom scales; Toilet brush; Bin; Tap; Shower head; Bath plug; Laundry basket; Extractor fan; Radiator; Towel rail; Soap dish; Loofah 🚀; Hairbrush; Comb

### K1106_02 – Name a personal care brand of soap, shampoo or cream.
Granice: Well-known brands sold in both Great Britain and Ireland; soap, shampoo or cream products only; not shower gels, deodorants or brands selling only baby products.
Odgovori: Dove; Nivea; Head & Shoulders; Pantene; Vaseline; Johnson's; Pears; Imperial Leather; Palmolive; Olay; L'Oréal; Garnier; Herbal Essences; Simple; Sanex; Clearasil; Ponds; TRESemmé; Neutrogena; Aussie; Cetaphil; Carex 🚀; Eucerin 🚀

### K1201_01 – Name a type of coat or jacket worn in winter or bad weather.
Granice: Only the style of a coat or jacket (e.g. parka, not nylon or a brand name); no shirts, hats, scarves or gloves.
Odgovori: Parka; Anorak; Duffle coat; Trench coat; Raincoat; Puffer jacket; Bomber jacket; Pea coat; Overcoat; Donkey jacket 🚀; Waxed jacket; Gilet; Windbreaker; Ulster 🚀; Crombie; Greatcoat; Blazer; Denim jacket; Leather jacket; Sheepskin coat; Fleece jacket; Down jacket; Softshell jacket; Hardshell jacket; Chesterfield coat; Car coat; Harrington jacket; Tuxedo jacket; Tailcoat; Frock coat; Duster coat

### K1202_01 – Name a top or shirt (upper-body garment).
Granice: Types of tops and shirts worn on the upper body (e.g. shirt, jumper); not coats or jackets, not brands, colours or patterns.
Odgovori: T-shirt; Shirt; Jumper; Hoodie; Sweatshirt; Blouse; Polo shirt; Cardigan; Vest; Tank top; Crop top; Camisole; Tunic; Turtleneck; Long-sleeved top; Halter top; Gansey 🚀; Smock 🚀

### K1202_02 – Name a piece of sportswear or gym clothing.
Granice: Clothes worn for sport, exercise or training (e.g. tracksuit, leggings); not shoes, not sports equipment, not brands, not everyday clothes like jeans.
Odgovori: Tracksuit; Leggings; Shorts; Joggers; Sports bra; Swimsuit; Swimming trunks; Sweatpants; Tights; Cycling shorts; Sports socks; Leotard; Wetsuit; Tennis skirt; Football kit; Gi 🚀; Cricket whites 🚀

### K1203_01 – Name a shoe or boot brand or company that is popular in Britain and Ireland.
Granice: Name the brand or maker of footwear, not a shoe style and not a shop that only sells shoes.
Odgovori: Nike; Adidas; Puma; Converse; Dr. Martens; Clarks; Reebok; New Balance; Vans; Timberland; Skechers; Birkenstock; Crocs; UGG; Hunter; Geox; Ecco; Asics; Kickers; Hotter; Kurt Geiger; Hush Puppies; Bata; Office; FitFlop; Gola 🚀; Dubarry 🚀; Church's; Loake; Crockett & Jones; Grenson; Tricker's; Russell & Bromley; Start-rite; Salomon; Sebago; Hoka; Brooks

### K1204_01 – Name a cloth item used around the home, such as for the bed, table or bath.
Granice: Only household textiles (cloth items for home use); no clothing, no curtains-only fabric designs, no fabric names alone.
Sumnjivo: preklapanje 0.37
Odgovori: Towel; Sheet; Blanket; Duvet; Pillowcase; Tablecloth; Tea towel; Curtain; Rug; Quilt; Bedspread; Napkin; Dishcloth; Flannel 🚀; Eiderdown 🚀; Throw; Bath mat; Valance; Mattress protector

### K1204_02 – Name a pattern printed or woven into cloth, such as on clothes or towels.
Granice: Only the pattern design itself; no colours alone, no fabric names, no garment styles.
Odgovori: Stripes; Checks; Polka dots; Floral; Tartan; Plaid; Paisley; Houndstooth; Herringbone; Gingham; Argyle; Pinstripe; Camouflage; Leopard print; Animal print; Chevron; Damask; Toile de Jouy 🚀; Prince of Wales check 🚀; Pinwheel; Windowpane check; Ikat; Ditsy print

### K1205_01 – Name a piece of luggage or travel bag.
Granice: A bag or case you pack for a trip, e.g. a suitcase or rucksack. Not handbags, purses, shopping bags or briefcases.
Odgovori: Suitcase; Backpack; Rucksack; Holdall; Duffel bag; Trolley case; Wheelie bag; Carry-on; Hard case; Kitbag; Weekend bag; Garment bag; Hatbox; Trunk; Vanity case; Sponge bag 🚀; Portmanteau 🚀; Carpet bag; Holdall bag; Sports bag; Travel bag; Weekender; Attaché case

### K1301_01 – Name a spy or secret agent film or TV series made in Great Britain or Ireland.
Granice: Only titles of films or TV series count; character names such as James Bond or Harry Palmer do not.
Odgovori: Dr. No; From Russia with Love; Goldfinger; Thunderball; You Only Live Twice; On Her Majesty's Secret Service; Diamonds Are Forever; Live and Let Die; The Man with the Golden Gun; The Spy Who Loved Me; Moonraker; For Your Eyes Only; Octopussy; A View to a Kill; The Living Daylights; Licence to Kill; GoldenEye; Tomorrow Never Dies; The World Is Not Enough; Die Another Day; Casino Royale; Quantum of Solace; Skyfall; Spectre; No Time to Die; Never Say Never Again; Tinker Tailor Soldier Spy; Smiley's People; The Ipcress File; Funeral in Berlin; The Quiller Memorandum; Our Man in Havana; Callan; Danger Man; The Prisoner; Spooks; Strike Back; Slow Horses; The Night Manager; Killing Eve; Kingsman: The Secret Service; Red Joan; Johnny English 🚀; The Avengers 🚀

### K1302_01 – Name a magical creature from the folk tales or legends of Britain or Ireland.
Granice: Creatures from traditional tales, legends and folklore told in Great Britain or Ireland (fairy-tale beings, spirits, monsters, witches, giants). Not named characters from books, films or TV, and not gods or saints.
Odgovori: Fairy; Elf; Witch; Giant; Dwarf; Dragon; Leprechaun; Banshee; Mermaid; Werewolf; Goblin; Bogeyman; Brownie; Ogre; Pixie; Selkie; Kelpie; Boggart; Sprite; Pooka; Lambton Worm; Redcap 🚀; Black Shuck 🚀; Merrow; Each-uisge; Peg Powler; Knocker; Blue Men of the Minch; Cù Sìth; Tylwyth Teg; Hob; Trow; Wulver; Nuckelavee; Fachan; Bean nighe; Coblynau; Sluagh

### K1303_01 – Name a sitcom that has been shown on television in Britain or Ireland.
Granice: Comedy series with a regular cast and recurring characters, from any country. Not drama, news, quiz shows or sketch shows.
Sumnjivo: preklapanje 0.30
Odgovori: Only Fools and Horses; Fawlty Towers; Blackadder; Father Ted; Friends; The Office; Dad's Army; Porridge; Red Dwarf; Absolutely Fabulous; Gavin & Stacey; Derry Girls; Mrs Brown's Boys; Keeping Up Appearances; Frasier; Cheers; Seinfeld; The Big Bang Theory; The Simpsons; Happy Days; The Fresh Prince of Bel-Air; Parks and Recreation; Brooklyn Nine-Nine; The IT Crowd; Peep Show; Yes Minister; Men Behaving Badly; Miranda; Ghosts; The Good Life; Hi-de-Hi! 🚀; Rab C. Nesbitt 🚀; Black Books; Spaced; Phoenix Nights; Motherland

### K1303_02 – Name a soap opera or telenovela that has been shown on television in Britain or Ireland.
Granice: Long-running daily or weekly drama serial with ongoing storylines and many characters. Not sitcoms, medical or crime series, or single dramas.
Odgovori: EastEnders; Coronation Street; Emmerdale; Neighbours; Home and Away; Brookside; Hollyoaks; Dallas; Crossroads; Dynasty; Doctors; Days of Our Lives; The Bold and the Beautiful; Family Affairs; Fair City; River City 🚀; Take the High Road 🚀; Glenroe

### K1304_01 – Name a film series or franchise with at least three films.
Granice: Films that belong together as sequels, prequels or spin-offs, with at least three films in the series; single films, TV series and book series without films do not count.
Odgovori: Star Wars; Harry Potter; James Bond; The Lord of the Rings; The Hobbit; Toy Story; Back to the Future; Mission: Impossible; Fast & Furious; Pirates of the Caribbean; Indiana Jones; Jurassic Park; Shrek; Home Alone; Die Hard; The Matrix; Rocky; The Terminator; Ghostbusters; Paddington; The Hunger Games; Twilight; Spider-Man; Batman; Superman; Marvel Cinematic Universe; Scream; Alien; Mad Max; Ocean's Eleven; Bridget Jones; Carry On 🚀; Cornetto Trilogy 🚀; X-Men; Transformers; The Mummy; Saw; Final Destination; Madagascar; Divergent

### K1304_02 – Name a horror film monster or villain.
Granice: Creatures or villains that appear in horror films; monsters from TV shows, books or games without a horror film do not count.
Odgovori: Dracula; Frankenstein's monster; The Wolf Man; Freddy Krueger; Jason Voorhees; Michael Myers; Chucky; Pennywise; Leatherface; Ghostface; Pinhead; Candyman; Samara; Sadako; Count Orlok; Xenomorph; Predator; Gremlins; Norman Bates; Jigsaw; Damien; The Mummy; Zombies; Babadook 🚀; Pazuzu 🚀; Creature from the Black Lagoon; The Thing; Slender Man; Annabelle; The Blob; Krampus

### K1305_01 – Name a comedian or comedy writer from Great Britain or Ireland, known for stand-up, sketch shows, sitcoms or comedy films
Granice: Only people mainly known for comedy work; not dramatic actors, not comedy characters, not comedy groups, and not comedians from other countries
Odgovori: John Cleese; Rowan Atkinson; Billy Connolly; Ricky Gervais; Michael Palin; Eddie Izzard; Stephen Fry; Peter Kay; Victoria Wood; Dawn French; Benny Hill; Tommy Cooper; Eric Morecambe; Michael McIntyre; Eric Idle; Ernie Wise; Les Dawson; Bob Monkhouse; Tony Hancock; Harry Enfield; Lee Mack; Jimmy Carr; Ross Noble; Russell Howard; Sarah Millican; Rob Brydon; Miranda Hart; Dara Ó Briain; Dylan Moran; Ken Dodd 🚀; Ardal O'Hanlon 🚀; Frank Carson; Tommy Tiernan; Frankie Boyle; Sean Lock
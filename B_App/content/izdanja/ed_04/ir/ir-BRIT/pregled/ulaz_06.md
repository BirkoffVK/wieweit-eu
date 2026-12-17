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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1306_01 – Name a TV series from a streaming service (e.g. Netflix, Disney+, Prime Video, Apple TV+) that people in Britain or Ireland watch – first released in the last 15 years, any country of origin
Granice: No cinema films; no series that were only shown on TV; no series older than 15 years.
Odgovori: Stranger Things; Squid Game; Bridgerton; The Crown; Money Heist; Ted Lasso; Wednesday; The Witcher; The Last of Us; Succession; Severance; Sex Education; The Bear; Euphoria; House of the Dragon; Shogun; Dark 🚀; Bad Sisters 🚀

### K1306_02 – Name a children's TV series or cartoon from childhood in Britain or Ireland – made for children, from any decade and any country
Granice: No films; no news or factual programmes for children; the programme must have been shown in Britain or Ireland.
Odgovori: Teletubbies; Peppa Pig; Thomas the Tank Engine; Postman Pat; Bob the Builder; Fireman Sam; Bagpuss; Noddy; Tom and Jerry; SpongeBob SquarePants; Scooby-Doo; Sesame Street; Bluey; Paw Patrol; Thunderbirds; Grange Hill; Rainbow; Looney Tunes; The Clangers; Trumpton; Camberwick Green; Danger Mouse; Count Duckula; Balamory; Hey Duggee; In the Night Garden; Art Attack; Mr Men; Roobarb 🚀; Zig and Zag 🚀

### K1401_01 – Name a female solo singer who is well known in Britain or Ireland.
Granice: Solo artists who perform under their own name, from any country, and who are well known in Great Britain or Ireland; bands, duos and male singers do not count.
Odgovori: Adele; Amy Winehouse; Dua Lipa; Kate Bush; Sinéad O'Connor; Enya; Shirley Bassey; Cilla Black; Dusty Springfield; Lulu; Kylie Minogue; Madonna; Beyoncé; Rihanna; Taylor Swift; Lady Gaga; Britney Spears; Tina Turner; Whitney Houston; Mariah Carey; Céline Dion; Shakira; Aretha Franklin; Cher; Dolly Parton; Joni Mitchell; Julie Andrews; Vera Lynn; Olivia Newton-John; Annie Lennox; Sade; Susan Boyle; Lily Allen; Ellie Goulding; Emeli Sandé; Duffy; Jessie J; Bonnie Tyler; Katherine Jenkins; Charlotte Church; Petula Clark; Alison Moyet; Kim Wilde; Amy Macdonald; KT Tunstall; Joss Stone; Natasha Bedingfield; Sophie Ellis-Bextor; Charli XCX; Katie Melua 🚀; Mary Hopkin 🚀; Imelda May; Dana; Lisa Hannigan; Róisín Murphy; Eddi Reader; Corinne Bailey Rae; Jorja Smith; Lianne La Havas; Raye; Mabel; Marina; Kate Nash; Cerys Matthews; Marianne Faithfull; Des'ree; Gwenno; Mica Paris

### K1402_01 – Name a percussion instrument played in orchestras or bands.
Granice: Instruments that are hit, shaken or scraped, including drum types and drum-kit parts; not plucked, blown or bowed instruments.
Odgovori: Timpani; Snare drum; Bass drum; Cymbals; Triangle; Tambourine; Xylophone; Glockenspiel; Tubular bells; Castanets; Maracas; Gong; Wood block; Bodhrán; Tom-tom; Vibraphone; Marimba; Cowbell; Bongos; Congas; Timbales; Steel drum; Sleigh bells; Anvil 🚀; Slapstick 🚀; Djembe; Claves; Guiro

### K1403_01 – Name a dance style that originated in Great Britain or Ireland.
Granice: Ballroom, folk, club or stage dances only, from Great Britain or Ireland; not dances that just became popular there (e.g. waltz, disco, bhangra)
Odgovori: Irish step dancing; Ceilidh; Morris dancing; Highland fling; Jig; Reel; Quickstep; Hornpipe; Clog dancing; English country dance; Northern Soul dancing; Strathspey; Eightsome reel; Gay Gordons; Strip the willow 🚀; Sword dance; Maypole dancing; Sean-nós dancing 🚀

### K1404_01 – Name a type of circus or street act you can see live in Britain or Ireland.
Granice: Acts performed live by individual performers (circus, street or variety style); not music acts, named performers or venues.
Odgovori: Juggler; Clown; Mime; Fire eater; Acrobat; Stilt walker; Unicyclist; Contortionist; Magician; Escapologist; Living statue 🚀; Puppeteer; Tightrope walker; Sword swallower 🚀; Ventriloquist; Plate spinner; Diabolo player; Balloon modeller; Hula hooper; Knife thrower; Trapeze artist; Strongman; Aerialist; Face painter; Busker

### K1405_01 – Name an opera (give the title only, not the composer), by any composer and in any language
Granice: Only titles of operas; not operettas, musicals, composers' names or single arias
Odgovori: The Magic Flute; Carmen; La Traviata; Tosca; Madama Butterfly; Aida; The Marriage of Figaro; Don Giovanni; Rigoletto; La Bohème; The Barber of Seville; Turandot; Faust; Pagliacci; Porgy and Bess 🚀; Nabucco; Eugene Onegin; Peter Grimes; Dido and Aeneas 🚀; Lohengrin; The Ring; Samson and Delilah; Cavalleria Rusticana; Norma; Lucia di Lammermoor; Salome; Hansel and Gretel; Otello; Falstaff; Il trovatore; Fidelio; Der Rosenkavalier; Tristan and Isolde; Parsifal; Der Freischütz; Orfeo ed Euridice; Elektra; Boris Godunov; Rusalka; Wozzeck; Billy Budd; The Bartered Bride

### K1406_01 – Name a musician from Great Britain or Ireland who died in their twenties or thirties.
Granice: Counts only solo artists or band members who died aged 20 to 39 and were born in or mainly worked in GB or IE. Not bands as a whole, managers or producers, and not musicians who died at 40 or older.
Odgovori: Amy Winehouse; Sid Vicious; Brian Jones; Ian Curtis; Keith Moon; John Bonham; Marc Bolan; Phil Lynott; Stephen Gately; Nick Drake; Keith Relf 🚀; Paul Kossoff 🚀

### K1501_01 – Name a war or battle that is taught in history lessons in Britain or Ireland.
Granice: Named wars or battles of any era that schools in Britain or Ireland teach about; no general words like "war" or "battle" alone, no single skirmishes.
Odgovori: World War II; World War I; Battle of Hastings; Battle of Waterloo; Battle of Trafalgar; Battle of Agincourt; Battle of Bannockburn; Battle of the Somme; Battle of Culloden; Battle of Britain; Battle of Passchendaele; Battle of Gallipoli; Battle of Bosworth Field; Wars of the Roses; English Civil War; Napoleonic Wars; Crimean War; Boer War; Anglo-Zulu War; Hundred Years' War; Irish War of Independence; Irish Civil War; Battle of Dunkirk; Battle of the Atlantic; Battle of El Alamein; Falklands War; D-Day; Battle of Stalingrad; Battle of Jutland; Battle of Marston Moor; Battle of Naseby; Battle of Edgehill; Battle of Flodden; Battle of Blenheim; Battle of the Plains of Abraham; Seven Years' War; Vietnam War; Battle of Rorke's Drift; Charge of the Light Brigade; Battle of Kinsale; Battle of Stamford Bridge; Battle of Brunanburh 🚀; War of Jenkins' Ear 🚀

### K1502_01 – Name an item a pupil packs in their school gym bag for PE lessons
Granice: Items a pupil takes to school sports lessons (clothing, shoes, equipment, hygiene items); not the bag itself, not the sports played
Odgovori: Trainers; PE kit; Shorts; T-shirt; Sports socks; Towel; Water bottle; Deodorant; Shower gel; Swimming costume; Goggles; Football boots; Shin pads; Hoodie; Tracksuit; Hairbrush; Hair bobble; Plimsolls; Gum shield 🚀; Inhaler 🚀

### K1502_02 – Name a brand of school bags or backpacks
Granice: Real brands of bags or rucksacks sold across the British Isles; not bag types, not shops or retailers, not single models
Odgovori: Nike; Adidas; Puma; JanSport; Eastpak; Kipling; The North Face; Vans; Samsonite; Herschel; Osprey; Berghaus; Jack Wolfskin; Karrimor; Trespass; Regatta; Quiksilver 🚀; Fjällräven 🚀

### K1503_01 – Name a classic video game or game console that children in the British Isles played.
Granice: Video game titles, characters or consoles from roughly the 1980s to 2000s; not card or board games.
Odgovori: Super Mario Bros.; Tetris; Sonic the Hedgehog; Pac-Man; Game Boy; ZX Spectrum; Commodore 64; PlayStation; Nintendo Entertainment System; Sega Mega Drive; Donkey Kong; Space Invaders; Pokémon; Lemmings; Manic Miner 🚀; Chuckie Egg 🚀; Crash Bandicoot; GoldenEye 007; Street Fighter II; Mario Kart; Atari 2600; Amstrad CPC; Dizzy; Worms; Tomb Raider; Frogger; Minecraft; The Legend of Zelda; Nintendo 64

### K1503_02 – Name a board game that is known across the whole of the British Isles.
Granice: Games played on a board with pieces or counters; not card games or video games.
Odgovori: Monopoly; Cluedo; Chess; Scrabble; Ludo; Snakes and Ladders; Draughts; Backgammon; Connect Four; Risk; Trivial Pursuit; The Game of Life; Mouse Trap; Battleship; Othello; Kerplunk; Operation; Buckaroo; Guess Who?; Stratego; Frustration 🚀; Go 🚀; Hungry Hippos; Carcassonne; Catan

### K1504_01 – Name a doll, action figure or toy character that children across Britain and Ireland owned.
Granice: Dolls, action figures, plush or puppet toys with a name or character, real or fictional; not games, not brands alone, not generic toys like a plain ball or an unnamed teddy.
Sumnjivo: preklapanje 0.30
Odgovori: Barbie; Action Man; Sindy; Paddington Bear; Peppa Pig; Thomas the Tank Engine; Star Wars figures; Transformers; Pokémon figures; Care Bears; My Little Pony; Polly Pocket; Cabbage Patch Kids; He-Man; Teenage Mutant Ninja Turtles; Postman Pat; Fireman Sam; Bob the Builder; Teletubbies; Winnie-the-Pooh; Peter Rabbit; Ken; Playmobil figures; Lego minifigures; Mr Potato Head 🚀; Sooty 🚀; Furby; Beanie Babies; Sylvanian Families; Bratz dolls; Rupert Bear; Noddy; Wombles; Spot the Dog; Tiny Tears; Bagpuss; Clangers; Baby Annabell; Trolls

### K1505_01 – Name a savoury snack that people eat at school break in Britain or Ireland.
Granice: Only savoury snacks eaten at school break, such as crisps or sausage rolls. Not sweets or chocolate, not sandwiches or sandwich fillings, not drinks and not fruit.
Odgovori: Crisps; Sausage roll; Monster Munch 🚀; Wotsits; Quavers; Hula Hoops; Twiglets; Pringles; Breadsticks; Cheese strings; Mini Cheddars; Doritos; Ritz crackers; Cream crackers; Rice cakes; Popcorn; Salted peanuts; Pretzels; Carrot sticks; Scotch egg 🚀; Oatcakes; Cheese and onion pasty

### K1506_01 – Name an activity children do during the summer holidays in Britain or Ireland.
Granice: Things kids do for fun during the school summer break, outdoors or at home. Not holidays abroad, not organised sports training, not school work.
Odgovori: Swimming; Building sandcastles; Paddling; Rock pooling; Crabbing; Playing on the beach; Riding bikes; Playing football in the park; Making den; Climbing trees; Feeding the ducks; Visiting the funfair; Picking blackberries; Picking strawberries; Playing hopscotch; Playing rounders; Pooh sticks 🚀; Chasing the ice cream van 🚀; Skateboarding; Scooter riding; Water fights; Hide and seek; Camping in the garden; Fishing; Playing in the sprinkler; Eating ice lollies; Reading in the library; Flying kites

### K1506_02 – Name a cartoon character from an animated show for children that was broadcast on British or Irish television.
Granice: Animated characters (drawn, stop-motion or CGI) from shows aired for children on British or Irish TV. Not live presenters, not hand puppets, not cartoon animals from adult shows.
Sumnjivo: preklapanje 0.41
Odgovori: Peppa Pig; Bob the Builder; Postman Pat; Noddy; Scooby-Doo; Tom and Jerry; Bugs Bunny; Mickey Mouse; Donald Duck; Winnie the Pooh; Wallace and Gromit; Shaun the Sheep; Danger Mouse; Bananaman; Captain Pugwash; Dougal; Bagpuss; The Clangers; Pingu; Top Cat; Yogi Bear; Pink Panther; Paw Patrol; Bluey; Count Duckula 🚀; Ivor the Engine 🚀; Hong Kong Phooey; Wacky Races; Pikachu

### K1601_01 – Name a smartphone brand sold in the British Isles
Granice: Manufacturers of phones (current or past) sold in Great Britain or Ireland. Not phone models (e.g. iPhone), not mobile networks or resellers (e.g. EE, Vodafone, Three, Eir, Tesco Mobile).
Sumnjivo: preklapanje 0.34
Odgovori: Apple; Samsung; Google; Nokia; Sony; Motorola; Huawei; Xiaomi; BlackBerry; OnePlus; HTC; LG; Oppo; Vivo; Honor; Asus; Lenovo; Alcatel; Nothing; Wiko; Doro; Microsoft; Sony Ericsson; Realme; Tecno; Infinix; Sharp; Palm 🚀; Fairphone 🚀

### K1601_02 – Name a mobile payment or banking app used in the British Isles
Granice: Apps for paying or banking on a phone, used by banks, payment providers or wallets in Great Britain or Ireland (the app name, e.g. "Barclays" for the Barclays app). Not bank or company names without an app, not card brands (e.g. Visa, Mastercard), not websites only.
Sumnjivo: preklapanje 0.33
Odgovori: Apple Pay; Google Pay; Samsung Pay; PayPal; Revolut; Monzo; Starling; Wise; Klarna; Curve; Barclays; Lloyds; Halifax; Bank of Scotland; NatWest; Santander; HSBC; Nationwide; First Direct; Bank of Ireland; AIB; Ulster Bank; Danske Bank 🚀; Paym 🚀; Permanent TSB; KBC

### K1603_02 – Name a video game title that is well known across the British Isles
Granice: Game titles from any era and platform; not characters, consoles, companies or game heroes
Sumnjivo: preklapanje 0.45
Odgovori: Minecraft; Tetris; Pac-Man; Super Mario Bros.; Mario Kart; The Legend of Zelda; FIFA; Grand Theft Auto; Call of Duty; Fortnite; Angry Birds; Candy Crush; Sonic the Hedgehog; Pokémon; Space Invaders; Donkey Kong; Tomb Raider; Resident Evil; The Sims; Football Manager; Street Fighter; Mortal Kombat; Animal Crossing; Roblox; Among Us; Skyrim; Crash Bandicoot; Doom; Wii Sports; Portal; Half-Life; Lemmings; Worms 🚀; Rocket League; Elden Ring; Untitled Goose Game 🚀
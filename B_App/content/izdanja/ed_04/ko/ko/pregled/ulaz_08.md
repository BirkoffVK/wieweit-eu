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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1702_01 – Name a costume people wear at carnival, fancy dress parties or parades
Granice: Types of costume or character; not single accessories (e.g. masks, wigs) and not shop names
Odgovori: Pirate; Witch; Vampire; Superhero; Clown; Princess; Cowboy; Devil; Ghost; Zombie; Skeleton; Viking; Samurai; Ninja; Mermaid; Fairy; Angel; Knight; Santa Claus; Cat; Robot; Mummy; Frankenstein; Unicorn; Elf; Nurse; Astronaut; Scarecrow; Musketeer; Matador; Harlequin; Pierrot; Gaucho; Gnome; Banana 🚀; Hot dog 🚀

### K1702_02 – Name something you can see in a carnival or street parade
Granice: Floats, groups, performers or objects in a parade; not food, rides or stalls
Odgovori: Float; Marching band; Confetti; Brass band; Samba dancers; Stilt walkers; Giant puppet; Streamers; Balloons; Drummers; Clowns; Costumed dancers; Mardi Gras beads; Majorettes; Carnival queen; Flag bearers; Jugglers; Horse riders; Steel band; Giant inflatables; Cheerleaders; Dragon; Rosenmontagswagen; Fire-eaters 🚀; Taiko drummers 🚀

### K1703_01 – Name an outdoor activity people enjoy in spring.
Granice: Things people like to do outside in spring weather, such as hobbies, games or leisure; not sports events, and not indoor chores like spring cleaning.
Odgovori: Picnicking; Hiking; Gardening; Cycling; Kite flying; Barbecuing; Camping; Fishing; Jogging; Bird watching 🚀; Sunbathing; Canoeing; Pond dipping 🚀; Rock climbing

### K1703_02 – Name an Easter decoration or symbol.
Granice: Objects and animals linked with Easter, such as things used to decorate homes or to represent the holiday; not church services, foods like lamb roast, or the holiday itself.
Odgovori: Easter egg; Easter bunny; Chick; Lamb; Easter basket; Hot cross bun; Easter lily; Chocolate egg; Pussy willow 🚀; Easter bonnet; Paschal candle; Easter wreath; Easter tree; Peeps 🚀

### K1704_01 – Name a food or drink people bring or buy for an outdoor meal on a day off
Granice: Food or drink eaten outdoors on a day off, like at a picnic, barbecue or park trip; not indoor restaurant meals or ingredients sold only for cooking
Odgovori: Sausages; Hamburgers; Hot dogs; Potato salad; Coleslaw; Corn on the cob; Watermelon; Lemonade; Beer; Kebabs; Sandwiches; Crisps; Grilled chicken; Ribs; Fruit salad; Cheese; Grapes; Bread rolls; Halloumi; Marshmallows 🚀; Deviled eggs 🚀; Pickles; Cake; Lemon iced tea; Sangria

### K1705_01 – Name a flavour, filling or type of cake that is served at birthday parties.
Granice: Flavours, fillings and kinds of cake served at birthdays; not decorations, cake brands, candles or other party food
Sumnjivo: preklapanje 0.37
Odgovori: Chocolate; Vanilla; Strawberry; Lemon; Red velvet; Carrot cake; Cheesecake; Sponge cake; Cupcakes; Ice cream cake; Black Forest cake; Marble cake; Funfetti; Pound cake; Coconut; Banana; Raspberry; Hazelnut; Cookies and cream; Rainbow cake; Fruit cake; Mocha; Caramel; Mango; Tres leches; Tiramisu; Angel food cake; Sachertorte; Opera cake; Mousse cake; Pistachio; Passion fruit; Boston cream pie; Honey cake; Dobos torte 🚀; Mud cake 🚀

### K1706_01 – Name something people do in autumn.
Granice: Seasonal activities that people do in autumn, indoors or outdoors, such as harvesting, preserving food or enjoying the fall weather. Not Halloween symbols or decorations, and not holidays or festivals as such.
Odgovori: Raking leaves; Picking apples; Going on a hike; Picking mushrooms; Picking pumpkins; Hunting deer; Lighting a bonfire; Pressing apples for cider; Collecting chestnuts; Making jam; Baking an apple pie; Stacking firewood; Digging up potatoes; Grape harvesting; Cleaning out gutters; Going to a corn maze; Cooking soup; Visiting an autumn fair; Watching birds migrate; Knitting a sweater; Planting spring bulbs; Sowing garlic 🚀; Leaf peeping 🚀

### K1801_01 – Name a professional football club from Germany, France, the Netherlands or Portugal
Granice: Professional clubs based in those four countries only; not national teams, women's teams, youth or amateur sides
Odgovori: Bayern Munich; Borussia Dortmund; Paris Saint-Germain; Olympique de Marseille; Olympique Lyonnais; AS Monaco; Lille OSC; RC Lens; Stade Brestois 29 🚀; Ajax; PSV Eindhoven; Feyenoord; AZ Alkmaar; FC Twente; FC Utrecht; Benfica; FC Porto; Sporting CP; SC Braga; Vitória SC; Schalke 04; Bayer Leverkusen; Eintracht Frankfurt; RB Leipzig; VfB Stuttgart; Werder Bremen; Borussia Mönchengladbach; Hamburger SV 🚀

### K1801_02 – Name a professional football club from the USA, Canada, Mexico or a Central American country
Granice: Professional clubs based in the USA, Canada, Mexico or a Central American country only; not national teams, college, youth or amateur sides
Odgovori: LA Galaxy; Inter Miami CF; New York Red Bulls; Toronto FC; Vancouver Whitecaps; CF Montréal; Seattle Sounders; Atlanta United; Club América; Chivas; Cruz Azul; Tigres UANL; Pumas UNAM; CF Monterrey; Deportivo Toluca; Santos Laguna; Pachuca; Club Universidad Nacional; Deportivo Saprissa; LD Alajuelense; CS Herediano; CD Olimpia; CD Motagua; CSD Municipal; Comunicaciones; Árabe Unido 🚀; Antigua GFC 🚀

### K1802_01 – Name a football club from Scotland, Belgium, Turkey or Greece.
Granice: Any professional club from these four countries, past or present; not national teams, not amateur clubs, not clubs from other countries.
Odgovori: Celtic; Rangers; Heart of Midlothian; Hibernian; Aberdeen; Dundee United; Motherwell; Kilmarnock; St Johnstone; Dundee; Hamilton Academical; Queen of the South 🚀; Stenhousemuir 🚀; Anderlecht; Club Brugge; Standard Liège; Genk; Gent; Royal Antwerp; Charleroi; KV Mechelen; Union Saint-Gilloise; Beerschot; Kortrijk; Galatasaray; Fenerbahçe; Beşiktaş; Trabzonspor; İstanbul Başakşehir; Bursaspor; Göztepe; Konyaspor; Olympiacos; Panathinaikos; AEK Athens; PAOK; Aris Thessaloniki; Asteras Tripolis; OFI; Panionios; Atromitos; Levadiakos; Ionikos

### K1803_01 – Name something you can see at a British football ground on matchday
Granice: Objects, people or activities seen at a match in a stadium in Britain; not players' names, teams or things only seen on TV or in the club shop
Odgovori: Programme; Scarf; Pie; Turnstile; Referee; Linesman; Goalkeeper; Pitch; Floodlights; Corner flag; Goal net; Crossbar; Advertising hoardings; Dugout; Stewards; Chanting; Programme seller; Mascot; Bovril; Ball boy; Police; Pigeon 🚀; Flare 🚀

### K1803_02 – Name an item fans wear or bring to a British football match
Granice: Clothing, accessories or objects supporters wear or bring into a stadium in Britain; not the players' kit and not match tickets
Odgovori: Scarf; Replica shirt; Bobble hat; Flat cap; Rattle; Club flag; Banner; Rosette; Badge; Gloves; Hat; Bucket hat; Coat; Umbrella; Drum; Face paint; Wristband; Thermos; Packed lunch; Radio; Hip flask 🚀; Seat cushion 🚀

### K1804_01 – Name a country from North, Central, South America or the Caribbean with a national football team
Granice: Only independent countries of the Americas that are FIFA members; overseas territories and regions do not count.
Odgovori: United States; Mexico; Canada; Brazil; Argentina; Colombia; Uruguay; Chile; Peru; Ecuador; Venezuela; Costa Rica; Jamaica; Paraguay; Bolivia; Honduras; El Salvador; Guatemala; Panama; Cuba; Haiti; Dominican Republic; Trinidad and Tobago; Nicaragua; Belize; Barbados; Antigua and Barbuda; Bahamas; Saint Lucia; Saint Vincent and the Grenadines; Saint Kitts and Nevis; Grenada; Guyana 🚀; Suriname 🚀; Dominica

### K1805_01 – Name a famous football goalkeeper, past or present.
Granice: Any goalkeeper known internationally; outfield players do not count.
Odgovori: Gordon Banks; Lev Yashin 🚀; Peter Shilton; Dino Zoff; Peter Schmeichel; Oliver Kahn; Iker Casillas; Gianluigi Buffon; Edwin van der Sar; Fabien Barthez; Manuel Neuer; Thibaut Courtois; Alisson Becker; Ederson Moraes; Claudio Taffarel; Walter Zenga; Pepe Reina; Hugo Lloris; Jan Oblak; Rene Higuita; Jorge Campos 🚀

### K1805_02 – Name a famous female football player.
Granice: Any female player known internationally, past or present; male players do not count.
Odgovori: Marta; Megan Rapinoe; Mia Hamm; Alex Morgan; Sam Kerr; Christine Sinclair; Birgit Prinz 🚀; Sun Wen; Homare Sawa; Abby Wambach; Carli Lloyd; Hope Solo; Alexia Putellas; Aitana Bonmatí; Vivianne Miedema; Ada Hegerberg; Lucy Bronze; Michelle Akers; Julie Foudy; Kristine Lilly 🚀

### K1806_01 – Name something on or around a football pitch
Granice: A physical marking, piece of equipment or area of the pitch or its immediate surroundings; not a person, not a player's action, not a rule term, not a stadium name
Odgovori: Penalty area; Goal area; Centre circle; Halfway line; Touchline; Goal line; Corner flag; Goal; Crossbar; Goal net; Penalty spot; Centre spot; Corner arc; Penalty arc; Technical area; Dugout; Advertising boards; Substitution board; Ball; Referee's whistle; Players' tunnel; Athletics track 🚀; Sprinkler heads 🚀; Grass

### K1901_01 – Name a team sport.
Granice: Sports played by teams, with a ball or without one; individual sports do not count.
Odgovori: Football; Basketball; Volleyball; Baseball; American football; Rugby; Cricket; Handball; Ice hockey; Field hockey; Water polo; Lacrosse; Softball; Futsal; Beach volleyball; Netball; Australian rules football; Gaelic football; Hurling; Floorball; Ultimate; Polo; Dodgeball; Korfball 🚀; Ringette 🚀; Bandy; Pesäpallo; Tchoukball; Sepak takraw; Canoe polo; Roller derby

### K1902_01 – Name an activity people do on a winter holiday in the snow or mountains
Granice: Not the classic winter sports (skiing, snowboarding, ice skating, ice hockey); no places to stay, no food-only answers, no general holiday activities like shopping
Odgovori: Sleigh ride; Dog sledding; Snowmobiling; Snowshoeing; Northern lights watching; Ice fishing; Après-ski; Visiting a Christmas market; Snow tubing; Hot tub soaking; Sauna session; Snowball fight; Building a snowman; Reindeer sleigh ride; Spa treatment; Glacier walk; Ice climbing; Winter swimming 🚀; Sleeping in an igloo; Staying in an ice hotel; Hiking in the snow; Helicopter flight over glaciers; Snow kiting 🚀; Snowcat tour

### K1903_01 – Name a piece of gym or fitness equipment.
Granice: A machine or tool used for exercise indoors, such as in a gym or at home
Odgovori: Dumbbell; Barbell; Treadmill; Exercise bike; Rowing machine; Elliptical trainer; Kettlebell; Weight bench; Bench press; Squat rack; Leg press; Lat pulldown machine; Smith machine; Cable machine; Pull-up bar; Resistance band; Medicine ball; Stability ball; Yoga mat; Jump rope; Foam roller; Stair climber; Ab roller; Leg extension machine; Leg curl machine; Chest press machine; Ankle weights; Hand grip strengthener; Plyo box; Sandbag 🚀; Vibration plate 🚀; Punching bag; Battle ropes; TRX suspension trainer; Weight plate

### K1904_01 – Name something you can see at a swimming pool
Granice: Physical objects, equipment or features found at a swimming pool (not people, not swimming styles, not the water itself)
Odgovori: Diving board; Lifeguard chair; Pool ladder; Lane rope; Starting block; Water slide; Scoreboard; Kickboard; Pool noodle; Swim goggles; Swim cap; Pool deck; Changing room; Showers; Pool cover; Life ring; Pace clock 🚀; Wave machine 🚀; Pool filter; Pool drain
# Review of topic bank 97-04 – IR – area `natur`

Quiz game "WieWeit?": "Name …" questions, the player types one answer, rarer correct answers score more. IR = template for a multi-country region; every topic MUST contain {REGION} and must work for any region (answers from several countries), never one country, never one language.

Below are 81 NEW candidate topics (TSV: podgrupa, tema, granice, tezina, napomena) and the list of topics that ALREADY EXIST.
Review every candidate and decide:
- `ok` – keep as is;
- `fix` – keep, but rewrite `tema`/`granice` (e.g. add the missing {REGION}, sharpen limits, widen a too-narrow topic);
- `drop` – remove if: it is the same as an existing topic or a rewording of it (same kind of answers under another name – be strict but fair:
  "hunting dog breeds" vs existing "dog breeds" = drop; "mountain passes" vs "mountains" = keep), it duplicates another candidate in this list
  (keep the better one), it has too few possible answers (< ~30) or nobody knows 3–5 answers, it is expert/trick, or it does not fit the level rules above.
Also correct `tezina` (L/M/S) if clearly wrong.

Write ONE file with the Write tool: `C:\B_U_26\wieweit-eu\B_App\content\izdanja\banka\pregled\ir_natur.tsv` – TSV with header exactly
`odluka	podgrupa	tema	granice	tezina	razlog`
one line per candidate in the same order (all 81 lines), `razlog` short English (empty for ok). Nothing else.

## Candidates
podgrupa	tema	granice	tezina	napomena
04.01	lakes with a well-known town on the shore in {REGION}	only natural or large lakes with a named town on the shore; the lake name counts	M	
04.01	lakes popular for sailing and boat trips in {REGION}	lakes where boats, ferries or sailing are well known; no rivers or sea bays	L	
04.01	lakes shared by two or more countries in {REGION}	lakes whose shore belongs to more than one country; the lake may be anywhere in the region	S	not for regions with few border lakes
04.01	man-made reservoirs and dammed lakes in {REGION}	artificial lakes created by a dam; natural lakes do not count	M	
04.02	ski resorts and winter sports areas in {REGION}	places where people ski or snowboard; village or resort name counts	L	
04.02	mountain passes crossed by roads or railways in {REGION}	named passes only, not whole mountain ranges or single peaks	M	
04.02	mountains with a cable car or mountain railway in {REGION}	single mountains reachable by cable car, cog railway or funicular	M	
04.02	volcanoes and volcanic mountains in {REGION}	active or extinct volcanoes and volcanic peaks; craters and lava fields do not count	M	not for regions without volcanic areas
04.02	gorges, canyons and caves visited by tourists in {REGION}	named natural gorges, canyons and caves; man-made tunnels and mines do not count	S	
04.03	popular holiday islands in {REGION}	islands known as holiday destinations; sea or large lake islands	L	not for landlocked regions
04.03	islands with famous beaches in {REGION}	islands, not mainland beaches; the beach must be well known	L	not for landlocked regions
04.03	islands in lakes and rivers in {REGION}	named islands in lakes or rivers, not sea islands	M	
04.03	peninsulas and capes in {REGION}	named peninsulas, capes and headlands only; islands do not count	M	not for landlocked regions
04.04	large forests and woodland areas in {REGION}	named forests, woods or forest regions; single trees and parks do not count	M	
04.04	hills and low mountains popular for walks in {REGION}	named hills or low mountains used for walking; not high Alpine peaks	L	
04.04	moors, bogs and heaths in {REGION}	named moorland, peat bog or heath areas	S	
04.04	lookout towers and viewpoints in {REGION}	named places with a well-known view or tower; mountain summits only if known as a viewpoint	M	
04.04	valleys and river valleys in {REGION}	named valleys only; whole regions or mountain ranges do not count	M	
04.05	nature parks and biosphere reserves in {REGION}	named protected areas that are not national parks	M	
04.05	natural heritage sites and protected landscapes in {REGION}	UNESCO-listed or otherwise famous protected natural landscapes	S	
04.05	endangered animals protected in {REGION}	wild animals known as endangered or protected; no pets or farm animals	M	
04.05	long-distance hiking trails and nature trails in {REGION}	named trails or routes known for walking; roads and cycling routes do not count	M	
04.05	wetlands, marshes and delta areas in {REGION}	named wetland or delta nature areas	S	
04.06	waterfalls in {REGION}	named waterfalls only; fountains and rapids do not count	L	
04.06	famous bridges over rivers in {REGION}	named well-known bridges; the river may be anywhere in the region	L	
04.06	seas, bays and gulfs known to holidaymakers in {REGION}	named seas, bays and gulfs; lakes and rivers do not count	M	not for landlocked regions
04.06	spa towns and thermal springs in {REGION}	towns or places known for baths, spas or hot springs	M	
20.01	animals that hibernate in {REGION}	wild animals that sleep through the winter; pets do not count	M	
20.01	small wild mammals seen in gardens and parks in {REGION}	small wild mammals only, no birds, no pets	L	
20.01	reptiles and amphibians living wild in {REGION}	frogs, toads, newts, snakes and lizards found in the wild; no zoo animals	M	
20.01	fish found in rivers, lakes and the sea in {REGION}	fish species that live wild; aquarium fish do not count	L	
20.01	wild hoofed game animals in {REGION}	deer, boar, goats and similar hoofed wild animals; no farm animals	M	
20.02	hunting dog breeds known in {REGION}	breeds used for hunting, tracking or retrieving	M	
20.02	guard and police dog breeds known in {REGION}	breeds used for guarding, police or rescue work	L	
20.02	terrier breeds known in {REGION}	only terrier breeds	S	
20.02	dog breeds with a long or fluffy coat in {REGION}	breeds known for long, thick or curly fur	M	
20.02	dog breeds with a short snout or flat face in {REGION}	breeds with a flat or short muzzle	M	
20.03	water birds on lakes and rivers in {REGION}	ducks, swans, geese, herons and other birds living on fresh water	L	
20.03	migratory birds that fly south for the winter in {REGION}	birds that leave in autumn and return in spring	M	
20.03	seabirds and shore birds in {REGION}	gulls, terns and other birds of coasts and seas	M	not for landlocked regions
20.03	colourful wild birds in {REGION}	wild birds known for bright colours; zoo and pet birds do not count	M	
20.03	wading and long-legged birds in {REGION}	storks, herons, cranes and similar birds with long legs	S	
20.04	monkeys and apes in zoos in {REGION}	any monkey or ape species a visitor could see in a zoo	L	
20.04	big cats and wild cats in zoos in {REGION}	lions, tigers and other wild cats seen in zoos	L	
20.04	snakes and lizards in zoos in {REGION}	reptiles seen in zoos or terrariums	M	
20.04	animals of the polar regions in {REGION}	animals from the Arctic and Antarctic seen in zoos or known from pictures	M	
20.04	sea animals in large aquariums in {REGION}	fish and sea creatures seen in aquariums	M	
20.05	butterflies and moths in {REGION}	named species or well-known kinds of butterflies and moths	M	
20.05	beetles in {REGION}	any beetle species or kind, including common garden beetles	M	
20.05	insects that bite or sting in {REGION}	insects and tiny creatures that bite or sting people	L	
20.05	small creatures of soil and under stones in {REGION}	worms, snails, woodlice and other small non-flying creatures of the ground	L	
20.06	horse breeds known in {REGION}	any horse or pony breed	M	
20.06	cattle breeds known in {REGION}	cow, bull and ox breeds	S	
20.06	products made from farm animals in {REGION}	foods and materials such as milk, wool, eggs, leather, honey	L	
20.06	fish and small animals kept at home in {REGION}	aquarium fish and small cage animals only	M	
21.01	fruit trees growing in {REGION}	trees that give edible fruit; berries and nut trees do not count	L	
21.01	trees in parks and city streets in {REGION}	trees planted along streets and in parks	M	
21.01	wood types used for furniture and building in {REGION}	tree species whose wood is well known for use	M	
21.01	flowering trees and shrubs in {REGION}	trees or shrubs known for their flowers	M	
21.01	trees from other continents grown in {REGION}	exotic trees planted in gardens, parks or plantations	S	
21.02	poisonous garden and wild plants in {REGION}	plants that are dangerous if eaten	M	
21.02	flowers with a strong scent in {REGION}	garden or wild flowers known for smell	M	
21.02	weeds and common wild plants of fields and roadsides in {REGION}	plants that grow by themselves in fields, verges and gardens	L	
21.02	climbing plants and water plants in {REGION}	climbers on walls and fences, and plants of ponds and lakes	S	
21.03	poisonous and inedible mushrooms in {REGION}	wild mushrooms known to be dangerous or not to eat	S	
21.03	mushrooms sold in shops and markets in {REGION}	mushroom kinds that are bought in supermarkets or at markets	L	
21.03	dishes and foods made with mushrooms in {REGION}	dishes or foods in which mushrooms are a main part	L	
21.03	things found on the forest floor in {REGION}	natural things lying in woods such as moss, cones, acorns	L	
21.04	cacti and succulents grown at home in {REGION}	kinds of cacti and succulent plants	M	
21.04	flowering houseplants in {REGION}	plants kept indoors for their flowers	L	
21.04	hanging and trailing plants for rooms in {REGION}	indoor plants with long hanging or climbing stems	M	
21.04	plants given as gifts at Christmas and Easter in {REGION}	potted or cut plants traditionally given at these times	M	
21.04	easy-care plants for offices and bathrooms in {REGION}	indoor plants that need little light or care	S	
21.05	spices used in cooking in {REGION}	dried spices, not fresh herbs	L	
21.05	herbs used for tea in {REGION}	plants whose leaves or flowers are used for herbal tea	M	
21.05	medicinal plants and healing herbs in {REGION}	plants known for traditional healing use	M	
21.05	pulses, beans and seeds grown for food in {REGION}	lentils, peas, beans, sunflower and similar seed crops; cereals do not count	L	
21.06	soft berries eaten fresh in {REGION}	berries that are eaten raw or in jam; no tree nuts	L	
21.06	poisonous berries in {REGION}	berries that are dangerous to eat	S	
21.06	shrubs used for hedges and gardens in {REGION}	bushes planted as hedges or ornamental shrubs	L	
21.06	wild fruits and seeds of forest and hedgerow in {REGION}	wild fruits such as rose hips, sloes or elderberries	S	

## Existing topics (210)
- adriatic and baltic islands
- adriatic islands without bridge access
- adriatic rivers
- african animals in zoos
- african savanna animals
- alpine flowers
- alpine flowers of mountain meadows
- alpine flowers of the caucasus
- alpine meadow flowers
- alpine mountain peaks
- animales de granja
- animales de zoológico no europeos
- animales endémicos ibéricos y canarios
- arable field crops
- arañas comunes en casas y jardines
- australian native animals
- autumn colouring trees
- aves que pasan el invierno
- aves rapaces diurnas
- balcony container plants
- balcony plants
- balcony plants in pots
- balcony plants in pots and boxes
- balcony potted plants
- bee and beekeeping terms
- berry and nut products
- birds known for their calls
- birds of prey
- birds of prey breeding in benelux
- birds of prey british isles
- birds of prey in german-speaking countries
- birds of prey in the caucasus
- birds of prey in the region
- birds staying in winter
- birds staying through winter
- birds that stay during winter
- birds that stay in winter
- birds that stay through winter
- birds that winter locally
- british isles canals
- british isles lakes for swimming
- british isles rivers
- british upland areas and mountain ranges
- canals in central europe
- canals in dach
- castles and fortresses
- caucasian dog breeds
- cereal grains
- cereal grains for bread and porridge
- cereales para pan y gachas
- cereals for bread or polenta
- cereals for bread or porridge
- common city birds
- common house and garden spiders
- common spiders
- conifer trees
- container plants balcony
- culinary herbs
- diurnal birds of prey
- dog breeds from benelux
- dog breeds from britain ireland
- dog breeds from german-speaking countries
- dog breeds from italy or malta
- dog breeds from nordics and baltics
- dog breeds from the region
- edible nuts
- edible nuts and seeds
- edible wild forest mushrooms
- edible wild mushrooms
- edible woodland mushrooms
- exotic animals kept as pets
- exotic birds in zoos
- exotic birds kept in zoos
- exotic pet animals
- exotic pets
- farm animals
- flores silvestres de montaña
- flores silvestres de prado
- flying insects around food and light
- flying insects around light and food
- flying insects of summer
- forest tree species
- forest trees
- forest trees of central europe
- french and swiss low mountain ranges
- frutos secos de árbol
- garden and cut flowers
- grain crops
- herding and working dog breeds
- herding dog breeds
- hierbas aromáticas de cocina
- house and garden spiders
- insectos voladores de verano
- insects around lamps and tables
- introduced wild animals britain ireland
- islands in the north sea and wadden sea
- islands not connected by bridge
- islands reached only by ferry or boat
- islands without bridges
- islands without road access
- lakes and reservoirs in the ardennes
- lakes for swimming
- lakes good for swimming
- lakes surrounded by high mountains
- large sea creatures
- livestock herding dog breeds
- low mountain ranges in dach
- low-to-medium mountain ranges
- meadow flowers
- meadow wildflowers
- medium-altitude mountain ranges
- mountain flowers of scandinavia
- mountain lakes
- mountain lakes in britain
- mountain meadow flowers
- mountain ranges
- mountain ranges and massifs
- mountain ranges and ridges in the benelux
- mountain ranges and sierras
- mountain ranges in central europe
- mountain wildflowers
- mountain-enclosed lakes
- mountain-ringed lakes
- mountain-surrounded lakes
- mountaineering and climbing terms
- mountains and mountain ranges of yugoslavia
- native forest trees
- native forest trees of turkey and europe
- native trees of british forests
- navigable canals
- nocturnal native animals
- nocturnal native wildlife
- nocturnal wild animals
- non-european zoo animals
- north and baltic sea islands
- nuts
- nuts and tree fruits
- nuts from trees and shrubs
- nuts from trees or shrubs
- overwintering container plants
- overwintering indoor plants
- overwintering potted plants
- parts of a tree
- plantas de balcón en maceta
- plantas de maceta de interior y exterior
- plants grown on balconies
- plants moved indoors for winter
- plants moved indoors in winter
- popular companion dog breeds
- popular dog breeds
- popular dog breeds benelux
- popular houseplants
- potted citrus and shrubs
- potted plants overwintering indoors
- razas de perro españolas y portuguesas
- razas de perro pastor
- river and lake animals
- rivers
- rivers crossing central european countries
- rivers flowing through benelux countries
- rivers flowing through region
- rivers of turkey
- setas comestibles de bosque
- small companion dog breeds
- small dog breeds
- spider species at home and garden
- spiders found at home or in gardens
- spiders found in gardens
- spiders found in homes and gardens
- spiders in benelux homes
- spring bulb flowers
- summer flying insects
- summer insects
- swimmable lakes
- swimmable lakes in summer
- swimmable lakes in the benelux
- swimming lakes
- swimming lakes in turkey and europe
- tree and shrub nuts
- trees growing in benelux forests
- trees of dach forests
- trees of yugoslav forests
- trees with autumn colors
- trees with autumn foliage
- trees with autumn-coloured leaves
- trees with golden autumn leaves
- trees with yellow autumn leaves
- tributaries of the danube
- types of landscape features
- upland meadow wildflowers
- very large dog breeds
- well-known cat breeds
- wild animals in benelux national parks
- wild animals in national parks
- wild animals in zoos
- wild animals of british national parks
- wild animals of national parks
- wild flowers of heath and bog
- wild mammals of the caucasus
- wild meadow flowers
- wild nocturnal animals of the caucasus
- winter resident birds
- world-famous national parks
- zoo animals
- zoo animals non-european
- zoo animals not native to europe
- zoos and animal parks in german-speaking countries
- zoos and animal parks in nordics
- zoos aquariums and animal parks
- árboles de hoja caduca en otoño

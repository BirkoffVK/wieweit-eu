"""Završni ručni ispravci engleskih KO duel pitanja ed_04: piše izlaz_popravak/z_rucno.txt. Sam pokreće spoji prije i poslije."""
import json, re, subprocess, sys
from pathlib import Path
d = Path(__file__).resolve().parents[2] / 'content/izdanja/ed_04/duel/ko'
SPOJI = [sys.executable, '-X', 'utf8', str(Path(__file__).with_name('duel.py')), '04', 'ko', 'KO', 'spoji']
(d / 'izlaz_popravak' / 'z_rucno.txt').unlink(missing_ok=True)
subprocess.run(SPOJI, check=True, capture_output=True)
K = {q['c']: q for q in json.loads((d / 'kandidati.json').read_text(encoding='utf-8'))}
prom = {}
def B(q): return f"Q\t{q['c']}\tB\t{q['q']}\n" + '\n'.join(f"{i+1}\t{'*' if o['r'] else '+' if o['w'] else '-'}\t{o['t']}\t{o['e']}" for i, o in enumerate(q['o']))
# 1. britanski nazivi (vlastita imena ostaju)
MAP = [('Flashlight', 'Torch'), ('flashlight', 'torch'), (r'Airplane(?!!)', 'Aeroplane'), ('airplane', 'aeroplane'), ('Eggplant', 'Aubergine'), ('eggplant', 'aubergine'),
       ('Zucchini', 'Courgette'), ('zucchini', 'courgette'), ('Sneaker', 'Trainer'), ('sneaker', 'trainer'), ('Arugula', 'Rocket'), ('arugula', 'rocket'),
       ('sidewalk', 'pavement'), ('cilantro', 'coriander'), ('mobile soccer', 'mobile football'), ('Snow pants', 'Ski trousers'), ('in the fall', 'in autumn')]
NE = {'16.02.30_078', '21.05.30_012', '08.01.30_026'}
for c, q in K.items():
    if c in NE: continue
    z = json.dumps(q, ensure_ascii=False)
    n = z
    for a, b in MAP: n = re.sub(rf'\b{a}(?=s?\b)', b, n)
    n = n.replace(f'"cilj": "{q["cilj"]}"', '"cilj": ""')
    if n != z.replace(f'"cilj": "{q["cilj"]}"', '"cilj": ""'): prom[c] = json.loads(n)
    q2 = prom.get(c, q)
    if any(o['t'][:1].islower() for o in q2['o']) and any(o['t'] in ('yogurt', 'tiramisu', 'mirror', 'walkie-talkie') for o in q2['o']):
        for o in q2['o']: o['t'] = o['t'][:1].upper() + o['t'][1:]
        prom[c] = q2
# 2. pojedinačno: novo pitanje i/ili odgovori (None = ostaje); odgovor: (tekst, objašnjenje), prvi je točan
R = {
 '03.03.30_034': ('Which offence do you commit in Germany by passing a slower car on its right on the motorway?', None),
 '16.04.30_131': ('Which Microsoft Office program was designed for the page layout of printed brochures and flyers?', None),
 '17.03.30_039': ('Which of these pastimes is typical of a pavement café in spring?', [('Drinking coffee outside', 'Pavement cafés put their tables in the open air.'), ('Ice skating', 'Needs an ice rink.'), ('Bowling', 'Played in a bowling alley.'), ('Picking mushrooms', 'Done in the woods, mostly in autumn.')]),
 '24.04.30_034': ('Which symbol may a company put next to a brand name before it is officially registered?', None),
 '03.04.31_001': ('Which flying machine needs a runway to take off and has fixed wings and engines?', [('Aeroplane', 'Fixed wings give lift once it is moving fast enough.'), ('Glider', 'Has fixed wings but normally no engine.'), ('Helicopter', 'Takes off vertically with rotating blades.'), ('Hot-air balloon', 'Rises because hot air is lighter; it has no wings.')]),
 '14.01.30_096': ('Which British singer sang "You Don\'t Have to Say You Love Me" in 1966?', None),
 '15.05.31_036': ('Which fruit is poached in syrup for the dessert Belle Hélène?', [('Pear', 'Poire belle Hélène is a poached pear with chocolate sauce.'), ('Apple', 'Used in tarte Tatin, not in this dessert.'), ('Peach', 'Used in Peach Melba.'), ('Cherry', 'Used in Black Forest gateau.')]),
 '16.02.30_009': ('Which drink is served as an espresso?', [('Coffee', 'Espresso is strong coffee made under pressure.'), ('Tea', 'Made by steeping leaves in hot water.'), ('Hot chocolate', 'Made from cocoa and milk.'), ('Mulled wine', 'Hot spiced wine.')]),
 '16.02.30_051': ('Which fruit is more than 90 per cent water and is often cut into big triangular slices in summer?', [('Watermelon', 'About 92 per cent of it is water.'), ('Banana', 'Contains about 75 per cent water.'), ('Avocado', 'Contains a lot of fat and less water.'), ('Coconut', 'Its flesh is rich in fat.')]),
 '16.02.30_122': ('What do champignon, porcini and chanterelle have in common?', [('Mushroom', 'All three are edible mushrooms.'), ('Cheese', 'None of them is made from milk.'), ('Herb', 'Herbs are leafy plants.'), ('Pasta', 'Pasta is made from flour.')]),
 '16.04.30_004': ('Which web browser, released in 2008, later overtook Internet Explorer as the world\'s most used?', [('Google Chrome', 'Released by Google in September 2008.'), ('Mozilla Firefox', 'Released by Mozilla in 2004.'), ('Safari', 'Developed by Apple.'), ('Opera', 'Developed in Norway in the 1990s.')]),
 '17.02.30_058': ('Which Alice in Wonderland character did Johnny Depp play in the 2010 film?', None),
 '17.04.30_006': ('Which fruit is sometimes grown in square boxes in Japan so that it becomes cube-shaped?', [('Watermelon', 'Square watermelons are sold in Japan as decoration.'), ('Honeydew', 'Not the fruit known for being grown as a cube.'), ('Pineapple', 'Grows on a plant with spiky leaves, not in boxes.'), ('Coconut', 'Grows on tall palms.')]),
 '18.05.30_006': ('Which Real Madrid goalkeeper moved to FC Porto in 2015?', [('Iker Casillas', 'Joined Porto after 25 years with Real Madrid.'), ('Víctor Valdés', 'Played for Barcelona.'), ('Keylor Navas', 'Left Real Madrid for Paris in 2019.'), ('Pepe Reina', 'Never played for the Real Madrid first team.')]),
 '18.06.30_006': ('Which line on a football pitch has a radius of 9.15 metres and is crossed by the halfway line?', [('Centre circle', 'It surrounds the centre spot on the halfway line.'), ('Penalty arc', 'It lies at the edge of the penalty area.'), ('Goal area', 'A rectangle in front of the goal.'), ('Corner arc', 'Has a radius of only one metre.')]),
 '20.02.30_004': ('Which strong black dog with tan markings is named after a town in southern Germany?', [('Rottweiler', 'Named after the town of Rottweil.'), ('Dobermann', 'Named after a person, Louis Dobermann.'), ('Dachshund', 'Its name means badger dog.'), ('Great Dane', 'Its name refers to Denmark.')]),
 '22.05.30_005': ('Which long garment is worn on top of all other clothes in January?', [('Winter coat', 'Worn over other clothes against the cold.'), ('Bathrobe', 'Worn at home after a bath.'), ('Nightshirt', 'Worn in bed.'), ('Summer dress', 'Too light for January.')]),
 '23.06.30_062': ('Which computer accessory did Douglas Engelbart present to the public in 1968?', [('Computer mouse', 'He showed it in San Francisco in December 1968.'), ('Touchscreen', 'Not the device he is known for inventing.'), ('USB stick', 'Appeared around the year 2000.'), ('Webcam', 'Appeared in the 1990s.')]),
 '03.02.30_032': ('Which small coloured lights on a locomotive signal its status to other railway staff?', None),
 '03.01.31_040': ('Which small reflective stud is set into the road surface to guide drivers at night?', None),
 '04.02.30_072': ('Which small metal fasteners with a covered point hold fabric together?', [('Safety pins', 'The clasp covers the sharp point.'), ('Paperclips', 'Hold paper and have no covered point.'), ('Zip ties', 'Plastic straps, not metal pins.'), ('Press studs', 'Two halves that snap together, no point.')]),
 '04.03.31_014': ('What are frisbee, boules and volleyball for holidaymakers at the seaside?', [('Beach games', 'All are popular games to play at the beach.'), ('Water sports', 'They are played on sand, not in water.'), ('Winter sports', 'They are typical summer pastimes.'), ('Board games', 'They are active outdoor games.')]),
 '04.05.30_039': ("Which powerful waterfall near Schaffhausen in Switzerland is among Europe's largest?", None),
 '05.01.30_024': ('Which casual sweatshirt can also cover your head?', [('Hoodie', 'Its attached hood covers the head.'), ('Blouse', 'A light top without a hood.'), ('Cardigan', 'A knitted top that opens at the front, without a hood.'), ('Polo shirt', 'Has a collar but no hood.')]),
 '08.01.30_026': ('Which vegetable belongs to the gourd family?', [('Cucumber', 'Related to melons, pumpkins and courgettes.'), ('Tomato', 'Belongs to the nightshade family.'), ('Aubergine', 'Belongs to the nightshade family.'), ('Carrot', 'Belongs to the parsley family.')]),
 '10.06.31_010': ('Which tiny pair of speakers sits in the ears to play music, with no headband?', [('Earbuds', 'Small speakers worn in the ears.'), ('Headphones', 'Have cups and a band over the head.'), ('Loudspeaker', 'Fills a room and is not worn.'), ('Megaphone', 'Amplifies a voice and is held in the hand.')]),
 '11.01.30_022': ('A venomous reptile leaves two puncture marks in the skin. What is this?', [('Snake bite', 'Fangs typically leave two puncture marks.'), ('Spider bite', 'A spider is not a reptile.'), ('Dog bite', 'A dog is neither venomous nor a reptile.'), ('Jellyfish sting', 'Caused by tentacles, not fangs.')]),
 '11.01.30_023': ('Which injuries are caused by hot water or steam?', None),
 '11.04.30_067': ('Which nuts have a green kernel and a shell that splits open naturally?', None),
 '12.05.30_025': ("Which British fashion chain ran a famous flagship store at London's Oxford Circus until 2021?", None),
 '13.05.31_012': ('Which composer wrote the music for Patton (1970) and Planet of the Apes (1968)?', None),
 '14.06.30_023': ("Which Spanish guitarist, who died in 1987, brought the classical guitar to the world's great concert halls?", [('Andrés Segovia', 'Performed worldwide until his death in 1987.'), ('Francisco Tárrega', 'Died in 1909.'), ('Narciso Yepes', 'Died in 1997.'), ('Paco de Lucía', 'Flamenco guitarist who died in 2014.')]),
 '15.01.30_036': ('Which piece of classroom furniture traditionally stands facing the pupils?', [("Teacher's desk", 'It faces the class, usually at the front.'), ('Pupil desk', 'Faces the front of the room.'), ('Bookcase', 'Usually stands against a wall.'), ('Coat rack', 'Hangs coats, usually by the door.')]),
 '16.02.30_261': ('Which red emoji number, underlined twice, stands for full marks or full agreement?', None),
 '16.03.31_017': ('Which publisher released the first Halo game for the original Xbox in 2001?', None),
 '17.02.30_154': ('Which Mexican street food is a small folded tortilla with an open top, filled with meat, onion and coriander?', None),
 '17.02.31_035': ('Which activity by people on parade floats sends children scrambling to fill their bags?', [('Throwing candy', 'Children collect the thrown sweets.'), ('Playing music', 'There is nothing to collect.'), ('Waving flags', 'There is nothing to collect.'), ('Blowing bubbles', 'Bubbles burst and cannot be collected.')]),
 '18.05.30_001': ('Which England goalkeeper, a 1966 World Cup winner, lost the sight in one eye in a car accident in 1972?', None),
 '19.02.30_015': ('Which ride in Lapland is pulled by antlered animals?', [('Reindeer sleigh ride', 'Reindeer have antlers and pull sleighs.'), ('Husky safari', 'Pulled by dogs.'), ('Snowmobile tour', 'Driven by an engine.'), ('Horse-drawn carriage ride', 'Horses have no antlers.')]),
 '22.06.30_188': ('What is a fraction reduced to when it cannot be simplified any further?', None),
 '23.02.30_102': ('Which 1986 US sitcom features a furry alien who moves in with the Tanner family?', None),
 '23.06.30_001': ('Which device replaced the radio as the main home entertainment in most of Europe during the 1950s and 1960s?', None),
 '05.06.30_012': ('Which low-cost airline with orange branding is headquartered in Luton, England?', [('easyJet', 'Based at Luton since 1995.'), ('Ryanair', 'Based in Dublin.'), ('Aer Lingus', 'Based in Dublin.'), ('Vueling', 'Based in Barcelona.')]),
 '20.01.31_013': (None, 'Calf', ('Lamb', 'A young sheep.')),
 '16.02.30_229': ('Which small sugary treat is usually sucked or chewed?', None),
 '17.03.30_045': ('Which of these are outdoor leisure outings on water?', [('Boat trips', 'They take place on a lake, river or sea.'), ('Museum visits', 'They take place indoors.'), ('Mountain hikes', 'They take place on land.'), ('Theme park visits', 'They take place on land.')]),
 '09.02.30_026': ('Which long, mild yellow peppers are sold pickled in jars?', [('Banana peppers', 'Mild yellow peppers, often pickled.'), ('Jalapeños', 'Hot peppers, usually green.'), ('Habaneros', 'Very hot, small and lantern-shaped.'), ("Bird's eye chillies", 'Tiny and very hot.')]),
 # iz pregleda objašnjenja 22. 12.
 '08.05.30_027': ('What do we call an old piece of torn cloth used for wiping and dusting?', 'Old sock', ('Napkin', 'Used at the table to wipe the mouth and hands.')),
 '08.05.30_050': (None, 'Persil', ('Ariel', 'A laundry detergent brand.')),
 '08.01.31_024': ("Which Australian brand, named after its founders O'Brien and Norville, is known for sandwich presses?", None),
 '08.01.31_035': ('Which American blender brand was founded in Racine, Wisconsin, in 1924?', None),
 '09.06.30_048': ('Which chocolate brand is known for its purple wrapper and purple cow?', [('Milka', 'The purple Alpine cow has advertised it since the 1970s.'), ('Ritter Sport', 'Known for its square shape and colourful wrappers.'), ('Lindt', 'A Swiss brand, known for its gold-wrapped Easter bunny.'), ("Côte d'Or", 'A Belgian brand with an elephant in its logo.')]),
 '10.02.30_001': ('Which Italian sports car maker uses a black prancing horse on a yellow background as its emblem?', None),
 '21.03.30_024': ('Which edible grassland mushroom has a pale cap and a lilac stem?', None),
 '17.04.30_010': ('Which yellow vegetable is boiled or grilled and eaten straight off the cob?', None),
 '13.05.31_028': ('Which composer won Oscars for Sunset Boulevard (1950) and A Place in the Sun (1951)?', None),
 '13.01.31_031': (None, 'Galvatron', ('Soundwave', 'A Decepticon who disguises himself as a cassette player.')),
 '15.03.30_033': ("In which card game do the winners of a round receive the losers' best cards and hand over their worst?", None),
 '15.06.30_072': ('Which sleepy rodent keeps dozing off at the Mad Tea Party in Alice in Wonderland?', None),
 '16.01.30_041': (None, 'Halo', ('Bloodborne', 'Released only for PlayStation.')),
 '16.01.30_044': (None, [('Bad Piggies', 'Physics puzzle game by Rovio, released for phones.'), ('Bloodborne', 'Released only for PlayStation.'), ('Demon\'s Souls', 'Released only for PlayStation consoles.'), ('Gran Turismo 7', 'A racing game for PlayStation consoles.')]),
 '16.01.30_048': (None, 'Halo', ('Bloodborne', 'Released only for PlayStation.')),
 '02.01.30_015': ('Which of these towns lies on the western shore of Lake Champlain, in New York State?', None),
 '03.04.31_002': ('Which flying machine takes off vertically with rotating blades and can fly backwards?', None),
 '23.02.30_139': ('Which Frankie Goes to Hollywood single was banned by the BBC in 1984?', None),
 '23.03.30_041': (None, [('Foreign Secretary', 'Leads British diplomacy and relations with other countries.'), ('Chancellor of the Exchequer', 'Responsible for taxation and public spending.'), ('Defence Secretary', 'Responsible for the armed forces.'), ('Home Secretary', 'Responsible for policing, immigration and domestic security.')]),
 '24.06.31_018': ('Which creature of Greek myth asked travellers a riddle and devoured those who failed?', None),
 '16.03.30_014': ("Which id Software shooter, first released in 1993, has a space marine fighting demons from hell?", None),
 '16.05.30_041': (None, 'Daredevil', ('Luke Cage', 'Netflix Marvel series starring Mike Colter.')),
 '17.01.30_056': ('Which of these is a Christmas carol?', None),
 '17.02.30_055': ('Which group of extinct reptiles includes Tyrannosaurus and Velociraptor?', None),
 '17.02.30_158': (None, 'Dwarf', ('Scarecrow', 'A straw figure that keeps birds off the fields.')),
 # iz pregleda njemačkog prijevoda
 '09.05.30_017': ('Which powdered Japanese green tea is whisked into hot water and drunk whole?', None),
 '11.04.30_015': ('Which nut is the seed of a fruit closely related to plums and cherries, and widely grown in California?', None),
 '01.02.30_053': ('Which US city hosts the famous 500-mile car race every May?', None),
 '01.02.30_087': ('Which of these cities is home to the Minnesota Vikings?', None),
 '13.06.30_025': ('Which superhero is the cousin of Clark Kent and also comes from the planet Krypton?', None),
 '13.06.30_045': ('Which DC heroine is secretly Barbara Gordon, the daughter of the police commissioner?', [('Batgirl', 'Barbara Gordon fights crime in Gotham City under this name.'), ('Wonder Woman', 'Her civilian name is Diana Prince.'), ('Catwoman', 'Her real name is Selina Kyle.'), ('Supergirl', 'Her Kryptonian name is Kara Zor-El.')]),
 '14.01.31_004': ('Which group has fans who call themselves ARMY?', None),
 '14.01.31_037': ('Which K-pop boy group has fans who are called STAY?', None),
 '14.01.31_046': ('Which K-pop group has sub-units called 127, Dream and WayV?', None),
 '04.05.30_015': ('Which Alpine peak has a French name that refers to its white colour?', None),
 '04.05.30_030': ('Which 4,158-metre Swiss peak stands beside the Eiger and the Mönch?', None),
 '23.01.30_165': ('Which general ruled Mexico for about three decades until he was overthrown in 1911?', None),
 '23.05.30_020': ('Which Bronze Age Greeks built the Lion Gate around 1250 BC?', None),
 # iz slijepe provjere njemačkog
 '06.04.30_010': (None, 'Clamp', ('Fuse', 'Breaks the circuit when too much current flows.')),
 '19.04.30_033': (None, 'Plughole', ('Overflow channel', 'Runs along the upper edge of the pool.')),
 '07.03.30_018': (None, 'Batik', ('Embroidery', 'Decorates fabric with needle and thread.')),
 '09.05.30_050': (None, 'Peppermint tea', ('Rooibos tea', 'Comes from South Africa.')),
 '07.05.31_062': (None, "Carer's allowance claim", ('Child benefit claim', 'Asks for money for families with children.')),
 '16.02.30_181': (None, 'Skull', ('Ghost', 'Stands for something spooky, not for poison.')),
 '15.03.30_030': ('Which card game is named after the Spanish word for "ruse" and uses a 40-card Spanish deck?', None),
 '22.06.30_147': ('Which branch of mathematics works with sine, cosine and tangent?', [('Trigonometry', 'It studies the angles and sides of triangles.'), ('Statistics', 'It collects and analyses data.'), ('Algebra', 'It works with letters and equations.'), ('Probability theory', 'It calculates how likely events are.')]),
 # iz slijepe provjere hrvatskog i slovenskog (22. 12.)
 '15.04.30_027': (None, 'Carousel', ('Slide', 'Children slide down it; it does not spin.')),
 '24.06.31_004': (None, 'Siren', ('Centaur', 'Half human, half horse, from Greek myth.')),
 '20.06.30_011': (None, 'Hare', ('Hamster', 'Small ears and cheeks full of food.')),
 '12.03.31_023': ('Which lace-up shoe has open lacing, with the eyelet flaps sewn on top of the front part?', None),
 '17.06.30_013': ('Which autumn activity over an open fire uses nuts that grow in prickly husks?', None),
 '17.04.30_012': ('Which soft drink gets its taste from a sour yellow citrus fruit?', None),
 '03.01.31_020': ('What is the ramp called that drivers use to join or leave a motorway?', None),
 '03.01.31_026': ('What is the narrow strip of turf running alongside a road called?', None),
 '24.03.30_139': ("Sylvia Plath's only novel draws on her own breakdown as a young woman. Which is it?", None),
 '01.05.30_113': ('Which Dominican north-coast town became a refuge for Jewish refugees around 1940?', None),
 '22.06.30_218': ('What do we call a number such as √2 that cannot be written as a fraction of whole numbers?', [('Irrational number', 'Its decimals go on for ever without repeating.'), ('Reciprocal', 'One divided by a number.'), ('Logarithm', 'The power needed to reach a number.'), ('Natural number', 'These are 1, 2, 3 and so on.')]),
 '04.02.30_059': ('Which hand covering keeps four fingers together in one warm pocket, with only the thumb apart?', None),
 '11.06.30_025': ('Which short haircut with a straight fringe combed forward is named after a Roman ruler?', [('Caesar cut', 'Named after Julius Caesar, who is shown with a short fringe.'), ('Shag', 'Layered and deliberately uneven.'), ('Pixie cut', 'Short cut named after a small fairy-like creature.'), ('Buzz cut', 'Clipped to a few millimetres all over.')]),
 '14.01.31_069': ('Which boy band was formed on the TV reality show "Making the Band" in 2000?', None),
 # iz pregleda poljskog (22. 12.)
 '05.04.30_028': (None, 'Višegrad Bridge', ('Arslanagić Bridge', 'An old stone bridge in Trebinje, not in Mostar.')),
 '13.01.31_018': ('Which villain in The Dark Knight Rises wears a mask that eases his constant pain?', None),
 '08.03.30_042': ('Which of these plants is commonly called wattle in Australia?', None),
 '09.01.31_039': ('Which caramelised puff pastry biscuit, folded from both sides, is named after a tree of warm countries?', None),
 '11.04.30_068': ('Which small brown kernel of a blue-flowered fibre plant is often sprinkled into bread and muesli?', None),
 '12.03.31_028': ('Which of these is a wide, chunky type of shoe heel?', None),
 '23.02.30_175': ('Which shiny nylon tracksuit was a 1980s fashion craze?', None),
 '23.02.30_177': ('Which headband toy with two bobbing antennae was a 1980s craze?', None),
 '01.05.30_042': (None, 'Tarragona', ('Lleida', 'Catalan city far inland, without a coast.')),
 # dvosmisleni netocni odgovori koji smetaju u prijevodima (22. 12.)
 '11.03.31_050': (None, 'Gynaecology clinic', ('Eye clinic', 'Examines and treats eyes.')),
 '15.03.30_007': (None, 'Happy Families', ('Solitaire', 'Played alone, without opponents.')),
 '15.01.30_001': (None, 'Lectern', ('Coat rack', 'Holds jackets, has no flat top.')),
 '05.01.30_041': (None, 'Sunglasses', ('Scarf ring', 'Holds a scarf together at the neck.')),
 '23.06.30_044': (None, 'Digital radio', ('Teletext', 'Pages of text on the television screen.')),
 '03.01.30_025': ('Which road marking is a pair of parallel, unbroken lines in the colour of snow?', None),
 '16.02.30_013': (None, 'Smiling face', ('Crying face', 'A tear runs down its cheek.')),
 '07.05.30_026': (None, 'Telesales', ('Accounts department', 'Records income and expenses.')),
 '19.04.30_021': (None, 'Sofa', ('Beanbag', 'Soft, round seat for one person.')),
 '08.01.30_024': (None, 'Collard greens', ('Parsley', 'A curly herb, but related to carrots.')),
 '11.03.31_078': ("Which documents hold a person's medical history and treatment?", [('Patient records', 'They contain diagnoses, test results and treatments.'), ('Insurance policy', 'A contract with an insurance company.'), ('Prescription', 'Lists medicines to collect from a pharmacy.'), ('Birth certificate', 'States when and where someone was born.')]),
 # iz pregleda talijanskog i spanjolskog (22. 12.)
 '12.01.30_001': (None, 'Cardigan', ('Pyjamas', 'Worn in bed.')),
 '12.01.30_005': (None, 'Cardigan', ('Pyjamas', 'Worn in bed.')),
 '12.01.30_010': (None, 'Cardigan', ('Pyjamas', 'Worn in bed.')),
 '12.01.30_014': (None, 'Cardigan', ('Pyjamas', 'Worn in bed.')),
 '12.01.30_021': (None, 'Cardigan', ('Pyjamas', 'Worn in bed.')),
 '04.03.30_003': ('Which Spanish autonomous region of Atlantic islands includes Tenerife and Lanzarote?', None),
 '22.04.30_112': ('Which Italian scientist made the legs of dead frogs twitch with electricity in the 18th century?', None),
 '22.04.30_114': ('Which Austrian-born physicist helped to explain nuclear fission in 1939?', None),
 '17.06.30_029': ('Which of these warms you up best on a cold autumn day?', None),
 '17.03.30_031': ('Which places have stalls selling fresh produce and crafts on certain days?', None),
 '12.04.30_005': (None, 'Cashmere', ('Linen', 'A fabric made from flax, not a pattern.')),
 '12.04.30_003': (None, 'Cashmere', ('Linen', 'A fabric made from flax, not a pattern.')),
 '10.04.30_039': (None, 'Impact wrench', ('Belt sander', 'Smooths wood.')),
 '22.05.30_026': ('What are classic motorcycle gloves usually made from?', None),
 '22.06.30_026': ("What is each of the two numbers in (3, 4) called when they give a point's position on a grid?", None),
 '01.05.30_072': (None, 'Candelaria', ('Maspalomas', 'Resort on Gran Canaria, not on Tenerife.')),
 '01.02.30_017': ('Which US city does the NFL team called the Cowboys carry in its name?', None),
 '01.02.30_021': ('Which US city does the NFL team called the Dolphins carry in its name?', None),
 '03.05.30_018': ('What might a tired passenger do on a train to get a caffeine boost?', None),
 '05.03.30_039': (None, 'Hearth', ('Chimney', 'Carries smoke up and out of a building.')),
 '24.06.31_008': ('Which of these beings belongs to Norse mythology?', None),
 '24.06.31_013': ("Which sea creature lured sailors with enchanting songs in Homer's Odyssey?", None),
 '24.06.31_030': ('Which short, bearded being of Norse myth lives underground as a skilled miner and smith?', None),
 '24.06.31_040': (None, 'Sprite', ('Banshee', 'Wailing spirit of Irish folklore who foretells a death.')),
 '22.06.30_108': (None, 'Ratio', ('Volume', 'The space that something takes up.')),
 '22.06.31_020': ('Which quadrilateral has two pairs of equal opposite sides but no line of symmetry?', None),
 '03.02.30_031': (None, 'Siren', ('Flashing light', 'Warns by light, not by sound.')),
 '20.01.31_018': ('What do baby sea turtles do right after hatching?', [('Crawl to the sea', 'They head for the water as fast as they can.'), ('Build a nest', 'Only adult females dig nests.'), ('Wait for their mother', 'She left the beach after laying the eggs.'), ('Climb a tree', 'Sea turtles cannot climb trees.')]),
 '15.03.30_027': ('Which North American card game uses a 48-card deck and rewards pairing the queen of spades with the jack of diamonds?', None),
 '16.02.30_075': ('Which weather consists of liquid water drops falling from the sky?', [('Rain', 'Liquid drops falling from clouds.'), ('Hail', 'Falls as balls of ice.'), ('Snow', 'Falls as frozen flakes.'), ('Fog', 'Hangs in the air, does not fall.')]),
 '22.04.30_055': (None, 'Nikolaus Otto', ('Nicolaus Otto', 'Invented the four-stroke petrol engine, not compression ignition.')),
 # iz pregleda nizozemskog
 '01.05.30_058': ('Which of these towns near Lisbon is a seaside resort west of the city?', None),
 '08.03.30_029': ('Which tree has red berries that are made into jelly and was believed to protect against witches?', None),
 '17.02.31_047': ('Which vehicles are often decorated with flowers and ribbons for a festive parade?', None),
 '22.06.30_057': (None, 'Series', ('Equation', 'States that two sides are equal.')),
 '20.05.30_002': ('Which of these worms loosens the soil in gardens and fields?', None),
 '07.05.31_060': (None, 'Articles of association', ('Job reference', 'Describes how a former employee worked.')),
 '03.01.31_031': (None, 'Dam', ('Tunnel', 'Runs below the ground.')),
 '11.06.30_031': (None, 'Bouffant', ('Pigtails', 'Two bunches, one on each side of the head.')),
 '11.03.30_186': (None, 'Typhoid fever', ('Tuberculosis', 'Serious lung disease that spreads through the air.')),
 # iz pregleda slovackog
 '01.05.30_059': ('Which seaside town on the Costa Daurada is next to the PortAventura theme park?', None),
 '01.05.30_069': ('Which city in the Brazilian state of Santa Catarina is known for its beachfront skyscrapers?', None),
 '01.05.30_080': ('Which Chilean seaside city lies right next to the port of Valparaíso?', None),
 '03.01.30_022': (None, 'No waiting sign', ('No entry sign', 'A white bar on red; you may not drive in.')),
 '03.02.30_044': (None, 'Timetable board', ('Platform clock', 'Shows the time, not where a train is going.')),
 '17.02.30_054': (None, 'Cosmonaut', ('Engineer', 'Designs machines such as rockets.')),
 '17.02.30_057': (None, 'Magician', ('Knight', 'Wears armour and carries a sword.')),
 '17.02.31_049': (None, 'Goblins', ('Dragons', 'Fire-breathing giants.')),
 '22.06.30_120': (None, 'Prime multiplier', ('Twin prime', 'One of two primes that differ by 2, such as 11 and 13.')),
 '17.02.30_075': ('Which robot can change shape into a car or a truck and may be an Autobot or a Decepticon?', None),
 '17.02.30_115': ('Which arena fighter of ancient Rome was trained to fight with a sword?', None),
 # iz pregleda ceskog
 '03.06.30_009': ('Which canal crosses southern Sweden between Lake Vänern and the Baltic Sea?', None),
 '20.02.30_006': ('Which of these dog breeds was actually developed in the United States?', None),
 '20.02.30_009': ('Which of these dog breeds is often used by police and military?', None),
 '20.06.30_046': ('Which of these birds is a popular pet and known for its song?', None),
 '21.01.30_001': ('Which of these furniture materials comes from a tree that grows acorns?', None),
 '10.06.30_072': (None, 'Food processor', ('Toaster', 'Browns slices of bread.')),
 '07.04.30_032': (None, 'Lieutenant officer', ('Conductor', 'Leads an orchestra or checks tickets.')),
 '11.04.30_063': ('Which small orange stone fruits are often sold dried?', None),
 '15.04.30_024': (None, 'Slide', ('Seesaw', 'Two people go up and down in turn.')),
 '16.02.30_076': ('What do you unfold above your head to keep dry in wet weather?', [('Umbrella', 'Held open above the head.'), ('Sunglasses', 'Protect the eyes from the sun.'), ('Hat', 'Worn, not unfolded.'), ('Raincoat', 'Worn, not held above the head.')]),
 '17.02.30_067': (None, 'Gnome', ('Giant', 'Far too big for a tiny workshop.')),
 '09.01.31_016': ('Which Neapolitan classic with tomato and mozzarella is often sold by the portion?', None),
 # iz pregleda rumunjskog
 '20.01.31_022': ('What can a newborn horse usually do within a few hours of birth?', [('Stand and walk', 'It has to keep up with the herd.'), ('Eat hay', 'At first it only drinks milk.'), ('Carry a rider', 'Horses are ridden only after several years.'), ('Jump fences', 'That takes strength and training.')]),
 '15.05.31_006': ('Which fruit is pressed for the juice most often served at breakfast?', None),
 '23.01.30_185': ('Which Croatian president, in office from 2015 to 2020, was the first woman to hold the post?', None),
 # iz pregleda madarskog
 '09.06.30_011': ('Which Swiss chocolate bar is triangular, like a row of small mountain peaks?', None),
 '08.03.30_020': ('Which garden shrub of the olive family covers itself in four-petalled yellow flowers before its leaves appear?', None),
 '22.01.30_052': (None, 'Slate', ('Granite', 'Forms from cooled magma and does not split into thin layers.')),
 '23.06.30_013': (None, 'Icebox', ('Spinning wheel', 'Used to make yarn long before 1945.')),
 # iz pregleda ukrajinskog
 '04.03.31_045': (None, 'Sandcastle building', ('Ice skating', 'Needs ice, not a warm beach.')),
 '15.01.30_068': (None, [('Lectern', "A sloped stand that holds a speaker's notes."), ('Flip chart', 'Holds large sheets for writing on.'), ('Easel', 'Holds canvas for painting, not notes for a speaker.'), ('Tripod', 'Holds a camera steady.')]),
 '13.01.30_086': ('Which of these series is a BBC drama about forensic pathologists?', None),
 '13.01.30_081': ('Which of these TV series stars Chuck Norris as a martial-arts-trained lawman?', None),
 '04.04.30_012': ('Which French forest beside a palace town inspired the Barbizon painters?', None),
 '16.02.30_078': ('Which small, flat, sweet baked snack often contains chocolate chips?', None),
 '16.02.30_217': ('Which short-sleeved cotton top has neither a collar nor buttons?', None),
 # iz pregleda turskog
 '13.05.30_071': ('Which actor made his debut as James Bond in GoldenEye (1995)?', None),
 '11.01.30_001': (None, 'Drowning', ('Sunstroke', 'Comes from too much sun.')),
 # iz pregleda grckog
 '08.04.30_044': ('Which thin sticks with soft absorbent tips are often used around the outer ear?', None),
 '08.05.30_029': ('Which of these is a well-known brand of cleaning products?', None),
 '04.04.31_001': (None, 'Race walking', ('Rowing', 'Done in a boat on the water.')),
 '17.02.31_060': (None, 'Firefighters', ('Flight attendants', 'Uniformed, but they work on board aircraft.')),
 '19.03.30_018': ('Which fitness machine has moving steps that you keep climbing while staying in one place?', None),
 '23.01.30_149': ('Which Ukrainian politician, known for her braided hairstyle, was prime minister in 2005 and from 2007 to 2010?', None),
 '03.02.30_034': (None, 'Skylight', ('Luggage rack', 'Holds bags above the seats.')),
 '08.04.30_034': (None, 'Valve', ('Towel rail', 'Holds towels so they can dry.')),
 # iz pregleda bugarskog
 '14.06.30_033': ('Which guitarist founded Aerosmith and wrote many of its hits with singer Steven Tyler?', None),
 '17.02.31_016': ('Which cheap, colourful necklaces are thrown to crowds from carnival floats?', None),
 '17.02.31_019': ('Which large cloth signs do marchers carry in a parade?', None),
 '07.05.30_021': (None, 'Accounting', ('Marketing', 'Promotes the products of the company.')),
 '15.03.31_009': ('Which game uses cards with numbers that players mark as they are called out?', None),
 # iz pregleda svedskog
 '11.04.30_011': ('Which citrus fruit gave its name to one of the colours of the rainbow?', None),
 '17.02.31_033': ('Which huge figures float above the crowd in many modern parades?', None),
 '17.02.31_037': ('Which vehicle, trimmed with ribbons and flowers, often takes newlyweds to their party?', [('Vintage car', 'A popular choice for the wedding day.'), ('Police van', 'Used by police.'), ('Street sweeper', 'Cleans the roads.'), ('Fire engine', 'Races to fires.')]),
 # iz pregleda ruskog i danskog
 '21.03.30_003': ('Which mushroom is known for smelling of apricots?', None),
 '21.03.30_005': ('Which mushroom grows in shelf-like clusters on dead wood and is popular in cooking?', None),
 '21.03.30_010': ('Which Asian cooking mushroom grows in dense clusters on beech wood?', None),
 '09.05.30_049': ('Which of these is an infusion brewed from the red fruits of Rosa canina?', None),
 '06.02.30_002': ('Which of these household appliances runs without a cable while you are using it?', None),
 '16.02.30_031': (None, 'Tent', ('Balloon', 'Floats in the air and keeps nobody dry.')),
 '16.05.30_003': ('Which of these period dramas was first released on a streaming service?', None),
 '15.01.30_034': (None, 'Candle', ('Curtain', 'Keeps light out.')),
 '14.01.30_070': ('Which singer joined The Black Eyed Peas in 2002 and sang on "Where Is the Love?"', None),
 '14.01.30_113': ('Which American singer had a worldwide hit with "I\'m Outta Love" in 2000?', None),
 '20.05.30_004': ('Which soft-bodied animal carries its home on its back?', None),
 '20.03.30_009': ('Which long-legged bird is famous for standing in large pink flocks?', None),
 '20.03.31_005': ('Which of these birds often flies in a V-shaped formation during its long migrations?', None),
 '20.03.31_008': ('Which of these birds builds mud nests under the eaves of buildings and winters in Africa?', None),
 # Formula 1, proslo vrijeme
 '19.06.30_014': ('Who among these raced in Formula 1 in the 1950s?', None),
 '19.06.30_015': ('Who among these raced in Formula 1 for Ferrari around 1980?', None),
 '19.06.30_031': ('Who among these raced in Formula 1 for McLaren and Red Bull?', None),
 '19.06.30_011': ('Which of these Brazilians won the Formula 1 title three times?', None),
 '19.06.30_029': ("Which of these Brazilians raced in Formula 1 as Schumacher's teammate at Ferrari?", None),
 '08.01.31_050': (None, [('Kärcher', 'German maker famous for its yellow pressure washers.'), ('Husqvarna', 'Swedish outdoor power tool maker, not German.'), ('Gardena', 'German garden tools maker, but not known for yellow pressure washers.'), ('Stihl', 'German chainsaw maker, not a pressure washer brand.')]),
 '17.06.30_014': ('Which of these is a classic autumn dessert?', [('Pumpkin pie', 'Pumpkins are harvested in autumn.'), ('Cherry pie', 'Cherries are a summer fruit.'), ('Ice cream sundae', 'A typical summer treat.'), ('Rhubarb crumble', 'Rhubarb is mainly a spring crop.')]),
 '21.04.30_046': ('Which of these catches flying insects on a coloured adhesive surface?', [('Sticky trap', 'Insects are drawn to the colour and get stuck.'), ('Mousetrap', 'Catches mice.'), ('Fly swatter', 'Used by hand to hit flies.'), ('Insect netting', 'Keeps insects out without catching them.')]),
 '09.01.30_048': (None, [('Bap','A bap is a soft British bread roll.'),('Pretzel','Baked dough tied in a knot, with coarse salt.'),('Croissant','A flaky, crescent-shaped pastry.'),('Cruller','A fried twisted pastry, not a bread roll.')]),
 # iz pregleda finskog
 '01.05.30_018': ('Which island city in Florida lies closest to Cuba?', None),
 '08.03.30_014': (None, 'Ebony', ('Willow', 'A light, flexible wood used for baskets.')),
 '09.01.30_022': (None, 'Bagel', ('Baguette', 'A long French stick, not round and flat.')),
 '11.01.30_031': ('One of your teeth is forced completely out of its socket. What is this emergency?', None),
 # iz pregleda norveskog
 '14.06.30_055': ('Which slide guitarist co-founded the band behind "Whipping Post" and died in a 1971 motorcycle crash?', None),
 '17.01.30_012': ('Which 1958 festive hit was recorded by Brenda Lee?', None),
 '07.05.31_069': ('What do you submit at work to be repaid for kilometres driven in your own car?', None),
 # iz pregleda islandskog
 '01.05.30_062': (None, 'Tampa', ('Tallahassee', 'State capital, inland.')),
 '11.03.30_066': (None, 'Chikungunya', ('Cholera', 'Spread by contaminated water, not mosquitoes.')),
 '15.01.30_031': (None, 'Adhesive tape', ('Chalk', 'Used for writing on a board.')),
 # iz pregleda estonskog
 '10.04.30_036': ('Which hand tool has a sharp steel edge and is hit on the handle with a mallet to shape wood or stone?', None),
 '23.01.30_098': ('Which former Green Party leader was elected president of Austria in 2016?', None),
 '18.01.30_024': ('Which German club played in every Bundesliga season from 1963 until its relegation in 2018?', None),
 '09.06.30_017': (None, 'Cocoa powder', ('Ruby chocolate', 'Pink in colour and made with milk.')),
 # iz pregleda latvijskog
 '17.02.31_006': ('Which long paper ribbons are strung along a parade route?', [('Streamers', 'Long paper ribbons are hung and waved during parades.'), ('Crash barriers', 'Metal fences that hold back the crowd.'), ('Hay bales', 'Bundles of dried grass used on farms, not paper ribbons.'), ('Traffic cones', 'Road markers used to guide vehicles, not paper ribbons.')]),
 '07.05.31_064': ("Which of these is an agreement by which goods or property pass into a buyer's ownership for a price?", None),
 '19.03.30_010': (None, 'Elastic bandage', ('Skipping rope', 'Used for jumping, and it does not stretch.')),
 # iz pregleda litavskog
 '23.02.30_058': (None, 'Gaiters', ('Shoulder pads', 'Worn under jackets and blouses.')),
 '07.04.30_042': (None, 'Sentry', ('Veteran', 'Someone who served in the past.')),
 '16.02.30_074': (None, 'New moon', ('Gibbous moon', 'More than half of the face is lit.')),
 # iz pregleda irskog
 '13.01.31_067': ('Which villain with metal hands fights James Bond in the first Bond film?', None),
 '12.05.30_022': ('Which budget-priced American family fashion chain belongs to the same company as Gap?', None),
 '12.06.30_017': (None, 'Mittens', ('Shawl', 'Draped over the shoulders.')),
 '11.03.31_061': (None, 'Crèche', ('Waiting room', 'For visitors and patients.')),
 '03.02.30_040': (None, 'Brake pad', ('Buffer', 'Absorbs shocks at the end of a carriage.')),
 '08.01.31_066': ('Which British brand launched an automatic electric kettle in the 1950s?', [('Russell Hobbs','Its K1 kettle of 1955 switched itself off.'),('Hornby','British model train brand.'),('Kilner','British maker of preserving jars.'),('Krups','German maker of coffee machines.')]),
 # iz pregleda malteskog
 '03.02.30_053': (None, 'Roof vent', ('Horn', 'Warns people near the track.')),
 '16.02.30_095': (None, 'Bidet', ('Mirror', 'Shows your reflection.')),
 '15.05.31_033': ('Which of these is meat stuffed into a casing, often sliced and eaten cold?', None),
 '24.04.30_010': (None, 'Dash', ('Asterisk', 'A small star, often pointing to a note.')),
 '24.04.30_019': (None, 'Hyphen', ('Apostrophe', 'Sits high up and often marks a missing letter.')),
 '09.02.30_021': ('Which small, crunchy vegetables from a jar of vinegar are a classic side dish with raclette?', [('Gherkins','Small cucumbers in vinegar, crunchy and sour.'),('Olives','Fruits of a Mediterranean tree.'),('Capers','Tiny flower buds, soft rather than crunchy.'),('Radishes','Root vegetables, usually eaten fresh.')]),
}
for c, r in R.items():
    q = json.loads(json.dumps(prom.get(c, K[c])))
    if r[0]: q['q'] = r[0]
    if isinstance(r[1], list):
        t = [{'r': i == 0, 'w': None if i == 0 else True, 't': a, 'e': e} for i, (a, e) in enumerate(r[1])]
        q['o'] = t
    elif isinstance(r[1], str):
        n = [o for o in q['o'] if o['t'] == r[1] and not o['r']]
        if not n: print('NIJE PROMIJENJENO (tocan ili nepoznat odgovor):', c, r[1])
        for o in n: o['t'], o['e'] = r[2]
    prom[c] = q
for c, t, e in (('17.01.30_056', 'Ding Dong Merrily on High', 'Christmas carol with English words set to an old French dance tune.'), ('16.03.30_014', 'Doom', 'Released in 1993, it made first-person shooters hugely popular.'), ('23.02.30_139', 'Relax', 'Banned for its lyrics, it still reached number one.'), ('13.05.31_028', 'Franz Waxman', 'Won in two consecutive years for these film scores.'), ('15.03.30_033', 'President', 'The best-placed player gets the strongest cards of the last-placed one.'), ('15.06.30_072', 'Dormouse', 'The other guests try to put it into the teapot.'), ('13.01.31_023', 'Peter Pettigrew', 'Betrayed the Potters and was strangled by his own silver hand.'), ('08.01.31_035', 'Oster', 'Founded by John Oster in Racine, Wisconsin, in 1924.'), ('21.03.30_024', 'Field blewit', 'Grows in grassland and has a lilac stem.'), ('09.06.30_048', 'Snickers', "Named after a horse owned by the Mars family."), ('10.02.30_001', 'Porsche', 'A German maker; the horse on its crest comes from Stuttgart.'), ('23.06.30_001', 'Telephone', 'Used for calls, not for home entertainment.'), ('12.05.30_025', 'Topshop', 'Its Oxford Circus flagship closed in 2021.'), ('20.01.31_013', 'Kid', 'A young goat.'), ('14.01.30_096', 'Dusty Springfield', 'It was her biggest UK hit, a number one in 1966.')):
    for o in prom.setdefault(c, json.loads(json.dumps(K[c])))['o']:
        if o['t'] == t: o['e'] = e
(d / 'izlaz_popravak' / 'z_rucno.txt').write_text('\n\n'.join(B(q) for q in prom.values()), encoding='utf-8')
print('ručno', len(prom))
subprocess.run(SPOJI, check=True)

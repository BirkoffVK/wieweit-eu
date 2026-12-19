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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31202_01 – Name a piece of swimwear or a beach item.
Granice: Things worn or taken to the beach or pool, such as clothing, footwear, bags, toys or sun protection. Not places, activities or sports equipment for use in the water.
Sumnjivo: preklapanje 0.36
Odgovori: Swimsuit; Bikini; Swimming trunks; Board shorts; Flip-flops; Sunglasses; Sun hat; Sunscreen; Beach towel; Bucket and spade; Beach ball; Sandals; Goggles; Swimming cap; Beach umbrella; Deck chair; Cool box; Armbands; Snorkel; Flippers; Rash vest 🚀; Sandcastle mould 🚀

### D31204_01 – Name a clothing brand sold in both Great Britain and Ireland.
Granice: Clothing makers or clothing labels (own labels or retailer brands) sold in both Great Britain and Ireland; shoes, bags, and brands sold in only one of the two countries do not count.
Odgovori: Primark; Marks & Spencer; Next; Zara; H&M; Nike; Adidas; Levi's; Burberry; River Island; Gap; Uniqlo; Ted Baker; Tommy Hilfiger; Superdry; Barbour; Calvin Klein; Ralph Lauren; Hugo Boss; Puma; Lacoste; New Look; Diesel; Benetton; The North Face; Paul Smith; Gucci; Mango; Pull&Bear; Bershka; Hollister; Abercrombie & Fitch; Jack & Jones; Boden; Joules; Monsoon; Reiss; Accessorize; Umbro; Kappa; Gant; Fred Perry 🚀; Lonsdale 🚀; Vero Moda; Lyle & Scott; Helly Hansen

### D31406_01 – Name a famous album of all time that people across the British Isles know.
Granice: Only album titles, not artist names or song titles. The album must be widely known in Britain and Ireland, from any genre or era, and must be a studio album or a well-known record.
Odgovori: Abbey Road; Sgt. Pepper's Lonely Hearts Club Band; The Dark Side of the Moon; Thriller; Rumours; Bat Out of Hell; Back in Black; Revolver; The White Album; Led Zeppelin IV; Nevermind; (What's the Story) Morning Glory?; OK Computer; The Joshua Tree; Purple Rain; Brothers in Arms; Hotel California; Let It Be; The Wall; Wish You Were Here; Definitely Maybe; Parklife; Hunky Dory; Kind of Blue; Born to Run; Appetite for Destruction; Pet Sounds; A Hard Day's Night; Highway to Hell; London Calling; Never Mind the Bollocks, Here's the Sex Pistols 🚀; Tubular Bells; Whatever People Say I Am, That's What I'm Not 🚀

### D31506_01 – Mention a common illness or infection that children often had in Britain or Ireland.
Granice: Any illness or infection that children often caught or suffered from in Britain or Ireland; not remedies, treatments, or symptoms on their own (e.g. fever, cough), and not diseases mainly affecting adults.
Odgovori: Chickenpox; Measles; Mumps; Flu; Common cold; Whooping cough; Rubella; Scarlet fever; Tonsillitis; Conjunctivitis; Gastroenteritis; Eczema; Warts; Head lice; Impetigo; Croup; Ear infection; Asthma; Hay fever; Scabies; Threadworms; Ringworm 🚀; Hand, foot and mouth disease; Slapped cheek syndrome 🚀; Roseola; Glandular fever; Bronchiolitis

### D31604_01 – Name a programming language.
Granice: Any programming language given by its name; not frameworks, libraries, software tools, or markup languages such as HTML or CSS.
Odgovori: Python; Java; JavaScript; C; C++; C#; PHP; Ruby; Go; Rust; Swift; Kotlin; TypeScript; BASIC; Visual Basic; Perl; Haskell; Scala; Lisp; Pascal; Fortran; COBOL; Dart; Lua; R; Assembly; Scratch; Bash; PowerShell; Ada; Erlang; Elixir; Objective-C; Delphi; Prolog; Smalltalk; Clojure; F#; Groovy; Julia; MATLAB; Solidity; ALGOL; Logo; OCaml; Scheme; Forth; Zig; Nim; Brainfuck 🚀; Whitespace 🚀

### D31702_01 – Name a game, contest or stall you find at a village fête or fair in Britain or Ireland.
Granice: Counts: games, contests and stalls typical of local fêtes, village fairs and summer fairs. Does not count: fairground rides, food or drink sold on its own, sports matches, parades or costumes.
Odgovori: Tombola; Coconut shy; Hook a duck; Tug of war; Egg and spoon race; Sack race; Three-legged race; Bobbing for apples; Tin can alley; Lucky dip; Cake stall; Guess the weight of the cake; Guess the number of sweets in the jar; Hoopla; Welly wanging; Dunk tank; Splash the pot; Pie-eating contest; Sponge throw; Plant stall; Book stall; White elephant stall; Tea tent; Produce show; Dog show; Pin the tail on the donkey; Ring toss; Wheelbarrow race; Dunk the vicar 🚀; Bowling for a pig 🚀

### D31801_01 – Name football clubs from Britain or Ireland known for their striped or hooped shirts
Granice: Clubs from England, Scotland, Wales, Northern Ireland or the Republic of Ireland whose main home kit is famously striped or hooped; not other countries' clubs, not national teams, not single players
Sumnjivo: preklapanje 0.33
Odgovori: Newcastle United; Sunderland; Celtic; Southampton; Stoke City; Sheffield Wednesday 🚀; West Bromwich Albion; Brentford; Queens Park Rangers; Hibernian; Shamrock Rovers; Bohemians; Accrington Stanley; Notts County 🚀; Exeter City

### D31803_01 – Name an item football fans wear, hold or bring to a match to show their support.
Granice: Only items that supporters wear, hold or bring to a match for their own club. Not players' kit, not stadium fixtures, not food or drink.
Odgovori: Scarf; Replica shirt; Bobble hat; Flag; Banner; Rattle; Cap; Face paint; Bucket hat; Megaphone; Drum; Vuvuzela 🚀; Pyrotechnic flare 🚀

### D31804_01 – Name a goalkeeper who has played at least one match for the senior national team of England, Scotland, Wales, Northern Ireland or the Republic of Ireland.
Granice: Only senior internationals for one of these five teams count, not youth, Under-21 or B teams, and not goalkeepers who only played for other countries.
Odgovori: Peter Shilton; Gordon Banks; David Seaman; Ray Clemence; Chris Woods 🚀; Nigel Martyn; Jordan Pickford; Joe Hart; Jack Butland 🚀; Robert Green; David James; Scott Carson; Ben Foster; Fraser Forster; Jim Leighton; Andy Goram; Craig Gordon; Allan McGregor; Neville Southall; Paul Jones; Wayne Hennessey; Danny Ward; Owain Fôn Williams; Pat Jennings; Roy Carroll; Maik Taylor; Michael McGovern; Bailey Peacock-Farrell; Packie Bonner; Shay Given; Dean Kiely; Darren Randolph; Caoimhín Kelleher

### D31901_01 – Name a country that has won at least one medal at the Summer Olympic Games
Granice: Any country (or former country, e.g. Soviet Union) with at least one medal of any colour in a Summer Olympic sport; athletes competing without their own country (e.g. Refugee Team) do not count.
Sumnjivo: preklapanje 0.40
Odgovori: United States; China; Great Britain; Germany; France; Italy; Japan; Australia; Russia; Soviet Union; Netherlands; Jamaica; Canada; Brazil; South Korea; Spain; Sweden 🚀; Hungary; Romania; Cuba; Kenya; Ethiopia; Mexico; Poland; Norway; Finland; Denmark; Switzerland; Belgium; Greece; Turkey; Argentina; Ireland; Mongolia 🚀; South Africa; New Zealand; Czech Republic; Ukraine; Austria; Portugal; India; Iran; Egypt; Nigeria; Thailand; Indonesia; Colombia

### D31902_01 – Mention a ski resort in Great Britain or Ireland
Granice: Ski areas with real lifts and pistes, outdoor or indoor; a mountain without slopes, a town without a ski area, or a dry slope does not count.
Sumnjivo: malo odgovora (7)
Odgovori: Cairngorm Mountain; Glenshee; Glencoe Mountain Resort; Nevis Range; The Lecht 🚀; Chill Factore 🚀; Llandegla

### D31903_01 – Give a sports clothing or sports equipment brand that is well known across Great Britain and Ireland.
Granice: Only brand names of sportswear or sports equipment makers or sellers that are widely sold and known in both Great Britain and Ireland; not shops, clubs, teams, athletes, or single products.
Sumnjivo: preklapanje 0.37
Odgovori: Nike; Adidas; Puma; Umbro; Reebok; Under Armour; New Balance; Asics; Speedo; Dunlop; Wilson; Head; Slazenger; Lonsdale; Kappa; Fila; Champion; Berghaus; The North Face; Columbia; Gola 🚀; Gunn & Moore 🚀; Mitre; Hummel; Admiral; Yonex; Babolat; Mizuno; Callaway; Titleist; Ellesse; Le Coq Sportif; Diadora; Macron; Canterbury; Kukri; Gray-Nicolls; Hi-Tec; Karrimor; Regatta

### D31904_01 – Name an athletics event or discipline (track, field, road or cross-country)
Granice: Only named athletics events and disciplines, not athletes, clubs, championships or other sports; any event that is contested at athletics meetings counts.
Odgovori: 100 metres; Marathon; Long jump; High jump; Shot put; Javelin throw; Discus throw; Pole vault; Triple jump; Hammer throw; Decathlon; Heptathlon; 400 metres; 800 metres; 1500 metres; 5000 metres; 10,000 metres; 200 metres; 110 metres hurdles; 400 metres hurdles; 3000 metres steeplechase; 4 x 100 metres relay; 4 x 400 metres relay; Race walk; Half marathon; Cross country; Fell running 🚀; Standing long jump 🚀

### D32002_01 – Name a large dog breed known as big or giant.
Granice: Any dog breed generally known as a large or giant breed; mixed breeds and individual big dogs do not count.
Odgovori: Great Dane; Mastiff; Saint Bernard; Newfoundland; Irish Wolfhound; Bernese Mountain Dog; Rottweiler; Leonberger; Great Pyrenees; Bullmastiff; Dogue de Bordeaux; Cane Corso; Neapolitan Mastiff; Scottish Deerhound 🚀; Komondor 🚀; Giant Schnauzer; Tibetan Mastiff; Kuvasz; Boerboel; Anatolian Shepherd

### D32006_01 – Name a chicken breed.
Granice: Any breed of domestic chicken that is common in, or was developed in, Britain or Ireland; not generic terms like "hen" or "layer", and not ducks, geese or turkeys.
Odgovori: Orpington 🚀; Sussex; Leghorn; Rhode Island Red; Silkie 🚀; Wyandotte; Brahma; Cochin; Plymouth Rock; Marans; Dorking; Old English Game; Cornish; Sebright; Scots Dumpy; Derbyshire Redcap; Scots Grey; Welsummer; Langshan

### D32101_01 – Name a tree or shrub that is known for its blossom in spring.
Granice: Counts: trees or shrubs whose flowers are a well-known spring display, in woodland, gardens or hedges. Does not count: herbaceous flowers, bulbs, or plants whose main show is in summer or autumn.
Sumnjivo: preklapanje 0.37
Odgovori: Cherry; Apple; Magnolia; Hawthorn; Blackthorn; Pear; Plum; Horse chestnut; Lilac; Forsythia; Rhododendron; Gorse; Broom; Almond; Crab apple; Pussy willow; Camellia; Cornelian cherry 🚀; Judas tree 🚀

### D32103_01 – Name a poisonous mushroom that grows in Britain or Ireland.
Granice: Counts: mushrooms that are poisonous or deadly to eat and grow wild in Britain or Ireland; does not count: edible or merely harmless species, and mushrooms only poisonous in alcohol combinations.
Odgovori: Death cap; Fly agaric; Destroying angel; False death cap; Panther cap; Sulphur tuft; Jack-o'-lantern 🚀; Deadly webcap; Funeral bell; Sickener 🚀; Yellow stainer; Ivory funnel; Fool's funnel

### D32105_01 – Name a vegetable that is commonly grown in a garden or allotment in Britain or Ireland.
Granice: Any vegetable that gardeners or allotment holders commonly grow in Great Britain or Ireland. Fruits, herbs and grains do not count. Vegetables that are only sold in shops, not usually grown at home, do not count.
Sumnjivo: preklapanje 0.37
Odgovori: Potato; Carrot; Onion; Cabbage; Lettuce; Pea; Tomato; Cucumber; Runner bean; Broad bean; Leek; Courgette; Beetroot; Parsnip; Radish; Spinach; Brussels sprout; Cauliflower; Broccoli; Turnip; Garlic; Sweetcorn; Pepper; Spring onion; Kale; Swede; Shallot; Celery; Pumpkin; Marrow; Aubergine; Asparagus; Sugar snap pea; Chard; Pak choi; Globe artichoke; Jerusalem artichoke; Celeriac; Fennel; Kohlrabi 🚀; Salsify 🚀

### D32203_01 – Name a physicist or chemist born in Great Britain or Ireland.
Granice: Must be born in Great Britain or Ireland and be known mainly as a physicist or chemist; astronomers, biologists, mathematicians and people born abroad (e.g. Ernest Rutherford, born in New Zealand) do not count.
Sumnjivo: preklapanje 0.30
Odgovori: Isaac Newton; Michael Faraday; Stephen Hawking; Brian Cox; James Clerk Maxwell; Lord Kelvin; Robert Boyle; John Dalton; Humphry Davy; J. J. Thomson; James Prescott Joule; Joseph Priestley 🚀; Paul Dirac; Peter Higgs; James Chadwick; John Tyndall; Robert Hooke; William Ramsay; Roger Penrose; William Henry Bragg; Ernest Walton 🚀; John Cockcroft; Lord Rayleigh; Oliver Heaviside; Patrick Blackett; Frederick Soddy; Thomas Graham; Rosalind Franklin; Peter Mansfield; John Bell; George Gabriel Stokes; Joseph Larmor

### D32303_01 – Name a job in the public sector in Great Britain or Ireland.
Granice: Any job whose holder is paid by the state, a government agency, the NHS or HSE, a court, the armed forces, or a city or county council. Private-sector jobs and departments or ministries themselves do not count.
Odgovori: teacher; police officer; nurse; firefighter; doctor; midwife; social worker; civil servant; soldier; librarian; paramedic; Garda; prison officer; judge; council worker; refuse collector; tax inspector; park ranger; registrar; lollipop lady 🚀; coroner 🚀
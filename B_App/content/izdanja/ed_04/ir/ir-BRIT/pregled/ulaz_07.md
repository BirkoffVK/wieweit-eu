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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1604_01 – Name a computer program that people use for everyday tasks such as writing documents, browsing the web, sending email, or video calls.
Granice: Only names of computer programs or apps (desktop, mobile or web) for work, browsing, email, photos, or calls. Not company names, not websites in general, not computer brands, not games.
Odgovori: Word; Excel; PowerPoint; Outlook; Chrome; Firefox; Safari; Edge; Internet Explorer 🚀; Zoom; Microsoft Teams; Skype; Google Docs; Notepad; Paint; WordPad; Calculator; VLC; Adobe Acrobat Reader; Adobe Photoshop; Dropbox; Winamp 🚀; iTunes; File Explorer; Google Sheets; Google Slides; Thunderbird; Opera; Gmail

### K1605_02 – Name a television channel or broadcaster from Great Britain or Ireland.
Granice: Names of TV channels and TV broadcasting companies only; not radio stations, not streaming services, not single programmes
Odgovori: BBC One; BBC Two; BBC; ITV; Channel 4; Channel 5; Sky One; Sky News; RTÉ One; RTÉ; TG4; S4C; BBC Alba; E4; ITV2; Film4; Dave 🚀; Gold 🚀

### K1606_01 – Name a type of online scam or cyber attack.
Granice: Named types of scams or attacks that target people or computers online (e.g. phishing, ransomware). Not single companies or antivirus brands, not general terms like "hacking" or "the internet".
Odgovori: Phishing; Ransomware; Malware; Computer virus; Trojan horse; Spyware; Adware; Keylogger; Computer worm; Botnet; DDoS attack; Smishing; Vishing; Pharming; Man-in-the-middle attack; Romance scam; Advance fee fraud 🚀; Investment scam; Tech support scam; Parcel delivery scam; Bank impersonation scam; Prize scam; Sextortion 🚀; Invoice fraud; SIM swapping; Brute-force attack; Credential stuffing; Card skimming; Rootkit; Cryptojacking

### K1701_01 – Name a film or TV show that people in Britain or Ireland traditionally watch around Christmas.
Granice: Title of a film, TV special or series that is typically shown or watched around Christmas in GB or IE. Not a single episode, not a character, not a book or stage show.
Odgovori: Home Alone; The Snowman; Love Actually; Doctor Who; Mary Poppins; Elf; Rudolph the Red-Nosed Reindeer; Only Fools and Horses; Morecambe and Wise; Mrs Brown's Boys; Nativity!; It's a Wonderful Life; Die Hard 🚀; Blackadder's Christmas Carol 🚀; The Muppet Christmas Carol; A Christmas Carol; The Nightmare Before Christmas

### K1702_01 – Name a costume or character people wear at carnival or fancy dress in Britain or Ireland.
Granice: Costume types, characters or outfits worn at carnivals, fancy-dress events, parades or traditional customs in GB or IE. Not the names of specific festivals, towns or events.
Odgovori: Pirate; Witch; Clown; Superhero; Devil; Ghost; Skeleton; Zombie; Viking; Mermaid; Fairy; Cowboy; Wizard; Jester; Harlequin; Scarecrow; Morris dancer; Pierrot; Mummer; Guiser; Hobby horse 🚀; Jack-in-the-green 🚀; Straw boy; Columbine

### K1703_01 – Name an Easter sweet or baked good
Granice: Sweets, chocolates or baked goods made or sold mainly for Easter in Britain or Ireland; not everyday cakes, biscuits or sweets, not Easter dinner dishes
Odgovori: Hot Cross Bun; Simnel Cake; Chocolate Easter Egg; Cadbury Creme Egg; Cadbury Mini Eggs; Chocolate Bunny; Marshmallow Chick; Easter Nest; Yorkshire Curd Tart 🚀; Pace Egg Pie 🚀

### K1703_02 – Name a garden or allotment job done in spring
Granice: Jobs done in gardens, allotments, lawns or fields in spring (about March to May): sowing, planting, weeding, mowing, pruning, feeding; not harvesting, not autumn leaf clearing, not indoor housework
Odgovori: Sowing Seeds; Planting Potatoes; Weeding; Mowing the Lawn; Pruning Roses; Mulching; Planting Out Seedlings; Raking the Lawn; Feeding the Lawn; Turning the Compost; Liming the Soil; Dividing Perennials; Hardening Off; Planting Onion Sets; Cleaning the Greenhouse; Chitting Potatoes 🚀; Rolling the Lawn 🚀

### K1704_01 – Name a kind of business or institution that is closed on public holidays in the British Isles.
Granice: Kinds of businesses and institutions (e.g. banks, schools), not single named shops or places, not which holidays, not opening hours.
Odgovori: Bank; School; Post office; Library; Council office; Court; Supermarket; Stock exchange 🚀; Tax office; Recycling centre 🚀; Museum; Office

### K1705_01 – Name a New Year's resolution that people in Britain or Ireland commonly make.
Granice: Personal goals or promises for the coming year (health, money, habits, self-improvement); not New Year's Eve customs, food, drinks or rituals.
Odgovori: Lose weight; Exercise more; Eat healthier; Quit smoking; Drink less alcohol; Do Dry January; Save money; Pay off debt; Read more; Learn a language; Travel more; Spend less time on my phone; Sleep more; Drink more water; Cut down on sugar; Be kinder; Find a new job; Get organised; Volunteer more; Meditate more; Learn to cook; Keep a diary; Try a new hobby; Keep in touch with family and friends; Run a marathon; Stop biting your nails 🚀; Stop swearing 🚀

### K1706_01 – Name an item of clothing or accessory that people wear in cool or rainy weather in Britain or Ireland.
Granice: Only items worn on the body (or as headwear, gloves, socks, footwear); no umbrellas, no food, no weather gear that is only carried.
Sumnjivo: preklapanje 0.30
Odgovori: Raincoat; Jumper; Scarf; Gloves; Wellies; Woolly hat; Cardigan; Fleece; Hoodie; Parka; Anorak; Flat cap; Trench coat; Wool socks; Cagoule; Waxed jacket; Aran jumper; Tweed jacket; Balaclava; Gilet; Thermal vest; Duffle coat 🚀; Sou'wester 🚀

### K1801_01 – Name football clubs from Britain or Ireland known for playing in red shirts
Granice: Club teams from England, Scotland, Wales, Northern Ireland or the Republic of Ireland whose main home shirt is red (red-and-white stripes count); no national teams, no clubs in other colours
Sumnjivo: preklapanje 0.38
Odgovori: Liverpool; Manchester United; Arsenal; Nottingham Forest; Wrexham 🚀; Middlesbrough; Stoke City; Sheffield United; Shelbourne; Aberdeen; Derry City; Charlton Athletic; Southampton; Bristol City; Cork City; Bohemians 🚀

### K1801_02 – Name football clubs outside Britain and Ireland where famous players from Britain or Ireland played
Granice: Clubs in other countries (not England, Scotland, Wales, Northern Ireland or the Republic of Ireland) where a well-known player from these countries played for at least one season; loan spells count; national teams and other sports do not count
Odgovori: Real Madrid; Barcelona; Juventus; AC Milan; Paris Saint-Germain 🚀; LA Galaxy; Bayern Munich; Torino; Sampdoria; Fort Lauderdale Strikers; San Jose Earthquakes; Nagoya Grampus Eight 🚀

### K1802_01 – Name a football cup or league competition from the British Isles.
Granice: Named cup or league competition at club or national level in England, Scotland, Wales or Ireland; no single clubs, no European or world competitions.
Odgovori: FA Cup; Premier League; Scottish Cup; Carabao Cup; FA Community Shield; Scottish League Cup; EFL Championship; League One 🚀; League Two; Scottish Premiership; League of Ireland Premier Division; FAI Cup; Welsh Cup; Cymru Premier; EFL Trophy; FA Trophy; FA Vase; National League; Isthmian League; Northern Premier League; Scottish Championship; Scottish League One; Scottish League Two; Football League; Leinster Senior Cup; Setanta Cup; Anglo-Scottish Cup; Texaco Cup 🚀; Glasgow Cup

### K1803_01 – Name a physical feature or object you can see at a football stadium in the British Isles.
Granice: Things physically at the ground (structures, equipment, markings, fittings). Not people, food, songs, club names or stadium names.
Odgovori: Goalpost; Crossbar; Goal net; Corner flag; Halfway line; Penalty spot; Floodlights; Stand; Dugout; Turnstile; Scoreboard; Hoarding; Terrace; Executive box; Players' tunnel; Pitch cover 🚀; Munich clock 🚀

### K1804_01 – Name a striker who has scored at least one goal for the senior national team of England, Scotland, Wales, Northern Ireland or the Republic of Ireland.
Granice: Only players who played mainly as a striker or centre-forward; not wingers or midfielders; senior team only, not youth or B teams; at least one goal in an international match.
Odgovori: Harry Kane; Wayne Rooney; Gary Lineker; Alan Shearer; Kenny Dalglish; Michael Owen; Geoff Hurst; Jimmy Greaves; Denis Law; Ian Rush; Robbie Keane; Peter Crouch 🚀; Jamie Vardy 🚀; Ian Wright; John Toshack; David Healy; Niall Quinn; Tommy Lawton; Nat Lofthouse; Hughie Gallacher; Frank Stapleton

### K1804_02 – Name a country whose men's national team has played at least one match at a FIFA World Cup finals tournament.
Granice: Men's national teams only, not clubs and not women's teams; qualifying matches alone do not count; defunct teams such as West Germany or Yugoslavia count if they played at a finals.
Sumnjivo: preklapanje 0.40
Odgovori: Brazil; Germany; Italy; Argentina; France; England; Spain; Netherlands; Uruguay; Mexico; United States; Belgium; Portugal; Sweden; Croatia; Scotland; Wales; Northern Ireland; Republic of Ireland; Switzerland; Denmark; Japan; South Korea; Australia; Morocco; Nigeria; Cameroon; Ghana; Senegal; Colombia; Chile; Peru; Paraguay; Ecuador; Austria; Poland; Hungary; Czech Republic; Romania; Bulgaria; Greece; Norway; Russia; Turkey; Serbia; Iran; Saudi Arabia; Qatar; Costa Rica; Canada; Jamaica; Honduras; El Salvador; Trinidad and Tobago; Panama; Haiti; Cuba; Bolivia; Egypt; Tunisia; Algeria; Ivory Coast; South Africa; Togo; Zaire 🚀; China; North Korea 🚀; Iceland; Slovenia; Slovakia; Bosnia and Herzegovina; Soviet Union; Yugoslavia; Czechoslovakia; East Germany; Serbia and Montenegro; New Zealand

### K1805_01 – Name a football coach or manager who has led a club or national team in Great Britain or Ireland.
Granice: Real coaches or managers, past or present, of a club or national team in GB or Ireland, any nationality. Not players; not only assistant coaches.
Odgovori: Jürgen Klopp; Sir Alex Ferguson; Bill Shankly; Brian Clough; Sir Matt Busby; Sir Alf Ramsey; Jack Charlton; Giovanni Trapattoni 🚀; Kenny Dalglish; Arsène Wenger; José Mourinho; Pep Guardiola; Bob Paisley; Jock Stein; Don Revie; Terry Venables; Roy Hodgson; Gareth Southgate; Sven-Göran Eriksson; Graham Taylor; Berti Vogts 🚀; Martin O'Neill; Sir Bobby Robson; Harry Redknapp; Mick McCarthy; Brendan Rodgers; Roy Keane

### K1805_02 – Name a defender or midfielder who has played for a club in Great Britain or Ireland.
Granice: Real players who played as defender (incl. full-back) or midfielder for a club in GB or Ireland, any nationality. Not strikers, wingers or goalkeepers.
Odgovori: Steven Gerrard; John Terry; Bobby Moore; Frank Lampard; Paul Scholes; Roy Keane; Patrick Vieira; Paul Gascoigne; Gary Neville; Ashley Cole; Rio Ferdinand; Tony Adams; Virgil van Dijk; Kevin De Bruyne; Bryan Robson; Stuart Pearce; Graeme Souness; Alan Hansen; Yaya Touré; Michael Ballack 🚀; Claude Makélélé; Xabi Alonso; Sol Campbell; Thiago Silva; Cesc Fàbregas; Liam Brady; Denis Irwin; Steve Staunton; Dennis Wise; Paul McGrath 🚀

### K1806_01 – Name football skills and tricks: moves a player makes with the ball, such as feints, turns, flicks or special kicks.
Granice: Only moves and touches with the ball. Not passes or shots as plain actions, tactics, formations, rules or positions.
Odgovori: Nutmeg; Step-over; Rainbow flick; Cruyff turn; Marseille turn; Elastico; Bicycle kick; Panenka; Dummy; Drag back; Heel flick; Sombrero; Trivela; Maradona turn; Okocha turn; Scorpion kick; Keepy-uppy 🚀; Rabona 🚀

### K1901_01 – Name a city that has hosted the Olympic Games
Granice: Summer or winter Games; the city must have actually hosted them, not just bid or been planned.
Odgovori: Athens; Paris; London; Los Angeles; Tokyo; Beijing; Sydney; Rome; Berlin; Atlanta; Barcelona; Seoul; Moscow; Munich; Montreal; Mexico City; Rio de Janeiro; Vancouver; Sochi; PyeongChang; Salt Lake City; Turin; Innsbruck; Garmisch-Partenkirchen; St. Moritz; Lake Placid; Calgary; Lillehammer; Nagano; Sapporo; Helsinki; Stockholm; Amsterdam; Melbourne; Oslo; Chamonix 🚀; St. Louis 🚀; Antwerp; Grenoble; Sarajevo; Cortina d'Ampezzo; Albertville; Squaw Valley; Tokyo 1964
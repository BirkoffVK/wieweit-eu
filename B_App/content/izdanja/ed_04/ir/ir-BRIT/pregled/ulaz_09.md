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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2205_02 – Name a named wind or named storm from Great Britain or Ireland
Granice: Winds with a local or regional name, and storms given a name by the Met Office, Met Éireann or in common usage. Not generic storm types, hurricanes or unnamed storms.
Odgovori: Great Storm of 1987; Storm Eunice; Storm Ciara; Storm Desmond; Storm Ophelia; Storm Éowyn; Storm Arwen; Storm Dennis; Great Storm of 1703; Storm Babet; Storm Isha; Storm Imogen; Storm Doris; Storm Frank; Burns' Day Storm 🚀; Sou'wester; Helm wind 🚀

### K2206_01 – Name a flat (two-dimensional) geometric shape.
Granice: Only plane shapes with a flat or curved outline, as polygons or curved figures; no 3D solids, no lines or points, no letters or everyday objects that are not shapes.
Odgovori: Circle; Square; Triangle; Rectangle; Star; Ellipse; Rhombus; Parallelogram; Trapezium; Pentagon; Hexagon; Octagon; Heptagon; Decagon; Semicircle; Crescent 🚀; Kite 🚀; Cross; Sector; Annulus

### K2301_01 – Name a political party from Britain, Northern Ireland or Ireland, current or historical.
Granice: Any party that stood in elections or sat in a parliament of the UK or the Irish state (or their predecessors) counts. Not single politicians, not local or purely regional groups, not movements without elections.
Odgovori: Labour Party; Conservative Party; Liberal Democrats; Scottish National Party; Sinn Féin; Fianna Fáil; Fine Gael; Green Party; Reform UK; UK Independence Party; Plaid Cymru; Democratic Unionist Party; Irish Labour Party; Ulster Unionist Party; Social Democratic and Labour Party; Alliance Party of Northern Ireland; Liberal Party; Social Democratic Party; Whigs; British National Party; Green Party (Ireland); Progressive Democrats; Brexit Party; Irish Parliamentary Party; Communist Party of Great Britain; Cumann na nGaedheal; Social Democrats; People Before Profit; Monster Raving Loony Party 🚀; Clann na Poblachta 🚀

### K2303_01 – Name a kind of public office or service a citizen visits or contacts in the UK or Ireland.
Granice: Counts: offices or services run by the state, councils or state agencies that handle a person's own papers, registrations, benefits, taxes or waste. Does not count: banks, private firms, doctors, hospitals, schools, police stations, or the names of single ministries.
Odgovori: Post Office; Town Hall; Job Centre; Library; Registry Office; Passport Office; Citizens Advice Bureau; Tax office; Benefits office; Motor tax office; Driving test centre; Housing office; Civic amenity site 🚀; Dog pound 🚀; Electoral registration office; Planning office

### K2304_01 – Name a scientist or inventor known for a discovery or invention, who was born or worked in present-day Great Britain, Northern Ireland or the Republic of Ireland. Only people who have died count; living people do not.
Granice: 
Sumnjivo: preklapanje 0.31
Odgovori: Isaac Newton; Charles Darwin; Michael Faraday; James Watt; Alexander Fleming; Alan Turing; Isambard Kingdom Brunel; Edward Jenner; Stephen Hawking; Ernest Rutherford; Joseph Lister; Robert Boyle; Charles Babbage; James Clerk Maxwell; George Stephenson; Humphry Davy; John Dalton; Joseph Swan; Frank Whittle; Richard Trevithick; Thomas Newcomen; John Harrison; Henry Cavendish; Joseph Priestley; Edmond Halley; Robert Hooke; William Harvey; George Boole; William Rowan Hamilton; John Tyndall; Lord Kelvin; Paul Dirac; Francis Crick; Henry Bessemer; Richard Arkwright; John Boyd Dunlop; John Logie Baird; Peter Higgs; Percy Shaw 🚀; Christopher Cockerell 🚀; Ernest Walton; John Joly; George Johnstone Stoney; Oliver Heaviside; Robert Watson-Watt; Barnes Wallis

### K2305_01 – Name a hero or monster from ancient myths that is known across Britain and Ireland.
Granice: Characters or creatures from ancient Greek, Roman or Celtic myths and legends; not modern fiction, not saints, not gods.
Odgovori: Hercules; Achilles; Medusa; Minotaur; Pegasus; Cyclops; Odysseus; Perseus; Cerberus; Hydra; Sphinx; Jason; Theseus; Centaur; Cú Chulainn; Finn McCool; Oisín; Chimera; Harpy; Queen Medb; Balor 🚀; Polyphemus 🚀

### K2305_02 – Name an object that archaeologists have dug up in Britain or Ireland.
Granice: Man-made objects found in digs in Britain or Ireland, such as pottery, coins, tools or jewellery; not buildings, sites, bones or natural fossils.
Odgovori: Pottery; Coin; Arrowhead; Stone axe; Brooch; Glass bead; Torc; Quern; Bronze spearhead; Loom weight; Gold lunula; Bog butter 🚀; Vindolanda tablet 🚀

### K2306_01 – Name a toy, game or craze that children in Britain or Ireland loved after 1960
Granice: Toys, games or fads popular with children in Britain or Ireland since 1960; not video games, not TV shows or films themselves
Odgovori: Rubik's Cube; Hula hoop; Barbie; Sindy; Action Man; Spirograph; Scalextric; Subbuteo; Etch A Sketch; Tamagotchi; Pogs 🚀; Hungry Hippos 🚀; Fidget spinner; Loom bands; Cabbage Patch Kids; Transformers; Polly Pocket; Top Trumps; Pokémon cards; Furby; Space Hopper; Connect Four; Buckaroo; Operation; Yo-yo; Panini stickers; Beanie Babies; Trivial Pursuit

### K2306_02 – Name a device or technology that became common in homes in Britain or Ireland after 1945
Granice: Household devices and home technologies that became common in Britain or Ireland after 1945; not vehicles, not medicines, not toys
Sumnjivo: preklapanje 0.41
Odgovori: Washing machine; Television; Refrigerator; Microwave oven; Vacuum cleaner; Mobile phone; Freezer; Dishwasher; Tumble dryer; Electric kettle; Video recorder; Compact disc player; Home computer; Remote control; Central heating boiler; Hairdryer; Electric toothbrush; Electric shaver; Cordless telephone; Food processor; Robot vacuum cleaner; Smart speaker; Smoke alarm 🚀; Bread maker 🚀; Air fryer

### K2401_01 – Name a science-fiction or fantasy author
Granice: Counts: authors whose well-known books are science fiction or fantasy, from any country. Not counted: authors known only for other genres (e.g. horror, crime) unless they also wrote notable sci-fi or fantasy.
Odgovori: J.R.R. Tolkien; J.K. Rowling; George R.R. Martin; Terry Pratchett; H.G. Wells; Jules Verne; C.S. Lewis; Neil Gaiman; Douglas Adams; Isaac Asimov; Arthur C. Clarke; Ursula K. Le Guin; Philip K. Dick; Ray Bradbury; Mary Shelley; Frank Herbert; Ursula Le Guin; Philip Pullman; Diana Wynne Jones; Iain M. Banks; Lewis Carroll 🚀; Aldous Huxley; Kurt Vonnegut 🚀; Robert A. Heinlein; Anne McCaffrey; Brandon Sanderson; Mervyn Peake; Stanisław Lem; Terry Brooks; Susanna Clarke; Andy Weir

### K2401_02 – Name a famous poet
Granice: Counts: poets from any country and any period, who are known mainly or importantly as poets. Not counted: song lyricists, novelists or playwrights known only for prose or drama (Shakespeare counts because of his sonnets).
Odgovori: William Shakespeare; Robert Burns; Dylan Thomas; W.B. Yeats; Seamus Heaney; T.S. Eliot; Edgar Allan Poe; Homer; Dante Alighieri; Geoffrey Chaucer; John Milton; John Donne; William Wordsworth; Lord Byron; John Keats; Samuel Taylor Coleridge; Alfred Tennyson; Walt Whitman; Emily Dickinson; Robert Frost; Wilfred Owen; Philip Larkin; Sylvia Plath; Ted Hughes; Pablo Neruda; Federico García Lorca; Johann Wolfgang von Goethe; Rumi; Virgil; Carol Ann Duffy; Allen Ginsberg; Omar Khayyam; Arthur Rimbaud; Friedrich Schiller; Heinrich Heine; Rainer Maria Rilke; Percy Bysshe Shelley; Charles Baudelaire; Robert Browning; Matsuo Bashō; Li Bai; Sappho; Ovid; Maya Angelou; Kahlil Gibran; Edward Lear; Ogden Nash 🚀; Robert Service 🚀

### K2402_01 – Name a newspaper or magazine published in Great Britain or Ireland
Granice: Titles of national or widely read news and magazine publications from Great Britain or Ireland; not websites, broadcasters, local free sheets or single issues
Odgovori: The Times; The Guardian; The Daily Telegraph; The Sun; Daily Mail; Daily Mirror; Financial Times; The Economist; The Independent; The Observer; Daily Express; The Scotsman; The Herald; Daily Record; Irish Times; Irish Independent; Irish Examiner; Belfast Telegraph; Evening Standard; Metro; Sunday Times; Daily Star; The i; Radio Times; Private Eye; The Spectator; New Statesman; Hello!; Vogue; Cosmopolitan; Good Housekeeping; Country Life; Tatler; The Big Issue; NME; Kerrang!; Smash Hits; The Beano; Viz 🚀; Punch 🚀

### K2402_02 – Name a regional dialect or minority language spoken in Great Britain or Ireland
Granice: Named local speech varieties (dialects) and indigenous minority languages of Great Britain or Ireland; not standard English, not accents only heard abroad, not immigrant languages such as Polish or Urdu
Odgovori: Welsh; Scottish Gaelic; Irish; Scots; Cornish; Manx; Ulster Scots; Cockney; Scouse; Geordie; Glaswegian; Mancunian; Brummie; Black Country dialect; Yorkshire dialect; Lancashire dialect; Cumbrian; Doric; Shetlandic; Orcadian; Hiberno-English; Norn 🚀; Shelta 🚀

### K2403_01 – Name a type of book or printed publication.
Granice: Kinds of printed works (formats or genres), not specific titles or authors. Not newspapers or magazines' single issues; a general kind such as "atlas" or "cookbook" counts.
Odgovori: Atlas; Cookbook; Encyclopedia; Comic; Dictionary; Novel; Newspaper; Magazine; Diary; Guidebook; Biography; Autobiography; Anthology; Almanac; Timetable; Annual; Telephone directory; Atlas of maps; Textbook; Workbook; Phrasebook; Handbook; Hymnal; Graphic novel; Picture book; Pop-up book 🚀; Chapbook 🚀; Poetry collection; Short story collection; Puzzle book; Colouring book; Sticker album; Catalogue; Brochure; Journal; Primer; Bestiary

### K2403_02 – Name a book that was turned into a cinema film.
Granice: Title of a book (novel, memoir, children's book or non-fiction) that has a cinema film adaptation. Not TV series, not plays, not films without a book source; give the book's title, not the film's title if it differs.
Odgovori: Harry Potter and the Philosopher's Stone; The Lord of the Rings; Pride and Prejudice; Jane Eyre; Wuthering Heights; Great Expectations; Oliver Twist; A Christmas Carol; Treasure Island; Frankenstein; Dracula; The Great Gatsby; To Kill a Mockingbird; Gone with the Wind; Little Women; The Wizard of Oz; The Hobbit; Life of Pi; Trainspotting; Brooklyn; The Commitments 🚀; Angela's Ashes; The Remains of the Day; Never Let Me Go; Atonement; The Shining; Misery; Carrie; Jaws; The Godfather; Rebecca; Room; Watership Down 🚀; Black Beauty; The Railway Children; Goodbye, Mr Chips; Mary Poppins; Paddington; Fantastic Mr Fox; Charlie and the Chocolate Factory; The BFG; Me Before You; Sense and Sensibility; Emma; Howards End; Far from the Madding Crowd; Tess of the d'Urbervilles; The Secret Garden; Peter Pan; Alice's Adventures in Wonderland; The Thirty-Nine Steps

### K2404_01 – Name an emoji or emoticon.
Granice: Names of well-known emoji or emoticons (the common name of the picture or face, e.g. "smiley"); not the symbols or text codes themselves
Odgovori: Smiley face; Winking face; Frowning face; Heart; Thumbs up; Thumbs down; Face with tears of joy; Grinning face; Kissing face; Smiling face with sunglasses; Thinking face; Rolling eyes; Angry face; Crying face; Surprised face; Tongue-out face; Smiling face with heart-eyes; Party popper; Fire; Skull; Pile of poo 🚀; Shrug 🚀; Clapping hands; Waving hand; OK hand; Eyes; Face with medical mask; Robot; Ghost; Unicorn; Peace sign; Pizza

### K2404_02 – Name a key or symbol on a keyboard.
Granice: Keys, signs and symbols printed on a standard keyboard in the British Isles (letters and digits excluded); not keyboard layouts or brands
Odgovori: Enter; Shift; Control; Alt; Tab; Escape; Backspace; Delete; Caps Lock; Space bar; Insert; Home; End; Page Up; Page Down; Function keys; Fn key 🚀; Num Lock; Print Screen; Scroll Lock 🚀; Windows key; Command key; Option key; Arrow keys; Question mark; Exclamation mark; Full stop; Comma; Colon; Semicolon; Apostrophe; Quotation mark; Hyphen; Underscore; Slash; Backslash; Plus sign; Equals sign; Asterisk; Ampersand; At sign; Hash; Dollar sign; Percent sign; Caret; Tilde; Pipe; Parentheses; Square brackets; Curly braces; Less-than sign; Greater-than sign; Pound sign; Euro sign

### K2405_01 – Name a food or drink whose name is used almost unchanged in English and in most other European languages.
Granice: Only the food or drink itself counts, not a dish description or a brand. The name must be used in the same or nearly the same form in English and in most other European languages.
Odgovori: Pizza; Pasta; Spaghetti; Espresso; Cappuccino; Croissant; Salami; Risotto; Tiramisu; Latte; Yoghurt; Kebab; Ketchup; Vodka; Sauerkraut 🚀; Kefir 🚀

### K2406_01 – Name a superstition or lucky charm from Britain or Ireland.
Granice: Beliefs or objects linked to luck or bad luck that are widely known in Great Britain or Ireland. Not general sayings or proverbs.
Odgovori: Four-leaf clover; Horseshoe; Black cat; Breaking a mirror; Walking under a ladder; Touch wood; Rabbit's foot; Number 13; Friday the 13th; Crossing fingers; Magpie rhyme; Spilling salt; Shamrock; White heather; St Brigid's cross; Wishbone; Opening an umbrella indoors; Lucky penny (heads up); Peacock feathers 🚀; Saying "Macbeth" in a theatre 🚀; Rowan tree; Hag stone; Itchy palm

### K2406_02 – Name a god, goddess or hero from myths or legends known in Britain or Ireland.
Granice: Mythological or legendary gods and heroes from any culture (Greek, Norse, Celtic, Egyptian, Arthurian and others) who are known in Great Britain or Ireland. Not real historical people, not places and not monsters.
Sumnjivo: preklapanje 0.36
Odgovori: Zeus; Thor; Odin; Hercules; Arthur; Merlin; Loki; Finn McCool; Poseidon; Athena; Apollo; Achilles; Aphrodite; Cú Chulainn; Odysseus; Perseus; Brigid; Freyja; Balder; Hermes; Hades; Ares; Jason; Oisín; Beowulf; Ra; Frigg; Morrígan; Lugh; Dagda 🚀; Tyr 🚀; Anubis; Isis; Osiris; Medb; Diarmuid; Gilgamesh; Sigurd; Hephaestus
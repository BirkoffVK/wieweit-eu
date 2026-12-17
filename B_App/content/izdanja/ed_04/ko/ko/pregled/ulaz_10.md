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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_10.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2204_01 – Name a famous inventor or discoverer.
Granice: Only real people who invented or discovered something; not the inventions themselves, not companies or fictional inventors.
Odgovori: Thomas Edison; Alexander Graham Bell; Nikola Tesla; Johannes Gutenberg; Benjamin Franklin; Wright brothers; Isaac Newton; Guglielmo Marconi; Marie Curie; Alfred Nobel; Alessandro Volta; James Watt; Samuel Morse; Louis Braille; Rudolf Diesel; Carl Benz; Gottlieb Daimler; Otto Lilienthal; Alexander Fleming; Edward Jenner; Louis Pasteur; Michael Faraday; Wilhelm Conrad Röntgen; Ada Lovelace; Charles Babbage; Eli Whitney; Elisha Otis; Samuel Colt; Charles Goodyear; Isaac Singer; Joseph Swan; Philo Farnsworth; John Logie Baird; Frank Whittle; Konrad Zuse; Tim Berners-Lee; Robert Fulton; Richard Trevithick; George Stephenson; Karl Drais; Christopher Latham Sholes; Margaret Knight 🚀; Hedy Lamarr 🚀; Garrett Morgan; Ottmar Mergenthaler; Edwin Land; Heinrich Hertz; Hans Geiger; Paul Nipkow; Ignacy Łukasiewicz; Mary Anderson

### K2205_01 – Name a piece of clothing or equipment that protects people from bad weather.
Granice: Only items people wear, carry or use to shield themselves or their property from rain, snow, wind, cold or flooding. Not the weather itself, not vehicles, not buildings, not sun protection.
Odgovori: Umbrella; Raincoat; Rain boots; Scarf; Gloves; Mittens; Woolly hat; Winter coat; Parka; Snow boots; Anorak; Windbreaker; Poncho; Snow shovel; Ear muffs; Balaclava; Thermal underwear; Galoshes; Hot water bottle 🚀; Snow chains; Sandbag; Storm shutters; Sou'wester 🚀

### K2206_01 – Name a geometric shape
Granice: Only flat (2D) or solid (3D) geometric shapes; not objects, letters, or real-world things shaped like them
Odgovori: Circle; Square; Triangle; Rectangle; Pentagon; Hexagon; Heptagon; Octagon; Nonagon; Decagon; Rhombus; Parallelogram; Trapezium; Kite; Ellipse; Semicircle; Star; Reuleaux triangle 🚀; Cube; Cuboid; Sphere; Cylinder; Cone; Pyramid; Tetrahedron; Prism; Octahedron; Dodecahedron; Icosahedron; Torus 🚀

### K2206_02 – Name a term from school maths
Granice: Only terms taught in school mathematics lessons; not university-level terms, names of people, or calculator buttons
Odgovori: Fraction; Decimal; Percentage; Ratio; Proportion; Equation; Inequality; Variable; Integer; Prime number; Factor; Multiple; Numerator; Denominator; Exponent; Square root; Mean; Median; Mode; Range; Probability; Pie chart; Bar chart; Histogram; Pythagoras' theorem; Sine; Cosine; Tangent; Hypotenuse; Angle; Perimeter; Area; Volume; Radius; Diameter; Circumference; Coordinate; Axis; Function; Graph; Sequence; Polynomial; Quadratic equation; Algebra; Geometry; Trigonometry; Sum; Product; Quotient; Remainder; Rounding; Place value; Number line; Parallel lines; Perpendicular; Symmetry; Venn diagram 🚀; Fibonacci sequence 🚀

### K2301_01 – Name a president or prime minister from Europe or the Americas
Granice: Any person who is or was the elected or appointed head of state or head of government (president, prime minister, chancellor, premier) of a European or American country, past or present; kings, queens, ministers and vice-presidents do not count, and only the person's name counts
Odgovori: Winston Churchill; Margaret Thatcher; Donald Trump; Barack Obama; Abraham Lincoln; George Washington; John F. Kennedy; Franklin D. Roosevelt; Ronald Reagan; George W. Bush; Bill Clinton; Joe Biden; Richard Nixon; Theodore Roosevelt; Thomas Jefferson; Harry S. Truman; Dwight D. Eisenhower; Jimmy Carter; Vladimir Putin; Mikhail Gorbachev; Joseph Stalin; Vladimir Lenin; Nikita Khrushchev; Volodymyr Zelensky; Charles de Gaulle; Emmanuel Macron; Jacques Chirac; Nicolas Sarkozy; François Mitterrand; Angela Merkel; Helmut Kohl; Willy Brandt; Konrad Adenauer; Gerhard Schröder; Olaf Scholz; Otto von Bismarck; Tony Blair; Boris Johnson; Gordon Brown; Theresa May; Rishi Sunak; Keir Starmer; Neville Chamberlain; Clement Attlee; Silvio Berlusconi 🚀; Giorgia Meloni; Mario Draghi; Pedro Sánchez; Viktor Orbán; Václav Havel 🚀; Lech Wałęsa; Josip Broz Tito; Justin Trudeau; Pierre Trudeau; Fidel Castro; Simón Bolívar; Juan Perón; Salvador Allende; Augusto Pinochet; Hugo Chávez; Nicolás Maduro; Lula da Silva; Jair Bolsonaro; Getúlio Vargas; Benito Juárez; Claudia Sheinbaum; Andrés Manuel López Obrador; Gustavo Petro

### K2302_01 – Name a thing typical of the 1980s.
Granice: An object, song, album, fashion item, TV show, film, video game or event strongly linked to the years 1980 to 1989. The decade itself does not count.
Odgovori: Walkman; Rubik's Cube; Commodore 64; Game Boy; Nintendo Entertainment System; Pac-Man; Donkey Kong; Tetris; Cabbage Patch Kids; Thriller; Like a Virgin; Take On Me; Girls Just Want to Have Fun; Purple Rain; Ghostbusters; Back to the Future; The Breakfast Club; Dallas; Miami Vice; Knight Rider; Dynasty; The Cosby Show; Live Aid; Chernobyl disaster; Fall of the Berlin Wall; Challenger disaster; MTV; Mullet; Leg warmers; Shoulder pads; Acid wash jeans; Scrunchie; Ghetto blaster; Swatch watch; Breakdance; Moonwalk; Trivial Pursuit; He-Man; Teenage Mutant Ninja Turtles; Care Bears; Sinclair C5 🚀; New Coke 🚀

### K2303_01 – Name a political office or job title held by a politician or government official.
Granice: Any title of an elected or appointed role in national, regional or local government or politics; not a government department or office, not an international organisation, not a person's name.
Odgovori: President; Prime Minister; Minister; Mayor; Ambassador; Senator; Member of Parliament; Governor; Chancellor; Councillor; Speaker; Premier; Deputy Prime Minister; Attorney General; Secretary of State; Sheriff; Governor-General; Lieutenant Governor; Chief Minister; Alderman; Lord Mayor; Ombudsman; Party Whip; Reeve 🚀; Dogcatcher 🚀

### K2305_01 – Name an ancient people or tribe
Granice: Named peoples or tribes of ancient times in Europe or the Americas; not cities or sites, not modern nations
Odgovori: Celts; Romans; Ancient Greeks; Etruscans; Goths; Vandals; Huns; Maya; Aztecs; Incas; Olmecs; Picts; Scythians; Thracians; Dacians; Iberians; Franks; Saxons; Toltecs; Zapotecs; Taino; Mound Builders; Ancestral Puebloans; Illyrians; Lombards; Mixtecs; Arawaks; Caribs; Tupi; Guarani; Muisca; Moche; Hohokam; Calusa 🚀; Tarascans 🚀

### K2306_01 – Name a technology that became common in everyday life after 1945
Granice: Named technologies, inventions or devices that spread widely after the Second World War; not general fields like "science" and not single companies or brands.
Odgovori: Television; Microwave oven; Personal computer; Internet; Mobile phone; Barcode; Oral contraceptive pill; Compact disc; Credit card; Jet airliner; Transistor radio; Hard disk drive; Microprocessor; Electric dishwasher; Fax machine; Digital camera; Walkman; Video cassette recorder; Global Positioning System; Magnetic resonance imaging; Pacemaker; Lithium-ion battery; Laser printer; Communications satellite; Hovercraft 🚀; Velcro 🚀

### K2306_02 – Name a space mission, spacecraft or astronaut
Granice: Named crewed or robotic space missions, spacecraft, satellites, space stations, telescopes, probes, or astronauts and cosmonauts; not countries, space agencies or companies.
Sumnjivo: preklapanje 0.37
Odgovori: Apollo 11; Sputnik; Yuri Gagarin; Neil Armstrong; Hubble Space Telescope; International Space Station; Space Shuttle; Apollo 13; Voyager 1; Voyager 2; Mir; Soyuz; Skylab; Vostok 1; Valentina Tereshkova; Buzz Aldrin; Gemini program; Mercury program; John Glenn; Curiosity; Challenger; Columbia; Sally Ride; Alexei Leonov; Chris Hadfield; Tim Peake; Helen Sharman; Samantha Cristoforetti; Yang Liwei; Kalpana Chawla; Opportunity; Juno; Cassini; Pioneer 10; Huygens 🚀; Beagle 2 🚀

### K2401_01 – Name a famous poet.
Granice: Any real poet from any country or period who is known mainly for writing poems; not song lyricists, novelists or playwrights known mainly for other work.
Odgovori: William Shakespeare; Homer; Pablo Neruda; Edgar Allan Poe; Dante Alighieri; Rumi; Omar Khayyam; Li Bai; Matsuo Bashō; Johann Wolfgang von Goethe; Alexander Pushkin; Federico García Lorca; Walt Whitman; Emily Dickinson; Robert Frost; T. S. Eliot; Maya Angelou; Langston Hughes; Sylvia Plath; Kahlil Gibran; Charles Baudelaire; Arthur Rimbaud; Ovid; Virgil; Sappho; Hafez; Rabindranath Tagore; Lord Byron; John Keats; William Wordsworth; Robert Burns; Dylan Thomas; W. B. Yeats; Alfred, Lord Tennyson; Victor Hugo; Jorge Luis Borges; Petrarch; Horace; Ferdowsi; Kabir; Mirza Ghalib; Percy Bysshe Shelley; Samuel Taylor Coleridge; Geoffrey Chaucer; John Milton; Heinrich Heine; Friedrich Schiller; Rainer Maria Rilke; Anna Akhmatova; Gabriela Mistral; Octavio Paz; Henry Wadsworth Longfellow; Ezra Pound; Allen Ginsberg; Paul Verlaine; Guillaume Apollinaire; Fernando Pessoa; Rubén Darío; José Martí; Charles Bukowski; E. E. Cummings; Wilfred Owen; Robert Browning; Wisława Szymborska; Mahmoud Darwish; Shel Silverstein; Lermontov; Du Fu; Derek Walcott 🚀; Edward Lear 🚀; Joseph Brodsky; Czesław Miłosz; Tomas Tranströmer; Paul Celan; Friedrich Hölderlin; Tao Yuanming; Wang Wei; Li Qingzhao; Sor Juana Inés de la Cruz; Luís de Camões; Antonio Machado; Miguel Hernández; Nizar Qabbani; Taras Shevchenko; Adam Mickiewicz; Giacomo Leopardi; Gerard Manley Hopkins; Philip Larkin; Ted Hughes; Edna St. Vincent Millay; Carl Sandburg; Wallace Stevens; William Carlos Williams; Hesiod; Nazım Hikmet

### K2402_02 – Name a writing system or alphabet used somewhere in the world
Granice: Any script or alphabet used to write a language, not a single font, not a single language and not a spelling rule
Odgovori: Latin alphabet; Cyrillic alphabet; Greek alphabet; Arabic script; Hebrew alphabet; Chinese characters; Hangul; Braille; Devanagari; Thai script; Hiragana; Katakana; Hieroglyphs; Cuneiform 🚀; Ogham 🚀; Runic alphabet; Armenian alphabet; Georgian alphabet; Ethiopic script; Tamil script; Bengali script; Gurmukhi; Mongolian script; Coptic alphabet; Cherokee syllabary; Canadian Aboriginal syllabics; Maya script; Bopomofo; N'Ko

### K2403_01 – Name a famous novel.
Granice: Any well-known novel from any country or language. Not a book series or one volume of a series, not a short story, novella, poem, play or comic.
Odgovori: Don Quixote; Pride and Prejudice; War and Peace; Crime and Punishment; One Hundred Years of Solitude; Anna Karenina; Madame Bovary; Les Misérables; The Great Gatsby; To Kill a Mockingbird; Nineteen Eighty-Four; Moby-Dick; Frankenstein; Dracula; The Count of Monte Cristo; Robinson Crusoe; Gulliver's Travels; Around the World in Eighty Days; Gone with the Wind; Brave New World; Fahrenheit 451; Lord of the Flies; Little Women; Wuthering Heights; Jane Eyre; The Catcher in the Rye; Ulysses; The Brothers Karamazov; Things Fall Apart; Lolita; The Stranger; Love in the Time of Cholera; The Master and Margarita; The Hunchback of Notre-Dame; The Picture of Dorian Gray; The Handmaid's Tale; The Name of the Rose; Rebecca; The Grapes of Wrath; Doctor Zhivago; The Trial; Midnight's Children; Beloved; Tristram Shandy 🚀; Season of Migration to the North 🚀; Dream of the Red Chamber; Journey to the West; The Tale of Genji

### K2404_01 – Name a punctuation mark or typographic symbol.
Granice: Any sign used in written text, such as a mark in a sentence or a symbol on a keyboard; not words, letters or numbers.
Odgovori: Full stop; Comma; Question mark; Exclamation mark; Apostrophe; Colon; Semicolon; Hyphen; Dash; Quotation mark; Parenthesis; Square bracket; Curly bracket; Ellipsis; Slash; Backslash; Ampersand; At sign; Hash; Asterisk; Percent sign; Underscore; Tilde; Caret; Vertical bar; Bullet; Copyright symbol; Section sign; Guillemets; Acute accent; Cedilla; Dagger; Pilcrow 🚀; Interrobang 🚀

### K2405_01 – Name an indigenous language of the Americas.
Granice: A language originally spoken by Native peoples of North, Central or South America before European colonisation, including the Inuit languages of the Arctic; not colonial languages such as Spanish, English or Portuguese, and not creoles or pidgins.
Odgovori: Quechua; Guarani; Maya; Cherokee; Navajo; Nahuatl; Aymara; Inuktitut; Cree; Lakota; Ojibwe; Mapudungun; Hopi; Kalaallisut 🚀; Dakota; Mohawk; Choctaw; Comanche; Apache; Blackfoot; Tlingit; Haida; Zapotec; Mixtec; Otomi; Tzotzil; Tzeltal; K'iche'; Kaqchikel; Q'eqchi'; Garifuna; Wayuu; Miskito; Bribri; Shuar; Tupi; Nheengatu 🚀; Yanomami; Rarámuri; Purépecha; Wixárika; Totonac; Lenape; Yupik; Inupiaq; Taíno; Kuna

### K2406_01 – Name a mythological creature from any culture's myths, legends or folklore
Granice: A creature, monster or spirit from myth, legend or folklore (real animals and people do not count); not a god, hero or character from one book or film
Odgovori: Dragon; Unicorn; Phoenix; Mermaid; Fairy; Elf; Vampire; Werewolf; Zombie; Griffin; Centaur; Minotaur; Cyclops; Sphinx; Medusa; Siren; Kraken; Yeti; Bigfoot; Troll; Goblin; Leprechaun; Djinn; Pegasus; Hydra; Loch Ness Monster; Ogre; Golem; Chimera; Cerberus; Basilisk; Banshee; Satyr; Gnome; Oni; Naga; Manticore; Harpy; Kitsune; Kappa 🚀; Selkie; Wendigo; Thunderbird; Roc; Garuda; Tengu; Bunyip; Wyvern; Jackalope 🚀; Simurgh; Tikbalang; Rusalka; Domovoi; Lamia

### K2406_02 – Name a god or goddess from an ancient mythology (Greek, Roman, Norse, Egyptian or other ancient myths)
Granice: A deity worshipped in an ancient or traditional mythology; not a monster, hero, mortal or god of a modern religion
Odgovori: Zeus; Hera; Poseidon; Athena; Apollo; Aphrodite; Ares; Hermes; Hades; Demeter; Dionysus; Hephaestus; Hestia; Persephone; Artemis; Eros; Pan; Gaia; Helios; Selene; Hecate; Nemesis; Jupiter; Juno; Neptune; Minerva; Mars; Venus; Mercury; Vulcan; Diana; Ceres; Bacchus; Pluto; Cupid; Vesta; Janus 🚀; Odin; Thor; Loki; Freya; Frigg; Baldur; Tyr; Freyr; Heimdall; Njord; Idun; Bragi; Hel 🚀; Sif; Ra; Osiris; Isis; Horus; Set; Anubis; Thoth; Ptah; Amun; Hathor; Bastet; Sekhmet; Ma'at; Nut; Geb; Shu; Aten; Sobek; Khnum; Nephthys; Enlil; Enki; Marduk; Inanna; Ishtar; Tiamat; Anu; Nergal; Utu; Ereshkigal; Shiva; Vishnu; Brahma; Ganesha; Lakshmi; Durga; Kali; Krishna; Saraswati; Indra; Agni; Surya; Amaterasu; Susanoo; Izanagi; Izanami; Raijin; Inari; Quetzalcoatl; Tlaloc; Huitzilopochtli; Tezcatlipoca; Xochiquetzal; Mictlantecuhtli; Itzamna; Chaac; Inti; Viracocha; Pachamama; Dagda; Lugh; Brigid; Morrigan; Perun; Veles; Svarog; Perkūnas; Ukko
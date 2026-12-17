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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1204_01 – Name a pattern found on fabric.
Granice: Named or described textile patterns printed or woven on fabric; not fabric types, colours or sewing items.
Odgovori: Stripes; Polka dots; Checks; Plaid; Tartan; Gingham; Paisley; Floral; Houndstooth; Argyle; Herringbone; Chevron; Zigzag; Camouflage; Leopard print; Zebra print; Pinstripe; Damask; Ikat; Batik; Toile de Jouy; Fair Isle; Dazzle camouflage 🚀; Harlequin diamonds 🚀

### K1205_01 – Name a clothing brand for everyday wear.
Granice: Clothing brands sold to everyday shoppers in shops or online. Not luxury labels, not sportswear brands, not shoe or jewellery brands.
Odgovori: Zara; H&M; Uniqlo; Primark; Mango; C&A; Marks & Spencer; Gap; Levi's; Tommy Hilfiger; Calvin Klein; Benetton; Next; Pull&Bear; Bershka; Massimo Dutti; Old Navy; Wrangler; Lee; Esprit; Hollister; Abercrombie & Fitch; American Eagle; Forever 21; Jack & Jones; Desigual; Guess; Diesel; Superdry; Gant; Hanes; Carhartt; Brooks Brothers; Stradivarius 🚀; Lindex; Only; Vero Moda; Mexx; Kiabi; Promod; Bonprix; New Yorker 🚀; Oysho; Replay; Sisley; Springfield; Banana Republic; J.Crew; Urban Outfitters; Fruit of the Loom; Roots; Aritzia

### K1206_01 – Name a piece of clothing worn at a formal occasion, such as a wedding, ceremony or formal event.
Granice: Clothing worn at weddings, ceremonies and formal events; not everyday clothes, not workwear, not jewellery or bags.
Odgovori: Tuxedo; Wedding dress; Suit; Bow tie; Evening gown; Veil; Top hat; Tailcoat; Waistcoat; Dress shirt; Cocktail dress; Gloves; Kilt; Cheongsam; Hanbok; Kimono; Mortarboard 🚀; Morning coat; Cummerbund; Cravat; Frock coat; Sherwani; Ao dai; Barong Tagalog 🚀; Patent leather shoes; Opera cape

### K1301_01 – Name a TV series about crime, police work or investigations
Granice: TV series only; not films, books or single detective characters
Odgovori: The Wire 🚀; 5 🚀; Breaking Bad; The Sopranos; Law & Order; CSI: Crime Scene Investigation; Peaky Blinders; 4; Better Call Saul; True Detective; Twin Peaks; Dexter; Fargo; Mindhunter; Criminal Minds; Miami Vice; Money Heist; Line of Duty; Narcos; Hannibal; Broadchurch; 3; Mare of Easttown; The Killing; The Bridge; Hill Street Blues; NYPD Blue; The Shield; Midsomer Murders; Gomorra; Tatort; Spiral; 2; Hinterland; Kommissar Rex

### K1301_02 – Name a famous villain from a film or TV series
Granice: fictional bad guys from films or TV series only; not real criminals or dictators
Odgovori: Darth Vader 🚀; 5 🚀; Hannibal Lecter; The Joker; Freddy Krueger; Captain Hook; Voldemort; 4; Thanos; Norman Bates; Cruella de Vil; Wicked Witch of the West; Agent Smith; Scar; Ursula; Jaws; Gordon Gekko; Blofeld; Jason Voorhees; Michael Myers; Pennywise; Maleficent; Evil Queen; Jafar; Loki; Lex Luthor; Anton Chigurh; 3; Hans Gruber; Hans Landa; Lord Farquaad; Nurse Ratched; Cersei Lannister; Magneto; Dolores Umbridge; Darth Maul; Biff Tannen; 2; Regina George

### K1302_01 – Name an animated TV series made for children
Granice: Animated TV series (cartoon, CGI or stop-motion) made mainly for young children. Not animated films, not live-action or puppet shows, not series aimed at adults.
Odgovori: SpongeBob SquarePants; Peppa Pig; PAW Patrol; Dora the Explorer; Scooby-Doo; Tom and Jerry; Bob the Builder; Shaun the Sheep; Fireman Sam; Postman Pat; Arthur; Clifford the Big Red Dog; Mickey Mouse Clubhouse; The Powerpuff Girls; Ben 10; Phineas and Ferb; Animaniacs; Rugrats; Thomas & Friends; Caillou; Pocoyo; Miraculous: Tales of Ladybug & Cat Noir; Totally Spies; Johnny Test; Pingu 🚀; The Magic Roundabout 🚀

### K1303_01 – Name a British TV sitcom with recurring characters in everyday settings
Granice: Only British-made or UK-broadcast comedy series with recurring characters; not films, sketch shows, cartoons or foreign sitcoms
Odgovori: Only Fools and Horses; Fawlty Towers; Blackadder; The Office; Dad's Army; Porridge; Father Ted; Red Dwarf; Keeping Up Appearances; Gavin & Stacey; The Good Life; Open All Hours; One Foot in the Grave; Men Behaving Badly; Absolutely Fabulous; The Vicar of Dibley; Peep Show; The Inbetweeners; Still Game; The Royle Family; Ghosts; Derry Girls; Hi-de-Hi!; Are You Being Served? 🚀; Allo 'Allo! 🚀; Black Books; Spaced; Steptoe and Son

### K1303_02 – Name a British TV show where people compete in a talent, singing, cooking, dancing or survival contest
Granice: Only shows that are British-made or broadcast in the UK as a competition with contestants; not films, not quiz shows with questions, not foreign formats without UK broadcast
Odgovori: Britain's Got Talent; The X Factor; Strictly Come Dancing; The Great British Bake Off; Big Brother; I'm a Celebrity... Get Me Out of Here!; Love Island; The Apprentice; Dragons' Den; MasterChef; Dancing on Ice; Gladiators; Come Dine with Me; Pop Idol; Popstars; Stars in Their Eyes; The Voice UK; Hell's Kitchen; Taskmaster; The Great Pottery Throw Down; Robot Wars 🚀; Golden Balls 🚀; Ready Steady Cook; The Great British Sewing Bee

### K1304_01 – Name a famous film franchise.
Granice: A film series of at least three films that share characters, a world or a story, including superhero and fantasy series. Single films, TV series and individual sequels do not count; only the franchise name counts.
Odgovori: Star Wars; Harry Potter; The Lord of the Rings; James Bond; Marvel Cinematic Universe; Jurassic Park; Back to the Future; Toy Story; Batman; Spider-Man; Star Trek; Fast & Furious; Mission: Impossible; Indiana Jones; Pirates of the Caribbean; The Hunger Games; Shrek; Die Hard; Rocky; Terminator; Superman; X-Men; Transformers; Godzilla; The Matrix; Home Alone; Twilight; Ocean's; Alien; Predator; Planet of the Apes; Mad Max; The Pink Panther; Chronicles of Narnia; Fantastic Beasts; Deadpool; John Wick; Taken; Resident Evil; Halloween; Friday the 13th; A Nightmare on Elm Street; Saw; Scream; Men in Black; Lethal Weapon; Austin Powers; Ice Age; Despicable Me; Kung Fu Panda; How to Train Your Dragon; Paddington; Rambo; The Bourne series; Cars; Bridget Jones; Police Academy; Asterix; Divergent; Night at the Museum; Carry On 🚀; Sharknado 🚀

### K1304_02 – Name a famous film studio or production company.
Granice: Only companies that make or distribute films (studios, production companies, distributors). Cinema chains, TV-only channels and streaming platforms do not count; studio buildings without film production do not count.
Odgovori: Warner Bros.; Universal Pictures; Paramount Pictures; Walt Disney Pictures; Sony Pictures; 20th Century Studios; Pixar; DreamWorks Pictures; Metro-Goldwyn-Mayer; Lucasfilm; Studio Ghibli; Lionsgate; A24; Miramax; New Line Cinema; Columbia Pictures; Touchstone Pictures; Amblin Entertainment; Legendary Pictures; Blumhouse Productions; Focus Features; Fox Searchlight; United Artists; RKO Pictures; Toho; Working Title Films; Hammer Films; Ealing Studios; Studio Babelsberg; Gaumont 🚀; Pathé; Constantin Film; Svensk Filmindustri; Nordisk Film; Mosfilm; Lenfilm; Estudios Churubusco; Orion Pictures; RKO; Republic Pictures; Imagine Entertainment; Summit Entertainment; Film4; National Film Board of Canada 🚀

### K1305_01 – Name a famous male film actor – any real actor who has starred in films from any country, living or dead; not a film character, and not someone known only as a director
Granice: 
Odgovori: Tom Hanks; Marlon Brando; Robert De Niro; Al Pacino; Jack Nicholson; Humphrey Bogart; Cary Grant; Charlie Chaplin; Clint Eastwood; Denzel Washington; Leonardo DiCaprio; Brad Pitt; Johnny Depp; Morgan Freeman; Sean Connery; Daniel Day-Lewis; Anthony Hopkins; Gene Kelly; Fred Astaire; Harrison Ford; Arnold Schwarzenegger; Arnold Schwarzenegger; Sylvester Stallone; Keanu Reeves; Will Smith; Tom Cruise; Dustin Hoffman; Paul Newman; James Stewart; Jimmy Stewart; Gary Cooper; John Wayne; Toshiro Mifune; Toshirō Mifune; Marcello Mastroianni; Gérard Depardieu; Gerard Depardieu; Jean-Paul Belmondo; Alain Delon; Max von Sydow; Mads Mikkelsen; Bruce Lee; Jackie Chan; Chan Kong-sang; Amitabh Bachchan; Shah Rukh Khan; Mel Gibson; Peter Sellers; Buster Keaton; Rudolph Valentino; Gregory Peck; Michael Caine; Daniel Craig; Ian McKellen; Javier Bardem; Antonio Banderas; Jean Gabin; Louis de Funès; Louis de Funes; Terence Hill; Mario Girotti; Bud Spencer; Carlo Pedersoli 🚀; Cantinflas; Mario Moreno 🚀; Ricardo Darín; Ricardo Darin; Pedro Infante; Gael García Bernal; Gael Garcia Bernal; Russell Crowe; Heath Ledger

### K1305_02 – Name a famous film composer – any person who wrote music for films, from any country, living or dead; not a singer who only performed a film song
Granice: 
Odgovori: John Williams; Ennio Morricone; Hans Zimmer; Howard Shore; Danny Elfman; James Horner; Alan Silvestri; Bernard Herrmann; Max Steiner; Erich Wolfgang Korngold; Nino Rota; Henry Mancini; John Barry; Vangelis; Ryuichi Sakamoto; Joe Hisaishi; Hisaishi Joe; Alexandre Desplat; Michel Legrand; Maurice Jarre; Franz Waxman; Franz Wachsmann; Dimitri Tiomkin; Miklós Rózsa; Miklos Rozsa; Jerry Goldsmith; Elmer Bernstein; Thomas Newman; Rachel Portman; Gabriel Yared; Carter Burwell; Trent Reznor; Ramin Djawadi; Michael Giacchino; Lalo Schifrin; A. R. Rahman; A.R. Rahman; Gustavo Santaolalla; Ludwig Göransson; Ludwig Goransson; Krzysztof Komeda 🚀; Ludovic Bource 🚀; Jóhann Jóhannsson; Johann Johannsson; Alberto Iglesias

### K1306_01 – Name a comic book superhero
Granice: A fictional hero with superpowers or extraordinary abilities who appears in comics, films or series; villains do not count
Odgovori: Superman; Batman; Spider-Man; Wonder Woman; Iron Man; Captain America; Hulk; Thor; Black Panther; Wolverine; Captain Marvel; The Flash; Green Lantern; Aquaman; Daredevil; Deadpool; Ghost Rider; Hellboy; Black Widow; Hawkeye; Doctor Strange; Storm; Squirrel Girl 🚀; Plastic Man 🚀

### K1306_02 – Name a streaming service or international TV channel
Granice: A streaming platform or TV channel that is available in many countries across Europe or the Americas; services or channels limited to one country do not count
Odgovori: Netflix; Amazon Prime Video; Disney+; HBO Max; Apple TV+; YouTube; Paramount+; Crunchyroll; MTV; Cartoon Network; Nickelodeon; CNN; BBC World News; Euronews; Eurosport; National Geographic; Discovery Channel; Sky; ESPN; Telemundo; Arte 🚀; MUBI 🚀

### K1401_01 – Name famous female pop singers.
Granice: Real women who sing pop music, solo artists only (not bands), any country
Odgovori: Madonna; Whitney Houston; Beyoncé; Taylor Swift; Britney Spears; Christina Aguilera; Mariah Carey; Celine Dion; Rihanna; Lady Gaga; Shakira; Kylie Minogue; Adele; Ariana Grande; Dua Lipa; Katy Perry; Cher; Cyndi Lauper; Janet Jackson; Jennifer Lopez; Pink; Lana Del Rey; Billie Eilish; Olivia Rodrigo; Sia; Lulu; Dalida 🚀; Françoise Hardy 🚀; Dusty Springfield; Nancy Sinatra; Rita Ora; Charli XCX; Sabrina Carpenter; Doja Cat; Amy Winehouse; Lily Allen; Nelly Furtado; Avril Lavigne; Miley Cyrus; Selena Gomez; Lorde; Nicki Minaj; Cardi B; Ava Max; Kim Wilde

### K1401_02 – Name boy bands and girl groups.
Granice: Pop groups made up only of men/boys or only of women/girls; not mixed groups, not solo singers
Odgovori: Backstreet Boys; *NSYNC; One Direction; Take That; Westlife; Boyzone; New Kids on the Block; Jonas Brothers; BTS; Jackson 5; Spice Girls; Destiny's Child; The Supremes; Girls Aloud; Bananarama; Sugababes; All Saints; Little Mix; Fifth Harmony; TLC; Blackpink; TWICE; Girls' Generation; The Pussycat Dolls; The Bangles; Salt-N-Pepa; Boyz II Men; The Wanted; Blue; Busted; Big Time Rush; Hanson; Sister Sledge; The Ronettes 🚀; Menudo 🚀; The Shangri-Las; Atomic Kitten; Pointer Sisters; Boyz; Bros; Five; Hear'Say; S Club 7; Eternal; Shampoo; The Shirelles

### K1402_01 – Name a famous concert hall or opera house.
Granice: A building where classical music or opera is performed and which is famous beyond its own city; not a theatre for musicals or plays, not a stadium or club.
Odgovori: Metropolitan Opera House; La Scala; Vienna State Opera; Royal Opera House; Palais Garnier; Bolshoi Theatre; Carnegie Hall; Royal Albert Hall; Musikverein; Concertgebouw; Elbphilharmonie; Walt Disney Concert Hall; Teatro Colón; Kennedy Center; Mariinsky Theatre; Berlin Philharmonie; Teatro Real; Gran Teatre del Liceu; Teatro La Fenice; Teatro San Carlo; Semperoper; Bayreuth Festival Theatre; Gewandhaus; Royal Festival Hall; Hungarian State Opera House; Oslo Opera House; Arena di Verona 🚀; Palacio de Bellas Artes; Boston Symphony Hall; Symphony Center Chicago; Hollywood Bowl; Teatro Amazonas 🚀; Palau de la Música Catalana; Konzerthaus Berlin; Philharmonie de Paris; Massey Hall; Theatro Municipal Rio de Janeiro; Sala São Paulo; Rudolfinum; Prague National Theatre; Lincoln Center; Royal Swedish Opera; Helsinki Music Centre; Warsaw Philharmonic Hall; Teatro Nacional de São Carlos; Four Seasons Centre; Gasteig

### K1403_01 – Name a ballroom or social dance
Granice: Partner dances and party or group dances from anywhere in Europe or the Americas; Latin American dances such as tango, salsa, samba or rumba do not count
Odgovori: Waltz; Polka; Foxtrot; Quickstep; Paso doble; Jive; Charleston; Jitterbug; Lindy hop; Swing; Rock and roll; Mazurka; Tarantella; Sirtaki; Hora; Line dance; Twist; Electric Slide; Hokey Cokey; Cotillion; Strip the Willow 🚀; Bunny hop 🚀

### K1404_01 – Name a music festival
Granice: Named festivals where music is performed; not single concerts, not tours, not festivals without music (e.g. film or theatre only)
Odgovori: Glastonbury Festival; Coachella; Tomorrowland; Roskilde Festival; Lollapalooza; Rock in Rio; Montreux Jazz Festival; Primavera Sound; Bonnaroo; Woodstock; Ultra Music Festival; Sziget Festival; Exit Festival; Rock am Ring; Wacken Open Air 🚀; Newport Folk Festival; Monterey Jazz Festival; North Sea Jazz Festival; Reading and Leeds Festival; Isle of Wight Festival; Pinkpop; Pukkelpop; Lowlands; Sónar; Boom Festival; Austin City Limits Music Festival; South by Southwest; Edinburgh Festival Fringe; Salzburg Festival; Bayreuth Festival; Donauinselfest 🚀; Eurosonic Noorderslag; Mad Cool Festival; Vieilles Charrues; Benicàssim Festival; Summer Breeze; Stagecoach Festival; Bumbershoot; Download Festival

### K1405_01 – Name a classical composer.
Granice: Any composer of classical (art) music from Europe or the Americas, from any period, living or dead. Not conductors or performers only, and not composers only of pop, jazz or film music.
Odgovori: Johann Sebastian Bach; Wolfgang Amadeus Mozart; Ludwig van Beethoven; Joseph Haydn; Antonio Vivaldi; George Frideric Handel; Frédéric Chopin; Franz Schubert; Franz Liszt; Johannes Brahms; Richard Wagner; Giuseppe Verdi; Giacomo Puccini; Gioachino Rossini; Pyotr Tchaikovsky; Sergei Rachmaninoff; Antonín Dvořák; Edvard Grieg; Jean Sibelius; Claude Debussy; Maurice Ravel; Gustav Mahler; Sergei Prokofiev; Dmitri Shostakovich; Igor Stravinsky; Béla Bartók; Aaron Copland; Leonard Bernstein; Heitor Villa-Lobos; Felix Mendelssohn; Robert Schumann; Clara Schumann; Hector Berlioz; Camille Saint-Saëns; Georges Bizet; Gabriel Fauré; Gaetano Donizetti; Antonio Salieri; Christoph Willibald Gluck; Henry Purcell; Claudio Monteverdi; Giovanni Pierluigi da Palestrina; Thomas Tallis; Hildegard von Bingen 🚀; Jean-Philippe Rameau; Domenico Scarlatti; Arcangelo Corelli; Georg Philipp Telemann; Niccolò Paganini; Erik Satie; Jacques Offenbach; Johann Strauss II; Edward Elgar; Anton Bruckner; Richard Strauss; Arnold Schoenberg; Alban Berg; Carl Orff; Ralph Vaughan Williams; Benjamin Britten; Gustav Holst; Arvo Pärt; Joaquín Rodrigo; Manuel de Falla; Isaac Albéniz; Enrique Granados; Alexander Borodin 🚀; Nikolai Rimsky-Korsakov; Modest Mussorgsky; Mikhail Glinka; Carl Nielsen; Bedřich Smetana; Leoš Janáček; Charles Ives; Samuel Barber; George Gershwin; Philip Glass; John Cage; Steve Reich; John Adams; Carlos Chávez; Alberto Ginastera; Astor Piazzolla; Ernesto Lecuona; Louis Moreau Gottschalk; Amy Beach; Florence Price; Edgard Varèse; Olivier Messiaen; Pierre Boulez; Karlheinz Stockhausen; György Ligeti; Krzysztof Penderecki; Henryk Górecki; Witold Lutosławski; Paul Hindemith; Kurt Weill; Ottorino Respighi; Pietro Mascagni; Luigi Boccherini; Johann Nepomuk Hummel; Muzio Clementi; Dietrich Buxtehude; Guillaume de Machaut; Josquin des Prez; Orlando di Lasso; William Byrd; Jean-Baptiste Lully; Franz Lehár; Engelbert Humperdinck; Max Bruch; Hugo Wolf; Ruggero Leoncavallo; Alexander Scriabin; Zoltán Kodály; Henry Cowell; Morton Feldman; Elliott Carter; Gian Carlo Menotti; Manuel Ponce; Silvestre Revueltas; William Grant Still; Terry Riley; Healey Willan; Claude Vivier; Iannis Xenakis; Luciano Berio; Einojuhani Rautavaara; Sofia Gubaidulina; Hanns Eisler; Mily Balakirev; Johann Stamitz; George Enescu
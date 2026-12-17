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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ko\ko\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1406_01 – Name a famous guitarist.
Granice: Real people known for playing the guitar, in any style, living or dead. Does not count: bands as a whole, guitar makers, fictional characters, or singers and drummers known only for other instruments.
Odgovori: Jimi Hendrix; Eric Clapton; Jimmy Page; Carlos Santana; B.B. King; Chuck Berry; Keith Richards; Eddie Van Halen; Slash; Angus Young; Brian May; David Gilmour; Mark Knopfler; Stevie Ray Vaughan; The Edge; Jack White; Django Reinhardt; Andrés Segovia; Les Paul; Tony Iommi; Joe Satriani; Muddy Waters; Robert Johnson; Johnny Ramone; Tom Morello; Chet Atkins; Andy Summers; Paco de Lucía; Jeff Beck; Pete Townshend; Steve Vai; Yngwie Malmsteen; Kirk Hammett; James Hetfield; Frank Zappa; Richie Blackmore; Rory Gallagher; Gary Moore; Peter Green; Bert Jansch; Robert Fripp; Steve Howe; Dave Murray; Randy Rhoads; Dimebag Darrell; Zakk Wylde; Joe Perry; Johnny Marr; Narciso Yepes; Manuel Barrueco; Egberto Gismonti; Baden Powell; Pat Metheny; Ry Cooder; Hank Marvin 🚀; Agustín Barrios 🚀; Joni Mitchell; Duane Eddy; Dick Dale; Buddy Guy; Albert King; Freddie King; Lonnie Mack; Nuno Bettencourt; Brian Setzer; Eric Johnson; Dave Mustaine; Marty Friedman; Adrian Smith; Ritchie Valens

### K1501_01 – Name an object or piece of furniture you can find in a classroom.
Granice: Physical things in a classroom (furniture, equipment, decorations); not people, not school subjects, not school buildings or rooms.
Odgovori: Desk; Chair; Whiteboard; Blackboard; Chalk; Clock; Window; Door; Projector; Interactive whiteboard; Bookshelf; Shelf; Cupboard; Globe; Map; Poster; Noticeboard; Waste bin; Computer; Tablet; Lamp; Plant; Locker; Coat hook; Flip chart; Easel; Ruler; Pencil sharpener; Radiator 🚀; Fish tank 🚀

### K1502_01 – Name a small item a pupil keeps in a pencil case.
Granice: Small items kept in a pencil case; not large school items, bags, or paper products.
Odgovori: Pencil; Ballpoint pen; Eraser; Pencil sharpener; Highlighter; Felt-tip pen; Crayon; Coloured pencil; Glue stick; Correction tape; Correction fluid; Mechanical pencil; Fountain pen; Gel pen; Compass; Protractor; Fidget spinner 🚀; Lip balm 🚀

### K1502_02 – Name an object a pupil carries to school in a school bag.
Granice: Objects a pupil carries to school, such as books, lunch, drinks, or devices; not clothing worn, and not paper products such as notebooks.
Odgovori: Textbook; Pencil case; Lunchbox; Water bottle; Calculator; Laptop; Tablet; Mobile phone; Earphones; Apple; Umbrella; House keys; Ruler; Football 🚀; Hairbrush 🚀

### K1503_01 – Name a card game.
Granice: Games played with playing cards or a special card deck; board games and games without cards do not count.
Odgovori: Poker; Blackjack; Solitaire; Uno; Old Maid 🚀; Go Fish; Snap; Bridge; Rummy; Canasta; Hearts; Spades; Cribbage; Skat; Tarot; Briscola; Crazy Eights; Magic: The Gathering; Euchre; Whist; Schafkopf; Belote; Mus; Truco; Brisca; Scopa; Durak 🚀; Pinochle; Rook; Spit; Tichu; Jass; Schnapsen; Set; Piquet; Bezique; Ombre; Sheepshead; Faro; Pitch; Hand and Foot

### K1503_02 – Name a casino or gambling game.
Granice: Games offered in casinos or played for money, such as table, wheel, dice, card or machine games; not lotteries or sports betting.
Odgovori: Roulette; Slot machines; Blackjack; Poker; Baccarat; Craps; Bingo; Keno; Video poker; Chuck-a-luck 🚀; Three Card Poker; Caribbean Stud; Let It Ride; Casino War; Big Six wheel; Hazard 🚀; Trente et quarante; Pontoon; Vingt-et-un; Faro

### K1504_01 – Name a toy with wheels that children play with, such as a pedal car or pull-along toy
Granice: Vehicles and playthings children play with; not real vehicles, and no toys without wheels
Odgovori: Toy car; Toy train; Pedal car; Tricycle; Toy truck; Kick scooter; Wagon; Remote-control car; Toy tractor; Toy fire engine; Slot car; Doll's pram 🚀; Pull-along duck 🚀; Toy tank; Toy bus; Roller skates; Toy aeroplane on wheels; Wheelbarrow toy

### K1504_02 – Name a toy used outdoors in a garden, park or on the beach
Granice: Toys used outside, in the garden, park or on the beach; no indoor toys
Odgovori: Sandpit; Bucket and spade; Swing; Slide; Seesaw; Kite; Paddling pool; Water pistol; Beach ball; Hula hoop; Skipping rope; Trampoline; Climbing frame; Monkey bars; Sledge; Bubble wand; Water balloon; Frisbee; Sandcastle mould; Sprinkler; Space hopper 🚀; Stilts 🚀; Playhouse; Tire swing; Pogo stick; Chalk

### K1505_01 – Name a sweet or candy that children love
Granice: Sweets, chocolate and candy that children commonly eat; no brand names required; no cakes or desserts
Odgovori: Chocolate; Gummy bear; Lollipop; Marshmallow; Candy floss; Jelly beans; Liquorice; Toffee; Caramel; Hard candy 🚀; Fudge; Nougat; Peppermint; Candy cane; Gummy worm; Liquorice allsorts 🚀; Peanut brittle

### K1505_02 – Name a food or drink that children typically pack in their school lunch
Granice: Single food or drink items commonly packed in a child's school lunch box; no hot canteen meals
Odgovori: Sandwich; Apple; Banana; Yogurt; Fruit juice; Crisps; Water; Cookie; Carrot sticks 🚀; Cheese; Milk; Cereal bar; Muffin; Grapes; Boiled egg; Raisins; Pretzels; Wrap; Cucumber sticks; Cherry tomatoes; Pasta salad; Hummus; Rice cake; Seaweed snack 🚀

### K1506_01 – Name a character from a children's book or fairy tale.
Granice: Fictional characters from children's books, picture books or classic fairy tales; not real people; not characters that exist only in films or TV.
Odgovori: Winnie the Pooh; Harry Potter; Snow White; Cinderella; Little Red Riding Hood; Hansel and Gretel; Peter Pan; Peter Rabbit; Pippi Longstocking; Paddington Bear; Moomin; Pinocchio; Alice; Dorothy Gale; Matilda; Willy Wonka; Heidi; Rapunzel; Sleeping Beauty; The Little Mermaid; The Cat in the Hat; Tom Sawyer; Huckleberry Finn; The Little Prince; Thomas the Tank Engine; Karlsson on the Roof 🚀; The Gruffalo; The Very Hungry Caterpillar; Curious George; Max; Babar; The Grinch; Rumpelstiltskin; The Ugly Duckling; Thumbelina 🚀; The BFG; Madeline; Clifford the Big Red Dog; Frog and Toad; Nils Holgersson

### K1506_02 – Name a thing children collected or swapped.
Granice: Physical items children collected or traded with friends (cards, stickers, small figures, natural objects); not toys played with alone; not computer or video games; not books.
Odgovori: Football stickers; Pokémon cards; Baseball cards; Yu-Gi-Oh! cards; Marbles; Pogs; Hot Wheels cars; Kinder Surprise figures; Beanie Babies; Stamps; Friendship bracelets; Top Trumps; Happy Meal toys; Tazos; Digimon cards; Magic: The Gathering cards; Polly Pocket figures; Cromos; Conkers 🚀; Seashells; Beyblades; Bakugan; Match Attax cards; Sammelbilder; Slap bracelets; Postcards; Garbage Pail Kids cards 🚀

### K1601_01 – Name a game that is played on a smartphone.
Granice: Only games played on a smartphone; not console, PC or board/card games.
Odgovori: Candy Crush Saga; Pokémon GO; Clash of Clans; Clash Royale; Subway Surfers; Angry Birds; Temple Run; Brawl Stars; Among Us; Mobile Legends: Bang Bang; Free Fire; PUBG Mobile; Call of Duty: Mobile; Monopoly GO; Royal Match; Hay Day; Coin Master; Plants vs. Zombies; Fruit Ninja; Cut the Rope; Hill Climb Racing; Dream League Soccer; Genshin Impact; Honkai: Star Rail; Roblox; Minecraft Pocket Edition; Solitaire; Tetris; 2048; Doodle Jump; Snake 🚀; Flappy Bird 🚀

### K1602_01 – Name an emoji.
Granice: Any real emoji that can be described by a name (e.g. "thumbs up", "pizza"); not text smileys like :-) and not invented symbols
Odgovori: Smiling face; Face with tears of joy; Red heart; Thumbs up; Thumbs down; Fire; Party popper; Pizza; Birthday cake; Crying face; Face with rolling eyes; Winking face; Grinning face; Sun; Rainbow; Snowflake; Dog face; Cat face; Pig face; Panda face; Unicorn; Monkey see-no-evil; Eggplant; Peach; Clapping hands; Folded hands; Flexed biceps; Waving hand; Ok hand; Victory hand; Ghost; Skull; Clown face; Alien; Robot; Jack-o-lantern; Christmas tree; Crown; Money bag; Light bulb; High voltage; Hamburger; Beer mug; Avocado; Ice cream; Penguin; Dragon; Lobster 🚀; Moai 🚀

### K1603_01 – Name a specific video game title.
Granice: One single named game, not a series, genre, console or company.
Odgovori: Tetris; Pac-Man; Super Mario Bros.; Minecraft; The Legend of Zelda: Ocarina of Time; Doom; Half-Life; Portal; Pong; Space Invaders; Sonic the Hedgehog; Final Fantasy VII; Grand Theft Auto V; The Witcher 3: Wild Hunt; Halo: Combat Evolved; Donkey Kong; Street Fighter II; Stardew Valley; Among Us; Lemmings; Myst; Goat Simulator 🚀; Untitled Goose Game 🚀

### K1603_02 – Name a video game company or studio that develops or publishes games.
Granice: A developer or publisher of video games; not a single game, a console or a series.
Odgovori: Nintendo; Electronic Arts; Activision; Ubisoft; Sega; Capcom; Konami; Square Enix; Bandai Namco; Take-Two Interactive 🚀; Rockstar Games; Valve; Blizzard Entertainment; Epic Games; Bethesda Softworks; Atari; Naughty Dog; Bungie; Riot Games; CD Projekt Red; Paradox Interactive; Remedy Entertainment; Kojima Productions; Hello Games 🚀; Mojang Studios

### K1604_01 – Name a computer program or software application.
Granice: A named program or app, or a type of software such as "web browser"; not hardware, websites, or programming languages.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Google Chrome; Mozilla Firefox; Microsoft Edge; Safari; Opera; Tor Browser; Windows; macOS; Linux; Android; iOS; Photoshop; Adobe Acrobat; GIMP; Blender; Audacity; LibreOffice; Notepad; Paint; Calculator; Clippy 🚀; Minesweeper 🚀; Solitaire; Skype; Zoom; Microsoft Teams; WhatsApp; Telegram; Signal; Discord; Slack; Microsoft Outlook; Thunderbird; Spotify; VLC media player; Steam; Minecraft; Tetris; Dropbox; Google Docs; Visual Studio Code; Microsoft Access; Antivirus; Web browser; Word processor; Spreadsheet

### K1605_01 – Name a TV series that was first released on a streaming service
Granice: Only specific named TV series whose first release was on a streaming platform, not on broadcast TV or cable; no platforms, channels or genres
Odgovori: Stranger Things; Squid Game; The Crown; The Witcher; Bridgerton; The Mandalorian; Ted Lasso; House of Cards; Wednesday; Narcos; Orange Is the New Black; The Boys; Severance; Ozark; Dark; Arcane; Loki; Russian Doll 🚀; Sex Education 🚀; Mindhunter; Baby Reindeer

### K1606_01 – Name a service, device or account that needs a password
Granice: Only things that ask you for a password to log in or unlock; not the password itself, not PIN-only items like bank cards, not files or documents
Sumnjivo: preklapanje 0.30
Odgovori: Gmail; Facebook; Instagram; Netflix; Amazon; PayPal; Online banking; Wi-Fi network; Outlook; Yahoo Mail; Apple ID; Microsoft account; Smartphone lock screen; Laptop login; YouTube; WhatsApp Web; Spotify; Steam; PlayStation Network; Xbox Live; Twitter; LinkedIn; eBay; Dropbox; Zoom; Slack; Discord; Twitch; Pinterest; Reddit; Tinder; Airbnb; Uber; Office 365; Nintendo account; Epic Games account; Smart TV; Router admin page; Printer admin login; Pet camera app 🚀; Smart fridge 🚀

### K1701_01 – Name a Christmas carol or song that is sung or played at Christmas.
Granice: Titles of carols or songs sung or played at Christmas (any country or language, in English); not singers, bands, or winter songs without a Christmas link.
Odgovori: Silent Night; Jingle Bells; O Come All Ye Faithful; Joy to the World; Away in a Manger; The First Noel; We Wish You a Merry Christmas; White Christmas; Last Christmas; All I Want for Christmas Is You; Deck the Halls; O Little Town of Bethlehem; Hark! The Herald Angels Sing; It's Beginning to Look a Lot Like Christmas; Rudolph the Red-Nosed Reindeer; Frosty the Snowman; Santa Claus Is Coming to Town; Feliz Navidad; The Little Drummer Boy; O Tannenbaum; O Come, Little Children; From Heaven Above; O Holy Night; Good King Wenceslas; God Rest Ye Merry, Gentlemen; Angels We Have Heard on High; In the Bleak Midwinter; Once in Royal David's City; Carol of the Bells; Ding Dong Merrily on High; Little Saint Nick; Wonderful Christmastime; Do They Know It's Christmas?; Blue Christmas; Holly Jolly Christmas; Let It Snow! Let It Snow! Let It Snow!; Winter Wonderland; Have Yourself a Merry Little Christmas; Silver Bells; Sleigh Ride; Mistletoe and Wine; Driving Home for Christmas; Happy Xmas (War Is Over); Father Christmas; Mele Kalikimaka 🚀; Merry Xmas Everybody 🚀
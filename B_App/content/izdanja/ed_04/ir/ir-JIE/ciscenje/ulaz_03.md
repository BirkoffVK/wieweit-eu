# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga JIE

Igra: Interrail liga JIE – igrači iz regije (RO, MD, BG, GR, AL); odgovori na rumunjskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na rumunjskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\ciscenje\izlaz_03.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K1405_01 – Numește un cântăreț de operă celebru născut în această regiune (România, Moldova, Bulgaria, Grecia sau Albania).
Granice: Doar cântăreți de operă solo (nu cor, pop sau folclor); orice epocă; contează doar cei născuți în România, Moldova, Bulgaria, Grecia sau Albania.
Osnovni popis: Angela Gheorghiu; Boris Christoff; Ileana Cotrubaș; Nicola Ghiuselev; Raina Kabaivanska; Anna Tomova-Sintova; Maria Bieșu; Kostas Paskalis; Ermonela Jaho; Inva Mula
Novi:
1. Leontina Văduva (Leontina Vaduva)
2. Nelly Miricioiu
3. Viorica Cortez
4. Ludovic Spiess
5. Nicolae Herlea
6. Maria Cebotari
7. Elena Cernei
8. Ruxandra Donose
9. Alexandru Agache
10. Nicolae Gheorghiu
11. Agnes Baltsa
12. Cleopatra Papatheologou
13. Sonia Theodoridou
14. Alexandra Papadjiakou (Papadjiakou)
15. Dimitra Theodossiou
16. Nicolai Ghiaurov
17. Nikolai Ghiaurov
18. Nikolai Gyaurov
19. Alexandrina Milcheva
20. Alexandrina Pendatchanska (Pendatchanska)
21. Ghena Dimitrova
22. Gena Dimitrova
23. Anna Tomowa-Sintow
24. Stefka Evstatieva
25. Stefka Mineva
26. Vesselina Kasarova
27. Krassimira Stoyanova
28. Sonya Yoncheva
29. Svetla Vassileva
30. Nikola Ghiuselev
31. Orlin Anastassov
32. Saimir Pirgu
33. Ana Maria Pascu (Ana Pascu)
34. Zinaida Julea
35. Valentina Naforniță
36. Marius Brenciu
37. Elena Moșuc
38. Mariana Nicolesco
39. Viorica Ursuleac
40. Hariclea Darclée
41. Aura Twarowska
42. Ion Dacian
43. Traian Grozăvescu
44. Eugenia Moldoveanu
45. Sorin Coliban

### K1406_01 – Numește un album muzical celebru din toate timpurile, cunoscut și în Balcani.
Granice: Doar titlul albumului (nu piesă, nu artist); albume cunoscute la nivel internațional.
Osnovni popis: Thriller; Abbey Road; The Dark Side of the Moon; Back in Black; Nevermind; Hotel California; Rumours; Kind of Blue; Sgt. Pepper's Lonely Hearts Club Band; The Wall; Led Zeppelin IV; Purple Rain; Let It Be; Appetite for Destruction; Born to Run; Bat Out of Hell; Sticky Fingers; Like a Virgin; Pet Sounds; OK Computer; Back to Black; 21; Metallica; Born in the U.S.A.; The Joshua Tree; Achtung Baby; Revolver
Novi:
1. Highway to Hell
2. Master of Puppets
3. Ride the Lightning
4. Paranoid
5. Machine Head
6. Led Zeppelin II
7. In Rock (Deep Purple in Rock)
8. Number of the Beast (The Number of the Beast)
9. Powerslave
10. Animals
11. Wish You Were Here
12. Meddle
13. Piper at the Gates of Dawn
14. White Album (The Beatles)
15. Rubber Soul
16. Help!
17. A Night at the Opera
18. News of the World
19. Innuendo
20. Greatest Hits
21. Exile on Main St.
22. Let It Bleed
23. Some Girls
24. Blonde on Blonde
25. Highway 61 Revisited
26. Blood on the Tracks
27. Bridge over Troubled Water
28. Graceland
29. The Freewheelin' Bob Dylan (Freewheelin)
30. Tapestry
31. Blue
32. Harvest
33. Layla (Layla and Other Assorted Love Songs)
34. Tommy
35. Quadrophenia
36. Who's Next
37. Brothers in Arms
38. Making Movies
39. The Slim Shady LP (Slim Shady LP)
40. The Marshall Mathers LP (Marshall Mathers LP)
41. The Eminem Show (Eminem Show)
42. The Chronic
43. Illmatic
44. Ready to Die
45. The Miseducation of Lauryn Hill (Miseducation)
46. Bad
47. Dangerous
48. Off the Wall
49. Like a Prayer
50. Ray of Light
51. Music
52. Jagged Little Pill
53. The Bodyguard
54. Falling into You
55. Let's Talk About Love
56. Come on Over
57. Oops!... I Did It Again (Oops I Did It Again)
58. Baby One More Time (...Baby One More Time)
59. The Fame
60. Born This Way
61. 1989
62. Fearless
63. 25
64. 19
65. Future Nostalgia
66. Random Access Memories
67. Discovery
68. Homework
69. Parachutes
70. A Rush of Blood to the Head
71. The Bends
72. Kid A
73. Definitely Maybe
74. (What's the Story) Morning Glory? (Morning Glory)
75. Parklife
76. Is This It
77. Whatever People Say I Am
78. AM
79. Hybrid Theory
80. Meteora
81. Toxicity
82. Mezmerize
83. Vol. 3: Season 4 (Vol. 3)
84. Ten
85. Superunknown
86. Dirt
87. Siamese Dream
88. Mellon Collie and the Infinite Sadness (Mellon Collie)
89. Dookie
90. American Idiot
91. Enema of the State
92. Smash
93. Americana
94. Slippery When Wet
95. New Jersey
96. Hysteria
97. Pyromania
98. 1984
99. Van Halen
100. Dr. Feelgood
101. Girls, Girls, Girls (Girls Girls Girls)
102. Toto IV
103. Escape
104. Frontiers
105. Cosmo's Factory
106. Green River
107. Willy and the Poor Boys
108. Mama Said
109. The Rise and Fall of Ziggy Stardust (Ziggy Stardust)
110. Heroes
111. Low
112. Aladdin Sane
113. Hunky Dory
114. Station to Station
115. In Utero
116. Bleach
117. Unplugged in New York
118. Unplugged
119. The Division Bell
120. Dark Side

### K1501_01 – Numește un pictor celebru studiat la ore de arte plastice.
Granice: Pictori reali, de orice epocă sau naționalitate; nu sculptori, nu arhitecți, nu fotografi.
Osnovni popis: Leonardo da Vinci; Pablo Picasso; Vincent van Gogh; Claude Monet; Rembrandt van Rijn; Michelangelo Buonarroti; Salvador Dalí; Frida Kahlo; Gustav Klimt; Edvard Munch; Johannes Vermeer; Rafael; Sandro Botticelli; Caravaggio; Francisco de Goya; Wassily Kandinsky; Henri Matisse; Paul Cézanne; Edgar Degas; Pieter Bruegel cel Bătrân; Hieronymus Bosch; Albrecht Dürer; Diego Velázquez; El Greco; Eugène Delacroix; Édouard Manet; Pierre-Auguste Renoir; Paul Gauguin; Georges Seurat; Piet Mondrian; Jackson Pollock; Andy Warhol; Marc Chagall; Joan Miró; René Magritte; Peter Paul Rubens; Katsushika Hokusai; Nicolae Grigorescu; Ștefan Luchian; Theodor Aman; Ion Andreescu; Ivan Aivazovski; Ilia Repin; Vladimir Dimitrov - Maistora; Nikolaos Gyzis; Kolë Idromeno
Novi:
1. Rafael Sanzio
2. Tițian (Titian)
3. Tintoretto
4. Paolo Veronese (Veronese)
5. Giotto
6. Masaccio
7. Piero della Francesca
8. Giorgione
9. Canaletto
10. Jan van Eyck (Van Eyck)
11. Hans Holbein (Holbein)
12. Lucas Cranach (Cranach)
13. Rogier van der Weyden (Van der Weyden)
14. Anthony van Dyck (Van Dyck)
15. Frans Hals
16. Jan Steen
17. Nicolas Poussin (Poussin)
18. Claude Lorrain
19. Jean-Antoine Watteau (Watteau)
20. Jean-Honoré Fragonard (Fragonard)
21. François Boucher (Boucher)
22. Jacques-Louis David (David)
23. Jean-Auguste-Dominique Ingres (Ingres)
24. Théodore Géricault (Géricault)
25. Gustave Courbet (Courbet)
26. Camille Pissarro (Pissarro)
27. Alfred Sisley (Sisley)
28. Berthe Morisot
29. Mary Cassatt
30. Henri de Toulouse-Lautrec (Toulouse-Lautrec)
31. Henri Rousseau (Rousseau Vameșul)
32. Amedeo Modigliani (Modigliani)
33. Georges Braque (Braque)
34. Fernand Léger (Léger)
35. Robert Delaunay (Delaunay)
36. Sonia Delaunay
37. Franz Marc
38. Paul Klee
39. August Macke (Macke)
40. Egon Schiele (Schiele)
41. Oskar Kokoschka (Kokoschka)
42. Alphonse Mucha (Mucha)
43. Kazimir Malevici (Malevich)
44. El Lissitzky (Lissitzky)
45. Marc Rothko (Rothko)
46. Willem de Kooning (De Kooning)
47. Roy Lichtenstein (Lichtenstein)
48. Jean-Michel Basquiat (Basquiat)
49. Keith Haring (Haring)
50. Banksy
51. Edward Hopper (Hopper)
52. Georgia O'Keeffe (O'Keeffe)
53. Grant Wood
54. Norman Rockwell (Rockwell)
55. Caspar David Friedrich (Friedrich)
56. William Turner (Turner)
57. John Constable (Constable)
58. William Blake (Blake)
59. Dante Gabriel Rossetti (Rossetti)
60. John Everett Millais (Millais)
61. Francis Bacon
62. Lucian Freud
63. David Hockney (Hockney)
64. Gustave Moreau (Moreau)
65. Odilon Redon (Redon)
66. Paul Signac (Signac)
67. Vilhelm Hammershøi (Hammershøi)
68. Carl Larsson
69. Akseli Gallen-Kallela (Gallen-Kallela)
70. Ivan Kramskoi (Kramskoi)
71. Ivan Șișkin (Șișkin)
72. Isaak Levitan (Levitan)
73. Viktor Vasnețov (Vasnețov)
74. Valentin Serov (Serov)
75. Mihail Vrubel (Vrubel)
76. Vasili Perov (Perov)
77. Vasili Surikov (Surikov)
78. Nicolae Tonitza (Tonitza)
79. Gheorghe Tattarescu (Tattarescu)
80. Octav Băncilă (Băncilă)
81. Camil Ressu
82. Theodor Pallady (Pallady)
83. Gheorghe Petrașcu (Petrașcu)
84. Corneliu Baba (Baba)
85. Iosif Iser (Iser)
86. Victor Brauner (Brauner)
87. Marcel Janco (Janco)
88. Ion Țuculescu (Țuculescu)
89. Costin Petrescu
90. Nicolae Dărăscu (Dărăscu)
91. Barbu Iscovescu (Iscovescu)
92. Zlatyu Boyadzhiev (Boyadzhiev)
93. Jules Pascin (Pascin)
94. Konstantinos Parthenis (Parthenis)
95. Nikos Hadjikyriakos-Ghikas (Ghika)
96. Yannis Tsarouchis (Tsarouchis)
97. Theophilos Hatzimihail (Theophilos)
98. Alekos Fassianos (Fassianos)
99. Onufri
100. David Selenica (Selenica)
101. Vangjush Mio
102. Ibrahim Kodra (Kodra)
103. Alexandru Plămădeală (Plămădeală)
104. Mihai Grecu
105. Igor Vieru (Vieru)

### K1502_01 – Numește lucruri pe care elevul le duce în geanta de sport pentru ora de educație fizică.
Granice: Doar obiecte pe care elevul le ia de obicei la ora de sport; nu contează geanta în sine și nu contează echipamentul sportiv de performanță (ex. rachete, mingi).
Osnovni popis: Adidași; Tricou; Șort; Șosete; Pantaloni de trening; Hanorac; Prosop; Sticlă de apă; Deodorant; Sac pentru haine ude
Novi:
1. Lenjerie de schimb (Slip de schimb)
2. Gel de duș (Săpun)
3. Șampon
4. Pieptene (Perie de păr)
5. Elastic de păr (Gumă de păr)
6. Bentiță (Bandă de păr)
7. Șlapi (Papuci de duș)
8. Gustare (Sandviș)
9. Baton de cereale (Baton)
10. Parfum (Spray)
11. Șervețele umede (Șervețele)
12. Batistă (Șervețele de hârtie)

### K1502_02 – Numește mărci de ghiozdane sau rucsacuri cunoscute în Europa de Sud-Est.
Granice: Doar mărci reale care vând ghiozdane sau rucsacuri (școlare sau sportive); nu magazine, nu modele concrete și nu mărci care vând doar încălțăminte sau îmbrăcăminte.
Osnovni popis: Nike; Adidas; Puma; Eastpak; Herlitz; Kipling; Under Armour; Fila; Jansport; Coolpack; Totto; Herschel
Novi:
1. The North Face (North Face)
2. Deuter
3. Osprey
4. Columbia
5. Jack Wolfskin
6. Fjällräven (Fjallraven)
7. Salomon
8. Quechua
9. Reebok
10. Converse
11. Vans
12. Lacoste
13. Tommy Hilfiger (Tommy)
14. Calvin Klein
15. Guess
16. Kappa
17. Champion
18. Satch
19. Ergobag
20. Step by Step
21. McNeill
22. Scout
23. Pelikan
24. Samsonite
25. Vaude
26. Dakine
27. Umbro
28. Hummel
29. Smiggle
30. Pulse
31. Target
32. Safta
33. Victorinox
34. Wenger
35. Berghaus
36. Mammut

### K1503_01 – Numește un joc video sau o consolă de jocuri clasică pe care copiii o jucau în Europa de Sud-Est.
Granice: Jocuri video, personaje sau console din anii 1980–2000; nu jocuri de cărți și nu jocuri de societate.
Osnovni popis: Super Mario; Tetris; Pac-Man; Sonic; PlayStation; Snake; Game Boy; Mortal Kombat; Need for Speed; Nintendo; Sega Mega Drive; Prince of Persia; Contra; Pong; Lemmings
Novi:
1. Donkey Kong
2. Zelda (The Legend of Zelda)
3. Mario Kart
4. Street Fighter
5. Super Nintendo (SNES)
6. Nintendo 64 (N64)
7. Atari (Atari 2600)
8. Commodore 64 (C64)
9. Sinclair ZX Spectrum (ZX Spectrum)
10. Amiga (Commodore Amiga)
11. Sega Dreamcast (Dreamcast)
12. Sega Saturn (Saturn)
13. Brick Game (Tetris portabil)
14. Tamagotchi
15. Doom
16. Wolfenstein 3D (Wolfenstein)
17. Duke Nukem (Duke Nukem 3D)
18. Quake
19. Worms
20. Dangerous Dave (Dave)
21. Digger
22. Bomberman
23. Pinball
24. Space Invaders
25. Arkanoid
26. Asteroids
27. Galaga
28. Pitfall
29. River Raid
30. Tomb Raider (Lara Croft)
31. Crash Bandicoot (Crash)
32. Spyro
33. Tekken
34. Metal Gear Solid (MGS)
35. Final Fantasy
36. Command & Conquer (C&C)
37. Age of Empires
38. Warcraft
39. StarCraft
40. Diablo
41. Civilization
42. SimCity
43. Championship Manager (Football Manager)
44. FIFA
45. Pro Evolution Soccer (PES)
46. Counter-Strike (CS)
47. Half-Life
48. GTA (Grand Theft Auto)
49. Gta Vice City (Vice City)
50. Road Rash
51. Golden Axe
52. Streets of Rage
53. Altered Beast
54. Alex Kidd
55. Bubble Bobble
56. Ms. Pac-Man
57. Dig Dug
58. Frogger
59. Battle City (Tancuri)
60. Brick (Joc cu cărămizi)
61. Luigi
62. Yoshi
63. Kirby
64. Pokemon Red (Pokémon)
65. Game Boy Color
66. Game Boy Advance (GBA)
67. PlayStation 2 (PS2)
68. Xbox
69. Nintendo DS (DS)
70. PSP (PlayStation Portable)
71. Gamebooy
72. Terminator
73. Rambo
74. Nintendo Entertainment
75. Turtles (Teenage Mutant Ninja Turtles)
76. Ninja Turtles (Țestoase)
77. Rally (Colin McRae Rally)
78. Test Drive
79. Micro Machines
80. Rayman
81. Worms Armageddon
82. Scorched Earth
83. Gorilla (Gorilla.bas)
84. Nibbles
85. Minesweeper
86. Solitaire
87. Pinball 3D (Space Cadet)

### K1503_02 – Numește un joc de societate pe tablă cunoscut în toată Europa de Sud-Est.
Granice: Joc de societate care se joacă pe o tablă cu piese sau pioni; nu jocuri de cărți și nu jocuri video.
Osnovni popis: Șah; Table; Dame; Monopoly; Ludo; Șerpi și scări; Scrabble; Cluedo; Go; Moara
Novi:
1. Rummikub
2. Remi (Rummy)
3. Riscul (Risk)
4. Catan (Colonizatorii din Catan)
5. Carcassonne
6. Jocul vieții (Game of Life)
7. Nu te supăra frate (Nu te supăra, frate)
8. Fuga
9. Țintar
10. Domino
11. Dominouri
12. Mastermind
13. Trivial Pursuit
14. Pictionary
15. Uno
16. Battleship (Bătălie navală)
17. Hex
18. Reversi (Othello)
19. Mikado
20. Okey
21. Mancala
22. Pachisi (Parcheesi)
23. Parchis (Parchís)
24. Sorry! (Sorry)
25. Chinese Checkers (Dame chinezești)
26. Halma
27. Gâsca (Jocul gâștii)
28. Fabulosul Domino
29. Țintar român
30. Rămas bun
31. Dame turcești
32. Amiral
33. Spioni (Stratego)
34. Bătălia pentru Galaxie (Space Opera)
35. Șah chinezesc (Xiangqi)
36. Shogi (Șah japonez)
37. Zar

### K1504_01 – Numește un animal sau un personaj de pluș cu care copiii din regiune se jucau.
Granice: Doar jucării moi de pluș sau textile, cu chip de animal sau personaj; nu păpuși, nu jucării cu baterie sau electronice.
Osnovni popis: Ursuleț; Iepuraș; Pisicuță; Cățeluș; Elefant; Winnie de Pluș; Mickey Mouse; Pinguin; Maimuță; Broscuță; Snoopy; Hello Kitty; Ornitorinc; Lamă
Novi:
1. Leu (Leu de pluș)
2. Tigru (Tigru de pluș)
3. Panda (Ursuleț panda)
4. Koala
5. Girafă (Girafă de pluș)
6. Zebră (Zebră de pluș)
7. Hipopotam (Hipopotam de pluș)
8. Căluț (Cal de pluș)
9. Măgăruș (Măgar de pluș)
10. Vacă (Vacă de pluș)
11. Purcel (Porcușor)
12. Mielușel (Oaie de pluș)
13. Rățușcă (Rață de pluș)
14. Puișor (Pui)
15. Bufniță (Bufniță de pluș)
16. Veveriță (Veveriță de pluș)
17. Arici (Arici de pluș)
18. Vulpe (Vulpe de pluș)
19. Lup (Lup de pluș)
20. Delfin (Delfin de pluș)
21. Rechin (Rechin de pluș)
22. Dinozaur (Dinozaur de pluș)
23. Unicorn (Unicorn de pluș)
24. Minnie Mouse (Minnie)
25. Pikachu
26. Tigger (Tigrișor)
27. Piglet (Purcel Winnie)
28. Eeyore
29. Simba
30. Bambi
31. Dumbo
32. Stitch (Lilo și Stitch)
33. Olaf
34. Minion (Minioni)
35. SpongeBob (Sponge Bob)
36. Garfield
37. Pantera roz (Pink Panther)
38. Iepure (Iepure de pluș)
39. Șoricel (Șoarece de pluș)
40. Crocodil (Crocodil de pluș)
41. Țestoasă (Broască țestoasă)
42. Cangur (Cangur de pluș)
43. Mișa (Ursulețul Mișa)
44. Cheburashka
45. Caracatiță (Caracatiță de pluș)
46. Lebădă (Lebădă de pluș)
47. Pui de leu (Leuț)

### K1505_01 – Numește un fruct sau o legumă pe care un copil o poate duce la școală ca gustare.
Granice: Orice fruct sau legumă întreagă sau tăiată, care se mănâncă crud sau fiert, ca gustare. Nu contează: sucuri, dulciuri, produse conservate, feluri de mâncare gătite și alimente care se pun pe pâine.
Osnovni popis: Măr; Banană; Portocală; Mandarină; Pară; Struguri; Prună; Piersică; Caisă; Cireșe; Căpșuni; Kiwi; Pepene galben; Pepene verde; Morcov; Castravete; Ardei gras; Roșie cherry; Ridiche; Țelină; Afine; Zmeură; Smochină; Porumb fiert
Novi:
1. Clementine
2. Lămâie
3. Grapefruit
4. Nectarină
5. Rodie
6. Mango
7. Ananas
8. Avocado
9. Cartof fiert (Cartof)
10. Roșie
11. Roșii
12. Salată (Salată verde)
13. Varză
14. Varză roșie
15. Conopidă
16. Broccoli
17. Dovlecel
18. Dovleac
19. Ceapă (Ceapă verde)
20. Usturoi
21. Praz
22. Gulie
23. Sfeclă (Sfeclă roșie)
24. Păstârnac
25. Mazăre
26. Fasole verde (Fasole)
27. Coacăze
28. Agrișe
29. Mure
30. Căpșune
31. Vișine
32. Gutui
33. Corcodușe
34. Nuci
35. Alune
36. Migdale
37. Stafide
38. Curmale
39. Ridiche neagră
40. Chimen
41. Dovleac copt
42. Mere uscate (Mere deshidratate)
43. Chips de mere
44. Kaki
45. Pomelo
46. Lime
47. Papaya
48. Fructul pasiunii (Maracuja)
49. Litchi
50. Cais

### K1506_01 – Numește un personaj dintr-o carte pentru copii (anii '70–'00) cunoscut în cel puțin două țări ale regiunii.
Granice: Personajul trebuie să apară într-o carte pentru copii; nu contează dacă a fost și în film sau desen animat. Nu se cer titlurile cărților, doar personajele.
Osnovni popis: Pinocchio; Pipi Șosețica; Micul Prinț; Winnie Pooh; Peter Pan; Alice; Heidi; Winnetou; Harry Potter; Mowgli; Tom Sawyer; Robinson Crusoe; Gulliver; Cipollino; Karlson
Novi:
1. Hansel și Gretel
2. Cenușăreasa
3. Scufița Roșie
4. Albă ca Zăpada
5. Frumoasa din pădurea adormită (Frumoasa adormită)
6. Rapunzel
7. Degețica
8. Mica Sirenă
9. Rățușca cea urâtă (Rățușca urâtă)
10. Soldățelul de plumb
11. Fetița cu chibrituri
12. Regina Zăpezii
13. Hainele cele noi ale împăratului (Împăratul)
14. Pălărierul Nebun
15. Căpitanul Hook (Hook)
16. Clopoțel (Tinker Bell)
17. Baloo
18. Bagheera
19. Shere Khan
20. Kaa
21. Dorothy (Doroty)
22. Vrăjitorul din Oz (Vrăjitorul)
23. Omul de tinichea
24. Sperietoarea
25. Leul fricos
26. Toto
27. Porcușorul Piglet (Piglet)
28. Tigrișor (Tigru)
29. Eeyore
30. Christopher Robin
31. Anne de la Green Gables (Anne Shirley)
32. Pollyanna
33. Tom Degețel
34. Capra cu trei iezi
35. Albinuța Maya (Maya)
36. Emil din Lönneberga (Emil)
37. Bambi
38. Habarnam
39. Neznaika
40. Huckleberry Finn (Huck Finn)
41. Oliver Twist
42. Cei trei mușchetari (D'Artagnan)
43. Robin Hood
44. Old Shatterhand
45. Sherlock Holmes
46. Doctor Watson (Watson)
47. Arsène Lupin
48. Prâslea cel Voinic (Prâslea)
49. Harap-Alb (Harap Alb)

### K1506_02 – Numește o activitate de vară practicată de copii (anii '70–'00) în cel puțin două țări ale regiunii.
Granice: Joc sau activitate în aer liber în vacanța de vară, făcută de copii în afara orelor de școală; nu contează locul (oraș, sat, mare, munte).
Osnovni popis: Fotbal pe stradă; Înot; Ciclism; Ascunselea; Șotron; Săritul coardei; Baba Oarba; Tabăra de vară; Pescuit; Patinaj cu rolele; Volei pe plajă; Săritul peste capră; Jocul cu bile; Prinsul broaștelor
Novi:
1. Baschet
2. Handbal
3. Badminton
4. Tenis de masă (Ping-pong)
5. Tenis
6. Leapșa
7. Hoții și vardiștii (De-a hoții și vardiștii)
8. Mijoc
9. Țurca
10. Castel de nisip (Castele de nisip)
11. Căsuță în copac (Colibă în copac)
12. Cățărat în copaci (Urcat în copaci)
13. Vacanță la bunici (Mers la bunici)
14. Cules de cireșe (Cules fructe)
15. Cules de ciuperci (Ciuperci)
16. Coroniță de flori (Împletit coronițe)
17. Zburat cu zmeul (Zmeu)
18. Scăldat în râu (Baie în râu)
19. Colecționat scoici (Scoici)
20. Prins fluturi
21. Prins licurici (Licurici)
22. Joacă prin băltoace (Joacă în ploaie)
23. Luptă cu apă (Bătaia cu apă)
24. Baloane cu apă (Baloane)
25. Bule de săpun (Baloane de săpun)
26. Ricoșeuri pe apă (Ricoșeu)
27. Furat de fructe (Furat de caise)
28. Foc de tabără (Seară la foc)
29. Drumeție (Excursie)
30. Camping
31. Trotinetă
32. Skateboard (Skate)
33. Mers pe cal (Călărit)
34. Mers cu barca (Plimbare cu barca)
35. Jocuri de cărți (Cărți de joc)
36. Table
37. Șah
38. Puzzle
39. Citit (Cititul)
40. Desenat cu creta (Desenat pe asfalt)
41. Abțibilduri (Colecționat abțibilduri)
42. Săritul pe elastic (Elastic)
43. Frisbee
44. Leagăn (Leagăne)
45. Tobogan (Tobogan de apă)
46. Surf (Surfing)
47. Canotaj
48. Hamac
49. Căutare de comori (Vânătoare de comori)
50. Fotbal pe plajă (Fotbal pe nisip)
51. Cinema în aer liber (Film în aer liber)
52. Piscină (Piscina)
53. Joacă în nisip
54. Cules de flori (Flori)
55. Plimbare cu căruța (Căruță)
56. Colecționat capace (Joc cu capace)

### K1601_01 – Numește mărci de smartphone vândute în Europa de Sud-Est.
Granice: Producători de telefoane mobile inteligente, actuali sau dispăruți, vânduți în cel puțin una dintre țările regiunii. Nu sisteme de operare, nu operatori de telefonie, nu accesorii.
Osnovni popis: Samsung; Apple; Huawei; Xiaomi; Nokia; Motorola; Sony; Google; OPPO; vivo; Honor; OnePlus; Realme; ASUS; LG; HTC; BlackBerry; Lenovo; ZTE; Alcatel; Wiko; Sony Ericsson
Novi:
1. Microsoft (Microsoft Lumia)
2. Siemens
3. Palm
4. Meizu
5. Tecno
6. Infinix
7. Allview
8. Evolio
9. E-Boda
10. Vodafone (Vodafone Smart)
11. Cubot
12. Doogee
13. Ulefone
14. Blackview
15. Umidigi
16. Fairphone
17. Nothing (Nothing Phone)
18. Sharp
19. Acer
20. Prestigio
21. Archos
22. Hisense
23. TCL
24. Vestel
25. General Mobile
26. Casper

### K1601_02 – Numește aplicații de plată mobilă sau aplicații bancare folosite în Europa de Sud-Est.
Granice: Aplicații pentru telefon ale băncilor sau ale serviciilor de plată, folosite în cel puțin una dintre țările regiunii. Nu site-uri web, nu cardurile fizice, nu portofelele.
Osnovni popis: Revolut; PayPal; Apple Pay; Google Pay; Samsung Pay; Wise; Skrill; Viva Wallet; BT Pay; George; maib mobile banking; ING Home'Bank; Payoneer
Novi:
1. BT Go (BT24)
2. Raiffeisen Smart Mobile (Raiffeisen)
3. MyBRD (BRD Mobile)
4. CEC Bank Mobile (CEC)
5. Alpha Bank Mobile (Alpha Web Banking)
6. Winbank (Piraeus)
7. Eurobank Mobile (Eurobank)
8. Vivid (Vivid Money)
9. N26
10. PayU
11. Libra Internet Bank (Libra Bank)
12. UniCredit Mobile (UniCredit)
13. OTP Smart (OTP Bank)
14. ePay.bg (ePay)
15. myPOS
16. Paysera
17. Victoriabank
18. Mobiasbanca
19. Moldindconbank
20. BKT Mobile (BKT)
21. Garmin Pay
22. Cosmote Pay
23. Neteller
24. Paysafecard (Paysafe)
25. Fibank
26. DSK Smart (DSK Bank)
27. UBB Mobile (UBB)
28. Alpha Pay

### K1603_01 – Numește un titlu de joc video (nu un personaj).
Granice: Orice epocă și orice platformă (PC, consolă, mobil); titlul jocului sau al seriei concrete. Nu personaje, nu console, nu companii.
Osnovni popis: Minecraft; Fortnite; FIFA; Grand Theft Auto; Call of Duty; Candy Crush; Angry Birds; Super Mario Bros.; Pokémon; The Sims; Counter-Strike; PUBG; The Witcher; Need for Speed; Mortal Kombat; Assassin's Creed; Resident Evil; Roblox; Pro Evolution Soccer; World of Warcraft; League of Legends; Half-Life; Among Us; Stardew Valley; Goat Simulator; Untitled Goose Game
Novi:
1. Tetris
2. Pac-Man (Pacman)
3. Doom
4. Quake
5. Wolfenstein (Wolfenstein 3D)
6. Duke Nukem (Duke Nukem 3D)
7. Age of Empires
8. Warcraft
9. StarCraft
10. Diablo
11. Command & Conquer (C&C)
12. Civilization
13. SimCity
14. Football Manager (Championship Manager)
15. Tomb Raider
16. Crash Bandicoot (Crash)
17. Spyro
18. Tekken
19. Street Fighter
20. Metal Gear Solid
21. Final Fantasy
22. The Legend of Zelda (Zelda)
23. Donkey Kong
24. Mario Kart
25. Sonic the Hedgehog (Sonic)
26. Rayman
27. Worms
28. Bomberman
29. Space Invaders
30. Prince of Persia
31. Colin McRae Rally (Colin McRae)
32. Gran Turismo
33. Forza Horizon (Forza)
34. Call of Duty: Modern Warfare (Modern Warfare)
35. Battlefield
36. Medal of Honor
37. Far Cry
38. Max Payne
39. Hitman
40. Red Dead Redemption (Red Dead)
41. God of War
42. The Last of Us
43. Uncharted
44. Skyrim (The Elder Scrolls V: Skyrim)
45. The Elder Scrolls (Elder Scrolls)
46. Fallout
47. Mass Effect
48. Dark Souls
49. Elden Ring
50. Cyberpunk 2077 (Cyberpunk)
51. Dota 2 (Dota)
52. Valorant
53. Overwatch
54. Apex Legends (Apex)
55. Rocket League
56. Clash of Clans
57. Clash Royale
58. Subway Surfers
59. Temple Run
60. Fruit Ninja
61. Plants vs. Zombies (Plants vs Zombies)
62. Cut the Rope
63. Flappy Bird
64. 2048
65. Pokémon GO (Pokemon Go)
66. Genshin Impact (Genshin)
67. Brawl Stars
68. Free Fire
69. Mobile Legends
70. Hay Day
71. FarmVille
72. Mafia Wars
73. Travian
74. OGame
75. Grepolis
76. Metin2
77. Silkroad Online (Silkroad)
78. Lineage II (Lineage)
79. Ragnarok Online (Ragnarok)
80. RuneScape
81. Terraria
82. Portal
83. Left 4 Dead
84. Team Fortress 2 (TF2)
85. Fall Guys
86. Dead by Daylight
87. Prince of Persia: The Sands of Time (Sands of Time)
88. Zuma
89. Bejeweled
90. Solitaire
91. Minesweeper
92. Pinball
93. Lemmings
94. Digger
95. Dangerous Dave
96. Arkanoid
97. Galaga

### K1604_01 – Numește un program de calculator sau o aplicație pe care o folosesc aproape toți oamenii din regiune.
Granice: Programe și aplicații instalate pe calculator sau telefon; nu sisteme de operare (de ex. Windows), nu site-uri web, nu jocuri.
Osnovni popis: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Google Chrome; Mozilla Firefox; WhatsApp; Viber; Skype; VLC Media Player; WinRAR; Adobe Acrobat Reader; Paint; Notepad; Microsoft Outlook; Microsoft Edge; Internet Explorer; Winamp; Adobe Photoshop; 7-Zip; Zoom; Thunderbird
Novi:
1. Facebook Messenger (Messenger)
2. Telegram
3. Instagram
4. Facebook
5. TikTok
6. Snapchat
7. YouTube
8. Spotify
9. Netflix
10. Google Maps
11. Waze
12. Gmail
13. Google Drive (Drive)
14. Google Docs (Docs)
15. Dropbox
16. Google Meet (Meet)
17. Microsoft Teams (Teams)
18. Slack
19. Discord
20. Signal
21. Shazam
22. Google Translate (Traducere Google)
23. Google Photos (Photos)
24. Google Calendar (Calendar)
25. Calculator
26. Microsoft Access (Access)
27. Microsoft OneNote (OneNote)
28. Foxit Reader (Foxit)
29. Total Commander
30. Norton Antivirus (Norton)
31. Kaspersky
32. Avast
33. AVG
34. Bitdefender
35. ESET NOD32 (NOD32)
36. Malwarebytes
37. CCleaner
38. Nero Burning ROM (Nero)
39. Media Player Classic (MPC)
40. Windows Media Player (Media Player)
41. PowerDVD
42. KMPlayer
43. uTorrent (µTorrent)
44. BitTorrent
45. TeamViewer
46. AnyDesk
47. Opera
48. Safari
49. Brave
50. Yahoo Messenger
51. ICQ
52. mIRC
53. MSN Messenger (Messenger MSN)
54. Windows Live Messenger (MSN)
55. Notepad++
56. Paint.NET
57. GIMP
58. Adobe Premiere (Premiere)
59. CorelDRAW (Corel)
60. AutoCAD
61. Canva
62. Bolt
63. Uber
64. Glovo
65. Wolt
66. Tazz
67. Foodpanda
68. eMAG
69. OLX
70. Revolut
71. Tinder
72. Pinterest
73. LinkedIn
74. Twitter
75. X
76. Google Search (Google)
77. Google Lens (Lens)
78. ChatGPT
79. Alexa
80. Camera (Cameră)
81. Ceas
82. WeChat
83. Line
84. Skype Lite

### K1605_01 – Numește un serial TV cunoscut în mai multe țări din Europa de Sud-Est.
Granice: Titlul unui serial TV, nu al unui film; seria trebuie să fi fost difuzată sau să fie cunoscută în cel puțin două țări din regiune; contează și titlul original.
Osnovni popis: Prietenii; Urzeala tronurilor; Dinastia; Dallas; Muhteșem Yüzyıl; Valea lupilor; Casa de Papel; Mr. Bean; Evadarea
Novi:
1. Breaking Bad
2. Lost
3. Dr. House (Doctor House)
4. Anatomia lui Grey (Grey's Anatomy)
5. Aventurile lui Sherlock (Sherlock)
6. The Walking Dead (Walking Dead)
7. Vikings (Vikingii)
8. Peaky Blinders
9. Stranger Things
10. Narcos
11. Dexter
12. Supernatural
13. Vampire Diaries (Jurnalele vampirilor)
14. Gossip Girl
15. Desperate Housewives (Neveste disperate)
16. Sex and the City
17. Bones (Oase)
18. CSI
19. NCIS
20. Mentalistul (The Mentalist)
21. 24
22. Fringe
23. Heroes (Eroii)
24. Smallville
25. Charmed (Vrăjitoare)
26. Buffy
27. Xena
28. Hercules
29. Baywatch
30. Alerta Malibu
31. Beverly Hills 90210 (Beverly Hills)
32. Santa Barbara
33. Falcon Crest
34. Rich Man, Poor Man (Rich Man Poor Man)
35. Maria Mercedes
36. Esmeralda
37. Rubi (Rubí)
38. Rosalinda
39. Kuzey Güney (Kuzey Guney)
40. Sultanul (Suleyman)
41. Ezel
42. Binbir Gece (Mii și una de nopți)
43. Fatmagül
44. Ruga
45. Ultimul Mohican
46. Hurricane
47. Ștefan cel Mare (Ștefan)
48. Capitan Planet (Captain Planet)
49. Patru în tango (4 in tango)
50. Pariu cu viața
51. Mă numesc Mihaela (Mihaela)
52. Familia
53. Tânăr și neliniștit (The Young and the Restless)
54. Cei Frumoși și Cutezători (The Bold and the Beautiful)
55. Dragoste și putere (Love and Power)
56. Lale Devri (Epoca lalelelor)
57. Ghost Whisperer
58. Cheers
59. The Big Bang Theory
60. Doctorul Quinn (Dr. Quinn)
61. Mac Gyver (MacGyver)
62. A-Team (Echipa A)
63. Cavalerul Roadster (Knight Rider)
64. Miami Vice
65. Columbo
66. Derrick
67. Rex (Comisarul Rex)
68. Kommissar Rex
69. Alarm für Cobra 11 (Cobra 11)
70. Poliția Cobra 11
71. Walker, Texas Ranger (Walker)
72. Hercule Poirot (Poirot)
73. Miss Marple
74. Cabinet de avocat
75. Seinfeld
76. Familia Simpson (Simpsonii)
77. Vacanța Mare
78. Il Commissario Montalbano (Comisarul Montalbano)
79. Fiicele lui Prince (Fiicele)
80. Telenovela

### K1605_02 – Numește un canal TV sau o televiziune din Europa de Sud-Est.
Granice: Numele unui canal sau al unui post de televiziune (nu al unui post de radio); contează și canalele internaționale care emit în regiune; nu contează programele.
Osnovni popis: Pro TV; Antena 1; TVR 1; Prima TV; Kanal D; bTV; Nova; BNT 1; Alpha; ANT1; Mega Channel; Star Channel; ERT; Skai; Top Channel; Klan TV; Euronews; Eurosport; Jurnal TV; Moldova 1
Novi:
1. Antena 3
2. Kanal 2
3. Digi 24 (Digi24)
4. Digi Sport
5. Digi World
6. Look TV
7. Realitatea TV (Realitatea)
8. România TV (Romania TV)
9. B1 TV (B1)
10. TVR 2
11. TVR 3
12. TVR Moldova
13. Acasă TV (Acasă)
14. Pro Cinema
15. Pro X
16. Happy Channel
17. Antena Stars
18. Kiss TV
19. Etno TV
20. Național TV (National TV)
21. Publika TV (Publika)
22. Canal 2
23. Canal 3
24. Prime TV (Prime)
25. TV8
26. Bulgaria ON AIR
27. bTV Action
28. bTV Comedy
29. bTV Cinema
30. Diema
31. Diema Family
32. Kino Nova
33. RING
34. BNT 2
35. BNT 3
36. Evrokom
37. Skat
38. Planeta TV
39. TV7
40. Open TV (Open)
41. Action 24
42. Epsilon
43. ERT2
44. ERT3
45. Cosmote TV
46. Nova Sports (Novasports)
47. Vizion Plus
48. RTSH
49. Report TV
50. News24
51. ABC News Albania (ABC News)
52. Ora News
53. Top News
54. A2 CNN
55. RTK
56. Tring
57. Fax News
58. Euronews Albania
59. Discovery Channel (Discovery)
60. National Geographic
61. Animal Planet
62. Cartoon Network
63. Disney Channel
64. Nickelodeon
65. Minimax
66. Boomerang
67. MTV
68. VH1
69. CNN
70. BBC World News (BBC)
71. Eurosport 2
72. HBO
73. Cinemax
74. AXN
75. Fox
76. Fox Life
77. TLC
78. History Channel (History)
79. Comedy Central
80. Film Now
81. Film Cafe
82. Dolce Sport
83. Telekom Sport
84. Prima Sport
85. Digi Life

### K1606_01 – Numește un tip de înșelătorie sau atac informatic online.
Granice: Tipuri generale cu nume (de ex. phishing), nu nume de viruși concreți, nu cazuri individuale și nu escrocherii ale unei singure firme.
Osnovni popis: phishing; malware; ransomware; spyware; troian; atac DDoS; schemă Ponzi; escrocherie sentimentală; fraudă cu plata în avans; pharming; smishing; vishing; cryptojacking; atac man-in-the-middle; skimming; keylogger; atac prin forță brută; rețea Wi-Fi falsă
Novi:
1. spam
2. înșelătorie prin e-mail (e-mail fraudulos)
3. fraudă bancară (fraudă cu cardul)
4. furt de identitate (furt de date)
5. spoofing (falsificare identitate)
6. virus informatic (virus)
7. vierme informatic (vierme)
8. adware
9. botnet (rețea botnet)
10. fals suport tehnic (suport tehnic fals)
11. înșelătorie la achiziții online (magazin online fals)
12. înșelătorie cu bilete (bilete false)
13. înșelătorie cu închirieri (chirii false)
14. înșelătorie cu loteria (loterie falsă)
15. înșelătorie cu moștenire (moștenire falsă)
16. scrisoare nigeriană (scam nigerian)
17. înșelătorie cu investiții (investiții false)
18. fraudă cu criptomonede (criptomonede false)
19. înșelătorie cu împrumuturi (credit fals)
20. înșelătorie cu locuri de muncă (job fals)
21. înșelătorie de dating (catfishing)
22. sextorsiune (șantaj sexual)
23. șantaj online (șantaj)
24. cyberbullying (hărțuire online)
25. deepfake
26. site fals (site clonat)
27. atac SQL injection (SQL injection)
28. cross-site scripting (XSS)
29. înșelătorie cu cod QR (quishing)
30. spear phishing (phishing țintit)
31. înșelătorie cu colete (colet fals)
32. înșelătorie cu cardurile cadou (carduri cadou)
33. ghicitor de parole (spargere de parole)
34. ingineria socială (inginerie socială)
35. leak de date (scurgere de date)
36. breșă de date (data breach)
37. înșelătorie cu facturi false (factură falsă)
38. card clonat (clonare card)
39. SIM swapping (schimbare SIM)
40. înșelătorie telefonică „Alo, sunt nepotul” (înșelătorie cu nepotul)
41. înșelătorie cu poliția (polițist fals)
42. înșelătorie cu banca (angajat de bancă fals)

### K1702_01 – Numește un joc, un concurs sau un stand tipic pentru un târg sau hram din sat.
Granice: Jocuri, concursuri sau standuri tipice târgurilor și hramurilor din satele regiunii; nu parcuri de distracții din orașe și nu mâncare sau băuturi.
Osnovni popis: tombolă; tragere la țintă; carusel; vată de zahăr; roata norocului; cursa în sac; tragere în frânghie; aruncarea inelului; spargerea ulciorului; trântă
Novi:
1. Rățuște pescuit (Pescuit de rățuște)
2. Cățărat pe stâlp (Stâlp înuns)
3. Căruța cu cai (Plimbare cu căruța)
4. Plimbare cu calul (Plimbare cu poneiul)
5. Lupta cu pernele (Luptă cu perne)
6. Spargere de oale (Spargerea oalelor)
7. Păcănele
8. Aruncatul potcoavelor (Potcoave)
9. Aruncat cu săgeți (Darts)
10. Pescuit de peștișori (Peștișori)
11. Joc cu bile (Bile)
12. Lovituri de pedeapsă (Penalty)
13. Concurs de mâncat plăcinte (Mâncat plăcinte)
14. Concurs de mâncat pepene (Mâncat pepene)
15. Concurs de tăiat lemne (Tăiat lemne)
16. Concurs de cosit (Cosit)
17. Concurs de arat (Arat)
18. Concurs de călărit (Cursă de cai)
19. Fugi cu oul în lingură (Oul în lingură)
20. Alergare în trei picioare (Cursă în trei picioare)
21. Lupte de oi (Lupta berbecilor)
22. Concurs de gătit (Gătit)
23. Concurs de cântat (Cântat)
24. Concurs de dans (Dans)
25. Concurs de dansuri populare (Dans popular)
26. Concurs de portul popular (Port popular)
27. Concurs de costume (Costume)
28. Concurs de frumusețe (Miss)
29. Teatru de păpuși (Păpuși)
30. Marionete
31. Stand cu jucării (Jucării)
32. Ceramică
33. Obiecte din lemn (Lemn)
34. Țesături
35. Covoare
36. Cojoace (Cojoc)
37. Ouă încondeiate
38. Icoane
39. Lumânări
40. Baloane
41. Tir cu arcul (Arc)
42. Fotbal pe masă (Foosball)
43. Biliard
44. Teniș de masă (Ping-pong)
45. Tras de funie (Tragere de funie)
46. Doborât sticle (Doboară sticlele)
47. Spărgerea balonului (Sparge baloane)
48. Tobogan gonflabil (Saltea gonflabilă)
49. Casă gonflabilă
50. Trambulină
51. Trenuleț
52. Roata mare (Roata panoramică)
53. Stand de fotografie (Fotografie)
54. Fotograf ambulant (Fotograf)
55. Ghicitor
56. Ghicitoare
57. Chiromant
58. Ghicit în palmă (Chiromanție)
59. Ghicit în cafea (Cafea)
60. Ghicit în cărți (Cărți)

### K1703_01 – Numește o treabă de primăvară în grădină sau pe câmp, făcută în sud-estul Europei
Granice: Activități agricole sau de grădină specifice primăverii (semănat, plantat, arat, tăiat, udat etc.); nu recoltarea și nu lucrările de iarnă sau de vară
Osnovni popis: Arat; Semănat; Plantat cartofi; Săpat; Udat; Sădit pomi; Prășit; Tăiatul viei; Tăiatul pomilor; Stropit pomii; Îngrășat solul; Greblat; Altoit pomi; Repicat răsaduri
Novi:
1. Pregătit solul (Pregătirea solului)
2. Fertilizat (Fertilizare)
3. Împrăștiat gunoi (Gunoi de grajd)
4. Curățat grădina (Curățatul grădinii)
5. Strâns frunze (Greblat frunze)
6. Tăiat crengi (Curățat pomii)
7. Văruit pomii (Văruit)
8. Dezgropat via
9. Legatul viței (Legat via)
10. Plantat viță (Plantat viță de vie)
11. Pus răsaduri (Plantat răsaduri)
12. Răsădit
13. Răsădit roșii (Plantat roșii)
14. Semănat porumb
15. Semănat floarea-soarelui
16. Semănat grâu de primăvară (Semănat grâu)
17. Semănat orz
18. Semănat ovăz
19. Semănat sfeclă
20. Semănat ceapă
21. Plantat ceapă
22. Plantat usturoi
23. Semănat morcov
24. Semănat ridichi
25. Semănat mazăre
26. Semănat fasole
27. Semănat dovleac
28. Plantat castraveți
29. Semănat salată
30. Semănat flori
31. Plantat flori
32. Plantat trandafiri
33. Plantat arbori
34. Plantat pomi (Plantat pomi fructiferi)
35. Tăiat gazon (Cosit iarba)
36. Semănat gazon (Gazon)
37. Ierbicidat (Erbicidat)
38. Mușuroit
39. Sădit cartofi
40. Dat cu sulfat (Stropit cu sulfat)
41. Tratamente împotriva dăunătorilor (Tratamente)
42. Apărat de îngheț (Protecție împotriva înghețului)
43. Fumigat livada (Fumuri)
44. Montat sere
45. Montat solarii (Solarii)
46. Întins folie (Folie)
47. Montat sistem de irigat (Irigații)
48. Pregătit răsadnițe (Răsadniță)
49. Pus semințe la încolțit (Încolțit semințe)
50. Cultivat
51. Lucrat pământul
52. Discuit
53. Grăpat
54. Mânat vitele la pășune (Ieșit cu vitele)
55. Ieșit cu oile (Mânat oile)
56. Tuns oile
57. Îngrijit mieii (Miei)
58. Albine (Albinărit)
59. Scos stupii
60. Curățat stupii
61. Cules de urzici (Urzici)
62. Cules de leurdă (Leurdă)
63. Cules de ștevie (Ștevie)
64. Cules de păpădie (Păpădie)

### K1704_01 – Numește un tip de afacere sau instituție care, de regulă, este închis în zilele de sărbătoare legală în majoritatea țărilor regiunii.
Granice: Tip de loc (de ex. bancă, școală), nu un anumit magazin sau o anumită instituție; trebuie să fie închis de sărbători în cel puțin trei țări ale regiunii.
Osnovni popis: Bănci; Școli; Universități; Primării; Tribunale; Oficii poștale; Biblioteci; Notariate; Bursa de valori; Birouri de cadastru
Novi:
1. Judecătorii (Judecătorie)
2. Curți de apel (Curte de apel)
3. Parchete (Parchet)
4. Prefecturi (Prefectură)
5. Consilii județene (Consiliu județean)
6. Ministere (Minister)
7. Agenții fiscale (Fiscul)
8. Fisc (Administrație financiară)
9. Casă de pensii (Casa de pensii)
10. Casa de asigurări de sănătate (Casa de sănătate)
11. Registrul comerțului
12. Starea civilă
13. Serviciul de evidență a populației (Evidența populației)
14. Permise auto (Serviciul permise)
15. Birou de înmatriculări (Înmatriculări)
16. Agenție de ocupare (Șomaj)
17. Consulate (Consulat)
18. Ambasade (Ambasadă)
19. Grădinițe (Grădiniță)
20. Colegii (Colegiu)
21. Institute de cercetare (Institut)
22. Muzee (Muzeu)
23. Teatre (Teatru)
24. Opere (Operă)
25. Filarmonici (Filarmonică)
26. Cinematografe (Cinema)
27. Agenții imobiliare (Agenție imobiliară)
28. Agenții de asigurări (Asigurări)
29. Case de schimb valutar (Casă de schimb)
30. Birouri de avocați (Cabinet de avocat)
31. Camere de comerț (Camera de comerț)
32. Casa de bilete

### K1705_01 – Numește un cadou material pe care îl primesc tinerii căsătoriți de la invitați la nuntă în această regiune. Nu contează banii sau ritualul de a le prinde de haine, doar obiectele și cadourile concrete.
Granice: 
Osnovni popis: Bani în plic; Set de cafea; Set de pahare de cristal; Set de farfurii; Set de prosoape; Lenjerie de pat; Covor; Plapumă; Electrocasnic; Tablou; Vază; Tacâmuri de argint; Ibric de cafea; Monede de aur
Novi:
1. Ceas (Ceasuri)
2. Set de tigăi (Tigăi)
3. Set de oale (Oale)
4. Fier de călcat
5. Frigider
6. Cuptor cu microunde (Microunde)
7. Robot de bucătărie (Robot)
8. Blender
9. Storcător
10. Espressor
11. Fierbător
12. Prăjitor de pâine (Prăjitor)
13. Uscător de păr (Uscător)
14. Televizor (TV)
15. Tablou pictat
16. Pendulă
17. Oglindă
18. Lampă
19. Veioză
20. Candelabru
21. Lustră
22. Perdele
23. Draperii
24. Cuvertură
25. Pernă (Perne)
26. Saltea
27. Cearceafuri (Cearceaf)
28. Fețe de pernă (Față de pernă)
29. Fețe de masă (Față de masă)
30. Șervete (Șervețele)
31. Halat de baie (Halat)
32. Set de baie
33. Covoraș de baie (Covor de baie)
34. Preș
35. Bijuterii
36. Aur (Bijuterii de aur)
37. Lanț de aur (Lănțișor de aur)
38. Brățară de aur (Brățară)
39. Inel de aur (Inel)
40. Cercei de aur (Cercei)
41. Colier de aur (Colier)
42. Medalion
43. Cruciuliță (Cruce)
44. Icoană
45. Biblie
46. Candelă
47. Mobilă (Mobilier)
48. Fotolii (Fotoliu)
49. Canapea
50. Masă
51. Scaune
52. Dulap
53. Comodă
54. Noptiere
55. Pat
56. Dormitor
57. Sufragerie
58. Bucătărie
59. Mașină (Autoturism)
60. Apartament
61. Casă
62. Teren
63. Calculator
64. Laptop
65. Tabletă
66. Telefon
67. Aparat foto
68. Sistem audio (Boxe)
69. Trusă de scule (Trusă)
70. Bormașină
71. Bicicletă
72. Grătar
73. Set de tăvi (Tăvi)
74. Vase de bucătărie (Vase)
75. Set de linguri (Linguri)
76. Cuțite (Set de cuțite)
77. Ceainic
78. Cristal
79. Pahare
80. Pahare de vin
81. Cupe
82. Carafă
83. Decantor
84. Statuete (Statuetă)
85. Album foto (Album)
86. Ceas de perete

### K1706_01 – Numește un fel de haină, încălțăminte sau accesoriu pe care oamenii le poartă toamna pe vreme răcoroasă sau ploioasă în această regiune.
Granice: Haine, încălțăminte și accesorii purtate toamna pe vreme răcoroasă sau ploioasă; nu contează materialul, prețul sau dacă sunt tradiționale; nu se numără umbrelele de soare, costumele de baie sau alimentele.
Osnovni popis: Geacă; Pardesiu; Pulover; Cardigan; Hanorac; Fular; Șal; Căciulă; Mănuși; Cizme; Umbrelă; Impermeabil; Vestă; Cojoc; Pălărie de pâslă; Ciorapi de lână; Galoșe; Bocanci; Haină de piele; Basma
Novi:
1. Poncho
2. Jachetă
3. Geacă de ploaie (Geacă impermeabilă)
4. Geacă de piele
5. Palton
6. Sacou
7. Pulover gros
8. Bluză cu mâneci lungi (Bluză)
9. Jerseu
10. Cămașă cu mânecă lungă (Cămașă)
11. Cămașă de flanel (Flanel)
12. Blugi (Jeans)
13. Pantaloni lungi (Pantaloni)
14. Colanți
15. Botine
16. Pantofi închiși (Pantofi)
17. Teniși (Adidași)
18. Mănuși de piele
19. Beretă
20. Pălărie
21. Șapcă
22. Glugă
23. Mantie
24. Scurtă
25. Scurtă de blugi
26. Bundă
27. Bundiță
28. Laibăr
29. Cojocel
30. Pieptar
31. Suman
32. Mantaua de ploaie (Manta de ploaie)
33. Manta
34. Geacă de puf
35. Fleece
36. Softshell
37. Geacă de vânt
38. Pantaloni de ploaie
39. Costum de ploaie
40. Salopetă
41. Mocasini
42. Pantofi sport
43. Opinci

### K1801_01 – Numește cluburi de fotbal cunoscute pentru tricourile lor roșii
Granice: Orice club din orice țară al cărui tricou principal este în mare parte roșu; nu contează tricourile de rezervă, cluburile cu tricou alb-negru sau albastru-roșu unde roșul nu domină
Osnovni popis: Manchester United; Liverpool; Arsenal; Bayern München; Benfica Lisabona; Olympiacos Pireu; CSKA Sofia; Spartak Moscova
Novi:
1. Lokomotiv Moscova
2. Sparta Praga
3. Union Berlin
4. Nottingham Forest
5. SC Braga
6. Mainz 05
7. Kaiserslautern
8. Partizani Tirana (Partizani)
9. Standard Liège
10. Bayer Leverkusen
11. Flamengo
12. Gençlerbirliği
13. Toluca

### K1801_02 – Numește cluburi de fotbal din străinătate în care au jucat jucători celebri din Albania, Bulgaria, Grecia, Moldova sau România
Granice: Doar cluburi din afara țării jucătorului; jucătorul trebuie să fi jucat efectiv pentru club; nu se acceptă cluburi din Europa de Sud-Est în care jucătorul a evoluat la el acasă
Osnovni popis: Real Madrid; FC Barcelona; Chelsea; Inter Milano; Tottenham Hotspur; Manchester United; Fiorentina; Parma; PSV Eindhoven; Fulham; Brescia; CSKA Moscova; Sheffield Wednesday
Novi:
1. Juventus (Juve)
2. AS Roma (Roma)
3. AC Milan (Milan)
4. Lazio
5. Galatasaray
6. Olympique Marseille (Marseille)
7. Celtic
8. Aston Villa
9. VfB Stuttgart (Stuttgart)
10. Sporting Lisabona
11. Valencia
12. Atlético Madrid
13. Bayer Leverkusen
14. AS Monaco
15. Newcastle United
16. West Ham United
17. Espanyol
18. Napoli
19. Atalanta
20. Benfica Lisabona
21. Werder Bremen
22. Borussia Dortmund
23. Arsenal
24. Manchester City
25. Leicester City
26. Bologna
27. Ajax Amsterdam
28. Feyenoord
29. Cagliari
30. Paris Saint-Germain (PSG)
31. Real Mallorca
32. Hertha Berlin
33. Eintracht Frankfurt
34. Spartak Moscova
35. 1. FC Köln
36. 1. FC Nürnberg
37. Cesena
38. Kuban Krasnodar

### K1802_01 – Numește o competiție de fotbal (campionat, cupă sau competiție europeană) din România, Moldova, Bulgaria, Grecia sau Albania.
Granice: Contează competițiile oficiale ale cluburilor sau ale federațiilor naționale, actuale sau istorice; nu contează competițiile de juniori, de femei sau amicalele.
Osnovni popis: Liga Campionilor; Liga 1; Cupa României; Liga Europei; Super League; Cupa Greciei; Divizia Națională; Kategoria Superiore; Parva liga; Cupa Bulgariei; Cupa Moldovei; Cupa Albaniei; Supercupa României; Liga 2; Liga 3; Conference League; Kategoria e Parë; Cupa Balcanică
Novi:
1. Cupa Ligii
2. Supercupa Greciei
3. Supercupa Bulgariei
4. Supercupa Moldovei
5. Supercupa Albaniei
6. Cupa Intertoto
7. Cupa Cupelor
8. Cupa UEFA
9. Liga Națională
10. Divizia A
11. Divizia B
12. Liga 4
13. Liga a II-a
14. Divizia A (Moldova)
15. Vtora liga
16. Cupa Sovietică
17. Cupa României (istorică)
18. Super Liga Greciei
19. Superleague 2
20. Football League Greciei
21. Kategoria e Dytë
22. Cupa Ligii Greciei
23. Campionatul Național
24. Cupa Campionilor Europeni
25. Liga Campionilor UEFA
26. Cupa Regelui

### K1803_01 – Numește o mâncare sau o băutură pe care fanii o consumă la meciurile de fotbal din România, Moldova, Bulgaria, Grecia sau Albania.
Granice: Contează produsele pe care fanii le mănâncă sau beau la meci sau în fața stadionului. Nu contează numele restaurantelor, lanțurile de fast-food și mărcile de firmă.
Osnovni popis: Bere; Semințe de floarea-soarelui; Floricele de porumb; Covrigi; Mici; Hot dog; Covrigi cu susan; Suvlaki; Kebab; Șaorma; Țuică; Rakija; Burek; Ceai fierbinte
Novi:
1. Cafea
2. Pizza
3. Sandviș
4. Cârnați la grătar (Cârnăciori)
5. Koulouri
6. Tiropita
7. Ouzo
8. Tsipouro
9. Cola
10. Apă minerală (Apă)
11. Vin fiert
12. Vin
13. Boza
14. Ayran
15. Qofte
16. Banitsa (Banița)
17. Kebapche (Chebap)
18. Kyufte (Chiftea)
19. Alune (Arahide)
20. Fistic
21. Semințe de dovleac
22. Vodcă
23. Băuturi energizante
24. Ceai
25. Gogoși
26. Mămăligă
27. Pâine cu cârnat

### K1803_02 – Numește un obiect pe care fanii îl poartă, țin în mână sau aduc la meciurile de fotbal din România, Moldova, Bulgaria, Grecia sau Albania.
Granice: Contează obiectele folosite pentru a susține echipa: haine, steaguri, accesorii, instrumente și pancarte. Nu contează biletele, echipamentul jucătorilor și numele echipelor.
Osnovni popis: Tricou; Fular; Steag; Șapcă; Pancartă; Tobă; Cască; Hanorac; Fumigenă; Megafon; Insignă; Bandană
Novi:
1. Eșarfă de club
2. Fanion
3. Pirotehnică (Bengale)
4. Confetti
5. Trompetă (Vuvuzela)
6. Tamburină
7. Fluier
8. Tifo (Coregrafie)
9. Pelerină de ploaie
10. Umbrelă
11. Căciulă
12. Mască
13. Balaclava
14. Ochelari de soare
15. Vopsea de față (Pictură pe față)
16. Brățară
17. Jachetă
18. Binoclu
19. Pernă de stadion
20. Clopot
21. Pătură
22. Rucsac

### K1804_01 – Numește o țară care a jucat cel puțin un meci la un turneu final al Cupei Mondiale de fotbal (echipa masculină)
Granice: Contează echipele naționale care au jucat măcar un meci în turneul final, indiferent de anul sau de rezultatul lor. Nu contează calificările ratate și echipele de club.
Osnovni popis: Brazilia; Argentina; Germania; Italia; Franța; Anglia; Spania; Olanda; Portugalia; Belgia; Croația; Uruguay; Mexic; Statele Unite; Japonia; Elveția; Danemarca; Suedia; Polonia; România; Bulgaria; Grecia; Coreea de Sud; Coreea de Nord; Australia; Arabia Saudită; Iran; Maroc; Senegal; Nigeria; Camerun; Ghana; Coasta de Fildeș; Africa de Sud; Tunisia; Algeria; Egipt; Norvegia; Uniunea Sovietică; Rusia; Serbia; Iugoslavia; Cehia; Cehoslovacia; Ungaria; Turcia; Austria; Irlanda; Scoția; Țara Galilor; Irlanda de Nord; Columbia; Chile; Peru; Ecuador; Paraguay; Bolivia; Costa Rica; Honduras; El Salvador; Haiti; Cuba; Jamaica; Trinidad și Tobago; Canada; Panama; Noua Zeelandă; Republica Democrată Congo; Angola; Togo; Qatar; Irak; Kuweit; China; Slovenia; Slovacia; Bosnia și Herțegovina
Novi:
1. Ucraina
2. Islanda
3. Israel
4. Emiratele Arabe Unite
5. Indonezia
6. Germania de Est
7. Serbia și Muntenegru
8. Capul Verde
9. Curaçao
10. Iordania
11. Uzbekistan
12. Indiile Olandeze de Est

### K1804_02 – Numește un fotbalist care a fost căpitanul echipei naționale de fotbal a unei țări
Granice: Trebuie să fi fost căpitan la meciuri oficiale ale echipei naționale mari (nu la juniori sau la echipele de tineret). Antrenorii, echipele de club și căpitanii de la alte sporturi nu contează.
Osnovni popis: Gheorghe Hagi; Hristo Stoichkov; Theodoros Zagorakis; Lorik Cana; Luka Modrić; Diego Maradona; Franz Beckenbauer; Lionel Messi; Cristiano Ronaldo; Iker Casillas; Zinedine Zidane; Bobby Moore; Dino Zoff; Fabio Cannavaro; Harry Kane; Robert Lewandowski; Ferenc Puskás; Nemanja Vidić
Novi:
1. Gianluigi Buffon
2. Sergio Ramos
3. Philipp Lahm
4. Lothar Matthäus
5. Steven Gerrard
6. David Beckham
7. Paolo Maldini
8. Carles Puyol
9. Didier Deschamps
10. Cafu
11. Dunga
12. Raúl
13. Oliver Kahn
14. Michael Ballack
15. Bastian Schweinsteiger
16. Peter Schmeichel
17. Roy Keane
18. Hugo Lloris
19. Virgil van Dijk
20. Johan Cruyff
21. Thiago Silva
22. Son Heung-min
23. Park Ji-sung
24. Makoto Hasebe
25. Alan Shearer
26. John Terry
27. Bryan Robson
28. Daniel Passarella
29. Javier Mascherano
30. Diego Godín
31. Rafael Márquez
32. Carlos Valderrama
33. Cuauhtémoc Blanco
34. Dimitar Berbatov
35. Ivelin Popov
36. Gheorghe Popescu
37. Dorinel Munteanu
38. Cristian Chivu
39. Mirel Rădoi
40. Giorgos Karagounis
41. Kostas Katsouranis
42. Sokratis Papastathopoulos
43. Vasilis Torosidis
44. Ansi Agolli
45. Alexandru Epureanu
46. Stiliyan Petrov

### K1806_01 – Numește o driblare sau o fentă cu mingea din fotbal.
Granice: Tehnici individuale cu mingea, executate de un jucător; nu reguli, nu tactici, nu formații.
Osnovni popis: Tunel; Bicicletă; Panenka; Rabona; Cruyff; Ruletă; Foarfeca; Elastico; Sombrero; Pedala; Călcâi; Tăietura
Novi:
1. Hocus pocus
2. Fenta Maradona (Maradona turn)
3. Fenta Matthews
4. Lambretta
5. Curcubeu (Rainbow flick)
6. Sombrerito
7. Croqueta
8. Drag-back (Tragere înapoi)
9. Fentă de corp
10. Fentă de șut
11. Step over
12. Fenta Okocha

### K1904_01 – Numește alergători și sprinteri cunoscuți în Europa de Sud-Est.
Granice: Atleți reali la probe de alergare (sprint, garduri, semifond, fond, maraton) din AL, BG, GR, MD sau RO; activi sau foști; nu sărituri și aruncări.
Osnovni popis: Gabriela Szabo; Ekaterini Thanou; Spyridon Louis; Costas Kenteris; Ionela Tîrlea; Ivet Lalova-Collio; Luiza Gega
Novi:
1. Doina Melinte
2. Maricica Puică
3. Paula Ivan
4. Violeta Beclea-Szekely (Violeta Szekely)
5. Lidia Șimon
6. Constantina Diță
7. Voula Patoulidou
8. Fani Halkia
9. Stylianos Kyriakides
10. Vania Stambolova
11. Tezdzhan Naimova
12. Petya Pendareva
13. Klodiana Shala

### K1904_02 – Numește locuri unde oamenii merg să înoate în Europa de Sud-Est.
Granice: Tipuri de locuri (de ex. piscină, mare, lac), nu piscine, plaje sau ape cu nume concrete; valabil pentru toată regiunea.
Osnovni popis: piscină; mare; lac; râu; plajă; strand; aquapark; bazin termal; carieră inundată; lagună
Novi:
1. iaz
2. golf
3. ștrand cu apă sărată
4. izvor termal
5. baie termală
6. lac de acumulare
7. baraj
8. deltă
9. piscină olimpică
10. plajă sălbatică
11. estuar
12. liman
13. lac glaciar
14. cascadă
15. baltă
16. insulă
17. lac sărat
18. lac vulcanic

### K1905_01 – Numește un jucător de baschet cunoscut în toată Europa de Sud-Est.
Granice: Orice jucător real de baschet, din orice ligă sau naționalitate; nu se acceptă cluburi, antrenori sau echipe naționale.
Osnovni popis: Michael Jordan; LeBron James; Kobe Bryant; Stephen Curry; Shaquille O'Neal; Magic Johnson; Giannis Antetokounmpo; Luka Dončić; Dirk Nowitzki; Nikola Jokić; Dražen Petrović; Vlade Divac; Peja Stojaković; Larry Bird; Hakeem Olajuwon; Kareem Abdul-Jabbar; Manu Ginóbili; Vassilis Spanoulis; Tony Parker; Nikola Vučević; Yao Ming; Dennis Rodman
Novi:
1. Toni Kukoč
2. Dino Rađa
3. Dejan Bodiroga
4. Nikos Galis
5. Nick Calathes
6. Kostas Papanikolaou
7. Theodoros Papaloukas
8. Dimitris Diamantidis
9. Giorgos Printezis
10. Kostas Sloukas
11. Sofoklis Schortsanitis
12. Pau Gasol
13. Marc Gasol
14. Ricky Rubio
15. Goran Dragić
16. Jusuf Nurkić
17. Bogdan Bogdanović
18. Nikola Peković
19. Ivica Zubac
20. Tim Duncan
21. Allen Iverson
22. Wilt Chamberlain
23. Bill Russell
24. Scottie Pippen
25. Charles Barkley
26. Karl Malone
27. John Stockton
28. Kevin Durant
29. Victor Wembanyama
30. Kevin Garnett
31. Dwyane Wade
32. Derrick Rose
33. Russell Westbrook
34. James Harden
35. Anthony Davis
36. Gheorghe Mureșan
37. Georgi Glouchkov
38. Giannis Bourousis
39. Nikos Zisis
40. Nikola Mirotić
41. Sasha Vujačić
42. Vladimir Radmanović
43. Dražen Dalipagić

### K2001_01 – Numește un pește care trăiește sălbatic în râurile, lacurile sau marea din Europa de Sud-Est.
Granice: Peștii de acvariu nu contează; contează doar speciile care trăiesc liber în natură.
Osnovni popis: Crap; Știucă; Păstrăv; Biban; Somn; Șalău; Sturion; Hamsie; Scrumbie; Calcan; Mreană; Chefal; Clean; Lipan; Morun; Rechin
Novi:
1. Caras
2. Plătică
3. Scobar
4. Cega
5. Oblete
6. Babușcă
7. Avat
8. Țipar
9. Zglăvoc
10. Stavrid
11. Lufar
12. Barbun
13. Dorada
14. Biban de mare
15. Guvid
16. Gingirică
17. Sardină
18. Păstrăv curcubeu
19. Păstrăv fântână
20. Văduviță
21. Mihalț
22. Bibanul-soare
23. Roșioară
24. Lin
25. Păstrugă
26. Lostriță
27. Pietrar
28. Cernușcă
29. Boarță
30. Anghilă
31. Șprot
32. Cambulă
33. Levrek
34. Merluciu
35. Zargan
36. Păstrăv de pârâu

### K2001_02 – Numește un mamifer mic sălbatic care poate fi văzut în grădini sau parcuri din Europa de Sud-Est.
Granice: Doar mamifere mici și sălbatice; fără păsări și fără animale de companie.
Osnovni popis: Arici; Veveriță; Cârtiță; Șobolan; Șoarece de casă; Șoarece de câmp; Iepure; Liliac; Popândău; Jder
Novi:
1. Nevăstuică
2. Dihor
3. Hermelină
4. Pârș
5. Pârș de alun
6. Chițcan
7. Chițcan de casă
8. Chițcan de apă
9. Hârciog
10. Șoarece de pădure
11. Șoarece pitic
12. Șobolan de apă
13. Orbete

### K2003_01 – Numește o pasăre care trăiește pe lacuri, râuri sau bălți, nu pe mare.
Granice: Păsări de apă dulce (rațe, lebede, gâște, stârci și altele). Nu păsări marine și nu păsări de coastă.
Osnovni popis: Rață mare; Lebădă mută; Gâscă cenușie; Stârc cenușiu; Egretă mare; Cormoran mare; Lișiță; Cufundar mare; Rață cârâitoare; Buhai de baltă
Novi:
1. Lebădă cântătoare
2. Lebădă mică
3. Gârliță mare
4. Gârliță mică
5. Rață mică
6. Rață lingurar
7. Rață sulițar
8. Rață fluierătoare
9. Rață roșie
10. Rață cu moț
11. Rață cu cap castaniu
12. Stârc roșu
13. Stârc galben
14. Stârc de noapte
15. Stârc purpuriu
16. Stârc de cireadă
17. Egretă mică
18. Lopătar
19. Țigănuș
20. Pelican comun
21. Pelican creț
22. Corcodel mare
23. Corcodel mic
24. Corcodel cu gât negru
25. Găinușă de baltă
26. Cormoran mic
27. Pescăraș albastru
28. Barză neagră

### K2003_02 – Numește o pasăre care trăiește pe malul mării, pe coastă sau deasupra apei sărate.
Granice: Pescăruși, chire și alte păsări de coastă și de mare. Nu păsări care trăiesc doar pe apă dulce.
Osnovni popis: Pescăruș argintiu; Pescăruș râzător; Chiră; Pescăruș mediteranean; Corcodel; Pescăruș mic; Chirighiță; Furtunar
Novi:
1. Pescăruș pontic
2. Pescăruș cu picioare galbene
3. Pescăruș negru
4. Pescăruș cu cap negru
5. Pescăruș de Audouin
6. Pescăruș cu cioc subțire
7. Chiră mică
8. Chiră de mare
9. Chiră cu cioc lung
10. Cormoran moțat
11. Furtunar mediteranean
12. Scoicar
13. Piciorong
14. Nagâț
15. Ploier argintiu

### K2004_02 – Numește o maimuță sau o maimuță antropoidă care poate fi văzută într-o grădină zoologică din regiune.
Granice: Orice specie de maimuță sau de antropoid dintr-o grădină zoologică este corectă; lemurii nu contează.
Osnovni popis: cimpanzeu; gorilă; orangutan; babuin; gibon; macacul rhesus; mandril; capucin; bonobo; siamang; uistiță; colobus; langur; mangabei; macacul magot
Novi:
1. macac
2. macacul japonez
3. macacul cu coadă de porc
4. macacul cu coadă de leu
5. maimuța-păianjen
6. maimuța-urlătoare
7. tamarin
8. saki
9. maimuța-veveriță
10. cercopitec verde
11. cercopitec
12. gelada
13. guereza
14. gibon cu mâini albe
15. gibon cu obraji galbeni
16. nasalis
17. maimuța proboscis
18. uakari
19. tamarin-leu
20. tamarin-leu auriu
21. gibon negru

### K2005_01 – Numește un fluture sau o molie care trăiește în natură în această regiune.
Granice: Specie sau tip cunoscut de fluture ori molie, care trăiește în natură în cel puțin una dintre țările regiunii (AL, BG, GR, MD, RO). Nu se acceptă nume de genuri sau familii, nici insecte din colecții sau din case.
Osnovni popis: Fluturele-de-varză; Fluturele-pav; Fluturele-rândunică; Fluturele-lămâiță; Fluturele-amiral; Fluturele-urzicii; Fluturele-albastru; Fluturele-Apollo; Capul-de-mort; Fluturele-doliu
Novi:
1. Fluturele-colibri
2. Fluturele ciulinului
3. Păunul-de-noapte
4. Fluturele sidefat
5. Fluturele-oleandrului

### K2006_01 – Numește o rasă de cal sau de ponei.
Granice: Orice rasă de cal sau ponei, inclusiv cele cunoscute din alte țări ale regiunii; nu contează măgari, catâri, hibrizi sau termeni generali precum „cal de tracțiune”.
Osnovni popis: Arab; Pur-sânge englez; Shetland; Lipițan; Andaluz; Percheron; Haflinger; Welsh; Frizian; Huțul; Quarter Horse; Pindos; Skyros
Novi:
1. Lusitano
2. Hanovrian
3. Oldenburg
4. Holsteiner
5. Trakehner
6. Mustang
7. Appaloosa
8. Paint
9. Clydesdale
10. Shire
11. Suffolk Punch
12. Ardenez
13. Camargue
14. Fiord
15. Islandez
16. Connemara
17. Exmoor
18. Dartmoor
19. Highland
20. Falabella
21. Akhal-Teke
22. Don
23. Orlov
24. Budionnîi
25. Nonius
26. Gidran
27. Furioso
28. Kladruber
29. Morgan
30. Tennessee Walking
31. Criollo
32. Paso Fino
33. Marwari
34. Karabakh
35. Tesalian
36. Pinia
37. Noriker
38. Murgese
39. Pleven
40. Cal de Bucovina

### K2101_01 – Numește un pom fructifer care crește în Europa de Sud-Est.
Granice: Pomi care dau fructe comestibile; arbuști cu fructe (mur, zmeur, coacăz) și pomi cu nuci sau alune nu contează.
Osnovni popis: Măr; Păr; Cireș; Prun; Vișin; Cais; Piersic; Gutui; Smochin; Măslin; Lămâi; Portocal; Dud; Corn; Zarzăr; Nespola
Novi:
1. Corcoduș
2. Rodiu
3. Kaki
4. Mandarin
5. Grapefruit
6. Lime
7. Nectarin
8. Scoruș
9. Sorb
10. Jujubier
11. Măr sălbatic
12. Păr sălbatic
13. Gutui japonez

### K2102_01 – Numește o plantă care crește de la sine pe câmpuri, pe marginea drumurilor sau în grădini.
Granice: Plante sălbatice care apar nesemănate pe câmpuri, pe marginea drumurilor sau în grădini; nu flori cultivate și nu flori de pajiște.
Osnovni popis: Păpădie; Urzică; Măcriș; Lobodă; Pălămidă; Pătlagină; Ciulin; Mac; Volbură; Pir târâtor; Coada-calului; Brușturele; Mușețel; Traista-ciobanului; Știr; Coada-șoricelului
Novi:
1. Cicoare
2. Pelin
3. Albăstrea
4. Rocoină
5. Troscot
6. Susai
7. Scai
8. Costrei
9. Iarba-grasă
10. Sunătoare
11. Podbal
12. Urzică moartă
13. Trifoi
14. Lucernă
15. Cuscută
16. Măselariță
17. Mătrăgună
18. Muștar sălbatic
19. Tătăneasă

### K2104_01 – Numește un cactus sau o plantă suculentă ținută ca plantă de casă.
Granice: Plantă cu frunze sau tulpini groase care stochează apă, cultivată în casă, pe pervaz sau în ghiveci; plantele de grădină și tufele sălbatice nu contează.
Osnovni popis: Aloe vera; Crassula ovata; Opuntia; Schlumbergera; Echeveria; Kalanchoe; Agave; Echinocactus grusonii; Haworthia; Mammillaria; Echinopsis; Lithops; Euphorbia milii
Novi:
1. Sansevieria (Limba soacrei)
2. Zamioculcas
3. Gasteria
4. Sedum
5. Sempervivum (Iarba surdului)
6. Cereus
7. Ferocactus
8. Rhipsalis
9. Stapelia
10. Aeonium
11. Graptopetalum
12. Pachyphytum
13. Sedum morganianum (Coada măgarului)
14. Euphorbia trigona
15. Gymnocalycium
16. Parodia
17. Astrophytum
18. Senecio rowleyanus (Mărgele)
19. Hatiora
20. Aloe arborescens
21. Portulacaria afra
22. Echinocereus
23. Rebutia
24. Cleistocactus
25. Epiphyllum
26. Crăciuniță
27. Cactusul de Paște

### K2106_01 – Numește o boabă moale, comestibilă, care se mănâncă proaspătă sau se folosește la dulceață.
Granice: Fructe mici și moi, nu nuci sau semințe cu coajă tare; nu se pun în categoria fructelor de arbore cu coajă tare.
Osnovni popis: Căpșună; Zmeură; Mură; Afină; Coacăz; Agrișă; Strugure; Cătină; Merișor
Novi:
1. Fragă (Fragă de pădure)
2. Dudă
3. Aronia
4. Soc (Boabe de soc)
5. Coacăz negru
6. Coacăz roșu
7. Goji
8. Zmeură neagră
9. Caprifoi albastru
10. Ribes

### K2106_02 – Numește un arbust folosit în Europa de Sud-Est pentru garduri vii sau ca plantă ornamentală în grădini.
Granice: Arbuști, nu arbori; trebuie să fie plantat în garduri sau ca decorativ în grădini, nu doar crescut în pădure.
Osnovni popis: Liliac; Trandafir; Cimișir; Ligustru; Forsițiu; Hortensie; Lavandă; Oleandru; Camelie; Păducel; Porumbar; Lemn câinesc
Novi:
1. Tuia
2. Mahonia
3. Cotoneaster
4. Pirocanta
5. Spirea
6. Weigela
7. Deutzia
8. Buddleja
9. Hibiscus
10. Iasomie
11. Gutui japonez
12. Pittosporum
13. Laur
14. Laur cireș
15. Mirt
16. Bougainvillea
17. Tisă
18. Scumpie
19. Caprifoi
20. Rosmarin

### K2202_01 – Numește un astronom sau un explorator al spațiului care s-a născut sau a lucrat în Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Persoană reală, născută sau activă în cel puțin una dintre aceste țări. Nu sunt admise personaje fictive, instituții sau astronomi și cosmonauți care nu au legătură cu regiunea.
Osnovni popis: Hermann Oberth; Dumitru Prunariu; Aristarh din Samos; Aleksandar Aleksandrov; Georgi Ivanov; Meton din Atena
Novi:
1. Nicolae Donici
2. Nicolae Coculescu
3. Constantin Pârvulescu
4. Spiru Haret
5. Victor Anestin
6. Vladimir Shkodrov
7. Nikola Bonev
8. Euctemon

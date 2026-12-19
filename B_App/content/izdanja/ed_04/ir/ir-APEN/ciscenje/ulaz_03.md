# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga APEN

Igra: Interrail liga APEN – igrači iz regije (IT, CH (Tessin), MT, SM, VA); odgovori na talijanskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na talijanskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-APEN\ciscenje\izlaz_03.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K1301_01 – Cita il titolo di un film o di una serie TV di spionaggio, con agenti segreti o spie come protagonisti.
Granice: Conta solo il titolo di un film o di una serie TV; i soli nomi dei personaggi (per esempio James Bond o Jason Bourne) non contano, così come libri, fumetti e videogiochi.
Osnovni popis: Mission: Impossible; Agente 007 – Casino Royale; Skyfall; Spectre; Agente 007 – Dalla Russia con amore; Homeland; Killing Eve; The Americans; Kingsman – Secret Service; The Bourne Identity; Nikita; Spy Game – Gioco di spie; La talpa; La spia che venne dal freddo; Il prigioniero; Agente Carter
Novi:
1. Licenza di uccidere (Agente 007 - Licenza di uccidere; Dr. No)
2. Missione Goldfinger (Agente 007 - Missione Goldfinger; Goldfinger)
3. Thunderball - Operazione tuono
4. Si vive solo due volte
5. Al servizio segreto di Sua Maestà
6. Una cascata di diamanti
7. Vivi e lascia morire
8. La spia che mi amava
9. Moonraker - Operazione spazio
10. Solo per i tuoi occhi
11. Octopussy - Operazione piovra
12. GoldenEye
13. Il domani non muore mai
14. Il mondo non basta
15. La morte può attendere
16. Quantum of Solace
17. No Time to Die (Non c'è tempo per morire)
18. Mr. & Mrs. Smith
19. True Lies
20. Salt
21. Atomica bionda (Atomic Blonde)
22. Jason Bourne
23. The Bourne Supremacy (Il mito di Bourne)
24. The Bourne Ultimatum
25. Austin Powers
26. Johnny English
27. Agente Smart - Casino totale (Get Smart)
28. Spy
29. Il ponte delle spie
30. Alias
31. Chuck
32. Burn Notice
33. Operazione U.N.C.L.E.
34. Organizzazione U.N.C.L.E.
35. Red
36. The Night Manager
37. Slow Horses
38. Jack Ryan
39. Spy Kids
40. Kingsman - Il cerchio d'oro
41. Intrigo internazionale
42. Notorious - L'amante perduta
43. Ronin
44. Munich
45. Agente Cody Banks

### K1302_01 – Cita un essere magico o fantastico che compare in fiabe o leggende.
Granice: Sono validi solo creature o esseri magici o fantastici (es. streghe, orchi, fate, draghi), non personaggi umani, animali comuni né personaggi concreti di una singola storia.
Osnovni popis: strega; orco; fata; drago; gigante; nano; gnomo; folletto; lupo mannaro; troll; elfo; sirena; mago; diavolo; ninfa; ondina; basilisco; befana; Krampus; Tatzelwurm
Novi:
1. vampiro
2. zombie
3. fantasma
4. unicorno
5. fenice
6. centauro
7. minotauro
8. sfinge
9. idra
10. grifone
11. pegaso
12. cerbero
13. chimera
14. ciclope
15. spirito
16. genio
17. tritone
18. satiro
19. fauno
20. driade
21. naiade
22. silfide
23. banshee
24. leprechaun
25. goblin
26. yeti
27. kraken
28. uomo nero
29. babau
30. monaciello
31. janas
32. arpia
33. gorgone
34. medusa
35. golem
36. kobold
37. demone
38. lamia
39. massariol
40. anguane

### K1303_01 – Cita una sitcom o una serie comica che è andata in onda in Italia, San Marino, Malta o nel Canton Ticino.
Granice: Solo serie comiche con l'umorismo al centro; no drama, no telenovele, no programmi di attualità o telegiornali.
Osnovni popis: Friends; The Big Bang Theory; I Simpson; How I Met Your Mother; Seinfeld; Frasier; Mr. Bean; Casa Vianello; Due uomini e mezzo; Cheers; Happy Days; Modern Family; Boris; Camera Café
Novi:
1. Willy, il principe di Bel-Air (Willy)
2. Tutti amano Raymond
3. Scrubs
4. I Griffin
5. Futurama
6. South Park
7. Parks and Recreation
8. The Office
9. Brooklyn Nine-Nine
10. New Girl
11. 2 Broke Girls
12. Will & Grace
13. La tata
14. Una famiglia del terzo tipo
15. Tre cuori in affitto
16. I Cesaroni
17. Fawlty Towers
18. Il mio amico Arnold
19. Mork & Mindy
20. Tre nipoti e un maggiordomo
21. Alf
22. Genitori in blue jeans
23. Otto sotto un tetto
24. Benson
25. Vicini troppo vicini
26. Casa Keaton
27. Dharma & Greg
28. Becker
29. The IT Crowd
30. Taxi
31. M*A*S*H
32. I Robinson
33. Fuller House
34. Blackadder
35. Un ciclone in famiglia

### K1303_02 – Cita una soap opera o una telenovela di lunga durata che è stata trasmessa in Italia, San Marino, Malta o nel Canton Ticino.
Granice: Solo serie drammatiche a puntate lunghe, quotidiane o settimanali; non sitcom, non serie a stagione unica e non film.
Osnovni popis: Beautiful; Dallas; Dynasty; Un posto al sole; Centovetrine; Sentieri; Santa Barbara; Incantesimo
Novi:
1. Il Segreto
2. Terra Nostra
3. Vivere
4. Il Paradiso delle signore
5. Tempesta d'amore
6. Rosa selvaggia
7. Anche i ricchi piangono
8. Manuela
9. Topazio
10. Febbre d'amore
11. Una vita
12. Agrodolce
13. La Squadra
14. Rosalinda
15. Marimar
16. Cristal
17. Terra amara
18. Daydreamer
19. Melrose Place
20. Falcon Crest
21. Beverly Hills 90210
22. Sunset Beach
23. Kassandra
24. Veronica il volto dell'amore
25. Le tre rose di Eva
26. Cuori rubati
27. Esmeralda
28. Teresa
29. General Hospital
30. Capitol
31. Il secolo magnifico

### K1304_01 – Cita un mostro, un assassino, uno spirito o un altro cattivo di un film horror.
Granice: Solo personaggi o creature di film horror; non attori, non titoli di film e non cattivi di altri generi.
Osnovni popis: Dracula; Frankenstein; Freddy Krueger; Uomo lupo; Mummia; Nosferatu; Jason Voorhees; Michael Myers; Chucky; Pennywise; Samara; Sadako; Ghostface; Cenobita; Xenomorfo; Leatherface; Annabelle; Candyman; Pazuzu; Mostro della laguna nera
Novi:
1. Zombie
2. Vampiro
3. Fantasma
4. Hannibal Lecter
5. Norman Bates
6. Jigsaw (Puzzle)
7. Carrie
8. Kayako
9. Babadook
10. Valak
11. La Cosa (The Thing)
12. Damien
13. Art the Clown
14. Christine
15. Jack Torrance
16. La Llorona
17. Demogorgon
18. Vecna
19. Slender Man
20. Wendigo
21. Gremlins
22. Pamela Voorhees

### K1304_02 – Cita una saga cinematografica composta da almeno tre film.
Granice: Film collegati tra loro (sequel, prequel, stessi personaggi) con almeno tre titoli; non singoli film e non serie TV.
Osnovni popis: Star Wars; Il Padrino; Il signore degli anelli; Harry Potter; 007; Indiana Jones; Ritorno al futuro; Matrix; Terminator; Jurassic Park; Pirati dei Caraibi; Mission: Impossible; Fast & Furious; Rocky; Die Hard; Toy Story; Shrek; Il Re Leone; Alien; Scream; Ocean's; Mad Max
Novi:
1. Il pianeta delle scimmie
2. Rambo
3. Halloween
4. Venerdì 13
5. Nightmare
6. Saw - L'enigmista (Saw)
7. Hunger Games
8. Twilight
9. Lo Hobbit
10. Le cronache di Narnia
11. X-Men
12. Spider-Man
13. Il cavaliere oscuro (Batman)
14. Avengers
15. Iron Man
16. Captain America
17. Transformers
18. L'era glaciale
19. Cattivissimo me
20. Una notte da leoni
21. American Pie
22. Scary Movie
23. Karate Kid
24. Predator
25. Robocop
26. Arma letale
27. Beverly Hills Cop
28. Men in Black
29. Austin Powers
30. Ghostbusters
31. Resident Evil
32. Final Destination
33. Paranormal Activity
34. The Conjuring
35. Insidious
36. Jumanji
37. Star Trek
38. Pantera Rosa
39. John Wick
40. Bad Boys
41. Rush Hour
42. Madagascar
43. Kung Fu Panda
44. Dragon Trainer
45. Cars
46. Fantozzi
47. Amici miei
48. Don Camillo
49. Lo chiamavano Trinità (Trinità)
50. Trilogia del dollaro
51. Mamma ho perso l'aereo
52. High School Musical
53. Hellraiser
54. Underworld
55. Maze Runner
56. Divergent
57. Step Up
58. Cinquanta sfumature
59. Taken

### K1305_01 – Cita una supermodella o un'icona di stile conosciuta in tutto il mondo.
Granice: Persone famose come modelle o per il loro stile personale; non stilisti, non marchi e non personaggi di una sola nazione.
Osnovni popis: Naomi Campbell; Kate Moss; Cindy Crawford; Claudia Schiffer; Linda Evangelista; Christy Turlington; Heidi Klum; Gisele Bündchen; Bella Hadid; Gigi Hadid; Monica Bellucci; Carla Bruni; Isabella Rossellini; Jerry Hall; Twiggy; Iman; Audrey Hepburn; Grace Kelly; Brigitte Bardot; Veruschka; Ines de la Fressange; Elle Macpherson; Adriana Lima
Novi:
1. Cara Delevingne
2. Kendall Jenner
3. Kaia Gerber
4. Irina Shayk
5. Miranda Kerr
6. Candice Swanepoel
7. Karlie Kloss
8. Rosie Huntington-Whiteley
9. Tyra Banks
10. Eva Herzigová
11. Helena Christensen
12. Stephanie Seymour
13. Alessandra Ambrosio
14. Kate Upton
15. Emily Ratajkowski
16. Jean Shrimpton
17. Lauren Hutton
18. Paulina Porizkova
19. Tatjana Patitz
20. Nadja Auermann
21. Marilyn Monroe
22. Jacqueline Kennedy
23. Lady Diana
24. Grace Jones
25. Sophia Loren
26. Gina Lollobrigida
27. Catherine Deneuve
28. Jane Birkin
29. Rihanna
30. Zendaya
31. Kate Middleton
32. Victoria Beckham
33. Bianca Jagger
34. Carmen Dell'Orefice
35. Alek Wek
36. Waris Dirie
37. Natalia Vodianova
38. Doutzen Kroes
39. Lara Stone
40. Joan Smalls
41. Winnie Harlow
42. Hailey Bieber
43. Ashley Graham
44. Janice Dickinson
45. Cheryl Tiegs
46. Penelope Tree

### K1306_01 – Cita una serie televisiva o un cartone animato per bambini, di qualsiasi epoca.
Granice: Titoli di serie o cartoni animati pensati per un pubblico infantile, anche anime o serie straniere trasmesse in Italia, Svizzera o Malta; no film, no programmi per adulti, no singoli episodi.
Osnovni popis: Heidi; I Puffi; Sesamo apriti; Dragon Ball; Sailor Moon; Pippi Calzelunghe; Remì; UFO Robot Goldrake; Calimero; Pimpa; Le avventure di Pinocchio; Ulisse 31; Winx Club; Doraemon; Kiss Me Licia; Mila e Shiro; Gigi la trottola; Gli Orsetti del cuore
Novi:
1. Barbapapà
2. Peppa Pig
3. Masha e Orso
4. Bing
5. Bluey
6. PJ Masks
7. Paw Patrol
8. Dora l'esploratrice
9. SpongeBob
10. Tom & Jerry
11. Looney Tunes
12. Pokémon
13. Digimon
14. Holly e Benji
15. Lady Oscar
16. Candy Candy
17. Mazinga Z
18. Capitan Harlock
19. Conan il ragazzo del futuro
20. Anna dai capelli rossi
21. Georgie
22. Lupin III
23. Lassie
24. Snorky
25. Teletubbies
26. Pingu
27. Thomas e i suoi amici
28. Bob Aggiustatutto
29. Winnie the Pooh
30. L'ape Maia
31. Vicky il vichingo
32. Kimba
33. Jeeg Robot d'acciaio
34. Gatto Felix
35. Snoopy
36. Scooby-Doo
37. Braccio di Ferro
38. Tartarughe Ninja
39. Power Rangers
40. He-Man
41. Gli Antenati
42. Geronimo Stilton
43. Ben 10
44. Phineas e Ferb
45. Hannah Montana
46. Violetta
47. Art Attack
48. Il mio piccolo pony
49. Siamo fatti così
50. Gormiti
51. I Cavalieri dello Zodiaco
52. Thunderbirds
53. Flipper

### K1401_01 – Cita una cantante solista donna famosa in uno dei paesi della regione.
Granice: Solo cantanti femminili che lavorano da solista; non contano gruppi né cantanti uomini. Vale qualsiasi paese della regione.
Osnovni popis: Laura Pausini; Mina; Giorgia; Elisa; Ornella Vanoni; Gianna Nannini; Patty Pravo; Raffaella Carrà; Malika Ayane; Annalisa; Irene Grandi; Carmen Consoli; Sophie Hunger; Ira Losco; Chiara; Valentina Monetta; Milva
Novi:
1. Alessandra Amoroso
2. Emma Marrone
3. Noemi
4. Nina Zilli
5. Francesca Michielin
6. Arisa
7. Fiorella Mannoia
8. Loredana Bertè
9. Alice
10. Anna Oxa
11. Gigliola Cinquetti
12. Iva Zanicchi
13. Rita Pavone
14. Caterina Caselli
15. Orietta Berti
16. Nada
17. Marcella Bella
18. Donatella Rettore
19. Alexia
20. Paola Turci
21. Elodie
22. Madame
23. Levante
24. Gaia
25. Nilla Pizzi
26. Mia Martini
27. Anna Tatangelo
28. Spagna
29. Sabrina Salerno
30. Mara Sattei
31. Angelina Mango
32. Ariete
33. Rose Villain
34. Anna Pepe
35. Cristina D'Avena
36. Giusy Ferreri
37. Dolcenera
38. Fiordaliso
39. Tosca
40. Stefanie Heinzmann
41. Sina
42. Beatrice Egli
43. Melanie Oesch
44. Destiny Chukunyere
45. Michela Pace
46. Moira Delia
47. Senhit
48. Claudette Pace
49. Lys Assia

### K1402_01 – Cita uno strumentista famoso in tutto il mondo (violinista, pianista, chitarrista o altro strumentista) nato in Italia o in Svizzera.
Granice: Conta solo chi suona come esecutore; non conta chi è solo compositore, direttore d'orchestra o cantante. Non contano i gruppi.
Osnovni popis: Niccolò Paganini; Maurizio Pollini; Paolo Fresu; Ludovico Einaudi; Arturo Benedetti Michelangeli; Uto Ughi; Salvatore Accardo; Stefano Bollani; Enrico Rava; Giovanni Allevi; Mario Brunello; Irène Schweizer; Maurice Steger; Giovanni Sollima; Thomas Demenga
Novi:
1. Giuseppe Tartini
2. Severino Gazzelloni
3. Danilo Rea
4. Franco D'Andrea
5. Enrico Pieranunzi
6. Enrico Dindo
7. Heinz Holliger
8. Emmanuel Pahud
9. Fabio Biondi
10. Massimo Quarta
11. Daniel Humair
12. Pierre Favre
13. Giovanni Bottesini
14. Andrea Lucchesini
15. Roberto Fabbriciani
16. Michele Campanella
17. Bruno Canino
18. Gianluigi Trovesi
19. Bruno Giuranna
20. Giovanni Battista Viotti
21. Pietro Locatelli
22. George Gruntz

### K1403_01 – Cita uno stile di ballo (da sala, popolare, da discoteca o da palcoscenico) noto in più paesi della regione.
Granice: Vale un ballo con nome proprio (stile o danza) noto in più paesi della regione. Non valgono termini generici come "ballo liscio", "ballo di gruppo" o "danza popolare".
Osnovni popis: Valzer; Tango; Polka; Mazurka; Tarantella; Foxtrot; Charleston; Swing; Rumba; Salsa; Samba; Cha-cha-cha; Mambo; Bachata; Balletto; Can-can; Twist; Flamenco; Quadriglia; Minuetto; Bolero; Break dance; Hip hop; Ländler; Furlana; Saltarello; Pizzica; Rock'n'roll; Galop; Gavotta
Novi:
1. Danza del ventre
2. Hula
3. Lindy hop
4. Boogie-woogie
5. Jive
6. Paso doble
7. Merengue
8. Lambada
9. Kizomba
10. Reggaeton
11. Macarena
12. Valzer viennese
13. Quickstep
14. Sirtaki
15. Schottische
16. Giga
17. Sarabanda
18. Monferrina
19. Tammurriata
20. Ballu tundu
21. Jazz dance
22. Tip tap
23. Street dance
24. Voguing
25. Dancehall
26. Twerk
27. Danza contemporanea
28. Danza irlandese
29. Capoeira
30. Zouk
31. Cumbia
32. Conga
33. Limbo
34. Rock acrobatico
35. Hully gully
36. Madison
37. Shake
38. Country line dance
39. Trescone
40. Contraddanza
41. Pavana
42. Allemanda
43. Courante

### K1404_01 – Cita un oggetto che si porta con sé a un festival all'aperto (campeggio, abbigliamento o accessori).
Granice: Conta solo oggetti che chi partecipa porta con sé, come attrezzatura da campeggio, vestiti e accessori; non contano cibo, bevande, biglietti, documenti e nomi di marche.
Osnovni popis: Tenda; Sacco a pelo; Materassino; Torcia; Poncho; Stivali di gomma; Crema solare; Cappello; Occhiali da sole; Borraccia; Zaino; Power bank; Tappi per le orecchie; Ombrello; Sedia pieghevole; Fornello da campo; Coltellino multiuso; Bandana; Repellente per insetti; Carta igienica; Nastro adesivo; Sacco per i rifiuti; Telo in microfibra; Scarpe da trekking; Pile; Salviettine umidificate
Novi:
1. Kit di pronto soccorso
2. Cerotti
3. Ciabatte
4. Impermeabile
5. Felpa
6. Pantaloncini
7. Lucchetto
8. Marsupio
9. Giacca a vento
10. Calzini di ricambio
11. Cuffie antirumore
12. Lanterna
13. Cuscino
14. Coperta
15. Asciugamano
16. Spazzolino
17. Caricabatterie
18. Gazebo
19. Amaca
20. Macchina fotografica
21. Borsa a tracolla
22. Sandali
23. Infradito
24. Ventaglio
25. Tappetino
26. Fazzoletti
27. Gel disinfettante
28. Portafoglio
29. Smartphone
30. Cappello di paglia
31. Picchetti
32. Martello per tenda
33. Fascia per capelli
34. Caricatore solare

### K1405_01 – Cita un cantante d'opera famoso.
Granice: Solo cantanti di musica lirica (tenori, baritoni, bassi, soprani, mezzosoprani) di qualsiasi epoca e nazionalità; non cantanti pop o leggeri, né direttori d'orchestra.
Osnovni popis: Luciano Pavarotti; Enrico Caruso; Maria Callas; Plácido Domingo; Andrea Bocelli; Cecilia Bartoli; Mirella Freni; Renata Tebaldi; Beniamino Gigli; Mario Del Monaco; Franco Corelli; Joan Sutherland; Montserrat Caballé; Renée Fleming; Anna Netrebko; Jonas Kaufmann; Juan Diego Flórez; Katia Ricciarelli; Angela Gheorghiu; Leo Nucci; Ruggero Raimondi; Tito Gobbi; Carlo Bergonzi; Ettore Bastianini; Giacomo Lauri-Volpi; Adelina Patti; Nellie Melba; Fëdor Chaliapin; Francesco Tamagno; Rolando Villazón; Joseph Calleja; Mariella Devia; Cecilia Gasdia
Novi:
1. José Carreras
2. Giuseppe Di Stefano
3. Tito Schipa
4. Ezio Pinza
5. Alfredo Kraus
6. Giulietta Simionato
7. Fiorenza Cossotto
8. Marilyn Horne
9. Leontyne Price
10. Birgit Nilsson
11. Kiri Te Kanawa
12. Jessye Norman
13. Dmitri Hvorostovsky
14. Bryn Terfel
15. Piotr Beczała
16. Roberto Alagna
17. Ferruccio Furlanetto
18. Nicolai Ghiaurov
19. Cesare Siepi
20. Renato Bruson
21. Piero Cappuccilli
22. Samuel Ramey
23. Elisabeth Schwarzkopf
24. Edita Gruberová
25. Diana Damrau
26. Sonya Yoncheva
27. Elina Garanča
28. Joyce DiDonato
29. Natalie Dessay
30. Pretty Yende
31. Vittorio Grigolo
32. Francesco Meli
33. Marcelo Álvarez
34. Salvatore Licitra
35. Mario Lanza
36. Lauritz Melchior
37. Jussi Björling
38. Fritz Wunderlich
39. Dietrich Fischer-Dieskau
40. Magda Olivero
41. Rosa Ponselle
42. Luisa Tetrazzini
43. Titta Ruffo
44. Renata Scotto
45. Raina Kabaivanska
46. Daniela Dessì
47. Barbara Frittoli
48. Anna Moffo
49. Michele Pertusi
50. Ambrogio Maestri
51. Oreste Kirkop
52. Boris Christoff
53. Mattia Battistini
54. Lina Cavalieri
55. Kathleen Ferrier
56. Christa Ludwig
57. Thomas Hampson
58. Miriam Gauci

### K1406_01 – Cita musicisti famosi che sono morti giovani, tra i 20 e i 39 anni.
Granice: Conta solo chi è morto a 20–39 anni; non contano i musicisti morti più anziani, né i gruppi, né chi è morto in età infantile.
Osnovni popis: Jimi Hendrix; Janis Joplin; Jim Morrison; Kurt Cobain; Amy Winehouse; Wolfgang Amadeus Mozart; Tupac Shakur; Bob Marley; Buddy Holly; Sid Vicious; Brian Jones; Ian Curtis; Jeff Buckley; Franz Schubert; Notorious B.I.G.; Avicii; Vincenzo Bellini; Giovanni Battista Pergolesi
Novi:
1. Ritchie Valens
2. Layne Staley
3. Keith Moon
4. John Bonham
5. Gram Parsons
6. Bon Scott
7. Randy Rhoads
8. Cliff Burton
9. Stevie Ray Vaughan
10. Otis Redding
11. Sam Cooke
12. Aaliyah
13. Selena
14. Lisa Left Eye Lopes
15. Mac Miller
16. Juice WRLD
17. XXXTentacion
18. Lil Peep
19. Pop Smoke
20. Michael Hutchence
21. Jim Croce
22. Nick Drake
23. Tim Buckley
24. Robert Johnson
25. Hank Williams
26. Patsy Cline
27. Eddie Cochran
28. Karen Carpenter
29. Andy Gibb
30. Charlie Parker
31. Clifford Brown
32. Bix Beiderbecke
33. Frédéric Chopin
34. Felix Mendelssohn
35. Georges Bizet
36. Luigi Tenco
37. Rino Gaetano
38. Fred Buscaglione
39. Hillel Slovak
40. Paul Kossoff
41. Tommy Bolin
42. Pete Ham
43. Shannon Hoon

### K1501_01 – Cita un pittore famoso studiato durante le lezioni di arte.
Granice: Pittori di qualsiasi epoca e nazionalità; non scultori né architetti (opere pittoriche contano anche se l'autore è noto per altro)
Osnovni popis: Leonardo da Vinci; Michelangelo; Raffaello; Tiziano; Caravaggio; Botticelli; Giotto; Giovanni Bellini; Tintoretto; Paolo Veronese; Canaletto; Morandi; Modigliani; Piero della Francesca; Masaccio; Andrea Mantegna; Giuseppe Arcimboldo; Van Gogh; Monet; Renoir; Cézanne; Gauguin; Matisse; Picasso; Dalí; Chagall; Magritte; Mondrian; Kandinsky; Klee; Ferdinand Hodler; Giovanni Segantini; Klimt; Munch; Rembrandt; Vermeer; Rubens; Bruegel; Dürer; Goya; Velázquez; El Greco; Bosch; Frida Kahlo; Edward Hopper; Warhol; Pollock; Rothko
Novi:
1. Giorgione
2. Antonello da Messina
3. Cimabue
4. Duccio di Buoninsegna
5. Beato Angelico
6. Filippo Lippi
7. Paolo Uccello
8. Lorenzo Lotto
9. Correggio
10. Parmigianino
11. Pontormo
12. Bronzino
13. Guido Reni
14. Annibale Carracci
15. Artemisia Gentileschi
16. Tiepolo
17. Guardi
18. Hayez
19. Fattori
20. Boccioni
21. Giacomo Balla
22. Carrà
23. Severini
24. De Chirico
25. Burri
26. Lucio Fontana
27. Guttuso
28. Boldini
29. Pellizza da Volpedo
30. Manet
31. Degas
32. Pissarro
33. Sisley
34. Toulouse-Lautrec
35. Seurat
36. Courbet
37. Delacroix
38. Géricault
39. Jacques-Louis David
40. Ingres
41. Rousseau
42. Turner
43. Constable
44. Gainsborough
45. Caspar David Friedrich
46. Holbein
47. Cranach
48. Böcklin
49. Vallotton
50. Cuno Amiet
51. Giovanni Giacometti
52. Frans Hals
53. Jan van Eyck
54. Poussin
55. Watteau
56. Fragonard
57. Murillo
58. Zurbarán
59. Miró
60. Braque
61. Léger
62. Duchamp
63. Max Ernst
64. Egon Schiele
65. Kokoschka
66. Franz Marc
67. Kirchner
68. Otto Dix
69. Basquiat
70. Lichtenstein
71. Keith Haring
72. De Kooning
73. Hockney
74. Francis Bacon
75. Lucian Freud
76. Georgia O'Keeffe
77. Tamara de Lempicka
78. Diego Rivera
79. Botero
80. Hokusai
81. Malevič (Malevich)
82. Mattia Preti
83. Giuseppe Calì
84. Emvin Cremona
85. Sophie Taeuber-Arp

### K1502_01 – Cita un materiale o uno strumento usato nell'ora di arte a scuola.
Granice: Conta ciò che si usa per disegnare, dipingere o plasmare in classe; non contano opere d'arte né oggetti che di solito stanno nell'astuccio.
Osnovni popis: Tempera; Acquerelli; Pennelli; Plastilina; Cartoncino; Carta crespa; Pastelli a cera; Argilla; Gessetti; Tavolozza; Spugna; Carboncino; Gomma pane
Novi:
1. Colla vinilica
2. Colla stick
3. Forbici
4. Pastelli a olio
5. Pasta di sale
6. Das
7. Pasta modellabile
8. Tela
9. Cavalletto
10. Grembiule
11. Fogli da disegno
12. Album da disegno
13. Spatole
14. Matite acquerellabili
15. Pastelli morbidi
16. Inchiostro di china
17. Pennino
18. Carta velina
19. Cartapesta
20. Colori a dita
21. Barattolo dell'acqua
22. Carta da pacco
23. Pastelli secchi
24. Stecche per modellare

### K1502_02 – Cita un oggetto, diverso da penne, matite, quaderni, libri e astucci, che si porta ogni giorno nello zaino per la scuola.
Granice: Conta ciò che si porta nello zaino per uso quotidiano a scuola; non contano penne, matite, quaderni, libri né astucci.
Osnovni popis: Merendina; Panino; Borraccia; Cellulare; Fazzoletti; Ombrello; Chiavi; Portafoglio; Cuffie; Mela; Pettine; Pupazzetto portachiavi; Yo-yo
Novi:
1. Diario
2. Succo di frutta
3. Acqua
4. Salviette
5. Gel igienizzante
6. Calcolatrice
7. Cartellina
8. Raccoglitore
9. Grembiule
10. Tuta da ginnastica
11. Scarpe da ginnastica
12. Cambio per la palestra
13. Felpa
14. Sacchetto per la palestra
15. Portamerenda
16. Tovagliolo
17. Biscotti
18. Pennetta USB
19. Tablet
20. Computer portatile
21. Carte collezionabili
22. Figurine
23. Libretto delle giustificazioni
24. Burrocacao
25. Elastico per capelli

### K1503_01 – Cita un gioco da tavolo che si gioca su una scacchiera o un tabellone.
Granice: Giochi da tavolo con scacchiera o tabellone; non giochi di carte e non videogiochi.
Osnovni popis: Scacchi; Dama; Monopoli; Gioco dell'oca; Risiko; Cluedo; Scarabeo; Ludo; Forza 4; Battaglia navale; Tris; Trivial Pursuit; Backgammon; Go; Stratego; Filetto; Pachisi
Novi:
1. Master Mind
2. Othello
3. Reversi
4. I coloni di Catan (Catan)
5. Carcassonne
6. Ticket to Ride
7. Mah-jong
8. Shogi
9. Tombola
10. Il gioco della vita
11. Indovina chi
12. Pictionary
13. Non t'arrabbiare (Sorry!)
14. Dama cinese
15. Halma
16. Abalone
17. Quoridor
18. Pandemic
19. Azul
20. Splendor
21. Scotland Yard
22. Axis & Allies
23. Hex

### K1503_02 – Cita un videogioco, un personaggio di videogioco o una console che i bambini hanno giocato.
Granice: Titoli, personaggi o console di videogiochi molto noti; non giochi da tavolo o di carte.
Osnovni popis: Super Mario; Tetris; Pac-Man; Sonic; Pokémon; Game Boy; PlayStation; Minecraft; Donkey Kong; The Legend of Zelda; Space Invaders; Nintendo 64; Sega Mega Drive; Super Nintendo; Nintendo NES; Nintendo Wii; Xbox; Tomb Raider; Street Fighter; Crash Bandicoot; Final Fantasy; Atari 2600; Commodore 64; Pong; Lemmings
Novi:
1. Fortnite
2. FIFA
3. Call of Duty
4. Grand Theft Auto (GTA)
5. Roblox
6. Among Us
7. Mario Kart
8. Animal Crossing
9. Splatoon
10. Super Smash Bros
11. Kirby
12. Yoshi
13. Luigi
14. Link
15. Spyro
16. Rayman
17. Resident Evil
18. Counter-Strike
19. League of Legends
20. Candy Crush
21. Angry Birds
22. Subway Surfers
23. Clash of Clans
24. Brawl Stars
25. Fall Guys
26. Overwatch
27. Rocket League
28. Pro Evolution Soccer
29. Wii Sports
30. Nintendo Switch
31. Nintendo DS
32. Game Boy Advance
33. PlayStation 2
34. PlayStation 4
35. PSP
36. Xbox 360
37. Nintendo GameCube
38. Sega Dreamcast
39. Sega Master System
40. Game Gear
41. Amiga
42. ZX Spectrum
43. The Sims
44. SimCity
45. Age of Empires
46. Prince of Persia
47. Doom
48. Bomberman
49. Mega Man
50. Duck Hunt
51. Gran Turismo
52. Need for Speed
53. Bowser
54. Toad
55. Pokémon GO
56. Flappy Bird
57. Temple Run
58. Fruit Ninja

### K1504_01 – Cita una bambola, una figura o un personaggio di giocattolo che i bambini di questa regione hanno posseduto, reale o di fantasia.
Granice: Bambole, action figure, pupazzi e personaggi di giocattolo, anche tratti da fumetti, cartoni o film. Non contano animali di peluche generici, giochi da tavolo e videogiochi.
Osnovni popis: Barbie; Cicciobello; Action Man; Pinocchio; Topolino; Playmobil; Lego minifigure; Pikachu; Puffi; Gormiti; Hello Kitty; Tartarughe Ninja; Transformers; Peppa Pig; Ken; Pulcinella; Sylvanian Families
Novi:
1. Bratz
2. Polly Pocket
3. My Little Pony
4. Monster High
5. LOL Surprise
6. Furby
7. Tamagotchi
8. Big Jim
9. He-Man
10. Power Rangers
11. Spider-Man
12. Batman
13. Biancaneve
14. Cenerentola
15. Elsa
16. Paperino
17. Minnie
18. Winnie the Pooh
19. Woody
20. Buzz Lightyear
21. Mister Patata
22. Goldrake
23. Mazinga
24. Bambola di pezza
25. Pigotta
26. Burattino
27. Marionette
28. Nenuco
29. Baby Born
30. Bakugan
31. Beyblade
32. Saetta McQueen
33. Trolls
34. Super Mario
35. Skipper
36. Sindy
37. Cabbage Patch
38. Bambola di porcellana

### K1505_01 – Cita uno snack salato che si mangia durante la ricreazione a scuola, come spuntino durante la pausa.
Granice: Snack salati da sgranocchiare o mangiare con le mani, confezionati o da forno, durante la pausa a scuola; non panini, non dolci.
Osnovni popis: Patatine; Grissini; Cracker; Pop corn salati; Taralli; Pizzetta; Noccioline salate; Salatini; Pastizzi; Gallette di riso; Pretzel; Rustici; Bastoncini al formaggio; Ceci tostati; Pane carasau
Novi:
1. Focaccia
2. Pizza al taglio
3. Pizza bianca
4. Pizza rossa
5. Schiacciata
6. Crostini
7. Nachos
8. Tortilla chips
9. Gnocco fritto
10. Sfogliatina al formaggio
11. Arancini
12. Farinata
13. Tarallucci
14. Friselle
15. Panzerotto
16. Formaggino
17. Gallette di mais
18. Patatine al formaggio
19. Cubetti di formaggio
20. Mozzarelline
21. Qassatat
22. Cecina
23. Olive
24. Mandorle salate

### K1601_01 – Cita i produttori di smartphone (marche di telefoni) venduti in Italia, Svizzera, Malta, San Marino o Città del Vaticano, attuali o passati.
Granice: Non contano i modelli (es. iPhone), né i sistemi operativi (es. Android), né i singoli prodotti.
Osnovni popis: Apple; Samsung; Nokia; Xiaomi; Huawei; Google; Sony; Motorola; LG; Oppo; OnePlus; Vivo; Asus; BlackBerry; Lenovo; Honor; Realme; HTC; Alcatel; Wiko; Nothing; ZTE; Microsoft; Palm; Tecno; Infinix; Meizu; Fairphone; Gigaset; Siemens
Novi:
1. Sony Ericsson
2. Ericsson
3. Philips
4. Panasonic
5. Sharp
6. Acer
7. Cat
8. Doogee
9. Ulefone
10. Blackview
11. Cubot
12. Oukitel
13. Umidigi
14. Poco
15. Redmi
16. Nubia
17. Sonim
18. Crosscall
19. Archos
20. Emporia
21. Doro
22. Kyocera
23. Vertu
24. NEC
25. Sagem
26. BenQ-Siemens
27. TCL
28. Energizer
29. Gionee
30. Coolpad
31. Elephone
32. Leagoo
33. Hisense
34. HMD
35. Brondi
36. Olivetti
37. Toshiba
38. Itel
39. CMF
40. Shift
41. Vodafone
42. Wileyfox

### K1604_01 – Cita un programma per computer che quasi tutti in Italia, Svizzera, Malta, San Marino o Vaticano hanno già usato.
Granice: Solo nomi di programmi o applicazioni per computer (anche usati nel browser); non sistemi operativi, non marche di computer, non siti web in generale.
Osnovni popis: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Google Chrome; Mozilla Firefox; Microsoft Edge; Internet Explorer; Microsoft Outlook; Adobe Reader; Blocco note; Calcolatrice; Paint; Skype; Zoom; Microsoft Teams; Solitario; Campo minato; VLC media player; Windows Media Player; WinRAR; Adobe Photoshop; Google Earth; Safari
Novi:
1. Adobe Acrobat
2. Google Documenti
3. Google Fogli
4. Gmail
5. Google Maps
6. Google Traduttore
7. WhatsApp Web
8. Spotify
9. iTunes
10. Esplora risorse
11. Esplora file
12. Gestione attività
13. Prompt dei comandi
14. WordPad
15. Microsoft Access
16. Microsoft OneNote
17. Microsoft Publisher
18. GIMP
19. Canva
20. Audacity
21. Avast
22. Norton
23. Kaspersky
24. Malwarebytes
25. AVG
26. Windows Defender
27. Flash Player
28. Dropbox
29. TeamViewer
30. Telegram Desktop
31. Discord
32. Steam
33. Google Meet
34. Google Classroom
35. LibreOffice
36. OpenOffice
37. Opera
38. Brave
39. Netscape
40. 7-Zip
41. CCleaner
42. Nero
43. eMule
44. Winamp
45. MSN Messenger
46. Windows Live Messenger
47. Outlook Express
48. Mozilla Thunderbird
49. Windows Movie Maker
50. Google Drive
51. Tor Browser
52. Notepad++
53. uTorrent
54. AnyDesk

### K1605_01 – Cita una serie TV nota in tutta la regione dell'Appennino e di Malta.
Granice: Solo titoli di serie TV, non film né documentari; serie conosciute in più paesi della regione.
Osnovni popis: Don Matteo; Il commissario Montalbano; Gomorra; La casa di carta; Game of Thrones; Friends; Breaking Bad; Squid Game; Stranger Things; I Soprano; Narcos; Un medico in famiglia; Sherlock; Lupin; Rocco Schiavone; Squadra antimafia - Palermo oggi; Il paradiso delle signore; Mare fuori; Boris; Der Bestatter
Novi:
1. Il commissario Rex
2. L'amica geniale
3. Suburra
4. Romanzo criminale
5. I Medici
6. Zero Zero Zero
7. Distretto di polizia
8. Un passo dal cielo
9. Doc - Nelle tue mani
10. La Piovra
11. Il maresciallo Rocca
12. Carabinieri
13. R.I.S.
14. Elisa di Rivombrosa
15. I Simpson
16. The Walking Dead
17. Dr. House
18. Grey's Anatomy
19. CSI
20. Dexter
21. Lost
22. 24
23. Prison Break
24. Vikings
25. The Crown
26. Downton Abbey
27. Peaky Blinders
28. Black Mirror
29. The Big Bang Theory
30. How I Met Your Mother
31. I Griffin
32. Willy, il principe di Bel-Air
33. Beautiful
34. Baywatch
35. Law & Order
36. NCIS
37. Suits
38. Better Call Saul
39. Ozark
40. The Witcher
41. The Mandalorian
42. Bridgerton
43. Emily in Paris
44. Elite
45. Dark
46. Tatort
47. Derrick
48. Squadra Speciale Cobra 11
49. La clinica della Foresta Nera
50. The Last of Us
51. The Boys
52. Gossip Girl
53. Succession

### K1605_02 – Cita un canale televisivo o un'emittente TV della regione.
Granice: Solo canali o emittenti televisive, non radio, non singoli programmi né siti web.
Osnovni popis: Rai; Mediaset; Canale 5; Rai 1; Italia 1; Rete 4; La7; Sky Italia; RSI; SRF; Euronews; Net TV; TVM; PBS Malta; San Marino RTV; Telepace
Novi:
1. Rai 2
2. Rai 3
3. Rai News 24
4. Rai Storia
5. Rai Sport
6. Rai Movie
7. Rai Premium
8. Rai Gulp
9. Rai YoYo
10. Rai Scuola
11. Rai Italia
12. Iris
13. 20 Mediaset
14. Cielo
15. TV8
16. NOVE
17. Real Time
18. DMAX
19. Focus
20. Giallo
21. TgCom24
22. Boing
23. Cartoon Network
24. RSI La 1
25. RSI La 2
26. SRF 1
27. SRF zwei
28. SRF info
29. RTS 1
30. RTS Deux
31. TeleTicino
32. TVM2
33. One TV
34. Smash TV
35. TV2000
36. Centro Televisivo Vaticano (CTV)
37. Telenorba
38. Sky Sport
39. Sky Cinema
40. Sky Atlantic
41. Eurosport
42. DAZN
43. Mediaset Premium
44. 7 Gold
45. Italia 2
46. Vatican News

### K1606_01 – Cita un tipo di truffa o di attacco informatico che si incontra online (email, SMS, telefono, siti web, social network).
Granice: Vale: nomi di tipi di truffa o di attacco informatico. Non vale: singoli programmi antivirus, nomi di aziende o consigli generali sulla password.
Osnovni popis: Phishing; Ransomware; Malware; Virus informatico; Trojan; Spyware; Smishing; Vishing; Truffa del falso corriere; Truffa degli investimenti in criptovalute; Truffa sentimentale; Truffa del falso supporto tecnico; Truffa degli affitti falsi; Sextortion; Furto d'identità; DDoS; Attacco man-in-the-middle; Frode del CEO; Truffa del principe nigeriano; Catfishing; Brute force; Keylogger; Botnet; Cryptojacking; Pharming; Worm
Novi:
1. Spam
2. Spoofing
3. Truffa del figlio in difficoltà (Truffa Ciao mamma)
4. Truffa del falso operatore bancario
5. Truffa dei falsi annunci online
6. Truffa dei falsi siti di e-commerce
7. Truffa del premio vinto (Truffa della lotteria)
8. Social engineering
9. SQL injection
10. Adware
11. Rootkit
12. Backdoor
13. Scareware
14. Furto di credenziali
15. SIM swapping
16. Skimming
17. Credential stuffing
18. Doxing
19. Schema Ponzi
20. Quishing (Truffa del QR code)
21. Spear phishing
22. Whaling
23. Typosquatting
24. Attacco DoS
25. Attacco a dizionario
26. Truffa del trading online
27. Truffa del bonifico sbagliato
28. Truffa dell'offerta di lavoro
29. Truffa della casa vacanze
30. Truffa dei biglietti
31. Truffa del finto acquirente
32. Truffa su Marketplace
33. Truffa dell'amico in difficoltà
34. Exploit
35. Zero-day
36. Clickjacking
37. Password spraying
38. Cross-site scripting

### K1701_01 – Cita un film o una serie TV che si guarda ogni anno a Natale in questa zona.
Granice: Conta solo titoli di film o serie TV trasmessi o guardati regolarmente intorno a Natale in Italia, Svizzera, Malta, San Marino o Vaticano; non contano canzoni, film di Natale non trasmessi in questa zona o singoli episodi.
Osnovni popis: Mamma ho perso l'aereo; Love Actually; Il Grinch; La vita è meravigliosa; Canto di Natale; Elf; Rudolph la renna dal naso rosso; Miracolo nella 34ª strada; Il Natale di Charlie Brown; Il Polar Express; Die Hard – Trappola di cristallo; Gremlins
Novi:
1. Una poltrona per due (Trading Places)
2. Mamma ho riperso l'aereo
3. Canto di Natale di Topolino
4. Santa Clause
5. Last Christmas
6. A Christmas Story
7. Natale in casa Cupiello
8. Vacanze di Natale
9. Natale sul Nilo
10. Natale in crociera
11. Natale a New York
12. Natale a Miami
13. Natale a Rio
14. Frozen
15. Gli Aristogatti
16. Mary Poppins
17. Sissi
18. Tre noccioli per Cenerentola
19. Harry Potter
20. Lo Schiaccianoci
21. Nightmare Before Christmas
22. Un Natale alla Griswold
23. Il piccolo Lord
24. Klaus
25. Arthur Christmas
26. La Bella e la Bestia

### K1702_01 – Cita una maschera o una figura tipica del carnevale o dei travestimenti in Italia, Svizzera, Malta o San Marino.
Granice: Solo maschere o personaggi tradizionali con nome proprio; non costumi generici come strega, pirata o fantasma.
Osnovni popis: Arlecchino; Pulcinella; Pierrot; Colombina; Pagliaccio; Pantalone; Brighella; Bauta; Moretta; Balanzone; Gianduja; Meneghino; Rugantino; Waggis; Stenterello; Burlamacco
Novi:
1. Capitan Spaventa
2. Scaramuccia
3. Truffaldino
4. Tartaglia
5. Scapino
6. Giangurgolo
7. Peppe Nappa
8. Sandrone
9. Fagiolino
10. Gioppino
11. Il Capitano
12. Il Dottore
13. Zanni
14. Meo Patacca
15. Mamuthones
16. Issohadores
17. Tschäggättä
18. Alte Tante
19. Ueli
20. Re Carnevale
21. Su Componidori
22. Gnaga
23. Re Burlone

### K1702_02 – Cita un festival annuale di musica, folk o cultura di strada che si tiene in Italia, Svizzera, Malta o San Marino.
Granice: Solo festival annuali con nome proprio; non singoli concerti, sagre paesane senza nome o eventi una tantum.
Osnovni popis: Festival di Sanremo; Montreux Jazz Festival; Umbria Jazz; Notte della Taranta; Lucerne Festival; Festival dei Due Mondi; Ravenna Festival; Festa della Musica; Zürich Street Parade; Festival di Castrocaro; Gstaad Menuhin Festival; Estival Jazz Lugano; Taormina Arte; Festa de Noantri
Novi:
1. Lucca Comics & Games
2. Concerto del Primo Maggio
3. I-Days
4. Firenze Rocks
5. Lucca Summer Festival
6. Rossini Opera Festival
7. Maggio Musicale Fiorentino
8. Mostra del Cinema di Venezia
9. Locarno Film Festival
10. Paléo Festival
11. Open Air Frauenfeld
12. Gurten Festival
13. Open Air St. Gallen
14. Verbier Festival
15. Jazz Ascona
16. Moon and Stars
17. Basler Fasnacht
18. Malta Jazz Festival
19. Notte Bianca
20. Għanafest
21. Giornate Medievali (Medieval Days)
22. Rock in Roma
23. Festivaletteratura
24. Zürich Film Festival
25. Sechseläuten
26. Zürcher Theater Spektakel
27. Blue Balls Festival
28. Zürich Openair
29. Arena di Verona
30. Pistoia Blues
31. Collisioni
32. Home Festival
33. Malta International Arts Festival
34. Farsons Beer Festival
35. Festival Mediterranea
36. Malta Fireworks Festival
37. Pordenonelegge
38. Festival della Mente
39. Medimex
40. Ypsigrock
41. Todays Festival
42. Visions du Réel

### K1703_01 – Cita un animale giovane che si vede in primavera in campagna o in natura.
Granice: Cuccioli o piccoli di animali da fattoria o selvatici, di solito nati in primavera. Non animali adulti, non insetti, non uccelli adulti.
Osnovni popis: Pulcino; Agnello; Maialino; Vitellino; Capretto; Puledro; Anatroccolo; Cerbiatto; Leprotto; Cinghialino; Cucciolo d'orso; Gattino; Volpacchiotto; Lupacchiotto; Camoscino; Rondinotto
Novi:
1. Coniglietto
2. Girino
3. Asinello
4. Cagnolino
5. Scoiattolino
6. Marmottino
7. Stambecchino
8. Piccolo di cigno
9. Cucciolo di tasso
10. Pollastrello

### K1703_02 – Cita un dolce o un prodotto da forno tipico della Pasqua.
Granice: Dolci e prodotti da forno fatti o mangiati soprattutto a Pasqua nell'area. Non piatti salati, non dolci comuni tutto l'anno, non il panettone.
Osnovni popis: Colomba pasquale; Uovo di cioccolato; Pastiera napoletana; Coniglietto di cioccolato; Agnellino di pasta di mandorla; Pizza di Pasqua; Figolla; Cuddura; Crescia di Pasqua
Novi:
1. Ciambella pasquale
2. Treccia pasquale (Osterzopf)
3. Pecorelle di marzapane
4. Pinza pasquale (Pinza)
5. Scarcella (Scarcedda)
6. Pupa con l'uovo (Cuddura con l'uovo)
7. Fiadone
8. Caciunieddi
9. Pardulas (Pardulas pasquali)
10. Cassata siciliana
11. Cassatelle
12. Ciaramicola
13. Pane di Pasqua
14. Osterfladen (Fladen pasquale)
15. Osterlamm (Agnello di pasta biscotto)
16. Focaccia di Pasqua (Fugassa)
17. Casatiello dolce
18. Tarallucci pasquali
19. Hot cross buns
20. Panina pasquale
21. Uova di Pasqua decorate di zucchero

### K1704_01 – Cita un tipo di attività o istituzione che nei giorni festivi resta chiuso.
Granice: Conta solo il tipo di esercizio o servizio (es. banche, negozi), non un singolo locale; non contano i servizi che per legge restano aperti, come ospedali o farmacie di turno.
Osnovni popis: Banche; Uffici postali; Uffici pubblici; Scuole; Supermercati; Negozi; Biblioteche; Uffici governativi; Tribunali; Fabbriche; Mercati rionali; Notai; Borsa valori
Novi:
1. Università
2. Studi professionali
3. Agenzie immobiliari
4. Concessionarie di automobili
5. Parrucchieri
6. Cantieri edili
7. Uffici catastali
8. Agenzia delle Entrate
9. Asili nido
10. Scuole guida (Autoscuole)
11. Ambasciate
12. Consolati
13. Uffici anagrafe
14. Studi dentistici
15. Studi legali
16. Uffici di collocamento
17. Uffici turistici
18. Sportelli bancari
19. Uffici doganali
20. Uffici postali di quartiere
21. Laboratori artigianali
22. Officine meccaniche
23. Banco dei pegni

### K1705_01 – Cita un proposito che molte persone si prefiggono per l'anno nuovo.
Granice: Obiettivi o promesse personali per l'anno che inizia (non tradizioni, cibi o riti di Capodanno); vale ogni proposito comune, anche se non è tipico di un solo paese.
Osnovni popis: Dimagrire; Fare più sport; Smettere di fumare; Risparmiare denaro; Imparare una lingua; Mangiare più sano; Bere meno alcol; Viaggiare di più; Leggere più libri; Trovare un lavoro migliore; Passare più tempo con la famiglia; Dormire meglio; Ridurre il tempo sui social; Meno stress; Cambiare casa; Meditare; Fare ordine in casa; Non fare più promesse di Capodanno
Novi:
1. Studiare di più (Studiare meglio)
2. Laurearsi
3. Trovare l'amore (Trovare un partner)
4. Pagare i debiti
5. Essere più puntuale
6. Imparare a suonare uno strumento
7. Fare volontariato
8. Essere più gentile
9. Alzarsi presto (Svegliarsi prima)
10. Smettere di procrastinare
11. Bere più acqua
12. Mangiare meno dolci (Mangiare meno zuccheri)
13. Mangiare meno carne
14. Imparare a cucinare
15. Fare nuove amicizie
16. Usare meno il telefono
17. Mettere su famiglia
18. Sposarsi
19. Avere un figlio
20. Comprare casa
21. Fare un corso
22. Essere più positivi
23. Iscriversi in palestra
24. Camminare di più
25. Dedicarsi a un hobby
26. Fare beneficenza
27. Riciclare di più
28. Imparare a nuotare
29. Prendere la patente
30. Scrivere un libro
31. Tenere un diario
32. Chiamare più spesso i genitori
33. Staccare dal lavoro (Equilibrio tra vita e lavoro)
34. Fare un check-up medico
35. Mettere da parte i soldi
36. Essere più paziente
37. Mangiare più frutta e verdura
38. Smettere di rosicchiarsi le unghie
39. Ridurre gli sprechi
40. Vivere il presente

### K1706_01 – Cita una pianta coltivata in questa regione nei campi o nei frutteti, il cui raccolto avviene in estate o in autunno.
Granice: Conta la pianta coltivata per cibo o foraggio, anche come materia prima. Non contano piatti pronti, prodotti trasformati come vino, olio o pane, né piante selvatiche.
Osnovni popis: Grano; Mais; Uva; Pomodoro; Patata; Mela; Olivo; Riso; Girasole; Orzo; Fagiolo; Zucca; Castagna; Nocciola; Pesca; Fico; Peperone; Melanzana; Zucchina; Cocomero; Melone; Pera; Noce; Prugna; Ciliegia; Barbabietola da zucchero; Soia; Segale; Avena; Cipolla; Carota; Cavolo; Cece; Lenticchia; Albicocca; Kiwi; Zafferano; Pistacchio; Sorgo; Erba medica; Lupino
Novi:
1. Farro
2. Miglio
3. Canapa
4. Colza
5. Lino
6. Fava
7. Pisello
8. Cetriolo
9. Finocchio
10. Sedano
11. Porro
12. Aglio
13. Broccolo
14. Cavolfiore
15. Fragola
16. Lampone
17. Mirtillo
18. Ribes
19. Kaki (Cachi)
20. Melograno
21. Mandorlo (Mandorla)
22. Carrubo (Carruba)
23. Fico d'India (Opuntia ficus-indica)
24. Prugna susina
25. Susino
26. Mais dolce
27. Tabacco
28. Peperoncino
29. Basilico
30. Rapa
31. Radicchio
32. Cicoria
33. Topinambur
34. Fagiolino
35. Trifoglio
36. Grano saraceno
37. Triticale
38. Luppolo
39. Scalogno
40. Cavolo cappuccio
41. Patata dolce
42. Cardo
43. Nespolo
44. Cotogno (Mela cotogna)
45. Fagiolo borlotto
46. Barbabietola rossa
47. Bietola
48. Lattuga
49. Cavolo verza
50. Sesamo
51. Arachide
52. Ravanello
53. Rucola
54. Arancio
55. Limone
56. Girasole da olio
57. Carciofo
58. Asparago

### K1801_01 – Cita squadre di calcio famose per la maglia rossa.
Granice: Club di qualsiasi paese che giocano con la maglia da gara principale rossa; non contano le maglie da trasferta o i colori secondari.
Osnovni popis: Liverpool FC; Manchester United; Bayern Monaco; Arsenal; AS Roma; SL Benfica; Bayer Leverkusen; Olympiacos; Spartak Mosca; Olympique Lione; Red Bull Salisburgo; Nottingham Forest; Standard Liegi
Novi:
1. Union Berlino
2. Mainz 05
3. Lille
4. Braga
5. Sion
6. Thun
7. Sparta Praga
8. CSKA Mosca
9. Galatasaray
10. Middlesbrough
11. Charlton Athletic
12. Wrexham
13. Aberdeen
14. Osasuna
15. Perugia
16. Al Ahly
17. FCSB (Steaua Bucarest)

### K1801_02 – Cita squadre di calcio famose per la maglia a strisce.
Granice: Club di qualsiasi paese la cui maglia da gara principale è a strisce verticali o orizzontali; non contano le maglie da trasferta o le varianti occasionali.
Osnovni popis: Juventus; Inter; AC Milan; Atalanta; Bologna; Genoa; Sampdoria; Cagliari; Newcastle United; Athletic Bilbao; Celtic; Stoke City
Novi:
1. Atletico Madrid
2. FC Barcellona (Barcellona)
3. FC Porto (Porto)
4. PSV Eindhoven (PSV)
5. Udinese
6. Lecce
7. Sassuolo
8. Sunderland
9. Southampton
10. Brentford
11. Bournemouth
12. West Bromwich Albion
13. Sheffield United
14. Ascoli
15. Pisa
16. Stella Rossa (Stella Rossa Belgrado)
17. Crotone
18. Catania
19. Cremonese
20. Estudiantes
21. Racing Club
22. Alavés
23. Cosenza
24. Foggia
25. Triestina
26. Brescia

### K1802_01 – Cita una coppa o un campionato di calcio con nome proprio, per club o per nazionali.
Granice: Competizioni ufficiali con nome proprio (anche europee o mondiali); non contano singole partite, trofei senza torneo né nomi di squadre.
Osnovni popis: Serie A; Serie B; Serie C; Serie D; Coppa Italia; Supercoppa italiana; Super League; Challenge League; Coppa Svizzera; Premier League maltese; FA Trophy; Coppa Titano; Campionato sammarinese; Champions League; Europa League; Conference League; Campionato europeo; Coppa del mondo; Coppa del mondo per club; Campionato Primavera; Mitropa Cup; Intertoto Cup
Novi:
1. Premier League
2. La Liga
3. Bundesliga
4. Ligue 1
5. Eredivisie
6. Primeira Liga
7. Championship
8. FA Cup
9. EFL Cup (Coppa di Lega inglese)
10. Copa del Rey
11. DFB-Pokal (Coppa di Germania)
12. Coupe de France (Coppa di Francia)
13. Community Shield
14. Supercoppa UEFA
15. Coppa delle Coppe
16. Coppa delle Fiere
17. Coppa Intercontinentale
18. UEFA Nations League (Nations League)
19. Copa América
20. Coppa d'Africa
21. Coppa d'Asia
22. Gold Cup
23. Confederations Cup
24. Copa Libertadores (Coppa Libertadores)
25. Coppa Sudamericana
26. Serie A femminile
27. Women's Super League
28. Champions League femminile
29. Coppa del mondo femminile
30. Coppa Italia di Serie C (Coppa Italia Lega Pro)
31. Supercoppa di Serie C
32. Coppa Italia Primavera
33. Supercoppa Primavera
34. Torneo di Viareggio (Coppa Carnevale)
35. Promotion League
36. Raiffeisen Super League
37. Supercoppa maltese (Maltese Super Cup)
38. Maltese First Division (Prima Divisione maltese)
39. Supercoppa sammarinese
40. Coppa Anglo-Italiana
41. Coppa del Mondo Under 20
42. Campionato Mondiale Under 20
43. Olimpiadi di calcio
44. Youth League (UEFA Youth League)

### K1803_01 – Cita un oggetto che i tifosi indossano, tengono in mano o portano allo stadio per la partita.
Granice: Oggetti da tifo e da tifosi, portati o usati durante la partita; non cibi, biglietti o parti dello stadio.
Osnovni popis: Sciarpa; Bandiera; Maglia; Striscione; Tamburo; Megafono; Cappello; Vuvuzela; Fumogeno
Novi:
1. Trombetta
2. Fischietto
3. Bengala
4. Torcia
5. Gagliardetto
6. Pompon
7. Parrucca colorata
8. Raganella
9. Cartello
10. Palloncino
11. Coriandoli
12. Cuscino
13. Poncho
14. Impermeabile
15. Ombrello
16. Binocolo
17. Radiolina
18. Campanaccio (Campana)
19. Bandierone
20. Sciarpa da stadio
21. Cappello da tifoso
22. Pittura per il viso
23. Trucco
24. Guanti
25. Smartphone
26. Tamburello
27. Cartellone
28. Casacca
29. Pallone gonfiabile
30. Maschera

### K1803_02 – Cita un cibo o una bevanda che i tifosi mangiano o bevono durante una partita di calcio allo stadio.
Granice: Cibi e bevande consumati dai tifosi allo stadio durante la partita, acquistati lì o portati; non pasti al ristorante.
Osnovni popis: Panino con la salsiccia; Birra; Patatine fritte; Popcorn; Arachidi; Pizza; Hot dog; Coca-Cola; Caffè; Piadina; Panino con la porchetta; Cervelat; Pastizzi
Novi:
1. Panino con la salamella (Salamella)
2. Panino con il prosciutto
3. Panino con la mortadella
4. Panino con il salame
5. Patatine in busta
6. Semi di zucca
7. Semi di girasole
8. Caramelle
9. Gelato
10. Cioccolata calda
11. Acqua
12. Tè caldo
13. Vin brulé
14. Vino
15. Aranciata
16. Chinotto
17. Hamburger
18. Kebab
19. Nachos
20. Pretzel (Brezel)
21. Bratwurst
22. Würstel (Wurstel)
23. Supplì
24. Arancini
25. Ftira
26. Focaccia
27. Pizzetta
28. Tramezzino
29. Panino con la cotoletta
30. Panino con la frittata
31. Cornetto
32. Merendine
33. Barretta energetica
34. Succo di frutta
35. Energy drink
36. Red Bull
37. Fanta
38. Sprite
39. Radler (Panaché)
40. Cappuccino
41. Lampredotto
42. Panino
43. Sandwich
44. Cheeseburger
45. Pistacchi
46. Brioche
47. Pane e salame
48. Piadina con prosciutto
49. Acqua minerale

### K1804_01 – Cita un portiere che ha giocato almeno una partita con la nazionale di calcio di Italia, Svizzera, Malta o San Marino.
Granice: Solo portieri con almeno una presenza in nazionale maggiore di uno di questi quattro paesi; non contano portieri solo di club, nazionali giovanili o altri sport.
Osnovni popis: Gianluigi Buffon; Dino Zoff; Diego Benaglio; Yann Sommer; Gianluca Pagliuca; Walter Zenga; Gianluigi Donnarumma; Francesco Toldo; Angelo Peruzzi; Enrico Albertosi; Marco Pascolo; Pascal Zuberbühler; Salvatore Sirigu; Marco Amelia; Federico Marchetti
Novi:
1. Stefano Tacconi
2. Giovanni Galli
3. Ivano Bordon
4. Christian Abbiati
5. Morgan De Sanctis
6. Emiliano Viviano
7. Mattia Perin
8. Alex Meret
9. Ivan Provedel
10. Guglielmo Vicario
11. Carlo Ceresoli
12. Gianpiero Combi
13. Aldo Olivieri
14. Lorenzo Buffon
15. Lido Vieri
16. Jörg Stiel
17. Stefan Huber
18. Marco Wölfli
19. Roman Bürki
20. Yvon Mvogo
21. Gregor Kobel
22. Jonas Omlin
23. Erich Burgener
24. Karl Elsener
25. Roger Berbig
26. Martin Brunner
27. Fabio Coltorti
28. Philipp Köhn
29. Andrew Hogg
30. Henry Bonello
31. Aldo Simoncini
32. Federico Valentini
33. Elia Benedettini
34. Eugen Corrodi

### K1805_01 – Cita un allenatore di calcio di club o di nazionale
Granice: Allenatori reali, anche commissari tecnici; non giocatori e non dirigenti.
Osnovni popis: Giovanni Trapattoni; Arrigo Sacchi; Marcello Lippi; Carlo Ancelotti; Fabio Capello; Enzo Bearzot; Vittorio Pozzo; Massimiliano Allegri; Antonio Conte; Luciano Spalletti; Roberto Mancini; Ottmar Hitzfeld; Vujadin Boškov; Köbi Kuhn; Roy Hodgson
Novi:
1. Pep Guardiola
2. José Mourinho
3. Jürgen Klopp
4. Alex Ferguson
5. Arsène Wenger
6. Zinedine Zidane
7. Diego Simeone
8. Jupp Heynckes
9. Rinus Michels
10. Johan Cruyff
11. Louis van Gaal
12. Rafael Benítez
13. Claudio Ranieri
14. Gian Piero Gasperini
15. Stefano Pioli
16. Simone Inzaghi
17. Vicente Del Bosque
18. Luis Enrique
19. Hansi Flick
20. Thomas Tuchel
21. Julian Nagelsmann
22. Carlo Mazzone
23. Zdeněk Zeman
24. Nils Liedholm
25. Nereo Rocco
26. Helenio Herrera
27. Cesare Prandelli
28. Gian Piero Ventura
29. Maurizio Sarri
30. Vincenzo Montella
31. Walter Mazzarri
32. Eduardo Reja
33. Gigi Delneri
34. Gennaro Gattuso
35. Andrea Pirlo
36. Thiago Motta
37. Vincenzo Italiano
38. Roberto De Zerbi
39. Ivan Juric
40. Delio Rossi
41. Mircea Lucescu
42. Alberto Zaccheroni
43. Sven-Göran Eriksson
44. Sinisa Mihajlovic
45. Vladimir Petković
46. Murat Yakin
47. Gilbert Gress
48. Pietro Ghedin
49. Giampaolo Mazza
50. Luis Felipe Scolari
51. Gérard Houllier
52. Ottavio Bianchi
53. Gigi Simoni
54. Fabio Cannavaro
55. Gigi Radice
56. Eugenio Fascetti
57. Raffaele Palladino
58. Franco Scoglio

### K1806_01 – Cita una finta o un tocco di palla con cui un giocatore supera l'avversario o tira/passa (solo tecniche individuali col pallone, non regole, schemi di squadra o calci piazzati)
Granice: Esclusi: regole, schemi tattici e calci piazzati; solo tecniche individuali col pallone
Osnovni popis: Elastico; Doppio passo; Tunnel; Rabona; Rovesciata; Bicicletta; Pallonetto; Cucchiaio; Colpo di tacco; Sombrero; Cruyff; Trivela; Ruleta; Sforbiciata; Controllo di suola
Novi:
1. Veronica
2. Scavetto
3. Palleggio
4. Passaggio filtrante
5. Colpo di testa
6. Tiro a giro
7. Tiro al volo
8. Stop di petto
9. Controllo orientato
10. Stop a seguire
11. Finta di corpo
12. Finta di tiro
13. Doppia finta
14. Scarto
15. Mezza rovesciata
16. Tiro di punta
17. Croqueta
18. Passaggio di tacco
19. Tiro di collo
20. Passaggio di esterno
21. Dribbling
22. Finta
23. Stop di coscia
24. Tocco sotto
25. Aletta
26. Tiro a effetto
27. Stop
28. Lancio lungo

### K1902_02 – Cita un'attività invernale non sportiva che si fa sulla neve o con il freddo.
Granice: Attività per divertimento o gioco sulla neve o nel gelo; non sport (no sci, pattinaggio, hockey); niente cibi, bevande o mercatini.
Osnovni popis: Slittino; Pupazzo di neve; Battaglia di palle di neve; Fare angeli nella neve; Pesca sul ghiaccio; Costruire un igloo; Snow tubing; Scultura di ghiaccio
Novi:
1. Ciaspolata (Passeggiata con le ciaspole)
2. Fortino di neve
3. Scultura di neve
4. Gita in slitta trainata da cavalli
5. Giro con i cani da slitta
6. Passeggiata sulla neve
7. Scivolare sul ghiaccio
8. Nuotare nell'acqua gelida
9. Capanna di neve
10. Costruire un castello di neve
11. Fare sculture di ghiaccio
12. Slittino su pneumatico
13. Giro in motoslitta
14. Fotografare il paesaggio innevato
15. Costruire una pista di slittino

### K1903_01 – Cita un marchio di abbigliamento o attrezzatura sportiva.
Granice: Solo marchi di articoli sportivi (abbigliamento, scarpe, attrezzi); non contano negozi come Decathlon, squadre o società sportive.
Osnovni popis: Nike; Adidas; Puma; Reebok; Asics; Under Armour; New Balance; Kappa; Lotto; Diadora; Ellesse; Fila; Umbro; Macron; Champion; Speedo; Salomon; The North Face; Columbia; Head; Wilson; Shimano; Bianchi; Oakley; Errea; Joma; Hummel; Le Coq Sportif; Mizuno; Arena; Helly Hansen; Patagonia; Mammut; Babolat; Yonex; Campagnolo; Colnago; Pinarello; Specialized; Dainese; Alpinestars; Sergio Tacchini; Atomic; Scott; Erima; Kelme; Jako; Uhlsport; Dynafit; Ziener; Fischer
Novi:
1. Brooks
2. Saucony
3. Hoka
4. On Running (On)
5. La Sportiva
6. Scarpa
7. Garmont
8. Lowa
9. Meindl
10. Hanwag
11. Tecnica
12. Nordica
13. Rossignol
14. Völkl
15. Blizzard
16. K2
17. Burton
18. Roxy
19. Quiksilver
20. Billabong
21. Rip Curl
22. O'Neill
23. Lacoste
24. Fred Perry
25. Slazenger
26. Dunlop
27. Spalding
28. Molten
29. Mikasa
30. Mitre
31. Castelli
32. Santini
33. Sportful
34. Rapha
35. Assos
36. Craft
37. Odlo
38. Falke
39. X-Bionics
40. Löffler
41. Ortovox
42. Black Diamond
43. Petzl
44. Grivel
45. Edelrid
46. BMC
47. Cannondale
48. Trek
49. Giant
50. Merida
51. Cube
52. Wilier
53. De Rosa
54. Cervélo
55. Look
56. Fizik
57. Selle Italia
58. Polar
59. Suunto
60. Sidi
61. Giro
62. Bell
63. Smith
64. Briko
65. Salice
66. Carrera
67. Zoggs
68. Aqua Sphere
69. Mares
70. Cressi
71. Scubapro
72. Legea
73. Zeus
74. Givova
75. Reusch
76. Leki
77. Komperdell

### K1904_01 – Cita un oggetto usato in piscina o in spiaggia per nuotare o per rilassarsi
Granice: Solo oggetti concreti da piscina, mare o spiaggia; non sport di squadra, non luoghi e non attività
Osnovni popis: occhialini; cuffia; ciabatte; ombrellone; sdraio; asciugamano; costume da bagno; pinne; salvagente; tavoletta; materassino; boccaglio; accappatoio; crema solare; tappi per le orecchie; palette; pullboy; galleggianti per corsia
Novi:
1. maschera
2. maschera da snorkeling
3. ciambella gonfiabile
4. braccioli
5. pallone da spiaggia
6. secchiello
7. paletta e rastrello
8. formine
9. telo da mare
10. borsa da spiaggia
11. borsa frigo
12. cappello da sole
13. occhiali da sole
14. tavola da SUP
15. muta
16. scarpette da scoglio
17. pareo
18. copricostume
19. canotto
20. zattera gonfiabile
21. racchettoni
22. frisbee
23. stuoia
24. paglietta
25. dopo sole
26. cinturone
27. pedalò
28. sacca stagna
29. tavola da surf
30. cuffia in silicone
31. tappanaso

### K1904_02 – Cita un nuotatore o una nuotatrice agonista (attivo o ritirato) di uno dei Paesi della regione
Granice: Solo atleti del nuoto agonistico di Italia, Svizzera, Malta, San Marino o Città del Vaticano; non allenatori e non nuotatori amatoriali
Osnovni popis: Federica Pellegrini; Filippo Magnini; Gregorio Paltrinieri; Massimiliano Rosolino; Domenico Fioravanti; Simona Quadarella; Nicolò Martinenghi; Benedetta Pilato; Thomas Ceccon; Alessandro Miressi; Novella Calligaris; Stefano Battistelli; Emiliano Brembilla; Martina De Memme; Leonardo Deplano; Jérémy Desplanches
Novi:
1. Giorgio Lamberti
2. Luca Dotto
3. Marco Orsi
4. Fabio Scozzoli
5. Luca Marin
6. Alessia Filippi
7. Elena Di Liddo
8. Margherita Panziera
9. Ilaria Cusinato
10. Alberto Razzetti
11. Lorenzo Zazzeri
12. Simone Sabbioni
13. Federico Burdisso
14. Matteo Rivolta
15. Gabriele Detti
16. Manuel Frigo
17. Paolo Conte Bonin
18. Sara Franceschi
19. Arianna Castiglioni
20. Carlotta Zofkova
21. Angela Procida
22. Carlotta Gilli
23. Noè Ponti
24. Antonio Djakovic
25. Roman Mityukov
26. Dominik Meichtry
27. Flavia Rigamonti
28. Lisa Mamié
29. Maria Ugolkova
30. Martina Van Berkel
31. Neil Agius
32. Sasha Gatt
33. Arianna Valloni
34. Federico Turrini
35. Anita Bruni
36. Chiara Boggiatto
37. Silvia Di Pietro

### K1905_01 – Cita un cestista famoso (giocatore di basket).
Granice: Giocatori reali di basket di qualsiasi lega o nazionalità; non squadre, non allenatori né arbitri.
Osnovni popis: Michael Jordan; LeBron James; Kobe Bryant; Stephen Curry; Shaquille O'Neal; Magic Johnson; Larry Bird; Kareem Abdul-Jabbar; Bill Russell; Wilt Chamberlain; Hakeem Olajuwon; Kevin Durant; Dirk Nowitzki; Giannis Antetokounmpo; Luka Dončić; Nikola Jokić; Tony Parker; Manu Ginóbili; Dražen Petrović; Pau Gasol; Arvydas Sabonis; Dino Meneghin; Danilo Gallinari; Marco Belinelli; Gianmarco Pozzecco; Gigi Datome; Oscar Schmidt
Novi:
1. Julius Erving
2. Allen Iverson
3. Charles Barkley
4. Scottie Pippen
5. Karl Malone
6. John Stockton
7. Patrick Ewing
8. David Robinson
9. Tim Duncan
10. Dwyane Wade
11. Chris Paul
12. Russell Westbrook
13. James Harden
14. Kawhi Leonard
15. Anthony Davis
16. Derrick Rose
17. Vince Carter
18. Tracy McGrady
19. Steve Nash
20. Jason Kidd
21. Isiah Thomas
22. Clyde Drexler
23. Dennis Rodman
24. Yao Ming
25. Toni Kukoč
26. Vlade Divac
27. Dejan Bodiroga
28. Predrag Stojaković (Peja Stojaković)
29. Dino Rađa
30. Krešimir Ćosić
31. Mirza Delibašić
32. Nando Gentile
33. Mike D'Antoni
34. Carlton Myers
35. Antonello Riva
36. Pierluigi Marzorati
37. Andrea Bargnani
38. Nicolò Melli
39. Daniel Hackett
40. Alessandro Gentile
41. Achille Polonara
42. Simone Fontecchio
43. Paolo Banchero
44. Clint Capela
45. Thabo Sefolosha
46. Kyrie Irving
47. Damian Lillard
48. Klay Thompson
49. Jimmy Butler
50. Joel Embiid
51. Victor Wembanyama
52. Pete Maravich
53. Jerry West
54. Oscar Robertson
55. Elgin Baylor
56. Rick Barry
57. George Gervin
58. Moses Malone
59. Bob Cousy
60. Penny Hardaway
61. Grant Hill
62. Reggie Miller
63. Ray Allen
64. Paul Pierce
65. Kevin Garnett
66. Carmelo Anthony
67. Chris Bosh
68. Dwight Howard
69. Blake Griffin
70. Zion Williamson
71. Ja Morant
72. Jayson Tatum
73. Devin Booker
74. Trae Young
75. Anthony Edwards
76. Ricky Rubio
77. Marc Gasol
78. Juan Carlos Navarro
79. Rudy Fernández
80. Sergio Llull
81. Goran Dragić
82. Jusuf Nurkić
83. Bogdan Bogdanović
84. Nikola Vučević
85. Kristaps Porziņģis
86. Domantas Sabonis
87. Jonas Valančiūnas
88. Šarūnas Marčiulionis
89. Vassilis Spanoulis

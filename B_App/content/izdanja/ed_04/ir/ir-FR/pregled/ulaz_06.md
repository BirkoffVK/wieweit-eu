# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "France and Monaco" (countries: CH, FR, MC). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Français.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1305_01 – Cite une chanson devenue célèbre grâce à un film.
Granice: Chanson avec paroles, connue surtout grâce à une bande originale ou à un film qui l'a rendue célèbre ; pas de musique sans paroles et pas de titre connu indépendamment du film.
Odgovori: Libérée, délivrée; Hakuna Matata; My Heart Will Go On; Il en faut peu pour être heureux; Un jour mon prince viendra; Sous l'océan; Ce rêve bleu 🚀; Eye of the Tiger; Stayin' Alive; Que sera, sera 🚀; Moon River; Over the Rainbow

### K1305_02 – Cite un humoriste ou un comique connu en France, à Monaco ou en Suisse romande.
Granice: Personne surtout connue pour l'humour (sur scène, à la télévision, à la radio ou dans des comédies) ; pas un acteur dramatique et pas un animateur sans numéro comique.
Odgovori: Coluche; Louis de Funès; Bourvil; Franck Dubosc; Jean-Marie Bigard; Gad Elmaleh; Jamel Debbouze; Dany Boon; Muriel Robin; Fernand Raynaud; Pierre Desproges; Pierre Richard; Florence Foresti; Michel Leeb; Smaïn; Élie Semoun; Josiane Balasko; Valérie Lemercier; Laurent Gerra; Gérard Jugnot; Jacques Villeret; Kev Adams; Francis Blanche; Pierre Dac 🚀; Yann Lambiel 🚀

### K1306_01 – Name une série de streaming étrangère, sortie depuis 2010, que l'on regarde en France, à Monaco ou en Suisse.
Granice: Fiction non française, sortie depuis 2010 et disponible sur une plateforme de streaming (Netflix, Disney+, Prime Video, Apple TV+, etc.). Ne comptent pas : films, séries françaises, séries sorties avant 2010.
Odgovori: Stranger Things; La Casa de Papel; Squid Game; Bridgerton; Emily in Paris; The Crown; The Witcher; Black Mirror; Narcos; Dark; Sex Education; Ted Lasso; The Boys; Succession; Ozark; Elite; Loki; The Mandalorian; The Last of Us; Cobra Kai 🚀; Babylon Berlin 🚀; Mindhunter; Umbrella Academy; Fleabag; Shogun; House of the Dragon

### K1306_02 – Name une série ou un dessin animé pour enfants, de n'importe quelle décennie, que l'on a regardé en France, à Monaco ou en Suisse.
Granice: Série ou dessin animé conçu pour les enfants, diffusé en France, à Monaco ou en Suisse. Ne comptent pas : films, émissions de variétés, séries pour adultes.
Odgovori: Oggy et les Cafards; Les Schtroumpfs; Pokémon; Bob l'éponge; Heidi; Les Mystérieuses Cités d'Or; Goldorak; Dragon Ball; Les Chevaliers du zodiaque; Sailor Moon; Caillou; Peppa Pig; Paw Patrol; Les Aventures de Tintin; Doraemon; Teletubbies; Bluey; Thomas et ses amis; Les Bisounours; Winx Club; Titeuf; Pingu 🚀; Les Shadoks 🚀; Ulysse 31; Tom-Tom et Nana; Les Mondes engloutis; Il était une fois… la vie

### K1401_01 – Cite un groupe de rock international.
Granice: Groupe d'au moins deux musiciens, de n'importe quel pays (France comprise). Pas de chanteur solo.
Odgovori: The Beatles; Queen; The Rolling Stones; AC/DC; Led Zeppelin; Pink Floyd; U2; Nirvana; Metallica; Guns N' Roses; Red Hot Chili Peppers; Coldplay; Oasis; Green Day; Eagles; The Doors; Bon Jovi; Radiohead; Pearl Jam; Blur; Muse; Deep Purple; Black Sabbath; Iron Maiden; Scorpions; Kiss; Dire Straits; Genesis; The Cure; Depeche Mode; Foo Fighters; Linkin Park; The Clash; Sex Pistols; Aerosmith; Motörhead 🚀; Les Négresses Vertes 🚀; The Velvet Underground; Ramones

### K1401_02 – Cite une chanteuse solo connue.
Granice: Femme qui chante seule sous son propre nom, de n'importe quel pays. Pas de groupe et pas de duo.
Odgovori: Madonna; Céline Dion; Beyoncé; Rihanna; Lady Gaga; Whitney Houston; Mylène Farmer; Édith Piaf; Dalida; Christine and the Queens; Shakira; Adele; Taylor Swift; Aya Nakamura; Angèle; Vanessa Paradis; Françoise Hardy; Amy Winehouse; Lana Del Rey; Britney Spears; Mariah Carey; Aretha Franklin; Tina Turner; Dua Lipa; Ariana Grande; Kylie Minogue; Barbara; Juliette Gréco; Jane Birkin; Carla Bruni; Zaz; Louane; Indila; Alizée; Ella Fitzgerald; Billie Holiday; Nina Simone; Dolly Parton; Kate Bush 🚀; Björk 🚀

### K1402_01 – Cite un instrumentiste de renommée mondiale, né ou actif en France, en Suisse ou à Monaco.
Granice: Interprète jouant d'un instrument (violon, piano, guitare, flûte, etc.) ; ni chanteur ni chef d'orchestre seul ; il faut un lien avec la France, la Suisse ou Monaco (naissance, formation ou carrière).
Odgovori: Renaud Capuçon; Stéphane Grappelli; Django Reinhardt 🚀; Jean-Pierre Rampal; Maurice André; Michel Petrucciani; Richard Galliano; Martha Argerich; Clara Haskil 🚀; Andreas Vollenweider; Heinz Holliger

### K1403_01 – Cite une danse connue en France, en Suisse ou à Monaco, de salon, folklorique, de club ou de scène.
Granice: Une danse précise (pas un genre musical, pas un terme générique comme « danse de salon »). Elle doit être connue dans la région, même si elle vient d'ailleurs.
Odgovori: Tango; Valse; Cancan; Salsa; Rumba; Samba; Cha-cha-cha; Paso doble; Charleston; Twist; Polka; Bourrée; Hip-hop; Breakdance; Claquettes; Farandole; Mazurka; Bachata; Mambo; Boléro; Zouk; Fox-trot; Quadrille; Java; Gigue; Jive; Tarentelle; Sardane 🚀; Lambada 🚀; Madison

### K1404_01 – Cite un type d'artiste de cirque ou de rue qu'on peut voir en France, en Suisse ou à Monaco.
Granice: Un type d'artiste ou une discipline de cirque ou de rue (par ex. jongleur, clown), pas le nom d'un cirque, d'une compagnie ou d'une personne précise.
Odgovori: jongleur; clown; mime; acrobate; équilibriste; funambule; magicien; trapéziste; cracheur de feu; avaleur de sabres 🚀; dompteur; dresseur; contorsionniste; monocycliste; échassier; homme-statue 🚀; marionnettiste; ventriloque; diaboliste; fakir; écuyère

### K1405_01 – Cite un chanteur ou une cantatrice d'opéra célèbre.
Granice: Toutes époques et nationalités, ayant chanté sur scène à l'opéra ; pas les chanteurs de variété seulement.
Odgovori: Maria Callas; Luciano Pavarotti; Plácido Domingo; José Carreras; Enrico Caruso; Montserrat Caballé; Renée Fleming; Cecilia Bartoli; Jessye Norman; Joan Sutherland; Anna Netrebko; Andrea Bocelli; Leontyne Price; Renata Tebaldi; Juan Diego Flórez; Jonas Kaufmann; Roberto Alagna; Natalie Dessay; Feodor Chaliapin; Lily Pons 🚀; Régine Crespin; Gabriel Bacquier; Véronique Gens; Sabine Devieilhe; Maria Malibran 🚀; Kathleen Battle; Mirella Freni; Victoria de los Ángeles; Nellie Melba; Beverly Sills; Kiri Te Kanawa; Angela Gheorghiu; Elina Garanca; Fritz Wunderlich; Dietrich Fischer-Dieskau; Ruggero Raimondi; Jussi Björling; Mady Mesplé; Lauritz Melchior; Samuel Ramey; José van Dam; Leo Nucci; Michel Sénéchal; Jean de Reszke; Ileana Cotrubaș; Edita Gruberová; Ermonela Jaho

### K1406_01 – Cite un musicien ou une musicienne mort(e) jeune, entre 20 et 39 ans, quel que soit le genre ou l'époque.
Granice: Chanteur, chanteuse, instrumentiste ou compositeur décédé entre 20 et 39 ans ; ne compte pas une mort avant 20 ans ni à 40 ans ou plus.
Odgovori: Wolfgang Amadeus Mozart; Frédéric Chopin; Janis Joplin; Jimi Hendrix; Jim Morrison; Kurt Cobain; Amy Winehouse; Bob Marley; Claude François; Georges Bizet 🚀; Franz Schubert; Daniel Balavoine; Tupac Shakur; The Notorious B.I.G.; Buddy Holly; Mike Brant 🚀; Brian Jones; Otis Redding; Ian Curtis; Jeff Buckley; Charlie Parker; Hank Williams; Jim Croce; Nick Drake; Gram Parsons

### K1501_01 – Nomme un peintre célèbre étudié en cours d'arts plastiques.
Granice: Peintre reconnu, de toute époque ou nationalité ; ni sculpteur ni architecte ; un seul peintre par réponse.
Odgovori: Léonard de Vinci; Rembrandt; Vincent van Gogh; Claude Monet; Pablo Picasso; Henri Matisse; Salvador Dalí; René Magritte; Michel-Ange; Raphaël; Sandro Botticelli; Titien; Johannes Vermeer; Pierre Paul Rubens; Édouard Manet; Pierre-Auguste Renoir; Edgar Degas; Paul Cézanne; Paul Gauguin; Georges Seurat; Georges Braque; Wassily Kandinsky; Piet Mondrian; Frida Kahlo; Marc Chagall; Gustav Klimt; Edvard Munch; Francisco de Goya; Diego Velázquez; El Greco; Le Caravage; Albrecht Dürer; Pieter Bruegel l'Ancien; Nicolas Poussin; Antoine Watteau; Jean-Honoré Fragonard; Eugène Delacroix; Jean-Auguste-Dominique Ingres; Gustave Courbet; Jean-François Millet; Henri de Toulouse-Lautrec; Andy Warhol; Jackson Pollock; Mark Rothko; Edward Hopper; Paul Klee; Joan Miró; Amedeo Modigliani; Fernand Léger; William Turner; Hieronymus Bosch; Giotto; Jan van Eyck; Ferdinand Hodler; Félix Vallotton 🚀; Katsushika Hokusai 🚀

### K1502_01 – Cite un objet, autre que la papeterie, qu'un élève range dans son cartable pour aller à l'école.
Granice: Hors stylos, crayons, cahiers, trousse et autres fournitures scolaires ; objets courants que les élèves emportent à l'école en France, en Suisse ou à Monaco.
Odgovori: Gourde; Goûter; Sandwich; Pomme; Boîte à goûter; Bonbons; Téléphone portable; Clés; Porte-monnaie; Manuel scolaire; Mouchoirs; Lunettes; Doudou 🚀; Casquette; Parapluie; Chaussons; Tablette; Écouteurs; Inhalateur 🚀; Carte de transport; Écharpe; Gants

### K1502_02 – Cite un objet qu'un élève range dans son sac de sport pour le cours de sport ou de natation à l'école.
Granice: Affaires apportées pour le cours d'EPS ou de natation ; sans le sac lui-même, sans vêtements de ville ni nourriture.
Odgovori: Tenue de sport; Baskets; Short; T-shirt; Survêtement; Sweat; Chaussettes; Gourde; Serviette; Maillot de bain; Tongs; Bonnet de bain 🚀; Lunettes de piscine; Protège-dents 🚀; Gel douche; Déodorant; Brosse à cheveux; Élastique à cheveux; Coupe-vent; Casquette; Brassards

### K1503_01 – Name un jeu de société qui se joue sur un plateau.
Granice: Uniquement les jeux de plateau ; pas les jeux de cartes ni les jeux vidéo.
Odgovori: Monopoly; Jeu de l'oie; Dames; Échecs; Scrabble; Puissance 4; Cluedo; Trivial Pursuit; Risque; Labyrinthe; Othello; Backgammon; Go; Mastermind; Petits chevaux 🚀; Awalé 🚀

### K1503_02 – Name un jeu vidéo classique ou une console de jeux qui a marqué l'enfance.
Granice: Jeux ou consoles des années 1970 à 2000 ; pas les jeux récents ni les jeux mobiles.
Odgovori: Super Mario Bros.; Tetris; Pac-Man; Sonic; Game Boy; PlayStation; Pokémon; Pong; Nintendo 64; Super Nintendo; Mega Drive; Donkey Kong; The Legend of Zelda; Space Invaders; Nintendo Entertainment System; Street Fighter; Crash Bandicoot; Rayman; Lara Croft; Atari 2600; Master System; Lemmings 🚀; Game & Watch 🚀

### K1504_01 – Nomme une poupée, une figurine ou un personnage de jouet (réel ou fictif) que beaucoup d'enfants en France, à Monaco ou en Suisse romande ont possédé.
Granice: Compte : poupées, figurines d'action, figurines et personnages de jouets, réels ou fictifs. Ne compte pas : les personnages de films ou de livres cités sans lien avec un jouet, ni les jeux de société.
Odgovori: Barbie; Ken; Playmobil; Lego; Schtroumpf; Tintin; Mickey; Minnie; Pokémon; Mario; Tortues Ninja; Bisounours; Winnie l'ourson; Hello Kitty; Polly Pocket; Petit Ours Brun; Tchoupi; Corolle; Baby Born; Action Man; Trolls; Monster High; Schleich; Monchhichi 🚀; Furby 🚀

### K1505_01 – Cite un en-cas salé que l'on mange à la récré à l'école (paquet, morceau ou portion à emporter) – pas de bonbons ni de sucreries, pas de sandwichs ni de tartines, pas de plats chauds ni de fruits frais.
Granice: 
Sumnjivo: preklapanje 0.31
Odgovori: Chips; Bretzel; Gressins; Crackers; Cacahuètes; Saucisson; Pop-corn; Cubes de fromage; Babybel; Nachos; Pringles; Cornichons 🚀; Olives 🚀

### K1506_01 – Cite une maladie infantile que beaucoup d'enfants ont attrapée entre les années 70 et les années 2000 dans au moins deux des pays de la région (France, Monaco, Suisse romande).
Granice: Maladie ou affection courante chez les enfants ; pas de remède, de médicament ni de symptôme seul (fièvre, toux).
Sumnjivo: preklapanje 0.40
Odgovori: Rougeole; Varicelle; Oreillons; Rubéole; Coqueluche; Scarlatine; Angine; Otite; Bronchiolite; Bronchite; Croup; Rhume; Conjonctivite; Gastro-entérite; Roséole; Pieds-mains-bouche; Impétigo; Gale; Poux 🚀; Oxyures 🚀

### K1601_01 – Nomme une marque de smartphone vendue en France ou à Monaco.
Granice: Fabricants de téléphones portables, actuels ou anciens ; seule la marque compte, pas les modèles ni les systèmes d'exploitation.
Sumnjivo: preklapanje 0.36
Odgovori: Apple; Samsung; Huawei; Xiaomi; Google; Sony; Nokia; Motorola; Alcatel; LG; HTC; BlackBerry; OnePlus; Honor; Oppo; Asus; Wiko; Crosscall 🚀; Doro; Sharp; Siemens 🚀; Kyocera
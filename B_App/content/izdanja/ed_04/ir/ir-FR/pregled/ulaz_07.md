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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1601_02 – Nomme une application de paiement mobile ou de banque en ligne utilisée en France ou à Monaco.
Granice: Noms d'applications de paiement ou de banque mobile ; pas les banques elles-mêmes, ni les portefeuilles intégrés aux téléphones seuls.
Odgovori: Apple Pay; PayPal; Revolut; Google Pay; Samsung Pay; Lydia; Paylib; Wero; N26; Boursorama; La Banque Postale; Qonto; Hello bank! 🚀; Ma Banque 🚀; BforBank; Monabanq; Fortuneo

### K1603_01 – Cite un titre précis de jeu vidéo connu en France et à Monaco, de toutes les époques.
Granice: Titre d'un jeu précis, pas un personnage, pas une console, pas seulement une franchise ou une entreprise.
Sumnjivo: preklapanje 0.30
Odgovori: Super Mario Bros.; The Legend of Zelda; Tetris; Pac-Man; Minecraft; Fortnite; Pokémon; Call of Duty; Grand Theft Auto; Mario Kart; Candy Crush Saga; Angry Birds; Assassin's Creed; Les Sims; Final Fantasy; Street Fighter; Tomb Raider; Halo; Skyrim; Roblox; FIFA; Rayman; Just Dance; Red Dead Redemption; Wii Sports; Animal Crossing; Rocket League; Among Us; Portal; Half-Life; Doom; Overwatch; League of Legends; Counter-Strike; The Witcher 3; Uncharted; Gran Turismo; Need for Speed; Elden Ring; Dragon Quest; Hearthstone; Goat Simulator 🚀; Untitled Goose Game 🚀

### K1603_02 – Cite un jeu de société ou de cartes joué dans les familles en France et à Monaco, traditionnel ou moderne.
Granice: Seulement un jeu de société ou de cartes; pas un jeu vidéo, pas un sport, pas un jeu d'argent ni de casino.
Sumnjivo: preklapanje 0.44
Odgovori: Monopoly; Scrabble; Uno; Jeu de l'oie; Échecs; Jeu de dames; Belote; Tarot; Bridge; Rami; Yams; Trivial Pursuit; Cluedo; Mille Bornes; Dobble; Jenga; Memory; Qui est-ce ?; Puissance 4; Mikado; Les Aventuriers du rail; Les Colons de Catane; Carcassonne; Risk; Pictionary; Time's Up; Dixit; Jungle Speed; Taboo; Mahjong; Backgammon; Les Petits Chevaux; 7 Wonders; Pandémie; Azul; Codenames; Canasta; Skip-Bo; Go; Coinche 🚀; Trictrac 🚀

### K1604_01 – Cite un logiciel informatique très courant, c'est-à-dire un programme ou une application qu'on installe et utilise sur un ordinateur ou un téléphone.
Granice: Ni site web, ni marque d'ordinateur ou de matériel, ni simple nom de système d'exploitation ; une version précise du logiciel ne compte pas à part.
Odgovori: Word; Excel; PowerPoint; Outlook; Chrome; Firefox; Edge; Safari; VLC; Zoom; Teams; Skype; WhatsApp; Photoshop; Acrobat Reader; WinRAR; 7-Zip; Bloc-notes; Paint; Démineur 🚀; Winamp 🚀

### K1605_02 – Nomme une chaîne de télévision (générale ou thématique) émise en France, en Suisse ou à Monaco.
Granice: Nom d'une chaîne de télévision uniquement ; pas de station de radio, pas de plateforme de streaming, pas de chaîne uniquement en ligne.
Odgovori: TF1; France 2; France 3; Canal+; M6; Arte; France 5; France 4; W9; TMC; Gulli 🚀; RTS Un; RTS Deux; RSI La 1; RSI La 2; SRF 1; Numéro 23 🚀

### K1606_01 – Cite une arnaque ou une attaque informatique connue en France, en Suisse ou à Monaco.
Granice: Nom d'un type d'arnaque ou d'attaque ; pas une marque d'antivirus ni un conseil de prudence.
Odgovori: Hameçonnage; Pourriel; Virus informatique; Rançongiciel; Arnaque sentimentale; Hameçonnage par SMS; Faux colis; Arnaque aux faux investissements; Faux conseiller bancaire; Fraude au président; Fausse amende; Faux support technique; Hameçonnage vocal; Cheval de Troie; Logiciel espion; Usurpation d'identité; Sextorsion; Skimming; Attaque par déni de service; Ver informatique; Enregistreur de frappe; Attaque de l'homme du milieu 🚀; Arnaque nigériane 🚀; Typosquattage; Force brute

### K1701_01 – Cite un film ou une émission de télévision regardé chaque année autour de Noël en France, à Monaco ou en Suisse romande.
Granice: Titre diffusé ou regardé chaque année autour de Noël (film, téléfilm, dessin animé ou émission spéciale). Ne comptent pas les films de Noël sortis une seule fois, ni les chansons.
Odgovori: Maman, j'ai raté l'avion !; Le Grinch; Le Pôle express; Love Actually; Un chant de Noël; Le Père Noël est une ordure 🚀; Miracle sur la 34e rue; Arthur, sauve Noël; Rudolph, le petit renne au nez rouge; Piège de cristal 🚀

### K1702_01 – Cite un jeu, un concours ou un stand typique d'une fête de village.
Granice: Jeu, concours ou stand courant lors d'une fête de village en France, en Suisse ou à Monaco ; pas de fête foraine à grand spectacle, pas de nom de ville ni de fête précise.
Odgovori: tir à la carabine; pêche aux canards; course en sac; chamboule-tout; jeu de massacre; jeu de quilles; tombola; concours de pétanque; barbe à papa; mât de cocagne; tir à l'arc; lancer d'anneaux; course de brouettes 🚀; lancer de fers à cheval 🚀

### K1702_02 – Cite un vêtement ou un accessoire du costume traditionnel.
Granice: Pièce d'habillement ou accessoire porté avec un costume folklorique régional en France, en Suisse ou à Monaco ; pas de costume entier, pas de déguisement de carnaval.
Odgovori: coiffe; sabots; tablier; bonnet; châle; fichu; corset; jupon; gilet; ruban; dentelle; chemisette; cornette 🚀; bragou-braz 🚀

### K1703_01 – Nommez une sucrerie ou pâtisserie typique de Pâques en France, en Suisse ou à Monaco
Granice: Sucreries et pâtisseries traditionnellement faites pour Pâques (chocolat, gâteaux, brioches, etc.) ; pas les plats salés ni les simples décorations
Sumnjivo: malo odgovora (7)
Odgovori: Œuf en chocolat; Lapin en chocolat; Cloche en chocolat; Brioche de Pâques; Œuf en sucre; Pogne de Romans 🚀; Tresse de Pâques 🚀

### K1703_02 – Nommez un travail de jardin ou de terre typique du printemps en France, en Suisse ou à Monaco
Granice: Travaux de jardin ou de culture des champs faits au printemps ; pas les récoltes ni les travaux d'hiver ou d'automne
Odgovori: Semer; Planter; Arroser; Tondre la pelouse; Désherber; Tailler; Labourer; Bêcher; Ratisser; Sarcler; Rempoter; Greffer; Repiquer 🚀; Diviser les vivaces 🚀; Pailler

### K1704_01 – Cite une activité de loisirs typique un jour férié, que l'on pratique pour se détendre ou se divertir.
Granice: Pas de travail, de corvées ménagères ni de courses ; seule l'activité de loisirs compte.
Odgovori: Pique-nique; Barbecue; Randonnée; Promenade; Baignade; Vélo; Cinéma; Lecture; Sieste 🚀; Grasse matinée; Chasse aux œufs 🚀; Repas de famille; Restaurant; Piscine; Visite touristique; Parc d'attractions; Jeux de société; Musée; Pétanque; Jardinage; Camping; Concert; Pêche; Jeux vidéo; Tennis; Sport; Bowling; Escalade; Golf; Peinture

### K1705_01 – Cite un vêtement ou un accessoire porté par la mariée, le marié ou les invités lors d'un mariage en France, à Monaco ou en Suisse romande.
Granice: Vêtement ou accessoire réellement porté lors de la cérémonie ou de la réception ; pas de rituel ni d'usage (le lancer du bouquet ne compte pas).
Odgovori: Robe blanche; Voile; Bouquet; Costume; Smoking; Queue-de-pie; Haut-de-forme; Nœud papillon; Cravate; Boutonnière; Alliance; Gants; Diadème; Voilette; Jarretière 🚀; Coiffe bretonne 🚀; Escarpins; Robe de demoiselle d'honneur; Tailleur; Chapeau

### K1706_01 – Name un vêtement ou un accessoire qu'on porte en automne quand il fait frais ou qu'il pleut, en France, à Monaco ou en Suisse.
Granice: Vêtements et accessoires portés par temps frais ou pluvieux à cette saison ; pas de marques, pas de tenues de sport spécialisées, pas de sous-vêtements.
Odgovori: parapluie; imperméable; ciré; manteau; trench-coat; bottes; bottes de pluie; écharpe; bonnet; gants; pull; gilet; cardigan; veste en cuir; blouson; parka; coupe-vent; doudoune; sweat à capuche; cagoule; foulard; chapeau; casquette; chaussettes en laine; galoches 🚀; pèlerine 🚀

### K1801_01 – Nomme un club de football dont le maillot principal est rouge.
Granice: Clubs de n'importe quel pays dont le maillot est rouge ou majoritairement rouge (y compris rayé rouge et noir, ou rouge et blanc). Ne comptent pas : les équipes nationales et les clubs qui ne jouent en rouge que dans un maillot de rechange.
Odgovori: Liverpool FC; Manchester United; AC Milan; Bayern Munich; SL Benfica; Olympique lyonnais; AS Monaco; Stade rennais; Stade de Reims; Athletic Club; Bayer Leverkusen; FC Bâle; Standard de Liège; Spartak Moscou; 1. FC Kaiserslautern 🚀; Étoile rouge de Belgrade 🚀

### K1802_01 – Cite une compétition de football (coupe ou championnat) connue en France, à Monaco ou en Suisse.
Granice: Compétitions nationales ou internationales, par équipes de clubs ou de pays, masculines ou féminines. Pas de matchs isolés, pas de trophées individuels, pas de compétitions de jeunes.
Odgovori: Ligue des champions; Coupe de France; Ligue 1; Coupe du monde; Championnat d'Europe; Ligue Europa; Coupe de la Ligue; Coupe d'Afrique des nations; Ligue Europa Conférence; Super League; Ligue des nations; Trophée des champions; Coupe du monde des clubs; Copa América; Coupe des confédérations; Coupe Intertoto 🚀; Coupe Mitropa 🚀

### K1803_01 – Cite une nourriture ou une boisson vendue aux supporters lors d'un match de football en France, à Monaco ou en Suisse.
Granice: Un aliment ou une boisson acheté par les supporters dans les stades pendant un match. Pas les restaurants hors stade.
Sumnjivo: preklapanje 0.42
Odgovori: Frites; Bière; Hot-dog; Saucisse; Sandwich; Pop-corn; Cola; Café; Kebab; Crêpe 🚀; Cervelas 🚀; Merguez

### K1804_01 – Cite un pays qui a déjà disputé une Coupe du monde de football.
Granice: Une équipe nationale masculine ayant joué au moins un match dans une phase finale de Coupe du monde, tous continents ; les clubs et les qualifications seules ne comptent pas.
Sumnjivo: preklapanje 0.40
Odgovori: Brésil; Allemagne; Argentine; France; Italie; Espagne; Angleterre; Pays-Bas; Portugal; Belgique; Suisse; Mexique; Uruguay; Maroc; Japon; Corée du Sud; États-Unis; Croatie; Suède; Sénégal; Cameroun; Danemark; Pologne; Serbie; Colombie; Chili; Australie; Nigeria; Ghana; Côte d'Ivoire; Iran; Arabie saoudite; Costa Rica; Tunisie; Algérie; Égypte; Canada; Autriche; Roumanie; Turquie; Afrique du Sud; Russie; Haïti 🚀; Corée du Nord 🚀; Norvège; Écosse; Pays de Galles; Hongrie; Grèce; Paraguay; Pérou; Équateur; Honduras; Nouvelle-Zélande; Qatar; Irak

### K1804_02 – Cite un gardien de but qui a déjà disputé au moins un match pour son équipe nationale.
Granice: Un gardien de but ayant joué au moins un match officiel avec l'équipe nationale de son pays ; un gardien uniquement en club ne compte pas.
Odgovori: Gianluigi Buffon; Manuel Neuer; Iker Casillas; Oliver Kahn; Hugo Lloris; Thibaut Courtois; Lev Yachine; Peter Schmeichel; Fabien Barthez; Mike Maignan; Gianluigi Donnarumma; Alisson Becker; Dino Zoff; Walter Zenga; Gordon Banks; Peter Shilton; Yann Sommer; Jan Oblak; Ederson; Emiliano Martínez; Kasper Schmeichel; Pepe Reina; Víctor Valdés; Andoni Zubizarreta; Claudio Taffarel; Rogério Ceni 🚀; Jorge Campos 🚀

### K1805_01 – Nommez un entraîneur ou sélectionneur de football ayant dirigé au moins une équipe (club ou équipe nationale) de France, de Suisse ou de Monaco.
Granice: Seuls comptent les entraîneurs réels ; pas les joueurs ni les dirigeants sans fonction d'entraîneur.
Sumnjivo: malo odgovora (8)
Odgovori: Arsène Wenger; Didier Deschamps; Aimé Jacquet; Raymond Domenech; Roger Lemerre; Guy Roux; Ottmar Hitzfeld 🚀; Vladimir Petković 🚀
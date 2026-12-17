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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1101_02 – Nomme un médicament ou une marque de pharmacie bien connue en France, à Monaco ou en Suisse
Granice: Seulement les marques et noms connus de comprimés, sirops ou crèmes vendus dans ces pays ; pas de marques rares ou locales
Odgovori: Doliprane; Efferalgan; Dafalgan; Paracétamol; Ibuprofène; Advil; Nurofen; Aspirine; Imodium; Smecta; Spasfon; Ventoline; Voltarène; Strepsils; Maalox; Gaviscon; Vicks VapoRub; Lysopaïne; Hansaplast; Betadine; Biafine 🚀; Rennie 🚀

### K1103_01 – Cite un traitement ou une thérapie médicale connu en France, en Suisse romande ou à Monaco.
Granice: Uniquement des traitements ou thérapies (méthodes de soin) ; pas de médicaments, pas de spécialités médicales, pas de parties du corps, pas de maladies.
Odgovori: Chimiothérapie; Radiothérapie; Kinésithérapie; Psychothérapie; Dialyse; Acupuncture; Ostéopathie; Greffe; Thalassothérapie 🚀; Homéopathie; Hormonothérapie; Immunothérapie; Balnéothérapie; Cryothérapie; Zoothérapie 🚀

### K1104_01 – Cite un aliment réputé sain en France, en Suisse ou à Monaco.
Granice: Aliment courant (fruit, légume, céréale, légumineuse, poisson, œuf, produit laitier) reconnu comme bon pour la santé ; pas de compléments alimentaires, pas de boissons, pas d'herbes ni de plantes médicinales.
Sumnjivo: preklapanje 0.33
Odgovori: Pomme; Carotte; Tomate; Banane; Orange; Brocoli; Épinard; Saumon; Lentille; Noix; Amande; Avocat; Fraise; Yaourt; Œuf; Pain complet; Riz complet; Courgette; Kiwi 🚀; Huile d'olive; Pois chiche; Chou kale; Myrtille; Thon; Sardine 🚀; Quinoa; Haricot vert; Betterave; Poireau; Chou-fleur; Poivron; Champignon; Tofu; Flocons d'avoine; Chocolat noir; Pamplemousse; Mangue; Figue; Raisin; Ail; Oignon; Maquereau; Hareng; Cresson; Roquette; Mâche; Chou rouge; Framboise; Cerise; Grenade; Pastèque; Châtaigne; Sarrasin; Graines de chia; Edamame; Cacahuète

### K1105_01 – Name un exercice de renforcement ou d'étirement connu.
Granice: Exercice nommé (ex. pompes, fente) ; pas de mouvement sans nom, pas d'appareil de musculation.
Odgovori: Pompes; Squat; Abdominaux; Fente; Planche; Burpee 🚀; Jumping jack; Tractions; Chat-vache 🚀; Chien tête en bas; Pont fessier; Gainage latéral; Mountain climber; Salutation au soleil; Dips; Posture de l'enfant; Pigeon

### K1105_02 – Name un équipement de protection porté pendant le sport.
Granice: Objet porté sur le corps qui protège contre les chocs ou les blessures ; pas de vêtements ordinaires ni de chaussures.
Odgovori: Casque; Genouillères; Coudières; Protège-tibias; Protège-dents 🚀; Gilet de sauvetage; Lunettes de protection; Gants de boxe; Protège-poignets; Masque d'escrime; Plastron; Coquille 🚀

### K1106_01 – Nomme un objet que l'on trouve dans une salle de bain.
Granice: Objet concret uniquement ; pas de produit (cosmétique, nettoyant, médicament), pas de meuble ou d'installation fixe comme la baignoire ou les toilettes.
Odgovori: Brosse à dents; Peigne; Brosse à cheveux; Miroir; Serviette de bain; Gant de toilette; Tapis de bain; Rideau de douche; Pèse-personne; Sèche-cheveux; Porte-savon; Poubelle; Panier à linge; Verre à dents; Distributeur de savon; Étagère; Armoire de toilette; Rasoir; Pince à épiler; Coupe-ongles; Lime à ongles; Papier toilette; Balai WC; Porte-serviette; Sèche-serviette; Trousse de toilette; Crochet à ventouse 🚀; Bonnet de douche 🚀

### K1106_02 – Nomme une marque de parfum vendue en France ou à Monaco.
Granice: Seul le nom de la marque compte ; pas un nom de parfum, pas une gamme de soins ni de maquillage.
Odgovori: Chanel; Dior; Guerlain; Yves Saint Laurent; Lancôme; Hermès; Givenchy; Jean Paul Gaultier; Kenzo; Paco Rabanne; Cartier; Dolce & Gabbana; Giorgio Armani; Versace; Calvin Klein; Hugo Boss; Thierry Mugler; Carolina Herrera; Narciso Rodriguez; Ralph Lauren; Burberry; Viktor&Rolf; Lacoste; Nina Ricci; Van Cleef & Arpels; Frédéric Malle; Byredo; Le Labo; Diptyque; Acqua di Parma; Bvlgari; Prada; Gucci; Moschino; Valentino; Jo Malone; Creed; Tom Ford; Montblanc; Lalique; Comme des Garçons; Maison Francis Kurkdjian; Serge Lutens; Estée Lauder; Issey Miyake; Lanvin; Rochas; Azzaro; Davidoff 🚀; Ungaro 🚀; Yves Rocher; Clarins; Shiseido; Sisley; Cacharel; Elizabeth Arden; Jean Patou; Guy Laroche; Caron

### K1201_01 – Cite un type de manteau ou de veste.
Granice: Seuls les noms de types de manteaux et de vestes comptent ; pas les matières, les marques, les gilets ni les vêtements de sport comme les maillots.
Odgovori: manteau; veste; parka; doudoune; imperméable; blouson; anorak; trench; duffle-coat; bomber; blazer; veste en jean; coupe-vent; veste polaire; caban; redingote; perfecto; ciré; softshell; cape; veste matelassée; veste de tailleur; vareuse 🚀; canadienne 🚀

### K1202_01 – Nomme un haut porté sur le torse, par exemple en été.
Granice: Vêtement pour le haut du corps (t-shirt, chemise, pull, etc.); pas de pantalons, jupes, chaussures ni accessoires.
Odgovori: Tee-shirt; Chemise; Polo; Débardeur; Pull; Sweat; Gilet; Chemisier; Top; Tunique; Chemise hawaïenne 🚀; Maillot de corps 🚀

### K1202_02 – Nomme un vêtement porté pour faire du sport ou de la gym.
Granice: Vêtement porté pendant une activité sportive ou de fitness (short, legging, survêtement, etc.); pas de chaussures, de chaussettes ni d'accessoires comme casquettes ou gants.
Odgovori: Legging; Short; Survêtement; Brassière de sport; Coupe-vent; Sweat à capuche; Maillot de foot; Tee-shirt de sport; Kimono de judo 🚀; Cuissard; Justaucorps 🚀

### K1203_01 – Cite une marque de chaussures connue en France, à Monaco ou en Suisse.
Granice: Nom de fabricant ou de marque de chaussures (ex. Nike, Bally). Pas un modèle (ex. Stan Smith), pas un type de chaussure, pas un magasin de chaussures.
Odgovori: Nike; Adidas; Puma; Converse; Lacoste; Timberland; Reebok; New Balance; Vans; Birkenstock; Dr. Martens; Crocs; Clarks; Geox; Salomon; Kickers; Eram; Asics; Mephisto; Aigle; Repetto 🚀; Bally 🚀

### K1204_01 – Cite un article du linge de maison (textile pour la maison, pas pour le corps).
Granice: Textiles d'usage domestique : linge de lit, de bain, de table, rideaux. Pas de vêtements, pas de tapis ni de moquette.
Sumnjivo: preklapanje 0.42
Odgovori: serviette de bain; drap; couverture; nappe; rideau; taie d'oreiller; torchon; gant de toilette; housse de couette; alèse 🚀; dessus-de-lit 🚀; chemin de table

### K1204_02 – Cite un motif de tissu courant sur les vêtements ou le linge de maison.
Granice: Motifs imprimés ou tissés sur un tissu (rayures, carreaux, pois, fleurs, animaux). Pas de couleurs seules et pas de noms de matières.
Odgovori: rayures; carreaux; vichy; pois; fleurs; écossais; pied-de-poule; léopard; zigzag; cachemire; camouflage; jacquard; pied-de-coq 🚀; ikat 🚀

### K1205_01 – Cite un bagage ou une valise utilisé pour voyager.
Granice: Bagages et contenants de voyage (valise, sac, malle, trousse) ; pas de sacs à main.
Sumnjivo: preklapanje 0.40
Odgovori: Valise; Sac à dos; Trolley; Sac de voyage; Bagage cabine; Sac de sport; Malle; Trousse de toilette; Sac marin 🚀; Sac polochon 🚀

### K1301_01 – Cite un titre de film ou de série d'espionnage connu en France, à Monaco ou en Suisse romande.
Granice: Titre d'un film ou d'une série d'espionnage (cinéma ou télévision). Un nom de personnage seul (James Bond, Jason Bourne, Ethan Hunt) ne compte pas.
Odgovori: Mission impossible; Goldfinger; Skyfall; Casino Royale; Spectre; Moonraker; Goldeneye; Meurs un autre jour; Vivre et laisser mourir; Les diamants sont éternels; Bons baisers de Russie; Dr No; Permis de tuer; Le monde ne suffit pas; Demain ne meurt jamais; Opération Tonnerre; Rien que pour vos yeux; Au service secret de Sa Majesté; La Mémoire dans la peau; La Mort dans la peau; La Vengeance dans la peau; Le Bureau des légendes; Homeland; Kingsman : Services secrets; OSS 117 : Le Caire, nid d'espions; Alias; L'Espion qui venait du froid; Les Trois Jours du Condor 🚀; La Taupe 🚀

### K1302_01 – Cite une créature magique ou un être fantastique tiré d'un conte ou d'une légende populaire de France, de Monaco ou de Suisse.
Granice: Il faut nommer un type de créature ou d'être surnaturel (par exemple sorcière, géant). Les personnages nommés d'un conte précis, ainsi que les créatures de films ou de séries, ne comptent pas.
Odgovori: Fée; Sorcière; Ogre; Géant; Nain; Lutin; Gnome; Elfe; Farfadet; Korrigan; Dragon; Loup-garou; Troll; Vouivre 🚀; Dame blanche; Croque-mitaine 🚀; Gargouille; Tarasque; Drac; Sirène; Ondine; Fantôme; Revenant; Goule; Licorne; Diable; Esprit follet

### K1303_01 – Cite une sitcom ou série comique diffusée en France ou à Monaco.
Granice: Série à épisodes dont le but est de faire rire ; pas de drame, pas d'information, pas d'émission de variétés ni de sketches isolés.
Sumnjivo: preklapanje 0.31
Odgovori: Friends; The Big Bang Theory; Les Simpson; How I Met Your Mother; Seinfeld; Frasier; Caméra Café; Scènes de ménages; Mariés, deux enfants; Malcolm; Hélène et les garçons; Un gars, une fille 🚀; Fais pas ci, fais pas ça 🚀

### K1303_02 – Cite un feuilleton ou une telenovela au long cours diffusé en France ou à Monaco.
Granice: Série dramatique à épisodes qui se poursuit sur de nombreuses saisons, diffusée au quotidien ou chaque semaine ; pas de série unitaire, pas de film, pas de série policière isolée.
Sumnjivo: malo odgovora (9)
Odgovori: Plus belle la vie; Dallas; Dynastie; Amour, gloire et beauté; Un si grand soleil; Les Feux de l'amour; Demain nous appartient; Santa Barbara 🚀; Les Jours de notre vie 🚀

### K1304_01 – Nomme un monstre ou un méchant de film d'horreur.
Granice: Personnage ou créature issu d'un film d'horreur ; les acteurs, les personnes réelles et les monstres d'autres genres (fantasy, science-fiction pure, comédie) ne comptent pas.
Odgovori: Dracula; Frankenstein; Freddy Krueger; Jason Voorhees; Pennywise; Michael Myers; Chucky; Ghostface; Leatherface; Nosferatu; Momie; Samara; Sadako; Pinhead; Candyman; Jigsaw; Annabelle; Babadook 🚀; Pazuzu 🚀

### K1304_02 – Nomme une saga de cinéma comptant au moins trois films.
Granice: Au moins trois films (suites, préquelles ou reboots) partageant les mêmes personnages ou le même univers ; un film isolé ou une série télévisée ne comptent pas.
Odgovori: Star Wars; Harry Potter; Le Seigneur des anneaux; James Bond; Indiana Jones; Retour vers le futur; Le Parrain; Fast and Furious; Pirates des Caraïbes; Jurassic Park; Matrix; Mission impossible; Terminator; Rocky; Toy Story; Shrek; Die Hard; Alien; Hunger Games; Les Bronzés; Taxi 🚀; OSS 117 🚀
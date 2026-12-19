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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0203_01 – Cite une capitale européenne située au bord d'un fleuve.
Granice: Capitale nationale d'un pays européen, traversée ou bordée par un fleuve ou une rivière; le nom du cours d'eau peut être donné en alias, les villes qui ne sont pas capitales ne comptent pas.
Sumnjivo: preklapanje 0.41
Odgovori: Paris; Londres; Rome; Berlin; Prague; Vienne; Budapest; Bratislava; Belgrade; Berne; Lisbonne; Varsovie; Moscou; Kiev; Bucarest; Riga; Dublin; Amsterdam; Zagreb; Luxembourg 🚀; Madrid; Andorre-la-Vieille 🚀; Ljubljana; Sarajevo; Vilnius; Skopje; Bruxelles

### D0205_01 – Nommez un fleuve d'Europe.
Granice: Tout cours d'eau qui coule en Europe et porte un nom, y compris la Volga et le Danube ; ne comptent pas les ruisseaux sans nom, les fleuves hors d'Europe et les noms de régions ou de villes.
Sumnjivo: preklapanje 0.37
Odgovori: Danube; Volga; Rhin; Rhône; Loire; Seine; Tamise; Elbe; Oder; Pô; Garonne; Don; Tibre; Meuse; Vistule; Dniepr; Ebre; Douro; Tage; Escaut; Marne; Dordogne; Weser; Main; Shannon; Saône; Aar; Moselle; Neva; Dniestr; Inn; Drave; Save; Tisza; Vltava; Dvina; Neckar; Ems; Severn; Doubs; Ticino 🚀; Kama 🚀

### D0402_01 – Cite un glacier européen.
Granice: Tout glacier nommé d'Europe compte (Alpes, Pyrénées, Scandinavie, Islande, Autriche, etc.) ; les glaciers hors d'Europe, les lacs glaciaires et les sommets seuls ne comptent pas.
Odgovori: Aletsch; Mer de Glace; Vatnajökull; Glacier des Bossons; Glacier du Rhône; Argentière; Pasterze; Gorner; Morteratsch; Jostedalsbreen 🚀; Hintereisferner; Glacier Blanc 🚀; Glacier de Tré-la-Tête; Unteraargletscher

### D0403_01 – Cite une île située dans un fleuve, une rivière ou un lac en France, en Suisse ou à Monaco.
Granice: Seules les îles d'eau douce comptent (fleuve, rivière, lac) ; les îles de mer ou côtières ne comptent pas.
Odgovori: Île de la Cité; Île Saint-Louis; Île Barbe 🚀; Île de la Barthelasse; Île Saint-Pierre; Île Rousseau 🚀; Île de Vassivière; Île de la Jatte; Île de Nantes; Île des Impressionnistes

### D0406_01 – Nommez une rivière de la région (France, Suisse ou Monaco) réputée pour le rafting, le canoë ou le kayak.
Granice: Seuls les noms de cours d'eau situés en France ou en Suisse et pratiqués pour le rafting, le canoë ou le kayak comptent. Les lacs, les rapides isolés, les sections sans nom propre et les simples ruisseaux ne comptent pas.
Odgovori: Ardèche; Durance; Verdon; Tarn; Dordogne; Isère; Drôme; Allier 🚀; Ariège 🚀; Ubaye; Hérault; Aude; Gave de Pau; Ticino; Vorderrhein

### D0505_01 – Nommez un sport ou une activité nautique que l'on pratique au bord de la mer pendant les vacances.
Granice: Compte tout sport ou toute activité pratiqués dans ou sur l'eau de mer ; ne comptent pas la simple baignade, la natation en piscine ni les activités uniquement sur un lac.
Odgovori: Planche à voile; Surf; Kitesurf; Plongée sous-marine; Snorkeling; Ski nautique; Jet-ski; Wakeboard; Paddle; Kayak de mer; Voile; Canoë; Bodyboard; Pédalo; Bouée tractée; Parachute ascensionnel; Plongée en apnée; Banana boat; Pêche sous-marine; Motonautisme; Longe-côte 🚀; Flyboard 🚀

### D0506_01 – Nomme un grand aéroport d'Europe connu des voyageurs français et monégasques, par son nom ou par sa ville.
Granice: Aéroport international très fréquenté d'Europe, cité par son nom ou sa ville ; les petits aéroports régionaux et de loisirs ne comptent pas.
Odgovori: Paris-Charles-de-Gaulle; Paris-Orly; Nice Côte d'Azur; Genève-Cointrin; Zurich; Lyon-Saint-Exupéry; Marseille-Provence; Bâle-Mulhouse; Londres-Heathrow; Londres-Gatwick; Francfort; Munich; Amsterdam-Schiphol; Bruxelles-National; Madrid-Barajas; Barcelone-El Prat; Rome-Fiumicino; Milan-Malpensa; Milan-Linate; Venise-Marco-Polo; Lisbonne-Portela; Vienne-Schwechat; Istanbul; Dublin; Copenhague-Kastrup; Helsinki-Vantaa; Stockholm-Arlanda; Varsovie-Chopin; Berlin-Brandebourg; Düsseldorf; Cologne-Bonn; Athènes; Malte-Luqa; Oslo-Gardermoen; Prague-Ruzyně; Budapest-Ferenc-Liszt; Rome-Ciampino 🚀; Bergame-Orio al Serio 🚀

### D0605_01 – Cite un type de bâtiment.
Granice: Un type de bâtiment défini par son usage ou sa forme (maison, église, usine) ; pas un monument précis avec un nom propre, pas une partie de bâtiment, pas un engin de chantier.
Odgovori: maison; église; usine; école; hôpital; château; mairie; gare; théâtre; musée; bibliothèque; hôtel; immeuble; ferme; grange; chapelle; cathédrale; temple; mosquée; synagogue; entrepôt; hangar; garage; stade; caserne; prison; tour; monastère; abbaye; palais; villa; chalet; cabane; lycée; collège; université; marché couvert; serre; moulin; phare; aéroport; supermarché; restaurant; café; lavoir 🚀; pigeonnier 🚀

### D0901_01 – Cite une garniture de pizza courante en France, à Monaco ou en Suisse.
Granice: Seuls les ingrédients qui garnissent la pizza comptent ; les noms de pizzas, les pâtes et les sauces de base ne comptent pas.
Odgovori: Jambon; Champignons; Mozzarella; Fromage; Olives; Chorizo; Anchois; Poivrons; Oignons; Thon; Oeuf; Merguez; Chèvre; Lardons; Poulet; Chèvre miel; Gorgonzola; Roquette; Artichauts; Câpres; Pepperoni; Crème fraîche; Saumon fumé; Ananas 🚀; Pommes de terre; Raclette 🚀; Viande hachée; Kebab; Piment; Basilic; Origan; Thym

### D1002_01 – Cite un modèle de break, de monospace ou de véhicule utilitaire familial vendu en France et à Monaco.
Granice: Compte uniquement les break, monospaces (MPV) et utilitaires/ludospaces de série ; les SUV, citadines et berlines classiques ne comptent pas. Le nom du modèle suffit, sans version ni finition.
Odgovori: Renault Espace; Renault Scénic; Renault Kangoo; Renault Trafic; Renault Master; Renault Mégane Estate; Peugeot 308 SW; Peugeot 508 SW; Peugeot Rifter; Peugeot Partner; Peugeot Traveller; Peugeot Expert; Citroën Berlingo; Citroën C4 Picasso; Citroën Spacetourer; Citroën Jumpy; Volkswagen Touran; Volkswagen Sharan; Volkswagen Passat Variant; Volkswagen Golf Variant; Volkswagen Caddy; Volkswagen Transporter; Volkswagen Multivan; Volkswagen Caravelle; Skoda Octavia Combi; Skoda Superb Combi; Ford Galaxy; Ford S-Max; Ford Transit; Ford Tourneo Connect; Ford Focus Break; Opel Zafira; Opel Astra Sports Tourer; Mercedes-Benz Classe V; Mercedes-Benz Vito; Mercedes-Benz Sprinter; Mercedes-Benz Classe E Break; Audi A4 Avant; Audi A6 Avant; BMW Série 3 Touring; Volvo V90; Toyota Corolla Touring Sports; Toyota Proace Verso; Fiat Ducato; Fiat Scudo; Dacia Logan MCV; Dacia Jogger; Dacia Lodgy 🚀; Dacia Dokker 🚀; Seat Alhambra

### D1003_01 – Cite une pièce du moteur d'une voiture.
Granice: Pièce située à l'intérieur du moteur ou fixée directement sur le bloc moteur ; ne comptent pas les pièces de carrosserie, de freinage, de transmission ni d'échappement.
Odgovori: Piston; Vilebrequin; Culasse; Soupape; Arbre à cames; Bloc-moteur; Carter d'huile; Bielle; Segment; Injecteur; Turbo; Collecteur d'admission; Pompe à eau; Pompe à huile; Cylindre; Volant moteur; Démarreur; Alternateur; Carburateur; Jauge d'huile 🚀; Culbuteur 🚀; Joint de culasse

### D1101_01 – Nommez un instrument ou un appareil médical qu'on trouve dans un cabinet médical en France, à Monaco ou en Suisse.
Granice: Seuls les outils et appareils utilisés pour examiner ou soigner un patient comptent ; pas les médicaments, pas le mobilier (table d'examen, fauteuil), pas les consommables (gants, compresses) et pas les équipements réservés aux hôpitaux ou aux blocs opératoires.
Odgovori: Stéthoscope; Tensiomètre; Thermomètre; Seringue; Otoscope; Marteau réflexe 🚀; Abaisse-langue; Pèse-personne; Oxymètre de pouls; Glucomètre; Bistouri; Échographe; Électrocardiographe; Ophtalmoscope; Toise 🚀; Spéculum; Pince; Spiromètre; Nébuliseur; Défibrillateur; Doppler fœtal; Dermatoscope; Lampe d'examen

### D1204_01 – Cite une marque de vêtements connue en France, en Suisse ou à Monaco.
Granice: Nom d'une marque ou maison qui crée et vend des vêtements (mode, prêt-à-porter, sport) ; pas un simple type de vêtement, pas une matière, pas un grand magasin généraliste.
Sumnjivo: preklapanje 0.47
Odgovori: Chanel; Louis Vuitton; Hermès; Dior; Yves Saint Laurent; Givenchy; Balmain; Lacoste; Petit Bateau; Kiabi; Jacadi 🚀; Sandro; Maje; Zadig & Voltaire; Nike; Adidas; Puma; Zara; H&M; Uniqlo; Mango; Benetton; Levi's; Diesel; Calvin Klein; Tommy Hilfiger; Ralph Lauren; Hugo Boss; Armani; Gucci; Prada; Versace; Max Mara; Burberry; Eden Park; Saint James 🚀; Armor-Lux; Décathlon; The North Face; Columbia; Esprit; C&A; Celio; Bershka; Pull&Bear; Jules; Promod

### D1205_01 – Cite une pierre précieuse ou fine utilisée en bijouterie ou collectionnée.
Granice: Pierres naturelles (minéraux ou roches) connues et utilisées en bijouterie ou collectionnées; ne comptent pas les perles, l'ambre, le corail, les métaux et les matières artificielles.
Odgovori: diamant; rubis; saphir; émeraude; topaze; améthyste; opale; turquoise; grenat; jade; aigue-marine; tourmaline; lapis-lazuli 🚀; onyx; agate; quartz; citrine; morganite; péridot; zircon; spinelle; tanzanite; malachite; jaspe; cornaline; obsidienne 🚀; hématite; labradorite; sodalite

### D1501_01 – Cite un instrument de musique que les élèves apprennent ou jouent en cours de musique.
Granice: Compte tout instrument que des élèves apprennent ou jouent à l'école, au collège, au lycée ou au conservatoire, en France, en Suisse ou à Monaco ; le chant ne compte pas, ni les objets qui ne sont pas des instruments.
Odgovori: piano; flûte à bec; guitare; violon; batterie; xylophone; trompette; clarinette; saxophone; flûte traversière; violoncelle; triangle; tambourin; trombone; tuba; accordéon; harpe; contrebasse; ukulélé; harmonica; glockenspiel; métallophone; djembé; maracas; cymbales; alto; cor d'harmonie; basson; hautbois; orgue; mélodica 🚀; ocarina 🚀

### D1502_01 – Cite un matériel ou un outil utilisé en cours d'arts plastiques à l'école.
Granice: Compte les matériaux et outils servant à créer des œuvres en cours d'arts plastiques ou de dessin ; ne compte pas les simples fournitures de papeterie comme la gomme, la règle, la colle, les ciseaux ou le taille-crayon.
Odgovori: pinceau; peinture à la gouache; aquarelle; pastel; fusain; pâte à modeler; argile; chevalet; palette; toile; papier canson; éponge; craie grasse; encre de Chine; papier mâché; gouache en tube; estompe 🚀; gouge à linogravure 🚀; tampon encreur; pochoir; plâtre

### D1504_01 – Cite un animal en peluche ou en tissu que les enfants aimaient beaucoup en France, à Monaco ou en Suisse romande.
Granice: Compte uniquement un animal représenté comme jouet en peluche ou en tissu ; ne comptent pas les poupées, les figurines en plastique ou en résine, les personnages humains, les animaux vivants ni les animaux réels sans forme de jouet.
Odgovori: ours; lapin; chien; chat; éléphant; girafe; singe; lion; panda; mouton; cochon; hippopotame; pingouin; tigre; koala; renard; loup; grenouille; vache; tortue; canard; dinosaure; hibou; crocodile; requin; hérisson; pieuvre 🚀; lama 🚀

### D1506_01 – Cite une activité sportive que les enfants pratiquaient pendant les grandes vacances d'été (années 70 à 2000) dans au moins deux des pays de la région (France, Monaco, Suisse romande).
Granice: Activité sportive pratiquée par les enfants pendant les vacances d'été entre les années 70 et 2000, en France, à Monaco ou en Suisse romande ; les sports d'hiver et les cours de gym scolaires ne comptent pas.
Odgovori: Natation; Vélo; VTT; Roller; Planche à roulettes; Football; Basket-ball; Volley-ball; Beach-volley; Tennis; Tennis de table; Badminton; Pétanque; Minigolf; Athlétisme; Rugby; Canoë-kayak; Voile; Planche à voile; Accrobranche; Équitation; Char à voile 🚀; Tir à l'arc 🚀

### D1801_01 – Cite un club de football dont le maillot principal est rayé.
Granice: Le maillot principal doit être rayé (rayures verticales ou horizontales) ; un club dont le maillot est uni avec seulement des bordures rayées ne compte pas. Tous les pays sont acceptés.
Odgovori: Juventus; FC Barcelone; AC Milan; Newcastle United; Celtic; RC Strasbourg; Sampdoria; Athletic Club; Sporting CP; Southampton; Udinese 🚀; Stoke City 🚀

### D1803_01 – Nommez un élément physique ou un objet que l'on trouve dans l'enceinte d'un stade de football.
Granice: Élément fixe ou objet présent dans un stade de football, valable partout dans la région ; pas de personnes, pas d'actions, pas de noms de stades ni de marques.
Odgovori: Pelouse; Tribune; But; Filet; Tableau d'affichage; Écran géant; Banc de touche; Drapeau de corner; Vestiaires; Projecteurs; Sièges; Panneaux publicitaires; Main courante; Buvette; Loge; Rond central; Surface de réparation; Toit; Tunnel; Parking; Piste d'athlétisme 🚀; Horloge 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0302_01 – Name un métier ferroviaire du personnel qui travaille en gare ou à bord d'un train.
Granice: Uniquement le personnel en contact avec les voyageurs en gare ou dans les trains, dans la région (FR, CH). Pas les métiers d'atelier, de voie ou de bureau.
Sumnjivo: malo odgovora (9)
Odgovori: Conducteur de train; Contrôleur; Chef de bord; Chef de gare; Agent d'accueil 🚀; Agent commercial; Hôtesse de bord; Aiguilleur 🚀; Agent de quai

### K0302_02 – Name une ligne de train touristique de montagne, panoramique, à crémaillère ou patrimoniale dans la région.
Granice: Ligne ferroviaire ouverte au public surtout pour le tourisme, en France ou en Suisse (Monaco n'a pas de chemin de fer). Pas les TGV, TER ou trains du quotidien.
Odgovori: Glacier Express; Bernina Express; Train Jaune; Golden Pass; Gornergrat; Jungfraubahn; Pilatus; Rigi; Train du Montenvers; Chemin de fer de la Rhune 🚀; Mont-Blanc Express; Chemin de fer du Vivarais; Train des Pignes; Brienz Rothorn Bahn; Schynige Platte 🚀

### K0303_01 – Nomme une marque de voiture particulière vendue ou fabriquée en Europe.
Granice: Compte : les marques de voitures de tourisme (Renault, Peugeot, Mercedes…). Ne compte pas : modèles, sous-marques sportives (comme AMG), motos, camions, utilitaires.
Odgovori: Renault; Peugeot; Citroën; Mercedes-Benz; BMW; Audi; Volkswagen; Opel; Fiat; Ford; Toyota; Honda; Nissan; Mazda; Hyundai; Kia; Skoda; Seat; Cupra; Dacia; Volvo; Alfa Romeo; Lancia; Ferrari; Lamborghini; Porsche; Maserati; Bugatti; Aston Martin; Rolls-Royce; Bentley; Jaguar; Land Rover; Mini; Smart; Tesla; DS Automobiles; Alpine; Lotus; McLaren; Lada; Trabant 🚀; Tatra 🚀

### K0303_02 – Nomme une pièce ou un accessoire d'une voiture, à l'intérieur ou à l'extérieur.
Granice: Compte : toute pièce mécanique, électrique ou accessoire d'une voiture. Ne compte pas : marques, modèles, carburant ou autres fluides.
Odgovori: volant; pneu; rétroviseur; pare-brise; phare; essuie-glace; ceinture de sécurité; airbag; frein; moteur; embrayage; boîte de vitesses; pot d'échappement; radiateur; batterie; alternateur; démarreur; capot; coffre; portière; pare-chocs; klaxon; clignotant; feu arrière; toit ouvrant; siège; tableau de bord; levier de vitesses; pédale d'accélérateur; amortisseur; jante; roue de secours; essuie-vitre; lunette arrière; becquet; vitre; allume-cigare 🚀; pot catalytique 🚀

### K0304_01 – Cite un lieu, une étape ou un service que l'on trouve dans un aéroport (terminal, enregistrement, contrôle, embarquement, arrivée).
Granice: Compte : les étapes et lieux à l'intérieur de l'aéroport pour les passagers. Ne compte pas : les noms d'aéroports, de compagnies aériennes ou de villes.
Odgovori: Enregistrement; Contrôle de sécurité; Porte d'embarquement; Duty free; Tapis à bagages; Contrôle des passeports; Douane; Carte d'embarquement; Salle d'embarquement; Salon d'affaires; Bureau de change; Tableau d'affichage des vols; Passerelle d'embarquement; Consigne à bagages; Zone de transit; Navette aéroport; Bureau des objets trouvés 🚀; Pèse-bagages 🚀

### K0304_02 – Cite un métier ou une fonction de l'aviation que l'on trouve dans un aéroport ou à bord d'un avion (équipage, personnel au sol, contrôle).
Granice: Compte : les professions et fonctions du transport aérien (équipage, personnel au sol, contrôle, sécurité, entretien). Ne compte pas : les noms de compagnies aériennes ou d'aéroports.
Odgovori: Pilote; Copilote; Hôtesse de l'air; Chef de cabine; Personnel navigant commercial; Contrôleur aérien; Agent d'escale; Agent d'enregistrement; Bagagiste; Mécanicien aéronautique; Agent de sûreté; Pompier d'aéroport; Météorologue aéronautique; Dispatcher; Marshaller 🚀; Effaroucheur 🚀

### K0305_01 – Cite une ville de la région dotée d'un funiculaire ou d'un téléphérique ouvert au public.
Granice: Seules les villes ou localités où une ligne de funiculaire ou de téléphérique sert au public. Ni les ascenseurs, ni les remontées de station de ski isolées, ni les lignes fermées ou touristiques hors agglomération.
Odgovori: Lyon; Zürich; Lausanne; Grenoble; Bern 🚀; Lugano; Chamonix; Locarno; Lourdes 🚀; Interlaken; Saint-Moritz; Saint-Gervais-les-Bains

### K0306_01 – Cite un fleuve ou une rivière de la région sur lequel circulent des bateaux de transport ou de croisière.
Granice: Cours d'eau (pas de lac, pas de canal seul, pas de mer); le fleuve doit être navigable avec trafic de bateaux réel, pas seulement en théorie.
Odgovori: Rhône; Seine; Loire; Rhin; Garonne; Saône; Marne; Moselle 🚀; Dordogne 🚀; Meuse; Oise; Aar; Yonne

### K0401_01 – Cite un grand lac ou un lac naturel de la région qui a une ville connue sur ses rives.
Granice: Lac naturel ou grand lac avec une ville connue au bord ; le nom du lac compte ; réservoirs et lacs de barrage ne comptent pas.
Sumnjivo: preklapanje 0.44
Odgovori: Lac Léman; Lac de Zurich; Lac des Quatre-Cantons; Lac de Neuchâtel; Lac d'Annecy; Lac du Bourget; Lac Majeur; Lac de Lugano; Lac de Constance; Lac de Thoune; Lac de Bienne; Lac de Zoug; Lac de Brienz; Lac de Gérardmer; Lac de Morat 🚀; Lac de Nantua 🚀

### K0402_02 – Nomme une gorge, un canyon ou une grotte naturelle visités par les touristes en France, en Suisse ou à Monaco.
Granice: Gorges, canyons et grottes naturels nommés, ouverts aux touristes en France, en Suisse ou à Monaco ; les tunnels, mines et carrières artificiels ne comptent pas.
Odgovori: Gorges du Verdon; Gorges de l'Ardèche; Gorges du Tarn; Via Mala; Gouffre de Padirac; Aareschlucht; Grotte des Demoiselles; Aven Armand; Grottes de Vallorbe; Gorges de la Jonte; Gorges de la Bourne; Gorges du Fier; Gorges de l'Hérault; Gorges de la Dourbie; Gorges du Loup; Gorges du Guil; Gorges de Kakouetta; Gorges de Galamus; Gorges de la Diosaz; Grotte de Clamouse; Grotte de Niaux; Grotte de Dargilan; Grotte du Grand Roc; Grotte de la Cocalière; Gorges de l'Areuse 🚀; Gorges du Cians 🚀; Grottes de Réclère; Gorges du Trient; Gorges de la Tamina; Grotte de Choranche; Gorges du Daluis

### K0403_01 – Cite une île de vacances populaire en France, en Suisse ou à Monaco.
Granice: Seulement des îles en mer ou sur un grand lac, connues comme destinations de vacances. Pas les îles de rivière ni les îles sans tourisme.
Sumnjivo: preklapanje 0.46
Odgovori: Corse; Île de Ré; Île d'Oléron; Belle-Île-en-Mer; Noirmoutier; Porquerolles; Port-Cros 🚀; Île d'Yeu; Île de Bréhat; Ouessant; Île Sainte-Marguerite; Île de Brissago 🚀; Île Saint-Pierre

### K0403_02 – Cite une presqu'île ou un cap en France ou à Monaco.
Granice: Seulement des presqu'îles, caps et pointes (promontoires) de la côte ou d'une région. Les îles ne comptent pas.
Odgovori: Presqu'île du Cotentin; Cap Ferret; Cap d'Antibes; Cap Corse; Cap Gris-Nez; Cap de la Hague; Pointe du Raz; Cap Ferrat; Cap Blanc-Nez 🚀; Cap Fréhel; Presqu'île de Crozon; Presqu'île de Quiberon; Presqu'île de Giens; Cap Martin; Cap Camarat; Cap Canaille 🚀; Cap Sicié; Presqu'île de Rhuys

### K0404_01 – Cite une grande forêt ou une région forestière nommée de France ou de Monaco.
Granice: Forêts, bois ou régions forestières nommés ; arbres isolés, parcs et massifs de montagne ne comptent pas.
Odgovori: Forêt de Fontainebleau; Landes de Gascogne; Forêt d'Orléans; Forêt de Compiègne; Forêt de Rambouillet; Forêt de Saint-Germain-en-Laye; Forêt de Sénart; Forêt de Haguenau; Forêt de Tronçais 🚀; Forêt de Chantilly; Forêt de Chaux 🚀; Forêt de Bercé; Forêt de Mormal; Forêt de Bitche; Forêt de Montmorency; Forêt de Chinon

### K0404_02 – Cite une vallée nommée de France ou de Monaco, fluviale ou de montagne.
Granice: Vallées nommées (fluviales ou alpines) ; régions entières, massifs et simples villes ne comptent pas.
Odgovori: Vallée de la Loire; Vallée du Rhône; Vallée de la Seine; Vallée de la Marne; Vallée de la Dordogne; Vallée de la Moselle; Vallée de la Meuse; Vallée de la Garonne; Vallée de la Durance; Vallée de l'Ardèche; Vallée de Chamonix; Vallée de la Maurienne; Vallée de la Vézère 🚀; Vallée de l'Ubaye 🚀; Vallée de la Bruche; Vallée de Munster

### K0405_01 – Cite un animal sauvage menacé ou protégé dans la région.
Granice: Espèces sauvages reconnues comme menacées d'extinction ou protégées par la loi en Suisse, en France ou à Monaco ; pas d'animaux domestiques ni d'élevage.
Sumnjivo: preklapanje 0.33
Odgovori: Loup gris; Ours brun; Lynx boréal; Loutre d'Europe; Castor d'Europe 🚀; Bouquetin des Alpes; Gypaète barbu; Vison d'Europe; Grand tétras; Vautour percnoptère; Tortue d'Hermann; Cistude d'Europe; Apollon 🚀; Desman des Pyrénées; Sonneur à ventre jaune

### K0405_02 – Cite un parc naturel régional ou une réserve de biosphère de la région (pas un parc national).
Granice: Nom officiel d'une aire protégée en Suisse ou en France qui est un parc naturel régional ou une réserve de biosphère ; les parcs nationaux, réserves naturelles et simples sites ne comptent pas.
Odgovori: Parc naturel régional du Vercors; Parc naturel régional du Luberon; Parc naturel régional du Morvan 🚀; Parc naturel régional du Marais poitevin; Parc naturel régional du Queyras; Parc naturel régional de Chartreuse; Réserve de biosphère des Cévennes; Réserve de biosphère de la Camargue; Parc naturel régional des Ballons des Vosges; Parc naturel régional du Haut-Jura; Parc naturel régional des Préalpes d'Azur; Parc naturel régional du Massif des Bauges; Réserve de biosphère de Fontainebleau et du Gâtinais; Réserve de biosphère de l'Entlebuch 🚀; Parc naturel régional du Jura vaudois; Parc naturel régional du Pilat; Parc Adula; Parc Ela; Réserve de biosphère des Vosges du Nord

### K0406_01 – Nomme une cascade célèbre de France ou de Monaco
Granice: Seules les cascades nommées comptent ; fontaines, rapides et chutes sans nom ne comptent pas
Sumnjivo: malo odgovora (7)
Odgovori: Cascade de Gavarnie; Cascade du Voile de la Mariée; Saut du Doubs; Cascade du Hérisson; Cascades de Gimel 🚀; Cascade de Gaube 🚀; Cascade de Runaz

### K0406_02 – Nomme un pont célèbre qui enjambe une rivière en France ou à Monaco
Granice: Ponts nommés et bien connus sur une rivière ; viaducs comptent ; aqueducs, ponts routiers sans rivière et ponts sans nom ne comptent pas
Sumnjivo: preklapanje 0.45
Odgovori: Pont Neuf; Pont Saint-Bénézet; Viaduc de Millau; Pont Alexandre III; Pont des Arts; Pont de Normandie; Pont de la Concorde; Pont d'Iéna; Pont de Pierre; Pont de Tancarville; Pont Valentré 🚀; Pont Mirabeau 🚀

### K0502_01 – Cite une ville européenne, hors de France, de Suisse et de Monaco, où beaucoup de Français, de Suisses et de Monégasques passent un week-end.
Granice: Ville européenne hors CH, FR et MC uniquement ; pas de pays ni de région ; compte les villes visitées pour un court séjour citadin de quelques jours.
Odgovori: Rome; Barcelone; Londres; Venise; Amsterdam; Berlin; Florence; Vienne; Prague; Lisbonne; Madrid; Munich; Milan; Budapest; Bruxelles; Athènes; Naples; Séville; Porto; Dublin; Copenhague; Stockholm; Hambourg; Édimbourg; Salzbourg; Bruges 🚀; Innsbruck; Turin; Cracovie; Ljubljana 🚀

### K0601_01 – Cite un outil de jardinage utilisé à la main.
Granice: Outil manuel employé dans un jardin, un potager ou un champ ; pas d'outil motorisé ou électrique (tondeuse, taille-haie électrique, motoculteur, souffleur).
Odgovori: Bêche; Pelle; Râteau; Binette; Houe; Sécateur; Cisaille; Arrosoir; Fourche; Pioche; Faucille; Faux; Griffe; Plantoir; Transplantoir; Sarcloir; Truelle; Serpe; Scie pliante; Cisaille à haie; Pulvérisateur à main; Serfouette 🚀; Greffoir 🚀
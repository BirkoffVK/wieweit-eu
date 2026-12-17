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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0804_01 – Cite un meuble ou un élément de literie que l'on trouve dans une chambre à coucher.
Granice: Uniquement des meubles et de la literie de chambre (pas de lampes ni de luminaires, pas de noms de magasins).
Odgovori: Lit; Matelas; Sommier; Armoire; Commode; Table de chevet; Oreiller; Couette; Couverture; Drap; Housse de couette; Taie d'oreiller; Traversin; Couvre-lit; Protège-matelas; Coiffeuse; Miroir; Penderie; Rideau; Tapis; Coussin; Lit à baldaquin 🚀; Lit escamotable 🚀

### K0804_02 – Cite un type de lampe ou de luminaire que l'on trouve dans un logement.
Granice: Uniquement des lampes et luminaires (sources de lumière et leurs supports); pas de meubles ni d'accessoires de décoration.
Odgovori: Lustre; Plafonnier; Suspension; Applique; Lampadaire; Lampe de chevet; Lampe de bureau; Spot; Downlight; Rail de spots; Ampoule; Tube néon; Lampe torche; Lanterne; Veilleuse; Guirlande lumineuse; Lampe halogène; Lampe à pétrole 🚀; Lampe à lave 🚀

### K0805_01 – Cite une tâche ménagère que l'on fait régulièrement à la maison.
Granice: Tâches répétées régulièrement dans le logement (ménage, linge, cuisine, vaisselle). Pas les travaux, les réparations ponctuelles, les courses ni les objets et produits de nettoyage.
Odgovori: faire la vaisselle; passer l'aspirateur; faire la lessive; étendre le linge; repasser; faire le lit; sortir les poubelles; plier le linge; ranger; faire la cuisine; mettre la table; débarrasser la table 🚀; balayer; laver le sol; nettoyer la salle de bain 🚀; nettoyer les toilettes; laver les vitres; dépoussiérer; vider le lave-vaisselle; arroser les plantes; nettoyer le four; trier le linge

### K0901_02 – Cite un plat à base de pain comme ingrédient principal, typique de la France, de Monaco ou de la Suisse romande.
Granice: Uniquement des plats cuisinés préparés avec du pain comme ingrédient principal ; pas les types de pain ni les sandwichs.
Sumnjivo: malo odgovora (6)
Odgovori: Pain perdu; Panade 🚀; Croûte au fromage; Pain surprise; Pudding au pain; Chapon 🚀

### K0902_01 – Cite un plat dont l'œuf est l'ingrédient principal et qui est connu en France, à Monaco et en Suisse.
Granice: Le plat doit être surtout composé d'œufs (entiers ou blancs battus). Ne comptent pas les plats où l'œuf n'est qu'un liant, comme la quiche ou les pâtes fraîches.
Odgovori: Omelette; Œufs brouillés; Œufs au plat; Œufs mayonnaise; Œufs mollets; Œufs cocotte; Œufs pochés; Œufs en meurette 🚀; Œufs Bénédicte; Œufs mimosa; Tortilla espagnole; Frittata; Soufflé; Œufs à la neige; Île flottante; Crème renversée; Omelette norvégienne 🚀

### K0903_01 – Cite un plat cuisiné à base de poisson ou de fruits de mer, connu en France, en Suisse romande ou à Monaco.
Granice: Plats cuisinés (soupes, ragoûts, préparations chaudes ou froides) ; pas les noms de poissons ou de fruits de mer crus ou vendus seuls, ni les simples modes de cuisson.
Odgovori: Bouillabaisse; Soupe de poisson; Moules marinières; Moules frites; Sole meunière; Coquilles Saint-Jacques; Homard thermidor; Lotte à l'armoricaine; Brandade de morue; Bourride; Aïoli de morue; Matelote; Anguille au vert; Quenelles de brochet; Truite au bleu; Truite meunière; Filets de perche meunière; Sardines grillées; Papillote de saumon; Gratin de fruits de mer; Turbot sauce hollandaise; Daurade au four; Poulpe à la provençale; Cotriade 🚀; Stocafi à la monégasque 🚀

### K0904_01 – Cite un fruit tropical ou exotique vendu en France, en Suisse ou à Monaco.
Granice: Fruit venant de pays chauds ou importé. Ne comptent pas les fruits de nos régions (pomme, poire, cerise, prune, fraise, raisin, abricot).
Odgovori: Banane; Ananas; Mangue; Avocat; Noix de coco; Papaye; Orange; Citron; Mandarine; Pamplemousse; Citron vert; Grenade; Datte; Figue; Kaki; Fruit de la passion; Litchi; Goyave; Pitaya; Kumquat; Carambole; Physalis; Tamarin; Durian 🚀; Fruit à pain 🚀

### K0905_01 – Cite un cocktail ou une boisson mélangée avec alcool servie dans les bars de France ou de Monaco.
Granice: Uniquement les boissons avec alcool mélangé dans un verre (cocktails, longs drinks, kirs, punchs). Ni bières, vins ou spiritueux purs, ni cafés.
Odgovori: Mojito; Spritz; Gin tonic; Kir; Kir royal; Ti' punch; Caipirinha; Margarita; Negroni; Martini; Piña colada; Bloody Mary; Mimosa; Sangria; Daiquiri; Moscow mule; Old Fashioned; Cosmopolitan; Americano; Bellini; Tequila sunrise; Whisky sour; Hugo; Mai Tai; Long Island Iced Tea 🚀; Sex on the beach 🚀

### K0906_01 – Cite une marque de biscuits ou de cookies vendue dans au moins deux pays de la région.
Granice: Seuls les noms de marques comptent, pas les produits ni les types de biscuits (sablé, spéculoos, madeleine). Les marques de chocolat et de viennoiseries ne comptent pas.
Sumnjivo: malo odgovora (9)
Odgovori: Oreo; LU; Prince; Lotus; Tuc; Kambly 🚀; Bahlsen; Leibniz; Belvita 🚀

### K1001_01 – Cite un accessoire pour voiture que l'on peut installer ou ajouter à l'intérieur de l'habitacle.
Granice: Accessoires vendus en magasin en France et à Monaco, à fixer ou à ajouter dans la voiture ; pas les pièces détachées du moteur.
Odgovori: Tapis de sol; Housse de siège; Coussin lombaire; Support de téléphone; Chargeur allume-cigare; Désodorisant; Store pare-soleil; Filet de coffre; Organisateur de coffre; Housse de volant; Caméra embarquée; Coussin de siège; Porte-gobelet; Lampe LED d'habitacle; Mini-réfrigérateur de voiture 🚀; Peluche de tableau de bord 🚀

### K1001_02 – Cite un objet que l'on range souvent dans la boîte à gants.
Granice: Objets physiques seulement, couramment rangés dans la boîte à gants en France et à Monaco ; pas de documents ni de détails juridiques.
Odgovori: Lunettes de soleil; Mouchoirs en papier; Stylo; Chargeur de téléphone; Bonbons; Carte routière; Lingettes; Baume à lèvres; Pansements; Lampe de poche; Chewing-gum; Briquet; Gilet de sécurité; Clés de rechange; Éthylotest; Couteau suisse 🚀; Peluche porte-bonheur 🚀

### K1002_01 – Nomme un modèle de petite voiture citadine ou compacte vendu en France et à Monaco.
Granice: Un seul modèle par réponse, pas la marque seule ; voitures compactes ou citadines, neuves ou anciennes ; pas d'utilitaires ni de quadricycles.
Odgovori: Renault Twingo; Fiat 500; Renault Clio; Peugeot 208; Opel Corsa; Mini; Smart Fortwo; Fiat Panda; Dacia Sandero; Peugeot 205; Citroën 2CV 🚀; Peugeot 108 🚀; Citroën C1; Toyota Aygo; Ford Ka; Volkswagen up!; Hyundai i10; Dacia Spring; Renault Zoe; Seat Ibiza; Kia Picanto; Skoda Citigo

### K1003_01 – Nomme une marque d'huile moteur ou de carburant vendue dans les stations-service.
Granice: Marques vendues en stations-service ou en magasins de la région (CH, FR, MC) ; pas de constructeurs automobiles ; pas les stations-service elles-mêmes.
Odgovori: TotalEnergies; Shell; BP; Esso; Castrol; Mobil; Motul; Avia; Agrola 🚀; Migrol 🚀

### K1003_02 – Nomme une pièce de la voiture qui s'use et doit être remplacée régulièrement.
Granice: Pièces à durée de vie limitée ; pas les liquides (huile, carburant, liquide de frein) ; pas les pneus.
Odgovori: Plaquettes de frein; Disques de frein; Balais d'essuie-glace; Batterie; Bougies d'allumage; Filtre à air; Filtre à particules; Amortisseurs; Courroie de distribution; Embrayage; Ampoules; Roulement de roue; Rotule; Pompe à eau; Silent-bloc 🚀; Durite 🚀

### K1004_01 – Name un outil qu'on trouve dans un garage ou un atelier de bricolage
Granice: Outils à main ou électroportatifs courants ; pas de pièces de voiture, pas de produits (peinture, colle en tube, huile)
Odgovori: marteau; tournevis; pince; scie; perceuse; clé à molette; niveau à bulle; mètre ruban; cutter; meuleuse; ponceuse; visseuse; scie sauteuse; scie circulaire; étau; équerre; ciseau à bois; rabot; lime; clé Allen; pistolet à colle; burin; maillet; scie à métaux; défonceuse; décapeur thermique; chignole 🚀; boîte à onglets 🚀

### K1004_02 – Name un objet qu'on garde souvent dans le coffre de sa voiture
Granice: Objet pour l'usage quotidien ou les loisirs ; pas de pièces de voiture, pas de matériel de secours (triangle, gilet, trousse de secours, câbles de démarrage)
Odgovori: sacs de courses; parapluie; poussette; valise; sac de sport; sac à dos; glacière; chaise pliante; couverture; serviette de plage; ballon; pack d'eau; parasol 🚀; bottes; raquette; chaussures de rechange; bâche; pelle à neige 🚀

### K1005_01 – Nomme un appareil que l'on recharge ou alimente par USB à la maison.
Granice: Appareils personnels ou domestiques qu'on charge ou alimente via un port USB. Pas les appareils qui se branchent uniquement sur une prise secteur classique.
Odgovori: smartphone; tablette; écouteurs sans fil; enceinte sans fil; montre connectée; batterie externe; liseuse électronique; manette de jeu; appareil photo numérique; caméra connectée; souris sans fil; lampe frontale; lampe de bureau USB; chauffe-mains USB 🚀; tasse chauffante 🚀

### K1005_02 – Nomme un appareil électrique que l'on branche sur une prise de courant dans un foyer.
Granice: Appareils électriques courants que l'on branche sur une prise domestique (cuisine, entretien, loisirs, chauffage, éclairage). Pas les installations fixes câblées comme la plaque encastrée ou le chauffe-eau.
Sumnjivo: preklapanje 0.39
Odgovori: réfrigérateur; lave-linge; four; aspirateur; bouilloire; grille-pain; sèche-cheveux; fer à repasser; cafetière électrique; micro-ondes; lave-vaisselle; télévision; mixeur; robot de cuisine; machine à expresso; ordinateur de bureau; poste radio; congélateur; sèche-linge; ventilateur; lampe de chevet; lisseur à cheveux; radiateur électrique; robot aspirateur; gaufrier; climatiseur mobile; déshumidificateur 🚀; machine à pain 🚀

### K1006_01 – Cite un appareil électronique que l'on trouve souvent dans un salon.
Granice: Appareils électroniques (hors cuisine et soin du corps) présents dans un salon ordinaire ; pas de meubles, pas de pièces de décoration non électroniques.
Odgovori: Téléviseur; Console de jeux; Box internet; Barre de son; Enceinte connectée; Chaîne hi-fi; Lecteur Blu-ray; Poste de radio; Décodeur TV; Home cinéma; Caisson de basses; Platine vinyle; Projecteur vidéo; Amplificateur; Clé de streaming; Routeur Wi-Fi; Cadre photo numérique 🚀; Machine de karaoké 🚀

### K1006_02 – Cite une marque d'électronique grand public (télévisions, audio, vidéo) connue en France, en Suisse et à Monaco.
Granice: Marques de télévisions, d'audio et de vidéo grand public ; pas de marques d'électroménager de cuisine et pas de téléphones ou ordinateurs.
Odgovori: Samsung; Sony; LG; Philips; Panasonic; Sharp; Bose; Yamaha; Thomson; Toshiba; Hisense; TCL; JVC; Pioneer; Bang & Olufsen; Grundig; Sonos; Technics; Xiaomi; Akai; Denon; Marantz; Harman Kardon; Loewe; Teufel; Canton; Metz; Telefunken; Blaupunkt; Revox 🚀; Continental Edison 🚀
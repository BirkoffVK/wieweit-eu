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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30102_01 – Cite une ville d'Europe ou d'Asie qui compte plus d'un million d'habitants.
Granice: La commune elle-même doit dépasser un million d'habitants ; l'agglomération ou la région seule ne compte pas, et la ville doit être située en Europe ou en Asie (Istanbul compte).
Sumnjivo: preklapanje 0.37
Odgovori: Londres; Paris; Berlin; Madrid; Rome; Moscou; Istanbul; Tokyo; Pékin; Shanghai; Séoul; Mumbai; New Delhi; Bangkok; Hambourg; Munich; Barcelone; Vienne; Budapest; Prague; Varsovie; Kiev; Dubaï; Singapour; Bucarest 🚀; Bakou; Erevan 🚀

### D30201_01 – Cite une île appartenant à la France, à Monaco ou à la Suisse.
Granice: Toute île nommée, de toute taille, en mer, dans un lac ou un fleuve, appartenant à la France (outre-mer compris) ou à la Suisse. Ni presqu'île, ni rocher sans nom, ni île d'un pays voisin.
Odgovori: Corse; Réunion; Martinique; Guadeloupe; Tahiti; Île de Ré; Île d'Oléron; Belle-Île-en-Mer; Île d'If; Île de la Cité; Île Saint-Louis; Île de Porquerolles; Île de Noirmoutier; Ouessant; Île d'Yeu; Île Sainte-Marguerite; Île de Bendor 🚀; Île Rousseau 🚀; Île Saint-Pierre; Isole di Brissago; Îles Glénan; Île de Sein; Île de Bréhat; Île Saint-Honorat; Île de Port-Cros; Lavezzi; Cavallo

### D30203_01 – Cite une capitale d'un pays d'Asie.
Granice: Capitale nationale actuelle d'un pays situé en Asie (y compris Moyen-Orient, Asie du Sud-Est et Caucase); ne compte pas les villes non capitales ni les anciennes capitales.
Sumnjivo: preklapanje 0.47
Odgovori: Pékin; Tokyo; Séoul; Bangkok; Singapour; New Delhi; Hanoï; Manille; Jakarta; Kaboul; Téhéran; Bagdad; Riyad; Pyongyang; Kuala Lumpur; Katmandou; Amman; Damas; Beyrouth; Oulan-Bator; Taipei; Phnom Penh; Islamabad; Dacca; Colombo; Bakou; Erevan; Doha; Abou Dhabi; Koweït; Vientiane; Naypyidaw 🚀; Bandar Seri Begawan; Dili; Astana; Tachkent; Malé; Manama; Mascate; Sanaa; Thimphu 🚀; Achgabat; Douchanbé; Bichkek

### D30204_01 – Cite une mer, un golfe ou un détroit qui borde l'Europe ou l'Asie.
Granice: Compte toute mer, tout golfe, toute baie ou tout détroit nommé qui touche l'Europe ou l'Asie ; les océans et les lacs (comme la mer Caspienne) ne comptent pas.
Odgovori: Mer Méditerranée; Mer Noire; Mer du Nord; Mer Baltique; Manche; Mer Rouge; Détroit de Gibraltar; Mer Adriatique; Mer Égée; Golfe de Gascogne; Golfe du Lion; Détroit du Bosphore; Détroit des Dardanelles; Golfe Persique; Mer d'Irlande; Mer Ionienne; Mer Tyrrhénienne; Détroit de Messine; Golfe de Gênes; Mer Jaune; Mer du Japon; Mer de Chine; Mer de Barents; Mer de Marmara 🚀; Détroit de Bonifacio 🚀; Golfe de Finlande; Golfe de Botnie; Détroit de Malacca; Détroit d'Ormuz; Mer Blanche

### D30205_01 – Nommez un sommet des Alpes.
Granice: Sommets isolés et nommés des Alpes, quel que soit le pays (France, Suisse, Italie, Autriche, Allemagne, Slovénie) ; ne comptent pas les massifs, chaînes, cols ou refuges.
Sumnjivo: preklapanje 0.47
Odgovori: Mont Blanc; Cervin; Eiger; Jungfrau; Zugspitze; Großglockner; Dufourspitze 🚀; Dom 🚀; Finsteraarhorn; Mönch; Aiguille Verte; Aiguille du Midi; Dent du Midi; Dent Blanche; Weisshorn; Titlis; Pilatus; Säntis; Wetterhorn; Mont Viso; Gran Paradiso; Barre des Écrins; Pizzo Bernina; Ortler; Triglav; Grand Combin; Bietschhorn; Schreckhorn; Aletschhorn; Piz Palü; Piz Badile; Pelvoux; Les Droites; Monte Disgrazia

### D30206_01 – Cite un pays du Moyen-Orient connu en France et à Monaco.
Granice: Seuls les États généralement considérés comme faisant partie du Moyen-Orient ; ni les régions, ni les villes, ni les pays voisins de l'Europe.
Odgovori: Arabie saoudite; Iran; Israël; Turquie; Irak; Syrie; Liban; Jordanie; Émirats arabes unis; Qatar; Koweït; Yémen; Oman 🚀; Bahreïn 🚀; Palestine

### D30301_01 – Cite des marques de carburant ou de stations-service que l'on trouve sur les routes de France, de Suisse et de Monaco
Granice: Marques ayant au moins une station-service sur les routes de la région ; ne comptent pas les marques de pneus, de voitures ou d'huile sans station.
Odgovori: TotalEnergies; Shell; BP; Esso; Avia; Carrefour; E.Leclerc; Intermarché 🚀; Q8; Agip; Migrol; Coop Pronto; Super U; Auchan; M-Oil 🚀

### D30401_01 – Cite un lac de montagne que l'on peut atteindre à pied par un sentier.
Granice: Lac naturel et nommé, situé en haute montagne en Suisse, en France ou à Monaco, accessible par un sentier de randonnée ; les lacs accessibles seulement en voiture ou les étangs sans nom ne comptent pas.
Sumnjivo: malo odgovora (9)
Odgovori: Lac d'Oeschinen; Lac Blanc; Lac de Derborence 🚀; Lac de Gaube 🚀; Lac d'Ayous; Lac de Tanay; Lac Bleu; Lac d'Arpette; Lac de Lauvitel

### D30501_01 – Cite un objet ou un vêtement qu'on met dans sa valise pour des vacances à la plage.
Granice: Vêtements et objets uniquement, pas de nourriture ni de boissons ; il faut que ce soit un article qu'on emporte réellement pour la plage ou le séjour au bord de la mer.
Odgovori: Maillot de bain; Serviette de plage; Crème solaire; Lunettes de soleil; Chapeau; Casquette; Tongs; Sandales; Bikini; Paréo; Robe d'été; Short; Débardeur; Pull léger; Après-soleil; Seau et pelle; Ballon de plage; Masque et tuba; Palmes; Sac de plage; Appareil photo; Chargeur de téléphone; Adaptateur de prise; Livre; Trousse de toilette; Brosse à dents; Pharmacie de voyage; Sac étanche; Pince à linge 🚀; Bouchons d'oreilles 🚀

### D30503_01 – Nomme une chaîne de montagnes ou un massif où l'on peut faire de la randonnée.
Granice: Une chaîne de montagnes ou un massif montagneux en France ou en Suisse ; pas une ville, pas un sommet isolé, pas une vallée seule.
Odgovori: Alpes; Pyrénées; Massif central; Mont-Blanc; Jura; Vosges; Cévennes; Vercors; Chartreuse; Mercantour; Belledonne; Écrins; Vanoise; Queyras; Forez; Morvan 🚀; Beaufortain 🚀; Alpes bernoises

### D30603_01 – Cite un matériau qui recouvre la toiture ou la façade extérieure d'un bâtiment.
Granice: Matériau de couverture (toit) ou de revêtement extérieur (façade) ; ne comptent pas les matériaux d'isolation ou d'étanchéité seuls, ni les matériaux cachés à l'intérieur.
Odgovori: Tuile; Ardoise; Tôle; Zinc; Cuivre; Plomb 🚀; Lauze 🚀; Chaume; Bardeau bitumé; Fibrociment; Crépi; Enduit; Bardage; Pierre de taille; Brique de parement; Béton apparent; Verre

### D30702_01 – Cite un instrument ou un appareil médical utilisé par les médecins ou le personnel soignant.
Granice: Instruments et appareils servant à examiner, soigner ou surveiller un patient ; pas les médicaments, pas les examens (imagerie, analyses), pas les services ou unités de l'hôpital.
Sumnjivo: preklapanje 0.40
Odgovori: Stéthoscope; Thermomètre; Tensiomètre; Seringue; Aiguille; Défibrillateur; Respirateur; Pompe à perfusion; Bistouri; Scalpel; Ciseaux; Pince hémostatique; Otoscope; Ophtalmoscope; Marteau à réflexes 🚀; Abaisse-langue; Spéculum; Oxymètre de pouls; Glucomètre; Sonde; Cathéter; Brancard; Table d'opération; Autoclave 🚀; Attelle; Bassin; Bouteille d'oxygène; Masque à oxygène; Pompe à insuline; Potence; Dermatoscope; Lampe scialytique; Chariot d'urgence

### D30705_01 – Cite un moyen de paiement ou un service pour payer ou envoyer de l'argent, utilisé en France, en Suisse ou à Monaco.
Granice: Comptent : cartes, espèces, virements, chèques, prélèvements, applications de paiement et services de transfert d'argent. Ne comptent pas : les banques elles-mêmes et les monnaies.
Odgovori: Carte bancaire; Espèces; Virement; Chèque; Prélèvement; Carte de crédit; Paiement sans contact; Apple Pay; Google Pay; PayPal; Visa; Mastercard; Twint; Lydia; Revolut; Western Union; Titre-restaurant; Wero; PostFinance; Chèque-vacances 🚀; Mandat postal 🚀

### D30706_01 – Cite un métier créatif ou artistique (design, arts plastiques, musique ou photographie).
Granice: Compte un métier dont l'activité principale est de créer des œuvres ou des produits dans le design, les arts plastiques, la musique ou la photographie ; ne compte pas les métiers de l'écriture ni de l'informatique, ni les simples loisirs.
Odgovori: Peintre; Photographe; Sculpteur; Musicien; Graphiste; Designer; Illustrateur; Dessinateur; Styliste; Créateur de mode; Chef d'orchestre; DJ; Compositeur 🚀; Modéliste; Décorateur d'intérieur; Producteur de musique; Graveur; Restaurateur d'œuvres d'art; Muraliste; Céramiste; Luthier 🚀

### D30801_01 – Cite un plat salé ou sucré préparé et cuit ou rôti au four, connu en France, à Monaco et en Suisse.
Granice: Compte un plat complet cuit ou rôti au four ; un simple ingrédient, un plat poêlé, bouilli ou mijoté ne compte pas.
Odgovori: Lasagnes; Pizza; Poulet rôti; Quiche lorraine; Crème brûlée; Gratin dauphinois; Tarte Tatin; Hachis parmentier; Gigot d'agneau; Rôti de bœuf; Soufflé au fromage; Tartiflette; Flammekueche; Kougelhopf; Pâté en croûte; Bœuf en croûte; Cannelloni au four; Gratin de courgettes; Moussaka; Clafoutis 🚀; Kouign-amann 🚀

### D30806_01 – Cite un ingrédient qu'on met dans la pâte d'un gâteau maison.
Granice: Seulement des ingrédients qui entrent dans la pâte ou la garniture d'un gâteau fait maison en France, en Suisse ou à Monaco ; pas d'ustensiles, pas de moules, pas de gâteaux tout faits ni de marques.
Odgovori: Farine; Sucre; Œufs; Beurre; Lait; Levure; Sel; Chocolat; Yaourt; Crème fraîche; Amandes; Noix de coco; Fromage blanc; Huile d'olive 🚀; Eau de fleur d'oranger 🚀

### D30906_01 – Cite un snack salé ou une saveur de chips vendu dans au moins deux pays de la région.
Granice: Compte les chips, fruits secs salés, bretzels, pop-corn, gressins et autres snacks salés, ainsi que les marques et saveurs de chips vendues dans au moins deux des trois pays (France, Suisse, Monaco) ; les produits sucrés ne comptent pas.
Sumnjivo: preklapanje 0.45
Odgovori: Chips nature; Chips au paprika; Chips au fromage; Chips au vinaigre; Chips au barbecue; Chips au ketchup 🚀; Chips crème et oignon; Pringles; Lay's; Doritos; Cheetos; Cacahuètes; Pistaches; Noix de cajou; Amandes salées; Noisettes; Bretzels; Pop-corn salé; Gressins 🚀; Chips de tortilla

### D31001_01 – Cite une marque d'autoradio, d'enceintes ou d'amplificateurs pour voiture.
Granice: Seules les marques d'équipement audio automobile comptent (autoradio, haut-parleurs, amplificateurs) ; les constructeurs de voitures et les marques d'audio domestique uniquement ne comptent pas.
Sumnjivo: preklapanje 0.43
Odgovori: Sony; Pioneer; JVC; Kenwood; Alpine; Blaupunkt; Clarion; Focal; JBL; Hertz; Philips 🚀; Becker 🚀; Panasonic; Rockford Fosgate; Audison; Morel; Mac Audio; Infinity; Kicker; Ground Zero; Dension

### D31002_01 – Cite un modèle de voiture de sport de route vendu en France ou à Monaco.
Granice: Compte les coupés, roadsters et sportives homologués pour la route, toutes marques confondues ; les voitures de course et les modèles dont le nom désigne un animal ne comptent pas.
Odgovori: Porsche 911; Alpine A110; Ferrari F8 Tributo; Ferrari F40; Ferrari Testarossa; Lamborghini Huracán; Lamborghini Countach; Lamborghini Diablo; Lotus Elise 🚀; Lotus Emira; Mercedes-AMG GT; Mercedes-Benz SLS AMG; BMW M4; BMW Z4; Audi R8; Audi TT; Aston Martin Vantage; Aston Martin DB11; Maserati MC20; McLaren 720S; Bugatti Chiron; Toyota Supra; Toyota GR86; Nissan GT-R; Honda NSX; Mazda MX-5; Chevrolet Corvette; Peugeot 205 GTi 🚀; Renault Clio RS; Abarth 124 Spider

### D31202_01 – Cite un vêtement de sous-vêtement ou de nuit, porté sous les habits ou pour dormir.
Granice: Compté : sous-vêtements et vêtements de nuit ; ne comptent pas : vêtements de dessus, vêtements de sport et accessoires comme les chaussures.
Odgovori: slip; soutien-gorge; culotte; caleçon; boxer; pyjama; chemise de nuit; nuisette 🚀; combinaison 🚀; string; tanga; maillot de corps; body; gaine; collant
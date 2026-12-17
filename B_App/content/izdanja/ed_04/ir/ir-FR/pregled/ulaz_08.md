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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1805_02 – Nommez un défenseur ou un milieu de terrain de football ayant joué au moins une saison dans un club de France, de Suisse ou de Monaco.
Granice: Seuls comptent les défenseurs et milieux de terrain réels ; pas les attaquants ni les gardiens.
Odgovori: Lilian Thuram; Patrick Vieira; Didier Deschamps; Marcel Desailly; Laurent Blanc; Thiago Silva; Marco Verratti; Claude Makélélé; Xherdan Shaqiri 🚀; Granit Xhaka; Emmanuel Petit; Bixente Lizarazu; Blaise Matuidi; Fabinho 🚀; Aurélien Tchouaméni; Marquinhos; Youri Tielemans

### K1806_01 – Nomme une feinte ou un geste technique qu'un joueur réalise avec le ballon.
Granice: Compte les feintes et gestes de dribble ou de maîtrise du ballon face à un adversaire ; ni tirs, ni passes, ni coups de pied arrêtés.
Sumnjivo: malo odgovora (9)
Odgovori: Roulette; Cruyff; Elastico; Passement de jambes; Talonnade; Step-over; Sombrero; Petit pont 🚀; Rainbow flick 🚀

### K1901_01 – Name une ville qui a accueilli les Jeux olympiques d'été ou d'hiver.
Granice: Ville hôte d'au moins une édition des Jeux olympiques d'été ou d'hiver, anciennes éditions comprises. Ne comptent pas les pays, les régions et les villes seulement candidates.
Sumnjivo: preklapanje 0.30
Odgovori: Paris; Londres; Athènes; Pékin; Tokyo; Rio de Janeiro; Los Angeles; Berlin; Munich; Moscou; Barcelone; Rome; Séoul; Sydney; Atlanta; Mexico; Montréal; Amsterdam; Melbourne; Stockholm; Helsinki; Anvers; Saint-Louis 🚀; Chamonix 🚀; Saint-Moritz; Innsbruck; Grenoble; Albertville; Lillehammer; Nagano; Calgary; Sapporo; Oslo; Garmisch-Partenkirchen; Turin; Sotchi; Vancouver; Salt Lake City; Pyeongchang; Lake Placid; Sarajevo; Cortina d'Ampezzo; Squaw Valley

### K1901_02 – Name un pays qui a remporté au moins une médaille olympique.
Granice: Pays actuel dont des sportifs ont remporté au moins une médaille aux Jeux olympiques d'été ou d'hiver. Ne comptent pas les équipes sans nom de pays ni les pays qui n'existent plus.
Sumnjivo: preklapanje 0.47
Odgovori: États-Unis; Chine; Royaume-Uni; Allemagne; Russie; France; Italie; Australie; Japon; Pays-Bas; Hongrie; Suède; Norvège; Corée du Sud; Canada; Brésil; Espagne; Cuba; Kenya; Éthiopie; Jamaïque 🚀; Afrique du Sud; Nouvelle-Zélande; Finlande; Suisse; Belgique; Autriche; Pologne; Tchéquie; Roumanie; Bulgarie; Turquie; Iran; Inde; Mexique; Argentine; Grèce; Danemark; Irlande; Croatie; Serbie; Slovénie; Slovaquie; Ukraine; Biélorussie; Kazakhstan; Ouzbékistan; Azerbaïdjan; Géorgie; Arménie; Israël; Égypte; Nigeria; Maroc; Tunisie; Algérie; Estonie 🚀

### K1902_01 – Cite une activité d'hiver que l'on fait pour le plaisir dans la neige ou le froid, sans en faire un sport.
Granice: Loisir dans la neige ou par grand froid, sans compétition ni règles sportives ; la luge comme simple plaisir compte.
Sumnjivo: malo odgovora (8)
Odgovori: Faire de la luge; Construire un bonhomme de neige; Faire une bataille de boules de neige; Faire des anges dans la neige 🚀; Construire un igloo 🚀; Sculpter la neige; Flâner dans un marché de Noël; Se réchauffer au coin du feu

### K1904_01 – Nomme un coureur, une coureuse ou un sprinteur d'athlétisme connu(e) en France, en Suisse ou à Monaco.
Granice: Athlète réel(le) qui a couru sur piste ou sur route (sprint, demi-fond, fond ou marathon). Pas d'entraîneur, pas de nageur, pas de personnage fictif.
Sumnjivo: malo odgovora (8)
Odgovori: Marie-José Pérec; Usain Bolt; Christophe Lemaitre 🚀; Christine Arron; Jimmy Vicaut; Stéphane Diagana; Viktor Röthlin; Kariem Hussein 🚀

### K1904_02 – Nomme un objet utilisé à la piscine ou à la plage pour nager, se baigner ou se détendre.
Granice: Matériel ou accessoire concret de natation, de baignade ou de plage. Pas de lieu (piscine, plage), pas de maillot de bain.
Odgovori: Bonnet de bain; Lunettes de natation; Palmes; Planche de natation; Brassards; Bouée; Serviette de bain; Crème solaire; Tongs; Parasol; Matelas gonflable; Ballon de plage; Masque de plongée; Pull-buoy 🚀; Frite de piscine 🚀

### K1905_01 – Cite un sport de balle qui se pratique sur le sable, sans raquette ni bâton.
Granice: Compte les sports de balle dont le terrain principal est le sable (plage ou dune) ; ne comptent pas les sports avec raquette ou bâton (beach-tennis, beach-hockey) ni les variantes en salle.
Sumnjivo: malo odgovora (5)
Odgovori: Beach-volley; Football de plage; Beach-handball; Beach-rugby 🚀; Footvolley 🚀

### K1906_01 – Cite un coureur cycliste né en France, à Monaco ou en Suisse qui a disputé le Tour de France.
Granice: Le coureur doit être né dans un de ces trois pays et avoir pris le départ d'au moins une édition du Tour. Ne comptent pas les coureurs nés ailleurs, même s'ils ont grandi ou couru dans la région.
Odgovori: Bernard Hinault; Jacques Anquetil; Raymond Poulidor; Laurent Fignon; Louison Bobet; Bernard Thévenet; Fabian Cancellara; Julian Alaphilippe; Laurent Jalabert; Romain Bardet; Warren Barguil; Thomas Voeckler; Hugo Koblet; Ferdi Kübler; Jean Robic 🚀; Lucien Petit-Breton 🚀

### K2001_01 – Cite un poisson sauvage qui vit dans les rivières, les lacs ou la mer en France, en Suisse ou à Monaco.
Granice: Poissons qui vivent à l'état sauvage dans les eaux douces ou salées de la région ; les poissons d'aquarium ne comptent pas.
Odgovori: Truite fario; Saumon atlantique; Brochet; Perche commune; Carpe commune; Anguille européenne; Sandre; Ombre commun; Barbeau fluviatile; Gardon; Rotengle; Tanche; Goujon; Vairon; Loche franche; Lotte de rivière 🚀; Chevaine; Épinoche 🚀; Ablette; Silure glane; Bar commun; Daurade royale; Sole commune; Thon rouge; Rouget barbet; Sardine; Anchois; Maquereau; Hareng; Merlu; Mérou brun; Espadon; Rascasse rouge; Lamproie de rivière

### K2001_02 – Cite un petit mammifère sauvage que l'on peut voir dans les jardins ou les parcs en France, en Suisse ou à Monaco.
Granice: Uniquement de petits mammifères sauvages ; ni oiseaux, ni animaux domestiques.
Odgovori: Hérisson d'Europe; Taupe d'Europe; Musaraigne musette; Mulot sylvestre; Souris grise; Campagnol des champs; Écureuil roux; Écureuil gris; Loir gris 🚀; Rat surmulot; Lapin de garenne; Lièvre d'Europe; Belette d'Europe 🚀; Hermine; Pipistrelle commune; Lérot

### K2003_01 – Cite un oiseau qui vit sur les lacs, étangs ou rivières de cette région.
Granice: Oiseau d'eau douce vivant sur les eaux intérieures (canards, cygnes, oies, hérons, grèbes, etc.); pas les oiseaux de mer ou de côte.
Odgovori: Canard colvert; Héron cendré; Cygne tuberculé; Foulque macroule; Martin-pêcheur d'Europe; Bernache du Canada; Grèbe huppé; Oie cendrée; Fuligule milouin; Gallinule poule-d'eau; Sarcelle d'hiver; Grèbe castagneux; Bihoreau gris; Râle d'eau; Harle bièvre 🚀; Butor étoilé 🚀

### K2003_02 – Cite un oiseau de mer ou de bord de mer qui vit sur les côtes de France ou de Monaco.
Granice: Oiseau vivant sur les côtes, plages, lagunes ou en mer (mouettes, goélands, sternes, cormorans, etc.); pas les oiseaux des lacs ou rivières de l'intérieur des terres.
Odgovori: Mouette rieuse; Goéland argenté; Flamant rose; Grand cormoran; Goéland leucophée; Sterne pierregarin; Huîtrier pie; Fou de Bassan; Cormoran huppé; Mouette mélanocéphale; Avocette élégante; Gravelot à collier interrompu; Bécasseau sanderling; Sterne caugek 🚀; Puffin yelkouan 🚀

### K2004_01 – Cite un singe ou un grand singe que l'on peut voir dans un zoo.
Granice: Toute espèce de singe ou de grand singe présentée dans un zoo de France, de Monaco ou de Suisse. Ne comptent pas les lémuriens (ce ne sont pas des singes) ni l'être humain.
Odgovori: Chimpanzé; Gorille; Orang-outan; Macaque; Babouin; Ouistiti; Capucin; Gibbon; Bonobo; Mandrill; Tamarin; Cercopithèque; Atèle 🚀; Siamang; Drill; Hurleur; Colobe; Langur; Vervet; Mangabey; Nasique 🚀

### K2005_01 – Cite un coléoptère que l'on trouve en France, en Suisse ou à Monaco.
Granice: Tout coléoptère vivant dans la région, y compris les coléoptères courants des jardins ; pas d'autres insectes ni d'araignées.
Odgovori: Coccinelle; Hanneton; Lucane cerf-volant; Lampyre; Charançon; Doryphore; Carabe doré; Cétoine dorée; Taupin; Bousier; Grand capricorne; Dytique 🚀; Vrillette; Staphylin; Ténébrion meunier; Chrysomèle; Cicindèle champêtre; Géotrupe; Oryctes nasicorne; Coccinelle asiatique; Cantharide 🚀; Méloé; Gyrin; Bupreste; Scolyte; Calosome sycophante

### K2006_01 – Cite une race de cheval ou de poney connue en France, en Suisse ou à Monaco.
Granice: Toute race de cheval ou de poney connue dans la région, même si elle est née ailleurs. Pas les ânes, mulets ni races de bovins.
Odgovori: Percheron; Pur-sang anglais; Arabe; Shetland; Camargue; Franches-Montagnes; Lipizzan; Selle français; Frison; Appaloosa; Mustang; Andalou; Haflinger; Comtois; Trait breton; Connemara; Poney Welsh; Boulonnais; Ardennais; Islandais; Quarter Horse; Paint horse; Cob normand; Hanovrien; Trakehner; Lusitanien; Akhal-Teke; Highland; Dartmoor; Hackney; Poney français de selle; Criollo; Mérens 🚀; Pottok 🚀; Noriker

### K2101_02 – Name un arbre que l'on voit souvent dans les parcs ou le long des rues des villes.
Granice: Arbres plantés en ville, dans les parcs ou le long des rues ; les arbres qui poussent seulement dans une forêt naturelle ne comptent pas.
Sumnjivo: preklapanje 0.36
Odgovori: Platane; Tilleul; Marronnier; Érable; Chêne; Hêtre; Bouleau; Peuplier; Saule pleureur; Cèdre; Pin parasol; Cyprès; Magnolia; Palmier; Robinier; Sophora; Micocoulier 🚀; Ginkgo 🚀; Liquidambar; Tulipier; Gainier; Cerisier du Japon

### K2102_01 – Cite une mauvaise herbe ou une plante sauvage qui pousse toute seule dans les champs, sur les bords des routes ou dans les jardins.
Granice: Compte uniquement les plantes qui poussent spontanément, sans avoir été semées ni plantées. Ne comptent pas les plantes cultivées (blé, légumes, fleurs de jardin achetées) ni les prairies de montagne.
Odgovori: Pissenlit; Coquelicot; Chardon des champs; Ortie; Liseron des champs; Chiendent; Plantain lancéolé; Grand plantain; Mouron des oiseaux; Bleuet; Ambroisie; Séneçon commun; Bourse-à-pasteur; Prêle des champs; Laiteron; Vergerette du Canada; Fumeterre officinale; Nielle des blés 🚀; Chénopode blanc 🚀

### K2104_01 – Cite un cactus ou une plante grasse que l'on cultive chez soi.
Granice: Nom d'une espèce ou d'un genre précis de cactus ou de plante grasse, cultivé en pot ou sur un rebord de fenêtre ; « cactus » ou « plante grasse » seuls ne comptent pas.
Odgovori: Aloe vera; Cactus de Noël; Figuier de Barbarie; Crassule; Échéveria; Kalanchoé; Langue de belle-mère; Agave; Haworthia; Mammillaire; Orpin; Euphorbe; Cactus boule d'or; Rhipsalis; Aeonium; Gasteria; Astrophytum; Lithops 🚀; Stapelia 🚀

### K2106_01 – Cite un petit fruit (baie) qui se mange frais ou en confiture.
Granice: Fruits charnus et mous à manger crus ou en confiture ; pas de fruits à coque, pas de fruits d'arbres comme les cerises ou les pommes.
Odgovori: Fraise; Framboise; Myrtille; Mûre; Groseille; Cassis; Airelle rouge; Fraise des bois; Groseille à maquereau; Physalis 🚀; Baie d'argousier 🚀; Sureau noir
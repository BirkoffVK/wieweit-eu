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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0602_01 – Cite un appareil de nettoyage de la maison, manuel ou électrique.
Granice: Appareils et outils pour nettoyer un logement (balai, serpillière, aspirateur…); pas de produits chimiques comme les détergents ou l'eau de Javel.
Sumnjivo: preklapanje 0.46
Odgovori: Aspirateur; Balai; Serpillière; Balai-brosse; Raclette; Nettoyeur vapeur 🚀; Robot aspirateur; Pelle à poussière; Plumeau; Brosse à WC; Balai à franges; Monobrosse 🚀; Nettoyeur haute pression

### K0602_02 – Cite un véhicule ou une machine utilisés dans une exploitation agricole.
Granice: Véhicules et machines de ferme (tracteur, moissonneuse…); pas d'outils à main comme la pelle, la fourche ou le sécateur.
Odgovori: Tracteur; Moissonneuse-batteuse; Charrue; Semoir; Faucheuse; Pulvérisateur; Épandeur; Herse; Presse à balles; Chargeuse télescopique; Motoculteur; Quad; Tonne à lisier 🚀; Trayeuse 🚀

### K0603_01 – Cite un matériau d'isolation ou d'étanchéité utilisé dans le bâtiment.
Granice: Matériaux qui protègent contre le froid, la chaleur, le bruit ou l'eau ; pas les produits en bois, pas les matières brutes comme la pierre ou l'argile, pas les outils ni les meubles.
Odgovori: Laine de verre; Polystyrène expansé; Laine de roche; Silicone; Polyuréthane 🚀; Polystyrène extrudé; Bitume; Asphalte; Feutre bitumé; Mastic; Membrane EPDM; Membrane PVC; Ouate de cellulose 🚀; Verre cellulaire; Perlite; Vermiculite; Film pare-vapeur; Goudron

### K0604_01 – Nomme une pièce de quincaillerie d'une porte ou d'une fenêtre.
Granice: Compte chaque pièce fixée à la porte, à la fenêtre ou à leur cadre (charnière, serrure, poignée, verrou, etc.). Ne comptent pas les outils, les vis seules, les chevilles ni le mur.
Odgovori: Charnière; Serrure; Poignée; Verrou; Béquille; Loquet; Ferme-porte; Pêne; Gâche; Cylindre; Rosace; Targette; Espagnolette; Crémone; Joint d'étanchéité; Butée de porte; Gond; Judas 🚀; Compas de fenêtre 🚀

### K0605_01 – Cite un élément de la structure d'une maison.
Granice: Éléments porteurs ou de l'enveloppe d'un bâtiment (toit, mur, poutre, plancher, fondation, etc.); pas les pièces, les meubles, les matériaux ni les engins.
Odgovori: Toit; Mur; Fondation; Poutre; Plancher; Charpente; Poteau; Façade; Balcon; Escalier; Gouttière; Lucarne 🚀; Gargouille 🚀; Linteau; Chevron; Acrotère

### K0606_01 – Cite une couleur de peinture courante pour les murs d'un logement.
Granice: Nom usuel d'une teinte de peinture murale utilisée à la maison (ex. blanc, gris, beige). Pas de marques, pas de types de peinture (mate, satinée), pas de codes RAL.
Odgovori: blanc; gris; beige; crème; ivoire; blanc cassé; bleu ciel; gris perle; taupe; vert sauge; rose poudré; jaune moutarde; terracotta; ocre; bleu nuit; anthracite; bleu canard 🚀; vert de gris 🚀

### K0606_02 – Cite un type de revêtement mural ou de décoration murale utilisé dans un logement.
Granice: Matière ou technique appliquée sur les murs (ex. papier peint, enduit, lambris). Pas de couleurs de peinture, pas d'œuvre d'art unique, pas de carrelage de sol.
Odgovori: papier peint; crépi; enduit; lambris; boiserie; béton ciré; fresque; toile de verre; peinture à la chaux; stuc; stuc vénitien; mosaïque; trompe-l'œil; pierre de parement; briques apparentes; tadelakt 🚀; papier peint à la feuille d'or 🚀

### K0701_01 – Nomme un métier qui vient réparer ou installer quelque chose chez toi.
Granice: Artisans ou techniciens qui interviennent à domicile pour réparer ou installer (p. ex. plombier, électricien). Pas les commerçants, pas les métiers qui travaillent seulement en atelier ou sur chantier de construction.
Odgovori: plombier; électricien; serrurier; menuisier; peintre en bâtiment; chauffagiste; couvreur; vitrier; ramoneur; dépanneur électroménager; carreleur; plâtrier; climaticien; parqueteur; poseur de stores; antenniste 🚀; désinsectiseur 🚀

### K0702_02 – Cite une maladie courante ou un petit mal bien connu.
Granice: Maladie ou affection fréquente, connue de tout le monde en France, en Suisse et à Monaco ; ni syndromes rares, ni maladies réservées aux experts.
Odgovori: grippe; rhume; angine; gastro-entérite; migraine; diabète; hypertension; asthme; acné; allergie; lombalgie; bronchite; otite; varicelle; rougeole; eczéma; sinusite; conjonctivite; cystite; zona; herpès; pneumonie; arthrose; insomnie; dépression; coup de soleil; covid-19; anémie; hémorroïdes; varices; calculs rénaux; goutte; ostéoporose; épilepsie; hépatite; mycose; verrue; hypercholestérolémie; mal de mer 🚀; pied d'athlète 🚀

### K0703_01 – Cite un métier d'autrefois, rare aujourd'hui ou disparu.
Granice: Métier qui était courant il y a longtemps et qui est rare ou n'existe plus aujourd'hui. Ne pas compter les métiers encore très répandus (boulanger, maçon, coiffeur) ni les fonctions modernes.
Odgovori: Lavandière; Porteur d'eau; Allumeur de réverbères; Crieur public; Rétameur; Chiffonnier; Rempailleur; Rémouleur; Sabotier; Scieur de long; Porteur de chaise à porteurs 🚀; Décrotteur 🚀

### K0703_02 – Cite un métier de l'artisanat textile ou de l'habillement.
Granice: Métier qui fabrique, répare ou transforme tissus, vêtements, dentelle ou tapis, dans un atelier artisanal. Ne pas compter les vendeurs de tissus ni les métiers d'usine.
Odgovori: Tailleur; Couturière; Tisserand; Brodeur; Chapelier; Teinturier; Tapissier; Modiste; Lingère; Dentellière; Fourreur; Retoucheur; Bonnetier; Drapier; Passementier 🚀; Foulon 🚀

### K0705_01 – Cite un document utilisé par les entreprises dans leurs échanges commerciaux ou administratifs.
Granice: Compte les documents écrits qui accompagnent une vente, un achat, un salaire ou un paiement entre entreprises, salariés ou clients. Ne comptent pas les lois, les produits bancaires ni les logiciels.
Odgovori: Facture; Devis; Contrat; Bon de commande; Bulletin de salaire; Relevé bancaire; Note de frais; Bon de livraison 🚀; Attestation; Ordre de mission; Avoir 🚀

### K0705_02 – Cite un service ou un poste que l'on trouve dans une entreprise.
Granice: Compte les services internes (par exemple RH, marketing) et les titres de fonction ou de poste dans une entreprise. Ne comptent pas les noms de sociétés précises ni les métiers de l'argent, de la comptabilité ou des chiffres déjà couverts.
Odgovori: Ressources humaines; Marketing; Service commercial; Informatique; Service client; Service juridique 🚀; Logistique; Achats; Communication; Recherche et développement; Directeur général; Stagiaire; Assistant; Secrétaire; Chasseur de têtes 🚀

### K0706_02 – Cite un type de fichier informatique (extension ou format) courant en France, en Suisse ou à Monaco.
Granice: Extensions ou formats de fichiers courants (documents, images, sons, vidéos, archives) ; pas de logiciels, pas de noms de dossiers.
Odgovori: PDF; JPG; PNG; DOCX; XLSX; PPTX; TXT; MP3; MP4; GIF; ZIP; RAR; HTML; CSV; AVI; MOV; WAV; EXE; ISO 🚀; PSD 🚀

### K0801_01 – Nommez un aliment ou une boisson qu'on peut réchauffer ou cuire au micro-ondes.
Granice: Seulement aliments et boissons ; pas d'objets, pas d'ustensiles, pas d'appareils.
Odgovori: Pomme de terre; Lait; Soupe; Riz; Pâtes; Légumes; Pop-corn; Café; Chocolat; Beurre; Fromage; Viande; Eau; Poisson; Compote; Gâteau; Lasagnes; Œuf brouillé; Vin chaud; Guimauve 🚀; Pomme entière 🚀

### K0801_02 – Nommez une marque d'appareils électroménagers vendus en France et à Monaco.
Granice: Seulement noms de marques d'appareils électroménagers ; pas de magasins, pas de types d'appareils.
Odgovori: Moulinex; Tefal; Philips; Bosch; Dyson; Samsung; SEB; Siemens; Electrolux; Whirlpool; De'Longhi; Miele; Sharp; Panasonic; KitchenAid; Braun; Krups; Rowenta; Kenwood; Liebherr; Hotpoint; Indesit; Candy; Beko; Magimix; Russell Hobbs; Brandt 🚀; Vorwerk 🚀

### K0802_01 – Cite un aliment qui se cuit dans l'eau bouillante.
Granice: Aliments qu'on fait bouillir ou mijoter dans l'eau ou un bouillon, sans la recette entière (pas de pot-au-feu, pas de bouillabaisse).
Odgovori: Pâtes; Pommes de terre; Riz; Œuf; Carotte; Haricots verts; Chou-fleur; Crevette; Asperge; Artichaut; Homard; Gnocchi; Poireau; Lentille; Brocoli; Saucisse de Morteau 🚀; Pois chiches; Endive 🚀

### K0802_02 – Cite un aliment que l'on fait cuire à la poêle.
Granice: Aliments seulement, pas de plats ou recettes entières (pas de raclette, pas de fondue).
Odgovori: Œuf; Steak; Crêpe; Escalope; Champignon; Oignon; Filet de poisson; Saumon; Pommes de terre sautées; Aubergine; Courgette; Lardons; Foie gras; Merguez; Crevette; Poivron; Tofu; Rösti 🚀; Pain perdu 🚀

### K0803_01 – Cite une fleur que l'on cultive dans les jardins de France ou de Monaco.
Granice: Seulement des fleurs ornementales cultivées dans les jardins; pas d'arbres, pas d'arbustes à fruits et pas de légumes.
Sumnjivo: preklapanje 0.39
Odgovori: Rose; Tulipe; Marguerite; Lavande; Pivoine; Dahlia; Géranium; Iris; Pensée; Œillet; Lys; Jonquille; Bégonia; Pétunia; Glaïeul; Muguet; Crocus; Phlox; Zinnia; Cosmos; Sauge; Capucine 🚀; Coquelicot 🚀

### K0803_02 – Cite un arbre fruitier ou un arbuste à baies que l'on cultive dans les jardins de France ou de Monaco.
Granice: Seulement des arbres fruitiers et des arbustes à baies qui donnent des fruits comestibles; pas de fleurs, pas de légumes et pas de fraisiers.
Odgovori: Pommier; Poirier; Cerisier; Olivier; Prunier; Abricotier; Pêcher; Figuier; Amandier; Oranger; Citronnier; Framboisier; Groseillier 🚀; Cassissier; Myrtillier; Mûrier; Mirabellier; Cognassier; Plaqueminier; Grenadier; Néflier 🚀
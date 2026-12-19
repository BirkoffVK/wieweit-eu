# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga FR

Igra: Interrail liga FR – igrači iz regije (FR, CH (frankofona), MC); odgovori na francuskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na francuskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0606_02 – Cite un type de revêtement mural ou de décoration murale utilisé dans un logement.
Granice: Matière ou technique appliquée sur les murs (ex. papier peint, enduit, lambris). Pas de couleurs de peinture, pas d'œuvre d'art unique, pas de carrelage de sol.
Osnovni popis: papier peint; crépi; enduit; lambris; boiserie; béton ciré; fresque; toile de verre; peinture à la chaux; stuc; stuc vénitien; mosaïque; trompe-l'œil; pierre de parement; briques apparentes; tadelakt; papier peint à la feuille d'or
Novi:
1. carrelage mural
2. faïence
3. moulures
4. zellige
5. papier peint vinyle
6. papier peint intissé
7. tissu mural
8. pierre naturelle
9. pierre apparente
10. brique de parement
11. plaquette de parement
12. parement
13. stickers muraux
14. papier peint panoramique
15. enduit à la chaux
16. enduit décoratif
17. panneaux acoustiques
18. frisette
19. azulejos
20. liège mural
21. revêtement en PVC
22. dalles murales
23. panneaux 3D
24. panneau décoratif
25. frise
26. enduit à effet
27. enduit gratté
28. staff
29. marmorino
30. béton brut
31. corniche
32. feutre mural
33. bois brûlé
34. ardoise murale
35. verre laqué
36. revêtement acoustique
37. pierre reconstituée
38. bardage intérieur
39. cuir mural

### K0701_01 – Cite un métier qui vient réparer ou installer quelque chose chez toi.
Granice: Artisans ou techniciens qui interviennent à domicile pour réparer ou installer (p. ex. plombier, électricien). Pas les commerçants, pas les métiers qui travaillent seulement en atelier ou sur chantier de construction.
Osnovni popis: plombier; électricien; serrurier; menuisier; peintre en bâtiment; chauffagiste; couvreur; vitrier; ramoneur; dépanneur électroménager; carreleur; plâtrier; climaticien; parqueteur; poseur de stores; antenniste; désinsectiseur
Novi:
1. installateur sanitaire (installateur)
2. technicien de dépannage informatique (dépanneur informatique)
3. installateur de box (technicien internet; technicien fibre)
4. installateur d'alarme
5. frigoriste
6. installateur de panneaux solaires (installateur photovoltaïque)
7. cuisiniste (monteur de cuisine)
8. ascensoriste
9. jardinier
10. déboucheur de canalisations
11. poseur de fenêtres
12. dépanneur télévision (réparateur de télévision)
13. réparateur de volets roulants (volettiste)
14. pisciniste
15. moquettiste (poseur de moquette)
16. technicien de maintenance chaudière
17. domoticien
18. installateur de portail
19. installateur de porte de garage
20. installateur de télésurveillance
21. tapissier décorateur
22. installateur de cheminée
23. ferronnier
24. technicien d'antenne parabolique
25. poseur de cuisine

### K0702_02 – Cite une maladie courante ou un petit mal bien connu.
Granice: Maladie ou affection fréquente, connue de tout le monde en France, en Suisse et à Monaco ; ni syndromes rares, ni maladies réservées aux experts.
Osnovni popis: grippe; rhume; angine; gastro-entérite; migraine; diabète; hypertension; asthme; acné; allergie; lombalgie; bronchite; otite; varicelle; rougeole; eczéma; sinusite; conjonctivite; cystite; zona; herpès; pneumonie; arthrose; insomnie; dépression; coup de soleil; covid-19; anémie; hémorroïdes; varices; calculs rénaux; goutte; ostéoporose; épilepsie; hépatite; mycose; verrue; hypercholestérolémie; mal de mer; pied d'athlète
Novi:
1. toux
2. mal de tête (céphalée)
3. mal de gorge
4. fièvre
5. diarrhée
6. rhinite (rhume des foins)
7. constipation
8. nausée
9. indigestion
10. cancer
11. entorse
12. tendinite
13. courbature
14. rhumatisme
15. poux (pédiculose)
16. oreillons
17. coqueluche
18. scarlatine
19. amygdalite
20. laryngite
21. rhinopharyngite
22. bronchiolite
23. psoriasis
24. urticaire
25. carie
26. gingivite
27. aphte
28. hoquet
29. ampoule
30. torticolis
31. sciatique
32. obésité
33. stress
34. burn-out
35. furoncle
36. vertige
37. crampe
38. rubéole
39. mal de dents (rage de dents)
40. reflux gastrique (reflux)
41. gale
42. mononucléose
43. infarctus
44. AVC (accident vasculaire cérébral)
45. Alzheimer
46. Parkinson
47. cholestérol
48. lumbago
49. hernie discale
50. scoliose
51. cataracte
52. myopie
53. astigmatisme
54. presbytie
55. glaucome
56. appendicite
57. tuberculose
58. engelure
59. ulcère
60. canal carpien (syndrome du canal carpien)
61. hernie
62. mal de l'altitude (mal des montagnes)
63. bleu (ecchymose)
64. calvitie

### K0703_01 – Cite un métier d'autrefois, rare aujourd'hui ou disparu.
Granice: Métier qui était courant il y a longtemps et qui est rare ou n'existe plus aujourd'hui. Ne pas compter les métiers encore très répandus (boulanger, maçon, coiffeur) ni les fonctions modernes.
Osnovni popis: Lavandière; Porteur d'eau; Allumeur de réverbères; Crieur public; Rétameur; Chiffonnier; Rempailleur; Rémouleur; Sabotier; Scieur de long; Porteur de chaise à porteurs; Décrotteur
Novi:
1. Colporteur
2. Maréchal-ferrant
3. Cocher
4. Postillon
5. Meunier
6. Poinçonneur
7. Cantonnier
8. Garde-barrière
9. Écrivain public
10. Apothicaire
11. Veilleur de nuit
12. Ouvreuse
13. Charretier
14. Barbier-chirurgien
15. Charbonnier
16. Cordier
17. Charron
18. Bourrelier
19. Mégissier
20. Cardeur
21. Galochier
22. Sonneur de cloches
23. Haleur
24. Cloutier
25. Raccommodeur de faïence (Réparateur de faïence)
26. Bateleur
27. Ménestrel
28. Troubadour
29. Copiste (Scribe)
30. Perruquier
31. Gantier
32. Flotteur de bois (Flotteur)
33. Chaufournier
34. Fendeur de bois
35. Bonne d'enfants
36. Fileuse
37. Blanchisseuse

### K0703_02 – Cite un métier de l'artisanat textile ou de l'habillement.
Granice: Métier qui fabrique, répare ou transforme tissus, vêtements, dentelle ou tapis, dans un atelier artisanal. Ne pas compter les vendeurs de tissus ni les métiers d'usine.
Osnovni popis: Tailleur; Couturière; Tisserand; Brodeur; Chapelier; Teinturier; Tapissier; Modiste; Lingère; Dentellière; Fourreur; Retoucheur; Bonnetier; Drapier; Passementier; Foulon
Novi:
1. Costumier
2. Tricoteur (Tricoteuse)
3. Chemisier
4. Cravatier
5. Repasseuse
6. Piqueuse
7. Boutonnier
8. Corsetière
9. Culottier
10. Plisseur
11. Fileur
12. Tapissier-lissier (Lissier)
13. Licier
14. Canut
15. Soyeux
16. Plumassier
17. Dégraisseur
18. Ourdisseur
19. Mailleur
20. Matelassier
21. Giletière
22. Cardeur
23. Dentelier
24. Tapissier d'ameublement
25. Rideautier
26. Blanchisseuse
27. Gantier

### K0705_01 – Cite un document utilisé par les entreprises dans leurs échanges commerciaux ou administratifs.
Granice: Compte les documents écrits qui accompagnent une vente, un achat, un salaire ou un paiement entre entreprises, salariés ou clients. Ne comptent pas les lois, les produits bancaires ni les logiciels.
Osnovni popis: Facture; Devis; Contrat; Bon de commande; Bulletin de salaire; Relevé bancaire; Note de frais; Bon de livraison; Attestation; Ordre de mission; Avoir
Novi:
1. Facture proforma (Pro forma)
2. Contrat de travail
3. Reçu (Quittance)
4. Ticket de caisse
5. Bon de réception
6. Appel d'offres
7. Lettre de licenciement
8. Lettre de démission
9. Certificat de travail
10. Compte rendu (Compte-rendu)
11. Note de service
12. Mise en demeure
13. Bilan
14. Compte de résultat
15. Lettre de voiture
16. Cahier des charges
17. Procès-verbal (PV)
18. Avenant
19. Feuille de présence (Feuille de temps)
20. Arrêt de travail
21. Déclaration de TVA
22. Bon de retour
23. Facture d'acompte
24. Chèque
25. Extrait Kbis (Kbis)
26. Convention de stage
27. Lettre de change
28. Billet à ordre
29. Fiche de poste
30. Relance
31. Bordereau de remise de chèques
32. Certificat de conformité
33. Facture électronique
34. Rapport d'activité

### K0705_02 – Cite un service ou un poste que l'on trouve dans une entreprise.
Granice: Compte les services internes (par exemple RH, marketing) et les titres de fonction ou de poste dans une entreprise. Ne comptent pas les noms de sociétés précises ni les métiers de l'argent, de la comptabilité ou des chiffres déjà couverts.
Osnovni popis: Ressources humaines; Marketing; Service commercial; Informatique; Service client; Service juridique; Logistique; Achats; Communication; Recherche et développement; Directeur général; Stagiaire; Assistant; Secrétaire; Chasseur de têtes
Novi:
1. Direction
2. Directeur commercial
3. Responsable qualité (Service qualité)
4. Service après-vente (SAV)
5. Service production (Production)
6. Service maintenance (Maintenance)
7. Chef de projet
8. Chef de service
9. Standardiste
10. Réceptionniste
11. Hôtesse d'accueil
12. Apprenti (Alternant)
13. Gérant
14. Commercial
15. Service formation (Formation)
16. Service export (Export)
17. Service import
18. Service expédition (Expédition)
19. Bureau d'études
20. Service méthodes
21. Directeur technique
22. Directeur marketing
23. Directeur des ressources humaines (DRH)
24. Responsable des achats
25. Responsable communication
26. Community manager
27. Chargé de clientèle
28. Assistant de direction
29. Magasinier
30. Chauffeur
31. Agent d'entretien
32. Gardien
33. Associé
34. Manager
35. Responsable d'équipe (Team leader)
36. Service courrier
37. Service sécurité
38. Service hygiène et sécurité
39. Délégué du personnel (CSE)
40. Attaché commercial

### K0706_02 – Cite un type de fichier informatique (extension ou format) courant en France, en Suisse ou à Monaco.
Granice: Extensions ou formats de fichiers courants (documents, images, sons, vidéos, archives) ; pas de logiciels, pas de noms de dossiers.
Osnovni popis: PDF; JPG; PNG; DOCX; XLSX; PPTX; TXT; MP3; MP4; GIF; ZIP; RAR; HTML; CSV; AVI; MOV; WAV; EXE; ISO; PSD
Novi:
1. DOC
2. XLS
3. PPT
4. ODT
5. RTF
6. BMP
7. SVG
8. WMA
9. FLAC
10. AAC
11. MKV
12. MPEG (MPG)
13. 7Z
14. DMG
15. APK
16. JSON
17. XML
18. WEBP
19. TIFF (TIF)
20. ODS
21. ODP
22. OGG
23. M4A
24. WMV
25. WEBM
26. FLV
27. EPUB
28. HEIC
29. RAW
30. DLL
31. BAT
32. INI
33. LOG
34. DOCM
35. XLSM
36. TAR
37. GZ
38. ICO
39. MSI
40. AIFF
41. EPS
42. AI
43. DWG
44. PPS
45. M4V
46. MID
47. MD
48. PHP
49. CSS
50. JS
51. PY

### K0801_01 – Cite un aliment ou une boisson qu'on peut réchauffer ou cuire au micro-ondes.
Granice: Seulement aliments et boissons ; pas d'objets, pas d'ustensiles, pas d'appareils.
Osnovni popis: Pomme de terre; Lait; Soupe; Riz; Pâtes; Légumes; Pop-corn; Café; Chocolat; Beurre; Fromage; Viande; Eau; Poisson; Compote; Gâteau; Lasagnes; Œuf brouillé; Vin chaud; Guimauve; Pomme entière
Novi:
1. Pizza
2. Chocolat chaud
3. Thé
4. Bouillon
5. Porridge
6. Plat préparé
7. Restes
8. Pain
9. Croissant
10. Purée
11. Maïs
12. Saucisse
13. Poulet
14. Tisane (Infusion)
15. Quiche
16. Gratin
17. Hachis parmentier
18. Mug cake
19. Brioche
20. Haricots
21. Épinards
22. Pommes de terre en robe
23. Épi de maïs
24. Bacon
25. Lardons
26. Sauce tomate
27. Curry
28. Chou
29. Nuggets
30. Frites
31. Pain au chocolat
32. Sandwich
33. Burrito
34. Ravioli
35. Tarte
36. Lentilles
37. Croque-monsieur
38. Flan
39. Lait de soja
40. Tofu
41. Miel

### K0801_02 – Cite une marque d'appareils électroménagers vendus en France et à Monaco.
Granice: Seulement noms de marques d'appareils électroménagers ; pas de magasins, pas de types d'appareils.
Osnovni popis: Moulinex; Tefal; Philips; Bosch; Dyson; Samsung; SEB; Siemens; Electrolux; Whirlpool; De'Longhi; Miele; Sharp; Panasonic; KitchenAid; Braun; Krups; Rowenta; Kenwood; Liebherr; Hotpoint; Indesit; Candy; Beko; Magimix; Russell Hobbs; Brandt; Vorwerk
Novi:
1. Calor
2. Smeg
3. AEG
4. Zanussi
5. Bauknecht
6. Hoover
7. Haier
8. Hisense
9. Midea
10. LG
11. Gorenje
12. Severin
13. Cuisinart
14. Black+Decker (Black & Decker)
15. Kärcher
16. Nespresso
17. Senseo
18. Dolce Gusto
19. Lagrange
20. Thomson
21. Faure
22. Sauter
23. Arthur Martin
24. Rosières
25. De Dietrich
26. Vedette
27. Fagor
28. Neff
29. Gaggenau
30. Constructa
31. Schulthess
32. V-Zug
33. Jura
34. Turmix
35. Rotel
36. Solis
37. Bamix
38. Kuhn Rikon
39. Saeco
40. Gaggia
41. Nilfisk
42. Bissell
43. Ariete
44. Domo
45. Tristar
46. Princess
47. Bomann
48. Proline
49. Essentielb
50. Riviera & Bar
51. Adora

### K0802_01 – Cite un aliment qui se cuit dans l'eau bouillante.
Granice: Aliments qu'on fait bouillir ou mijoter dans l'eau ou un bouillon, sans la recette entière (pas de pot-au-feu, pas de bouillabaisse).
Osnovni popis: Pâtes; Pommes de terre; Riz; Œuf; Carotte; Haricots verts; Chou-fleur; Crevette; Asperge; Artichaut; Homard; Gnocchi; Poireau; Lentille; Brocoli; Saucisse de Morteau; Pois chiches; Endive
Novi:
1. Maïs (Épi de maïs)
2. Chou
3. Navet
4. Betterave
5. Petits pois
6. Spaghetti
7. Semoule (Couscous)
8. Moule
9. Crabe (Tourteau)
10. Langoustine
11. Langouste
12. Escargot
13. Saucisse de Strasbourg
14. Knack (Knackis)
15. Cervelas
16. Jambon
17. Poulet bouilli
18. Épinards
19. Courge (Potiron)
20. Boulgour
21. Raviolis
22. Tortellinis
23. Quinoa
24. Céleri-rave
25. Fèves
26. Panais
27. Rutabaga
28. Topinambour
29. Blette
30. Fenouil
31. Céleri
32. Châtaigne
33. Chou de Bruxelles
34. Chou rouge
35. Chou-rave
36. Salsifis
37. Polenta
38. Palourde
39. Bigorneau
40. Bulot
41. Boudin blanc
42. Saucisse de Montbéliard
43. Jambonneau
44. Langue de bœuf
45. Tête de veau
46. Bœuf bouilli
47. Poule au pot
48. Haricots blancs
49. Haricots rouges
50. Vermicelles
51. Pâtes fraîches
52. Cabillaud poché
53. Morue
54. Merlan
55. Œufs durs
56. Pomme de terre en robe

### K0802_02 – Cite un aliment que l'on fait cuire à la poêle.
Granice: Aliments seulement, pas de plats ou recettes entières (pas de raclette, pas de fondue).
Osnovni popis: Œuf; Steak; Crêpe; Escalope; Champignon; Oignon; Filet de poisson; Saumon; Pommes de terre sautées; Aubergine; Courgette; Lardons; Foie gras; Merguez; Crevette; Poivron; Tofu; Rösti; Pain perdu
Novi:
1. Poulet (Blanc de poulet)
2. Côtelette
3. Entrecôte
4. Côte de bœuf
5. Magret de canard
6. Cordon bleu
7. Saucisse
8. Boudin noir
9. Boudin blanc
10. Jambon
11. Tomate
12. Pomme
13. Thon
14. Cabillaud
15. Merlu
16. Truite
17. Gambas
18. Saint-Jacques (Noix de Saint-Jacques)
19. Calamar (Calmar)
20. Bar (Loup)
21. Daurade
22. Sole
23. Chorizo
24. Lard (Bacon)
25. Galette
26. Pancake
27. Blinis
28. Poireau
29. Endive
30. Andouillette
31. Foie de veau
32. Rognons
33. Foie de volaille
34. Gésiers
35. Cuisses de grenouilles
36. Pommes sarladaises
37. Banane plantain
38. Ananas
39. Lotte
40. Seiche
41. Fromage de chèvre
42. Halloumi
43. Seitan
44. Fenouil
45. Camembert pané
46. Boulettes
47. Poisson pané

### K0803_01 – Cite une fleur que l'on cultive dans les jardins de France ou de Monaco.
Granice: Seulement des fleurs ornementales cultivées dans les jardins; pas d'arbres, pas d'arbustes à fruits et pas de légumes.
Osnovni popis: Rose; Tulipe; Marguerite; Lavande; Pivoine; Dahlia; Géranium; Iris; Pensée; Œillet; Lys; Jonquille; Bégonia; Pétunia; Glaïeul; Muguet; Crocus; Phlox; Zinnia; Cosmos; Sauge; Capucine; Coquelicot
Novi:
1. Tournesol
2. Pâquerette
3. Bleuet
4. Myosotis
5. Primevère
6. Violette
7. Jacinthe
8. Anémone
9. Chrysanthème
10. Gerbera
11. Hortensia
12. Rhododendron
13. Azalée
14. Lilas
15. Hibiscus
16. Jasmin
17. Clématite
18. Glycine
19. Camélia
20. Souci
21. Rose trémière
22. Edelweiss
23. Gentiane
24. Renoncule
25. Gueule-de-loup (Muflier)
26. Digitale
27. Delphinium (Pied-d'alouette)
28. Lupin
29. Rudbeckia
30. Échinacée
31. Aster
32. Hémérocalle
33. Gypsophile
34. Giroflée
35. Pois de senteur
36. Volubilis (Ipomée)
37. Lavatère
38. Alchémille
39. Agapanthe
40. Pervenche
41. Cyclamen
42. Hellébore (Rose de Noël)
43. Perce-neige
44. Chèvrefeuille
45. Forsythia
46. Bougainvillée
47. Bruyère
48. Tagète (Œillet d'Inde)
49. Nigelle
50. Verveine
51. Impatiente
52. Lobélia
53. Alysse
54. Mauve
55. Anthémis
56. Campanule
57. Ancolie
58. Statice
59. Cléome
60. Soleil

### K0803_02 – Cite un arbre fruitier ou un arbuste à baies que l'on cultive dans les jardins de France ou de Monaco.
Granice: Seulement des arbres fruitiers et des arbustes à baies qui donnent des fruits comestibles; pas de fleurs, pas de légumes et pas de fraisiers.
Osnovni popis: Pommier; Poirier; Cerisier; Olivier; Prunier; Abricotier; Pêcher; Figuier; Amandier; Oranger; Citronnier; Framboisier; Groseillier; Cassissier; Myrtillier; Mûrier; Mirabellier; Cognassier; Plaqueminier; Grenadier; Néflier
Novi:
1. Noisetier
2. Noyer
3. Châtaignier
4. Vigne
5. Kiwi (Kiwier)
6. Mandarinier
7. Clémentinier
8. Nectarinier
9. Reine-claude (Prunier reine-claude)
10. Sureau
11. Groseillier à maquereau
12. Ronce (Mûrier sauvage)
13. Griottier
14. Aronia
15. Airelle (Airelliers)
16. Canneberge
17. Argousier
18. Jujubier
19. Caroubier
20. Amélanchier
21. Cornouiller mâle
22. Azerolier
23. Arbousier
24. Pistachier
25. Goyavier du Brésil (Feijoa)
26. Pamplemoussier
27. Kumquatier
28. Bigaradier
29. Cognassier du Japon
30. Pommier sauvage
31. Sorbier
32. Goji
33. Fraisier des bois
34. Mûre-framboise (Ronce-framboise)

### K0804_01 – Cite un meuble ou un élément de literie que l'on trouve dans une chambre à coucher.
Granice: Uniquement des meubles et de la literie de chambre (pas de lampes ni de luminaires, pas de noms de magasins).
Osnovni popis: Lit; Matelas; Sommier; Armoire; Commode; Table de chevet; Oreiller; Couette; Couverture; Drap; Housse de couette; Taie d'oreiller; Traversin; Couvre-lit; Protège-matelas; Coiffeuse; Miroir; Penderie; Rideau; Tapis; Coussin; Lit à baldaquin; Lit escamotable
Novi:
1. Lit superposé
2. Lit d'enfant
3. Berceau
4. Lit bébé
5. Lit gigogne
6. Lit mezzanine
7. Tête de lit
8. Chiffonnier
9. Semainier
10. Bureau
11. Chaise
12. Fauteuil
13. Édredon
14. Surmatelas
15. Bouillotte
16. Moustiquaire
17. Futon
18. Lit d'appoint
19. Pouf
20. Banc de bout de lit (Bout de lit)
21. Bibliothèque
22. Étagère
23. Lit pliant
24. Pied de lit
25. Secrétaire
26. Valet de nuit
27. Porte-manteau
28. Malle
29. Coffre
30. Ciel de lit
31. Psyché (Miroir psyché)
32. Tabouret
33. Banquette
34. Paravent
35. Canapé-lit
36. Matelas à mémoire de forme
37. Couette d'été
38. Cosy

### K0804_02 – Cite un type de lampe ou de luminaire que l'on trouve dans un logement.
Granice: Uniquement des lampes et luminaires (sources de lumière et leurs supports); pas de meubles ni d'accessoires de décoration.
Osnovni popis: Lustre; Plafonnier; Suspension; Applique; Lampadaire; Lampe de chevet; Lampe de bureau; Spot; Downlight; Rail de spots; Ampoule; Tube néon; Lampe torche; Lanterne; Veilleuse; Guirlande lumineuse; Lampe halogène; Lampe à pétrole; Lampe à lave
Novi:
1. Lampe de table
2. Lampe d'ambiance
3. Lampe de lecture
4. Lampe sur pied
5. Lampe articulée (Lampe architecte)
6. Ampoule à incandescence
7. Réglette LED (Réglette)
8. Bandeau LED (Ruban LED)
9. Lampe frontale
10. Projecteur
11. Lampe de salon
12. Lampe de cuisine
13. Lampe de salle de bain
14. Lampe solaire
15. Éclairage d'ambiance
16. Lampe Tiffany
17. Boule japonaise (Lampion)
18. Lampe de sel
19. Lampe boule
20. Lampe tempête
21. Lampe à huile
22. Photophore
23. Chandelier
24. Lampe UV
25. Éclairage de secours (Lampe de secours)
26. Lampe de piano
27. Éclairage sous meuble
28. Ampoule basse consommation
29. Ampoule fluocompacte
30. Lampe connectée
31. Ampoule connectée
32. Lampadaire arc

### K0805_01 – Cite une tâche ménagère que l'on fait régulièrement à la maison.
Granice: Tâches répétées régulièrement dans le logement (ménage, linge, cuisine, vaisselle). Pas les travaux, les réparations ponctuelles, les courses ni les objets et produits de nettoyage.
Osnovni popis: faire la vaisselle; passer l'aspirateur; faire la lessive; étendre le linge; repasser; faire le lit; sortir les poubelles; plier le linge; ranger; faire la cuisine; mettre la table; débarrasser la table; balayer; laver le sol; nettoyer la salle de bain; nettoyer les toilettes; laver les vitres; dépoussiérer; vider le lave-vaisselle; arroser les plantes; nettoyer le four; trier le linge
Novi:
1. changer les draps
2. essuyer la vaisselle
3. ranger la vaisselle
4. nettoyer la table (essuyer la table)
5. nettoyer le plan de travail
6. nettoyer la cuisine
7. nettoyer la plaque de cuisson
8. nettoyer le frigo (nettoyer le réfrigérateur)
9. nettoyer l'évier
10. ranger la chambre
11. ranger la cuisine
12. ranger le linge
13. ranger les courses
14. ranger les jouets
15. mettre une machine (lancer une machine)
16. sortir le linge
17. remplir le lave-vaisselle
18. préparer le petit-déjeuner
19. trier les déchets (faire le tri)
20. nourrir les animaux
21. nettoyer les sols
22. aérer
23. aérer la chambre
24. faire sécher le linge
25. nettoyer les miroirs
26. laver les serviettes
27. dégivrer le congélateur
28. aspirer les tapis
29. secouer les tapis
30. changer la litière
31. détartrer la bouilloire
32. changer le sac d'aspirateur
33. nettoyer la hotte
34. nettoyer les plinthes
35. laver les rideaux
36. raccommoder (repriser)
37. cirer les chaussures
38. cirer les meubles
39. nettoyer la baignoire
40. changer les serviettes
41. faire les courses de la semaine

### K0902_01 – Cite un plat dont l'œuf est l'ingrédient principal et qui est connu en France, à Monaco et en Suisse.
Granice: Le plat doit être surtout composé d'œufs (entiers ou blancs battus). Ne comptent pas les plats où l'œuf n'est qu'un liant, comme la quiche ou les pâtes fraîches.
Osnovni popis: Omelette; Œufs brouillés; Œufs au plat; Œufs mayonnaise; Œufs mollets; Œufs cocotte; Œufs pochés; Œufs en meurette; Œufs mimosa; Soufflé; Œufs à la neige; Île flottante; Crème renversée; Omelette norvégienne
Novi:
1. Œufs durs
2. Œufs à la coque (Œuf à la coque)
3. Omelette au fromage
4. Omelette aux champignons
5. Œufs frits
6. Œufs au bacon
7. Tortilla (Omelette espagnole)
8. Meringue
9. Œufs Bénédicte
10. Œufs Florentine
11. Œufs brouillés aux truffes
12. Omelette de la mère Poulard
13. Shakshuka
14. Œuf parfait
15. Frittata
16. Piperade
17. Omelette aux pommes de terre
18. Œufs à la tripe
19. Omelette soufflée
20. Œufs en gelée
21. Œufs pochés à la florentine
22. Omelette aux lardons

### K0903_01 – Cite un plat cuisiné à base de poisson ou de fruits de mer, connu en France, en Suisse romande ou à Monaco.
Granice: Plats cuisinés (soupes, ragoûts, préparations chaudes ou froides) ; pas les noms de poissons ou de fruits de mer crus ou vendus seuls, ni les simples modes de cuisson.
Osnovni popis: Bouillabaisse; Soupe de poisson; Moules marinières; Moules frites; Sole meunière; Coquilles Saint-Jacques; Homard thermidor; Lotte à l'armoricaine; Brandade de morue; Bourride; Aïoli de morue; Matelote; Anguille au vert; Quenelles de brochet; Truite au bleu; Truite meunière; Filets de perche meunière; Sardines grillées; Papillote de saumon; Gratin de fruits de mer; Turbot sauce hollandaise; Daurade au four; Poulpe à la provençale; Cotriade; Stocafi à la monégasque
Novi:
1. Salade niçoise
2. Moules à la crème
3. Moules à la provençale
4. Moules à la normande
5. Moules gratinées
6. Moules à la bière
7. Moules au curry
8. Saumon à l'oseille
9. Plateau de fruits de mer
10. Tartare de saumon
11. Gambas flambées
12. Crevettes à l'ail (Crevettes sautées)
13. Calamars frits (Friture de calamars)
14. Friture de poissons (Friture)
15. Raie au beurre noir
16. Hareng pommes à l'huile
17. Rillettes de saumon
18. Rillettes de thon
19. Terrine de poisson
20. Pan bagnat
21. Coulibiac
22. Cassolette de fruits de mer
23. Gratin de poisson
24. Gratin de crevettes
25. Blanquette de poisson
26. Waterzooi de poisson
27. Bar en croûte de sel (Loup en croûte de sel)
28. Saumon en croûte
29. Mousse de saumon
30. Mousseline de brochet
31. Maquereaux au vin blanc
32. Rollmops
33. Morue à la lyonnaise
34. Anchoïade
35. Pissaladière
36. Filets de féra
37. Omble chevalier meunière
38. Carpe frite
39. Seiche à l'encre
40. Rougets grillés
41. Sardines à l'escabèche
42. Choucroute de la mer
43. Velouté de moules
44. Marmite dieppoise
45. Chaudrée
46. Mouclade
47. Homard à l'américaine
48. Crabe farci
49. Fruits de mer farcis
50. Aïoli provençal
51. Ceviche
52. Soupe de moules
53. Fricassée de lotte
54. Poissons du lac frits

### K0904_01 – Cite un fruit tropical ou exotique vendu en France, en Suisse ou à Monaco.
Granice: Fruit venant de pays chauds ou importé. Ne comptent pas les fruits de nos régions (pomme, poire, cerise, prune, fraise, raisin, abricot).
Osnovni popis: Banane; Ananas; Mangue; Avocat; Noix de coco; Papaye; Orange; Citron; Mandarine; Pamplemousse; Citron vert; Grenade; Datte; Kaki; Fruit de la passion; Litchi; Goyave; Pitaya; Kumquat; Carambole; Physalis; Tamarin; Durian; Fruit à pain
Novi:
1. Kiwi
2. Orange sanguine
3. Figue de Barbarie
4. Ramboutan (Rambutan)
5. Mangoustan
6. Longane (Longan)
7. Corossol
8. Pomme cannelle (Anone)
9. Cherimole
10. Nèfle du Japon (Bibasse)
11. Yuzu
12. Combava
13. Tamarillo
14. Feijoa
15. Noni
16. Açaï
17. Salak
18. Bergamote
19. Pastèque
20. Sapotille
21. Pomme-liane

### K0905_01 – Cite un cocktail ou une boisson mélangée avec alcool servie dans les bars de France ou de Monaco.
Granice: Uniquement les boissons avec alcool mélangé dans un verre (cocktails, longs drinks, kirs, punchs). Ni bières, vins ou spiritueux purs, ni cafés.
Osnovni popis: Mojito; Spritz; Gin tonic; Kir; Kir royal; Ti' punch; Caipirinha; Margarita; Negroni; Martini; Piña colada; Bloody Mary; Mimosa; Sangria; Daiquiri; Moscow mule; Old Fashioned; Cosmopolitan; Americano; Bellini; Tequila sunrise; Whisky sour; Hugo; Mai Tai; Long Island Iced Tea; Sex on the beach
Novi:
1. Cuba libre
2. Manhattan
3. Gimlet
4. Vodka orange (Screwdriver)
5. Vodka tonic
6. Whisky coca
7. Gin fizz
8. Tom Collins
9. Sidecar
10. Planteur
11. Punch
12. Kir pêche
13. Panaché
14. Monaco
15. Perroquet
16. White Russian
17. Espresso martini
18. Pisco sour
19. Amaretto sour
20. French 75
21. Dark 'n' Stormy
22. Paloma
23. Sazerac
24. Mauresque
25. Tomate
26. Black Russian
27. Blue Lagoon
28. Kamikaze
29. Singapore Sling
30. Zombie
31. Mint Julep
32. Rob Roy
33. Rusty Nail
34. Godfather
35. Barracuda
36. Pornstar martini
37. Caïpiroska
38. Grog
39. Rhum coca
40. Gin basil smash
41. Margarita fraise
42. Daiquiri fraise
43. French Connection
44. John Collins
45. Rhum punch
46. Punch coco
47. Limoncello spritz
48. Kir mûre

### K1001_01 – Cite un accessoire pour voiture que l'on peut installer ou ajouter à l'intérieur de l'habitacle.
Granice: Accessoires vendus en magasin en France et à Monaco, à fixer ou à ajouter dans la voiture ; pas les pièces détachées du moteur.
Osnovni popis: Tapis de sol; Housse de siège; Coussin lombaire; Support de téléphone; Chargeur allume-cigare; Désodorisant; Store pare-soleil; Filet de coffre; Organisateur de coffre; Housse de volant; Caméra embarquée; Coussin de siège; Porte-gobelet; Lampe LED d'habitacle; Mini-réfrigérateur de voiture; Peluche de tableau de bord
Novi:
1. Appui-tête (Repose-tête)
2. Coussin de nuque
3. Autoradio
4. GPS (Navigateur GPS)
5. Kit mains libres
6. Siège auto (Siège enfant)
7. Rehausseur
8. Rétroviseur bébé (Miroir bébé)
9. Tapis de coffre (Protection de coffre)
10. Aspirateur de voiture
11. Pare-soleil pliable
12. Chargeur USB (Prise USB)
13. Sapin désodorisant
14. Housse de protection pour animaux (Housse pour chien)
15. Support de tablette
16. Cendrier
17. Poubelle de voiture
18. Boîte à mouchoirs
19. Cintre d'appui-tête (Crochet d'appui-tête)
20. Grille de séparation (Séparateur pour chien)
21. Hamac pour chien
22. Purificateur d'air (Ioniseur)
23. Éclairage d'ambiance
24. Couvre-pédales
25. Accoudoir
26. Organiseur de siège (Poche de siège)
27. Chauffe-siège (Siège chauffant)
28. Écran DVD (Lecteur DVD pour appuie-tête)
29. Tablette de voyage enfant
30. Chargeur à induction
31. Pare-soleil latéral
32. Rallonge de ceinture
33. Détecteur de radar
34. Thermomètre
35. Pommeau de levier de vitesse
36. Rétroviseur d'intérieur panoramique
37. Porte-lunettes
38. Alarme

### K1001_02 – Cite un objet que l'on range souvent dans la boîte à gants.
Granice: Objets physiques seulement, couramment rangés dans la boîte à gants en France et à Monaco ; pas de documents ni de détails juridiques.
Osnovni popis: Lunettes de soleil; Mouchoirs en papier; Stylo; Chargeur de téléphone; Bonbons; Carte routière; Lingettes; Baume à lèvres; Pansements; Lampe de poche; Chewing-gum; Briquet; Gilet de sécurité; Clés de rechange; Éthylotest; Couteau suisse; Peluche porte-bonheur
Novi:
1. Cahier (Carnet; Bloc-notes)
2. Monnaie (Pièces de monnaie)
3. Jeton de caddie
4. Écouteurs
5. Étui à lunettes
6. Gants
7. Grattoir à glace (Raclette)
8. Disque de stationnement
9. Chiffon (Chiffon microfibre)
10. Pastilles de menthe (Menthes)
11. Gel hydroalcoolique
12. Clé USB
13. CD
14. GPS
15. Boussole
16. Boîte de fusibles (Fusibles)
17. Ampoules de rechange
18. Ruban adhésif (Scotch)
19. Carte SD
20. Cure-dents
21. Désinfectant
22. Masque
23. Casquette
24. Mouchoir en tissu
25. Agrafeuse
26. Pince à ongles (Coupe-ongles)
27. Peigne

### K1002_01 – Cite un modèle de petite voiture citadine ou compacte vendu en France et à Monaco.
Granice: Un seul modèle par réponse, pas la marque seule ; voitures compactes ou citadines, neuves ou anciennes ; pas d'utilitaires ni de quadricycles.
Osnovni popis: Renault Twingo; Fiat 500; Renault Clio; Peugeot 208; Opel Corsa; Mini; Smart Fortwo; Fiat Panda; Dacia Sandero; Peugeot 205; Citroën 2CV; Peugeot 108; Citroën C1; Toyota Aygo; Ford Ka; Volkswagen up!; Hyundai i10; Dacia Spring; Renault Zoe; Seat Ibiza; Kia Picanto; Skoda Citigo
Novi:
1. Renault 5
2. Citroën C3
3. Citroën AX
4. Citroën Saxo
5. Peugeot 106
6. Peugeot 206
7. Peugeot 207
8. Peugeot 107
9. Renault Super 5
10. Volkswagen Polo
11. Ford Fiesta
12. Toyota Yaris
13. Suzuki Swift
14. Nissan Micra
15. Fiat Punto
16. Fiat Uno
17. Citroën DS3 (DS 3)
18. Smart Forfour
19. Opel Adam
20. Citroën Visa
21. Citroën C2
22. Fiat 126
23. Renault 4L (Renault 4)
24. Volkswagen Coccinelle
25. Volkswagen Golf
26. Renault Mégane
27. Peugeot 308
28. Honda Jazz
29. Mazda 2
30. Lancia Ypsilon
31. Alfa Romeo MiTo
32. Seat Mii
33. Skoda Fabia
34. Hyundai i20
35. Kia Rio
36. Simca 1000
37. Peugeot 104
38. Talbot Samba
39. Honda e
40. Toyota iQ
41. Mitsubishi Colt
42. Daihatsu Cuore
43. Chevrolet Spark
44. Volkswagen Lupo
45. Fiat Seicento
46. Autobianchi A112
47. Peugeot 1007
48. Opel Astra
49. Ford Focus
50. Citroën C4
51. Peugeot e-208
52. Mini Cooper S
53. Dacia Logan
54. Seat Arona
55. Renault Twingo électrique

### K1003_02 – Cite une pièce de la voiture qui s'use et doit être remplacée régulièrement.
Granice: Pièces à durée de vie limitée ; pas les liquides (huile, carburant, liquide de frein) ; pas les pneus.
Osnovni popis: Plaquettes de frein; Disques de frein; Balais d'essuie-glace; Batterie; Bougies d'allumage; Filtre à air; Filtre à particules; Amortisseurs; Courroie de distribution; Embrayage; Ampoules; Roulement de roue; Rotule; Pompe à eau; Silent-bloc; Durite
Novi:
1. Filtre à huile
2. Filtre à carburant (Filtre à gasoil)
3. Filtre d'habitacle (Filtre à pollen)
4. Pot d'échappement (Silencieux)
5. Alternateur
6. Démarreur
7. Joint de culasse
8. Radiateur
9. Thermostat
10. Turbo (Turbocompresseur)
11. Injecteurs (Injecteur)
12. Pompe à essence (Pompe à carburant)
13. Étrier de frein
14. Garnitures de frein (Mâchoires de frein)
15. Tambours de frein
16. Flexible de frein
17. Phares
18. Clignotants
19. Feux
20. Chaîne de distribution
21. Courroie d'accessoires
22. Bobine d'allumage
23. Câbles d'allumage
24. Ressorts de suspension (Ressorts)
25. Barre stabilisatrice
26. Triangle de suspension
27. Cardan (Soufflet de cardan)
28. Lève-vitre
29. Joint de porte
30. Catalyseur
31. Sonde lambda
32. Vanne EGR
33. Bougies de préchauffage
34. Capteur ABS
35. Câble d'embrayage
36. Volant moteur
37. Butée d'embrayage
38. Maître-cylindre
39. Biellette
40. Joint spi
41. Coupelle d'amortisseur
42. Compresseur de climatisation
43. Courroie de climatisation
44. Moteur d'essuie-glace
45. Serrure
46. Pare-brise
47. Rétroviseur
48. Gicleur
49. Durite de refroidissement
50. Capteur de pression

### K1004_01 – Cite un outil qu'on trouve dans un garage ou un atelier de bricolage
Granice: Outils à main ou électroportatifs courants ; pas de pièces de voiture, pas de produits (peinture, colle en tube, huile)
Osnovni popis: marteau; tournevis; pince; scie; perceuse; clé à molette; niveau à bulle; mètre ruban; cutter; meuleuse; ponceuse; visseuse; scie sauteuse; scie circulaire; étau; équerre; ciseau à bois; rabot; lime; clé Allen; pistolet à colle; burin; maillet; scie à métaux; défonceuse; décapeur thermique; chignole; boîte à onglets
Novi:
1. pince multiprise
2. pince coupante
3. pince à dénuder
4. pince à bec
5. clé à cliquet (cliquet)
6. clé plate
7. clé à pipe
8. clé dynamométrique
9. clés à douille (douilles)
10. marteau-piqueur
11. perforateur (marteau perforateur)
12. scie égoïne (égoïne)
13. scie à bois
14. scie à onglet
15. ponceuse à bande
16. ponceuse orbitale
17. fer à souder
18. compresseur
19. pied à coulisse
20. truelle
21. spatule
22. pinceau
23. rouleau de peinture
24. pied-de-biche (pied de biche)
25. caisse à outils (boîte à outils)
26. établi
27. serre-joint
28. foret (mèche)
29. masse
30. hache
31. cric
32. multimètre
33. rallonge électrique
34. lampe baladeuse
35. agrafeuse
36. scie à ruban
37. tenaille
38. scie cloche
39. scie à chantourner
40. scie sabre
41. scie à table
42. ponceuse excentrique
43. pistolet à peinture
44. règle
45. fil à plomb
46. cordeau
47. couteau à enduire
48. ciseau à froid
49. pointeau
50. poinçon
51. chasse-goupille
52. extracteur
53. clé à bougie
54. chandelles
55. chevalets
56. servante d'atelier
57. pince étau (pince-étau)
58. cisaille
59. coupe-boulon
60. pince à circlips
61. lime à métaux (râpe)
62. brosse métallique
63. tarière
64. taraud
65. filière
66. trusquin
67. massette
68. merlin
69. riveteuse (pince à rivets)
70. cloueur
71. pistolet à graisse
72. perceuse à colonne
73. touret à meuler
74. tour à bois
75. fraiseuse
76. mortaiseuse
77. dégauchisseuse
78. raboteuse
79. clé à sangle
80. clé à filtre
81. clé à choc (boulonneuse)
82. tournevis à choc
83. clé à tube
84. pompe à vélo
85. tronçonneuse

### K1004_02 – Cite un objet qu'on garde souvent dans le coffre de sa voiture
Granice: Objet pour l'usage quotidien ou les loisirs ; pas de pièces de voiture, pas de matériel de secours (triangle, gilet, trousse de secours, câbles de démarrage)
Osnovni popis: sacs de courses; parapluie; poussette; valise; sac de sport; sac à dos; glacière; chaise pliante; couverture; serviette de plage; ballon; pack d'eau; parasol; bottes; raquette; chaussures de rechange; bâche; pelle à neige
Novi:
1. caddie (chariot de courses)
2. panier
3. caisse en plastique (caisse)
4. caisse à outils (boîte à outils)
5. jouets
6. vélo
7. trottinette
8. tapis de yoga
9. équipement de sport (matériel de sport)
10. skis (paire de skis)
11. snowboard
12. chaussures de randonnée (chaussures de marche)
13. imperméable (K-way)
14. veste de pluie
15. vêtements de rechange
16. bouteille d'eau (bidon d'eau)
17. sac de couchage
18. tente
19. table pliante
20. tabouret pliant
21. transat (chaise longue)
22. hamac
23. panier de pique-nique (pique-nique)
24. grattoir à glace (raclette)
25. brosse à neige
26. sac poubelle (sacs poubelle)
27. sangles (sangle)
28. tendeurs (élastiques)
29. livres
30. jeux de société
31. chaînes à neige
32. jerrican
33. balai
34. pelle
35. lingettes
36. chiffon
37. serpillière
38. seau
39. éponge
40. produit lave-glace
41. sac de sable (sac de lest)
42. corde
43. échelle
44. planche de paddle (paddle)
45. planche de surf
46. vélo pliant
47. appareil photo
48. cartons de déménagement (cartons)
49. sac de golf (clubs de golf)
50. cage de transport (caisse de transport)
51. panier pour chien (gamelle)
52. laisse
53. caisse de bouteilles (caisse de vin)
54. cabas isotherme
55. bouteilles de vin
56. arrosoir
57. sécateur
58. gants de jardinage
59. terreau

### K1005_01 – Cite un appareil que l'on recharge ou alimente par USB à la maison.
Granice: Appareils personnels ou domestiques qu'on charge ou alimente via un port USB. Pas les appareils qui se branchent uniquement sur une prise secteur classique.
Osnovni popis: smartphone; tablette; écouteurs sans fil; enceinte sans fil; montre connectée; batterie externe; liseuse électronique; manette de jeu; appareil photo numérique; caméra connectée; souris sans fil; lampe frontale; lampe de bureau USB; chauffe-mains USB; tasse chauffante
Novi:
1. ordinateur portable (PC portable)
2. casque audio (casque)
3. brosse à dents électrique
4. rasoir électrique
5. tondeuse à barbe (tondeuse)
6. épilateur
7. lampe de poche rechargeable (lampe torche rechargeable)
8. veilleuse
9. guirlande lumineuse
10. mini-ventilateur (ventilateur USB)
11. console portable (Nintendo Switch; Switch)
12. clavier sans fil (clavier)
13. webcam
14. baby-phone (babyphone)
15. bracelet connecté (bracelet d'activité)
16. cigarette électronique (vapoteuse; e-cigarette)
17. disque dur externe (disque dur)
18. drone
19. casque de réalité virtuelle (casque VR)
20. stylet (stylet numérique)
21. lecteur MP3 (baladeur)
22. humidificateur USB
23. diffuseur d'huiles essentielles
24. Steam Deck
25. microphone (micro)
26. lampe de vélo (éclairage de vélo)
27. compteur de vélo (GPS de vélo)
28. stylo connecté
29. imprimante portable
30. routeur 4G (clé 4G)
31. hotspot (point d'accès)
32. traqueur GPS (AirTag)
33. écran portable (moniteur portable)
34. chauffe-biberon USB
35. lunettes connectées
36. lampe UV
37. coussin chauffant USB (coussin chauffant)
38. chaussettes chauffantes
39. gants chauffants
40. mini-réfrigérateur USB (refroidisseur de boissons)
41. mini-aspirateur (aspirateur de bureau)
42. voiture télécommandée
43. glucomètre
44. tensiomètre
45. thermomètre électronique
46. appareil auditif (prothèse auditive)
47. radio portable
48. télécommande
49. tapis de souris chauffant
50. pavé tactile (trackpad)
51. tablette graphique
52. ampoule rechargeable
53. lampe de bureau rechargeable

### K1005_02 – Cite un appareil électrique que l'on branche sur une prise de courant dans un foyer.
Granice: Appareils électriques courants que l'on branche sur une prise domestique (cuisine, entretien, loisirs, chauffage, éclairage). Pas les installations fixes câblées comme la plaque encastrée ou le chauffe-eau.
Osnovni popis: réfrigérateur; lave-linge; four; aspirateur; bouilloire; grille-pain; sèche-cheveux; fer à repasser; cafetière électrique; micro-ondes; lave-vaisselle; télévision; mixeur; robot de cuisine; machine à expresso; ordinateur de bureau; poste radio; congélateur; sèche-linge; ventilateur; lampe de chevet; lisseur à cheveux; radiateur électrique; robot aspirateur; gaufrier; climatiseur mobile; déshumidificateur; machine à pain
Novi:
1. ordinateur portable
2. imprimante
3. scanner
4. box internet (routeur)
5. décodeur TV
6. console de jeux
7. chaîne hi-fi
8. enceinte
9. platine vinyle (tourne-disque)
10. radio-réveil (réveil)
11. humidificateur
12. purificateur d'air
13. couverture chauffante
14. théière électrique
15. cuiseur à riz
16. multicuiseur (autocuiseur électrique; Cookeo)
17. friteuse
18. friteuse à air (Airfryer)
19. plancha électrique
20. appareil à raclette (raclette électrique)
21. appareil à fondue (fondue électrique)
22. crêpière
23. sorbetière
24. yaourtière
25. centrifugeuse (extracteur de jus)
26. batteur électrique
27. hachoir électrique (hachoir)
28. trancheuse (machine à trancher)
29. ouvre-boîte électrique
30. cafetière à capsules (machine à capsules)
31. moulin à café électrique
32. presse-agrumes électrique
33. mini-four (mini four)
34. plaque de cuisson portable (réchaud électrique)
35. défroisseur
36. nettoyeur vapeur
37. rasoir électrique
38. épilateur électrique
39. brosse à dents électrique
40. fer à friser (boucleur)
41. tondeuse à cheveux (tondeuse)
42. pistolet de massage (appareil de massage)
43. tapis de course
44. vélo d'appartement
45. machine à coudre
46. mini-réfrigérateur (mini-frigo)
47. cave à vin
48. machine à glaçons
49. sèche-serviettes
50. lecteur DVD (lecteur Blu-ray)
51. ampli (amplificateur)
52. piano numérique (clavier électrique)
53. chauffe-lit
54. tapis chauffant
55. couteau électrique
56. four à pizza
57. cireuse
58. balai vapeur
59. aspirateur-balai
60. brosse chauffante
61. bain de pieds
62. fauteuil de massage
63. pompe d'aquarium
64. aquarium
65. tire-lait électrique
66. chauffe-biberon
67. stérilisateur
68. guitare électrique
69. calculatrice
70. ionisateur
71. chargeur de téléphone
72. sapin lumineux
73. guirlande lumineuse
74. juke-box
75. machine à écrire électrique
76. thermoplongeur
77. mélangeur
78. grille-viande (gril électrique)
79. cuiseur vapeur (cuit-vapeur)
80. mijoteuse
81. appareil à croque-monsieur (croque-monsieur)
82. appareil à gaufres
83. bouilloire de voyage
84. chauffe-plat
85. machine à pâtes
86. machine à sous-vide (sous-videuse)
87. déshydrateur
88. lampe à lave

### K1006_01 – Cite un appareil électronique que l'on trouve souvent dans un salon.
Granice: Appareils électroniques (hors cuisine et soin du corps) présents dans un salon ordinaire ; pas de meubles, pas de pièces de décoration non électroniques.
Osnovni popis: Téléviseur; Console de jeux; Box internet; Barre de son; Enceinte connectée; Chaîne hi-fi; Lecteur Blu-ray; Poste de radio; Décodeur TV; Home cinéma; Caisson de basses; Platine vinyle; Projecteur vidéo; Amplificateur; Clé de streaming; Routeur Wi-Fi; Cadre photo numérique; Machine de karaoké
Novi:
1. ordinateur portable (ordinateur)
2. tablette
3. smartphone
4. casque audio
5. magnétoscope (magnétoscope VHS)
6. antenne TV (antenne)
7. modem
8. répéteur Wi-Fi (CPL)
9. assistant vocal (Alexa; Google Home)
10. radio-réveil (réveil)
11. lecteur CD (platine CD)
12. radiocassette (lecteur de cassettes)
13. écran plat (écran)
14. Smart TV (télévision connectée)
15. ordinateur de bureau
16. imprimante
17. PlayStation
18. Xbox
19. Nintendo Switch
20. aspirateur robot
21. thermostat connecté
22. détecteur de fumée
23. horloge numérique (pendule)
24. caméra de surveillance
25. purificateur d'air
26. humidificateur
27. ventilateur
28. radiateur électrique
29. lampe connectée
30. prise connectée
31. récepteur AV (ampli-tuner)
32. tuner
33. Jukebox (juke-box)
34. piano numérique
35. tablette tactile
36. lecteur MP3
37. lecteur multimédia
38. écran connecté (écran d'ordinateur)
39. ordinateur tout-en-un
40. ampoule connectée
41. alarme
42. climatiseur
43. lecteur de disque dur multimédia
44. ordinateur de salon
45. console rétro
46. console Wii (Wii)
47. casque de réalité virtuelle
48. borne d'arcade
49. jeu vidéo (jeux vidéo)
50. fer à repasser
51. téléphone fixe (téléphone)
52. combiné
53. interphone
54. videophone (vidéophone)
55. sonnette connectée
56. lampe LED
57. veilleuse
58. lampe de lecture

### K1006_02 – Cite une marque d'électronique grand public (télévisions, audio, vidéo) connue en France, en Suisse et à Monaco.
Granice: Marques de télévisions, d'audio et de vidéo grand public ; pas de marques d'électroménager de cuisine et pas de téléphones ou ordinateurs.
Osnovni popis: Samsung; Sony; LG; Philips; Panasonic; Sharp; Bose; Yamaha; Thomson; Toshiba; Hisense; TCL; JVC; Pioneer; Bang & Olufsen; Grundig; Sonos; Technics; Xiaomi; Akai; Denon; Marantz; Harman Kardon; Loewe; Teufel; Canton; Metz; Telefunken; Blaupunkt; Revox; Continental Edison
Novi:
1. Sennheiser
2. JBL
3. Beats (Beats by Dre)
4. Bowers & Wilkins (B&W)
5. KEF
6. Klipsch
7. Focal
8. Devialet
9. Cabasse
10. Naim
11. Cambridge Audio
12. Onkyo
13. Kenwood
14. Hitachi
15. Sanyo
16. Sagem
17. Schneider
18. Saba
19. Radiola
20. Océanic
21. Essentielb
22. Polaroid
23. Haier
24. Marshall
25. Ultimate Ears
26. Logitech
27. Audio-Technica
28. Elipson
29. Triangle
30. Linn
31. Arcam
32. Monitor Audio
33. Dali
34. Jamo
35. Rotel
36. Nad
37. Sansui
38. Nakamichi
39. Nordmende
40. Vizio
41. Medion
42. Skyworth
43. Roku
44. Elac
45. Nubert
46. Magnat
47. Heco
48. Quadral
49. Dynaudio
50. Audio Pro
51. Piega
52. Goldmund
53. Nagra
54. Studer
55. Libratone
56. Edifier
57. Creative
58. Lenco
59. Muse
60. Sencor
61. Telestar
62. Meridian
63. Pro-Ject
64. Rega

### K1101_02 – Cite un médicament ou une marque de pharmacie bien connue en France, à Monaco ou en Suisse
Granice: Seulement les marques et noms connus de comprimés, sirops ou crèmes vendus dans ces pays ; pas de marques rares ou locales
Osnovni popis: Doliprane; Efferalgan; Dafalgan; Paracétamol; Ibuprofène; Advil; Nurofen; Aspirine; Imodium; Smecta; Spasfon; Ventoline; Voltarène; Strepsils; Maalox; Gaviscon; Vicks VapoRub; Lysopaïne; Hansaplast; Betadine; Biafine; Rennie
Novi:
1. Aspégic
2. Dolirhume
3. Actifed
4. Fervex
5. Rhinadvil
6. Humex
7. Toplexil
8. Motilium
9. Mopral
10. Inexium
11. Bépanthen
12. Cicalfate
13. Mercurochrome
14. Éosine
15. Dakin
16. Hextril
17. Otipax
18. Zyrtec
19. Aerius
20. Clarityne
21. Oscillococcinum
22. Nicorette
23. Euphytose
24. Magné B6
25. Kardégic
26. Levothyrox
27. Arnica
28. Tantum Verde
29. Sterimar
30. Physiomer
31. Nezeril
32. Amoxicilline
33. Augmentin
34. Cétirizine
35. Loratadine
36. Vogalib
37. Antadys
38. Mag 2
39. Algifor
40. Perskindol
41. Merfen
42. Hexomedine
43. Cicatridine
44. Drill
45. Maxilase
46. Biseptine
47. Pansoral
48. Débridat
49. Tiger Balm
50. Hyalugel
51. Pulmex
52. Olbas
53. Triofan
54. Otrivin (Otrivine)

### K1103_01 – Cite un traitement ou une thérapie médicale connu en France, en Suisse romande ou à Monaco.
Granice: Uniquement des traitements ou thérapies (méthodes de soin) ; pas de médicaments, pas de spécialités médicales, pas de parties du corps, pas de maladies.
Osnovni popis: Chimiothérapie; Radiothérapie; Kinésithérapie; Psychothérapie; Dialyse; Acupuncture; Ostéopathie; Greffe; Thalassothérapie; Homéopathie; Hormonothérapie; Immunothérapie; Balnéothérapie; Cryothérapie; Zoothérapie
Novi:
1. Chirurgie (Opération)
2. Transfusion (Transfusion sanguine)
3. Vaccination (Vaccin)
4. Antibiothérapie
5. Rééducation (Rééducation fonctionnelle)
6. Orthophonie
7. Ergothérapie
8. Massage thérapeutique
9. Phytothérapie
10. Aromathérapie
11. Naturopathie
12. Sophrologie
13. Hypnose (Hypnothérapie)
14. Luminothérapie
15. Photothérapie
16. Thérapie cognitivo-comportementale (TCC)
17. Psychanalyse
18. Thérapie de couple
19. Thérapie familiale
20. Art-thérapie
21. Musicothérapie
22. Fécondation in vitro (FIV)
23. Insémination artificielle
24. Cure de désintoxication (Sevrage)
25. Chiropraxie
26. Électrochoc (Électroconvulsivothérapie)
27. Mésothérapie
28. Réflexologie
29. Shiatsu
30. Ozonothérapie
31. Oxygénothérapie
32. Fangothérapie (Boues thermales)
33. Électrothérapie
34. Thérapie génique
35. Thérapie ciblée
36. Curiethérapie
37. Protonthérapie
38. Greffe de moelle osseuse
39. Cure de sommeil
40. Auriculothérapie
41. Orthoptie
42. Pressothérapie
43. Ostéosynthèse
44. Phlébologie
45. Radiothérapie interne
46. Magnétothérapie
47. Biofeedback
48. Gymnothérapie (Gymnastique médicale)
49. Réadaptation cardiaque
50. Tomothérapie
51. Thérapie par les ultrasons
52. Thérapie EMDR (EMDR)
53. Thérapie de groupe
54. Ergothérapie manuelle

### K1104_01 – Cite un aliment réputé sain en France, en Suisse ou à Monaco.
Granice: Aliment courant (fruit, légume, céréale, légumineuse, poisson, œuf, produit laitier) reconnu comme bon pour la santé ; pas de compléments alimentaires, pas de boissons, pas d'herbes ni de plantes médicinales.
Osnovni popis: Pomme; Carotte; Tomate; Banane; Orange; Brocoli; Épinard; Saumon; Lentille; Noix; Amande; Avocat; Fraise; Yaourt; Œuf; Pain complet; Riz complet; Courgette; Kiwi; Huile d'olive; Pois chiche; Chou kale; Myrtille; Thon; Sardine; Quinoa; Haricot vert; Betterave; Poireau; Chou-fleur; Poivron; Champignon; Tofu; Flocons d'avoine; Chocolat noir; Pamplemousse; Mangue; Figue; Raisin; Ail; Oignon; Maquereau; Hareng; Cresson; Roquette; Mâche; Chou rouge; Framboise; Cerise; Grenade; Pastèque; Châtaigne; Sarrasin; Graines de chia; Edamame; Cacahuète
Novi:
1. Poire
2. Citron
3. Pruneau
4. Noisette
5. Pistache
6. Graines de courge
7. Graines de tournesol
8. Graines de lin (Lin)
9. Sésame
10. Chou
11. Chou de Bruxelles
12. Céleri
13. Concombre
14. Salade (Laitue)
15. Radis
16. Asperge
17. Artichaut
18. Aubergine
19. Potiron (Courge; Citrouille)
20. Patate douce
21. Haricots rouges
22. Haricots blancs
23. Soja
24. Petits pois (Pois)
25. Fèves
26. Maïs
27. Boulgour
28. Millet
29. Orge
30. Seigle (Pain de seigle)
31. Épeautre
32. Müesli (Muesli)
33. Fromage blanc
34. Skyr
35. Lait
36. Fromage de chèvre
37. Fromage cottage (Cottage cheese)
38. Dinde
39. Poulet (Blanc de poulet)
40. Truite
41. Cabillaud
42. Merlu
43. Crevette
44. Moule
45. Huître
46. Poisson
47. Ananas
48. Papaye
49. Melon
50. Pêche
51. Abricot
52. Mûre
53. Cassis
54. Groseille
55. Airelle (Canneberge)
56. Topinambour
57. Endive
58. Fenouil
59. Navet
60. Pain au levain
61. Riz basmati
62. Pomme de terre
63. Céleri-rave
64. Chicorée
65. Algues (Nori)
66. Miel
67. Prune
68. Datte
69. Figue sèche
70. Noix de cajou
71. Kéfir
72. Panais
73. Rutabaga
74. Radis noir
75. Riz sauvage
76. Pâtes complètes
77. Lentilles corail
78. Pois cassés
79. Cranberry
80. Baies de goji
81. Poire williams
82. Cresson de fontaine
83. Blette
84. Salsifis
85. Pourpier
86. Sardines en boîte
87. Saumon sauvage
88. Œufs de poule élevée en plein air
89. Flocons de sarrasin
90. Son d'avoine

### K1105_01 – Cite un exercice de renforcement ou d'étirement connu.
Granice: Exercice nommé (ex. pompes, fente) ; pas de mouvement sans nom, pas d'appareil de musculation.
Osnovni popis: Pompes; Squat; Abdominaux; Fente; Planche; Burpee; Jumping jack; Tractions; Chat-vache; Chien tête en bas; Pont fessier; Gainage latéral; Mountain climber; Salutation au soleil; Dips; Posture de l'enfant; Pigeon
Novi:
1. Crunch
2. Relevé de jambes (Leg raise)
3. Montées de genoux (Montée de genoux)
4. Talons-fesses
5. Corde à sauter (Saut à la corde)
6. Squat sauté (Jump squat)
7. Chaise murale (Chaise)
8. Soulevé de terre
9. Développé couché
10. Curl biceps (Curl)
11. Rowing
12. Élévations latérales
13. Développé militaire
14. Étirement des ischio-jambiers
15. Étirement des quadriceps
16. Étirement du dos
17. Étirement du mollet
18. Rotation du buste
19. Cercles de bras (Moulinets)
20. Chandelle
21. Cobra (Posture du cobra)
22. Posture du guerrier (Guerrier)
23. Posture de l'arbre (Arbre)
24. Posture du triangle (Triangle)
25. Chien tête en haut
26. Superman
27. Bird dog
28. Dead bug
29. Hip thrust
30. Swing (Kettlebell swing)
31. Fente latérale
32. Fente arrière
33. Fentes marchées (Fente marchée)
34. Montée sur pointes (Élévation sur pointes)
35. Extension triceps
36. Haussements d'épaules (Shrugs)
37. Skipping
38. Sauts de grenouille
39. Bicyclette
40. Ciseaux
41. Roll up (Roll-up)
42. The hundred (Cent)
43. Squat bulgare (Bulgarian split squat)
44. Pistol squat
45. Thruster
46. Good morning
47. Pompes diamant
48. Pompes déclinées
49. Pompes inclinées
50. Élévation frontale
51. Gainage dynamique
52. Kickback
53. Pull-over
54. Tirage horizontal
55. Tirage vertical
56. Pont fessier à une jambe
57. Rotation russe (Russian twist)
58. Cercle de hanche
59. Étirement du psoas
60. Étirement des pectoraux
61. Étirement des épaules
62. Étirement du cou
63. Étirement du triceps
64. Posture du papillon (Papillon)
65. Posture de la sauterelle
66. Étirement du pigeon
67. Torsion de la colonne
68. Étirement assis
69. Fente sautée
70. Burpee sauté
71. Squat gobelet (Goblet squat)
72. Marche du crabe
73. Marche de l'ours

### K1105_02 – Cite un équipement de protection porté pendant le sport.
Granice: Objet porté sur le corps qui protège contre les chocs ou les blessures ; pas de vêtements ordinaires ni de chaussures.
Osnovni popis: Casque; Genouillères; Coudières; Protège-tibias; Protège-dents; Gilet de sauvetage; Lunettes de protection; Gants de boxe; Protège-poignets; Masque d'escrime; Plastron; Coquille
Novi:
1. Épaulières (Protège-épaules)
2. Chevillère (Protège-cheville)
3. Gants de gardien
4. Gants de vélo (Mitaines)
5. Attelle
6. Orthèse
7. Bandage (Strap)
8. Casque de boxe (Casque de protection)
9. Casque d'escalade
10. Protège-nuque
11. Protection thoracique
12. Ceinture lombaire (Protection lombaire)
13. Ceinture de force (Ceinture de musculation)
14. Combinaison de protection
15. Masque de gardien
16. Veste d'escrime
17. Cuirasse
18. Brassard (Protège-bras)
19. Bandes de boxe (Bandes)
20. Gilet airbag
21. Protège-épaule
22. Plastron de protection
23. Jambières de gardien
24. Épaulières de football américain
25. Casque de rugby (Serre-tête de rugby)
26. Casque de hockey
27. Casque de football américain
28. Casque de cavalier (Bombe)
29. Gilet de protection d'équitation (Gilet d'équitation)
30. Protège-gorge
31. Lunettes de squash
32. Protège-pouces
33. Pare-tibias
34. Protège-oreilles
35. Bandeau de protection
36. Genouillères de volley
37. Harnais
38. Corset de maintien
39. Casque de plongée
40. Gants de moto
41. Veste de protection
42. Pantalon de protection
43. Coque
44. Protège-lombaires

### K1106_01 – Cite un objet que l'on trouve dans une salle de bain.
Granice: Objet concret uniquement ; pas de produit (cosmétique, nettoyant, médicament), pas de meuble ou d'installation fixe comme la baignoire ou les toilettes.
Osnovni popis: Brosse à dents; Peigne; Brosse à cheveux; Miroir; Serviette de bain; Gant de toilette; Tapis de bain; Rideau de douche; Pèse-personne; Sèche-cheveux; Porte-savon; Poubelle; Panier à linge; Verre à dents; Distributeur de savon; Étagère; Armoire de toilette; Rasoir; Pince à épiler; Coupe-ongles; Lime à ongles; Papier toilette; Balai WC; Porte-serviette; Sèche-serviette; Trousse de toilette; Crochet à ventouse; Bonnet de douche
Novi:
1. Peignoir
2. Brosse à dos
3. Éponge (Éponge de bain)
4. Douchette (Pomme de douche)
5. Tapis antidérapant
6. Marchepied (Tabouret de douche)
7. Siège de douche
8. Pot à brosses à dents (Porte-brosses à dents)
9. Porte-papier toilette (Dévidoir)
10. Corbeille à linge
11. Miroir grossissant
12. Crochet (Patère)
13. Barre porte-serviettes
14. Brosse à ongles
15. Pierre ponce
16. Râpe à pieds
17. Boîte à cotons (Boîte à coton-tige)
18. Fer à lisser (Lisseur)
19. Épilateur
20. Rasoir électrique
21. Brosse à dents électrique
22. Tondeuse
23. Pince à cheveux (Barrette)
24. Élastique à cheveux (Chouchou)
25. Serre-tête
26. Bigoudis
27. Descente de bain
28. Canard de bain (Canard en plastique; Jouet de bain)
29. Baignoire bébé
30. Thermomètre de bain
31. Plante verte (Plante)
32. Panier de rangement (Panier)
33. Porte-gobelet
34. Séchoir à linge
35. Réveil
36. Horloge
37. Radio de douche
38. Bougie
39. Brosse de massage (Brosse de bain)
40. Barre de douche
41. Seau
42. Tabouret
43. Boîte de rangement
44. Pèse-bébé
45. Table à langer
46. Porte-savon aimanté
47. Distributeur de papier toilette
48. Poubelle à pédale
49. Lampe
50. Bocal
51. Pot
52. Thermomètre
53. Essuie-mains
54. Serviette de toilette
55. Drap de bain
56. Essuie
57. Sèche-mains
58. Distributeur de gel
59. Rangement
60. Étendoir

### K1106_02 – Cite une marque de parfum vendue en France ou à Monaco.
Granice: Seul le nom de la marque compte ; pas un nom de parfum, pas une gamme de soins ni de maquillage.
Osnovni popis: Chanel; Dior; Guerlain; Yves Saint Laurent; Lancôme; Hermès; Givenchy; Jean Paul Gaultier; Kenzo; Paco Rabanne; Cartier; Dolce & Gabbana; Giorgio Armani; Versace; Calvin Klein; Hugo Boss; Thierry Mugler; Carolina Herrera; Narciso Rodriguez; Ralph Lauren; Burberry; Viktor&Rolf; Lacoste; Nina Ricci; Van Cleef & Arpels; Frédéric Malle; Byredo; Le Labo; Diptyque; Acqua di Parma; Bvlgari; Prada; Gucci; Moschino; Valentino; Jo Malone; Creed; Tom Ford; Montblanc; Lalique; Comme des Garçons; Maison Francis Kurkdjian; Serge Lutens; Estée Lauder; Issey Miyake; Lanvin; Rochas; Azzaro; Davidoff; Ungaro; Yves Rocher; Clarins; Shiseido; Sisley; Cacharel; Elizabeth Arden; Jean Patou; Guy Laroche; Caron
Novi:
1. Chloé
2. Loewe
3. Balenciaga
4. Balmain
5. Céline
6. Louis Vuitton
7. Chopard
8. Boucheron
9. Cerruti
10. Courrèges
11. S.T. Dupont (Dupont)
12. Roger & Gallet
13. L'Occitane
14. Fragonard
15. Molinard
16. Galimard
17. Annick Goutal (Goutal)
18. Marc Jacobs
19. Michael Kors
20. Tommy Hilfiger
21. Zadig & Voltaire
22. Jimmy Choo
23. Joop! (Joop)
24. Jil Sander
25. Escada
26. Trussardi
27. Salvatore Ferragamo
28. Roberto Cavalli
29. Emporio Armani
30. Lolita Lempicka
31. Houbigant
32. Bourjois
33. Coty
34. Maison Margiela (Margiela; Replica)
35. Penhaligon's
36. Parfums de Marly
37. Atelier Cologne
38. Kilian (By Kilian)
39. Mauboussin
40. Floris
41. Atkinsons
42. Roja Dove
43. Initio
44. Xerjoff
45. Amouage
46. Nishane
47. Mancera
48. Montale
49. Memo Paris (Memo)
50. Maison Crivelli (Crivelli)
51. Goldfield & Banks
52. Etat Libre d'Orange
53. L'Artisan Parfumeur
54. Ormonde Jayne
55. Missoni
56. Etro
57. Max Mara
58. Weil
59. Agent Provocateur
60. Piver
61. Rance 1795 (Rance)
62. Elie Saab
63. Stella McCartney
64. Alexander McQueen
65. Gianfranco Ferré (Ferré)
66. Laura Biagiotti
67. Carven
68. Pierre Cardin
69. Dunhill
70. Karl Lagerfeld

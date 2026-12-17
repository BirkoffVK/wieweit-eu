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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2106_02 – Cite un arbuste planté en haie ou comme plante d'ornement dans les jardins.
Granice: Arbustes ligneux plantés en haie ou en massif ornemental ; pas d'arbres, pas de plantes herbacées ou fleurs annuelles.
Odgovori: Buis; Hortensia; Rhododendron; Lilas; Laurier-cerise; Troène; Forsythia; Houx; Camélia; Spirée; Fusain du Japon; Photinia; Cotonéaster; Cornouiller sanguin; Seringat; Potentille arbustive 🚀; Pivoine arbustive 🚀

### K2202_01 – Cite un astronome ou un explorateur de l'espace connu en France, en Suisse ou à Monaco.
Granice: Une personne réelle ayant fait de l'astronomie ou étant allée dans l'espace ; pas de personnage de fiction ; le nom de famille suffit.
Odgovori: Galilée; Copernic; Newton; Kepler; Ptolémée; Hubble; Cassini; Laplace; Flammarion; Hubert Reeves; Gagarine; Tereshkova; Armstrong; Aldrin; Pesquet; Haigneré; Chrétien; Mayor; Queloz; Herschel; Le Verrier; Hipparque; Tycho Brahe 🚀; Messier 🚀; Janssen

### K2204_01 – Cite un lauréat du prix Nobel connu en France ou à Monaco.
Granice: Toute personne ayant reçu un prix Nobel (toute catégorie, toute nationalité) ; le nom suffit ; ne comptent pas les personnes nommées sans prix ni les refus (comme Sartre).
Odgovori: Marie Curie; Albert Einstein; Albert Camus; Ernest Hemingway; André Gide; Anatole France; Pierre Curie; Henri Dunant; Albert Schweitzer; Aristide Briand; Hermann Hesse; Emmanuelle Charpentier; Winston Churchill 🚀; Romain Rolland; Henri Becquerel; Louis de Broglie; François Mauriac; Henri Bergson; Frédéric Joliot-Curie; Marguerite Yourcenar; Frédéric Mistral; Jean-Marie Le Clézio; Patrick Modiano; Annie Ernaux; Jean Perrin; Alexis Carrel; Jean Tirole; Gérard Debreu; Léon Jouhaux; René Cassin; Saint-John Perse; Gabriel Lippmann 🚀; Serge Haroche; Claude Cohen-Tannoudji; Pierre-Gilles de Gennes; Albert Fert; Gérard Mourou; Jean-Marie Lehn; François Jacob; Jacques Monod; Jean Dausset; Victor Grignard; Élie Ducommun; Charles Richet; Alfred Kastler; Carl Spitteler; Paul Karrer

### K2205_01 – Nomme une catastrophe naturelle qui a marqué la France, la Suisse ou Monaco.
Granice: Événement naturel nommé ou type de catastrophe naturelle (séisme, inondation, avalanche…) ayant frappé au moins un pays de la région ; ni accident technique (barrage, usine) ni guerre.
Odgovori: Séisme; Inondation; Avalanche; Canicule; Sécheresse; Incendie de forêt; Glissement de terrain; Grêle; Inondations de Nîmes 1988; Inondations de Vaison-la-Romaine 1992; Canicule de 2003; Inondations du Gard 2002; Grands feux de 1949; Lave torrentielle; Séisme de Lambesc 1909; Éboulement du Mont Granier 1248 🚀; Séisme de Bâle 1356 🚀

### K2205_02 – Nomme un vent ou une tempête nommé qui souffle ou a frappé la région France–Suisse–Monaco.
Granice: Nom régional d'un vent local ou nom d'une tempête connue ayant touché au moins un pays de la région ; ni nom générique (« vent », « orage ») ni cyclone tropical.
Odgovori: Mistral; Tramontane; Bise; Vent d'Autan; Foehn; Sirocco; Marin; Ponant; Galerne; Grégal; Libeccio 🚀; Tempête Xynthia; Tempête Martin; Tempête Lothar 🚀; Tempête Klaus; Tempête Ciarán; Tempête Eleanor

### K2206_01 – Cite une forme géométrique plane (à deux dimensions) que l'on rencontre au quotidien.
Granice: Une forme plane seulement (contour ou surface, sans épaisseur) ; pas de solides (cube, sphère, pyramide), pas de lettres, de chiffres ni de termes de calcul.
Odgovori: Cercle; Carré; Triangle; Rectangle; Losange; Ovale; Ellipse; Trapèze; Parallélogramme; Pentagone; Hexagone; Octogone; Étoile; Cœur; Demi-cercle; Cerf-volant 🚀; Croissant 🚀; Quadrilatère; Polygone; Anneau; Décagone; Ennéagone

### K2301_01 – Cite un palais ou un château qui a servi de résidence à un roi, un empereur ou un prince souverain en France ou à Monaco.
Granice: Compte : tout palais ou château ayant été résidence officielle d'un souverain (roi, empereur, prince) en France ou à Monaco, actuel ou ancien. Ne compte pas : les résidences de simples nobles, les mairies, les palais de l'Assemblée ou les bâtiments qui n'ont jamais abrité un souverain.
Sumnjivo: preklapanje 0.47
Odgovori: Château de Versailles; Palais du Louvre; Château de Chambord; Palais princier de Monaco; Château de Fontainebleau; Palais des Tuileries; Château de Saint-Cloud; Château de Compiègne; Château de Saint-Germain-en-Laye; Château de Vincennes; Château de Blois; Palais-Royal; Château de Pau 🚀; Château de Marly 🚀; Château d'Amboise

### K2302_01 – Nomme une arme ou une pièce de protection de combat utilisée autrefois dans nos régions.
Granice: Arme ou protection de combat d'époques passées (Antiquité à environ 1900), utilisée en France, en Suisse ou à Monaco ; pas d'armes modernes, ni d'outils agricoles, ni d'objets de cérémonie ou de sport.
Odgovori: épée; arc; arbalète; bouclier; lance; hache; casque; cuirasse; heaume; cotte de mailles; poignard; sabre; hallebarde; masse d'armes; javelot; glaive; fronde; arquebuse; mousquet; rapière; gantelet; pavois 🚀; misericorde 🚀; pertuisane; épieu; targe

### K2303_01 – Cite un document officiel ou une autorisation délivré(e) à une personne par une administration suisse, française ou monégasque.
Granice: Document ou autorisation émis par une autorité publique (État, canton, commune, préfecture, Principauté) ; pas de document privé, pas d'avis d'impôt.
Odgovori: Passeport; Carte d'identité; Permis de conduire; Acte de naissance; Carte grise; Permis de construire; Visa; Titre de séjour; Extrait de casier judiciaire; Livret de famille; Carte d'électeur; Carte Vitale; Acte de mariage; Certificat de nationalité; Permis de chasse 🚀; Permis plaisance 🚀

### K2304_01 – Cite un saint ou un réformateur religieux, un homme, qui a vécu ou agi en France, à Monaco ou en Suisse.
Granice: Uniquement des hommes ; pas de rois ni de souverains, pas de femmes ; pas de personnages légendaires ou bibliques sans lien avec la région ; pas de personnes vivantes.
Odgovori: Saint Martin; Saint Denis; Jean Calvin; Ulrich Zwingli; Saint Bernard de Clairvaux; Saint Vincent de Paul; Saint François de Sales; Saint Rémi; Saint Jean-Marie Vianney; Saint Gall 🚀; Saint Hilaire de Poitiers; Saint Irénée de Lyon; Saint Maurice; Guillaume Farel; Bossuet; Fénelon; Théodore de Bèze; Nicolas de Flüe; Pierre Valdo; Pape Clément V 🚀; Pape Jean XXII

### K2305_01 – Nomme un héros ou un monstre des mythes antiques (grecs ou romains).
Granice: Pas les dieux ni les déesses; seuls les personnages et créatures légendaires comptent.
Odgovori: Hercule; Ulysse; Achille; Méduse; Minotaure; Pégase; Icare; Thésée; Sphinx; Cerbère; Centaure; Œdipe; Persée; Jason; Orphée; Prométhée; Énée; Polyphème; Hydre de Lerne; Sisyphe 🚀; Chimère; Tantale 🚀

### K2305_02 – Nomme un objet antique trouvé lors de fouilles archéologiques en France, en Suisse ou à Monaco.
Granice: Objet fabriqué dans l'Antiquité et retrouvé dans le sol; pas les bâtiments, pas les squelettes.
Odgovori: Amphore; Monnaie; Tesson de céramique; Lampe à huile; Fibule; Obole; Denier; Statuette; Meule; Bijou; Sigillée; Dolium; Peson de fuseau; Strigile 🚀; Aryballe 🚀

### K2306_01 – Name un groupe ou un artiste de pop ou de rock originaire de France, de Suisse ou de Monaco, connu dans plusieurs pays et actif depuis 1960 ou après.
Granice: Doit venir de France, de Suisse ou de Monaco. Les artistes étrangers et la chanson pure ne comptent pas. Une carrière commencée avant 1960 ne compte pas.
Sumnjivo: preklapanje 0.39
Odgovori: Johnny Hallyday; Serge Gainsbourg; Daft Punk; Mylène Farmer; Indochine; Téléphone; Françoise Hardy; Michel Polnareff; Stephan Eicher; Yello 🚀; Air; Mireille Mathieu; Vanessa Paradis; France Gall; Gotthard; Krokus 🚀; Noir Désir; Phoenix

### K2306_02 – Name un mouvement social, une réforme ou un changement de société en France, en Suisse ou à Monaco depuis 1945.
Granice: Doit être un événement, une loi ou une votation nommée de l'un de ces trois pays, survenu depuis 1945. Les faits d'avant 1945 et ceux d'autres pays ne comptent pas.
Odgovori: Mai 68; Loi Veil sur l'IVG; Abolition de la peine de mort en France; Droit de vote des femmes en Suisse; Mariage pour tous; PACS; Semaine de 35 heures; Gilets jaunes; Mouvement #MeToo en France; Grève féministe suisse de 1991; Grève du climat en Suisse; Droit de vote des femmes à Monaco 🚀; Votation « Suisse sans armée » de 1989 🚀

### K2401_01 – Nomme un philosophe ou un essayiste connu en France et à Monaco
Granice: Philosophes et essayistes de toutes les époques et de tous pays ; comptent les auteurs connus pour leur pensée ou leurs essais, pas les romanciers ou poètes seuls
Odgovori: Platon; Aristote; Socrate; Descartes; Pascal; Voltaire; Rousseau; Montaigne; Montesquieu; Kant; Nietzsche; Sartre; Camus; Simone de Beauvoir; Marx; Foucault; Hegel; Spinoza; Hobbes; Diderot; Sénèque; Marc Aurèle; Épicure; Bergson; Hannah Arendt; Simone Weil; Cioran; Barthes; Derrida; Benjamin Constant; Comte-Sponville; Denis de Rougemont 🚀; Henri-Frédéric Amiel 🚀

### K2401_02 – Nomme un poète célèbre en France et à Monaco
Granice: Poètes de tous pays et de toutes les époques, connus avant tout pour leurs poèmes ; ne comptent pas les romanciers ou dramaturges seuls
Odgovori: Baudelaire; Rimbaud; Verlaine; Victor Hugo; Homère; Dante; Ronsard; Villon; Apollinaire; Prévert; Éluard; Goethe; Rilke; Virgile; Neruda; Garcia Lorca; Pouchkine; Jean de La Fontaine 🚀; Aragon; Mallarmé; Lamartine; Musset; Ovide; Pétrarque; Whitman; Heine; Hölderlin; Rumi; Omar Khayyam; Tagore; Vigny; Nerval; Valéry; René Char; Max Jacob; Paul Celan; Léopold Sédar Senghor 🚀

### K2402_01 – Nommez un journal ou un magazine connu dans toute la région.
Granice: Titres de quotidiens, hebdomadaires ou mensuels imprimés ou connus en France, à Monaco ou en Suisse ; pas de chaînes de télévision, de radios, de sites internet ni de noms de journalistes.
Odgovori: Le Monde; Le Figaro; Libération; L'Équipe; Le Parisien; Ouest-France; Sud Ouest; La Dépêche du Midi; Le Dauphiné libéré; Nice-Matin; Monaco-Matin; Le Progrès; La Voix du Nord; Le Télégramme; Midi Libre; La Provence; L'Alsace; Les Dernières Nouvelles d'Alsace; Le Temps; 24 heures; La Tribune de Genève; Le Courrier; Le Nouvelliste; L'Illustré; Bilan; Blick; Neue Zürcher Zeitung; L'Express; Le Point; Paris Match; Le Canard enchaîné 🚀; Le Nouvel Observateur; Marianne; Télérama; Charlie Hebdo; Le Monde diplomatique; Elle; Voici; Gala; Closer; Télé 7 Jours; Science et Vie; Géo; Le Journal de Monaco 🚀

### K2402_02 – Nommez un dialecte, un patois ou une langue minoritaire parlé(e) dans la région.
Granice: Dialectes, patois et langues régionales ou minoritaires parlés en France, à Monaco ou en Suisse, y compris leurs variantes ; pas les langues nationales standard (français, allemand standard, italien, anglais).
Sumnjivo: preklapanje 0.36
Odgovori: Breton; Alsacien; Occitan; Provençal; Gascon; Languedocien; Corse; Basque; Catalan; Flamand; Picard; Normand; Gallo; Lorrain; Francoprovençal; Savoyard; Bourguignon; Franc-comtois; Auvergnat; Béarnais; Monégasque; Suisse allemand; Romanche 🚀; Walser 🚀; Patois valaisan

### K2403_01 – Nomme un livre dont une adaptation au cinéma est sortie.
Granice: Un titre de roman, de nouvelle ou de livre pour enfants qui a donné un film de cinéma. Pas de séries télévisées, pas de pièces de théâtre, pas de bandes dessinées.
Odgovori: Le Petit Prince; Les Misérables; Les Trois Mousquetaires; Le Comte de Monte-Cristo; Harry Potter; Le Seigneur des anneaux; Autant en emporte le vent; Le Magicien d'Oz; Le Silence des agneaux; Jurassic Park; Madame Bovary; Orgueil et Préjugés; Le Livre de la jungle; Le Nom de la rose; Le Parfum 🚀; Les Liaisons dangereuses; Vingt mille lieues sous les mers; Le Tour du monde en quatre-vingts jours; Le Guépard; Shining; Le Journal d'Anne Frank; Anna Karénine; Les Raisins de la colère; Germinal; Le Diable s'habille en Prada; Le Hussard sur le toit 🚀

### K2403_02 – Nomme un type de livre ou de publication (genre ou forme d'ouvrage).
Granice: Une catégorie générale de livre ou de publication, comme roman ou atlas. Pas de titres précis d'œuvres, pas de noms d'auteurs, pas de mots de grammaire ou d'orthographe.
Odgovori: Roman; Bande dessinée; Atlas; Livre de cuisine; Encyclopédie; Dictionnaire; Magazine; Manuel scolaire; Guide touristique; Journal; Biographie; Essai; Conte; Nouvelle; Roman policier; Catalogue; Agenda; Livre de coloriage; Livre audio; Revue; Journal intime; Autobiographie; Almanach; Anthologie; Recueil de poèmes; Livre pour enfants; Carnet de voyage; Annuaire; Mémoires; Livre d'art; Cahier d'exercices; Herbier 🚀; Bestiaire 🚀
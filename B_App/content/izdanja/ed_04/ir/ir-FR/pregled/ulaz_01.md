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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_01 – Nomme un pont célèbre en France, en Suisse ou à Monaco.
Granice: Ponts de tout type (pierre, acier, anciens, modernes) bien connus ; réponse = nom du pont ou de sa ville.
Odgovori: Pont Neuf; Pont du Gard; Pont d'Avignon; Viaduc de Millau; Pont Alexandre III; Pont de la Chapelle; Pont Bir-Hakeim; Pont de Normandie; Pont du Mont-Blanc; Pont du Diable 🚀; Pont Valentré 🚀

### K0101_02 – Nomme une chute d'eau naturelle en France, en Suisse ou à Monaco.
Granice: Chutes d'eau naturelles uniquement ; pas de barrages, de fontaines ni de jets d'eau.
Odgovori: Chutes du Rhin; Cascade du Staubbach; Grande Cascade de Gavarnie; Cascade de Reichenbach; Giessbachfälle; Cascade de Gimel; Saut du Doubs 🚀; Cascade du Hérisson; Cascade du Voile de la Mariée 🚀; Cascade de la Vallée du Trient

### K0101_03 – Nomme un canal ou une voie navigable artificielle en France, en Suisse ou à Monaco.
Granice: Canaux artificiels ou rivières canalisées uniquement ; pas les fleuves et rivières naturels.
Odgovori: Canal du Midi; Canal Saint-Martin; Canal de Bourgogne; Canal de Briare 🚀; Canal de la Marne au Rhin; Canal du Rhône au Rhin; Canal du Rhône à Sète; Canal de Nantes à Brest; Canal d'Orléans; Canal de la Linth 🚀; Canal de Garonne

### K0102_02 – Cite une ville de la région dont la vieille ville est un site touristique connu.
Granice: Uniquement des villes, pas des villages ; la vieille ville ou le centre historique doit être une attraction connue.
Sumnjivo: preklapanje 0.46
Odgovori: Avignon; Strasbourg; Lyon; Berne; Carcassonne; Monaco; Nice; Colmar; Lucerne; Genève; Arles; Annecy 🚀; Fribourg 🚀

### K0103_01 – Nomme une localité dont le nom signifie « nouveau » ou « neuf » (neu, neuf, nouveau, nuovo, new).
Granice: Ville, village ou commune en France, en Suisse ou à Monaco ; le mot signifiant « nouveau » doit faire partie du nom ; régions, rues et cours d'eau ne comptent pas.
Odgovori: Neuchâtel; Villeneuve; Villeneuve-sur-Lot; Neuf-Brisach; Neufchâteau; Neuville; Neuhausen am Rheinfall; Neuves-Maisons 🚀; Neunkirch 🚀; Neuwiller; Neuendorf

### K0103_02 – Nomme une localité dont le nom contient un mot signifiant « pont » (pont, Brücke, ponte, brugg).
Granice: Ville, village ou commune en France, en Suisse ou à Monaco ; le mot pour « pont » dans une langue quelconque doit faire partie du nom ; ponts, rivières et rues ne comptent pas.
Sumnjivo: malo odgovora (8)
Odgovori: Pontarlier; Pontoise; Pont-l'Évêque; Pont-à-Mousson; Pont-Saint-Esprit; Brugg; Pontivy 🚀; Ponte Tresa 🚀

### K0103_03 – Nomme une localité dont le nom contient un mot signifiant « montagne », « colline » ou « pic » (mont, Berg, monte, puy).
Granice: Ville, village ou commune en France, en Suisse ou à Monaco ; le mot pour montagne, colline ou pic dans une langue quelconque doit faire partie du nom ; sommets, cols et massifs eux-mêmes ne comptent pas.
Odgovori: Montreux; Montpellier; Montmartre; Monte-Carlo; Montbéliard; Montana; Le Puy-en-Velay 🚀; Monthey 🚀; Montbard; Montélimar

### K0103_04 – Nomme une localité dont le nom contient un nom de saint (Saint, Sankt, San, Sainte).
Granice: Ville, village ou commune en France, en Suisse ou à Monaco ; le nom de saint doit faire partie du nom de la localité ; un nom de saint seul (sans localité) ne compte pas.
Odgovori: Saint-Étienne; Saint-Malo; Saint-Tropez; Saint-Gall; Saint-Moritz; Saint-Quentin; Saint-Cloud; Saint-Raphaël; Saint-Brieuc; Saint-Jean-de-Luz; Saint-Maurice; Saint-Gervais; Saint-Louis; Saint-Blaise; Saint-Imier 🚀; Saint-Ursanne 🚀

### K0104_01 – Cite un sommet des Alpes de plus de 4 000 mètres.
Granice: Un seul pic nommé (pas une chaîne) situé en Suisse ou en France ; Monaco n'a pas de sommet de cette hauteur.
Odgovori: Mont Blanc; Cervin; Jungfrau; Dufourspitze; Weisshorn; Dom; Barre des Écrins 🚀; Grand Combin; Finsteraarhorn; Aletschhorn; Mönch; Piz Bernina 🚀; Dent Blanche; Aiguille Verte; Dent d'Hérens

### K0104_02 – Cite un parc national officiel de France ou de Suisse.
Granice: Parcs nationaux officiellement classés uniquement ; les parcs naturels régionaux ne comptent pas ; Monaco n'en a pas.
Odgovori: Parc national de la Vanoise; Parc national des Écrins; Parc national du Mercantour; Parc national des Pyrénées; Parc national des Cévennes; Parc national des Calanques; Parc national de Port-Cros 🚀; Parc national suisse; Parc national de la Réunion; Parc national de Guadeloupe; Parc national de la Guyane 🚀

### K0104_03 – Cite une région historique ou une province traditionnelle de France ou de Suisse.
Granice: Régions traditionnelles aux noms anciens (duchés, provinces, pays) ; pas un pays entier et pas un canton seul ; Monaco n'a pas de telles régions.
Sumnjivo: preklapanje 0.33
Odgovori: Bretagne; Normandie; Provence; Alsace; Bourgogne; Savoie; Franche-Comté; Auvergne; Champagne; Lorraine; Aquitaine; Corse; Languedoc; Gascogne; Dauphiné; Picardie; Touraine; Anjou; Périgord; Flandre; Pays basque; Berry; Limousin; Roussillon; Béarn; Artois; Lyonnais; Engadine 🚀; Gruyère 🚀; Forez; Bugey

### K0105_01 – Cite une station balnéaire ou une ville de plage en France ou à Monaco.
Granice: Lieu du littoral visité surtout pour ses plages et ses vacances d'été ; la plage doit être l'attrait principal.
Sumnjivo: preklapanje 0.40
Odgovori: Nice; Cannes; Saint-Tropez; Biarritz; Monaco 🚀; Antibes; Deauville; La Baule; Arcachon; Juan-les-Pins; Saint-Raphaël; Hyères; Sainte-Maxime; Le Touquet-Paris-Plage 🚀; Hossegor

### K0105_02 – Cite une station de sports d'hiver en France ou en Suisse.
Granice: Station de ski ou de neige connue des touristes ; Monaco n'a pas de station de sports d'hiver.
Odgovori: Chamonix; Zermatt; Saint-Moritz; Verbier; Courchevel; Val d'Isère; Méribel; Megève; L'Alpe d'Huez; Crans-Montana; Davos; Gstaad; Tignes; Val Thorens; Les Deux Alpes; Serre Chevalier; Avoriaz 🚀; Laax; Lenzerheide; Mürren 🚀

### K0105_03 – Cite un petit port de pêche du littoral français.
Granice: Petite ville portuaire ou de pêche sur la côte, pas une grande ville ; la pêche ou le petit port doit être son caractère.
Odgovori: Honfleur; Collioure; Cassis; Étretat; Concarneau; Douarnenez; Le Croisic; Cancale 🚀; Barfleur 🚀; Erquy; Paimpol; Piriac-sur-Mer; Port-Vendres; Gruissan; Saint-Vaast-la-Hougue; Port-en-Bessin; Audierne; Le Guilvinec

### K0106_01 – Name une ville industrielle ou minière de la région.
Granice: Ville connue surtout pour sa lourde industrie (sidérurgie, métallurgie, chimie lourde, mécanique lourde) ou pour ses mines de charbon, de fer, de sel ou d'autres matières premières. Ne comptent pas les grandes villes connues pour d'autres raisons (culture, tourisme, administration) ni les villes de Monaco.
Odgovori: Saint-Étienne; Le Creusot; Montbéliard; Fos-sur-Mer; Winterthour; Baden; Forbach; Longwy; Lens; Montceau-les-Mines; Monthey; Schaffhouse; Decazeville 🚀; Chippis 🚀

### K0201_01 – Cite une région française ou un canton suisse.
Granice: Seules les 26 cantons suisses et les régions françaises (métropole et outre-mer, Corse incluse) comptent ; pas les départements, les villes, les pays ni Monaco (qui n'a pas de subdivision de ce type).
Sumnjivo: preklapanje 0.31
Odgovori: Genève; Vaud; Valais; Tessin; Zurich; Berne; Lucerne; Grisons; Fribourg; Neuchâtel; Jura; Argovie; Saint-Gall; Bâle-Ville; Bâle-Campagne; Soleure; Thurgovie; Schaffhouse; Schwytz; Uri; Zoug; Glaris 🚀; Nidwald; Obwald; Appenzell Rhodes-Intérieures; Appenzell Rhodes-Extérieures; Bretagne; Normandie; Île-de-France; Provence-Alpes-Côte d'Azur; Corse; Occitanie; Nouvelle-Aquitaine; Auvergne-Rhône-Alpes; Grand Est; Hauts-de-France; Pays de la Loire; Centre-Val de Loire; Bourgogne-Franche-Comté; Guadeloupe; Martinique; Guyane; La Réunion; Mayotte 🚀

### K0202_03 – Cite un col de montagne connu en Suisse ou en France.
Granice: Col = passage routier ou ferroviaire entre deux sommets, avec nom propre ; pas un massif, pas un sommet, pas un tunnel seul.
Odgovori: Col du Grand-Saint-Bernard; Col du Gothard; Col du Galibier; Col du Simplon; Col de la Furka; Col de l'Iseran; Col de l'Izoard; Col du Susten; Col de l'Oberalp; Col du San Bernardino; Col de la Bernina; Col du Lautaret; Col du Mont-Cenis; Col du Petit-Saint-Bernard; Col de la Croix de Fer; Col d'Allos; Col du Pillon; Col du Splügen; Col du Julier; Col du Lukmanier; Col de l'Agnel; Col de Vars; Col des Saisies; Col de Larche 🚀; Col de la Bonette 🚀; Col des Mosses; Col de Bretolet

### K0203_01 – Nomme une capitale d'un pays hors d'Europe.
Granice: Capitale officielle d'un État souverain hors d'Europe ; ni capitales régionales, ni anciennes capitales, ni villes simplement très connues.
Odgovori: Washington; Mexico; Ottawa; Brasilia; Buenos Aires; Santiago; Lima; Bogota; Caracas; La Havane; Panama; San José; Tokyo; Pékin; Séoul; Pyongyang; New Delhi; Islamabad; Kaboul; Téhéran; Bagdad; Riyad; Doha; Abou Dhabi; Mascate; Damas; Beyrouth; Amman; Le Caire; Alger; Tunis; Rabat; Tripoli; Dakar; Abuja; Accra; Nairobi; Addis-Abeba; Pretoria; Kinshasa; Bangkok; Hanoï; Manille; Jakarta; Kuala Lumpur; Canberra; Wellington; Naypyidaw 🚀; Dodoma 🚀

### K0301_01 – Name ce que l'on croise sur un long trajet en autoroute en France et à Monaco
Granice: Objets, lieux ou situations sur l'autoroute ; pas les véhicules ni les personnes
Odgovori: péage; aire de repos; station-service; bouchon; radar; chantier; glissière de sécurité; aire de service; sortie; échangeur; bande d'arrêt d'urgence; aire de covoiturage; portique; viaduc; poste d'appel d'urgence; vignette autoroutière 🚀; bandes rugueuses 🚀

### K0301_02 – Name des tunnels routiers célèbres en France, en Suisse et à Monaco
Granice: Tunnels routiers nommés, utilisés par des voitures ; aussi tunnels de montagne ou sous-marins ; pas les tunnels seulement ferroviaires
Odgovori: Mont-Blanc; Saint-Gothard; Fréjus; Simplon; Manche; Fourvière; Seelisberg; Belchen; Croix-Rousse; Somport; Puymorens 🚀; Tende 🚀
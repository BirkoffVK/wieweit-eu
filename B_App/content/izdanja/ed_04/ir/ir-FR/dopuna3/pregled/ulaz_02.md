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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-FR\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31303_01 – Cite une émission de cuisine, de pâtisserie ou de rénovation diffusée à la télévision en France, à Monaco ou en Suisse romande.
Granice: Titre ou nom du présentateur d'une émission de cuisine, de pâtisserie ou de rénovation/décoration d'intérieur, diffusée dans l'une de ces régions ; ne comptent pas : les émissions de jeux généralistes, les journaux télévisés et les chaînes elles-mêmes.
Odgovori: Le Meilleur Pâtissier; Top Chef; MasterChef; Cauchemar en cuisine; Maison à vendre; Stéphane Plaza; Cyril Lignac 🚀; Tous en cuisine; Les Carnets de Julie; Julie Andrieu; Julia Vignali; Philippe Etchebest; Chasseurs d'appart; Gordon Ramsay 🚀

### D31703_01 – Cite un petit animal de ferme ou sauvage que l'on voit au printemps en France, en Suisse ou à Monaco
Granice: Le nom du jeune animal (petit d'un animal de ferme ou sauvage) qui naît ou se voit au printemps ; pas le nom de l'adulte, pas les œufs, pas les animaux de compagnie.
Odgovori: agneau; veau; lapereau; poussin; chevreau; poulain; porcelet; caneton; faon; ourson; louveteau; oisillon; têtard 🚀; renardeau; levraut; marcassin; chamoiseau; alevin 🚀

### D31904_01 – Nomme un nageur ou une nageuse de compétition connu(e) en France, en Suisse ou à Monaco.
Granice: Compte uniquement les nageurs et nageuses qui ont participé à des compétitions internationales (Jeux olympiques, championnats du monde ou d'Europe), actifs ou retirés. Ne comptent pas les entraîneurs, les nageurs de loisir ni les personnages de fiction.
Odgovori: Laure Manaudou; Florent Manaudou; Alain Bernard; Léon Marchand; Camille Muffat; Yannick Agnel; Frédérick Bousquet; Jérémy Stravius; Mélanie Henique; Coralie Balmy; Aurélie Muller; Fabien Gilot; Lara Grangeon 🚀; Charlotte Bonnet 🚀; Martina De Memme; Jérémy Desplanches

### D31905_01 – Nomme un joueur de basket-ball connu en France et à Monaco.
Granice: Joueur ou joueuse réel(le) de basket-ball, toutes ligues et toutes nationalités ; ne comptent pas les clubs, les équipes nationales ni les entraîneurs.
Odgovori: Michael Jordan; LeBron James; Kobe Bryant; Stephen Curry; Shaquille O'Neal; Magic Johnson; Larry Bird; Kevin Durant; Dirk Nowitzki; Luka Dončić; Giannis Antetokounmpo; Victor Wembanyama; Tony Parker; James Harden; Allen Iverson; Scottie Pippen; Dennis Rodman 🚀; Hakeem Olajuwon; Kareem Abdul-Jabbar; Wilt Chamberlain 🚀; Bill Russell; Tim Duncan; Yao Ming; Pau Gasol; Manu Ginóbili; Nikola Jokić; Boris Diaw; Rudy Gobert; Nicolas Batum; Joakim Noah; Dwyane Wade; Chris Paul; Kyrie Irving; Anthony Davis; Damian Lillard; Jayson Tatum; Ja Morant; Klay Thompson; Kevin Garnett; Brittney Griner; Diana Taurasi; Sue Bird; Candace Parker; Evan Fournier; Frank Ntilikina; Jerry West; Oscar Robertson

### D32002_01 – Cite une race de chien connue pour sa grande taille.
Granice: Compte toute race réputée grande ou géante ; ne comptent pas les croisements ni les chiens de taille moyenne ou petite.
Odgovori: Dogue allemand; Saint-Bernard; Terre-Neuve; Mastiff; Rottweiler; Dogue de Bordeaux 🚀; Cane Corso; Akita; Léonberg; Lévrier irlandais; Barzoï; Mastin espagnol; Bullmastiff; Hovawart; Mastiff napolitain; Kangal; Dogue du Tibet; Komondor 🚀

### D32203_01 – Cite une loi, un principe ou un effet de physique enseigné au collège ou au lycée qui porte le nom d'un savant.
Granice: Ne comptent ni les unités de mesure, ni les lois ou effets sans nom de personne (comme l'effet photoélectrique), ni les notions de chimie ou d'astronomie.
Odgovori: Loi d'Ohm; Principe d'Archimède; Effet Doppler; Loi de Hooke; Loi de Coulomb; Effet Joule; Principe de Pascal; Lois de Newton; Loi de Snell-Descartes; Loi de Boyle-Mariotte; Loi de Charles; Loi de Gay-Lussac 🚀; Loi de Faraday; Loi de Lenz 🚀; Théorème de Bernoulli; Loi de Kirchhoff; Principe de Fermat

### D32301_01 – Cite un titre de noblesse ou de dignité royale utilisé ou ayant été utilisé en France, à Monaco ou en Suisse.
Granice: Compte uniquement le titre lui-même (par ex. « duc »), pas une personne ni une fonction politique ; les titres étrangers sans lien avec ces trois pays ne comptent pas.
Odgovori: roi; reine; prince; princesse; duc; comte; marquis; vicomte; baron; chevalier; dauphin; seigneur 🚀; écuyer; sire; damoiseau; vidame 🚀

### D32306_01 – Cite un jouet, un jeu ou un engouement enfantin qui a marqué l'enfance dans la région France, Suisse et Monaco depuis 1960.
Granice: Compte les jouets, jeux de société, jeux vidéo portables et engouements d'enfants (objet ou mode) populaires auprès des enfants de la région depuis 1960 ; ne compte pas les jouets apparus avant 1960 ni les seuls personnages de dessins animés.
Odgovori: Lego; Playmobil; Barbie; Rubik's Cube; Pokémon (cartes); Tamagotchi; Game Boy; Monopoly; Polly Pocket; Furby; Hula hoop; Yo-yo; Mikado; Pogs 🚀; Bilboquet 🚀; Toupie

### D32405_01 – Cite un mot d'origine étrangère, employé tel quel en France, à Monaco et en Suisse, sans être traduit.
Granice: Le mot doit être identique ou presque dans la langue française et compris sans traduction dans plusieurs pays de la région ; les mots purement français, les traductions et les noms propres ne comptent pas.
Odgovori: taxi; pizza; hôtel; café; sport; bus; restaurant; stop; internet; football; camping; menu; parking; tennis; golf; jazz; garage; tunnel; ski; e-mail; stress; design; club; bar; piano; cinéma; hockey; sofa; ballet; gourmet; pyjama 🚀; bungalow 🚀
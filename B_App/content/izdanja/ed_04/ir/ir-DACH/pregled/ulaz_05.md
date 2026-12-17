# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "DACH" (countries: AT, CH, DE, LI). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Deutsch.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1101_02 – Name eine bekannte Marke für Tabletten oder Creme aus der Apotheke.
Granice: Nur Handelsnamen (Marken) von Tabletten oder Cremes, die in Deutschland, Österreich und der Schweiz verkauft werden; keine reinen Wirkstoffnamen, keine Säfte, Kapseln oder Pflaster.
Odgovori: Aspirin; Nurofen; Voltaren; Ben-u-ron; Eucerin; Canesten; Imodium; Bepanthen; Dulcolax; Allegra; Gaviscon; Lamisil; Talcid; Rennie; Neo-Angin; Fenistil 🚀; Hirudoid 🚀

### K1103_01 – Nenne eine medizinische Behandlung oder Therapie, die man in Deutschland, Österreich, der Schweiz oder Liechtenstein bekommen kann.
Granice: Nur Behandlungs- und Therapieverfahren zählen. Keine Fachrichtungen, Körperteile, Medikamente, Untersuchungen (z. B. Röntgen, MRT) oder Impfungen.
Odgovori: Physiotherapie; Chemotherapie; Strahlentherapie; Psychotherapie; Akupunktur; Massage; Dialyse; Ergotherapie; Logopädie; Osteopathie; Chiropraktik; Homöopathie; Verhaltenstherapie; Infusion; Bluttransfusion; Wurzelbehandlung; Appendektomie; Bypass-Operation 🚀; Immuntherapie; Rehabilitation; Kur; Balneotherapie; Lichttherapie; Stoßwellentherapie; Hormonersatztherapie; Kryotherapie; Hyperbare Sauerstofftherapie; Gentherapie; Blutegeltherapie 🚀; Moxibustion

### K1104_01 – Nenne ein Lebensmittel, das in DACH als besonders gesund gilt.
Granice: Nur Lebensmittel zum Essen oder Trinken; keine Nahrungsergänzungsmittel, Pulver, Kapseln oder Medikamente.
Odgovori: Haferflocken; Vollkornbrot; Brokkoli; Spinat; Heidelbeeren; Äpfel; Walnüsse; Mandeln; Leinsamen; Lachs; Linsen; Kichererbsen; Joghurt; Sauerkraut; Karotten; Tomaten; Grünkohl; Kürbis; Olivenöl; Himbeeren; Erdbeeren; Orangen; Kiwi; Quark; Rote Bete; Buchweizen 🚀; Hirse 🚀; Chiasamen; Avocado; Hering; Kefir; Knoblauch; Fenchel; Birnen

### K1105_01 – Name eine benannte Fitness- oder Dehnübung.
Granice: Nur Übungen mit Namen (z. B. Kniebeuge, Plank); keine allgemeinen Begriffe wie Dehnen, Krafttraining oder Cardio.
Odgovori: Kniebeuge; Liegestütz; Plank; Ausfallschritt; Klimmzug; Crunch; Sit-up; Wadenheben; Burpee; Kreuzheben; Bankdrücken; Hampelmann; Dips; Bizepscurl; Brücke; Bergsteiger; Katzenbuckel; Herabschauender Hund; Kobra; Seitstütz; Rudern; Sonnengruß; Sprungkniebeuge; Schulterstand; Taubenstellung; Schulterkreisen; Einbeinige Kniebeuge; Bärenkriechen 🚀; Krähe 🚀

### K1105_02 – Name eine Schutzausrüstung, die Sportler am Körper tragen.
Granice: Nur Ausrüstung zum Schutz des Körpers, die man am Körper trägt (z. B. Helm, Schoner); keine Sportgeräte, keine Kleidung und keine Schuhe.
Odgovori: Helm; Knieschoner; Schienbeinschoner; Ellbogenschoner; Handschuhe; Mundschutz; Brustschutz; Rückenprotektor; Tiefschutz; Schutzbrille; Handgelenkschoner; Gesichtsschutz; Schulterschutz 🚀; Hüftschutz 🚀; Sprunggelenksbandage

### K1106_01 – Nenne einen Gegenstand, der in einem Badezimmer in einem Haushalt in DACH typischerweise zu finden ist.
Granice: Nur Gegenstände (keine Produkte wie Seife oder Shampoo, keine Pflanzen, keine Marken). Gegenstände außerhalb des Badezimmers zählen nicht.
Odgovori: Badewanne; Dusche; Waschbecken; Toilette; Spiegel; Handtuch; Zahnbürste; Toilettenpapier; Duschvorhang; Seifenspender; Badezimmerschrank; Föhn; Bademantel; Haarbürste; Rasierer; Duschkopf; Badematte; Zahnputzbecher; Waschmaschine; Heizkörper; Klobürste; Handtuchhalter; Bidet 🚀; Badewannenstöpsel 🚀

### K1106_02 – Nenne eine Parfüm- oder Duftmarke, die in DACH-Ländern verkauft wird.
Granice: Nur Markennamen von Parfüm- oder Duftherstellern (keine einzelnen Düfte, keine Produktnamen, keine Pflanzen oder Stoffe). Modemarken zählen nur, wenn sie auch Düfte unter ihrem Namen verkaufen.
Odgovori: Chanel; Dior; Hugo Boss; Calvin Klein; Armani; Gucci; Versace; Davidoff; 4711; Yves Saint Laurent; Givenchy; Lancôme; Guerlain; Hermès; Dolce & Gabbana; Prada; Burberry; Jil Sander; Escada; Joop!; Bvlgari; Montblanc 🚀; Lacoste 🚀; Creed; Byredo; Le Labo

### K1201_01 – Nenne eine Jacke oder einen Mantel.
Granice: Nur Namen von Jacken und Mänteln als Kleidungsstück; keine Materialien, Marken, Marken-Modelle oder Accessoires wie Mützen und Schals.
Odgovori: Daunenjacke; Steppjacke; Parka; Anorak; Mantel; Daunenmantel; Lodenmantel; Trenchcoat; Dufflecoat; Skijacke; Windjacke; Regenjacke; Fleecejacke; Softshelljacke; Hardshelljacke; Bomberjacke; Lederjacke; Jeansjacke; Blouson; Pelzmantel; Kurzmantel; Cape; Ulster 🚀; Pelerine 🚀

### K1202_01 – Name ein Oberteil zum Anziehen, das man am Oberkörper trägt.
Granice: Kleidungsstücke für den Oberkörper, kurz- oder langärmlig; keine Jacken, Mäntel, Hosen, Röcke oder Unterwäsche.
Odgovori: T-Shirt; Hemd; Bluse; Pullover; Poloshirt; Hoodie; Sweatshirt; Tanktop; Top; Langarmshirt; Crop-Top; Tunika; Chemisette 🚀; Dirndlbluse 🚀

### K1202_02 – Name ein Kleidungsstück, das man zum Sport oder Training trägt.
Granice: Kleidung, die man speziell zum Sporttreiben anzieht; keine Schuhe, Mützen, Socken-Accessoires oder normale Alltagskleidung.
Odgovori: Trainingsanzug; Jogginghose; Leggings; Sporthose; Shorts; Sport-BH; Radlerhose; Trikot; Trainingsjacke; Windjacke; Sportsocken; Turnhose; Skianzug 🚀; Triathlonanzug 🚀

### K1203_01 – Name eine Schuhmarke, die man in Deutschland, Österreich, der Schweiz oder Liechtenstein kennt.
Granice: Nur Marken- oder Herstellernamen von Schuhen zählen (Sport-, Freizeit-, Berg- oder Kinderschuhe); keine Händler wie Deichmann oder Zalando und keine Schuharten.
Odgovori: adidas; Puma; Nike; Birkenstock; Reebok; Converse; Vans; New Balance; Crocs; Dr. Martens; Clarks; Ecco; Asics; Geox; Timberland; Skechers; Hummel; Salamander; Gabor; Rieker; Lowa; Lloyd; Bally; On; Ara; Meindl; Hanwag; Hoka; Josef Seibel 🚀; Haflinger 🚀

### K1204_01 – Nenne einen Gegenstand aus Stoff, den man zu Hause benutzt (z. B. Handtuch, Bettlaken).
Granice: Zählt Textilien für Haus und Wohnung (Bad, Bett, Küche, Fenster, Wohnraum). Keine Kleidung, keine Stoffe am Meter, keine Papiertücher.
Sumnjivo: preklapanje 0.33
Odgovori: Handtuch; Bettlaken; Bettdecke; Kissen; Teppich; Vorhang; Tischdecke; Geschirrtuch; Waschlappen; Spannbettlaken 🚀; Steppdecke; Duschvorhang; Topflappen; Tischläufer; Serviette; Sitzkissen; Matratzenschoner; Badvorleger 🚀

### K1204_02 – Nenne ein Muster, das auf Stoffen oder Kleidung zu sehen ist (z. B. Streifen, Karo).
Granice: Zählt nur das Muster selbst. Keine Farben, keine Stoffarten, keine Schnitte oder Kleidungsstücke.
Odgovori: Streifen; Karo; Blumenmuster; Punkte; Herzen; Sterne; Rauten; Zickzack; Leopardenmuster; Tarnmuster; Schottenkaro; Vichykaro; Fischgrät; Paisley; Zebramuster; Wellen; Ethnomuster; Batik; Hahnentritt 🚀; Ikat 🚀

### K1205_01 – Nenne eine Tasche oder einen Koffer, die man für Reisen benutzt.
Granice: Gemeint sind Koffer, Taschen und Rucksäcke zum Transport von Kleidung und Sachen auf Reisen; keine Handtaschen.
Odgovori: Koffer; Trolley; Rucksack; Reisetasche; Seesack; Kulturbeutel; Hartschalenkoffer; Weekender; Kleidersack; Bauchtasche 🚀; Packsack 🚀

### K1301_01 – Name einen Spionagefilm oder eine Spionageserie, die man im DACH-Raum kennt.
Granice: Nur Titel von Filmen oder Serien zählen, egal aus welchem Land. Figuren wie James Bond allein, Schauspieler und Buchtitel zählen nicht.
Odgovori: Skyfall; Casino Royale; Goldfinger; Liebesgrüße aus Moskau; Man lebt nur zweimal; Der Spion, der mich liebte; Mission: Impossible; Homeland; Die Bourne Identität; Das Bourne Ultimatum; Kingsman – The Secret Service; Deutschland 83; The Americans; Killing Eve; Spooks; Das Büro der Legenden; Der Spion, der aus der Kälte kam 🚀; Dame, König, As, Spion 🚀; Austin Powers; Johnny English

### K1302_01 – Nenne ein Fabelwesen oder eine Zauberfigur aus einem Märchen, einer Sage oder einer Legende, die in Deutschland, Österreich, der Schweiz oder Liechtenstein erzählt wird. Gemeint sind Wesen wie Hexen, Zwerge oder Drachen, nicht einzelne benannte Figuren aus Kinderbüchern, Serien oder Filmen.
Granice: 
Odgovori: Hexe; Zwerg; Riese; Fee; Drache; Troll; Werwolf; Kobold; Nixe; Nix; Elfe; Wichtel; Krampus; Hexenmeister; Perchte; Alp; Basilisk 🚀; Tatzelwurm 🚀; Heinzelmännchen; Berggeist

### K1303_01 – Nenne eine Koch-, Back- oder Renovierungssendung, die im Fernsehen in Deutschland, Österreich oder der Schweiz lief.
Granice: Titel oder Moderator einer Koch-, Back- oder Renovierungssendung; keine Kochbücher, Rezeptseiten oder Kochkurse.
Sumnjivo: malo odgovora (9)
Odgovori: Das perfekte Dinner; Kitchen Impossible; Rach, der Restauranttester; Schmeckt nicht, gibt's nicht; Lafer! Lichter! Lecker! 🚀; MasterChef; Das große Backen; Zuhause im Glück; Lanz kocht 🚀

### K1303_02 – Nenne eine Seifenoper oder Telenovela, die im Fernsehen in Deutschland, Österreich oder der Schweiz lief.
Granice: Fortlaufende Serie mit täglichen oder wöchentlichen Folgen; keine Miniserien, Krimireihen oder einzelnen Spielfilme.
Sumnjivo: malo odgovora (9)
Odgovori: Lindenstraße; Gute Zeiten, schlechte Zeiten; Unter uns; Sturm der Liebe; Rote Rosen; Verbotene Liebe; Marienhof 🚀; Bianca – Wege zum Glück; Verliebt in Berlin 🚀

### K1304_01 – Nenne eine Filmreihe mit mindestens drei Teilen.
Granice: Gilt für Kinofilme, die zu einer erkennbaren Reihe mit mindestens drei Filmen gehören; Einzelfilme, Serien und Fernsehstaffeln zählen nicht.
Odgovori: James Bond; Star Wars; Harry Potter; Der Herr der Ringe; Indiana Jones; Fast & Furious; Mission: Impossible; Matrix; Terminator; Zurück in die Zukunft; Stirb langsam; Rocky; Jurassic Park; Shrek; Toy Story; Pirates of the Caribbean; Die Tribute von Panem; Der Pate; Ice Age 🚀; Ghostbusters; Men in Black; Mad Max; Predator; Alien; Rambo; Transformers; Die nackte Kanone 🚀; Hangover; Madagascar; Kung Fu Panda; Scream; Saw; Halloween; Freitag der 13.

### K1304_02 – Nenne ein Monster oder einen Bösewicht aus einem Horrorfilm.
Granice: Gilt für Kreaturen oder Bösewichte, die in mindestens einem Horrorfilm auftreten; reale Verbrecher und Figuren, die nur in Büchern oder Comics vorkommen, zählen nicht.
Odgovori: Dracula; Frankenstein; Werwolf; Mumie; Zombie; Vampir; Freddy Krueger; Jason Voorhees; Michael Myers; Chucky; Pennywise; Leatherface; Ghostface; Hannibal Lecter; Pinhead 🚀; Sadako; Jigsaw; Graf Orlok; Pazuzu; Gremlins; Candyman; Xenomorph; Valak 🚀; Der Blob
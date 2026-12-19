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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\dopuna3\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D31204_01 – Nenne eine Marke oder einen Hersteller von Kleidung, die oder den man in Deutschland, Österreich, der Schweiz oder Liechtenstein kennt.
Granice: Zählt jede Bekleidungsmarke, die in mindestens einem dieser Länder verkauft wird, auch Sportmode, Wäsche und Socken; nicht gezählt werden Warenhäuser, Händler und reine Schuhmarken.
Odgovori: Adidas; Nike; Puma; Zara; H&M; Levi's; Tommy Hilfiger; Hugo Boss; Calvin Klein; Lacoste; Esprit; Mango; Marc O'Polo; Tom Tailor; Jack Wolfskin; Mammut; Triumph; s.Oliver; Ralph Lauren; Diesel; Benetton; Only; Vero Moda; Jack & Jones; Gerry Weber; Olymp; Cecil; Madeleine; Bogner; Schöffel; Vaude; Odlo; Falke; Schiesser; Trigema 🚀; Ortovox; Maloja; Akris; Wolford 🚀

### D31303_01 – Nenne eine Moderatorin oder einen Moderator, die oder der im Fernsehen in Deutschland, Österreich oder der Schweiz eine Show, ein Quiz, ein Magazin oder Nachrichten moderiert hat.
Granice: Zählt jede Person, die im Fernsehen einer dieser drei Länder eine Sendung moderiert hat, egal ob Show, Quiz, Magazin oder Nachrichten; reine Schauspieler, Musiker oder Autoren ohne Moderation zählen nicht.
Odgovori: Thomas Gottschalk; Günther Jauch; Stefan Raab; Kai Pflaume; Johannes B. Kerner; Barbara Schöneberger; Jörg Pilawa; Joko Winterscheidt; Klaas Heufer-Umlauf; Harald Schmidt; Hans-Joachim Kulenkampff; Carmen Nebel; Dieter Thomas Heck; Florian Silbereisen; Oliver Pocher; Arabella Kiesbauer; Armin Assinger; Hugo Portisch; Mona Vetsch; Kurt Aeschbacher; Röbi Koller; Peter Alexander 🚀; Kurt Felix 🚀

### D31306_01 – Nenne eine Fernsehserie, die auf einem Roman oder Comic beruht und im deutschsprachigen Raum zu sehen war.
Granice: Zählt jede Serie mit einer Roman- oder Comicvorlage, unabhängig von Herkunftsland und Sprache; Filme, Hörspiele und Serien ohne literarische Vorlage zählen nicht.
Odgovori: Babylon Berlin; Das Boot; Der Schwarm 🚀; Sherlock; Game of Thrones; Harry Potter; Pippi Langstrumpf; Heidi; Die Biene Maja; The Witcher; Outlander; Tim und Struppi; Vicky, die Wikingerin 🚀

### D31405_01 – Nenne einen bekannten Opernsänger oder eine bekannte Opernsängerin, die im DACH-Raum bekannt ist.
Granice: Gilt jede Sängerin und jeder Sänger, die oder der an großen Opernhäusern gesungen hat und aus jeder Epoche stammen kann; Chor-, Operetten- und Popsänger zählen nicht.
Odgovori: Maria Callas; Luciano Pavarotti; Plácido Domingo; Enrico Caruso; Anna Netrebko; Jonas Kaufmann; Fritz Wunderlich; Dietrich Fischer-Dieskau; Elisabeth Schwarzkopf; Cecilia Bartoli; Diana Damrau; Rolando Villazón; Juan Diego Flórez; Angela Gheorghiu; Renée Fleming; Montserrat Caballé; Jessye Norman; Kiri Te Kanawa; Jussi Björling; Lucia Popp; Hildegard Behrens; Edita Gruberová; Elīna Garanča; Hans Hotter; Peter Schreier; Christian Gerhaher; Anja Harteros; Hermann Prey; Piotr Beczała; Bryn Terfel; Rudolf Schock; Thomas Hampson; Nicolai Gedda; Leo Slezak 🚀; Richard Tauber 🚀; Ernst Haefliger

### D31406_01 – Nenne ein Studioalbum aller Zeiten, das weltweit bekannt ist und auch im deutschsprachigen Raum fast jeder kennt.
Granice: Gilt nur für Studioalben (kein Best-of, keine Live-Aufnahme, keine Single); der Albumtitel ist die Antwort, nicht der Künstlername.
Odgovori: Thriller; Abbey Road; The Dark Side of the Moon; Back in Black; Bad; Rumours; Led Zeppelin IV 🚀; Sgt. Pepper's Lonely Hearts Club Band; The Wall; Nevermind; Hotel California; Purple Rain; Let It Be; Off the Wall; Born to Run; Kind of Blue; Revolver; The Joshua Tree; Like a Prayer; Appetite for Destruction; Back to Black; The Beatles; Achtung Baby; OK Computer; Pet Sounds; The Velvet Underground & Nico 🚀; Exile on Main St.

### D31501_02 – Nenne einen Wissenschaftler oder Erfinder, über den im Unterricht gesprochen wird.
Granice: Reale Personen aller Nationalitäten, die im Schulunterricht erwähnt werden; keine fiktiven Figuren.
Odgovori: Albert Einstein; Isaac Newton; Galileo Galilei; Marie Curie; Charles Darwin; Gregor Mendel; Johannes Kepler; Nikolaus Kopernikus; Thomas Edison; Alexander Graham Bell; Johannes Gutenberg; Konrad Zuse 🚀; Wilhelm Conrad Röntgen; Otto Hahn; Max Planck; Werner Heisenberg; Lise Meitner; Ludwig Boltzmann; Alessandro Volta; Michael Faraday; Benjamin Franklin; Louis Pasteur; Robert Koch; Ada Lovelace; Nikola Tesla; Heinrich Hertz; Carl Friedrich Gauß; Leonhard Euler; Archimedes; Antoine Lavoisier; Dmitri Mendelejew; Ignaz Semmelweis 🚀; Rudolf Diesel; Karl Benz; Nikolaus Otto; Wernher von Braun

### D31502_01 – Nenne eine Marke für Schulranzen oder Rucksäcke, die im DACH-Raum verkauft wird.
Granice: Gilt sind echte Markennamen von Schulranzen, Schultaschen oder Rucksäcken; keine einzelnen Modelle, keine Händler und keine Marken, die nur außerhalb des DACH-Raums verkauft werden.
Sumnjivo: preklapanje 0.37
Odgovori: Scout; Nike; Adidas; Puma; McNeill; Ergobag; Step by Step; Herlitz; Eastpak; Kipling; Jack Wolfskin; The North Face; Coocazoo; Jako-O; Deuter; Vaude; Fjällräven 🚀; Tatonka 🚀; Jansport

### D31504_01 – Nenne ein Spielzeugfahrzeug, mit dem Kinder in Deutschland, Österreich, der Schweiz oder Liechtenstein früher gern gespielt haben.
Granice: Gilt für Spielzeugautos, -züge, -flugzeuge, -schiffe und Kinderfahrzeuge wie Dreirad, Laufrad oder Bobby-Car, aus welchem Material auch immer; nicht für echte Fahrzeuge, Videospiele oder Apps.
Odgovori: Märklin; Bobby-Car; Matchbox; Hot Wheels; Kettcar; Dreirad; Laufrad; Tretauto; Tretroller; Siku; Piko; Trix; Fleischmann; Schuco; Wiking; Corgi; Dinky Toys 🚀; Bing 🚀

### D31505_01 – Nenne einen herzhaften Snack, den Kinder in der Schulpause essen.
Granice: Nur salzige oder herzhafte Knabbereien und Gebäck zum Snacken; keine Süßigkeiten, keine belegten Brote, kein Obst und kein Gemüse.
Sumnjivo: preklapanje 0.36
Odgovori: Laugenbrezel; Chips; Popcorn; Salzstangen; Erdnüsse; Cracker; Reiswaffel; Pizzaecke; Laugencroissant; Kürbiskerne 🚀; Krabbenchips 🚀

### D31506_01 – Nenne eine Tätigkeit, mit der Kinder in den Sommerferien in Deutschland, Österreich, der Schweiz oder Liechtenstein typischerweise ihre Zeit verbracht haben.
Granice: Gemeint sind Tätigkeiten, die Kinder in den großen Ferien regelmäßig machen; Orte, Reiseziele und Ferienangebote von Organisationen zählen nicht.
Odgovori: Freibad; Eis essen; Radfahren; Fangen spielen; Baden im See; Verstecken spielen; Zelten; Ferienlager; Wasserschlacht; Drachen steigen lassen; Sandburgen bauen; Seifenblasen machen; Beeren pflücken; Rollschuh fahren; Murmeln spielen; Himmel und Hölle hüpfen 🚀; Gummitwist 🚀

### D31506_02 – Nenne eine Zeichentrickfigur aus einer Kindersendung, die im Fernsehen in Deutschland, Österreich, der Schweiz oder Liechtenstein gezeigt wurde.
Granice: Gemeint sind Figuren aus Zeichentrickserien oder -filmen für Kinder, die im deutschsprachigen Fernsehen liefen; Figuren aus reinen Kinofilmen, Puppenserien und Realfilmen zählen nicht.
Sumnjivo: preklapanje 0.46
Odgovori: Biene Maja; Donald Duck; Micky Maus; Tom und Jerry; Heidi; Wickie; Die Schlümpfe; Pikachu; Lucky Luke; Nils Holgersson; Sailor Moon; Die Gummibärenbande 🚀; Ulysses 31 🚀

### D31702_01 – Nenne eine Verkleidung oder Kostümfigur, die man im DACH-Raum zu Fasching, Fasnacht oder Karneval trägt.
Granice: Zählt jede typische Kostümfigur oder Verkleidung, die man im DACH-Raum zu Fasching, Fasnacht oder Karneval trägt; nicht gemeint sind Städte, Musikgruppen oder reine Accessoires wie Perücken oder Brillen.
Odgovori: Hexe; Clown; Prinzessin; Pirat; Superheld; Ritter; Teufel; Gespenst; Vampir; Harlekin; Cowboy; Schneewittchen; Einhorn; Zombie; Pierrot; Dirndl; Schornsteinfeger; Narr; Elfe; Biene; Tiroler; Bajazzo; Waggis 🚀; Hänsele 🚀

### D31703_01 – Nenne ein süßes Gebäck oder Naschwerk, das es in DACH speziell zu Ostern gibt.
Granice: Zählt sind süße Speisen, Gebäck und Süßigkeiten, die zu Ostern gehören; nicht gezählt werden gefärbte Eier, herzhafte Osterspeisen wie Osterschinken und Getränke wie Eierlikör.
Sumnjivo: malo odgovora (8)
Odgovori: Schokoladenhase; Schokoladenei; Osterlamm; Osterzopf; Osterkranz; Marzipanei; Osterfladen 🚀; Hefehase 🚀

### D31804_01 – Nenne einen Torhüter, der für Deutschland, Österreich oder die Schweiz mindestens ein Länderspiel im Tor bestritten hat.
Granice: Gezählt werden nur Torhüter mit mindestens einem Einsatz für Deutschland, Österreich oder die Schweiz; Feldspieler und Torhüter ohne Länderspiel zählen nicht.
Odgovori: Oliver Kahn; Manuel Neuer; Sepp Maier; Harald Schumacher; Jens Lehmann; Bodo Illgner; Yann Sommer; Robert Enke; Marc-André ter Stegen; Diego Benaglio; Timo Hildebrand; Friedl Koncilia 🚀; Alexander Manninger; Marco Pascolo; Pascal Zuberbühler; Jörg Stiel 🚀

### D31902_01 – Nenne eine Wintersportlerin oder einen Wintersportler, die oder der in einer Schnee- oder Eissportart bekannt ist.
Granice: Gezählt werden Athletinnen und Athleten aus Österreich, der Schweiz, Deutschland oder Liechtenstein, die in einer Schnee- oder Eissportart international erfolgreich waren oder sind; Sportarten allein zählen nicht.
Odgovori: Marcel Hirscher; Hermann Maier; Toni Sailer; Simon Ammann; Magdalena Neuner; Franz Klammer; Didier Cuche; Lara Gut-Behrami; Felix Neureuther; Maria Höfl-Riesch; Katharina Witt; Denise Biellmann; Claudia Pechstein; Georg Hackl; Natalie Geisenberger; Jens Weißflog; Sven Hannawald; Martin Schmitt; Stefan Kraft; Andreas Wellinger; Dario Cologna; Francesco Friedrich; Anna Gasser; Laura Dahlmeier; Karl Schranz; Andreas Goldberger; Anna Veith; Marlies Schild; Viktoria Rebensburg; Katja Seizinger; Beat Feuz; Dominique Gisin; Michelle Gisin; Carlo Janka; Tina Weirather; Stéphane Lambiel; Anni Friesinger-Postma; Gunda Niemann-Stirnemann; Severin Freund; Uschi Disl; Eric Frenzel; Evi Sachenbacher-Stehle; Marco Sturm; Sepp Bradl 🚀; Gunda Niemann 🚀; Mario Stecher; Johannes Rydzek; Sandra Kiriasis; Markus Schairer; Nicole Hosp; Mirjam Puchner

### D31903_01 – Nenne ein Kleidungsstück oder Accessoire, das man beim Sport trägt.
Granice: Gemeint sind Kleidung und Accessoires, die man für eine Sportart anzieht, z. B. Schuhe, Oberteile, Hosen, Kopfbedeckungen und Handschuhe. Keine Sportgeräte, keine Markennamen und keine Sportarten.
Odgovori: Turnschuhe; Laufschuhe; Fußballschuhe; Trikot; Sport-BH; Jogginghose; Trainingsanzug; Sportshorts; Leggings; Radhose; Socken; Stutzen; Kapuzenpullover; Sweatshirt; Regenjacke; Windjacke; Skianzug; Stirnband; Schweißband; Handschuhe; Mütze; Kappe; Badekappe; Badehose; Tennisrock; Fahrradhelm; Kompressionsstrümpfe 🚀; Judogürtel 🚀

### D31904_01 – Nenne Leichtathletik-Disziplinen, die man bei Wettkämpfen im Stadion, auf der Straße oder auf dem Platz kennt.
Granice: Nur olympische oder übliche Wettkampfdisziplinen der Leichtathletik (Lauf, Sprung, Wurf, Gehen, Mehrkampf, Staffel, Straßenlauf), keine Trainingsübungen und keine Freizeitsportarten.
Odgovori: 100 m; 200 m; 400 m; 800 m; 1500 m; 5000 m; 10.000 m; Marathon; Halbmarathon; 10-km-Straßenlauf; 110 m Hürden; 100 m Hürden; 400 m Hürden; 3000 m Hindernis; 4x100 m Staffel; 4x400 m Staffel; Hochsprung; Stabhochsprung; Weitsprung; Dreisprung; Kugelstoßen; Diskuswerfen; Speerwerfen; Hammerwerfen 🚀; Gehen 20 km 🚀; Zehnkampf; Siebenkampf; Crosslauf

### D31904_02 – Nenne Schwimmerinnen und Schwimmer, die im Leistungssport bei Olympischen Spielen, Weltmeisterschaften oder Europameisterschaften angetreten sind.
Granice: Nur echte Wettkampfschwimmer/-innen, aktiv oder früher, mit internationalen Großereignissen; keine Triathleten, Schauspieler oder Rettungsschwimmer, die nicht im Wettkampf starteten.
Odgovori: Michael Phelps; Mark Spitz; Katie Ledecky; Ian Thorpe; Ryan Lochte 🚀; Caeleb Dressel; Federica Pellegrini; Sarah Sjöström; Léon Marchand; Franziska van Almsick; Britta Steffen; Michael Groß; Paul Biedermann; Kristin Otto; Kornelia Ender; Johnny Weissmuller 🚀; Florian Wellbrock; Marco Koch; Dinko Jukić; Felix Auböck; Dominik Meichtry; Jérémy Desplanches

### D31905_01 – Nenne einen Basketballspieler, den man in Deutschland, Österreich und der Schweiz kennt.
Granice: Gemeint sind echte Basketballspieler aus beliebiger Liga und Nationalität; Vereine, Trainer und Funktionäre zählen nicht.
Odgovori: Michael Jordan; LeBron James; Kobe Bryant; Stephen Curry; Dirk Nowitzki; Magic Johnson; Larry Bird; Shaquille O'Neal; Kevin Durant; Giannis Antetokounmpo; Luka Dončić; Dennis Rodman; Dennis Schröder; Dražen Petrović; Detlef Schrempf; Franz Wagner; Moritz Wagner; Daniel Theis; Jakob Pöltl; Nikola Jokić; Kawhi Leonard; Tim Duncan; Hakeem Olajuwon; Kareem Abdul-Jabbar; Wilt Chamberlain; Bill Russell; Scottie Pippen; Yao Ming; Tony Parker; Pau Gasol; Manu Ginóbili; Thabo Sefolosha; Clint Capela; Boban Marjanović; Spud Webb 🚀; Muggsy Bogues 🚀

### D31906_01 – Nenne einen Rennstall oder Automobil- bzw. Motorradhersteller aus Deutschland, Österreich oder der Schweiz, der im Motorsport aktiv ist oder war.
Granice: Zählt sind Werke und Teams im Renn- oder Rallyesport (Formel 1, Langstrecke, Tourenwagen, Motorrad-WM usw.) mit Sitz in DE, AT oder CH; reine Tuning-Firmen ohne eigenes Renngeschäft und Zulieferer ohne Rennteam zählen nicht.
Sumnjivo: preklapanje 0.31
Odgovori: Porsche; Mercedes-AMG; Audi; BMW; Red Bull Racing; KTM; Sauber; Opel; Abt Sportsline; Joest Racing; Rotax 🚀; Zakspeed 🚀; Schnitzer Motorsport
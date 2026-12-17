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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1305_01 – Name ein Model oder eine Stil-Ikone aus Deutschland, Österreich, der Schweiz oder Liechtenstein, die international bekannt ist.
Granice: Zählt nur, wenn die Person vor allem als Model oder Stil-Ikone bekannt ist; Schauspielerinnen und Moderatorinnen zählen nicht.
Sumnjivo: malo odgovora (7)
Odgovori: Heidi Klum; Claudia Schiffer; Karl Lagerfeld 🚀; Toni Garrn; Nadja Auermann 🚀; Franziska Knuppe; Lena Gercke

### K1305_02 – Name einen Song, der durch einen Kinofilm weltweit bekannt wurde.
Granice: Zählt: Titelsong oder Hit aus dem Soundtrack eines Kinofilms. Serien, Musicals auf der Bühne und Lieder, die schon vor dem Film Hits waren, zählen nicht.
Odgovori: My Heart Will Go On; Let It Go; Hakuna Matata; Stayin' Alive; Eye of the Tiger; Moon River; The Sound of Silence; Ghostbusters; Born to Be Wild 🚀; Harry-Lime-Theme 🚀

### K1306_01 – Name eine Kinder- oder Zeichentrickserie aus deiner Kindheit, die im deutschsprachigen Raum im Fernsehen lief.
Granice: Nur Serien für Kinder (Zeichentrick, Puppen- oder Realserie) aus beliebiger Zeit und beliebigem Land, Hauptsache im DACH-Fernsehen gelaufen. Keine Kinofilme, keine Hörspiele, keine Serien für Erwachsene.
Sumnjivo: preklapanje 0.46
Odgovori: Biene Maja; Löwenzahn; Sesamstraße; Die Sendung mit der Maus; Heidi; Pumuckl; Wickie und die starken Männer; Die Schlümpfe; Benjamin Blümchen; Pippi Langstrumpf; Pingu 🚀; Sandmännchen 🚀; Die Rappelkiste

### K1306_02 – Name eine internationale Streaming-Serie der letzten 15 Jahre, die im deutschsprachigen Raum viele Menschen schauen.
Granice: Nur fremdsprachige oder englischsprachige Serien (keine deutschen oder österreichischen oder schweizerischen Produktionen), erschienen seit etwa 2010, die auf einer Streamingplattform laufen. Keine Filme, keine Serien aus der Zeit davor.
Odgovori: Stranger Things; Squid Game; Bridgerton; The Witcher; Money Heist; The Crown; Peaky Blinders; Wednesday; The Mandalorian; Succession; The Last of Us; Narcos; Ozark; Lupin 🚀; Ted Lasso 🚀

### K1401_01 – Nenne eine internationale Rockband, die nicht aus dem deutschsprachigen Raum stammt und im DACH-Raum bekannt ist.
Granice: Zählt sind Rockbands aus beliebigen Ländern außerhalb von AT, CH, DE und LI, die überwiegend in Englisch oder einer anderen Fremdsprache singen. Keine Solokünstler, keine deutschsprachigen Bands.
Odgovori: The Rolling Stones; Queen; AC/DC; Led Zeppelin; Pink Floyd; The Beatles; Guns N' Roses; Metallica; Nirvana; U2; Deep Purple; Black Sabbath; Aerosmith; Eagles; Bon Jovi; Kiss; The Who; Dire Straits; The Doors; Iron Maiden; Red Hot Chili Peppers; Foo Fighters; Green Day; Linkin Park; Oasis; Radiohead; Coldplay; Van Halen; Queen of the Stone Age; Pearl Jam; Muse; Arctic Monkeys; Imagine Dragons; Status Quo; Creedence Clearwater Revival; Ramones; Motörhead; Sex Pistols; The Clash; Mötley Crüe; Journey; The Killers; Genesis; Cream; The Cure; Europe 🚀; Sigur Rós 🚀; Scorpions; Rush; Nickelback; Rage Against the Machine; Slipknot; System of a Down; Tool; Jethro Tull; Kings of Leon; Blink-182; The Offspring

### K1401_02 – Nenne eine Frau, die als Solokünstlerin singt und im DACH-Raum bekannt ist.
Granice: Zählt sind Frauen, die als Solosängerin auftreten, aus beliebigem Land. Keine Bands, keine Männer, keine Bandsängerinnen als Gruppe.
Odgovori: Madonna; Whitney Houston; Céline Dion; Beyoncé; Shakira; Rihanna; Lady Gaga; Adele; Taylor Swift; Britney Spears; Tina Turner; Nena; Helene Fischer; Mariah Carey; Kylie Minogue; Amy Winehouse; Dua Lipa; Billie Eilish; Ariana Grande; Katy Perry; Jennifer Lopez; Christina Aguilera; Pink; Anastacia; Aretha Franklin; Dolly Parton; Cher; Diana Ross; Sarah Connor; Lena Meyer-Landrut; Alicia Keys; Alanis Morissette; Norah Jones; Lana Del Rey; Sia; Björk 🚀; Kate Bush; Janis Joplin; Ella Fitzgerald; Shania Twain; Tracy Chapman; Nelly Furtado; Lorde 🚀; Billie Holiday

### K1402_01 – Nenne ein Schlaginstrument, das in Orchestern oder Bands im DACH-Raum gespielt wird.
Granice: Instrumente, die man schlägt, schüttelt oder reibt, auch einzelne Trommeln und Becken eines Schlagzeugs; keine Saiten- oder Blasinstrumente.
Odgovori: Schlagzeug; Pauke; Triangel; Becken; Xylophon; Glockenspiel; Vibraphon; Marimba; Tamburin; Kastagnetten; Maracas; Bongo; Conga; Cajón; Gong; Snare; Bassdrum; Hi-Hat; Tom-Tom; Djembe; Woodblock; Guiro; Hang 🚀; Karfreitagsratsche 🚀

### K1403_01 – Nenne einen Tanz, der in Deutschland, Österreich, der Schweiz oder Liechtenstein bekannt ist.
Granice: Gemeint sind Tanzstile und Tanzarten (Gesellschafts-, Volks-, Club- oder Bühnentanz). Nicht gezählt werden einzelne Schritte, Choreografien, Tanzkurse oder Tanzsportarten.
Odgovori: Walzer; Polka; Tango; Foxtrott; Ballett; Hip-Hop; Rumba; Samba; Cha-Cha-Cha; Salsa; Discofox; Rock'n'Roll; Twist; Charleston; Breakdance; Jive; Mambo; Paso Doble; Line Dance; Schuhplattler; Ländler; Boarischer 🚀; Zwiefacher 🚀; Quickstep; Jazzdance; Stepptanz

### K1404_01 – Nenne eine Artistik- oder Straßenkunst-Darbietung, die man im DACH-Raum auf der Bühne, im Zirkus oder auf der Straße sehen kann.
Granice: Gemeint sind Darbietungen und Künstlertypen (z. B. Jongleur, Clown), keine Veranstaltungen, Festivals oder Orte.
Odgovori: Jongleur; Clown; Feuerspucker; Akrobat; Zauberer; Pantomime; Seiltänzer; Trapezartist; Stelzenläufer; Bauchredner; Marionettenspieler; Einradfahrer; Kontorsionist; Kunstradfahrer; Schwertschlucker 🚀; Lebende Statue 🚀; Fakir; Diabolo-Spieler

### K1405_01 – Nenne eine berühmte Oper.
Granice: Titel einer Oper (gesungenes Bühnenwerk mit Orchester), egal welcher Komponist und welche Sprache; Titel in Originalsprache oder deutscher Übersetzung zählen; Operetten, Musicals und Liederabende zählen nicht.
Odgovori: Die Zauberflöte; Don Giovanni; Die Hochzeit des Figaro; Così fan tutte; Die Entführung aus dem Serail; Fidelio; Der Freischütz; Der Barbier von Sevilla; Carmen; La Traviata; Aida; Rigoletto; Il trovatore; Nabucco; Otello; La Bohème; Tosca; Madama Butterfly; Turandot; Der Rosenkavalier; Salome 🚀; Tristan und Isolde; Tannhäuser; Lohengrin; Parsifal; Die Walküre; Der fliegende Holländer; Die Meistersinger von Nürnberg; Hänsel und Gretel; Wozzeck 🚀; Eugen Onegin; Der Bajazzo; Cavalleria rusticana; Norma; Lucia di Lammermoor; Orfeo ed Euridice; Falstaff; Boris Godunow; Porgy and Bess; Rusalka; Peter Grimes; Dido und Aeneas

### K1406_01 – Nenne einen Musiker oder eine Musikerin, der bzw. die im Alter von 20 bis 39 Jahren gestorben ist und im deutschsprachigen Raum bekannt ist.
Granice: Zählt ist das Alter beim Tod; Musiker aller Genres sind erlaubt, aber nur, wenn sie im DACH-Raum bekannt sind.
Odgovori: Wolfgang Amadeus Mozart; Franz Schubert; Janis Joplin; Jimi Hendrix; Jim Morrison; Kurt Cobain; Amy Winehouse; Tupac Shakur; Notorious B.I.G.; Buddy Holly; Sid Vicious; Jeff Buckley; Brian Jones; Ian Curtis; Avicii; Felix Mendelssohn Bartholdy 🚀; Bix Beiderbecke 🚀; Hank Williams; Mac Miller

### K1501_01 – Nenne einen berühmten Maler, der im Kunstunterricht behandelt wird.
Granice: Maler aller Epochen und Nationalitäten; keine Bildhauer oder Architekten.
Odgovori: Leonardo da Vinci; Rembrandt; Vincent van Gogh; Pablo Picasso; Claude Monet; Gustav Klimt; Salvador Dalí; Frida Kahlo; Edvard Munch; Johannes Vermeer; Albrecht Dürer; Caspar David Friedrich; Sandro Botticelli; Raffael; Michelangelo; Andy Warhol; Wassily Kandinsky; Paul Klee; Henri Matisse; Edgar Degas; Pierre-Auguste Renoir; Paul Cézanne; Hieronymus Bosch; Pieter Bruegel der Ältere; Caravaggio; Francisco de Goya; El Greco; Piet Mondrian; Marc Chagall; Egon Schiele; Ferdinand Hodler; Franz Marc; Ernst Ludwig Kirchner; Hans Holbein der Jüngere; Lucas Cranach der Ältere; Édouard Manet; Henri de Toulouse-Lautrec; Georges Seurat; Paul Gauguin; Jackson Pollock; Keith Haring; Joan Miró; Hokusai; Giotto di Bondone; Gerhard Richter; Carl Spitzweg; Giuseppe Arcimboldo 🚀; Hilma af Klint 🚀; Amedeo Modigliani; Edward Hopper; Georgia O'Keeffe

### K1502_01 – Nenne ein Material oder Werkzeug, das im Kunstunterricht in der Schule zum Malen, Basteln oder Formen verwendet wird.
Granice: Material oder Werkzeug zum Malen, Basteln oder Formen im Schulunterricht; keine Stifte aus dem Federmäppchen, keine fertigen Kunstwerke und keine Techniken.
Odgovori: Pinsel; Wasserfarben; Deckfarben; Acrylfarben; Malkasten; Tonpapier; Zeichenblock; Kreide; Knete; Ton; Papiermaché; Kleister; Schwamm; Leinwand; Gips; Spachtel; Staffelei; Schnitzmesser 🚀; Zeichenkohle 🚀; Fixativ

### K1502_02 – Nenne einen Gegenstand, den Kinder außer Schreibwaren täglich in ihrer Schultasche mit in die Schule nehmen.
Granice: Alltagsgegenstände, die Kinder zusätzlich zu Schreibwaren in die Schule mitbringen; keine Stifte, Hefte, Blöcke oder Mäppchen.
Odgovori: Trinkflasche; Brotdose; Jausenbrot; Apfel; Turnbeutel; Turnschuhe; Hausschuhe; Handy; Schlüssel; Geldbörse; Taschentücher; Kopfhörer; Regenschirm; Regenjacke; Mütze; Pflaster 🚀; Kuscheltier 🚀

### K1503_01 – Name eine Spielkonsole, mit der Kinder früher zu Hause gespielt haben.
Granice: Heim- oder Handkonsolen aus beliebiger Zeit zählen; keine PCs, Handys oder einzelnen Spieletitel.
Odgovori: PlayStation; Nintendo 64; Super Nintendo; Game Boy; Nintendo Entertainment System; Sega Mega Drive; Sega Master System; Game Gear; Sega Saturn; Dreamcast; PlayStation 2; PlayStation 3; Xbox; Xbox 360; Nintendo GameCube; Nintendo Wii; Game Boy Advance; Nintendo DS; Nintendo Switch; Atari 2600; Virtual Boy 🚀; Atari Lynx 🚀

### K1503_02 – Name ein Brettspiel, das viele Familien im DACH-Raum kennen.
Granice: Spiele mit Spielbrett oder Spielplan zählen; keine Kartenspiele, Videospiele oder reinen Würfelspiele.
Odgovori: Monopoly; Mensch ärgere dich nicht; Die Siedler von Catan; Schach; Mühle; Dame; Risiko; Scrabble; Carcassonne; Das verrückte Labyrinth; Stratego; Scotland Yard; Elfenland; Backgammon; Malefiz 🚀; Go 🚀

### K1504_01 – Nenne eine Puppe, Actionfigur oder Spielfigur, mit der Kinder in Deutschland, Österreich, der Schweiz oder Liechtenstein früher gespielt haben.
Granice: Gilt für Puppen, Actionfiguren und Figuren aus Spielzeugreihen, egal ob echt oder erfunden; Figuren aus Büchern, Filmen oder Serien zählen nur, wenn es sie auch als Spielzeug gab.
Odgovori: Barbie; Ken; Playmobil-Figur; Lego-Minifigur; Pikachu; Pippi Langstrumpf; Kasperle; Transformers; He-Man; Teenage Mutant Ninja Turtles; Schleich-Figur; Jim Knopf; Action Man; Käthe-Kruse-Puppe 🚀; Pumuckl 🚀

### K1505_01 – Nenne ein Obst oder Gemüse, das Kinder oft als Snack in der Brotdose dabeihaben.
Granice: Gemeint ist ganzes oder geschnittenes Obst bzw. Gemüse zum direkten Essen (roh oder geschält); keine Brotbeläge, Säfte, Gerichte oder verarbeiteten Produkte wie Müsliriegel.
Sumnjivo: preklapanje 0.32
Odgovori: Apfel; Banane; Weintraube; Karotte; Gurke; Paprika; Cherrytomate; Birne; Mandarine; Orange; Kiwi; Erdbeere; Heidelbeere; Himbeere; Pfirsich; Nektarine; Kirsche; Pflaume; Radieschen; Sellerie; Kohlrabi 🚀; Marille 🚀; Ananas; Mango; Wassermelone

### K1601_01 – Nenne eine Smartphone-Marke, die in Deutschland, Österreich oder der Schweiz verkauft wird oder wurde.
Granice: Nur Hersteller von Smartphones zählen (aktuell oder früher), keine einzelnen Modellnamen und keine reinen Netzbetreiber-Marken.
Odgovori: Apple; Samsung; Huawei; Xiaomi; Google; Sony; Nokia; Motorola; LG; HTC; OnePlus; Honor; Oppo; Fairphone; BlackBerry; Gigaset 🚀; Emporia 🚀; Asus; Realme; Nothing; Wiko; Doro

### K1601_02 – Nenne eine App für Mobile Payment oder Mobile Banking, die bei Banken oder Zahlungsdiensten in Deutschland, Österreich oder der Schweiz genutzt wird.
Granice: Nur Apps zum Bezahlen oder für das Banking am Smartphone (von Banken oder Zahlungsdiensten), keine reinen Kreditkarten ohne eigene App und keine Bankennamen allein.
Sumnjivo: preklapanje 0.33
Odgovori: PayPal; TWINT; Apple Pay; Google Pay; Samsung Pay; Sparkasse-App; Klarna; N26; Revolut; ING-App; PostFinance App; Bank Austria App; George; Commerzbanking; Deutsche Bank App; DKB-App; Wise; comdirect-App; VR Banking App; Payback Pay 🚀; Lidl Pay 🚀
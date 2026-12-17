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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_09.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2301_01 – Nenne einen Außenminister von Deutschland, Österreich oder der Schweiz aus dem 20. Jahrhundert.
Granice: Zählt, wer bis 31.12.2000 das Außenministerium leitete (in der Schweiz: Vorsteher des Außendepartements). Liechtenstein und Politiker, die nur Regierungschef oder Staatsoberhaupt waren, zählen nicht.
Odgovori: Gustav Stresemann; Walther Rathenau; Joachim von Ribbentrop; Konstantin von Neurath; Heinrich von Brentano; Gerhard Schröder (CDU) 🚀; Willy Brandt; Walter Scheel; Hans-Dietrich Genscher; Klaus Kinkel; Joschka Fischer; Karl Gruber; Bruno Kreisky; Kurt Waldheim 🚀; Rudolf Kirchschläger; Alois Mock; Giuseppe Motta; Marcel Pilet-Golaz; Max Petitpierre; Pierre Graber; Pierre Aubert

### K2302_01 – Name einen Krieg oder eine Schlacht, die auf dem Gebiet von AT, CH, DE oder LI stattfand oder die Region stark betraf.
Granice: Benannter Krieg oder benannte Schlacht mit Ort oder Wirkung in AT, CH, DE oder LI; keine einzelnen Gefechte, keine Kriege, die die Region nicht berührten.
Odgovori: Dreißigjähriger Krieg; Erster Weltkrieg; Zweiter Weltkrieg; Bauernkrieg; Napoleonische Kriege; Varusschlacht; Schlacht bei Morgarten; Schlacht bei Sempach; Schlacht bei Murten; Schlacht am Lechfeld; Völkerschlacht bei Leipzig; Schlacht bei Lützen; Schlacht bei Breitenfeld; Schlacht um Berlin; Schwabenkrieg; Burgunderkriege; Appenzellerkriege; Sonderbundskrieg; Schlacht bei Wagram; Schlacht bei Aspern; Schlacht bei Dürnkrut 🚀; Schlacht bei Calven 🚀; Kappelerkriege; Villmergerkriege; Schmalkaldischer Krieg; Siebenjähriger Krieg; Österreichischer Erbfolgekrieg; Schlacht bei Näfels

### K2303_01 – Nenne einen Beruf, der typischerweise bei einem Bundesland, Kanton, einer Stadt oder Gemeinde angestellt oder verbeamtet ist.
Granice: Gemeint ist die Berufsbezeichnung (keine Behörde, kein Amt). Nicht zählen: Berufe beim Bund (z. B. Bundeswehr, Zoll) und Jobs in der Privatwirtschaft.
Odgovori: Lehrer/in; Polizist/in; Feuerwehrmann/-frau; Erzieher/in; Richter/in; Professor/in; Verwaltungsangestellte/r; Staatsanwalt/-anwältin; Gerichtsvollzieher/in; Standesbeamter/-beamtin; Müllwerker/in; Förster/in; Bibliothekar/in; Schulleiter/in; Stadtgärtner/in; Sozialarbeiter/in im Jugendamt; Schulhausmeister/in; Amtsarzt/Amtsärztin; Gemeindeschreiber/in 🚀; Amtstierarzt/Amtstierärztin 🚀

### K2304_01 – Nenne einen Heiligen oder religiösen Reformer, der im heutigen DACH-Raum gewirkt hat.
Granice: Gilt für Heilige, Selige, Reformatoren, Missionare und Ordensgründer, deren Wirkungsort in AT, CH, DE oder LI liegt; nicht als Herrscher oder Politiker bekannt, keine Päpste, keine Figuren, die nur in Italien, Frankreich oder Böhmen gewirkt haben.
Odgovori: Martin Luther; Bruder Klaus; Ulrich Zwingli; Johannes Calvin; Bonifatius; Hildegard von Bingen; Thomas Müntzer; Albertus Magnus; Meister Eckhart; Gallus; Kilian; Wolfgang; Ulrich von Augsburg; Florian; Ansgar; Liudger; Columban; Notker Balbulus; Otmar; Pirmin; Rupert; Virgil; Severin; Koloman; Meinrad 🚀; Fridolin 🚀; Nikolaus von Kues; Petrus Canisius; Klemens Hofbauer; Konrad von Parzham; Benno von Meißen; Johannes Eck

### K2305_01 – Name eine Gottheit aus einer antiken Mythologie (griechisch, römisch, germanisch, ägyptisch, mesopotamisch oder einer anderen alten Kultur).
Granice: Nur Götter und Göttinnen antiker Kulturen; keine Heroen, Halbgötter, Fabelwesen oder christlichen Heiligen.
Odgovori: Zeus; Hera; Poseidon; Athene; Apollon; Artemis; Ares; Aphrodite; Hermes; Hades; Demeter; Dionysos; Hephaistos; Hestia; Persephone; Eros; Pan; Nike; Helios; Selene; Gaia; Hypnos; Kronos; Rhea; Jupiter; Juno; Neptun; Minerva; Mars; Venus; Merkur; Pluto; Ceres; Vesta; Diana; Bacchus; Vulcanus; Janus 🚀; Saturn; Fortuna; Flora; Odin; Thor; Freya; Frigg; Loki; Baldur; Tyr; Heimdall; Freyr; Njörd; Idun; Hel; Bragi; Skadi; Ra; Isis; Osiris; Horus; Anubis; Seth; Hathor; Bastet 🚀; Ptah; Amun; Thot; Sobek; Nut; Geb; Maat; Inanna; Baal; Marduk; Tanit; Kybele; Enki; Ea

### K2305_02 – Name einen Gegenstand, der bei einer archäologischen Ausgrabung in Österreich, der Schweiz, Deutschland oder Liechtenstein gefunden wurde.
Granice: Bewegliche Objekte wie Keramik, Münzen, Werkzeuge oder Schmuck, die bei Grabungen im DACH-Raum geborgen wurden; keine Bauwerke, keine menschlichen oder tierischen Knochen, keine Funde aus dem Ausland.
Odgovori: Keramikscherbe; Münze; Urne; Fibel; Steinbeil; Feuersteinklinge; Glasperle; Bronzeschwert; Öllampe; Dachziegel; Mühlstein; Knochennadel; Venus von Willendorf; Keltenfürst von Glauberg; Knochenflöte 🚀; Regenbogenschüsselchen 🚀

### K2306_01 – Name ein Spielzeug, Gesellschaftsspiel oder eine Modeerscheinung für Kinder, die seit 1960 in Deutschland, Österreich, der Schweiz oder Liechtenstein beliebt war.
Granice: Nur Dinge für Kinder oder Jugendliche, die im DACH-Raum verbreitet waren; keine Computerspiele, keine Erwachsenen-Hobbys, keine Lebensmittel.
Odgovori: Lego; Playmobil; Barbie; Monopoly; Mensch ärgere dich nicht; Memory; Rubik's Cube; Pokémon-Sammelkarten; Tamagotchi; Steiff-Teddybär; Fischertechnik; Schleich-Figuren; Ü-Ei-Figuren; Panini-Sticker; Hula-Hoop; Gummitwist 🚀; Yo-Yo; Fidget Spinner; Transformers; Nintendo Game Boy; Märklin-Eisenbahn; Furby 🚀; Matchbox-Autos; Hot Wheels; Brio-Holzeisenbahn; Polly Pocket; Sylvanian Families

### K2401_01 – Name Philosophen oder Denker, deren Werke im DACH-Raum gelesen oder gelehrt werden.
Granice: Philosophen und Essayisten aller Epochen, deren Werk im DACH-Raum bekannt ist; keine Schulen, Begriffe oder einzelnen Werke.
Odgovori: Immanuel Kant; Friedrich Nietzsche; Karl Marx; Georg Wilhelm Friedrich Hegel; Arthur Schopenhauer; Martin Heidegger; Ludwig Wittgenstein; Hannah Arendt; Jürgen Habermas; Max Weber; Friedrich Engels; Richard David Precht; Theodor W. Adorno; Walter Benjamin; Gottfried Wilhelm Leibniz; Johann Gottlieb Fichte; Karl Popper; Peter Sloterdijk; Byung-Chul Han; Gotthold Ephraim Lessing; Robert Musil; Rudolf Steiner; Friedrich Schiller 🚀; Paul Feyerabend 🚀; Edmund Husserl; Friedrich Wilhelm Joseph Schelling; Max Horkheimer; Ernst Bloch; Hans-Georg Gadamer; Moses Mendelssohn; Ludwig Feuerbach; Georg Simmel; Ernst Cassirer

### K2401_02 – Name Lyriker, deren Gedichte im DACH-Raum gelesen werden.
Granice: Dichter aller Länder und Epochen, die vor allem für Gedichte bekannt sind; keine einzelnen Gedichte, Songtexte oder Liedermacher.
Odgovori: Johann Wolfgang von Goethe; Friedrich Schiller; Heinrich Heine; Rainer Maria Rilke; William Shakespeare; Homer; Dante Alighieri; Friedrich Hölderlin; Paul Celan; Bertolt Brecht; Joseph von Eichendorff; Erich Kästner; Ovid; Vergil; Arthur Rimbaud; Pablo Neruda; Federico García Lorca; Alexander Puschkin; Georg Trakl; Horaz; Charles Baudelaire; Fernando Pessoa; Walt Whitman; Emily Dickinson; Rumi; Li Bai; Sappho; Wisława Szymborska; John Keats; Lord Byron; T. S. Eliot; Francesco Petrarca; Ingeborg Bachmann; Annette von Droste-Hülshoff; Eduard Mörike; Theodor Storm; Christian Morgenstern 🚀; Joachim Ringelnatz 🚀; Else Lasker-Schüler; Mascha Kaleko; William Butler Yeats; Catull

### K2402_01 – Name eine Hand- oder Körpergeste aus dem Alltag, die im deutschsprachigen Raum von DACH eine klare Bedeutung hat.
Granice: Hand- oder Körperbewegungen, die ohne Worte verstanden werden; keine Gebärdensprachen, keine Zahlen auf den Fingern, keine Bewegungen ohne feste Bedeutung.
Odgovori: Kopfnicken; Kopfschütteln; Daumen hoch; Daumen runter; Schulterzucken; Winken; Klatschen; Zeigefinger auf die Lippen; Mittelfinger zeigen; Augenrollen; Abwinken; Daumen drücken; Hand aufs Herz legen; Hand hinters Ohr halten; Luftkuss; Hände vors Gesicht schlagen; Auf die Uhr tippen; OK-Zeichen; Vogel zeigen 🚀; Geld reiben 🚀

### K2402_02 – Name eine regionale Mundart oder eine Minderheitensprache aus DACH (AT, CH, DE oder LI).
Granice: Lokale Mundarten oder traditionelle Minderheitensprachen; keine Standardsprachen wie Hochdeutsch, keine Fremdsprachen, die nur durch Zuwanderung gesprochen werden.
Odgovori: Schweizerdeutsch; Bairisch; Schwäbisch; Plattdeutsch; Alemannisch; Wienerisch; Kölsch; Sächsisch; Berndeutsch; Zürichdeutsch; Tirolerisch; Vorarlbergerisch; Hessisch; Pfälzisch; Berlinerisch; Rätoromanisch; Sorbisch; Friesisch; Dänisch; Slowenisch; Ungarisch; Burgenlandkroatisch 🚀; Jenisch 🚀; Appenzellisch; Walserdeutsch; Surselvisch

### K2403_01 – Name den Titel eines Buches, das verfilmt wurde (Buchtitel, nicht Filmtitel); die Verfilmung muss im DACH-Raum bekannt sein, Serien und Hörspiele zählen nicht.
Granice: 
Odgovori: Das Parfum; Heidi; Die unendliche Geschichte; Im Westen nichts Neues; Die Blechtrommel; Der Vorleser; Emil und die Detektive; Das Boot; Momo; Das Sams; Tschick; Der Medicus; Rubinrot; Die Vermessung der Welt; Die Feuerzangenbowle 🚀; Die Wand 🚀

### K2403_02 – Name eine Art von Buch oder gedruckter Publikation (Gattung, z. B. Lexikon, nicht ein konkreter Titel); Hörbücher und E-Books zählen nicht.
Granice: 
Odgovori: Atlas; Kochbuch; Lexikon; Enzyklopädie; Comic; Roman; Kinderbuch; Zeitschrift; Zeitung; Reiseführer; Wörterbuch; Bilderbuch; Krimi; Sachbuch; Ratgeber; Lehrbuch; Handbuch; Bildband; Malbuch; Katalog; Taschenbuch; Gedichtband; Jahrbuch; Anthologie; Heftroman; Telefonbuch; Liederbuch; Fibel 🚀; Adressbuch 🚀

### K2404_01 – Nenne eine Taste oder ein Zeichen, das auf einer Tastatur im DACH-Raum vorkommt.
Granice: Gemeint sind Tasten, Buchstaben mit Umlauten und Zeichen auf einer deutschen oder österreichischen Tastatur; Tastenkombinationen und Programmfunktionen zählen nicht.
Odgovori: Ä; Ö; Ü; ß; Enter; Umschalt; Strg; Alt; AltGr; Tab; Esc; Leertaste; Rücktaste; Entf; Einfg 🚀; Pos1 🚀; Ende; Bild auf; Bild ab; Feststelltaste; Windows-Taste; Druck; Rollen; Pause; Fn; Kontextmenü; #; _; +

### K2405_01 – Nenne ein italienisches Gericht, das man in Österreich, der Schweiz und Deutschland fast überall auf der Speisekarte findet.
Granice: Nur Gerichte, keine Zutaten und keine Getränke; das Gericht muss in allen drei Ländern üblich sein.
Odgovori: Pizza; Pasta; Spaghetti; Lasagne; Tiramisu; Risotto; Gnocchi; Ravioli; Carbonara; Bolognese; Tortellini; Minestrone; Bruschetta; Gelato; Panna cotta; Cannelloni; Focaccia; Antipasti; Saltimbocca 🚀; Calzone 🚀

### K2406_01 – Nenne einen Glücksbringer oder Aberglauben, der im deutschsprachigen Raum verbreitet ist.
Granice: Zählt sind Gegenstände, Zeichen, Gesten oder Bräuche, die im Volksglauben Glück oder Unglück bringen sollen. Zählt nicht sind Redewendungen, Sprichwörter und religiöse Gebete.
Odgovori: Vierblättriges Kleeblatt; Hufeisen; Schornsteinfeger; Daumen drücken; Freitag, der 13.; Schwarze Katze; Zerbrochener Spiegel; Unter einer Leiter durchgehen; Auf Holz klopfen; Glücksschwein; Marienkäfer; Verschüttetes Salz; Glücksmünze; Eule als Unglückszeichen; Glasscherben 🚀; Bleigießen 🚀; Hasenpfote
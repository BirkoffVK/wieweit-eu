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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1603_02 – Nenne einen Videospiel-Titel, der in DACH bekannt ist.
Granice: Konkreter Spieltitel aus beliebiger Epoche; keine Spielfiguren, keine Konsolen und keine Firmennamen.
Odgovori: Minecraft; Fortnite; Tetris; Super Mario Bros.; The Legend of Zelda; Pokémon; Grand Theft Auto; Call of Duty; FIFA; Counter-Strike; World of Warcraft; The Witcher 3: Wild Hunt; Skyrim; Cyberpunk 2077; Die Siedler; Anno; Candy Crush Saga; Angry Birds; Pong; Space Invaders; Assassin's Creed; Die Sims; Tomb Raider; Civilization; Half-Life; Portal; Gothic; Doom; Moorhuhn 🚀; Lemmings 🚀

### K1604_01 – Nenne ein Computerprogramm, das viele Menschen im DACH-Raum schon einmal benutzt haben.
Granice: Gemeint sind Programme und Spiele für Computer oder Laptop; keine Betriebssysteme, keine Handy-Apps und keine Webseiten.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Microsoft Outlook; Paint; Editor; Rechner; Google Chrome; Mozilla Firefox; Microsoft Edge; Internet Explorer; Safari; Opera; Adobe Acrobat Reader; Adobe Photoshop; GIMP; VLC Media Player; Windows Media Player; WinRAR; 7-Zip; LibreOffice; Skype; Zoom; Microsoft Teams; Mozilla Thunderbird; FileZilla; Audacity; Minesuche 🚀; Solitär 🚀

### K1605_01 – Nenne eine Fernsehserie, die im DACH-Raum bekannt ist.
Granice: Gemeint sind Titel von Fernsehserien mit mehreren Folgen, keine Filme; Serien aus AT, CH, DE oder LI zählen, wenn sie im DACH-Raum gezeigt oder produziert wurden.
Sumnjivo: preklapanje 0.41
Odgovori: Tatort; Der Bergdoktor; Lindenstraße; Gute Zeiten, schlechte Zeiten; Die Rosenheim-Cops; SOKO Kitzbühel; SOKO Donau; Kommissar Rex; Sturm der Liebe; Der Landarzt; Die Schweizer; Der Bestatter 🚀; Lüthi und Blanc 🚀; Notruf Hafenkante; Großstadtrevier; Ein Fall für zwei; Wilsberg

### K1605_02 – Nenne einen Fernsehsender oder eine Fernsehanstalt aus dem DACH-Raum.
Granice: Gemeint sind Namen von Fernsehsendern oder öffentlich-rechtlichen bzw. privaten TV-Anstalten aus AT, CH, DE oder LI; kein Radio und keine Streaming-Plattform.
Odgovori: ARD; ZDF; ORF 1; ORF 2; SRF 1; SRF 2; RTL; Sat.1; ProSieben; VOX; RTL II; Kabel Eins; 3sat; arte; KiKA; Nitro; ServusTV; PULS 4; ATV; Tele Züri; Tele Bärn 🚀; 1FLTV 🚀; WDR; NDR; BR Fernsehen; SWR; MDR; HR; ZDFneo; Phoenix; RSI La 1; RTS Un

### K1606_01 – Nenne eine Betrugsmasche oder Cyberbedrohung, vor der in Deutschland, Österreich oder der Schweiz gewarnt wird.
Granice: Nur der Name einer Methode oder Art von Angriff (z. B. Phishing), keine einzelne Firma, kein Produkt und kein konkreter Fall.
Odgovori: Phishing; Enkeltrick; Trojaner; Virus; Spam; Ransomware; Fake-Shop; Malware; Schockanruf; Romance-Scam; Sextortion; DDoS-Angriff; Kryptobetrug; Abofalle; Lotteriebetrug; Computerwurm; Spyware; Keylogger; Vishing; Smishing; Botnetz; CEO-Fraud; SIM-Swapping; Man-in-the-Middle; Mahnbetrug 🚀; Ping-Anruf 🚀; Pharming

### K1701_01 – Nenne ein Weihnachtslied, das in DE, AT, CH oder LI in der Advents- oder Weihnachtszeit gesungen wird.
Granice: Nur der Liedtitel zählt; Lieder ohne Bezug zu Advent oder Weihnachten zählen nicht.
Odgovori: Stille Nacht; O Tannenbaum; Oh du fröhliche; Ihr Kinderlein kommet; Leise rieselt der Schnee; Alle Jahre wieder; Kling, Glöckchen, klingelingeling; Morgen kommt der Weihnachtsmann; Vom Himmel hoch, da komm ich her; Wir sagen euch an den lieben Advent; Macht hoch die Tür; Kommet, ihr Hirten; Es ist ein Ros entsprungen; Süßer die Glocken nie klingen 🚀; Schneeflöckchen, Weißröckchen 🚀; Jingle Bells; Lasst uns froh und munter sein; Es kommt ein Schiff geladen; Maria durch ein Dornwald ging

### K1702_01 – Nenne ein jährlich stattfindendes Dorffest- oder Gemeindefest-Spiel, einen Wettbewerb oder einen Stand, wie man sie in Dörfern in Deutschland, Österreich, der Schweiz oder Liechtenstein findet. Nur Spiele, Wettbewerbe und Buden, keine Fahrgeschäfte und keine Speisen.
Granice: 
Odgovori: Dosenwerfen; Entenangeln; Sackhüpfen; Tauziehen; Schießbude; Tombola; Glücksrad; Torwandschießen; Eierlaufen; Kinderschminken; Kuchenbuffet; Ringwerfen; Hufeisenwerfen; Fingerhakeln 🚀; Nagelbalken 🚀

### K1702_02 – Nenne ein benanntes Musik-, Volks- oder Straßenkulturfest, das jedes Jahr im DACH-Raum stattfindet. Keine einmaligen Veranstaltungen und keine Karnevals- oder Fasnachtsumzüge.
Granice: 
Sumnjivo: preklapanje 0.47
Odgovori: Donauinselfest; Salzburger Festspiele; Bayreuther Festspiele; Montreux Jazz Festival; Wacken Open Air; Rock am Ring; Street Parade; Gurtenfestival; Bregenzer Festspiele; Nova Rock; Wiener Festwochen; Lucerne Festival; OpenAir St. Gallen; Tanz & Folk Fest Rudolstadt 🚀; Stimmen Festival Lörrach 🚀

### K1703_01 – Name ein Jungtier, das im Frühling in Deutschland, Österreich oder der Schweiz zur Welt kommt.
Granice: Nachwuchs von Nutz- oder Wildtieren, der im Frühling (etwa März bis Mai) geboren wird; nicht die erwachsenen Tiere und keine Eier.
Sumnjivo: preklapanje 0.36
Odgovori: Lamm; Küken; Kalb; Ferkel; Fohlen; Junghase; Zicklein; Rehkitz; Entenküken; Gämskitz; Fuchswelpe; Igeljunges; Frischling 🚀; Gössel 🚀

### K1703_02 – Name eine Arbeit, die man im Frühling im Garten oder auf dem Land erledigt.
Granice: Typische Tätigkeit zwischen März und Mai im Garten, auf dem Acker oder bei der Imkerei; nicht die Ernte im Herbst und nicht der Heckenschnitt, der im Frühling verboten ist.
Odgovori: Rasen mähen; Kartoffeln legen; Unkraut jäten; Gemüse aussäen; Obstbäume schneiden; Pflanzen setzen; Beete umgraben; Rasen vertikutieren; Rasen düngen; Rosen schneiden; Sommerblumen säen; Acker pflügen; Spargel stechen 🚀; Komposthaufen umsetzen; Frühbeet bepflanzen; Erde lockern; Gartenteich reinigen; Bienenstöcke kontrollieren 🚀

### K1704_01 – Nenne ein Essen, das man bei einem Grillfest oder Picknick im Freien in DACH isst oder mitbringt.
Granice: Speisen, die man draußen isst oder mitbringt; keine Getränke, Saucen oder Gewürze.
Odgovori: Bratwurst; Würstel; Cervelat; Steak; Nackensteak; Rippchen; Hähnchen; Schaschlik; Gemüsespieß; Maiskolben; Halloumi; Kartoffelsalat; Nudelsalat; Krautsalat; Gurkensalat; Tomatensalat; Brezel; Brot; Käse; Wassermelone; Erdbeeren; Obatzda 🚀; Radieschen 🚀; Pommes

### K1705_01 – Nenne ein Geschenk, das man einem Brautpaar zur Hochzeit typischerweise schenkt.
Granice: Nur Gegenstände, Geld oder Gutscheine, die man dem Brautpaar gibt. Keine Bräuche, Speisen, Orte oder Personen.
Odgovori: Geld; Geschenkgutschein; Geschirr; Kochtopf; Bettwäsche; Handtücher; Weingläser; Flasche Sekt; Sektkühler; Kaffeemaschine; Wasserkocher; Blumenvase; Bilderrahmen; Silberbesteck; Honeymoon-Fonds; Bügeleisen 🚀; Gartenschere 🚀

### K1706_01 – Name eine Kulturpflanze, die auf Feldern oder in Obstanlagen wächst und im Sommer oder Herbst geerntet wird.
Granice: Zählt Pflanzen, die großflächig auf Äckern oder in Obstanlagen angebaut werden; Zierpflanzen, Wildpflanzen und Pflanzen aus dem Hausgarten zählen nicht.
Sumnjivo: preklapanje 0.32
Odgovori: Weizen; Roggen; Gerste; Hafer; Dinkel; Mais; Raps; Sonnenblume; Zuckerrübe; Kartoffel; Kürbis; Karotte; Zwiebel; Erbse; Sojabohne; Erdbeere; Apfel; Birne; Kirsche; Zwetschge; Marille; Mirabelle; Walnuss; Quitte 🚀; Hopfen 🚀

### K1801_01 – Name Fußballvereine aus Deutschland, Österreich oder der Schweiz, die in Rot spielen.
Granice: Gilt für Vereine aus AT, CH oder DE, deren Trikots überwiegend rot sind; Nationalmannschaften und Vereine anderer Länder zählen nicht.
Sumnjivo: malo odgovora (8)
Odgovori: FC Bayern München; Bayer 04 Leverkusen; 1. FC Kaiserslautern 🚀; FC Red Bull Salzburg; FC Basel; FC Sion 🚀; 1. FC Union Berlin; SC Freiburg

### K1802_01 – Nenne einen Fußball-Wettbewerb (Liga, Pokal oder Supercup), an dem Vereine aus Deutschland, Österreich oder der Schweiz teilnehmen oder teilgenommen haben.
Granice: Zählt: nationale und europäische Vereinswettbewerbe mit Beteiligung eines DACH-Landes, auch historische. Zählt nicht: Nationalmannschaftsturniere (EM, WM), einzelne Vereine, Stadien, Freundschaftsspiele.
Odgovori: Bundesliga; DFB-Pokal; Champions League; Europa League; Conference League; Österreichische Bundesliga; ÖFB-Cup; Schweizer Super League; Schweizer Cup; DFL-Supercup; 2. Bundesliga; 3. Liga; Challenge League 🚀; Frauen-Bundesliga; Intertoto-Cup; Europapokal der Pokalsieger; Europapokal der Landesmeister; Schweizer Supercup; ÖFB-Supercup; Mitropapokal 🚀

### K1803_01 – Nenne einen Fanartikel, den Fußballfans im Stadion tragen, schwenken oder mitbringen.
Granice: Gegenstände, die Fans selbst tragen, halten oder ins Stadion mitnehmen (Kleidung, Fahnen, Utensilien); keine Vereins-, Spieler- oder Stadionnamen.
Odgovori: Fanschal; Trikot; Fahne; Zaunfahne; Bommelmütze; Mütze; Trommel; Rassel; Megafon; Tröte; Gesichtsbemalung; Aufkleber; Regenponcho 🚀; Sitzkissen 🚀

### K1804_01 – Name einen Stürmer, der für die Nationalmannschaft Deutschlands, Österreichs oder der Schweiz im Einsatz war.
Granice: Nur Angreifer mit mindestens einem Länderspiel für DE, AT oder CH; Vereinsspieler ohne Länderspiel und Trainer zählen nicht.
Sumnjivo: preklapanje 0.43
Odgovori: Miroslav Klose; Gerd Müller; Jürgen Klinsmann; Uwe Seeler; Rudi Völler; Mario Gomez; Hans Krankl; Toni Polster; Marko Arnautović; Alexander Frei; Stéphane Chapuisat; Breel Embolo; Matthias Sindelar 🚀; Kubilay Türkyilmaz 🚀

### K1805_01 – Name einen Trainer, der eine Mannschaft aus Deutschland, Österreich oder der Schweiz als Cheftrainer betreut hat.
Granice: Gilt für Cheftrainer von Vereinen oder Nationalmannschaften; Co-Trainer, Sportdirektoren und Spieler zählen nicht.
Odgovori: Ottmar Hitzfeld; Jürgen Klopp; Joachim Löw; Julian Nagelsmann; Pep Guardiola; Jupp Heynckes; Felix Magath; Otto Rehhagel; Thomas Tuchel; Hansi Flick; Ralf Rangnick; Ernst Happel; Christian Streich; Murat Yakin; Lucien Favre 🚀; Franco Foda; Peter Stöger; Marcel Koller 🚀

### K1805_02 – Name einen Abwehr- oder Mittelfeldspieler, der für einen Verein oder eine Nationalmannschaft aus Deutschland, Österreich oder der Schweiz gespielt hat.
Granice: Gilt nur für Spieler, die überwiegend in der Abwehr oder im Mittelfeld eingesetzt wurden; Stürmer und Torhüter zählen nicht.
Sumnjivo: preklapanje 0.46
Odgovori: Franz Beckenbauer; Lothar Matthäus; Philipp Lahm; Bastian Schweinsteiger; Toni Kroos; Michael Ballack; David Alaba; Paul Breitner; Andreas Brehme; Berti Vogts; Matthias Sammer; Jérôme Boateng; Mats Hummels; Jürgen Kohler; Sami Khedira; Granit Xhaka; Hans-Peter Briegel 🚀; Guido Buchwald; Thomas Häßler; Christian Fuchs; Manuel Akanji; Stephan Lichtsteiner 🚀; Emanuel Pogatetz; Johann Vogel

### K1806_01 – Nenne einen Trick am Ball, mit dem ein Spieler einen Gegner austanzt oder überspielt.
Granice: Nur Tricks und Bewegungen mit dem Ball (Dribbling, Ballführung, Ballannahme, Ballkontrolle). Keine Spielzüge, Taktiken, Regeln oder Schusstechniken wie Freistoß oder Panenka.
Odgovori: Übersteiger; Tunnel 🚀; Hackentrick; Rabona 🚀; Marseille-Kehre; Cruyff-Drehung; Scherenschritt; Sombrero; Regenbogen; Elastico; Trivela
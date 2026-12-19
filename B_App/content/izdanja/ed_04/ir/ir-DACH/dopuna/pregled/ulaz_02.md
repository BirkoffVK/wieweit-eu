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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1801_02 – Nenne einen ausländischen Fußballverein, bei dem ein bekannter Spieler aus Deutschland, Österreich oder der Schweiz gespielt hat.
Granice: Zählt ist ein Verein außerhalb des Heimatlandes des Spielers (AT, CH, DE oder LI); Vereine, bei denen nur Spieler aus dem eigenen Land spielten oder die nur Nationalmannschaften sind, zählen nicht.
Sumnjivo: malo odgovora (9)
Odgovori: FC Bayern München; Real Madrid; Manchester City; Chelsea London; FC Arsenal; Inter Mailand; Tottenham Hotspur 🚀; Juventus Turin 🚀; FC Barcelona

### D1803_01 – Nenne ein Essen oder Getränk, das bei Fußballspielen in Stadien im DACH-Raum verkauft wird.
Granice: Gilt für Speisen und Getränke, die Fans im Stadion oder an Ständen vor dem Stadion kaufen; Restaurantgerichte und Lebensmittel aus dem Supermarkt zählen nicht.
Odgovori: Bratwurst; Currywurst; Pommes frites; Bier; Leberkässemmel; Käsekrainer; Bosna 🚀; Brezel; Wiener Würstchen; Frankfurter; St. Galler Bratwurst; Cola; Radler 🚀; Mineralwasser; Döner; Hamburger; Pizza

### D1803_02 – Nenne etwas, das man in einem Fußballstadion im DACH-Raum sehen kann.
Granice: Gilt für feste Bauteile, Einrichtungen oder Gegenstände im oder am Stadion selbst; Fans, Spieler und Veranstaltungen zählen nicht.
Odgovori: Flutlicht; Anzeigetafel; Tribüne; Stehplatz; Sitzschale; Rasen; Tor; Eckfahne; Zaun; Laufbahn 🚀; Videowand; Stadionuhr 🚀; Fahne; Ballfangzaun; Ehrentribüne; Trainerbank; Pressetribüne; Dach; Drehkreuz

### D1804_01 – Nenne ein Land, das schon einmal bei einer Fußball-WM-Endrunde der Männer dabei war.
Granice: Gilt für jedes Land, das mindestens einmal bei einer WM-Endrunde der Männer gespielt hat; nur Qualifikation, Playoffs oder Länder ohne Endrundenteilnahme zählen nicht.
Sumnjivo: preklapanje 0.40
Odgovori: Deutschland; Österreich; Schweiz; Italien; Frankreich; England; Spanien; Portugal; Niederlande; Belgien; Schweden; Norwegen; Dänemark; Polen; Tschechien; Ungarn; Jugoslawien; Serbien; Kroatien; Rumänien; Bulgarien; Russland; Griechenland; Türkei; Irland; Nordirland; Wales; Schottland; Slowenien; Slowakei; Bosnien-Herzegowina; Island; USA; Mexiko; Kanada; Kuba 🚀; Haiti; Honduras; El Salvador; Costa Rica; Jamaika; Trinidad und Tobago; Panama; Brasilien; Argentinien; Uruguay; Paraguay; Chile; Peru; Bolivien; Ecuador; Kolumbien; Ägypten; Marokko; Tunesien; Algerien; Nigeria; Kamerun; Senegal; Ghana; Elfenbeinküste; Südafrika; DR Kongo; Japan; Südkorea; Nordkorea 🚀; Saudi-Arabien; Iran; Irak; Kuwait; Katar; Australien; Indonesien; Neuseeland

### D1901_01 – Nenne eine Person, die für Deutschland, Österreich, die Schweiz oder Liechtenstein eine olympische Medaille gewonnen hat.
Granice: Gilt für jede Sportart und jede Zeit, Sommer- und Winterspiele zählen gleichermaßen; die Person muss mindestens eine Medaille für einen dieser vier Staaten gewonnen haben, Nachname genügt.
Odgovori: Steffi Graf; Toni Sailer; Hermann Maier; Katarina Witt; Franz Klammer; Magdalena Neuner; Birgit Fischer; Armin Hary; Ulrike Meyfarth; Britta Steffen; Karl Schäfer; Bernhard Russi; Robert Harting; Matthias Steiner; Dieter Baumann; Heike Drechsler; Vreni Schneider; Dario Cologna; Hanni Wenzel; Michael Groß; Kristin Otto 🚀; Simon Ammann 🚀

### D1902_01 – Nenne etwas, das man im Winter draußen im Schnee oder in der Kälte zum Vergnügen macht und das keine Sportart ist.
Granice: Gemeint sind Freizeitvergnügen im Freien bei Schnee oder Kälte; Sportarten wie Skifahren, Eislaufen oder Eisstockschießen zählen nicht, ebenso wenig Tätigkeiten wie Autofahren oder Schneeräumen.
Odgovori: Schneemann bauen; Schneeballschlacht; Schlitten fahren; Glühwein trinken; Iglu bauen; Schneengel machen; Winterwanderung; Fackelwanderung; Eisfischen 🚀; Schneehöhle bauen 🚀

### D1903_01 – Nenne eine Sportmarke für Kleidung oder Ausrüstung, die man in Deutschland, Österreich, der Schweiz und Liechtenstein kennt.
Granice: Zählt jede echte Marke mit Sportkleidung oder Sportausrüstung, die im DACH-Raum verbreitet ist; Händler ohne eigene Marke, reine Supermarktmarken und erfundene Namen zählen nicht.
Sumnjivo: preklapanje 0.33
Odgovori: Adidas; Nike; Puma; Under Armour; Asics; Reebok; New Balance; Hummel; Jako 🚀; Erima; Uhlsport; Kappa; Umbro; Salomon; Schöffel; Vaude; Jack Wolfskin; Mammut; Odlo; Craft; Ziener; Ortovox; Scott; Head; Fischer; Atomic; Rossignol; Stöckli; Blizzard; Kneissl 🚀; Dynafit; Wilson; Babolat; Speedo; Arena; Decathlon; The North Face; Columbia; Patagonia; Lotto; Diadora; Mizuno; Hoka; On; Salewa; Canyon; Cube; Specialized; Giant

### D1904_01 – Nenne Sprinterinnen, Sprinter oder Läuferinnen und Läufer aus Deutschland oder der Schweiz, die international bekannt sind.
Granice: Gezählt werden Athletinnen und Athleten aus Sprint-, Mittel- oder Langstreckendisziplinen; Weit- und Hochspringer, Werfer und Mehrkämpfer zählen nicht.
Odgovori: Armin Hary; Dieter Baumann; Gina Lückenkemper; Marita Koch; Katrin Krabbe 🚀; Konstanze Klosterhalfen; Nils Schumann; Mujinga Kambundji; Pascal Mancini; Léa Sprunger 🚀; Sarah Atcho

### D1905_01 – Nenne eine Sportart, die man auf Sand oder am Strand spielt.
Granice: Gemeint sind Sportarten, die typischerweise auf Sand gespielt werden, am Meer oder an einem See; Sportarten, die nur auf Rasen, Hartplatz oder Parkett stattfinden, zählen nicht.
Sumnjivo: malo odgovora (7)
Odgovori: Beachvolleyball; Beachsoccer; Beachtennis; Beachhandball; Beachbasketball 🚀; Beachrugby 🚀; Beachbadminton

### D1906_01 – Nenne einen Motorradrennfahrer aus Deutschland, Österreich, der Schweiz oder Liechtenstein, der im Straßenrennsport (Weltmeisterschaft, Grand Prix oder Superbike) gefahren ist oder fährt.
Granice: Gezählt wird jeder Fahrer mit Staatsangehörigkeit AT, CH, DE oder LI, der Straßenrennen gefahren ist; Motocross, Enduro, Speedway, Trial und Rennen ohne Profistatus zählen nicht.
Odgovori: Stefan Bradl; Thomas Lüthi; Anton Mang 🚀; Jonas Folger; Marcel Schrötter; Markus Reiterberger; Dominique Aegerter; Max Neukirchner; Florian Alt; Randy Krummenacher; Dirk Heidolf 🚀

### D2001_01 – Nenne ein Reptil oder einen Lurch, der in freier Natur in Deutschland, Österreich, der Schweiz oder Liechtenstein vorkommt.
Granice: Zählt nur, wenn die Art wild in der Region lebt; Zoo-, Terrarien- und Haustiere zählen nicht.
Odgovori: Ringelnatter; Blindschleiche 🚀; Zauneidechse; Mauereidechse; Kreuzotter; Schlingnatter; Äskulapnatter; Aspisviper; Feuersalamander; Alpensalamander; Bergmolch; Kammmolch; Teichmolch; Grasfrosch; Moorfrosch; Springfrosch; Laubfrosch; Wasserfrosch; Erdkröte; Kreuzkröte; Gelbbauchunke; Geburtshelferkröte 🚀

### D2002_01 – Nenne eine große Hunderasse.
Granice: Zählt jede Hunderasse, die als groß oder riesig gilt; Mischlinge und kleine oder mittelgroße Rassen zählen nicht.
Sumnjivo: preklapanje 0.30
Odgovori: Deutsche Dogge; Bernhardiner; Neufundländer; Leonberger; Irischer Wolfshund; Mastiff; Bullmastiff; Mastino Napoletano; Dogue de Bordeaux; Großer Schweizer Sennenhund; Berner Sennenhund; Rottweiler; Kangal 🚀; Komondor 🚀; Kuvasz; Barsoi; Schottischer Hirschwolfhund; Pyrenäenberghund; Dogo Argentino; Akita

### D2004_01 – Nenne ein Reptil aus Afrika, das in einem Zoo im DACH-Raum gezeigt wird.
Granice: Zählt sind Schlangen, Echsen, Schildkröten und Krokodile, die natürlich in Afrika vorkommen; Madagaskar zählt nicht, Reptilien ohne Vorkommen in Afrika zählen nicht.
Odgovori: Nilkrokodil; Königspython; Schwarze Mamba; Nilwaran; Leopardenschildkröte; Afrikanische Spornschildkröte 🚀; Grüne Mamba; Puffotter; Gabunviper; Zwerg-Krokodil 🚀; Ägyptische Landschildkröte; Dornschwanzagame; Hornviper

### D2006_01 – Nenne eine Katzenrasse.
Granice: Jede anerkannte Katzenrasse zählt; Farben, Fellmuster, Mischlinge und die allgemeine Hauskatze zählen nicht.
Odgovori: Perserkatze; Siamkatze; Maine Coon; Britisch Kurzhaar; Ragdoll; Bengalkatze; Sphynx; Scottish Fold; Norwegische Waldkatze; Russisch Blau; Heilige Birma; Abessinier; Türkisch Angora; Sibirische Katze; Ägyptische Mau; Türkisch Van; Manx; Munchkin 🚀; Burmakatze; Korat; Balinese; Chartreux; Exotic Shorthair; Savannah; Somali; Bombay; Ocicat; Cornish Rex; Devon Rex; Lykoi 🚀; Selkirk Rex; Kurilen-Bobtail; Nebelungkatze; Peterbald

### D2103_01 – Nenne einen Giftpilz, der im Wald wächst.
Granice: Ein Pilz aus dem Wald, der für Menschen giftig oder sogar tödlich giftig ist; Speisepilze zählen nicht.
Sumnjivo: malo odgovora (8)
Odgovori: Fliegenpilz; Grüner Knollenblätterpilz; Weißer Knollenblätterpilz; Pantherpilz; Satansröhrling 🚀; Kahler Krempling 🚀; Ziegelroter Risspilz; Gifthäubling
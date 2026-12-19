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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0101_01 – Nenne einen Fluss, der auf seinem Lauf mindestens eine Grenze zwischen zwei Ländern der DACH-Region überquert.
Granice: Gezählt wird nur ein Fluss, der mindestens eine Staatsgrenze innerhalb von Österreich, der Schweiz, Deutschland oder Liechtenstein überquert; Flüsse, die nur in einem Land fließen, oder die nur über die Region hinaus in ein Nachbarland gehen, zählen nicht.
Sumnjivo: malo odgovora (7)
Odgovori: Rhein; Donau; Inn; Salzach 🚀; Isar; Lech; Saalach 🚀

### D0203_01 – Nenne eine europäische Hauptstadt, die an einem Fluss liegt.
Granice: Gültig ist jede Hauptstadt eines europäischen Staates, die am Ufer eines Flusses liegt; Städte, die nur am Meer, an einem See oder an einem Kanal liegen, zählen nicht.
Sumnjivo: preklapanje 0.39
Odgovori: Wien; Berlin; Budapest; Paris; London; Prag; Rom; Bern; Belgrad; Warschau; Kiew; Moskau; Amsterdam; Bratislava; Lissabon; Bukarest; Dublin; Brüssel; Madrid 🚀; Vaduz; Sarajevo 🚀; Ljubljana; Riga; Vilnius; Minsk; Zagreb; Skopje; Luxemburg

### D0205_01 – Nenne einen der längsten Flüsse Europas.
Granice: Gefragt sind Flüsse, die in Europa fließen, mindestens etwa 600 km lang sind und in ein Meer oder einen See münden; Nebenflüsse zählen nicht.
Odgovori: Wolga; Donau; Rhein; Elbe; Oder; Po; Weichsel; Loire; Rhône; Dnepr; Don; Ebro; Tejo; Dnjestr 🚀; Ural 🚀

### D0402_01 – Nenne einen Gletscher in den Alpen von Österreich, der Schweiz oder Deutschland.
Granice: Zählt jeder benannte Gletscher, Ferner oder Firn in Österreich, der Schweiz oder Deutschland; Gletscher in Italien, Frankreich oder anderen Ländern zählen nicht, Liechtenstein hat keine Gletscher.
Odgovori: Pasterze; Aletschgletscher; Rhonegletscher; Stubaier Gletscher; Morteratschgletscher; Gornergletscher; Hintereisferner; Gepatschferner; Dachstein-Gletscher; Schneeferner; Jungfraufirn; Grindelwaldgletscher; Silvrettagletscher; Höllentalferner; Watzmanngletscher; Vernagtferner; Jamtalferner; Kesselwandferner; Schladminger Gletscher; Fieschergletscher; Forno-Gletscher; Trientgletscher; Blaueisgletscher 🚀; Unteraargletscher; Gurgler Ferner; Mullwitzkees 🚀

### D0404_01 – Nenne einen Hügel, Felsen oder Aussichtspunkt direkt über oder am Rand einer Stadt im DACH-Raum.
Granice: Gilt sind benannte Hügel, Berge, Felsen oder Aussichtspunkte, die direkt über oder am Rand einer Stadt liegen; ganze Gebirgszüge und Berge weit entfernt von Städten zählen nicht.
Odgovori: Üetliberg; Kahlenberg; Leopoldsberg; Cobenzl; Gaisberg; Kapuzinerberg; Mönchsberg; Schlossberg Graz; Pöstlingberg; Königstuhl; Schlossberg Freiburg; Marienberg; Ehrenbreitstein 🚀; Gurten; Rosengarten; Lindenhof; Zürichberg; Hungerburg; Patscherkofel; Batterie 🚀; Petrisberg

### D0501_01 – Nenne etwas, das man für einen Strandurlaub im Koffer mitnimmt.
Granice: Gilt für Kleidung und Gegenstände im Gepäck; Lebensmittel und Getränke zählen nicht.
Sumnjivo: preklapanje 0.38
Odgovori: Badehose; Bikini; Badeanzug; Sonnencreme; Sonnenbrille; Handtuch; Flip-Flops; Sonnenhut; Badekappe; Schwimmbrille; Strandmatte; Wasserdichte Handyhülle 🚀; Strandmuschel 🚀

### D0505_01 – Nenne eine Wassersportart, die man im Urlaub am Meer ausüben kann.
Granice: Zählt jede Sport- oder Freizeitaktivität, die im oder auf dem Wasser am Meer betrieben wird; reine Strandaktivitäten ohne Wasserbezug und Aktivitäten im Hallen- oder Schwimmbad zählen nicht.
Odgovori: Surfen; Windsurfen; Kitesurfen; Segeln; Tauchen; Schnorcheln; Stand-up-Paddling; Wasserski; Wakeboarden; Kajakfahren; Kanufahren; Jetski fahren; Parasailing; Bananenboot fahren 🚀; Bodyboarden; Flyboarden 🚀; Tretboot fahren; Motorboot fahren

### D0605_01 – Nenne eine Gebäudeart nach Nutzung oder Form, zum Beispiel Schule, Kirche oder Fabrik.
Granice: Nur Arten von Gebäuden, also wofür ein Bau dient oder wie er aussieht; keine Bauteile, keine Maschinen, keine Baustile und keine Städte.
Odgovori: Haus; Kirche; Fabrik; Schule; Bahnhof; Rathaus; Schloss; Burg; Kaserne; Hotel; Krankenhaus; Museum; Theater; Oper; Stall; Scheune; Turm; Hochhaus; Mühle; Kloster; Dom; Moschee; Synagoge; Tankstelle; Bibliothek; Stadion; Kino; Supermarkt; Silo; Leuchtturm; Bunker; Sennhütte 🚀; Gasthaus; Kapelle; Hallenbad; Parkhaus; Lagerhalle; Werkstatt; Gefängnis; Universität; Kindergarten; Post; Garage; Plattenbau 🚀

### D0702_01 – Nenne ein medizinisches Gerät oder Instrument, das Ärzte oder Pflegekräfte im Alltag benutzen.
Granice: Gemeint sind Geräte und Instrumente aus Klinik oder Praxis; Medikamente, Verbandmaterial, Handschuhe und Untersuchungen selbst zählen nicht.
Odgovori: Stethoskop; Fieberthermometer; Spritze; Blutdruckmessgerät; Kanüle; Infusionsständer; Defibrillator; Beatmungsgerät; Skalpell; Pinzette; Verbandschere; Katheter; Blutzuckermessgerät; Pulsoximeter; Überwachungsmonitor; Sauerstoffflasche; Inhalationsgerät; Insulinpen; Operationsleuchte; Dialysegerät; Otoskop; Augenspiegel; Reflexhammer 🚀; Absauggerät; Herz-Lungen-Maschine; Klemme; Nierenschale 🚀

### D1001_01 – Nenne eine Marke von Autoradios, Lautsprechern oder Verstärkern für Autos, die man in Deutschland, Österreich oder der Schweiz kaufen kann.
Granice: Zählt ist der Name eines Herstellers von Autoradios, Car-HiFi-Lautsprechern oder Car-Verstärkern; Autohersteller selbst, Modellnummern und Werks-Soundsysteme zählen nicht.
Odgovori: Blaupunkt; Sony; Pioneer; Kenwood; JBL; Alpine; Bose; Clarion; Becker; Focal; Hertz; Infinity; Magnat; Burmester 🚀; Grundig 🚀; Caliber; Audio System; Eton; Rockford Fosgate; Kicker; Audison

### D1002_01 – Nenne ein Kombi- oder Familienauto-Modell, das in Deutschland, Österreich oder der Schweiz verkauft wird.
Granice: Zählt sind Modellnamen von Kombis (auch Versionsnamen wie Variant, Touring, Avant, SW oder Turnier) und großen Familien-Vans oder Großraumlimousinen. Nicht zählen SUVs, Kleinwagen, reine Lieferwagen und bloße Markennamen.
Odgovori: Golf Variant; Passat Variant; Octavia; Superb; Astra Sports Tourer; Zafira; Touran; Sharan; Galaxy; S-Max; Mondeo Turnier; Focus Turnier; Scénic; Espace; Berlingo; Rifter; 308 SW; V60; V90; Multivan; Vito; Viano; V-Klasse; Tourneo Custom; Tourneo Connect; Alhambra 🚀; Logan MCV 🚀; Jogger; Verso; Carens; Avant; 3er Touring; Roomster; Combo Life

### D1003_01 – Nenne ein Bauteil, das im oder direkt am Motor eines Autos sitzt.
Granice: Zählt jedes Teil, das zum Motorblock, Zylinderkopf oder einem Anbauteil direkt am Motor gehört; Karosserieteile, Räder, Bremsen, Reifen und Getriebeteile zählen nicht.
Odgovori: Zylinder; Kolben; Zylinderkopf; Zylinderblock; Kurbelwelle; Nockenwelle; Pleuel; Schwungrad 🚀; Ventil; Zündkerze; Glühkerze; Einspritzdüse; Ansaugkrümmer; Abgaskrümmer; Turbolader; Kompressor; Lichtmaschine; Anlasser; Keilriemen; Zahnriemen; Wasserpumpe; Thermostat; Ölpumpe; Ölwanne; Ölfilter; Ölmessstab 🚀; Ventildeckel; Drosselklappe; Vergaser

### D1205_01 – Nenne einen Edelstein oder Schmuckstein, der in Schmuck verwendet oder gesammelt wird.
Granice: Gilt für Mineralien und Gesteine, die man als Schmuck trägt oder sammelt; Perlen, Bernstein und synthetische Steine zählen nicht.
Odgovori: Diamant; Rubin; Saphir; Smaragd; Amethyst; Opal; Türkis; Aquamarin; Topas; Granat; Jade; Bergkristall; Rosenquarz; Achat; Lapislazuli; Mondstein; Citrin; Onyx; Malachit; Tigerauge; Karneol; Turmalin; Peridot; Hämatit; Obsidian; Labradorit 🚀; Tansanit 🚀; Alexandrit; Chalcedon; Jaspis; Spinell; Fluorit

### D1303_01 – Nenne eine Comedy-Serie oder Sitcom, die im Fernsehen in Deutschland, Österreich oder der Schweiz gelaufen ist.
Granice: Zählt sind Serien, die auf Humor setzen und im Fernsehen dieser drei Länder liefen; Dramen, Krimis, Nachrichten und reine Show- oder Quizformate zählen nicht.
Odgovori: Stromberg; Friends; The Big Bang Theory; Die Simpsons; How I Met Your Mother; Mr. Bean; Ein Herz und eine Seele; Two and a Half Men; Der Tatortreiniger; Alle lieben Raymond; Eine schrecklich nette Familie 🚀; Monty Python's Flying Circus 🚀; Little Britain

### D1305_01 – Nenne einen Komiker oder Humoristen, der im DACH-Raum durch Bühne, Fernsehen oder Film bekannt ist.
Granice: Zählt jeder Komiker, Humorist, Kabarettist oder Clown, der in einem der DACH-Länder durch Bühne, Fernsehen oder Film bekannt wurde; nicht zählen Figuren, Rollen und Moderatoren ohne komische Arbeit.
Odgovori: Loriot; Otto Waalkes; Hape Kerkeling; Dieter Hallervorden; Mario Barth; Helge Schneider; Michael Mittermeier; Dieter Nuhr; Kurt Krömer; Bülent Ceylan; Atze Schröder; Heinz Erhardt; Karl Dall 🚀; Hans Moser; Josef Hader; Helmut Qualtinger; Emil Steinberger; Franz Hohler; Viktor Giacobbo; Gardi Hutter 🚀; Karl Farkas; Lukas Resetarits; Thomas Stipsits; Michael Niavarani; Massimo Rocchi; Peach Weber; Mike Müller; Simon Enzler

### D1501_01 – Nenne ein Musikinstrument, das im Musikunterricht gelernt oder gespielt wird.
Granice: Gilt jedes Instrument, das Schüler im Musikunterricht lernen oder spielen; Gesang und reines Musikhören zählen nicht.
Sumnjivo: preklapanje 0.40
Odgovori: Blockflöte; Klavier; Gitarre; E-Gitarre; Geige; Cello; Schlagzeug; Xylophon; Glockenspiel; Keyboard; Trompete; Posaune; Querflöte; Klarinette; Saxophon; Akkordeon; Ukulele; E-Bass; Bratsche; Kontrabass; Harfe; Oboe; Fagott; Waldhorn; Tuba; Triangel; Tamburin; Orgel; Mundharmonika; Melodica; Okarina 🚀; Hackbrett 🚀; Zither; Djembe; Cajon; Rassel; Kastagnetten

### D1502_01 – Nenne einen Gegenstand, den Schüler im Turnbeutel zum Sportunterricht mitnehmen.
Granice: Gemeint sind Kleidung, Schuhe und Pflegeartikel für den Sport- oder Schwimmunterricht in der Schule; nicht der Turnbeutel selbst und nicht Schulranzen- oder Federmäppchen-Inhalte wie Hefte oder Stifte.
Sumnjivo: preklapanje 0.38
Odgovori: Turnschuhe; Turnhose; Sportshirt; Sportsocken; Handtuch; Trinkflasche; Deo; Haargummi; Schweißband; Kamm; Badehose; Badekappe 🚀; Schwimmbrille; Duschgel; Shampoo; Sonnencreme; Sweatshirt; Trainingsjacke; Sport-BH 🚀

### D1504_01 – Nenne ein Kuscheltier aus Plüsch oder Stoff, das Kinder in Deutschland, Österreich, der Schweiz oder Liechtenstein früher sehr geliebt haben.
Granice: Zählt ist eine Tierart oder eine Figur, die es als Plüsch- oder Stofftier gab; zählt nicht sind Puppen, Holz- oder Plastikspielzeug und Marken- oder Firmennamen.
Odgovori: Teddybär; Hase; Hund; Katze; Elefant; Löwe; Affe; Schaf; Maus; Eule; Pinguin; Giraffe; Schwein; Kuh; Frosch; Schildkröte; Igel; Dinosaurier; Panda; Koala; Delfin; Tigerente 🚀; Benjamin Blümchen; Pumuckl; Bobo Siebenschläfer 🚀

### D1505_01 – Nenne ein Getränk, das Kinder in die Schule mitbringen oder dort kaufen.
Granice: Gemeint sind alkoholfreie Getränke, die Kinder typischerweise von zu Hause mitnehmen oder in der Schule bzw. am Schulkiosk kaufen; Speisen und Obst zählen nicht.
Sumnjivo: preklapanje 0.32
Odgovori: Wasser; Mineralwasser; Apfelschorle; Apfelsaft; Orangensaft; Multivitaminsaft 🚀; Kakao; Schokomilch; Milch; Erdbeermilch; Eistee; Früchtetee; Limonade; Cola; Fanta; Smoothie; Holundersaft; Buttermilch 🚀; Trinkjoghurt

### D1801_01 – Nenne einen Fußballverein aus Deutschland, Österreich oder der Schweiz, dessen Trikots für ihre Streifen bekannt sind.
Granice: Zählt sind Vereine aus AT, CH, DE oder LI, deren Heimtrikot als Hauptmuster gestreift ist; Vereine mit nur gestreiften Ärmeln oder Nebenstreifen zählen nicht.
Sumnjivo: malo odgovora (5)
Odgovori: Hertha BSC; SK Rapid Wien; SK Sturm Graz 🚀; Grasshopper Club Zürich; FC St. Gallen 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0101_01 – Name eine bekannte Brücke in Deutschland, Österreich, der Schweiz oder Liechtenstein.
Granice: Brücken aller Art (Stein, Stahl, Holz, alt oder modern), die weithin bekannt sind; Nennung des Brückennamens oder der Stadt genügt; keine Tunnel, keine Viadukte ohne eigenen Namen und keine Staudämme.
Odgovori: Kapellbrücke; Hohenzollernbrücke; Oberbaumbrücke; Glienicker Brücke; Augustusbrücke 🚀; Mittlere Brücke; Pont du Mont-Blanc; Teufelsbrücke; Köhlbrandbrücke; Müngstener Brücke 🚀; Europabrücke

### K0101_02 – Name einen bekannten natürlichen Wasserfall in Deutschland, Österreich, der Schweiz oder Liechtenstein.
Granice: Nur natürliche Wasserfälle (Bäche oder Flüsse, die über eine Stufe stürzen); keine Talsperren, Staudämme, Springbrunnen oder künstlichen Wasserspiele.
Odgovori: Rheinfall; Krimmler Wasserfälle; Reichenbachfall; Triberger Wasserfälle; Giessbachfälle 🚀; Staubbachfall; Gollinger Wasserfall; Todtnauer Wasserfall; Seerenbachfall; Stuibenfall; Trümmelbachfälle 🚀

### K0102_02 – Nenne eine Stadt im DACH-Raum mit einer berühmten historischen Altstadt.
Granice: Nur Städte, keine Dörfer. Die Altstadt muss selbst eine bekannte Sehenswürdigkeit sein. Einzelne Burgen oder Schlösser zählen nicht.
Odgovori: Salzburg; Bern; Wien; Nürnberg; Lübeck; Heidelberg; Regensburg; Rothenburg ob der Tauber; Bamberg; Quedlinburg 🚀; Görlitz; Stralsund; Trier; Köln; Freiburg im Breisgau; Tübingen; Graz; Innsbruck; Luzern; Zug; Schaffhausen; Chur; Konstanz; Weimar; Meißen; Lüneburg; Wismar; Goslar; Hildesheim; Bautzen; Esslingen am Neckar 🚀; Krems an der Donau; Steyr

### K0103_01 – Nenne eine Stadt oder Gemeinde im DACH-Raum, deren Name ein Wort für „Brücke“ enthält.
Granice: Zählt, wenn ein Wort für Brücke (z. B. Bruck, Brugg, Brück, Brüggen, Brückl) im Ortsnamen steckt; zählt nicht, wenn nur eine Brücke im Ort liegt oder im Wappen vorkommt.
Sumnjivo: malo odgovora (7)
Odgovori: Bruck an der Mur; Bruck an der Leitha; Brugg; Brüggen; Brückl 🚀; Brück 🚀; Bad Brückenau

### K0103_02 – Nenne eine Stadt oder Gemeinde im DACH-Raum, deren Name einen Heiligen enthält.
Granice: Zählt, wenn der Ortsname mit „Sankt“ oder „St.“ beginnt und danach einen Heiligennamen trägt (z. B. Sankt Gallen); zählt nicht, wenn nur eine Kirche oder ein Heiligentag vorkommt.
Odgovori: Sankt Gallen; St. Moritz; St. Johann im Pongau; St. Anton am Arlberg; St. Veit an der Glan; St. Wendel; St. Blasien; St. Augustin; St. Goar 🚀; St. Ingbert 🚀

### K0103_03 – Nenne eine Stadt oder Gemeinde im DACH-Raum, deren Name das Wort „neu“ enthält.
Granice: Zählt, wenn „neu“ als Wortbestandteil im Ortsnamen steckt (z. B. Neustadt, Neumarkt); zählt nicht, wenn die Buchstaben nur zufällig vorkommen (Neunkirchen zählt nicht).
Sumnjivo: malo odgovora (8)
Odgovori: Neustadt an der Weinstraße; Neumarkt in der Oberpfalz; Neumünster; Neu-Ulm; Neuenburg am Rhein 🚀; Neuhausen am Rheinfall; Neustadt an der Aisch; Neufelden 🚀

### K0103_04 – Nenne eine Stadt oder Gemeinde im DACH-Raum, deren Name ein Wort für „Berg“ oder „Hügel“ enthält.
Granice: Zählt, wenn Berg, Bergen, Hügel, Mont oder ein anderes Wort für Berg oder Hügel im Ortsnamen steckt; zählt nicht, wenn nur ein Berg in der Nähe liegt.
Odgovori: Bergheim; Bergkamen; Bergen; Berg im Drautal 🚀; Berg am Irrsee; Berg am Starnberger See; Montreux; Monthey; Bergün; Hügelsheim 🚀

### K0104_01 – Nenne einen hohen oder bekannten Berggipfel im DACH-Raum.
Granice: Nur einzelne, benannte Gipfel (keine Gebirgszüge, Pässe oder Gipfelgruppen); Gipfel, die nur an der Grenze zu Italien oder Frankreich liegen, zählen nicht.
Sumnjivo: preklapanje 0.34
Odgovori: Großglockner; Zugspitze; Matterhorn; Eiger; Jungfrau; Watzmann; Dachstein; Pilatus; Rigi; Säntis; Schneeberg; Feldberg; Brocken; Wildspitze; Großvenediger; Piz Bernina; Finsteraarhorn; Mönch; Titlis; Dufourspitze 🚀; Weisshorn; Dom; Aletschhorn; Schreckhorn; Wetterhorn; Blüemlisalp; Nebelhorn; Kitzsteinhorn; Grauspitz 🚀

### K0104_02 – Nenne einen offiziellen Nationalpark im DACH-Raum.
Granice: Nur offiziell ausgewiesene Nationalparks; keine Naturparks, Biosphärenreservate oder Landschaftsschutzgebiete.
Odgovori: Bayerischer Wald; Berchtesgaden; Hohe Tauern; Schweizerischer Nationalpark; Donau-Auen; Neusiedler See – Seewinkel; Eifel; Harz; Sächsische Schweiz; Schwarzwald; Niedersächsisches Wattenmeer; Schleswig-Holsteinisches Wattenmeer; Müritz; Kalkalpen; Gesäuse; Jasmund; Hainich; Hamburgisches Wattenmeer; Hunsrück-Hochwald; Kellerwald-Edersee; Vorpommersche Boddenlandschaft; Thayatal 🚀; Unteres Odertal 🚀

### K0104_03 – Nenne eine traditionelle Region oder Landschaft im DACH-Raum, die kein ganzes Land ist.
Granice: Historisch gewachsene Landschaften und Provinzen (auch Bundesländer, Kantone und Landesteile); keine ganzen Länder.
Odgovori: Tirol; Bayern; Schwaben; Franken; Allgäu; Vorarlberg; Kärnten; Steiermark; Burgenland; Mecklenburg; Lüneburger Heide; Berner Oberland; Jura; Salzkammergut; Wallis; Graubünden; Tessin; Engadin; Appenzell; Emmental; Ostfriesland; Westfalen; Pfalz; Lausitz; Schwäbische Alb; Sauerland; Waldviertel; Niederbayern; Westerwald; Odenwald; Rhön; Erzgebirge; Bregenzerwald; Montafon; Vogtland; Hohenlohe 🚀; Mühlviertel; Pinzgau; Unterland 🚀

### K0105_01 – Nenne einen Badeort am Meer oder an einem großen See, der für Strand und Sommerurlaub bekannt ist.
Granice: Zählt: Badeorte an Nord- oder Ostsee oder an großen Seen in DACH (z. B. Bodensee, Wörthersee, Genfer See). Zählt nicht: Großstädte ohne bekannten Badebetrieb, Inseln als Ganzes (siehe Inselfrage) und reine Hafenstädte.
Sumnjivo: preklapanje 0.38
Odgovori: Binz; Timmendorfer Strand; Warnemünde; Travemünde; Kühlungsborn; Zingst; Sankt Peter-Ording; Cuxhaven; Eckernförde; Grömitz; Lindau; Friedrichshafen; Meersburg; Romanshorn 🚀; Gmunden; Zell am See; Velden am Wörthersee; Pörtschach am Wörthersee; St. Gilgen; Weißensee 🚀; Montreux; Vevey; Locarno; Lugano

### K0105_02 – Nenne einen Wintersportort in DACH, der bei Touristen für Skifahren oder Schneeurlaub bekannt ist.
Granice: Zählt: Orte mit Skigebiet oder bekannter Wintersportinfrastruktur in Österreich, der Schweiz, Deutschland oder Liechtenstein. Zählt nicht: Skigebiete ohne Ortsnamen (z. B. nur Gebirgsnamen) und reine Städte ohne Wintersport.
Odgovori: Zermatt; St. Moritz; Kitzbühel; Ischgl; St. Anton am Arlberg; Sölden; Lech am Arlberg; Saalbach-Hinterglemm; Davos; Verbier; Laax; Grindelwald; Wengen; Gstaad; Adelboden; Engelberg; Arosa; Garmisch-Partenkirchen; Oberstdorf; Berchtesgaden; Winterberg; Malbun 🚀; Oberwiesenthal 🚀

### K0105_03 – Nenne einen bekannten Strand oder eine Badebucht in DACH, die einen eigenen Namen hat.
Granice: Zählt: benannte Strände, Strandbäder und Badebuchten in Deutschland, Österreich, der Schweiz (auch an Seen). Zählt nicht: ganze Städte oder Orte als Ganzes, auch wenn sie einen Strand haben, und Inseln.
Odgovori: Strandbad Wannsee; Gänsehäufel; Strandbad Alte Donau 🚀; Bains des Pâquis 🚀; Strandbad Mythenquai; Strandbad Klosterneuburg; Strandbad Plötzensee; Strandbad Weißensee; Strand von Sankt Peter-Ording; Kleiner Wannsee

### K0106_01 – Nenne eine Industriestadt im DACH-Raum, die für Schwerindustrie oder Bergbau bekannt ist.
Granice: Nur Städte (keine Regionen, Länder oder Stadtteile); gefragt sind Städte, die für Stahl, Kohle, Erz oder ähnliche Schwerindustrie bekannt sind.
Odgovori: Essen; Duisburg; Dortmund; Bochum; Gelsenkirchen; Oberhausen; Bottrop; Herne; Linz; Steyr; Leoben; Eisenerz 🚀; Kapfenberg; Salzgitter; Eisenhüttenstadt; Völklingen; Gerlafingen 🚀; Cottbus; Hoyerswerda; Senftenberg; Lauchhammer

### K0201_01 – Nenne einen Staat außerhalb des DACH-Raums, der an mindestens ein DACH-Land grenzt.
Granice: Nur Staaten mit gemeinsamer Landgrenze zu AT, CH, DE oder LI; die DACH-Länder selbst zählen nicht; reine Meeresgrenzen zählen nicht.
Sumnjivo: preklapanje 0.45
Odgovori: Italien; Frankreich; Belgien; Niederlande; Luxemburg; Dänemark 🚀; Polen; Tschechien; Slowakei; Ungarn; Slowenien 🚀

### K0201_02 – Nenne ein Bundesland oder einen Kanton im DACH-Raum.
Granice: Nur Bundesländer (DE, AT) und Kantone (CH); keine Landkreise, Städte oder Gemeinden.
Odgovori: Bayern; Berlin; Hamburg; Nordrhein-Westfalen; Baden-Württemberg; Niedersachsen; Hessen; Sachsen; Brandenburg; Sachsen-Anhalt; Thüringen; Mecklenburg-Vorpommern; Schleswig-Holstein; Rheinland-Pfalz; Saarland; Bremen 🚀; Wien; Niederösterreich; Oberösterreich; Steiermark; Tirol; Kärnten; Salzburg; Vorarlberg; Burgenland; Zürich; Bern; Luzern; Uri; Schwyz; Obwalden; Nidwalden; Glarus; Zug; Freiburg; Solothurn; Basel-Stadt; Basel-Landschaft; Schaffhausen; Appenzell Ausserrhoden; Appenzell Innerrhoden 🚀; St. Gallen; Graubünden; Aargau; Thurgau; Tessin; Waadt; Wallis; Neuenburg; Genf; Jura

### K0202_01 – Nenne ein Bergdorf im DACH-Raum, das bei Touristen bekannt ist.
Granice: Kleiner Ort in den Alpen oder einem Mittelgebirge, bekannt für Wintersport, Wandern oder Bergidylle; keine Städte, keine Berge, keine Seeorte.
Sumnjivo: preklapanje 0.41
Odgovori: Zermatt; Grindelwald; Mürren; Lauterbrunnen; Wengen; Sölden; Ischgl; Sankt Anton am Arlberg; Lech am Arlberg; Ehrwald; Mittenwald; Pontresina; Arosa; Saas-Fee 🚀; Sils im Engadin; Vals; Obergurgl 🚀

### K0202_02 – Nenne einen Gebirgspass im DACH-Raum, der mit Straße oder Bahn überquert wird.
Granice: Benannter Pass, Joch oder Übergang über ein Gebirge; nur der Passname zählt, kein Berg und kein Tunnel allein.
Odgovori: Gotthardpass; Arlbergpass; Brennerpass; Semmering; Simplonpass; Furkapass 🚀; Klausenpass; Grimselpass; Oberalppass; Timmelsjoch; Felbertauern; Berninapass; Fernpass; Hahntennjoch; Katschberg; Julierpass; Albulapass; Lukmanierpass; Splügenpass; Gerlospass; Sustenpass; Flüelapass; Hochtor 🚀

### K0203_01 – Nenne eine Hauptstadt eines Staates außerhalb Europas.
Granice: Gilt nur für Hauptstädte (Regierungssitz) souveräner Staaten außerhalb Europas; keine Bundesstaaten, Provinzen oder Großstädte, die nicht Hauptstadt sind (z. B. New York, Sydney, Dubai, Istanbul).
Odgovori: Washington D.C.; Tokio; Peking; Kairo; Neu-Delhi; Seoul; Mexiko-Stadt; Bangkok; Buenos Aires; Brasília; Ottawa 🚀; Canberra 🚀; Santiago de Chile; Lima; Bogotá; Havanna; Manila; Jakarta; Singapur; Teheran; Riad; Bagdad; Abu Dhabi; Doha; Kuala Lumpur; Hanoi; Kabul; Kathmandu; Ulan-Bator; Nairobi; Addis Abeba; Algier; Rabat; Accra; Dakar; Caracas; Quito; Pretoria; Wellington; Islamabad; Dhaka; Taschkent; Astana; Kinshasa; Harare; Windhoek; Lusaka; Kingston; Panama-Stadt; Montevideo; Asunción; La Paz; Guatemala-Stadt; Santo Domingo; Managua

### K0301_01 – Name ein Verkehrszeichen oder eine Straßenmarkierung, die Autofahrer auf der Straße sehen.
Granice: Gemeint ist jedes Verkehrszeichen oder jede Fahrbahnmarkierung in Deutschland, Österreich, der Schweiz oder Liechtenstein, nach Bedeutung oder gängigem Namen. Ampeln, Polizeizeichen und Verkehrsschilder für Bahnen zählen nicht.
Odgovori: Stoppschild; Vorfahrt gewähren; Vorfahrtstraße; Einbahnstraße; Parkverbot; Tempolimit; Überholverbot; Zebrastreifen; Sackgasse; Ortstafel; Ortsende; Autobahnschild; Wildwechsel 🚀; Ende aller Verbote 🚀
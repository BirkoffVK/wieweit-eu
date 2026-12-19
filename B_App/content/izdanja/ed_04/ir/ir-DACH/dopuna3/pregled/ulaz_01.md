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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30203_01 – Nenne eine Hauptstadt eines Staates der Europäischen Union.
Granice: Gilt nur für die Hauptstadt eines der 27 EU-Mitgliedstaaten; Regierungs- oder Parlamentssitze, die nicht Hauptstadt sind (z. B. Den Haag, Straßburg), zählen nicht.
Sumnjivo: preklapanje 0.48
Odgovori: Wien; Berlin; Paris; Rom; Madrid; Athen; Lissabon; Brüssel; Amsterdam; Dublin; Kopenhagen; Stockholm; Helsinki; Warschau; Prag; Budapest; Bukarest; Sofia; Zagreb; Ljubljana; Bratislava; Riga; Vilnius; Tallinn; Luxemburg; Valletta 🚀; Nikosia 🚀

### D30206_01 – Nenne ein Land des Nahen Ostens, das viele Menschen aus dem DACH-Raum als Urlaubsziel kennen.
Granice: Zählt jedes Land, das allgemein zum Nahen Osten gerechnet wird; Städte, Regionen und Gebiete ohne eigenen Staat zählen nicht.
Odgovori: Türkei; Ägypten; Israel; Jordanien; Saudi-Arabien; Vereinigte Arabische Emirate; Iran; Irak; Syrien; Libanon; Katar; Oman 🚀; Kuwait; Jemen; Bahrain 🚀

### D30303_01 – Nenne ein Bauteil oder Zubehörteil eines Autos, innen oder außen.
Granice: Gilt jedes Teil, das zu einem Auto gehört oder dafür erhältlich ist, z. B. Motor- oder Innenraumteile; nicht gezählt werden Automarken, Modellnamen, Werkzeuge und Pflegemittel.
Odgovori: Lenkrad; Motor; Reifen; Felge; Bremse; Bremsscheibe; Bremssattel; Scheinwerfer; Scheibenwischer; Rückspiegel; Außenspiegel; Blinker; Stoßstange; Kühlergrill; Kühler; Auspuff; Katalysator; Getriebe; Kupplung; Lichtmaschine; Batterie; Anlasser; Zündkerze; Tank; Sitz; Sicherheitsgurt; Airbag; Armaturenbrett; Handschuhfach; Motorhaube; Heckklappe; Kofferraum; Windschutzscheibe; Heckscheibe; Türgriff; Fensterheber; Tacho; Hupe; Gaspedal; Bremspedal; Kupplungspedal; Schalthebel; Handbremse; Stoßdämpfer; Keilriemen; Ölfilter; Luftfilter; Turbolader; Nockenwelle; Zylinder; Kolben; Radkasten; Kotflügel; Spoiler; Sonnenblende; Anhängerkupplung; Dachbox; Radkappe; Schneeketten; Warndreieck; Zigarettenanzünder 🚀; Aschenbecher 🚀

### D30306_01 – Nenne einen Fluss im DACH-Raum, auf dem regelmäßig Schiffe fahren.
Granice: Zählt jeder Fluss in AT, CH, DE oder LI, auf dem regelmäßig Güter- oder Personenschiffe verkehren; Kanäle, Seen und Meere zählen nicht.
Sumnjivo: preklapanje 0.33
Odgovori: Rhein; Donau; Elbe; Neckar; Mosel; Main; Weser; Havel; Spree; Saar 🚀; Lahn 🚀; Oder

### D30402_01 – Nenne einen Berggipfel über 3000 Metern im DACH-Raum.
Granice: Gemeint sind einzelne, benannte Gipfel über 3000 Meter in Österreich oder der Schweiz; Deutschland und Liechtenstein haben keinen solchen Gipfel, und Gipfelgruppen, Pässe oder Gipfel unter 3000 Metern zählen nicht.
Sumnjivo: preklapanje 0.46
Odgovori: Matterhorn; Jungfrau; Großglockner; Eiger; Mönch; Weisshorn; Finsteraarhorn; Piz Bernina 🚀; Dom 🚀; Großvenediger; Dufourspitze; Piz Palü; Aletschhorn; Schreckhorn; Hochalmspitze; Ankogel; Piz Roseg; Täschhorn; Allalinhorn; Großes Wiesbachhorn; Dent Blanche; Nadelhorn; Rimpfischhorn; Alphubel

### D30405_01 – Nenne eine Vogelart, die in den Alpen in höheren Lagen lebt und dort brütet.
Granice: Zählt sind Vogelarten, die in den Alpen oberhalb des Talbodens dauerhaft leben und dort brüten; reine Flachlandvögel und Zugvögel, die dort nicht brüten, zählen nicht.
Sumnjivo: preklapanje 0.31
Odgovori: Steinadler; Bartgeier; Kolkrabe; Alpenschneehuhn; Birkhuhn; Auerhuhn; Tannenhäher; Alpendohle; Alpenbraunelle; Bergpieper; Ringdrossel; Alpenmauerläufer 🚀; Schneesperling 🚀

### D30502_01 – Nenne ein Land außerhalb Europas, das Reisende aus dem DACH-Raum oft für eine Rundreise mit Natur und Kultur wählen.
Granice: Gezählt wird jedes Land außerhalb Europas, in dem man typischerweise eine Rundreise machen kann. Nicht gezählt werden europäische Länder, Städte, Regionen und Inseln ohne eigenen Staat.
Sumnjivo: preklapanje 0.30
Odgovori: USA; Japan; Thailand; Marokko; Südafrika; Kanada; Australien; Neuseeland; Indien; Mexiko; Peru; Argentinien; Chile; Brasilien; Kenia; Tansania; Namibia; Ägypten; Jordanien; Israel; Vietnam; Kambodscha; Sri Lanka; China; Südkorea; Kuba; Costa Rica; Bolivien; Ecuador; Usbekistan 🚀; Mongolei 🚀; Oman

### D30504_01 – Nenne einen berühmten Turm im DACH-Raum.
Granice: Zählt: benannte Türme jeder Art (Kirchturm, Fernsehturm, Aussichtsturm, Uhrturm, Hochhaus mit Eigennamen) in AT, CH, DE oder LI; zählt nicht: namenlose Türme, Burgen oder Schlösser ohne eigenen Turmnamen und Türme außerhalb des DACH-Raums.
Odgovori: Berliner Fernsehturm; Stephansturm; Olympiaturm; Donauturm 🚀; Grazer Uhrturm; Zytglogge; Ulmer Münsterturm; Stuttgarter Fernsehturm; Berliner Funkturm; Prime Tower; Commerzbank-Tower; Heinrich-Hertz-Turm; Schiefer Turm von Suurhusen 🚀

### D30606_01 – Nenne eine Farbe, die man häufig für Innenwände streicht.
Granice: Gemeint sind Farbtöne und Farbnamen für Wandfarbe in Wohnräumen, wie sie in DACH im Alltag und in Baumärkten üblich sind; Farben für Möbel, Autos oder Fassaden sowie Muster und Tapeten zählen nicht.
Odgovori: Weiß; Cremeweiß; Elfenbein; Beige; Grau; Hellgrau; Anthrazit; Taupe; Greige; Hellblau; Himmelblau; Marineblau; Petrol; Mintgrün; Salbeigrün 🚀; Olivgrün; Gelb; Sonnengelb; Senfgelb; Ocker; Terrakotta; Bordeaux; Weinrot; Altrosa 🚀; Rosa; Braun; Hellbraun; Schwarz; Lila; Aubergine

### D30705_01 – Nenne ein Geschäftsdokument oder Formular, das in Firmen oder im Alltag im DACH-Raum üblich ist.
Granice: Zählt jedes übliche Geschäfts- oder Formulardokument, das Firmen oder Privatpersonen verwenden; nicht gemeint sind Ausweise, Gesetze, Bücher oder einzelne Textbausteine.
Odgovori: Rechnung; Vertrag; Angebot; Quittung; Mahnung; Kostenvoranschlag; Bestellung; Lieferschein; Gehaltsabrechnung; Steuererklärung; Protokoll; Mietvertrag; Kassenbon; Bilanz; Geschäftsbrief; Spesenabrechnung; Vollmacht; Gutschrift; Zahlungsbefehl 🚀; Betreibungsauszug 🚀

### D30706_01 – Nenne ein Bauteil oder Gerät, das zu einem Computer oder Smartphone gehört.
Granice: Zählt jedes Teil, das im Computer oder Handy verbaut ist, und typische Geräte, die direkt dazugehören (Eingabe-, Ausgabe- und Zubehörgeräte); keine Programme, keine Marken, keine Router.
Odgovori: Prozessor; Arbeitsspeicher; Festplatte; SSD; Grafikkarte; Mainboard; Netzteil; Lüfter; Kühlkörper; Knopfzelle 🚀; Wärmeleitpaste 🚀; Gehäuse; Tastatur; Maus; Touchpad; Bildschirm; Touchscreen; Akku; Lautsprecher; Mikrofon; Kamera; Headset; Drucker; Scanner; SIM-Karte; SD-Karte; USB-Stick; Soundkarte; WLAN-Karte

### D30803_01 – Nenne eine Blume, die man im DACH-Raum häufig als Zierpflanze im Garten anpflanzt.
Granice: Gilt nur für Pflanzen, die vor allem wegen ihrer Blüten im Garten stehen; Bäume, Obst- und Beerensträucher, Gemüse und Kräuter zählen nicht.
Odgovori: Rose; Tulpe; Sonnenblume; Gänseblümchen; Narzisse; Lavendel; Dahlie; Pelargonie; Stiefmütterchen; Veilchen; Margerite; Lilie; Hortensie; Hyazinthe; Krokus; Schneeglöckchen; Pfingstrose; Phlox; Gladiole; Schwertlilie; Aster; Kornblume; Mohn; Rittersporn; Stockrose; Vergissmeinnicht; Löwenmaul; Petunie; Begonie; Fuchsie; Studentenblume; Sonnenhut; Glockenblume; Muskari; Taglilie; Ringelblume 🚀; Kapuzinerkresse 🚀; Christrose; Akelei; Fingerhut; Kosmee; Waldrebe; Märzenbecher

### D30804_01 – Nenne ein Möbelstück oder Bettzeug, das man in einem Schlafzimmer findet.
Granice: Nur Dinge, die typischerweise im Schlafzimmer stehen oder liegen; Dinge, die nur in Küche, Bad oder Wohnzimmer vorkommen, zählen nicht.
Odgovori: Bett; Kleiderschrank; Nachttisch; Kommode; Matratze; Lattenrost; Bettdecke; Kopfkissen; Bettlaken; Bettbezug; Himmelbett 🚀; Wasserbett; Frisiertisch; Wäschetruhe 🚀

### D30805_01 – Nenne eine Hausarbeit, die man regelmäßig zu Hause erledigt.
Granice: Gilt nur für wiederkehrende Arbeiten im eigenen Haushalt; einmalige Reparaturen, Arbeiten außer Haus und Hobbys zählen nicht.
Odgovori: Staubsaugen; Wischen; Bad putzen; Küche putzen; Geschirr spülen; Wäsche waschen; Wäsche aufhängen; Bügeln; Müll rausbringen; Betten machen; Staub wischen; Fenster putzen; Toilette putzen; Kochen; Einkaufen; Tisch decken; Kehren; Pflanzen gießen; Rasen mähen; Socken paaren 🚀; Kühlschrank abtauen 🚀

### D30902_01 – Nenne ein Fleischstück von Rind, Schwein oder Geflügel.
Granice: Nur benannte Teilstücke von Rind, Schwein oder Geflügel; keine Tiere, Gerichte, Wurstwaren, Zubereitungsarten wie Schnitzel oder Braten und keine allgemeinen Begriffe wie Fleisch.
Odgovori: Filet; Rumpsteak; Entrecôte; Roastbeef; Tafelspitz; Rinderbrust; Querrippe; Hohe Rippe; Kotelett; Schweinebauch; Schweinenacken; Schweineschulter; Schweinelende; Eisbein; Haxe; Hähnchenkeule; Hühnerbrust; Hähnchenflügel; Putenbrust; Putenkeule; Zwerchried 🚀; Nierstück 🚀

### D30903_01 – Nenne ein Gericht, das man an Imbissständen oder zum Mitnehmen kaufen kann.
Granice: Gilt für Speisen, die typischerweise an Ständen oder in Take-away-Läden verkauft und unterwegs gegessen werden; Würste und Kartoffelgerichte zählen nicht.
Odgovori: Döner; Pizza; Falafel; Gyros; Sushi; Brezel; Gyros-Wrap; Fischbrötchen; Backfisch; Waffel; Frühlingsrolle; Crêpe; Schnitzelsemmel 🚀; Lahmacun 🚀

### D31002_01 – Nenne ein Automodell aus früherer Zeit, das heute nicht mehr gebaut wird, aber in Deutschland, Österreich oder der Schweiz verkauft wurde.
Granice: Zählt ist ein Modellname (nicht nur die Marke) eines Pkw oder Kleinbusses, der heute nicht mehr produziert wird; aktuelle Modelle und bloße Markennamen zählen nicht.
Odgovori: VW Käfer; VW Bulli; Trabant; Wartburg; Opel Manta; Opel Kadett; Ford Capri; Ford Taunus; BMW 2002; Porsche 356; Mercedes-Benz 190 SL; Opel GT; Ford Escort; VW Golf I; Borgward Isabella; Goggomobil 🚀; NSU Ro 80 🚀

### D31004_01 – Nenne einen Pannendienst, einen Automobilclub oder eine Autovermietung, die im DACH-Raum Kunden hat.
Granice: Zählt sind Pannenhilfsdienste, Automobilclubs und Autovermietungen mit Angebot in mindestens einem Land der Region (AT, CH, DE, LI). Zählt nicht sind Automarken, Versicherungen allgemein und Vergleichsportale.
Odgovori: ADAC; ÖAMTC; TCS; ARBÖ; AvD 🚀; Sixt; Europcar; Hertz; Avis; Enterprise; Budget; Buchbinder 🚀

### D31006_01 – Nenne eine Marke für Kopfhörer oder Lautsprecher, die man im DACH-Raum kaufen kann.
Granice: Nur Markennamen für Kopfhörer oder Lautsprecher (Hi-Fi, Heimkino, Bluetooth, In-Ear); keine Fernseher, keine Smartphones, keine Modellnamen.
Sumnjivo: preklapanje 0.30
Odgovori: Sony; Bose; JBL; Sennheiser; Beats; Bang & Olufsen; Jabra; Marshall; Harman Kardon; Technics; Yamaha; Teufel 🚀; Canton; Logitech; Philips; Audio-Technica; Shure; beyerdynamic; Nubert 🚀; Dali; Klipsch; Denon; Pioneer; Onkyo; Quad; Creative; Razer; Hama; Anker; Xiaomi; Huawei; Samsung; Apple; Panasonic

### D31202_01 – Nenne Unterwäsche- und Nachtwäschestücke.
Granice: Gemeint sind Kleidungsstücke, die man unter der Alltagskleidung trägt oder zum Schlafen anzieht; Socken, Schuhe und Oberbekleidung zählen nicht.
Odgovori: Unterhose; Slip; Boxershorts; Unterhemd; BH; Strumpfhose; Pyjama; Nachthemd; Tanga; Body; Korsett; Miederhose; Babydoll; Negligé; Unterrock; Schlafshirt; Thermounterwäsche; Unterkleid; Nachtmütze 🚀; Strapse 🚀
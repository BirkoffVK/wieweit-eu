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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1901_01 – Nenne eine Stadt, in der Olympische Sommer- oder Winterspiele stattgefunden haben.
Granice: Nur Städte, die Gastgeber der Spiele waren; Bewerbungen und Austragungsorte außerhalb der Stadt zählen nicht.
Odgovori: Athen; Peking; London; Paris; Rio de Janeiro; Tokio; Berlin; München; Los Angeles; Rom; Moskau; Sydney; Barcelona; Atlanta; Seoul; Amsterdam; Helsinki; Mexiko-Stadt; Montreal; Melbourne; Stockholm; Antwerpen; Innsbruck; St. Moritz; Garmisch-Partenkirchen; Sotschi; Vancouver; Turin; Salt Lake City; Nagano; Sapporo; Calgary; Oslo; Sarajevo; Albertville; Lillehammer; Chamonix; Cortina d'Ampezzo; Grenoble; Lake Placid; Squaw Valley 🚀; St. Louis 🚀

### K1904_01 – Name Arten von Orten, an denen man in DACH schwimmen geht.
Granice: Nur Ortstypen wie Hallenbad oder See, keine einzelnen benannten Bäder, Seen oder Städte; keine Meere, da diese nicht zu DACH gehören.
Odgovori: Freibad; Hallenbad; See; Baggersee; Fluss; Schwimmteich 🚀; Thermalbad; Stausee 🚀; Strandbad; Erlebnisbad; Waldbad; Badeschiff; Sole-Bad

### K1904_02 – Name Dinge, die man beim Schwimmen oder Baden am Becken, See oder Strand benutzt.
Granice: Gegenstände zum Schwimmen, Baden oder Liegen; keine Kleidung, keine Speisen und Getränke.
Odgovori: Schwimmbrille; Badekappe; Schwimmbrett; Schwimmnudel; Schwimmflügel; Schwimmring; Luftmatratze; Badetuch; Sonnenschirm; Liegestuhl; Strandkorb; Strandmuschel 🚀; Badelatschen; Sonnencreme; Wasserball; Nasenklammer 🚀; Ohrstöpsel; Schwimmgürtel; Schließfach

### K1906_01 – Nenne einen Radprofi aus Deutschland, Österreich oder der Schweiz, der bei der Tour de France gefahren ist.
Granice: Zählt jeder Fahrer mit deutscher, österreichischer oder Schweizer Staatsangehörigkeit, der mindestens eine Tour de France bestritten hat (Teilnahme, Etappensieg oder Gesamtsieg). Fahrer anderer Nationalität zählen nicht.
Odgovori: Jan Ullrich; Erik Zabel; Jens Voigt; Fabian Cancellara; Marcel Kittel 🚀; André Greipel; Tony Martin; Ferdi Kübler; Rudi Altig; Rolf Aldag; Georg Totschnig; Bernhard Eisel; Hugo Koblet 🚀

### K2001_02 – Nenne einen Fisch, der frei in Flüssen, Seen oder im Meer lebt.
Granice: Nur wildlebende Fischarten in Flüssen, Seen oder im Meer; Aquarienfische zählen nicht.
Odgovori: Bachforelle; Flussbarsch; Hecht; Aal; Zander; Hering; Dorsch; Seezunge; Äsche; Renke; Seesaibling; Scholle; Flunder; Rotauge; Brassen; Meerforelle; Steinbutt; Stint; Huchen 🚀; Groppe 🚀

### K2003_01 – Nenne einen Wasservogel, der auf Seen, Flüssen oder Teichen in Deutschland, Österreich, der Schweiz oder Liechtenstein lebt.
Granice: Zählt jeder frei lebende Vogel, der dort schwimmt, taucht oder Nahrung sucht bzw. brütet; Meeresvögel und Zoo- oder Haustiere zählen nicht.
Odgovori: Stockente; Höckerschwan; Graugans; Graureiher; Blässhuhn; Kanadagans; Haubentaucher; Lachmöwe; Kormoran; Gänsesäger; Reiherente; Teichhuhn; Zwergtaucher; Tafelente; Silberreiher; Rohrdommel 🚀; Rothalstaucher 🚀

### K2003_02 – Nenne einen frei lebenden Vogel mit auffallend bunter Färbung, der in Deutschland, Österreich, der Schweiz oder Liechtenstein vorkommt.
Granice: Zählt jeder wild lebende Vogel mit leuchtenden Farben im Gefieder; Zoo-, Ziervögel und Haustiere zählen nicht.
Odgovori: Eisvogel; Blaumeise; Stieglitz; Rotkehlchen; Kohlmeise; Pirol; Gimpel; Grünfink; Wiedehopf 🚀; Buchfink; Gartenrotschwanz; Grünspecht; Bergstelze; Bienenfresser 🚀

### K2005_01 – Nenne einen Tagfalter oder Nachtfalter, der in Deutschland, Österreich, der Schweiz oder Liechtenstein heimisch ist.
Granice: Gilt nur für Schmetterlinge mit üblichem deutschem Namen, die dort wild vorkommen; keine Raupen, keine Tropenarten.
Odgovori: Kleiner Fuchs; Tagpfauenauge; Zitronenfalter; Kohlweißling; Admiral; Schwalbenschwanz; Distelfalter; Taubenschwänzchen; Trauermantel; Aurorafalter; Kleidermotte; Apollofalter 🚀; Nachtkerzenschwärmer 🚀; C-Falter; Ochsenauge; Schachbrett; Kaisermantel; Abendpfauenauge; Ligusterschwärmer; Großes Nachtpfauenauge; Brauner Bär; Schwammspinner; Eichenprozessionsspinner; Schillerfalter; Segelfalter; Mondvogel; Totenkopfschwärmer; Wolfsmilchschwärmer; Hauhechel-Bläuling; Mauerfuchs; Großer Eisvogel; Kleiner Eisvogel; Mehlmotte

### K2006_01 – Nenne eine Pferde- oder Ponyrasse.
Granice: Jede Rasse zählt, die im DACH-Raum bekannt ist; Kreuzungen, Farben, Sportpferde-Kategorien und einzelne Pferdenamen zählen nicht.
Odgovori: Haflinger; Lipizzaner; Islandpferd; Shetlandpony; Noriker; Trakehner; Hannoveraner; Oldenburger; Westfale; Holsteiner; Friese; Vollblutaraber; Quarter Horse; Appaloosa; Mustang; Andalusier; Lusitano; Camargue-Pferd; Welsh Pony; Connemara-Pony; Dartmoorpony; New-Forest-Pony; Fjordpferd; Shire Horse; Clydesdale; Percheron; Ardenner; Schwarzwälder Kaltblut; Rheinisch-Deutsches Kaltblut; Süddeutsches Kaltblut; Schleswiger Kaltblut; Dülmener Wildpferd 🚀; Senner Pferd 🚀; Paso Fino

### K2101_01 – Nenne einen Baum, der in DACH Früchte trägt, die man essen kann.
Granice: Zählt nur Bäume mit essbarem Obst; Beerensträucher und Nussbäume zählen nicht.
Odgovori: Apfelbaum; Birnbaum; Kirschbaum; Weichsel; Zwetschgenbaum; Mirabelle; Marille; Pfirsichbaum; Quitte; Feigenbaum; Maulbeerbaum; Mispel 🚀; Speierling 🚀

### K2102_01 – Nenne eine Wildpflanze, die auf Äckern, an Wegrändern oder in Gärten von selbst wächst.
Granice: Gemeint sind Unkräuter und Wildkräuter, die ohne Aussaat auftreten. Nicht gemeint sind gezielt gepflanzte Zierpflanzen, Kulturpflanzen, Bäume und Sträucher.
Odgovori: Löwenzahn; Gänseblümchen; Brennnessel; Breitwegerich; Klatschmohn; Kornblume; Echte Kamille; Giersch; Vogelmiere; Quecke; Ackerwinde; Huflattich; Schöllkraut; Wegwarte; Ampfer; Acker-Kratzdistel; Vogelknöterich; Rainfarn; Rote Taubnessel; Ackerschachtelhalm; Scharfer Hahnenfuß; Wildes Stiefmütterchen; Gundelrebe 🚀; Hirtentäschel 🚀; Weißer Gänsefuß; Ackerminze; Ackerschmalwand

### K2104_01 – Name eine Kakteen- oder Sukkulentenart, die man in Deutschland, Österreich, der Schweiz oder Liechtenstein als Zimmerpflanze hält.
Granice: Gattung oder Art von Kakteen oder anderen Sukkulenten (Pflanzen mit dicken, Wasser speichernden Blättern oder Stämmen); Pflanzen ohne solche Speicherorgane zählen nicht.
Odgovori: Weihnachtskaktus; Aloe vera; Geldbaum; Agave; Feigenkaktus; Osterkaktus; Kalanchoe; Goldkugelkaktus; Mammillarie; Hauswurz; Echeverie; Haworthie; Christusdorn; Fetthenne; Lebende Steine 🚀; Stapelie 🚀

### K2105_01 – Nenne eine Hülsenfrucht oder Saat, die in DACH als Lebensmittel angebaut wird.
Granice: Hülsenfrüchte (z. B. Linsen, Erbsen, Bohnen) und Saaten für Nahrung oder Speiseöl (z. B. Sonnenblume, Raps); Getreide zählt nicht, ebenso wenig Gemüse, Nüsse oder Obst.
Sumnjivo: preklapanje 0.40
Odgovori: Linse; Erbse; Ackerbohne; Gartenbohne; Sojabohne; Sonnenblume; Raps; Lein; Mohn 🚀; Kürbiskern 🚀

### K2106_01 – Nenne einen Strauch, der in Gärten oder als Hecke gepflanzt wird.
Granice: Sträucher, die in DACH gezielt als Hecke oder Zierstrauch in Gärten, Vorgärten und Parks gepflanzt werden; keine Bäume, keine Kräuter.
Odgovori: Flieder; Forsythie; Buchsbaum; Liguster; Hortensie; Rhododendron; Rose; Kirschlorbeer; Gewöhnlicher Schneeball; Weigelie; Feuerdorn; Berberitze; Spierstrauch; Pfeifenstrauch 🚀; Zierquitte 🚀

### K2202_01 – Nenne einen Astronomen oder Raumfahrer, der in Deutschland, Österreich, der Schweiz oder Liechtenstein geboren wurde oder dort gearbeitet hat.
Granice: Nur Personen (keine Missionen, Institute oder Raumfahrzeuge); Herkunft oder Wirkungsort muss im DACH-Raum liegen.
Odgovori: Johannes Kepler; Wernher von Braun; Sigmund Jähn; Alexander Gerst; Hermann Oberth; Karl Schwarzschild; Franz Viehböck; Ulrich Walter; Thomas Reiter; Fritz Zwicky 🚀; Johann Palisa; Johann Franz Encke; Johann Georg Palitzsch 🚀; Peter Apian; Georg Joachim Rheticus; Christoph Scheiner; Max Valier

### K2203_01 – Nenne ein Messgerät, mit dem man eine Größe misst.
Granice: Gerät zum Messen einer Größe (Länge, Temperatur, Gewicht, Zeit, Druck usw.); keine Einheiten, keine Messverfahren, keine Apps oder Software.
Odgovori: Thermometer; Waage; Lineal; Maßband; Zollstock; Uhr; Stoppuhr; Kompass; Wasserwaage; Messbecher; Messschieber; Mikrometerschraube; Barometer; Hygrometer; Regenmesser; Anemometer; Manometer; Tachometer; Blitzer; Stromzähler; Gaszähler; Wasserzähler; Blutdruckmessgerät; Blutzuckermessgerät; Schrittzähler; Pulsmesser; Geigerzähler; Voltmeter; Amperemeter; Multimeter; Seismograf; Sanduhr 🚀; Eieruhr 🚀

### K2204_01 – Nenne einen Nobelpreisträger, den man im DACH-Raum kennt.
Granice: Gilt für jede Person mit einem Nobelpreis (beliebige Kategorie, Nationalität und Jahr), die im DACH-Raum bekannt ist. Nur den Namen einer Person nennen; Nominierte ohne Preis und Institutionen zählen nicht.
Odgovori: Albert Einstein; Marie Curie; Wilhelm Conrad Röntgen; Max Planck; Hermann Hesse; Thomas Mann; Heinrich Böll; Günter Grass; Willy Brandt; Nelson Mandela; Martin Luther King; Mutter Teresa; Barack Obama; Malala Yousafzai; Ernest Hemingway; Bob Dylan 🚀; Werner Heisenberg; Erwin Schrödinger; Wolfgang Pauli; Peter Handke; Elfriede Jelinek; Herta Müller; Albert Schweitzer; Bertha von Suttner; Karl von Frisch 🚀; Konrad Lorenz; Friedrich Hayek; Gabriel García Márquez; Henry Kissinger; Paul Ehrlich; Emil von Behring; Fritz Haber; Max Born; Gustav Stresemann; Carl von Ossietzky; Gerhart Hauptmann; Hans Krebs; Carl Bosch; Gerhard Domagk; Karl Landsteiner; Gerhard Ertl; Stefan Hell; Klaus von Klitzing; Paul Hermann Müller; Nelly Sachs; Theodor Mommsen; Ludwig Quidde; Richard Willstätter; Rudolf Mössbauer; Heinrich Rohrer; Otto Warburg; Hans Spemann; Robert Bárány; Eric Kandel; Walter Kohn; Wolfgang Paul; Richard Kuhn

### K2205_01 – Name eine Naturkatastrophe, die in Deutschland, Österreich, der Schweiz oder Liechtenstein passiert ist.
Granice: Benannte Ereignisse (Ort/Jahr) oder Katastrophentypen, die in DACH vorkamen; keine Stürme/Orkane (eigene Frage), keine Ereignisse nur außerhalb DACH.
Odgovori: Ahrtal-Flut 2021; Elbe-Hochwasser 2002; Hochwasser; Lawine; Sturmflut 1962; Hitzesommer 2003; Erdbeben; Lawinenunglück von Galtür 1999; Basler Erdbeben 1356; Donauhochwasser 2013; Erdbeben von Albstadt 1978; Bergsturz von Goldau 1806 🚀; Murenabgang 🚀

### K2205_02 – Name einen benannten Wind oder Sturm, der in Deutschland, Österreich, der Schweiz oder Liechtenstein auftritt oder aufgetreten ist.
Granice: Regionale Windnamen, die in DACH wehen, oder Sturmnamen, die in DACH-Wetterberichten vorkamen; keine Winde, die nur außerhalb DACH bekannt sind.
Sumnjivo: malo odgovora (9)
Odgovori: Föhn; Bise; Orkan Kyrill (2007); Orkan Lothar (1999); Orkan Friederike (2018); Orkan Xaver (2013); Sturm Burglind (2018); Sturm Vivian (1990) 🚀; Sturm Wiebke (1990) 🚀

### K2206_01 – Name eine flache geometrische Form (2D), auch eine Alltagsform wie Herz oder Stern.
Granice: Nur ebene Figuren (2D) zählen, keine Körper wie Würfel, Kugel oder Zylinder; auch Formen ohne mathematische Fachbegriffe sind erlaubt, Punkte und Linien nicht.
Sumnjivo: preklapanje 0.33
Odgovori: Kreis; Dreieck; Quadrat; Rechteck; Raute; Parallelogramm; Trapez; Drachenviereck; Fünfeck; Sechseck; Achteck; Oval; Ellipse; Halbkreis; Stern; Herz; Kreuz; Halbmond; Sichel 🚀; Kleeblatt 🚀; Pfeil
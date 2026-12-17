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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0301_02 – Name einen Straßentunnel in Deutschland, Österreich oder der Schweiz, den Autos benutzen.
Granice: Gemeint sind benannte Straßentunnel für Autos, auch Berg- oder Unterwassertunnel, in Deutschland, Österreich oder der Schweiz. Eisenbahntunnel und Tunnel ohne eigenen Namen zählen nicht.
Odgovori: Gotthard-Straßentunnel; Elbtunnel; Arlbergtunnel; Tauerntunnel; Felbertauerntunnel; Plabutschtunnel; Pfändertunnel; San-Bernardino-Tunnel; Katschbergtunnel; Gleinalmtunnel; Rennsteigtunnel; Belchentunnel; Seelisbergtunnel 🚀; Lübecker Herrentunnel 🚀; Rostocker Warnowtunnel

### K0302_01 – Nenne ein Bauteil oder eine Ausstattung eines Zuges (Wagen oder Lok), innen oder außen.
Granice: Zählt jedes Teil oder jede Ausstattung eines Zugs oder Wagens, innen oder außen. Zählt nicht: ganze Zugtypen oder Fahrzeugnamen wie ICE oder Railjet.
Odgovori: Fenster; Sitz; Toilette; Notbremse; Tisch; Gepäckablage; Stromabnehmer; Puffer; Kupplung; Schiebetür; Steckdose; Türgriff; Drehgestell; Bremsscheibe; Führerstand; Scheibenwischer; Trittstufe; Fahrradstellplatz; Klimaanlage; Zuganzeige; Notfallhammer 🚀; Sandstreuer 🚀

### K0302_02 – Nenne eine Berg- oder Touristenbahn im DACH-Raum, die als benannte Strecke oder benannter Zug bekannt ist.
Granice: Zählt benannte Bergbahnen, Zahnradbahnen, Museums- und Traditionsbahnen sowie touristische Zugnamen. Zählt nicht: Seilbahnen, Standseilbahnen und einzelne Bahnhöfe.
Odgovori: Glacier Express; Bernina-Express; Semmeringbahn; Rasender Roland; Gornergratbahn; Jungfraubahn; Pilatusbahn; Rigi-Bahn; Zugspitzbahn; Wengernalpbahn; Brockenbahn; Zillertalbahn; Mariazellerbahn; Albulabahn; Schafbergbahn 🚀; Stubaitalbahn; Schynige-Platte-Bahn; Achenseebahn; Weißeritztalbahn; Brienz-Rothorn-Bahn 🚀

### K0303_01 – Name eine Automarke, deren Personenwagen in Deutschland, Österreich, der Schweiz oder Liechtenstein verkauft werden.
Granice: Nur Pkw-Marken; Lkw, Busse, Motorräder und Zubehör zählen nicht; Konzernmarken wie Skoda oder Cupra zählen einzeln.
Odgovori: Volkswagen; BMW; Mercedes-Benz; Audi; Opel; Ford; Skoda; Seat; Cupra; Porsche; Toyota; Honda; Mazda; Hyundai; Kia; Renault; Dacia; Peugeot; Citroën; Fiat; Alfa Romeo; Lancia; Volvo; Tesla; BYD; MG; Nissan; Suzuki; Subaru; Mitsubishi; Lexus; Mini; Smart 🚀; Jeep; Land Rover; Jaguar; Ferrari; Lamborghini; Maserati; Bentley; Rolls-Royce; Aston Martin; Bugatti 🚀; Chevrolet; Cadillac; Dodge; Lada

### K0303_02 – Name ein Verhalten am Steuer, für das man in Deutschland, Österreich oder der Schweiz eine Strafe bekommen oder angehalten werden kann.
Granice: Verhalten während der Fahrt; Parkverstöße und technische Mängel am Fahrzeug zählen nicht.
Odgovori: Geschwindigkeitsüberschreitung; Handy am Steuer; Rote Ampel überfahren; Alkohol am Steuer; Drogen am Steuer; Verbotenes Überholen; Drängeln; Zu geringer Sicherheitsabstand; Nicht angelegter Sicherheitsgurt; Vorfahrt missachtet; Stoppschild missachtet; Falsches Abbiegen; Blinker vergessen; Rettungsgasse nicht gebildet; Geisterfahrt; Fahren ohne Licht bei Dunkelheit; Fahren ohne Fahrerlaubnis; Fahren auf dem Standstreifen; Schlangenlinien fahren; Einfahrt in Umweltzone ohne Plakette 🚀; Fahren ohne Autobahnvignette 🚀

### K0304_01 – Name einen Ort oder eine Einrichtung im Terminal eines Flughafens, die Reisende vor oder nach dem Flug nutzen.
Granice: Nur Bereiche, Schalter oder Services innerhalb des Terminalgebäudes; keine Flugzeuge, Transportmittel oder Dokumente.
Odgovori: Check-in; Sicherheitskontrolle; Passkontrolle; Gepäckausgabe; Gate; Duty-free-Shop; Lounge; Abflugtafel; Wartehalle; Gepäckaufgabe; Zoll; Informationsschalter; Toiletten; Mietwagenschalter; Geldautomat; Fundbüro 🚀; Gebetsraum 🚀

### K0304_02 – Name eine Fluggesellschaft, die Flüge in die Region DACH anbietet oder innerhalb der Region fliegt.
Granice: Fluggesellschaften mit regelmäßigen Passagierflügen von, nach oder innerhalb von AT, CH, DE oder LI; Billigairlines zählen mit; Flughäfen und Flugzeugtypen zählen nicht.
Odgovori: Lufthansa; Swiss; Austrian Airlines; Eurowings; Condor; Ryanair; easyJet; Wizz Air; Edelweiss; Discover Airlines; Helvetic 🚀; SunExpress 🚀; Turkish Airlines; Emirates; Qatar Airways; British Airways; Air France; KLM; Brussels Airlines; LOT; SAS; Finnair; Norwegian; Delta Air Lines; United Airlines; Aegean Airlines; Pegasus Airlines; Air Serbia; Air Dolomiti

### K0305_01 – Name einen Gegenstand, den Fahrgäste in Bus oder Straßenbahn mitnehmen dürfen.
Granice: Gegenstände, die man als Fahrgast selbst mitführt oder mitbringt (Gepäck, Tiere, Instrumente, Hilfsmittel); Fahrkarten und Ausweise zählen nicht.
Odgovori: Koffer; Kinderwagen; Rucksack; Einkaufstasche; Hund; Fahrrad; Rollstuhl; Regenschirm; Blumenstrauß; Gitarre; Rollator; Ski; Snowboard; Katze 🚀; Kontrabass 🚀

### K0401_01 – Nenne einen Stausee im DACH-Raum.
Granice: Künstlich durch eine Staumauer oder einen Damm aufgestauter See; natürliche Seen zählen nicht.
Odgovori: Edersee; Möhnesee; Schluchsee 🚀; Forggensee; Rursee; Sihlsee 🚀; Grimselsee; Sylvensteinsee; Wienerwaldsee; Bleilochtalsperre; Silvrettasee; Zervreilasee; Schlegeisspeicher; Lac de Moiry; Gepatsch-Stausee; Kopssee

### K0402_02 – Name eine Schlucht, Klamm oder Tropfsteinhöhle im DACH-Raum, die Touristen besuchen.
Granice: Natürliche Schluchten, Klammen und Höhlen, die man besichtigen oder durchwandern kann; künstliche Tunnel, Stollen und Bergwerke zählen nicht.
Odgovori: Via Mala; Aareschlucht; Partnachklamm; Höllentalklamm; Breitachklamm; Eisriesenwelt; Dachstein-Mammuthöhle; Hermannshöhle; Beatushöhlen; Ruinaulta; Liechtensteinklamm; Wimbachklamm; Taminaschlucht 🚀; Lurgrotte 🚀; Hölloch; Dechenhöhle; Charlottenhöhle; Baumannshöhle; Hohle Fels

### K0403_02 – Nenne eine Halbinsel oder ein Kap in Deutschland, Österreich, der Schweiz oder Liechtenstein.
Granice: Nur Halbinseln und Kaps mit eigenem Namen. Keine Inseln, keine Orte und keine Küsten oder Seen allein.
Odgovori: Kap Arkona; Jasmund; Darß; Zingst; Eiderstedt; Fischland; Wittow; Mönchgut; Priwall; Höri; Au 🚀; Holnis 🚀

### K0404_02 – Nenne ein Tal im DACH-Raum.
Granice: Benannte Täler und Flusstäler zählen; ganze Regionen oder Gebirgszüge zählen nicht.
Odgovori: Rheintal; Inntal; Ötztal; Zillertal; Engadin; Montafon; Emmental; Stubaital; Lechtal; Ennstal; Mosel; Neckartal; Donautal; Lötschental 🚀; Ammertal 🚀

### K0405_01 – Nenne eine wildlebende Tierart, die in DACH als bedroht gilt oder streng geschützt ist.
Granice: Nur wildlebende Tiere, die als bedroht oder streng geschützt gelten; keine Haus-, Nutz- oder Heimtiere; keine Pflanzen.
Sumnjivo: preklapanje 0.33
Odgovori: Wolf; Luchs; Braunbär; Fischotter; Wanderfalke; Seeadler; Bartgeier; Uhu; Feldhamster 🚀; Kreuzotter 🚀; Mopsfledermaus; Gelbbauchunke

### K0405_02 – Nenne einen Naturpark oder ein Biosphärenreservat in DACH, der bzw. das kein Nationalpark ist.
Granice: Nur benannte Naturparks, Biosphärenreservate und Biosphärenparks in DACH; keine Nationalparks, keine einzelnen Naturschutzgebiete.
Odgovori: Biosphärenreservat Spreewald 🚀; Naturpark Lüneburger Heide; Naturpark Schönbuch; Naturpark Altmühltal; Naturpark Pfälzerwald; Naturpark Spessart; Naturpark Thüringer Wald; Naturpark Harz; Biosphärenreservat Rhön; Biosphärengebiet Schwarzwald; Biosphärengebiet Schwäbische Alb; Biosphärenpark Wienerwald; Naturpark Weinviertel; Biosphärenpark Großes Walsertal; Biosphärenpark Nockberge; Biosphäre Entlebuch 🚀; Naturpark Gantrisch; Parc Ela; Jurapark Aargau; Naturpark Pfyn-Finges

### K0406_02 – Nenne eine bekannte Brücke über einen Fluss in der DACH-Region.
Granice: Nur benannte, bekannte Brücken, die einen Fluss überqueren; der Fluss kann überall in der DACH-Region liegen. Talbrücken und Brücken über Straßen oder Bahnlinien zählen nicht.
Sumnjivo: preklapanje 0.42
Odgovori: Alte Brücke; Augustusbrücke; Oberbaumbrücke; Hohenzollernbrücke; Mittlere Brücke; Reichsbrücke; Theodor-Heuss-Brücke; Deutzer Brücke; Mont-Blanc-Brücke; Blaues Wunder 🚀; Holzbrücke Bad Säckingen 🚀; Nibelungenbrücke

### K0502_01 – Name eine europäische Stadt außerhalb des DACH-Raums, die sich für einen Wochenend-Städtetrip anbietet.
Granice: Nur Städte in Europa, die nicht in Deutschland, Österreich, der Schweiz oder Liechtenstein liegen. Keine Länder, keine Regionen, keine Städte aus DACH-Ländern.
Odgovori: Paris; London; Rom; Barcelona; Venedig; Amsterdam; Prag; Budapest; Florenz; Mailand; Lissabon; Madrid; Kopenhagen; Brüssel; Athen; Krakau; Warschau; Dublin; Edinburgh; Stockholm; Oslo; Porto; Nizza; Neapel; Verona; Brügge; Sevilla; Granada; Dubrovnik; Bologna; Helsinki; Reykjavík; Tallinn; Riga; Bratislava; Zagreb; Antwerpen; Lyon; Marseille; Valencia; Málaga; Luxemburg; Ljubljana 🚀; Valletta 🚀

### K0601_01 – Nenne ein Handwerkzeug für die Gartenarbeit.
Granice: Von Hand benutztes Gerät für Beet, Rasen oder Garten; keine Motorgeräte wie Rasenmäher, Motorsense oder Heckenschere mit Motor.
Odgovori: Spaten; Schaufel; Harke; Hacke; Gartenschere; Gießkanne; Heckenschere; Baumschere; Sense 🚀; Handschaufel; Grabgabel; Mistgabel; Sichel; Pflanzholz; Unkrautstecher 🚀; Kantenstecher

### K0602_02 – Nenne eine Maschine oder ein Fahrzeug aus der Landwirtschaft.
Granice: Fahrzeug oder Maschine, die auf einem Hof oder Feld eingesetzt wird (z. B. Traktor, Mähdrescher); keine Handgeräte wie Sense oder Heugabel.
Odgovori: Traktor; Mähdrescher; Pflug; Egge; Kreiselegge 🚀; Grubber; Scheibenegge; Melkroboter; Ladewagen; Miststreuer; Güllefass; Sämaschine; Feldhäcksler; Rundballenpresse; Heuwender; Schwader 🚀; Hoflader; Kartoffelroder; Rübenroder; Futtermischwagen; Mähwerk; Pflanzenschutzspritze; Düngerstreuer

### K0603_01 – Nenne einen Kleber, eine Füll- oder Spachtelmasse oder einen Dichtstoff, der auf dem Bau verwendet wird.
Granice: Zählt, wenn er zum Kleben, Füllen, Ausgleichen oder Abdichten von Bauteilen dient; keine Holzleime, keine Mineralien wie Gips oder Lehm und keine Haushaltsprodukte.
Odgovori: Silikon; Spachtelmasse; Fliesenkleber; Fugenmasse; Montageschaum; Acryldichtstoff; Parkettkleber; Tapetenkleister 🚀; Kontaktkleber; Ausgleichsmasse; Polyurethan-Kleber; Epoxidharzkleber; Butyl-Dichtstoff 🚀; Polysulfid-Dichtstoff

### K0603_02 – Nenne einen Dämm- oder Abdichtungsstoff, der Kälte, Hitze, Lärm oder Wasser vom Bau fernhält.
Granice: Zählt, wenn er überwiegend zum Dämmen (Wärme, Kälte, Schall) oder zum Abdichten gegen Wasser und Feuchte dient; keine Fenster, keine Werkzeuge und keine Naturbaustoffe wie Kork, Hanf oder Lehm.
Odgovori: Styropor; Mineralwolle; Steinwolle; Glaswolle; Bitumenbahn; PUR-Hartschaum; XPS; EPDM-Folie; Trittschalldämmung 🚀; PE-Folie; Abdichtungsschlämme; Flüssigfolie 🚀; Vakuumdämmung
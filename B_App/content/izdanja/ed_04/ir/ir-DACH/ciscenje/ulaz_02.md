# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga DACH

Igra: Interrail liga DACH – igrači iz regije (AT, CH, DE, LI); odgovori na njemačkom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na njemačkom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0802_01 – Nenne ein Lebensmittel, das man typischerweise in der Pfanne brät.
Granice: Nur Lebensmittel oder fertige Speisen als Zutat, keine ganzen Rezepte und keine Küchengeräte.
Osnovni popis: Spiegelei; Schnitzel; Rösti; Steak; Bratkartoffeln; Speck; Zwiebel; Champignon; Pfannkuchen; Frikadelle; Lachs; Garnele; Hähnchenbrust; Bratwurst; Tofu; Ananas; Blutwurst
Novi:
1. Omelett
2. Leberkäse
3. Kartoffelpuffer (Reibekuchen)
4. Fischstäbchen
5. Forelle
6. Zander
7. Scholle
8. Kotelett
9. Cordon bleu
10. Leber
11. Hackfleisch
12. Hackbällchen
13. Burger
14. Pfifferlinge
15. Zucchini
16. Paprika
17. Aubergine
18. Halloumi
19. Camembert
20. Kaiserschmarrn
21. Entrecôte
22. Rumpsteak
23. Putenschnitzel
24. Gemüse
25. Speckwürfel
26. Würstchen
27. Tintenfisch (Calamari)
28. Thunfisch
29. Seelachs
30. Crêpes
31. Fleischkäse
32. Schweinefilet
33. Gnocchi
34. Kässpätzle

### K0802_02 – Nenne ein Lebensmittel, das man in siedendem Wasser oder Brühe gart.
Granice: Nur einzelne Lebensmittel, die man typischerweise kochen oder ziehen lässt; keine fertigen Suppen, keine ganzen Rezepte.
Osnovni popis: Ei; Kartoffel; Nudel; Reis; Knödel; Spätzle; Würstchen; Gnocchi; Spargel; Karotte; Blumenkohl; Brokkoli; Rote Bete; Grüne Bohnen; Tafelspitz; Kutteln
Novi:
1. Hummer
2. Krebs
3. Miesmuscheln (Muscheln)
4. Rindfleisch
5. Suppenfleisch
6. Weißwurst
7. Bockwurst
8. Knackwurst
9. Leberknödel
10. Nockerl
11. Maultaschen
12. Ravioli
13. Tortellini
14. Maiskolben
15. Erbsen
16. Linsen
17. Bohnen
18. Kichererbsen
19. Couscous
20. Bulgur
21. Hirse
22. Graupen
23. Polenta
24. Kohlrabi
25. Rosenkohl
26. Sellerie
27. Rotkohl
28. Weißkohl
29. Spaghetti
30. Eiernudeln
31. Schupfnudeln
32. Kassler
33. Eisbein
34. Zunge
35. Suppenhuhn
36. Markknochen
37. Quinoa
38. Mangold

### K0803_01 – Nenne ein Tier, das man typischerweise in einem Garten im DACH-Raum antrifft.
Granice: Wildlebende Insekten, Spinnen, Schnecken, Würmer und andere Kleintiere, die im Garten leben oder regelmäßig dort auftauchen. Keine Haustiere (z. B. Hund, Katze, Kaninchen) und keine Nutztiere vom Bauernhof.
Osnovni popis: Marienkäfer; Ohrwurm; Regenwurm; Igel; Schnecke; Nacktschnecke; Weinbergschnecke; Spinne; Biene; Hummel; Ameise; Wespe; Hornisse; Schmetterling; Libelle; Erdkröte; Grasfrosch; Blindschleiche; Zauneidechse; Maulwurf; Feldmaus; Wühlmaus; Florfliege; Tausendfüßer; Kellerassel; Ameisenlöwe
Novi:
1. Mistkäfer
2. Maikäfer
3. Rosenkäfer
4. Laufkäfer
5. Hirschkäfer
6. Blattlaus
7. Raupe
8. Kohlweißling
9. Zitronenfalter
10. Tagpfauenauge
11. Admiral
12. Kleiner Fuchs
13. Distelfalter
14. Nachtfalter
15. Motte
16. Fliege
17. Schwebfliege
18. Mücke
19. Heuschrecke
20. Grashüpfer
21. Grille
22. Ohrenkneifer
23. Wanze
24. Stinkwanze
25. Feuerwanze
26. Zikade
27. Wolfsspinne
28. Weberknecht
29. Zecke
30. Rollassel
31. Wildbiene
32. Holzbiene
33. Mauerbiene
34. Erdhummel
35. Schlupfwespe
36. Rüsselkäfer
37. Teichmolch
38. Bergmolch
39. Teichfrosch
40. Laubfrosch
41. Ringelnatter
42. Siebenschläfer
43. Gartenschläfer
44. Haselmaus
45. Spitzmaus
46. Eichhörnchen
47. Fledermaus
48. Ratte
49. Blattwespe
50. Maulwurfsgrille
51. Kartoffelkäfer
52. Wasserläufer

### K0803_02 – Nenne einen Obstbaum oder Beerenstrauch, der im DACH-Raum im Garten angebaut wird.
Granice: Nur Pflanzen, die essbare Früchte tragen (Obstbäume, Obststräucher, Beerenpflanzen). Keine Gemüsepflanzen (z. B. Tomate, Gurke), keine Kräuter und keine Pilze.
Osnovni popis: Apfel; Birne; Kirsche; Zwetschge; Mirabelle; Reneklode; Aprikose; Pfirsich; Walnuss; Haselnuss; Himbeere; Brombeere; Johannisbeere; Stachelbeere; Erdbeere; Heidelbeere; Holunder; Quitte; Mispel; Sanddorn; Aronia; Felsenbirne; Kiwi; Feige; Maulbeere; Hagebutte
Novi:
1. Nektarine
2. Esskastanie (Marone)
3. Mandel
4. Preiselbeere
5. Jostabeere
6. Kulturheidelbeere
7. Taybeere
8. Kornelkirsche
9. Schlehe
10. Vogelkirsche
11. Japanische Quitte
12. Nashi
13. Kaki
14. Weinrebe (Weintraube)
15. Goji
16. Maibeere
17. Berberitze
18. Pekannuss
19. Rote Johannisbeere
20. Schwarze Johannisbeere

### K0804_01 – Nenne ein Möbelstück oder festes Einbauteil aus einer Küche oder einem Esszimmer.
Granice: Nur Möbel und feste Einbauteile (z. B. Schrank, Spüle, Arbeitsplatte, Sitzbank); keine Haushaltsgeräte wie Herd, Kühlschrank oder Geschirrspüler und keine Dekoration.
Osnovni popis: Esstisch; Küchenschrank; Unterschrank; Arbeitsplatte; Spüle; Stuhl; Eckbank; Anrichte; Vitrine; Geschirrschrank; Küchenzeile; Kücheninsel; Hochschrank; Küchenhocker; Buffet
Novi:
1. Küchentisch
2. Bank
3. Sitzbank
4. Hocker
5. Regal
6. Küchenregal
7. Wandregal
8. Wandschrank
9. Apothekerschrank
10. Eckschrank
11. Auszugsschrank
12. Vorratsschrank
13. Schublade
14. Tresen
15. Theke
16. Ausziehtisch
17. Klapptisch
18. Gewürzregal
19. Küchenwagen
20. Servierwagen
21. Schrankwand
22. Spülenunterschrank
23. Küchenbuffet
24. Hängeregal
25. Barwagen
26. Besteckschublade

### K0804_02 – Nenne eine Art von Lampe oder Leuchte, die man in Wohnungen oder Häusern findet.
Granice: Nur Lampen und Leuchten (z. B. Deckenleuchte, Stehlampe); keine einzelnen Leuchtmittel wie Glühbirnen oder LEDs, keine Taschenlampen und keine Lichterketten.
Osnovni popis: Deckenleuchte; Stehlampe; Tischlampe; Kronleuchter; Wandleuchte; Pendelleuchte; Leselampe; Nachttischlampe; Spot; Einbaustrahler; Lüster; Außenleuchte; Bodenleuchte; Deckenfluter; Lampion
Novi:
1. Schreibtischlampe
2. Hängelampe
3. Deckenstrahler
4. Schienenleuchte
5. Bogenlampe
6. Leuchtstofflampe (Neonröhre)
7. Wandfluter
8. Lavalampe
9. Salzkristalllampe
10. Nachtlicht
11. Schreibtischleuchte
12. Flurleuchte
13. Badleuchte
14. Spiegelleuchte
15. Küchenleuchte
16. Unterbauleuchte
17. Downlight
18. Solarleuchte
19. Petroleumlampe
20. Öllampe
21. Tiffany-Lampe
22. Papierlampe
23. Kugellampe
24. Wandstrahler
25. Feuchtraumleuchte
26. Arbeitsleuchte
27. Architektenlampe
28. Klemmlampe (Klemmleuchte)
29. Laterne
30. Flurlampe

### K0805_01 – Nenne einen Gegenstand, den man im Haushalt in Mülleimer oder Recyclingtonne wirft.
Granice: Nur konkrete Gegenstände, die weggeworfen oder recycelt werden (Müll, Verpackungen, Papier, Glas, Metall); keine Stoffe, Batterien, Elektrogeräte oder Orte.
Osnovni popis: Zeitung; Plastikflasche; Getränkedose; Glasflasche; Joghurtbecher; Karton; Konservendose; Eierkarton; Alufolie; Bananenschale; Windel; Zigarettenkippe; Tetrapak; Kronkorken; Kassenbon
Novi:
1. Papier
2. Verpackung
3. Flasche
4. Pizzakarton
5. Milchkarton
6. Zeitschrift
7. Prospekt
8. Werbung
9. Briefumschlag
10. Papiertüte
11. Plastiktüte
12. Einwegbecher
13. Kaffeebecher
14. Pappbecher
15. Strohhalm
16. Plastikbesteck
17. Pappteller
18. Taschentuch
19. Küchenpapier
20. Serviette
21. Teebeutel
22. Kaffeesatz
23. Eierschale
24. Apfelbutzen
25. Kartoffelschale
26. Essensreste
27. Frischhaltefolie
28. Chipstüte
29. Plastikbecher
30. Marmeladenglas
31. Gurkenglas
32. Weinflasche
33. Bierflasche
34. Schraubverschluss
35. Staubsaugerbeutel
36. Kaugummi
37. Wattestäbchen
38. Feuchttuch
39. Styropor
40. Flaschendeckel
41. Pfandflasche
42. Bonbonpapier
43. Aluschale
44. Kaffeekapsel
45. Spraydose
46. Zahnpastatube
47. Schuhkarton
48. Pappe
49. Schachtel

### K0901_01 – Nenne ein Lebensmittel oder Getränk, das man in mindestens zwei DACH-Ländern zum Frühstück isst oder trinkt.
Granice: Nur Frühstücksspeisen und -getränke. Keine Brotsorten, Semmeln, Gipfel oder andere Backwaren; keine Gerichte, die nur am Mittag oder Abend üblich sind.
Osnovni popis: Müsli; Birchermüesli; Joghurt; Rührei; Spiegelei; Gekochtes Ei; Marmelade; Honig; Butter; Käse; Aufschnitt; Kaffee; Milchkaffee; Melange; Tee; Kakao; Orangensaft; Milch; Haferbrei; Cornflakes; Obstsalat; Quark
Novi:
1. Nutella
2. Frischkäse
3. Wurst
4. Schinken
5. Salami
6. Leberwurst
7. Fruchtjoghurt
8. Naturjoghurt
9. Skyr
10. Früchtetee
11. Kräutertee
12. Schwarztee
13. Cappuccino
14. Espresso
15. Latte Macchiato
16. Filterkaffee
17. Apfelsaft
18. Saft
19. Smoothie
20. Ovomaltine
21. Granola
22. Frühstücksflocken
23. Haferflocken
24. Pancakes
25. Pfannkuchen
26. Obst
27. Banane
28. Apfel
29. Camembert
30. Gouda
31. Emmentaler
32. Bergkäse
33. Tomate
34. Gurke
35. Paprika
36. Erdnussbutter
37. Ahornsirup
38. Kefir
39. Buttermilch
40. Hüttenkäse
41. Speck
42. Bacon

### K0904_01 – Nenne eine tropische oder exotische Frucht, die in Supermärkten in Deutschland, Österreich, der Schweiz oder Liechtenstein verkauft wird.
Granice: Gemeint sind Früchte, die importiert werden oder aus warmen Klimazonen stammen. Äpfel, Birnen, Beeren und andere heimische Obstsorten zählen nicht.
Osnovni popis: Banane; Ananas; Mango; Avocado; Kiwi; Orange; Kokosnuss; Papaya; Granatapfel; Maracuja; Litschi; Drachenfrucht; Guave; Physalis; Kaki; Feige; Sternfrucht; Jackfruit
Novi:
1. Zitrone
2. Limette
3. Mandarine
4. Clementine
5. Grapefruit
6. Pampelmuse
7. Pomelo
8. Blutorange
9. Kumquat
10. Wassermelone
11. Honigmelone
12. Melone
13. Rambutan
14. Mangostan
15. Durian
16. Cherimoya
17. Tamarillo
18. Kaktusfeige
19. Kiwano
20. Granadilla
21. Longan
22. Kochbanane
23. Dattel
24. Tamarinde
25. Yuzu
26. Carambola
27. Brotfrucht
28. Cantaloupe

### K0905_01 – Nenne eine Marke eines alkoholfreien Softdrinks (Cola, Limonade, Eistee, Energydrink), der im DACH-Raum verkauft wird. Nur der Markenname zählt, keine Sorte oder Geschmacksrichtung; Mineralwasser und Säfte zählen nicht.
Granice: 
Osnovni popis: Coca-Cola; Fanta; Sprite; Pepsi; Red Bull; Capri-Sun; Almdudler; Rivella; Sinalco; Schweppes; Mezzo Mix; Spezi; Lipton Ice Tea; Club-Mate; Oasis; Orangina; Vivi Kola; Bionade
Novi:
1. Dr Pepper
2. 7Up
3. Mountain Dew
4. Mirinda
5. Afri-Cola
6. Fritz-Kola
7. Premium Cola
8. Nestea
9. Fuze Tea
10. Pfanner
11. Rauch
12. Monster Energy
13. Rockstar
14. Effect
15. Flying Horse
16. Burn
17. Elmer Citro
18. Pepita
19. Libella
20. Kracherl
21. Bluna
22. Frucade
23. Mio Mio
24. Lemonaid
25. ChariTea
26. Thomas Henry
27. Canada Dry
28. Schwip Schwap
29. Arizona

### K0906_01 – Nenne eine Süßigkeit ohne Schokolade, die man in mindestens zwei DACH-Ländern kaufen kann.
Granice: Gilt für Kaugummi, Lutscher, Bonbons, Gummi-, Lakritz- und Karamellsüßigkeiten; keine Schokolade, kein Gebäck, keine Schokoriegel, kein Eis.
Osnovni popis: Gummibärchen; Kaugummi; Lutscher; Bonbon; Karamell; Lakritz; Fruchtgummi; Brausebonbon; Pfefferminzbonbon; Marshmallow; Toffee; Maoam; Ricola; Salmiakpastille
Novi:
1. Haribo
2. Katjes
3. Trolli
4. Mentos
5. Skittles
6. Tic Tac
7. Werther's Original
8. Nimm2
9. Fisherman's Friend
10. Chupa Chups
11. Sugus
12. Goldbären
13. Gummischlangen
14. Weingummi
15. Lakritzschnecke
16. Lakritzstange
17. Zuckerwatte
18. Kandis
19. Zuckerstange
20. Sahnebonbon
21. Kaubonbon
22. Hustenbonbon
23. Eukalyptusbonbon
24. Brausepulver
25. Brausestäbchen
26. Fruchtbonbon
27. Geleebananen
28. Saure Zungen
29. Colaflaschen
30. Zuckerl
31. Honigbonbon
32. Pastillen

### K1001_01 – Nenne einen Gegenstand, den man häufig im Handschuhfach eines Autos aufbewahrt.
Granice: Nur greifbare Gegenstände, die dort oft liegen; keine Dokumente mit ihrem Inhalt, keine Werkzeuge oder Ersatzteile aus dem Motorraum oder Kofferraum.
Osnovni popis: Sonnenbrille; Taschentücher; Kugelschreiber; Taschenlampe; Parkscheibe; Warnweste; Ladekabel; Feuchttücher; Pflaster; Kaugummi; Eiskratzer; Ersatzschlüssel
Novi:
1. Taschenmesser
2. Notizblock
3. Straßenkarte
4. Brille
5. Brillenetui
6. Brillenputztuch
7. Mikrofasertuch
8. Münzen
9. Kleingeld
10. Reifendruckmesser
11. Desinfektionsmittel
12. Maske
13. Bonbons
14. Kamm
15. Lippenpflege
16. Handcreme
17. Kopfhörer
18. USB-Stick
19. CD
20. Kassette
21. Schlüsselanhänger
22. Ersatzsicherungen
23. Ersatzlampen
24. Müsliriegel
25. Notfallhammer
26. Gurtschneider
27. Verbandspäckchen
28. Navigationsgerät
29. Handschuhe

### K1001_02 – Nenne ein Zubehörteil für den Innenraum eines Autos, das man im Handel kaufen und selbst anbringen oder hinzufügen kann.
Granice: Nur Zubehör für den Innenraum, das man ohne Werkstatt nachrüsten kann; keine Motor-, Brems- oder anderen Verschleißteile.
Osnovni popis: Fußmatten; Handyhalterung; Duftbaum; Sitzbezüge; Lenkradbezug; Sonnenschutz; Autoladegerät; Dashcam; Nackenkissen; Gepäcknetz; Sitzauflage; Lordosenstütze; Sitzheizungsauflage
Novi:
1. Kindersitz
2. Sitzerhöhung
3. Rücksitzorganizer
4. Rückenlehnentasche
5. Aschenbecher
6. Becherhalter
7. Getränkehalter
8. Autoteppich
9. Gurtpolster
10. Mittelarmlehne
11. Armlehne
12. Sonnenrollo
13. Babyspiegel
14. Zusatzspiegel
15. Tablethalterung
16. Duftspender
17. Handstaubsauger
18. Hundegitter
19. Hundedecke
20. Antirutschmatte
21. Kopfstützenhaken
22. Rückbankschutz
23. Kofferraumorganizer
24. Schaltknauf
25. Ambientebeleuchtung
26. Freisprecheinrichtung
27. FM-Transmitter
28. Bluetooth-Adapter
29. Taschentuchbox
30. Autositzschoner (Sitzschoner)

### K1002_02 – Nenne ein Kleinwagen-Modell, das in Deutschland, Österreich oder der Schweiz verkauft wird.
Granice: Nur Modellnamen kleiner Stadtautos und Kleinwagen; jedes Modell nur einmal; keine Marken und keine Modelle mit Tiernamen.
Osnovni popis: VW up!; Smart fortwo; Fiat 500; Toyota Aygo; Hyundai i10; Kia Picanto; Renault Twingo; Ford Ka; Opel Corsa; Renault Clio; Peugeot 108; Citroën C1; Seat Mii; Škoda Citigo; Dacia Spring; Opel Karl; Toyota iQ; Suzuki Ignis; Opel Adam; Nissan Micra; Honda Jazz; Mitsubishi Space Star; Hyundai Atos
Novi:
1. VW Polo
2. VW Lupo
3. VW Fox
4. Fiat Panda
5. Fiat Punto
6. Ford Fiesta
7. Opel Agila
8. Toyota Yaris
9. Suzuki Swift
10. Suzuki Alto
11. Suzuki Celerio
12. Suzuki Splash
13. Mazda 2
14. Mini Cooper
15. Citroën C3
16. Citroën C2
17. Peugeot 208
18. Peugeot 207
19. Peugeot 206
20. Peugeot 107
21. Renault Zoe
22. Hyundai i20
23. Hyundai Getz
24. Kia Rio
25. Seat Ibiza
26. Seat Arosa
27. Škoda Fabia
28. Dacia Sandero
29. Daihatsu Cuore
30. Daihatsu Sirion
31. Chevrolet Spark
32. Chevrolet Aveo
33. Nissan Note
34. Nissan Pixo
35. Mitsubishi Colt
36. Lancia Ypsilon
37. Alfa Romeo MiTo
38. Smart forfour
39. Opel Corsa-e
40. Fiat Seicento
41. Honda e
42. Renault 5

### K1003_01 – Nenne eine Motoröl- oder Kraftstoffmarke, die an Tankstellen in DACH verkauft wird.
Granice: Zählt: Marken für Motoröl oder Benzin/Diesel, wie sie an Tankstellen oder im Handel verkauft werden. Zählt nicht: Automarken (z. B. VW, BMW), Ladenketten ohne Treibstoff, Reifenmarken.
Osnovni popis: Shell; Aral; BP; Total; OMV; Castrol; Esso; Mobil; Avia; Jet; Liqui Moly; Eni; Q8; Motul; Elf; Hoyer
Novi:
1. Tamoil
2. Agip
3. Texaco
4. Petronas
5. Fuchs
6. Ravenol
7. Mannol
8. Valvoline
9. Repsol
10. ExxonMobil
11. Migrol
12. Avanti
13. Agrola
14. Socar
15. Addinol
16. Rowe
17. Pennzoil
18. Genol
19. Turmöl
20. Lukoil
21. HEM
22. Star
23. Westfalen
24. Raiffeisen
25. Eurol
26. Meguin
27. Wolf
28. Pentosin
29. Bardahl

### K1003_02 – Nenne ein Autoteil, das sich abnutzt und regelmäßig ersetzt werden muss.
Granice: Zählt: Verschleißteile mit begrenzter Lebensdauer, die man im Auto austauscht. Zählt nicht: Flüssigkeiten (Öl, Kühlmittel, Bremsflüssigkeit), Reifen, Karosserieteile ohne Verschleiß.
Osnovni popis: Bremsbeläge; Bremsscheibe; Zündkerze; Scheibenwischer; Batterie; Glühlampe; Keilriemen; Zahnriemen; Stoßdämpfer; Kupplung; Luftfilter; Auspuff; Radlager; Glühkerze; Querlenker; Pollenfilter; Turbolader
Novi:
1. Bremsbacken
2. Scheibenwischergummi
3. Ölfilter
4. Kraftstofffilter
5. Dieselfilter
6. Starterbatterie
7. Kühlerschlauch
8. Zündspule
9. Wasserpumpe
10. Lambdasonde
11. Partikelfilter
12. Katalysator
13. Zweimassenschwungrad
14. Spurstangenkopf
15. Spurstange
16. Stabilisatorgummi
17. Koppelstange
18. Domlager
19. Gummilager
20. Zahnriemensatz
21. Spannrolle
22. Umlenkrolle
23. Handbremsseil
24. Gaszug
25. Zündkabel
26. Sicherung
27. Scheinwerferbirne
28. Türdichtung
29. Zylinderkopfdichtung
30. Traggelenk
31. Achsmanschette
32. Wischergummi

### K1004_01 – Nenne etwas, das man häufig im Kofferraum dabeihat.
Granice: Gegenstände für Alltag, Einkauf, Freizeit oder Winter; keine Pannenausrüstung (z. B. Warndreieck, Verbandskasten, Wagenheber) und keine Fahrzeugteile.
Osnovni popis: Einkaufstasche; Regenschirm; Decke; Koffer; Rucksack; Eiskratzer; Schneeschaufel; Besen; Gummistiefel; Wasserflasche; Getränkekiste; Sonnenschirm; Klappstuhl; Hundedecke; Hundebox; Kinderwagen; Gepäcknetz; Kofferraumtasche; Müllbeutel; Feuchttücher; Putzlappen; Taschentücher; Regenjacke; Sporttasche; Kühlbox; Gartenschlauch; Fußball; Wechselschuhe; Flaschenöffner; Tennisschläger
Novi:
1. Einkaufskorb
2. Einkaufskiste
3. Picknickkorb
4. Klappkiste
5. Wanderschuhe
6. Winterstiefel
7. Badetuch
8. Handtuch
9. Yogamatte
10. Fahrradpumpe
11. Ski
12. Skier
13. Schlitten
14. Wanderrucksack
15. Zelt
16. Campingtisch
17. Schlafsack
18. Grill
19. Reisetasche
20. Tragetasche
21. Jutebeutel
22. Stoffbeutel
23. Turnbeutel
24. Laptoptasche
25. Arbeitsschuhe
26. Eimer
27. Handfeger
28. Gartenhandschuhe
29. Spanngurte
30. Seil
31. Taschenlampe
32. Spielzeug
33. Laufrad
34. Roller
35. Wickeltasche
36. Hundeleine
37. Hundenapf
38. Leiter

### K1004_02 – Nenne ein Werkzeug, das man in einer Heimwerkerwerkstatt oder Garage findet.
Granice: Hand- und Elektrowerkzeuge für Holz, Metall oder Reparaturen im Haus; keine Autoteile, keine Gartengeräte und keine Maschinen aus Fabriken.
Osnovni popis: Hammer; Schraubenzieher; Zange; Kneifzange; Säge; Fuchsschwanz; Akkuschrauber; Bohrmaschine; Schlagbohrmaschine; Stichsäge; Kreissäge; Winkelschleifer; Schraubstock; Schraubzwinge; Feile; Meißel; Hobel; Wasserwaage; Maßband; Zollstock; Schraubenschlüssel; Inbusschlüssel; Bügelsäge; Bolzenschneider; Tacker; Nagelpistole; Schleifmaschine; Lötkolben; Heißluftpistole; Multimeter; Knarre
Novi:
1. Gehrungssäge
2. Laubsäge
3. Schleifpapier
4. Schleifklotz
5. Raspel
6. Stechbeitel
7. Schlitzschraubendreher
8. Steckschlüssel
9. Ringschlüssel
10. Gabelschlüssel
11. Rollgabelschlüssel
12. Rohrzange
13. Wasserpumpenzange
14. Flachzange
15. Spitzzange
16. Kombizange
17. Abisolierzange
18. Gripzange
19. Bohrhammer
20. Oberfräse
21. Kappsäge
22. Tischkreissäge
23. Bandsäge
24. Bandschleifer
25. Deltaschleifer
26. Multifunktionswerkzeug
27. Heißklebepistole
28. Schweißgerät
29. Gewindebohrer
30. Körner
31. Messschieber
32. Schieblehre
33. Anschlagwinkel
34. Winkel
35. Pinsel
36. Farbroller
37. Spachtel
38. Maurerkelle
39. Cuttermesser
40. Teppichmesser
41. Blechschere
42. Gummihammer
43. Fäustel
44. Vorschlaghammer
45. Brecheisen
46. Standbohrmaschine
47. Drehbank
48. Lötstation
49. Rohrschneider
50. Handkreissäge
51. Schlagschrauber
52. Dremel

### K1005_02 – Nenne ein Gerät, das im Alltag per USB geladen wird oder seinen Strom über USB bekommt (USB-A oder USB-C).
Granice: Gemeint sind Geräte, die über ein USB-Kabel oder einen USB-Anschluss geladen oder betrieben werden. Nicht gemeint sind Geräte, die nur über ein klassisches Netzteil mit Rundstecker laufen, und reine Batteriegeräte ohne USB-Anschluss.
Osnovni popis: Smartphone; Laptop; Tablet; Powerbank; Kopfhörer; E-Reader; Smartwatch; Nintendo Switch; Bluetooth-Lautsprecher; Computermaus; Controller; Taschenlampe; Fitnessarmband; Elektrische Zahnbürste; Rasierer; Digitalkamera; Stirnlampe; Action-Cam; Tassenwärmer; Mini-Kühlbox
Novi:
1. E-Zigarette
2. Tastatur
3. Webcam
4. Drucker
5. Externe Festplatte
6. SSD
7. USB-Stick
8. Monitor
9. Headset
10. Mikrofon
11. Fahrradlampe
12. Fahrradlicht
13. Fahrradcomputer
14. Handventilator
15. Taschenventilator
16. Handwärmer
17. Leselampe
18. Lichterkette
19. LED-Streifen
20. Nachtlicht
21. Wecker
22. Radio
23. Drohne
24. Router
25. Raspberry Pi
26. Handstaubsauger
27. Haarschneider
28. Bartschneider
29. Epilierer
30. Navigationsgerät
31. Mini-Ventilator
32. Heizkissen
33. Heizweste

### K1006_01 – Nenne eine Marke für Fernseher, Audiogeräte oder Haushaltselektronik, die man im DACH-Raum kennt.
Granice: Marke von TV-, Audio- oder Haushaltsgeräten; keine Händler wie MediaMarkt oder Saturn, keine Modellnamen.
Osnovni popis: Samsung; LG; Sony; Philips; Panasonic; Grundig; Telefunken; Blaupunkt; Loewe; Metz; Nordmende; Thomson; Bang & Olufsen; Bose; Sennheiser; Braun; Bosch; Siemens; Miele; AEG; Liebherr; Electrolux; Whirlpool; Dyson; Sharp; Toshiba; Hisense; TCL
Novi:
1. Hitachi
2. JVC
3. Pioneer
4. Yamaha
5. Denon
6. Marantz
7. Onkyo
8. Technics
9. Harman Kardon
10. JBL
11. Teufel
12. Canton
13. Nubert
14. Magnat
15. Klipsch
16. Sonos
17. Jabra
18. Beyerdynamic
19. Medion
20. Kenwood
21. Saba
22. Dual
23. Revox
24. Gorenje
25. Beko
26. Bauknecht
27. Neff
28. Gaggenau
29. Constructa
30. V-Zug
31. Zanussi
32. Hoover
33. Candy
34. Smeg
35. Severin
36. Rowenta
37. Tefal
38. Krups
39. WMF
40. Russell Hobbs
41. Kärcher
42. Vorwerk
43. Jura
44. Saeco
45. De'Longhi
46. Melitta
47. Haier
48. Indesit
49. Privileg
50. Xiaomi
51. Kitchenaid
52. Nespresso
53. Studer
54. Nagra

### K1006_02 – Nenne ein elektrisches Gerät, das typischerweise in einem Wohnzimmer steht oder dort genutzt wird.
Granice: Gerät im Wohnzimmer; keine Küchen- oder Badgeräte; Lampen zählen.
Osnovni popis: Fernseher; Lautsprecher; Soundbar; Stereoanlage; Spielkonsole; Stehlampe; Deckenleuchte; Blu-ray-Player; DVD-Player; Plattenspieler; Subwoofer; Beamer; Receiver; Sprachassistenz-Lautsprecher; WLAN-Router; Ventilator; Heizlüfter; Luftreiniger; Klimagerät; Lavalampe; Zimmerspringbrunnen
Novi:
1. Smart-TV
2. Radio
3. Digitalradio
4. Verstärker
5. CD-Player
6. Kassettenrekorder
7. Videorekorder
8. Satellitenreceiver
9. Set-Top-Box
10. Streaming-Stick
11. Apple TV
12. Chromecast
13. Fire TV
14. Alexa
15. Heizstrahler
16. Ölradiator
17. Elektrokamin
18. Luftbefeuchter
19. Saugroboter
20. Mehrfachsteckdose
21. Tischlampe
22. Wandleuchte
23. Leselampe
24. Lichterkette
25. Telefon
26. Festnetztelefon
27. Anrufbeantworter
28. Laptop
29. Computer
30. Tablet
31. Playstation
32. Xbox
33. Nintendo
34. E-Piano
35. Keyboard
36. Bluetooth-Lautsprecher
37. Fernbedienung
38. Standventilator
39. Turmventilator
40. Deckenventilator
41. Salzlampe
42. Digitaler Bilderrahmen

### K1101_02 – Nenne eine bekannte Marke für Tabletten oder Creme aus der Apotheke.
Granice: Nur Handelsnamen (Marken) von Tabletten oder Cremes, die in Deutschland, Österreich und der Schweiz verkauft werden; keine reinen Wirkstoffnamen, keine Säfte, Kapseln oder Pflaster.
Osnovni popis: Aspirin; Nurofen; Voltaren; Eucerin; Canesten; Imodium; Bepanthen; Dulcolax; Allegra; Gaviscon; Lamisil; Talcid; Rennie; Neo-Angin; Fenistil; Hirudoid
Novi:
1. Thomapyrin
2. Togal
3. Dolormin
4. Ben-u-ron
5. Panadol
6. Mexalen
7. Parkemed
8. Algifor
9. Dafalgan
10. Buscopan
11. ACC akut
12. Fluimucil
13. Mucosolvan
14. Dobendan
15. Dolo-Dobendan
16. Strepsils
17. Isla
18. Emser Pastillen
19. Zovirax
20. Soventol
21. Linola
22. Excipial
23. Pevaryl
24. Zyrtec
25. Xyzal
26. Lorano
27. Aerius
28. Pantozol
29. Nexium
30. Riopan
31. Maaloxan
32. Perenterol
33. Mutaflor
34. Berocca
35. Supradyn
36. Perskindol
37. Mobilat
38. Fastum
39. Diclac
40. Sinupret
41. Aspirin Complex
42. Vividrin
43. Tantum verde
44. Jarsin
45. Magnesium Verla
46. Kamillosan

### K1103_01 – Nenne eine medizinische Behandlung oder Therapie, die man in Deutschland, Österreich, der Schweiz oder Liechtenstein bekommen kann.
Granice: Nur Behandlungs- und Therapieverfahren zählen. Keine Fachrichtungen, Körperteile, Medikamente, Untersuchungen (z. B. Röntgen, MRT) oder Impfungen.
Osnovni popis: Physiotherapie; Chemotherapie; Strahlentherapie; Psychotherapie; Akupunktur; Massage; Dialyse; Ergotherapie; Logopädie; Osteopathie; Chiropraktik; Homöopathie; Verhaltenstherapie; Infusion; Bluttransfusion; Wurzelbehandlung; Appendektomie; Bypass-Operation; Immuntherapie; Rehabilitation; Kur; Balneotherapie; Lichttherapie; Stoßwellentherapie; Hormonersatztherapie; Kryotherapie; Hyperbare Sauerstofftherapie; Gentherapie; Blutegeltherapie; Moxibustion
Novi:
1. Elektrotherapie
2. Ultraschalltherapie
3. Wärmetherapie
4. Fango
5. Lymphdrainage
6. Manuelle Therapie
7. Kinesiotaping
8. Rückenschule
9. Atemtherapie
10. Musiktherapie
11. Kunsttherapie
12. Schmerztherapie
13. Operation
14. Transplantation
15. Nierentransplantation
16. Stammzelltherapie
17. Laserbehandlung
18. Antibiotikatherapie
19. Insulintherapie
20. Sauerstofftherapie
21. Beatmung
22. Wundversorgung
23. Gipsverband
24. Zahnfüllung
25. Zahnersatz
26. Zahnimplantat
27. Zahnspange
28. Zahnreinigung
29. Kataraktoperation
30. Herzschrittmacher
31. Hüftoperation
32. Kniegelenkersatz
33. Arthroskopie
34. Bandscheibenoperation
35. Kaiserschnitt
36. Neuraltherapie
37. Schröpfen
38. Heilfasten
39. Kneippkur
40. Hydrotherapie
41. Inhalationstherapie
42. Gesprächstherapie
43. Gruppentherapie
44. Familientherapie
45. Traumatherapie
46. Psychoanalyse
47. Hypnose
48. Suchttherapie
49. Entzugstherapie
50. Reflexzonentherapie
51. Ayurveda
52. Phytotherapie
53. Aromatherapie
54. Bachblütentherapie
55. Zahnregulierung

### K1104_01 – Nenne ein Lebensmittel, das in DACH als besonders gesund gilt.
Granice: Nur Lebensmittel zum Essen oder Trinken; keine Nahrungsergänzungsmittel, Pulver, Kapseln oder Medikamente.
Osnovni popis: Haferflocken; Vollkornbrot; Brokkoli; Spinat; Heidelbeeren; Äpfel; Walnüsse; Mandeln; Leinsamen; Lachs; Linsen; Kichererbsen; Joghurt; Sauerkraut; Karotten; Tomaten; Grünkohl; Kürbis; Olivenöl; Himbeeren; Erdbeeren; Orangen; Kiwi; Quark; Rote Bete; Buchweizen; Hirse; Chiasamen; Avocado; Hering; Kefir; Knoblauch; Fenchel; Birnen
Novi:
1. Ingwer
2. Leinöl
3. Rapsöl
4. Nüsse
5. Haselnüsse
6. Sonnenblumenkerne
7. Kürbiskerne
8. Vollkornprodukte
9. Vollkornnudeln
10. Naturreis
11. Quinoa
12. Dinkel
13. Vollkornreis
14. Fisch
15. Makrele
16. Thunfisch
17. Eier
18. Magerquark
19. Naturjoghurt
20. Skyr
21. Gemüse
22. Obst
23. Salat
24. Feldsalat
25. Paprika
26. Blumenkohl
27. Bärlauch
28. Beeren
29. Johannisbeeren
30. Sanddorn
31. Granatapfel
32. Zitrone
33. Hülsenfrüchte
34. Süßkartoffel
35. Grüner Tee
36. Wasser
37. Kurkuma
38. Rote Linsen

### K1105_01 – Nenne eine benannte Fitness- oder Dehnübung.
Granice: Nur Übungen mit Namen (z. B. Kniebeuge, Plank); keine allgemeinen Begriffe wie Dehnen, Krafttraining oder Cardio.
Osnovni popis: Kniebeuge; Liegestütz; Plank; Ausfallschritt; Klimmzug; Crunch; Sit-up; Wadenheben; Burpee; Kreuzheben; Bankdrücken; Hampelmann; Dips; Bizepscurl; Brücke; Bergsteiger; Katzenbuckel; Herabschauender Hund; Kobra; Seitstütz; Rudern; Sonnengruß; Sprungkniebeuge; Schulterstand; Taubenstellung; Schulterkreisen; Einbeinige Kniebeuge; Bärenkriechen; Krähe
Novi:
1. Superman
2. Beinheben
3. Beinpresse
4. Beinstrecker
5. Beinbeuger
6. Seitheben
7. Schulterdrücken
8. Military Press
9. Latzug
10. Butterfly
11. Trizepsdrücken
12. Hammer Curl
13. Rumänisches Kreuzheben
14. Hip Thrust
15. Beckenheben
16. Russian Twist
17. High Knees
18. Kniehebelauf
19. Seilspringen
20. Wandsitzen
21. Handstand
22. Bicycle Crunch
23. Schmetterling
24. Kindhaltung
25. Krieger
26. Dreieck
27. Baum
28. Vierfüßlerstand
29. Vorbeuge
30. Quadrizepsdehnung
31. Wadendehnung
32. Hüftbeugerdehnung
33. Nackendehnung
34. Schulterdehnung
35. Tiefe Hocke
36. Rad
37. Bulgarian Split Squat
38. Goblet Squat
39. Box Jump
40. Step-up
41. Seitlicher Ausfallschritt
42. Kettlebell Swing
43. Schulterheben

### K1105_02 – Nenne eine Schutzausrüstung, die Sportler am Körper tragen.
Granice: Nur Ausrüstung zum Schutz des Körpers, die man am Körper trägt (z. B. Helm, Schoner); keine Sportgeräte, keine Kleidung und keine Schuhe.
Osnovni popis: Helm; Knieschoner; Schienbeinschoner; Ellbogenschoner; Handschuhe; Mundschutz; Brustschutz; Rückenprotektor; Tiefschutz; Schutzbrille; Handgelenkschoner; Gesichtsschutz; Schulterschutz; Hüftschutz; Sprunggelenksbandage
Novi:
1. Kopfschutz
2. Skihelm
3. Fahrradhelm
4. Reithelm
5. Kletterhelm
6. Rückenpanzer
7. Protektorenjacke
8. Protektorweste
9. Schutzweste
10. Nierengurt
11. Armschoner
12. Knöchelschutz
13. Kniebandage
14. Nackenschutz
15. Genitalschutz
16. Gehörschutz
17. Skibrille
18. Fechtmaske
19. Protektorhose
20. Skateschoner
21. Inlinerschoner
22. Bandage
23. Boxbandagen

### K1106_01 – Nenne einen Gegenstand, der in einem Badezimmer in einem Haushalt in DACH typischerweise zu finden ist.
Granice: Nur Gegenstände (keine Produkte wie Seife oder Shampoo, keine Pflanzen, keine Marken). Gegenstände außerhalb des Badezimmers zählen nicht.
Osnovni popis: Badewanne; Dusche; Waschbecken; Toilette; Spiegel; Handtuch; Zahnbürste; Toilettenpapier; Duschvorhang; Seifenspender; Badezimmerschrank; Föhn; Bademantel; Haarbürste; Rasierer; Duschkopf; Badematte; Zahnputzbecher; Waschmaschine; Heizkörper; Klobürste; Handtuchhalter; Bidet; Badewannenstöpsel
Novi:
1. Wäschekorb
2. Handtuchhaken
3. Handtuchheizkörper
4. Duschhocker
5. Duschabtrennung
6. Duschkabine
7. Duschablage
8. Zahnbürstenhalter
9. Seifenschale
10. Kosmetikspiegel
11. Rasierspiegel
12. Waschtischunterschrank
13. WC-Bürste
14. WC-Sitz
15. Toilettenpapierhalter
16. Papierkorb
17. Mülleimer
18. Waage
19. Badezimmerwaage
20. Kamm
21. Pinzette
22. Nagelschere
23. Nagelknipser
24. Nagelfeile
25. Fön
26. Lockenstab
27. Glätteisen
28. Rasierpinsel
29. Badeschwamm
30. Bimsstein
31. Quietscheente
32. Haltegriff
33. Duschsitz
34. Kleiderhaken
35. Badregal
36. Handtuchstange
37. Siphon
38. Wasserhahn
39. Mischbatterie
40. Armatur
41. Handbrause
42. Regendusche
43. Abluftventilator
44. Fußbodenheizung
45. Badetuch
46. Gästehandtuch
47. Wäschetruhe

### K1106_02 – Nenne eine Parfüm- oder Duftmarke, die in DACH-Ländern verkauft wird.
Granice: Nur Markennamen von Parfüm- oder Duftherstellern (keine einzelnen Düfte, keine Produktnamen, keine Pflanzen oder Stoffe). Modemarken zählen nur, wenn sie auch Düfte unter ihrem Namen verkaufen.
Osnovni popis: Chanel; Dior; Hugo Boss; Calvin Klein; Armani; Gucci; Versace; Davidoff; 4711; Yves Saint Laurent; Givenchy; Lancôme; Guerlain; Hermès; Dolce & Gabbana; Prada; Burberry; Jil Sander; Escada; Joop!; Bvlgari; Montblanc; Lacoste; Creed; Byredo; Le Labo
Novi:
1. Chloé
2. Paco Rabanne
3. Jean Paul Gaultier
4. Thierry Mugler
5. Issey Miyake
6. Kenzo
7. Lanvin
8. Nina Ricci
9. Cacharel
10. Rochas
11. Azzaro
12. Narciso Rodriguez
13. Marc Jacobs
14. Michael Kors
15. Ralph Lauren
16. Tommy Hilfiger
17. Estée Lauder
18. Clinique
19. Elizabeth Arden
20. Shiseido
21. Cartier
22. Valentino
23. Roberto Cavalli
24. Salvatore Ferragamo
25. Moschino
26. Trussardi
27. Viktor & Rolf
28. Maison Margiela
29. Tom Ford
30. Jo Malone
31. Diptyque
32. Acqua di Parma
33. Balenciaga
34. Louis Vuitton
35. Carolina Herrera
36. Karl Lagerfeld
37. Mexx
38. Bruno Banani
39. Betty Barclay
40. Tabac
41. Adidas
42. Rituals
43. s.Oliver
44. Esprit
45. Aigner
46. Jennifer Lopez
47. Shakira
48. Britney Spears
49. Cerruti
50. Guess
51. Playboy
52. Kilian
53. Amouage
54. Parfums de Marly
55. Maison Francis Kurkdjian
56. Ariana Grande

### K1201_01 – Nenne eine Jacke oder einen Mantel.
Granice: Nur Namen von Jacken und Mänteln als Kleidungsstück; keine Materialien, Marken, Marken-Modelle oder Accessoires wie Mützen und Schals.
Osnovni popis: Daunenjacke; Steppjacke; Parka; Anorak; Mantel; Daunenmantel; Lodenmantel; Trenchcoat; Dufflecoat; Skijacke; Windjacke; Regenjacke; Fleecejacke; Softshelljacke; Hardshelljacke; Bomberjacke; Lederjacke; Jeansjacke; Blouson; Pelzmantel; Kurzmantel; Cape; Ulster; Pelerine
Novi:
1. Übergangsjacke
2. Übergangsmantel
3. Sommerjacke
4. Regenmantel
5. Poncho
6. Lodenjanker
7. Janker
8. Trachtenjacke
9. Joppe
10. Wetterfleck
11. Blazer
12. Sakko
13. Jackett
14. Strickjacke
15. Cardigan
16. Fliegerjacke
17. Motorradjacke
18. Kapuzenjacke
19. Sweatjacke
20. Trainingsjacke
21. Collegejacke
22. Wachsjacke
23. Peacoat
24. Chesterfieldmantel
25. Staubmantel
26. Arbeitsjacke
27. Schneejacke
28. Wanderjacke
29. Allwetterjacke
30. Funktionsjacke
31. Fellmantel
32. Teddyjacke
33. Wendejacke
34. Steppmantel
35. Wollmantel
36. Kaschmirmantel
37. Kamelhaarmantel
38. Lammfelljacke
39. Bikerjacke
40. Bolero
41. Kurzjacke
42. Walkjanker
43. Walkjacke

### K1203_01 – Nenne eine Schuhmarke, die man in Deutschland, Österreich, der Schweiz oder Liechtenstein kennt.
Granice: Nur Marken- oder Herstellernamen von Schuhen zählen (Sport-, Freizeit-, Berg- oder Kinderschuhe); keine Händler wie Deichmann oder Zalando und keine Schuharten.
Osnovni popis: adidas; Puma; Nike; Birkenstock; Reebok; Converse; Vans; New Balance; Crocs; Dr. Martens; Clarks; Ecco; Asics; Geox; Timberland; Skechers; Hummel; Salamander; Gabor; Rieker; Lowa; Lloyd; Bally; On; Ara; Meindl; Hanwag; Hoka; Josef Seibel; Haflinger
Novi:
1. Jack Wolfskin
2. Columbia
3. Merrell
4. Salomon
5. Scarpa
6. La Sportiva
7. Dachstein
8. Sorel
9. UGG
10. Camper
11. Fila
12. Kappa
13. Lacoste
14. Superga
15. Tamaris
16. Remonte
17. Think!
18. Legero
19. Högl
20. Paul Green
21. Peter Kaiser
22. Hush Puppies
23. Camel Active
24. s.Oliver
25. Tom Tailor
26. Superfit
27. Ricosta
28. Pepino
29. Elefanten
30. Däumling
31. Sioux
32. Mephisto
33. Finn Comfort
34. Waldläufer
35. Semler
36. Berkemann
37. Romika
38. Hunter
39. Keen
40. Teva
41. Mizuno
42. Saucony
43. Brooks
44. Under Armour
45. Haix
46. Elten
47. Uvex
48. Bugatti
49. Gant
50. Mammut
51. Scholl
52. Marc O'Polo

### K1204_01 – Nenne einen Gegenstand aus Stoff, den man zu Hause benutzt (z. B. Handtuch, Bettlaken).
Granice: Zählt Textilien für Haus und Wohnung (Bad, Bett, Küche, Fenster, Wohnraum). Keine Kleidung, keine Stoffe am Meter, keine Papiertücher.
Osnovni popis: Handtuch; Bettlaken; Bettdecke; Kissen; Teppich; Vorhang; Tischdecke; Geschirrtuch; Waschlappen; Spannbettlaken; Steppdecke; Duschvorhang; Topflappen; Tischläufer; Serviette; Sitzkissen; Matratzenschoner; Badvorleger
Novi:
1. Übergardine
2. Tagesdecke
3. Plaid
4. Wolldecke
5. Kuscheldecke
6. Fleecedecke
7. Überwurf
8. Bettwäsche
9. Bettbezug
10. Kopfkissenbezug
11. Federbett
12. Daunendecke
13. Duvet
14. Leintuch
15. Matratzenbezug
16. Zierkissen
17. Sofakissen
18. Sitzauflage
19. Fußmatte
20. Duschvorleger
21. Gästehandtuch
22. Strandtuch
23. Spültuch
24. Putzlappen
25. Wischlappen
26. Staubtuch
27. Mikrofasertuch
28. Spüllappen
29. Ofenhandschuh
30. Tischset
31. Platzset
32. Deckchen
33. Wandteppich
34. Rollo
35. Bettvorleger
36. Schonbezug

### K1204_02 – Nenne ein Muster, das auf Stoffen oder Kleidung zu sehen ist (z. B. Streifen, Karo).
Granice: Zählt nur das Muster selbst. Keine Farben, keine Stoffarten, keine Schnitte oder Kleidungsstücke.
Osnovni popis: Streifen; Karo; Blumenmuster; Punkte; Herzen; Sterne; Rauten; Zickzack; Leopardenmuster; Tarnmuster; Schottenkaro; Vichykaro; Fischgrät; Paisley; Zebramuster; Wellen; Ethnomuster; Batik; Hahnentritt; Ikat
Novi:
1. Pepita
2. Glencheck
3. Nadelstreifen
4. Kreidestreifen
5. Blockstreifen
6. Längsstreifen
7. Querstreifen
8. Pünktchen
9. Polka Dots
10. Madras
11. Blümchenmuster
12. Rosenmuster
13. Streublümchen
14. Tropenmuster
15. Blattmuster
16. Animalprint
17. Tigermuster
18. Schlangenmuster
19. Krokomuster
20. Giraffenmuster
21. Kuhflecken
22. Dalmatiner
23. Marmormuster
24. Meliert
25. Ombré
26. Farbverlauf
27. Tie-Dye
28. Dreiecke
29. Kreise
30. Quadrate
31. Chevron
32. Ornamente
33. Damast
34. Jacquard
35. Toile de Jouy
36. Edelweiß
37. Trachtenmuster
38. Norwegermuster
39. Fair Isle
40. Aztekenmuster
41. Mandala
42. Federn
43. Schmetterlinge
44. Anker
45. Totenköpfe
46. Smiley
47. Schachbrettmuster
48. Argyle
49. Zopfmuster
50. Blumenranken

### K1301_01 – Nenne einen Spionagefilm oder eine Spionageserie, die man im DACH-Raum kennt.
Granice: Nur Titel von Filmen oder Serien zählen, egal aus welchem Land. Figuren wie James Bond allein, Schauspieler und Buchtitel zählen nicht.
Osnovni popis: Skyfall; Casino Royale; Goldfinger; Liebesgrüße aus Moskau; Man lebt nur zweimal; Der Spion, der mich liebte; Mission: Impossible; Homeland; Die Bourne Identität; Das Bourne Ultimatum; Kingsman – The Secret Service; Deutschland 83; The Americans; Killing Eve; Spooks; Das Büro der Legenden; Der Spion, der aus der Kälte kam; Dame, König, As, Spion; Austin Powers; Johnny English
Novi:
1. GoldenEye
2. Feuerball
3. James Bond jagt Dr. No
4. Leben und sterben lassen
5. Der Mann mit dem goldenen Colt
6. Moonraker
7. In tödlicher Mission
8. Octopussy
9. Im Angesicht des Todes
10. Der Hauch des Todes
11. Lizenz zum Töten
12. Die Welt ist nicht genug
13. Stirb an einem anderen Tag
14. Ein Quantum Trost
15. Spectre
16. Keine Zeit zu sterben
17. Im Geheimdienst Ihrer Majestät
18. Diamantenfieber
19. Sag niemals nie
20. Die Bourne Verschwörung
21. Das Bourne Vermächtnis
22. Jason Bourne
23. Mission: Impossible – Phantom Protokoll
24. Mission: Impossible – Rogue Nation
25. Mission: Impossible – Fallout
26. Mission: Impossible – Dead Reckoning
27. Atomic Blonde
28. Salt
29. Red Sparrow
30. Bridge of Spies
31. Spy Game
32. Spy – Susan Cooper undercover
33. Spy Kids
34. True Lies
35. Knight and Day
36. Kingsman: The Golden Circle
37. Codename U.N.C.L.E.
38. Mr. & Mrs. Smith
39. Alias – Die Agentin
40. 24
41. Chuck
42. Burn Notice
43. Mit Schirm, Charme und Melone
44. Kobra, übernehmen Sie
45. Solo für O.N.C.E.L.
46. Slow Horses
47. The Night Manager
48. Tom Clancy's Jack Ryan
49. Get Smart
50. Argylle

### K1302_01 – Nenne ein Fabelwesen oder eine Zauberfigur aus einem Märchen, einer Sage oder einer Legende, die in Deutschland, Österreich, der Schweiz oder Liechtenstein erzählt wird. Gemeint sind Wesen wie Hexen, Zwerge oder Drachen, nicht einzelne benannte Figuren aus Kinderbüchern, Serien oder Filmen.
Granice: 
Osnovni popis: Hexe; Zwerg; Riese; Fee; Drache; Troll; Werwolf; Kobold; Nixe; Nix; Elfe; Wichtel; Krampus; Hexenmeister; Perchte; Alp; Basilisk; Tatzelwurm; Heinzelmännchen; Berggeist
Novi:
1. Magier
2. Zauberin
3. Geist
4. Gespenst
5. Poltergeist
6. Wassergeist
7. Meerjungfrau
8. Seejungfrau
9. Wilder Mann
10. Waldschrat
11. Schrat
12. Waldgeist
13. Waldfee
14. Nachzehrer
15. Vampir
16. Wiedergänger
17. Teufel
18. Dämon
19. Wilde Jagd
20. Einhorn
21. Greif
22. Phönix
23. Sphinx
24. Zentaur
25. Pegasus
26. Hauskobold
27. Klabautermann
28. Nöck
29. Moosweibchen
30. Saligen
31. Walküre
32. Nornen
33. Nachtmahr
34. Butzemann
35. Irrlicht
36. Nymphe
37. Wolpertinger
38. Alraune

### K1304_01 – Nenne eine Filmreihe mit mindestens drei Teilen.
Granice: Gilt für Kinofilme, die zu einer erkennbaren Reihe mit mindestens drei Filmen gehören; Einzelfilme, Serien und Fernsehstaffeln zählen nicht.
Osnovni popis: James Bond; Star Wars; Harry Potter; Der Herr der Ringe; Indiana Jones; Fast & Furious; Mission: Impossible; Matrix; Terminator; Zurück in die Zukunft; Stirb langsam; Rocky; Jurassic Park; Shrek; Toy Story; Pirates of the Caribbean; Die Tribute von Panem; Der Pate; Ice Age; Ghostbusters; Men in Black; Mad Max; Predator; Alien; Rambo; Transformers; Die nackte Kanone; Hangover; Madagascar; Kung Fu Panda; Scream; Saw; Halloween; Freitag der 13.
Novi:
1. Der Hobbit (Hobbit)
2. Twilight (Biss zum Morgengrauen)
3. X-Men
4. Spider-Man (Spiderman)
5. Batman
6. Superman
7. Die Mumie
8. Planet der Affen
9. Star Trek
10. Bourne (Die Bourne Identität)
11. Taken (96 Hours)
12. Lethal Weapon (Zwei stahlharte Profis)
13. Beverly Hills Cop
14. Police Academy
15. Karate Kid
16. Austin Powers
17. American Pie
18. Scary Movie
19. Final Destination
20. Conjuring
21. Insidious
22. Paranormal Activity
23. Resident Evil
24. Underworld
25. Blade
26. Maze Runner
27. Die Bestimmung (Divergent)
28. Cars
29. Ich - Einfach unverbesserlich (Minions)
30. Drachenzähmen leicht gemacht (How to Train Your Dragon)
31. Hotel Transsilvanien
32. Wallace und Gromit
33. Winnetou
34. Fack ju Göhte
35. Der Schuh des Manitu
36. Die Wilden Kerle
37. Die Olsenbande
38. Sissi (Sissi-Trilogie)
39. Die Lümmel von der ersten Bank
40. Bibi und Tina
41. Hanni und Nanni
42. Die drei ???
43. Kevin allein zu Haus (Home Alone)
44. John Wick
45. Expendables
46. Kill Bill
47. Ocean's Eleven
48. Die Chroniken von Narnia (Narnia)
49. Percy Jackson
50. Pitch Perfect
51. Step Up
52. High School Musical
53. Die Eiskönigin (Frozen)
54. Pettersson und Findus
55. Die Känguru-Chroniken

### K1304_02 – Nenne ein Monster oder einen Bösewicht aus einem Horrorfilm.
Granice: Gilt für Kreaturen oder Bösewichte, die in mindestens einem Horrorfilm auftreten; reale Verbrecher und Figuren, die nur in Büchern oder Comics vorkommen, zählen nicht.
Osnovni popis: Dracula; Frankenstein; Werwolf; Mumie; Zombie; Vampir; Freddy Krueger; Jason Voorhees; Michael Myers; Chucky; Pennywise; Leatherface; Ghostface; Hannibal Lecter; Pinhead; Sadako; Jigsaw; Graf Orlok; Pazuzu; Gremlins; Candyman; Xenomorph; Valak; Der Blob
Novi:
1. Godzilla
2. King Kong
3. Der weiße Hai (Weißer Hai)
4. Der Unsichtbare
5. Das Phantom der Oper (Phantom der Oper)
6. Dr. Jekyll und Mr. Hyde (Mr. Hyde)
7. Die Fliege
8. Predator
9. Annabelle
10. Damien
11. Carrie
12. Norman Bates
13. Der Babadook (Babadook)
14. Slender Man
15. Art the Clown (Terrifier)
16. Leprechaun
17. Demogorgon
18. Cujo
19. Christine
20. Jeepers Creepers (Der Creeper)
21. Der Glöckner von Notre Dame
22. Kreatur aus der Schwarzen Lagune
23. Das Ding aus einer anderen Welt
24. Billy the Puppet

### K1306_02 – Nenne eine internationale Streaming-Serie der letzten 15 Jahre, die im deutschsprachigen Raum viele Menschen schauen.
Granice: Nur fremdsprachige oder englischsprachige Serien (keine deutschen oder österreichischen oder schweizerischen Produktionen), erschienen seit etwa 2010, die auf einer Streamingplattform laufen. Keine Filme, keine Serien aus der Zeit davor.
Osnovni popis: Stranger Things; Squid Game; Bridgerton; The Witcher; Money Heist; The Crown; Peaky Blinders; Wednesday; The Mandalorian; Succession; The Last of Us; Narcos; Ozark; Lupin; Ted Lasso
Novi:
1. Game of Thrones
2. Breaking Bad
3. The Boys
4. House of the Dragon
5. Black Mirror
6. Vikings
7. The Walking Dead
8. Sherlock
9. Orange Is the New Black
10. House of Cards
11. Better Call Saul
12. Westworld
13. Sex Education
14. Elite
15. Emily in Paris
16. Outlander
17. Downton Abbey
18. Das Damengambit (Queen's Gambit; The Queen's Gambit)
19. Mindhunter
20. Cobra Kai
21. You
22. Riverdale
23. Tote Mädchen lügen nicht (13 Reasons Why)
24. The Umbrella Academy
25. Loki
26. WandaVision
27. Fleabag
28. Chernobyl
29. The Handmaid's Tale
30. Euphoria
31. The White Lotus
32. Severance
33. Andor
34. Reacher
35. The Sandman
36. Heartstopper
37. One Piece
38. Yellowstone
39. Mare of Easttown
40. Fallout
41. Shogun
42. Baby Reindeer
43. 3 Body Problem
44. Die Ringe der Macht
45. Dahmer
46. Arcane
47. Rick and Morty
48. Anne with an E
49. Shadow and Bone

### K1401_01 – Nenne eine internationale Rockband, die nicht aus dem deutschsprachigen Raum stammt und im DACH-Raum bekannt ist.
Granice: Zählt sind Rockbands aus beliebigen Ländern außerhalb von AT, CH, DE und LI, die überwiegend in Englisch oder einer anderen Fremdsprache singen. Keine Solokünstler, keine deutschsprachigen Bands.
Osnovni popis: The Rolling Stones; Queen; AC/DC; Led Zeppelin; Pink Floyd; The Beatles; Guns N' Roses; Metallica; Nirvana; U2; Deep Purple; Black Sabbath; Aerosmith; Eagles; Bon Jovi; Kiss; The Who; Dire Straits; The Doors; Iron Maiden; Red Hot Chili Peppers; Foo Fighters; Green Day; Linkin Park; Oasis; Radiohead; Coldplay; Van Halen; Pearl Jam; Muse; Arctic Monkeys; Imagine Dragons; Status Quo; Creedence Clearwater Revival; Ramones; Motörhead; Sex Pistols; The Clash; Mötley Crüe; Journey; The Killers; Genesis; Cream; The Cure; Europe; Sigur Rós; Rush; Nickelback; Rage Against the Machine; Slipknot; System of a Down; Tool; Jethro Tull; Kings of Leon; Blink-182; The Offspring
Novi:
1. The Police
2. Depeche Mode
3. R.E.M.
4. Toto
5. Simple Minds
6. Alice in Chains
7. Soundgarden
8. Stone Temple Pilots
9. The Smashing Pumpkins (Smashing Pumpkins)
10. Weezer
11. Blur
12. Suede
13. Pulp
14. The Verve
15. Placebo
16. Keane
17. Snow Patrol
18. Travis
19. Kasabian
20. Franz Ferdinand
21. The Strokes
22. Interpol
23. The White Stripes
24. Queens of the Stone Age
25. The Black Keys (Black Keys)
26. Fall Out Boy
27. My Chemical Romance
28. Paramore
29. Evanescence
30. Within Temptation
31. Nightwish
32. Sonata Arctica
33. Stratovarius
34. HIM
35. The Rasmus
36. Lordi
37. Apocalyptica
38. Children of Bodom
39. Amon Amarth
40. Sabaton
41. Opeth
42. Ghost
43. Hammerfall
44. Dream Theater
45. Judas Priest
46. Saxon
47. Whitesnake
48. Rainbow
49. Uriah Heep
50. Thin Lizzy
51. Slade
52. Supertramp
53. Yes
54. King Crimson
55. Bee Gees
56. Fleetwood Mac
57. Lynyrd Skynyrd
58. ZZ Top
59. Steppenwolf
60. The Beach Boys
61. The Kinks
62. The Animals
63. Pixies
64. Sonic Youth
65. Megadeth
66. Slayer
67. Anthrax
68. Pantera
69. Sepultura
70. Korn
71. Limp Bizkit
72. Papa Roach
73. Disturbed
74. Three Days Grace
75. Seether
76. Creed
77. Mando Diao
78. The Hives
79. Bad Religion
80. NOFX
81. Rancid
82. Dropkick Murphys
83. The Pogues
84. Gojira
85. Bring Me the Horizon
86. Thirty Seconds to Mars
87. Skunk Anansie
88. Garbage
89. No Doubt
90. The Velvet Underground
91. Talking Heads
92. The Smiths
93. Joy Division
94. New Order
95. The Stranglers
96. The Jam
97. Madness
98. UB40
99. Bad Company
100. Foreigner
101. Boston
102. Kansas
103. Styx
104. Heart
105. Chicago
106. Def Leppard
107. Twisted Sister
108. Skid Row
109. Roxette
110. Spin Doctors
111. Counting Crows

### K1401_02 – Nenne eine Frau, die als Solokünstlerin singt und im DACH-Raum bekannt ist.
Granice: Zählt sind Frauen, die als Solosängerin auftreten, aus beliebigem Land. Keine Bands, keine Männer, keine Bandsängerinnen als Gruppe.
Osnovni popis: Madonna; Whitney Houston; Céline Dion; Beyoncé; Shakira; Rihanna; Lady Gaga; Adele; Taylor Swift; Britney Spears; Tina Turner; Nena; Helene Fischer; Mariah Carey; Kylie Minogue; Amy Winehouse; Dua Lipa; Billie Eilish; Ariana Grande; Katy Perry; Jennifer Lopez; Christina Aguilera; Pink; Anastacia; Aretha Franklin; Dolly Parton; Cher; Diana Ross; Sarah Connor; Lena Meyer-Landrut; Alicia Keys; Alanis Morissette; Norah Jones; Lana Del Rey; Sia; Björk; Kate Bush; Janis Joplin; Ella Fitzgerald; Shania Twain; Tracy Chapman; Nelly Furtado; Lorde; Billie Holiday
Novi:
1. Joan Baez
2. Joni Mitchell
3. Carole King
4. Patti Smith
5. Suzi Quatro
6. Gloria Gaynor
7. Donna Summer
8. Gloria Estefan
9. Tori Amos
10. Sinéad O'Connor
11. Enya
12. Dido
13. Sade
14. Sheryl Crow
15. Melissa Etheridge
16. Bonnie Tyler
17. Kim Wilde
18. Sandra
19. Amy Macdonald
20. Duffy
21. Florence Welch
22. Emeli Sandé
23. Jessie J
24. Ellie Goulding
25. Rita Ora
26. Lizzo
27. Doja Cat
28. Olivia Rodrigo
29. Selena Gomez
30. Miley Cyrus
31. Demi Lovato
32. Kesha (Ke$ha)
33. Nicki Minaj
34. Cardi B
35. Megan Thee Stallion
36. SZA
37. Halsey
38. Camila Cabello
39. Anne-Marie
40. Joss Stone
41. Katie Melua
42. Lauryn Hill
43. Mary J. Blige
44. Aaliyah
45. Brandy
46. Toni Braxton
47. Janet Jackson
48. Natalie Imbruglia
49. Sophie Ellis-Bextor
50. Lily Allen
51. Caro Emerald
52. Loreen
53. Zara Larsson
54. Robyn
55. Tove Lo
56. Ava Max
57. Yvonne Catterfeld
58. Annett Louisan
59. Christina Stürmer
60. Andrea Berg
61. Beatrice Egli
62. Michelle
63. Vanessa Mai
64. Francine Jordi
65. Stefanie Heinzmann
66. Sophie Hunger
67. Mireille Mathieu
68. Vicky Leandros
69. Nana Mouskouri
70. Gianna Nannini
71. Laura Pausini
72. Zaz
73. Edith Piaf
74. Dalida
75. Françoise Hardy
76. Carla Bruni
77. Rosalía
78. Thalía
79. Paulina Rubio

### K1402_01 – Nenne ein Schlaginstrument, das in Orchestern oder Bands im DACH-Raum gespielt wird.
Granice: Instrumente, die man schlägt, schüttelt oder reibt, auch einzelne Trommeln und Becken eines Schlagzeugs; keine Saiten- oder Blasinstrumente.
Osnovni popis: Schlagzeug; Pauke; Triangel; Becken; Xylophon; Glockenspiel; Vibraphon; Marimba; Tamburin; Kastagnetten; Maracas; Bongo; Conga; Cajón; Gong; Snare; Bassdrum; Hi-Hat; Tom-Tom; Djembe; Woodblock; Guiro; Hang; Karfreitagsratsche
Novi:
1. Rassel
2. Schellenkranz (Schellenring)
3. Schellen
4. Glocke
5. Kuhglocke
6. Röhrenglocken (Tubular Bells)
7. Cowbell
8. Claves
9. Shaker
10. Regenstab (Rainmaker)
11. Landsknechtstrommel
12. Standtom (Floor Tom)
13. Crash-Becken (Crash)
14. Ride-Becken (Ride)
15. Splash-Becken
16. China-Becken
17. Tamtam
18. Timbales
19. Agogo
20. Cabasa
21. Vibraslap
22. Klanghölzer
23. Tempelblock
24. Rahmentrommel
25. Bodhrán
26. Darbuka
27. Tabla
28. Taiko
29. Steel Drum (Steelpan)
30. Fingerzimbeln (Zimbeln)
31. Maultrommel
32. Löffel
33. Waschbrett
34. Schlitztrommel
35. Kalimba (Daumenklavier)
36. Trommel
37. Windmaschine
38. Donnerblech
39. Amboss
40. Metallophon
41. Celesta
42. Crotales
43. Cuíca
44. Berimbau
45. Pandeiro
46. Basler Trommel (Schweizer Trommel)
47. Rührtrommel
48. Handglocken

### K1403_01 – Nenne einen Tanz, der in Deutschland, Österreich, der Schweiz oder Liechtenstein bekannt ist.
Granice: Gemeint sind Tanzstile und Tanzarten (Gesellschafts-, Volks-, Club- oder Bühnentanz). Nicht gezählt werden einzelne Schritte, Choreografien, Tanzkurse oder Tanzsportarten.
Osnovni popis: Walzer; Polka; Tango; Foxtrott; Ballett; Hip-Hop; Rumba; Samba; Cha-Cha-Cha; Salsa; Discofox; Rock'n'Roll; Twist; Charleston; Breakdance; Jive; Mambo; Paso Doble; Line Dance; Schuhplattler; Ländler; Boarischer; Zwiefacher; Quickstep; Jazzdance; Stepptanz
Novi:
1. Bachata
2. Merengue
3. Lambada
4. Kizomba
5. Zumba
6. Flamenco
7. Bolero
8. Swing
9. Lindy Hop
10. Boogie-Woogie
11. Blues
12. Cumbia
13. Square Dance
14. Polonaise
15. Mazurka
16. Galopp
17. Dreher
18. Schottisch
19. Rheinländer
20. Sirtaki
21. Csárdás
22. Tarantella
23. Quadrille
24. Menuett
25. Cancan
26. Shuffle
27. Voguing
28. Popping
29. Dancehall
30. Capoeira
31. Bauchtanz
32. Bollywood
33. Hula
34. Haka
35. Limbo
36. Conga
37. Macarena
38. Modern Dance (Modern)
39. Zeitgenössischer Tanz
40. Irish Dance (Irish Step Dance)
41. Volkstanz
42. Bossa Nova
43. Milonga
44. Fandango
45. Sevillanas
46. Kosakentanz
47. Kolo
48. Kreuzpolka
49. Disco
50. Hustle
51. Gigue
52. Sarabande
53. Pavane
54. Bourrée
55. Sardana
56. Jota

### K1404_01 – Nenne eine Artistik- oder Straßenkunst-Darbietung, die man im DACH-Raum auf der Bühne, im Zirkus oder auf der Straße sehen kann.
Granice: Gemeint sind Darbietungen und Künstlertypen (z. B. Jongleur, Clown), keine Veranstaltungen, Festivals oder Orte.
Osnovni popis: Jongleur; Clown; Feuerspucker; Akrobat; Zauberer; Pantomime; Seiltänzer; Trapezartist; Stelzenläufer; Bauchredner; Marionettenspieler; Einradfahrer; Kontorsionist; Kunstradfahrer; Schwertschlucker; Lebende Statue; Fakir; Diabolo-Spieler
Novi:
1. Luftakrobat (Luftartist)
2. Vertikaltuchakrobat
3. Hochseilartist (Hochseilakrobat)
4. Drahtseilartist
5. Slackliner
6. Balancekünstler (Equilibrist)
7. Kraftakrobat
8. Handstandartist
9. Messerwerfer
10. Taschenspieler
11. Mentalist
12. Entfesselungskünstler
13. Dompteur
14. Tierdresseur
15. Voltigierer (Reiterartist)
16. Kunstreiter
17. Feuertänzer
18. Ballonkünstler
19. Karikaturist
20. Straßenmusikant (Straßenmusiker)
21. Drehorgelspieler (Leierkastenmann)
22. Pflastermaler
23. Straßenmaler
24. Beatboxer
25. Breakdancer
26. Zirkusdirektor
27. Rhönradturner
28. Kugellaufartist
29. Cyr-Wheel-Artist
30. Chinesischer Mast
31. Kontaktjongleur

### K1405_01 – Nenne eine berühmte Oper.
Granice: Titel einer Oper (gesungenes Bühnenwerk mit Orchester), egal welcher Komponist und welche Sprache; Titel in Originalsprache oder deutscher Übersetzung zählen; Operetten, Musicals und Liederabende zählen nicht.
Osnovni popis: Die Zauberflöte; Don Giovanni; Die Hochzeit des Figaro; Così fan tutte; Die Entführung aus dem Serail; Fidelio; Der Freischütz; Der Barbier von Sevilla; Carmen; La Traviata; Aida; Rigoletto; Il trovatore; Nabucco; Otello; La Bohème; Tosca; Madama Butterfly; Turandot; Der Rosenkavalier; Salome; Tristan und Isolde; Tannhäuser; Lohengrin; Parsifal; Die Walküre; Der fliegende Holländer; Die Meistersinger von Nürnberg; Hänsel und Gretel; Wozzeck; Eugen Onegin; Der Bajazzo; Cavalleria rusticana; Norma; Lucia di Lammermoor; Orfeo ed Euridice; Falstaff; Boris Godunow; Porgy and Bess; Rusalka; Peter Grimes; Dido und Aeneas
Novi:
1. Elektra
2. Ariadne auf Naxos
3. Arabella
4. Die Frau ohne Schatten
5. Capriccio
6. Der Ring des Nibelungen (Ring des Nibelungen)
7. Das Rheingold (Rheingold)
8. Siegfried
9. Götterdämmerung
10. Idomeneo
11. La clemenza di Tito (Titus)
12. Zar und Zimmermann
13. Die lustigen Weiber von Windsor
14. Martha
15. Lulu
16. Moses und Aron
17. Mathis der Maler
18. Der Besuch der alten Dame
19. Jonny spielt auf
20. Ein Maskenball
21. Die Macht des Schicksals
22. Don Carlos
23. Macbeth
24. Simon Boccanegra
25. Faust
26. Romeo und Julia
27. Manon
28. Werther
29. Samson und Dalila
30. Hoffmanns Erzählungen (Les contes d'Hoffmann)
31. Pelléas et Mélisande
32. Pique Dame
33. Fürst Igor
34. Lady Macbeth von Mzensk
35. Jenůfa (Jenufa)
36. Katja Kabanowa
37. Das schlaue Füchslein
38. Die verkaufte Braut
39. Don Pasquale
40. Der Liebestrank (L'elisir d'amore)
41. Die Regimentstochter
42. Wilhelm Tell
43. Das Mädchen aus dem goldenen Westen
44. Gianni Schicchi
45. Manon Lescaut
46. Andrea Chénier
47. Die Perlenfischer
48. Giulio Cesare (Julius Caesar)
49. Die Krönung der Poppea
50. Der Evangelimann
51. Das Wunder der Heliane
52. Palestrina
53. Der Barbier von Bagdad
54. Nixon in China
55. Einstein on the Beach
56. Billy Budd
57. The Rake's Progress
58. Iphigenie auf Tauris
59. Orpheus und Eurydike
60. Die Trojaner (Les Troyens)
61. Der Spieler
62. Die Liebe zu den drei Orangen

### K1406_01 – Nenne einen Musiker oder eine Musikerin, der bzw. die im Alter von 20 bis 39 Jahren gestorben ist und im deutschsprachigen Raum bekannt ist.
Granice: Zählt ist das Alter beim Tod; Musiker aller Genres sind erlaubt, aber nur, wenn sie im DACH-Raum bekannt sind.
Osnovni popis: Wolfgang Amadeus Mozart; Franz Schubert; Janis Joplin; Jimi Hendrix; Jim Morrison; Kurt Cobain; Amy Winehouse; Tupac Shakur; Notorious B.I.G.; Buddy Holly; Sid Vicious; Jeff Buckley; Brian Jones; Ian Curtis; Avicii; Felix Mendelssohn Bartholdy; Bix Beiderbecke; Hank Williams; Mac Miller
Novi:
1. Robert Johnson
2. Otis Redding
3. Sam Cooke
4. Ritchie Valens
5. Eddie Cochran
6. Nick Drake
7. Bon Scott
8. Randy Rhoads
9. Cliff Burton
10. Stevie Ray Vaughan
11. Aaliyah
12. Selena
13. Michael Hutchence
14. Keith Moon
15. Bradley Nowell
16. Eazy-E
17. XXXTentacion
18. Juice Wrld
19. Lil Peep
20. Marc Bolan
21. Frédéric Chopin
22. Georges Bizet
23. Giovanni Battista Pergolesi
24. Carl Maria von Weber
25. Henry Purcell
26. Pete Ham
27. Layne Staley
28. Dimebag Darrell
29. Bob Marley
30. Patsy Cline
31. Jim Croce
32. Gram Parsons
33. Tim Buckley
34. Dennis Wilson
35. Hillel Slovak

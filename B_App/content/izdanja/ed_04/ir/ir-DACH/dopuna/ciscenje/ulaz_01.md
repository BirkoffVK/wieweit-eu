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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-DACH\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0205_01 – Nenne einen der längsten Flüsse Europas.
Granice: Gefragt sind Flüsse, die in Europa fließen, mindestens etwa 600 km lang sind und in ein Meer oder einen See münden; Nebenflüsse zählen nicht.
Osnovni popis: Wolga; Donau; Rhein; Elbe; Oder; Po; Weichsel; Loire; Rhône; Dnepr; Don; Ebro; Tejo; Dnjestr; Ural
Novi:
1. Seine (Seine-Fluss)
2. Garonne (Garonne-Fluss)
3. Maas (Meuse)
4. Duero (Douro)
5. Guadalquivir
6. Guadiana
7. Memel (Njemen; Neman)
8. Glomma (Glåma)
9. Südlicher Bug (Southern Bug)
10. Pechora (Petschora)
11. Nördliche Dwina (Dwina)
12. Mesen
13. Kuban
14. Kura (Mtkvari)
15. Terek
16. Göta älv (Klarälven)
17. Emba

### D0402_01 – Nenne einen Gletscher in den Alpen von Österreich, der Schweiz oder Deutschland.
Granice: Zählt jeder benannte Gletscher, Ferner oder Firn in Österreich, der Schweiz oder Deutschland; Gletscher in Italien, Frankreich oder anderen Ländern zählen nicht, Liechtenstein hat keine Gletscher.
Osnovni popis: Pasterze; Aletschgletscher; Rhonegletscher; Stubaier Gletscher; Morteratschgletscher; Gornergletscher; Hintereisferner; Gepatschferner; Dachstein-Gletscher; Schneeferner; Jungfraufirn; Grindelwaldgletscher; Silvrettagletscher; Höllentalferner; Watzmanngletscher; Vernagtferner; Jamtalferner; Kesselwandferner; Schladminger Gletscher; Fieschergletscher; Forno-Gletscher; Trientgletscher; Blaueisgletscher; Unteraargletscher; Gurgler Ferner; Mullwitzkees
Novi:
1. Hallstätter Gletscher (Hallstättergletscher)
2. Gosaugletscher (Großer Gosaugletscher)
3. Triftgletscher
4. Steingletscher
5. Rosenlauigletscher
6. Findelgletscher
7. Allalingletscher
8. Moiry-Gletscher (Glacier de Moiry)
9. Roseggletscher (Vadret da Roseg)
10. Tschiervagletscher (Vadret da Tschierva)
11. Palügletscher (Vadret Pers)
12. Plaine-Morte-Gletscher (Glacier de la Plaine Morte)
13. Zmuttgletscher
14. Feegletscher (Fee-Gletscher)
15. Schwarzberggletscher
16. Turtmanngletscher
17. Otemma-Gletscher (Glacier d'Otemma)
18. Zinal-Gletscher (Glacier de Zinal)
19. Corbassière-Gletscher (Glacier de Corbassière)
20. Arolla-Gletscher (Glacier d'Arolla)
21. Tsanfleuron-Gletscher (Glacier de Tsanfleuron)
22. Hüfifirn
23. Griesgletscher
24. Basòdino-Gletscher (Ghiacciaio del Basòdino)
25. Sardonagletscher
26. Bifertengletscher
27. Claridenfirn
28. Damma-Gletscher (Dammagletscher)
29. Bisgletscher
30. Langgletscher (Lötschentaler Langgletscher)
31. Oberaargletscher
32. Gauligletscher
33. Unterer Grindelwaldgletscher
34. Taschachferner
35. Mittelbergferner
36. Rettenbachferner
37. Tiefenbachferner
38. Schaufelferner
39. Obersulzbachkees
40. Krimmler Kees
41. Schlatenkees
42. Karlingerkees
43. Schmiedingerkees
44. Hofmannskees
45. Wasserfallwinkelkees
46. Gössnitzkees
47. Kleinfleißkees
48. Hornkees
49. Waxeggkees
50. Umbalkees
51. Venedigerkees
52. Untersulzbachkees
53. Übeltalferner
54. Sulzenauferner
55. Alpeiner Ferner
56. Gaisbergferner
57. Rotmoosferner
58. Spiegelferner
59. Fluchtkogelferner
60. Weißseeferner
61. Brochkogelferner
62. Hochjochferner
63. Niederjochferner
64. Langtalferner
65. Schalfferner
66. Limmerenfirn
67. Paradisgletscher
68. Kanderfirn
69. Tschingelfirn
70. Gamchigletscher
71. Blüemlisalpgletscher
72. Ried-Gletscher
73. Brunegggletscher
74. Hohlaubgletscher
75. Mellichengletscher
76. Südlicher Schneeferner
77. Nördlicher Schneeferner

### D0404_01 – Nenne einen Hügel, Felsen oder Aussichtspunkt direkt über oder am Rand einer Stadt im DACH-Raum.
Granice: Gilt sind benannte Hügel, Berge, Felsen oder Aussichtspunkte, die direkt über oder am Rand einer Stadt liegen; ganze Gebirgszüge und Berge weit entfernt von Städten zählen nicht.
Osnovni popis: Üetliberg; Kahlenberg; Leopoldsberg; Cobenzl; Gaisberg; Kapuzinerberg; Mönchsberg; Schlossberg Graz; Pöstlingberg; Königstuhl; Schlossberg Freiburg; Marienberg; Ehrenbreitstein; Gurten; Lindenhof; Zürichberg; Hungerburg; Petrisberg
Novi:
1. Teufelsberg
2. Kreuzberg Berlin (Viktoriapark)
3. Insulaner
4. Müggelberge
5. Drachenfels
6. Neroberg
7. Mathildenhöhe
8. Wilhelmshöhe
9. Birkenkopf (Monte Scherbelino)
10. Uhlandshöhe
11. Killesberg
12. Olympiaberg
13. Lohrberg
14. Süllberg
15. Heiligenberg Heidelberg
16. Lindener Berg
17. Kronsberg
18. Venusberg Bonn
19. Petersberg Bonn
20. Kreuzberg Bonn
21. Nikolausberg
22. Burgberg Nürnberg
23. Dreifaltigkeitsberg
24. Mariahilfberg Passau
25. Roßkopf Freiburg
26. Spitzberg Tübingen
27. Österberg
28. Wartberg Heilbronn
29. Michelsberg Ulm
30. Michelsberg Bamberg
31. Hainberg Göttingen
32. Fuchsturm Jena
33. Jenzig
34. Kernberge
35. Ettersberg
36. Petersberg Erfurt
37. Giebichenstein
38. Rammelsberg
39. Grüner Hügel Bayreuth (Festspielhügel)
40. Piesberg
41. Festungsberg Salzburg (Festungsberg)
42. Rainberg
43. Heuberg Salzburg
44. Bergisel
45. Patscherkofel
46. Plabutsch
47. Freinberg
48. Himmel Wien
49. Hermannskogel
50. Bisamberg
51. Laaer Berg
52. Wilhelminenberg
53. Kreuzbergl
54. Pfänder
55. Karren
56. Käferberg
57. Hönggerberg
58. Bantiger
59. Rosengarten Bern
60. Bruderholz
61. Gütsch
62. Dietschiberg
63. Freudenberg St. Gallen
64. Munot
65. Eschenberg
66. Signal de Sauvabelin
67. Chaumont Neuchâtel
68. Magglingen
69. Brambrüesch
70. Monte Brè
71. Monte San Salvatore
72. Madonna del Sasso
73. Weissenstein
74. Zugerberg

### D0505_01 – Nenne eine Wassersportart, die man im Urlaub am Meer ausüben kann.
Granice: Zählt jede Sport- oder Freizeitaktivität, die im oder auf dem Wasser am Meer betrieben wird; reine Strandaktivitäten ohne Wasserbezug und Aktivitäten im Hallen- oder Schwimmbad zählen nicht.
Osnovni popis: Surfen; Windsurfen; Kitesurfen; Segeln; Tauchen; Schnorcheln; Stand-up-Paddling; Wasserski; Wakeboarden; Kajakfahren; Kanufahren; Jetski fahren; Parasailing; Bananenboot fahren; Bodyboarden; Flyboarden; Tretboot fahren; Motorboot fahren
Novi:
1. Schwimmen (Meeresschwimmen)
2. Baden
3. Angeln (Meeresangeln)
4. Hochseeangeln
5. Bootsfahren (Bootstour)
6. Rudern
7. Paddeln
8. Schlauchboot fahren
9. Foilen (Hydrofoilen)
10. Wingfoilen (Wing Foiling)
11. E-Foil (E-Foilen)
12. Bodysurfen
13. Freitauchen (Apnoetauchen)
14. Seekajak fahren (Seekajaking)
15. Katamaran segeln
16. Jollensegeln
17. Yachtsegeln
18. Tubing (Tubefahren)
19. Seabob fahren (Seabob)
20. Wasserradfahren (Wassertreten)
21. Hydrobike (Wasserfahrrad)
22. Schwimmen mit Delfinen
23. Klippenspringen (Cliffjumping)
24. Coasteering
25. Speerfischen
26. Skimboarden
27. Kneeboarden
28. Surfski
29. Barfußskifahren
30. Drachenbootfahren (Drachenboot)
31. Wasserball
32. Aquajogging
33. Wasserwandern
34. Skurfen
35. Fun-Tube fahren

### D0605_01 – Nenne eine Gebäudeart nach Nutzung oder Form, zum Beispiel Schule, Kirche oder Fabrik.
Granice: Nur Arten von Gebäuden, also wofür ein Bau dient oder wie er aussieht; keine Bauteile, keine Maschinen, keine Baustile und keine Städte.
Osnovni popis: Kirche; Fabrik; Schule; Bahnhof; Rathaus; Schloss; Burg; Kaserne; Hotel; Krankenhaus; Museum; Theater; Oper; Stall; Scheune; Turm; Hochhaus; Mühle; Kloster; Dom; Moschee; Synagoge; Tankstelle; Bibliothek; Stadion; Kino; Supermarkt; Silo; Leuchtturm; Bunker; Sennhütte; Gasthaus; Kapelle; Hallenbad; Parkhaus; Lagerhalle; Werkstatt; Gefängnis; Universität; Kindergarten; Post; Garage; Plattenbau
Novi:
1. Wohnhaus
2. Einfamilienhaus
3. Mehrfamilienhaus
4. Reihenhaus
5. Doppelhaushälfte
6. Bungalow
7. Villa
8. Bauernhof
9. Hütte
10. Palast
11. Pavillon
12. Gewächshaus (Treibhaus)
13. Lagerhaus (Speicher)
14. Kornspeicher
15. Bankgebäude (Bank)
16. Bürogebäude (Büro)
17. Einkaufszentrum (Shoppingcenter)
18. Kaufhaus (Warenhaus)
19. Schwimmbad (Freibad)
20. Turnhalle
21. Sporthalle
22. Konzerthalle
23. Messehalle
24. Flughafen
25. Hangar
26. Busbahnhof
27. Gerichtsgebäude (Gericht)
28. Polizeiwache (Polizeirevier)
29. Feuerwache (Feuerwehrhaus)
30. Pflegeheim (Altersheim)
31. Wohnheim
32. Jugendherberge
33. Pension
34. Ferienhaus
35. Ruine
36. Mausoleum
37. Tempel
38. Pagode
39. Kathedrale
40. Basilika
41. Krematorium
42. Sternwarte (Observatorium)
43. Planetarium
44. Aquarium
45. Tierheim
46. Hühnerstall
47. Schuppen
48. Carport
49. Gartenlaube (Gartenhaus)
50. Wasserturm
51. Kraftwerk
52. Brauerei
53. Bäckerei
54. Sägewerk
55. Gasometer
56. Schlachthof
57. Markthalle
58. Wohnblock
59. Mietskaserne
60. Fachwerkhaus
61. Blockhaus (Blockhütte)
62. Chalet
63. Iglu
64. Jurte
65. Botschaft
66. Parlament
67. Ministerium
68. Finanzamt
69. Pfarrhaus
70. Gymnasium
71. Schulhaus
72. Mensa
73. Internat
74. Labor
75. Atelier
76. Eishalle
77. Reithalle
78. Kegelbahn
79. Spielbank (Casino)
80. Diskothek (Disco)
81. Kneipe
82. Restaurant
83. Café
84. Imbiss
85. Kiosk
86. Apotheke
87. Arztpraxis
88. Waschanlage
89. Tiefgarage

### D0702_01 – Nenne ein medizinisches Gerät oder Instrument, das Ärzte oder Pflegekräfte im Alltag benutzen.
Granice: Gemeint sind Geräte und Instrumente aus Klinik oder Praxis; Medikamente, Verbandmaterial, Handschuhe und Untersuchungen selbst zählen nicht.
Osnovni popis: Stethoskop; Fieberthermometer; Spritze; Blutdruckmessgerät; Kanüle; Infusionsständer; Defibrillator; Beatmungsgerät; Skalpell; Pinzette; Verbandschere; Katheter; Blutzuckermessgerät; Pulsoximeter; Überwachungsmonitor; Sauerstoffflasche; Inhalationsgerät; Insulinpen; Operationsleuchte; Dialysegerät; Otoskop; Augenspiegel; Reflexhammer; Absauggerät; Herz-Lungen-Maschine; Nierenschale
Novi:
1. EKG-Gerät (Elektrokardiograph; EKG)
2. Ultraschallgerät (Sonograph)
3. Röntgengerät
4. Computertomograph (CT)
5. Magnetresonanztomograph (MRT; Kernspintomograph)
6. Endoskop
7. Laryngoskop
8. Spekulum
9. Gastroskop
10. Koloskop
11. Arthroskop
12. Bronchoskop
13. Kolposkop
14. Dermatoskop
15. Tonometer
16. Spaltlampe
17. Audiometer
18. Stimmgabel
19. Spirometer
20. Peak-Flow-Meter
21. Körperwaage (Waage)
22. Ohrthermometer
23. Infusionspumpe
24. Spritzenpumpe (Perfusor)
25. Magensonde
26. Endotrachealtubus (Tubus)
27. Beatmungsbeutel (Ambu-Beutel)
28. Sauerstoffmaske
29. Herzschrittmacher
30. Herzkatheter
31. Arterienklemme (Klemme)
32. Wundhaken
33. Elektrokauter (Diathermiegerät)
34. Operationsmikroskop
35. Operationstisch
36. Untersuchungsliege (Patientenliege)
37. Rollstuhl
38. Pflegebett (Krankenbett)
39. Rollator
40. Patientenlifter
41. Lanzette
42. Stauschlauch (Stauband)
43. Inkubator (Brutkasten)
44. Pupillenleuchte
45. Biopsiezange
46. Kürette
47. Rippenspreizer
48. Knochensäge
49. Gipssäge
50. Hautklammergerät
51. Kardiotokograph (CTG)
52. Narkosegerät
53. Blutgasanalysegerät
54. Zentrifuge
55. Mikroskop
56. Autoklav
57. Sterilisator
58. Zahnarztbohrer
59. Nadelhalter

### D1002_01 – Nenne ein Kombi- oder Familienauto-Modell, das in Deutschland, Österreich oder der Schweiz verkauft wird.
Granice: Zählt sind Modellnamen von Kombis (auch Versionsnamen wie Variant, Touring, Avant, SW oder Turnier) und großen Familien-Vans oder Großraumlimousinen. Nicht zählen SUVs, Kleinwagen, reine Lieferwagen und bloße Markennamen.
Osnovni popis: Golf Variant; Passat Variant; Octavia; Superb; Astra Sports Tourer; Zafira; Touran; Sharan; Galaxy; S-Max; Mondeo Turnier; Focus Turnier; Scénic; Espace; Berlingo; Rifter; 308 SW; V60; V90; Multivan; V-Klasse; Tourneo Custom; Tourneo Connect; Alhambra; Logan MCV; Jogger; Verso; Carens; Roomster; Combo Life
Novi:
1. A4 Avant
2. A6 Avant
3. 3er Touring
4. 5er Touring
5. C-Klasse T-Modell
6. E-Klasse T-Modell
7. Fabia Combi
8. Leon Sportstourer (Leon ST)
9. Insignia Sports Tourer
10. Mégane Grandtour (Mégane Kombi)
11. Clio Grandtour
12. Talisman Grandtour
13. 508 SW
14. 407 SW
15. Grand C4 SpaceTourer (Grand C4 Picasso)
16. C4 Picasso
17. Xsara Picasso
18. Lodgy
19. Avensis Kombi (Avensis Touring Sports)
20. Corolla Touring Sports
21. Auris Touring Sports
22. Prius+
23. Civic Tourer
24. Accord Tourer
25. Mazda6 Kombi
26. Mazda5
27. i30 Kombi (i30 Wagon)
28. i40 Kombi
29. Ceed Sportswagon
30. Optima Sportswagon
31. Outback
32. Levorg
33. Legacy Kombi
34. V70
35. V50
36. Altea XL
37. Passat Alltrack
38. Golf Alltrack
39. Golf Sportsvan
40. Caddy Maxi Life (Caddy)
41. Caravelle
42. ID. Buzz
43. ID.7 Tourer
44. Astra Caravan
45. Vectra Caravan
46. Meriva
47. Combo Tour
48. Vito Tourer
49. Viano
50. B-Klasse
51. CLA Shooting Brake
52. SpaceTourer
53. Traveller
54. 5008
55. Grand Scénic
56. Kangoo
57. Multipla
58. Doblò
59. Tipo Kombi
60. Croma
61. Grand C-Max
62. C-Max
63. Escort Turnier
64. Previa
65. Proace Verso
66. Voyager (Grand Voyager)
67. Sedona
68. 2er Active Tourer
69. 2er Gran Tourer
70. Mini Clubman
71. Arteon Shooting Brake
72. Lancia Voyager
73. Grandis

### D1003_01 – Nenne ein Bauteil, das im oder direkt am Motor eines Autos sitzt.
Granice: Zählt jedes Teil, das zum Motorblock, Zylinderkopf oder einem Anbauteil direkt am Motor gehört; Karosserieteile, Räder, Bremsen, Reifen und Getriebeteile zählen nicht.
Osnovni popis: Zylinder; Kolben; Zylinderkopf; Zylinderblock; Kurbelwelle; Nockenwelle; Pleuel; Schwungrad; Ventil; Zündkerze; Glühkerze; Einspritzdüse; Ansaugkrümmer; Abgaskrümmer; Turbolader; Kompressor; Lichtmaschine; Anlasser; Keilriemen; Zahnriemen; Wasserpumpe; Thermostat; Ölpumpe; Ölwanne; Ölfilter; Ölmessstab; Ventildeckel; Drosselklappe; Vergaser
Novi:
1. Zylinderkopfdichtung (Kopfdichtung)
2. Kurbelgehäuse
3. Steuerkette
4. Kettenspanner
5. Ventilfeder
6. Ventilsitz
7. Kipphebel
8. Schlepphebel
9. Tassenstößel (Stößel)
10. Hydrostößel
11. Kolbenring
12. Kolbenbolzen
13. Pleuellager
14. Kurbelwellenlager
15. Lagerschale
16. Riemenscheibe (Schwingungsdämpfer)
17. Ausgleichswelle
18. Nockenwellenversteller
19. Ölkühler
20. Ölsieb
21. Öldruckschalter
22. Einspritzpumpe
23. Common-Rail (Einspritzleiste)
24. Hochdruckpumpe
25. Kraftstoffpumpe
26. Kraftstofffilter
27. Luftfilter
28. Luftmassenmesser
29. Zündspule
30. Zündverteiler
31. Zündkabel
32. Lambdasonde
33. Kurbelwellensensor
34. Klopfsensor
35. Ladeluftkühler (Intercooler)
36. Ladedruckregler (Wastegate)
37. AGR-Ventil (Abgasrückführventil)
38. Motorsteuergerät
39. Klimakompressor
40. Servopumpe (Lenkhilfepumpe)
41. Motorlager
42. Zylinderlaufbuchse
43. Brennraum
44. Ventilschaftdichtung
45. Zweimassenschwungrad
46. Spannrolle
47. Umlenkrolle
48. Riemenspanner
49. Kurbelwellendichtring (Simmerring)
50. Kühler
51. Kurbelgehäuseentlüftung
52. Ölabscheider
53. Zahnkranz
54. Dichtung

### D1205_01 – Nenne einen Edelstein oder Schmuckstein, der in Schmuck verwendet oder gesammelt wird.
Granice: Gilt für Mineralien und Gesteine, die man als Schmuck trägt oder sammelt; Perlen, Bernstein und synthetische Steine zählen nicht.
Osnovni popis: Diamant; Rubin; Saphir; Smaragd; Amethyst; Opal; Türkis; Aquamarin; Topas; Granat; Jade; Bergkristall; Rosenquarz; Achat; Lapislazuli; Mondstein; Citrin; Onyx; Malachit; Tigerauge; Karneol; Turmalin; Peridot; Hämatit; Obsidian; Labradorit; Tansanit; Alexandrit; Chalcedon; Jaspis; Spinell; Fluorit
Novi:
1. Zirkon
2. Beryll
3. Morganit
4. Heliodor
5. Goshenit
6. Cordierit (Iolith)
7. Andalusit
8. Kyanit (Disthen)
9. Sodalith
10. Amazonit
11. Aventurin
12. Rauchquarz (Rauchtopas)
13. Milchquarz
14. Ametrin
15. Prasiolith
16. Chrysopras
17. Chrysoberyll
18. Katzenauge
19. Sonnenstein
20. Larimar
21. Rhodonit
22. Rhodochrosit
23. Serpentin
24. Pyrit
25. Sugilith
26. Charoit
27. Variszit
28. Smithsonit
29. Azurit
30. Chrysokoll
31. Howlith
32. Magnesit
33. Unakit
34. Moosachat
35. Feueropal
36. Rubellit
37. Indigolith
38. Paraíba-Turmalin
39. Verdelith
40. Dravit
41. Schörl
42. Demantoid
43. Almandin
44. Pyrop
45. Rhodolith
46. Spessartin
47. Tsavorit
48. Grossular
49. Kunzit
50. Hiddenit
51. Spodumen
52. Morion
53. Calcit
54. Aragonit
55. Selenit
56. Alabaster
57. Apatit
58. Prehnit
59. Sternsaphir
60. Sternrubin
61. Falkenauge
62. Pietersit
63. Blauquarz
64. Zoisit
65. Anyolith (Rubinzoisit)
66. Thulit
67. Vesuvianit
68. Diopsid
69. Enstatit
70. Benitoit
71. Kornerupin
72. Painit
73. Speckstein
74. Schneeflockenobsidian
75. Apachenträne
76. Hackmanit
77. Danburit
78. Euklas
79. Phenakit
80. Titanit (Sphen)
81. Scheelit
82. Rutilquarz
83. Turmalinquarz
84. Dumortierit
85. Amblygonit

### D1303_01 – Nenne eine Comedy-Serie oder Sitcom, die im Fernsehen in Deutschland, Österreich oder der Schweiz gelaufen ist.
Granice: Zählt sind Serien, die auf Humor setzen und im Fernsehen dieser drei Länder liefen; Dramen, Krimis, Nachrichten und reine Show- oder Quizformate zählen nicht.
Osnovni popis: Stromberg; Friends; The Big Bang Theory; Die Simpsons; How I Met Your Mother; Mr. Bean; Ein Herz und eine Seele; Two and a Half Men; Der Tatortreiniger; Alle lieben Raymond; Eine schrecklich nette Familie; Monty Python's Flying Circus; Little Britain
Novi:
1. Seinfeld
2. Die Nanny
3. Malcolm mittendrin
4. King of Queens
5. Scrubs
6. Modern Family
7. The Office
8. Family Guy
9. South Park
10. Futurama
11. American Dad
12. Hausmeister Krause
13. Ritas Welt
14. Mein Leben & ich
15. Alles Atze
16. Die Camper
17. Pastewka
18. Dittsche
19. Die Wochenshow
20. Switch reloaded
21. Fawlty Towers
22. Blackadder
23. Allo Allo
24. Absolutely Fabulous
25. Familie Heinz Becker
26. Roseanne
27. Die Bill Cosby Show
28. Hör mal, wer da hämmert
29. Wer ist hier der Boss?
30. Full House
31. Alf
32. Der Prinz von Bel-Air
33. Golden Girls
34. Cheers
35. Frasier
36. Will & Grace
37. Edel & Starck
38. Berlin, Berlin
39. Türkisch für Anfänger
40. Ein Schloss am Wörthersee
41. Monaco Franze
42. Kir Royal
43. Kottan ermittelt
44. MA 2412
45. Fascht e Familie
46. Lüthi und Blanc
47. Ladykracher
48. Mensch Markus
49. Brooklyn Nine-Nine
50. Parks and Recreation
51. The Good Place
52. New Girl
53. Two Broke Girls
54. The Middle
55. Die Goldbergs
56. Mike & Molly
57. Young Sheldon
58. The IT Crowd
59. Gavin & Stacey
60. Mrs. Brown's Boys
61. Ein Käfig voller Helden
62. M*A*S*H
63. Verliebt in eine Hexe
64. Bezaubernde Jeannie
65. Mork vom Ork
66. Die Munsters
67. Mitternachtsspitzen

### D1305_01 – Nenne einen Komiker oder Humoristen, der im DACH-Raum durch Bühne, Fernsehen oder Film bekannt ist.
Granice: Zählt jeder Komiker, Humorist, Kabarettist oder Clown, der in einem der DACH-Länder durch Bühne, Fernsehen oder Film bekannt wurde; nicht zählen Figuren, Rollen und Moderatoren ohne komische Arbeit.
Osnovni popis: Loriot; Otto Waalkes; Hape Kerkeling; Dieter Hallervorden; Mario Barth; Helge Schneider; Michael Mittermeier; Dieter Nuhr; Kurt Krömer; Bülent Ceylan; Atze Schröder; Heinz Erhardt; Karl Dall; Hans Moser; Josef Hader; Helmut Qualtinger; Emil Steinberger; Franz Hohler; Viktor Giacobbo; Gardi Hutter; Karl Farkas; Lukas Resetarits; Thomas Stipsits; Michael Niavarani; Massimo Rocchi; Peach Weber; Mike Müller; Simon Enzler
Novi:
1. Rüdiger Hoffmann
2. Mundstuhl
3. Cindy aus Marzahn
4. Carolin Kebekus
5. Luke Mockridge
6. Bastian Pastewka
7. Olaf Schubert
8. Johann König
9. Torsten Sträter
10. Hazel Brugger
11. Chris Tall
12. Michael Kessler
13. Bernhard Hoëcker
14. Ingo Appelt
15. Hagen Rether
16. Urban Priol
17. Georg Schramm
18. Volker Pispers
19. Eckart von Hirschhausen
20. Oliver Pocher
21. Michael Herbig (Bully Herbig)
22. Christoph Maria Herbst
23. Anke Engelke
24. Ingolf Lück
25. Hella von Sinnen
26. Cordula Stratmann
27. Ralf Schmitz
28. Bernd Stelter
29. Rudi Carrell
30. Karl Valentin
31. Liesl Karlstadt
32. Gerhard Polt
33. Django Asül
34. Bruno Jonas
35. Hanns Dieter Hüsch
36. Werner Schneyder
37. Georg Kreisler
38. Lisa Eckhart
39. Alfred Dorfer
40. Roland Düringer
41. Viktor Gernot
42. Andreas Vitásek
43. Alf Poier
44. Dirk Stermann
45. Christoph Grissemann
46. Gery Seidl
47. Otto Schenk
48. Mathias Richling
49. Kaya Yanar
50. Faisal Kawusi
51. Abdelkarim
52. Moritz Neumeier
53. Nico Semsrott
54. Max Giermann
55. Enissa Amani
56. Markus Krebs
57. Hennes Bender
58. Guido Cantz
59. Hans Werner Olm
60. Beat Schlatter
61. Marco Rima
62. Dominic Deville
63. Michael Elsener
64. Lorenz Keiser
65. Birgit Steinegger
66. Ursus & Nadeschkin
67. Dimitri
68. Dieter Hildebrandt
69. Jürgen von Manger
70. Jan Böhmermann
71. Olli Dittrich
72. Christian Ehring
73. Mathias Tretter
74. Wolfgang Neuss
75. Werner Finck
76. Lore Lorentz
77. Hosea Ratschiller
78. Nadja Maleh
79. Sven Kemmler
80. Matthias Egersdörfer

### D1504_01 – Nenne ein Kuscheltier aus Plüsch oder Stoff, das Kinder in Deutschland, Österreich, der Schweiz oder Liechtenstein früher sehr geliebt haben.
Granice: Zählt ist eine Tierart oder eine Figur, die es als Plüsch- oder Stofftier gab; zählt nicht sind Puppen, Holz- oder Plastikspielzeug und Marken- oder Firmennamen.
Osnovni popis: Teddybär; Hase; Hund; Katze; Elefant; Löwe; Affe; Schaf; Maus; Eule; Pinguin; Giraffe; Schwein; Kuh; Frosch; Schildkröte; Igel; Dinosaurier; Panda; Koala; Delfin; Tigerente; Benjamin Blümchen; Pumuckl; Bobo Siebenschläfer
Novi:
1. Pferd
2. Esel
3. Bär
4. Fuchs
5. Wolf
6. Reh (Bambi)
7. Hirsch
8. Eichhörnchen
9. Ente
10. Gans
11. Huhn (Küken)
12. Biene
13. Marienkäfer
14. Schmetterling
15. Krokodil
16. Nilpferd (Flusspferd)
17. Nashorn
18. Zebra
19. Kamel
20. Lama
21. Alpaka
22. Robbe (Seehund)
23. Wal
24. Hai
25. Krake (Oktopus)
26. Fisch
27. Maulwurf
28. Waschbär
29. Känguru
30. Einhorn
31. Drache
32. Hamster
33. Meerschweinchen
34. Ziege
35. Eisbär
36. Papagei
37. Storch
38. Winnie Puuh (Winnie the Pooh)
39. Micky Maus
40. Biene Maja
41. Kleiner Maulwurf
42. Paddington
43. Tigger
44. Sandmännchen
45. Pittiplatsch
46. Bernd das Brot
47. Kermit
48. Schnuffel
49. Hello Kitty
50. Pikachu
51. Stitch
52. Simba
53. Snoopy
54. Shaun das Schaf
55. Schlumpf
56. Käpt'n Blaubär
57. Kater Mikesch
58. Urmel
59. Grüffelo
60. Das kleine Gespenst
61. Das Sams
62. Findus
63. Kleiner Eisbär (Lars)
64. Minion
65. Dachs
66. Rentier
67. Spinne
68. Schlange
69. Fledermaus
70. Seestern
71. Seelöwe
72. Hund Bello

### D1505_01 – Nenne ein Getränk, das Kinder in die Schule mitbringen oder dort kaufen.
Granice: Gemeint sind alkoholfreie Getränke, die Kinder typischerweise von zu Hause mitnehmen oder in der Schule bzw. am Schulkiosk kaufen; Speisen und Obst zählen nicht.
Osnovni popis: Wasser; Mineralwasser; Apfelschorle; Apfelsaft; Orangensaft; Multivitaminsaft; Kakao; Schokomilch; Milch; Erdbeermilch; Eistee; Früchtetee; Limonade; Cola; Fanta; Smoothie; Holundersaft; Buttermilch; Trinkjoghurt
Novi:
1. Traubensaft
2. Traubenschorle
3. Johannisbeerschorle
4. Rhabarberschorle
5. Orangenschorle
6. Multivitaminschorle
7. Bananenmilch
8. Vanillemilch
9. Milchshake
10. Pfefferminztee
11. Hagebuttentee
12. Kräutertee
13. Kamillentee
14. Schwarztee
15. Pfirsich-Eistee
16. Ovomaltine
17. Capri-Sun (Capri-Sonne)
18. Fruchtsaft
19. Stilles Wasser
20. Sirupwasser (Sirup)
21. Himbeersirup
22. Holundersirup
23. Sprite
24. Spezi (Mezzo Mix)
25. Almdudler
26. Rivella
27. Süssmost
28. Tomatensaft
29. Karottensaft
30. Mangosaft
31. Ananassaft
32. Bananensaft
33. Fruchtnektar
34. Heiße Schokolade
35. Warme Milch
36. Hafermilch (Haferdrink)
37. Sojamilch
38. Mandelmilch
39. Kokoswasser
40. Trinkschokolade
41. Schulmilch (Pausenmilch)
42. Molke
43. Kefir
44. Trinkpäckchen
45. Energydrink

### D1803_01 – Nenne ein Essen oder Getränk, das bei Fußballspielen in Stadien im DACH-Raum verkauft wird.
Granice: Gilt für Speisen und Getränke, die Fans im Stadion oder an Ständen vor dem Stadion kaufen; Restaurantgerichte und Lebensmittel aus dem Supermarkt zählen nicht.
Osnovni popis: Bratwurst; Currywurst; Pommes frites; Bier; Leberkässemmel; Käsekrainer; Bosna; Brezel; Wiener Würstchen; Frankfurter; St. Galler Bratwurst; Cola; Radler; Mineralwasser; Döner; Hamburger; Pizza
Novi:
1. Popcorn
2. Erdnüsse
3. Chips
4. Nachos
5. Schnitzelsemmel
6. Fleischkäse
7. Rostbratwurst
8. Thüringer Rostbratwurst
9. Nürnberger Rostbratwürstchen
10. Bockwurst
11. Krakauer
12. Burenwurst
13. Cervelat
14. Grillwurst
15. Steak im Brötchen
16. Hot Dog
17. Gulaschsuppe
18. Erbsensuppe
19. Linsensuppe
20. Wurstsalat
21. Käsebrötchen
22. Laugenstange
23. Salzstangen
24. Schmalzbrot
25. Fischbrötchen
26. Kebab
27. Falafel
28. Veggie-Burger
29. Veganwurst
30. Waffeln
31. Zuckerwatte
32. Eis
33. Kaffee
34. Tee
35. Glühwein
36. Kinderpunsch
37. Kakao
38. Weizenbier (Weißbier)
39. Pils
40. Alkoholfreies Bier
41. Fassbier
42. Fanta
43. Sprite
44. Apfelschorle
45. Limonade
46. Energydrink
47. Spezi
48. Prosecco
49. Wein

### D1803_02 – Nenne etwas, das man in einem Fußballstadion im DACH-Raum sehen kann.
Granice: Gilt für feste Bauteile, Einrichtungen oder Gegenstände im oder am Stadion selbst; Fans, Spieler und Veranstaltungen zählen nicht.
Osnovni popis: Flutlicht; Anzeigetafel; Tribüne; Stehplatz; Sitzschale; Rasen; Tor; Eckfahne; Zaun; Laufbahn; Videowand; Stadionuhr; Fahne; Ballfangzaun; Ehrentribüne; Trainerbank; Pressetribüne; Dach; Drehkreuz
Novi:
1. Spielertunnel
2. Fankurve (Kurve)
3. Gästeblock (Gästesektor)
4. Heimblock
5. Südtribüne
6. Nordkurve
7. Business-Seats
8. Bandenwerbung (Werbebande)
9. LED-Banden
10. Spruchband (Banner)
11. Zaunfahne
12. Rasenheizung
13. Rasensprenger
14. Spielfeldlinien (Linien)
15. Mittelkreis
16. Anstoßpunkt
17. Elfmeterpunkt (Elfmeterpunkt)
18. Strafraum
19. Torlinie
20. Torpfosten (Pfosten)
21. Querlatte (Latte)
22. Tornetz (Netz)
23. Eingang (Stadioneingang)
24. Kasse (Kassenhäuschen)
25. Imbissstand (Kiosk)
26. Toiletten (Toilettenanlage)
27. Fanshop
28. Treppen
29. Fluchtweg
30. Kameras (Fernsehkameras)
31. Kamerakran
32. Spidercam
33. Fahnenmast
34. Schriftzug (Stadionname)
35. Vereinswappen (Logo)
36. Rolltreppe
37. Aufzug
38. Wellenbrecher
39. Gitter
40. Stadiongraben
41. Kabinentrakt (Kabine)
42. Mixed Zone
43. Interviewzone
44. Sektorenschild (Blocknummer)
45. Rollstuhlplätze
46. Familienblock
47. Lautsprecher
48. Stadionmuseum
49. Pfandautomat
50. Kartenautomat
51. Stützpfeiler
52. Dachmembran

### D1901_01 – Nenne eine Person, die für Deutschland, Österreich, die Schweiz oder Liechtenstein eine olympische Medaille gewonnen hat.
Granice: Gilt für jede Sportart und jede Zeit, Sommer- und Winterspiele zählen gleichermaßen; die Person muss mindestens eine Medaille für einen dieser vier Staaten gewonnen haben, Nachname genügt.
Osnovni popis: Steffi Graf; Toni Sailer; Hermann Maier; Katarina Witt; Franz Klammer; Magdalena Neuner; Birgit Fischer; Armin Hary; Ulrike Meyfarth; Britta Steffen; Karl Schäfer; Bernhard Russi; Robert Harting; Matthias Steiner; Dieter Baumann; Heike Drechsler; Vreni Schneider; Dario Cologna; Hanni Wenzel; Michael Groß; Kristin Otto; Simon Ammann
Novi:
1. Isabell Werth
2. Ludger Beerbaum
3. Reiner Klimke
4. Nicole Uphoff
5. Michael Jung
6. Ingrid Klimke
7. Fabian Hambüchen
8. Kristina Vogel
9. Jan Ullrich
10. Heike Henkel
11. Lars Riedel
12. Jürgen Schult
13. Boris Becker
14. Michael Stich
15. Alexander Zverev
16. Franziska van Almsick
17. Dagmar Hase
18. Kornelia Ender
19. Roland Matthes
20. Waldemar Cierpinski
21. Rosi Mittermaier
22. Georg Hackl
23. Sven Fischer
24. Michael Greis
25. Uschi Disl
26. Kati Wilhelm
27. Sven Hannawald
28. Jens Weißflog
29. Severin Freund
30. Andreas Wellinger
31. Eric Frenzel
32. Johannes Rydzek
33. Felix Neureuther
34. Maria Höfl-Riesch
35. Viktoria Rebensburg
36. Hilde Gerg
37. Katja Seizinger
38. Markus Wasmeier
39. Evi Sachenbacher-Stehle
40. Claudia Pechstein
41. Anni Friesinger
42. Gunda Niemann
43. Tatjana Hüfner
44. Natalie Geisenberger
45. Felix Loch
46. Sandra Kiriasis
47. André Lange
48. Francesco Friedrich
49. Aljona Savchenko
50. Robin Szolkowy
51. Ole Bischof
52. Britta Heidemann
53. Anja Fichtel
54. Kathrin Boron
55. Thomas Lurz
56. Paul Biedermann
57. Ronald Rauhe
58. Sebastian Brendel
59. Nils Schumann
60. Ilke Wyludda
61. Christoph Harting
62. Malaika Mihambo
63. Thomas Röhler
64. Julius Brink
65. Jonas Reckermann
66. Laura Ludwig
67. Kira Walkenhorst
68. Anna Gasser
69. Marcel Hirscher
70. Mario Matt
71. Benjamin Raich
72. Michaela Dorfmeister
73. Renate Götschl
74. Anita Wachter
75. Petra Kronberger
76. Thomas Morgenstern
77. Gregor Schlierenzauer
78. Wolfgang Loitzl
79. Toni Innauer
80. Felix Gottwald
81. Matthias Mayer
82. Stephan Eberharter
83. Fritz Strobl
84. Annemarie Moser-Pröll
85. Trixi Schuba
86. Anna Kiesenhofer
87. Roman Hagara
88. Anna Veith (Anna Fenninger)
89. Roger Federer
90. Stan Wawrinka
91. Belinda Bencic
92. Martina Hingis
93. Lara Gut-Behrami
94. Wendy Holdener
95. Michelle Gisin
96. Corinne Suter
97. Beat Feuz
98. Carlo Janka
99. Didier Défago
100. Dominique Gisin
101. Pirmin Zurbriggen
102. Peter Müller
103. Erika Hess
104. Michela Figini
105. Marie-Theres Nadig
106. Evelyne Leu
107. Mathilde Gremaud
108. Ramon Zenhäusern
109. Marco Odermatt
110. Fabian Cancellara
111. Nino Schurter
112. Jolanda Neff
113. Nicola Spirig
114. Christine Stückelberger
115. Steve Guerdat
116. Andreas Wenzel
117. Willi Frommelt
118. Paul Frommelt

### D1903_01 – Nenne eine Sportmarke für Kleidung oder Ausrüstung, die man in Deutschland, Österreich, der Schweiz und Liechtenstein kennt.
Granice: Zählt jede echte Marke mit Sportkleidung oder Sportausrüstung, die im DACH-Raum verbreitet ist; Händler ohne eigene Marke, reine Supermarktmarken und erfundene Namen zählen nicht.
Osnovni popis: Adidas; Nike; Puma; Under Armour; Asics; Reebok; New Balance; Hummel; Jako; Erima; Uhlsport; Kappa; Umbro; Salomon; Schöffel; Vaude; Jack Wolfskin; Mammut; Odlo; Craft; Ziener; Ortovox; Scott; Head; Fischer; Atomic; Rossignol; Stöckli; Blizzard; Kneissl; Dynafit; Wilson; Babolat; Speedo; Arena; Decathlon; The North Face; Columbia; Patagonia; Lotto; Diadora; Mizuno; Hoka; On; Salewa; Canyon; Cube; Specialized; Giant
Novi:
1. Fila
2. Champion
3. Ellesse
4. Le Coq Sportif
5. Jordan
6. Converse
7. Vans
8. Skechers
9. Brooks
10. Saucony
11. Merrell
12. Meindl
13. Lowa
14. Hanwag
15. Scarpa
16. La Sportiva
17. Haglöfs
18. Fjällräven
19. Berghaus
20. Marmot
21. Arc'teryx
22. Helly Hansen
23. Peak Performance
24. Maloja
25. Löffler
26. Gonso
27. Maier Sports
28. Killtec
29. McKinley
30. Falke
31. Icebreaker
32. Sportful
33. Castelli
34. Assos
35. Rapha
36. Gore Wear (Gore)
37. Uvex
38. Alpina
39. Giro
40. POC
41. Oakley
42. Julbo
43. Casco
44. Joma
45. Kempa
46. Derbystar
47. Molten
48. Spalding
49. Ortlieb
50. Deuter
51. Osprey
52. Gregory
53. Tatonka
54. Black Diamond
55. Petzl
56. Edelrid
57. Hestra
58. Roeckl
59. Reusch
60. Quiksilver
61. Billabong
62. O'Neill
63. Rip Curl
64. Burton
65. Völkl
66. Elan
67. Nordica
68. Tecnica
69. Lange
70. Leki
71. Swix
72. Toko
73. Holmenkol
74. Marker
75. Tyrolia
76. K2
77. Trek
78. Cannondale
79. Stevens
80. Bulls
81. Ghost
82. Rose
83. Merida
84. Bianchi
85. Cervélo
86. BMC
87. Riese & Müller
88. Haibike
89. Kalkhoff
90. Pegasus
91. Winora
92. Dunlop
93. Yonex
94. Kettler
95. Sigg
96. Vibram
97. Lululemon
98. Gymshark

### D2001_01 – Nenne ein Reptil oder einen Lurch, der in freier Natur in Deutschland, Österreich, der Schweiz oder Liechtenstein vorkommt.
Granice: Zählt nur, wenn die Art wild in der Region lebt; Zoo-, Terrarien- und Haustiere zählen nicht.
Osnovni popis: Ringelnatter; Blindschleiche; Zauneidechse; Mauereidechse; Kreuzotter; Schlingnatter; Äskulapnatter; Aspisviper; Feuersalamander; Alpensalamander; Bergmolch; Kammmolch; Teichmolch; Grasfrosch; Moorfrosch; Springfrosch; Laubfrosch; Wasserfrosch; Erdkröte; Kreuzkröte; Gelbbauchunke; Geburtshelferkröte
Novi:
1. Smaragdeidechse (Westliche Smaragdeidechse)
2. Östliche Smaragdeidechse
3. Waldeidechse (Bergeidechse)
4. Würfelnatter
5. Europäische Sumpfschildkröte (Sumpfschildkröte)
6. Fadenmolch
7. Alpenkammmolch
8. Italienischer Kammmolch
9. Karpatenmolch
10. Knoblauchkröte
11. Wechselkröte
12. Rotbauchunke
13. Italienischer Laubfrosch

### D2002_01 – Nenne eine große Hunderasse.
Granice: Zählt jede Hunderasse, die als groß oder riesig gilt; Mischlinge und kleine oder mittelgroße Rassen zählen nicht.
Osnovni popis: Deutsche Dogge; Bernhardiner; Neufundländer; Leonberger; Irischer Wolfshund; Mastiff; Bullmastiff; Mastino Napoletano; Dogue de Bordeaux; Großer Schweizer Sennenhund; Berner Sennenhund; Rottweiler; Kangal; Komondor; Kuvasz; Barsoi; Schottischer Hirschwolfhund; Pyrenäenberghund; Dogo Argentino; Akita
Novi:
1. Rhodesian Ridgeback
2. Dobermann
3. Deutscher Schäferhund (Schäferhund)
4. Boxer
5. Riesenschnauzer
6. Hovawart
7. Landseer
8. Tosa Inu
9. Cane Corso
10. Fila Brasileiro
11. Boerboel
12. Mastín Español (Spanischer Mastiff)
13. Tibetdogge (Tibetan Mastiff)
14. Kaukasischer Owtscharka
15. Zentralasiatischer Owtscharka
16. Greyhound
17. Saluki
18. Afghanischer Windhund
19. Azawakh
20. Weimaraner
21. Deutsch Drahthaar
22. Deutsch Kurzhaar
23. Großer Münsterländer
24. Irish Setter
25. Gordon Setter
26. Pointer
27. Labrador Retriever (Labrador)
28. Golden Retriever
29. Flat Coated Retriever
30. Chesapeake Bay Retriever
31. Alaskan Malamute
32. Siberian Husky (Husky)
33. Samojede
34. Grönlandhund
35. Bouvier des Flandres
36. Briard
37. Beauceron
38. Bobtail (Old English Sheepdog)
39. Collie
40. Belgischer Schäferhund
41. Malinois
42. Großpudel (Königspudel)
43. Dalmatiner
44. Bluthund
45. Dogo Canario (Presa Canario)
46. American Bulldog
47. American Staffordshire Terrier
48. Russischer Schwarzer Terrier
49. Airedale Terrier
50. Ungarischer Vorstehhund (Magyar Vizsla)
51. Sloughi
52. Tschechoslowakischer Wolfhund
53. Saarloos Wolfhund
54. Altdeutscher Hütehund

### D2006_01 – Nenne eine Katzenrasse.
Granice: Jede anerkannte Katzenrasse zählt; Farben, Fellmuster, Mischlinge und die allgemeine Hauskatze zählen nicht.
Osnovni popis: Perserkatze; Siamkatze; Maine Coon; Britisch Kurzhaar; Ragdoll; Bengalkatze; Sphynx; Scottish Fold; Norwegische Waldkatze; Russisch Blau; Heilige Birma; Abessinier; Türkisch Angora; Sibirische Katze; Ägyptische Mau; Türkisch Van; Manx; Munchkin; Burmakatze; Korat; Balinese; Chartreux; Exotic Shorthair; Savannah; Somali; Bombay; Ocicat; Cornish Rex; Devon Rex; Lykoi; Selkirk Rex; Kurilen-Bobtail; Nebelungkatze; Peterbald
Novi:
1. Orientalisch Kurzhaar
2. Orientalisch Langhaar
3. Neva Masquerade
4. Tonkanese
5. Singapura
6. Snowshoe
7. Ragamuffin
8. Havana Brown
9. Highland Fold
10. Scottish Straight
11. Britisch Langhaar
12. Europäisch Kurzhaar
13. Toyger
14. Pixie-Bob
15. Mekong Bobtail
16. Japanese Bobtail
17. American Bobtail
18. American Shorthair
19. American Curl
20. American Wirehair
21. LaPerm
22. Tiffany (Chantilly)
23. Thaikatze (Thai)
24. Himalayan (Colourpoint)
25. Kanaani
26. Sokoke
27. Serengeti
28. Chausie
29. Ukrainischer Levkoy
30. Donskoy
31. Elf
32. Minskin
33. Bambino
34. Napoleon
35. Deutsch Rex (German Rex)
36. Cymric
37. Highlander
38. Burmilla
39. Colorpoint Kurzhaar
40. Mandalay
41. Australian Mist
42. Russisch Weiß
43. Russisch Schwarz
44. Arabian Mau
45. Aphrodite Giant

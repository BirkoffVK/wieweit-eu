# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga BENELUX

Igra: Interrail liga BENELUX – igrači iz regije (NL, BE, LU); odgovori na nizozemskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na nizozemskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0806_01 – Noem een ingrediënt dat je nodig hebt om een cake te bakken.
Granice: Alleen eetbare ingrediënten die in het beslag of de topping gaan; geen gereedschap, geen kant-en-klaar gebak en geen merknamen.
Osnovni popis: Bloem; Ei; Boter; Suiker; Melk; Bakpoeder; Margarine; Zout; Vanille; Room; Yoghurt; Kwark; Karnemelk; Citroen; Chocolade; Cacao; Rozijnen; Appel; Honing; Maizena; Walnoten; Amandelspijs
Novi:
1. Vanillesuiker
2. Sinaasappelschil
3. Zelfrijzend bakmeel
4. Kaneel
5. Poedersuiker
6. Zonnebloemolie (Olie)
7. Mascarpone
8. Roomkaas
9. Banaan
10. Wortel
11. Courgette
12. Pompoen
13. Sinaasappel
14. Koffie
15. Rum
16. Amandelmeel
17. Hazelnoten
18. Pecannoten
19. Kokosrasp (Kokos)
20. Pindakaas
21. Frambozen
22. Blauwe bessen
23. Kersen
24. Peer
25. Rabarber
26. Gember
27. Kardemom
28. Nootmuskaat
29. Natriumbicarbonaat (Zuiveringszout)
30. Griesmeel
31. Pure chocolade
32. Chocoladedruppels
33. Witte chocolade
34. Appelmoes
35. Eigeel
36. Siroop (Stroop)
37. Rietsuiker
38. Koekkruiden
39. Havermout
40. Maanzaad
41. Pistachenoten
42. Cranberry's
43. Abrikozen
44. Jam (Confituur)
45. Sesamzaad
46. Water
47. Speculaaskruiden
48. Dadels

### K0904_01 – Noem een tropische of exotische vrucht die je in de Benelux in de winkel kunt kopen.
Granice: Vruchten uit warme streken die in supermarkten of op markten in België, Luxemburg of Nederland verkocht worden; geen gewone Europese fruitsoorten (appel, peer, aardbei enz.), geen sappen of gedroogd fruit.
Osnovni popis: Banaan; Ananas; Mango; Avocado; Kokosnoot; Papaja; Limoen; Dadel; Granaatappel; Passievrucht; Lychee; Physalis; Dragonfruit; Guave; Rambutan; Jackfruit; Durian; Sterfruit; Mangostan; Chirimoya; Tamarinde
Novi:
1. Kiwi
2. Citroen
3. Sinaasappel
4. Mandarijn
5. Clementine
6. Grapefruit (Pompelmoes)
7. Pomelo
8. Kaki (Sharonfruit)
9. Vijg
10. Cantaloupe
11. Watermeloen
12. Galiameloen (Honingmeloen)
13. Meloen
14. Nashi
15. Kumquat
16. Pitahaya
17. Tamarillo
18. Soursop (Zuurzak)
19. Longan
20. Kiwano
21. Plantain (Bakbanaan)
22. Pepino
23. Jujube
24. Yuzu
25. Granadilla
26. Feijoa
27. Mini-banaan
28. Rode banaan

### K0905_01 – Noem een theesoort of kruidenthee die je in Nederland, België of Luxemburg kunt drinken.
Granice: Alleen soorten thee, kruidenthee en hun smaken; geen merken, toebehoren of bereidingswijzen (zoals ijsthee of latte).
Osnovni popis: Zwarte thee; Groene thee; Witte thee; Oolong; Earl Grey; English Breakfast; Rooibos; Kamillethee; Pepermuntthee; Vruchtenthee; Hibiscusthee; Gemberthee; Citroenthee; Chai; Jasmijnthee; Matcha; Sencha; Pu-erh; Yerba mate; Lindebloesemthee; Brandnetelthee; Rozenbottelthee; Darjeeling; Assam; Ceylon; Lapsang souchong
Novi:
1. Gunpowder
2. Keemun
3. Genmaicha
4. Bancha
5. Hojicha
6. Gyokuro
7. Lung Ching (Dragon Well)
8. Verveine (IJzerkruid)
9. Venkelthee
10. Anijsthee
11. Saliethee
12. Tijmthee
13. Citroenmelisse (Melissethee)
14. Vlierbloesemthee
15. Goudsbloemthee
16. Bosvruchtenthee
17. Frambozenthee
18. Aardbeithee
19. Appelthee
20. Kaneelthee
21. Kurkumathee
22. Honeybush
23. Lavendelthee
24. Guayusa
25. Gele thee
26. Berkenthee
27. Paardenbloemthee
28. Gerstthee (Mugicha)
29. Nilgiri
30. Irish Breakfast
31. Russian Caravan
32. Vanillethee
33. Winterthee (Kerstthee)
34. Zoethoutthee
35. Perzikthee
36. Citroengras (Lemongrass)
37. Kokosthee
38. Gember-citroenthee

### K0906_01 – Noem een zoute snack of chipsmerk die je in de Benelux overal kunt kopen.
Granice: Zoute hapjes om uit de zak te eten, zoals chips, nootjes, crackers en popcorn. Geen zoete snacks, gebak of chocolade.
Osnovni popis: Lay's; Pringles; Doritos; Cheetos; Chio; Croky; Tuc; Popcorn; Gezouten pinda's; Cashewnoten; Tortillachips; Kroepoek; Bitterballen
Novi:
1. Smiths
2. Duyvis
3. Wokkels
4. Nibb-it
5. Bugles
6. Ruffles
7. Nimbo
8. Mini Cheddar
9. Snack-a-Jacks
10. Funyuns
11. Kaasstengels
12. Zoutjes (Zoute stengels)
13. Saltletts
14. Pretzels
15. Lorenz
16. Borrelnoten (Gezouten noten)
17. Studentenhaver
18. Pistachenoten
19. Amandelen
20. Paranoten
21. Rijstwafels
22. Rijstcrackers
23. Nacho's
24. Fritos

### K1001_01 – Noem een accessoire voor in de auto dat je in een winkel kunt kopen en in of op het interieur kunt aanbrengen of toevoegen.
Granice: Alleen spullen die in of op het interieur van de auto komen en in winkels verkocht worden; geen reserveonderdelen van de motor, geen onderdelen van het chassis en geen auto zelf.
Osnovni popis: Autostoelhoes; Automatten; Autogeurtje; Telefoonhouder; Zonnescherm; Dashcam; Navigatiesysteem; Autolader; Stuurhoes; Achteruitrijcamera; Parkeersensoren; Autokoelbox; Stoelverwarming
Novi:
1. Hoofdsteunhoes
2. Nekkussen (Reiskussen)
3. Rugsteun (Rugleuning)
4. Kofferbaknet (Bagagenet)
5. Organizer (Autoorganizer)
6. Autoprullenbak
7. Autostofzuiger
8. Spiegelhanger
9. Kinderzitje (Autostoeltje)
10. Zitverhoger
11. Gordelhoes
12. Dashboardmat
13. Carkit (Handsfree)
14. Autoradio
15. Subwoofer
16. Luidsprekers
17. Raamzonnescherm
18. Tablethouder
19. Zitkussen
20. Autodeken
21. Hondendeken
22. Hondenautogordel
23. Vloermat
24. Pookknop
25. Ledverlichting
26. Tissuehouder
27. Bekerhouder
28. Lendensteun
29. Autoprullenbakje

### K1001_02 – Noem een voorwerp dat veel mensen in het handschoenenkastje van hun auto bewaren.
Granice: Alleen losse, tastbare voorwerpen die vaak in het handschoenenkastje liggen; geen documenten en geen juridische gegevens daarover.
Osnovni popis: Zonnebril; Pen; Zakdoekjes; Snoepjes; Parkeerschijf; Reservesleutel; Wegenkaart; Zaklamp; Oplaadkabel; Ijskrabber; Notitieblokje; Lippenbalsem; Pleisters
Novi:
1. Kauwgom
2. Zakmes
3. Muntgeld (Kleingeld)
4. Leesbril
5. Brillenkoker
6. Handschoenen
7. Bandenspanningsmeter
8. Handgel
9. Luchtverfrisser
10. Aansteker
11. Powerbank
12. Cd's
13. Batterijen
14. Reservelampjes
15. Zekeringen
16. Zonnecrème
17. Natte doekjes
18. Verbandtrommel
19. Wegenatlas
20. Navigatie
21. Tape
22. Muts
23. Sjaal
24. Plastic zakje
25. Dropjes

### K1002_01 – Noem een compact stadsautomodel dat in België, Luxemburg of Nederland verkocht wordt of is.
Granice: Alleen modelnamen van kleine stadsauto's, één antwoord per model; geen merknamen en geen modellen met de naam van een dier.
Osnovni popis: Smart ForTwo; Renault Twingo; Fiat 500; Volkswagen up!; Citroën C1; Peugeot 108; Toyota Aygo; Kia Picanto; Hyundai i10; Ford Ka; Mini; Nissan Micra; Opel Karl; Seat Mii; Skoda Citigo; Suzuki Alto; Honda Jazz; Volkswagen Lupo; Peugeot 107; Fiat Seicento; Hyundai Atos; Citroën C2; Dacia Spring; Citroën Ami; Toyota iQ
Novi:
1. Volkswagen Polo
2. Ford Fiesta
3. Opel Corsa
4. Peugeot 208
5. Renault Clio
6. Citroën C3
7. Toyota Yaris
8. Mazda 2
9. Skoda Fabia
10. Seat Ibiza
11. Dacia Sandero
12. Suzuki Swift
13. Nissan Pixo
14. Suzuki Celerio
15. Mitsubishi Colt
16. Daihatsu Cuore
17. Daihatsu Sirion
18. Chevrolet Spark
19. Chevrolet Matiz
20. Fiat Panda
21. Fiat Cinquecento
22. Fiat Uno
23. Fiat Punto
24. Renault 5
25. Citroën 2CV
26. Citroën AX
27. Citroën Saxo
28. Peugeot 106
29. Peugeot 205
30. Opel Agila
31. Opel Adam
32. Smart ForFour
33. Hyundai i20
34. Kia Rio
35. Suzuki Ignis
36. Seat Arosa
37. Lancia Ypsilon
38. Microlino
39. Fiat 126
40. Daf 33
41. Daf 55
42. Autobianchi A112
43. Renault 4

### K1003_01 – Noem een onderdeel van de motor.
Granice: Onderdelen die in of direct op de motor zitten; geen carrosseriedelen, geen vloeistoffen.
Osnovni popis: Cilinder; Bougie; Turbo; Zuiger; Klep; Injector; Startmotor; Waterpomp; Dynamo; Distributieriem; Motorblok; Krukas; Nokkenas; Oliepomp; Uitlaatspruitstuk; Inlaatspruitstuk; Cilinderkop; Distributieketting; Thermostaat; Carter; Vliegwiel
Novi:
1. Kleppendeksel
2. Cilinderkopdichting (Koppakking)
3. Zuigerveer
4. Drijfstang
5. Distributietandwiel
6. Spanrol
7. Poly-V-riem (V-snaar)
8. Intercooler
9. Roetfilter
10. Katalysator
11. Gasklephuis
12. Luchtmassameter
13. Brandstofpomp
14. Common rail
15. Verdeler
16. Bobine (Ontstekingsspoel)
17. Lambdasonde
18. Oliepeilstok
19. Oliekoeler
20. EGR-klep
21. Oliepan
22. Motorsteun
23. Luchtfilter
24. Carburateur
25. Tuimelaar
26. Klepstoter
27. Brandstoffilter
28. Nokkenaskettingspanner
29. Krukaasdemper
30. Balansas
31. Oliefilter

### K1003_02 – Noem een onderdeel van de auto dat versleet en vervangen moet worden.
Granice: Onderdelen met een beperkte levensduur; geen vloeistoffen, geen banden.
Osnovni popis: Remblokken; Accu; Ruitenwissers; Remschijven; Schokdemper; Luchtfilter; Pollenfilter; Oliefilter; Uitlaat; Gloeilamp; Wiellager; Spoorstang; Draagarm; Koppelingsplaat; Roetfilter
Novi:
1. Remtrommel
2. Remklauw
3. Koplamp
4. Achterlicht
5. Aandrijfas
6. Homokineet
7. Stofhoes
8. Stabilisatorstang
9. Veerpoot
10. Draadveer
11. Motorsteun
12. Uitlaatrubber
13. Katalysator
14. Lambdasonde
15. Bougies
16. Gloeibougies
17. Ontstekingsbobine
18. Distributieriem
19. Waterpomp
20. Startmotor
21. Koppelingskabel
22. Vliegwiel
23. Brandstoffilter
24. Dieselfilter
25. Handremkabel
26. Cardanas
27. Remslang
28. Ruitenwissermotor
29. Remcilinder
30. Stuurhuisrubber
31. Thermostaat

### K1004_01 – Noem gereedschap dat je vaak vindt in een thuisgarage of werkplaats.
Granice: Handgereedschap of elektrisch gereedschap; geen auto-onderdelen en geen gewone huishoudspullen.
Osnovni popis: Hamer; Schroevendraaier; Boormachine; Zaag; Tang; Moersleutel; Inbussleutel; Waterpas; Haakse slijper; Schuurmachine; Cirkelzaag; Beitel; Rolmaat; Decoupeerzaag; Vijl; Lijmpistool; Bankschroef; Tafelzaag; Kettingzaag; Lasapparaat
Novi:
1. IJzerzaag
2. Kniptang
3. Waterpomptang
4. Striptang
5. Bitset
6. Klopboormachine
7. Boorset
8. Elektrische schaaf
9. Handschaaf
10. Schuurpapier
11. Deltaschuurmachine
12. Bovenfrees
13. Reciprozaag (Tijgerzaag)
14. Verstekzaag (Afkortzaag)
15. Lintzaag
16. Kruissleutel
17. Ratelsleutel (Doppenset)
18. Momentsleutel
19. Verstelbare sleutel
20. Klauwhamer
21. Rubberhamer
22. Bijl
23. Koevoet
24. Nietpistool
25. Schroefklem (Lijmklem)
26. Stanleymes (Cuttermes)
27. Kitspuit
28. Plamuurmes
29. Verfkwast
30. Verfroller
31. Ladder
32. Werkbank
33. Werkplaatsstofzuiger
34. Compressor
35. Soldeerbout
36. Multimeter
37. Gereedschapskist
38. Winkelhaak
39. Schuifmaat
40. Heggenschaar
41. Betonschaar
42. Draadsnijder
43. Houtbeitel
44. Moker

### K1004_02 – Noem iets wat mensen vaak in hun kofferbak bewaren.
Granice: Gewone spullen voor dagelijks of vrijetijdsgebruik; geen pech- of noodgevalspullen zoals gevarendriehoek, reflectievest, startkabels of krik, en geen gereedschap.
Osnovni popis: Boodschappentassen; Kinderwagen; Paraplu; Picknickkleed; Sporttas; Speelgoed; Ijskrabber; Strandstoel; Sneeuwschep; Hondenmand; Regenjas; Rugzak; Wasmand; Parasol; Kattenbak
Novi:
1. Fiets
2. Wandelschoenen
3. Winterbanden
4. Koeltas (Koelbox)
5. Picknickmand
6. Pet
7. Zonnebrandcrème
8. Strandhanddoek (Handdoek)
9. Zwemspullen
10. Voetbal
11. Tennisracket
12. Golftas
13. Ski's
14. Skistokken
15. Fietsendrager
16. Dakbox (Dakkoffer)
17. Plaid (Deken)
18. Reiskussen
19. Tent
20. Slaapzak
21. Barbecue
22. Kinderstoeltje
23. Luiertas
24. Reservekleren
25. Wandellaarzen
26. Rubberlaarzen
27. Reisbed
28. Visstoel
29. Hengel
30. Vuilniszak
31. Jerrycan
32. Drinkwater
33. Boeken
34. Verhuisdozen
35. Bierkrat
36. Fietspomp
37. Tuinstoelen
38. Potgrond
39. Hockeytas
40. Skateboard
41. Step
42. Hondenriem
43. Fotoapparaat
44. Waterbak voor hond
45. Opvouwbare fiets
46. Camera

### K1005_01 – Noem een apparaat dat in een huishouden in Nederland, België of Luxemburg via een USB-kabel wordt opgeladen of gevoed.
Granice: Telt: het apparaat zelf, dat via USB wordt opgeladen of gevoed. Telt niet: de lader of adapter, de stekker en de USB-kabel.
Osnovni popis: smartphone; tablet; powerbank; smartwatch; draadloze oordopjes; e-reader; Bluetooth-speaker; fitnesstracker; Nintendo Switch; oplaadbare zaklamp; elektrische tandenborstel; USB-kopjeswarmer; USB-ventilator
Novi:
1. Hoofdtelefoon (Koptelefoon)
2. Draadloze muis (Muis)
3. Draadloos toetsenbord (Toetsenbord)
4. Webcam
5. Microfoon
6. Ledstrip
7. Bureaulamp
8. Ventilator
9. Luchtbevochtiger
10. Mini-koelkast
11. Verwarmd kussen
12. Elektrische deken
13. Fietslampje
14. Fietscomputer
15. Gps (Navigatie)
16. Dashcam
17. Actiecamera (GoPro)
18. Drone
19. Gamecontroller
20. Steam Deck
21. Kindersmartwatch
22. Babyfoon
23. Digitale thermometer
24. Bloeddrukmeter
25. Scheerapparaat
26. Tondeuse (Haartrimmer)
27. Epilator
28. Massagepistool
29. Nachtlampje
30. Mp3-speler
31. Dictafoon
32. Leeslampje
33. Slimme plug
34. Slimme lamp
35. Wifi-versterker
36. Muggenlamp
37. Elektrische sigaret (Vape)
38. Handstofzuiger
39. Tv-stick
40. Draadloze lader
41. Mobiele printer
42. Handwarmer

### K1006_01 – Noem een merk van tv's, audio- of huishoudelijke elektronica dat in België, Luxemburg én Nederland verkocht wordt.
Granice: Alleen merknamen van elektronica voor thuis (tv, audio, kleine huishoudelektronica); geen winkelketens, geen modelnamen, geen merken die alleen in één land bekend zijn.
Osnovni popis: Philips; Samsung; Sony; LG; Panasonic; Sharp; Grundig; Bang & Olufsen; Yamaha; Bose; JBL; Toshiba; Hisense; TCL; Thomson; Pioneer; Technics; Blaupunkt; Loewe; Marantz; Denon; Onkyo
Novi:
1. Miele
2. Bosch
3. Siemens
4. Braun
5. Tefal
6. Krups
7. Moulinex
8. De'Longhi
9. Russell Hobbs
10. Melitta
11. Severin
12. Princess
13. Inventum
14. Kenwood
15. Rowenta
16. Dyson
17. Electrolux
18. AEG
19. Whirlpool
20. Beko
21. Haier
22. Hoover
23. Vorwerk
24. Nilfisk
25. Medion
26. Telefunken
27. Sanyo
28. JVC
29. Hitachi
30. Akai
31. Sennheiser
32. Harman Kardon
33. Teufel
34. Bowers & Wilkins
35. Sonos
36. Klipsch
37. Cambridge Audio
38. Nokia
39. Daewoo
40. Silvercrest
41. Tristar
42. Domo
43. Gorenje
44. Smeg
45. Bauknecht
46. Candy
47. Zanussi
48. Liebherr
49. Xiaomi
50. Magimix
51. Nedis
52. Hama
53. Metz
54. Sencor
55. Bomann
56. Sagem
57. Brandt
58. Saba
59. Tomtom

### K1006_02 – Noem een elektronisch apparaat dat in een typische Belgische, Luxemburgse of Nederlandse woonkamer staat of hangt.
Granice: Alleen apparaten die gewoonlijk in de woonkamer staan of hangen (ook als ze in een andere kamer kunnen); geen apparaten uit keuken, badkamer of slaapkamer en geen lampen.
Osnovni popis: Televisie; Luidspreker; Spelcomputer; Settopbox; Soundbar; Dvd-speler; Blu-ray-speler; Versterker; Subwoofer; Laptop; Tablet; Mediastreamer; Apple TV; Slimme speaker; Wifi-router; Platenspeler; Elektrische haard
Novi:
1. Radio
2. Dab-radio
3. Cd-speler
4. Stereo-installatie (Hifi-set)
5. Bluetooth-speaker
6. Smart-tv
7. Slimme thermostaat
8. Chromecast (Tv-stick; Firestick)
9. Videorecorder
10. Cassettedeck
11. Wekkerradio
12. Ventilator
13. Luchtreiniger
14. Robotstofzuiger
15. Pc (Computer)
16. Vr-bril
17. Digitale fotolijst
18. Beamer (Projector)

### K1104_01 – Noem een voedingsmiddel dat algemeen als gezond geldt.
Granice: Gewoon voedingsmiddel uit de winkel of keuken; geen supplementen, pillen, poeders of vitamine-dranken.
Osnovni popis: Spinazie; Broccoli; Boerenkool; Wortel; Tomaat; Paprika; Komkommer; Sla; Andijvie; Spruitjes; Prei; Rode biet; Knoflook; Ui; Champignons; Courgette; Bloemkool; Appel; Peer; Banaan; Sinaasappel; Kiwi; Aardbei; Blauwe bessen; Framboos; Druif; Citroen; Mandarijn; Avocado; Vijg; Zalm; Haring; Makreel; Sardine; Tonijn; Linze; Kikkererwt; Witte boon; Bruine boon; Tofu; Walnoot; Amandel; Hazelnoot; Pinda; Pompoenpit; Lijnzaad; Chiazaad; Havermout; Volkorenbrood; Bruine rijst; Quinoa; Volkorenpasta; Yoghurt; Kwark; Ei; Kefir; Olijfolie; Zuurkool; Edamame
Novi:
1. Kool (Witte kool)
2. Rode kool
3. Savooiekool
4. Spitskool
5. Paksoi
6. Radijs
7. Koolrabi
8. Pastinaak
9. Knolselderij
10. Bleekselderij
11. Venkel
12. Asperge
13. Artisjok
14. Aubergine
15. Maïs
16. Doperwten
17. Sperziebonen
18. Tuinbonen
19. Snijbonen
20. Peultjes
21. Waterkers
22. Veldsla
23. Rucola
24. IJsbergsla
25. Postelein
26. Zoete aardappel
27. Pompoen
28. Butternut
29. Spelt
30. Boekweit
31. Gierst
32. Couscous
33. Bulgur
34. Meergranenbrood
35. Roggebrood
36. Muesli
37. Granola
38. Noten
39. Pistache
40. Cashewnoten
41. Paranoot
42. Zonnebloempitten
43. Sesamzaad
44. Hummus
45. Miso
46. Tempeh
47. Kidneybonen
48. Zwarte bonen
49. Sojabonen
50. Griekse yoghurt
51. Cottage cheese
52. Kip (Kipfilet)
53. Kalkoen
54. Forel
55. Kabeljauw
56. Wilde zalm
57. Mosselen
58. Garnalen
59. Rauwkost
60. Groentesoep
61. Pruim
62. Kers
63. Perzik
64. Abrikoos
65. Meloen
66. Ananas
67. Rode bessen
68. Zwarte bessen
69. Gojibessen
70. Gedroogde abrikozen
71. Kokosolie
72. Gember
73. Kurkuma
74. Pure chocolade
75. Selderij
76. Watermeloen
77. Granaatappel
78. Papaja
79. Mango

### K1105_01 – Noem een beschermingsmiddel dat sporters dragen om hun lichaam te beschermen.
Granice: Uitrusting die het lichaam beschermt tegen blessures bij het sporten. Geen gewone sportkleding of sportschoenen zonder beschermende functie.
Osnovni popis: Helm; Scheenbeschermer; Kniebeschermer; Elleboogbeschermer; Mondbeschermer; Bokshandschoen; Enkelbandage; Sporttape; Borstbeschermer; Schouderbeschermer; Liesbeschermer; Fechtmasker
Novi:
1. Rugbeschermer (Rugprotector)
2. Polsbeschermer (Polsbrace)
3. Keepershandschoenen
4. Beschermvest (Protectorvest)
5. Elleboogbandage
6. Polsbandage
7. Vingertape
8. Nekbrace
9. Schaatshelm
10. Skatehelm
11. Skibril
12. Squashbril
13. Hockeymasker
14. Keepershelm
15. Honkbalhelm
16. Catchershandschoen
17. Cricketpads
18. Boksbeschermer
19. Gehoorbescherming
20. Wielrenhelm
21. Motorpak
22. Motorlaarzen
23. Beschermbril
24. Gebitsbeschermer
25. Hockeyscheenbeschermers

### K1105_02 – Noem een bekende rek- of conditie-oefening.
Granice: Een benoemde oefening zelf (bijvoorbeeld een specifieke houding of beweging). Geen algemene begrippen zoals stretchen, cardio of krachttraining en geen sporten als geheel.
Osnovni popis: Plank; Squat; Burpee; Push-up; Uitvalpas; Sit-up; Crunch; Jumping jack; Kuitrek; Spreidzit; Vlinderzit; Heupbrug; Wandzit; Dip; Kat-koe; Neerwaartse hond; Kobra; Superman; Bergbeklimmer; Kinderhouding
Novi:
1. Hamstringrek
2. Quadricepsrek
3. Bilspierrek
4. Heuprek
5. Kuitspierrek
6. Schouderrek
7. Tricepsrek
8. Nekrek
9. Rugrek
10. Zijwaartse buiging
11. Voorwaartse buiging
12. Hurkzit
13. Duivenhouding
14. Boomhouding
15. Krijgershouding
16. Driehoekshouding
17. Berghouding
18. Brug (Bruggetje)
19. Ploeghouding
20. Kameelhouding
21. Visjeshouding
22. Zonnegroet
23. Koehouding
24. Kathouding
25. Wandeluitval
26. Zijuitval
27. Zijplank
28. Hoge knieën
29. Butt kicks
30. Touwtjespringen
31. Kikkersprong (Squat jump)
32. Kettlebell swing
33. Kuitheffen
34. Optrekken (Pull-up)
35. Tricepsdip
36. Bicycle crunch
37. Beenheffen
38. Russian twist
39. Hip thrust
40. Goblet squat
41. Deadlift
42. Bear crawl
43. Hielenrek
44. Borstspierrek
45. Boogschutterhouding
46. Schildpadhouding
47. Lotuszit
48. Kleermakerszit
49. Sfinxhouding
50. Bootvormhouding
51. Staande voorwaartse vouw
52. Beencirkels
53. Armzwaaien

### K1106_01 – Noem een kapselstijl of kapselnaam die in België, Luxemburg of Nederland populair is.
Granice: Alleen benoemde kapsels en kapselstijlen (zoals bob of mullet); geen kleuren, lengtes of gewone beschrijvingen als "kort haar" of "lang haar".
Osnovni popis: Bob; Pony; Undercut; Mullet; Irokeze; Afro; Dreadlocks; Pixiecut; Quiff; Pompadour; Buzzcut; Crew cut; Potkap; Cornrows; Knot; Man bun; Paardenstaart; Shag; Lob; Franse bob; Gordijnpony; Fade; Marcelgolf; Bantoe-knoopjes
Novi:
1. Beach waves
2. Krullen
3. Permanent
4. Vlecht (Franse vlecht; Visgraatvlecht)
5. Hanenkam
6. Dutje (Dutch bun)
7. Messy bun
8. Hoge staart
9. Lage staart
10. Pigtails (Staartjes)
11. Zijkuif
12. Bowlcut (Kommetjeskapsel)
13. Pagekapsel
14. Rattenstaart
15. Wolfcut
16. French crop
17. Caesar cut
18. Slick back
19. Ivy league
20. Flattop
21. Taper fade
22. Skinfade
23. Fauxhawk
24. Beehive
25. Twists
26. Box braids
27. Locs
28. Kroonvlecht
29. Visstaartvlecht
30. Ballerinaknot
31. Franse rol
32. Punkkapsel
33. Skinhead
34. Gelaagde bob
35. Opsteekkapsel
36. Vlechtjes
37. Zijpony
38. Zijscheiding
39. Middenscheiding
40. Halve staart
41. Waterval-vlecht

### K1106_02 – Noem een parfum- of geurmerk dat in België, Luxemburg en Nederland verkocht wordt.
Granice: Alleen merknamen van parfums of geuren (het huis of label, bijvoorbeeld Chanel); geen namen van losse geuren, productlijnen of winkels.
Osnovni popis: Chanel; Dior; Calvin Klein; Hugo Boss; Giorgio Armani; Versace; Yves Saint Laurent; Gucci; Lancôme; Givenchy; Dolce & Gabbana; Paco Rabanne; Burberry; Estée Lauder; Prada; Ralph Lauren; Guerlain; Hermès; Jo Malone; Tom Ford; Thierry Mugler; Jean Paul Gaultier; Kenzo; Lacoste; Davidoff; Carolina Herrera; Bvlgari; Cartier; Michael Kors; Montblanc; Yves Rocher; Moschino; Chloé; Nina Ricci; 4711; Tabac; Diesel; Escada; Azzaro; Byredo; Le Labo; Creed; Kilian; Maison Margiela; Viktor&Rolf; Penhaligon's; Jil Sander; Rochas; Bruno Banani; Mexx; Boucheron
Novi:
1. Aramis
2. Issey Miyake
3. Clinique
4. Elizabeth Arden
5. Lanvin
6. Cacharel
7. Joop
8. Aigner
9. Cerruti
10. Narciso Rodriguez
11. Marc Jacobs
12. Vera Wang
13. Jimmy Choo
14. Valentino
15. Lalique
16. Floris
17. Acqua di Parma
18. Frederic Malle
19. Diptyque
20. Amouage
21. Serge Lutens
22. Maison Francis Kurkdjian
23. Parfums de Marly
24. Xerjoff
25. Nasomatto
26. Montale
27. L'Occitane
28. Rituals
29. Etro
30. Yardley
31. Dunhill
32. Zegna
33. Roberto Cavalli
34. Trussardi
35. Salvatore Ferragamo
36. Missoni
37. Laura Biagiotti
38. Lattafa
39. Roger & Gallet
40. Molinard
41. Fragonard
42. Caron
43. Annick Goutal
44. Balmain
45. Courrèges
46. Sisley
47. Zadig & Voltaire

### K1201_01 – Noem een soort jas of jack.
Granice: Alleen namen van soorten jassen en jacks; geen truien, vesten, broeken, schoenen of accessoires.
Osnovni popis: Winterjas; Regenjas; Donsjas; Parka; Anorak; Spijkerjas; Leren jas; Blazer; Trenchcoat; Bomberjack; Duffelcoat; Windjack; Softshelljack; Fleecejack; Pufferjack; Mantel; Skijas; Trainingsjack; Motorjas; Pilotenjas; Waxjas; Harringtonjack; Matrozenjas; Mackintosh
Novi:
1. Blouson
2. Bikerjack
3. Gewatteerde jas
4. Wollen jas
5. Jekker
6. Smoking
7. Sportjack
8. Poncho
9. Cape
10. Paletot
11. Capuchonjas
12. Bodywarmer
13. Gilet
14. Safarijack
15. Overshirt
16. Flightjacket
17. Varsity jacket (Collegejack)
18. Teddyjas
19. Jeansjack
20. Cabanjack (Caban)
21. Peacoat
22. Montgomery
23. Lodenmantel
24. Regenmantel
25. Stofjas
26. Bontjas
27. Shearlingjas
28. Rijjas
29. Jachtjack
30. Regenpak
31. Hardshelljack
32. Snowboardjack
33. Outdoorjack
34. Werkjas
35. Gabardinejas
36. Zomerjas
37. Winterjack

### K1202_01 – Noem een kledingstuk dat vooral voor sport of fitness gedragen wordt.
Granice: Kledingstuk voor sport of training (ook als je het dagelijks draagt); geen schoenen, geen sokken, geen sporthorloges en geen tassen.
Osnovni popis: Legging; Sportshort; Joggingbroek; Trainingspak; Sportshirt; Trainingsjack; Sportbh; Hardloopshort; Turnpakje; Rashguard
Novi:
1. Yogabroek
2. Compressiebroek
3. Voetbalshirt
4. Voetbalbroekje
5. Wielershirt
6. Fietsbroek
7. Wielerbroek
8. Zwembroek
9. Zwempak (Badpak)
10. Wetsuit
11. Skibroek
12. Skipak
13. Thermoshirt
14. Thermobroek
15. Hardloopbroek (Hardlooptight)
16. Hardloopshirt
17. Hardloopjack
18. Tennisrokje
19. Tennisshirt
20. Hockeyrokje
21. Hockeyshirt
22. Rugbyshirt
23. Basketbalshirt
24. Judopak (Judogi)
25. Karatepak
26. Balletpakje
27. Gympakje
28. Sportrok
29. Sporttop
30. Tanktop
31. Singlet
32. Zweetband
33. Fitnessshirt
34. Gymshirt
35. Boksshort
36. Triatlonpak
37. Sportvest
38. Skioverall
39. Snowboardbroek
40. Wielertrui
41. Wielerjersey
42. Voetbalbroek
43. Sporthemd
44. Hardlooptop
45. Tennisjurk
46. Gymbroek

### K1202_02 – Noem een kledingstuk voor het bovenlijf, zoals een shirt, top of trui.
Granice: Kledingstuk dat je op je bovenlijf draagt (shirts, tops, blouses, truien, vesten); geen jassen, geen broeken, geen rokken en geen jurken.
Osnovni popis: T-shirt; Overhemd; Blouse; Trui; Vest; Polo; Top; Hoodie; Sweatshirt; Coltrui; Tuniek; Corsage
Novi:
1. Hemdje (Singlet)
2. Onderhemd
3. Longsleeve
4. Cardigan
5. Gebreide trui
6. Rolkraagtrui
7. V-halstrui
8. Fleecetrui
9. Wikkelblouse
10. Bustier
11. Bandeautop
12. Halstertop
13. Spaghettitop
14. Camisole
15. Off-shoulder top
16. Bardot top
17. Tuniekblouse
18. Oversized shirt
19. Raglanshirt
20. Henleyshirt
21. Bodysuit (Body)
22. Bolero
23. Slipover (Pullunder)
24. Hawaïhemd
25. Kersttrui
26. Kanten top
27. Overshirt
28. Tanktop
29. Mouwloze top
30. Kapmouwshirt
31. Kabeltrui
32. Gehaakte top
33. Zijden blouse
34. Satijnen top
35. Meshtop
36. Hemdblouse
37. Spencer

### K1203_01 – Noem een schoenmerk dat men in Nederland, België en Luxemburg kent.
Granice: Merk of fabrikant van schoenen (ook sportschoenen); geen winkelketen en geen naam van een specifiek schoenmodel.
Osnovni popis: Nike; Adidas; Puma; Converse; Clarks; Dr. Martens; Ecco; Geox; Bata; Timberland; Hush Puppies; Rieker; Gabor; Tamaris; Birkenstock; Floris van Bommel
Novi:
1. New Balance
2. Asics
3. Reebok
4. Skechers
5. Vans
6. Fila
7. Kappa
8. Diadora
9. Hummel
10. Lotto
11. Mizuno
12. Saucony
13. Brooks
14. Hoka
15. On Running
16. Salomon
17. Merrell
18. Meindl
19. Lowa
20. Scarpa
21. Hanwag
22. Camper
23. Mephisto
24. Sioux
25. Josef Seibel
26. Ara
27. Remonte
28. Piedro
29. Shoesme
30. Bullboxer
31. Vingino
32. Replay
33. Lacoste
34. Fred Perry
35. Cruyff
36. Steve Madden
37. Ugg
38. Crocs
39. Havaianas
40. Teva
41. Toms
42. Tretorn
43. Hunter
44. Aigle
45. Gaastra
46. Superga
47. Lloyd
48. Sebago
49. Dockers
50. Wolky
51. Durea
52. Nubikk
53. Vagabond
54. Bianco
55. Bugatti
56. Under Armour
57. Jordan
58. Hey Dude
59. Allbirds
60. Veja
61. Sperry
62. Sorel
63. Kamik
64. Gabor Comfort
65. Palladium

### K1204_01 – Noem een kledingmerk of kledinglabel dat in heel de Benelux bekend is.
Granice: Merken of labels van kleding (inclusief modeontwerpers), die in België, Luxemburg en Nederland bekend zijn of verkocht worden; geen schoenen, tassen of sieraden alleen.
Osnovni popis: C&A; H&M; Zara; Levi's; Nike; Adidas; Hema; Tommy Hilfiger; Ralph Lauren; Esprit; Mexx; Scotch & Soda; G-Star RAW; Hunkemöller; Suitsupply; JBC; Sissy-Boy; Essentiel Antwerp; Dries Van Noten; Ann Demeulemeester
Novi:
1. Mango
2. Pull&Bear
3. Bershka
4. Stradivarius
5. Massimo Dutti
6. Uniqlo
7. Primark
8. Only
9. Vero Moda
10. Jack & Jones
11. Selected
12. Pieces
13. Name It
14. S.Oliver
15. Tom Tailor
16. Marc O'Polo
17. Gerry Weber
18. Street One
19. Cecil
20. Orsay
21. Tchibo
22. WE Fashion
23. Wehkamp
24. Zeeman
25. Mayerline
26. Xandres
27. CKS
28. Cast Iron
29. Petrol Industries
30. America Today
31. Cars Jeans
32. Expresso
33. Fred Perry
34. Lacoste
35. Gant
36. Hugo Boss
37. Armani
38. Gucci
39. Prada
40. Louis Vuitton
41. Chanel
42. Dior
43. Burberry
44. Moncler
45. Zadig & Voltaire
46. Sandro
47. Maje
48. Kiabi
49. Okaïdi
50. Jules
51. Celio
52. Promod
53. Camaïeu
54. Petit Bateau
55. Cyrillus
56. Damart
57. Armor Lux
58. Kaporal
59. Peek & Cloppenburg
60. Maison Margiela
61. Raf Simons
62. Walter Van Beirendonck
63. Dirk Bikkembergs
64. Olivier Strelli
65. Viktor & Rolf
66. Oilily
67. Scapa
68. Bellerose
69. Bonpoint
70. Replay
71. Pepe Jeans
72. Diesel
73. Wrangler
74. Lee
75. Gaastra
76. Hampton Bays
77. Marlies Dekkers
78. Claudia Sträter
79. Studio Anneloes
80. Mart Visser
81. Jan Taminiau
82. Vila
83. Superdry
84. Desigual
85. Gap
86. Next
87. Marks & Spencer
88. Abercrombie & Fitch
89. Hollister

### K1204_02 – Noem een patroon dat op stof of kleding voorkomt, zoals strepen of ruiten.
Granice: Patronen op stof en kleding (strepen, ruiten, stippen, bloemen, dierenprints, camouflage); geen kleuren, geen stoffen zelf en geen merknamen.
Osnovni popis: Strepen; Ruiten; Stippen; Bloemenprint; Luipaardprint; Schotse ruit; Camouflage; Zebraprint; Paisley; Slangenprint; Vichyruit; Visgraat; Hanenpoot; Chevron
Novi:
1. Gestippeld (Polkadot; Stippeltjes)
2. Bloemetjesprint (Bloemmotief)
3. Tijgerprint
4. Krokodillenprint
5. Giraffeprint
6. Koeienprint
7. Ikat
8. Batik
9. Tie-dye
10. Ombré (Kleurverloop)
11. Aquarelprint
12. Abstracte print
13. Grafische print
14. Geometrische print
15. Golven
16. Hartjes
17. Sterren
18. Maantjes
19. Argyle
20. Harlekijnruit
21. Damast
22. Toile de Jouy
23. Jacquard
24. Brokaat
25. Aztekenprint
26. Waxprint
27. Kente
28. Madras
29. Windowpane
30. Prince-de-galles
31. Glencheck
32. Tweed
33. Bretonse streep (Marinière)
34. Krijtstreep
35. Pinstripe
36. Palmbladeren (Tropische print)
37. Hawaiiprint
38. Fruitprint
39. Aardbeienprint
40. Vlinderprint
41. Veerprint
42. Bandanaprint
43. Geblokt
44. Gebloemd
45. Spikkels

### K1302_01 – Noem een magisch wezen of fabelwezen uit een sprookje of sage die in België, Luxemburg of Nederland wordt verteld – een soort wezen (bv. heks, reus), geen naam van een specifiek verhaalpersonage; hoorspelen en kinderboeken tellen niet mee.
Granice: 
Osnovni popis: Heks; Fee; Reus; Dwerg; Kabouter; Draak; Tovenaar; Trol; Weerwolf; Elf; Duivel; Geest; Witte Dame; Zeemeermin
Novi:
1. Nimf (Waternimf)
2. Waterman
3. Nikker (Nix)
4. Wicht
5. Witte wieven
6. Alven
7. Gnoom
8. Boomgeest
9. Wilde Jacht
10. Nachtmerrie
11. Fantoom
12. Bokkenrijder
13. Boeman
14. Eenhoorn
15. Pegasus
16. Griffioen
17. Feniks
18. Basilisk
19. Cycloop
20. Kobold
21. Kraken
22. Sirene
23. Triton
24. Rattenvanger
25. Helhond
26. Kwade fee
27. Goede fee
28. Elfenkoning (Elfenkoningin)
29. Waterdraak
30. Lintworm
31. Bergreus
32. Zeemonster
33. Zeeslang
34. Dodenrijder
35. Wilde jager
36. Spookhond
37. Zwarte hond

### K1303_02 – Noem een sitcom of komische serie die in Nederland, België of Luxemburg op televisie te zien is (geweest).
Granice: Telt: komische series met vaste personages en afleveringen, ook buitenlandse series die in de Benelux zijn uitgezonden. Telt niet: drama, nieuws, quizzen en sketchprogramma's.
Osnovni popis: Friends; The Big Bang Theory; Mr. Bean; Seinfeld; 'Allo 'Allo!; How I Met Your Mother; Modern Family; The Office; Fawlty Towers; Ja, zuster, nee zuster
Novi:
1. Frasier
2. Cheers
3. Married with Children
4. The Fresh Prince of Bel-Air
5. Roseanne
6. Everybody Loves Raymond
7. The King of Queens
8. Two and a Half Men
9. Brooklyn Nine-Nine
10. Parks and Recreation
11. Community
12. New Girl
13. Scrubs
14. Malcolm in the Middle
15. That '70s Show
16. Will & Grace
17. Arrested Development
18. 30 Rock
19. Curb Your Enthusiasm
20. Veep
21. Young Sheldon
22. Mike & Molly
23. The Nanny
24. Sabrina the Teenage Witch
25. Boy Meets World
26. Full House
27. Family Matters
28. Home Improvement
29. Dharma & Greg
30. Ellen
31. Mad About You
32. Third Rock from the Sun
33. Spin City
34. Murphy Brown
35. The Golden Girls
36. Taxi
37. M*A*S*H
38. Happy Days
39. Three's Company
40. Mork & Mindy
41. ALF
42. Absolutely Fabulous
43. Blackadder
44. Only Fools and Horses
45. Red Dwarf
46. Dad's Army
47. Keeping Up Appearances
48. Yes Minister
49. The Vicar of Dibley
50. Gavin & Stacey
51. Peep Show
52. The IT Crowd
53. The Inbetweeners
54. Miranda
55. Outnumbered
56. Father Ted
57. Black Books
58. Flodder
59. Zeg 'ns Aaa
60. Toen was geluk nog heel gewoon
61. De Kampioenen
62. Moeder, ik wil bij de rekening
63. Oppassen!!!
64. Het Zonnetje in Huis (Zonnetje in huis)

### K1304_01 – Noem een filmreeks met minstens drie delen.
Granice: Alleen filmreeksen of vervolgen met minstens drie films; losse films, tv-series en stripreeksen tellen niet.
Osnovni popis: Star Wars; Harry Potter; James Bond; De Heer der Ringen; Indiana Jones; Terug naar de toekomst; Jurassic Park; Toy Story; Shrek; Pirates of the Caribbean; Fast & Furious; Mission: Impossible; Die Hard; Rocky; De Terminator; The Matrix; Alien; De Pate; Star Trek; Ice Age; Kung Fu Panda; Home Alone; Men in Black; De Hongerspelen; Twilight; Transformers; Mad Max; Madagascar; Planet of the Apes; Austin Powers; Final Destination
Novi:
1. The Hobbit
2. Spider-Man
3. Batman
4. Superman
5. X-Men
6. Captain America
7. Iron Man
8. Avengers
9. Thor
10. Guardians of the Galaxy
11. Ant-Man
12. Blade
13. Deadpool
14. Resident Evil
15. Underworld
16. Saw
17. Scream
18. Vrijdag de 13e (Friday the 13th)
19. Halloween
20. A Nightmare on Elm Street
21. Paranormal Activity
22. Insidious
23. The Conjuring
24. Child's Play
25. Hellraiser
26. Predator
27. RoboCop
28. Jaws
29. Lethal Weapon
30. Rambo
31. Creed
32. Karate Kid
33. Police Academy
34. Naked Gun
35. Scary Movie
36. American Pie
37. The Hangover
38. Pink Panther
39. Jason Bourne (Bourne)
40. Taken
41. John Wick
42. The Expendables
43. Ocean's Eleven
44. Divergent
45. Maze Runner
46. De Kronieken van Narnia (Narnia)
47. Percy Jackson
48. Cars
49. Despicable Me (Verschrikkelijke Ikke)
50. Minions
51. How to Train Your Dragon
52. Hotel Transylvania
53. Beethoven
54. Free Willy
55. Dr. Dolittle
56. Look Who's Talking
57. Jumanji
58. Night at the Museum
59. Ghostbusters
60. Fantastic Beasts
61. Bad Boys
62. Hot Shots
63. Evil Dead
64. Scooby-Doo
65. Rush Hour
66. The Mummy
67. Lara Croft
68. Pitch Perfect
69. Step Up
70. Bridget Jones
71. Fifty Shades
72. Johnny English
73. Kingsman
74. Stargate
75. Spy Kids
76. Teenage Mutant Ninja Turtles
77. Beverly Hills Cop

### K1304_02 – Noem een monster of schurk uit een horrorfilm.
Granice: Figuren uit horrorfilms (monsters, moordenaars, spoken, demonen); figuren uit andere films, boeken of games tellen niet.
Osnovni popis: Dracula; Frankenstein's monster; Pennywise; Freddy Krueger; Nosferatu; De Mummie; De weerwolf; Jason Voorhees; Michael Myers; Chucky; Leatherface; Xenomorph; Norman Bates; Ghostface; Pinhead; Candyman; Gremlins; Jack Torrance; Pazuzu; Babadook; Sadako
Novi:
1. Annabelle
2. Valak (The Nun)
3. Hannibal Lecter
4. Jigsaw
5. Billy de pop
6. De Onzichtbare Man
7. Imhotep
8. Het Ding (The Thing)
9. The Blob
10. Cujo
11. Carrie
12. Regan
13. Damien
14. Krampus
15. Leprechaun
16. Pumpkinhead
17. M3GAN
18. Blair Witch
19. Wendigo
20. Kayako
21. Art the Clown
22. Mrs. Voorhees
23. Bughuul
24. The Wolf Man
25. Creature from the Black Lagoon

### K1305_01 – Noem een supermodel of modeicoon die wereldwijd bekend is.
Granice: Telt: (super)modellen en stijlicoons die wereldwijd bekend zijn, ook overleden. Geen modeontwerpers, geen merken, geen actrices zonder modellenwerk.
Osnovni popis: Kate Moss; Naomi Campbell; Cindy Crawford; Claudia Schiffer; Linda Evangelista; Christy Turlington; Tyra Banks; Gisele Bündchen; Heidi Klum; Twiggy; Iman; Doutzen Kroes; Carla Bruni; Jerry Hall; Veruschka
Novi:
1. Cara Delevingne
2. Kendall Jenner
3. Gigi Hadid
4. Bella Hadid
5. Adriana Lima
6. Alessandra Ambrosio
7. Miranda Kerr
8. Karlie Kloss
9. Kaia Gerber
10. Irina Shayk
11. Candice Swanepoel
12. Rosie Huntington-Whiteley
13. Elle Macpherson
14. Eva Herzigova
15. Helena Christensen
16. Stephanie Seymour
17. Yasmin Le Bon
18. Paulina Porizkova
19. Jean Shrimpton
20. Lauren Hutton
21. Janice Dickinson
22. Pat Cleveland
23. Beverly Johnson
24. Donyale Luna
25. Marisa Berenson
26. Kate Upton
27. Emily Ratajkowski
28. Winnie Harlow
29. Ashley Graham
30. Alek Wek
31. Liya Kebede
32. Naomi Sims
33. Joan Smalls
34. Jourdan Dunn
35. Chanel Iman
36. Lily Aldridge
37. Natalia Vodianova
38. Lara Stone
39. Sophie Dahl
40. Stella Tennant
41. Agyness Deyn
42. Poppy Delevingne
43. Rianne van Rompaey
44. Karolina Kurkova
45. Daria Werbowy
46. Carolyn Murphy
47. Amber Valletta
48. Shalom Harlow
49. Nadja Auermann
50. Tatjana Patitz
51. Dovima
52. Suzy Parker
53. Audrey Hepburn
54. Jane Birkin
55. Jacqueline Kennedy (Jackie Kennedy)
56. Prinses Diana (Princess Diana)
57. Romee Strijd
58. Imaan Hammam
59. Lindsey Wixson
60. Anouk Yve
61. Fernanda Tavares
62. Sara Sampaio
63. Taylor Hill
64. Jasmine Tookes
65. Hanne Gaby Odiele
66. Marpessa Hennink
67. Lisa Fonssagrives

### K1305_02 – Noem een liedje dat wereldwijd bekend is geworden door een film.
Granice: Telt: liedjes die door een film beroemd zijn geworden, doordat ze speciaal voor de film zijn geschreven of erin gebruikt worden. Geen albums, geen artiesten, geen filmtitels.
Osnovni popis: Unchained Melody; My Heart Will Go On; Eye of the Tiger; Stayin' Alive; Take My Breath Away; Footloose; What a Feeling; Let It Go; Somewhere Over the Rainbow; Singin' in the Rain; Mrs. Robinson; Gonna Fly Now; Shallow; Skyfall; Hakuna Matata; Under the Sea; Ghostbusters; Hallelujah; Bohemian Rhapsody
Novi:
1. Moon River
2. I Will Always Love You
3. (I've Had) The Time of My Life (Time of My Life)
4. Danger Zone
5. I Don't Want to Miss a Thing
6. Streets of Philadelphia
7. Lose Yourself
8. Circle of Life
9. Can You Feel the Love Tonight
10. A Whole New World
11. Beauty and the Beast
12. Colors of the Wind
13. You'll Be in My Heart
14. You've Got a Friend in Me
15. Remember Me
16. Summer Nights
17. You're the One That I Want
18. Greased Lightnin'
19. Hopelessly Devoted to You
20. Raindrops Keep Fallin' on My Head
21. Falling Slowly
22. Goldfinger
23. Live and Let Die
24. Nobody Does It Better
25. A View to a Kill
26. Diamonds Are Forever
27. For Your Eyes Only
28. No Time to Die
29. Die Another Day
30. The Man with the Golden Gun
31. Axel F
32. The Power of Love
33. Stand by Me
34. La Bamba
35. Gangsta's Paradise
36. Kiss from a Rose
37. Boogie Wonderland
38. James Bond Theme
39. The Good, the Bad and the Ugly
40. Mission: Impossible Theme
41. Chariots of Fire
42. The Imperial March
43. Star Wars Theme
44. Hedwig's Theme
45. Pink Panther Theme
46. Indiana Jones Theme
47. Everybody's Talkin'
48. Don't You (Forget About Me)
49. Take on Me
50. Up Where We Belong
51. Endless Love
52. Against All Odds
53. Arthur's Theme
54. The Rose
55. Let the River Run
56. Lady Marmalade
57. We Don't Talk About Bruno
58. Into the Unknown
59. This Is Me
60. Million Dreams
61. Rewrite the Stars
62. The Greatest Show
63. City of Stars

### K1306_01 – Noem een internationale serie of docu-serie van na 2010 die via een streamingdienst zoals Netflix, Disney+, Prime Video, Apple TV+ of HBO Max te zien is.
Granice: Telt: series van buiten de Benelux, uitgebracht sinds 2010, beschikbaar op een streamingdienst. Telt niet: films, Nederlandse, Vlaamse of Luxemburgse producties, en oudere series die alleen op lineaire tv zijn uitgezonden.
Osnovni popis: Stranger Things; Squid Game; Game of Thrones; The Crown; Money Heist; Peaky Blinders; The Witcher; Bridgerton; Black Mirror; Ted Lasso; The Last of Us; Wednesday; Sex Education; The Boys; Succession; Euphoria; Lupin; Ozark; Narcos; Better Call Saul; Fleabag; Chernobyl; Tiger King; Dark; Mindhunter
Novi:
1. The Walking Dead
2. House of Cards
3. Orange Is the New Black
4. Vikings
5. Westworld
6. House of the Dragon
7. The Rings of Power
8. The Mandalorian
9. The Handmaid's Tale
10. Big Little Lies
11. Sherlock
12. Downton Abbey
13. The Marvelous Mrs. Maisel
14. Fargo
15. True Detective
16. Homeland
17. Suits
18. Riverdale
19. Shadow and Bone
20. Cobra Kai
21. Outer Banks
22. Never Have I Ever
23. 13 Reasons Why
24. Elite
25. Dahmer
26. Beef
27. Baby Reindeer
28. Shogun
29. Fallout
30. Slow Horses
31. Loki
32. WandaVision
33. The Falcon and the Winter Soldier
34. Hawkeye
35. Ahsoka
36. Andor
37. Obi-Wan Kenobi
38. Yellowstone
39. Reacher
40. Jack Ryan
41. Emily in Paris
42. Virgin River
43. Selling Sunset
44. Love Is Blind
45. Too Hot to Handle
46. Drive to Survive
47. The Last Dance
48. Making a Murderer
49. The Tinder Swindler
50. Our Planet
51. Chef's Table
52. Cheer
53. Queer Eye
54. Boardwalk Empire
55. The Queen's Gambit
56. Anne with an E
57. Bodyguard
58. Kingdom
59. Alice in Borderland
60. Attack on Titan
61. One Piece
62. All of Us Are Dead
63. Crash Landing on You
64. Sweet Home
65. Sense8
66. The OA
67. Outlander
68. Poldark
69. The Last Kingdom
70. Gentleman Jack
71. Black Sails
72. Spartacus
73. The Great
74. Ginny & Georgia
75. You
76. Arcane
77. Heartstopper
78. Ratched
79. Hannibal
80. The Good Place
81. Schitt's Creek
82. Abbott Elementary
83. The Bear
84. Only Murders in the Building
85. Mr. Robot
86. Hacks
87. Station Eleven
88. The Expanse
89. Foundation
90. Silo
91. For All Mankind
92. Mythic Quest
93. Pachinko
94. The Morning Show

### K1401_01 – Noem een rockband (geen solo-artiest) uit eender welk land ter wereld die in de Benelux bekend is.
Granice: Elke rockgroep uit de hele wereld telt mee, ook Benelux-bands; solo-artiesten en bands zonder rockstijl tellen niet mee.
Osnovni popis: Queen; Rolling Stones; The Beatles; Led Zeppelin; Pink Floyd; AC/DC; Metallica; Guns N' Roses; Nirvana; Red Hot Chili Peppers; U2; Deep Purple; Scorpions; Rammstein; Kiss; The Who; Foo Fighters; Linkin Park; Green Day; Iron Maiden; Black Sabbath; Radiohead; Oasis; The Doors; Eagles; Dire Straits; Bon Jovi; Aerosmith; Muse; Golden Earring; Pearl Jam; Arctic Monkeys; Motörhead; The Clash; Status Quo; The Darkness
Novi:
1. Coldplay
2. Imagine Dragons
3. Maroon 5
4. OneRepublic
5. Fall Out Boy
6. Panic! at the Disco
7. My Chemical Romance
8. Blink-182
9. Sum 41
10. The Offspring
11. Simple Plan
12. Paramore
13. Evanescence
14. Nickelback
15. Creed
16. Disturbed
17. Slipknot
18. System of a Down
19. Korn
20. Limp Bizkit
21. Rage Against the Machine
22. Tool
23. Alice in Chains
24. Soundgarden
25. Stone Temple Pilots
26. Smashing Pumpkins
27. R.E.M.
28. The Cure
29. Depeche Mode
30. Joy Division
31. New Order
32. The Smiths
33. Blur
34. Pulp
35. Suede
36. Stereophonics
37. Kasabian
38. Kings of Leon
39. The Killers
40. The Strokes
41. The White Stripes
42. The Black Keys
43. Queens of the Stone Age
44. Royal Blood
45. Biffy Clyro
46. Franz Ferdinand
47. Bloc Party
48. The Libertines
49. Kaiser Chiefs
50. Snow Patrol
51. Keane
52. The Script
53. Toto
54. Foreigner
55. Journey
56. Boston
57. Styx
58. Europe
59. Whitesnake
60. Def Leppard
61. Mötley Crüe
62. Poison
63. Twisted Sister
64. Van Halen
65. ZZ Top
66. Lynyrd Skynyrd
67. Creedence Clearwater Revival
68. Fleetwood Mac
69. Genesis
70. Yes
71. Rush
72. Supertramp
73. Jethro Tull
74. King Crimson
75. The Kinks
76. The Animals
77. The Hollies
78. Cream
79. Bad Company
80. Thin Lizzy
81. Uriah Heep
82. Placebo
83. Garbage
84. Pixies
85. Weezer
86. Rancid
87. NOFX
88. Bad Religion
89. Ramones
90. Sex Pistols
91. Talking Heads
92. Blondie
93. The Police
94. Roxette
95. A-ha
96. The Cardigans
97. The Hives
98. Volbeat
99. Mastodon
100. Sepultura
101. Slayer
102. Megadeth
103. Anthrax
104. Judas Priest
105. Helloween
106. Within Temptation
107. Epica
108. The Gathering
109. Nightwish
110. Ghost
111. Gojira
112. Sabaton
113. Die Toten Hosen
114. Die Ärzte
115. Böhse Onkelz
116. Kraftwerk
117. Tokio Hotel
118. Wir sind Helden
119. Silbermond
120. Krokus
121. Indochine
122. Noir Désir
123. Téléphone
124. Triggerfinger
125. dEUS
126. Clouseau
127. Gorki
128. K's Choice
129. Soulwax
130. Absynthe Minded
131. Balthazar
132. Earth & Fire
133. Shocking Blue
134. Focus
135. Kayak
136. BLØF
137. De Dijk
138. Di-rect
139. Racoon
140. Kensington
141. De Staat
142. Doe Maar
143. Normaal
144. Urban Dance Squad
145. Bettie Serveert
146. Nits
147. Herman Brood & His Wild Romance
148. Trivium
149. Bullet for My Valentine
150. Avenged Sevenfold
151. Breaking Benjamin
152. Three Days Grace
153. Seether
154. Shinedown
155. Papa Roach
156. Godsmack
157. Hoobastank
158. Lostprophets
159. Good Charlotte
160. Yellowcard
161. Taking Back Sunday
162. Dashboard Confessional
163. Foals
164. Wolf Alice
165. Interpol
166. Editors
167. Elbow
168. Manic Street Preachers
169. Feeder
170. Travis
171. Embrace
172. Starsailor
173. Doves
174. The Verve
175. Ocean Colour Scene
176. Supergrass
177. The Stone Roses
178. Happy Mondays
179. Inspiral Carpets
180. Jesus and Mary Chain
181. Primal Scream
182. Spiritualized
183. Slowdive
184. My Bloody Valentine
185. Ride
186. Chvrches
187. Wolfmother
188. Jet
189. Silverchair
190. INXS
191. Men at Work
192. Crowded House
193. Powderfinger
194. Tame Impala

### K1403_01 – Noem een danssoort die in België, Luxemburg of Nederland bekend is.
Granice: Telt elke dans die op bals, in clubs, op feesten of op het podium wordt gedanst, inclusief volks- en gezelschapsdansen. Telt niet: sportonderdelen zonder dansstijl, losse danspassen of dansbewegingen en dansen die maar in één land bekend zijn.
Osnovni popis: Walsen; Tango; Salsa; Ballet; Hiphop; Samba; Rumba; Cha-cha-cha; Polka; Charleston; Breakdance; Twist; Flamenco; Swing; Jive; Foxtrot; Bachata; Tapdans; Boogie-woogie; Discofox; Jazzdans; Menuet; Quickstep; Merengue; Kizomba; Lambada; Mazurka; Quadrille; Line dance
Novi:
1. Argentijnse tango
2. Weense wals
3. Rock-'n-roll
4. Mambo
5. Bolero
6. Polonaise
7. Galop
8. Gavotte
9. Reel
10. Ierse dans
11. Square dance
12. Schuhplattler
13. Ländler
14. Hora
15. Sirtaki
16. Tarantella
17. Fandango
18. Sevillanas
19. Bossa nova
20. Capoeira
21. Zouk
22. Dancehall
23. Reggaeton
24. Bhangra
25. Bollywooddans
26. Buikdans
27. Haka
28. Hula
29. Stijldansen
30. Streetdance
31. Krump
32. Popping
33. Locking
34. Voguing
35. Waacking
36. Hedendaagse dans
37. Volksdans
38. Jig
39. Schotse dans
40. Morrisdans
41. Klompendans
42. Schottische
43. Reidans
44. Slowfox
45. Engelse wals
46. Macarena
47. Kuduro
48. Mashed potato
49. Madison
50. Electric slide
51. Hokey cokey
52. Vogeltjesdans
53. Conga
54. Kolo
55. Sardana
56. Zumba
57. Paaldans
58. Burlesque
59. Cancan
60. Cumbia
61. Milonga
62. Disco
63. Rueda de casino
64. Contemporary
65. Moderne dans

### K1404_01 – Noem iets wat je meeneemt naar een festival in België, Nederland of Luxemburg om te kamperen of om je tegen weer en wind te beschermen.
Granice: Alleen spullen die je zelf meeneemt voor kamperen, kleding of buitenuitrusting; geen eten, drank, tickets of muziekapparatuur.
Osnovni popis: Tent; Slaapzak; Slaapmat; Luchtbed; Kampeerstoel; Regenjas; Regenponcho; Rubberlaarzen; Zonnebril; Pet; Zonnehoed; Zonnecrème; Oordopjes; Powerbank; Hoofdlamp; Rugzak; Drinkfles; Paraplu; Handdoek; Haringen; Zeil; Kampeerkooktoestel; Opblaasbare eenhoorn; Kaartspel
Novi:
1. Tentdoek
2. Tentharing (Tentpen)
3. Scheerlijn
4. Tentlamp (Campinglamp)
5. Zaklamp
6. Lantaarn
7. Kampeerstoeltje (Vouwstoeltje)
8. Klapstoeltje
9. Kampeertafel (Campingtafel)
10. Koelbox (Koeltas)
11. Barbecue
12. Aansteker (Lucifers)
13. Deken (Plaid)
14. Pyjama
15. Warme trui
16. Sjaal
17. Muts
18. Handschoenen
19. Thermokleding (Thermo-ondergoed)
20. Wollen sokken
21. Reservesokken
22. Reservekleren
23. Regenbroek
24. Regenpak
25. Waterdichte tas (Drybag)
26. Vuilniszakken
27. Duct tape (Gaffa)
28. Touw
29. Zakmes (Multitool)
30. Muggenspray (Antimuggen)
31. Handgel
32. Natte doekjes
33. Badslippers
34. Wandelschoenen
35. EHBO-set
36. Pleisters
37. Oorkappen
38. Slaapmasker
39. Bivakzak
40. Hangmat
41. Strandlaken
42. Dagrugzak
43. Heuptasje
44. Oplader
45. Thermosfles (Thermos)
46. Jerrycan
47. Parasol (Strandscherm)
48. Windscherm
49. Reparatieset
50. Luchtpomp
51. Tentstokken
52. Voortent
53. Stormtouw
54. Vochtige doekjes
55. Zwembroek
56. Rolmatras
57. Opblaasbare matras
58. Tentmat
59. Fleecedeken
60. Hoodie

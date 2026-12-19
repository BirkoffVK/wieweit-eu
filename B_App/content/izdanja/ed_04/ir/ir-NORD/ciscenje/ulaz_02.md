# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga NORD

Igra: Interrail liga NORD – igrači iz regije (SE, NO, DK, FI, IS, EE, LV, LT, FO); odgovori na švedskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na švedskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K1001_01 – Nämn ett tillbehör som man kan köpa i butik och montera eller lägga in i bilens kupé.
Granice: Saker för bilens inredning och bekvämlighet; inga reservdelar till motorn, inga däck och inga saker som sitter utanför bilen.
Osnovni popis: Solskydd; Mattor; Doftgran; Mobilhållare; Nackkudde; Sätesskydd; Barnstol; Billaddare; Ryggkudde; Rattskydd; Kylbox; Bagagematta; Bilstereo; Navigator; Dashcam; Solgardin; Bagagenät; Kopphållare; Armstöd; Sitsvärmare; Massagekudde; Ljudisoleringsmatta; Kaffebryggare för 12 volt; Dammsugare för 12 volt
Novi:
1. Textilmattor
2. Rattpäls
3. Rattmuff
4. Spegelhängen
5. Hängande doftgran
6. Doftspridare
7. Luftrenare
8. Bilpapperskorg
9. Papperskorg för bilen
10. Hållare för surfplatta
11. Surfplattehållare
12. Ryggstöd
13. Svankstöd
14. Bältesskydd
15. Babyskydd
16. Bältesstol
17. Bälteskudde
18. Bilbarnkudde
19. Baksätesskydd
20. Hundskydd
21. Skyddsöverdrag
22. Organizer
23. Bilorganizer
24. Förvaringsficka
25. Förvaringsbox
26. Baksätesorganizer
27. Bilbord
28. Högtalare
29. Subwoofer
30. Bluetooth-adapter
31. FM-sändare
32. Handsfree
33. Cigarettändaruttag
34. Värmefilt
35. Värmedyna
36. Fotstöd
37. Pedalskydd
38. Backspegel
39. Extra backspegel
40. Barnspegel
41. Solrullgardin
42. Rullgardin
43. Insynsskydd
44. Bilkylskåp
45. Mugghållare
46. Askkopp
47. Askfat
48. Askkoppar
49. Paraplyhållare
50. Bilkuddar
51. Dynor
52. Glasögonfodral
53. Solglasögonhållare
54. Backkamera
55. Parkeringssensorer
56. Rattlås
57. Bagagehyllor
58. Bagagehylla
59. Hatthylla
60. Hatthyllor

### K1001_02 – Nämn ett fysiskt föremål som många brukar ha i handskfacket i bilen.
Granice: Fysiska saker, inga dokument (papper med juridiska uppgifter); bara sådant som ofta ligger i handskfacket.
Osnovni popis: Solglasögon; Servetter; Pennor; Tuggummi; Godis; Vinterhandskar; Läppbalsam; Näsdukar; Mynt; Laddkabel; Ficklampa; Parkeringsskiva; Vägkarta; Isskrapa; Reservnyckel; Handsprit; Plåster; Hårsnoddar; Snus; Pennkniv
Novi:
1. Vantar
2. Skruvmejsel
3. Tändare
4. Tändstickor
5. Pengar
6. Plånbok
7. Parkeringsbiljett
8. Parkeringskort
9. Parkeringstillstånd
10. Bruksanvisning
11. Manual
12. Bilens manual
13. Lampor
14. Reservlampor
15. Reservsäkringar
16. Säkringar
17. Batterier
18. Kartor
19. GPS
20. Telefonladdare
21. Biladapter
22. Hörlurar
23. CD-skivor
24. CD
25. Kassettband
26. USB-minne
27. USB-sticka
28. Fönsterduk
29. Putstrasa
30. Trasa
31. Våtservetter
32. Våtdukar
33. Toalettpapper
34. Plastpåse
35. Soppåse
36. Hårborste
37. Kam
38. Läppstift
39. Solkräm
40. Salva
41. Handkräm
42. Huvudvärkstabletter
43. Värktabletter
44. Munskydd
45. Reflexväst
46. Varselväst
47. Varningstriangel
48. Första hjälpen-låda
49. Sjukvårdssats
50. Anteckningsblock
51. Block
52. Skrivblock
53. Solglasögonfodral
54. Läsglasögon
55. Glasögon
56. Tandpetare
57. Deodorant
58. Luftfräschare
59. Barnleksak
60. Napp
61. Hundpåsar

### K1002_02 – Nämn en liten stadsbil (småbil) som säljs i Norden eller Baltikum.
Granice: Endast namnet på en kompakt småbil eller stadsbil, en modell per svar; inga märken ensamma, inga motortyper eller utrustningsnivåer.
Osnovni popis: Toyota Aygo; Peugeot 108; Citroën C1; Kia Picanto; Hyundai i10; Volkswagen up!; Škoda Citigo; Fiat Panda; Fiat 500; Renault Twingo; Smart ForTwo; Ford Ka; Opel Corsa; Seat Mii; Dacia Spring; Mitsubishi Space Star; Toyota Yaris; Suzuki Swift; Nissan Micra; Renault Clio; Hyundai i20; Suzuki Alto
Novi:
1. Volkswagen Polo
2. Ford Fiesta
3. Ford Ka+
4. Opel Karl
5. Opel Adam
6. Peugeot 107
7. Peugeot 208
8. Toyota Aygo X
9. Toyota iQ
10. Kia Rio
11. Fiat Uno
12. Fiat Punto
13. Mini Cooper
14. Mini One
15. Dacia Sandero
16. Seat Ibiza
17. Seat Arosa
18. Škoda Fabia
19. Suzuki Ignis
20. Suzuki Celerio
21. Suzuki Splash
22. Daihatsu Cuore
23. Daihatsu Sirion
24. Daihatsu Charade
25. Nissan Pixo
26. Mazda 2
27. Honda Jazz
28. Smart ForFour
29. Volkswagen Lupo
30. Volkswagen Fox
31. Opel Agila
32. Citroën C2
33. Citroën C3
34. Peugeot 106
35. Peugeot 205
36. Renault 5
37. Mitsubishi Colt
38. Mitsubishi Mirage
39. Lancia Ypsilon
40. Audi A1
41. Hyundai Getz
42. Chevrolet Spark
43. Daewoo Matiz
44. Chevrolet Matiz
45. Trabant
46. Austin Mini
47. Mini
48. Citroën 2CV
49. Renault Zoe
50. Renault Twizy
51. Honda e
52. Mini Electric
53. Citroën Ami
54. Volkswagen e-up!

### K1003_01 – Nämn en bildel som slits ut och måste bytas.
Granice: Delar med begränsad livslängd som byts vid slitage eller efter viss tid; inga vätskor; inga däck.
Osnovni popis: Bromsklossar; Tändstift; Torkarblad; Glödlampa; Batteri; Bromsskiva; Stötdämpare; Luftfilter; Oljefilter; Bränslefilter; Kopplingslamell; Tandrem; Drivrem; Drivaxel; Lambdasond; Tändspole; Glödstift; Kulled; Motorfäste; Gasvajer
Novi:
1. Kilrem
2. Kamkedja
3. Spänningsrulle
4. Remspännare
5. Vattenpump
6. Termostat
7. Kylare
8. Kylarslang
9. Bromsslang
10. Bromsbackar
11. Bromstrummor
12. Handbromsvajer
13. Kopplingsvajer
14. Svänghjul
15. Tryckplatta
16. Urtrampningslager
17. Hjullager
18. Styrled
19. Styrstag
20. Krängningshämmare
21. Krängningshämmarlänk
22. Fjäder
23. Spiralfjäder
24. Fjäderben
25. Bärarm
26. Länkarm
27. Bussning
28. Avgassystem
29. Ljuddämpare
30. Katalysator
31. Partikelfilter
32. Avgasrör
33. Turbo
34. Turboladdare
35. Insprutare
36. Bränslepump
37. Generator
38. Startmotor
39. Kupéfilter
40. Pollenfilter
41. Dieselfilter
42. Luftmassamätare
43. Vevaxelgivare
44. Kamaxelgivare
45. EGR-ventil
46. Ventilkåpspackning
47. Topplockspackning
48. Packning
49. Strålkastarlampa
50. Xenonlampa
51. Blinkerslampa
52. Bromsljus
53. Fönsterhiss
54. Gummibälg
55. Drivaxelmanschett
56. Drivknut
57. Servopump
58. Styrväxel
59. Kuggstång
60. Styrkulled
61. Spindelled
62. Kardanknut
63. Kardanled

### K1003_02 – Nämn ett märke av motorolja eller bensin som säljs på bensinstationer.
Granice: Varumärken för motorolja eller bränsle (bensin, diesel); inga bilmärken; bensinstationskedjor räknas när de säljer eget bränsle.
Osnovni popis: Shell; Castrol; Total; Esso; Neste; Circle K; Statoil; OKQ8; Mobil; Preem; St1; Texaco; Valvoline; Motul; Q8; Teboil; Repsol; Liqui Moly; Elf; Bardahl
Novi:
1. Castrol Magnatec
2. Total Quartz
3. Neste Pro
4. Neste Futura
5. Neste MY Renewable Diesel
6. Preem Evolution Diesel
7. Ingo
8. Gulf
9. Jet
10. Lukoil
11. Orlen
12. Circle K Miles
13. Circle K Miles Plus
14. Uno-X
15. Eni
16. Agip
17. Fuchs
18. Petronas
19. Petronas Syntium
20. Mannol
21. Ravenol
22. Texaco Havoline
23. BP
24. Esso Synergy
25. ABC
26. Viada
27. Virši
28. Virši-A
29. Astarte
30. Olerex
31. Alexela
32. Lotos
33. Orlen Lietuva
34. Baltic Petroleum
35. HVO100
36. V-Power
37. Shell FuelSave
38. Hydro Texaco
39. Kroon Oil

### K1004_01 – Nämn något man brukar ha i bagageutrymmet på bilen.
Granice: Föremål som folk brukar ha i bagageutrymmet. Inte bilens delar och inte nödutrustning för punktering, haveri eller att fastna.
Osnovni popis: Inköpskassar; Filt; Vattenflaska; Paraply; Hundbur; Barnvagn; Isskrapa; Handduk; Kylväska; Golfbag; Fotboll; Soppåse; Campingstol; Parasoll; Returflaskor; Julgran
Novi:
1. Reservdäck
2. Verktygslåda
3. Första hjälpen-låda
4. Brandsläckare
5. Hundgrind
6. Hundfilt
7. Lastgaller
8. Sulky
9. Cykel
10. Skidor
11. Pulka
12. Tält
13. Sovsäck
14. Picknickkorg
15. Picknickfilt
16. Fiskespö
17. Sportbag
18. Träningsväska
19. Gympapåse
20. Tygkassar
21. Plastkassar
22. Flaskor
23. Pantflaskor
24. Pantburkar
25. Skidskor
26. Stövlar
27. Gummistövlar
28. Reservkläder
29. Extra jacka
30. Regnkläder
31. Ficklampa
32. Startkablar
33. Bogserlina
34. Snökedjor
35. Vindrutespolarvätska
36. Motorolja
37. Spolarvätska
38. Presenning
39. Spännband
40. Lastspännband
41. Lastnät
42. Snöskyffel
43. Spade
44. Sand
45. Hink
46. Julklappar
47. Möbler
48. Flyttkartonger
49. Flyttkartong
50. Kartonger
51. Byggmaterial
52. Plankor
53. Brädor
54. Trädgårdsavfall
55. Ved
56. Vedsäckar
57. Bilbarnstol
58. Ridutrustning
59. Ridhjälm
60. Hjälm
61. Fotbollsskor
62. Badbyxor
63. Badväska
64. Strandstol
65. Strandleksaker
66. Luftmadrass
67. Luftpump
68. Cykelpump
69. Cykelhjälm
70. Barnleksaker
71. Leksaker
72. Papperskasse
73. Papperskassar
74. Termos
75. Kaffetermos
76. Gasolgrill
77. Grill
78. Engångsgrill
79. Grillkol
80. Fällstol
81. Fällbord
82. Campingbord
83. Hopfällbart bord
84. Skyddsfilt
85. Hundbädd
86. Hundskål
87. Hundtransportbur
88. Kattburar
89. Kattbur

### K1005_02 – Nämn en enhet i ett hushåll i Norden och Baltikum som laddas eller drivs via USB
Granice: Enheter som laddas eller drivs via USB-kabel eller USB-port. Inte själva kablarna, inte nätdrivna apparater och inte enheter som bara använder ett vanligt eluttag.
Osnovni popis: Mobiltelefon; Surfplatta; Trådlösa hörlurar; Powerbank; Smartklocka; Bärbar dator; E-läsare; Bärbar högtalare; Fitnessarmband; Elektrisk tandborste; Trådlös datormus; Handkontroll; Actionkamera
Novi:
1. Elektrisk rakapparat
2. Rakapparat
3. Trimmer
4. Hårtrimmer
5. Epilator
6. Elektrisk skäggtrimmer
7. Munspolare
8. Ljuskedja
9. LED-lampa
10. Nattlampa
11. Skrivbordslampa
12. Läslampa
13. Ficklampa
14. Pannlampa
15. Cykellampa
16. Cykelljus
17. Digitalkamera
18. Kamera
19. Videokamera
20. Babyvakt
21. Babyphone
22. Digital termometer
23. Tangentbord
24. Trådlöst tangentbord
25. Webbkamera
26. Extern hårddisk
27. USB-minne
28. GPS-klocka
29. Nintendo Switch
30. Steam Deck
31. Handhållen spelkonsol
32. VR-glasögon
33. Mp3-spelare
34. iPod
35. Digital bildram
36. Bärbar fläkt
37. Handhållen fläkt
38. Mini-fläkt
39. Handvärmare
40. Elektrisk cigarett
41. E-cigarett
42. Vape
43. Pulsmätare
44. Pulsklocka
45. Löparklocka
46. Aktivitetsmätare
47. Stegräknare
48. Blodtrycksmätare
49. Blodsockermätare
50. Hörapparat
51. Hörselapparater
52. Pekplatta
53. Digital läsplatta
54. Kindle
55. Kameradrönare
56. Drönare
57. Fjärrstyrd bil
58. Radiostyrd bil
59. Elektronisk leksak
60. Mikrofon
61. Podmikrofon
62. USB-mikrofon
63. Headset
64. Gaming-headset
65. Gamingmus
66. Ringlampa
67. Selfiepinne
68. Fitness tracker
69. Smart ring
70. Bluetooth-adapter
71. Bluetooth-tangentbord
72. Trådlös laddare
73. Trådlös laddplatta
74. Laddningsstation
75. Laddningsplatta
76. Digitalklocka
77. Väckarklocka
78. Digital väckarklocka
79. Smart dörrklocka
80. Övervakningskamera
81. Hemkamera
82. Bärbar projektor
83. Mini-projektor
84. Bärbar monitor

### K1006_01 – Nämn ett märke av TV, ljudutrustning eller hushållsapparater.
Granice: Tillverkarens märke för TV, hifi/ljud eller vitvaror som säljs i regionen. Inte butikskedjor (t.ex. Elgiganten), inte datorer eller mobiltelefoner.
Osnovni popis: Electrolux; Bang & Olufsen; Samsung; LG; Sony; Philips; Panasonic; Bosch; Siemens; Miele; AEG; Whirlpool; Sharp; Bose; JBL; Yamaha; Sonos; Hisense; TCL; Toshiba; Grundig; Pioneer; Technics; Hitachi; Kenwood; Sennheiser; Harman Kardon; Asko; Gorenje; Indesit; Zanussi; Hotpoint; Vestel; Denon; Marantz; Loewe; Blaupunkt; Vestfrost
Novi:
1. Beko
2. Arçelik
3. Smeg
4. Gaggenau
5. Neff
6. Husqvarna
7. Cylinda
8. Gram
9. Upo
10. Rosenlew
11. Candy
12. Hoover
13. Haier
14. Bauknecht
15. Liebherr
16. Hotpoint-Ariston
17. Ariston
18. Dyson
19. Roborock
20. iRobot
21. Vorwerk
22. Nilfisk
23. Kärcher
24. Bissell
25. Tefal
26. Braun
27. Moulinex
28. Krups
29. Rowenta
30. De'Longhi
31. Melitta
32. Snaigė
33. Sanyo
34. Mitsubishi Electric
35. Fujitsu
36. Daikin
37. JVC
38. Akai
39. Thomson
40. Telefunken
41. Finlux
42. Luxor
43. Tandberg
44. Beoplay
45. Dali
46. Dynaudio
47. Jamo
48. Libratone
49. Audiovector
50. Vifa
51. Monitor Audio
52. KEF
53. Bowers & Wilkins
54. Focal
55. Klipsch
56. Polk Audio
57. Cambridge Audio
58. Marshall
59. Teufel
60. Edifier
61. Anker Soundcore
62. Ultimate Ears
63. Beats
64. AKG
65. Audio-Technica
66. Shure
67. Skullcandy
68. Jabra
69. Onkyo
70. Rotel
71. NAD
72. Arcam
73. Naim
74. Linn
75. Rega
76. Teac
77. Lenco
78. Roberts
79. Tivoli Audio
80. Hegel
81. Nordmende
82. Metz
83. Xiaomi
84. Strong
85. Medion

### K1006_02 – Nämn en elektrisk apparat eller lampa som normalt står i ett vardagsrum.
Granice: Apparat eller lampa som hör hemma i vardagsrummet. Inte möbler, inte apparater för kök, badrum eller personlig vård.
Osnovni popis: TV; Spelkonsol; Golvlampa; Högtalare; Blu-ray-spelare; Radio; Router; Soundbar; Streamingbox; Digitalbox; Smarthögtalare; Förstärkare; Projektor; Elektrisk eldstad; Luftrenare
Novi:
1. Läslampa
2. Fönsterlampa
3. Adventsljusstake
4. Julbelysning
5. Ljusslinga
6. Ljuskedja
7. Led-list
8. LED-belysning
9. Vägglampa
10. Spotlight
11. Lavalampa
12. Elektrisk ljusstake
13. Adventsstjärna
14. Julstjärna
15. Hemmabio
16. Hemmabiosystem
17. Stereo
18. Stereoanläggning
19. Musikanläggning
20. Skivspelare
21. Vinylspelare
22. CD-spelare
23. Kassettspelare
24. Videobandspelare
25. Videospelare
26. Dator
27. Bärbar dator
28. Surfplatta
29. Nintendo
30. Wii
31. Golvfläkt
32. Bordsfläkt
33. Takfläkt
34. Värmefläkt
35. Värmeelement
36. Elradiator
37. Oljeradiator
38. Luftvärmepump
39. Värmepump
40. Luftkonditionering
41. AC
42. Luftfuktare
43. Luftavfuktare
44. Avfuktare
45. Antenn
46. Rumsantenn
47. Fjärrkontroll
48. Universalfjärrkontroll
49. Smarta lampor
50. Philips Hue
51. Smart belysning
52. Smart tv
53. Smart display
54. Google Nest Hub
55. Alexa
56. HomePod
57. Fast telefon
58. Telefonlur
59. Trådlös telefon
60. Mobilladdare
61. Grenuttag
62. Förlängningssladd
63. Förlängningskabel
64. Dekorationsbelysning
65. Akvarium
66. Fiskakvarium
67. Vattenfontän
68. Inomhusfontän
69. Datorskärm
70. Skärm
71. Monitor
72. TV-box
73. Modem
74. Mesh-router
75. NAS
76. Kabel-TV-box
77. Parabolmottagare
78. Satellitmottagare
79. Kabelbox
80. TV-dekoder
81. Dekoder
82. Radiomottagare
83. Digitalradio
84. Internetradio

### K1103_01 – Nämn en medicinsk behandling eller terapi som används i Norden eller Baltikum.
Granice: Metoder som ges till patienter, t.ex. behandlingar och terapier. Inte läkemedel, sjukdomar, läkare eller kirurgiska ingrepp.
Osnovni popis: Akupunktur; Kognitiv beteendeterapi; Strålbehandling; Kemoterapi; Fysioterapi; Massage; Dialys; Psykoterapi; Osteopati; Ergoterapi; IVF; Kiropraktik; Homeopati; Logopedi; Kryoterapi; Ljusterapi; Gyttjebehandling; Reflexologi; Hirudoterapi
Novi:
1. Akupressur
2. Naprapati
3. Manuell terapi
4. Lymfdränage (lymfbehandling)
5. Bindvävsmassage
6. Sportmassage
7. Psykodynamisk terapi
8. Psykoanalys
9. Familjeterapi
10. Parterapi
11. Gruppterapi
12. EMDR
13. Exponeringsterapi
14. Acceptance and commitment therapy (ACT)
15. Dialektisk beteendeterapi (DBT)
16. Metakognitiv terapi
17. Schematerapi
18. Konstterapi
19. Musikterapi
20. Dansterapi
21. Ridterapi (hippoterapi)
22. Djurassisterad terapi
23. Hydroterapi
24. Syrgasbehandling (syrgasterapi)
25. Hyperbar syrgasbehandling (tryckkammarbehandling)
26. Immunterapi
27. Hormonterapi
28. Protonterapi
29. Brachyterapi
30. Peritonealdialys
31. Laserbehandling (laserterapi)
32. Chockvågsbehandling
33. TENS (elektrisk nervstimulering)
34. Magnetterapi
35. Transkraniell magnetstimulering (TMS)
36. Elektrokonvulsiv terapi (ECT)
37. Biofeedback
38. Neurofeedback
39. Hypnos (hypnoterapi)
40. Mindfulness
41. Motiverande samtal
42. Smärtrehabilitering
43. Palliativ vård
44. Andningsträning
45. Lungrehabilitering
46. Hjärtrehabilitering
47. Synträning
48. Röstterapi
49. Balansträning
50. Gångträning
51. Träningsterapi (medicinsk träningsterapi)
52. Fysisk aktivitet på recept (FaR)
53. Kostbehandling
54. Rökavvänjning
55. Avgiftning
56. Metadonbehandling (substitutionsbehandling)
57. UVB-behandling
58. Fotodynamisk terapi
59. Värmebehandling
60. Köldbehandling
61. Lerbad (lerpackning)
62. Paraffinbehandling
63. Kompressionsbehandling
64. Sårvård
65. Allergibehandling (hyposensibilisering)
66. CPAP-behandling (CPAP)
67. Neurorehabilitering
68. Ryggskola
69. Stressbehandling
70. Insulinbehandling
71. Fertilitetsbehandling
72. Smärtbehandling
73. Strokerehabilitering
74. Tinnitusbehandling
75. Ätstörningsbehandling
76. Missbruksbehandling
77. Aknebehandling
78. Psoriasisbehandling
79. Fotvård

### K1105_02 – Nämn en namngiven stretching- eller konditionsövning.
Granice: Namngiven övning för stretching eller kondition. Inte allmänna ord som stretcha eller träna, inte sporter som löpning eller simning, och inte redskap.
Osnovni popis: Armhävning; Knäböj; Utfall; Plankan; Situp; Burpee; Hopp-jack; Bergsklättrare; Dips; Marklyft; Höftlyft; Kobra; Nedåtvänd hund; Barnposition; Katt-ko; Hamstringsstretch; Quadstretch; Vadsträckning; Bröststräckning; Solhälsning; Framåtböj; Tåhävning
Novi:
1. Sidoplanka
2. Ryggresning
3. Rygglyft
4. Superman
5. Glute bridge
6. Bäckenlyft
7. Brygga
8. Magrullning
9. Crunches
10. Cykelcrunch
11. Rysk twist
12. Benlyft
13. Liggande benlyft
14. Saxsparkar
15. Flutter kicks
16. Höga knän
17. Skuttar
18. Stjärnhopp
19. Hopprep
20. Pushups
21. Diamantarmhävning
22. Triceps dips
23. Chins
24. Pull-ups
25. Pullups
26. Hantelrodd
27. Axelpress
28. Bänkpress
29. Vadpress
30. Bulgarian split squat
31. Wall sit
32. Väggsittande
33. Vägg-sittande
34. Utfall framåt
35. Utfall bakåt
36. Sidoutfall
37. Fyrfotastående
38. Bird dog
39. Dead bug
40. Hollow body
41. Båtposition
42. Krigare
43. Kriger 1
44. Krigare 2
45. Trädet
46. Trädposition
47. Triangeln
48. Kråkan
49. Hjulet
50. Bron
51. Lotusställning
52. Skräddarställning
53. Fjärilsstretch
54. Fjäril
55. Duvan
56. Duvposition
57. Katt-kossa
58. Kattkossa
59. Stretch av bröstmuskeln
60. Nackstretch
61. Axelstretch
62. Tricepsstretch
63. Bicepsstretch
64. Höftböjarstretch
65. Höftstretch
66. Lårstretch
67. Ryggstretch
68. Sidostretch
69. Sidoböj
70. Ryggradsvridning
71. Vridning i sittande
72. Fotledscirklar
73. Armcirklar
74. Axelcirklar
75. Höftcirklar
76. Foam rolling
77. Marschera på stället
78. Marsch på stället
79. Skridskohopp
80. Skateråkarhopp
81. Lådhopp
82. Box jumps
83. Squat jumps
84. Knäböj med hopp
85. Utfallshopp
86. Kettlebell swing
87. Björngång
88. Krabbgång
89. Grodhopp
90. Ankgång
91. Planka med benlyft
92. Plank jacks
93. Spindelman-planka
94. Spindelplanka
95. Sidoplanka med höftlyft
96. Höftlyft på ett ben
97. Enbensböj
98. Pistol squat
99. Enbens marklyft
100. Rumänsk marklyft
101. Good morning
102. Handstående
103. Huvudstående
104. Stol-pose
105. Stolen
106. Stående framåtböj
107. Liggande vridning
108. Shavasana
109. Savasana
110. Båten
111. Kameldjuret
112. Kobran
113. Sfinxen
114. Sfinxställning
115. Lutande armhävning
116. Knä-armhävning
117. Armhävning på knä
118. Breda armhävningar
119. Smala armhävningar
120. Triceps-armhävning
121. Ryggbrygga
122. Sidbrygga
123. Sidolyft
124. Axellyft
125. Frontlyft
126. Bicepscurl
127. Tricepspress
128. Franskt press
129. Hammercurl
130. Hantelpress
131. Flyes
132. Kabelflyes
133. Latsdrag
134. Skivstångsrodd
135. Axeldrag
136. Hög pull
137. Facepull

### K1106_01 – Nämn ett kosmetiskt produkt som används i ansiktet.
Granice: Make-up och hudvård för ansiktet; inte för ögon, läppar, naglar eller kroppen.
Osnovni popis: Foundation; Puder; Ansiktskräm; Concealer; Rouge; Ansiktsmask; Ansiktstvätt; Bronzer; Primer; BB-kräm; Ansiktsserum; Ansiktstonic; Peeling; Highlighter; Konturpuder; CC-kräm; Ansiktsolja
Novi:
1. Ansiktsrengöring (rengöringsmjölk)
2. Rengöringsgel
3. Micellärt vatten
4. Makeupborttagare
5. Solkräm
6. Solskydd för ansiktet
7. Ansiktssolkräm
8. Ansiktsspray
9. Fixeringsspray
10. Setting spray
11. Setting powder
12. Lösa puder
13. Kompaktpuder
14. Mineralpuder
15. Flytande foundation
16. Tonad dagkräm
17. Färgad dagkräm
18. Skin tint
19. Korrektor
20. Färgkorrigerare
21. Kindrouge
22. Cream blush
23. Krämrouge
24. Contour stick
25. Illuminator
26. Highlighter stick
27. Självbrännande ansiktsdroppar
28. Självbrun
29. Vitamin C-serum
30. Hyaluronsyra
31. Hyaluronserum
32. Retinol
33. Retinolkräm
34. Niacinamid
35. Kolmask
36. Sheet mask
37. Tygmask
38. Sovmask
39. Ansiktsscrub
40. Exfoliator
41. Syrapeeling
42. AHA
43. BHA
44. Pormask
45. Pore strips
46. Näsremsor
47. Finnkräm
48. Aknekräm
49. Punktbehandling
50. Hudtoner
51. Essence
52. Ansiktsdimma
53. Nattmask
54. Rosenvatten
55. Aloe vera
56. Aloe vera-gel
57. Hamamelis
58. Ansiktsborste
59. Rengöringsborste
60. Jaderulle
61. Gua sha
62. Ansiktsroller
63. Dermaroller
64. Cold cream
65. Vaselin
66. Pigmentfläckskräm
67. Antiage-kräm
68. Anti-age
69. Rynkkräm
70. Kollagenkräm
71. Kräm mot rodnad
72. Ansiktskräm för män
73. Rakkräm
74. Rakskum
75. Raklödder
76. Aftershave
77. Rakgel
78. Rakvatten
79. Rakolja

### K1106_02 – Nämn ett parfymmärke som säljs i Norden och Baltikum.
Granice: Endast namn på parfymmärken (varumärken); inte enskilda dofter eller produktnamn.
Osnovni popis: Chanel; Dior; Giorgio Armani; Calvin Klein; Gucci; Yves Saint Laurent; Hugo Boss; Lancôme; Guerlain; Givenchy; Prada; Versace; Dolce & Gabbana; Burberry; Hermès; Tom Ford; Estée Lauder; Kenzo; Davidoff; Bvlgari; Valentino; Ralph Lauren; Jean Paul Gaultier; Paco Rabanne; Lacoste; Thierry Mugler; Elizabeth Arden; Diptyque; Jo Malone; Montblanc; Issey Miyake; Carolina Herrera; Marc Jacobs; Cartier; Michael Kors; Byredo; Le Labo; Azzaro; Nina Ricci; Rochas; Lalique; Creed
Novi:
1. Maison Francis Kurkdjian
2. Serge Lutens
3. Annick Goutal
4. Penhaligon's
5. Acqua di Parma
6. Frederic Malle
7. Amouage
8. Parfums de Marly
9. Mancera
10. Montale
11. By Kilian
12. Kilian
13. Lattafa
14. Rasasi
15. Al Haramain
16. Afnan
17. Chloé
18. Maison Margiela
19. Narciso Rodriguez
20. Jimmy Choo
21. Moschino
22. Trussardi
23. Roberto Cavalli
24. Salvatore Ferragamo
25. Emporio Armani
26. Joop
27. Jil Sander
28. Escada
29. Tommy Hilfiger
30. Cacharel
31. Lanvin
32. Fendi
33. Karl Lagerfeld
34. Lolita Lempicka
35. Louis Vuitton
36. Dunhill
37. Bottega Veneta
38. Balenciaga
39. Loewe
40. Clinique
41. Biotherm
42. Clarins
43. Shiseido
44. Zadig & Voltaire
45. Nautica
46. Abercrombie & Fitch
47. Hollister
48. Mexx
49. Esprit
50. Aigner
51. Boucheron
52. Van Cleef & Arpels
53. Chopard
54. Hugo
55. Axe
56. Lynx
57. Old Spice
58. Brut
59. Playboy
60. 4711
61. Tabac
62. Yardley
63. Revlon
64. Max Factor
65. Nivea

### K1201_01 – Nämn en typ av kappa eller jacka.
Granice: Typer av ytterplagg som kappa eller jacka. Inga material, skor, mössor eller tröjor.
Osnovni popis: Jacka; Kappa; Vinterjacka; Parka; Dunjacka; Regnjacka; Vindjacka; Fleecejacka; Blazer; Bomberjacka; Trenchcoat; Överrock; Mackintosh; Skaljacka; Softshelljacka; Pufferjacka; Skidjacka; Pälskappa; Anorak; Täckjacka; Pea coat; Vaxjacka; Toppatakki; Duffelcoat; Ulster
Novi:
1. Kostymjacka
2. Läderjacka
3. Skinnjacka
4. Jeansjacka
5. Mockajacka
6. Fårskinnsjacka
7. Päls
8. Poncho
9. Cape
10. Ullkappa
11. Kamelhårskappa
12. Teddyjacka
13. Varsity-jacka
14. Collegejacka
15. Flygjacka
16. Pilotjacka
17. Militärjacka
18. Fältjacka
19. Kanadajacka
20. Vattrad jacka
21. Quiltad jacka
22. Dunväst
23. Väst
24. Snowboardjacka
25. Membranjacka
26. Hardshelljacka
27. Studentjacka
28. Munkjacka
29. Stickad jacka
30. Harringtonjacka
31. Skjortjacka
32. Safarijacka
33. Jaktjacka
34. Tweedjacka
35. Barbourjacka
36. Lodenkappa
37. Motorcykeljacka
38. Vinterkappa
39. Höstjacka
40. Vårjacka
41. Sommarjacka
42. Smokingjacka
43. Reefer
44. Lammskinnsjacka
45. Pufferväst

### K1202_02 – Nämn ett träningsplagg.
Granice: Kläder som man bär vid sport eller träning; inga skor, redskap eller bollar.
Osnovni popis: Träningsbyxor; T-tröja; Träningsshorts; Träningstights; Sportbh; Träningströja; Linne; Sweatshirt; Hoodie; Träningsoverall; Vindjacka; Fleecejacka; Kompressionstights; Kompressionsstrumpor
Novi:
1. Löparbyxor
2. Löpartights
3. Löparshorts
4. Löparlinne
5. Löpartröja
6. Funktionströja
7. Funktionsunderställ
8. Underställ
9. Långkalsonger
10. Termounderställ
11. Ullunderställ
12. Cykelbyxor
13. Cykeltröja
14. Cykelshorts
15. Cykelhandskar
16. Badshorts
17. Simdräkt
18. Baddräkt
19. Badbyxor
20. Bikini
21. Våtdräkt
22. Gymbyxor
23. Gymshorts
24. Gymlinne
25. Yogabyxor
26. Dansdräkt
27. Balettdräkt
28. Gymnastikdräkt
29. Gymnastikbody
30. Body
31. Mjukisbyxor
32. Mjukisoverall
33. Joggingjacka
34. Träningsjacka
35. Fotbollströja
36. Fotbollsshorts
37. Fotbollsstrumpor
38. Hockeytröja
39. Matchtröja
40. Svettband
41. Pannband
42. Armvärmare
43. Benvärmare
44. Löparhandskar
45. Löparjacka
46. Skidtights
47. Skidoverall
48. Skidbyxor
49. Skidhandskar
50. Skidunderställ
51. Konståkningsklänning
52. Ridbyxor
53. Boxningsshorts
54. Judodräkt
55. Karatedräkt
56. Taekwondodräkt
57. Tennisklänning
58. Tenniskjol
59. Tennisshorts
60. Tenniströja
61. Golfbyxor
62. Golfskjorta
63. Handbollströja
64. Basketlinne
65. Basketshorts
66. Rashguard
67. Surfdräkt
68. Klätterbyxor
69. Vandringsbyxor
70. Vandringsshorts
71. Trekkingbyxor
72. Skalbyxor
73. Regnställ
74. Fleecebyxor
75. Fleecetröja
76. Sporttopp
77. Sportlinne
78. Träningstopp
79. Croptop
80. Kompressionsshorts
81. Kompressionströja
82. Kompressionsarmar
83. Kompressionsvader
84. Funktionsunderkläder
85. Funktionsstrumpor
86. Funktionsshorts
87. Funktionslinne
88. Funktionsbyxor
89. Sportjacka
90. Sportunderkläder
91. Idrottsbh
92. Idrottsbyxor
93. Träningsväst

### K1203_01 – Nämn ett skomärke som är känt i flera länder i Norden eller Baltikum.
Granice: Varumärke eller tillverkare av skor. Inte butikskedjor, inte skotyper eller modellnamn och inte allmänna ord för skor.
Osnovni popis: Ecco; Nike; Adidas; Puma; Geox; Clarks; Dr. Martens; Converse; Birkenstock; Crocs; Timberland; Salomon; Bata; Tretorn; Vagabond; Kavat; Gabor; Rieker; Hummel; Nokian; Sanita; Viking; Aku; Sorel; Superga
Novi:
1. Skechers
2. New Balance
3. Asics
4. Brooks
5. Saucony
6. Mizuno
7. Reebok
8. Fila
9. Vans
10. Lacoste
11. Ralph Lauren
12. Tommy Hilfiger
13. Hugo Boss
14. Gant
15. Tamaris
16. Ara
17. Josef Seibel
18. Lloyd
19. Hush Puppies
20. Camper
21. Ugg
22. Hunter
23. Helly Hansen
24. Bergans
25. Fjällräven
26. Lowa
27. Meindl
28. Hanwag
29. Scarpa
30. La Sportiva
31. Merrell
32. Keen
33. Teva
34. Havaianas
35. Scholl
36. Caterpillar
37. Red Wing
38. Blundstone
39. Billi Bi
40. Marco Tozzi
41. Ilse Jacobsen
42. Bianco
43. Lundhags
44. Alpina
45. Jalas
46. Arbesko
47. Sievin Jalkine
48. Karhu
49. Pomar
50. Aldo
51. Michael Kors
52. Palladium
53. Hoka
54. On Running
55. Under Armour

### K1301_01 – Nämn en spionfilm eller spionserie som är känd i Norden eller Baltikum.
Granice: Räknas: titel på en spionfilm eller spionserie om agenter eller underrättelsetjänst. Räknas inte: enbart figurnamn som James Bond eller Jason Bourne, och inte andra typer av kriminalfilmer eller deckare.
Osnovni popis: Skyfall; Goldfinger; Casino Royale; Dr. No; Spectre; Mission: Impossible; Kingsman; The Bourne Identity; Homeland; Spooks; Killing Eve; The Americans; Tinker Tailor Soldier Spy; The Night Manager; Alias; Salt; Slow Horses; Johnny English; Austin Powers
Novi:
1. Mission: Impossible - Fallout
2. No Time to Die
3. Die Another Day
4. Tomorrow Never Dies
5. The World Is Not Enough
6. GoldenEye
7. From Russia with Love
8. Thunderball
9. Live and Let Die
10. The Spy Who Loved Me
11. Moonraker
12. Octopussy
13. A View to a Kill
14. The Living Daylights
15. Licence to Kill
16. Quantum of Solace
17. You Only Live Twice
18. Diamonds Are Forever
19. On Her Majesty's Secret Service
20. For Your Eyes Only
21. The Man with the Golden Gun
22. The Bourne Supremacy
23. The Bourne Ultimatum
24. The Bourne Legacy
25. Atomic Blonde
26. Red Sparrow
27. Spy
28. Spy Game
29. The Spy Who Dumped Me
30. Bridge of Spies
31. Argo
32. The Spy Who Came in from the Cold
33. Smiley's People
34. Our Kind of Traitor
35. A Most Wanted Man
36. Burn After Reading
37. True Lies
38. Mr. & Mrs. Smith
39. The King's Man
40. Spy Kids
41. Agent Cody Banks
42. Get Smart
43. Johnny English Reborn
44. Johnny English Strikes Again
45. Mission: Impossible - Rogue Nation
46. Mission: Impossible - Ghost Protocol
47. Mission: Impossible - Dead Reckoning
48. The Man from U.N.C.L.E.
49. Austin Powers: The Spy Who Shagged Me
50. Austin Powers in Goldmember
51. Archer
52. Strike Back
53. Le Bureau des Légendes
54. Berlin Station
55. Deutschland 83
56. Deutschland 86
57. Deutschland 89
58. Allied
59. Operation Mincemeat
60. Anna
61. Nikita
62. La Femme Nikita
63. Chuck
64. Covert Affairs
65. Burn Notice
66. Hamilton
67. Hamilton: I nationens intresse
68. Agent Hamilton
69. Täcknamn Coq Rouge
70. Coq Rouge

### K1302_01 – Nämn ett magiskt väsen från sagor, folksagor eller folktro i Norden eller Baltikum (t.ex. häxor, dvärgar, jättar, älvor, troll, varulvar).
Granice: Räknas: väsen från sagor, legender och folktro i regionen. Räknas inte: figurer från moderna barnböcker, serier eller filmer, gudar och vanliga människor.
Osnovni popis: troll; tomte; dvärg; alv; häxa; varulv; jätte; näcken; sjöjungfru; huldra; skogsrå; vätte; vittra; lindorm; huldufólk; mara; hiisi; haltija; lauma; kaukas; kratt
Novi:
1. älva (älvor)
2. underjordiska
3. bergatroll (bergtroll)
4. skogstroll
5. trollkarl
6. sjörå (havsrå)
7. strömkarl
8. bäckahäst
9. fossegrim
10. vålnad (gast)
11. spöke
12. gengångare
13. draug (draugr)
14. irrbloss (lyktgubbe)
15. nattmara
16. sjöorm (sjöodjur)
17. kraken
18. vilda jakten (åsgårdsreia)
19. nornor
20. valkyria (valkyrior)
21. tomtegubbe
22. gårdsrå
23. nøkk (nix)
24. nixe
25. tusse
26. hulder
27. rese
28. frostjätte (rimturs)
29. eldjätte
30. svartalf (svartalver)
31. ljusalf (ljusalver)
32. skogsjungfru
33. grýla (gryla)
34. jólakötturinn (julkatten)
35. jólasveinar (julgubbar)
36. skrímsli
37. nykur
38. selkie (sälkvinna)
39. landvættir
40. tilberi
41. móri
42. útburður
43. peikko
44. maahinen
45. metsänhaltija (metsänpeitto)
46. tapio
47. näkki
48. vetehinen
49. keiju
50. noita
51. menninkäinen
52. louhi
53. stállu (stállo)
54. gufihtar
55. ulda (ulddat)
56. ellefolk
57. elverfolk
58. hulderfolk
59. vette
60. vetter
61. bjergtrolde
62. trold
63. bjergtrold
64. ellepige
65. elverpige
66. nøkke
67. havmand
68. mosekonen
69. lygtemand
70. hrímþurs
71. draugur

### K1304_01 – Nämn en skräckfilmsfigur eller skräckfilmsmonster – ett monster eller en skurk som huvudsakligen förekommer i skräckfilmer.
Granice: Endast varelser och skurkar från skräckfilmer (också monster från skräckkomedier). Inte skurkar från thrillers, deckare eller actionfilmer, inte rena filmtitlar och inte bara skådespelare.
Osnovni popis: Dracula; Frankensteins monster; Freddy Krueger; Mumien; Varulven; Jason Voorhees; Michael Myers; Chucky; Pennywise; Gremlins; Leatherface; Samara; Ghostface; Annabelle; Xenomorph; Nosferatu; Pinhead; Candyman; Pazuzu; Jigsaw
Novi:
1. Norman Bates
2. Damien
3. Carrie
4. Regan
5. Kayako
6. The Thing
7. Slender Man
8. Babadook
9. Valak
10. The Nun
11. Cenobiterna
12. The Tall Man
13. Wendigo
14. Black Phillip
15. The Creeper
16. Victor Crowley
17. Art the Clown
18. Bughuul

### K1304_02 – Nämn en filmserie med minst tre filmer – filmer som hör ihop i samma värld eller med samma figurer.
Granice: Endast filmserier med minst tre delar. Inte enskilda filmer, inte uppföljare med bara två delar och inte TV-serier.
Osnovni popis: Star Wars; Harry Potter; Sagan om ringen; James Bond; Jurassic Park; Indiana Jones; Tillbaka till framtiden; Mission: Impossible; Fast & Furious; Piratarna i Karibien; Terminator; Matrix; Toy Story; Shrek; Rocky; Avengers; Olsen-banden; Pippi Långstrump; Hungerspelen; Mad Max; Rambo; Die Hard; Alien; Predator; Scream; Halloween; Istiden
Novi:
1. Bourne
2. Lethal Weapon
3. Beverly Hills Cop
4. Police Academy
5. Ensam hemma
6. Kung Fu Panda
7. Despicable Me
8. Jag - Enfaldig Usling
9. Cars
10. Spider-Man
11. Batman
12. Superman
13. X-Men
14. Iron Man
15. Thor
16. Captain America
17. Guardians of the Galaxy
18. Ant-Man
19. Doctor Strange
20. Deadpool
21. Twilight
22. Divergent
23. Maze Runner
24. Transformers
25. Resident Evil
26. Underworld
27. Saw
28. Final Destination
29. Paranormal Activity
30. The Conjuring
31. Insidious
32. Purge
33. Nightmare on Elm Street
34. Friday the 13th
35. Hellraiser
36. Evil Dead
37. Texas Chainsaw Massacre
38. Child's Play
39. The Mummy
40. Bad Boys
41. Men in Black
42. Austin Powers
43. Naked Gun
44. Scary Movie
45. American Pie
46. Hangover
47. Johnny English
48. Rosa pantern
49. Ghostbusters
50. The Expendables
51. Taken
52. John Wick
53. Creed
54. Karate Kid
55. Jackass
56. Rush Hour
57. Planet of the Apes
58. Star Trek
59. Bridget Jones
60. Pitch Perfect
61. Step Up
62. High School Musical
63. Fifty Shades
64. Jönssonligan
65. Johan Falk
66. Beck
67. Sällskapsresan
68. Hassel
69. Pusher
70. Cold Prey
71. Pettson & Findus
72. Emil i Lönneberga
73. Alfons Åberg
74. Millennium

### K1306_01 – Nämn en internationell tv-serie från de senaste ca 15 åren som streamas på plattformar som Netflix, Disney+ eller HBO Max.
Granice: Serier från utlandet (inte nordiska eller baltiska produktioner) med premiär ungefär sedan 2010, som finns på streamingtjänster. Filmer, äldre serier och nordiska eller baltiska produktioner räknas inte.
Osnovni popis: Stranger Things; Squid Game; The Crown; Money Heist; Peaky Blinders; The Witcher; Bridgerton; Wednesday; The Last of Us; Black Mirror; Emily in Paris; Dark; Ted Lasso; The Bear; Succession; Euphoria; Lupin; Sex Education; The Mandalorian; House of the Dragon; Narcos; Shogun; Severance; Brooklyn Nine-Nine; The Umbrella Academy
Novi:
1. Game of Thrones
2. Better Call Saul
3. The Walking Dead
4. Vikings
5. The Boys
6. Arcane
7. Cobra Kai
8. Ozark
9. Mindhunter
10. Suits
11. Lucifer
12. You
13. Riverdale
14. 13 Reasons Why
15. The Handmaid's Tale
16. Westworld
17. Fargo
18. True Detective
19. Chernobyl
20. The Queen's Gambit
21. Mare of Easttown
22. Big Little Lies
23. Yellowjackets
24. The White Lotus
25. Only Murders in the Building
26. Loki
27. WandaVision
28. Andor
29. Obi-Wan Kenobi
30. The Book of Boba Fett
31. Moon Knight
32. Hawkeye
33. Ms. Marvel
34. Daredevil
35. Jessica Jones
36. Luke Cage
37. The Punisher
38. Agents of S.H.I.E.L.D.
39. Arrow
40. The Flash
41. Supergirl
42. Legends of Tomorrow
43. Gotham
44. Sherlock
45. Downton Abbey
46. Line of Duty
47. Luther
48. Fleabag
49. Derry Girls
50. The Great
51. Orange Is the New Black
52. House of Cards
53. Narcos: Mexico
54. Elite
55. Call My Agent
56. Outlander
57. Vikings: Valhalla
58. The Last Kingdom
59. Reacher
60. Jack Ryan
61. Tom Clancy's Jack Ryan
62. The Night Agent
63. Bodyguard
64. New Girl
65. Parks and Recreation
66. Community
67. Schitt's Creek
68. The Good Place
69. Atlanta
70. Love, Death & Robots
71. Rick and Morty
72. BoJack Horseman
73. Bob's Burgers
74. Castlevania
75. Cyberpunk: Edgerunners
76. Avatar: The Last Airbender
77. One Piece
78. Death Note
79. Alice in Borderland
80. All of Us Are Dead
81. Kingdom
82. Crash Landing on You
83. Hellbound
84. Sweet Home
85. The Glory
86. Extraordinary Attorney Woo
87. Vincenzo
88. Heartstopper
89. Queen Charlotte
90. Virgin River
91. Sweet Magnolias
92. Ginny & Georgia
93. Never Have I Ever
94. Outer Banks
95. The Summer I Turned Pretty
96. Pretty Little Liars
97. Tiger King
98. Making a Murderer
99. Our Planet
100. Chef's Table
101. Selling Sunset
102. Love Is Blind
103. Too Hot to Handle
104. The Circle
105. Squid Game: The Challenge
106. Love Island
107. Fallout
108. Foundation
109. For All Mankind
110. The Expanse
111. Altered Carbon
112. Sweet Tooth
113. Locke & Key
114. The Haunting of Hill House
115. The Haunting of Bly Manor
116. Midnight Mass
117. Dahmer
118. Monster: The Jeffrey Dahmer Story
119. The Sandman
120. Good Omens
121. His Dark Materials
122. Shadow and Bone
123. The Wheel of Time
124. The Rings of Power
125. Lord of the Rings: The Rings of Power
126. Yellowstone
127. 1883
128. 1923
129. Tulsa King
130. Landman
131. Mayor of Kingstown
132. Billions
133. Industry
134. Kleo
135. Silo
136. Shrinking
137. Beef
138. Hijack
139. The Gentlemen
140. Baby Reindeer
141. Adolescence
142. Ripley
143. Bad Sisters
144. Pachinko

### K1401_01 – Nämn en kvinnlig soloartist från Norden eller Baltikum.
Granice: Räknas: kvinnor som framträder som soloartister (inte i band eller duo), från vilket land som helst i regionen och på vilket språk som helst.
Osnovni popis: Björk; Robyn; Lykke Li; Loreen; Zara Larsson; Tove Lo; Sigrid; Aurora; Sissel Kyrkjebø; Carola; Veronica Maggio; Agnes Obel; Susanne Sundfør; Oh Land; Mø; Medina; Anne Linnet; Sanna Nielsen; Tove Styrke; Samanta Tīna; Kerli; Chisu; Eivør; Gitte Hænning; Emilíana Torrini; Kari Bremnes; Hanne Boel; Lisa Ekdahl; Hera Björk; Anna Abreu; Erika Vikman; Miriam Bryant
Novi:
1. Alma
2. Anna Ternheim
3. Ane Brun
4. Lena Philipsson
5. Emilia
6. Maria Mena
7. Marit Larsen
8. Wenche Myhre
9. Jenny Hval
10. Mari Boine
11. Maria Arredondo
12. Dagny
13. Astrid S
14. Julie Bergan
15. Ina Wroldsen
16. Ida Maria
17. Lene Marlin
18. Anneli Drecker
19. Anja Garbarek
20. Susanna
21. Rebekka Karijord
22. Ingrid Helene Håvik
23. Ingrid Olava
24. Marie Fredriksson
25. Lisa Nilsson
26. Eva Dahlgren
27. Agnetha Fältskog
28. Anni-Frid Lyngstad
29. Titiyo
30. Dilba
31. Petra Marklund
32. September
33. Linda Bengtzing
34. Molly Sandén
35. Agnes
36. Pernilla Wahlgren
37. Linda Pira
38. Sabina Ddumba
39. Mimi Werner
40. Lisa Miskovsky
41. Idde Schultz
42. Sofia Karlsson
43. Marit Bergman
44. Annika Norlin
45. Anna von Hausswolff
46. Jenny Wilson
47. Neneh Cherry
48. Jill Johnson
49. Lill-Babs
50. Siw Malmkvist
51. Monica Zetterlund
52. Kajsa Grytt
53. Hanne Hukkelberg
54. Trine Rein
55. Anita Lindblom
56. Josefin Nilsson
57. Paula Koivuniemi
58. Katri Helena
59. Marion Rung
60. Arja Saijonmaa
61. Kaija Koo
62. Vicky Rosti
63. Anna Eriksson
64. Jenni Vartiainen
65. Paula Vesala
66. Anna Puu
67. Laura Voutilainen
68. Sanni
69. Saara Aalto
70. Krista Siegfrids
71. Ellinoora
72. Anna Järvinen
73. Jonna Tervomaa
74. Johanna Kurkela
75. Tarja Turunen
76. Marjo Leinonen
77. Maarit Hurmerinta
78. Birgit Õigemeel
79. Laura Põldvere
80. Maarja-Liis Ilus
81. Tanja
82. Lenna Kuurmaa
83. Liis Lemsalu
84. Elina Nechayeva
85. Elina Born
86. Triinu Kivilaan
87. Grete Paia
88. Sandra Nurmsalu
89. Liisi Koikson
90. Kadri Voorand
91. Maarja Nuut
92. Ines
93. Aija Andrejeva
94. Laima Vaikule
95. Marie N
96. Marija Naumova
97. Aminata
98. Aminata Savadogo
99. Jurga
100. Jurga Šeduikytė
101. Monika Liu
102. Ieva Zasimauskaitė
103. Kristiina Ilves
104. Karin Park
105. Lis Sørensen
106. Anne Dorte Michelsen
107. Sanne Salomonsen
108. Tina Dickow
109. Tina Dico
110. Aura Dione
111. Fallulah
112. Myrkur
113. Julie Berthelsen
114. Ida Corr
115. Natasja
116. Trine Dyrholm
117. Ulla Pia
118. Birthe Kjær

### K1402_01 – Nämn en världskänd instrumentalist från Norden eller de baltiska länderna.
Granice: Räknas: musiker som spelar ett instrument (klassisk, jazz, rock eller pop), född eller verksam i ett av de nio länderna och känd utanför hemlandet. Räknas inte: sångare, dirigenter, enbart kompositörer och DJ:ar.
Osnovni popis: Benny Andersson; Lars Ulrich; Victor Borge; Jan Garbarek; Esbjörn Svensson; Ole Bull; Niels-Henning Ørsted Pedersen; Svend Asmussen; Gidon Kremer; Truls Mørk; Nikolaj Znaider; Terje Rypdal; Nils Petter Molvær; Ulf Wakenius; Víkingur Ólafsson; Ólafur Arnalds; Pekka Kuusisto; Eivind Aarset; Lars Danielsson
Novi:
1. Michala Petri
2. Ole Edvard Antonsen
3. Tine Thing Helseth
4. Mari Silje Samuelsen
5. Arve Tellefsen
6. Leif Ove Andsnes
7. Christian Lindberg
8. Håkan Hardenberger
9. Martin Fröst
10. Jan Lundgren
11. Bobo Stenson
12. Lars Jansson
13. Jacob Karlzon
14. Anders Jormin
15. Nils Landgren
16. Magnus Lindgren
17. Jonas Knutsson
18. Svante Henryson
19. Lars Gullin
20. Bengt Hallberg
21. Olli Mustonen
22. Kari Kriikku
23. Jukka Perko
24. Iro Haarla
25. Frans Helmerson
26. Torleif Thedéen
27. Håvard Gimse
28. Pål Nilssen-Love
29. Mats Eilertsen
30. Arild Andersen
31. Terje Isungset
32. Bugge Wesseltoft
33. Mathias Eick
34. Tord Gustavsen
35. Jon Balke
36. Trygve Seim
37. Ketil Bjørnstad
38. Lauri Porra
39. Maria Kalaniemi
40. Kimmo Pohjonen
41. Sami Yli-Sirniö
42. Jonas Hellborg
43. Roine Stolt
44. Niels Lan Doky
45. Palle Mikkelborg
46. Jens Winther
47. Thomas Clausen
48. Jacob Fischer
49. Marilyn Mazur
50. Alex Riel
51. Johan Halvorsen
52. Lennart Åberg
53. Jan Johansson
54. Rune Gustafsson
55. Bernt Rosengren
56. Arne Domnérus
57. Putte Wickman
58. Lars Erstrand

### K1403_01 – Nämn en dansstil som är känd i Norden eller Baltikum.
Granice: Gäller dansstilar (sällskapsdans, folkdans, klubb- eller scendans) som dansas i flera länder i regionen; inga musikgenrer och inga enskilda koreografier.
Osnovni popis: Vals; Tango; Foxtrott; Polka; Rumba; Cha-cha-cha; Samba; Salsa; Schottis; Hambo; Polska; Gammeldans; Jive; Hiphop-dans; Breakdance; Masurka; Kadrilj; Suktinis; Reinlender
Novi:
1. Quickstep
2. Slowfox
3. Engelsk vals
4. Pasodoble
5. Bachata
6. Merengue
7. Mambo
8. Lindy hop
9. Boogie woogie
10. Swing
11. Charleston
12. Rock'n'roll
13. Twist
14. Zumba
15. Line dance
16. Linedance
17. Country dans
18. Flamenco
19. Bollywood
20. Magdans
21. Orientalisk dans
22. Balett
23. Jazzdans
24. Modern dans
25. Samtida dans
26. Streetdance
27. Stepp
28. Steppdans
29. Folkdans
30. Bygdedans
31. Bugg
32. Buggdans
33. Svensk bugg
34. Lindyhop
35. Polskadans
36. Snoa
37. Slängpolska
38. Engelska
39. Halling
40. Springar
41. Gangar
42. Telespringar
43. Hamborgar
44. Vingåkersdansen
45. Ræl
46. Sønderhoning
47. Polkka
48. Humppa
49. Jenkka
50. Letkajenkka
51. Letkis
52. Tango argentino
53. Suomalainen tango
54. Valssi
55. Sottiisi
56. Katrilli
57. Masurkka
58. Kaera Jaan
59. Labajalg
60. Kadrilis
61. Ballroom
62. Latindans
63. Latinamerikansk dans
64. Standarddans
65. Sällskapsdans
66. Salsa Casino
67. Kizomba
68. Zouk
69. Reggaeton
70. Dancehall
71. Afrodans
72. Locking
73. Popping
74. House dance
75. Shuffle
76. Jumpstyle
77. Macarena
78. Lambada
79. Limbo
80. Conga
81. Can-can
82. Cancan
83. Hora
84. Sirtaki
85. Polonäs
86. Ringdans
87. Små grodorna

### K1405_01 – Nämn en operasångare från Norden eller Baltikum.
Granice: Sångare som har gjort en större karriär på operascener, från valfri tid. Inte pop-, musikal- eller körsångare.
Osnovni popis: Jussi Björling; Birgit Nilsson; Jenny Lind; Kirsten Flagstad; Karita Mattila; Elīna Garanča; Anne Sofie von Otter; Lauritz Melchior; Christina Nilsson; Elisabeth Söderström; Nicolai Gedda; Martti Talvela; Violeta Urmana; Kristján Jóhannsson; Garðar Thór Cortes; Kim Borg; Virgilijus Noreika; Georg Ots; Monica Groop; Jorma Hynninen; Inga Nielsen; Ain Anger; Aulikki Rautawaara; Aage Haugland
Novi:
1. Soile Isokoski
2. Gösta Winbergh
3. Peter Mattei
4. Håkan Hagegård
5. Malena Ernman
6. Katarina Dalayman
7. Nina Stemme
8. Miah Persson
9. Camilla Tilling
10. Ingvar Wixell
11. Set Svanholm
12. Joel Berglund
13. Kerstin Thorborg
14. Margareta Hallin
15. Lena Nordin
16. Carl Johan Falkman
17. Gertrud Pålson-Wettergren
18. Bo Skovhus
19. Ivar Andresen
20. Aino Ackté
21. Matti Salminen
22. Helena Juntunen
23. Anu Komsi
24. Camilla Nylund
25. Anita Välkki
26. Kristīne Opolais
27. Inese Galante
28. Marina Rebeka
29. Tom Krause
30. Lilli Paasikivi
31. Topi Lehtipuu
32. Tommi Hakala
33. Tuomas Katajala
34. Johanna Rusanen
35. Virpi Räisänen
36. Aleksandrs Antoņenko
37. Edgaras Montvidas
38. Kostas Smoriginas
39. Egils Siliņš
40. Solveig Kringlebotn
41. Terje Stensvold
42. Johannes Weisser
43. Tina Kiberg
44. Ketil Hugaas
45. Marita Solberg
46. Aase Nordmo Løvberg
47. Ingrid Bjoner
48. Siv Wennberg
49. Randi Stene
50. Aksel Schiøtz
51. Henriette Bonde-Hansen
52. Gintaras Januševičius
53. Taru Valjakka
54. Jorma Silvasti
55. Mari Eriksmoen
56. Heli Veskus
57. Pille Lill
58. Mati Palm
59. Olle Persson
60. Hillevi Martinpelto
61. Susanne Resmark

### K1406_01 – Nämn en musiker som dog i 20- eller 30-årsåldern och som är känd i hela Norden och Baltikum.
Granice: Personen ska ha dött mellan 20 och 39 års ålder. Artisten ska vara allmänt känd i regionen, inte bara i ett land. Dödsorsak och år spelar ingen roll.
Osnovni popis: Kurt Cobain; Jimi Hendrix; Jim Morrison; Janis Joplin; Amy Winehouse; Bob Marley; Tupac Shakur; Sid Vicious; Avicii; Ian Curtis; Notorious B.I.G.; Layne Staley; Brian Jones; Jeff Buckley; Karen Carpenter; Otis Redding; Mac Miller; Nick Drake; Gram Parsons
Novi:
1. Michael Hutchence
2. Randy Rhoads
3. Cliff Burton
4. Marc Bolan
5. Sam Cooke
6. Buddy Holly
7. Eddie Cochran
8. Patsy Cline
9. Jim Croce
10. Duane Allman
11. Tim Buckley
12. Shannon Hoon
13. Aaliyah
14. Selena
15. Lisa Left Eye Lopes
16. Eazy-E
17. Pop Smoke
18. XXXTentacion
19. Juice WRLD
20. Lil Peep
21. Robert Johnson
22. Bradley Nowell
23. Bon Scott (AC/DC Bon Scott)
24. Dimebag Darrell (Dimebag)

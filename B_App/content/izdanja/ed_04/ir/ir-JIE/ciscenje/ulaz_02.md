# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga JIE

Igra: Interrail liga JIE – igrači iz regije (RO, MD, BG, GR, AL); odgovori na rumunjskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na rumunjskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K1002_01 – Numește un model de mașină mică de oraș.
Granice: Modele compacte pentru oraș (segmentele A și B), un singur răspuns per model; nu mărci, nu modele mari, SUV-uri sau monovolume.
Osnovni popis: Dacia Sandero; Renault Clio; Fiat 500; Fiat Panda; VW Polo; Opel Corsa; Ford Fiesta; Renault Twingo; Skoda Fabia; Seat Ibiza; Suzuki Swift; Hyundai i10; Kia Picanto; Toyota Aygo; Peugeot 206; Ford Ka; Daewoo Matiz; Dacia Spring; Smart Fortwo; Zastava 101
Novi:
1. Fiat Punto
2. Fiat Cinquecento
3. Fiat Seicento
4. Fiat Uno
5. Fiat 126
6. Lancia Ypsilon
7. Citroën C1
8. Citroën C3
9. Citroën AX
10. Citroën Saxo
11. Peugeot 107
12. Peugeot 108
13. Peugeot 205
14. Peugeot 207
15. Peugeot 208
16. Peugeot 106
17. Renault 5
18. Opel Agila
19. Opel Adam
20. Opel Kadett
21. Opel Karl
22. Volkswagen Lupo
23. Volkswagen Up
24. Volkswagen Fox
25. Kia Rio
26. Hyundai i20
27. Hyundai Getz
28. Hyundai Atos
29. Toyota Yaris
30. Toyota Starlet
31. Honda Jazz
32. Nissan Micra
33. Mazda 2
34. Mitsubishi Colt
35. Mitsubishi Space Star
36. Suzuki Alto
37. Suzuki Wagon R
38. Suzuki Ignis
39. Suzuki Splash
40. Chevrolet Spark
41. Chevrolet Aveo
42. Daewoo Tico
43. Daewoo Lanos
44. Skoda Citigo
45. Skoda Felicia
46. Skoda Favorit
47. Seat Arosa
48. Seat Mii
49. Seat Marbella
50. Mini Cooper
51. Smart Forfour
52. Trabant
53. Yugo 45
54. Yugo 55
55. Yugo Koral
56. Zastava 750
57. Zastava Skala
58. Oltcit Club
59. Lada Samara
60. Renault Zoe
61. Citroën 2CV
62. Renault 4
63. Seat 600
64. Fiat 600

### K1002_02 – Numește o marcă de automobile vândută în Europa de Sud-Est.
Granice: Producători de automobile, actuali sau dispăruți, vânduți în regiune; nu modele individuale și nu piese.
Osnovni popis: Dacia; Renault; Skoda; Volkswagen; Opel; Ford; Fiat; Toyota; Hyundai; Kia; Suzuki; Peugeot; Citroën; Seat; Mercedes-Benz; BMW; Audi; Volvo; Lada; Zastava; Daewoo
Novi:
1. Mazda
2. Honda
3. Nissan
4. Mitsubishi
5. Subaru
6. Lexus
7. Chevrolet
8. Chrysler
9. Jeep
10. Dodge
11. Cadillac
12. Tesla
13. Alfa Romeo
14. Lancia
15. Maserati
16. Ferrari
17. Lamborghini
18. Porsche
19. Mini
20. Jaguar
21. Land Rover
22. Rover
23. Saab
24. Smart
25. MG
26. Tatra
27. Trabant
28. Wartburg
29. Moskvici
30. Oltcit
31. ARO
32. Yugo
33. Cupra
34. DS
35. Infiniti
36. SsangYong
37. Chery
38. BYD
39. Maybach
40. Bentley
41. Rolls-Royce
42. Aston Martin
43. Lotus
44. Hummer
45. Pontiac
46. Plymouth
47. Austin
48. GAZ
49. UAZ
50. Volga
51. ZAZ

### K1003_01 – Numește o marcă de carburant sau ulei de motor vândută la benzinării
Granice: Mărci de benzină, motorină sau ulei de motor, vândute în benzinării sau magazine auto din regiune; nu mărci de mașini
Osnovni popis: Petrom; OMV; Lukoil; Rompetrol; Shell; BP; Mobil; Castrol; TotalEnergies; Eko; Avia; Motul; Liqui Moly; Fuchs; Valvoline
Novi:
1. MOL
2. Gazprom
3. Gazprom Neft
4. Socar
5. Peco
6. Jet
7. Agip
8. Eni
9. Esso
10. Texaco
11. Elf
12. Repsol
13. Elin
14. Avin
15. Cyclon
16. Q8
17. Orlen
18. Lotos
19. Petronas
20. Ravenol
21. Mannol
22. Wolf
23. Bardahl
24. Havoline
25. Pennzoil
26. Selenia
27. Elaion
28. Motorex
29. Meguin
30. Yacco
31. Neste
32. Aral
33. Gulf
34. Total Quartz

### K1003_02 – Numește o piesă a motorului pe care șoferii din regiune o cunosc după nume
Granice: Piese din interiorul motorului sau montate direct pe el; nu piese de caroserie, nu accesorii și nu piese de la transmisie sau frânare
Osnovni popis: Piston; Bujie; Curea de distribuție; Turbo; Injector; Alternator; Demaror; Chiulasă; Bielă; Supapă; Filtru de ulei; Pompă de apă; Carburator; Bloc motor; Arbore cotit; Termostat; Carter; Volant; Sonda lambda; Clapetă de accelerație; Ax cu came; Lanț de distribuție; Garnitură de chiulasă; Colector de admisie; Pompă de injecție
Novi:
1. Segmenți de piston
2. Cămașă de cilindru
3. Cilindru
4. Capac de supape
5. Culbutor
6. Tachet hidraulic
7. Rolă de întindere
8. Kit de distribuție
9. Curea de accesorii
10. Pompă de ulei
11. Filtru de aer
12. Filtru de combustibil
13. Pompă de combustibil
14. Rampă de injecție
15. Debitmetru
16. Supapă EGR
17. Filtru de particule (FAP)
18. Catalizator
19. Intercooler
20. Radiator
21. Ventilator de răcire
22. Bobină de aprindere
23. Delcou
24. Cablu de bujie
25. Vas de expansiune
26. Galerie de evacuare
27. Colector de evacuare
28. Volant bimasă
29. Fulie
30. Rulment
31. Pompă de înaltă presiune
32. Capac de distribuție

### K1004_01 – Numește ceva ce găsești de obicei în portbagajul unei mașini.
Granice: Obiecte pe care oamenii le țin de obicei în portbagaj; nu piese auto, nu unelte și nu echipament pentru pană.
Osnovni popis: Pungi de cumpărături; Umbrelă; Pătură; Sticle cu apă; Cărucior pentru copii; Jucării; Geantă de sport; Rucsac; Prosop; Haine de schimb; Lopată pentru zăpadă; Sac de dormit; Cort; Scaun pliant; Saltea gonflabilă; Șervețele umede; Pungă de gunoi; Cutie frigorifică portabilă; Bax cu bere
Novi:
1. Geantă frigorifică
2. Valiză
3. Bagaje
4. Bidon de apă
5. Canistră
6. Pernă
7. Minge
8. Bicicletă
9. Trotinetă
10. Masă pliantă
11. Umbrelă de soare
12. Grătar portabil
13. Cărbuni
14. Lemne de foc
15. Lanțuri antiderapante
16. Perie de zăpadă
17. Încălțăminte de schimb
18. Cizme de cauciuc
19. Pelerină de ploaie
20. Termos
21. Cutie de picnic
22. Borcane cu murături
23. Borcane cu dulceață
24. Damigeană
25. Cumpărături
26. Legume
27. Fructe
28. Pepene
29. Colete
30. Detergent
31. Hârtie igienică
32. Papuci

### K1004_02 – Numește o unealtă pe care o găsești de obicei într-un garaj sau atelier acasă.
Granice: Unelte de mână sau electrice pentru reparații și bricolaj; nu piese auto și nu consumabile.
Osnovni popis: Ciocan; Șurubelniță; Cleşte; Fierăstrău; Bormașină; Polizor; Cheie fixă; Cheie reglabilă; Menghină; Pilă; Nivelă; Ruletă; Daltă; Șmirghel; Letcon; Rindea; Șubler; Mașină de șlefuit; Compresor; Ferăstrău circular; Cleşte de tăiat; Foarfecă de tablă
Novi:
1. Patent
2. Set de chei tubulare
3. Cheie dinamometrică
4. Cheie imbus
5. Cheie cu clichet
6. Șurubelniță electrică
7. Rotopercutor
8. Ferăstrău pendular
9. Ferăstrău electric
10. Ferăstrău cu bandă
11. Ciocan de cauciuc
12. Baros
13. Topor
14. Pistol cu aer cald
15. Pistol de silicon
16. Aparat de sudură
17. Burghiu
18. Freză
19. Raboteză
20. Echer
21. Metru
22. Nivelă cu laser
23. Fir cu plumb
24. Cutter
25. Spaclu
26. Trusă de scule
27. Cric hidraulic
28. Multimetru
29. Pistol de gresat
30. Pompă de aer
31. Foarfecă
32. Banc de lucru
33. Masă de lucru
34. Scară

### K1005_01 – Numește un aparat electric pe care îl conectezi la priza din casă
Granice: Aparate și dispozitive care funcționează cu curent de la priza din locuință; nu prizele, cablurile, prelungitoarele sau aparatele care merg doar pe baterii.
Osnovni popis: frigider; mașină de spălat; televizor; aspirator; cuptor cu microunde; lampă; computer; laptop; fier de călcat; fierbător electric; cafetieră; uscător de păr; mixer; prăjitor de pâine; mașină de spălat vase; aer condiționat; ventilator; boiler; aragaz; robot de bucătărie; radiator electric; router; pompă de acvariu; pătură electrică
Novi:
1. storcător electric
2. storcător de fructe
3. blender
4. blender de mână
5. tocător electric
6. mașină de tocat carne
7. mașină de pâine
8. grill electric
9. friteuză cu aer cald
10. friteuză
11. cuptor electric
12. plită cu inducție
13. hotă
14. cuptor cu aer cald
15. râșniță de cafea
16. aparat de vafe
17. sandwich maker
18. aparat de făcut popcorn
19. uscător de rufe
20. fier de călcat cu abur
21. generator de abur
22. aspirator robot
23. curățitor cu abur
24. umidificator
25. dezumidificator
26. purificator de aer
27. calorifer electric
28. aerotermă
29. ventilator de masă
30. ventilator de pardoseală
31. amplificator
32. aparat de ras
33. epilator
34. placă de păr
35. placă de îndreptat părul
36. ondulator
37. mașină de tuns
38. imprimantă
39. scanner
40. monitor
41. decodor
42. player DVD
43. consolă de jocuri
44. lustră
45. mașină de cusut
46. saltea electrică
47. perniță electrică

### K1005_02 – Numește un dispozitiv care se încarcă sau funcționează prin USB în gospodărie
Granice: Dispozitive care se încarcă sau funcționează prin cablu USB ori port USB; nu cablul, adaptorul sau încărcătorul în sine.
Osnovni popis: telefon mobil; tabletă; căști wireless; boxă portabilă; power bank; mouse; ceas inteligent; lanternă LED; cititor de cărți electronice; cameră foto digitală; tastatură; aparat de ras; periuță de dinți electrică; ventilator portabil
Novi:
1. căști cu fir
2. mouse wireless
3. hard disk extern
4. stick USB
5. webcam
6. lampă USB
7. aparat de ras electric
8. mașină de tuns barba
9. epilator
10. umidificator USB
11. aspirator portabil
12. blender portabil
13. brățară fitness
14. cameră de acțiune
15. monitor pentru bebeluși
16. joystick
17. controller de joc
18. consolă portabilă
19. radio portabil
20. player MP3
21. microfon
22. tabletă grafică

### K1006_02 – Numește un aparat electronic obișnuit dintr-o sufragerie tipică din Sud-Estul Europei.
Granice: Aparat electronic care se află de obicei într-o sufragerie. Nu contează bucătăria, dormitorul, mobila sau accesoriile (cabluri, baterii).
Osnovni popis: Televizor; Boxe; Sistem audio; Consolă de jocuri; Telecomandă; Laptop; Tabletă; Radio; Soundbar; Player DVD; Player Blu-ray; Set-top box; Router Wi-Fi; Proiector; Amplificator audio; Subwoofer; Pian electric; Ochelari de realitate virtuală
Novi:
1. Televizor smart
2. Home cinema
3. Sistem home cinema
4. Receptor
5. Combină muzicală
6. Casetofon
7. Pick-up
8. Picup
9. Gramofon
10. Aparat de radio
11. Radiocasetofon
12. Videorecorder
13. Recorder DVD
14. Boxă Bluetooth
15. Boxe Bluetooth
16. Aparat de aer condiționat
17. Aspirator robot
18. Purificator de aer
19. Umidificator
20. Telefon fix
21. Magnetofon
22. Karaoke
23. Aparat karaoke

### K1101_01 – Numește o boală obișnuită, cunoscută de aproape toți oamenii din regiune
Granice: Boli frecvente, cunoscute de toată lumea; nu boli rare, nu simptome (durere, febră, tuse) și nu medicamente
Osnovni popis: gripă; răceală; angină; pneumonie; bronșită; sinuzită; otită; diabet; hipertensiune; astm; migrenă; gastrită; ulcer; varicelă; pojar; rubeolă; oreion; hepatită; tuberculoză; anemie; artroză; reumatism; cancer; infarct; alergie; cistită; guta; piciorul de atlet
Novi:
1. scarlatină
2. tuse convulsivă
3. difterie
4. tetanos
5. poliomielită
6. hepatită A
7. hepatită B
8. hepatită C
9. COVID-19 (covid; coronavirus)
10. HIV (SIDA)
11. malarie
12. holeră
13. tifos
14. dizenterie
15. salmoneloză
16. gastroenterită
17. hemoroizi
18. apendicită
19. colită
20. pancreatită
21. litiază biliară (calculi biliari)
22. litiază renală (pietre la rinichi)
23. pielonefrită
24. insuficiență renală
25. prostatită
26. endometrioză
27. fibrom uterin
28. rinită
29. rinită alergică
30. conjunctivită
31. cataractă
32. glaucom
33. miopie
34. astigmatism
35. faringită
36. laringită
37. emfizem
38. BPOC
39. accident vascular cerebral (AVC)
40. epilepsie
41. boala Parkinson (Parkinson)
42. boala Alzheimer (Alzheimer)
43. scleroză multiplă
44. depresie
45. schizofrenie
46. autism
47. anorexie
48. bulimie
49. obezitate
50. osteoporoză
51. artrită
52. artrită reumatoidă
53. hernie de disc
54. scolioză
55. lupus
56. psoriazis
57. eczemă
58. acnee
59. herpes
60. zona zoster (zona)
61. scabie (râie)
62. mononucleoză
63. boala Lyme (borrelioză)
64. meningită
65. rabie (turbare)
66. leucemie
67. limfom
68. melanom
69. ateroscleroză
70. angină pectorală
71. aritmie
72. fibrilație atrială
73. insuficiență cardiacă
74. tromboză
75. tromboflebită
76. varice
77. hipotiroidism
78. hipertiroidism
79. gușă
80. Hashimoto
81. ciroză
82. steatoză hepatică
83. celiachie
84. intoleranță la lactoză
85. urticarie
86. hipercolesterolemie
87. hipotensiune

### K1101_02 – Numește un medicament sau o marcă de farmacie (tablete, cremă sau pulbere), vândut în mai multe țări din regiune
Granice: Doar mărci și nume de medicamente cunoscute în mai multe țări din regiune; nu substanțe generice (paracetamol, ibuprofen), nu farmacii și nu produse locale necunoscute în afara țării lor
Osnovni popis: Aspirină; Nurofen; Panadol; Voltaren; Strepsils; Otrivin; Vicks VapoRub; Bepanthen; Imodium; Theraflu; No-Spa; Smecta
Novi:
1. Aspenter
2. Efferalgan
3. Dafalgan
4. Nurofen Forte
5. Advil
6. Olfen
7. Voltaren Emulgel
8. Fastum Gel
9. Ketonal
10. Fervex
11. Coldrex
12. Gripex
13. Mezym
14. Festal
15. Espumisan
16. Linex
17. Enterol
18. Lacteol
19. Suprastin
20. Claritine
21. Zyrtec
22. Telfast
23. Fenistil
24. Nasivin
25. Aqua Maris
26. Septolete
27. Neo-Angin
28. Tantum Verde
29. Hexoral
30. Mucosolvan
31. ACC
32. Lazolvan
33. Rennie
34. Gaviscon
35. Maalox
36. Almagel
37. Omez
38. Controloc
39. Nolpaza
40. Duspatalin
41. Buscopan
42. Finalgon
43. Menovazin
44. Neurobion
45. Milgamma
46. Betadine
47. Panthenol
48. Zovirax
49. Canesten
50. Lamisil
51. Vermox
52. Essentiale Forte
53. Legalon
54. Cardiomagnyl
55. Valocordin
56. Corvalol
57. Validol
58. Persen
59. Novopassit
60. Cavinton
61. Rivanol
62. Rinostop
63. Tavegyl
64. Erius
65. Nasonex

### K1103_01 – Numește o operație chirurgicală pe care o cunosc oamenii din România, Republica Moldova, Bulgaria, Grecia sau Albania.
Granice: Doar intervenții chirurgicale (operații) care se fac cu bisturiul, laparoscopic sau cu transplant. Nu sunt incluse specialități, părți ale corpului, medicamente, boli sau tratamente fără operație.
Osnovni popis: Cezariană; Apendicectomie; Amigdalectomie; Colecistectomie; Hernioplastie; Pontaj aortocoronarian; Rinoplastie; Liposucție; Operație de cataractă; Transplant de rinichi; Histerectomie; Prostatectomie; Mastectomie; Artroplastie de șold; By-pass gastric; Vasectomie; Ligatură de trompe; Tiroidectomie; Hemoroidectomie; Operație de varice; Artroscopie de genunchi; Transplant de ficat; Blefaroplastie; Keratoplastie
Novi:
1. Colecistectomie laparoscopică
2. Operație de hernie
3. Hernie inghinală
4. Discectomie
5. Operație de menisc
6. Meniscectomie
7. Protezare de genunchi
8. Artroplastie de genunchi
9. Angioplastie
10. Montare de stent
11. Transplant de cord
12. Transplant de măduvă osoasă
13. Transplant de plămân
14. Transplant de pancreas
15. Operație de hemoroizi
16. Operație de tiroidă
17. Gastrectomie
18. Rezecție de colon
19. Colectomie
20. Splenectomie
21. Nefrectomie
22. Operație de prostată
23. Operație de apendicită
24. Operație de amigdale
25. Operație de sinusuri
26. Operație de deviație de sept
27. Septoplastie
28. Operație de miopie
29. Mamoplastie
30. Augmentare mamară
31. Lifting facial
32. Abdominoplastie
33. Operație de nas
34. Chirurgie bariatrică
35. Manșon gastric
36. Sleeve gastric
37. Operație de hernie ombilicală
38. Chiuretaj
39. Operație de fibrom
40. Operație de chist ovarian
41. Polipectomie
42. Trepanație
43. Craniotomie
44. Operație pe creier
45. Amputație
46. Osteosinteză
47. Artroscopie
48. Reconstrucție de ligament încrucișat
49. Operație de ligament încrucișat
50. Operație de tunel carpian
51. Circumcizie
52. Orhiectomie
53. Operație de varicocel
54. Craniectomie
55. Lobectomie
56. Traheostomie
57. Paratiroidectomie
58. Adrenalectomie

### K1104_01 – Numește o activitate prin care oamenii din această regiune se relaxează sau își reduc stresul.
Granice: Activități obișnuite de relaxare, realizate de oameni din Albania, Bulgaria, Grecia, Moldova sau România; nu sunt acceptate sporturi de performanță sau competiții.
Osnovni popis: Plimbare; Cafea la terasă; Siestă; Baie termală; Înot; Grădinărit; Citit; Ascultat muzică; Jocul de table; Șah; Pescuit; Dans; Meditație; Mers cu bicicleta; Tricotat; Băi de nămol
Novi:
1. Odihnă
2. Somn
3. Dormit
4. Vizionat televizor
5. Privit la televizor
6. Film
7. Mers la cinema
8. Jocuri video
9. Jocuri pe calculator
10. Jocuri de societate
11. Remi
12. Cărți de joc
13. Puzzle
14. Rebus
15. Rebusuri
16. Sudoku
17. Desen
18. Pictură
19. Cusut
20. Broderie
21. Gătit
22. Cumpărături
23. Plimbare în natură
24. Drumeție
25. Alergare
26. Jogging
27. Pilates
28. Stretching
29. Masaj
30. Sauna
31. Spa
32. Baie fierbinte
33. Duș cald
34. Îmbăiat
35. Hamam
36. Baie turcească
37. Plajă
38. Mers la mare
39. Mers la munte
40. Camping
41. Picnic
42. Grătar
43. Grătare cu prietenii
44. Ieșit cu prietenii
45. Cafea cu prietenii
46. Terasă
47. Mers la restaurant
48. Mers la cafenea
49. Mers la teatru
50. Concert
51. Cântat
52. Cântat la chitară
53. Cântat la un instrument
54. Karaoke
55. Citit cărți
56. Rugăciune
57. Vizită la rude
58. Joaca cu copiii
59. Joaca cu animalele
60. Joaca cu câinele
61. Plimbarea câinelui
62. Patinaj
63. Schi
64. Fotografie
65. Călătorie
66. Narghilea
67. Ceai
68. Ceai de plante
69. Aromaterapie
70. Podcast
71. Stat la soare
72. Băut o cafea
73. Băut un pahar de vin
74. Băut o bere
75. Raki cu prietenii

### K1105_01 – Numește un exercițiu de fitness sau de întindere, cunoscut în sportul din Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Doar numele exercițiului (de ex. flotări), nu partea corpului, nu aparatele de sală și nu sportul în general.
Osnovni popis: Flotări; Genuflexiuni; Abdominale; Scândură; Fandări; Burpee; Sărituri cu coarda; Jumping jack; Alpinistul; Fluturele; Întinderea pisicii; Poza copilului; Câinele cu fața în jos
Novi:
1. Mountain climber
2. Sărituri
3. Săritura cu coarda
4. Jumping jacks
5. Ghemuiri
6. Pompe
7. Tracțiuni
8. Tracțiuni la bară
9. Împinsări
10. Ridicări de picioare
11. Ridicări de trunchi
12. Crunch
13. Crunches
14. Bicicletă la abdomen
15. Rotații de trunchi
16. Rotiri de brațe
17. Rotiri de umeri
18. Rotiri de șold
19. Fandări laterale
20. Fandări în mers
21. Ridicări pe vârfuri
22. Dips
23. Îndoiri pe brațe
24. Podul
25. Podul fesier
26. Cobra
27. Războinicul
28. Copacul
29. Triunghiul
30. Salutul soarelui
31. Pisica și vaca
32. Atingerea degetelor de la picioare
33. Aplecări înainte
34. Aplecări laterale
35. Spagat
36. Split
37. Răsucire de coloană
38. Ridicări de gambe
39. Kettlebell swing
40. Deadlift
41. Îndreptări
42. Îndreptare
43. Genuflexiuni cu săritură
44. Genuflexiuni cu greutăți
45. Biceps curl
46. Flexii pentru biceps
47. Extensii pentru triceps
48. Fandări cu gantere
49. Alergare pe loc
50. Genunchi la piept
51. Sărituri pe loc

### K1105_02 – Numește un echipament de protecție purtat la sport, care apără o parte a corpului.
Granice: Doar echipament de protecție (nu îmbrăcăminte obișnuită și nu încălțăminte); nu medicamente și nu bandaje.
Osnovni popis: Cască; Genunchiere; Mănuși de box; Cotiere; Jambiere; Mască de scrimă; Apărătoare bucală; Vestă de protecție; Ochelari de protecție; Plastron; Cupă sportivă
Novi:
1. Cască de ciclism
2. Cască de schi
3. Cască de box
4. Protecție pentru genunchi
5. Protecție pentru cot
6. Protecție pentru încheietura mâinii
7. Protecție dentară
8. Gardă dentară
9. Protecție pentru tibie
10. Apărătoare de tibie
11. Apărătoare pentru tibii
12. Tibiere
13. Apărătoare pentru umeri
14. Protecție pentru coloană
15. Protecție pentru spate
16. Protecție pentru coaste
17. Protecție pentru inghină
18. Suspensor
19. Mănuși de portar
20. Mănuși de protecție
21. Mănuși de hochei
22. Mănuși de schi
23. Ochelari de schi
24. Ochelari de înot
25. Ochelari de ciclism
26. Mască de hochei
27. Mască de portar
28. Pantaloni de protecție
29. Costum de protecție
30. Cască de călărie
31. Cască de escaladă
32. Cască de hochei
33. Cască de caiac

### K1106_01 – Numește un produs cosmetic pentru față, aplicat direct pe ten.
Granice: Doar produse pentru față și ten (cremă, fond de ten, pudră, fard, mască etc.); nu produse pentru ochi, buze, păr, unghii sau corp.
Osnovni popis: Cremă de zi; Cremă de noapte; Fond de ten; Pudră; Fard de obraz; Corector; Bronzer; Cremă BB; Primer; Iluminator; Ser facial; Mască de față; Mască cu cărbune; Tonic facial; Demachiant; Peeling facial; Spray fixator; Cremă cu extract de melc
Novi:
1. Cremă hidratantă
2. Cremă anti-îmbătrânire
3. Cremă pentru ten uscat
4. Cremă pentru ten gras
5. Cremă pentru ten mixt
6. Cremă nutritivă
7. Cremă antiacnee
8. Cremă depigmentantă
9. Cremă de contur
10. Cremă matifiantă
11. Cremă reparatoare
12. Cremă calmantă
13. Cremă cu colagen
14. Cremă cu vitamina C
15. Cremă cu retinol
16. Cremă cu acid hialuronic
17. Cremă cu aloe vera
18. Ser hidratant
19. Ser antirid
20. Ser cu vitamina C
21. Ser cu acid hialuronic
22. Ser cu retinol
23. Ser cu niacinamidă
24. Lotion tonică
25. Loțiune tonică
26. Loțiune de față
27. Gel de curățare
28. Gel demachiant
29. Gel de față
30. Spumă de curățare
31. Spumă de față
32. Săpun de față
33. Scrub facial
34. Exfoliant
35. Gommage
36. Peeling
37. Peeling chimic
38. Mască de argilă
39. Mască cu argilă
40. Mască cu cărbune activ
41. Mască hidratantă
42. Mască peel-off
43. Mască de față cu pânză
44. Mască în foaie
45. Mască de noapte
46. Mască nutritivă
47. Pudră translucidă
48. Pudră matifiantă
49. Pudră liberă
50. Fond de ten compact
51. Corector de cearcăne
52. Stick corector
53. Anticearcăn
54. Contouring
55. Stick pentru contur
56. Cremă colorată
57. CC cream
58. Cremă CC
59. Spray de față
60. Spray facial
61. Spray hidratant
62. Apă termală
63. Ulei de față
64. Ulei facial
65. Gel de aloe vera
66. Plasturi pentru pori
67. Plasturi anti-acnee
68. Patch-uri anti-acnee
69. Banda pentru pori
70. Mască pentru pori

### K1106_02 – Numește o marcă de parfumuri sau apă de parfum vândută în Europa de Sud-Est.
Granice: Doar numele mărcilor (casele de parfumuri și branduri de modă cu linie de parfumuri); nu denumirile unor parfumuri concrete și nu produse de drogherie.
Osnovni popis: Chanel; Dior; Versace; Armani; Avon; Gucci; Calvin Klein; Hugo Boss; Lacoste; Lancôme; Davidoff; Oriflame; Yves Saint Laurent; Dolce & Gabbana; Paco Rabanne; Jean Paul Gaultier; Guerlain; Givenchy; Hermès; Burberry; Bvlgari; Kenzo; Mexx; Cartier; Montblanc; Ferrari; Playboy
Novi:
1. Chloé
2. Prada
3. Valentino
4. Moschino
5. Carolina Herrera
6. Nina Ricci
7. Issey Miyake
8. Jil Sander
9. Joop
10. Escada
11. Rochas
12. Thierry Mugler
13. Narciso Rodriguez
14. Marc Jacobs
15. Michael Kors
16. Tommy Hilfiger
17. Ralph Lauren
18. Nautica
19. Diesel
20. Roberto Cavalli
21. Trussardi
22. Salvatore Ferragamo
23. Tom Ford
24. Lanvin
25. Lalique
26. Cacharel
27. Azzaro
28. Van Cleef & Arpels
29. Boucheron
30. Chopard
31. Acqua di Parma
32. Creed
33. Montale
34. Mancera
35. Lattafa
36. Armaf
37. Maison Margiela
38. Byredo
39. Le Labo
40. Jo Malone
41. Parfums de Marly
42. Maison Francis Kurkdjian
43. Amouage
44. Karl Lagerfeld

### K1201_01 – Numește un tip de palton sau jachetă.
Granice: Doar tipuri de paltoane și jachete (de exemplu geacă, trench); nu materiale, mărci, culori sau alte haine (pantaloni, rochii, pulovere).
Osnovni popis: Palton; Geacă; Jachetă; Sacou; Pufoaie; Parka; Trench; Bomber; Anorac; Șubă; Cojoc; Geacă de blugi; Șinel; Ulster; Redingotă; Gunë
Novi:
1. Pelerină
2. Palton de lână
3. Palton lung
4. Palton scurt
5. Palton de iarnă
6. Geacă de iarnă
7. Geacă de primăvară
8. Geacă de piele
9. Geacă din piele
10. Geacă din fâș
11. Geacă puffer
12. Geacă de puf
13. Geacă de vânt
14. Geacă de ploaie
15. Geacă de motociclist
16. Geacă militară
17. Geacă de schi
18. Geacă softshell
19. Jachetă de piele
20. Jachetă de costum
21. Jachetă matlasată
22. Jachetă bomber
23. Jachetă cu glugă
24. Sacou de costum
25. Sacou sport
26. Pardesiu
27. Paltonaș
28. Pufoaică
29. Canadiană
30. Canadiene
31. Scurtă
32. Scurtă de piele
33. Scurtă de iarnă
34. Cojoc de oaie
35. Cojoc scurt
36. Caban
37. Bundă

### K1202_01 – Numește o piesă de îmbrăcăminte, un accesoriu sau un obiect pe care îl porți sau îl duci la plajă ori la piscină.
Granice: Haine de baie, încălțăminte, accesorii și obiecte de plajă sau piscină; nu locuri, nu activități, nu mâncare.
Osnovni popis: Costum de baie; Bikini; Slip de baie; Șorturi de baie; Prosop; Șlapi; Umbrelă de soare; Pălărie de soare; Ochelari de soare; Cremă de protecție solară; Șezlong; Saltea gonflabilă; Minge de plajă; Cort de plajă; Ochelari de înot; Cască de înot; Colac de salvare; Labe de înot; Pareu; Sticlă de apă; Geantă de plajă; Găleată; Lopățică; Mască de snorkeling; Snorkel
Novi:
1. Tanga (Costum de baie tanga)
2. Tankini (Costum tankini)
3. Kimono de plajă (Capă de plajă)
4. Rochie de plajă (Rochiță de plajă)
5. Sandale (Sandale de plajă)
6. Șapcă (Cascheta)
7. Rucsac de plajă (Rucsac)
8. Geantă frigorifică (Lădiță frigorifică)
9. Frigider portabil (Cooler)
10. Pătură de plajă (Pled de plajă)
11. Rogojină de plajă (Covor de plajă)
12. Rachete de plajă (Palete de plajă)
13. Frisbee (Disc zburător)
14. Aripioare de înot (Mânecuțe gonflabile)
15. Plută (Plută de înot)
16. Pistol cu apă (Pușcă cu apă)
17. Cremă după plajă (Loțiune după plajă)
18. Ulei de plajă (Ulei de bronzat)
19. Spray de protecție solară (Spray solar)
20. Cască de baie (Căciulă de înot)
21. Costum de neopren (Neopren)
22. Vestă de salvare (Vestă de înot)
23. Barcă gonflabilă (Barcă de cauciuc)
24. Husă impermeabilă pentru telefon (Husă de apă)
25. Castel de nisip (Forme pentru nisip)
26. Forme de nisip (Setul de nisip)
27. Ochelari de soare polarizați (Ochelari polarizați)
28. Sutien de baie (Top de baie)
29. Maiou de baie (Tricou de baie)
30. Halat de baie (Halat)

### K1202_02 – Numește un tip de haină pentru partea de sus a corpului (cu sau fără mâneci), purtată ca tricou, cămașă sau bluză.
Granice: Haine de sus; nu pantaloni, nu fuste, nu încălțăminte, nu jachete, nu paltoane.
Osnovni popis: Tricou; Cămașă; Bluză; Maiou; Polo; Top; Hanorac; Pulover; Cardigan; Vestă; Tunică; Bustieră; Ie
Novi:
1. Tricou cu mânecă lungă (Longsleeve)
2. Body (Corp)
3. Maiou cu bretele (Top cu bretele)
4. Bluză cu guler (Bluză cu gât)
5. Dolman (Bluză dolman)
6. Pulover subțire (Pulovăraș)
7. Pulover cu guler înalt (Dolcevita)
8. Jerseu (Jerseu tricotat)
9. Bluză cu volane (Bluză cu volănașe)
10. Cămașă cu mânecă scurtă (Cămașă scurtă)
11. Cămașă din in (Cămașă de in)
12. Bluză tip cămașă (Bluză cămășuță)
13. Sweatshirt (Bluză de trening)
14. Tricou termic (Bluză termică)
15. Cămașă populară (Cămașă țărănească)
16. Bluză cu umerii goi (Off-shoulder)
17. Tricou oversized (Tricou larg)
18. Bluză transparentă (Bluză din voal)

### K1203_01 – Numește o marcă de încălțăminte cunoscută în România, Republica Moldova, Bulgaria, Grecia sau Albania.
Granice: Numele mărcii (producătorului) de încălțăminte, nu tipul de pantof, nu magazinul și nu modelul; marca trebuie să fie vândută sau cunoscută în cel puțin una dintre aceste țări.
Osnovni popis: Nike; Adidas; Puma; Reebok; New Balance; Converse; Vans; Skechers; Geox; Ecco; Clarks; Timberland; Dr. Martens; Birkenstock; Crocs; Asics; Salomon; Bata; Camper
Novi:
1. Fila (Fila România)
2. Pepe Jeans (Pepe)
3. Balenciaga
4. Gabor
5. Rieker
6. Pikolinos
7. Mephisto
8. Merrell
9. Columbia
10. The North Face (North Face)
11. Hoka (Hoka One One)
12. Mizuno
13. Saucony
14. Brooks
15. Under Armour
16. Diadora
17. Lotto
18. Umbro
19. Joma
20. Hummel
21. Superga
22. Gola
23. Steve Madden
24. Aldo
25. Deichmann
26. Graceland
27. Ugg
28. Lowa
29. Hanwag
30. Meindl
31. Scholl (Dr. Scholl)
32. Melissa
33. Havaianas
34. Ipanema
35. Teva
36. Keen
37. Sorel
38. Vagabond
39. Tamaris
40. S.Oliver
41. Marco Tozzi
42. Caprice
43. Remonte
44. Jana
45. Dockers
46. Hush Puppies
47. Kangol
48. Bugatti
49. Lloyd

### K1204_01 – Numește o marcă sau un brand de îmbrăcăminte.
Granice: Firme care produc sau vând haine (nu doar încălțăminte, genți sau accesorii); fiecare firmă o singură dată.
Osnovni popis: Zara; H&M; Adidas; Nike; Levi's; Tommy Hilfiger; Calvin Klein; Lacoste; Puma; Benetton; Mango; Pull&Bear; Bershka; Guess; Diesel; Gucci; Reserved; LC Waikiki; Pepco; Kiabi
Novi:
1. Gap
2. Esprit
3. Tom Tailor
4. S.Oliver
5. Bonprix
6. Cropp
7. House
8. Sinsay
9. Mohito
10. Orsay
11. New Yorker
12. Terranova
13. Stradivarius
14. Massimo Dutti
15. Oysho
16. Springfield
17. Women'secret (Womensecret)
18. Intimissimi
19. Calzedonia
20. Tezenis
21. Marks & Spencer (M&S)
22. Next
23. Topshop
24. Primark
25. C&A (C & A)
26. Takko
27. Under Armour
28. Columbia
29. The North Face (North Face)
30. Helly Hansen
31. Fila
32. Kappa
33. Reebok
34. Champion
35. Lee
36. Wrangler
37. Pepe Jeans (Pepe)
38. Replay
39. Mustang
40. Jack & Jones (Jack&Jones)
41. Vero Moda
42. Only
43. Selected
44. Ralph Lauren (Polo Ralph Lauren)
45. Hugo Boss (Boss)
46. Armani (Giorgio Armani)
47. Emporio Armani
48. Versace
49. Dolce & Gabbana (D&G)
50. Prada
51. Chanel
52. Dior (Christian Dior)
53. Louis Vuitton (LV)
54. Balenciaga
55. Burberry
56. Moschino
57. Valentino
58. Fendi
59. Hermès (Hermes)
60. Max Mara
61. Patrizia Pepe
62. Liu Jo
63. Stefanel
64. Sisley
65. Desigual
66. Superdry
67. Abercrombie & Fitch (Abercrombie)
68. Hollister
69. American Eagle
70. Uniqlo
71. Lindex
72. KappAhl
73. Sfera
74. Defacto
75. Koton
76. Colin's (Colins)
77. Mavi
78. LTB
79. Aeropostale
80. Trussardi
81. Roberto Cavalli (Cavalli)
82. Marella
83. Dorothy Perkins
84. Lee Cooper
85. Piazza Italia
86. Pimkie
87. Jennyfer
88. Camaieu

### K1204_02 – Numește un desen sau un model de pe țesături sau haine.
Granice: Desene repetitive sau modele pe material (dungi, carouri, buline, flori, imprimeuri de animale); nu culori și nu materiale.
Osnovni popis: Dungi; Carouri; Buline; Flori; Leopard; Zebră; Tartan; Damasc; Paisley; Pied-de-poule
Novi:
1. Pepit (Model pepit)
2. Carouri scoțiene (Tartan scoțian)
3. Dungi orizontale (Dungi pe orizontală)
4. Dungi verticale (Dungi pe verticală)
5. Dungi subțiri (Pin stripe)
6. Chevron (Zig-zag)
7. Romburi (Argyle)
8. Vichy (Carouri vichy)
9. Batik
10. Stele (Model cu stele)
11. Inimioare (Inimi)
12. Fluturi (Model cu fluturi)
13. Frunze (Model cu frunze)
14. Palmieri (Model tropical)
15. Print tropical (Tropical)
16. Camuflaj (Model militar)
17. Pitonă (Imprimeu de piele de șarpe)
18. Piele de șarpe (Șarpe)
19. Girafă (Imprimeu de girafă)
20. Tigru (Imprimeu de tigru)
21. Vacă (Imprimeu de vacă)
22. Dalmațian
23. Trandafiri (Model cu trandafiri)
24. Maci
25. Geometric (Imprimeu geometric)
26. Abstract (Imprimeu abstract)
27. Tie-dye (Tie dye)
28. Model popular (Model tradițional)
29. Motive populare românești (Motive tradiționale)
30. Broderie
31. Dantelă (Model din dantelă)
32. Jacquard (Jacard)
33. Brocart (Brocard)
34. Pătrate (Model în pătrate)
35. Tablă de șah (Șah)
36. Degrade (Ombré)
37. Fructe (Model cu fructe)

### K1205_01 – Numește o valiză sau o geantă de călătorie.
Granice: Bagaje și genți pentru călătorii (valize, trolere, rucsacuri de voiaj, genți de cabină); nu genți de mână sau de umăr folosite în oraș.
Osnovni popis: Valiză; Trolley; Rucsac; Geantă de voiaj; Rucsac de drumeție; Bagaj de cabină; Trusă de toaletă; Sac duffel; Cufăr; Sac de marinar
Novi:
1. Geantă de sport (Geantă sport)
2. Rucsac de călătorie (Rucsac voiaj)
3. Rucsac de cabină (Rucsac de avion)
4. Valiză mare (Valiză de bagaj de cală)
5. Valiză mică (Valiză de mână)
6. Valiză rigidă (Valiză din plastic)
7. Valiză cu roți (Valiză pe roți)
8. Valiză textilă (Valiză moale)
9. Troler de cabină (Troler cabină)
10. Geantă cu roți (Geantă pe roți)
11. Geantă de umăr (Geantă de călătorie)
12. Geantă de mână (Geantă de mână de avion)
13. Geantă pentru laptop (Geantă laptop)
14. Geantă de documente (Servietă)
15. Geantă pentru haine (Husă pentru costum)
16. Organizator de bagaj (Cuburi organizatoare)
17. Geantă de transport pentru animale (Cușcă de transport)
18. Valijoară cosmetică (Geantă de cosmetice)
19. Neceser (Trusă de cosmetice)
20. Rucsac de excursie (Rucsac mic)
21. Rucsac de zi (Daypack)
22. Sacoșă (Sacoșă de rafie)
23. Sac de voiaj din pânză (Sac de pânză)
24. Geantă cu carouri (Geantă tip China)

### K1301_01 – Numește un obiect sau un indiciu pe care detectivul îl găsește, îl folosește sau îl urmărește la locul unei crime într-un roman sau film polițist.
Granice: Obiecte și indicii din cărți sau filme polițiste, nu din munca reală a poliției; nu contează personaje, locuri, autori sau titluri.
Osnovni popis: Amprentă digitală; Glonț; Cartuș de armă; Cheie; Scrisoare anonimă; Pistol; Cuțit; Mucul de țigară; Pahar cu urme; Ceas oprit; Pată de sânge; Urmă de pantof; Ochelari uitați; Batistă cu monogramă; Bilet de tren; Lupă; Agendă; Telefon mobil; Fotografie; Fir de păr; Inel; Bon fiscal; Cutie de chibrituri; Urme de cauciuc
Novi:
1. Probă ADN (ADN)
2. Urmă de ADN (Material genetic)
3. Armă a crimei (Arma crimei)
4. Cadavru (Corp)
5. Răspuns codificat (Mesaj criptat)
6. Cod secret (Cifru)
7. Notă de sinucidere (Bilet de adio)
8. Testament
9. Testament falsificat (Testament contrafăcut)
10. Poliță de asigurare (Asigurare de viață)
11. Otravă (Venin)
12. Cianură (Cianură de potasiu)
13. Arsenic
14. Stricnină
15. Ceașcă de ceai otrăvit (Ceai otrăvit)
16. Sticlă de vin (Vin otrăvit)
17. Sticlă cu pastile (Fiolă)
18. Seringă (Seringă cu otravă)
19. Frânghie (Funie)
20. Cordon (Șnur)
21. Eșarfă (Fular)
22. Alibi (Alibi fals)
23. Martor (Martor ocular)
24. Mărturie contradictorie (Declarație falsă)
25. Cheie falsă (Duplicat de cheie)
26. Lacăt forțat (Ușă forțată)
27. Fereastră spartă (Geam spart)
28. Urme de noroi (Noroi pe pantofi)
29. Urmă de roți (Amprentă de pneu)
30. Mănușă (Mănuși)
31. Mănușă pierdută (Mănușă uitată)
32. Pălărie (Pălărie uitată)
33. Bijuterie (Bijuterii)
34. Colier (Colier de perle)
35. Brichetă (Zippo)
36. Scrisoare (Epistolă)
37. Plic (Plic fără expeditor)
38. Jurnal secret (Caiet)
39. Cameră de supraveghere (Înregistrare video)
40. Înregistrare audio (Casetă audio)
41. Reportofon (Înregistrare)
42. Mesaj pe robot (Robot telefonic)
43. Apel anonim (Telefon anonim)
44. Jurnal telefonic (Listă de apeluri)
45. Mesaj text (SMS)
46. Dosar (Dosar secret)
47. Document falsificat (Act fals)
48. Pașaport fals (Pașaport)
49. Fir de lână (Fir de țesătură)
50. Petic de haină (Petic de stofă)
51. Miros de parfum (Parfum)
52. Ruj (Urme de ruj)
53. Topor (Secure)

### K1302_01 – Numește o ființă magică sau o creatură din basmele sau legendele populare ale regiunii (de exemplu o zână, o vrăjitoare sau un pitic).
Granice: Contează ființele din basme și legende populare ale țărilor din regiune, nu personajele din cărțile moderne pentru copii și nu zeii sau sfinții din religie.
Osnovni popis: Zână; Vrăjitoare; Pitic; Uriaș; Zmeu; Vârcolac; Strigoi; Balaur; Iele; Muma Pădurii; Sânziene; Samodivă; Rusalcă; Sirenă; Lamie; Moroi; Căpcăun; Calicantzar; Dhampir
Novi:
1. Făt-Frumos (Făt Frumos)
2. Ileana Cosânzeana
3. Baba Yaga (Baba Iaga)
4. Baba Dochia (Dochia)
5. Vâlva (Valva)
6. Vâlva pădurii (Valva pădurii)
7. Vâlva apelor (Valva apei)
8. Zâna apelor (Zână a apelor)
9. Zâna bună (Zâna cea bună)
10. Zâna rea (Zâna cea rea)
11. Sfarmă-Piatră (Sfarmă Piatră)
12. Strâmbă-Lemne (Strâmbă Lemne)
13. Statu-Palmă-Barbă-Cot (Statu-Palmă)
14. Gerilă
15. Setilă
16. Flămânzilă
17. Păsări-Lăți-Lungilă (Păsări Lăți Lungilă)
18. Scorpia (Scorpie)
19. Moroaică (Moroaica)
20. Solomonar (Solomonari)
21. Ursitoare (Ursitoarele)
22. Joimărița (Joimărițe)
23. Pasărea Măiastră (Măiastra)
24. Pasărea Phoenix (Phoenix)
25. Calul năzdrăvan (Cal năzdrăvan)
26. Pegas (Cal înaripat)
27. Centaur (Centauri)
28. Minotaur
29. Satir (Satiri)
30. Nimfă (Nimfe)
31. Hidră (Hidra)
32. Harpie (Harpii)
33. Himeră (Chimeră)
34. Cerber
35. Meduză (Gorgonă)
36. Ciclop (Ciclopi)
37. Vampir (Vampiri)
38. Stafie (Fantomă)
39. Necuratul (Cel Rău)
40. Dracul (Diavol)
41. Zburătorul (Zburător)
42. Spiriduș (Spiriduși)
43. Gnom (Gnomi)
44. Elf (Elfi)
45. Faun (Faunul)
46. Driadă (Dryadă)
47. Naiadă (Naiade)
48. Karakondjul (Karakondzol)
49. Samovilă (Samovila)
50. Moș Ene
51. Moș Gerilă (Moș Ger)
52. Șarpele casei (Șarpe de casă)
53. Fata Morgana (Morgana)
54. Duh din lampă (Duh)
55. Aghiuță
56. Scaraoțchi
57. Balaurul cu șapte capete (Balaur cu șapte capete)

### K1303_02 – Numește un sitcom (serial de comedie cu situații amuzante și episoade scurte), difuzat în regiune.
Granice: Titlul unui serial de comedie difuzat în cel puțin o țară a regiunii; nu drame, nu telenovele, nu știri, nu emisiuni de divertisment.
Osnovni popis: Prietenii; Teoria Big Bang; Cum l-am cunoscut pe mama; Seinfeld; Frasier; Mr. Bean; Doi bărbați și jumătate; Malcolm; Modern Family; Fawlty Towers
Novi:
1. Cheers
2. Roseanne
3. Căsătoriți cu copii (Familia Bundy)
4. Sabrina, vrăjitoarea adolescentă (Sabrina)
5. Prințul din Bel-Air (Fresh Prince of Bel-Air)
6. Alo, Alo! (Allo Allo)
7. Biroul (The Office)
8. Brooklyn Nine-Nine (Brooklyn 99)
9. Două fete fără un ban (2 Broke Girls)
10. Dădaca (The Nanny)
11. Happy Days (Zile fericite)
12. ALF
13. Salvați de clopoțel (Saved by the Bell)
14. Familie ca la carte (Full House)
15. Scrubs (Doctori în devenire)
16. Las Fierbinți
17. Familia Simpson (Simpsonii)
18. Tânăr și neliniștit
19. Casa lui Bill Cosby (Cosby Show)
20. Taxi
21. Mama mea e o vrăjitoare (Bewitched)
22. Only Fools and Horses (Only Fools)
23. Blackadder (Viperul negru)
24. Parks and Recreation (Parks and Rec)
25. New Girl
26. Cum să te îmbogățești

### K1304_01 – Numește o serie de filme cu cel puțin trei părți.
Granice: Doar francize de film cu cel puțin trei filme de cinema; nu seriale TV, nu filme singulare, nu personaje fără serie.
Osnovni popis: Războiul Stelelor; Harry Potter; Stăpânul inelelor; James Bond; Batman; Răzbunătorii; Shrek; Indiana Jones; Rapid și furios; Misiunea: Imposibilă; Pirații din Caraibe; Jurassic Park; Terminator; Matrix; Singur acasă; Toy Story; Transformers; Rambo; Greu de ucis; Epoca de gheață; Mad Max; Ocean's; Austin Powers; Scary Movie
Novi:
1. Rocky (Rocky Balboa)
2. Creed
3. Karate Kid
4. Spider-Man (Omul-Păianjen)
5. Superman
6. X-Men (Oamenii X)
7. Alien
8. Predator (Prădătorul)
9. RoboCop
10. Hobbitul (Hobbit)
11. Cronicile din Narnia (Narnia)
12. Jocurile foamei (Hunger Games)
13. Amurg (Twilight)
14. Divergent
15. Maze Runner (Labirintul)
16. Madagascar
17. Kung Fu Panda
18. Cum să-ți dresezi dragonul (How to Train Your Dragon)
19. Minionii (Despicable Me)
20. Mașini (Cars)
21. În căutarea lui Nemo (Nemo)
22. Bourne (Jason Bourne)
23. Identitatea lui Bourne
24. Lethal Weapon (Armă mortală)
25. Bad Boys (Băieți răi)
26. Men in Black (Bărbați în negru)
27. Star Trek
28. Regele Leu (Lion King)
29. Țipăt (Scream)
30. Halloween
31. Vineri 13 (Friday the 13th)
32. Coșmar pe Elm Street (A Nightmare on Elm Street)
33. Masacrul din Texas (Texas Chainsaw Massacre)
34. Saw
35. Paranormal Activity (Activitate paranormală)
36. The Conjuring (Conjuring)
37. Purge (Noaptea crimei)
38. Final Destination (Destinație finală)
39. Resident Evil
40. Mumia
41. The Godfather (Nașul)
42. Back to the Future (Înapoi în viitor)
43. Police Academy (Academia de poliție)
44. American Pie
45. The Hangover (Marea mahmureală)
46. Beverly Hills Cop (Polițistul din Beverly Hills)
47. Dune
48. Avatar
49. Planeta maimuțelor (Planet of the Apes)
50. Pink Panther (Pantera roz)

### K1304_02 – Numește un monstru sau un răufăcător dintr-un film de groază.
Granice: Doar personaje sau creaturi din filme de groază (de cinema); nu din desene animate, nu actori, nu regizori.
Osnovni popis: Dracula; Frankenstein; Zombi; Mumia; Omul-lup; Freddy Krueger; Jason Voorhees; Michael Myers; Chucky; Pennywise; Nosferatu; Leatherface; Ghostface; Sadako; Xenomorph; Gremlinii; Candyman; Babadook; Krampus
Novi:
1. Pinhead (Hellraiser)
2. Jigsaw (Puzzle)
3. Samara (Samara Morgan)
4. Pazuzu
5. Damien
6. Carrie
7. Annabelle
8. Valak (Călugărița)
9. Slender Man (Slenderman)
10. Hannibal Lecter (Hannibal)
11. Norman Bates (Norman)
12. Jack Torrance (Jack)
13. Kayako
14. Demogorgon
15. Predator (Prădătorul)
16. Cujo
17. Dr. Jekyll și Mr. Hyde (Jekyll și Hyde)
18. Fantoma de la Operă (Fantoma Operei)
19. Creatura din Laguna Neagră (Gill-man)
20. Regan
21. Vrăjitoarea Blair (Blair Witch)
22. Pumpkinhead
23. Jeepers Creepers (Creeper)
24. Billy păpușa (Billy)
25. Pădurarul
26. Sfântul Valentin (Valentin)

### K1306_01 – Numește un serial TV sau un desen animat pentru copii pe care l-ai văzut în copilărie în această regiune.
Granice: Doar seriale sau desene animate făcute pentru copii și difuzate la televizor; nu filme de cinema, benzi desenate sau cărți.
Osnovni popis: Tom și Jerry; Scooby-Doo; Pokémon; Winnie de Pluș; Dragon Ball; Sailor Moon; Familia Flintstone; Looney Tunes; Popeye; Heidi; Masha și Ursul; Lassie; Doraemon
Novi:
1. Pantera roz (Pink Panther)
2. Mickey Mouse (Mickey)
3. Donald Duck (Donald)
4. Goofy
5. Cip și Dale (Chip și Dale)
6. Albinuța Maya (Maya)
7. Căpitanul Planetă (Captain Planet)
8. Digimon
9. Beyblade
10. Yu-Gi-Oh! (Yu-Gi-Oh)
11. Naruto
12. One Piece
13. Bleach
14. Captain Tsubasa (Tsubasa)
15. Cavalerii zodiacului (Saint Seiya)
16. Inuyasha
17. Thundercats
18. He-Man
19. She-Ra
20. Transformers
21. My Little Pony (Micii ponei)
22. Ursuleții Grijulii (Care Bears)
23. Strumfii (Smurfs)
24. Pinky și Creierul (Pinky and the Brain)
25. Animaniacs
26. Tiny Toons (Tiny Toon Adventures)
27. Garfield
28. Daffy Duck
29. Porky Pig (Porky)
30. Speedy Gonzales
31. Road Runner
32. Familia Jetson (Jetsons)
33. Ren și Stimpy (Ren & Stimpy)
34. Laboratorul lui Dexter (Dexter)
35. Vaca și Puiul (Cow and Chicken)
36. Johnny Bravo
37. Fetițele Powerpuff (Powerpuff Girls)
38. Ed, Edd și Eddy (Ed Edd n Eddy)
39. SpongeBob (Bob Esponja)
40. Pocoyo
41. Peppa Pig (Peppa)
42. Paw Patrol (Patrula Cățelușilor)
43. Teletubbies
44. Barney
45. Strada Sesame (Sesame Street)
46. Nils Holgersson
47. Vrăjitorul din Oz (Wizard of Oz)
48. Tintin (Aventurile lui Tintin)
49. Asterix
50. Lucky Luke
51. Rățuștele (Duck Tales)
52. Ursul Yogi (Yogi Bear)
53. Cursa nebună (Wacky Races)
54. Cartea Junglei (Jungle Book)
55. Pisicile aristocrate (Aristocats)
56. Batman
57. Spider-Man (Omul-Păianjen)
58. Tinerii Titani (Teen Titans)
59. Ben 10
60. Phineas și Ferb (Phineas and Ferb)
61. Hannah Montana
62. Lizzie McGuire
63. Kim Possible
64. Nașii magici (Fairly OddParents)
65. Zig și Șarko (Zig & Sharko)
66. Oggy și gândacii (Oggy)
67. Ei bine, așteaptă! (Nu te grăbi)
68. Cheburashka (Chebourașka)
69. Trei din Prostokvașino (Prostokvașino)
70. Luntik
71. Smeshariki
72. Țestoasele Ninja (Tinerii Mutanți Ninja)
73. Mica Sirenă
74. Căsuța din prerie (Casa din prerie)
75. Capra cu trei iezi
76. Vulpea Mickey (Vulpea)

### K1401_01 – Numește trupe rock internaționale cunoscute în Europa de Sud-Est
Granice: Trupe rock din orice țară a lumii; nu soliști solo și nu alte genuri, precum pop sau hip-hop.
Osnovni popis: Queen; The Beatles; Led Zeppelin; The Rolling Stones; Pink Floyd; AC/DC; Deep Purple; Metallica; Guns N' Roses; Bon Jovi; U2; Nirvana; Red Hot Chili Peppers; Iron Maiden; Black Sabbath; Scorpions; Rammstein; Linkin Park; Eagles; Aerosmith; The Doors; Creedence Clearwater Revival; Nazareth; Thin Lizzy
Novi:
1. Pearl Jam
2. Soundgarden
3. Alice in Chains
4. Foo Fighters
5. Green Day
6. The Offspring (Offspring)
7. Blink-182 (Blink 182)
8. Sum 41
9. Papa Roach
10. Slipknot
11. System of a Down (SOAD)
12. Korn
13. Limp Bizkit
14. Evanescence
15. Nickelback
16. Muse
17. Coldplay
18. Radiohead
19. Oasis
20. Blur
21. The Cure
22. Depeche Mode
23. The Who
24. The Kinks (Kinks)
25. The Police (Police)
26. Dire Straits
27. Status Quo
28. Slade
29. Sweet (The Sweet)
30. Uriah Heep
31. Rainbow
32. Judas Priest
33. Motörhead (Motorhead)
34. Def Leppard
35. Whitesnake
36. Europe
37. Kiss
38. Van Halen
39. Mötley Crüe (Motley Crue)
40. Twisted Sister
41. Skid Row
42. Poison
43. Boston
44. Journey
45. Toto
46. Foreigner
47. Genesis
48. Yes
49. Jethro Tull
50. Supertramp
51. Fleetwood Mac
52. ZZ Top
53. Lynyrd Skynyrd
54. Pantera
55. Megadeth
56. Slayer
57. Anthrax
58. Sepultura
59. Manowar
60. Helloween
61. Blind Guardian
62. Accept
63. Nightwish
64. Within Temptation
65. Lacuna Coil
66. Sonata Arctica
67. Stratovarius
68. HIM
69. The Rasmus (Rasmus)
70. Lordi
71. Die Toten Hosen (Toten Hosen)
72. Die Ärzte (Die Arzte)
73. Tokio Hotel
74. The Hives (Hives)
75. The Strokes (Strokes)
76. Arctic Monkeys
77. Kings of Leon
78. Imagine Dragons
79. Maroon 5
80. OneRepublic
81. Fall Out Boy
82. My Chemical Romance (MCR)
83. Paramore
84. 30 Seconds to Mars (Thirty Seconds to Mars)
85. Three Days Grace
86. Disturbed
87. Godsmack
88. Staind
89. Creed
90. Matchbox Twenty
91. Smokie
92. Bad Company
93. Santana
94. Phoenix
95. Iris
96. Holograf
97. Compact
98. Cargo
99. Vița de Vie
100. Voltaj
101. Direcția 5
102. Timpuri Noi
103. Bere Gratis
104. Zdob și Zdub (Zdob si Zdub)
105. Shadows
106. Shturcite
107. FSB
108. Signal
109. Aphrodite's Child
110. Socrates Drank the Conium (Socrates)
111. Trypes
112. Pyx Lax
113. Rotting Christ
114. Septic Flesh (Septicflesh)
115. Firewind

### K1401_02 – Numește cântărețe solo cunoscute în Europa de Sud-Est
Granice: Femei care cântă ca artiste solo, din orice țară; nu trupe și nu cântărețe care sunt doar membre ale unei formații.
Osnovni popis: Madonna; Whitney Houston; Mariah Carey; Céline Dion; Shakira; Beyoncé; Rihanna; Lady Gaga; Britney Spears; Christina Aguilera; Adele; Taylor Swift; Dua Lipa; Anna Vissi; Nana Mouskouri; Elena Paparizou; Lepa Brena; Ceca; Elvana Gjata; Maria Tănase; Dalida
Novi:
1. Tina Turner
2. Cher
3. Barbra Streisand
4. Diana Ross
5. Donna Summer
6. Gloria Gaynor
7. Kylie Minogue
8. Jennifer Lopez (J.Lo)
9. Katy Perry
10. Ariana Grande
11. Selena Gomez
12. Miley Cyrus
13. Pink (P!nk)
14. Alicia Keys
15. Norah Jones
16. Amy Winehouse
17. Sia
18. Billie Eilish
19. Olivia Rodrigo
20. Ellie Goulding
21. Anastacia
22. Alanis Morissette
23. Avril Lavigne
24. Sinéad O'Connor (Sinead O'Connor)
25. Enya
26. Björk (Bjork)
27. Joan Baez
28. Janis Joplin
29. Aretha Franklin
30. Ella Fitzgerald
31. Édith Piaf (Edith Piaf)
32. Mireille Mathieu
33. Vicky Leandros
34. Melina Mercouri
35. Haris Alexiou
36. Glykeria
37. Despina Vandi
38. Helena Paparizou
39. Marinella
40. Eleftheria Arvanitaki (Arvanitaki)
41. Natassa Theodoridou
42. Katy Garbi
43. Peggy Zina
44. Elli Kokkinou
45. Alkistis Protopsalti (Protopsalti)
46. Marina Satti
47. Angela Similea
48. Mirabela Dauer
49. Margareta Pâslaru
50. Dida Drăgan
51. Corina Chiriac
52. Anda Călugăreanu
53. Loredana Groza (Loredana)
54. Monica Anghel
55. Nicola
56. Delia
57. Andra
58. Inna
59. Alexandra Stan
60. Elena Gheorghe
61. Antonia
62. Irina Rimes
63. Nelly Ciobanu
64. Natalia Barbu
65. Natalia Gordienco
66. Zinaida Julea
67. Maria Cebotari
68. Mădălina Manole
69. Lidia Buble
70. Lora
71. Lili Ivanova
72. Yordanka Hristova
73. Margarita Hranova
74. Alisia
75. Galena
76. Gloria
77. Preslava
78. Emilia
79. Desi Slava
80. Poli Genova
81. Sofi Marinova
82. Anna German
83. Alla Pugacheva (Alla Pugaciova)
84. Era Istrefi
85. Rita Ora
86. Bebe Rexha
87. Anxhela Peristeri
88. Ronela Hajati
89. Inva Mula
90. Nexhmije Pagarusha (Pagarusha)
91. Kejsi Tola
92. Elhaida Dani
93. Aurela Gaçe
94. Alketa Vejsiu
95. Lana Del Rey
96. Lorde
97. Camila Cabello
98. Demi Lovato
99. Jessie J
100. Meghan Trainor
101. Sabrina Carpenter
102. Charli XCX
103. Doja Cat
104. Nicki Minaj
105. Cardi B
106. Megan Thee Stallion
107. Tove Lo
108. Zara Larsson
109. Robyn
110. Ava Max
111. Natalie Imbruglia
112. Sheryl Crow
113. Dolly Parton
114. Thalía (Thalia)
115. Paulina Rubio
116. Rosalía (Rosalia)
117. Anitta
118. Karol G
119. Becky G

### K1402_01 – Numește un instrument de percuție folosit în Balcani, care se lovește, se scutură sau se zgârie.
Granice: Se acceptă orice instrument de percuție sau piesă de tobă folosită în cel puțin una dintre țările regiunii (AL, BG, GR, MD, RO); nu se acceptă instrumente cu coarde sau de suflat.
Osnovni popis: Darabuca; Tobă; Dobă; Daouli; Tupan; Tamburină; Chimval; Triunghi; Clopoțel; Xilofon; Gong; Timpan; Baterie
Novi:
1. Tobă mică (Toba mică)
2. Toacă (Toaca)
3. Tilincă (Tilinca)
4. Daireaua (Daire)
5. Daf
6. Tambal (Țambal)
7. Tavul
8. Tumbelek
9. Zurna
10. Bendir
11. Talgere
12. Platane
13. Castaniete
14. Maracas
15. Zdrăngănele
16. Zurgălăi
17. Zvon
18. Vibrafon
19. Marimba
20. Glockenspiel (Clopoței)
21. Cajon
22. Bongo (Bonguri)
23. Conga
24. Tabla
25. Tom-tom (Tom tom)
26. Lingurile
27. Linguri (Linguri de lemn)
28. Biciul (Bici)
29. Botă
30. Tăbăcar
31. Naker (Nacare)
32. Tămbălău
33. Surdo
34. Bufnă (Buhai)
35. Zdrăngănitoare
36. Rătăcitoare (Zornăitoare)
37. Castagnete
38. Lemne (Lemne de ritm)
39. Bețe (Bețe de ritm)
40. Clavă
41. Claves (Clave)
42. Guiro
43. Cabasa
44. Shaker
45. Vibraslap
46. Tamtam (Tam-tam)
47. Pergamentul (Pergament)
48. Tobe de oțel (Steelpan)
49. Handpan
50. Hang
51. Dobă mare
52. Tobe populare

### K1403_01 – Numește un dans popular, de salon, de club sau de scenă, cunoscut în cel puțin una dintre țările Albania, Bulgaria, Grecia, Republica Moldova sau România
Granice: Se acceptă dansuri tradiționale, de petrecere, de salon, de club sau de scenă; nu se acceptă genuri muzicale
Osnovni popis: Hora; Syrtaki; Tango; Sârba; Valsul; Breakdance; Călușul; Ciocârlia; Hasapiko; Kalamatianos; Zeibekiko; Brâul; Bătuta; Sirtos; Tsamiko; Ratchenitsa; Valle; Paidushko
Novi:
1. Salsa
2. Samba
3. Rumba
4. Cha-cha-cha (Cha cha cha)
5. Bachata
6. Merengue
7. Flamenco
8. Paso doble
9. Fox-trot (Foxtrot)
10. Vals vienez
11. Quickstep
12. Jive
13. Rock and Roll (Rock'n'roll)
14. Twist
15. Charleston
16. Polka (Polca)
17. Mazurka (Mazurca)
18. Can-can (Cancan)
19. Menuet
20. Hip-hop (Hip hop)
21. Street dance
22. Dans modern (Dans contemporan)
23. Balet (Balet clasic)
24. Jazz dance (Jazz)
25. Tap dance (Step)
26. Disco
27. Macarena
28. Lambada
29. Zumba
30. Pole dance
31. Belly dance (Dans din buric)
32. Dans oriental
33. Dans arab
34. Locking
35. Popping
36. Krump
37. Voguing (Vogue)
38. Twerk
39. Moonwalk
40. Gangnam Style (Gangnam)
41. Harlem Shake
42. Swing
43. Lindy hop
44. Boogie-woogie (Boogie woogie)
45. Blues (Dans blues)
46. Tango argentinian
47. Bolero
48. Habanera
49. Zorba
50. Dansul lui Zorba
51. Pentozali
52. Hasaposerviko
53. Hasaposervikos
54. Tsifteteli (Ciftetelli)
55. Karsilamas
56. Ballos
57. Pidikhtos
58. Sousta
59. Kotsari
60. Tik
61. Pyrrhichios (Pirihios)
62. Zonaradikos
63. Tsakonikos
64. Zeimbekiko
65. Horo bulgar
66. Pravo horo
67. Rachenitsa
68. Râcenița
69. Daichovo horo (Daychovo horo)
70. Paidushko horo
71. Eleno mome
72. Kopanitsa
73. Gankino horo
74. Trakijsko horo (Trakiisko horo)
75. Svornato horo
76. Shopsko horo
77. Dobrudzhanska
78. Kolo
79. Valle e Dasmës
80. Valle Çame
81. Valle Pogonishte
82. Valle Tropojane
83. Vallja e Rugovës (Valle Rugovës)
84. Vallja Kosovare (Valle Kosovare)
85. Valle Labçe
86. Vallja e Tropojës
87. Pogonishtja
88. Dibra (Valle e Dibrës)
89. Sota
90. Tamzara
91. Shota
92. Hora mare
93. Hora Unirii
94. Hora de mână
95. Învârtita
96. Fecioreasca
97. Tropotita (Tropotița)
98. Jocul de doi
99. Dansul Căluțului (Căluțul)
100. Alunelul
101. Arcanul
102. Ciobănașul
103. Geamparalele (Geamparale)
104. Jienii
105. Rustemul
106. Rustem
107. Poarca
108. Perinița
109. Mărțișorul
110. Dansul Țigănesc
111. Jocul lui Tânăr
112. Dansul cu paharele
113. Dansul păstorilor
114. Dansul cu sabia
115. Danse macabre (Dans macabru)
116. Vals englez
117. Vals Strauss
118. Dansul păpușilor
119. Dans de club
120. House dance (House)
121. Techno
122. Capoeira
123. Kizomba
124. Zouk
125. Reggaeton
126. Dancehall
127. Break
128. Brânză

### K1404_01 – Numește un număr de circ sau un artist de stradă (de exemplu jongler, clovn sau mim) care poate fi văzut în această regiune.
Granice: Se acceptă doar numele actului sau al artistului, nu locuri, festivaluri sau țări; fiecare act se numără o singură dată.
Osnovni popis: jongler; clovn; acrobat; mim; înghițitor de foc; magician; echilibrist; trapezist; dresor de animale; mergător pe catalige; contorsionist; monociclist; statuie vie; ventriloc; omul-orchestră; mâncător de sticlă
Novi:
1. cascador
2. om-tun
3. păpușar
4. marionetist
5. cântăreț stradal (cântăreț ambulant)
6. muzicant stradal (muzicant ambulant)
7. violonist stradal (violonist)
8. acordeonist
9. lăutar
10. fanfară
11. ghicitor (ghicitoare)
12. fakir
13. înghițitor de săbii
14. scuipător de foc
15. dansator cu foc (dans cu foc)
16. jongler cu foc (jonglerie cu foc)
17. hipnotizator
18. mentalist
19. teatru de umbre (umbre chinezești)
20. pictor de stradă (portretist)
21. caricaturist
22. sculptor în nisip
23. pictură pe față (machiaj artistic)
24. modelare baloane (baloane modelate)
25. dansator de stradă (dansator stradal)
26. breakdancer (breakdance)
27. câini dresați (dresor de câini)
28. urs dansator (ursul de bâlci)
29. ursar
30. diabolo
31. yo-yo
32. hula-hoop (hula hoop)
33. echilibru pe mâini (mers pe mâini)
34. trubadur
35. menestrel
36. saltimbanc
37. bufon (măscărici)
38. paiață
39. Arlechin
40. Karagiozis (Karagöz)
41. Petrușka
42. povestitor
43. mim alb
44. acrobat aerian (artist aerian)
45. aerialist
46. fachir
47. mers pe cărbuni
48. călăreț acrobat (acrobat călare)
49. poet stradal (poet de stradă)

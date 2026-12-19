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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\dopuna\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D1801_02 – Nämn fotbollsklubbar från Norden eller Baltikum som har spelat i Champions League.
Granice: Klubben ska ha spelat minst en match i Champions League, i gruppspel, slutspel eller kvalomgång. Europa League och andra turneringar räknas inte. Klubben ska ha sitt säte i Danmark, Estland, Finland, Island, Lettland, Litauen, Norge eller Sverige.
Osnovni popis: FC København; Rosenborg; Malmö FF; Brøndby IF; HJK Helsingfors; Flora Tallinn; Žalgiris Vilnius
Novi:
1. Bodø/Glimt
2. FC Midtjylland
3. Helsingborgs IF
4. IFK Göteborg
5. Skonto Riga
6. AIK
7. FC Nordsjælland
8. Aalborg BK
9. Molde FK
10. FH Hafnarfjörður
11. Breiðablik
12. Valur Reykjavík
13. KR Reykjavík
14. FC Levadia Tallinn
15. RFS Riga
16. FK Ekranas
17. Sūduva
18. FBK Kaunas
19. Kauno Žalgiris
20. Tampere United
21. KÍ Klaksvík
22. Víkingur Reykjavík
23. Stjarnan
24. Nõmme Kalju
25. Riga FC
26. Liepājas Metalurgs
27. FK Vėtra
28. FC Haka
29. Inter Åbo
30. KuPS
31. B36 Tórshavn
32. HB Tórshavn
33. NSÍ Runavík
34. Esbjerg fB

### D1803_01 – Nämn något som fotbollssupportrar brukar bära, hålla i eller ta med sig till matcher i Norden eller Baltikum.
Granice: Fysiska föremål som supportrar bär på sig, håller i eller tar med sig till matchen. Inte arenan, delar av anläggningen eller biljetter.
Osnovni popis: Halsduk; Matchtröja; Flagga; Keps; Mössa; Trumma; Megafon; Banderoll; Vuvuzela; Skumfingrar
Novi:
1. Supportertröja (klubbtröja; fotbollströja)
2. Bengaler (bengalisk eld; pyroteknik)
3. Ansiktsfärg (ansiktsmålning)
4. Vantar (handskar)
5. Varma kläder
6. Termos
7. Filt
8. Mobiltelefon
9. Öl
10. Tifo
11. Rökbomb
12. Sittdyna
13. Regnjacka (regnkläder)
14. Paraply
15. Kaffe
16. Hatt
17. Flaggor på pinne
18. Skylt (plakat)
19. Dricka
20. Tifoflagga
21. Sångblad
22. Trumpet
23. Tamburin
24. Fyrverkerier
25. Peruk
26. Solglasögon
27. Kamera
28. Kikare
29. Pin (klubbmärke)
30. Radio
31. Hörlurar
32. Ryggsäck

### D1804_01 – Nämn en målvakt som har spelat minst en landskamp för sitt lands herrlandslag i fotboll.
Granice: Målvakten måste ha spelat minst en landskamp för A-landslaget (herrar) för ett land i regionen; juniorlandslag och klubblag räknas inte.
Osnovni popis: Peter Schmeichel; Thomas Ravelli; Ronnie Hellström; Andreas Isaksson; Robin Olsen; Thomas Sørensen; Kasper Schmeichel; Erik Thorstvedt; Rune Jarstein; Ørjan Nyland; Jussi Jääskeläinen; Lukas Hradecký; Hannes Þór Halldórsson; Rúnar Alex Rúnarsson; Mart Poom; Andris Vaņins; Gunnar Nielsen
Novi:
1. Magnus Hedman
2. Lars Eriksson
3. Kristoffer Nordfeldt
4. Karl-Johan Johnsson
5. Patrik Carlgren
6. Sven-Gunnar Larsson
7. Karl-Alfred Jacobsson
8. Viktor Johansson
9. Lars Høgh
10. Stephan Andersen
11. Anders Lindegaard
12. Frederik Rønnow
13. Jonas Lössl
14. Mads Hermansen
15. Jesper Hansen
16. Oliver Christensen
17. Søren Krogh
18. Frode Grodås
19. Erik Holtan
20. Espen Johnsen
21. Sten Grytebust
22. Antti Niemi
23. Peter Enckelman
24. Niki Mäenpää
25. Anssi Jaakkola
26. Jesse Joronen
27. Birkir Kristinsson
28. Árni Gautur Arason
29. Gunnleifur Gunnleifsson
30. Ögmundur Kristinsson
31. Sergei Pareiko
32. Pavel Londak
33. Marko Meerits
34. Karl Hein
35. Mihkel Aksalu
36. Giedrius Arlauskis
37. Žydrūnas Karčemarskas
38. Edvinas Gertmonas
39. Ernestas Šetkus
40. Aleksandrs Koliņko
41. Pāvels Doroševs
42. Roberts Ozols
43. Jákup Mikkelsen
44. Mikkel Andersen

### D1901_01 – Nämn ett land som har vunnit minst en olympisk medalj i sommarspelen.
Granice: Landet ska ha vunnit minst en medalj i sommar-OS i någon tid; medaljer från vinterspelen räknas inte, och länder som inte längre finns (t.ex. Sovjetunionen, DDR) godkänns.
Osnovni popis: Sverige; Norge; Danmark; Finland; Estland; Lettland; Litauen; Förenta staterna; Storbritannien; Tyskland; Frankrike; Italien; Ungern; Japan; Kina; Ryssland; Sovjetunionen; Australien; Kanada; Brasilien; Jamaica; Etiopien; Nya Zeeland; Nederländerna; Polen; Spanien; Kenya; Sydkorea; Mexiko; Argentina; Kuba; Grekland; Rumänien; Ukraina; Belgien; Schweiz; Österrike; Turkiet; Indien; Filippinerna; Indonesien; Pakistan
Novi:
1. Irland
2. Tjeckien
3. Kroatien
4. Serbien
5. Bulgarien
6. Kazakstan
7. Portugal
8. Sydafrika
9. Östtyskland (DDR)
10. Västtyskland
11. Jugoslavien
12. Tjeckoslovakien
13. Island
14. Slovakien
15. Slovenien
16. Georgien
17. Azerbajdzjan
18. Uzbekistan
19. Vitryssland
20. Egypten
21. Marocko
22. Nigeria
23. Colombia
24. Uruguay
25. Bahamas
26. Thailand
27. Nordkorea
28. Mongoliet
29. Iran
30. Israel
31. Qatar
32. Taiwan (kinesiska Taipei)
33. Fiji
34. Kosovo
35. Armenien
36. Moldavien
37. Algeriet
38. Tunisien
39. Ghana
40. Uganda
41. Tanzania
42. Eritrea
43. Burundi
44. Zimbabwe
45. Venezuela
46. Chile
47. Peru
48. Ecuador
49. Dominikanska republiken
50. Trinidad och Tobago
51. Grenada
52. Malaysia
53. Vietnam
54. Singapore
55. Irak
56. Saudiarabien
57. Förenade Arabemiraten
58. Kuwait
59. Syrien
60. Libanon
61. Afghanistan
62. Luxemburg
63. Monaco
64. Cypern
65. Tonga
66. Hongkong
67. Sri Lanka
68. Costa Rica
69. Panama
70. Puerto Rico
71. Haiti
72. Guatemala
73. Elfenbenskusten
74. Kamerun
75. Namibia
76. Zambia
77. Mozambique
78. Botswana
79. Sudan
80. Förenade laget

### D1902_01 – Nämn en vinteraktivitet som inte är en sport, men som man gör i snö eller kyla.
Granice: Fritidsaktiviteter för nöjes skull i snö eller kyla; tävlingsgrenar som skidåkning, skridskoåkning och rodel räknas inte.
Osnovni popis: Pulkaåkning; Snöbollskrig; Bygga snögubbe; Isfiske; Snöängel; Renskjuts; Hundspann; Norrskensjakt; Avanto; Vinterbad
Novi:
1. Vinterpromenad
2. Bygga snöfort (snöborg)
3. Åka stjärtlapp
4. Åka spark (sparkstötting)
5. Åka släde (åka med häst och släde)
6. Bygga igloo (snöhus)
7. Elda brasa
8. Grilla korv
9. Vinterpicknick
10. Snöskovandring
11. Rulla sig i snön (vältra sig i snö)
12. Titta på stjärnor
13. Besöka julmarknad
14. Snöskulpturer (isskulpturer)
15. Dricka varm choklad
16. Dricka glögg
17. Gå fjällvandring
18. Snöskoterkörning (snöskoter)
19. Gå på isen
20. Bygga snölykta
21. Vinterfestival
22. Ljusfestival
23. Ismejsling

### D1903_01 – Nämn ett klädesplagg eller tillbehör som man bär när man tränar eller tävlar i sport.
Granice: Räknas kläder och tillbehör som bärs under träning eller tävling; skor, bollar, redskap och ryggsäckar räknas inte.
Osnovni popis: T-shirt; Shorts; Linne; Joggingbyxor; Träningstights; Sport-BH; Hoodie; Sportstrumpor; Pannband; Svettband; Handskar; Vindjacka; Termounderställ; Badmössa; Kompressionsstrumpor
Novi:
1. Hjälm
2. Benskydd
3. Tröja
4. Träningsoverall
5. Badbyxor
6. Baddräkt
7. Simglasögon
8. Cykelshorts
9. Cykeltröja
10. Cykelhjälm
11. Skidglasögon
12. Skidjacka
13. Skidbyxor
14. Knäskydd
15. Mössa
16. Keps
17. Funktionströja
18. Gymnastikdräkt (trikå)
19. Nummerlapp (startnummer)
20. Skidhjälm
21. Reflexväst (reflexer)
22. Tandskydd
23. Armbågsskydd
24. Handledsskydd (handledsstöd)
25. Ankelstöd
26. Solglasögon
27. Armvärmare
28. Benvärmare
29. Tubhalsduk (buff)
30. Pulsklocka (sportklocka)
31. Fotbollsshorts
32. Fotbollsstrumpor
33. Målvaktshandskar
34. Cykelbyxor
35. Regnjacka
36. Funktionsunderställ
37. Långkalsonger
38. Kimono (judogi)
39. Tävlingsdräkt
40. Kaptensbindel
41. Träningsväst
42. Badshorts
43. Pannlampa
44. Suspensoar
45. Axelskydd
46. Löparbälte
47. Midjeväska
48. Skidsockor
49. Karategi
50. Regnbyxor

### D1904_02 – Nämn en känd tävlingssimmare från Norden eller Baltikum.
Granice: Verkliga tävlingssimmare från något av länderna i regionen, även aktiva eller pensionerade.
Osnovni popis: Sarah Sjöström; Therese Alshammar; Rūta Meilutytė; Louise Hansson; Pernille Blume; Anton McKee
Novi:
1. Alexander Dale Oen
2. Jeanette Ottesen
3. Lotte Friis
4. Jani Sievinen
5. Arne Borg
6. Josefin Lillhage
7. Anna-Karin Kammerling
8. Michelle Coleman
9. Mie Nielsen
10. Rikke Møller Pedersen
11. Mads Glæsner
12. Signe Bro
13. Henrik Christiansen
14. Hanna-Maria Seppälä
15. Eygló Ósk Gústafsdóttir
16. Indrek Sei
17. Martti Aljand
18. Giedrius Titenis
19. Danas Rapšys
20. Pál Joensen
21. Gunnar Larsson
22. Agneta Mårtensson
23. Stefan Nystrand
24. Sophie Hansson
25. Jennie Johansson
26. Aleksander Hetland
27. Ingvild Snildal
28. Ari-Pekka Liukkonen
29. Hrafnhildur Lúthersdóttir
30. Ragnheiður Ragnarsdóttir
31. Vytautas Janušaitis
32. Andrius Šidlauskas

### D1905_02 – Nämn en basketspelare som är känd i Norden och Baltikum.
Granice: Riktiga basketspelare från valfri liga eller nation, aktiva eller pensionerade; lag, klubbar, tränare och domare räknas inte.
Osnovni popis: Michael Jordan; LeBron James; Kobe Bryant; Shaquille O'Neal; Stephen Curry; Magic Johnson; Larry Bird; Dirk Nowitzki; Arvydas Sabonis; Šarūnas Marčiulionis; Kristaps Porziņģis; Lauri Markkanen; Jonas Jerebko; Hlynur Bæringsson
Novi:
1. Kevin Durant
2. Luka Dončić
3. Jonas Valančiūnas
4. Domantas Sabonis
5. Giannis Antetokounmpo
6. Nikola Jokić
7. Kareem Abdul-Jabbar
8. Wilt Chamberlain
9. Scottie Pippen
10. Dennis Rodman
11. Allen Iverson
12. Tim Duncan
13. Charles Barkley
14. Pau Gasol
15. Yao Ming
16. Dwyane Wade
17. Russell Westbrook
18. James Harden
19. Victor Wembanyama
20. Dražen Petrović
21. Žydrūnas Ilgauskas
22. Andris Biedriņš
23. Dāvis Bertāns
24. Petteri Koponen
25. Jeff Taylor
26. Martin Hermannsson
27. Jón Arnór Stefánsson
28. Bill Russell
29. Karl Malone
30. John Stockton
31. Patrick Ewing
32. Hakeem Olajuwon
33. Kevin Garnett
34. Tony Parker
35. Marc Gasol
36. Manu Ginóbili
37. Chris Paul
38. Kawhi Leonard
39. Anthony Davis
40. Jimmy Butler
41. Jayson Tatum
42. Zion Williamson
43. Ja Morant
44. Dennis Schröder
45. Detlef Schrempf
46. Toni Kukoč
47. Vlade Divac
48. Joakim Noah
49. Linas Kleiza
50. Mantas Kalnietis
51. Mindaugas Kuzminskas
52. Arturas Karnišovas
53. Jānis Timma
54. Dairis Bertāns
55. Hanno Möttölä
56. Sasu Salin
57. Tiit Sokk
58. Martin Müürsepp
59. Kristjan Kangur
60. Haukur Helgi Pálsson
61. Tryggvi Hlinason
62. Pavel Ermolinskij
63. Dino Rađa
64. Dejan Bodiroga
65. Rimantas Kaukėnas
66. Jonas Mačiulis
67. Gundars Vētra
68. Valdis Valters
69. Uvis Helmanis
70. Shawn Huff
71. Teemu Rannikko
72. Gert Kullamäe
73. Rain Veideman
74. Ludde Håkanson
75. Helena Sverrisdóttir

### D2001_01 – Nämn ett groddjur eller kräldjur som lever vilt i Norden eller Baltikum.
Granice: Räknas: grodor, paddor, salamandrar, ormar och ödlor som lever fritt i naturen. Djur i djurparker, terrarier och hem räknas inte.
Osnovni popis: Vanlig groda; Vanlig padda; Huggorm; Vanlig snok; Lövgroda; Vivipar ödla; Kopparorm; Åkergroda; Stor vattensalamander; Vanlig vattensalamander; Sandödla; Slät snok
Novi:
1. Ormslå
2. Strandpadda
3. Gölgroda
4. Ätlig groda
5. Skogsgroda
6. Lökgroda
7. Klockgroda
8. Rödbukig klockgroda
9. Grönfläckig padda
10. Åkerödla
11. Dammsköldpadda

### D2002_01 – Nämn en stor hundras.
Granice: Raser som allmänt räknas som stora eller jättestora (ungefär över 40 kg eller över 60 cm i mankhöjd); blandraser och små raser räknas inte.
Osnovni popis: Tysk dogg; Sankt bernhardshund; Engelsk mastiff; Newfoundlandshund; Irländsk varghund; Leonberger; Bullmastiff; Pyreneisk bergshund; Kuvasz; Kangal; Stor schweizisk sennenhund; Dogue de Bordeaux; Boerboel
Novi:
1. Rottweiler
2. Berner sennenhund
3. Dobermann
4. Tysk schäfer
5. Napolitansk mastiff
6. Tibetansk mastiff
7. Cane corso
8. Alaskan malamute
9. Kaukasisk ovtjarka
10. Rysk svart terrier (svarta ryska terriern)
11. Rhodesian ridgeback
12. Skotsk hjorthund
13. Barsoi
14. Komondor
15. Landseer
16. Anatolisk herdehund
17. Spansk mastiff
18. Centralasiatisk ovtjarka
19. Dogo argentino
20. Fila brasileiro
21. Afghansk vinthund
22. Greyhound
23. Broholmer
24. Hovawart
25. Perro de presa canario
26. Maremmano
27. Šarplaninac
28. Akbash
29. Azawakh
30. Sloughi
31. Tosa inu
32. Estrelahund
33. Ulmer dogge
34. Pyreneisk mastiff
35. Tornjak

### D2003_01 – Nämn en fågel som flyttar söderut på hösten och återvänder till Norden eller Baltikum på våren.
Granice: Fågeln ska årligen lämna regionen på hösten och komma tillbaka på våren; standfåglar, rovfåglar och gäss, ankor och andra vattenfåglar räknas inte.
Osnovni popis: Ladusvala; Gök; Vit stork; Tornseglare; Hussvala; Näktergal; Backsvala; Rödstjärt; Lövsångare; Svarthätta; Stenskvätta; Törnskata; Grå flugsnappare; Turturduva; Gransångare; Svartvit flugsnappare; Vaktel; Gylling; Nattskärra; Göktyta
Novi:
1. Trana
2. Sädesärla
3. Gulärla
4. Trädpiplärka
5. Ängspiplärka
6. Sånglärka
7. Taltrast
8. Trädgårdssångare
9. Blåhake
10. Stare
11. Arktisk tärna (silvertärna)
12. Vipa
13. Storspov
14. Småspov
15. Trastsångare
16. Sävsångare
17. Törnsångare
18. Ärtsångare
19. Buskskvätta
20. Ringtrast
21. Rödvingetrast
22. Björktrast
23. Bofink
24. Bergfink
25. Mindre flugsnappare
26. Ortolansparv
27. Härfågel
28. Biätare
29. Blåkråka
30. Gluttsnäppa
31. Skogssnäppa
32. Drillsnäppa
33. Trädlärka
34. Kornknarr
35. Kärrsångare
36. Rörsångare
37. Gräshoppsångare
38. Svart stork
39. Lundsångare

### D2004_01 – Nämn ett havsdjur som visas i ett akvarium i Norden eller Baltikum.
Granice: Fisk och andra havslevande djur i offentliga akvarier i regionen; sjöfåglar, pingviner och däggdjur räknas inte.
Osnovni popis: Haj; Clownfisk; Sjöstjärna; Rocka; Bläckfisk; Sjöhäst; Manet; Torsk; Hummer; Krabba; Lax; Sjöborre; Havsanemon; Sjönål
Novi:
1. Sill
2. Makrill
3. Krabbtaska
4. Räka
5. Strandkrabba
6. Eremitkräfta
7. Ål
8. Havskatt
9. Marulk
10. Stenbit
11. Plattfisk
12. Blåmussla
13. Mussla
14. Ostron
15. Fönstermanet
16. Brännmanet
17. Blåmanet
18. Hammarhaj
19. Blå kirurgfisk (paletkirurgfisk)
20. Muräna
21. Havssköldpadda
22. Spigg
23. Rödspätta
24. Flundra
25. Kolja
26. Havskräfta
27. Kräfta
28. Havsål
29. Tånglake
30. Rödfisk
31. Skrubbskädda
32. Sandskädda
33. Tångsnälla
34. Pilgrimsmussla
35. Snäcka
36. Sjögurka
37. Sjöpung
38. Tigerhaj
39. Svartspetshaj
40. Hundhaj
41. Pigghaj
42. Ängelfisk
43. Fjärilsfisk
44. Gul tang
45. Lejonfisk
46. Kofferfisk
47. Mantarocka
48. Havssvamp
49. Havsöring
50. Vitling
51. Sej
52. Tonfisk
53. Piggvar
54. Havsabborre
55. Nordhavsräka
56. Skärsnultra
57. Tobis
58. Havsborstmask
59. Havssnigel
60. Havstulpan
61. Sjöfjäder
62. Kompassmanet
63. Napoleonfisk
64. Kejsarängelfisk
65. Piggfisk
66. Ormstjärna
67. Trollhummer
68. Skäggtorsk
69. Gråsej
70. Lyr
71. Blåfenad tonfisk
72. Svärdfisk

### D2006_01 – Nämn en kattras.
Granice: Godkänt är vilken som helst erkänd kattras, även en som bara finns i ett enda land; vanliga katter utan rasnamn räknas inte.
Osnovni popis: Siamesisk; Persisk; Maine coon; Ragdoll; Brittisk korthår; Bengal; Sphynx; Skotsk veckoöra; Norsk skogskatt; Ryska blå; Birman; Manx; Burmesisk; Abessinier; Sibirisk katt; Devon rex; Cornish rex; Somalisk; Turkisk van; Turkisk angora; Chartreux; Bombay; Korat; Ocicat; Savannah; Havana brown
Novi:
1. American shorthair (amerikansk korthår)
2. Exotic shorthair (exotic)
3. Orientalisk korthår
4. Europeisk korthår
5. Egyptisk mau
6. Munchkin
7. Brittisk långhår
8. Tonkinesisk
9. Balinesisk
10. Himalaya
11. Snowshoe
12. Ragamuffin
13. Selkirk rex
14. American curl
15. Japansk bobtail
16. Pixiebob
17. Nebelung
18. Neva masquerade
19. Peterbald
20. Donskoy
21. LaPerm
22. Toyger
23. Singapura
24. Burmilla
25. Cymric
26. Thai
27. Javanesisk
28. Colourpoint
29. Skotsk rakörad
30. American bobtail
31. American wirehair
32. Kurilen bobtail
33. Arabian mau
34. Lykoi
35. Ukrainsk levkoy
36. Elf
37. Minskin
38. Napoleon
39. Highlander
40. Cheetoh
41. Safari
42. Sokoke
43. Serengeti
44. Chausie
45. Tiffanie
46. Asian
47. Ojos azules
48. Oriental longhair
49. Khao manee
50. Dwelf
51. Bambino
52. Skookum
53. Kinkalow
54. Karelsk bobtail

### D2102_01 – Nämn en vårblomma som blommar i trädgårdar eller på ängar i Norden eller Baltikum.
Granice: Blomman ska blomma på våren (ungefär mars till maj), antingen vild eller planterad; sommarblommor, buskar och träd räknas inte.
Osnovni popis: Snödroppe; Krokus; Tulpan; Påskilja; Blåsippa; Vitsippa; Gullviva; Hyacint; Liljekonvalj; Blåstjärna; Lungört; Marsviol; Druvhyacint
Novi:
1. Narciss
2. Vintergäck
3. Gulsippa
4. Svalört
5. Tussilago
6. Hästhov
7. Kabbleka
8. Maskros
9. Förgätmigej
10. Viol
11. Luktviol
12. Styvmorsviol
13. Penséer
14. Primula
15. Backsippa
16. Pärlhyacint
17. Smörblomma
18. Skogsviol
19. Vårärt
20. Gullpudra
21. Iris
22. Julros
23. Kungsängslilja
24. Kejsarkrona
25. Snöklocka
26. Nunneört
27. Vårstjärna
28. Dvärgiris

### D2103_01 – Nämn en giftig svamp som växer i skogen.
Granice: Svampar som är giftiga eller dödligt giftiga att äta; ätliga svampar och svampar utan känd giftverkan räknas inte.
Osnovni popis: Flugsvamp; Giftklubbsvamp; Vit flugsvamp; Pantersvamp; Giftspindling
Novi:
1. Toppig giftspindling (spetsig giftspindling)
2. Gifthätta
3. Svavelskivling (svavelhatt)
4. Spykremla
5. Vit trattskivling
6. Satansröksopp

### D2203_01 – Nämn en fysiker eller kemist från Norden eller Baltikum.
Granice: Personen ska vara främst känd för fysik eller kemi och ha verkat i ett land i regionen, även om hen senare arbetade utomlands. Politiker, läkare och uppfinnare utan vetenskaplig insats räknas inte.
Osnovni popis: Niels Bohr; Hans Christian Ørsted; Svante Arrhenius; Hannes Alfvén; Jöns Jacob Berzelius; Carl Wilhelm Scheele; Kristian Birkeland; Manne Siegbahn; Lars Onsager; Artturi Ilmari Virtanen; Wilhelm Ostwald; Ludvig Lorenz; Vilhelm Bjerknes; Odd Hassel; Gustaf Komppa
Novi:
1. Anders Ångström
2. Anders Celsius
3. Alfred Nobel
4. The Svedberg
5. Janne Rydberg
6. Lise Meitner
7. Ole Rømer
8. Ivar Giaever
9. Paul Walden
10. Johan Gadolin
11. Axel Fredrik Cronstedt
12. Torbern Bergman
13. Hans von Euler-Chelpin
14. Arne Tiselius
15. Oskar Klein
16. Aage Bohr
17. Søren Sørensen
18. Johan Kjeldahl
19. J. N. Brønsted
20. Victor Goldschmidt
21. Per Teodor Cleve
22. Lars Fredrik Nilson
23. Carl Gustaf Mosander
24. Nils Gabriel Sefström
25. Johan August Arfwedson
26. Ernst Öpik
27. Heinrich Lenz
28. Gustav Tammann
29. Bengt Edlén
30. Carl Benedicks
31. Ben Mottelson
32. Jens Skou
33. Martin Knudsen
34. Kaj Linderstrøm-Lang
35. Carl Størmer
36. Lars Vegard
37. Svein Rosseland
38. Teodor Grotthuss
39. Carl Schmidt

### D2306_01 – Nämn en apparat eller teknik för hemmet som blev vanlig i Norden och Baltikum efter 1945.
Granice: Gäller apparater och teknik i bostäder som blev vanliga efter 1945 i minst några av länderna; ej bilar, byggnader, tjänster eller uppfinningar som aldrig nådde vanliga hushåll.
Osnovni popis: Kylskåp; Tvättmaskin; Diskmaskin; Dammsugare; Mikrovågsugn; Television; Mobiltelefon; Dator; Smarttelefon; Frys; Videobandspelare; Brödrost; Kaffebryggare; Fjärrkontroll; Surfplatta; Värmepump; Robotdammsugare; Espressomaskin; Elvisp; Cd-spelare; Dvd-spelare; LED-lampa; Induktionshäll; Router
Novi:
1. Elspis (elektrisk spis)
2. Torktumlare
3. Vattenkokare
4. Hårtork (hårfön)
5. Elektrisk tandborste
6. Kyl-frys
7. Golvvärme
8. Centralvärme
9. Fjärrvärme
10. Kassettbandspelare
11. Stereoanläggning (stereo)
12. Digitalkamera
13. Spelkonsol (tv-spel)
14. Bredband
15. Wi-Fi (wifi)
16. Parabolantenn
17. Kabel-tv
18. Smart-tv
19. Smart högtalare
20. Smarta hem
21. Brandvarnare (rökdetektor)
22. Trådlös telefon
23. Telefonsvarare
24. Fax
25. Skrivare
26. Bärbar dator (laptop)
27. Solceller (solpaneler)
28. Robotgräsklippare
29. Smörgåsgrill
30. Våffeljärn
31. Brödmaskin
32. Matberedare
33. Stavmixer
34. Airfryer (varmluftsfritös)
35. Kaffekapselmaskin
36. Värmedyna
37. Frysbox
38. Torkskåp
39. Köksfläkt
40. Fläkt
41. Luftkonditionering
42. Elvärme
43. Radio
44. Bandspelare
45. Skivspelare
46. Hi-fi
47. Blu-ray-spelare
48. Videokamera
49. Satellitmottagare
50. Digitalbox
51. Smart termostat
52. Larm
53. Spisvakt
54. Sopkvarn
55. Elektrisk filt
56. Elektrisk gräsklippare
57. Elgrill
58. Slowcooker
59. Elektrisk rakapparat
60. Ugn
61. Äggkokare
62. Varmluftsugn
63. Kokplatta
64. Locktång
65. Plattång
66. Luftrenare
67. Luftfuktare
68. Elektroniskt dörrlås
69. Kolmonoxidvarnare
70. Kopiator
71. Ångkokare
72. Sous vide

### D2406_01 – Nämn djur som spelar huvudrollen i fabler från Norden och Baltikum.
Granice: Räknas djur som förekommer i fabler med en moral, oavsett om fabeln är skriven i Norden, Baltikum eller är en allmän Aesopisk fabel som berättas där; inte människor, mytiska väsen eller djur som bara förekommer i andra sammanhang.
Osnovni popis: Räv; Varg; Björn; Hare; Myra; Gräshoppa; Mus; Lejon; Kråka; Åsna; Uggla; Lamm; Hund; Sköldpadda; Tupp; Get; Oxe; Häst; Hjort
Novi:
1. Svan
2. Duva
3. Örn
4. Skata
5. Stork
6. Trana
7. Igelkott (igel)
8. Ekorre
9. Katt
10. Gris
11. Får
12. Groda
13. Orm
14. Höna
15. Gås
16. Påfågel
17. Spindel
18. Apa
19. Krabba
20. Grävling
21. Råtta
22. Vessla
23. Ko
24. Bock
25. Hök
26. Gam
27. Anka
28. Kyckling
29. Näktergal
30. Lärka
31. Gök
32. Sparv
33. Fluga
34. Bi
35. Humla
36. Elefant
37. Kamel
38. Tiger
39. Struts
40. Landsmus
41. Stadsmus
42. Älg
43. Ren
44. Utter
45. Bäver
46. Fisk
47. Gädda
48. Kräfta
49. Snigel
50. Mask
51. Mullvad
52. Vildsvin
53. Tjur
54. Ödla
55. Padda
56. Falk
57. Skalbagge
58. Mygga
59. Krokodil
60. Panter
61. Hyena
62. Skogsmus
63. Orre
64. Tjäder
65. Mård
66. Lodjur
67. Abborre
68. Sork
69. Kalv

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-NORD\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0101_02 – Nämn naturliga vattenfall i Norden och Baltikum.
Granice: Bara naturliga vattenfall. Inga dammar, fontäner, kanaler eller forsar utan tydligt fall.
Osnovni popis: Gullfoss; Dettifoss; Seljalandsfoss; Skógafoss; Goðafoss; Svartifoss; Njupeskär; Vettisfossen; Kjosfossen; Låtefossen; Ventas rumba; Háifoss; Hraunfossar; Ristafallet; Tännforsen; Jägala juga; Keila-Joa; Múlafossur
Novi:
1. Dynjandi (Fjallfoss)
2. Aldeyjarfoss
3. Hengifoss (Litlanesfoss)
4. Glymur
5. Öxarárfoss
6. Gljúfrabúi
7. Barnafoss
8. Gígjufoss
9. Vøringsfossen (Vöringsfossen)
10. Langfossen
11. Tvindefossen
12. Stalheimsfossen
13. Månafossen
14. Rjukanfossen
15. Steinsdalsfossen
16. De syv søstre (Syv søstre)
17. Mardalsfossen
18. Kjelfossen
19. Espelandsfossen
20. Hällingsåfallet
21. Döda fallet
22. Valaste juga (Valaste)
23. Abavas rumba
24. Fossá
25. Bøsdalafossur
26. Hjálparfoss
27. Faxi (Vatnsleysufoss)
28. Nøkkfossen

### K0103_04 – Nämn en ort i regionen vars namn betyder ny, t.ex. genom Ny-, Nye-, Nové-, Jaun- eller Uus-.
Granice: Namnet ska betyda ny på ett språk i regionen; inte bara att ordet ny förekommer i ett personnamn eller i en ortnamnsdel som betyder något annat.
Osnovni popis: Nyköping; Nyborg; Nynäshamn; Nykøbing; Nybro; Nystad; Nykvarn; Nykarleby; Nyslott; Naujoji Vilnia; Naujoji Akmenė; Jaunjelgava; Jaunpils
Novi:
1. Nysted
2. Nyker
3. Nykroppa
4. Nyhamnsläge
5. Nyland
6. Nyhem
7. Nykil
8. Nyhyttan
9. Ny-Ålesund (Ny Ålesund)
10. Nybergsund
11. Jaunmārupe
12. Jaunolaine
13. Jaunpiebalga
14. Jaunbērze
15. Naujamiestis
16. Uuemõisa
17. Uusküla
18. Nyfors
19. Nysätra

### K0104_01 – Nämn ett berg eller en bergstopp i Norden eller Baltikum.
Granice: Ett enskilt namngivet berg eller bergstopp som är känt eller högt. Inte bergskedjor, fjällområden eller glaciärer.
Osnovni popis: Kebnekaise; Galdhøpiggen; Snøhetta; Glittertind; Store Skagastølstind; Halti; Hvannadalshnúkur; Bárðarbunga; Hekla; Newtontoppen; Slættaratindur; Møllehøj; Suur Munamägi; Gaiziņkalns; Aukštojas
Novi:
1. Sarektjåkkå (Sarektjåkko)
2. Åreskutan
3. Helagsfjället
4. Sylarna
5. Städjan
6. Kinnekulle
7. Skuleberget
8. Dundret
9. Sulitjelma (Suliskongen)
10. Stetind
11. Romsdalshorn
12. Rondeslottet
13. Falketind
14. Gaustatoppen (Gaustatoppen)
15. Segla
16. Jiehkkevárri
17. Store Jægervasstind
18. Skåla
19. Herðubreið
20. Snæfell
21. Esja
22. Kirkjufell
23. Öræfajökull
24. Askja
25. Katla
26. Keilir
27. Baula
28. Súlur
29. Korvatunturi
30. Saana
31. Pallastunturi
32. Ounasvaara
33. Aavasaksa
34. Ukko-Koli (Koli)
35. Pyhätunturi
36. Emumägi
37. Juozapinė (Juozapinės kalnas)
38. Himmelbjerget
39. Ejer Bavnehøj
40. Yding Skovhøj
41. Perriertoppen
42. Skælingsfjall
43. Villingadalsfjall
44. Árnafjall

### K0104_02 – Nämn ett historiskt landskap, en landsdel eller en provins i Norden eller Baltikum.
Granice: Ett traditionellt, historiskt namngivet landskap, landsdel eller provins. Inte ett helt land, inte en nuvarande kommun eller stad.
Osnovni popis: Skåne; Jylland; Lappland; Gotland; Österbotten; Karelen; Kurland; Telemark; Savolax; Västerbotten; Livland; Semgallen; Samogitien
Novi:
1. Småland
2. Dalarna
3. Hälsingland
4. Härjedalen
5. Jämtland
6. Ångermanland
7. Medelpad
8. Norrbotten
9. Västergötland
10. Östergötland
11. Närke
12. Värmland
13. Dalsland
14. Bohuslän
15. Blekinge
16. Halland
17. Uppland
18. Södermanland
19. Västmanland
20. Öland
21. Gästrikland
22. Norrland
23. Svealand
24. Götaland
25. Trøndelag
26. Vestfold
27. Valdres
28. Hallingdal
29. Gudbrandsdalen
30. Finnmark
31. Troms
32. Salten
33. Helgeland
34. Nordmøre
35. Sunnmøre
36. Romsdal
37. Sogn
38. Hordaland
39. Vestlandet
40. Østlandet
41. Sørlandet
42. Nord-Norge
43. Himmerland
44. Vendsyssel
45. Sønderjylland
46. Fyn
47. Lolland
48. Djursland
49. Salling
50. Vestjylland
51. Nordjylland
52. Tavastland
53. Egentliga Finland
54. Nyland
55. Satakunta
56. Kajanaland
57. Åland
58. Södra Österbotten
59. Norra Karelen
60. Estland
61. Vironia
62. Ingermanland
63. Setomaa
64. Latgallen
65. Selonien
66. Aukštaitija (Övre Litauen)
67. Dzūkija
68. Suvalkija
69. Litauiska Minor

### K0104_03 – Nämn en officiellt skyddad nationalpark i Norden eller Baltikum.
Granice: Endast formellt utsedda nationalparker. Inte naturreservat, andra skyddsområden eller nationalparker utanför regionen.
Osnovni popis: Jotunheimen; Hardangervidda; Abisko; Sarek; Þingvellir; Vatnajökull; Lahemaa; Gauja; Lemmenjoki; Thy; Vadehavet; Gotska Sandön; Soomaa
Novi:
1. Padjelanta
2. Stora Sjöfallet
3. Muddus
4. Björnlandet
5. Fulufjället
6. Tyresta
7. Store Mosse
8. Söderåsen
9. Ängsö
10. Hamra
11. Skuleskogen
12. Haparanda skärgård
13. Norra Kvill
14. Tiveden
15. Blå Jungfrun
16. Stenshuvud
17. Dalby Söderskog
18. Sonfjället
19. Kosterhavet
20. Pieljekaise
21. Rondane
22. Dovrefjell (Dovrefjell-Sunndalsfjella)
23. Femundsmarka
24. Børgefjell
25. Saltfjellet-Svartisen
26. Reisa
27. Øvre Dividal
28. Stabbursdalen
29. Hallingskarvet
30. Folgefonna
31. Jostedalsbreen
32. Reinheimen
33. Breheimen
34. Ytre Hvaler
35. Nuuksio
36. Koli
37. Pallas-Yllästunturi
38. Urho Kekkonens nationalpark
39. Oulanka
40. Linnansaari
41. Seitseminen
42. Repovesi
43. Skärgårdshavet
44. Torronsuo
45. Karula
46. Matsalu
47. Vilsandi
48. Ķemeri
49. Slītere
50. Rāzna
51. Aukštaitija
52. Dzūkija
53. Žemaitija
54. Kuršių nerija (Kuriska näset)
55. Mols Bjerge
56. Skjoldungernes Land
57. Snæfellsjökull

### K0105_01 – Nämn en vintersportort eller skidort i Norden eller Baltikum.
Granice: Orter med skidbackar eller snösportanläggningar som turister åker till. Inte bara berg eller städer utan vintersportsanknytning.
Osnovni popis: Åre; Lillehammer; Hemsedal; Sälen; Levi; Trysil; Geilo; Hafjell; Voss; Ruka; Kuusamo; Vuokatti; Ylläs; Saariselkä; Idre Fjäll; Sigulda; Beitostølen; Riksgränsen; Bláfjöll; Hlíðarfjall; Pyhä; Vemdalen; Otepää; Gaustablikk
Novi:
1. Björkliden
2. Tärnaby (Hemavan)
3. Storlien
4. Funäsdalen
5. Ramundberget
6. Tandådalen
7. Hundfjället
8. Duved
9. Kläppen
10. Branäs
11. Romme Alpin
12. Isaberg
13. Fjätervålen
14. Dundret
15. Bydalen
16. Grönklitt
17. Kvitfjell
18. Myrkdalen
19. Hovden
20. Norefjell
21. Oppdal
22. Skeikampen
23. Sjusjøen
24. Sirdal
25. Oslo Vinterpark (Tryvann)
26. Bjorli
27. Rauland
28. Iso-Syöte
29. Salla
30. Tahko
31. Himos
32. Messilä
33. Olos
34. Kilpisjärvi
35. Koli
36. Siglufjörður
37. Dalvík
38. Ísafjörður
39. Skálafell
40. Oddsskarð
41. Stafdalur
42. Kuutsemäe
43. Kõrvemaa
44. Haanja
45. Kütiorg
46. Žagarkalns
47. Ozolkalns
48. Liepkalnis
49. Tornimäe

### K0105_03 – Nämn en känd strand eller vik i Norden eller Baltikum.
Granice: En namngiven strand, vik eller sandstrand. Inte hela städer, öar eller hamnar.
Osnovni popis: Reynisfjara; Diamond Beach; Grenen; Sandhammaren; Tylösand; Pärnu rand; Palanga strand; Sola strand; Apelviken; Vecāķi; Løkken Strand; Hietaniemi; Tjørnuvík
Novi:
1. Djúpalónssandur
2. Rauðasandur
3. Breiðavík
4. Nauthólsvík
5. Rubjerg Knude
6. Blokhus
7. Fanø Strand (Fanø)
8. Rømø
9. Bellevue Strand
10. Amager Strandpark
11. Hornbæk
12. Marielyst
13. Skagen Sønderstrand
14. Lønstrup
15. Henne Strand
16. Vejers Strand
17. Tisvildeleje
18. Falsterbo strand
19. Mölle
20. Skanör
21. Ribersborgsstranden
22. Mellbystrand
23. Böda sand
24. Tofta strand
25. Sudersand
26. Grönhögen
27. Hellestø
28. Haukeland strand
29. Sjøsanden
30. Ersfjordstranden
31. Uttakleiv
32. Kvalvika
33. Haukland
34. Yyteri
35. Kalajoki hiekkasärkät (Hiekkasärkät)
36. Aurinkolahti
37. Pihlajasaari
38. Pirita rand
39. Narva-Jõesuu
40. Valgeranna
41. Majori
42. Saulkrasti
43. Jaunķemeri
44. Nida
45. Juodkrantė
46. Šventoji
47. Karklė
48. Giruliai
49. Sandvík

### K0106_01 – Nämn en industristad eller gruvstad i Norden eller Baltikum, det vill säga en stad som främst är känd för tung industri eller gruvdrift.
Granice: Staden ska vara känd för stål, metaller, gruvor, kemi, olja, varv, cement eller aluminium. Storstadsregioner och allmänna städer utan tydlig industriprofil räknas inte.
Osnovni popis: Kiruna; Narvik; Aalborg; Sandviken; Borlänge; Falun; Mo i Rana; Skellefteå; Trollhättan; Oulu; Kemi; Narva; Liepāja; Ventspils; Akranes; Oxelösund; Västerås; Kokkola; Raahe; Outokumpu; Porsgrunn; Odda; Boliden; Jonava; Mažeikiai; Kohtla-Järve; Rjukan; Sillamäe; Reyðarfjörður
Novi:
1. Luleå
2. Gällivare
3. Malmberget
4. Hofors
5. Avesta
6. Hagfors
7. Ludvika
8. Fagersta
9. Södertälje
10. Lysekil
11. Örnsköldsvik
12. Sauda
13. Årdal
14. Høyanger
15. Sunndalsøra
16. Mosjøen
17. Røros
18. Kongsberg
19. Pori
20. Rauma
21. Harjavalta
22. Varkaus
23. Imatra
24. Kotka
25. Naantali
26. Porvoo
27. Esbjerg
28. Frederikshavn
29. Kalundborg
30. Fredericia
31. Kunda
32. Kiviõli
33. Akmenė
34. Kėdainiai
35. Olaine
36. Grängesberg
37. Kopparberg

### K0201_02 – Nämn ett län, fylke eller annan enhet på första nivån i ett land i regionen.
Granice: Enheter på första administrativa nivån i länder i regionen (län, fylke, regioner, maakond, apskritis, landsdelar). Kommuner, städer och stadsdelar räknas inte.
Osnovni popis: Stockholms län; Skåne län; Västra Götalands län; Gotlands län; Norrbottens län; Dalarnas län; Lappi; Uusimaa; Pirkanmaa; Østfold; Nordland; Rogaland; Region Hovedstaden; Region Nordjylland; Vidzeme; Kurzeme; Latgale; Vilniaus apskritis; Kauno apskritis; Klaipėdos apskritis; Harjumaa; Tartumaa; Pärnumaa; Ida-Virumaa
Novi:
1. Uppsala län
2. Södermanlands län
3. Östergötlands län
4. Jönköpings län
5. Kronobergs län
6. Kalmar län
7. Blekinge län
8. Hallands län
9. Värmlands län
10. Örebro län
11. Västmanlands län
12. Gävleborgs län
13. Västernorrlands län
14. Jämtlands län
15. Västerbottens län
16. Oslo
17. Akershus
18. Buskerud
19. Innlandet
20. Vestfold
21. Telemark
22. Agder
23. Vestland
24. Møre og Romsdal
25. Trøndelag
26. Troms
27. Finnmark
28. Region Sjælland
29. Region Syddanmark
30. Region Midtjylland
31. Varsinais-Suomi
32. Satakunta
33. Kanta-Häme
34. Päijät-Häme
35. Kymenlaakso
36. Etelä-Karjala
37. Etelä-Savo
38. Pohjois-Savo
39. Pohjois-Karjala
40. Keski-Suomi
41. Etelä-Pohjanmaa
42. Pohjanmaa
43. Keski-Pohjanmaa
44. Pohjois-Pohjanmaa
45. Kainuu
46. Åland
47. Hiiumaa
48. Läänemaa
49. Raplamaa
50. Saaremaa
51. Järvamaa
52. Lääne-Virumaa
53. Jõgevamaa
54. Viljandimaa
55. Valgamaa
56. Võrumaa
57. Põlvamaa
58. Zemgale
59. Alytaus apskritis
60. Marijampolės apskritis
61. Panevėžio apskritis
62. Šiaulių apskritis
63. Tauragės apskritis
64. Telšių apskritis
65. Utenos apskritis
66. Höfuðborgarsvæðið
67. Suðurnes
68. Vesturland
69. Vestfirðir
70. Norðurland vestra
71. Norðurland eystra
72. Austurland
73. Suðurland

### K0203_01 – Nämn en huvudstad i ett land utanför Europa som resenärer från Norden och Baltikum kan tänka sig att besöka.
Granice: Huvudstad (nationell huvudstad) i ett land i Asien, Afrika, Nordamerika, Sydamerika eller Oceanien. Inte delstats- eller provinshuvudstäder, inte största städer som inte är huvudstad (t.ex. New York, Sydney, Rio de Janeiro) och inte länder som tillhör Europa.
Osnovni popis: Washington D.C.; Ottawa; Mexico City; Buenos Aires; Brasília; Lima; Santiago; Bogotá; Havanna; Tokyo; Peking; Seoul; New Delhi; Bangkok; Hanoi; Manila; Jakarta; Kuala Lumpur; Singapore; Kathmandu; Teheran; Riyadh; Abu Dhabi; Kairo; Nairobi; Addis Abeba; Pretoria; Abuja; Kapstaden; Canberra; Wellington
Novi:
1. Ulan Bator (Ulaanbaatar)
2. Colombo
3. Sri Jayawardenepura Kotte
4. Kabul
5. Islamabad
6. Dhaka
7. Phnom Penh
8. Vientiane
9. Naypyidaw
10. Bandar Seri Begawan
11. Dili
12. Port Moresby
13. Suva
14. Doha
15. Muskat
16. Kuwait City
17. Manama
18. Bagdad
19. Damaskus
20. Amman
21. Beirut
22. Sanaa
23. Tasjkent
24. Astana
25. Bisjkek
26. Dusjanbe
27. Asjgabat
28. Thimphu
29. Malé
30. Pjongjang
31. Rabat
32. Alger
33. Tunis
34. Tripoli
35. Dakar
36. Accra
37. Luanda
38. Maputo
39. Harare
40. Lusaka
41. Windhoek
42. Gaborone
43. Antananarivo
44. Kampala
45. Dodoma
46. Kigali
47. Khartoum
48. Mogadishu
49. Kinshasa
50. Yaoundé
51. Bamako
52. Niamey
53. Ouagadougou
54. Conakry
55. Freetown
56. Monrovia
57. Lomé
58. Libreville
59. Port Louis
60. Caracas
61. Quito
62. La Paz
63. Sucre
64. Asunción
65. Montevideo
66. Panama City (Panamastad)
67. San José
68. Managua
69. Tegucigalpa
70. San Salvador
71. Guatemala City
72. Kingston
73. Santo Domingo
74. Port-au-Prince
75. Nassau
76. Georgetown
77. Paramaribo
78. Belmopan
79. Bridgetown

### K0301_01 – Nämn något man kan stöta på längs en lång motorvägsresa i Norden eller Baltikum
Granice: Fysiska objekt, platser eller situationer på eller vid vägen (t.ex. rastplats, bomstation). Inte vägnummer, bilmärken eller städer.
Osnovni popis: Rastplats; Bensinstation; Vägarbete; Kö; Älgskylt; Bomstation; Rondell; Färja; Hastighetskamera; Tunnel; Trafikljus; Parkering; Fartgupp; Gränskontroll; Renar på vägen; Vägkrog
Novi:
1. Avfart
2. Påfart
3. Viltstängsel
4. Vägräcke
5. Mitträcke (Vajerräcke)
6. Omkörningsfält
7. Vägren
8. Nödtelefon
9. Laddstation (Elbilsladdare)
10. Motell
11. Trafikolycka (Olycka)
12. Viltolycka
13. Utsiktsplats
14. Vägtull (Broavgift)
15. Plogbil
16. Informationstavla
17. Lastbilar
18. Husbilar
19. Husvagnar
20. Trafikkontroll
21. Polisbil
22. Ekodukt (Viltpassage)
23. Mötesfri väg
24. Bergskärning
25. Viadukt
26. Bro
27. Vägskäl
28. Vägskylt
29. Dimma
30. Halka

### K0301_02 – Nämn en namngiven vägtunnel i Norden eller Baltikum
Granice: Tunnel för bilar i ett av regionens länder, även under havet eller berg. Inte järnvägs- eller tunnelbanetunnlar och inte broar.
Osnovni popis: Lærdalstunneln; Oslofjordtunnelen; Ryfylketunnelen; Hvalfjarðargöng; Tingstadstunneln; Drogdentunneln; Vágatunnilin; Frøyatunnelen; Eiksundtunnelen; Vaðlaheiðargöng; Ólafsfjarðargöng; Héðinsfjarðargöng; Eysturoyartunnilin; Norðoyatunnilin; Sandoyartunnilin
Novi:
1. Gudvangatunnelen
2. Folgefonntunnelen
3. Nordkapptunnelen
4. Hitratunnelen
5. Atlanterhavstunnelen
6. Byfjordtunnelen
7. Bømlafjordtunnelen
8. Mastrafjordtunnelen (Rennfast)
9. Karmøytunnelen
10. Jondalstunnelen
11. Festningstunnelen
12. Operatunnelen
13. Bjørvikatunnelen
14. Ekebergtunnelen
15. Nygårdstunnelen
16. Fløyfjellstunnelen
17. Södra länken
18. Norra länken
19. Förbifart Stockholm
20. Söderledstunneln
21. Götatunneln
22. Marieholmstunneln
23. Gnistängstunneln
24. Rantatunneli (Rantatunneln)
25. Limfjordstunnelen
26. Guldborgsundtunnelen
27. Hvalbiartunnilin
28. Leirvíkstunnilin
29. Árnafjarðartunnilin
30. Kunoyartunnilin
31. Viðareiðistunnilin
32. Bolungarvíkurgöng
33. Strákagöng
34. Almannaskarðsgöng
35. Fáskrúðsfjarðargöng
36. Norðfjarðargöng
37. Múlagöng
38. Oddsskarðsgöng
39. Vestfjarðagöng
40. Dýrafjarðargöng

### K0303_01 – Nämn ett bilmärke som säljs eller tillverkas i Europa.
Granice: Personbilsmärken, inga modellnamn, lastbilar eller motorcyklar. Märket ska säljas eller ha tillverkats i Europa.
Osnovni popis: Volvo; Volkswagen; BMW; Mercedes-Benz; Audi; Toyota; Ford; Opel; Renault; Peugeot; Citroën; Škoda; SEAT; Fiat; Kia; Hyundai; Dacia; Tesla; Porsche; Saab; Lada; Mazda; Honda; Nissan; Suzuki; Mitsubishi; Subaru; Jaguar; Land Rover; Mini; Smart; Alfa Romeo; Lancia; Abarth; Ferrari; Lamborghini; Maserati; Bentley; Rolls-Royce; Aston Martin; Lotus; McLaren; Bugatti; Polestar; Cupra; Chevrolet; MG; BYD; DS; SsangYong; Genesis; Rover; Wartburg; Moskvitch; Zastava; Trabant; Koenigsegg
Novi:
1. Jeep
2. Dodge
3. Chrysler
4. Cadillac
5. Lexus
6. Infiniti
7. Isuzu
8. Daihatsu
9. Alpina
10. Morgan
11. Caterham
12. Tatra
13. Maybach
14. Pagani
15. Alpine
16. Lynk & Co
17. Zeekr
18. NIO
19. Xpeng
20. Fisker
21. Rimac
22. Lincoln
23. Austin
24. Triumph
25. Talbot
26. Simca
27. DKW
28. NSU
29. Borgward
30. DAF
31. Spyker
32. Donkervoort
33. Datsun
34. Daewoo
35. Omoda
36. Jaecoo
37. Great Wall
38. Ora
39. Lucid
40. Volga
41. GAZ
42. UAZ
43. Yugo

### K0303_02 – Nämn ett trafikbrott eller körfel som kan ge böter eller att polisen stoppar föraren.
Granice: Brott och körfel av föraren själv som kan leda till böter, anmälan eller att bilen stoppas. Inga straffbelopp, inga påföljder och inga fel av cyklister eller fotgängare.
Osnovni popis: Hastighetsöverträdelse; Rattfylleri; Användning av mobiltelefon under körning; Att inte använda säkerhetsbälte; Att köra mot rött ljus; Felparkering; Att köra utan körkort; Att inte stanna vid stopplikt; Brott mot väjningsplikt; Att köra fel väg på enkelriktad gata; Olaglig omkörning; Att köra för nära bilen framför; Att köra med släckta eller trasiga lampor; Körning under narkotikapåverkan; Att låta barn åka utan bilbarnstol; Att inte blinka vid körfältsbyte; Att köra över heldragen linje; Att köra utan giltig besiktning; Att köra utan trafikförsäkring; Att ha bildskärm synlig för föraren; Överlast eller för många passagerare
Novi:
1. Att köra i busskörfält
2. Att köra på cykelbana
3. Att inte lämna företräde åt gående
4. Att köra utan vinterdäck
5. Att köra med för lite mönsterdjup
6. Att köra utan registreringsskyltar
7. Att smita från olycksplats
8. Att inte stanna för polis
9. Att köra med indraget körkort
10. Att köra med snö på taket
11. Att inte lämna plats åt utryckningsfordon
12. Att vända på motorväg
13. Att köra på vägrenen
14. Att köra med osäkrad last
15. Att köra för långsamt
16. Att köra på gångbana
17. Att parkera på handikapplats
18. Att stanna på övergångsställe
19. Att köra över hastighetsbegränsning vid vägarbete
20. Att köra med trasig bromsutrustning

### K0304_01 – Nämn något man gör eller hittar i en flygplatsterminal i Norden eller Baltikum.
Granice: Steg på resan eller platser och saker inne i terminalen. Inte flygplatsnamn, flygbolag eller städer.
Osnovni popis: Incheckning; Säkerhetskontroll; Gate; Boardingkort; Passkontroll; Bagageband; Tullfri butik; Avgångstavla; Toalett; Restaurang; Tull; Ankomsthall; Bankomat; Självincheckningsautomat; Hittegods; Lounge; Bagagevagn; Rulltrappa; Hiss; Taxihållplats; Biluthyrning; Skötrum; Flygbuss; Bagageförvaring; Apotek
Novi:
1. Bagageinlämning
2. Informationsdisk
3. Väntsal
4. Café
5. Växelkontor
6. Laddstation
7. Transitområde
8. Omstigning
9. Bönerum
10. Lekområde
11. Rullstolsassistans
12. Biljettautomat
13. Bagagekontroll
14. Kroppsskanner
15. Vätskekontroll
16. Duschar
17. Wifi (Gratis wifi)
18. Köpa kaffe
19. Skriva ut boardingkort
20. Fotografera

### K0304_02 – Nämn ett flygplansmärke eller en flygplansmodell som används för passagerartrafik över Norden eller Baltikum.
Granice: Civila passagerarflygplan och deras tillverkare. Inte militära flygplan, flygbolag eller historiska veteranflygplan.
Osnovni popis: Boeing 737; Airbus A320; Boeing 787; Airbus A321; Boeing 777; Airbus A350; Airbus A330; Airbus A319; Airbus A220; Boeing 757; Boeing 767; Boeing 747; Embraer E190; ATR 72; De Havilland Dash 8; McDonnell Douglas MD-80; Saab 340
Novi:
1. Boeing 737 MAX
2. Boeing 737-800
3. Airbus A320neo
4. Airbus A321neo
5. Airbus A330neo
6. Airbus A340
7. Airbus A380
8. Airbus A310
9. Airbus A300
10. Airbus A318
11. Boeing 717
12. Boeing 727
13. Boeing 777X
14. Boeing 747-8
15. McDonnell Douglas MD-11
16. McDonnell Douglas DC-9
17. Bombardier CRJ
18. CRJ-900
19. Embraer E175
20. Embraer E195
21. Embraer E195-E2
22. Embraer ERJ-145
23. Fokker 50
24. Fokker 70
25. Fokker 100
26. Fokker F28
27. Dash 8 Q400
28. BAe 146
29. Avro RJ
30. Sukhoi Superjet
31. Tupolev Tu-154
32. Ilyushin Il-96
33. Cessna Caravan
34. Dornier 328
35. Britten-Norman Islander
36. Twin Otter
37. Beechcraft 1900
38. Jetstream 31
39. Concorde
40. Comac C919

### K0305_01 – Nämn något man brukar göra medan man åker buss, spårvagn eller tunnelbana.
Granice: Vardagliga aktiviteter som resenärer gör under själva resan; inte biljetter, bolag, hållplatser eller regler.
Osnovni popis: Läsa; Titta i mobilen; Lyssna på musik; Sova; Titta ut genom fönstret; Prata i telefon; Sms:a; Spela spel i mobilen; Ta en selfie; Ge plats åt äldre; Hålla i stången; Äta; Dricka kaffe; Plugga; Jobba på laptop; Lösa korsord; Lyssna på podcast; Titta på folk; Läsa gratistidning; Kolla linjekartan; Sticka; Meditera
Novi:
1. Skriva
2. Titta på film
3. Titta på serier
4. Chatta
5. Scrolla sociala medier
6. Läsa e-bok
7. Läsa nyheter
8. Skicka meddelanden
9. Vila
10. Blunda
11. Planera resan
12. Kolla tidtabell
13. Ta ett foto
14. Dagdrömma
15. Tänka
16. Prata med grannen
17. Lyssna på ljudbok
18. Stå upp
19. Trycka på stoppknappen
20. Blippa kort
21. Äta frukt
22. Äta mackor
23. Dricka vatten
24. Sminka sig
25. Skriva dagbok
26. Göra läxor
27. Ladda mobilen
28. Titta på reklam
29. Åka åksjuk

### K0306_01 – Nämn en del av ett fartyg.
Granice: Valfri del av ett fartyg, inuti eller utanför. Inte hela båttyper, fartygsnamn eller utrustning som inte sitter på fartyget.
Osnovni popis: Roder; Propeller; Köl; Bog; Akter; Däck; Mast; Ankare; Ankarkedja; Relingen; Skrov; Skorsten; Kajuta; Bryggan; Lucka; Segel; Vinsch; Pollare; Lastrum; Roderkult; Bilgen; Galjonsbild
Novi:
1. Stäv
2. Förstäv
3. Akterstäv
4. Bogspröt
5. Bogpropeller
6. Bogvisir
7. Maskinrum
8. Skott
9. Livbåt
10. Livflotte
11. Fallrep
12. Styrbord
13. Babord
14. Vattenlinje
15. Däckshus
16. Radarmast
17. Navigationsljus
18. Flaggstång
19. Klys
20. Ankarspel
21. Bildäck
22. Fördäck
23. Akterdäck
24. Sunddäck
25. Salong
26. Pentry
27. Ramp
28. Bom
29. Rigg
30. Ballasttank
31. Kölsvin
32. Spant
33. Bordläggning
34. Kommandobrygga
35. Kompass
36. Styrhytt
37. Ratt
38. Koj
39. Masttopp
40. Lanterna

### K0402_02 – Nämn kanjoner, klyftor och grottor i Norden och Baltikum som besöks av turister.
Granice: Namngivna naturliga klyftor, kanjoner och grottor; konstgjorda tunnlar och gruvor räknas inte.
Osnovni popis: Ásbyrgi; Fjaðrárgljúfur; Stuðlagil; Gudbrandsjuvet; Raufarhólshellir; Þríhnúkagígur; Gūtmaņa ala; Piusa koopad; Vatnshellir; Víðgelmir; Surtshellir; Velna ala; Oulangan kanjoni; Kolugljúfur; Lofthellir
Novi:
1. Jökulsárgljúfur
2. Gjáin
3. Stefánshellir
4. Búri
5. Gjábakkahellir
6. Leiðarendi
7. Markarfljótsgljúfur
8. Lummelundagrottan
9. Korallgrottan
10. Silvergrottan
11. Hiidenportti
12. Korouoma
13. Taevaskoja
14. Gjógv
15. Grønligrotta
16. Setergrotta

### K0403_02 – Nämn en halvö, udde eller kap i Norden eller Baltikum.
Granice: Endast namngivna halvöar, uddar och kap; öar och hela länder räknas inte.
Osnovni popis: Nordkapp; Jylland; Skagen; Reykjanes; Hanko; Snæfellsnes; Kolkasrags; Varangerhalvøya; Nordkinn; Lista; Stadlandet; Sõrve; Falsterbonäset; Bjärehalvön; Porkkala; Noarootsi; Tahkuna
Novi:
1. Lindesnes
2. Kinnarodden
3. Knivskjellodden
4. Kullen
5. Kullahalvön
6. Listerlandet
7. Helgenæs
8. Djursland
9. Dyrhólaey
10. Langanes
11. Melrakkaslétta
12. Tröllaskagi
13. Látrabjarg
14. Garðskagi
15. Ingólfshöfði
16. Kõpu
17. Ristna
18. Põõsaspea
19. Pakri
20. Juminda
21. Purekkari
22. Pärispea
23. Viimsi
24. Mērsrags
25. Kuršių nerija (Kuriska näset)
26. Stevns Klint
27. Hanklit

### K0502_01 – Nämn en stad i Europa utanför Norden och Baltikum dit folk från regionen gärna reser på en weekend- eller storstadsresa.
Granice: Endast städer, inga länder. Städer i Norden och Baltikum räknas inte. Städer utanför Europa räknas inte.
Osnovni popis: Berlin; London; Paris; Amsterdam; Prag; Barcelona; Rom; Wien; Budapest; Venedig; Florens; Lissabon; Madrid; Dublin; Edinburgh; Hamburg; Bryssel; Krakow; Warszawa; Athen; Milano; München; Köln; Brygge; Salzburg; Porto; Dubrovnik; Palma; Neapel; Sevilla; Valencia; Málaga; Strasbourg; Lyon; Bratislava; Gdańsk; Ljubljana
Novi:
1. Bologna
2. Turin
3. Verona
4. Pisa
5. Genua
6. Bari
7. Palermo
8. Catania
9. Siena
10. Assisi
11. Nice
12. Marseille
13. Bordeaux
14. Toulouse
15. Cannes
16. Lille
17. Nantes
18. Antwerpen
19. Gent
20. Rotterdam
21. Haag
22. Utrecht
23. Frankfurt
24. Düsseldorf
25. Dresden
26. Leipzig
27. Stuttgart
28. Nürnberg
29. Heidelberg
30. Bremen
31. Hannover
32. Innsbruck
33. Graz
34. Zürich
35. Genève
36. Basel
37. Bern
38. Luzern
39. Lausanne
40. Zagreb
41. Split
42. Sarajevo
43. Belgrad
44. Sofia
45. Bukarest
46. Istanbul
47. Wrocław
48. Poznań
49. Katowice
50. Łódź
51. Lublin
52. Kiev
53. Lviv
54. Moskva
55. Sankt Petersburg
56. Kotor
57. Budva
58. Valletta
59. Larnaca
60. Paphos
61. Thessaloniki
62. Heraklion
63. Alicante
64. Benidorm
65. Granada
66. Bilbao
67. San Sebastián
68. Ibiza
69. Marbella
70. Torremolinos
71. Faro
72. Funchal
73. Cork
74. Galway
75. Belfast
76. Glasgow
77. Manchester
78. Liverpool
79. Cambridge
80. Oxford
81. Bath
82. Brighton
83. York
84. Bristol
85. Cardiff
86. Birmingham
87. Newcastle
88. Luxemburg
89. Monaco
90. Brno
91. Plzeň
92. Karlovy Vary
93. Český Krumlov
94. Szeged
95. Debrecen
96. Pécs
97. Maribor
98. Bled
99. Ohrid
100. Tirana
101. Skopje
102. Podgorica
103. Chișinău
104. Minsk
105. Plovdiv
106. Varna
107. Burgas
108. Mostar
109. Rijeka
110. Zadar
111. Pula
112. Hvar

### K0601_01 – Nämn ett handverktyg som man använder i trädgården eller på åkern utan motor.
Granice: Handdrivna verktyg för trädgård, odling eller slåtter. Inga motordrivna maskiner (t.ex. gräsklippare, motorsåg, jordfräs).
Osnovni popis: Spade; Kratta; Hacka; Vattenkanna; Sekatör; Grensåg; Grepgaffel; Planteringsspade; Ogräsjärn; Häcksax; Skära; Lie; Plantdibbel; Handspruta
Novi:
1. Skyffel
2. Lövräfsa
3. Handkultivator
4. Kantskärare
5. Gödselgaffel
6. Grävgaffel
7. Spett
8. Ogräsrivare
9. Dikesspade
10. Torvspade
11. Skottkärra
12. Jordborr
13. Handgräsklippare
14. Hötjuga
15. Gräsklippare utan motor
16. Skärkniv
17. Handplog
18. Kvistsax

### K0602_02 – Nämn en maskin eller ett fordon som används på en gård.
Granice: Traktorer, redskap och maskiner för jordbruk och djurhållning, t.ex. traktor eller skördetröska; inga handverktyg.
Osnovni popis: Traktor; Skördetröska; Plog; Harv; Gödselspridare; Slåttermaskin; Balpress; Såmaskin; Spruta; Frontlastare; Foderblandare; Mjölkningsrobot
Novi:
1. Fyrkantsbalspress
2. Rotorharv
3. Kultivator
4. Tallriksharv
5. Vält
6. Slaghack
7. Potatisupptagare
8. Potatissättare
9. Sockerbetsupptagare
10. Ensilagevagn
11. Självlastande vagn
12. Vändare
13. Slåtterkross
14. Strängläggare
15. Höräfsa
16. Traktorvagn
17. Gödselvagn
18. Mjölkmaskin
19. Mjölkningsanläggning
20. Gödselskrapa
21. Fodervagn
22. Jordfräs
23. Teleskoplastare
24. Hjullastare
25. Hackslåtter

### K0603_01 – Nämn ett isolerings- eller tätningsmaterial som används i hus i Norden eller Baltikum.
Granice: Material i byggnader som håller ute kyla, värme, ljud eller fukt; inte hela konstruktioner, verktyg eller varumärken.
Osnovni popis: Mineralull; Cellplast; Plastfolie; Cellulosaisolering; Extruderad cellplast; Polyuretanskum; Lecakulor; Bitumen; Korkisolering; Träfiberskiva; Hampaisolering; Fårull; EPDM-duk; Halmballar; Cellglas; Perlit; Vermikulit
Novi:
1. Sågspån
2. Kutterspån
3. Torv
4. Mossa
5. Näver
6. Linisolering
7. Träull
8. PIR-skiva
9. Fenolskum
10. Aerogel
11. Skumglas
12. Vindskyddsskiva
13. Tätningslist
14. Takpapp
15. Reflekterande folie
16. Lecablock
17. Lerhalm
18. Torvmull

### K0603_02 – Nämn ett lim, spackel eller fogmassa som används vid bygge och renovering i Norden eller Baltikum.
Granice: Produkt eller ämne som används för att limma, fylla igen springor eller täta i bygg och renovering; inte verktyg eller färg.
Osnovni popis: Spackel; Silikon; Fogmassa; Murbruk; Cement; Vitlim; Byggfix; Montageskum; Kakellim; Fönsterkitt; Akrylfog; Gips; Kompriband; Epoxilim; PU-lim; Tjära; Lerbruk
Novi:
1. Trälim
2. Konstruktionslim
3. Foglim
4. Kontaktlim
5. Tvåkomponentslim
6. Parkettlim
7. Mattlim
8. Tapetklister
9. Klister
10. Ytspackel
11. Gipsspackel
12. Lättspackel
13. Träspackel
14. Flytspackel
15. Avjämningsmassa
16. Våtrumsfog
17. Fogskum
18. Kalkbruk
19. Kalkputs
20. Putsbruk
21. Betongspackel
22. Gipslim
23. Byggklister
24. Linoljekitt
25. Fogsand
26. Tätningsmassa
27. MS-polymer
28. Brandfog
29. Brandskum
30. Reparationsspackel
31. Kalkspackel
32. Sekundlim
33. Bitumenlim
34. Skarvlim
35. Cyanoakrylat

### K0604_01 – Nämn en del av en dörr eller ett fönster, t.ex. ett beslag eller en karm.
Granice: Delar som sitter på eller i dörrar och fönster, t.ex. beslag, handtag och lås. Inte hela dörrar eller fönster och inte sådant som bara står bredvid dem.
Osnovni popis: gångjärn; handtag; lås; tröskel; dörrknopp; låscylinder; dörrstängare; dörrkedja; fönsterhandtag; karm; slutbleck; spärr; spion; brevinkast
Novi:
1. Dörrblad
2. Dörrvred
3. Dörrfoder
4. Fönsterfoder
5. Fönsterbåge
6. Spröjs
7. Isolerglas
8. Droppbleck
9. Fönsterbleck
10. Spanjolett
11. Tätningslist
12. Regel
13. Slutstycke
14. Dörrkikare
15. Dörrpump
16. Hasp
17. Gångjärnsstift
18. Glasruta
19. Rosett
20. Låshus
21. Beslag
22. Fönsterlås
23. Fönsterspärr
24. Dörrtätning
25. Fönsterbräda
26. Dörrfals

### K0605_01 – Nämn ett stort konstbygge eller en anläggning för väg- eller järnvägstrafik, till exempel en bro, tunnel eller damm.
Granice: Enskilda hus, fordon och maskiner räknas inte. Bara större anläggningar som ingår i vägnät eller transportsystem.
Osnovni popis: Bro; Tunnel; Väg; Damm; Motorväg; Kanal; Viadukt; Hängbro; Rondell; Sluss; Järnvägsbro; Pontonbro; Isväg
Novi:
1. Järnväg
2. Spår
3. Bangård
4. Rangerbangård
5. Plankorsning
6. Planskild korsning
7. Trafikplats
8. Järnvägstunnel
9. Snedkabelbro
10. Bågbro
11. Lyftbro
12. Svängbro
13. Öppningsbar bro
14. Tunnelbana
15. Godsterminal
16. Bussterminal
17. Station
18. Cykelbro
19. Ekodukt
20. Sänktunnel
21. Vägport
22. Banvall
23. Fackverksbro
24. Valvbro
25. Vägbro
26. Tågstation
27. Parkeringshus
28. Hamn
29. Landfäste

### K0605_02 – Nämn en typ av byggnad efter användning eller form, till exempel hus, kyrka eller fabrik.
Granice: Byggnadstyp som beskriver vad huset används till eller hur det ser ut. Inte ett enskilt namngivet hus och inte ett byggnadsmaterial.
Osnovni popis: Kyrka; Hus; Fabrik; Skola; Sjukhus; Slott; Kontorshus; Bibliotek; Hotell; Garage; Stuga; Bastu; Ladugård; Lagerhall; Fyr; Moské; Stavkyrka
Novi:
1. Villa
2. Radhus
3. Parhus
4. Flerbostadshus
5. Höghus
6. Skyskrapa
7. Hyreshus
8. Torp
9. Bondgård
10. Herrgård
11. Sommarstuga
12. Kåta
13. Stall
14. Redskapsbod
15. Förråd
16. Carport
17. Växthus
18. Kapell
19. Katedral
20. Domkyrka
21. Synagoga
22. Tempel
23. Kloster
24. Museum
25. Teater
26. Biograf
27. Konserthus
28. Opera
29. Stadion
30. Idrottshall
31. Simhall
32. Badhus
33. Stadshus
34. Polisstation
35. Brandstation
36. Järnvägsstation
37. Köpcentrum
38. Varuhus
39. Butik
40. Restaurang
41. Café
42. Pub
43. Vandrarhem
44. Pensionat
45. Förskola
46. Universitet
47. Gymnasium
48. Vårdcentral
49. Äldreboende
50. Fängelse
51. Domstol
52. Ambassad
53. Fästning
54. Torn
55. Vattentorn
56. Kvarn
57. Väderkvarn
58. Smedja
59. Verkstad
60. Bryggeri
61. Sågverk
62. Magasin
63. Bank
64. Kraftverk
65. Kärnkraftverk
66. Observatorium
67. Arkiv

### K0606_01 – Nämn en färg som man ofta målar väggar med i bostäder.
Granice: Vanliga färgnamn eller nyanser för väggfärg i hem. Inga märkesnamn, inga glans- eller typbeteckningar (matt, blank) och inga färger som bara gäller konst eller bilar.
Osnovni popis: Vit; Grå; Beige; Gul; Blå; Grön; Ljusgrön; Krämvit; Kalkvit; Ockra; Terrakotta; Rosa; Lila; Svart; Salvia
Novi:
1. Benvit
2. Gråbeige
3. Greige
4. Ljusgrå
5. Mörkgrå
6. Blågrå
7. Dammig rosa
8. Persika
9. Aprikos
10. Smörgul
11. Ljusgul
12. Senapsgul
13. Mintgrön
14. Olivgrön
15. Mossgrön
16. Ljusblå
17. Himmelsblå
18. Marinblå
19. Petrol
20. Turkos
21. Brun
22. Taupe
23. Sand
24. Elfenben
25. Röd
26. Vinröd
27. Orange
28. Lavendel
29. Mörkgrön
30. Grågrön
31. Gråblå
32. Antracit
33. Off-white (Offwhite)

### K0701_01 – Nämn hantverkare som kommer hem till en person för att reparera eller installera något i bostaden.
Granice: Yrken som arbetar på plats i bostaden med reparation eller installation; inte butiksyrken och inte bud eller leverans av varor.
Osnovni popis: Rörmokare; Elektriker; Snickare; Målare; Låssmed; Murare; Takläggare; Golvläggare; Kakelsättare; Glasmästare; Sotare; Vitvarureparatör; Tapetserare; Fönstermontör; Hissmontör
Novi:
1. Ventilationsmontör
2. Ställningsbyggare
3. Plåtslagare
4. Taktäckare
5. Fasadmålare
6. Kylmontör
7. Värmepumpsinstallatör
8. Solcellsinstallatör
9. Fiberinstallatör
10. Larminstallatör
11. Antennmontör
12. Brunnsborrare
13. Fastighetsskötare
14. Skadedjursbekämpare
15. Timmerman
16. Husmålare
17. Dörrmontör
18. Köksmontör
19. Isolerare
20. Gipsare
21. Putsare
22. Elmontör
23. Telefonmontör
24. Montör
25. Eldstadsmontör
26. Hantverkare
27. Byggarbetare
28. Betongarbetare
29. Städare

### K0702_01 – Nämn en vanlig sjukdom eller åkomma.
Granice: Vanliga sjukdomar och besvär som många människor får i Norden och Baltikum; inga ovanliga syndrom, inga sjukhusavdelningar och inga undersökningar.
Osnovni popis: Förkylning; Influensa; Magsjuka; Diabetes; Högt blodtryck; Astma; Hjärtinfarkt; Stroke; Depression; Huvudvärk; Ryggvärk; Cancer; Migrän; Allergi; Hösnuva; Eksem; Lunginflammation; Urinvägsinfektion; Blindtarmsinflammation; Gikt; Vattkoppor; Ångest; Sömnlöshet; Karies; Akne; Bihåleinflammation; Bronkit; Ischias; Mässling; Kikhosta; Sjösjuka; Skörbjugg
Novi:
1. Halsfluss
2. Öroninflammation
3. Förstoppning
4. Diarré
5. Hosta
6. Ont i halsen
7. Feber
8. Snuva
9. Njursten
10. Gallsten
11. Reumatism
12. Artros
13. Osteoporos
14. Fibromyalgi
15. Hjärtsvikt
16. Kärlkramp
17. Bråck
18. Hemorrojder
19. Magsår
20. Reflux
21. Halsbränna
22. IBS
23. Celiaki
24. Laktosintolerans
25. Covid-19
26. Borrelia
27. TBE
28. Scharlakansfeber
29. Röda hund
30. Påssjuka
31. Tuberkulos
32. Salmonella
33. Ögoninflammation
34. Tinnitus
35. Tandvärk
36. Parodontit
37. Utmattningssyndrom
38. Bipolär sjukdom
39. Schizofreni
40. ADHD
41. Autism
42. Demens
43. Alzheimers sjukdom
44. Parkinsons sjukdom
45. MS
46. Epilepsi
47. Hjärnskakning
48. Benbrott
49. Muskelbristning
50. Springknä
51. Tennisarmbåge
52. Frusen axel
53. Svampinfektion
54. Psoriasis
55. Nässelutslag
56. Vårtor
57. Skabb
58. Löss
59. KOL
60. Förmaksflimmer
61. Järnbrist
62. Fetma
63. Åksjuka
64. Kräksjuka
65. Blodbrist
66. Hepatit
67. HIV

### K0705_01 – Nämn ett sätt att betala eller sköta sina pengar som används i flera av länderna i regionen.
Granice: Betalsätt och betaltjänster (appar, kort, överföringar). Inte enskilda banker och inte valutor.
Osnovni popis: Swish; MobilePay; Vipps; Klarna; Kontanter; Bankkort; Kreditkort; Mastercard; Visa; Apple Pay; Google Pay; Faktura; Banköverföring; Revolut; Wise; PayPal; Autogiro; AvtaleGiro; Dankort; Siirto; Pangalink; Paysera
Novi:
1. Direktbetalning
2. Bankgiro
3. Plusgiro
4. E-faktura
5. Kontaktlös betalning
6. Mobilbetalning
7. Delbetalning
8. Postförskott
9. Internetbank
10. Samsung Pay
11. Trustly
12. Pivo
13. American Express
14. Maestro
15. SEPA-överföring
16. Presentkort
17. Qliro
18. Vipps MobilePay
19. Giro
20. Avbetalning
21. Kryptovaluta

### K0705_02 – Nämn en avdelning eller befattning i ett företag.
Granice: Avdelningar och jobbtitlar i ett företag. Inte ekonomi-, redovisnings- eller löneroller (de finns redan).
Osnovni popis: Personalavdelning; Försäljning; Säljare; Marknadsföring; Kundtjänst; IT-avdelning; VD; Inköp; Logistik; Produktion; Forskning och utveckling; Juridik; Kommunikation; Lager; Projektledare; Receptionist; Ingenjör; Kvalitetssäkring; Vaktmästare; Platschef
Novi:
1. Teknik
2. Support
3. Drift
4. Leverans
5. Transport
6. Rekrytering
7. Chef
8. Avdelningschef
9. Teamledare
10. Gruppchef
11. Verksamhetschef
12. Produktchef
13. Marknadschef
14. Försäljningschef
15. Säljchef
16. Inköpschef
17. Produktionschef
18. IT-chef
19. Teknikchef
20. Utvecklare
21. Programmerare
22. Systemutvecklare
23. Designer
24. Jurist
25. Kommunikatör
26. Presschef
27. Administratör
28. Assistent
29. Sekreterare
30. Praktikant
31. Konsult
32. Analytiker
33. Affärsutvecklare
34. Hållbarhetschef
35. Miljöansvarig
36. Säkerhetschef
37. Kvalitetschef
38. Driftschef
39. Kundansvarig
40. Kontaktcenter
41. Lagerarbetare
42. Chaufför
43. Montör
44. Operatör
45. Styrelseordförande

### K0706_01 – Nämn ett kreativt yrke inom design, konst, musik eller fotografi.
Granice: Yrken där man skapar bilder, ljud, formgivning eller musik; inte skådespelare, författare eller rent tekniska IT-yrken.
Osnovni popis: Fotograf; Målare; Konstnär; Musiker; Sångare; Kompositör; Dirigent; Grafisk designer; Modedesigner; Industridesigner; Inredningsarkitekt; Illustratör; Tecknare; Animatör; Filmfotograf; Ljudtekniker; DJ; Skulptör; Keramiker; Textilkonstnär; Glasblåsare; Tatuerare
Novi:
1. Webbdesigner
2. UX-designer
3. Spelgrafiker
4. 3D-artist
5. Motion designer
6. Filmklippare
7. Videograf
8. Scenograf
9. Kostymör
10. Ljusdesigner
11. Möbeldesigner
12. Smyckesdesigner
13. Guldsmed
14. Silversmed
15. Konsthantverkare
16. Gravör
17. Litograf
18. Mönsterdesigner
19. Stylist
20. Makeupartist
21. Arkitekt
22. Landskapsarkitekt
23. Pianist
24. Gitarrist
25. Trummis
26. Basist
27. Violinist
28. Cellist
29. Låtskrivare
30. Producent
31. Musikproducent
32. Ljudmixare
33. Körledare
34. Operasångare
35. Organist
36. Kapellmästare
37. Fotojournalist
38. Pressfotograf
39. Bröllopsfotograf
40. Reklamfotograf
41. Art director
42. Layoutare
43. Typograf
44. Rekvisitör

### K0706_02 – Nämn en filtyp som används på datorer eller mobiler.
Granice: Filformat eller filändelse, t.ex. bild, ljud, video, dokument eller program; inte mappar, webbadresser eller programnamn utan filformat.
Osnovni popis: PDF; JPG; PNG; GIF; MP3; MP4; WAV; FLAC; OGG; AAC; M4A; MOV; AVI; MKV; DOCX; DOC; XLSX; PPTX; TXT; RTF; ODT; CSV; HTML; XML; JSON; ZIP; RAR; 7Z; ISO; EXE; APK; ICS; GPX; EPUB
Novi:
1. BMP
2. TIFF (TIF)
3. SVG
4. WEBP
5. HEIC
6. RAW
7. PSD
8. AI
9. EPS
10. WMA
11. AIFF
12. MIDI
13. M4V
14. WMV
15. FLV
16. WEBM
17. MPEG (MPG)
18. 3GP
19. PPT
20. XLS
21. ODS
22. ODP
23. MD
24. LOG
25. INI
26. PHP
27. JS
28. CSS
29. PY
30. JAVA
31. DLL
32. BAT
33. SH
34. TAR
35. GZ
36. DMG
37. MSI
38. IPA
39. DEB
40. RPM
41. JAR
42. EML
43. KML
44. SQL
45. DB
46. SQLITE
47. BIN
48. IMG
49. TTF
50. OTF
51. WOFF
52. DWG
53. STL
54. OBJ
55. INDD
56. XCF
57. PAGES
58. NUMBERS
59. KEY
60. OPUS
61. AMR
62. VCF
63. TORRENT

### K0801_01 – Nämn en rätt som bakas eller steks i ugn i Norden eller Baltikum.
Granice: Endast färdiga rätter som tillagas i ugn; inga enskilda ingredienser, inga redskap och inga rätter som huvudsakligen kokas eller stekas i panna.
Osnovni popis: Lasagne; Pizza; Janssons frestelse; Potatisgratäng; Fiskgratäng; Ugnsstekt kyckling; Flæskesteg; Karjalanpiirakka; Lanttulaatikko; Kohupiimakook; Pīrāgi; Ugnsbakad lax; Äppelpaj; Lammstek
Novi:
1. Ugnspannkaka
2. Bakad potatis
3. Köttfärslimpa
4. Kåldolmar
5. Fläskpannkaka
6. Skinkgratäng
7. Pastagratäng
8. Makaronilåda
9. Maksalaatikko
10. Kalakukko
11. Rönttönen
12. Kardemummabullar
13. Kanelbullar
14. Semla
15. Prinsesstårta
16. Kladdkaka
17. Julskinka
18. Ribbe
19. Fiskegrateng
20. Krumkake
21. Kringle
22. Verivorst
23. Kugelis
24. Kibinai
25. Šakotis
26. Rúgbrauð
27. Lutfisk
28. Vetebröd
29. Wienerbrød
30. Fastelavnsbolle
31. Skolebrød
32. Gratinerad torsk
33. Leverpastej
34. Rågbröd

### K0801_02 – Nämn en mat eller dryck som man kan värma eller tillaga i mikrovågsugn i Norden eller Baltikum.
Granice: Endast livsmedel och drycker; inga föremål, redskap eller apparater.
Osnovni popis: Popcorn; Soppa; Mjölk; Kaffe; Gröt; Ris; Potatis; Pasta; Kakao; Vatten; Kycklingbröst; Broccoli; Smör; Mugg-kaka
Novi:
1. Välling
2. Korv
3. Falukorv
4. Köttbullar
5. Färdigrätt
6. Te
7. Glögg
8. Majs
9. Morötter
10. Spenat
11. Pannkakor
12. Matlåda
13. Rester
14. Fisk
15. Lasagne
16. Choklad
17. Ost
18. Honung
19. Ärtor
20. Bönor
21. Köttfärssås
22. Gryta
23. Blodpudding
24. Äppelmos

### K0802_01 – Nämn en mat som kokas eller sjuds i vatten.
Granice: Livsmedel som kokas eller sjuds i vatten; inte färdiga rätter med flera ingredienser, inte stekta, grillade eller bakade.
Osnovni popis: Potatis; Ägg; Ris; Spaghetti; Makaroner; Morot; Blomkål; Broccoli; Ärtor; Havregryn; Lax; Torsk; Bönor; Kräftor; Rödbetor; Kålrot; Vitkål
Novi:
1. Hummer
2. Krabba
3. Räkor
4. Blåmusslor
5. Skinka
6. Oxbringa
7. Salt kött
8. Fläsklägg
9. Gädda
10. Gös
11. Kolja
12. Sej
13. Hälleflundra
14. Majskolv
15. Sparris
16. Palsternacka
17. Rotselleri
18. Jordärtskocka
19. Brysselkål
20. Grönkål
21. Spenat
22. Nudlar
23. Risnudlar
24. Bulgur
25. Couscous
26. Quinoa
27. Linser
28. Kikärtor
29. Mannagryn
30. Gryn
31. Klimp
32. Kassler
33. Rödkål
34. Kycklingbröst
35. Dumplings
36. Tortellini
37. Gnocchi
38. Pölsa

### K0802_02 – Nämn en mat som steks i stekpanna.
Granice: Livsmedel (inte färdiga rätter) som steks i stekpanna; inte soppor, gratänger, bakverk eller bakade rätter.
Osnovni popis: Ägg; Pannkaka; Köttbullar; Korv; Potatis; Fläsk; Lever; Kotlett; Pannbiff; Kyckling; Lök; Lax; Champinjoner; Räkor; Strömming; Sik; Abborre
Novi:
1. Raggmunk
2. Rårakor
3. Skinka
4. Fläskfilé
5. Entrecôte
6. Oxfilé
7. Hamburgare
8. Hamburgerbiff
9. Fiskpinnar
10. Fiskfilé
11. Torsk
12. Rödspätta
13. Sej
14. Sill
15. Makrill
16. Gädda
17. Röding
18. Öring
19. Regnbåge
20. Gös
21. Schnitzel
22. Kalvschnitzel
23. Wienerschnitzel
24. Blodpudding
25. Falukorv
26. Prinskorv
27. Pölsa
28. Kantareller
29. Skogschampinjoner
30. Tofu
31. Halloumi
32. Ost
33. Omelett
34. Äggröra
35. Äggakaka
36. Banan
37. Äpple
38. Zucchini
39. Aubergine
40. Paprika
41. Vitlök
42. Purjolök
43. Kycklingfilé
44. Tacokött
45. Köttfärs
46. Isterband
47. Medisterpølse
48. Frikadeller
49. Kalvkött

### K0803_01 – Nämn en grönsak som man ofta odlar i en trädgård i Norden eller Baltikum.
Granice: Endast grönsaker i kulinarisk mening som odlas i en vanlig köksträdgård. Inte örter, bär, frukt eller nötter.
Osnovni popis: morot; potatis; lök; gurka; tomat; sallad; vitkål; rödkål; rödbeta; purjolök; brokoli; blomkål; spenat; ärta; böna; zucchini; kålrabbi; mangold; rädisa; palsternacka; kronärtskocka; majs; pumpa; selleri
Novi:
1. Vitlök
2. Sparris
3. Brysselkål
4. Grönkål
5. Svartkål
6. Savoykål
7. Kinakål
8. Salladslök
9. Schalottenlök
10. Rabarber
11. Jordärtskocka
12. Bladselleri
13. Persiljerot
14. Sockerärt
15. Brytböna
16. Bondböna
17. Isbergssallad
18. Romansallad
19. Rucola
20. Rättika
21. Paprika
22. Chili
23. Aubergine
24. Majrova
25. Rova
26. Svartrot
27. Cikoria
28. Endiv
29. Pak choi
30. Fänkål
31. Bladkål
32. Skärböna
33. Haricots verts

### K0805_01 – Nämn en vanlig syssla i hemmet som man gör regelbundet, dagligen, veckovis eller säsongsvis.
Granice: Endast återkommande sysslor i hemmet. Inte engångsarbeten, renoveringar, jobb utanför hemmet eller namn på rengöringsmedel och verktyg.
Osnovni popis: Diska; Dammsuga; Damma av; Sopa; Moppa golvet; Torka golvet; Tvätta; Hänga tvätt; Vika tvätten; Stryka; Städa badrummet; Städa köket; Bädda sängen; Byta lakan; Laga mat; Plocka undan; Slänga soporna; Källsortera; Torka av bordet; Rengöra ugnen; Rensa kylen; Putsa fönster; Klippa gräsmattan; Kratta löv; Skotta snö; Vattna krukväxterna; Lufta sängen; Bära in ved
Novi:
1. Städa vardagsrummet (städa vardagsrum)
2. Tvätta golvet (skura golvet)
3. Handla mat (handla)
4. Tömma diskmaskinen (plocka ur diskmaskinen)
5. Plocka in diskmaskinen (fylla diskmaskinen)
6. Starta tvättmaskinen (köra tvätt)
7. Byta handdukar
8. Mata husdjur (mata katten)
9. Rasta hunden (gå ut med hunden)
10. Städa hallen
11. Dammsuga bilen
12. Tömma papperskorgen
13. Byta kökshanddukar
14. Tvätta badrummet
15. Avfrosta frysen (avfrosta kylskåpet)
16. Rengöra kylskåpet
17. Tvätta gardiner
18. Sopa trappen
19. Skotta uppfarten (skotta trottoaren)
20. Eldning i kakelugnen (elda i kaminen)
21. Hugga ved
22. Rensa hängrännor
23. Städa källaren
24. Städa vinden
25. Byta påslakan
26. Planera middag (planera veckomenyn)
27. Betala räkningar
28. Rensa avloppet
29. Byta dammsugarpåse
30. Byta glödlampor
31. Tömma komposten
32. Lufta ut (vädra)
33. Vädra rummen
34. Städa balkongen
35. Städa trapphuset
36. Torka dammet
37. Rengöra spisen
38. Putsa spegeln
39. Städa skrivbordet
40. Byta kattsand
41. Rengöra kylen
42. Städa bilen
43. Torka av diskbänken
44. Torka av köksbänken (torka bänken)
45. Rengöra badkaret
46. Tvätta duschdraperiet
47. Städa garaget
48. Raka gräsmattan
49. Städa bastun (bastustädning)
50. Byta handduk
51. Städa toalettstolen
52. Pyssla med trädgården
53. Rensa ogräs (rensa rabatten)
54. Beskära häcken (klippa häcken)
55. Plocka upp leksaker
56. Tvätta bilen
57. Rengöra kaffebryggaren
58. Städa i barnrummet

### K0902_01 – Nämn ett köttstycke eller en styckningsdel av nöt, fläsk eller fågel som man kan köpa i butik i Norden eller Baltikum.
Granice: Endast namngivna stycken eller delar av nöt-, fläsk- eller fågelkött (t.ex. filé, karré). Inte korv, charkuteri, färdiga rätter, ben eller inälvor.
Osnovni popis: Entrecôte; Oxfilé; Fläskfilé; Fläskkotlett; Karré; Revben; Fläskbog; Fläskbuk; Ryggbiff; Rumpstek; Oxbringa; Oxsvans; Kycklingbröst; Kycklinglår; Kycklingklubba; Kycklingvinge; Kalkonbröst; Ankbröst; Gåsbröst
Novi:
1. Högrev
2. Fransyska
3. Innanlår
4. Ytterfilé
5. Flankstek
6. Chuck roll
7. Hamburgerrygg
8. Skinka
9. Nötfärs
10. Fläskfärs
11. Blandfärs
12. Kycklinghelfilé
13. Kycklingben
14. Kalkonlår
15. Ankconfit
16. Anklår
17. Sidfläsk
18. Sidfläsk med svål
19. Bacon
20. Sidfläskskivor
21. Kassler
22. Fläskytterfilé
23. Fläsklägg
24. Kotlettrad
25. Oxkind
26. Oxkött
27. Lövbiff
28. Tournedos
29. Biff
30. Antrikot
31. Nötbog
32. Rostbiff
33. Skank
34. Njure
35. Oxrulle
36. Grytbitar
37. Gulaschkött
38. Kalvfilé
39. Kalvkotlett
40. Kalvstek
41. Fläskkotlettrad

### K0904_01 – Nämn en frukt som säljs i matvarubutiker i Norden och Baltikum.
Granice: Bara hela, färska frukter som säljs som de är; ingen juice, sylt, torkad frukt eller konserv. Grönsaker som gurka, paprika och tomat räknas inte.
Osnovni popis: Banan; Äpple; Apelsin; Päron; Citron; Lime; Mandarin; Clementin; Grapefrukt; Pomelo; Kiwi; Mango; Ananas; Vattenmelon; Honungsmelon; Druvor; Jordgubbar; Hallon; Blåbär; Lingon; Björnbär; Körsbär; Plommon; Persika; Nektarin; Aprikos; Fikon; Dadlar; Granatäpple; Passionsfrukt; Tranbär; Avokado; Kokosnöt; Papaya; Kvitten
Novi:
1. Melon
2. Cantaloupemelon
3. Galiamelon
4. Röda vinbär
5. Svarta vinbär
6. Krusbär
7. Vinbär
8. Havtorn
9. Hjortron
10. Odon
11. Litchi
12. Physalis
13. Drakfrukt
14. Stjärnfrukt
15. Kaki
16. Sharon
17. Persimon
18. Guava
19. Kumquat
20. Blodapelsin
21. Satsuma
22. Rosa grapefrukt
23. Aroniabär
24. Smultron
25. Gröna druvor
26. Röda druvor
27. Kärnfria druvor
28. Jackfrukt
29. Rambutan
30. Mangostan
31. Nashi
32. Asiatiskt päron
33. Platt persika
34. Mirabeller
35. Reine Claude

### K0906_01 – Nämn ett salt snacks, till exempel chips eller nötter, som säljs i flera länder i regionen.
Granice: Chips, nötter, popcorn, kringlor och liknande salta snacks. Inte söta godis och inte choklad.
Osnovni popis: Potatischips; Pringles; Lay's; Doritos; Cheetos; Tortillachips; Popcorn; Cashewnötter; Pistagenötter; Mandlar; Ruffles; Saltkringlor
Novi:
1. Jordnötter
2. Saltade jordnötter
3. Salta nötter
4. Blandade nötter
5. Nötmix
6. Valnötter
7. Hasselnötter
8. Pekannötter
9. Paranötter
10. Macadamianötter
11. Solrosfrön
12. Pumpafrön
13. Ostbågar
14. Ostpop
15. Ostbollar
16. Ostkrokar
17. Rostade kikärtor
18. Rökt mandel
19. Salta pinnar
20. Saltstänger
21. Riskakor
22. Majschips
23. Grönsakschips
24. Pommes Frites chips
25. Pommes Chips
26. Tacochips
27. Salta kex
28. Cheez Doodles
29. Tuc
30. Ritz
31. Fläskskal
32. Salta kringlor
33. Havssalt chips
34. Kettle chips
35. Taffel
36. Estrella chips
37. Maarud
38. Kims
39. Taffel Ostepop
40. Chio
41. Bugles
42. Funyuns
43. Cheetos Puffs
44. Pom Bär
45. Pom Bears
46. Sourcream chips
47. Smartfood
48. Salt popcorn
49. Mikropopcorn
50. Rostade majskorn

### K0906_02 – Nämn ett godis som inte är choklad, till exempel tuggummi, lakrits eller karameller, som säljs i flera länder i regionen.
Granice: Tuggummi, karameller, lakrits, gelégodis, klubbor och hårda godisar. Ingen choklad och inga bakverk.
Osnovni popis: Tuggummi; Gummibjörnar; Lakrits; Vingummi; Karameller; Skittles; Chupa Chups; Klubbor; Mentos; Kola; Polkagris; Salmiakki
Novi:
1. Pastiller
2. Lakritsbåtar
3. Lakritspipor
4. Lakritsstänger
5. Saltlakrits
6. Dubbelsalt
7. Djungelvrål
8. Hallonlakrits
9. Gelehallon
10. Gelehjärtan
11. Geléråttor
12. Sura skor
13. Sura nappar
14. Sura pinnar
15. Skumgodis
16. Skumbananer
17. Skumtomtar
18. Marshmallows
19. Fruktkola
20. Kolakaramell
21. Fudge
22. Toffee
23. Nougat
24. Mintkarameller
25. Polo
26. Läkerol
27. Dumle
28. Ahlgrens bilar
29. Haribo Goldbears
30. Maoam
31. Fazer Tyrkisk Peber
32. Tyrkisk peber
33. Pepparmint
34. Hallonbåtar
35. Gott & blandat
36. Nappar
37. Napp
38. Lollipop
39. Hårdkokta karameller
40. Karamellkola
41. Lakritskonfekt
42. Lakritskarameller
43. Fisherman's Friend
44. Halstabletter
45. Ricola
46. Tuggummi Stimorol
47. Stimorol
48. Wrigley's
49. Extra
50. Airwaves
51. Orbit
52. Hubba Bubba
53. Bubblegum
54. Fazer Pastillit
55. Fazer Mynthon
56. Fazer Salmiakki
57. Marianne
58. Marianne-karamell
59. Jenkki
60. Leijona
61. Panda lakrits
62. Dronning
63. Katjes
64. Hallonstänger
65. Bonbon
66. Vingummi-ormar
67. Gummiormar
68. Gummisnoddar

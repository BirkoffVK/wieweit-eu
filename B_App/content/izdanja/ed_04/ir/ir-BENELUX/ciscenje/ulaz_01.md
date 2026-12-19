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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BENELUX\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0101_02 – Noem een bekend kanaal in de Benelux.
Granice: Telt: een kunstmatig kanaal of een gekanaliseerde waterweg in België, Luxemburg of Nederland. Geen natuurlijke rivieren, ook als die bevaarbaar zijn.
Osnovni popis: Noordzeekanaal; Albertkanaal; Amsterdam-Rijnkanaal; Nieuwe Waterweg; Kanaal Gent-Terneuzen; Zuid-Willemsvaart; Wilhelminakanaal; Julianakanaal; Kanaal Brussel-Charleroi; Merwedekanaal; Canal du Centre; Kanaal Bocholt-Herentals
Novi:
1. Twentekanaal
2. Maas-Waalkanaal
3. Eemskanaal
4. Van Starkenborghkanaal
5. Prinses Margrietkanaal
6. Lekkanaal
7. Kanaal door Zuid-Beveland
8. Kanaal door Walcheren
9. Noordhollandsch Kanaal (Groot Noordhollandsch Kanaal)
10. Máximakanaal (Maximakanaal)
11. Apeldoorns Kanaal
12. Overijssels Kanaal
13. Schelde-Rijnkanaal (Schelde-Rijnverbinding)
14. Van Harinxmakanaal
15. Kanaal Gent-Oostende (Gent-Oostendekanaal)
16. Boudewijnkanaal (Zeekanaal Brugge-Zeebrugge)
17. Leopoldkanaal
18. Schipdonkkanaal
19. Damse Vaart
20. Kanaal Plassendale-Nieuwpoort
21. Kanaal Ieper-IJzer
22. Kanaal Bossuit-Kortrijk
23. Kanaal Nimy-Blaton-Péronnes
24. Kanaal Pommeroeul-Condé
25. Zeekanaal Brussel-Schelde (Willebroekkanaal)
26. Kanaal Leuven-Dijle
27. Kanaal Dessel-Kwaadmechelen
28. Kanaal Dessel-Schoten
29. Kanaal Briegden-Neerharen
30. Canal historique du Centre

### K0103_01 – Noem een plaats in Benelux waarvan de naam het woord „Sint“, „Saint“ of „Sankt“ bevat.
Granice: Telt: dorpen, gemeenten en steden met Sint-, Saint- of Sankt- in de naam, in welke taal ook. Telt niet: plaatsen met een heilige in de naam zonder dat woord.
Osnovni popis: Sint-Niklaas; Sint-Truiden; Sint-Gillis-Waas; Sint-Katelijne-Waver; Sint-Michielsgestel; Sint-Oedenrode; Sint-Maartensdijk; Sint-Genesius-Rode; Sint-Martens-Latem; Saint-Hubert; Saint-Vith; Sint-Odiliënberg; Sint-Annaland; Sint-Pancras
Novi:
1. Sint-Pieters-Leeuw
2. Sint-Job-in-'t-Goor (Sint-Job)
3. Sint-Amands
4. Sint-Laureins
5. Sint-Lievens-Houtem
6. Sint-Gillis (Saint-Gilles)
7. Sint-Joost-ten-Node (Saint-Josse-ten-Noode)
8. Sint-Lambrechts-Woluwe (Woluwe-Saint-Lambert)
9. Sint-Pieters-Woluwe (Woluwe-Saint-Pierre)
10. Sint-Agatha-Berchem (Berchem-Sainte-Agathe)
11. Sint-Jans-Molenbeek (Molenbeek)
12. Sint-Kruis
13. Sint-Andries
14. Sint-Idesbald
15. Sint-Denijs-Westrem
16. Sint-Joris-Weert
17. Sint-Amandsberg
18. Sint-Martens-Lennik
19. Sint-Anna-Pede
20. Sint-Pieters-Kapelle
21. Sint-Eloois-Vijve
22. Sint-Anthonis (Sint Anthonis)
23. Sint Willebrord
24. Sint Jansklooster
25. Sint Nicolaasga
26. Sint Philipsland
27. Sint Jacobiparochie
28. Sint Annaparochie
29. Sint Joost
30. Sint Geertruid
31. Sint Jansteen
32. Sint-Maartensvlotbrug
33. Sint Agatha
34. Saint-Ghislain
35. Saint-Georges-sur-Meuse
36. Saint-Servais
37. Saint-Mard
38. Saint-Léger
39. Sint-Gillis-bij-Dendermonde

### K0103_02 – Noem een stad, gemeente of dorp in Benelux waarvan de naam het woord „nieuw“ of een vertaling daarvan bevat.
Granice: Telt: plaatsnamen waarin Nieuw-, Nieuwe-, Neu-, Neuf- of Neuve- voorkomt (Nederlands, Duits, Frans). Telt niet: plaatsen zonder dat woord in de naam, ook als ze nieuw zijn gesticht.
Osnovni popis: Nieuwegein; Nieuwpoort; Nieuwkoop; Nieuw-Amsterdam; Neufchâteau; Nieuwerkerk aan den IJssel; Nieuw-Vennep; Nieuw-Lekkerland; Nieuw-Loosdrecht; Nieuweschans; Nieuwolda
Novi:
1. Nieuwerkerken
2. Nieuwleusen
3. Nieuwlande
4. Nieuw-Bergen
5. Nieuw-Buinen
6. Nieuw-Weerdinge
7. Nieuwe Pekela
8. Nieuwe Niedorp
9. Nieuw-Beerta
10. Nieuwendijk
11. Nieuwland
12. Nieuwveen
13. Nieuwkuijk
14. Nieuwstadt
15. Nieuwerbrug
16. Nieuw-Vossemeer
17. Nieuwdorp
18. Nieuwe-Tonge
19. Nieuwehorne
20. Nieuwenhoorn
21. Nieuwkerken-Waas
22. Nieuwenrode
23. Nieuwrode
24. Nieuwmoer
25. Nieuwmunster
26. Nieuwkapelle
27. Nieuwenhove
28. Nieuw-Namen
29. Nieuw-Heeten
30. Neuve-Église (Nieuwkerke)
31. Neuville-en-Condroz
32. Neufvilles
33. Neu-Moresnet
34. Neudorf
35. Neunhausen

### K0104_03 – Noem een historische streek of provincie in Benelux.
Granice: Alleen traditionele, historische streeknamen of (historische) provincies in België, Nederland of Luxemburg; geen hele landen en geen moderne gemeenten.
Osnovni popis: Limburg; Brabant; Friesland; Veluwe; Kempen; Ardennen; Twente; Achterhoek; Zeeuws-Vlaanderen; Betuwe; Haspengouw; Westhoek; Gooi; Waasland; Pajottenland; Condroz; Hesbaye
Novi:
1. Hageland
2. Meetjesland
3. Vlaamse Ardennen
4. Voeren
5. Land van Herve (Pays de Herve)
6. Land van Aalst
7. Gaume (Gaumestreek)
8. Famenne
9. Fagne
10. Borinage
11. Hoge Venen (Hautes Fagnes)
12. Oostkantons (Oost-Belgische kantons)
13. Land van Overmaas
14. Salland
15. Kennemerland
16. Zaanstreek
17. West-Friesland
18. Kop van Noord-Holland
19. Groene Hart
20. Krimpenerwaard
21. Alblasserwaard
22. Hoeksche Waard
23. Land van Maas en Waal
24. Bommelerwaard
25. Peelland
26. De Peel (Peel)
27. Baronie van Breda
28. Land van Cuijk
29. Land van Ravenstein
30. Meijerij
31. Zuid-Limburg
32. Westerkwartier
33. Oldambt
34. Hondsrug
35. Gutland
36. Ösling (Oesling)
37. Minette
38. Moezelstreek
39. Müllerthal (Mullerthal)
40. Eislek
41. Zeeland
42. Holland
43. Gelderland
44. Overijssel
45. Drenthe
46. Groningen
47. Utrecht
48. Henegouwen
49. Namen
50. Vlaanderen
51. Graafschap Vlaanderen
52. Graafschap Holland
53. Land van Loon
54. Land van Heusden en Altena

### K0105_01 – Noem een badplaats of strandplaats aan de kust van België of Nederland.
Granice: Plaats aan de Noordzee met strand als belangrijkste toeristische functie. Geen grote steden zoals Amsterdam, Rotterdam of Antwerpen en geen eilanden.
Osnovni popis: Scheveningen; Oostende; Knokke-Heist; Blankenberge; Zandvoort; Noordwijk; De Panne; Nieuwpoort; Koksijde; Egmond aan Zee; Bergen aan Zee; Domburg; Hoek van Holland; Katwijk aan Zee; Callantsoog; Renesse; Bredene; Wenduine; Westende; Cadzand-Bad; Zoutelande
Novi:
1. Oostduinkerke
2. De Haan
3. Middelkerke
4. Zeebrugge
5. Duinbergen
6. Albertstrand
7. Het Zoute
8. Lombardsijde
9. Nieuwpoort-Bad
10. Sint-Idesbald
11. Raversijde
12. Mariakerke
13. Wijk aan Zee
14. Castricum aan Zee
15. Bloemendaal aan Zee
16. Kijkduin
17. Julianadorp aan Zee
18. Camperduin
19. Petten aan Zee
20. Ouddorp aan Zee
21. Westkapelle
22. Vrouwenpolder
23. Dishoek
24. Breskens
25. Groede
26. Nieuwvliet-Bad
27. Oostkapelle
28. Burgh-Haamstede
29. Haamstede
30. Ter Heijde
31. Rockanje
32. Oostvoorne
33. Ouddorp
34. Westenschouwen
35. Sint Maartenszee
36. Schoorl aan Zee
37. Kamperland
38. Nieuwvliet
39. Groote Keeten

### K0106_01 – Noem een industriestad in de Benelux waar zware industrie (staal, chemie, scheepsbouw) of kolenmijnbouw de economie lange tijd bepaalde.
Granice: Telt: stad (of gemeente) die bekend is om staalindustrie, chemie, zware productie of vroegere/huidige kolenmijnen. Telt niet: alleen havens zonder duidelijke zware industrie, en gewone handelssteden.
Osnovni popis: Charleroi; Luik; Heerlen; IJmuiden; Genk; Mons; Esch-sur-Alzette; Antwerpen; Rotterdam; Seraing; La Louvière; Kerkrade; Geleen; Terneuzen; Gent; Beringen; Differdange
Novi:
1. Zelzate
2. Tessenderlo
3. Vilvoorde
4. Tubize
5. Clabecq
6. Châtelet
7. Herstal
8. Flémalle
9. Ougrée
10. Marchienne-au-Pont
11. Montignies-sur-Sambre
12. Marcinelle
13. Courcelles
14. Jemappes
15. Quaregnon
16. Frameries
17. Boussu
18. Dour
19. Hornu
20. Cuesmes
21. Zolder
22. Eisden
23. Maasmechelen
24. Waterschei
25. Winterslag
26. Houthalen-Helchteren
27. Hoboken
28. Olen
29. Tertre
30. Dudelange (Düdelingen)
31. Schifflange (Schifflingen)
32. Rumelange (Rümelingen)
33. Rodange (Rodingen)
34. Belval
35. Kayl
36. Brunssum
37. Hoensbroek
38. Eygelshoven
39. Sittard
40. Delfzijl
41. Vlissingen
42. Schiedam
43. Vlaardingen
44. Moerdijk
45. Sas van Gent
46. Sluiskil
47. Maassluis
48. Rozenburg
49. Pernis
50. Botlek
51. Europoort
52. Beverwijk

### K0202_01 – Noem een bergpas in de Alpen die Benelux-reizigers kennen.
Granice: Benoemde weg over een bergpas in de Alpen (CH, IT, AT, FR); geen tunnel, geen berg, geen dorp.
Osnovni popis: Gotthardpas; Brennerpas; Simplonpas; Stelviopas; Grote Sint-Bernhardpas; Furkapas; Grimselpas; Galibierpas; Julierpas; Berninapas; San Bernardinopas; Klausenpas; Splügenpas; Albulapas; Mont-Cenispas; Iseranpas; Umbrailpas
Novi:
1. Col du Lautaret (Lautaretpas)
2. Col du Télégraphe
3. Col de la Croix de Fer (Croix de Fer)
4. Col d'Izoard (Izoardpas)
5. Col de la Bonette (Bonettepas)
6. Col de la Madeleine (Madeleinepas)
7. Col du Glandon
8. Col du Petit-Saint-Bernard (Kleine Sint-Bernhardpas)
9. Col de la Cayolle
10. Col d'Agnel
11. Col de Vars
12. Timmelsjoch
13. Reschenpas
14. Jaufenpas
15. Passo Pordoi (Pordoijoch)
16. Sellajoch (Passo Sella)
17. Grödnerjoch (Passo Gardena)
18. Passo Giau
19. Falzaregopas
20. Fedaiapas
21. Passo Campolongo
22. Passo Rolle
23. Passo Tonale (Tonalepas)
24. Gaviapas (Passo di Gavia)
25. Mortirolopas
26. Maloja (Malojapas)
27. Flüelapas
28. Ofenpas
29. Lukmanierpas
30. Oberalppas
31. Nufenenpas
32. Sustenpas
33. Col des Mosses
34. Col du Pillon
35. Col de la Forclaz
36. Großglockner Hochalpenstraße (Grossglockner)
37. Hochtor
38. Felbertauernstraße
39. Arlbergpas
40. Fernpas
41. Silvretta Hochalpenstraße
42. Radstädter Tauernpas
43. Semmeringpas
44. Plöckenpas
45. Col de Joux Plane
46. Col de l'Aravis
47. Col des Saisies
48. Col de la Colombière
49. Col de Turini
50. Tendapas (Col de Tende)
51. Col de Larche
52. Montgenèvre (Col de Montgenèvre)
53. Stallersattel
54. Hahntennjoch

### K0202_02 – Noem een bergdorp in de Alpen dat bij Benelux-toeristen bekend is.
Granice: Een dorp (geen grote stad) in de Alpen, bekend als skioord of wandelplaats; het mag in elk land van de Alpen liggen.
Osnovni popis: Zermatt; St. Moritz; Grindelwald; Gstaad; Verbier; Wengen; Mürren; Lauterbrunnen; Adelboden; Arosa; Sölden; Ischgl; Klosters; Saas-Fee; Engelberg; Andermatt; Pontresina; Leysin; Les Diablerets; Obergurgl
Novi:
1. Kitzbühel
2. Mayrhofen
3. Lech
4. Zürs
5. St. Anton am Arlberg (Sankt Anton)
6. Seefeld
7. Zell am See
8. Saalbach-Hinterglemm (Saalbach)
9. Obertauern
10. Alpbach
11. Neustift im Stubaital (Neustift)
12. Serfaus
13. Fiss
14. Kaprun
15. Ellmau
16. Söll
17. Westendorf
18. Kirchberg in Tirol (Kirchberg)
19. Fügen
20. Zell am Ziller
21. Heiligenblut
22. Flachau
23. Schladming
24. Ramsau am Dachstein
25. Chamonix
26. Les Deux Alpes
27. Val d'Isère
28. Tignes
29. Courchevel
30. Méribel
31. La Plagne
32. Les Arcs
33. Val Thorens
34. Les Menuires
35. Morzine
36. Avoriaz
37. Megève
38. Les Gets
39. La Clusaz
40. Le Grand-Bornand
41. Les Contamines
42. Alpe d'Huez
43. Serre Chevalier
44. Livigno
45. Cortina d'Ampezzo
46. Selva di Val Gardena (Wolkenstein)
47. Ortisei (St. Ulrich)
48. Corvara
49. Canazei
50. Madonna di Campiglio
51. Cervinia (Breuil-Cervinia)
52. Courmayeur
53. Bormio
54. Sestriere
55. Sulden
56. Schenna
57. Sexten
58. Davos
59. Flims
60. Laax
61. Lenzerheide
62. Crans-Montana
63. Champéry
64. Villars
65. Leukerbad
66. Fiesch
67. Bettmeralp
68. Riederalp
69. Kandersteg
70. Samnaun
71. Scuol
72. Zuoz
73. Sils Maria (Sils)
74. Silvaplana
75. Celerina
76. Lenk
77. Château-d'Œx
78. Nendaz
79. Veysonnaz
80. Champex
81. Ovronnaz
82. Alta Badia

### K0203_01 – Noem een hoofdstad van een land buiten Europa.
Granice: Telt: de hoofdstad (of officiële hoofdstad) van een onafhankelijk land dat geheel buiten Europa ligt. Telt niet: steden die geen hoofdstad zijn, en landen die deels in Europa liggen (zoals Turkije, Rusland, Georgië, Armenië, Azerbeidzjan en Cyprus).
Osnovni popis: Washington D.C.; Peking; Tokio; Ottawa; Canberra; Mexico-Stad; Buenos Aires; Brasília; Caïro; Nairobi; Kaapstad; Pretoria; New Delhi; Seoel; Bangkok; Jakarta; Manilla; Riyad; Teheran; Bagdad; Kaboel; Islamabad; Dhaka; Kathmandu; Lima; Bogotá; Santiago; Caracas; Havana; Rabat; Algiers; Tunis; Addis Abeba; Abuja; Accra; Dakar; Kinshasa; Luanda; Hanoi; Taipei; Pyongyang; Singapore; Kuala Lumpur; Doha; Abu Dhabi; Wellington; Nuku'alofa; Thimphu; Ouagadougou; Bandar Seri Begawan; Kingston; Panama-Stad; Santo Domingo; Montevideo; Asunción; Quito; La Paz; Ulaanbaatar; Astana; Tasjkent; Colombo; Male; Nassau; Port Moresby; Naypyidaw; Phnom Penh; Vientiane; Amman; Damascus; Beiroet; Koeweit; Manama; Muscat; Sanaa; Kigali; Lusaka; Harare; Maputo; Windhoek; Kampala; Niamey; Dodoma; Yamoussoukro; Conakry; Bamako; Tripoli; Khartoem
Novi:
1. Brazzaville
2. Libreville
3. Yaoundé
4. Bangui
5. N'Djamena
6. Lomé
7. Porto-Novo
8. Freetown
9. Monrovia
10. Banjul
11. Bissau
12. Praia
13. Nouakchott
14. Malabo
15. São Tomé
16. Gitega
17. Bujumbura
18. Djibouti
19. Asmara
20. Mogadishu
21. Juba
22. Gaborone
23. Maseru
24. Mbabane
25. Antananarivo
26. Port Louis
27. Victoria
28. Moroni
29. Lilongwe
30. Port Vila
31. Honiara
32. Suva
33. Apia
34. Funafuti
35. Tarawa
36. Majuro
37. Palikir
38. Ngerulmud
39. Dili
40. Sri Jayawardenepura Kotte
41. Bisjkek
42. Dushanbe
43. Asjgabat
44. Port-au-Prince
45. Belmopan
46. Guatemala-Stad
47. San Salvador
48. Tegucigalpa
49. Managua
50. San José
51. Georgetown
52. Paramaribo
53. Port of Spain
54. Bridgetown
55. Castries
56. Kingstown
57. Basseterre
58. Saint George's
59. Roseau

### K0301_02 – Noem bekende wegtunnels voor auto's in België, Nederland of Luxemburg.
Granice: Alleen benoemde tunnels voor wegverkeer in de Benelux; geen spoor-, metro- of voetgangerstunnels en geen tunnels buiten de regio.
Osnovni popis: Kennedytunnel; IJtunnel; Maastunnel; Westerscheldetunnel; Leopold II-tunnel; Liefkenshoektunnel; Waaltunnel; Coentunnel; Velsertunnel; Drechttunnel; Heinenoordtunnel; Beneluxtunnel
Novi:
1. Craeybeckxtunnel
2. Waaslandtunnel
3. Tijsmanstunnel
4. Louizatunnel
5. Belliardtunnel
6. Stuyvenbergtunnel
7. Tunnel Annie Cordy
8. Tunnel de Cointe
9. Tunnel de Kinkempois
10. Piet Heintunnel
11. Zeeburgertunnel
12. Schipholtunnel
13. Wijkertunnel
14. Sijtwendetunnel
15. Botlektunnel
16. Thomassentunnel
17. Hubertustunnel
18. Koningstunnel
19. Blankenburgtunnel
20. Gaasperdammertunnel
21. Tunnel Maastricht (A2-tunnel)
22. Tunnel Zoetermeer
23. Tunnel Rijnlandroute (Rijnlandroutetunnel)
24. Tunnel Grouft
25. Tunnel Markusberg
26. Tunnel Gousselerberg
27. Tunnel Cessange

### K0302_01 – Noem een onderdeel van een trein dat je in Nederland, België of Luxemburg tegenkomt, binnen of buiten het rijtuig of de locomotief.
Granice: Telt elk onderdeel van een rijtuig of locomotief, binnen of buiten. Telt niet: spoor, perron, station of signalen langs de lijn.
Osnovni popis: pantograaf; wagondeur; raam; stoel; koplamp; bogie; koppeling; buffer; bagagerek; toilet; armleuning; hoofdsteun; voorruit; remschijf; instaptrede
Novi:
1. vloer
2. plafond
3. deurknop
4. handgreep
5. haltebel
6. noodrem
7. tractiemotor
8. wiel
9. as
10. wielstel
11. veer
12. schokdemper
13. remblok
14. compressor
15. cabine
16. bestuurdersstoel
17. dashboard
18. snelheidsmeter
19. toeter
20. tyfoon
21. achterlicht
22. ruitenwisser
23. spiegel
24. stoelleuning
25. airco
26. verwarming
27. verlichting
28. klaptafel
29. stopcontact
30. kapstok
31. afvalbak
32. informatiescherm
33. overgang
34. balg
35. brandblusser
36. fietsplek
37. rolstoelplaats
38. kinderwagenplek
39. noodhamer
40. conducteurshokje
41. treeplank
42. schuifdeur
43. transformator

### K0303_01 – Noem een automerk dat je in de Benelux veel tegenkomt.
Granice: Merken van personenauto's die in Europa verkocht of gebouwd worden; geen vrachtwagen-, motorfiets- of onderdelenmerken en geen modelnamen.
Osnovni popis: Volkswagen; Opel; Ford; Renault; Peugeot; Citroën; Toyota; Mercedes-Benz; BMW; Audi; Škoda; Seat; Fiat; Volvo; Kia; Hyundai; Tesla; Porsche; Dacia; Mazda; Honda; Nissan; Suzuki; Mini; Alfa Romeo; Smart; Jeep; Land Rover; Mitsubishi; DAF; Lancia; Subaru; Lexus; Cupra; MG; BYD; Spyker; Trabant
Novi:
1. Jaguar
2. Chevrolet
3. Chrysler
4. Dodge
5. Cadillac
6. Lincoln
7. Ferrari
8. Lamborghini
9. Maserati
10. Bentley
11. Rolls-Royce
12. Aston Martin
13. McLaren
14. Lotus
15. Saab
16. Lada
17. Daewoo
18. Daihatsu
19. Infiniti
20. Genesis
21. Polestar
22. Lynk & Co
23. SsangYong (KGM)
24. Abarth
25. DS
26. Alpine
27. Morgan
28. Tata
29. Isuzu
30. Pontiac
31. Austin
32. Simca
33. Talbot
34. Triumph
35. Bugatti
36. Koenigsegg
37. Pagani
38. Maybach
39. Fisker
40. NIO
41. XPeng
42. Zeekr
43. Ineos
44. Leapmotor
45. Aiways
46. VinFast
47. Donkervoort
48. Minerva
49. Wartburg

### K0303_02 – Noem een soort voertuig dat over de weg rijdt.
Granice: Soorten voertuigen die op de weg rijden, ook fiets en brommer; geen trein, tram, metro of schip en geen merknamen of concrete modellen.
Osnovni popis: auto; fiets; bus; vrachtwagen; motorfiets; bromfiets; bestelwagen; taxi; ambulance; brandweerwagen; politiewagen; vuilniswagen; camper; caravan; aanhanger; tractor; bakfiets; step; driewieler; quad; oplegger; tankwagen; motorcaravan; SUV; limousine; tuk-tuk; stoomwals
Novi:
1. snorfiets
2. speed pedelec
3. elektrische fiets (e-bike)
4. mountainbike
5. ligfiets
6. tandem
7. scootmobiel
8. rolstoel
9. elektrische step
10. skelter
11. stationwagen
12. cabriolet
13. minibus
14. lijnbus
15. trolleybus
16. dubbeldekker
17. pick-up
18. bedrijfswagen
19. kipper
20. betonmixer
21. kraanwagen
22. takelwagen
23. sleepwagen
24. dieplader
25. autotransporter
26. koelwagen
27. lijkwagen
28. brommobiel
29. bakwagen
30. vouwwagen
31. huifkar
32. koets
33. asfaltmachine
34. strooiwagen
35. veegwagen
36. sproeiwagen
37. bromscooter
38. motorscooter
39. brandweerladder

### K0304_01 – Noem een luchtvaartmaatschappij die passagiersvluchten van, naar of binnen België, Luxemburg of Nederland uitvoert.
Granice: Lijn- of chartervluchten met passagiers; ook lowcostmaatschappijen tellen mee. Vrachtmaatschappijen zonder passagiers tellen niet mee.
Osnovni popis: KLM; Brussels Airlines; Ryanair; easyJet; Transavia; TUI fly; Wizz Air; Lufthansa; Air France; British Airways; Eurowings; Vueling; Turkish Airlines; Emirates; Qatar Airways; Etihad; SAS; Swiss; Austrian; Delta; United; Iberia; TAP; Aer Lingus; LOT; Finnair; ITA Airways; Norwegian; Condor; Luxair; Corendon Dutch Airlines
Novi:
1. Air Belgium
2. Jetairfly
3. Sunclass
4. Aegean Airlines
5. Air Canada
6. Air India
7. Air Europa
8. Air Malta
9. airBaltic
10. American Airlines
11. Cathay Pacific
12. China Southern
13. Croatia Airlines
14. Egyptair
15. El Al
16. Ethiopian Airlines
17. Icelandair
18. Kenya Airways
19. Korean Air
20. Japan Airlines
21. ANA
22. Pegasus
23. Royal Air Maroc
24. Royal Jordanian
25. Singapore Airlines
26. South African Airways
27. Tunisair
28. Virgin Atlantic
29. Jet2
30. Smartwings
31. TUI Airways
32. Binter
33. Air Algérie
34. Saudia
35. Kuwait Airways
36. Air Serbia
37. Malaysia Airlines
38. Thai Airways
39. Volotea
40. KLM Cityhopper
41. Eurostar Air
42. LATAM
43. Air Transat
44. Qantas
45. Sundair

### K0304_02 – Noem een beroep of functie in de luchtvaart die je bij een vliegveld of vliegtuig tegenkomt, zoals bemanning, grondpersoneel of verkeersleiding.
Granice: Beroepen en functies die direct met vliegen of een luchthaven te maken hebben; geen vliegtuigbouwers, ontwerpers of administratieve functies op kantoor.
Osnovni popis: Piloot; Stewardess; Verkeersleider; Co-piloot; Vliegtuigmonteur; Grondpersoneel; Check-in medewerker; Beveiliger; Bagageafhandelaar; Brandweer luchthaven; Douanier; Vluchtdispatcher; Marshaller; Vogelbestrijder
Novi:
1. Purser
2. Boordsteward
3. Gezagvoerder (Kapitein)
4. Rampagent
5. Baliemedewerker
6. Gatemedewerker
7. Pushbackchauffeur
8. Follow-me-chauffeur
9. Bagagebelader
10. Vliegtuigtanker
11. Vliegtuigschoonmaker
12. Cateringmedewerker
13. Marechaussee
14. Grenswachter
15. Luchtvaartpolitie
16. Meteoroloog
17. Loadmaster
18. Loadcontroller
19. Vlieginstructeur
20. Testpiloot
21. Helikopterpiloot
22. Platformleider
23. Avionicatechnicus
24. Bagagesorteerder
25. Passagiersbegeleider
26. Luchthavenbrandweerman
27. Boordwerktuigkundige
28. Vluchtingenieur
29. Beveiligingsagent
30. Grondstewardess

### K0401_01 – Noem een kunstmatig meer of stuwmeer in de Benelux.
Granice: Alleen meren die door een dam of afsluiting zijn gemaakt; natuurlijke meren tellen niet.
Osnovni popis: IJsselmeer; Markermeer; Veluwemeer; Lauwersmeer; Ketelmeer; Lac de la Gileppe; Lac de Bütgenbach; Lac de Robertville; Lac d'Eau d'Heure; Lac de la Haute-Sûre; Lac de Vianden; Blankaart
Novi:
1. Grevelingenmeer
2. Veerse Meer
3. Brielse Meer
4. Volkerak-Zoommeer
5. Zoommeer
6. Haringvliet
7. Gooimeer
8. Eemmeer
9. Wolderwijd
10. Nuldernauw
11. Drontermeer
12. Vossemeer
13. Zwarte Meer
14. Lac de Nisramont
15. Wesertalsperre (Stuwmeer van Eupen)
16. Lac de Coo
17. Stuwmeer van Robertville

### K0404_01 – Noem een bekend groot bos of bosgebied in België, Luxemburg of Nederland.
Granice: Genoemd bos, woud of bosgebied (ook bosrijke streek); losse bomen, onbenoemde bospercelen en parken tellen niet mee.
Osnovni popis: Zoniënwoud; Veluwe; Hallerbos; Drents-Friese Wold; Bambësch; Forêt d'Anlier; Forêt de Saint-Hubert; Oisterwijkse Bossen; Meerdaalwoud; Speulderbos
Novi:
1. Amsterdamse Bos
2. Haagse Bos
3. Kralingse Bos
4. Mastbos
5. Leuvenumse Bos
6. Kroondomein Het Loo
7. Nunspeetse Bossen
8. Heverleebos
9. Aelmoeseneiebos
10. Wijnendalebos
11. Bos t'Ename
12. Ter Kamerenbos (Bois de la Cambre)
13. Hertogenwald
14. Forêt de Chiny
15. Forêt d'Orval
16. Forêt de Nassogne
17. Forêt de Herbeumont
18. Grünewald (Gréngewald)
19. Sprielderbos
20. Planken Wambuis
21. Roggebotzand
22. Boswachterij Appelscha
23. Boswachterij Dorst
24. Boswachterij Ommen
25. Loonse en Drunense Duinen
26. Meinweg
27. Mookerheide
28. Sint-Jansberg
29. Kluisbos
30. Bos van Aa
31. Kalmthoutse Heide
32. Kempense bossen
33. Hoge Kempen

### K0404_02 – Noem een benoemde vallei of rivierdal in België, Luxemburg of Nederland.
Granice: Alleen benoemde valleien en rivierdalen (ook riviervallei); hele regio's, bergketens en heuvelruggen tellen niet mee.
Osnovni popis: Maasdal; Ourtevallei; Geuldal; Amblèvevallei; Vesdredal; Lessevallei; Scheldevallei; Leievallei; Demervallei; Dendervallei; Dommeldal; Attertal
Novi:
1. Semoisvallei
2. Warchevallei
3. Sambrevallei
4. Dijlevallei
5. Zennevallei
6. Netevallei
7. Jekervallei
8. Voervallei
9. Gulpdal
10. Roerdal
11. Ourdal
12. Sûrevallei
13. Alzettedal
14. Moezeldal
15. Sauerdal
16. Eischtal
17. Müllerthal
18. Gelderse Vallei
19. Drentsche Aa-dal
20. Reestdal
21. Vechtdal
22. IJsseldal
23. Regge-dal
24. Dinkeldal
25. Berkeldal
26. Mark en Dommel
27. Swalmdal
28. Viroinvallei
29. Lhommevallei
30. Hermetonvallei
31. Chiersvallei
32. Rupelvallei
33. Mehaignevallei
34. Mombeekvallei
35. Zwarte Beek
36. Amstel
37. Linge

### K0405_01 – Noem een wild dier dat in de Benelux beschermd is of als bedreigd geldt.
Granice: Alleen wilde dieren, geen huisdieren of landbouwdieren. Telt als het dier in minstens één van BE, LU of NL wettelijk beschermd is of op een Rode Lijst als bedreigd staat.
Osnovni popis: Wolf; Otter; Europese bever; Gewone zeehond; Grijze zeehond; Zeearend; IJsvogel; Patrijs; Zandhagedis; Hazelworm; Kamsalamander; Rugstreeppad; Blauwe kiekendief; Grote hoefijzerneus; Ortolaan; Vroedmeesterpad
Novi:
1. Edelhert
2. Wilde kat
3. Das
4. Bunzing
5. Hermelijn
6. Wezel
7. Boommarter
8. Hazelmuis
9. Eikelmuis
10. Noordse woelmuis
11. Waterspitsmuis
12. Laatvlieger
13. Gewone dwergvleermuis
14. Ruige dwergvleermuis
15. Meervleermuis
16. Watervleermuis
17. Rosse vleermuis
18. Vale vleermuis
19. Baardvleermuis
20. Franjestaart
21. Gewone grootoorvleermuis
22. Kleine hoefijzerneus
23. Europese hamster (Hamster)
24. Eekhoorn
25. Egel
26. Korhoen
27. Steenuil
28. Kerkuil
29. Oehoe
30. Slechtvalk
31. Boomvalk
32. Visarend
33. Rode wouw
34. Zwarte ooievaar
35. Ooievaar
36. Kraanvogel
37. Grauwe kiekendief
38. Bruine kiekendief
39. Roerdomp
40. Purperreiger
41. Lepelaar
42. Kluut
43. Grutto
44. Wulp
45. Draaihals
46. Grauwe klauwier
47. Roodborsttapuit
48. Boomleeuwerik
49. Nachtzwaluw
50. Gladde slang
51. Adder
52. Ringslang
53. Muurhagedis
54. Levendbarende hagedis
55. Europese moerasschildpad
56. Vuursalamander
57. Alpenwatersalamander
58. Geelbuikvuurpad
59. Boomkikker
60. Poelkikker
61. Heikikker
62. Knoflookpad
63. Grote vuurvlinder
64. Heideblauwtje
65. Vliegend hert
66. Atlantische zalm
67. Steur
68. Elft
69. Rivierprik
70. Bruinvis
71. Edelmarter

### K0502_01 – Noem een stad buiten de Benelux in Europa die veel mensen uit België, Nederland of Luxemburg graag bezoeken voor een citytrip of weekendje weg.
Granice: Europese stad buiten België, Nederland en Luxemburg; geen land, geen regio en geen stad in de Benelux; alleen steden die als citytrip of weekendbestemming populair zijn.
Osnovni popis: Parijs; Londen; Berlijn; Barcelona; Rome; Praag; Wenen; Kopenhagen; Lissabon; Venetië; Madrid; Boedapest; Krakau; Dublin; Milaan; Florence; Keulen; Hamburg; München; Edinburgh; Stockholm; Porto; Athene; Sevilla; Valencia; Dubrovnik; Riga; Bordeaux; Nice; Lyon; Ljubljana
Novi:
1. Lille
2. Straatsburg
3. Bratislava
4. Warschau
5. Gdańsk (Gdansk)
6. Wrocław (Wroclaw)
7. Tallinn
8. Vilnius
9. Helsinki
10. Oslo
11. Göteborg (Gothenburg)
12. Malmö
13. Reykjavik
14. Zürich
15. Genève (Genève)
16. Luzern
17. Bern
18. Salzburg
19. Innsbruck
20. Graz
21. Dresden
22. Leipzig
23. Frankfurt
24. Düsseldorf
25. Aken (Aachen)
26. Trier
27. Münster
28. Hannover
29. Neurenberg (Nürnberg)
30. Stuttgart
31. Heidelberg
32. Bremen
33. Lübeck
34. Montpellier
35. Marseille
36. Toulouse
37. Nantes
38. Rouen
39. Reims
40. Colmar
41. Dijon
42. Annecy
43. Avignon
44. Cannes
45. Biarritz
46. La Rochelle
47. Málaga (Malaga)
48. Granada
49. Bilbao
50. San Sebastián
51. Palma de Mallorca (Palma)
52. Córdoba
53. Toledo
54. Santiago de Compostela
55. Girona
56. Zaragoza
57. Cádiz
58. Napels
59. Turijn
60. Bologna
61. Verona
62. Genua
63. Pisa
64. Siena
65. Bari
66. Palermo
67. Catania
68. Triëst
69. Padua
70. Bergamo
71. Lucca
72. Parma
73. Cagliari
74. Faro
75. Coimbra
76. Valletta
77. Thessaloniki
78. Split
79. Zagreb
80. Zadar
81. Boekarest
82. Sibiu
83. Sofia
84. Belgrado
85. Sarajevo
86. Kotor
87. Tirana
88. Istanbul
89. Glasgow
90. Manchester
91. Liverpool
92. Bristol
93. Oxford
94. Cambridge
95. York
96. Brighton
97. Belfast
98. Cardiff
99. Bath
100. Canterbury
101. Tbilisi
102. Cork
103. Galway
104. Kiel
105. Trondheim
106. Bergen
107. Tampere
108. Turku
109. Aalborg
110. Aarhus
111. Odense

### K0601_01 – Noem een handgereedschap dat je in de tuin of op het veld gebruikt.
Granice: Alleen met de hand bediend; geen motorgereedschap of machines (ook geen tuinfrees, grasmaaier of bosmaaier). Geen tuinmeubels, slangen of kruiwagens.
Osnovni popis: schep; hark; spade; schoffel; snoeischaar; tuinschaar; troffel; gieter; handvork; zeis; sikkel; houweel; heggenschaar; handzaag; plantstok; wiedijzer
Novi:
1. spitvork (vork)
2. riek (hooivork)
3. bats
4. bladhark (bezemhark)
5. graskantensteker (kantensteker)
6. onkruidsteker (onkruidtrekker)
7. onkruidkrabber
8. snoeizaag
9. snoeimes
10. handschep (handschepje)
11. plantschop (kweeklepel)
12. spitschop
13. bijl
14. kloofbijl
15. hakbijl
16. strobezem
17. bezem
18. dibber
19. gazonhark (mosrake)
20. rolhark
21. zaaiplank
22. bladveger
23. beitel
24. hamer

### K0602_02 – Noem een machine of voertuig dat op een boerderij of in de landbouw wordt gebruikt.
Granice: Voertuig of machine voor het werk op een landbouwbedrijf, zoals trekker, ploeg of maaidorser; geen handgereedschap.
Osnovni popis: Trekker; Maaidorser; Ploeg; Eg; Maaier; Veldspuit; Hooibalenpers; Vorkheftruck; Zaaimachine; Hooiwender; Mestschuiver
Novi:
1. Cultivator
2. Frees
3. Rotorkopeg
4. Schijveneg
5. Kunstmeststrooier (Meststrooier)
6. Mestinjecteur
7. Mesttank (Giertank)
8. Voermengwagen
9. Hakselaar (Maishakselaar)
10. Aardappelrooier
11. Bietenrooier
12. Aardappelpootmachine (Pootmachine)
13. Zwadenmaaier
14. Harkmachine
15. Schijvenmaaier
16. Ronde balenpers
17. Balenwikkelaar
18. Voorlader
19. Verreiker
20. Shovel
21. Kiepwagen
22. Melkrobot
23. Melkmachine
24. Voerrobot
25. Fruitoogstmachine
26. Erwtenpeller
27. Prei-oogstmachine
28. Precisiezaaimachine
29. Maiszaaier
30. Kalkstrooier
31. Landbouwdrone
32. Graanzuiger
33. Wiedeg
34. Mesttrekker
35. Rooimachine
36. Stalmachine

### K0603_01 – Noem een isolatie- of afdichtingsmateriaal dat in gebouwen in België, Nederland of Luxemburg wordt gebruikt om kou, warmte, geluid of water tegen te houden.
Granice: Alleen het materiaal zelf (geen merknaam, geen product zoals een raam of dakpan, geen gereedschap). Materiaal moet in minstens één van de drie landen in de bouw gebruikt worden.
Osnovni popis: Glaswol; Steenwol; Piepschuim; PUR-schuim; Siliconenkit; Bitumen; Cellulose; Kurk; Hennep; Perliet; Schapenwol
Novi:
1. XPS
2. Houtvezel
3. Houtwol
4. Vlas
5. Schuimglas (Foamglas)
6. Aerogel
7. Vermiculiet
8. Stro
9. Leem
10. Kokosvezel
11. Katoen
12. Gerecycled textiel
13. Reflecterende folie (Multifolie)
14. Dampscherm
15. Dampremmende folie
16. Dakfolie
17. EPDM
18. Aluminiumfolie
19. Dakleer
20. Montageschuim
21. Acrylaatkit
22. Butylrubber
23. Voegband
24. Tochtband
25. Kalkpleister
26. Loodfolie
27. Minerale wol
28. Isolatiewol
29. Kalkhennepbeton
30. Kit
31. Purschuim

### K0604_01 – Noem een onderdeel van een deur of een raam.
Granice: Losse onderdelen van deuren en ramen (beslag, slot, kozijn, glas e.d.); niet de hele deur of het hele raam als geheel, ook geen muur of bevestigingsmateriaal.
Osnovni popis: Scharnier; Slot; Deurklink; Raamkruk; Glas; Kozijn; Brievenbus; Dorpel; Deurdranger; Cilinder; Sluitplaat; Rozet; Deurspion; Tochtstrip; Raamstijl; Glaslat; Deurblad; Veiligheidsketting; Raamsluiting
Novi:
1. Deurknop
2. Deurgreep
3. Deurstopper
4. Vensterbank
5. Raamgreep
6. Espagnolet
7. Kierstandhouder
8. Ventilatierooster
9. Afdichtingsrubber
10. Dichtingsprofiel
11. Hang- en sluitwerk
12. Veiligheidsrozet
13. Raamluik
14. Roede
15. Glasroede
16. Stijl
17. Deurstijl
18. Deurgrendel
19. Kettinghaak
20. Deurbuffer
21. Draaikiepbeslag
22. Raamscharnier
23. Stopverf
24. Kitvoeg
25. Slotkast
26. Neut
27. Oogscharnier
28. Raamrubber
29. Spijl
30. Dubbel glas (Isolatieglas)
31. Beglazing

### K0605_01 – Noem een soort gebouw, naar gebruik of vorm (bijv. woonhuis, kerk, fabriek).
Granice: Geen namen van één specifiek gebouw, geen bouwmaterialen en geen bouwplaatsmachines.
Osnovni popis: woonhuis; kerk; fabriek; school; ziekenhuis; kasteel; molen; station; kantoorgebouw; winkelpand; boerderij; stadhuis; museum; theater; hotel; garage; flatgebouw; loods; silo; abdij; watertoren; bibliotheek; markthal; kazerne; kubuswoning; grachtenpand
Novi:
1. kapel
2. moskee
3. synagoge
4. kathedraal
5. basiliek
6. toren
7. fort
8. bunker
9. korenmolen
10. schuur
11. stal
12. kas
13. serre
14. gevangenis
15. rechtbank
16. brandweerkazerne
17. politiebureau
18. postkantoor
19. bank
20. winkelcentrum
21. supermarkt
22. warenhuis
23. café
24. restaurant
25. herberg
26. stadion
27. sporthal
28. zwembad
29. bioscoop
30. concertzaal
31. opera
32. universiteit
33. kleuterschool
34. kinderdagverblijf
35. verpleeghuis
36. rusthuis
37. woonzorgcentrum
38. appartementsgebouw
39. torenflat
40. wolkenkrabber
41. villa
42. bungalow
43. rijtjeshuis
44. vrijstaand huis
45. twee-onder-een-kap
46. hofje
47. brouwerij
48. begijnhof
49. belfort
50. vuurtoren
51. pakhuis
52. hangar
53. tuinhuis
54. chalet
55. sportschool

### K0606_01 – Noem een soort lamp of verlichtingsarmatuur die je in een woning kunt hebben.
Granice: Lampen en armaturen voor binnen in een woning (vaste en losse). Geen merknamen, geen lampen voor auto, straat of buiten, geen losse lampsoorten zonder functie in de woning.
Osnovni popis: Hanglamp; Plafondlamp; Plafonnière; Spot; Tafellamp; Vloerlamp; Wandlamp; Bureaulamp; Leeslamp; Kroonluchter; Gloeilamp; Halogeenlamp; Spaarlamp; TL-buis; Ledstrip; Nachtlampje; Schemerlamp; Lavalamp; Olielamp; Papieren lampion
Novi:
1. Booglamp
2. Opbouwspot
3. Railspot
4. Ledlamp
5. Downlighter
6. Uplighter
7. Wandspot
8. Klemlamp
9. Klemspot
10. Architectenlamp
11. Tiffanylamp
12. Zoutlamp
13. Spiegelverlichting
14. Badkamerlamp
15. Kastverlichting
16. Lichtslinger (Lichtsnoer)
17. Sfeerlicht
18. Lantaarn
19. Kaarslamp
20. Buislamp
21. Peerlamp
22. Plafondventilator met verlichting
23. Rijstpapieren lamp
24. Kristallen kroonluchter
25. Led-lamp
26. Lichtbak
27. Noodverlichting

### K0606_02 – Noem een soort wandafwerking of wanddecoratie die je op muren of plafonds in een woning kunt aanbrengen.
Granice: Afwerkingen en decoraties op muren en plafonds in woningen, zoals behang, pleisters, verf en wandkunst. Geen vloerbedekking, geen kleuren, geen losse meubels.
Osnovni popis: Behang; Fotobehang; Vinylbehang; Glasvezelbehang; Stucwerk; Spuitpleister; Sierpleister; Travertinstuc; Kalkverf; Muurverf; Structuurverf; Wandtegels; Lambrisering; Wandpaneel; Schilderij; Muurschildering; Wandkleed; Gobelin; Poster; Tadelakt; Trompe-l'oeil
Novi:
1. Betonlook
2. Beton ciré
3. Kalkpleister
4. Leemstuc
5. Wandbekleding
6. Stoffen wandbekleding
7. Steenstrips
8. Baksteenstrips
9. Natuursteen
10. Wandspiegel
11. Akoestische panelen
12. Graffiti
13. Muursticker (Wandsticker)
14. Latexverf
15. Acrylverf
16. Zijdeglansverf
17. Krijtverf
18. Schoolbordverf
19. Magneetverf
20. Vliesbehang
21. Papierbehang
22. Glitterbehang
23. Spanplafond
24. Systeemplafond
25. Gipsplaat
26. Pleisterwerk
27. Sierlijst
28. Plafondlijst
29. Plafondroos
30. Plafondbalken
31. Behangrand
32. Venetiaans stucwerk
33. Marmerstuc
34. Mozaïek
35. Wandklok
36. Wandplank
37. Kurk
38. Hout
39. Wandbord

### K0701_01 – Noem een vakman die thuis iets komt repareren of installeren.
Granice: Beroepen waarbij iemand bij de klant thuis werkt aan reparatie of installatie van iets in of aan het huis; geen bedrijven, geen werk in fabriek of kantoor, geen schoonmakers of tuinmannen.
Osnovni popis: Loodgieter; Elektricien; Klusjesman; Schilder; Timmerman; Slotenmaker; Cv-monteur; Dakdekker; Tegelzetter; Glaszetter; Installateur; Ontstopper; Parketlegger; Stukadoor; Airco-monteur; Keukenmonteur; Apparatuurmonteur; Zonnepaneelinstallateur; Behanger; Rolluikenmonteur
Novi:
1. Vloerlegger
2. Tapijtlegger
3. Metselaar
4. Voeger
5. Schoorsteenveger
6. Rioolreiniger
7. Gasmonteur
8. Gasfitter
9. Verwarmingsinstallateur
10. Isolatiemonteur
11. Plafondmonteur
12. Meubelmonteur
13. Gordijnophanger
14. Garagedeurmonteur
15. Alarminstallateur
16. Camera-installateur
17. Domotica-installateur
18. Netwerkinstallateur
19. Antennemonteur
20. Schotelmonteur
21. Telecommonteur
22. Glasvezelmonteur
23. Internetmonteur
24. Kozijnmonteur
25. Waterleidingmonteur
26. Warmtepompinstallateur
27. Stoffeerder
28. Aannemer
29. Bouwvakker
30. Wasmachinemonteur
31. Liftmonteur
32. Boilermonteur
33. Ketelmonteur
34. Vloerverwarmingsmonteur
35. Isolatiespecialist
36. Smid
37. Meubelmaker
38. Raamreparateur
39. Dakreparateur

### K0702_01 – Noem een veelvoorkomende ziekte of aandoening.
Granice: Bekende, alledaagse ziekten en aandoeningen, ook chronische; geen zeldzame syndromen, geen verwondingen en geen klachten zoals hoest of hoofdpijn.
Osnovni popis: griep; verkoudheid; diabetes; hoge bloeddruk; astma; migraine; hartinfarct; beroerte; kanker; depressie; hooikoorts; eczeem; maagzweer; reuma; artrose; longontsteking; bronchitis; oorontsteking; blindedarmontsteking; gordelroos; voetschimmel; hielspoor
Novi:
1. keelontsteking
2. angina
3. bijholteontsteking
4. blaasontsteking
5. urineweginfectie
6. nierstenen
7. galstenen
8. hernia
9. reflux
10. prikkelbare darm
11. coeliakie
12. lactose-intolerantie
13. obesitas
14. hoog cholesterol
15. hartfalen
16. boezemfibrilleren
17. trombose
18. longembolie
19. COPD
20. longkanker
21. borstkanker
22. prostaatkanker
23. darmkanker
24. huidkanker
25. leukemie
26. alzheimer
27. dementie
28. parkinson
29. epilepsie
30. multiple sclerose
31. burn-out
32. angststoornis
33. ADHD
34. slaapapneu
35. insomnia
36. bloedarmoede
37. osteoporose
38. jicht
39. netelroos
40. acne
41. psoriasis
42. hoofdluis
43. krentenbaard
44. waterpokken
45. mazelen
46. bof
47. rodehond
48. kinkhoest
49. COVID-19
50. tuberculose
51. hepatitis
52. RS-virus
53. voedselvergiftiging
54. maag-darmgriep
55. ziekte van Lyme
56. ziekte van Pfeiffer
57. staar
58. glaucoom
59. maculadegeneratie
60. tinnitus
61. tennisarm
62. carpaal tunnelsyndroom
63. RSI
64. hypothyreoïdie

### K0702_02 – Noem een medisch specialist, genoemd naar zijn vakgebied.
Granice: Artsen met een specialisatie, bijvoorbeeld hartarts; geen verpleegkundigen, geen huisarts en geen tandarts.
Osnovni popis: cardioloog; kinderarts; gynaecoloog; neuroloog; oogarts; huidarts; psychiater; uroloog; chirurg; orthopeed; KNO-arts; longarts; internist; anesthesist; radioloog; oncoloog; plastisch chirurg; reumatoloog; endocrinoloog; nefroloog; geriater; kaakchirurg
Novi:
1. gastro-enteroloog
2. maag-darm-leverarts
3. hematoloog
4. immunoloog
5. allergoloog
6. neurochirurg
7. hartchirurg
8. vaatchirurg
9. oogchirurg
10. kinderchirurg
11. neonatoloog
12. revalidatiearts
13. sportarts
14. pijnspecialist
15. anesthesioloog
16. patholoog
17. microbioloog
18. nucleair geneeskundige
19. spoedarts
20. klinisch geneticus
21. verslavingsarts
22. bedrijfsarts
23. verzekeringsarts
24. otorinolaryngoloog
25. ophtalmoloog
26. hepatoloog
27. intensivist
28. radiotherapeut
29. traumatoloog
30. traumachirurg
31. fysiater
32. stomatoloog
33. diabetoloog
34. cardiothoracaal chirurg

### K0705_01 – Noem een document dat bedrijven of particulieren gebruiken bij een koop, betaling of afspraak.
Granice: Telt: schriftelijke of digitale stukken die horen bij verkoop, betaling, huur, werk of verzekering. Telt niet: losse kantoorspullen, wetten en gewone brieven zonder zakelijke functie.
Osnovni popis: factuur; offerte; contract; bon; pakbon; bestelbon; polis; garantiebewijs; aanmaning; begroting; jaarrekening; machtiging; kwitantie; creditnota
Novi:
1. betalingsbewijs
2. orderbevestiging
3. opdrachtbevestiging
4. aankoopbewijs
5. huurcontract
6. koopakte
7. koopovereenkomst
8. leasecontract
9. arbeidsovereenkomst
10. schadeformulier (aanrijdingsformulier)
11. aanvraagformulier
12. volmacht
13. borderel
14. verzendnota
15. vrachtbrief
16. cognossement
17. paklijst
18. douaneaangifte
19. btw-aangifte
20. belastingaangifte
21. aanslag
22. loonstrook
23. jaaropgave
24. eindafrekening
25. afrekening
26. voorschotnota
27. hypotheekakte
28. notariële akte
29. akte
30. leningsovereenkomst
31. schuldbekentenis
32. intentieverklaring
33. samenwerkingsovereenkomst
34. bestek
35. kostenraming
36. pro-formafactuur
37. debetnota
38. rekening
39. declaratie
40. onkostennota
41. rekeninguittreksel
42. bankafschrift
43. cheque
44. betaalopdracht
45. domiciliëring
46. algemene voorwaarden
47. retourformulier
48. servicecontract
49. onderhoudscontract

### K0705_02 – Noem een afdeling of functie die je in een bedrijf kunt tegenkomen.
Granice: Telt: afdelingen en functienamen binnen een bedrijf. Telt niet: bedrijfsnamen, beroepen die buiten bedrijven bestaan zoals arts of leraar, en functies die alleen bij de overheid voorkomen.
Osnovni popis: personeelsafdeling; marketing; verkoop; inkoop; klantenservice; ICT; logistiek; productie; kwaliteitscontrole; research en development; juridische afdeling; communicatie; directie; algemeen directeur; manager; secretaresse; receptionist; magazijnier; facilitaire dienst; conciërge; postkamer
Novi:
1. boekhouding
2. financiële administratie
3. salarisadministratie
4. financiën
5. administratie
6. verkoper
7. accountmanager
8. CFO
9. COO
10. CTO
11. HR-manager
12. afdelingshoofd
13. projectleider
14. productmanager
15. controller
16. boekhouder
17. stagiair
18. planner
19. werkvoorbereider
20. voorman
21. inkoper
22. heftruckchauffeur
23. orderpicker
24. productiemedewerker
25. operator
26. kwaliteitsmanager
27. preventieadviseur
28. compliance
29. interne audit
30. receptie
31. callcenter
32. backoffice
33. frontoffice
34. productontwikkeling
35. business development
36. commercieel directeur
37. financieel directeur
38. logistiek manager
39. calculator
40. beveiliging

### K0706_01 – Noem een onderdeel of apparaat van een computer of telefoon.
Granice: Alleen hardware, dus geen programma's, merknamen of bestandstypen. Ook geen beroepen en geen diensten.
Osnovni popis: Processor; Harde schijf; SSD; Moederbord; Werkgeheugen; Videokaart; Voeding; Ventilator; Toetsenbord; Muis; Touchpad; Monitor; Touchscreen; Webcam; Microfoon; Luidspreker; Koptelefoon; Accu; Oplader; Simkaart; Geheugenkaart; USB-stick; Camera; Printer; Modem; Jumper
Novi:
1. Router
2. Scanner
3. Beamer
4. Externe harde schijf
5. Netwerkkaart
6. Geluidskaart
7. Koeler
8. Powerbank
9. Stylus
10. Kaartlezer
11. Gamecontroller
12. Joystick
13. Trackball
14. Dvd-speler
15. HDMI-poort
16. USB-poort
17. Antenne
18. Sensor
19. Vingerafdrukscanner
20. Gyroscoop
21. Trilmotor
22. Docking station
23. Kabel
24. Hub
25. Switch
26. Access point
27. Chipset
28. BIOS
29. Smartwatch
30. Laptop
31. Tablet
32. Server
33. NAS
34. Aan/uit-knop
35. Volumeknop
36. Home-knop
37. Flitser
38. Lens
39. Warmtegeleidende pasta
40. Grafische tablet

### K0706_02 – Noem een bestandstype of bestandsextensie dat je vaak op een computer of telefoon tegenkomt.
Granice: Alleen de extensie of het bestandstype (bijv. PDF, JPG), geen programmanamen en geen mapnamen.
Osnovni popis: PDF; JPG; PNG; GIF; MP3; MP4; TXT; DOCX; XLSX; PPTX; ZIP; CSV; HTML; AVI; MOV; WAV; FLAC; EXE; APK; EPUB; SVG; ICS; BAT
Novi:
1. XLS
2. PPT
3. RTF
4. ODT
5. XML
6. JSON
7. JS
8. PHP
9. PY
10. RAR
11. 7Z
12. TAR
13. GZ
14. ISO
15. DMG
16. MSI
17. DLL
18. SYS
19. INI
20. LOG
21. TMP
22. BMP
23. TIFF
24. WEBP
25. HEIC
26. RAW
27. PSD
28. AI
29. EPS
30. M4A
31. OGG
32. AAC
33. MKV
34. WMV
35. FLV
36. WEBM
37. 3GP
38. MPEG
39. VCF
40. CSS
41. SQL
42. DB
43. CFG
44. LNK
45. TORRENT
46. IPA
47. EML
48. MSG
49. PST
50. KEY
51. NUMBERS
52. PAGES
53. XLSM
54. ODS
55. ODP
56. MD
57. TEX
58. MID
59. WMA
60. AIFF
61. SWF
62. JAR

### K0801_01 – Noem iets wat je in de magnetron kunt verwarmen of bereiden.
Granice: Alleen eten en drinken tellen, geen voorwerpen of verpakkingen; ook bereide gerechten en dranken tellen mee.
Osnovni popis: Popcorn; Soep; Pizza; Water; Melk; Koffie; Thee; Rijst; Pasta; Havermout; Aardappel; Patat; Lasagne; Roerei; Stamppot; Broccoli; Kip; Spek; Boter; Chocolade; Kastanjes; Chocolademelk; Babyvoeding
Novi:
1. Kant-en-klaarmaaltijd (Magnetronmaaltijd)
2. Restjes
3. Brood
4. Broodje
5. Croissant
6. Pannenkoek
7. Frikandel
8. Kroket
9. Bamischijf
10. Nasi
11. Bami
12. Noedels
13. Instantnoedels
14. Tomatensoep
15. Erwtensoep
16. Kippensoep
17. Appelmoes
18. Gebakken appel
19. Mugcake
20. Gebak
21. Worstenbroodje
22. Saucijzenbroodje
23. Hotdog
24. Worstje
25. Spinazie
26. Doperwten
27. Bloemkool
28. Maïs
29. Kaas
30. Rijstpap
31. Cacao
32. Glühwein
33. Warme chocolademelk
34. Kipnuggets
35. Vissticks
36. Schnitzel
37. Stoofvlees
38. Hutspot
39. Boerenkool
40. Zuurkool
41. Appeltaart
42. Appelflap
43. Honing
44. Vla
45. Macaroni
46. Gehakt
47. Groenten
48. Ei
49. Pudding

### K0801_02 – Noem een merk van huishoudelijke apparaten, zoals wasmachines, koelkasten of stofzuigers, dat in de Benelux verkocht wordt.
Granice: Alleen merknamen van apparaten; geen winkels, ketens of productnamen van één apparaat.
Osnovni popis: Bosch; Siemens; Miele; AEG; Philips; Electrolux; Whirlpool; Samsung; LG; Dyson; Tefal; Braun; Krups; Moulinex; Rowenta; De'Longhi; Smeg; Beko; Indesit; Gorenje; Candy; Hoover; Bauknecht; Liebherr; Panasonic; Kenwood; Grundig; Hotpoint; Ariston; Sharp; Zanussi; Vorwerk
Novi:
1. Atag
2. Pelgrim
3. Etna
4. Inventum
5. Bomann
6. Severin
7. Russell Hobbs
8. Princess
9. Domo
10. Tristar
11. Bourgini
12. Melitta
13. Nespresso
14. Senseo
15. Tassimo
16. Jura
17. Saeco
18. Constructa
19. Neff
20. Gaggenau
21. Küppersbusch
22. Sauter
23. Brandt
24. Haier
25. Hisense
26. TCL
27. Midea
28. Xiaomi
29. Roborock
30. Black+Decker
31. Bissell
32. Kärcher
33. Nilfisk
34. Blomberg
35. Arçelik
36. Vestel
37. Franke
38. Teka
39. Fagor
40. Ignis
41. Privileg
42. Gram
43. Beem
44. Silvercrest
45. Cuisinart
46. KitchenAid
47. Magimix
48. Eurom
49. Quigg
50. Exquisit
51. Mestic
52. Zanker

### K0802_01 – Noem een voedingsmiddel dat je in kokend water kookt of pocht.
Granice: Alleen voedsel dat je in water gaart (ook pasta, groente, eieren, vis, vlees); geen complete gerechten, geen soepen, geen dranken.
Osnovni popis: Aardappel; Spaghetti; Pasta; Rijst; Ei; Broccoli; Macaroni; Worst; Wortel; Bloemkool; Spruitjes; Doperwten; Snijbonen; Asperge; Kreeft; Garnaal; Zalm; Ham; Schorseneer; Artisjok
Novi:
1. Gnocchi
2. Tortellini
3. Ravioli
4. Tuinbonen
5. Rode biet
6. Knolselderij
7. Pastinaak
8. Koolrabi
9. Boerenkool
10. Savooiekool
11. Witte kool
12. Spinazie
13. Maïskolf
14. Kikkererwten
15. Linzen
16. Witte bonen
17. Edamame
18. Quinoa
19. Bulgur
20. Couscous
21. Noedels
22. Vermicelli
23. Tagliatelle
24. Penne
25. Fusilli
26. Mosselen
27. Krab
28. Langoustines
29. Kokkels
30. Gepocheerde vis
31. Paling
32. Schelvis
33. Kabeljauw
34. Rundvlees
35. Soepkip
36. Rookworst
37. Frankfurter
38. Pieper
39. Paksoi
40. Snijbiet
41. Raapstelen
42. Peulen
43. Sugarsnaps
44. Chinese kool
45. Rode kool
46. Kastanjes
47. Selderij

### K0802_02 – Noem een voedingsmiddel dat je in een koekenpan bakt.
Granice: Alleen voedsel dat je in de pan bakt of braadt; geen complete gerechten, geen recepten; ook in een pan gebakken vlees, vis, groente en eieren tellen.
Osnovni popis: Ei; Biefstuk; Kipfilet; Hamburger; Champignon; Spek; Ui; Courgette; Aubergine; Gehaktbal; Gebakken aardappel; Zalm; Tofu; Paprika; Halloumi; Lever; Sint-jakobsschelp; Zwezerik
Novi:
1. Kipdij
2. Varkenshaas
3. Karbonade
4. Schnitzel
5. Gehakt
6. Rundergehakt
7. Braadworst
8. Kipnuggets
9. Omelet
10. Roerei
11. Tonijn
12. Kabeljauw
13. Schol
14. Tong
15. Zeebaars
16. Makreel
17. Gamba's (Garnalen)
18. Nieren
19. Spruitjes
20. Cantharellen
21. Eekhoorntjesbrood
22. Broccoli
23. Bakbanaan
24. Banaan
25. Appel
26. Ananas
27. Knoflook
28. Prei
29. Tomaat
30. Pompoen
31. Spinazie
32. Asperges
33. Tempeh
34. Seitan
35. Falafel
36. Vegaburger
37. Camembert
38. Wentelteefjes (French toast)
39. Ontbijtspek
40. Eendenborst
41. Entrecote
42. Ribeye
43. Lamskoteletten
44. Tournedos
45. Varkenskotelet
46. Cordon bleu
47. Kalfsvlees
48. Rösti
49. Pannenkoek
50. Worst

### K0803_01 – Noem een klein dier of insect dat je vaak in een tuin ziet.
Granice: Alleen insecten, spinnen, slakken, wormen, kikkers, padden en kleine zoogdieren die in of rond een gewone tuin leven. Geen vogels, geen huisdieren en geen grote dieren.
Osnovni popis: regenworm; lieveheersbeestje; slak; mol; egel; bij; hommel; mier; spin; wolfsspin; oorworm; pissebed; muis; kikker; pad; vlinder; rups; libel; bladluis; sprinkhaan
Novi:
1. spitsmuis
2. bosmuis
3. rat
4. bruine rat
5. woelmuis
6. vleermuis
7. dwergvleermuis
8. eekhoorn
9. groene kikker
10. bruine kikker
11. salamander
12. watersalamander
13. wesp
14. hoornaar
15. metselbij
16. zweefvlieg
17. vlieg
18. mug
19. steekmug
20. tijgermug
21. gaasvlieg
22. kever
23. loopkever
24. meikever
25. rozenkever
26. gouden tor
27. krekel
28. veldkrekel
29. wants
30. schildwants
31. boktor
32. mestkever
33. aardvlo
34. citroenvlinder
35. dagpauwoog
36. atalanta
37. kleine vos
38. koolwitje
39. distelvlinder
40. boomblauwtje
41. gehakkelde aurelia
42. nachtvlinder
43. eikenprocessierups
44. kruisspin
45. tuinkruisspin
46. huisspin
47. hooiwagen
48. wijngaardslak
49. Spaanse naaktslak
50. segrijnslak
51. mestworm
52. duizendpoot
53. miljoenpoot
54. wolluis
55. schildluis
56. trips
57. spintmijt
58. witte vlieg
59. waterjuffer
60. glazenmaker
61. rode mier

### K0803_02 – Noem een kamerplant of balkonplant die je in een pot kweekt.
Granice: Alleen planten die in een pot, bak of bloembak staan, binnenshuis of op een balkon of terras. Geen planten die in de volle grond van een tuin staan, geen bomen en geen moestuingroenten.
Osnovni popis: geranium; petunia; begonia; fuchsia; lobelia; orchidee; cactus; vetplant; aloë; vrouwentongen; graslelie; monstera; ficus; drakenboom; kerstcactus; hibiscus; hortensia; wasplant; zamioculcas
Novi:
1. klimop (hedera)
2. sansevieria
3. geldboom (dikbladige plant)
4. kalanchoë (vlammend kaatje)
5. anthurium (flamingoplant)
6. lepelplant (spathiphyllum)
7. cyclaam
8. azalea
9. viooltje
10. primula
11. hyacint
12. tulp
13. narcis
14. krokus
15. basilicum
16. munt
17. peterselie
18. rozemarijn
19. tijm
20. bonsai
21. yucca
22. dieffenbachia
23. calathea
24. philodendron
25. pothos
26. areca (kamerpalm)
27. bamboe
28. echeveria
29. haworthia
30. lithops
31. sedum
32. afrikaantje
33. dahlia
34. margriet
35. vlijtig liesje (impatiens)
36. bromelia
37. guzmania
38. schefflera
39. cyperus
40. chrysant
41. gerbera
42. lavendel

### K0804_01 – Noem een meubel of vast onderdeel van een keuken of eetkamer.
Granice: Alleen meubels en vaste onderdelen van keuken of eetkamer; geen apparaten (zoals oven, koelkast of vaatwasser) en geen losse spullen zoals servies.
Osnovni popis: Keukenkast; Aanrecht; Eettafel; Eetkamerstoel; Spoelbak; Kookeiland; Barkruk; Dressoir; Vitrinekast; Buffetkast; Bovenkast; Onderkast; Keukenla; Provisiekast; Schaprek
Novi:
1. Hoge kast (Kolomkast)
2. Hoekkast
3. Kruidenrek
4. Eethoek
5. Eetbank
6. Uitschuiftafel
7. Bartafel
8. Ontbijtbar
9. Keukentafel
10. Opbergkast
11. Wijnrek
12. Ladeblok
13. Keukenstoel
14. Hoektafel
15. Rolcontainer

### K0805_01 – Noem een voorwerp dat je in België, Luxemburg of Nederland weggooit of laat recyclen via de vuilnis- of recyclingbak.
Granice: Alleen voorwerpen die als afval of recyclage worden weggegooid; geen afvalsoorten (restafval, GFT), geen bakken of containers, geen diensten.
Osnovni popis: Glazen fles; Plastic fles; Blikje; Kartonnen doos; Krant; Tijdschrift; Drinkpak; Plastic zak; Glazen pot; Batterij; Eierdoos; Yoghurtbeker; Aluminium folie; Oude kleding; Gloeilamp; Oude telefoon; Kerstboom; Matras
Novi:
1. Pizzadoos
2. Koffiecapsule
3. Chipszak
4. Snoepverpakking
5. Sapfles
6. Conservenblik
7. Spuitbus
8. Verfblik
9. Ledlamp
10. Televisie
11. Autoband
12. Koffiefilter
13. Papieren zak
14. Vleesschaal
15. Aluminium bakje
16. Dop (Metalen deksel)
17. Kroonkurk
18. Wijnfles
19. Bierflesje
20. Jampot
21. Schoenendoos
22. Reclamefolder
23. Enveloppe
24. Luier
25. Tandenborstel
26. Scheermesje
27. Balpen
28. Speelgoed
29. Oude schoenen
30. Scherven (Gebroken glas)
31. Plastic bestek
32. Wegwerpbeker
33. Rietje
34. Fietsband
35. Noppenfolie
36. Piepschuim
37. Wc-rol (Kartonnen rol)

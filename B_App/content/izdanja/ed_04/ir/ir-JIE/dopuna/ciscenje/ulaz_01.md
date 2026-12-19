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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0101_01 – Numește un râu care se varsă direct într-o mare în Europa de Sud-Est.
Granice: Se acceptă râuri care ajung direct la o mare (Marea Neagră, Marea Adriatică, Marea Egee, Marea Ionică). Afluenții care se varsă într-un alt râu nu se acceptă. Denumirile pot fi în orice limbă din regiune.
Osnovni popis: Dunărea; Nistru; Maritsa; Struma; Vardar; Mesta; Acheloos; Drin; Vjosa; Kamchia
Novi:
1. Bojana (Buna; Bunë)
2. Shkumbin (Shkumbini)
3. Mat (Mati)
4. Erzen (Erzeni)
5. Seman (Semani)
6. Ishëm (Ishmi)
7. Aliakmon (Haliacmon)
8. Pineios (Peneu)
9. Alfeios (Alfeu)
10. Evrotas (Eurotas)
11. Louros
12. Arachthos (Arta)
13. Kalamas
14. Sperhios (Spercheios)
15. Ropotamo
16. Veleka
17. Dvoynitsa
18. Rezovo
19. Batova
20. Sulina (Brațul Sulina)
21. Chilia (Brațul Chilia)
22. Sfântu Gheorghe (Brațul Sfântu Gheorghe)

### D0205_01 – Numește un râu european care face parte dintre cele mai lungi din Europa.
Granice: Orice râu din Europa care se numără printre cele mai lungi; Volga și Dunărea sunt incluse; afluenții nu contează separat.
Osnovni popis: Volga; Dunărea; Rinul; Nistru; Nipru; Ural; Loara; Don; Kama; Vistula; Sava; Oka; Pecora
Novi:
1. Elba (Labe)
2. Sena
3. Ron (Rhône)
4. Tamisa (Thames)
5. Garonne (Garona)
6. Ebro
7. Tajo (Tejo)
8. Duero (Douro)
9. Main (Meno)
10. Meuse (Maas)
11. Oder (Odra)
12. Neva
13. Neman (Nemunas)
14. Dvina de Nord
15. Daugava (Dvina de Vest)
16. Vjatka
17. Tisa (Tisza)
18. Drava (Drau)
19. Prut
20. Mureș (Maros)
21. Olt
22. Siret
23. Inn
24. Po
25. Tibru (Tevere)
26. Marița (Maritsa)
27. Morava
28. Desna
29. Kuban
30. Terek
31. Moscova
32. Weser
33. Mosela (Mosel)
34. Aare

### D0402_01 – Numește un ghețar din Europa
Granice: Orice ghețar cu nume dintr-o țară europeană (inclusiv Islanda, Norvegia, Svalbard); nu contează ghețarii de peșteră, zăpada veșnică fără nume și ghețarii din afara Europei.
Osnovni popis: Aletschgletscher; Mer de Glace; Vatnajökull; Pasterze; Rhonegletscher; Morteratsch; Langjökull; Jostedalsbreen; Svínafellsjökull; Hintereisferner; Gornergletscher; Nigardsbreen; Miage
Novi:
1. Marmolada (Ghețarul Marmolada)
2. Adamello (Ghețarul Adamello)
3. Argentière (Ghețarul Argentière)
4. Bossons (Ghețarul Bossons)
5. Fieschergletscher (Ghețarul Fiesch)
6. Unteraargletscher (Unteraar)
7. Trift (Triftgletscher)
8. Feegletscher (Fee)
9. Findelgletscher (Findel)
10. Allalingletscher (Allalin)
11. Rosenlauigletscher (Rosenlaui)
12. Steingletscher (Stein)
13. Roseggletscher (Roseg)
14. Palü (Vadret da Palü)
15. Silvrettagletscher (Silvretta)
16. Grindelwaldgletscher
17. Gepatschferner
18. Vernagtferner
19. Stubaier Gletscher
20. Hintertuxer Gletscher
21. Mýrdalsjökull (Myrdalsjökull)
22. Eyjafjallajökull
23. Hofsjökull
24. Sólheimajökull
25. Skaftafellsjökull
26. Breiðamerkurjökull
27. Hardangerjøkulen
28. Folgefonna
29. Engabreen
30. Briksdalsbreen
31. Svartisen
32. Kronebreen
33. Monacobreen
34. Nordenskiöldbreen
35. Hallstätter Gletscher (Gletscherul Hallstatt)

### D0505_01 – Numește un sport sau o activitate acvatică practicată la mare în vacanță.
Granice: Sporturi și activități făcute în apă sau pe apă, la mare; nu contează sporturile de plajă pe nisip și nici cele care se practică doar în piscină.
Osnovni popis: Înot; Surf; Windsurfing; Kitesurfing; Scufundări; Snorkeling; Caiac; Canoe; Paddleboard; Jet ski; Parasailing; Banana boat; Schi nautic; Wakeboarding; Pescuit subacvatic; Pedalo; Navigație cu velă; Canotaj; Apnee
Novi:
1. Scufundări cu tub (Snorkelling; Mască și tub)
2. Plimbare cu barca (Excursie cu barca; Tură cu barca)
3. Plimbare cu hidrobicicleta (Hidrobicicletă; Hidrobike)
4. Plimbare cu catamaranul (Catamaran)
5. Plimbare cu șalupa (Șalupă; Barcă cu motor)
6. Pescuit sportiv (Pescuit)
7. Aquagym (Aerobic acvatic; Acvagym)
8. Volei în apă (Volei acvatic)
9. Polo pe apă (Polo)
10. Sărituri în apă (Plonjon; Sărituri)
11. Plimbare cu bărci gonflabile (Barcă gonflabilă; Plimbare cu pneul)
12. Tubing (Colac tractat; Colac)
13. Bodyboard (Bodyboarding)
14. Wing foil (Wingfoil)
15. Efoil (Hydrofoil)
16. Flyboard
17. Scuter acvatic (Scooter subacvatic)
18. Înot sincron
19. Dragon boat
20. Apă gimnastică
21. Jocuri în apă (Minge în apă)
22. Plimbare cu vaporul (Croazieră)
23. Seabob

### D0506_01 – Numește un aeroport mare din Europa, după nume sau după orașul în care se află.
Granice: Se acceptă aeroporturi internaționale mari din Europa, inclusiv din regiune; aeroporturile mici sau regionale nu contează.
Osnovni popis: Frankfurt; Istanbul; Londra Heathrow; Paris Charles de Gaulle; București Otopeni; Atena Eleftherios Venizelos; München; Amsterdam Schiphol; Madrid Barajas; Roma Fiumicino; Viena Schwechat; Zürich; Londra Gatwick; Barcelona El Prat; Berlin BER; Sofia; Budapesta Ferenc Liszt; Praga Václav Havel; Varșovia Chopin; Milano Malpensa; Lisabona Humberto Delgado; Londra Stansted; Dublin; Copenhaga Kastrup; Stockholm Arlanda; Bruxelles Zaventem; Oslo Gardermoen; Helsinki-Vantaa
Novi:
1. Salonic (Salonic Macedonia; Thessaloniki)
2. Belgrad Nikola Tesla (Belgrad)
3. Zagreb
4. Ljubljana
5. Tirana Rinas (Tirana)
6. Larnaca
7. Chișinău (Chisinau)
8. Cluj-Napoca (Cluj)
9. Timișoara (Timisoara)
10. Iași (Iasi)
11. Sibiu
12. Constanța Mihail Kogălniceanu (Constanța)
13. Varna
14. Burgas
15. Plovdiv
16. Heraklion (Iraklio)
17. Rodos (Rhodos)
18. Corfu
19. Antalya
20. Ankara
21. Izmir
22. Sabiha Gökçen (Istanbul Sabiha Gökçen)
23. Düsseldorf
24. Hamburg
25. Stuttgart
26. Köln Bonn (Köln)
27. Hanovra
28. Geneva (Geneva Cointrin)
29. Milano Linate
30. Bergamo Orio al Serio (Bergamo)
31. Veneția Marco Polo (Veneția)
32. Napoli
33. Catania
34. Manchester
35. Londra Luton (Luton)
36. Edinburgh
37. Lyon
38. Marsilia
39. Nisa
40. Bruxelles Charleroi (Charleroi)
41. Malaga
42. Palma de Mallorca (Palma)
43. Valencia
44. Sevilla
45. Lisabona (Lisabona Portela)
46. Porto
47. Riga
48. Vilnius
49. Tallinn
50. Cracovia
51. Gdansk
52. Katowice
53. Kiev Boryspil (Kiev)
54. Moscova Șeremetievo (Moscova)
55. Sankt Petersburg Pulkovo (Sankt Petersburg)
56. Reykjavík Keflavík (Keflavík)
57. Luxemburg Findel (Luxemburg)

### D1703_01 – Numește un animal tânăr pe care îl vezi primăvara în sud-estul Europei
Granice: Animale tinere (pui, miei, viței etc.) din fermă sau din natură; nu adulte, nu ouă, nu nume generale de grupe de animale.
Osnovni popis: Miel; Vițel; Purcel; Pisoi; Cățeluș; Ied; Rățușcă; Mânz; Iepuraș; Ursuleț; Mistrețel; Pui de căprioară; Mormoloc; Lupișor; Vulpiță
Novi:
1. Vițeluș
2. Pui de găină (Puișor; Pui)
3. Boboc (Boboc de rață; Boboc de gâscă)
4. Gâscuță (Gâsculiță)
5. Gâscan
6. Curcănaș (Pui de curcă)
7. Mânzoc (Mânzuț)
8. Măgărușul (Măgăruș; Pui de măgar)
9. Pui de cerb (Cerbișor)
10. Pui de bursuc
11. Pui de porumbel (Pui de porumbel)
12. Puiul de rândunică (Pui de rândunică)
13. Pui de barză (Berzișoară)
14. Pui de pițigoi
15. Puiul de cuc
16. Puii de pești (Alevin; Alevini)
17. Mielul pascal (Miel de Paște)
18. Pui de bivol (Bivolaș)
19. Pui de capră neagră (Ied de capră neagră)
20. Pui de lebădă (Lebădoi)
21. Mormolocii
22. Pui de vulpe roșie
23. Pui de fazan
24. Pui de potârniche
25. Pui de prepeliță
26. Pui de lăstun
27. Pui de pescăruș
28. Pui de veveriță (Veveriță)
29. Pui de arici (Aricel)
30. Pui de dihor

### D1901_01 – Numește un oraș care a găzduit Jocurile Olimpice de vară sau de iarnă.
Granice: Orice oraș care a fost gazdă a unei ediții a Jocurilor Olimpice de vară sau de iarnă, din orice perioadă; contează orașul, nu țara. Orașele care doar au candidat fără să organizeze nu contează.
Osnovni popis: Atena; Paris; Londra; Los Angeles; Barcelona; Roma; Tokio; Beijing; Rio de Janeiro; Sydney; Moscova; Seul; Atlanta; Berlin; Munchen; Mexic; Montreal; Soci; Vancouver; Helsinki; Melbourne; Stockholm; Amsterdam; Torino; Salt Lake City; Innsbruck; Chamonix; Cortina d'Ampezzo; Sarajevo; Milano; Sankt Moritz; Anvers; Lillehammer; Nagano; Sapporo; Calgary; Oslo; Grenoble; Garmisch-Partenkirchen; Lake Placid; Albertville; St. Louis
Novi:
1. Pyeongchang (PyeongChang; Pyongchang)
2. Squaw Valley (Olympic Valley)

### D1903_01 – Numește o marcă de îmbrăcăminte sau echipament sportiv, cunoscută în toată Europa de Sud-Est.
Granice: Se acceptă doar mărci de îmbrăcăminte, încălțăminte sau echipament sportiv (de exemplu mingi, rachete, costume de baie); nu se acceptă magazine, cluburi, echipe sau sportivi.
Osnovni popis: Nike; Adidas; Puma; Reebok; Under Armour; ASICS; Fila; Kappa; Joma; Lotto; Diadora; Umbro; Wilson; Head; Speedo; Champion; Mizuno; Babolat; Mikasa; Macron; Hummel; Erima
Novi:
1. New Balance (NB)
2. Salomon
3. Columbia
4. The North Face (North Face)
5. Jack Wolfskin
6. Merrell
7. Hi-Tec (Hi Tec)
8. Skechers
9. Converse
10. Vans
11. Jordan (Air Jordan)
12. Kipsta
13. Quechua
14. Domyos
15. Kalenji
16. Nabaiji
17. Arena
18. Zoggs
19. Slazenger
20. Dunlop
21. Yonex
22. Prince
23. Spalding
24. Molten
25. Jako
26. Uhlsport
27. Reusch
28. Salewa
29. Hanwag
30. Lowa
31. Meindl
32. Scott
33. Rossignol
34. Atomic
35. Fischer
36. Elan
37. Völkl (Volkl)
38. Blizzard
39. Tecnica
40. Nordica
41. Dynafit
42. Mammut
43. Marmot
44. Berghaus
45. Regatta
46. Craft
47. Odlo
48. Helly Hansen
49. Ellesse
50. Lacoste
51. Sergio Tacchini
52. Le Coq Sportif
53. Gymshark
54. Lululemon
55. Errea
56. Legea
57. Patrick
58. Givova
59. Admiral
60. Mitre
61. Everlast
62. Venum
63. Anta
64. Li-Ning
65. Brooks
66. Saucony
67. Hoka
68. On Running (On)
69. Altra
70. Karrimor
71. Tecnifibre
72. Victor
73. Butterfly
74. Stiga
75. Donic
76. Tibhar
77. Yasaka
78. Nittaku
79. Sunflex

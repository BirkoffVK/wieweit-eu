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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-JIE\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0102_02 – Numește un oraș din regiune cu un centru vechi (old town) celebru, care este o atracție cunoscută.
Granice: Doar orașe, nu sate. Centrul vechi trebuie să fie o atracție cunoscută (monument, zonă protejată UNESCO sau zonă turistică celebră).
Osnovni popis: Rodos; Brașov; Sibiu; Sighișoara; Plovdiv; Corfu; Chania; Veliko Târnovo; Nafplio; Gjirokastër; Berat; Nesebar; Rethymno
Novi:
1. Atena (Plaka)
2. Cluj-Napoca (Cluj)
3. Timișoara
4. Oradea
5. Alba Iulia
6. Sofia
7. Salonic (Thessaloniki)
8. Iași
9. Sozopol
10. Ruse
11. Shkodër (Scutari)
12. Korçë
13. Krujë
14. Ioannina
15. Monemvasia
16. Ermoupoli
17. Heraklion
18. Kavala
19. Xanthi
20. Târgu Mureș
21. Mediaș
22. Bistrița
23. Suceava
24. Constanța
25. Tryavna
26. Melnik
27. Koprivshtitsa
28. Parga
29. Tirana

### K0103_01 – Numește o localitate din regiune al cărei nume conține numele unui sfânt sau cuvântul pentru „sfânt”
Granice: Doar orașe și sate; nu regiuni, insule, munți sau râuri. Numele trebuie să conțină numele unui sfânt sau cuvântul pentru sfânt (de exemplu Sfântu, Sveti, Agios, Sânt-, Shën).
Osnovni popis: Sfântu Gheorghe; Agios Nikolaos; Sveti Vlas; Sânpetru; Sânnicolau Mare; Agia Paraskevi; Agios Dimitrios; Sveti Konstantin; Shëngjin; Agios Georgios
Novi:
1. Sântana
2. Sânmartin
3. Sângeorgiu de Pădure
4. Sângeorz-Băi
5. Sânzieni
6. Sâncraiu
7. Sângeorgiu de Mureș
8. Sânmihaiu Român
9. Sânandrei
10. Sântimbru
11. Agios Konstantinos
12. Agia Marina
13. Agia Galini
14. Agios Stefanos
15. Agia Triada
16. Agios Ioannis
17. Agios Petros
18. Agia Pelagia
19. Agios Athanasios
20. Agios Andreas
21. Agios Kirykos
22. Agios Vasileios
23. Agia Anna
24. Sveti Nikola
25. Sveti Georgi
26. Shëngjergj
27. Shënkoll

### K0103_03 – Numește o localitate din regiune al cărei nume conține cuvântul pentru „nou”
Granice: Doar orașe și sate; nu regiuni, insule, munți sau râuri. Numele trebuie să conțină un cuvânt care înseamnă „nou” în orice limbă din regiune (de exemplu Nova, Nou, Nea, Neo, Novo, Nova).
Osnovni popis: Nova Zagora; Nea Ionia; Nea Smyrni; Neapoli; Novo Selo; Nova Cherna
Novi:
1. Nea Makri
2. Nea Peramos
3. Nea Moudania
4. Nea Filadelfeia
5. Nea Chalkidona
6. Nea Erythraia
7. Nea Kifissia
8. Nea Alikarnassos
9. Nea Artaki
10. Nea Michaniona
11. Nea Potidea
12. Nea Fokaia
13. Nea Stira
14. Nea Karvali
15. Nea Iraklia
16. Nea Kallikratia
17. Nea Zichni
18. Nea Apollonia
19. Nea Anchialos
20. Nea Vyssa
21. Nea Roda
22. Nea Santa
23. Neochori
24. Neos Marmaras
25. Neos Oropos
26. Moldova Nouă
27. Satu Nou
28. Anenii Noi
29. Novi Pazar
30. Novi Iskar
31. Novi Han
32. Novachene
33. Novosela

### K0104_01 – Numește un vârf montan din regiune.
Granice: Doar vârfuri cu nume proprii, nu lanțuri montane; vârfuri celebre sau foarte înalte din Albania, Bulgaria, Grecia, Moldova sau România.
Osnovni popis: Musala; Olimp; Moldoveanu; Vihren; Maja Jezercë; Korab; Toaca; Smolikas; Negoiu; Omu; Kaimaktsalan; Athos
Novi:
1. Botev (Vârful Botev)
2. Peleaga
3. Pietrosul Rodnei
4. Taygetos (Taigetos)
5. Psiloritis (Ida)
6. Ruen (Rujen)
7. Golyam Perelik
8. Cherni Vrah
9. Malyovitsa
10. Kutelo
11. Polezhan
12. Parângul Mare
13. Papușa
14. Ineu
15. Caraiman
16. Ciucaș
17. Postăvarul
18. Țarcu
19. Godeanu
20. Tomorr
21. Dajti
22. Çika
23. Gramos
24. Giona
25. Ossa (Kissavos)
26. Liakoura
27. Dealul Bălănești
28. Piatra Mare
29. Skolio
30. Stefani
31. Mândra
32. Bucura

### K0104_02 – Numește un parc național din regiune.
Granice: Doar parcuri naționale oficial declarate; nu parcuri naturale, rezervații sau rezervații ale biosferei; din Albania, Bulgaria, Grecia, Moldova sau România.
Osnovni popis: Retezat; Pirin; Rila; Vitoșa; Olimp; Samaria; Butrint; Piatra Craiului; Ceahlău; Rodna; Călimani; Valbona; Central Balkan; Prespa; Orhei; Munții Măcinului
Novi:
1. Cozia
2. Domogled (Domogled-Valea Cernei)
3. Cheile Nerei-Beușnița
4. Buila-Vânturarița
5. Defileul Jiului
6. Semenic-Cheile Carașului
7. Cheile Bicazului-Hășmaș
8. Parnassos
9. Parnitha
10. Vikos-Aoos
11. Pindos
12. Oiti
13. Sounion
14. Schinias (Schinias-Marathon)
15. Ainos
16. Tzoumerka
17. Theth
18. Llogara
19. Divjakë-Karavasta
20. Dajti
21. Lurë
22. Shebenik-Jabllanicë
23. Tomorr

### K0104_03 – Numește o regiune istorică sau o provincie tradițională din regiune.
Granice: Nume tradiționale de regiuni sau provincii din interiorul unei țări (de ex. Transilvania); nu țări întregi și nu doar unități administrative actuale; din Albania, Bulgaria, Grecia, Moldova sau România.
Osnovni popis: Transilvania; Banat; Bucovina; Dobrogea; Basarabia; Oltenia; Muntenia; Maramureș; Crișana; Epir; Tesalia; Tracia; Macedonia; Beoția; Ghegeria
Novi:
1. Moldova
2. Țara Bârsei
3. Țara Oașului
4. Țara Hațegului
5. Țara Făgărașului
6. Țara Moților
7. Țara Secuilor (Secuime)
8. Sătmar
9. Bugeac
10. Rodopi
11. Strandzha
12. Șopluc
13. Mizia
14. Attica
15. Peloponez
16. Arcadia
17. Laconia
18. Mesenia
19. Moreea
20. Etolia
21. Focida
22. Acarnania
23. Toskëria
24. Labëria
25. Çamëria
26. Mirdita
27. Dukagjin
28. Myzeqe
29. Mani
30. Țara Almăjului

### K0105_01 – Numește o stațiune de litoral sau de plajă din această regiune.
Granice: Localitate de coastă cunoscută ca destinație de plajă și vacanță de vară; nu insule și nu stațiuni cu ape termale sau minerale.
Osnovni popis: Mamaia; Varna; Sunny Beach; Nesebăr; Durrës; Sarandë; Mangalia; Costinești; Vlorë; Dhërmi; Vama Veche; Eforie Nord
Novi:
1. Neptun
2. Olimp
3. Jupiter
4. Venus
5. Saturn
6. Cap Aurora
7. Eforie Sud
8. Năvodari
9. 2 Mai
10. Nisipurile de Aur (Golden Sands)
11. Albena
12. Sveti Konstantin și Elena
13. Primorsko
14. Kiten
15. Lozenets
16. Obzor
17. Ravda
18. Kranevo
19. Balchik
20. Chernomorets
21. Pomorie
22. Sveti Vlas
23. Elenite
24. Dyuni
25. Tsarevo
26. Sozopol
27. Velipojë
28. Ksamil
29. Himarë
30. Shëngjin
31. Lalëz
32. Golem
33. Orikum
34. Jala
35. Palasë
36. Drymades
37. Kallithea
38. Sarti
39. Pefkochori
40. Hanioti
41. Nikiti
42. Neos Marmaras
43. Paralia Katerinis
44. Leptokarya
45. Loutraki
46. Tolo
47. Glyfada
48. Vouliagmeni
49. Asprovalta
50. Olympiaki Akti
51. Platamonas
52. Nea Peramos
53. Keramoti
54. Stoupa

### K0105_02 – Numește o stațiune de schi sau o zonă de sporturi de iarnă cunoscută turiștilor din această regiune.
Granice: Stațiune sau zonă de schi cunoscută turiștilor; nu orașe de munte fără pârtii amenajate.
Osnovni popis: Sinaia; Poiana Brașov; Bansko; Borovets; Predeal; Pamporovo; Parnassos; Kalavryta; Straja; Păltiniș; Malyovitsa; Rânca
Novi:
1. Azuga
2. Bușteni
3. Vatra Dornei
4. Durău
5. Cavnic
6. Arieșeni
7. Semenic
8. Borșa
9. Mogoșa
10. Voineasa
11. Vidra
12. Parâng
13. Aleko
14. Chepelare
15. Dobrinishte
16. Semkovo
17. Uzana
18. Seli
19. Vasilitsa
20. Falakro
21. Kaimaktsalan
22. Elatochori
23. Vigla
24. Pisoderi
25. Velouchi
26. Mainalo
27. Chelmos
28. Agriolefkes
29. Metsovo
30. Dajti

### K0105_03 – Numește un mic sat sau orășel de pescari de pe litoral din această regiune.
Granice: Mic port sau sat de pescari pe coastă sau la gura Dunării; nu orașe mari și nu insule.
Osnovni popis: Sozopol; Sulina; Ahtopol; Shëngjin; Himarë; Galaxidi; Jurilovca
Novi:
1. Mila 23
2. Crișan
3. Periprava
4. Chilia Veche
5. Murighiol
6. Sfântu Gheorghe (Delta)
7. Gura Portiței
8. Vadu
9. Sinemorets
10. Tsarevo
11. Kiten
12. Lozenets
13. Balchik
14. Chernomorets
15. Ouranoupoli
16. Parga
17. Sivota
18. Koroni
19. Methoni
20. Pylos
21. Limeni
22. Gytheio
23. Kardamyli
24. Milina
25. Plataria
26. Nea Roda
27. Mikrolimano
28. Ksamil
29. Lukovë
30. Orikum

### K0106_01 – Numește un oraș industrial din această regiune.
Granice: Orașe cunoscute pentru industria grea (siderurgie, chimie, petrol, minerit sau energie din cărbune). Nu contează orașele cunoscute doar pentru industria ușoară, comerț sau turism.
Osnovni popis: Ploiești; Galați; Hunedoara; Elbasan; Stara Zagora; Pernik; Reșița; Craiova; Pitești; Brașov; Baia Mare; Petroșani; Onești; Câmpina; Slatina; Turda; Copșa Mică; Kozani; Ptolemaida; Megalopoli; Elefsina; Volos; Lavrio; Thessaloniki; Dimitrovgrad; Bobov Dol; Burgas; Ruse; Devnya; Vratsa; Fier; Ballsh; Kuçova; Bulqizë
Novi:
1. Târgoviște
2. Râmnicu Vâlcea
3. Turceni
4. Rovinari
5. Motru
6. Oțelu Roșu
7. Călan
8. Zlatna
9. Târgu Jiu
10. Tulcea
11. Slobozia
12. Giurgiu
13. Călărași
14. Bacău
15. Roman
16. Deva
17. Piatra Neamț
18. Săvinești
19. Făgăraș
20. Victoria
21. Zărnești
22. Cugir
23. Vulcan
24. Lupeni
25. Năvodari
26. Medgidia
27. Cernavodă
28. Rîbnița
29. Pirdop
30. Madan
31. Kozloduy
32. Svishtov
33. Galabovo
34. Radnevo
35. Maritsa Iztok
36. Aspropyrgos
37. Corint
38. Agioi Theodoroi
39. Distomo
40. Antikyra
41. Larymna
42. Amyntaio
43. Patos
44. Selenicë
45. Memaliaj
46. Rubik

### K0202_01 – Numește un pas montan (trecătoare sau drum peste un lanț montan) din această regiune.
Granice: Doar numele unui pas peste munți; nu munții, vârfurile, lacurile sau localitățile de lângă pas.
Osnovni popis: Termopile; Șipka; Predeal; Bran; Oituz; Bâlea; Katara; Troian; Turnu Roșu; Tihuța; Ghimeș
Novi:
1. Prislop
2. Mestecăniș
3. Bratocea
4. Vâlcan
5. Întorsura Buzăului
6. Gutâi
7. Rucăr-Bran
8. Predel
9. Beklemeto
10. Petrohan
11. Kresna
12. Tempi
13. Sarantaporo
14. Domokos
15. Llogara
16. Qafa e Thanës
17. Qafa e Krrabës
18. Qafa e Shtamës
19. Qafa e Valbonës

### K0202_03 – Numește un sat sau o localitate mică, situată în munți, cunoscută de turiști.
Granice: Doar sate sau localități mici la munte; nu orașe mari, stațiuni cu mii de locuitori sau pasuri și vârfuri.
Osnovni popis: Theth; Valbona; Bran; Koprivshtitsa; Zheravna; Papigo; Monodendri
Novi:
1. Fundata
2. Moieciu
3. Măgura
4. Rucăr
5. Șirnea
6. Arieșeni
7. Rimetea
8. Roșia Montană
9. Ieud
10. Sâmbăta de Sus
11. Shiroka Laka
12. Leshten
13. Kovachevitsa
14. Gela
15. Dobarsko
16. Bozhentsi
17. Momchilovtsi
18. Govedartsi
19. Tsepelovo
20. Aristi
21. Kipoi
22. Kapesovo
23. Vitsa
24. Syrrako
25. Kalarrytes
26. Makrinitsa
27. Tsagarada
28. Zagora
29. Portaria
30. Vizitsa
31. Milies
32. Dimitsana
33. Stemnitsa
34. Vytina
35. Lagadia
36. Arachova
37. Metsovo
38. Voskopojë
39. Dardhë
40. Vithkuq
41. Boga
42. Razëm
43. Vermosh

### K0203_01 – Numește o capitală a unei țări situate complet în afara Europei.
Granice: Valabil doar pentru capitalele statelor suverane situate complet în afara Europei; nu se acceptă Ankara, Moscova, Baku, Tbilisi, Erevan, Nicosia și Ierusalim, nici orașe care nu sunt capitale.
Osnovni popis: Washington; Beijing; Tokyo; Seul; New Delhi; Cairo; Singapore; Bangkok; Riad; Teheran; Bagdad; Beirut; Amman; Kabul; Islamabad; Dhaka; Kathmandu; Hanoi; Jakarta; Manila; Kuala Lumpur; Abu Dhabi; Ottawa; Ciudad de México; Brasilia; Buenos Aires; Santiago de Chile; Lima; Bogotá; Caracas; Havana; Rabat; Tunis; Alger; Nairobi; Addis Abeba; Abuja; Dakar; Accra; Kinshasa; Pretoria; Canberra; Wellington; Tashkent; Astana; Ulan Bator; Pyongyang; Doha; Kuweit; Sanaa; Damasc; Panama; Guatemala; Montevideo; Quito
Novi:
1. Brazzaville
2. Luanda
3. Maputo
4. Harare
5. Lusaka
6. Windhoek
7. Gaborone
8. Antananarivo
9. Dodoma
10. Kampala
11. Kigali
12. Bujumbura
13. Mogadiscio
14. Djibouti
15. Asmara
16. Khartoum
17. Juba
18. N'Djamena
19. Niamey
20. Bamako
21. Ouagadougou
22. Nouakchott
23. Conakry
24. Freetown
25. Monrovia
26. Yamoussoukro
27. Lomé
28. Porto-Novo
29. Libreville
30. Malabo
31. Yaoundé
32. Bangui
33. Lilongwe
34. Maseru
35. Mbabane
36. Port Louis
37. Victoria
38. Moroni
39. Praia
40. Banjul
41. Bissau
42. Tripoli
43. Colombo
44. Thimphu
45. Naypyidaw
46. Vientiane
47. Phnom Penh
48. Bandar Seri Begawan
49. Dili
50. Manama
51. Muscat
52. Dușanbe
53. Bișkek
54. Așgabat
55. Port Moresby
56. Suva
57. Apia
58. Nuku'alofa
59. Port Vila
60. Honiara
61. Tarawa
62. Funafuti
63. Kingston
64. Port-au-Prince
65. Santo Domingo
66. Nassau
67. Bridgetown
68. Castries
69. Port of Spain
70. Belmopan
71. San Salvador
72. Tegucigalpa
73. Managua
74. San José
75. La Paz
76. Sucre
77. Asunción
78. Paramaribo
79. Georgetown
80. Malé

### K0301_01 – Numește lucruri pe care le întâlnești pe o călătorie lungă pe autostradă
Granice: Obiecte, locuri sau situații de pe drum (nu orașe, nu mașini).
Osnovni popis: Casă de taxare; Zonă de servicii; Benzinărie; Vamă la frontieră; Lucrări rutiere; Radar; Ambuteiaj; Control de poliție; Accident rutier; Bandă de urgență; Parcare pentru camioane; Pod; Ceață sau ploaie puternică; Animale pe carosabil
Novi:
1. Tunel
2. Restaurant de drum
3. Stație de încărcare electrică
4. Panouri publicitare
5. Marcaje rutiere
6. Indicatoare rutiere
7. Camere de supraveghere
8. Stâlpi kilometrici
9. Rovinietă (Vinietă)
10. Mașină de remorcare
11. Restricții de viteză
12. Panouri de informare trafic
13. Zăpadă și polei
14. Camioane
15. Toaletă publică
16. Parapet
17. Pasaj superior

### K0302_01 – Numește o profesie sau o funcție din personalul căilor ferate, care lucrează în gară sau în tren.
Granice: Doar profesii și funcții ale personalului feroviar (nu companii, nu instituții, nu locuri de muncă din afara căii ferate).
Osnovni popis: Mecanic de locomotivă; Conductor de tren; Șef de gară; Revizor; Casier; Însoțitor de tren; Semnalist; Dispecer; Manevrant; Impiegat de mișcare
Novi:
1. Acar
2. Frânar
3. Ajutor de mecanic
4. Revizor de vagoane
5. Fochist
6. Șef de manevră
7. Operator de ghișeu
8. Agent comercial
9. Linier
10. Întreținător de linie
11. Macazist
12. Barieraș
13. Taxator

### K0302_02 – Numește o linie feroviară panoramică sau de munte din regiune, populară printre turiști (inclusiv linii cu cremalieră sau linii istorice cu abur).
Granice: Trebuie să fie o linie de cale ferată din AL, BG, GR, MD sau RO, cu caracter turistic sau istoric. Nu se acceptă linii de metrou, tramvai sau linii obișnuite de transport fără atracție turistică.
Osnovni popis: Diakopto–Kalavryta; Trenul Pelionului; Mocănița de pe Valea Vaserului; Mocănița Mărginimii Sibiului; Linia Septemvri–Dobrinishte
Novi:
1. Mocănița Covasna–Comandău
2. Linia Oravița–Anina
3. Mocănița Moldovița
4. Linia Valea Prahovei
5. Linia Valea Oltului
6. Trenul Katakolo–Olympia
7. Linia Sofia–Mezdra (Cheile Iskarului)

### K0303_01 – Numește un tip de vehicul care circulă pe drum în Europa de Sud-Est
Granice: Doar vehicule rutiere; nu trenuri, tramvaie, nave sau avioane.
Osnovni popis: Autoturism; Autobuz; Autocar; Camion; Microbuz; Dubă; Motocicletă; Scuter; Tractor; Taxi; Ambulanță; Remorcă; Autocisternă; Autospecială; Trotinetă electrică; Autobasculantă; Tuk-tuk; Căruță; Troleibuz
Novi:
1. SUV (Autoturism de teren)
2. Berlină
3. Cabriolet (Decapotabilă)
4. Monovolum
5. Break (Combi)
6. Coupe
7. Pick-up
8. Autobuz articulat
9. Autogunoieră
10. Motoretă
11. Bicicletă
12. ATV (Quad)
13. Autobetonieră
14. Plug de zăpadă
15. Autorulotă
16. Autoutilitară
17. Limuzină
18. Autotren

### K0303_02 – Numește o greșeală de conducere pentru care un șofer poate primi amendă sau poate fi oprit de poliție în Europa de Sud-Est
Granice: Doar încălcări ale regulilor de circulație pe drum; nu accidente, furturi sau alte infracțiuni fără legătură cu traficul.
Osnovni popis: Exces de viteză; Conducere sub influența alcoolului; Trecerea pe semaforul roșu; Telefonul ținut în mână la volan; Nefolosirea centurii de siguranță; Depășire pe linie continuă; Neacordarea priorității; Parcare pe trotuar; Conducere pe sensul opus; Conducere fără permis; Lipsa asigurării RCA; Circulație cu farurile stinse; Lipsa rovinietei; Rularea pe banda de urgență
Novi:
1. Nerespectarea distanței de siguranță
2. Nerespectarea semnelor de circulație
3. Întoarcere interzisă
4. Staționare interzisă
5. Neoprire la semnul Stop
6. Nepurtarea căștii de protecție
7. Transport necorespunzător al copiilor
8. Lipsa ITP
9. Viteză neadaptată
10. Folosirea abuzivă a claxonului
11. Parcare pe locul persoanelor cu dizabilități
12. Conducere sub influența drogurilor
13. Nesemnalizarea schimbării direcției
14. Lipsa anvelopelor de iarnă
15. Depășire neregulamentară

### K0304_01 – Numește o companie aeriană care zboară spre sau în interiorul regiunii Balcanilor de Sud-Est, inclusiv low-cost
Granice: Contează companiile care operează zboruri către sau între țările regiunii (AL, BG, GR, MD, RO), inclusiv low-cost; nu contează companiile care nu zboară în regiune.
Osnovni popis: TAROM; Wizz Air; Ryanair; Aegean Airlines; Lufthansa; easyJet; Turkish Airlines; Air Serbia; Pegasus Airlines; Austrian Airlines; Vueling; Eurowings; Air France; Sky Express
Novi:
1. Olympic Air
2. Bulgaria Air
3. HiSky
4. Air Moldova
5. FlyOne
6. Air Albania
7. Albawings
8. Transavia
9. KLM
10. British Airways
11. Swiss
12. Brussels Airlines
13. ITA Airways
14. LOT
15. Czech Airlines
16. airBaltic
17. Norwegian
18. SAS
19. Finnair
20. TAP
21. Iberia
22. Emirates
23. Qatar Airways
24. Etihad Airways
25. Condor
26. TUI fly
27. Jet2
28. Smartwings
29. Lauda (Laudamotion)
30. Volotea
31. El Al
32. EgyptAir
33. SunExpress
34. Edelweiss
35. Discover Airlines
36. Luxair
37. Delta
38. Air Montenegro
39. Bulgarian Air Charter

### K0304_02 – Numește o profesie din aviație, din zbor sau de la sol, care există în aviația civilă
Granice: Contează funcțiile din aviația civilă legate de echipajul de zbor, de personalul de sol sau de control; nu contează profesiile din alte domenii.
Osnovni popis: Pilot; Stewardesă; Controlor de trafic aerian; Comandant de bord; Copilot; Mecanic de aeronave; Agent de check-in; Agent de handling; Încărcător de bagaje; Dispecer de zbor; Meteorolog aeronautic
Novi:
1. Inginer de zbor
2. Navigator
3. Agent de securitate aeroportuară
4. Agent de poartă
5. Agent de rampă
6. Pompier aeroportuar
7. Instructor de zbor
8. Șef de cabină
9. Agent de bilete
10. Controlor de apropiere
11. Inspector de siguranță aeronautică
12. Medic aeronautic

### K0305_01 – Numește ceva ce fac de obicei pasagerii în timp ce călătoresc cu autobuzul, tramvaiul sau metroul din această regiune.
Granice: Activități obișnuite ale pasagerilor în vehicul; nu reguli, nu obiecte și nu activitățile șoferului sau controlorului.
Osnovni popis: Citește (ziar, carte); Vorbește la telefon; Se uită pe telefon; Ascultă muzică cu căștile; Doarme; Stă în picioare și se ține de bară; Cedează locul; Validează biletul; Se uită pe geam; Discută cu prietenii; Lucrează pe laptop; Mănâncă gustări; Ține sacoșe sau bagaje în brațe; Cumpără bilet de la controlor; Mănâncă semințe de floarea-soarelui
Novi:
1. Joacă jocuri pe telefon
2. Trimite mesaje
3. Urmărește filme sau seriale
4. Ascultă podcasturi
5. Se machiază
6. Urmărește stațiile
7. Bea cafea
8. Cumpără bilet de la șofer
9. Se sprijină de ușă
10. Coboară la stație
11. Se îmbrâncește
12. Ascultă conversațiile altora
13. Face rebusuri
14. Învață
15. Face poze
16. Se uită la ceilalți pasageri
17. Trece banii pentru bilet din mână în mână

### K0401_01 – Numește un lac natural sau mare pe al cărui mal se află un oraș cunoscut din Europa de Sud-Est
Granice: Doar lacuri naturale sau mari cu un oraș numit pe mal; numele lacului contează, numele orașului nu.
Osnovni popis: Ohrid; Shkodra; Techirghiol; Pomorie; Kastoria; Pamvotida; Burgas
Novi:
1. Marea Neagră
2. Marea Egee
3. Marea Ionică
4. Marea Adriatică
5. Marea Mediterană
6. Prespa
7. Siutghiol
8. Razim
9. Sinoe
10. Varna (Lacul Varna)
11. Beloslav
12. Atanasovsko
13. Mandra
14. Trichonida
15. Vistonida
16. Butrint
17. Ghidighici
18. Valea Morilor
19. Sfânta Ana

### K0401_02 – Numește un lac de acumulare artificial, creat de un baraj, din Europa de Sud-Est
Granice: Doar lacuri create artificial prin baraj; lacurile naturale nu contează.
Osnovni popis: Vidraru; Bicaz; Porțile de Fier; Iskar; Batak; Koprinka; Kremasta; Plastiras; Mornos; Dubăsari; Fierza; Koman
Novi:
1. Vidra
2. Siriu
3. Paltinu
4. Tarnița
5. Fântânele
6. Gilău
7. Beliș
8. Stânca-Costești
9. Poiana Uzului
10. Gura Apelor
11. Cinciș
12. Surduc
13. Leșu
14. Pecineagu
15. Dridu
16. Belci
17. Lotru
18. Studen Kladenets
19. Ivaylovgrad
20. Kardzhali
21. Zhrebchevo
22. Ogosta
23. Tsonevo
24. Dospat
25. Vacha
26. Beli Iskar
27. Pchelina
28. Ticha
29. Polyfytos
30. Kastraki
31. Stratos
32. Ladonas
33. Marathon
34. Kerkini
35. Thesavros
36. Platanovrysi
37. Smokovo
38. Evinos
39. Pournari
40. Sfikia
41. Vau i Dejës
42. Banjë
43. Ulëz
44. Shkopet
45. Moglicë
46. Ghidighici
47. Cuciurgan

### K0402_02 – Numește o chei, un canion sau o peșteră naturală din Albania, Bulgaria, Grecia sau România, vizitată de turiști; tuneluri și mine construite de om nu contează.
Granice: 
Osnovni popis: Cheile Bicazului; Cheile Turzii; Cheile Nerei; Cheile Radesei; Samaria; Vikos; Scărișoara; Prohodna; Magura; Ledenika; Devetashka; Ialomicioara; Muierilor; Diros; Petralona; Pellumbas; Lengarica; Osum
Novi:
1. Cheile Sohodolului
2. Cheile Cernei
3. Cheile Șugăului
4. Cheile Vârghișului
5. Cheile Întregalde
6. Cheile Râmeților
7. Cheile Dobrogei
8. Cheile Dâmbovicioarei
9. Cheile Zănoagei
10. Cheile Galbenei
11. Peștera Urșilor
12. Peștera Meziad
13. Peștera Vântului
14. Peștera Ponicova
15. Peștera Cloșani
16. Peștera Polovragi
17. Peștera Bolii
18. Peștera Topolnița
19. Peștera Limanu
20. Peștera Comarnic
21. Peștera Huda lui Papară
22. Saeva Dupka
23. Bacho Kiro
24. Uhlovitsa
25. Snezhanka
26. Yagodina
27. Orlova Chuka
28. Cheile Trigradului
29. Gâtul Diavolului (Dyavolsko Garlo)
30. Cheile Iskarului
31. Cheile Buynovo
32. Cheile Kresna
33. Cheile Rouvas
34. Cheile Aoos
35. Cheile Tempi
36. Cheile Kourtaliotiko
37. Cheile Imbros
38. Cheile Agia Irini
39. Peștera Dikteon
40. Peștera Melidoni
41. Peștera Perama
42. Peștera Alistrati
43. Peștera Drogarati
44. Peștera Melissani
45. Peștera Lacurilor (Kastria)
46. Cheile Vouraikos
47. Cheile Lousios
48. Cheile Gjipe
49. Cheile Holta

### K0403_02 – Numește o peninsulă sau un cap din Europa de Sud-Est.
Granice: Peninsule, capuri și promontorii cu nume; insulele nu contează.
Osnovni popis: Peloponez; Halkidiki; Capul Sounion; Muntele Athos; Pilion; Mani; Kassandra; Capul Kaliakra; Capul Midia; Capul Emine; Karaburun; Capul Matapan
Novi:
1. Peninsula Balcanică
2. Sithonia
3. Capul Shabla
4. Capul Maslen Nos
5. Capul Rodoni
6. Capul Gjuhëz
7. Capul Pali
8. Methana
9. Capul Maleas
10. Peninsula Argolida
11. Capul Skyllaion

### K0404_01 – Numește o pădure sau o regiune împădurită mare din Albania, Bulgaria, Grecia, Moldova sau România.
Granice: Numele unei păduri, al unui codru sau al unei regiuni împădurite; nu contează copacii individuali, parcurile sau pădurile fără nume propriu.
Osnovni popis: Pădurea Băneasa; Pădurea Hoia-Baciu; Codrii Vlăsiei; Pădurea Letea; Pădurea Comana; Codrii; Pădurea Dadia
Novi:
1. Pădurea Snagov
2. Pădurea Domnească
3. Pădurea Cernica
4. Pădurea Neagră
5. Pădurea Craiului
6. Codrii Cosminului
7. Codrii Tigheciului
8. Pădurea Caraorman
9. Pădurea Sinca
10. Pădurea Slătioara
11. Pădurea Izvoarele Nerei
12. Pădurea Bârnova
13. Longoz
14. Parangalitsa
15. Ludogorie
16. Valia Calda
17. Frakto
18. Perivoli
19. Strofylia
20. Pădurea Evros
21. Pădurea Rodopi
22. Pădurea Llogara
23. Pădurea Lurë
24. Pădurea Divjakë
25. Pădurea Dajti
26. Pădurea Shebenik

### K0405_02 – Numește o arie naturală protejată din regiune care nu este parc național.
Granice: Doar arii protejate cu nume propriu care nu sunt parcuri naționale, de exemplu parcuri naturale sau rezervații ale biosferei, situate în una dintre țările regiunii.
Osnovni popis: Delta Dunării; Porțile de Fier; Bucegi; Vitoșa; Codrii; Srebarna; Comana; Strandja; Psiloritis; Balta Mică a Brăilei
Novi:
1. Parcul Natural Apuseni
2. Parcul Natural Văcărești
3. Parcul Natural Vânători-Neamț
4. Parcul Natural Putna-Vrancea
5. Parcul Natural Lunca Mureșului
6. Grădiștea Muncelului-Cioclovina
7. Lunca Joasă a Prutului
8. Platoul Mehedinți
9. Țara Hațegului
10. Pietrosul Mare
11. Letea
12. Caraorman
13. Tinovul Mohoș
14. Rila Monastery
15. Vrachanski Balkan
16. Persina
17. Rusenski Lom
18. Sinite Kamani
19. Shumensko Plato
20. Bulgarka
21. Belasitsa
22. Ropotamo
23. Parangalitsa
24. Delta Evros
25. Kerkini
26. Koroneia
27. Delta Axios
28. Delta Nestos
29. Mesolonghi-Aitoliko
30. Vistonida
31. Kune-Vain
32. Pishë Poro-Nartë
33. Plaiul Fagului
34. Pădurea Domnească
35. Prutul de Jos
36. Iagorlîc
37. Beleu

### K0406_01 – Numește un pod celebru peste un râu din regiune.
Granice: Doar poduri cu nume proprii peste râuri (inclusiv Dunărea); nu poduri peste mări, canale sau pasarele fără nume.
Osnovni popis: Podul Prieteniei; Podul Anghel Saligny; Podul lui Traian; Podul din Arta; Podul Plaka; Podul Kokkori
Novi:
1. Podul Dunării 2 (Vidin-Calafat)
2. Podul Brăila
3. Podul Minciunilor
4. Podul Basarab
5. Podul Stambolov
6. Podul Acoperit din Lovech
7. Podul Diavolului (Ardino)
8. Kadin Most
9. Podul Leilor
10. Podul Konitsa
11. Podul Kalogeriko
12. Podul Gorgopotamos
13. Ura e Mesit
14. Podul Gorica
15. Podul Tabakëve

### K0406_02 – Numește o cascadă cu nume propriu din regiune.
Granice: Doar cascade cu nume propriu; nu fântâni, rapide sau cascade fără nume.
Osnovni popis: Cascada Bigăr; Krushuna; Skakavitsa; Kleptuza; Cascadele Edessei
Novi:
1. Cascada Cailor
2. Cascada Urlătoarea
3. Cascada Duruitoarea
4. Cascada Putnei
5. Cascada Șipote
6. Cascada Bohodei
7. Cascada Vânturătoarea
8. Cascada Beușnița
9. Cascada Bâlea
10. Cascada Răchițele
11. Cascada Vălul Miresei
12. Raiskoto Praskalo
13. Cascada Boyana
14. Cascada Skaklya
15. Cascada Pozar
16. Cascada Neda
17. Cascada Polylimnio
18. Cascada Sotira
19. Cascada Grunas
20. Cascada Bogove
21. Cascada Saharna

### K0502_01 – Numește un oraș din Europa pe care oamenii din această regiune îl vizitează des într-un weekend.
Granice: Orașe din Europa în afara celor 5 țări ale regiunii (AL, BG, GR, MD, RO), vizitate pentru un city break de câteva zile; nu țări și nu capitalele țărilor din regiune.
Osnovni popis: Viena; Budapesta; Praga; Berlin; Paris; Roma; Veneția; Milano; Barcelona; Londra; Amsterdam; Cracovia; Varșovia; Belgrad; Florența; Munchen; Bratislava; Ljubljana; Zagreb
Novi:
1. Istanbul
2. Madrid
3. Lisabona
4. Porto
5. Bruxelles
6. Bruges
7. Copenhaga
8. Stockholm
9. Oslo
10. Helsinki
11. Dublin
12. Edinburgh
13. Valencia
14. Sevilla
15. Malaga
16. Lyon
17. Nisa
18. Marsilia
19. Bologna
20. Verona
21. Torino
22. Neapole
23. Pisa
24. Genova
25. Salzburg
26. Innsbruck
27. Graz
28. Hamburg
29. Dresda
30. Köln
31. Frankfurt
32. Düsseldorf
33. Stuttgart
34. Nürnberg
35. Zürich
36. Geneva
37. Luzern
38. Dubrovnik
39. Split
40. Zadar
41. Kotor
42. Budva
43. Podgorica
44. Sarajevo
45. Mostar
46. Novi Sad
47. Skopje
48. Ohrid
49. Tallinn
50. Riga
51. Vilnius
52. Wrocław
53. Gdańsk
54. Poznań
55. Brno
56. Košice
57. Valletta
58. Palermo
59. Catania
60. Liverpool
61. Manchester
62. Glasgow

### K0601_01 – Numește o unealtă de grădină care se folosește manual (fără motor).
Granice: Unelte acționate manual, folosite în grădină sau pe câmp; fără unelte cu motor sau electrice.
Osnovni popis: Sapă; Greblă; Lopată; Târnăcop; Cazma; Furcă; Seceră; Coasă; Foarfecă de grădină; Foarfecă pentru gard viu; Stropitoare; Hârleț; Ferăstrău de grădină; Plantator
Novi:
1. Cuțit de grădină
2. Foarfecă de tuns iarba
3. Foarfecă pentru crengi
4. Greblă pentru frunze
5. Roabă
6. Burghiu de pământ
7. Mătură de crengi
8. Pulverizator manual
9. Cuțit de altoit
10. Cultivator manual

### K0602_02 – Numește o mașină sau un vehicul folosit la ferma agricolă.
Granice: Vehicule și mașini agricole pentru lucrările din fermă și de pe câmp; fără unelte de mână.
Osnovni popis: tractor; combină; plug; semănătoare; remorcă; pulverizator; grapă; cultivator; cositoare; mașină de muls; presă de balotat; motocultor
Novi:
1. încărcător frontal
2. tocător de furaje
3. greblă rotativă
4. combină de porumb
5. mașină de recoltat cartofi
6. mașină de recoltat sfeclă
7. mașină de plantat cartofi
8. scarificator
9. disc
10. tăvălug
11. mașină de împrăștiat îngrășăminte
12. încărcător telescopic
13. mixer de furaje
14. combină de struguri
15. pivot de irigare
16. pompă de irigare
17. treierătoare
18. vânturătoare
19. batoză

### K0603_01 – Numește un adeziv, un chit sau un sigilant folosit pentru lipit, umplut goluri sau etanșat în construcții și reparații.
Granice: Materiale (produse sau substanțe) pentru lipit, umplut sau etanșat; nu unelte precum spatula sau pistolul de silicon.
Osnovni popis: Silicon; Mortar; Spumă poliuretanică; Chit; Clei de lemn; Clei pentru tapet; Adeziv pentru gresie; Rășină epoxidică; Glet; Clei de oase; Clei de cazeină
Novi:
1. Adeziv de montaj
2. Lipici
3. Adeziv instant (Super-clei)
4. Cianoacrilat
5. Clei PVA
6. Adeziv de contact
7. Mastic
8. Cauciuc lichid
9. Adeziv bituminos
10. Adeziv poliuretanic
11. Etanșant acrilic
12. Chit de geam
13. Chit epoxidic
14. Chit pentru lemn
15. Adeziv bicomponent
16. Pastă de etanșare
17. Bandă de teflon
18. Adeziv termofuzibil

### K0603_02 – Numește un material care izolează în construcții împotriva frigului, căldurii, zgomotului sau apei.
Granice: Materiale de izolare termică, fonică sau de impermeabilizare; nu ferestre, uși sau sisteme constructive întregi.
Osnovni popis: Vată minerală; Polistiren; Polistiren extrudat; Bitum; Folie de polietilenă; Membrană PVC; Plută; Lână de oaie; Perlit; Vermiculit
Novi:
1. Spumă poliuretanică
2. Fibre de lemn
3. Celuloză
4. Paie
5. Stuf
6. Cânepă
7. Spumă de polietilenă
8. Pâslă
9. Argilă expandată
10. Spumă de sticlă
11. Cauciuc sintetic
12. Hidroizolație lichidă
13. Folie reflectorizantă
14. BCA (Beton celular autoclavizat)
15. Lut cu paie

### K0604_01 – Numește o piesă de feronerie pentru uși sau ferestre.
Granice: Piese mecanice montate pe ușă sau pe fereastră (balamale, broască, mâner, zăvor etc.); nu se acceptă ușa sau fereastra în sine, geamul, șuruburile sau diblurile.
Osnovni popis: Balama; Broască; Mâner; Zăvor; Clanță; Yală; Buton de ușă; Închizător de ușă; Cremonă; Opritor de ușă
Novi:
1. Vizor
2. Lanț de siguranță
3. Șild
4. Rozetă
5. Bară antipanică
6. Închizătoare magnetică
7. Șină pentru ușă glisantă
8. Rolă pentru ușă glisantă
9. Lacăt
10. Balama ascunsă
11. Manetă de fereastră
12. Contraplacă

### K0605_01 – Numește o construcție mare pentru drumuri sau infrastructură (pod, tunel, baraj, drum)
Granice: Doar construcții de infrastructură rutieră sau hidrotehnică; nu mașini de șantier, nu clădiri
Osnovni popis: pod; tunel; baraj; autostradă; șosea; viaduct; dig; pasaj; pasarelă; pasaj subteran; canal; drum expres; serpentină; stăvilar
Novi:
1. ecluză
2. pod suspendat
3. sens giratoriu
4. intersecție denivelată
5. nod rutier
6. centură ocolitoare
7. drum național
8. drum județean
9. podeț
10. canal de irigații
11. terasament
12. zid de sprijin
13. șanț
14. rigolă

### K0605_02 – Numește un fel de clădire după folosința ei (locuit, muncă, cult, școală)
Granice: Clădiri după folosință; nu materiale de construcție, nu stiluri arhitecturale, nu încăperi
Osnovni popis: casă; biserică; școală; spital; fabrică; magazin; hotel; bloc; gară; moschee; muzeu; teatru; sinagogă; cazarmă; depozit; închisoare; han; cramă
Novi:
1. bancă
2. primărie
3. tribunal
4. poștă
5. bibliotecă
6. universitate
7. grădiniță
8. cinematograf
9. stadion
10. sală de sport
11. autogară
12. restaurant
13. cafenea
14. mănăstire
15. capelă
16. catedrală
17. pensiune
18. vilă
19. cabană
20. hambar
21. grajd
22. siloz
23. moară
24. atelier
25. clădire de birouri
26. hală
27. centru comercial
28. farmacie
29. policlinică
30. secție de poliție
31. cămin
32. operă
33. filarmonică
34. casă de cultură
35. cămin cultural
36. cazinou

### K0606_01 – Numește un tip de lampă sau de corp de iluminat dintr-o locuință.
Granice: Lămpi și corpuri de iluminat montate sau așezate într-o casă sau un apartament (tavan, perete, masă, podea); nu becuri, nu lanterne, nu iluminat stradal.
Osnovni popis: lustră; lampă de masă; aplică; lampadar; spot; plafonieră; veioză; tub fluorescent; lampă cu petrol; girandolă
Novi:
1. abajur
2. lampă cu LED
3. bandă LED
4. lampă de citit
5. lampă lava
6. lampă de sare
7. lampă pendul
8. corp de iluminat încastrat
9. șină cu spoturi
10. lampă de veghe
11. lampă Tiffany

### K0606_02 – Numește un textil folosit pentru a decora o cameră.
Granice: Obiecte textile pentru amenajarea și decorarea camerelor (perdele, covoare, pernuțe, cuverturi, fețe de masă); nu haine, nu țesături de îmbrăcăminte și nu materiale de construcție.
Osnovni popis: perdea; covor; pernă; față de masă; cuvertură; stor; preș; mochetă; pled; tapiserie
Novi:
1. voal
2. husă de canapea
3. husă de fotoliu
4. șervet
5. goblen
6. macrame
7. ștergar
8. carpetă
9. traversă
10. husă de scaun
11. lăicer
12. scoarță
13. chilim (kilim)
14. flokati
15. pătură

### K0701_01 – Numește un meseriaș care vine acasă să repare sau să instaleze ceva.
Granice: Meserii care lucrează la domiciliu pentru reparații sau instalații. Nu sunt incluse meseriile de construcție a clădirilor noi și profesiile de birou.
Osnovni popis: Instalator; Electrician; Zugrav; Tâmplar; Lăcătuș; Geamgiu; Parchetar; Frigotehnist; Centralist; Antenist; Sobar
Novi:
1. Faianțar
2. Zidar
3. Tencuitor
4. Reparator de electrocasnice
5. Tehnician service
6. Reparator TV
7. Tehnician IT
8. Instalator de gaze
9. Dezinsector
10. Desfundător de canalizare
11. Coșar
12. Montator de termopane
13. Montator de mobilă
14. Rigipsar
15. Tapițer
16. Tinichigiu
17. Acoperișar
18. Dulgher
19. Montator de aer condiționat
20. Reparator de mașini de spălat
21. Montator de panouri solare
22. Meșter
23. Om bun la toate

### K0702_02 – Numește un instrument sau aparat medical folosit de medici sau asistente.
Granice: Un obiect concret din îngrijirea medicală; fără medicamente, fără analize sau examinări, fără secțiile spitalului.
Osnovni popis: stetoscop; termometru; tensiometru; seringă; bisturiu; ac; defibrilator; ventilator; branulă; cateter; glucometru; foarfece chirurgicale; pensă chirurgicală; incubator; targă; mască de oxigen; pulsoximetru; monitor de funcții vitale; perfuzor; nebulizator; sondă; masă de operație; oftalmoscop; otoscop; dermatoscop; speculum; ciocan reflex
Novi:
1. electrocardiograf (EKG; aparat EKG)
2. ecograf (aparat de ecografie)
3. aparat de radiografie (aparat de raze X)
4. tomograf
5. laringoscop
6. endoscop
7. laparoscop
8. autoclav
9. sterilizator
10. spirometru
11. aspirator chirurgical
12. lampă de operație
13. aparat de anestezie
14. aparat de dializă
15. stimulator cardiac (pacemaker)
16. garou
17. canulă
18. tub de intubație
19. dren
20. clemă chirurgicală
21. depărtător chirurgical
22. chiuretă
23. trocar
24. port-ac
25. ac de sutură
26. spatulă linguală
27. mănuși chirurgicale
28. mască chirurgicală
29. pat de spital
30. scaun cu rotile (cărucior pentru bolnavi)
31. cârje
32. cadru de mers
33. negatoscop
34. cântar medical

### K0703_01 – Numește o meserie veche care a dispărut sau este aproape dispărută în Balcani.
Granice: Meserii care erau comune cândva și astăzi sunt rare sau au dispărut; nu meserii moderne și nu meserii legate de țesut sau îmbrăcăminte.
Osnovni popis: Vizitiu; Telegrafist; Lampagiu; Liftier; Argat; Telefonist; Lumânărar; Cărăuș; Pisar
Novi:
1. Fierar
2. Potcovar
3. Rotar
4. Dogar
5. Ceasornicar
6. Tinichigiu
7. Bărbier
8. Lăutar
9. Căldărar
10. Ciubotar
11. Cizmar
12. Opincar
13. Olar
14. Morar
15. Birjar
16. Hangiu
17. Tăbăcar
18. Funar
19. Plutaș
20. Cărbunar
21. Sacagiu
22. Gornic
23. Lăptar
24. Șelar
25. Hamal
26. Cărămidar
27. Pălărier
28. Săpunar
29. Pietrar
30. Salahor

### K0703_02 – Numește o meserie care produce, repară sau prelucrează țesături, haine sau covoare.
Granice: Meserii legate de cusut, țesut, tricotat, broderie sau covoare; nu magazine de haine și nu meserii care lucrează cu lemnul sau metalul.
Osnovni popis: Croitor; Țesător; Cojocar; Covorar; Tricoteză; Broder; Blănar; Modistă; Dantelar; Spinător
Novi:
1. Cusătoreasă
2. Pălărier
3. Cămășar
4. Tapițer
5. Cârpaci
6. Ciorapar
7. Mănușar
8. Pâslar
9. Dărăcitor
10. Macrameist
11. Țesător de covoare
12. Țesător de chilimuri
13. Croitor pentru bărbați
14. Croitor de rochii de mireasă
15. Pieptănător de lână
16. Perdelar

### K0705_01 – Numește un departament sau o funcție dintr-o firmă.
Granice: Departamente (ex. resurse umane) și titluri de post dintr-o companie; nu profesii a căror sarcină principală sunt banii, cifrele sau facturile.
Osnovni popis: Resurse umane; Marketing; Vânzări; Director general; Manager; IT; Logistică; Achiziții; Juridic; Relații publice; Secretară; Recepționer; Asistent manager; Relații cu clienții; Cercetare și dezvoltare; Producție; Protecția muncii; Responsabil cu conformitatea
Novi:
1. Director de vânzări
2. Director de marketing
3. Director operațional
4. Securitate
5. Audit intern
6. Control calitate
7. Administrativ
8. Mentenanță
9. Transport
10. Depozit
11. Magazioner
12. Șef de depozit
13. Șef de echipă
14. Șef de departament
15. Șef de secție
16. Șef de proiect
17. Manager de proiect
18. Manager de produs
19. Manager de vânzări
20. Administrator
21. Specialist HR
22. Dezvoltator
23. Programator
24. Administrator de sistem
25. Suport tehnic
26. Call center
27. Serviciu clienți
28. Recrutare
29. Salarizare
30. Planificare
31. Strategie
32. Design
33. Management
34. Președinte
35. Vicepreședinte
36. Consiliu de administrație
37. Director adjunct
38. Șef de birou
39. Coordonator
40. Asistent
41. Stagiar
42. Agent de vânzări
43. Reprezentant comercial
44. Curier
45. Șofer
46. Import-export
47. Comerț exterior
48. Protecția datelor
49. Training și dezvoltare
50. Relații cu investitorii
51. Dezvoltare afaceri
52. Calitate
53. Inovare
54. Sustenabilitate

### K0705_02 – Numește un document folosit de firme sau de persoane în afaceri și în administrație.
Granice: Documente scrise (ex. factură, contract); nu obiecte, sisteme sau nume de instituții.
Osnovni popis: Factură; Contract; Chitanță; CV; Ofertă; Comandă; Extras de cont; Declarație pe propria răspundere; Ordin de plată; Scrisoare de intenție; Aviz de expediție; Proces-verbal; Procură
Novi:
1. Bon fiscal
2. Cec
3. Cerere
4. Adeverință
5. Certificat
6. Certificat de naștere
7. Certificat de căsătorie
8. Diplomă
9. Contract de vânzare-cumpărare
10. Contract de închiriere
11. Contract de prestări servicii
12. Act adițional
13. Extras de carte funciară
14. Testament
15. Hotărâre
16. Decizie
17. Notificare
18. Somație
19. Citație
20. Reclamație
21. Plângere
22. Petiție
23. Memoriu
24. Raport
25. Referat
26. Fișă de post
27. Registru
28. Declarație fiscală
29. Bilanț contabil
30. Cerere de ofertă
31. Factură proformă
32. Bon de livrare
33. Dispoziție de plată
34. Foaie de parcurs
35. Ordin de deplasare
36. Delegație
37. Adresă
38. Scrisoare de recomandare
39. Act constitutiv
40. Statut
41. Regulament intern
42. Decont
43. Certificat de garanție
44. Poliță de asigurare
45. Cerere de concediu
46. Cerere de demisie
47. Mandat
48. Bilet la ordin
49. Aviz de însoțire a mărfii
50. Proces-verbal de predare-primire

### K0706_02 – Numește un tip de fișier folosit pe calculator.
Granice: Extensii sau formate de fișiere obișnuite pe calculator (documente, imagini, muzică, filme, arhive, programe); nu nume de programe, nu sisteme de operare, nu foldere.
Osnovni popis: PDF; DOCX; TXT; XLSX; PPTX; JPG; PNG; GIF; MP3; MP4; AVI; MKV; WAV; ZIP; RAR; 7Z; EXE; CSV; HTML; SVG; ISO; DJVU
Novi:
1. PPT
2. ODT
3. RTF
4. BMP
5. TIFF
6. WEBP
7. HEIC
8. PSD
9. FLAC
10. OGG
11. AAC
12. WMA
13. M4A
14. MOV
15. WMV
16. FLV
17. WEBM
18. MPEG
19. TAR
20. GZ
21. APK
22. MSI
23. BAT
24. DLL
25. XML
26. JSON
27. CSS
28. JS
29. PHP
30. PY
31. SQL
32. EPUB
33. MOBI
34. JAR
35. DWG
36. PPS
37. LOG
38. INI
39. ICO
40. DMG
41. MDB

### K0801_01 – Numește mâncăruri coapte sau fripte la cuptor, cunoscute în mai multe țări din Europa de Sud-Est.
Granice: Doar preparate gata făcute (de ex. musaca), nu ingrediente și nu băuturi.
Osnovni popis: Musaca; Burek; Banița; Pastitsio; Gemista; Kleftiko; Gjuvec
Novi:
1. Cartofi la cuptor
2. Pui la cuptor
3. Miel la cuptor
4. Drob de miel
5. Vinete umplute
6. Dovlecei umpluți
7. Fasole la cuptor
8. Plăcintă
9. Plăcintă cu brânză
10. Spanakopita
11. Tiropita
12. Burek cu carne
13. Burek cu brânză
14. Tavë kosi
15. Fërgesë
16. Lakror
17. Papoutsakia
18. Briam
19. Youvetsi
20. Giouvetsi
21. Soutzoukakia
22. Patatnik
23. Tikvenik
24. Zelnik
25. Ghiveci
26. Lasagna
27. Pizza
28. Poale-n brâu
29. Plăcintă dobrogeană
30. Vertuta
31. Sarmale la cuptor
32. Musaca de cartofi
33. Musaca de vinete

### K0801_02 – Numește mărci de electrocasnice vândute în mai multe țări din Europa de Sud-Est.
Granice: Doar numele mărcilor de aparate (frigidere, mașini de spălat, cuptoare, aparate de bucătărie etc.), nu magazine și nu modele.
Osnovni popis: Bosch; Samsung; LG; Philips; Beko; Electrolux; Whirlpool; Tefal; Braun; Gorenje; Ariston; Arçelik; Zanussi; Miele; Candy; Indesit; Hisense; Vestel; Smeg
Novi:
1. Siemens
2. Neff
3. AEG
4. Bauknecht
5. Hotpoint
6. Franke
7. Teka
8. Hansa
9. Amica
10. Haier
11. Sharp
12. Panasonic
13. Sencor
14. Rowenta
15. Moulinex
16. Krups
17. Ariete
18. De'Longhi
19. Russell Hobbs
20. Severin
21. Liebherr
22. Kenwood
23. KitchenAid
24. Dyson
25. Kärcher
26. Bomann
27. Clatronic
28. Remington
29. Babyliss
30. Polaris
31. Zepter
32. Zelmer
33. Tesla
34. Heinner
35. Arctic
36. Grundig
37. Daewoo
38. Midea
39. Xiaomi
40. Daikin
41. Pitsos
42. Hoover
43. Thermomix
44. Nespresso
45. Fakir
46. Finlux
47. Sinbo

### K0802_01 – Numește un aliment care se fierbe în apă clocotită.
Granice: Alimente (nu rețete întregi) care se fierb sau se gătesc în apă, de exemplu legume, cereale sau paste; nu se iau în calcul prăjiturile și preparatele cu mai multe componente.
Osnovni popis: Cartofi; Orez; Fasole; Mămăligă; Paste; Ouă; Linte; Năut; Porumb; Varză; Grâu; Burtă
Novi:
1. Tăiței
2. Găluște
3. Gnocchi
4. Hrișcă
5. Ovăz
6. Bulgur
7. Cuscus
8. Quinoa
9. Orz
10. Griș
11. Arpacaș
12. Broccoli
13. Conopidă
14. Morcovi
15. Sfeclă
16. Fasole verde
17. Mazăre
18. Bob
19. Bame
20. Spanac
21. Urzici
22. Dovleac
23. Praz
24. Cartofi noi
25. Cartofi dulci
26. Raci
27. Creveți
28. Crenvurști
29. Piept de pui
30. Carne de vită
31. Carne de pui
32. Ciolan
33. Limbă
34. Pește fiert
35. Castane
36. Midii
37. Sparanghel
38. Conopidă fiartă
39. Napi
40. Gulii
41. Țelină

### K0802_02 – Numește un aliment pe care îl prăjești în tigaie.
Granice: Doar alimente (nu rețete întregi, nu mâncăruri gata făcute), care se prăjesc într-o tigaie cu ulei sau unt; nu se iau în calcul alimentele care se coc la grătar sau la cuptor.
Osnovni popis: Ou; Cartof; Ceapă; Pui; Pește; Vinetă; Ciuperci; Cașcaval; Slănină; Dovlecel; Pâine; Ficat
Novi:
1. Cârnați
2. Chiftele
3. Șnițel
4. Cotlet
5. Omletă
6. Clătite
7. Gogoși
8. Calamari
9. Creveți
10. Rinichi
11. Telemea
12. Halloumi
13. Mămăligă prăjită
14. Costiță
15. Aripioare de pui
16. Pește pane
17. Hamsii
18. Calcan
19. Sardine
20. Macrou
21. Crap
22. Somon
23. Biban
24. Păstrăv
25. Roșii verzi
26. Ardei
27. Conopidă
28. Broccoli
29. Morcov
30. Mere
31. Banane
32. Tofu
33. Falafel
34. Ciuperci pleurotus
35. Kefta
36. Papanași
37. Langoși

### K0803_01 – Numește o legumă pe care oamenii o cultivă în grădina de acasă.
Granice: Doar legume (inclusiv roșii, ardei, vinete, cartofi); nu ierburi aromatice, nu fructe, nu pomi fructiferi.
Osnovni popis: Roșie; Castravete; Ardei gras; Vânătă; Ceapă; Usturoi; Morcov; Cartof; Varză; Salată; Spanac; Fasole; Mazăre; Dovlecel; Dovleac; Sfeclă roșie; Ridiche; Conopidă; Broccoli; Praz; Țelină; Porumb dulce; Sparanghel; Păstârnac; Varză de Bruxelles; Anghinare; Gulie; Bame
Novi:
1. Ardei iute
2. Ardei gogoșar
3. Roșii cherry
4. Bob
5. Linte
6. Napi
7. Pătrunjel rădăcină
8. Ceapă roșie
9. Rucola
10. Varză creață
11. Măcriș
12. Lobodă
13. Sfeclă albă
14. Mangold
15. Fenicul
16. Colrabi
17. Hrean
18. Ridiche neagră
19. Fasole boabe
20. Soia
21. Năut
22. Cartofi dulci
23. Topinambur
24. Dovleac spaghetti
25. Pepene galben
26. Andive

### K0803_02 – Numește o plantă de interior sau de balcon, cultivată în ghiveci.
Granice: Doar plante de ghiveci, de pervaz sau de balcon; nu plante de grădină care cresc în pământ, nu flori tăiate, nu ierburi aromatice.
Osnovni popis: Cactus; Aloe vera; Ficus; Orhidee; Violetă africană; Muşcată; Petunie; Begonie; Crizantemă; Palmier pitic; Sansevieria; Yucca; Spathiphyllum; Iederă; Clorofit; Monstera; Dracena; Fuchsia; Ferigă; Hortensie; Zamioculcas; Anthurium; Bambus de interior; Calathea
Novi:
1. Petunia
2. Surfinia
3. Begonia
4. Impatiens
5. Balsamină
6. Panseluță
7. Lobelia
8. Tagetes
9. Crăițe
10. Ciclamen
11. Poinsettia
12. Crăciuniță
13. Azalee
14. Gardenia
15. Iasomie
16. Hibiscus
17. Zambilă
18. Cactus de Crăciun
19. Suculente
20. Echeveria
21. Crassula
22. Pomul banilor
23. Haworthia
24. Agave
25. Kalanchoe
26. Tradescantia
27. Pothos
28. Philodendron
29. Dieffenbachia
30. Aglaonema
31. Schefflera
32. Croton
33. Maranta
34. Alocasia
35. Areca
36. Ficus elastica
37. Aspidistra
38. Pilea
39. Peperomia
40. Hoya
41. Nephrolepis
42. Asparagus
43. Planta păianjen
44. Bonsai
45. Primula
46. Gloxinia
47. Bromelia
48. Lithops
49. Opuntia
50. Echinopsis
51. Ceropegia
52. Tillandsia
53. Mimosa pudica
54. Aeschynanthus
55. Pachira
56. Zebrina
57. Cycas
58. Crinul de pace

### K0804_01 – Numește un obiect de mobilier sau o piesă fixă din bucătărie sau sufragerie
Granice: Mobilier și piese fixe din bucătării sau sufragerii; fără aparate electrocasnice și fără textile.
Osnovni popis: Masă; Scaun; Dulap; Bufet; Chiuvetă; Blat; Sertar; Taburet; Vitrină; Raft; Insulă; Colțar
Novi:
1. Canapea
2. Fotoliu
3. Bancă
4. Scaun de bar
5. Masă extensibilă
6. Măsuță de cafea
7. Bibliotecă
8. Comodă
9. Servantă
10. Credență
11. Dulap suspendat
12. Dulap de colț
13. Mobilă de bucătărie
14. Cuier
15. Suport TV
16. Mobilier TV
17. Bar
18. Balansoar
19. Puf
20. Masă de bucătărie
21. Masă de sufragerie
22. Scaune de bucătărie
23. Canapea extensibilă
24. Cămară
25. Ladă de păstrare
26. Măsuță de TV

### K0804_02 – Numește un obiect decorativ care se agață pe perete sau se pune în casă ca decor
Granice: Doar obiecte decorative din locuințe, pe perete sau pe mobilier; fără mobilă, textile, plante și aparate.
Osnovni popis: Icoană; Tablou; Oglindă; Vază; Ceas de perete; Fotografie înrămată; Cruce; Statuetă; Farfurie decorativă; Gravură; Ou pictat; Icoană pe sticlă
Novi:
1. Tablou pe pânză
2. Poster
3. Afiș
4. Goblen
5. Tapiserie
6. Covor de perete
7. Macrame
8. Portret
9. Peisaj
10. Lumânare
11. Sfeșnic
12. Candelă
13. Felinar
14. Bibelou
15. Sculptură
16. Ceas cu cuc
17. Oglindă decorativă
18. Ceramică
19. Vas decorativ
20. Ulcior decorativ
21. Amforă
22. Floare artificială
23. Aranjament floral
24. Buchet uscat
25. Ghirlandă
26. Mărțișor
27. Ouă încondeiate
28. Icoană pe lemn
29. Cruce de lemn
30. Drapel
31. Suvenir
32. Magnet de frigider
33. Mască decorativă
34. Ochi de Nazar
35. Ștergar decorativ
36. Cutie muzicală
37. Clepsidră
38. Glob pământesc
39. Cochilie
40. Trofeu
41. Cupă
42. Medalie
43. Acvariu

### K0805_01 – Numește o treabă casnică recurentă, pe care oamenii din Balcani o fac acasă în mod regulat.
Granice: Doar treburi casnice care se repetă în locuință (de ex. spălat, călcat, gătit vase, aruncat gunoiul). Nu sunt produse sau unelte de curățat, reparații ocazionale și nici activități în afara casei.
Osnovni popis: spălatul vaselor; spălatul rufelor; scoaterea gunoiului; făcutul patului; călcatul; aspiratul; spălatul podelei; ștergerea prafului; udatul plantelor; schimbatul lenjeriei de pat; spălatul geamurilor; uscatul vaselor; împăturitul rufelor; hrănitul animalelor de companie
Novi:
1. gătitul
2. pregătitul mesei
3. curățenia
4. măturatul
5. spălatul băii
6. curățatul băii
7. curățatul bucătăriei
8. cumpărăturile
9. mersul la piață
10. aerisitul camerelor
11. întinsul rufelor
12. spălatul hainelor
13. bătutul covoarelor
14. curățatul covoarelor
15. udatul florilor
16. plimbatul câinelui
17. curățatul litierei
18. pregătitul micului dejun
19. pregătitul cinei
20. aranjatul mesei
21. strânsul mesei
22. ștersul mesei
23. încărcatul mașinii de spălat vase
24. descărcatul mașinii de spălat vase
25. încărcatul mașinii de spălat
26. descărcatul mașinii de spălat
27. curățatul aragazului
28. curățatul cuptorului
29. sortatul gunoiului
30. reciclatul
31. aranjatul hainelor în dulap
32. făcutul murăturilor
33. plata facturilor
34. spălatul scărilor
35. măturatul scărilor
36. măturatul curții
37. făcutul focului în sobă
38. curățatul sobei

### K0806_01 – Numește un ingredient de bază pentru o prăjitură făcută acasă.
Granice: Doar ingrediente care intră în aluat sau cremă; nu unelte, aparate sau rețete întregi. Nu condimente de Crăciun și nu condimente uscate.
Osnovni popis: făină; zahăr; ouă; unt; lapte; ciocolată; ulei; drojdie; smântână; iaurt; miere; cacao; nucă; lămâie; sare; praf de copt; stafide; mac; margarină; amidon; brânză de vaci; bicarbonat de sodiu; oțet
Novi:
1. vanilie
2. zahăr pudră
3. zahăr vanilat
4. esență de vanilie
5. esență de rom
6. coajă de portocală
7. suc de lămâie
8. frișcă
9. mascarpone
10. urdă
11. gălbenușuri
12. albușuri
13. gris
14. fulgi de ovăz
15. alune de pădure
16. migdale
17. cocos ras
18. ciocolată cu lapte
19. ciocolată albă
20. pesmet
21. dulceață
22. gem
23. gelatină
24. pudră de budincă
25. lapte condensat
26. biscuiți
27. piscoturi
28. foi de tort
29. aluat foietaj
30. făină integrală
31. zahăr brun
32. lapte praf
33. cremă de vanilie
34. fructe confiate
35. rom
36. mere
37. vișine
38. dovleac
39. iaurt grecesc

### K0901_01 – Numește un ingredient de pizza (topping) care este popular în această regiune.
Granice: Doar ingrediente puse pe pizză (topping-uri). Nu sortimente de pizza, nu sosuri și nu aluaturi.
Osnovni popis: Mozzarella; Șuncă; Ciuperci; Măsline; Roșii; Ardei; Ceapă; Porumb; Salam; Ton; Brânză feta; Anșoa; Ardei iute; Vinete; Ananas
Novi:
1. Bacon
2. Cârnați
3. Cabanos
4. Piept de pui
5. Pui
6. Carne tocată
7. Prosciutto
8. Cașcaval
9. Gorgonzola
10. Parmezan
11. Ricotta
12. Telemea
13. Brânză de capră
14. Roșii cherry
15. Roșii uscate
16. Rucola
17. Busuioc
18. Oregano
19. Usturoi
20. Ardei kapia
21. Capere
22. Creveți
23. Fructe de mare
24. Ou
25. Spanac
26. Broccoli
27. Dovlecel
28. Cartofi
29. Anghinare
30. Chorizo
31. Mortadella
32. Mozzarella di bufala
33. Șuncă crudă
34. Salam picant
35. Kebab
36. Gyros
37. Sos de roșii
38. Ceapă verde
39. Brânză cu mucegai
40. Somon
41. Pastramă

### K0902_01 – Numește un fel de mâncare din ouă, cunoscut în mai multe țări din această regiune.
Granice: Doar preparate în care oul este ingredientul principal (de ex. omletă, ouă ochiuri). Nu prăjituri, supe, sosuri sau aluaturi în care oul e doar un ingredient.
Osnovni popis: Omletă; Ouă ochiuri; Ouă umplute; Ouă cu slănină; Menemen; Vezë me domate; Strapațadă; Ouă po panagiurski
Novi:
1. Ouă fierte
2. Ouă moi
3. Ouă tari
4. Ouă poșate
5. Omletă cu brânză
6. Omletă cu șuncă
7. Omletă cu ciuperci
8. Omletă cu legume
9. Omletă spaniolă
10. Tortilla
11. Frittata
12. Ouă amestecate
13. Ouă cu cașcaval
14. Ouă cu ceapă
15. Ouă la cuptor
16. Ouă Benedict
17. Ouă scoțiene
18. Ouă în cuib
19. Ouă cu spanac
20. Ouă cu ardei
21. Omletă dulce
22. Mămăligă cu ouă
23. Șakșuka
24. Shakshuka
25. Çılbır
26. Kayana
27. Ouă cu feta
28. Ouă în sos de roșii
29. Ouă cu urzici
30. Ouă cu pastramă
31. Ouă cu telemea
32. Ouă la pahar
33. Papară

### K0904_01 – Numește un fruct tropical sau exotic care se găsește în magazinele din regiune.
Granice: Fructe din climă caldă (tropicală sau subtropicală), chiar dacă sunt importate; nu fructe tipice zonei temperate, precum mere, pere, prune, struguri, căpșuni sau pepene.
Osnovni popis: Banană; Ananas; Mango; Avocado; Kiwi; Papaya; Curmală; Cocos; Portocală; Lămâie; Grapefruit; Mandarină; Litchi; Fructul pasiunii; Pitaya; Carambola; Guava; Feijoa; Kumquat; Physalis; Rambutan
Novi:
1. Pomelo
2. Lime
3. Smochină
4. Rodie
5. Jackfruit
6. Durian
7. Mangostan
8. Longan
9. Kaki
10. Persimmon
11. Plantain
12. Anona
13. Cherimoya
14. Tamarillo
15. Sapota
16. Acai
17. Jujube
18. Opuntia
19. Fruct de cactus
20. Pepino
21. Mușmulă
22. Loquat
23. Caju
24. Nucă de caju
25. Satsuma
26. Bergamotă
27. Citron
28. Chinotto
29. Calamondin

### K0905_01 – Numește un cocteil sau o băutură mixtă cu alcool, pe care o poți comanda la un bar din regiune.
Granice: Doar băuturi cu alcool, amestecate în pahar de barman; nu contează berea, vinul, cafeaua sau băuturile alcoolice servite pure.
Osnovni popis: Mojito; Aperol Spritz; Gin Tonic; Margarita; Martini; Cuba Libre; Negroni; Caipirinha; Daiquiri; Bloody Mary; Moscow Mule; Pina Colada; Whiskey Sour; Old Fashioned; Mimosa; Bellini; Sex on the Beach; Long Island Iced Tea; Kir Royal; Tom Collins
Novi:
1. Cosmopolitan
2. Manhattan
3. Gimlet
4. Americano
5. Hugo
6. Campari Spritz
7. Campari Orange
8. Screwdriver
9. Tequila Sunrise
10. Blue Lagoon
11. Mai Tai
12. Dark and Stormy
13. Singapore Sling
14. Paloma
15. Mint Julep
16. Sazerac
17. Rusty Nail
18. Godfather
19. Black Russian
20. White Russian
21. Espresso Martini
22. Kamikaze
23. Lemon Drop
24. B-52
25. Jägerbomb
26. Vodka Red Bull
27. Whisky cu cola
28. Gin Fizz
29. John Collins
30. Sea Breeze
31. Pisco Sour
32. Amaretto Sour
33. Daiquiri de căpșuni
34. Bahama Mama
35. Irish Coffee
36. Brandy Alexander
37. Grasshopper
38. Boulevardier
39. Paper Plane
40. Pornstar Martini
41. French 75
42. Appletini
43. Penicillin
44. Long Beach
45. Mojito de căpșuni
46. Vodka Tonic
47. Vodcă cu suc de portocale
48. Aperol cu prosecco
49. Rossini
50. Sgroppino
51. Kir
52. Mule

### K1001_01 – Numește un obiect fizic pe care oamenii îl păstrează des în torpedoul mașinii din Europa de Sud-Est; nu se numără documentele și detaliile lor juridice.
Granice: Doar obiecte fizice, care sunt păstrate în mod obișnuit în torpedou; nu documente, nu alimente.
Osnovni popis: Șervețele; Ochelari de soare; Hartă rutieră; Trusă de prim ajutor; Triunghi de avarie; Vestă reflectorizantă; Lanternă; Pix; Cablu de încărcare; Monede; Gumă de mestecat; Baterie externă; Manometru pentru cauciucuri; Racletă de gheață
Novi:
1. Umbrelă
2. Brichetă
3. Chibrituri
4. Cârpă
5. Dezinfectant
6. Mănuși
7. Bomboane
8. Creion
9. Carnețel
10. Agendă
11. Cheie de rezervă
12. Telecomandă de garaj
13. CD-uri
14. Casete audio
15. Încărcător de telefon
16. Odorizant
17. Spray antigel
18. Ochelari de vedere
19. Bandă adezivă
20. Pieptene

### K1001_02 – Numește un accesoriu pentru interiorul mașinii, care se cumpără din magazine din Europa de Sud-Est și se montează sau se adaugă în mașină; nu piese de schimb ale motorului.
Granice: Accesorii de interior, montate sau adăugate în mașină; nu piese de motor, nu piese de schimb.
Osnovni popis: Covorașe auto; Huse de scaun; Odorizant auto; Suport pentru telefon; Încărcător USB auto; Parasolar; Cameră auto; Husă de volan; Scaun auto pentru copii; Navigație GPS portabilă; Organizator pentru portbagaj; Covoraș pentru portbagaj; Perdeluțe laterale; Suport lombar; Scrumieră; Bandă LED de ambianță; Pernă de gât
Novi:
1. Perdea pentru geam
2. Oglindă pentru copii
3. Tetieră
4. Suport de pahar
5. Suport pentru tabletă
6. Suport de telefon magnetic
7. Ventilator auto
8. Aspirator auto
9. Frigider auto
10. Invertor auto
11. Senzori de parcare
12. Cameră de mers înapoi
13. Radio auto
14. Boxe auto
15. Subwoofer auto
16. Alarmă auto
17. Folie pentru geamuri
18. Pernă pentru scaun
19. Covoraș de cauciuc
20. Ornament pentru oglindă
21. Plasă de protecție pentru câini

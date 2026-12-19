# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga BRIT

Igra: Interrail liga BRIT – igrači iz regije (GB, IE); odgovori na engleskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na engleskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\dopuna3\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D30103_01 – Name a town or village in the British Isles that is named after a river.
Granice: Only places whose name comes from a river, such as the river's name or a river name plus '-mouth' (river mouth). Cities count. Rivers themselves and places that are only crossed by a river do not count.
Osnovni popis: Exeter; Plymouth; Inverness; Ayr; Weymouth; Exmouth; Dartmouth; Falmouth; Bournemouth; Monmouth; Yarmouth; Tynemouth; Sidmouth; Irvine; Teignmouth; Cockermouth; Bandon; Inveraray; Kendal
Novi:
1. Lancaster
2. Aberdeen
3. Aberystwyth
4. Cardiff
5. Barmouth (Abermaw)
6. Lynmouth
7. Conwy (Conway)
8. Nairn
9. Taunton
10. Sheffield
11. Doncaster
12. Chelmsford
13. Colchester
14. Cambridge
15. Dartford
16. Rotherham
17. Brentford
18. Wandsworth
19. Rochdale
20. Stoke-on-Trent
21. Stockton-on-Tees
22. Stratford-upon-Avon
23. Kingston upon Thames
24. Alnmouth
25. Alnwick
26. Berwick-upon-Tweed (Berwick)
27. Tweedmouth
28. Annan
29. Findhorn
30. Lossiemouth
31. Brora
32. Helmsdale
33. Thurso
34. Galashiels
35. Jedburgh
36. Peebles
37. Clydebank
38. Leven
39. Aberdare
40. Abergavenny
41. Aberaeron
42. Aberdovey (Aberdyfi)
43. Abergele
44. Aberfoyle
45. Aberlour
46. Abernethy
47. Aberdour
48. Abertillery
49. Aberfan
50. Inverurie
51. Inverkeithing
52. Inverbervie
53. Inverkip
54. Invergarry
55. Invermoriston
56. Inveresk
57. Axminster
58. Axmouth
59. Lyme Regis
60. Bridport
61. Frome
62. Otterburn
63. Ottery St Mary
64. Exminster
65. Avonmouth
66. Weybridge
67. Stourbridge
68. Stourport-on-Severn
69. Stourport
70. Trentham
71. Ribchester
72. Burnley
73. Blyth
74. Tralee
75. Boyle
76. Shannonbridge
77. Banbridge
78. Camelford
79. Eastbourne
80. Sleaford
81. Tenbury Wells
82. Neath
83. Fowey
84. Looe
85. Creetown
86. Bridge of Allan

### D30202_01 – Name an island off the coast of Britain or Ireland.
Granice: Islands in the sea around Great Britain or Ireland, including the Isle of Man and islands of Scotland, Wales, England and Ireland; not Great Britain or Ireland themselves; not the Channel Islands.
Osnovni popis: Isle of Wight; Isle of Man; Isle of Skye; Anglesey; Arran; Mull; Islay; Lewis; Iona; Lindisfarne; Isles of Scilly; Achill Island; Aran Islands; Jura; Bute; Harris; Lundy; Rathlin Island; Tory Island; Isle of Sheppey; Hayling Island; Walney Island; Caldey; Bardsey; Skomer; Hoy; Valentia Island; Canvey Island; Mersea Island; Clare Island; Ramsey Island; Foulness; Sherkin Island; Lambay
Novi:
1. Inchcolm
2. Inchkeith
3. Bass Rock
4. Isle of May
5. Fair Isle
6. Unst
7. Yell
8. Fetlar
9. Whalsay
10. Bressay
11. Foula
12. Papa Westray
13. Westray
14. Sanday
15. Stronsay
16. Eday
17. Rousay
18. South Ronaldsay
19. Shapinsay
20. Egilsay
21. Barra
22. South Uist
23. North Uist
24. Benbecula
25. Eriskay
26. Vatersay
27. St Kilda (Hirta)
28. Scalpay
29. Raasay
30. Rùm (Rum)
31. Eigg
32. Muck
33. Canna
34. Coll
35. Tiree
36. Colonsay
37. Gigha
38. Kerrera
39. Lismore
40. Luing
41. Seil
42. Scarba
43. Staffa
44. Ulva
45. Great Cumbrae (Cumbrae)
46. Little Cumbrae
47. Holy Isle
48. Ailsa Craig
49. Handa
50. Summer Isles
51. Tanera Mòr
52. Soay
53. Pabbay
54. Berneray
55. Taransay
56. Scarp
57. Great Bernera
58. Sula Sgeir
59. North Rona
60. Flannan Isles
61. Shiant Isles
62. Farne Islands (Inner Farne)
63. Coquet Island
64. Piel Island
65. Foulney Island
66. Hilbre Island
67. Brownsea Island
68. Thorney Island
69. Northey Island
70. Osea Island
71. Havergate Island
72. Burgh Island
73. Looe Island
74. St Michael's Mount
75. Tresco
76. St Mary's
77. St Martin's
78. Bryher
79. St Agnes
80. Skokholm
81. Grassholm
82. Puffin Island
83. Ynys Llanddwyn (Llanddwyn Island)
84. Sully Island
85. Calf of Man
86. Great Blasket (Blasket Islands)
87. Skellig Michael (Great Skellig)
88. Skellig Islands
89. Dursey Island
90. Bere Island
91. Cape Clear Island (Cape Clear)
92. Spike Island
93. Fastnet (Fastnet Rock)
94. Garinish Island (Ilnacullin)
95. Inishbofin (Inis Bó Finne)
96. Inishmaan (Inis Meáin)
97. Inisheer (Inis Oírr)
98. Inishturk
99. Inishtrahull
100. Arranmore (Arranmore Island)
101. Gola Island
102. Inishmurray
103. Dalkey Island
104. Ireland's Eye
105. Rockabill
106. Mew Island
107. Saltee Islands (Great Saltee)
108. Tuskar Rock

### D30203_01 – Name a capital city of an Asian country.
Granice: Only national capitals of sovereign countries in Asia (including transcontinental ones like Turkey, Russia, Cyprus, Georgia, Azerbaijan); not regional or former capitals, not commercial centres such as Hong Kong or Mumbai, and not capitals of non-sovereign territories.
Osnovni popis: Tokyo; Beijing; New Delhi; Seoul; Bangkok; Jakarta; Manila; Hanoi; Ankara; Riyadh; Tehran; Baghdad; Kabul; Dhaka; Kathmandu; Islamabad; Singapore; Kuala Lumpur; Ulaanbaatar; Pyongyang; Taipei; Jerusalem; Amman; Beirut; Damascus; Doha; Abu Dhabi; Kuwait City; Phnom Penh; Tashkent; Astana; Moscow; Baku; Nicosia; Muscat; Manama; Bandar Seri Begawan; Vientiane; Thimphu; Naypyidaw; Malé; Sri Jayawardenepura Kotte; Dili; Ashgabat; Bishkek; Dushanbe; Yerevan; Tbilisi; Sanaa
Novi:
1. Putrajaya
2. Bangkok Krung Thep

### D30204_01 – Name a sea, gulf, bay or strait of Europe or Asia.
Granice: Any named sea, gulf, bay or strait lying in Europe or Asia (including those between the two continents); oceans, lakes, rivers and water bodies on other continents do not count.
Osnovni popis: North Sea; Baltic Sea; Black Sea; Mediterranean Sea; Irish Sea; English Channel; Bay of Biscay; Strait of Gibraltar; Strait of Dover; Bosphorus; Dardanelles; Adriatic Sea; Aegean Sea; Red Sea; Persian Gulf; Bay of Bengal; Sea of Japan; Yellow Sea; Gulf of Finland; Gulf of Bothnia; Kattegat; Skagerrak; Ionian Sea; Tyrrhenian Sea; Sea of Azov; Bristol Channel; The Minch; Pentland Firth; St George's Channel; North Channel; Norwegian Sea; Barents Sea; Øresund; Strait of Messina; Gulf of Corinth; Strait of Hormuz; Gulf of Aden; Sea of Marmara; Gulf of Riga; Ligurian Sea; Balearic Sea; Gulf of Lion; Sea of Okhotsk
Novi:
1. Caspian Sea
2. Arabian Sea
3. Gulf of Oman
4. South China Sea
5. East China Sea
6. Bering Strait
7. Strait of Malacca
8. Taiwan Strait
9. Laptev Sea
10. Kara Sea
11. East Siberian Sea
12. White Sea
13. Gulf of Genoa
14. Gulf of Naples
15. Gulf of Taranto
16. Gulf of Salerno
17. Gulf of Cádiz (Gulf of Cadiz)
18. Alboran Sea
19. Sea of Crete
20. Libyan Sea
21. Levantine Sea
22. Celtic Sea
23. Wadden Sea
24. Kiel Bay
25. Bay of Mecklenburg
26. Pomeranian Bay
27. Gulf of Gdańsk
28. Bay of Morecambe (Morecambe Bay)
29. Cardigan Bay
30. Carmarthen Bay
31. Swansea Bay
32. Tremadog Bay
33. Liverpool Bay
34. Robin Hood's Bay
35. Dublin Bay
36. Galway Bay
37. Bantry Bay
38. Donegal Bay
39. Dingle Bay
40. Belfast Lough
41. Firth of Forth
42. Firth of Clyde
43. Moray Firth
44. Solway Firth
45. Firth of Tay
46. Menai Strait
47. Solent
48. The Wash
49. Thames Estuary
50. Sound of Mull
51. Sound of Jura
52. Sound of Sleat
53. Little Minch
54. Sea of the Hebrides
55. Gulf of Tonkin
56. Gulf of Thailand
57. Andaman Sea
58. Java Sea
59. Celebes Sea
60. Sulu Sea
61. Banda Sea
62. Flores Sea
63. Philippine Sea
64. Bohai Sea
65. Gulf of Kutch
66. Gulf of Khambhat
67. Gulf of Mannar
68. Palk Strait
69. Gulf of Suez
70. Gulf of Aqaba
71. Strait of Bab-el-Mandeb (Bab-el-Mandeb)
72. Kerch Strait
73. Strait of Tartary
74. La Pérouse Strait
75. Korea Strait
76. Tsugaru Strait
77. Strait of Bonifacio
78. Strait of Otranto
79. Strait of Sicily
80. Little Belt
81. Great Belt
82. Saronic Gulf
83. Thermaic Gulf
84. Gulf of Patras

### D30205_01 – Name a long river in Asia.
Granice: Any named river that flows mainly in Asia, including rivers shared with Europe such as the Ural; rivers that lie only in Europe do not count.
Osnovni popis: Yangtze; Ganges; Tigris; Euphrates; Yellow River; Mekong; Indus; Brahmaputra; Ob; Lena; Amur; Irrawaddy; Pearl River; Ural; Yenisei; Salween; Irtysh; Amu Darya; Syr Darya; Tarim; Yalu; Red River; Jordan; Kolyma; Songhua; Ili; Kura
Novi:
1. Xi River (Xi Jiang)
2. Han River
3. Sutlej
4. Chenab
5. Jhelum
6. Ravi
7. Beas
8. Yamuna (Jumna)
9. Godavari
10. Krishna
11. Kaveri (Cauvery)
12. Narmada
13. Mahanadi
14. Tapti
15. Hooghly
16. Padma
17. Meghna
18. Kabul River
19. Helmand
20. Tobol
21. Ishim
22. Angara
23. Vilyuy
24. Aldan
25. Indigirka
26. Yana
27. Anadyr
28. Zeya
29. Ussuri
30. Selenga
31. Podkamennaya Tunguska
32. Karun
33. Orontes
34. Litani
35. Yarmouk
36. Kızılırmak (Kizilirmak)
37. Halys
38. Sakarya
39. Büyük Menderes (Meander)
40. Çoruh (Coruh)
41. Aras (Araxes)
42. Chao Phraya
43. Mun
44. Bassac
45. Rajang
46. Kapuas
47. Kinabatangan
48. Mahakam
49. Musi
50. Barito
51. Bengawan Solo
52. Hanjiang
53. Huai
54. Jialing
55. Yalong
56. Lancang
57. Tumen
58. Nakdong
59. Shinano
60. Tone
61. Zarafshan
62. Murghab
63. Hari Rud
64. Panj
65. Vakhsh

### D30206_01 – Name a country of the Middle East.
Granice: Any sovereign or widely recognised state that is usually counted as part of the Middle East, wherever it lies in the world; regions, cities and historical names do not count.
Osnovni popis: Saudi Arabia; Iran; Iraq; Israel; Egypt; Turkey; Syria; Jordan; Lebanon; Yemen; Oman; United Arab Emirates; Qatar; Kuwait; Bahrain; Palestine
Novi:
1. Libya
2. Cyprus
3. Sudan
4. Afghanistan
5. Azerbaijan
6. Armenia
7. Georgia

### D30303_01 – List a type of motor vehicle you can see on the roads of the British Isles
Granice: Motor vehicles that drive on public roads (types, not brands or models); not trains, trams, ships, aircraft or bicycles
Osnovni popis: Car; Lorry; Bus; Van; Motorcycle; Taxi; Ambulance; Police car; Double-decker bus; Coach; Fire engine; Tractor; Articulated lorry; Ice cream van; Camper van; Pickup truck; Moped; Motor scooter; Tanker; Refuse lorry; Minicab; Recovery truck; Hearse; Milk float; Street sweeper; Concrete mixer; Horsebox
Novi:
1. Minibus
2. Limousine (Limo)
3. Sports car
4. Convertible (Cabriolet)
5. Hatchback
6. Estate car
7. Saloon car
8. SUV (Four-by-four)
9. 4x4 (Off-roader)
10. People carrier (MPV)
11. Electric car
12. Hybrid car
13. Electric scooter (E-scooter)
14. Mobility scooter
15. Quad bike
16. Skip lorry
17. Tipper truck (Dumper truck)
18. Flatbed truck
19. Removal van (Removals lorry)
20. Post van (Royal Mail van)
21. Delivery lorry
22. Car transporter
23. Gritter (Gritting lorry)
24. Snowplough
25. Road roller (Steamroller)
26. Digger (JCB)
27. Excavator
28. Bulldozer
29. Crane lorry (Mobile crane)
30. Tractor unit
31. Low loader
32. Mobile library
33. Burger van
34. Food truck
35. Armoured van (Cash-in-transit van)
36. Security van
37. Rapid response vehicle
38. Funeral car
39. Wedding car
40. School bus
41. Single-decker bus
42. Open-top bus
43. Tour bus

### D30402_01 – Name glaciers in Europe
Granice: Named glaciers or ice caps in any European country (including Iceland, Svalbard and Norway); glaciers outside Europe such as Greenland or the Himalayas do not count; general terms like "the Alps glaciers" do not count.
Osnovni popis: Aletsch Glacier; Mer de Glace; Vatnajökull; Jostedalsbreen; Eyjafjallajökull; Snæfellsjökull; Sólheimajökull; Pasterze Glacier; Langjökull; Mýrdalsjökull; Svartisen; Folgefonna; Morteratsch Glacier; Rhône Glacier; Gornergletscher; Argentière Glacier; Bossons Glacier; Stubai Glacier; Briksdalsbreen; Hofsjökull; Hintereisferner; Forni Glacier; Miage Glacier; Kaunertal Glacier; Dachstein Glacier; Zugspitze Glacier; Höllentalferner; Maladeta Glacier; Storglaciären; Austfonna; Nigardsbreen; Engabreen; Glacier Blanc; Bezingi Glacier; Skaftafellsjökull; Drangajökull; Breiðamerkurjökull; Glacier de Talèfre; Rabot Glacier; Okstindbreen
Novi:
1. Fiescher Glacier (Fieschergletscher)
2. Unteraar Glacier (Unteraargletscher)
3. Oberaar Glacier
4. Findel Glacier (Findelgletscher)
5. Corbassière Glacier
6. Otemma Glacier
7. Allalin Glacier
8. Tschierva Glacier
9. Roseg Glacier
10. Marmolada Glacier (Ghiacciaio della Marmolada)
11. Presena Glacier
12. Brenva Glacier (Ghiacciaio della Brenva)
13. Lys Glacier (Lysgletscher)
14. Belvedere Glacier
15. Géant Glacier (Glacier du Géant)
16. Taconnaz Glacier
17. Gébroulaz Glacier
18. Glacier de la Girose
19. Gepatschferner
20. Vernagtferner
21. Gurgler Ferner
22. Mittelbergferner
23. Pitztal Glacier (Pitztaler Gletscher)
24. Hintertux Glacier (Hintertuxer Gletscher)
25. Mölltal Glacier (Mölltaler Gletscher)
26. Kitzsteinhorn Glacier
27. Hardangerjøkulen (Hardangerjokulen)
28. Blåmannsisen
29. Kjenndalsbreen
30. Bøyabreen
31. Supphellebreen
32. Kongsvegen
33. Monacobreen
34. Kronebreen
35. Tunabreen
36. Hornbreen
37. Hansbreen
38. Mikkajekna
39. Þórisjökull (Thorisjokull)
40. Torfajökull
41. Tungnafellsjökull
42. Eiríksjökull (Eiriksjokull)
43. Gígjökull (Gigjokull)
44. Falljökull
45. Svínafellsjökull (Svinafellsjokull)
46. Fjallsjökull
47. Heinabergsjökull
48. Fláajökull
49. Hoffellsjökull
50. Skeiðarárjökull (Skeidararjokull)
51. Kötlujökull
52. Morsárjökull
53. Kvíárjökull
54. Triftgletscher
55. Steingletscher
56. Rosenlaui Glacier
57. Upper Grindelwald Glacier (Oberer Grindelwaldgletscher)
58. Lower Grindelwald Glacier (Unterer Grindelwaldgletscher)
59. Zinal Glacier
60. Moiry Glacier
61. Arolla Glacier
62. Calderone Glacier (Ghiacciaio del Calderone)

### D30405_01 – Name a bird that breeds on the mountains or high upland tops of Britain or Ireland.
Granice: Only birds that nest on mountains or high moorland in Britain or Ireland count; seabirds on sea cliffs, birds that only fly over or winter there, and birds of lowland farmland or woods do not count.
Osnovni popis: Golden eagle; Raven; Peregrine falcon; Ptarmigan; Merlin; Wheatear; Ring ouzel; Dotterel; Snow bunting
Novi:
1. Red grouse
2. Meadow pipit
3. Skylark
4. Golden plover
5. Dunlin
6. Curlew
7. Lapwing
8. Hen harrier
9. Short-eared owl
10. Whinchat
11. Stonechat
12. Black grouse
13. Dipper
14. Grey wagtail
15. Common sandpiper
16. Greenshank
17. Whimbrel
18. Snipe
19. Twite
20. Red-throated diver
21. Black-throated diver
22. Slavonian grebe

### D30504_01 – Name a famous palace or fortress in Europe or Asia.
Granice: Any named palace, castle, citadel or fortress in Europe or Asia counts, including those in Great Britain or Ireland; give the building's name, not a city or country, and ordinary towns do not count.
Osnovni popis: Versailles; Buckingham Palace; Windsor Castle; Tower of London; Kremlin; Alhambra; Topkapi Palace; Edinburgh Castle; Forbidden City; Neuschwanstein Castle; Prague Castle; Hampton Court Palace; Himeji Castle; Eilean Donan Castle; Schönbrunn Palace; Hofburg; Potala Palace; Winter Palace; Sanssouci; Château de Chambord; Dublin Castle; Caernarfon Castle; Warwick Castle; Stirling Castle; Blenheim Palace; Holyrood Palace; Wartburg; Osaka Castle; Bran Castle; Kalemegdan; Peterhof Palace; Blarney Castle; Kilkenny Castle; Bunratty Castle; Château de Chillon; Malbork Castle; Burg Eltz; Hohenzollern Castle; Aleppo Citadel; São Jorge Castle; Lindisfarne Castle; Conwy Castle; Alcázar of Segovia
Novi:
1. Alcázar of Seville (Real Alcázar)
2. Royal Palace of Madrid (Palacio Real)
3. Escorial (El Escorial)
4. Alcazaba of Málaga (Alcazaba)
5. Palace of Pena (Pena Palace)
6. Mafra Palace
7. Doge's Palace (Palazzo Ducale)
8. Castel Sant'Angelo
9. Palazzo Pitti
10. Palazzo Vecchio
11. Castello Sforzesco
12. Castel del Monte
13. Reggia di Caserta (Caserta Palace)
14. Castel Nuovo (Maschio Angioino)
15. Castel dell'Ovo
16. Fontainebleau (Château de Fontainebleau)
17. Château de Chenonceau (Chenonceau)
18. Château d'Amboise (Amboise)
19. Château de Blois
20. Château de Vincennes
21. Château de Carcassonne (La Cité)
22. Mont-Saint-Michel
23. Palais des Papes (Papal Palace)
24. Louvre
25. Palais du Luxembourg
26. Palace of Monaco (Prince's Palace)
27. Rosenborg Castle (Rosenborg)
28. Kronborg (Kronborg Castle)
29. Frederiksborg Castle
30. Amalienborg
31. Christiansborg
32. Drottningholm Palace
33. Royal Palace of Stockholm (Stockholm Palace)
34. Akershus Fortress
35. Suomenlinna
36. Linderhof Palace
37. Herrenchiemsee
38. Nymphenburg Palace
39. Charlottenburg Palace
40. Heidelberg Castle
41. Hohenschwangau
42. Lichtenstein Castle
43. Sigmaringen Castle
44. Belvedere Palace
45. Melk Abbey
46. Hohensalzburg Fortress (Festung Hohensalzburg)
47. Hochosterwitz Castle
48. Bellinzona Castles (Castelgrande)
49. Wawel Castle
50. Wilanów Palace
51. Royal Castle in Warsaw
52. Buda Castle (Budavár)
53. Hunyad Castle (Corvin Castle)
54. Peleș Castle (Peles Castle)
55. Spiš Castle (Spisský hrad)
56. Bratislava Castle
57. Český Krumlov (Krumlov Castle)
58. Karlštejn (Karlštejn Castle)
59. Peter and Paul Fortress
60. Catherine Palace
61. Tsarskoye Selo
62. Gatchina Palace
63. Mir Castle
64. Nesvizh Castle
65. Trakai Castle
66. Narva Castle
67. Toompea Castle
68. Rundāle Palace
69. Urquhart Castle
70. Dunnottar Castle
71. Balmoral Castle (Balmoral)
72. Glamis Castle
73. Cawdor Castle
74. Dunrobin Castle
75. Craigievar Castle
76. Culzean Castle
77. Inveraray Castle
78. Doune Castle
79. Linlithgow Palace
80. Falkland Palace
81. Scone Palace
82. Caerphilly Castle
83. Cardiff Castle
84. Harlech Castle
85. Beaumaris Castle
86. Pembroke Castle
87. Powis Castle
88. Chirk Castle
89. Raglan Castle
90. Dover Castle
91. Leeds Castle
92. Bodiam Castle
93. Arundel Castle
94. Alnwick Castle
95. Bamburgh Castle
96. Durham Castle
97. Warkworth Castle
98. Dunstanburgh Castle
99. Tintagel Castle
100. Corfe Castle
101. Carisbrooke Castle
102. Rochester Castle
103. Kenilworth Castle
104. Ludlow Castle
105. Sandringham House
106. Kensington Palace
107. St James's Palace
108. Brighton Pavilion (Royal Pavilion)
109. Hatfield House
110. Highclere Castle
111. Castle Howard
112. Chatsworth House
113. Rock of Cashel
114. Trim Castle
115. Malahide Castle
116. Dunguaire Castle
117. Ashford Castle
118. Carrickfergus Castle
119. Dunluce Castle
120. Cahir Castle
121. Dolmabahçe Palace
122. Yıldız Palace
123. Rumeli Fortress (Rumelihisarı)
124. Fortress of Masada (Masada)
125. Citadel of Salah Ed-Din (Cairo Citadel)
126. Citadel of Amman
127. Qasr Al-Azraq
128. Mehrangarh Fort (Mehrangarh)
129. Red Fort (Lal Qila)
130. Agra Fort
131. Amber Fort (Amer Fort)
132. Jaisalmer Fort
133. City Palace Udaipur
134. Hawa Mahal
135. Lalbagh Fort
136. Golconda Fort
137. Gwalior Fort
138. Sigiriya
139. Grand Palace (Grand Palace Bangkok)
140. Gyeongbokgung (Gyeongbok Palace)
141. Changdeokgung
142. Imperial Palace (Tokyo Imperial Palace)
143. Nijō Castle (Nijo Castle)
144. Matsumoto Castle
145. Kumamoto Castle
146. Hikone Castle
147. Summer Palace (Yiheyuan)
148. Shuri Castle
149. Fort Santiago
150. Lahore Fort
151. Arg of Bam (Bam Citadel)
152. Golestan Palace

### D30801_01 – Name a dish that is baked or roasted in an oven and is known across Britain and Ireland.
Granice: Only complete dishes count, such as a roast or a bake. Single ingredients (e.g. potatoes, flour, cheese) do not count. Dishes cooked only on a hob, grill or in a pan do not count.
Osnovni popis: Roast chicken; Roast beef; Roast lamb; Roast pork; Shepherd's pie; Cottage pie; Lasagne; Macaroni cheese; Fish pie; Yorkshire pudding; Toad in the hole; Apple crumble; Bread and butter pudding; Bakewell tart; Steak and kidney pie; Chicken pie; Beef Wellington; Quiche; Pizza; Moussaka; Lancashire hotpot; Cornish pasty; Sausage roll; Sticky toffee pudding
Novi:
1. Roast turkey
2. Roast gammon (Baked ham)
3. Sunday roast
4. Roast dinner
5. Pork belly
6. Roast duck
7. Roast goose
8. Nut roast
9. Lamb shank
10. Baked potato (Jacket potato)
11. Cauliflower cheese
12. Pork pie
13. Meat and potato pie
14. Game pie
15. Cheese and onion pie
16. Cannelloni
17. Pasta bake (Tuna pasta bake)
18. Sausage casserole
19. Casserole (Beef casserole)
20. Irish stew
21. Fish bake
22. Baked cod
23. Baked salmon
24. Salmon en croûte
25. Stuffed peppers
26. Rice pudding
27. Apple pie
28. Blackberry and apple crumble
29. Rhubarb crumble
30. Fruit crumble
31. Treacle tart
32. Jam roly-poly
33. Spotted dick
34. Christmas pudding
35. Sponge pudding
36. Egg custard tart
37. Potato bake
38. Beef and ale pie
39. Steak and ale pie
40. Stuffed marrow
41. Pigs in blankets
42. Scotch egg
43. Roast beef and Yorkshire pudding
44. Chicken bake

### D30803_01 – Name a tree or shrub that is commonly planted in gardens and parks in Britain and Ireland.
Granice: Only woody trees and shrubs that people would recognise as trees or bushes; not climbers (ivy, clematis, wisteria), herbaceous plants, bulbs, grasses or bamboo.
Osnovni popis: Oak; Silver birch; Beech; Copper beech; Ash; Rowan; Horse chestnut; Sycamore; Field maple; Japanese maple; Apple tree; Cherry tree; Plum tree; Pear tree; Hawthorn; Hazel; Elder; Willow; Holly; Yew; Scots pine; Spruce; Larch; Cedar; Cypress; Monkey puzzle; Ginkgo; Magnolia; London plane; Lime; Poplar; Walnut; Eucalyptus; Rhododendron; Azalea; Hydrangea; Lilac; Buddleja; Forsythia; Camellia; Privet; Cherry laurel; Portugal laurel; Box; Rose; Fuchsia; Hebe; Viburnum; Mock orange; Weigela; Cotoneaster; Firethorn; Barberry; Spiraea; Potentilla; Pieris; Mahonia; Skimmia; Choisya; Ceanothus; Escallonia; Dogwood; Juniper; Heather; Gorse; Broom; Lavender; Hibiscus; Olearia
Novi:
1. Alder
2. Almond tree
3. Amelanchier (Snowy mespilus)
4. Aucuba (Spotted laurel)
5. Bay laurel (Bay tree)
6. Blackthorn
7. Bird cherry
8. Buckthorn
9. Catalpa (Indian bean tree)
10. Cherry plum
11. Chaenomeles (Japanese quince)
12. Deutzia
13. Elaeagnus
14. Fig tree
15. Flowering currant (Ribes)
16. Gooseberry bush
17. Hornbeam
18. Hypericum (St John's wort)
19. Judas tree
20. Kerria
21. Laburnum
22. Mulberry
23. Photinia (Red robin)
24. Pittosporum
25. Quince
26. Sequoia (Giant redwood)
27. Spindle (Euonymus)
28. Sweet chestnut
29. Tulip tree
30. Whitebeam
31. Wild cherry
32. Witch hazel
33. Pine
34. Fir
35. Smoke bush (Cotinus)
36. Sumac (Stag's horn sumach)
37. Snowberry
38. Sweet bay
39. Olive tree
40. Cabbage palm (Cordyline)
41. Fatsia

### D30806_01 – Name an ingredient you need for baking a cake.
Granice: Only food ingredients that go into a cake recipe in Britain or Ireland. Not baking tools, not ready-made cakes, not brand names.
Osnovni popis: Flour; Sugar; Butter; Eggs; Baking powder; Milk; Vanilla extract; Icing sugar; Brown sugar; Demerara sugar; Salt; Margarine; Vegetable oil; Cocoa powder; Dark chocolate; Bicarbonate of soda; Golden syrup; Treacle; Lemon zest; Orange zest; Sultanas; Ground almonds; Almonds; Walnuts; Double cream; Natural yoghurt; Buttermilk; Cornflour; Jam; Honey; Glacé cherries; Mixed peel; Desiccated coconut; Condensed milk; Bananas; Carrots; Lemon juice; Strong black tea; Stout
Novi:
1. Muscovado sugar
2. Light brown sugar
3. Mixed spice
4. Cinnamon
5. Ginger
6. Nutmeg
7. Almond extract
8. Vanilla bean
9. Lemon curd
10. Dried fruit
11. Glacé fruit
12. Dates
13. Apricots
14. Apples
15. Blueberries
16. Raspberries
17. Strawberries
18. Pistachios
19. Milk chocolate
20. White chocolate
21. Chocolate
22. Coffee
23. Instant coffee
24. Espresso powder
25. Cream cheese
26. Mascarpone
27. Soured cream
28. Evaporated milk
29. Yoghurt
30. Olive oil
31. Lard
32. Suet
33. Maple syrup
34. Marzipan
35. Fondant icing
36. Royal icing
37. Sprinkles
38. Food colouring
39. Orange juice
40. Brandy
41. Rum
42. Sherry
43. Orange
44. Lime
45. Coconut oil
46. Poppy seeds
47. Caraway seeds
48. Cardamom
49. Cloves
50. Allspice
51. Rhubarb
52. Pumpkin
53. Courgette
54. Pineapple
55. Oats
56. Rolled oats
57. Peanut butter
58. Digestive biscuits

### D30901_01 – Name a pizza topping that is popular in Britain or Ireland.
Granice: Only toppings, meaning ingredients put on a pizza; not pizza names (such as Margherita), not sauces, bases, crusts, or side dishes.
Osnovni popis: Pepperoni; Ham; Mushrooms; Pineapple; Chicken; Sweetcorn; Onion; Green pepper; Olives; Bacon; Sausage; Tomatoes; Extra cheese; Salami; Chorizo; Anchovies; Jalapeños; Spinach; Rocket; Garlic; Tuna; Beef; Chilli; Prawns; Chicken tikka; Doner kebab meat
Novi:
1. Cheddar
2. Parmesan
3. Basil
4. Oregano
5. Red peppers
6. Sliced tomatoes
7. Sun-dried tomatoes
8. Artichokes
9. Capers
10. Chilli flakes
11. Nduja
12. Meatballs
13. Parma ham
14. Prosciutto
15. Pancetta
16. Goat's cheese
17. Feta
18. Blue cheese
19. Gorgonzola
20. Ricotta
21. Egg
22. Barbecue chicken
23. BBQ chicken
24. BBQ sauce
25. Crispy bacon
26. Mixed peppers
27. Courgette
28. Aubergine
29. Roasted vegetables
30. Smoked salmon
31. Caramelised onions
32. Fresh basil
33. Pesto
34. Pulled pork
35. Ham and pineapple
36. Jerk chicken
37. Brie
38. Halloumi
39. Pine nuts
40. Honey

### D31002_01 – Name a classic car model of the past that is no longer produced.
Granice: Only model names (make plus model, or the model alone) of cars that are no longer built and are widely remembered; make names alone do not count, and current models and animal-named models do not count.
Osnovni popis: Morris Minor; Ford Cortina; Ford Capri; Ford Escort; Austin Seven; MGB; Triumph Spitfire; Ford Anglia; Austin Allegro; Hillman Imp; Triumph TR7; Ford Sierra; Austin Maxi; Morris Marina; Vauxhall Chevette; Rover SD1; Reliant Scimitar; Lotus Elan; Triumph Herald; MG Midget; Ford Granada; Vauxhall Viva; Jensen Interceptor
Novi:
1. Ford Zephyr
2. Ford Consul
3. Ford Prefect
4. Ford Popular
5. Ford Orion
6. Ford Escort Mk2
7. Ford Corsair
8. Ford Zodiac
9. Ford Thunderbird
10. Ford Model T
11. Ford Probe
12. Ford Scorpio
13. Austin A35
14. Austin A40
15. Austin Cambridge
16. Austin Healey Sprite (Frogeye Sprite)
17. Austin-Healey 3000
18. Austin Metro
19. Austin Montego
20. Austin Princess
21. Austin 1100
22. Austin 1800
23. Austin Westminster
24. Austin A30
25. Morris Oxford
26. Morris Minor Traveller
27. Morris Ital
28. Morris 1000
29. Morris Eight
30. Morris Isis
31. Rover P4
32. Rover P5
33. Rover P6
34. Rover 200
35. Rover 400
36. Rover 600
37. Rover 800
38. Rover 75
39. Triumph Stag
40. Triumph Dolomite
41. Triumph Toledo
42. Triumph Acclaim
43. Triumph 2000
44. Triumph Vitesse
45. Triumph GT6
46. Triumph TR6
47. Triumph TR4
48. Triumph TR3
49. Triumph Mayflower
50. MG TF
51. MG TC
52. MGA
53. MGC
54. MG Maestro
55. MG Metro
56. MG TD
57. MG F
58. MG Magnette
59. Riley Elf
60. Riley RM
61. Wolseley Hornet
62. Sunbeam Alpine
63. Sunbeam Rapier
64. Singer Gazelle
65. Hillman Minx
66. Hillman Hunter
67. Hillman Avenger
68. Humber Super Snipe
69. Humber Sceptre
70. Vauxhall Cresta
71. Vauxhall Victor
72. Vauxhall Velox
73. Vauxhall Nova
74. Vauxhall Cavalier
75. Vauxhall Carlton
76. Vauxhall Viceroy
77. Vauxhall Firenza
78. Vauxhall Royale
79. Vauxhall Senator
80. Vauxhall Calibra
81. Vauxhall Magnum
82. Vauxhall Ventora
83. Vauxhall Wyvern
84. Reliant Regal
85. Reliant Rialto
86. Reliant Sabre
87. Jaguar E-Type
88. Jaguar XK120
89. Jaguar XJ6
90. Jaguar XJ-S
91. Jaguar Mark 2
92. Jaguar XJ220
93. Jaguar D-Type
94. Jaguar C-Type
95. Aston Martin DB4
96. Aston Martin DB6
97. Aston Martin DB7
98. Aston Martin V8
99. Aston Martin Lagonda
100. Aston Martin DB2
101. Bentley Continental R
102. Bentley S1
103. Rolls-Royce Silver Ghost
104. Rolls-Royce Silver Shadow
105. Rolls-Royce Phantom V
106. Rolls-Royce Silver Cloud
107. Rolls-Royce Corniche
108. Lotus Europa
109. Lotus Cortina
110. Lotus Esprit
111. Lotus Seven
112. Lotus Elite
113. Lotus Excel
114. Lotus Eclat
115. Lotus Carlton
116. Jensen Healey
117. Jensen FF
118. TVR Griffith
119. TVR Chimaera
120. TVR Cerbera
121. TVR Tuscan
122. TVR Tasmin
123. TVR Vixen
124. TVR Grantura
125. Morgan Plus 4
126. Morgan 4/4
127. Land Rover Series I
128. Land Rover Series III
129. Land Rover Defender
130. Range Rover Classic
131. Standard Vanguard
132. Standard Eight
133. Standard Ten
134. Rootes Imp
135. Daimler SP250
136. Daimler Sovereign
137. Daimler Double-Six
138. Peugeot 205
139. Peugeot 504
140. Peugeot 405
141. Peugeot 305
142. Renault 5
143. Renault 4
144. Renault 16
145. Renault 12
146. Renault 18
147. Renault 21
148. Renault 25
149. Renault Fuego
150. Renault Dauphine
151. Citroën 2CV (Citroen 2CV)
152. Citroën DS (Citroen DS)
153. Citroën SM
154. Citroën CX
155. Citroën GS
156. Citroën Ami
157. Citroën AX
158. Citroën BX
159. Citroën Dyane
160. Citroën Visa
161. Citroën Xantia
162. Citroën Traction Avant
163. VW Beetle (Volkswagen Beetle)
164. VW Scirocco
165. VW Passat B1
166. VW Karmann Ghia
167. VW Camper (Volkswagen Type 2)
168. VW Type 3
169. VW K70
170. Volvo Amazon
171. Volvo P1800
172. Volvo 240
173. Volvo 740
174. Volvo 340
175. Volvo 850
176. Saab 900
177. Saab 99
178. Saab 96
179. Saab 9000
180. Fiat 500
181. Fiat 127
182. Fiat 126
183. Fiat Uno
184. Fiat Strada
185. Fiat X1/9
186. Fiat Tipo
187. Fiat Cinquecento
188. Fiat 124
189. Fiat 128
190. Fiat Punto Mk1
191. Lancia Delta Integrale
192. Lancia Fulvia
193. Lancia Beta
194. Lancia Stratos
195. Alfa Romeo Alfasud
196. Alfa Romeo Giulia
197. Alfa Romeo Montreal
198. Alfa Romeo 33
199. Alfa Romeo 75
200. Alfa Romeo 164
201. Mercedes 300SL (Gullwing)
202. Mercedes 190SL
203. Mercedes W123
204. BMW 2002
205. BMW Isetta
206. BMW E30
207. BMW 507
208. BMW Z1
209. BMW 328
210. Porsche 356
211. Porsche 924
212. Porsche 944
213. Porsche 928
214. Porsche 914
215. Porsche 959
216. Opel Manta
217. Opel Kadett
218. Opel Ascona
219. Opel Rekord
220. NSU Prinz
221. Audi Quattro
222. Audi 80 B2
223. Audi 100 C3
224. Trabant (Trabant 601)
225. Wartburg 353
226. Skoda Estelle (Škoda Estelle)
227. Škoda 105 (Skoda 105)
228. Škoda Favorit (Skoda Favorit)
229. Lada Riva (Lada 1200)
230. Lada Niva
231. Lada Samara
232. Yugo 45 (Zastava Yugo)
233. Zastava 101 (Yugo)
234. Fiat 600
235. Toyota Celica
236. Toyota MR2
237. Toyota Corona
238. Toyota Carina
239. Datsun 120Y
240. Datsun Cherry
241. Datsun Sunny
242. Datsun 240Z
243. Datsun Bluebird
244. Honda Prelude
245. Mazda RX-7
246. Mazda 323
247. Nissan Sunny
248. Nissan Bluebird
249. Nissan Cherry
250. DeLorean DMC-12 (DeLorean)
251. Ford GT40
252. Ford Model A
253. Jowett Javelin
254. Jowett Jupiter
255. Allard J2
256. Bristol 401
257. Bond Bug
258. Bond Minicar
259. Berkeley SE328
260. Peel P50
261. Trojan 200
262. Heinkel Cabin Cruiser
263. Messerschmitt KR200
264. Sinclair C5
265. Austin FX4
266. London Taxi FX4

### D31006_01 – Name an electronics or appliance store chain in Britain or Ireland.
Granice: Any shop chain or well-known store whose main range is electrical goods or household appliances, current or former, in Great Britain or Ireland; department stores, supermarkets and online-only sellers do not count.
Osnovni popis: Currys; PC World; Carphone Warehouse; Comet; Dixons; Harvey Norman; Richer Sounds; Maplin
Novi:
1. Rumbelows
2. Tandy (Tandy Electronics)
3. Laskys (Laskys Hi-Fi)
4. Power City
5. Peats
6. Radio Rentals
7. Phones 4u (Phones4U)
8. Currys Digital
9. Hughes Electrical
10. Bennetts Electrical
11. Granada TV Rental
12. Powerhouse

### D31101_01 – Name a medical instrument or device used in a doctor's surgery
Granice: Only tools and devices used to examine or treat patients; no medicines, furniture, rooms or body parts.
Osnovni popis: Stethoscope; Thermometer; Syringe; Sphygmomanometer; Weighing scales; Otoscope; Pulse oximeter; ECG machine; Tongue depressor; Scalpel; Ultrasound scanner; Defibrillator; Blood glucose meter; Ophthalmoscope; Speculum; Forceps; Nebuliser; Spirometer; Reflex hammer; Tuning fork
Novi:
1. Peak flow meter
2. Tendon hammer (Patella hammer)
3. Tourniquet
4. Swab (Cotton swab)
5. Sutures (Stitches)
6. Suture kit
7. Lancet
8. Proctoscope
9. Sigmoidoscope
10. Endoscope
11. Dermatoscope
12. Laryngoscope
13. Height measure (Stadiometer)
14. Cryotherapy gun (Cryo gun)
15. Liquid nitrogen sprayer
16. Curette
17. Diathermy machine
18. Fetal Doppler (Sonicaid)
19. Pinard stethoscope
20. Urine dipstick (Dipstick)
21. Cholesterol monitor
22. Ear syringe (Ear irrigator)
23. Hearing test machine (Audiometer)
24. Eye chart (Snellen chart)
25. Ishihara test
26. Torch (Penlight)
27. Magnifying loupe
28. Wood's lamp
29. Vaccine syringe
30. Inhaler spacer (Spacer)
31. Inhaler
32. Splint
33. Vacutainer
34. Butterfly needle
35. Sharps bin (Sharps box)
36. Digital thermometer (Ear thermometer)
37. Tympanic thermometer
38. Infrared thermometer
39. Forehead thermometer
40. Baby scales
41. Holter monitor
42. ABPM (Ambulatory blood pressure monitor)
43. Ultrasound probe

### D31103_01 – Name a job in health care.
Granice: Any profession that works in medical care, such as nurse or pharmacist. Specialist doctor types (e.g. cardiologist) do not count, nor do body parts.
Osnovni popis: Doctor; Nurse; Midwife; Paramedic; Pharmacist; Dentist; Physiotherapist; Radiographer; Optician; Dietitian; Occupational therapist; Speech therapist; Care assistant; Hospital porter; Podiatrist; Phlebotomist; Orthoptist; Health visitor; Pharmacy technician
Novi:
1. Practice nurse
2. District nurse
3. Staff nurse
4. Ward sister
5. Matron
6. Charge nurse
7. Mental health nurse
8. Psychiatric nurse
9. Community nurse
10. Paediatric nurse
11. Nurse practitioner
12. Advanced nurse practitioner
13. Theatre nurse
14. Scrub nurse
15. Sonographer
16. Biomedical scientist
17. Medical laboratory assistant
18. Lab technician
19. Cardiac physiologist
20. Audiologist
21. Hearing therapist
22. Chiropractor
23. Osteopath
24. Psychologist
25. Clinical psychologist
26. Psychotherapist
27. Counsellor
28. Pharmacy assistant
29. Dispenser
30. Dental nurse
31. Dental hygienist
32. Dental therapist
33. Orthotist
34. Prosthetist
35. Prosthetist and orthotist
36. Art therapist
37. Music therapist
38. Play specialist
39. Occupational health nurse
40. School nurse
41. Ambulance technician
42. Ambulance driver
43. Emergency medical technician
44. EMT
45. Emergency care assistant
46. Anaesthetic nurse
47. Surgical technician
48. Operating department practitioner (ODP)
49. Maternity support worker
50. Carer
51. Support worker
52. Physician associate
53. Physician assistant
54. Paramedic practitioner
55. First responder
56. Acupuncturist
57. Massage therapist
58. Sports therapist
59. Clinical scientist
60. Hospital pharmacist
61. Community pharmacist
62. Radiotherapist
63. Therapeutic radiographer
64. Diagnostic radiographer

### D31202_01 – Name a piece of swimwear or a beach item.
Granice: Things worn or taken to the beach or pool, such as clothing, footwear, bags, toys or sun protection. Not places, activities or sports equipment for use in the water.
Osnovni popis: Swimsuit; Bikini; Swimming trunks; Board shorts; Flip-flops; Sunglasses; Sun hat; Sunscreen; Beach towel; Bucket and spade; Beach ball; Sandals; Goggles; Swimming cap; Beach umbrella; Deck chair; Cool box; Rash vest; Sandcastle mould
Novi:
1. Speedos
2. Sarong
3. Kaftan
4. Beach dress
5. Cover-up
6. Beach bag
7. Windbreak
8. Suntan lotion
9. After-sun
10. Lilo
11. Inflatable ring (Swim ring)
12. Armbands
13. Water wings
14. Water shoes (Jelly shoes)
15. Jelly sandals
16. Crocs
17. Beach shoes
18. Swim hat
19. Baseball cap
20. Straw hat
21. Panama hat
22. Changing robe
23. Towelling robe
24. Fishing net
25. Shrimping net
26. Kite
27. Frisbee
28. Picnic blanket
29. Picnic rug
30. Tankini
31. Monokini
32. One-piece
33. Burkini
34. Waterproof pouch
35. Dry bag
36. Microfibre towel
37. Beach tent
38. Sunshade
39. Zinc cream
40. Beach toys
41. Swim nappy
42. Rubber ring

### D31204_01 – Name a clothing brand sold in both Great Britain and Ireland.
Granice: Clothing makers or clothing labels (own labels or retailer brands) sold in both Great Britain and Ireland; shoes, bags, and brands sold in only one of the two countries do not count.
Osnovni popis: Primark; Marks & Spencer; Next; Zara; H&M; Nike; Adidas; Levi's; Burberry; River Island; Gap; Uniqlo; Ted Baker; Tommy Hilfiger; Superdry; Barbour; Calvin Klein; Ralph Lauren; Hugo Boss; Puma; Lacoste; New Look; Diesel; Benetton; The North Face; Paul Smith; Gucci; Mango; Pull&Bear; Bershka; Hollister; Abercrombie & Fitch; Jack & Jones; Boden; Joules; Monsoon; Reiss; Accessorize; Umbro; Kappa; Gant; Fred Perry; Lonsdale; Vero Moda; Lyle & Scott; Helly Hansen
Novi:
1. Topshop
2. Topman
3. Dorothy Perkins
4. Miss Selfridge
5. Burton
6. Wallis
7. Oasis
8. Warehouse
9. Karen Millen
10. Phase Eight
11. Whistles
12. Jigsaw
13. Laura Ashley
14. Cath Kidston
15. White Stuff
16. Fat Face
17. Seasalt
18. Crew Clothing
19. Jack Wills
20. Hackett
21. Aquascutum
22. Jaeger
23. Mountain Warehouse
24. Craghoppers
25. Rab
26. Dickies
27. Carhartt
28. Kangol
29. Animal
30. Quiksilver
31. Billabong
32. Roxy
33. Charles Tyrwhitt
34. TM Lewin
35. Thomas Pink
36. Austin Reed
37. Moss Bros
38. Peacocks
39. Matalan
40. Bonmarché
41. Simply Be
42. Ann Summers
43. La Senza
44. Gossard
45. Playtex
46. Berlei
47. Sloggi
48. Wolsey
49. Pringle of Scotland
50. Belstaff
51. Farah
52. Ben Sherman
53. Lambretta
54. Pretty Green
55. Vivienne Westwood
56. Alexander McQueen
57. Stella McCartney
58. Mary Quant
59. Dunnes Stores (Dunnes)
60. American Eagle
61. Urban Outfitters
62. Anthropologie
63. Stradivarius
64. Massimo Dutti
65. Oysho
66. Esprit
67. C&A
68. Bhs
69. Cos
70. & Other Stories
71. Missguided
72. Boohoo
73. PrettyLittleThing
74. Asos
75. Nasty Gal
76. In The Style
77. Lipsy
78. Per Una
79. George
80. F&F
81. Tu
82. Tu Clothing
83. Cotton Traders

### D31406_01 – Name a famous album of all time that people across the British Isles know.
Granice: Only album titles, not artist names or song titles. The album must be widely known in Britain and Ireland, from any genre or era, and must be a studio album or a well-known record.
Osnovni popis: Abbey Road; Sgt. Pepper's Lonely Hearts Club Band; The Dark Side of the Moon; Thriller; Rumours; Bat Out of Hell; Back in Black; Revolver; The White Album; Led Zeppelin IV; Nevermind; (What's the Story) Morning Glory?; OK Computer; The Joshua Tree; Purple Rain; Brothers in Arms; Hotel California; Let It Be; The Wall; Wish You Were Here; Definitely Maybe; Parklife; Hunky Dory; Kind of Blue; Born to Run; Appetite for Destruction; Pet Sounds; A Hard Day's Night; Highway to Hell; London Calling; Never Mind the Bollocks, Here's the Sex Pistols; Tubular Bells; Whatever People Say I Am, That's What I'm Not
Novi:
1. Rubber Soul
2. Please Please Me
3. With the Beatles
4. Help!
5. Magical Mystery Tour
6. Let It Bleed
7. Sticky Fingers
8. Exile on Main St.
9. Beggars Banquet
10. Some Girls
11. Tattoo You
12. Tommy
13. Who's Next
14. Quadrophenia
15. Led Zeppelin II
16. Houses of the Holy
17. Physical Graffiti
18. Machine Head
19. Paranoid
20. Black Sabbath
21. The Rise and Fall of Ziggy Stardust and the Spiders from Mars (Ziggy Stardust)
22. Aladdin Sane
23. Low
24. Heroes
25. Let's Dance
26. Diamond Dogs
27. Station to Station
28. Animals
29. Meddle
30. Atom Heart Mother
31. The Piper at the Gates of Dawn
32. A Night at the Opera
33. News of the World
34. Sheer Heart Attack
35. Goodbye Yellow Brick Road
36. Tapestry
37. Tusk
38. Hounds of Love
39. The Kick Inside
40. The Queen Is Dead
41. Meat Is Murder
42. Hatful of Hollow
43. Strangeways, Here We Come
44. Unknown Pleasures
45. Closer
46. Power, Corruption & Lies
47. The Stone Roses
48. Second Coming
49. Screamadelica
50. Different Class
51. Urban Hymns
52. Be Here Now
53. The Bends
54. Pablo Honey
55. Kid A
56. Amnesiac
57. Hail to the Thief
58. In Rainbows
59. A Moon Shaped Pool
60. Modern Life Is Rubbish
61. The Great Escape
62. Think Tank
63. Mezzanine
64. Blue Lines
65. Debut
66. Post
67. Tubular Bells II
68. Aqualung
69. Thick as a Brick
70. Close to the Edge
71. Selling England by the Pound
72. Invisible Touch
73. Face Value
74. No Jacket Required
75. Synchronicity
76. Outlandos d'Amour
77. Zenyatta Mondatta
78. Ghost in the Machine
79. Parallel Lines
80. Combat Rock
81. Sandinista!
82. All Mod Cons
83. Setting Sons
84. The Specials
85. Favourite Worst Nightmare
86. AM
87. Hot Fuss
88. Silent Alarm
89. Is This It
90. Up the Bracket
91. Back to Black
92. Frank
93. 21
94. 19
95. 25
96. Parachutes
97. A Rush of Blood to the Head
98. X&Y
99. Viva la Vida or Death and All His Friends
100. Mylo Xyloto
101. Ghost Stories
102. A Head Full of Dreams
103. Back to Bedlam
104. Spice
105. Led Zeppelin
106. Led Zeppelin III
107. Deep Purple in Rock
108. Made in Japan
109. British Steel
110. Screaming for Vengeance
111. The Number of the Beast (Number of the Beast)
112. Powerslave
113. Piece of Mind
114. Faith
115. Violator
116. Dare
117. Off the Wall
118. Bad
119. Dangerous
120. Ray of Light
121. Achtung Baby
122. Boy
123. War
124. The Unforgettable Fire
125. All That You Can't Leave Behind
126. How to Dismantle an Atomic Bomb
127. Songs of Innocence
128. Watermark
129. No Need to Argue
130. Moondance
131. Jailbreak
132. Live and Dangerous
133. Dummy
134. Divide
135. Astral Weeks

### D31506_01 – Mention a common illness or infection that children often had in Britain or Ireland.
Granice: Any illness or infection that children often caught or suffered from in Britain or Ireland; not remedies, treatments, or symptoms on their own (e.g. fever, cough), and not diseases mainly affecting adults.
Osnovni popis: Chickenpox; Measles; Mumps; Flu; Common cold; Whooping cough; Rubella; Scarlet fever; Tonsillitis; Conjunctivitis; Gastroenteritis; Warts; Head lice; Impetigo; Croup; Ear infection; Asthma; Scabies; Threadworms; Ringworm; Hand, foot and mouth disease; Slapped cheek syndrome; Roseola; Glandular fever; Bronchiolitis
Novi:
1. Glue ear
2. Sore throat
3. Diarrhoea and vomiting
4. Norovirus
5. Threadworm
6. Nits
7. Verruca
8. Athlete's foot
9. Cold sores
10. Eczema
11. Hay fever
12. Chest infection
13. Bronchitis
14. Pneumonia
15. Meningitis
16. Polio
17. Diphtheria
18. Tuberculosis
19. Rickets
20. Cradle cap
21. Nappy rash
22. Thrush
23. Stye
24. Rotavirus
25. Molluscum contagiosum

### D31604_01 – Name a programming language.
Granice: Any programming language given by its name; not frameworks, libraries, software tools, or markup languages such as HTML or CSS.
Osnovni popis: Python; Java; JavaScript; C; C++; C#; PHP; Ruby; Go; Rust; Swift; Kotlin; TypeScript; BASIC; Visual Basic; Perl; Haskell; Scala; Lisp; Pascal; Fortran; COBOL; Dart; Lua; R; Assembly; Scratch; Bash; PowerShell; Ada; Erlang; Elixir; Objective-C; Delphi; Prolog; Smalltalk; Clojure; F#; Groovy; Julia; MATLAB; Solidity; ALGOL; Logo; OCaml; Scheme; Forth; Zig; Nim; Brainfuck; Whitespace
Novi:
1. Rexx
2. APL
3. J
4. Raku
5. Crystal
6. D
7. Hack
8. Racket
9. Common Lisp
10. Emacs Lisp
11. ML
12. Standard ML
13. Miranda
14. Idris
15. Agda
16. Coq
17. Elm
18. PureScript
19. ReasonML
20. ReScript
21. CoffeeScript
22. ActionScript
23. AppleScript
24. VBScript
25. Tcl
26. Awk
27. JScript
28. LabVIEW
29. Simula
30. Modula-2
31. Modula-3
32. Oberon
33. Eiffel
34. Snobol
35. PL/I
36. PL/SQL
37. T-SQL
38. Transact-SQL
39. ABAP
40. Vala
41. GDScript
42. Ballerina
43. Chapel
44. Haxe
45. Wolfram Language (Mathematica)
46. SAS
47. HyperTalk
48. BCPL
49. Algol 68
50. CPL
51. Occam
52. PostScript
53. Befunge
54. Malbolge
55. LOLCODE
56. ArnoldC
57. SQL
58. Verilog

### D31702_01 – Name a game, contest or stall you find at a village fête or fair in Britain or Ireland.
Granice: Counts: games, contests and stalls typical of local fêtes, village fairs and summer fairs. Does not count: fairground rides, food or drink sold on its own, sports matches, parades or costumes.
Osnovni popis: Tombola; Coconut shy; Hook a duck; Tug of war; Egg and spoon race; Sack race; Three-legged race; Bobbing for apples; Tin can alley; Lucky dip; Cake stall; Guess the weight of the cake; Guess the number of sweets in the jar; Hoopla; Welly wanging; Splash the pot; Pie-eating contest; Sponge throw; Plant stall; Book stall; White elephant stall; Produce show; Dog show; Pin the tail on the donkey; Wheelbarrow race; Dunk the vicar; Bowling for a pig
Novi:
1. Bric-a-brac stall
2. Jam stall (Preserves stall)
3. Second-hand book stall
4. Toy stall
5. Clothes stall
6. Craft stall
7. Cake competition (Victoria sponge competition)
8. Biggest marrow competition (Biggest vegetable competition)
9. Flower arranging competition
10. Baking competition
11. Scarecrow competition
12. Skittles (Bowling)
13. Penalty shootout (Beat the goalie)
14. Ring toss
15. Treasure hunt
16. Fishing game (Fishing for prizes)
17. Roll-a-penny (Penny roll)
18. Guess the name of the teddy (Name the teddy)
19. Guess the weight of the pig
20. Guess the bottle (Bottle stall)
21. Bottle tombola
22. Face painting
23. Egg throwing (Egg toss)
24. Nearly new stall

### D31801_01 – Name football clubs from Britain or Ireland known for their striped or hooped shirts
Granice: Clubs from England, Scotland, Wales, Northern Ireland or the Republic of Ireland whose main home kit is famously striped or hooped; not other countries' clubs, not national teams, not single players
Osnovni popis: Newcastle United; Sunderland; Celtic; Southampton; Stoke City; Sheffield Wednesday; West Bromwich Albion; Brentford; Queens Park Rangers; Shamrock Rovers; Bohemians; Accrington Stanley; Notts County; Exeter City
Novi:
1. Sheffield United
2. Brighton & Hove Albion (Brighton)
3. Bournemouth (AFC Bournemouth)
4. Reading
5. Huddersfield Town
6. Grimsby Town
7. Lincoln City
8. Colchester United
9. Doncaster Rovers
10. Bristol Rovers
11. Hamilton Academical
12. Queen's Park
13. Alloa Athletic
14. Kilmarnock
15. Derry City
16. Portadown
17. Coleraine
18. Crusaders
19. Forest Green Rovers
20. Elgin City

### D31803_01 – Name an item football fans wear, hold or bring to a match to show their support.
Granice: Only items that supporters wear, hold or bring to a match for their own club. Not players' kit, not stadium fixtures, not food or drink.
Osnovni popis: Scarf; Replica shirt; Bobble hat; Flag; Banner; Rattle; Cap; Face paint; Bucket hat; Megaphone; Drum; Vuvuzela; Pyrotechnic flare
Novi:
1. Foam finger
2. Inflatable banana
3. Rosette
4. Badge (Pin badge)
5. Tifo
6. Wig
7. Clapper
8. Air horn
9. Whistle

### D31804_01 – Name a goalkeeper who has played at least one match for the senior national team of England, Scotland, Wales, Northern Ireland or the Republic of Ireland.
Granice: Only senior internationals for one of these five teams count, not youth, Under-21 or B teams, and not goalkeepers who only played for other countries.
Osnovni popis: Peter Shilton; Gordon Banks; David Seaman; Ray Clemence; Chris Woods; Nigel Martyn; Jordan Pickford; Joe Hart; Jack Butland; Robert Green; David James; Scott Carson; Ben Foster; Fraser Forster; Jim Leighton; Andy Goram; Craig Gordon; Allan McGregor; Neville Southall; Paul Jones; Wayne Hennessey; Danny Ward; Owain Fôn Williams; Pat Jennings; Roy Carroll; Maik Taylor; Michael McGovern; Bailey Peacock-Farrell; Packie Bonner; Shay Given; Dean Kiely; Darren Randolph; Caoimhín Kelleher
Novi:
1. Peter Bonetti
2. Gary Bailey
3. Joe Corrigan
4. Gordon West
5. Alex Stepney
6. Tony Waiters
7. Ron Springett
8. Jimmy Rimmer
9. Tim Flowers
10. Ian Walker
11. Paul Robinson
12. Dave Beasant
13. Aaron Ramsdale
14. Dean Henderson
15. Nick Pope
16. Sam Johnstone
17. Tom Heaton
18. Nigel Spink
19. Gary Sprake
20. Dai Davies
21. Tom King
22. Adam Davies
23. Alan Rough
24. Bobby Clark
25. Ronnie Simpson
26. Tommy Lawrence
27. Bryan Gunn
28. Gordon Marshall
29. Henry Smith
30. Jim Stewart
31. George Wood
32. Neil Sullivan
33. Robert Douglas
34. Zander Clark
35. Jon McLaughlin
36. Angus Gunn
37. Jim Cruickshank
38. Jack Harkness
39. Jim Herriot
40. Harry Gregg
41. Jim Platt
42. Alan Blayney
43. Tommy Wright
44. Alan Fettis
45. George Dunlop
46. Trevor Carson
47. Alan Mannus
48. Alan Kelly Jr (Alan Kelly)
49. Alan Kelly Sr
50. Gerry Peyton
51. Seamus McDonagh
52. Paddy Roche
53. Keiren Westwood
54. Mark Travers
55. Gavin Bazunu
56. David Forde
57. Stephen Henderson

### D31901_01 – Name a country that has won at least one medal at the Summer Olympic Games
Granice: Any country (or former country, e.g. Soviet Union) with at least one medal of any colour in a Summer Olympic sport; athletes competing without their own country (e.g. Refugee Team) do not count.
Osnovni popis: United States; China; Great Britain; Germany; France; Italy; Japan; Australia; Russia; Soviet Union; Netherlands; Jamaica; Canada; Brazil; South Korea; Spain; Sweden; Hungary; Romania; Cuba; Kenya; Ethiopia; Mexico; Poland; Norway; Finland; Denmark; Switzerland; Belgium; Greece; Turkey; Argentina; Ireland; Mongolia; South Africa; New Zealand; Czech Republic; Ukraine; Austria; Portugal; India; Iran; Egypt; Nigeria; Thailand; Indonesia; Colombia
Novi:
1. East Germany
2. West Germany
3. Yugoslavia
4. Unified Team
5. Serbia
6. Croatia
7. Slovenia
8. Slovakia
9. Bulgaria
10. Lithuania
11. Latvia
12. Estonia
13. Belarus
14. Kazakhstan
15. Uzbekistan
16. Armenia
17. Azerbaijan
18. Moldova
19. Israel
20. Saudi Arabia
21. Qatar
22. Bahrain
23. Kuwait
24. Syria
25. Iraq
26. Jordan
27. Lebanon
28. Pakistan
29. Sri Lanka
30. Afghanistan
31. Vietnam
32. Singapore
33. Malaysia
34. Philippines
35. Chinese Taipei
36. Hong Kong
37. North Korea
38. Kyrgyzstan
39. Tajikistan
40. Venezuela
41. Ecuador
42. Peru
43. Chile
44. Uruguay
45. Paraguay
46. Panama
47. Costa Rica
48. Dominican Republic
49. Puerto Rico
50. Bahamas
51. Barbados
52. Trinidad and Tobago
53. Grenada
54. Saint Lucia
55. Suriname
56. Haiti
57. Guatemala
58. Morocco
59. Algeria
60. Tunisia
61. Ghana
62. Ivory Coast
63. Cameroon
64. Senegal
65. Uganda
66. Tanzania
67. Zambia
68. Zimbabwe
69. Mozambique
70. Burundi
71. Namibia
72. Botswana
73. Gabon
74. Niger
75. Fiji
76. Tonga
77. Iceland
78. Luxembourg
79. Cyprus
80. Liechtenstein
81. Bermuda
82. Kosovo
83. Montenegro
84. Albania
85. Virgin Islands
86. United Arab Emirates
87. Netherlands Antilles
88. Ceylon
89. Rhodesia
90. Georgia

### D31903_01 – Give a sports clothing or sports equipment brand that is well known across Great Britain and Ireland.
Granice: Only brand names of sportswear or sports equipment makers or sellers that are widely sold and known in both Great Britain and Ireland; not shops, clubs, teams, athletes, or single products.
Osnovni popis: Nike; Adidas; Puma; Umbro; Reebok; Under Armour; New Balance; Asics; Speedo; Dunlop; Wilson; Head; Slazenger; Lonsdale; Kappa; Fila; Champion; Berghaus; The North Face; Columbia; Gola; Gunn & Moore; Mitre; Hummel; Admiral; Yonex; Babolat; Mizuno; Callaway; Titleist; Ellesse; Le Coq Sportif; Diadora; Macron; Canterbury; Kukri; Gray-Nicolls; Hi-Tec; Karrimor; Regatta
Novi:
1. Gilbert
2. Patrick
3. Lotto
4. Joma
5. Errea
6. Uhlsport
7. Reusch
8. Brooks
9. Saucony
10. Hoka
11. On Running
12. Salomon
13. Merrell
14. Ron Hill
15. Prince
16. Tecnifibre
17. Spalding
18. Molten
19. Everlast
20. Venum
21. Hayabusa
22. Bauer
23. Grays
24. Kookaburra
25. Masuri
26. Castore
27. Jako
28. Gymshark
29. Sweaty Betty
30. Lululemon
31. Zoggs
32. Arena
33. Aqua Sphere
34. TYR
35. Rip Curl
36. Billabong
37. Quiksilver
38. O'Neill
39. Sondico
40. Select
41. Warrior
42. Brasher

### D31904_01 – Name an athletics event or discipline (track, field, road or cross-country)
Granice: Only named athletics events and disciplines, not athletes, clubs, championships or other sports; any event that is contested at athletics meetings counts.
Osnovni popis: 100 metres; Marathon; Long jump; High jump; Shot put; Javelin throw; Discus throw; Pole vault; Triple jump; Hammer throw; Decathlon; Heptathlon; 400 metres; 800 metres; 1500 metres; 5000 metres; 10,000 metres; 200 metres; 110 metres hurdles; 400 metres hurdles; 3000 metres steeplechase; 4 x 100 metres relay; 4 x 400 metres relay; Race walk; Half marathon; Cross country
Novi:
1. 60 metres
2. 300 metres
3. 600 metres
4. 1000 metres
5. 2000 metres
6. 3000 metres
7. 2 miles
8. Two mile
9. 15 kilometres
10. 20 kilometres
11. 30 kilometres
12. Ultramarathon
13. 100 metres hurdles
14. 60 metres hurdles
15. 300 metres hurdles
16. 2000 metres steeplechase
17. 4 x 200 metres relay
18. 4 x 800 metres relay
19. Medley relay
20. Distance medley relay
21. 20 kilometres race walk
22. 50 kilometres race walk
23. 35 kilometres race walk
24. Pentathlon
25. Octathlon
26. Hexathlon
27. Standing long jump
28. Standing high jump
29. Weight for distance
30. Turbo javelin
31. Vortex throw
32. Cricket ball throw
33. Fell running
34. Hurdles

### D32002_01 – Name a large dog breed known as big or giant.
Granice: Any dog breed generally known as a large or giant breed; mixed breeds and individual big dogs do not count.
Osnovni popis: Great Dane; Mastiff; Saint Bernard; Newfoundland; Irish Wolfhound; Bernese Mountain Dog; Rottweiler; Leonberger; Great Pyrenees; Bullmastiff; Dogue de Bordeaux; Cane Corso; Neapolitan Mastiff; Scottish Deerhound; Komondor; Giant Schnauzer; Tibetan Mastiff; Kuvasz; Boerboel; Anatolian Shepherd
Novi:
1. Alaskan Malamute (Malamute)
2. Borzoi
3. Doberman (Dobermann)
4. German Shepherd
5. Great Swiss Mountain Dog
6. Spanish Mastiff
7. Old English Mastiff
8. Fila Brasileiro
9. Presa Canario
10. Dogo Argentino
11. Black Russian Terrier
12. Caucasian Shepherd (Caucasian Ovcharka)
13. Central Asian Shepherd
14. Akbash
15. Maremma Sheepdog (Maremma)
16. Tosa
17. Akita
18. Afghan Hound
19. Rhodesian Ridgeback
20. Bloodhound
21. Airedale Terrier

### D32006_01 – Name a chicken breed.
Granice: Any breed of domestic chicken that is common in, or was developed in, Britain or Ireland; not generic terms like "hen" or "layer", and not ducks, geese or turkeys.
Osnovni popis: Orpington; Sussex; Leghorn; Rhode Island Red; Silkie; Wyandotte; Brahma; Cochin; Plymouth Rock; Marans; Dorking; Old English Game; Cornish; Sebright; Scots Dumpy; Derbyshire Redcap; Scots Grey; Welsummer; Langshan
Novi:
1. Barnevelder
2. Faverolles
3. Pekin (Pekin bantam)
4. Black Rock
5. Bluebelle
6. Warren
7. ISA Brown
8. Cuckoo Maran
9. Rhode Island White
10. New Hampshire Red
11. Australorp
12. Ancona
13. Minorca
14. Andalusian
15. Hamburgh
16. Campine
17. Malay
18. Modern Game
19. Cream Legbar
20. Legbar
21. Araucana
22. Easter Egger
23. Poland
24. Polish
25. Frizzle
26. Naked Neck
27. Rosecomb
28. Japanese Bantam (Chabo)
29. Serama
30. Booted bantam
31. Belgian d'Uccle
32. Nankin
33. Bielefelder
34. Lavender Orpington
35. Light Brahma
36. Partridge Wyandotte
37. Silver Laced Wyandotte
38. Gold Laced Wyandotte
39. Blue Wyandotte
40. Black Wyandotte
41. Buff Sussex
42. Red Sussex
43. White Sussex
44. Gingernut Ranger

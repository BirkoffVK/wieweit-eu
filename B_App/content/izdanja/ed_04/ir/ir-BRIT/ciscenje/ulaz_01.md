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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-BRIT\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0101_03 – Name natural waterfalls known across the British Isles
Granice: Natural waterfalls in Great Britain or Ireland only; dams, weirs, fountains and man-made cascades do not count.
Osnovni popis: Powerscourt Waterfall; Torc Waterfall; Pistyll Rhaeadr; High Force; Aira Force; Falls of Clyde; Glencar Waterfall; Henrhyd Falls; Hardraw Force; Steall Falls; Kinder Downfall; Stock Ghyll Force; Lodore Falls; Thornton Force; Bracklinn Falls; Eas a' Chual Aluinn; Sgwd yr Eira; Cauldron Snout
Novi:
1. Falls of Foyers (Foyers Falls)
2. Falls of Glomach (Glomach Falls)
3. Falls of Measach (Measach Falls)
4. Falls of Bruar (Bruar Falls)
5. Falls of Dochart (Dochart Falls)
6. Falls of Falloch (Falloch Falls)
7. Grey Mare's Tail (Grey Mare's Tail Waterfall)
8. Plodda Falls
9. Falls of Shin (Shin Falls)
10. Falls of Acharn
11. Falls of Leny
12. Falls of Rogie (Rogie Falls)
13. Reekie Linn
14. Linn of Dee
15. Falls of Divach
16. Mealt Falls (Kilt Rock Waterfall)
17. Eas Fors
18. Black Spout (Black Spout Waterfall)
19. Falls of Unich
20. Swallow Falls (Rhaeadr Ewynnol)
21. Aber Falls (Rhaeadr Fawr)
22. Sgwd Gwladus (Lady Falls)
23. Sgwd Clun-Gwyn (Sgwd Clungwyn)
24. Sgwd Isaf Clun-Gwyn
25. Sgwd y Pannwr
26. Conwy Falls
27. Mynach Falls (Devil's Bridge Falls)
28. Rhaeadr Mawddach
29. Aysgarth Falls
30. Janet's Foss
31. Catrigg Force
32. Scale Force
33. Dungeon Ghyll Force
34. Skelwith Force
35. Moss Force
36. Linhope Spout
37. Low Force
38. Wain Wath Force
39. Mill Gill Force
40. White Lady Waterfall (Lydford Gorge Waterfall)
41. St Nectan's Kieve (St Nectan's Glen Waterfall)
42. Becky Falls
43. Assaranca Waterfall
44. Glenevin Waterfall
45. Mahon Falls
46. Glenariff Waterfalls (Ess-na-Larach)
47. Tourmakeady Waterfall
48. Aasleagh Falls
49. Gleninchaquin Waterfall
50. Devil's Glen Waterfall
51. Poulanass Waterfall
52. Glenmalure Waterfall
53. Ess-na-Crub

### K0103_02 – Name a town, village or district in the British Isles with 'bridge' or a word for bridge in its name.
Granice: Towns, villages or districts in GB or Ireland; English 'bridge', Welsh 'pont' and Irish 'droichead' in the name count; bridges themselves and bridges as landmarks do not count.
Osnovni popis: Cambridge; Bridgend; Drogheda; Pontypridd; Bridgwater; Bridgnorth; Stalybridge; Newbridge; Bridport; Pontypool; Bridge of Allan; Bridge of Weir; Pontardawe
Novi:
1. Stockbridge
2. Tonbridge
3. Uxbridge
4. Trowbridge
5. Tunbridge Wells
6. Woodbridge
7. Weybridge
8. Bainbridge
9. Banbridge
10. Castlebridge
11. Bridgetown
12. Knightsbridge
13. Bridge of Don
14. Bridge of Earn
15. Bridge of Orchy
16. Bridge of Cally
17. Ironbridge
18. Wadebridge
19. Kingsbridge
20. Stourbridge
21. Axbridge
22. Longbridge
23. Hebden Bridge
24. Sowerby Bridge
25. Stamford Bridge
26. Menai Bridge (Porthaethwy)
27. Pontarddulais
28. Pontllanfraith
29. Pontycymer
30. Pontrhydfendigaid
31. Pontlliw
32. Pontnewydd
33. Pontyclun
34. Pontyberem
35. Pontyates
36. Pontrilas
37. Pontesbury
38. Ponteland
39. Pontardulais
40. Devil's Bridge (Pontarfynach)
41. Bridgeton
42. Bridge End
43. Brig o' Turk
44. Cockermouth Bridge

### K0103_03 – Name a town in the British Isles with 'new' in its name.
Granice: Towns, cities or villages in GB or Ireland whose English name contains 'new' as a word or part of a word (Newcastle, Newport, Newton); the Welsh word 'newydd' in a name counts too; the name must be the usual one, not a street or district.
Osnovni popis: Newcastle upon Tyne; Newport; Newry; Newquay; Newmarket; Newbury; Newtown; Newhaven; Newark-on-Trent; Newtownabbey; Newtownards; Newton Abbot; Newtonmore; Newton Stewart; Newburgh; Newbiggin-by-the-Sea; Newton-le-Willows; Newcastle Emlyn
Novi:
1. Newcastle-under-Lyme
2. New Ross
3. Newtownmountkennedy
4. Newmarket-on-Fergus
5. Newport Pagnell
6. Newtownhamilton
7. Newtownbutler
8. Newtown St Boswells
9. Newport-on-Tay
10. Newlyn
11. Newmilns
12. New Mills
13. Newton Aycliffe
14. Newton Mearns
15. Newton Ferrers
16. Newcastleton
17. Newtownforbes
18. Newcastle West
19. New Cumnock
20. New Galloway
21. New Romney
22. New Milton
23. New Brighton
24. New Alresford
25. Newent
26. Newnham
27. Newick
28. Newtown Cunningham
29. Newmains
30. Newbliss
31. Newtyle
32. Newtonhill
33. New Radnor
34. Newport Pembrokeshire (Trefdraeth)
35. Newcraighall
36. Newtown Crommelin
37. Newport Mayo
38. Newmarket Cork
39. Newbridge
40. Newton Poppleford
41. Newton-on-Ayr
42. Newtongrange
43. Newbigging
44. Newry and Mourne

### K0104_01 – Name a mountain in the British Isles that is a single named peak.
Granice: One named peak only, no mountain ranges or hill groups; famous or high peaks in Great Britain or Ireland.
Osnovni popis: Ben Nevis; Snowdon; Carrauntoohil; Scafell Pike; Croagh Patrick; Cairn Gorm; Pen y Fan; Ben Lomond; Helvellyn; Lugnaquilla; Slieve Donard; Cadair Idris; Mount Errigal; Ben Macdui; Skiddaw; Ben Lawers; Brandon Mountain
Novi:
1. Mweelrea
2. Slieve Gullion
3. Slievenamon
4. Galtymore
5. Knocknadobar
6. Ben Bulben (Benbulbin)
7. Nephin
8. Mangerton
9. Knocknarea
10. Croaghaun
11. Muckish
12. Cuilcagh
13. Djouce
14. Great Sugar Loaf (Sugarloaf)
15. Tonelagee
16. Mount Leinster
17. Keeper Hill
18. Binevenagh
19. Slemish
20. Divis
21. Slieve Binnian
22. Slieve Commedagh
23. Sgurr Alasdair
24. Schiehallion
25. Buachaille Etive Mor
26. Bidean nam Bian
27. Suilven
28. Stac Pollaidh
29. An Teallach
30. Liathach
31. Ben More
32. Ben Cruachan
33. Ben Vorlich
34. Ben Hope
35. Ben Wyvis
36. Ben Alder
37. Ben Venue
38. Ben Loyal
39. Ben Lui
40. Ben Chonzie
41. The Cobbler (Ben Arthur)
42. Goat Fell
43. Lochnagar
44. Mount Keen
45. Bennachie
46. Tryfan
47. Glyder Fach
48. Glyder Fawr
49. Carnedd Llewelyn
50. Carnedd Dafydd
51. Moel Famau
52. Sugar Loaf (Abergavenny Sugar Loaf)
53. Skirrid
54. Corn Du
55. Pumlumon (Plynlimon)
56. Cribyn
57. Cross Fell
58. Great Gable
59. Blencathra
60. Pillar
61. Coniston Old Man (Old Man of Coniston)
62. Bowfell
63. Catbells
64. Haystacks
65. Fairfield
66. High Street
67. Pen-y-ghent
68. Ingleborough
69. Whernside
70. Kinder Scout
71. Mam Tor
72. The Cheviot (Cheviot)
73. Roseberry Topping
74. Brown Willy
75. Dunkery Beacon
76. Glastonbury Tor
77. Worcestershire Beacon
78. The Wrekin
79. Black Combe
80. High Willhays
81. Yes Tor
82. Brandon Hill
83. Sgurr nan Gillean
84. Sgurr Mor
85. Beinn Eighe
86. Beinn Dearg
87. Slieve League
88. Sliabh Liag
89. Mount Gabriel
90. Mount Eagle
91. Carn Tuathail

### K0104_03 – Name a historic region or province in the British Isles.
Granice: Traditional named region, kingdom or province within Great Britain or Ireland; not a whole country and not a modern council area.
Osnovni popis: Ulster; Munster; Connacht; Leinster; East Anglia; Wessex; Mercia; Yorkshire; Northumbria; Galloway; Lothian; Highlands; Gwynedd; Powys; Gwent; Argyll; Dyfed; Strathclyde; Dalriada; Mide
Novi:
1. Pictland
2. Alba
3. Deheubarth
4. Ceredigion
5. Brycheiniog
6. Rheged
7. Elmet
8. Deira
9. Bernicia
10. Sussex
11. Kent
12. Essex
13. Lindsey
14. Hwicce
15. Dumnonia
16. Danelaw
17. Cumbria
18. Moray
19. Ross
20. Cromarty
21. Sutherland
22. Caithness
23. Breadalbane
24. Atholl
25. Mar
26. Buchan
27. Lennox
28. Carrick
29. Kyle
30. Cunninghame
31. Lorne
32. Lochaber
33. Badenoch
34. Strathspey
35. Cowal
36. Moidart
37. Knoydart
38. The Borders (Scottish Borders)
39. Gower
40. Morgannwg
41. Meirionnydd
42. Gwent Is Coed
43. Thomond
44. Desmond
45. Ormond
46. Ossory
47. Breifne
48. Oriel (Airgíalla)
49. Tír Eoghain
50. Tír Chonaill (Tyrconnell)
51. Ulaid
52. Brega
53. Osraige
54. Laigin
55. Iar Connacht
56. Connemara
57. Uí Néill
58. The Pale
59. Iveagh
60. Ards
61. The Fens
62. Craven
63. Holderness
64. Cleveland
65. Lonsdale
66. Furness
67. Hallamshire
68. Cornwall
69. Fife
70. Kingdom of Kent
71. Kingdom of Essex
72. Kingdom of Wessex
73. Cantium
74. Lyonesse
75. Oirthir

### K0105_02 – Name a seaside town or beach resort in the British Isles.
Granice: Coastal places visited mainly for beaches and summer holidays; not island resorts and not large cities visited for other reasons.
Osnovni popis: Blackpool; Brighton; Bournemouth; Scarborough; Newquay; Torquay; Llandudno; Tenby; Weston-super-Mare; Bray; Bundoran; Tramore; Salthill
Novi:
1. Skegness
2. Great Yarmouth
3. Margate
4. Ramsgate
5. Southend-on-Sea
6. Clacton-on-Sea
7. Cleethorpes
8. Bridlington
9. Whitby
10. Filey
11. Southport
12. Morecambe
13. Rhyl
14. Prestatyn
15. Barmouth
16. Aberystwyth
17. Barry Island
18. Porthcawl
19. Paignton
20. Bude
21. Weymouth
22. Swanage
23. Eastbourne
24. Hastings
25. Bognor Regis
26. Worthing
27. Littlehampton
28. Whitstable
29. Herne Bay
30. Broadstairs
31. Cromer
32. Sheringham
33. Hunstanton
34. Lowestoft
35. Southwold
36. Felixstowe
37. Aldeburgh
38. Frinton-on-Sea
39. Minehead
40. Burnham-on-Sea
41. Ilfracombe
42. Perranporth
43. St Ives
44. Padstow
45. Falmouth
46. Sidmouth
47. Exmouth
48. Dawlish
49. Teignmouth
50. Lyme Regis
51. Largs
52. Troon
53. Ayr
54. North Berwick
55. Portobello
56. Portrush
57. Portstewart
58. Newcastle (County Down) (Newcastle)
59. Bangor
60. Ballybunion
61. Lahinch
62. Youghal
63. Courtown
64. Kilkee
65. Bettystown
66. Strandhill
67. Rosslare
68. Enniscrone
69. Dunmore East
70. Ardmore
71. Abersoch
72. Pwllheli
73. Borth
74. Tywyn
75. New Quay
76. Saundersfoot
77. Aberdyfi
78. Criccieth
79. Colwyn Bay
80. Penarth
81. Mumbles
82. Skerries
83. Malahide
84. Greystones
85. Bognor
86. Seaton
87. Whitley Bay
88. Redcar
89. Saltburn-by-the-Sea
90. Seaburn
91. Cullercoats
92. Sandown
93. Shanklin
94. Ventnor

### K0105_03 – Name a famous beach or bay in the British Isles.
Granice: Named beaches, bays or strands that are well known to visitors; not whole towns or cities.
Osnovni popis: Rhossili Bay; Camber Sands; Woolacombe Bay; Inch Strand; Holkham Beach; Luskentyre; Sandwood Bay; Barafundle Bay
Novi:
1. Fistral Beach (Fistral)
2. Bantham
3. Polzeath
4. Gwithian
5. Porthcurno
6. Kynance Cove
7. Lulworth Cove
8. Durdle Door
9. Studland Bay
10. Sandbanks
11. Whitesands Bay
12. Three Cliffs Bay
13. Oxwich Bay
14. Broad Haven South
15. Freshwater West
16. Newgale
17. Llangrannog
18. Porth Neigwl (Hell's Mouth)
19. Saunton Sands
20. Croyde Bay
21. Blackpool Sands
22. Bamburgh Beach
23. Embleton Bay
24. West Sands (St Andrews West Sands)
25. Gullane Bay
26. Achmelvich
27. Balnakeil Bay
28. Seilebost
29. Calgary Bay
30. Silver Sands of Morar
31. Sanna Bay
32. Coral Beach
33. Machir Bay
34. Kiloran Bay
35. Keem Bay
36. Dog's Bay
37. Coumeenoole
38. Banna Strand
39. Barleycove
40. Rossbeigh
41. Fanore
42. Streedagh
43. Curracloe
44. Portmarnock (Velvet Strand)
45. Dollymount Strand
46. Sandymount Strand
47. Killiney Bay
48. Murlough Bay
49. Benone Strand
50. Magilligan Strand
51. Whiterocks Beach
52. Tyrella
53. Galway Bay
54. Dingle Bay
55. Bantry Bay
56. Dublin Bay
57. Morecambe Bay
58. Cardigan Bay
59. Carmarthen Bay
60. Swansea Bay
61. Torbay
62. Lyme Bay
63. Mount's Bay
64. St Ives Bay
65. Whitley Bay
66. Clew Bay
67. Donegal Bay
68. Tralee Bay
69. Colwyn Bay
70. Bournemouth Beach
71. Weston Beach
72. Skegness Beach
73. Gunwalloe
74. Rhosneigr
75. Porthmeor Beach
76. Porthminster Beach
77. Constantine Bay
78. Harlyn Bay
79. Bigbury-on-Sea
80. Branscombe
81. Seven Sisters
82. Thurlestone
83. Holywell Bay

### K0105_04 – Name a small fishing town or harbour village on the coast of the British Isles.
Granice: Small harbour or fishing towns and villages on the coast; not big cities and not large commercial ports.
Osnovni popis: Robin Hood's Bay; Mousehole; Staithes; Port Isaac; Clovelly; Polperro; Dingle; Anstruther; Pittenweem; Solva; Aberaeron; Kilmore Quay; Ballycotton; Crovie; Porthgain
Novi:
1. St Ives
2. Cadgwith
3. Coverack
4. Mevagissey
5. Looe
6. Fowey
7. Boscastle
8. Newlyn
9. Porthleven
10. Brixham
11. Beer
12. Runswick Bay
13. Sandsend
14. Seahouses
15. Craster
16. Amble
17. St Monans
18. Cellardyke
19. Crail
20. Johnshaven
21. Gourdon
22. Footdee
23. Portsoy
24. Pennan
25. Cullen
26. Findochty
27. Portknockie
28. Macduff
29. Tarbert
30. Ullapool
31. Plockton
32. Stromness
33. Lochinver
34. Mallaig
35. Portree
36. Tobermory
37. Eyemouth
38. St Abbs
39. Burnmouth
40. Fishguard
41. Saundersfoot
42. Moelfre
43. Abersoch
44. Howth
45. Skerries
46. Rush
47. Dunmore East
48. Kinsale
49. Baltimore
50. Castletownbere
51. Schull
52. Union Hall
53. Killybegs
54. Greencastle
55. Burtonport
56. Rossaveal
57. Doolin
58. Carna
59. Roundstone
60. Ardglass
61. Portavogie
62. Kilkeel
63. Annalong
64. Carlingford
65. Clogherhead
66. Sennen Cove
67. Polruan
68. Cawsand
69. Hope Cove
70. Mullion Cove
71. Portscatho
72. Charlestown
73. Lynmouth
74. Port Gaverne
75. Port Quin
76. Aldeburgh
77. Orford
78. Wells-next-the-Sea
79. Blakeney
80. Whitstable
81. Rye
82. Hastings Old Town
83. Selsey
84. Mudeford
85. Cley next the Sea
86. Seaton Sluice
87. Cullercoats
88. Newbiggin-by-the-Sea
89. Gairloch
90. Lybster
91. Wick
92. Gardenstown
93. Whitehills
94. Cove Bay
95. Collieston
96. Skateraw
97. Dunbar
98. Port Seton
99. Cockenzie
100. Mullaghmore

### K0201_03 – Name a county, current or historic, in England, Scotland, Wales, Northern Ireland or the Republic of Ireland.
Granice: Only counties count; countries, provinces, cities, metropolitan areas and regions such as Leinster or the Highlands do not count.
Osnovni popis: Kent; Cornwall; Yorkshire; Devon; Cork; Kerry; Galway; Donegal; Dublin; Antrim; Down; Londonderry; Tyrone; Fermanagh; Armagh; Argyll; Fife; Lanarkshire; Aberdeenshire; Orkney; Shetland; Anglesey; Pembrokeshire; Carmarthenshire; Glamorgan; Monmouthshire; Rutland; Bute; Middlesex; Westmorland; Cumberland; Northumberland; Lincolnshire; Suffolk; Essex; Surrey; Dorset; Wiltshire; Worcestershire; Hampshire; Berkshire; Hertfordshire; Oxfordshire; Norfolk; Cumbria; Bedfordshire; Buckinghamshire; Cambridgeshire; Derbyshire; Leicestershire; Nottinghamshire; Northamptonshire; Warwickshire; Shropshire; Staffordshire; Somerset; Gloucestershire; Herefordshire; Lancashire; Durham; Caithness; Ayrshire; Renfrewshire; Stirlingshire; Midlothian; Angus; Moray; Dumfriesshire; Wigtownshire; Wexford; Waterford; Limerick; Tipperary; Mayo; Sligo; Meath; Kildare; Wicklow; Clare; Louth; Kilkenny; Roscommon; Westmeath; Offaly; Laois; Carlow; Cavan; Monaghan; Longford; Leitrim
Novi:
1. Sutherland
2. Ross-shire
3. Cromartyshire
4. Inverness-shire
5. Nairnshire
6. Banffshire
7. Kincardineshire
8. Perthshire
9. Kinross-shire
10. Clackmannanshire
11. Dunbartonshire
12. Peeblesshire
13. Selkirkshire
14. Roxburghshire
15. Berwickshire
16. East Lothian
17. West Lothian
18. Kirkcudbrightshire
19. Cardiganshire
20. Merionethshire
21. Montgomeryshire
22. Denbighshire
23. Flintshire
24. Caernarfonshire
25. Brecknockshire
26. Radnorshire
27. Cheshire
28. Sussex
29. East Sussex
30. West Sussex
31. Huntingdonshire
32. Isle of Ely
33. Tyne and Wear
34. Merseyside
35. Greater Manchester
36. West Yorkshire
37. South Yorkshire
38. North Yorkshire
39. East Riding of Yorkshire
40. West Midlands
41. Isle of Wight
42. Cleveland
43. Avon
44. Humberside
45. Greater London

### K0202_01 – Name a village in the mountains of Britain or Ireland that tourists like to visit.
Granice: Small villages in upland or mountain areas of Great Britain or Ireland; not towns or cities, not single peaks, not passes.
Osnovni popis: Grasmere; Glencoe; Betws-y-Coed; Castleton; Glendalough; Beddgelert; Llanberis; Hawes; Malham; Braemar; Capel Curig; Laragh; Tyndrum; Kinlochleven; Carrbridge; Buckden
Novi:
1. Coniston
2. Patterdale
3. Glenridding
4. Borrowdale
5. Seathwaite
6. Wasdale Head
7. Elterwater
8. Chapel Stile
9. Edale
10. Hope
11. Hathersage
12. Eyam
13. Tideswell
14. Dent
15. Kettlewell
16. Reeth
17. Muker
18. Thwaite
19. Keld
20. Askrigg
21. Grassington
22. Kinlochewe
23. Torridon
24. Glenfinnan
25. Kingussie
26. Newtonmore
27. Nethy Bridge
28. Glenmore
29. Ballater
30. Tomintoul
31. Dalwhinnie
32. Clachaig
33. Kingshouse
34. Killin
35. Luss
36. Arrochar
37. Crianlarich
38. Dolwyddelan
39. Penmachno
40. Trefriw
41. Dinas Mawddwy
42. Llanbedr
43. Nant Peris
44. Bethesda
45. Corris
46. Llangynog
47. Llanuwchllyn
48. Crickhowell
49. Talybont-on-Usk
50. Llanthony
51. Ystradfellte
52. Pontneddfechan
53. Roundwood
54. Enniskerry
55. Sneem
56. Glenbeigh
57. Cloghane
58. Dunquin
59. Gougane Barra
60. Leenane
61. Glencolmcille
62. Dunlewey
63. Gweedore
64. Rostrevor
65. Annalong
66. Cushendall
67. Glenariff
68. Ennerdale Bridge
69. Rosthwaite
70. Hartsop
71. Mungrisdale
72. Threlkeld
73. Askham
74. Hubberholme
75. Malham Cove
76. Arncliffe
77. Linton

### K0202_02 – Name a mountain pass in Britain or Ireland.
Granice: Named passes or gaps through mountains or hills that roads or paths cross; not mountains, peaks, hills or towns.
Osnovni popis: Hardknott Pass; Wrynose Pass; Kirkstone Pass; Snake Pass; Llanberis Pass; Conor Pass; Gap of Dunloe; Healy Pass; Moll's Gap; Sally Gap; Bealach na Bà; Rest and Be Thankful; Drumochter Pass; Pass of Killiecrankie; Cairnwell Pass; Devil's Elbow; Bwlch y Groes; Barnesmore Gap
Novi:
1. Honister Pass
2. Newlands Pass
3. Whinlatter Pass
4. Buttertubs Pass
5. Fleet Moss
6. Winnats Pass
7. Hartside Pass
8. Stainmore Pass
9. Gospel Pass
10. Nant Ffrancon Pass
11. Horseshoe Pass
12. Pen-y-Pass
13. Abergwesyn Pass
14. Bwlch Drws Ardudwy
15. Bwlch Tyddiad
16. Pass of Leny
17. Pass of Brander
18. Pass of Glencoe
19. Cairn o' Mount
20. Devil's Staircase
21. Corrieyairack Pass
22. Lairig Ghru
23. Lairig an Laoigh
24. Glen Shee
25. Lecht Road
26. Ballaghbeama Gap
27. Coomakista Pass
28. Windy Gap
29. Mamore Gap
30. Glenshane Pass
31. Pass of Keimaneigh
32. Ballaghisheen Pass
33. Glengesh Pass
34. Wicklow Gap
35. Sheeffry Pass
36. Maumturk Pass
37. Priest's Leap
38. Gap of Mamore
39. Black Gap
40. Cwm Idwal
41. Sligachan Pass
42. Gap of the Dunloe
43. Ladder Pass
44. Glen Docherty

### K0202_03 – Name a county town, the administrative seat of a county in Britain or Ireland.
Granice: Only the main administrative town of a county (seat of the county council or county government); not national capitals, not other towns of a county, not cities that are not county seats.
Osnovni popis: Exeter; Cork; Limerick; Galway; Sligo; Dorchester; Taunton; Lewes; Chelmsford; Hertford; Maidstone; Warwick; Ennis; Tralee; Wexford; Kilkenny; Dundalk; Mullingar; Letterkenny; Carmarthen; Oakham; Carrick-on-Shannon; Mold; Caernarfon; Llandrindod Wells; Dumfries; Naas; Clonmel; Dungarvan
Novi:
1. Aylesbury
2. Bedford
3. Reading
4. Cambridge
5. Chester
6. Truro
7. Carlisle
8. Matlock
9. Durham
10. Gloucester
11. Winchester
12. Hereford
13. Huntingdon
14. Preston
15. Lancaster
16. Leicester
17. Lincoln
18. Norwich
19. Northampton
20. Nottingham
21. Oxford
22. Shrewsbury
23. Stafford
24. Ipswich
25. Guildford
26. Kingston upon Thames
27. Worcester
28. York
29. Trowbridge
30. Beverley
31. Northallerton
32. Appleby
33. Bodmin
34. Perth
35. Inverness
36. Dingwall
37. Dornoch
38. Wick
39. Stirling
40. Cupar
41. Montrose
42. Forfar
43. Elgin
44. Banff
45. Aberdeen
46. Inverurie
47. Kirkwall
48. Lerwick
49. Lanark
50. Ayr
51. Paisley
52. Dumbarton
53. Rothesay
54. Inveraray
55. Haddington
56. Jedburgh
57. Selkirk
58. Duns
59. Peebles
60. Kirkcudbright
61. Wigtown
62. Kinross
63. Alloa
64. Hamilton
65. Haverfordwest
66. Cardigan
67. Brecon
68. Welshpool
69. Ruthin
70. Dolgellau
71. Beaumaris
72. Monmouth
73. Tullamore
74. Portlaoise
75. Carlow
76. Longford
77. Trim
78. Navan
79. Wicklow
80. Lifford
81. Castlebar
82. Roscommon
83. Cavan
84. Monaghan
85. Nenagh
86. Antrim
87. Downpatrick
88. Armagh
89. Omagh
90. Enniskillen
91. Derry

### K0301_01 – Name a thing or place you meet on a long motorway trip in the British Isles – physical features, roadside places or situations on or beside the motorway; not vehicles, place names or traffic rules
Granice: 
Osnovni popis: Service station; Rest area; Lay-by; Toll booth; Hard shoulder; Slip road; Junction; Gantry; Speed camera; Average speed camera; Roadworks; Contraflow; Central reservation; Crash barrier; Cat's eyes; Rumble strip; Emergency refuge area; Overbridge; Emergency roadside telephone; Traffic jam; Accident
Novi:
1. Variable speed limit sign
2. Smart motorway
3. Matrix sign
4. Traffic cones (Cones)
5. Road signs
6. Breakdown
7. Petrol station
8. Fuel station
9. McDonald's
10. Costa
11. Greggs
12. Starbucks
13. KFC
14. Little Chef
15. Welcome Break
16. Moto
17. Roadchef
18. Premier Inn
19. Travelodge
20. Lorry park
21. HGV park
22. Lorries
23. Caravans
24. Police car
25. Overpass
26. Underpass
27. Embankment
28. Cutting
29. Viaduct
30. Tunnel
31. Fast lane
32. Inside lane
33. Middle lane
34. Outside lane
35. Services sign
36. Distance marker
37. Marker post
38. Grass verge
39. Verge
40. Roadkill
41. Red kite
42. Pylons
43. Wind turbines
44. Electric vehicle charging point (EV charger)
45. Car park
46. Speed limit sign
47. Concrete barrier
48. Cable barrier
49. Noise barrier
50. Street lights
51. Dual carriageway
52. Roundabout
53. Exit
54. Merge
55. Junction number
56. Red X
57. Fog
58. Heavy rain
59. Lorry
60. Coach
61. Toilets
62. Fuel
63. Ice
64. Gravel
65. M50 toll
66. Ireland motorway sign
67. Cats eyes

### K0302_01 – Name a job that people do at a railway station or on a train in the British Isles.
Granice: Staff roles at stations or on trains only; not company owners, passengers, or trackside, signal-box and engineering roles.
Osnovni popis: Train driver; Station manager; Guard; Ticket inspector; Conductor; Ticket office clerk; Porter; Train manager; Customer service assistant; Platform assistant; Ticket collector; Train cleaner; Buffet attendant; Dining car chef; Fireman
Novi:
1. Station supervisor
2. Station staff
3. Train dispatcher (Platform dispatcher)
4. Station announcer
5. Information assistant
6. Onboard host
7. Catering steward
8. Train steward
9. Chef
10. Barista
11. Station cleaner
12. Security officer
13. Travel centre advisor
14. Lost property clerk
15. Left luggage attendant
16. Station foreman
17. Second man
18. Driver's assistant
19. Train crew
20. Customer service host
21. Retail assistant
22. Transport police officer (BTP officer)
23. Signalman (Signaller)
24. Duty manager
25. Information desk staff
26. Mobile ticket inspector

### K0302_02 – Name a scenic or mountain railway in Great Britain or Ireland – a named line famous for its views or for its tourist or heritage trains, including rack and cog railways.
Granice: Named lines, tramways and funiculars in GB or Ireland mainly known for scenery or as tourist or heritage services; not city metro or everyday commuter lines.
Osnovni popis: Snowdon Mountain Railway; West Highland Line; Jacobite steam train; Settle–Carlisle Line; Ffestiniog Railway; Welsh Highland Railway; Talyllyn Railway; North Yorkshire Moors Railway; Keighley and Worth Valley Railway; Severn Valley Railway; Bluebell Railway; Vale of Rheidol Railway; Ravenglass and Eskdale Railway; Great Orme Tramway; Giant's Causeway Tramway; Brecon Mountain Railway; Lynton and Lynmouth Cliff Railway
Novi:
1. Fairbourne Railway
2. Bala Lake Railway
3. Llanberis Lake Railway
4. Welshpool and Llanfair Light Railway
5. Corris Railway
6. Gwili Railway
7. Llangollen Railway
8. Heart of Wales Line
9. Cambrian Coast Railway
10. Far North Line
11. Kyle of Lochalsh Line
12. Cumbrian Coast Line
13. St Ives Bay Line
14. Tarka Line
15. Looe Valley Line
16. Esk Valley Line
17. Snaefell Mountain Railway
18. Manx Electric Railway
19. Isle of Man Steam Railway
20. Groudle Glen Railway
21. Douglas Horse Tramway
22. Lakeside and Haverthwaite Railway
23. Dartmouth Steam Railway
24. South Devon Railway
25. West Somerset Railway
26. Bodmin and Wenford Railway
27. Swanage Railway
28. Watercress Line (Mid Hants Railway)
29. Kent and East Sussex Railway
30. Romney, Hythe and Dymchurch Railway
31. Isle of Wight Steam Railway
32. Great Central Railway
33. Nene Valley Railway
34. Embsay and Bolton Abbey Steam Railway
35. Wensleydale Railway
36. Weardale Railway
37. Strathspey Railway
38. Caledonian Railway
39. Bo'ness and Kinneil Railway
40. Royal Deeside Railway
41. Leadhills and Wanlockhead Railway
42. Dean Forest Railway
43. Gloucestershire Warwickshire Railway
44. Dartmoor Railway
45. Downpatrick and County Down Railway
46. Whitehead Railway
47. Fintown Railway
48. West Clare Railway
49. Waterford and Suir Valley Railway
50. Cavan and Leitrim Railway
51. Tralee and Blennerville Railway
52. Bridgnorth Cliff Railway
53. Saltburn Cliff Lift
54. Babbacombe Cliff Railway
55. Aberystwyth Cliff Railway
56. Hastings East Hill Lift
57. Folkestone Leas Lift
58. Cairngorm Mountain Railway
59. Lynton and Barnstaple Railway
60. Ffestiniog and Welsh Highland Railways
61. North Norfolk Railway (Poppy Line)
62. Mid Norfolk Railway
63. Bure Valley Railway
64. Mid-Suffolk Light Railway
65. Spa Valley Railway
66. Epping Ongar Railway
67. Eden Valley Railway
68. Peak Rail
69. Churnet Valley Railway
70. Ecclesbourne Valley Railway
71. Midland Railway Butterley
72. Isle of Man Railway
73. Brecon Mountain
74. Statfold Barn Railway
75. Leighton Buzzard Light Railway
76. Amberley Museum Railway

### K0303_01 – Name a part of a car
Granice: Any component of a car, inside or outside; not car brands, models or fuels
Osnovni popis: Engine; Wheel; Tyre; Steering wheel; Brake; Brake pedal; Brake pad; Brake disc; Accelerator; Clutch; Gearbox; Gear stick; Handbrake; Windscreen; Windscreen wiper; Windscreen washer; Headlight; Tail light; Indicator; Brake light; Fog light; Bumper; Bonnet; Boot; Wing; Door; Window; Wing mirror; Rear-view mirror; Roof; Sunroof; Roof rack; Seatbelt; Airbag; Seat; Headrest; Dashboard; Speedometer; Radio; Horn; Glovebox; Sun visor; Hubcap; Battery; Alternator; Starter motor; Spark plug; Radiator; Exhaust; Silencer; Catalytic converter; Fuel tank; Fuel cap; Oil filter; Air filter; Dipstick; Sump; Suspension; Shock absorber; Axle; Drive shaft; Chassis; Number plate; Grille; Spoiler; Tow bar; Fan belt; Timing belt; Camshaft; Piston; Cylinder; Turbocharger; Carburettor; Cruise control; Fuse box; Wheel nut; Jack; Spare wheel; Sill; Pillar
Novi:
1. Rear window
2. Rear windscreen
3. Rear window heater
4. Demister
5. Heater
6. Air conditioning
7. Ignition
8. Ignition key
9. Key fob
10. Central locking
11. Door handle
12. Door lock
13. Reversing light
14. Hazard lights
15. Sidelights
16. Dipped beam
17. Main beam
18. Daytime running lights
19. Brake caliper
20. Brake fluid
21. Master cylinder
22. ABS
23. Handbrake lever
24. Gear knob
25. Flywheel
26. Crankshaft
27. Connecting rod
28. Head gasket
29. Valve
30. Rocker cover
31. Oil pump
32. Oil cap
33. Water pump
34. Thermostat
35. Coolant
36. Expansion tank
37. Radiator cap
38. Radiator hose
39. Heater matrix
40. Fuel pump
41. Fuel injector
42. Fuel filter
43. Throttle body
44. Inlet manifold
45. Exhaust manifold
46. Intercooler
47. Lambda sensor
48. Oxygen sensor
49. Diesel particulate filter (DPF)
50. Tailpipe
51. Wheel arch
52. Wheel trim
53. Valve cap
54. Wheel bearing
55. CV joint
56. Track rod end
57. Wishbone
58. Anti-roll bar
59. Coil spring
60. Leaf spring
61. Strut
62. Subframe
63. Steering rack
64. Steering column
65. Power steering pump
66. Ball joint
67. Handbrake cable
68. Clutch cable
69. Differential
70. Mud flap
71. Mudguard
72. Tailgate
73. Boot lid
74. Parcel shelf
75. Floor mat
76. Carpet
77. Headliner
78. Armrest
79. Centre console
80. Cup holder
81. Cigarette lighter
82. Power socket
83. Sat nav
84. Infotainment system
85. Rev counter
86. Tachometer
87. Fuel gauge
88. Temperature gauge
89. Odometer
90. Warning lights
91. Steering lock
92. Pedals
93. Footwell
94. Interior light
95. Courtesy light
96. Seatbelt pretensioner
97. Child lock
98. Isofix point
99. Tow hook
100. Towing eye
101. Badge
102. Bonnet release
103. Bonnet catch
104. Fuel flap
105. Aerial
106. Antenna
107. Parking sensors
108. Reversing camera
109. Bearing
110. Gasket
111. Hose
112. Pulley

### K0303_02 – Name a traffic offence that can get a driver fined or stopped
Granice: Offences by the driver while driving or parking a car on roads in Great Britain or Ireland; not the car's own paperwork alone
Osnovni popis: Speeding; Drink driving; Using a mobile phone while driving; Not wearing a seatbelt; Running a red light; Parking on double yellow lines; Driving without insurance; Driving without a valid MOT; Driving without a valid NCT; Driving untaxed; Driving without a licence; Driving while disqualified; Careless driving; Dangerous driving; Driving with bald tyres; Driving with a faulty light; Driving with a cracked windscreen; Driving with a child not in a car seat; Using a bus lane; Driving the wrong way; Failing to give way; Ignoring a stop sign; Going through a no-entry sign; Overtaking on a double white line; Making an illegal U-turn; Parking on the pavement; Dangerous overtaking; Failing to stop after an accident
Novi:
1. Drug driving
2. Driving under the influence of drugs
3. Tailgating
4. Parking in a disabled bay
5. Parking on a single yellow line
6. Parking on zigzag lines
7. Parking on a zebra crossing
8. Stopping in a box junction
9. Failing to stop at a zebra crossing
10. Failing to indicate
11. Driving without lights
12. Driving without road tax
13. Overstaying parking time
14. Parking on a clearway
15. Parking in a loading bay
16. Parking on a red route
17. Parking in a bus stop
18. Blocking a driveway
19. Parking on double red lines
20. Parking across a dropped kerb
21. Driving in a cycle lane
22. Driving on the hard shoulder
23. Crossing a solid white line
24. Not paying congestion charge
25. Failing to pay a toll
26. Failing to pay M50 toll
27. Failing to pay ULEZ charge
28. Ignoring a red X
29. Driving with an obscured number plate
30. Driving with an illegal number plate
31. Driving with an unsecured load
32. Driving with an overloaded vehicle
33. Driving with a defective tyre
34. Driving with a passenger not wearing a seatbelt
35. Driving with excess alcohol
36. Failing to report an accident
37. Failing to provide a breath sample
38. Refusing to provide a specimen
39. Failing to give details after an accident
40. Driving unaccompanied on a provisional licence
41. Driving without L plates
42. Taking a vehicle without consent
43. Using a bus gate
44. Driving through a school street restriction
45. Driving in a low emission zone without paying
46. Driving in a pedestrian zone
47. Street racing
48. Failing to stop for police
49. Failing to stop for a school crossing patrol
50. Stopping on a level crossing
51. Parking in a residents' bay
52. Parking in a cycle lane
53. Driving with an obstructed view
54. Not displaying a parking ticket
55. Failing to display a pay and display ticket
56. Driving on the wrong side of the road
57. Failing to stop at a red light
58. Driving a vehicle in a dangerous condition
59. Using headphones while driving
60. Tailgate

### K0304_01 – Name an airline that flies to or within the British Isles, including low-cost carriers.
Granice: Airlines with scheduled or regular flights to or within Great Britain or Ireland, including the Channel Islands and Isle of Man. Airports, airline groups and defunct airlines do not count.
Osnovni popis: British Airways; Ryanair; easyJet; Aer Lingus; Lufthansa; KLM; Air France; Jet2; Wizz Air; Vueling; Emirates; Qatar Airways; Turkish Airlines; Icelandair; Norwegian; Loganair; Aurigny; Blue Islands; Hebridean Air Services; TAP Air Portugal; Iberia; Delta Air Lines; United Airlines; American Airlines; Air Canada
Novi:
1. Virgin Atlantic
2. TUI Airways (TUI)
3. Scandinavian Airlines (SAS)
4. Finnair
5. Swiss (Swiss International Air Lines)
6. Austrian Airlines
7. Brussels Airlines
8. LOT Polish Airlines (LOT)
9. Aegean Airlines
10. ITA Airways
11. Eurowings
12. airBaltic
13. Etihad (Etihad Airways)
14. Singapore Airlines
15. Cathay Pacific
16. Qantas
17. Air India
18. Ethiopian Airlines
19. EgyptAir
20. Royal Air Maroc
21. Saudia
22. Kuwait Airways
23. Gulf Air
24. Oman Air
25. Japan Airlines
26. ANA (All Nippon Airways)
27. Korean Air
28. Air China
29. Air Europa
30. Condor
31. Edelweiss
32. Luxair
33. Croatia Airlines
34. Air Serbia
35. Volotea
36. Transavia
37. Pegasus
38. SunExpress
39. Smartwings
40. CityJet
41. Emerald Airlines
42. Eastern Airways
43. Skybus (Isles of Scilly Skybus)
44. BA CityFlyer (British Airways CityFlyer)
45. Air Transat
46. WestJet
47. Aeromexico
48. Air Malta
49. Norse Atlantic
50. Philippine Airlines
51. Thai Airways
52. Vietnam Airlines
53. Malaysia Airlines
54. Kenya Airways
55. EL AL
56. Azores Airlines
57. Air Mauritius
58. Ryanair UK
59. Titan Airways
60. Flybe
61. Aer Arann
62. Eurowings Discover
63. Binter Canarias
64. Air Canada Rouge
65. Hainan Airlines
66. China Southern
67. China Eastern
68. Air Astana
69. Azerbaijan Airlines
70. Uzbekistan Airways

### K0304_02 – Name an aircraft type or aircraft manufacturer whose passenger planes fly over the British Isles.
Granice: Passenger aircraft models or manufacturers of such aircraft that are in regular service in the region or were common there. Individual aircraft, registrations, military jets and vintage planes no longer in service do not count.
Osnovni popis: Boeing 737; Airbus A320; Airbus; Boeing; Boeing 787 Dreamliner; Boeing 777; Boeing 747; Airbus A380; Airbus A350; Airbus A321; Embraer; ATR 72; Bombardier; De Havilland Canada Dash 8; BAe 146; Fokker 100; Saab 340; Boeing 757; Airbus A330
Novi:
1. Airbus A319
2. Airbus A320neo
3. Airbus A321neo
4. Airbus A220
5. Airbus A340
6. Airbus A330neo
7. Airbus A350-1000
8. Boeing 737 MAX
9. Boeing 737-800
10. Boeing 767
11. Boeing 787-9
12. Boeing 777-300ER
13. Embraer E190
14. Embraer E175
15. Embraer E195-E2
16. Embraer ERJ-145
17. ATR 72-600
18. Bombardier CRJ900 (CRJ900)
19. Bombardier CRJ200
20. Saab 2000
21. BAe Jetstream 41 (Jetstream)
22. Britten-Norman Islander (BN-2 Islander)
23. Dornier 228 (Dornier)
24. Dornier 328
25. Fokker 50
26. Fokker 70
27. Avro RJ85
28. Avro RJ100
29. De Havilland Twin Otter
30. Airbus A318
31. Boeing 737-700
32. Boeing 737-900
33. Airbus A310
34. Airbus A300
35. Boeing 717
36. Sukhoi Superjet
37. Cessna Caravan

### K0306_01 – Name an island that has a regular ferry connection from Great Britain or Ireland.
Granice: Islands with a regular passenger or vehicle ferry service from the mainland or another island of GB or Ireland. Not islands reached only by bridge, causeway or plane; not Channel Islands; not one-off boat trips.
Osnovni popis: Isle of Wight; Isle of Man; Arran; Mull; Islay; Isles of Scilly; Shetland; Iona; Lewis; Bute; Aran Islands; Inishmore; Lundy; Brownsea Island; Jura; Barra; Uist; Great Cumbrae; Tiree; Gigha; Colonsay; Eigg; Rum; Raasay; Rathlin Island; Tory Island; Clare Island; Inishbofin; Coll; Lismore; Canna; Muck; Arranmore; Bere Island; Cape Clear; Sherkin
Novi:
1. Orkney (Mainland Orkney)
2. Hoy
3. Rousay
4. Westray
5. Papa Westray
6. Sanday
7. Stronsay
8. Eday
9. Shapinsay
10. Egilsay
11. Flotta
12. Graemsay
13. Unst
14. Yell
15. Fetlar
16. Whalsay
17. Bressay
18. Foula
19. Papa Stour
20. Fair Isle
21. Out Skerries
22. Harris (Isle of Harris)
23. Berneray
24. Eriskay
25. Kerrera
26. Luing
27. Easdale
28. Ulva
29. Scalpay
30. St Mary's
31. Tresco
32. St Martin's
33. Bryher
34. St Agnes
35. Caldey Island
36. Bardsey Island
37. Skomer
38. Piel Island
39. Sanda
40. Inisheer (Inis Oírr)
41. Inishmaan (Inis Meáin)
42. Valentia Island
43. Great Blasket (Blasket Islands)
44. Whiddy Island
45. Inishturk
46. Inishbiggle
47. Gola Island
48. Heir Island
49. Long Island
50. Coney Island
51. Spike Island
52. Dursey Island
53. Skellig Michael
54. Inishmurray
55. Inchkeith
56. Isle of May
57. Inchcolm
58. Lindisfarne
59. Farne Islands
60. Burgh Island
61. St Michael's Mount
62. Hilbre Island
63. Ailsa Craig
64. Sheep Island
65. Ireland's Eye
66. Lambay Island
67. Dalkey Island

### K0401_01 – Name a man-made reservoir or dammed lake in Great Britain or Ireland
Granice: Only artificial lakes created by a dam; natural lakes, even if a dam raises their level, do not count
Osnovni popis: Rutland Water; Kielder Water; Lake Vyrnwy; Ladybower Reservoir; Elan Valley Reservoirs; Grafham Water; Carsington Water; Chew Valley Lake; Draycote Water; Llyn Celyn; Burrator Reservoir; Silent Valley Reservoir; Poulaphouca Reservoir; Queen Elizabeth II Reservoir; Llyn Brianne; Llyn Clywedog; Cow Green Reservoir; Scar House Reservoir; Inniscarra Reservoir; Carrigadrohid Reservoir
Novi:
1. Haweswater (Haweswater Reservoir)
2. Thirlmere (Thirlmere Reservoir)
3. Derwent Reservoir
4. Howden Reservoir
5. Bewl Water
6. Pitsford Water
7. Hanningfield Reservoir
8. Abberton Reservoir
9. Farmoor Reservoir
10. Wraysbury Reservoir
11. Queen Mother Reservoir
12. Ardingly Reservoir
13. Wimbleball Lake
14. Roadford Lake
15. Colliford Lake
16. Siblyback Lake
17. Stithians Reservoir
18. Meldon Reservoir
19. Fernworthy Reservoir
20. Blithfield Reservoir
21. Tittesworth Reservoir
22. Fewston Reservoir
23. Swinsty Reservoir
24. Grimwith Reservoir
25. Gouthwaite Reservoir
26. Llyn Brenig
27. Llyn Alaw
28. Llyn Trawsfynydd
29. Llyn Stwlan
30. Claerwen Reservoir
31. Craig Goch Reservoir
32. Pen y Garreg Reservoir
33. Caban Coch Reservoir
34. Garreg Ddu Reservoir
35. Talybont Reservoir
36. Usk Reservoir
37. Pontsticill Reservoir
38. Cantref Reservoir
39. Llwyn-on Reservoir
40. Llandegfedd Reservoir
41. Llys y Fran Reservoir
42. Loch Sloy
43. Loch Doon
44. Loch Glascarnoch
45. Loch Shin
46. Loch Cluanie
47. Loch Faskally
48. Loch Errochty
49. Loch Quoich
50. Loch Mullardoch
51. Carron Valley Reservoir
52. Daer Reservoir
53. Megget Reservoir
54. Talla Reservoir
55. Gladhouse Reservoir
56. Glencorse Reservoir
57. Clatteringshaws Loch
58. Leixlip Reservoir
59. Ballymore Eustace Reservoir
60. Roundwood Reservoir
61. Vartry Reservoir
62. Bohernabreena Reservoir
63. Turlough Hill
64. Spelga Dam
65. Woodburn Reservoirs
66. Ogston Reservoir
67. Toddbrook Reservoir
68. Rivington Reservoirs

### K0402_02 – Name gorges, canyons and caves visited by tourists in the British Isles
Granice: Named natural gorges, canyons, ravines and caves that tourists can visit; man-made tunnels, mines and quarries do not count.
Osnovni popis: Cheddar Gorge; Fingal's Cave; Avon Gorge; Wookey Hole; Kents Cavern; Dan yr Ogof; Peak Cavern; Gordale Scar; Dunloe Gap; Marble Arch Caves; Dunmore Cave; Aillwee Cave; Mitchelstown Cave; Blue John Cavern; Gaping Gill; Smoo Cave; Corrieshalloch Gorge; Glenariff Glen; Ogof Ffynnon Ddu; Doolin Cave
Novi:
1. Lydford Gorge
2. Ebbor Gorge
3. Burrington Combe
4. Aberglaslyn Pass
5. Devil's Kitchen (Twll Du)
6. Porth yr Ogof
7. White Scar Cave (White Scar Caves)
8. Ingleborough Cave
9. Stump Cross Caverns
10. Mother Shipton's Cave
11. Treak Cliff Cavern
12. Speedwell Cavern
13. Poole's Cavern
14. Thor's Cave
15. Victoria Cave
16. Gough's Cave
17. Cox's Cave
18. Wemyss Caves
19. Crag Cave
20. Pol an Ionain
21. Cladagh Glen
22. Devil's Glen
23. Dovedale
24. Lathkill Dale
25. Monsal Dale
26. Cheddar Caves
27. Cathedral Cave
28. Swildon's Hole
29. Fairy Glen

### K0403_02 – Name a peninsula or cape in the British Isles
Granice: Named peninsulas, capes and headlands only; islands do not count
Osnovni popis: Land's End; Beachy Head; The Lizard; Cape Wrath; Gower Peninsula; Wirral Peninsula; Dungeness; Kintyre; Mull of Kintyre; Dingle Peninsula; Malin Head; Mizen Head; Inishowen Peninsula; Lleyn Peninsula; Flamborough Head; Spurn Head; Ardnamurchan Point; Duncansby Head; Hook Head; Loop Head; Dunnet Head; Ness Point; Hartland Point; Start Point; Strumble Head; St David's Head; Mull of Galloway
Novi:
1. Cape Cornwall
2. Rame Head
3. Prawle Point
4. Portland Bill
5. Selsey Bill
6. Orford Ness
7. Great Orme
8. Little Orme
9. Worms Head
10. Mumbles Head
11. St Bees Head
12. Morte Point
13. Foreland Point
14. Hengistbury Head
15. Durlston Head
16. St Alban's Head
17. Berry Head
18. Bolt Head
19. Bolt Tail
20. Dodman Point
21. Gribbin Head
22. Pendeen Watch
23. Trevose Head
24. Roseland Peninsula
25. South Foreland
26. North Foreland
27. Filey Brigg
28. Fife Ness
29. Buchan Ness
30. Kinnaird Head
31. Tarbat Ness
32. Strathy Point
33. Mull of Oa
34. Rhinns of Galloway (Rhins of Galloway)
35. Rhinns of Islay
36. Applecross Peninsula
37. Knoydart
38. Ardnamurchan Peninsula
39. Cowal Peninsula
40. Sleat
41. Trotternish
42. Waternish
43. Duirinish
44. Marloes Peninsula
45. St David's Peninsula
46. Angle Peninsula
47. Castlemartin Peninsula
48. Furness Peninsula
49. Cartmel Peninsula
50. Hoo Peninsula
51. Isle of Purbeck
52. Black Isle
53. Rame Peninsula
54. Penwith
55. Sheep's Head
56. Beara Peninsula
57. Iveragh Peninsula
58. Howth Head
59. Bray Head
60. Wicklow Head
61. Carnsore Point
62. Galley Head
63. Old Head of Kinsale
64. Dunmore Head
65. Slea Head
66. Hag's Head
67. Black Head
68. Fanad Head
69. Horn Head
70. Bloody Foreland
71. Slieve League
72. Malin Beg
73. Mullet Peninsula
74. Renvyle Peninsula
75. Mullaghmore Head
76. Downpatrick Head
77. Benwee Head
78. Ards Peninsula
79. Lecale Peninsula
80. Islandmagee
81. Fair Head
82. Torr Head
83. Bengore Head
84. Magilligan Point
85. Fylde
86. Cooley Peninsula
87. Lizard Peninsula

### K0404_01 – Name a valley in Britain or Ireland.
Granice: Named valleys and glens only; whole regions, vales and mountain ranges do not count
Osnovni popis: Glencoe; Glendalough; Wye Valley; Great Glen; Glen Nevis; Glen Shiel; Wensleydale; Swaledale; Nidderdale; Boyne Valley; Glen of Aherlow; Glen Affric; Glen Lyon; Ribble Valley; Glenmalure; Hell's Glen; Valley of the Rocks
Novi:
1. Glen Etive
2. Glen Clova
3. Glen Esk
4. Glen Isla
5. Glenshee (Glen Shee)
6. Glen Tilt
7. Glen Feshie
8. Glen Roy
9. Glen Spean
10. Glen Garry
11. Glen Moriston
12. Glen Urquhart
13. Glen Cannich
14. Glen Strathfarrar
15. Glen Orchy
16. Glen Croe
17. Glen Falloch
18. Glen Dochart
19. Glen Ogle
20. Glenfinnan
21. Glen Sligachan
22. Glen Brittle
23. Glen Rosa
24. Glen Sannox
25. Glen Torridon
26. Glen Muick
27. Glenlivet (Glen Livet)
28. Strathspey (Strath Spey)
29. Strathglass
30. Strathnaver
31. Strathmore
32. Strathearn
33. Annandale
34. Nithsdale
35. Teviotdale
36. Liddesdale
37. Tweeddale
38. Clydesdale
39. Lauderdale
40. Rhondda Valley (Rhondda)
41. Taff Valley (Taff Vale)
42. Cynon Valley
43. Neath Valley
44. Swansea Valley
45. Afan Valley
46. Ogmore Valley
47. Sirhowy Valley
48. Ebbw Valley
49. Rhymney Valley
50. Usk Valley
51. Elan Valley
52. Rheidol Valley (Vale of Rheidol)
53. Conwy Valley
54. Ogwen Valley (Dyffryn Ogwen)
55. Nant Ffrancon
56. Nantlle Valley
57. Ceiriog Valley
58. Dee Valley
59. Tywi Valley (Towy Valley)
60. Teifi Valley
61. Gwendraeth Valley
62. Dovedale
63. Derwent Valley
64. Hope Valley
65. Monsal Dale
66. Lathkill Dale
67. Millers Dale
68. Dentdale
69. Wharfedale
70. Airedale
71. Calderdale
72. Ribblesdale
73. Teesdale
74. Weardale
75. Tynedale
76. Coquetdale
77. Redesdale
78. Borrowdale
79. Langdale
80. Great Langdale
81. Eskdale
82. Wasdale
83. Ennerdale
84. Patterdale
85. Kentmere
86. Longsleddale
87. Duddon Valley
88. Newlands Valley
89. Rosedale
90. Farndale
91. Littondale
92. Bishopdale
93. Coverdale
94. Chew Valley
95. Thames Valley
96. Severn Valley
97. Test Valley
98. Itchen Valley
99. Cuckmere Valley
100. Ouse Valley
101. Golden Valley
102. Teme Valley
103. Tamar Valley
104. Dart Valley
105. Exe Valley
106. Axe Valley
107. Glenmacnass
108. Glen of Imaal
109. Glenasmole
110. Glen of the Downs
111. Devil's Glen
112. Glendasan
113. Glenveagh
114. Glenarm
115. Glenariff
116. Glenelly
117. Glencolmcille
118. Gleninchaquin
119. Glengarriff
120. Glenbeigh
121. Black Valley
122. Poisoned Glen
123. Glencar
124. Barrow Valley
125. Nore Valley
126. Suir Valley
127. Blackwater Valley
128. Lee Valley
129. Bandon Valley
130. Slaney Valley
131. Liffey Valley
132. Dargle Valley
133. Lagan Valley
134. Bann Valley
135. Roe Valley
136. Foyle Valley
137. Glens of Antrim
138. Silent Valley

### K0404_02 – Name a large forest or woodland area in Britain or Ireland.
Granice: Named forests, woods or forest regions only; single trees and parks do not count
Osnovni popis: New Forest; Forest of Dean; Sherwood Forest; Kielder Forest; Epping Forest; Ashdown Forest; Wyre Forest; Savernake Forest; Thetford Forest; Hatfield Forest; Forest of Bowland; Caledonian Forest; Rothiemurchus Forest; Black Wood of Rannoch; Killarney Oakwoods; Ettrick Forest; Wistman's Wood
Novi:
1. Cannock Chase
2. Delamere Forest
3. Grizedale Forest
4. Dalby Forest
5. Hamsterley Forest
6. Whinlatter Forest
7. Rockingham Forest
8. Salcey Forest
9. Whittlewood Forest
10. Windsor Forest
11. Windsor Great Park
12. Alice Holt Forest
13. Wychwood (Wychwood Forest)
14. Macclesfield Forest
15. Charnwood Forest
16. Needwood Forest
17. Haldon Forest
18. Bellever Forest
19. Rendlesham Forest
20. Hainault Forest
21. Waltham Forest
22. Burnham Beeches
23. Cranborne Chase
24. Wentwood
25. Gwydir Forest
26. Coed y Brenin
27. Coed Llandegla
28. Brechfa Forest
29. Afan Forest Park
30. Clocaenog Forest
31. Hafren Forest
32. Galloway Forest Park
33. Glentrool Forest
34. Argyll Forest Park
35. Queen Elizabeth Forest Park
36. Glen Affric
37. Abernethy Forest
38. Glenmore Forest
39. Culbin Forest
40. Darnaway Forest
41. Glen Tanar
42. Ballochbuie Forest
43. Tay Forest Park
44. Glen Finglas
45. Tentsmuir Forest
46. Knapdale Forest
47. Gortin Glen Forest Park
48. Tollymore Forest Park
49. Castlewellan Forest Park
50. Slieve Gullion Forest Park
51. Kilbroney Forest (Rostrevor Forest)
52. Davagh Forest
53. Banagher Glen
54. Ballyhoura Forest
55. Gougane Barra Forest Park
56. Glengarriff Woods
57. Lough Key Forest Park
58. Portumna Forest Park
59. Avondale Forest Park
60. Castle Archdale Forest
61. Florence Court Forest
62. Sherwood Pines
63. Ae Forest

### K0405_01 – Name a wild animal that is endangered or legally protected in Britain or Ireland.
Granice: Wild animals only, known as endangered or protected by law or a threatened-species list; no pets, farm animals or plants.
Osnovni popis: Red squirrel; Otter; Golden eagle; Pine marten; Red kite; Hedgehog; Bottlenose dolphin; Corncrake; Water vole; Hen harrier; Cornish chough; European eel; White-tailed eagle; Harbour porpoise; Great crested newt; Sand lizard; Large blue; Freshwater pearl mussel; Kerry slug
Novi:
1. Badger (Eurasian badger)
2. Bat (Bats)
3. Barn owl
4. Hazel dormouse (Dormouse)
5. Natterjack toad
6. Smooth snake
7. Adder
8. Slow worm
9. Grass snake
10. Wildcat (Scottish wildcat)
11. Capercaillie
12. Black grouse
13. Osprey
14. Peregrine falcon (Peregrine)
15. Bittern
16. Avocet
17. Stone-curlew
18. Nightjar
19. Dartford warbler
20. Cirl bunting
21. Lapwing
22. Curlew
23. Skylark
24. Turtle dove
25. Cuckoo
26. Nightingale
27. Atlantic puffin (Puffin)
28. Manx shearwater
29. Storm petrel
30. Roseate tern
31. Little tern
32. Arctic tern
33. Great skua
34. Kittiwake
35. Golden plover
36. Whooper swan
37. Bewick's swan
38. Greenland white-fronted goose
39. Red-throated diver
40. Black-throated diver
41. Marsh harrier
42. Montagu's harrier
43. Merlin
44. Goshawk
45. Red grouse
46. Ptarmigan
47. Dotterel
48. Snow bunting
49. Ring ouzel
50. Twite
51. Hawfinch
52. Marsh tit
53. Willow tit
54. Yellowhammer
55. House sparrow
56. Starling
57. Song thrush
58. Grey seal
59. Common seal (Harbour seal)
60. Basking shark
61. Common dolphin
62. Minke whale
63. Humpback whale
64. Killer whale (Orca)
65. Sperm whale
66. Long-finned pilot whale
67. Fin whale
68. Risso's dolphin
69. Leatherback turtle
70. Loggerhead turtle
71. Atlantic salmon
72. Sea trout
73. Sturgeon
74. Allis shad
75. Twaite shad
76. Pollan
77. Arctic char
78. Vendace
79. Powan
80. Sea lamprey
81. River lamprey
82. Brook lamprey
83. White-clawed crayfish
84. Stag beetle
85. Glow-worm
86. Marsh fritillary
87. Heath fritillary
88. High brown fritillary
89. Swallowtail butterfly
90. Chequered skipper
91. Black hairstreak
92. Large heath
93. Duke of Burgundy
94. Medicinal leech
95. Fen raft spider
96. Ladybird spider
97. Beaver (Eurasian beaver)
98. Polecat
99. Mountain hare
100. Irish hare
101. Brown hare
102. Irish stoat
103. Stoat
104. Bechstein's bat
105. Greater horseshoe bat
106. Lesser horseshoe bat
107. Barbastelle
108. Pool frog
109. Water shrew
110. Harvest mouse
111. Scottish crossbill
112. Short-eared owl
113. Great northern diver
114. Corn bunting
115. Lesser spotted woodpecker
116. Spotted flycatcher
117. Red-necked phalarope

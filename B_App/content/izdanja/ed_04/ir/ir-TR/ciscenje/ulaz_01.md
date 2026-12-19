# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga TR

Igra: Interrail liga TR – igrači iz regije (TR i turska dijaspora u DE, AT, NL, BE, FR); odgovori na turskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na turskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0102_01 – Bölgede tarihi eski şehir merkezi (Altstadt) ünlü bir turistik çekim olan bir şehri söyle.
Granice: Sadece şehirler, köyler değil. Eski şehir merkezi bilinen bir turistik çekim olmalı.
Osnovni popis: Amsterdam; İstanbul; Salzburg; Brügge; Strazburg; Lübeck; Heidelberg; Lyon; Trier; Gent; Maastricht; Nürnberg; Avignon; Bamberg; Mardin
Novi:
1. Köln (Cologne)
2. Dresden
3. Regensburg
4. Würzburg
5. Freiburg (Freiburg im Breisgau)
6. Rothenburg ob der Tauber
7. Quedlinburg
8. Goslar
9. Colmar
10. Annecy
11. Carcassonne
12. Rouen
13. Dijon
14. Bordeaux
15. Toulouse
16. Nancy
17. Metz
18. Troyes
19. Albi
20. Sarlat
21. Provins
22. Anvers (Antwerpen; Anvers)
23. Mechelen
24. Leuven
25. Ieper (Ypres)
26. Tournai
27. Namur
28. Delft
29. Utrecht
30. Haarlem
31. Leiden
32. Graz
33. Innsbruck
34. Viyana (Wien)
35. Linz
36. Konstanz
37. Görlitz
38. Wismar
39. Stralsund
40. Münster
41. Erfurt
42. Meißen (Meissen)
43. Lüneburg
44. Rostock
45. Safranbolu
46. Amasya
47. Şanlıurfa (Urfa)
48. Diyarbakır
49. Bursa
50. Edirne
51. Gaziantep
52. Eskişehir
53. Ankara
54. Konya
55. Mainz
56. Speyer
57. Worms
58. Aachen (Aix-la-Chapelle)
59. Düsseldorf
60. Bremen
61. Hamburg
62. Lille
63. Aix-en-Provence
64. Marsilya (Marseille)
65. Paris
66. Klagenfurt
67. Krems
68. Steyr
69. Dinant

### K0103_01 – Simplon ülkelerinde adı "yeni" anlamına gelen bir sözcükle başlayan bir yerleşim yeri söyle (ör. Neu-, Nieuw-, Neuf-, Yeni-, Ville-neuve).
Granice: Adı "yeni" anlamına gelen Neu-, Nieuw-, Neuf-, Yeni- veya Ville-neuve önekiyle başlayan yerleşimler sayılır; "neun" (dokuz) gibi benzer görünen adlar ve kişi adları sayılmaz.
Osnovni popis: Neustadt an der Weinstraße; Neu-Ulm; Neumarkt in der Oberpfalz; Neusiedl am See; Neumünster; Neuwied; Nieuwpoort; Nieuwegein; Villeneuve-d'Ascq; Villeneuve-Saint-Georges; Neufchâteau; Neuf-Brisach; Yenişehir; Yenimahalle
Novi:
1. Neuss
2. Neubrandenburg
3. Neuruppin
4. Neustrelitz
5. Neuburg an der Donau
6. Neunkirchen
7. Neustadt in Holstein
8. Neu-Isenburg
9. Nieuwerkerk aan den IJssel
10. Nieuwkoop
11. Nieuw-Vennep
12. Nieuw-Amsterdam
13. Neuilly-sur-Seine
14. Neuilly-sur-Marne
15. Neuilly-Plaisance
16. Neufchâtel-en-Bray
17. Villeneuve-sur-Lot
18. Villeneuve-lès-Avignon
19. Villeneuve-Loubet
20. Villeneuve-sur-Yonne
21. Villeneuve-Tolosane
22. Villeneuve-la-Garenne
23. Yenice
24. Yenifoça
25. Yeniköy
26. Yenipazar
27. Yeniçağa
28. Yenibosna

### K0103_02 – Simplon ülkelerinde adında bir azizin adı geçen (Saint-, Sankt-, Sint- gibi) bir yerleşim yeri söyle.
Granice: Adında "Saint", "Sankt" veya "Sint" gibi bir aziz önekiyle birlikte bir azizin adı bulunan kasaba ve köyler sayılır; kiliseler, caddeler ve bölgeler sayılmaz.
Osnovni popis: Saint-Malo; Saint-Etienne; Saint-Denis; Sankt Pölten; Sankt Anton am Arlberg; Sankt Augustin; Sankt Ingbert; Sankt Goar; Sankt Wolfgang im Salzkammergut; Sint-Niklaas; Sint-Truiden; Sint-Michielsgestel
Novi:
1. Saint-Quentin
2. Saint-Nazaire
3. Saint-Brieuc
4. Saint-Omer
5. Saint-Raphaël
6. Saint-Germain-en-Laye
7. Saint-Cloud
8. Saint-Maur-des-Fossés
9. Saint-Ouen
10. Saint-Lô
11. Saint-Dié-des-Vosges
12. Saint-Dizier
13. Saint-Avold
14. Saint-Mihiel
15. Saint-Jean-de-Luz
16. Saint-Jean-de-Maurienne
17. Saint-Girons
18. Saint-Gilles-Croix-de-Vie
19. Saint-Émilion (Saint-Emilion)
20. Saint-Paul-de-Vence
21. Saint-Chamond
22. Saint-Priest
23. Saint-Herblain
24. Saint-Martin-d'Hères
25. Saint-Laurent-du-Var
26. Saint-Louis
27. Saint-Gilles
28. Saint-Josse-ten-Noode
29. Sint-Gillis
30. Sint-Pieters-Leeuw
31. Sint-Genesius-Rode
32. Sint-Katelijne-Waver
33. Sint-Amands
34. Sint-Martens-Latem
35. Sint-Idesbald
36. Sint-Laureins
37. Sint-Oedenrode
38. Sint Anthonis
39. Sint Philipsland
40. Sint Pancras
41. Sint-Annaland
42. Sint Nicolaasga
43. Sint Willebrord
44. Sankt Veit an der Glan
45. Sankt Johann in Tirol
46. Sankt Johann im Pongau
47. Sankt Gilgen
48. Sankt Florian
49. Sankt Valentin
50. Sankt Leonhard
51. Sankt Georgen
52. Sankt Peter-Ording
53. Sankt Andreasberg
54. Sankt Blasien
55. Sankt Wendel
56. Sankt Georgen im Schwarzwald
57. Sankt Märgen
58. Sankt Michael im Lungau
59. Sankt Radegund
60. Sankt Kanzian
61. Sankt Margarethen
62. Sankt Lorenz
63. Sankt Oswald
64. Sankt Egidien
65. Sankt Katharinen
66. Sankt Peter am Hart
67. Sainte-Maxime
68. Sainte-Foy-lès-Lyon
69. Sainte-Geneviève-des-Bois
70. Saintes

### K0103_03 – Simplon ülkelerinde adında dağ veya tepe anlamına gelen bir sözcük geçen bir yerleşim yeri söyle.
Granice: Adında Mont-, Berg-, Bühl, Dağ- veya Tepe gibi bir dağ ya da tepe sözcüğü bulunan yerleşim yerleri sayılır; dağların ve zirvelerin kendi adları (ör. Mont Blanc) sayılmaz.
Osnovni popis: Montpellier; Montmorency; Montauban; Montélimar; Montluçon; Montbéliard; Bergen op Zoom; Bergisch Gladbach; Bergheim; Bühl; Tepebaşı; Heuvelland
Novi:
1. Bergedorf
2. Bergen
3. Bergen aan Zee
4. Bergneustadt
5. Bergkamen
6. Tepecik
7. Tepeköy
8. Dağbaşı
9. Bühlertal
10. Montmartre
11. Montreuil
12. Montigny-le-Bretonneux
13. Montigny-lès-Metz
14. Montgeron
15. Montceau-les-Mines
16. Mont-de-Marsan
17. Mont-Saint-Aignan
18. Montbrison
19. Montargis
20. Montivilliers
21. Montfermeil
22. Mont-Saint-Michel (Le Mont-Saint-Michel)
23. Mons
24. Berg en Dal
25. Bergeijk
26. Bergschenhoek
27. Montfoort

### K0104_01 – Bir yüksek dağ zirvesi söyle.
Granice: Tek bir adı olan dağ zirvesi, Avusturya, Almanya, Fransa veya Türkiye'de olmalı; dağ sıraları ve dağ grupları sayılmaz.
Osnovni popis: Mont Blanc; Zugspitze; Großglockner; Ağrı Dağı; Watzmann; Wildspitze; Großvenediger; Dachstein; Erciyes Dağı; Vignemale; Kaçkar Dağı; Barre des Écrins; Süphan Dağı
Novi:
1. Hochkönig
2. Hochalmspitze
3. Hochvogel
4. Hochkalter
5. Hochwanner
6. Alpspitze
7. Hochfrottspitze
8. Herzogstand
9. Schneibstein
10. Feldberg
11. Brocken
12. Fichtelberg
13. Belchen
14. Hohneck
15. Grand Ballon (Ballon de Guebwiller)
16. Mont Ventoux (Ventoux Dağı)
17. Puy de Dôme
18. Puy de Sancy
19. Pic du Midi de Bigorre
20. Mont Aiguille
21. Aiguille du Midi
22. Aiguille Verte
23. Grandes Jorasses
24. Dent du Géant
25. Meije (La Meije)
26. Pelvoux
27. Mont Pelvoux
28. Grande Casse
29. Pic du Canigou (Canigou)
30. Cinto
31. Monte d'Oro
32. Monte Rotondo
33. Pic de Néouvielle
34. Pic d'Anie
35. Hasan Dağı
36. Uludağ
37. Nemrut Dağı
38. Cilo Dağı (Resko Tepesi)
39. Küçük Ağrı (Küçük Ağrı Dağı)
40. Aladağlar (Demirkazık)
41. Demirkazık Tepesi
42. Munzur Dağı
43. Palandöken
44. Honaz Dağı
45. Ilgaz Dağı
46. Bolu Dağı
47. Köroğlu Dağı
48. Kazdağı (İda Dağı)
49. Tahtalı Dağı
50. Babadağ
51. Sultan Dağları

### K0104_02 – Bir tarihi bölge veya eyalet söyle.
Granice: Geleneksel, tarihten gelen ve adı olan bir bölge ya da eyalet olmalı; bütün bir ülke, şehir veya günümüzde yeni çizilmiş idari birim sayılmaz.
Osnovni popis: Bavyera; Alzas; Şampanya; Burgonya; Bretanya; Normandiya; Provence; Lorraine; Flandre; Tirol; Anadolu; Trakya; Frizya; Brabant; Karintiya; Stiriya; Frankonya; Svabya; Saksonya; Limburg; Ardenler; Westfalya
Novi:
1. Pfalz (Palatinat)
2. Auvergne
3. Languedoc
4. Gaskonya (Gascogne)
5. Akitanya (Aquitaine)
6. Savoie (Savoya)
7. Dauphiné (Dofine)
8. Franche-Comté (Franş-Konte)
9. Picardie (Pikardiya)
10. Artois
11. Anjou
12. Périgord
13. Limousin
14. Burgenland
15. Salzkammergut
16. Vorarlberg
17. Waldviertel
18. Weinviertel
19. Mühlviertel
20. Altbayern
21. Oberpfalz
22. Allgäu
23. Hunsrück
24. Eifel
25. Sauerland
26. Münsterland
27. Kurpfalz
28. Mecklenburg
29. Prusya
30. Brandenburg
31. Lausitz (Lusatya)
32. Anhalt
33. Ostfriesland (Doğu Frizya)
34. Holstein
35. Schleswig
36. Rheinland (Renanya)
37. Baden
38. Württemberg
39. Kapadokya
40. Çukurova
41. Pontus
42. Likya
43. Karya
44. Lidya
45. Frigya
46. Bitinya
47. Kilikya
48. Galatya
49. Mezopotamya
50. Ionia (İyonya)

### K0104_03 – Bir milli park söyle.
Granice: Resmî olarak korunan ve milli park olarak ilan edilmiş bir park olmalı; doğa koruma alanı, orman veya diğer koruma statüleri sayılmaz.
Osnovni popis: Hohe Tauern Milli Parkı; Berchtesgaden Milli Parkı; Bayerischer Wald Milli Parkı; Wattenmeer Milli Parkı; Mercantour Milli Parkı; Pireneler Milli Parkı; Vanoise Milli Parkı; Cévennes Milli Parkı; De Hoge Veluwe Milli Parkı; Donau-Auen Milli Parkı; Gesäuse Milli Parkı; Hoge Kempen Milli Parkı; Göreme Milli Parkı; Kaçkar Dağları Milli Parkı; Gelibolu Yarımadası Tarihi Milli Parkı
Novi:
1. Eifel Milli Parkı
2. Harz Milli Parkı
3. Müritz Milli Parkı
4. Jasmund Milli Parkı
5. Sächsische Schweiz Milli Parkı
6. Hainich Milli Parkı
7. Schleswig-Holsteinisches Wattenmeer Milli Parkı
8. Niedersächsisches Wattenmeer Milli Parkı
9. Neusiedler See-Seewinkel Milli Parkı
10. Kalkalpen Milli Parkı
11. Calanques Milli Parkı
12. Port-Cros Milli Parkı
13. Écrins Milli Parkı
14. Zuid-Kennemerland Milli Parkı
15. Schiermonnikoog Milli Parkı
16. Biesbosch Milli Parkı
17. Köprülü Kanyon Milli Parkı
18. Uludağ Milli Parkı
19. Kuşcenneti Milli Parkı
20. Munzur Vadisi Milli Parkı
21. Saklıkent Milli Parkı
22. Beydağları Sahil Milli Parkı
23. Soğuksu Milli Parkı
24. Ilgaz Dağı Milli Parkı
25. Küre Dağları Milli Parkı
26. Yedigöller Milli Parkı
27. Ağrı Dağı Milli Parkı
28. Nemrut Dağı Milli Parkı
29. Kazdağı Milli Parkı
30. Termessos Milli Parkı
31. Dilek Yarımadası-Büyük Menderes Deltası Milli Parkı
32. Sakarya Meydan Muharebesi Tarihi Milli Parkı
33. Malazgirt Meydan Muharebesi Tarihi Milli Parkı
34. Başkomutan Tarihi Milli Parkı

### K0105_01 – Bir kış sporları ve kayak merkezinin adını söyle.
Granice: AT, BE, DE, FR, NL veya TR'de kayak ve kar sporları için bilinen bir yer; sadece kayak pisti olan büyük şehirler ve bu bölgeye ait olmayan ülkeler sayılmaz.
Osnovni popis: Chamonix; Kitzbühel; Garmisch-Partenkirchen; Uludağ; St. Anton am Arlberg; Ischgl; Sölden; Zell am See; Courchevel; Val d'Isère; Alpe d'Huez; Saalbach-Hinterglemm; Megève; Tignes; Val Thorens; Méribel; Les Arcs; La Plagne; Serre Chevalier; Palandöken; Erciyes; Oberstdorf; Winterberg; Kartalkaya
Novi:
1. Les Deux Alpes (Les 2 Alpes)
2. Avoriaz
3. Morzine
4. Les Gets
5. La Clusaz
6. Le Grand-Bornand
7. Flaine
8. Les Menuires
9. La Rosière
10. Val Cenis
11. Les Saisies
12. Les Contamines-Montjoie
13. Châtel
14. Risoul
15. Vars
16. Les Orres
17. Auron
18. La Foux d'Allos
19. Font-Romeu
20. Cauterets
21. La Mongie
22. Barèges
23. Saint-Lary-Soulan
24. Gourette
25. Peyragudes
26. Le Mont-Dore
27. Super Besse
28. La Bresse
29. Gérardmer
30. Les Rousses
31. Lech am Arlberg
32. Lech
33. Zürs
34. Mayrhofen
35. Obergurgl
36. Hochgurgl
37. Kaprun
38. Schladming
39. Bad Gastein
40. Obertauern
41. Flachau
42. Wagrain
43. Ellmau
44. Söll
45. Westendorf
46. Fieberbrunn
47. Serfaus
48. Fiss
49. Lermoos
50. Seefeld in Tirol
51. Kühtai
52. Neustift im Stubaital
53. Stubaier Gletscher
54. Hintertux
55. Tux
56. Gerlos
57. Bad Kleinkirchheim
58. Nassfeld
59. Katschberg
60. Ramsau am Dachstein
61. Semmering
62. Bregenzerwald
63. Montafon
64. Schruns
65. Silvretta Montafon
66. Kleinwalsertal
67. Berchtesgaden
68. Reit im Winkl
69. Ruhpolding
70. Bayrischzell
71. Spitzingsee
72. Sudelfeld
73. Brauneck
74. Lenggries
75. Oberstaufen
76. Todtnau
77. Feldberg (Schwarzwald)
78. Schliersee
79. Willingen
80. Braunlage
81. Altenberg
82. Oberwiesenthal
83. Schmallenberg
84. Titisee-Neustadt
85. Davraz
86. Ilgaz
87. Ilgaz Dağı
88. Kartepe
89. Yıldız Dağı (Sivas Yıldız Dağı)
90. Kop Dağı
91. Sarıkamış
92. Zigana Dağı
93. Saklıkent
94. Ergan Dağı

### K0105_02 – Denize kıyısı olan, plajları ve yaz tatili için ziyaret edilen bir sahil kasabasının veya tatil yerinin adını söyle.
Granice: Denize kıyısı olan yerleşim, ada değil; göl kıyısı ve kaplıca kasabaları sayılmaz.
Osnovni popis: Nice; Cannes; Antalya; Saint-Tropez; Bodrum; Alanya; Marmaris; Biarritz; Kuşadası; Çeşme; Ostende; Zandvoort; Binz; Warnemünde; Deauville; Arcachon; Scheveningen; Side; Kemer; Ölüdeniz; Le Touquet; Timmendorfer Strand; Heiligendamm; Knokke-Heist; Hossegor; La Baule
Novi:
1. Bandol
2. Cassis
3. La Ciotat
4. Hyères
5. Le Lavandou
6. Sainte-Maxime
7. Fréjus
8. Saint-Raphaël
9. Antibes
10. Juan-les-Pins
11. Menton
12. Villefranche-sur-Mer
13. Palavas-les-Flots
14. La Grande-Motte
15. Le Grau-du-Roi
16. Cap d'Agde
17. Sète
18. Argelès-sur-Mer
19. Saint-Jean-de-Luz
20. Hendaye
21. Capbreton
22. Lacanau
23. Soulac-sur-Mer
24. Royan
25. La Rochelle
26. Les Sables-d'Olonne
27. Pornic
28. Le Pouliguen
29. Pornichet
30. Carnac
31. Quiberon
32. Dinard
33. Saint-Malo
34. Perros-Guirec
35. Roscoff
36. Cabourg
37. Trouville-sur-Mer
38. Berck
39. De Panne (La Panne)
40. Koksijde
41. Middelkerke
42. De Haan
43. Blankenberge
44. Wenduine
45. Cadzand
46. Domburg
47. Renesse
48. Zoutelande
49. Vlissingen
50. Bergen aan Zee
51. Noordwijk
52. Egmond aan Zee
53. Katwijk
54. Cuxhaven
55. Norddeich
56. St. Peter-Ording (Sankt Peter-Ording)
57. Grömitz
58. Travemünde
59. Scharbeutz
60. Boltenhagen
61. Kühlungsborn
62. Graal-Müritz
63. Ahrenshoop
64. Prerow
65. Zingst
66. Heringsdorf
67. Ahlbeck
68. Bansin
69. Zinnowitz
70. Sellin
71. Glücksburg
72. Eckernförde
73. Fethiye
74. Çalış
75. Dalyan
76. Göcek
77. Datça
78. Akyaka
79. Turgutreis
80. Yalıkavak
81. Gümüşlük
82. Didim
83. Altınkum
84. Ayvalık
85. Cunda
86. Dikili
87. Akçay
88. Edremit
89. Altınoluk
90. Ören
91. Burhaniye
92. Assos (Behramkale)
93. Tekirdağ
94. Şarköy
95. Kıyıköy
96. Belek
97. Lara
98. Kundu
99. Çıralı
100. Adrasan
101. Kızkalesi
102. Manavgat
103. Türkler
104. Konaklı
105. İçmeler
106. Bitez
107. Ortaca
108. Sarıgerme
109. Kalkan
110. Patara
111. Tekirova

### K0105_03 – Denize kıyısı olan küçük bir liman veya balıkçılık yapılan sahil kasabasının veya köyünün adını söyle.
Granice: Denize kıyısı olan küçük yerleşim, limanı veya balıkçı teknesi olan; büyük şehirler, adalar ve göl kıyısı yerleşimler sayılmaz.
Osnovni popis: Honfleur; Étretat; Collioure; Kaş; Şile; Foça; Sinop; Amasra; Oostduinkerke; Greetsiel; Büsum; Egmond aan Zee; Katwijk aan Zee; Nieuwpoort; Neuharlingersiel
Novi:
1. Camaret-sur-Mer
2. Concarneau
3. Douarnenez
4. Port-en-Bessin
5. Cancale
6. La Trinité-sur-Mer
7. Varengeville-sur-Mer
8. Port-Vendres
9. Cassis
10. Port-Grimaud
11. Saint-Jean-Cap-Ferrat
12. Volendam
13. Marken
14. Hindeloopen
15. Harlingen
16. Stavoren
17. Spakenburg
18. IJmuiden
19. Veere
20. Breskens
21. Ağva
22. Kıyıköy
23. Sığacık
24. Alaçatı
25. Mordoğan
26. Bozburun
27. Selimiye
28. Kaleköy
29. Kekova
30. Üçağız
31. Zeebrugge
32. Étaples
33. Granville
34. Barfleur
35. Husum
36. Kappeln
37. Arnis
38. Carolinensiel
39. Hooksiel
40. Akçakoca
41. Mudanya
42. Erdek
43. Urla İskele (Urla)
44. Seferihisar
45. Karaburun
46. Anadolu Kavağı
47. Rumeli Kavağı
48. Rumelifeneri
49. Le Tréport
50. Le Guilvinec
51. Saint-Vaast-la-Hougue
52. Paimpol
53. Dornumersiel
54. Bensersiel
55. Zierikzee
56. Urk
57. Elburg
58. Den Oever
59. Makkum

### K0106_01 – Ağır sanayisi (çelik, kömür, maden) ile bilinen bir şehrin adını söyle.
Granice: Yerleşim, kent ya da kentin bir bölümü; bugün ya da tarihte ağır sanayi veya madencilik ekonominin belirleyici parçası olmalı. Büyük başkentler (ör. Paris, Berlin, Viyana) ve yalnızca turizm veya hafif sanayiyle öne çıkan kentler sayılmaz.
Osnovni popis: Essen; Duisburg; Dortmund; Gelsenkirchen; Bochum; Salzgitter; Linz; Leoben; Charleroi; Liège; Genk; Saint-Étienne; Le Creusot; Dunkerque; Valenciennes; Lens; Heerlen; Zonguldak; Karabük; İskenderun; Ereğli
Novi:
1. Bottrop
2. Oberhausen
3. Mülheim an der Ruhr
4. Herne
5. Recklinghausen
6. Lünen
7. Witten
8. Hagen
9. Siegen
10. Völklingen
11. Neunkirchen (Saar)
12. Saarbrücken
13. Dillingen
14. Peine
15. Wolfsburg
16. Eisenhüttenstadt
17. Zwickau
18. Chemnitz
19. Freiberg
20. Bitterfeld
21. Leuna
22. Halle (Saale)
23. Ludwigshafen
24. Leverkusen
25. Marl
26. Gladbeck
27. Ibbenbüren
28. Eschweiler
29. Donawitz
30. Eisenerz
31. Kapfenberg
32. Voitsberg
33. Köflach
34. Ranshofen
35. Bleiberg
36. Thionville
37. Longwy
38. Villerupt
39. Hayange
40. Florange
41. Uckange
42. Forbach
43. Creutzwald
44. Saint-Avold
45. Freyming-Merlebach
46. Béthune
47. Bruay-la-Buissière
48. Liévin
49. Hénin-Beaumont
50. Douai
51. Denain
52. Roubaix
53. Tourcoing
54. Maubeuge
55. Montceau-les-Mines
56. Decazeville
57. Carmaux
58. Alès
59. La Grand-Combe
60. Saint-Chamond
61. Firminy
62. Rive-de-Gier
63. Fos-sur-Mer
64. Gardanne
65. Hagondange
66. Rombas
67. Mons
68. Borinage
69. La Louvière
70. Seraing
71. Herstal
72. Ougrée
73. Châtelet
74. Beringen
75. Eisden
76. Maasmechelen
77. Kerkrade
78. Brunssum
79. Geleen
80. Hoensbroek
81. IJmuiden
82. Velsen
83. Delfzijl
84. Kozlu
85. Kilimli
86. Çatalağzı
87. Soma
88. Tunçbilek
89. Tavşanlı
90. Çayırhan
91. Elbistan
92. Afşin
93. Yatağan
94. Kangal
95. Divriği
96. Hekimhan
97. Ergani
98. Murgul
99. Küre
100. Çayeli
101. Kırıkkale
102. Seydişehir
103. Batman
104. Dilovası
105. Aliağa

### K0201_01 – Bölgedeki en az bir ülkeyle kara sınırı olan, ama kendisi bölgeye dahil olmayan bir ülke söyle.
Granice: Sadece bölge dışındaki ülkeler; AT, BE, DE, FR, NL ve TR sayılmaz. Komşuluk kara sınırı üzerinden olmalı.
Osnovni popis: İsviçre; İtalya; Yunanistan; İran; Irak; Suriye; İspanya; Çekya; Macaristan; Lüksemburg; Polonya; Bulgaristan; Gürcistan; Slovenya; Slovakya; Danimarka; Ermenistan; Monako; Liechtenstein; Andorra
Novi:
1. Azerbaycan (Nahçıvan)
2. Brezilya (Fransız Guyanası sınırı)
3. Surinam

### K0201_03 – Bölge ülkelerinden birinin birinci düzey idari birimini (eyalet, bölge, il) söyle.
Granice: Sadece birinci düzey birimler. İlçe, Landkreis, belediye ve ikinci düzey birimler (ör. Belçika illeri) sayılmaz.
Osnovni popis: İstanbul; Ankara; İzmir; Bavyera; Kuzey Ren-Vestfalya; Viyana; Baden-Württemberg; Antalya; Brüksel-Başkent Bölgesi; Valonya; Flaman Bölgesi; Güney Holanda; Kuzey Holanda; Bursa; Konya; Gaziantep; Van; Yukarı Avusturya; Tirol; Steiermark; Hessen; Niedersachsen; Sachsen; Brandenburg; Hamburg; Berlin; Bremen; Schleswig-Holstein; Thüringen; Saarland; Rheinland-Pfalz; Sachsen-Anhalt; Mecklenburg-Vorpommern; Kärnten; Salzburg; Niederösterreich; Vorarlberg; Burgenland; Grand Est; Hauts-de-France; Normandiya; Bretanya; Provence-Alpes-Côte d'Azur; Oksitanya; Auvergne-Rhône-Alpes; Yeni Akitanya; Loire Ülkesi; Bourgogne-Franche-Comté; Centre-Val de Loire; Frizya; Gelderland; Utrecht; Limburg (Hollanda); Zeeland; Groningen; Drenthe; Overijssel; Flevoland; Kuzey Brabant; Korsika
Novi:
1. Île-de-France (İle-de-Fransa)
2. Réunion
3. Guadeloupe (Guadelup)
4. Martinik (Martinique)
5. Fransız Guyanası (Guyane)
6. Mayotte
7. Adana
8. Adıyaman
9. Afyonkarahisar (Afyon)
10. Ağrı
11. Aksaray
12. Amasya
13. Ardahan
14. Artvin
15. Aydın
16. Balıkesir
17. Bartın
18. Batman
19. Bayburt
20. Bilecik
21. Bingöl
22. Bitlis
23. Bolu
24. Burdur
25. Çanakkale
26. Çankırı
27. Çorum
28. Denizli
29. Diyarbakır
30. Düzce
31. Edirne
32. Elazığ
33. Erzincan
34. Erzurum
35. Eskişehir
36. Giresun
37. Gümüşhane
38. Hakkari
39. Hatay
40. Iğdır
41. Isparta
42. Kahramanmaraş
43. Karabük
44. Karaman
45. Kars
46. Kastamonu
47. Kayseri
48. Kilis
49. Kırıkkale
50. Kırklareli
51. Kırşehir
52. Kocaeli
53. Kütahya
54. Malatya
55. Manisa
56. Mardin
57. Mersin
58. Muğla
59. Muş
60. Nevşehir
61. Niğde
62. Ordu
63. Osmaniye
64. Rize
65. Sakarya
66. Samsun
67. Siirt
68. Sinop
69. Sivas
70. Şanlıurfa
71. Şırnak
72. Tekirdağ
73. Tokat
74. Trabzon
75. Tunceli
76. Uşak
77. Yalova
78. Yozgat
79. Zonguldak

### K0202_01 – Bir dağ geçidinin adını söyle.
Granice: Sadece dağ geçitlerinin adları; dağ, zirve, tünel veya yol adları sayılmaz.
Osnovni popis: Brenner; Gotthard; Simplon; Arlberg; Furka; Semmering; Galibier; Tourmalet; Grimsel; San Bernardino; Splügen; Timmelsjoch; Zigana; Kop
Novi:
1. Reschenpass
2. Jaufenpass
3. Katschberg
4. Fernpass
5. Hochtor
6. Radstädter Tauern
7. Plöckenpass
8. Loiblpass
9. Pyhrn
10. Gerlospass
11. Col de l'Iseran (Iseran)
12. Col du Lautaret (Lautaret)
13. Col d'Izoard (Izoard)
14. Col de la Bonette (Bonette)
15. Col du Mont Cenis (Mont Cenis)
16. Col de la Madeleine
17. Col de la Croix de Fer
18. Col du Glandon
19. Col d'Aubisque (Aubisque)
20. Col d'Aspin
21. Col de Peyresourde
22. Col du Portet
23. Col du Petit-Saint-Bernard (Küçük Aziz Bernard)
24. Col de la Schlucht (Schlucht)
25. Col de la Faucille
26. Col des Aravis
27. Col de la Colombière
28. Col de Vars
29. Col d'Allos
30. Col de Turini
31. Col de Puymorens
32. Col du Somport (Somport)
33. Col du Télégraphe
34. Bolu Geçidi
35. Ilgaz Geçidi
36. Gülek Boğazı (Kilikya Kapıları)
37. Sertavul Geçidi
38. Belen Geçidi

### K0203_01 – Avrupa dışındaki bağımsız bir ülkenin başkenti söyle.
Granice: Yalnızca Avrupa dışındaki bağımsız ülkelerin başkentleri; eyalet merkezleri ve büyük şehirler (ör. New York, Istanbul) sayılmaz. Avrupa ülkelerinin başkentleri ve Türkiye'nin başkenti (Ankara) sayılmaz.
Osnovni popis: Washington; Tokyo; Pekin; Kahire; Yeni Delhi; Ottawa; Seul; Bangkok; Buenos Aires; Meksiko; Singapur; Cakarta; Tahran; Bağdat; Riyad; Hanoi; Manila; Lima; Santiago; Bogota; Havana; Rabat; Tunus; Cezayir; Nairobi; Kabil; Doha; Abu Dabi; Brasilia; Ulan Batur; Dodoma
Novi:
1. Pretoria
2. Cape Town (Kapstat)
3. Adis Ababa (Addis Ababa)
4. Abuja
5. Akra (Accra)
6. Dakar
7. Trablus (Trablusgarp)
8. Hartum
9. Kinşasa (Kinshasa)
10. Luanda
11. Maputo
12. Harare
13. Lusaka
14. Windhoek
15. Kampala
16. Kigali
17. Mogadişu
18. Cibuti
19. Asmara
20. Bamako
21. Niamey
22. Nuakşot (Nouakchott)
23. Vagadugu (Ouagadougou)
24. Konakri (Conakry)
25. Libreville
26. Brazzaville
27. Antananarivo
28. Port Louis
29. Kuala Lumpur
30. Phnom Penh
31. Vientiane
32. Naypyidaw
33. Dakka (Dhaka)
34. Katmandu (Kathmandu)
35. İslamabad
36. Kolombo
37. Taşkent
38. Astana
39. Bişkek
40. Duşanbe
41. Aşkabat
42. Bakü
43. Erivan
44. Tiflis
45. Beyrut
46. Şam (Dımaşk)
47. Amman
48. Kuveyt
49. Manama
50. Maskat
51. Sana
52. Pyongyang
53. Port Moresby
54. Canberra
55. Wellington
56. Suva
57. Caracas
58. Quito
59. La Paz
60. Asunción
61. Montevideo
62. Georgetown
63. Paramaribo
64. Panama
65. San José
66. Managua
67. Tegucigalpa
68. San Salvador
69. Guatemala
70. Kingston
71. Santo Domingo
72. Port-au-Prince
73. Nassau

### K0301_01 – Bir trafik işareti veya yol çizgisi (anlamıyla ya da yaygın adıyla) söyle.
Granice: Sürücülerin yollarda gördüğü her trafik levhası veya yol çizgisi sayılır; sürücüye yönelik ışıklı sinyaller ve araç üzerindeki işaretler sayılmaz.
Osnovni popis: Dur levhası; Hız sınırı levhası; Yaya geçidi; Yol ver levhası; Tek yön levhası; Girilmez levhası; Kesik beyaz çizgi; Park yasağı levhası; Sürekli çizgi; Otoyol levhası; Dönel kavşak levhası; Dur çizgisi; Yol çalışması levhası; Bisiklet yolu levhası; Öncelikli yol levhası
Novi:
1. Sola dönüş yasağı levhası (Sola dönülmez)
2. Sağa dönüş yasağı levhası (Sağa dönülmez)
3. U dönüşü yasağı levhası (U dönüşü yapılmaz)
4. Sollama yasağı levhası (Geçme yasağı)
5. Duraklama yasağı levhası (Durmak yasaktır)
6. Tehlikeli viraj levhası (Viraj levhası)
7. Kaygan yol levhası
8. Yaya geçidi levhası
9. Okul geçidi levhası (Okul levhası)
10. Hayvan geçebilir levhası
11. Düz gidilebilir levhası (Mecburi yön levhası)
12. Mecburi sağ levhası
13. Mecburi sol levhası
14. Hız sınırlaması sonu levhası
15. Sollama yasağı sonu levhası
16. Taşıt trafiğine kapalı yol levhası (Taşıt giremez)
17. Yük taşıtı giremez levhası
18. Motosiklet giremez levhası
19. Bisiklet giremez levhası
20. Yaya yolu levhası
21. Yaya giremez levhası
22. Bisiklet ve yaya yolu levhası
23. Otobüs durağı levhası
24. Taksi durağı levhası
25. Otopark levhası (Park yeri levhası)
26. Engelli park yeri levhası
27. Çift yönlü trafik levhası
28. Sıkışan yol levhası (Yol daralması levhası)
29. Yaklaşan trafik levhası
30. Tünel levhası
31. Dar köprü levhası
32. Kasis levhası
33. Bölünmüş yol levhası
34. Bölünmüş yol sonu levhası
35. Trafik ışığı levhası
36. Kırmızı çizgi
37. Çift sürekli çizgi (Çift sarı çizgi)
38. Zebra geçidi (Yaya geçidi çizgileri)
39. Kenar çizgisi
40. Park yeri çizgisi
41. Otobüs şeridi
42. Ok işareti (Yön oku)
43. Kesikli sarı çizgi
44. Yan yol levhası
45. Gişe levhası (Gişeler levhası)
46. Benzin istasyonu levhası
47. Hastane levhası
48. İlkyardım levhası
49. Dinlenme tesisi levhası
50. Tren yolu geçidi levhası (Hemzemin geçit levhası)
51. Kontrolsüz hemzemin geçit levhası
52. Andreas haçı (Andreaskreuz)
53. Kontrollü hemzemin geçit levhası
54. Yön levhası
55. Mesafe levhası
56. Zincir takma zorunluluğu levhası (Kar zinciri levhası)
57. Zorunlu lastik levhası

### K0303_01 – Bir otomobil parçasını (araç içinde veya dışında) söyle.
Granice: Her araç parçası ve donanımı sayılır, iç ya da dış. Yakıt, yağ ve araca sonradan takılmayan eşyalar sayılmaz.
Osnovni popis: direksiyon; far; lastik; fren; silecek; ayna; kapı; cam; ön cam; arka cam; tampon; kaput; bagaj kapağı; egzoz; amortisör; jant; motor; şanzıman; debriyaj; koltuk; emniyet kemeri; gösterge paneli; klima; radyatör; akü; yakıt deposu; korna; sinyal lambası; stop lambası; kapı kolu; gaz pedalı; fren pedalı; vites kolu; fren diski; hava filtresi; güneşlik; torpido gözü; kül tablası; sigara çakmağı
Novi:
1. çamurluk
2. tavan
3. tavan bagajı
4. spoiler
5. sis lambası
6. geri vites lambası
7. plaka
8. plaka lambası
9. anten
10. stepne (yedek lastik)
11. kriko
12. bijon
13. bijon anahtarı
14. jant kapağı
15. kaporta
16. şasi
17. silecek kolu
18. silecek lastiği
19. cam suyu deposu
20. kalorifer
21. elektrikli cam
22. merkezi kilit
23. kontak anahtarı
24. kontak
25. araç anahtarı
26. el freni
27. vites topuzu
28. hız göstergesi
29. devir saati
30. yakıt göstergesi
31. kilometre sayacı
32. radyo
33. hoparlör
34. teyp
35. navigasyon
36. hava yastığı
37. baş desteği
38. kol dayama
39. bardaklık
40. ayak paspası
41. paspas
42. katalitik konvertör
43. turbo
44. enjektör
45. bujiler (buji)
46. silindir
47. piston
48. krank mili
49. eksantrik mili
50. yağ filtresi
51. yağ karteri
52. yakıt filtresi
53. yakıt pompası
54. polen filtresi
55. fan kayışı
56. triger kayışı
57. alternatör
58. marş motoru
59. diferansiyel
60. aks
61. rot
62. rotil
63. salıncak
64. helezon yay
65. stabilizer
66. balata
67. abs
68. park sensörü
69. geri görüş kamerası
70. sunroof
71. cam tavan
72. roof rail
73. çeki demiri
74. bagaj rafı
75. tavan barı
76. çamur tutucu
77. koltuk kılıfı

### K0303_02 – Sürücünün ceza alabileceği ya da durdurulabileceği bir trafik ihlali veya sürüş hatası söyle.
Granice: Yalnızca sürücünün yaptığı ve cezaya ya da durdurulmaya yol açabilen ihlaller sayılır. Kaza sonucu oluşan zararlar ve araç arızaları sayılmaz.
Osnovni popis: hız sınırını aşmak; kırmızı ışıkta geçmek; emniyet kemeri takmamamak; sürüş sırasında telefon kullanmak; alkollü araç kullanmak; ehliyetsiz araç kullanmak; yasak yerde park etmek; sinyal vermeden dönmek; şerit ihlali; ters yönde sürmek; önündeki araca çok yakın sürmek; yaya geçidinde yayaya yol vermemek; geçiş üstünlüğü kuralını ihlal etmek; muayenesi geçmiş araçla sürmek; trafik sigortası olmadan araç kullanmak; motosiklette kask takmamak; çocuğu uygun koltukta taşımamak; kaldırım üzerinde park etmek; araç camına koyu film yapıştırmak
Novi:
1. dur levhasına uymamak
2. yol vermemek
3. makas atmak
4. makas atarak sürmek
5. hatalı sollama
6. yasak yerde sollama
7. çift sarı çizgiyi geçmek
8. yasak dönüş yapmak
9. yasak U dönüşü yapmak
10. yasak sola dönüş yapmak
11. kaza yaptıktan sonra kaçmak
12. şerit değiştirirken sinyal vermemek
13. farsız sürmek
14. geceleri farsız araç kullanmak
15. çifte park yapmak
16. yaya yolunda park etmek
17. engelli park yerine park etmek
18. otobüs durağında park etmek
19. yangın musluğu önünde park etmek
20. hemzemin geçitte durmak
21. yaya geçidinde durmak
22. yaya geçidinde sollama yapmak
23. yaya yoluna girmek
24. bisiklet yolunda sürmek
25. otoyolda geri geri gitmek
26. otoyolda ters yöne girmek
27. emniyet şeridini kullanmak
28. sürücü belgesini yanında bulundurmamak
29. ruhsat taşımamak
30. fazla yük taşımak
31. alkol testini reddetmek
32. uyuşturucu etkisinde araç kullanmak
33. sürüş süresine uymamak
34. takograf ihlali
35. radar dedektörü kullanmak
36. plakayı gizlemek
37. plakasız araç kullanmak
38. egzozu modifiye etmek
39. kış lastiği olmadan sürmek
40. sarı ışıkta geçmek
41. trafik polisinin işaretine uymamak
42. polisten kaçmak
43. yaşı küçük araç kullanmak
44. egzoz emisyon testi yaptırmamak

### K0304_01 – Simplon bölgesine ya da bölge içinde uçuş yapan bir havayolu şirketini söyle.
Granice: Şirket, AT, BE, DE, FR, NL veya TR'ye ya da bu ülkeler arasında düzenli uçuş yapmalı; havalimanı, ittifak veya kod paylaşımı adı sayılmaz.
Osnovni popis: Türk Hava Yolları; Pegasus; Lufthansa; Air France; KLM; Austrian Airlines; Brussels Airlines; Eurowings; Condor; easyJet; Ryanair; Qatar Airways; Emirates; Transavia; TUIfly; Wizz Air; AJet; SunExpress; Corendon Airlines
Novi:
1. Discover Airlines (Eurowings Discover)
2. Swiss (SWISS)
3. Air Corsica
4. Corsair
5. Volotea
6. Vueling
7. Iberia
8. British Airways
9. Aer Lingus
10. Norwegian
11. SAS (Scandinavian Airlines)
12. Finnair
13. LOT (LOT Polish Airlines)
14. ITA Airways
15. Aegean Airlines
16. Onur Air
17. Corendon Dutch Airlines
18. Freebird Airlines
19. Smartwings
20. Etihad Airways (Etihad)
21. Saudia
22. Gulf Air
23. Kuwait Airways
24. Royal Jordanian
25. Middle East Airlines
26. Azerbaijan Airlines (AZAL)
27. Air Algérie
28. Tunisair
29. Royal Air Maroc
30. EgyptAir
31. Ethiopian Airlines
32. Air India
33. Delta Air Lines
34. United Airlines
35. American Airlines
36. Air Canada
37. Singapore Airlines
38. Cathay Pacific
39. Korean Air
40. Air Astana
41. Uzbekistan Airways
42. Iran Air
43. Mahan Air
44. Air Baltic (airBaltic)
45. Aeroflot
46. Air Berlin
47. Germanwings
48. Atlasglobal
49. Anadolujet
50. Air France Hop (HOP!)
51. Sundair
52. Marabu

### K0306_01 – Bir geminin bir parçasını söyle.
Granice: Geminin içinde ya da dışında olan her parça sayılır (gövde, güverte, direk, dümen, baca vb.). Gemi türleri (feribot, yat), limanlar, köprüler ve bunların parçaları olmayan şeyler sayılmaz.
Osnovni popis: Pruva; Kıç; Güverte; Gövde; Dümen; Direk; Omurga; Çapa; Pervane; Baca; Yelken; Sancak; İskele; Borda; Kamara; Ambar; Makine dairesi; Vinç; Çapa zinciri; Bilge; Lumbuz
Novi:
1. Köprüüstü (Kaptan köprüsü)
2. Küpeşte
3. Bocurgat
4. Palamar babası (Babalar)
5. Usturmaça
6. Halat
7. Palamar
8. Seren
9. Ana direk
10. Çarmık
11. Gabya
12. Kıç aynalığı
13. Dümen dairesi
14. Can simidi
15. Can filikası (Cankurtaran botu)
16. Bayrak direği
17. Pusula
18. Pervane mili (Şaft)
19. Su hattı
20. Alt güverte
21. Üst güverte
22. Yük ambarı

### K0402_02 – Simplon ülkelerinde turistlerin ziyaret ettiği doğal bir kanyon, boğaz veya mağara söyle.
Granice: Sadece doğal olarak oluşmuş, adı olan kanyonlar, boğazlar ve mağaralar sayılır; tüneller, madenler, taş ocakları ve yapay yapılar sayılmaz.
Osnovni popis: Verdon Kanyonu; Köprülü Kanyon; Saklıkent Kanyonu; Han Mağaraları; Padirac Uçurumu; Eisriesenwelt; Höllentalklamm; Partnachklamm; Breitachklamm; Liechtensteinklamm; Ardèche Kanyonu; Tarn Kanyonu; Dim Mağarası; Remouchamps Mağarası; Hotton Mağarası; Hermannshöhle; Dachstein-Mamut Mağarası; Ihlara Vadisi; Damlataş Mağarası; Altınbeşik Mağarası; Armand Mağarası
Novi:
1. Gorges de la Jonte
2. Gorges de Galamus
3. Gorges du Fier
4. Gorges de Kakuetta
5. Gorges de la Bourne
6. Gorges du Gardon (Gardon Boğazı)
7. Gorges du Doubs
8. Grotte de Lascaux
9. Grotte Chauvet
10. Grotte de Font-de-Gaume
11. Grotte des Demoiselles
12. Grotte de Clamouse
13. Gouffre de Proumeyssac
14. Grotte de Niaux
15. Grotte du Mas d'Azil
16. Grotte de Rochefort
17. Grottes de Comblain
18. Grotte de Dinant (La Merveilleuse)
19. Valkenburg Mağaraları
20. Fluweelengrot (Valkenburg Fluweelengrot)
21. Sint-Pietersberg Mağaraları (Sint Pietersberg)
22. Dachstein Buz Mağarası (Dachstein-Rieseneishöhle)
23. Lurgrotte
24. Lamprechtsofen
25. Obir Damlataş Mağarası (Obir)
26. Entrische Kirche
27. Griffener Tropfsteinhöhle
28. Dechenhöhle
29. Atta-Höhle
30. Heinrichshöhle
31. Barbarossahöhle
32. Rübeländer Tropfsteinhöhlen (Baumannshöhle)
33. Bärenhöhle
34. Charlottenhöhle
35. Nebelhöhle
36. Schellenberger Eishöhle
37. Wimbachklamm
38. Almbachklamm
39. Ammerschlucht
40. Teufelsschlucht
41. Wutachschlucht
42. Ravennaschlucht
43. Bodetal
44. Selketal
45. Gesäuse
46. Gollinger Wasserfall
47. Seisenbergklamm
48. Vorderkaserklamm
49. Kitzlochklamm
50. Gasteiner Klamm
51. Lammerklamm
52. Strubklamm
53. Ötscher Tropfsteinhöhle (Ötscher)
54. Kaklık Mağarası
55. Karaca Mağarası
56. Gökgöl Mağarası
57. Ballıca Mağarası
58. Dupnisa Mağarası
59. Gilindire Mağarası
60. Cennet Mağarası (Cehennem Mağarası)
61. İnsuyu Mağarası
62. Zindan Mağarası
63. Bulak Mağarası
64. Oylat Mağarası
65. Tınaztepe Mağarası
66. Valla Kanyonu
67. Yazılı Kanyon
68. Göynük Kanyonu
69. Sapadere Kanyonu
70. Tazı Kanyonu
71. Çatak Kanyonu

### K0403_01 – Ege, Akdeniz, Atlantik, Kuzey Denizi, Baltık Denizi veya büyük bir gölde, tatil yeri olarak bilinen bir ada söyle.
Granice: Yalnızca AT, BE, DE, FR, NL veya TR'deki adalar sayılır. Tatil yeri olarak bilinmeyen adalar, yarımadalar ve küçük göl adaları sayılmaz.
Osnovni popis: Sylt; Rügen; Korsika; Usedom; Texel; Helgoland; Föhr; Norderney; Borkum; İle de Ré; Oléron; Bozcaada; Büyükada; Gökçeada; Juist; Terschelling; Ameland; Vlieland; Porquerolles
Novi:
1. Pellworm
2. Amrum
3. Langeoog
4. Spiekeroog
5. Baltrum
6. Wangerooge
7. Fehmarn
8. Hiddensee
9. Poel
10. Schiermonnikoog
11. Schouwen-Duiveland
12. Goeree-Overflakkee
13. Île de Noirmoutier (Noirmoutier)
14. Île d'Yeu (Yeu Adası)
15. Belle-Île (Belle-Île-en-Mer)
16. Île de Bréhat (Bréhat)
17. Île d'Ouessant (Ouessant)
18. Groix
19. Port-Cros
20. Île du Levant
21. Îles de Lérins (Sainte-Marguerite)
22. Île Sainte-Marguerite
23. Île Saint-Honorat
24. Îles d'Hyères
25. Lindau
26. Mainau
27. Reichenau
28. Herreninsel
29. Fraueninsel
30. Marmara Adası
31. Avşa
32. Ekinlik
33. Paşalimanı
34. Burgazada
35. Heybeliada
36. Kınalıada
37. Yassıada
38. Cunda (Alibey Adası)
39. Kızılada (Kızıl Ada)
40. Akdamar (Akdamar Adası)
41. Kekova
42. Gemiler Adası (Aziz Nikola Adası)
43. Cleopatra Adası (Sedir Adası)
44. Orak Adası (Orak)

### K0403_02 – Adını bildiğin bir yarımada veya burun söyle.
Granice: Adı olan yarımadalar, burunlar ve kıyı çıkıntıları sayılır; yalnızca AT, BE, DE, FR, NL veya TR'deki yerler geçerlidir. Adalar sayılmaz.
Osnovni popis: Bretanya Yarımadası; Gelibolu Yarımadası; Bodrum Yarımadası; Datça Yarımadası; Cotentin Yarımadası; Quiberon Yarımadası; Gris-Nez Burnu; Cap Ferret; Pointe du Raz; Giens Yarımadası; Karaburun Yarımadası; Kapıdağ Yarımadası; Sinop Burnu; Anamur Burnu; Crozon Yarımadası; Blanc-Nez Burnu; La Hague Burnu; Cap Fréhel; Eiderstedt Yarımadası; Darß Yarımadası; Zingst Yarımadası; Mönchgut Yarımadası
Novi:
1. Cap d'Antibes (Antibes Burnu)
2. Cap Ferrat (Saint-Jean-Cap-Ferrat)
3. Cap Corse (Korsika Burnu)
4. Cap Canaille
5. Pointe Saint-Mathieu
6. Pointe de Penmarch (Penmarc'h Burnu)
7. Pointe du Hoc (Hoc Burnu)
8. Pointe de Barfleur (Barfleur Burnu)
9. Pointe de Grave
10. Pointe de la Coubre
11. Presqu'île de Rhuys (Rhuys Yarımadası)
12. Presqu'île de Guérande (Guérande Yarımadası)
13. Presqu'île de Saint-Tropez (Saint-Tropez Yarımadası)
14. Kap Arkona (Arkona Burnu)
15. Bozburun Yarımadası
16. Kızılburun
17. Gelidonya Burnu (Gelidonya Feneri)
18. Baba Burnu (Lekton)
19. İnce Burun (İnceburun)
20. Çeşme Yarımadası (Çeşme)
21. Tekir Burnu (Knidos)
22. Helles Burnu (Seddülbahir)
23. Kerempe Burnu (Cape Kerempe)
24. Fischland (Fischland-Darß-Zingst)
25. Wagrien
26. Schwansen
27. Angeln
28. Höri
29. Bodanrück
30. Mettnau

### K0404_01 – Adı olan bir vadi veya nehir vadisi söyle.
Granice: Sadece adı olan vadiler ve nehir vadileri sayılır; bütün bölgeler ve dağ sıraları sayılmaz.
Osnovni popis: Ren Vadisi; Tuna Vadisi; Mosel Vadisi; Loire Vadisi; Rhône Vadisi; Meuse Vadisi; Ruhr Vadisi; Seine Vadisi; Ötztal; Zillertal; Inn Vadisi; Lahn Vadisi; Ahr Vadisi; Wachau; Ihlara Vadisi
Novi:
1. Stubaital (Stubai Vadisi)
2. Paznauntal (Paznaun)
3. Montafon (Montafon Vadisi)
4. Gasteinertal (Gastein Vadisi)
5. Pitztal (Pitz Vadisi)
6. Kaunertal (Kauner Vadisi)
7. Lechtal (Lech Vadisi)
8. Gailtal (Gail Vadisi)
9. Lavanttal
10. Mürztal
11. Murtal (Mur Vadisi)
12. Ennstal (Enns Vadisi)
13. Salzachtal (Salzach Vadisi)
14. Kleinwalsertal
15. Wipptal
16. Achental
17. Isartal (Isar Vadisi)
18. Loisachtal
19. Altmühltal (Altmühl Vadisi)
20. Neckartal (Neckar Vadisi)
21. Elztal
22. Kinzigtal (Kinzig Vadisi)
23. Murgtal (Murg Vadisi)
24. Höllental (Höllental Vadisi)
25. Dreisamtal
26. Oberes Mittelrheintal (Yukarı Orta Ren Vadisi)
27. Nahetal (Nahe Vadisi)
28. Wispertal
29. Neanderthal (Neandertal)
30. Siegtal
31. Edertal
32. Werratal (Werra Vadisi)
33. Fuldatal
34. Saaletal (Saale Vadisi)
35. Unstruttal
36. Elbtal (Elbe Vadisi)
37. Muldental
38. Dordogne Vadisi (Vallée de la Dordogne)
39. Vézère Vadisi (Vallée de la Vézère)
40. Lot Vadisi (Vallée du Lot)
41. Tarn Vadisi (Vallée du Tarn)
42. Garonne Vadisi
43. Vallée de Chamonix (Chamonix Vadisi)
44. Vallée de la Maurienne (Maurienne Vadisi)
45. Tarentaise
46. Vallée des Merveilles (Harikalar Vadisi)
47. Vallée de la Semois (Semois Vadisi)
48. Vallée de la Marne (Marne Vadisi)
49. Vallée de la Chevreuse (Chevreuse Vadisi)
50. Vallée de la Somme (Somme Vadisi)
51. Vallée d'Auge (Auge Vadisi)
52. Vallée de la Durance (Durance Vadisi)
53. Vallée Blanche (Beyaz Vadi)
54. Vallée de Munster (Münster Vadisi)

### K0404_02 – Adı olan büyük bir orman, ormanlık alan veya orman bölgesi söyle.
Granice: Sadece adı olan büyük ormanlar, ormanlık alanlar ve orman bölgeleri sayılır; tek ağaçlar ve parklar sayılmaz.
Osnovni popis: Schwarzwald; Ardennen; Bayerischer Wald; Wienerwald; Fontainebleau Ormanı; Pfälzerwald; Teutoburger Wald; Thüringer Wald; Spessart; Schönbuch; Reichswald; Soignes Ormanı; Belgrad Ormanı; Tronçais Ormanı; Kottenforst
Novi:
1. Odenwald
2. Westerwald
3. Taunus
4. Rhön
5. Vogelsberg
6. Harz
7. Lüneburger Heide
8. Sachsenwald
9. Frankenwald
10. Fichtelgebirge
11. Steigerwald
12. Hunsrück
13. Hambacher Forst
14. Hürtgenwald
15. Siebengebirge
16. Eifel
17. Kaiserstuhl
18. Böhmerwald (Bohemian Forest)
19. Oberpfälzer Wald
20. Ebersberger Forst
21. Grunewald
22. Hausruck
23. Kobernaußerwald
24. Forêt d'Orléans (Orléans Ormanı)
25. Forêt de Compiègne (Compiègne Ormanı)
26. Forêt de Chantilly
27. Forêt de Rambouillet (Rambouillet Ormanı)
28. Forêt de Saint-Germain-en-Laye
29. Forêt de Retz (Retz Ormanı)
30. Forêt de Chaux (Chaux Ormanı)
31. Forêt de Lyons (Lyons Ormanı)
32. Forêt de Brotonne (Brotonne Ormanı)
33. Forêt de Paimpont (Brocéliande)
34. Forêt de Huelgoat
35. Forêt de Fougères
36. Forêt de Chambord (Chambord Ormanı)
37. Forêt de la Coubre (Coubre Ormanı)
38. Forêt de la Sainte-Baume (Sainte-Baume Ormanı)
39. Forêt de la Joux (La Joux Ormanı)
40. Forêt de Haguenau (Haguenau Ormanı)
41. Vosges
42. Hoge Veluwe
43. Veluwe
44. Amsterdamse Bos (Amsterdam Ormanı)
45. Hallerbos (Hallerbos Ormanı)
46. Meerdaalwoud
47. Bois de la Cambre (Ter Kamerenbos)
48. Houthulst Ormanı (Houthulstbos)
49. Kalmthoutse Heide (Kalmthout Fundalığı)
50. Kempen
51. Hertogenwald (Forêt de la Vecquée)
52. Forêt de Saint-Hubert
53. Hautes Fagnes (Hohes Venn)
54. Reinhardswald (Reinhard Ormanı)
55. Yenice Ormanı (Yenice Ormanları)
56. Aydos Ormanı
57. Polonezköy Ormanı (Polonezköy)
58. Atatürk Ormanı
59. Atatürk Orman Çiftliği
60. Istranca Ormanları (Istranca)
61. Karadeniz Ormanları
62. Toros Ormanları
63. Uludağ Ormanı
64. Abant Ormanı (Abant Tabiat Parkı)

### K0406_01 – Nehir üzerinden geçen ünlü bir köprünün adını söyle.
Granice: Yalnızca bir nehrin üzerinden geçen, adı olan köprüler sayılır. Deniz boğazı, körfez veya yol üzerindeki köprüler sayılmaz.
Osnovni popis: Pont Neuf; Alte Brücke; Erasmusbrug; Hohenzollernbrücke; Oberbaumbrücke; Pont Alexandre III; Pont Mirabeau; Magere Brug; Steinerne Brücke; Augustusbrücke; Reichsbrücke; On Gözlü Köprü
Novi:
1. Pont du Gard
2. Pont d'Avignon (Pont Saint-Bénézet)
3. Pont de Normandie
4. Pont de Tancarville
5. Pont Valentré
6. Pont Neuf Toulouse
7. Pont des Arts
8. Pont Saint-Michel
9. Pont de l'Alma
10. Pont au Change
11. Pont de Bir-Hakeim
12. Pont Marie
13. Pont d'Iéna
14. Pont de la Concorde
15. Pont Vieux
16. Pont Flaubert
17. Pont Jacques-Chaban-Delmas
18. Pont de Pierre
19. Pont d'Aquitaine
20. Pont d'Arcole
21. Pont Royal
22. Deutzer Brücke
23. Severinsbrücke
24. Rodenkirchener Brücke
25. Kennedybrücke
26. Kaiser-Wilhelm-Brücke
27. Kaiserbrücke
28. Müngstener Brücke
29. Göltzschtalbrücke
30. Elstertalbrücke
31. Elbbrücken
32. Norderelbbrücke
33. Weidendammer Brücke
34. Jannowitzbrücke
35. Schlossbrücke Berlin
36. Moltkebrücke
37. Glienicker Brücke
38. Dreikönigsbrücke
39. Carolabrücke
40. Albertbrücke
41. Marienbrücke Dresden
42. Waldschlößchenbrücke
43. Blaues Wunder
44. Theodor-Heuss-Brücke
45. Alte Mainbrücke Würzburg (Alte Mainbrücke)
46. Eiserner Steg
47. Holbeinsteg
48. Untermainbrücke
49. Friedensbrücke
50. Römerbrücke
51. Maximiliansbrücke
52. Ludwigsbrücke
53. Mozartsteg
54. Makartsteg
55. Schwedenbrücke
56. Floridsdorfer Brücke
57. Salztorbrücke Wien
58. Lendbrücke Graz
59. Murinsel
60. Innbrücke
61. Europabrücke (Avrupa Köprüsü)
62. Nibelungenbrücke
63. Donaubrücke Linz
64. Pont des Trous
65. Pont de Fragnée
66. Pont des Arches
67. Pont Kennedy
68. Pont de Huy
69. Pont de France Namur (Pont de France)
70. Pont de Dinant (Pont Charles de Gaulle)
71. Brug van Nijmegen (Waalbrug)
72. Nijmegen Stadsbrug (Oversteek)
73. Maastricht Sint Servaasbrug (Sint Servaasbrug)
74. Wilhelminabrug
75. Kennedybrug
76. Noorderbrug
77. Willemsbrug
78. Van Brienenoordbrug
79. Arnhem John Frostbrug (John Frostbrug)
80. Nelson Mandelabrug
81. Blauwbrug (Mavi Köprü)
82. Python Brug (Pythonbrug)
83. Berlagebrug
84. Torontobrug
85. Zeelandbrug
86. Malabadi Köprüsü
87. Cendere Köprüsü
88. Uzunköprü
89. Meriç Köprüsü
90. Tunca Köprüsü
91. Justinianus Köprüsü (Sakarya Köprüsü)
92. Çobandede Köprüsü

### K0502_01 – Avrupa'da kısa bir şehir tatili (hafta sonu gezisi) için sıkça tercih edilen şehirleri söyle.
Granice: Sadece Avrupa'daki şehirler sayılır; ülke adları, bölgeler, köyler ve doğa alanları sayılmaz.
Osnovni popis: Paris; Amsterdam; Roma; Londra; Barselona; Prag; Viyana; Berlin; Budapeşte; Brüksel; Münih; Lizbon; Venedik; Istanbul; Madrid; Floransa; Milano; Kopenhag; Stockholm; Porto; Köln; Hamburg; Brugge; Krakow
Novi:
1. Dublin
2. Edinburgh
3. Atina
4. Varşova
5. Bratislava
6. Ljubljana
7. Zagreb
8. Dubrovnik
9. Split
10. Belgrad
11. Sofya
12. Bükreş
13. Tallinn
14. Riga
15. Vilnius
16. Helsinki
17. Oslo
18. Reykjavik
19. Valletta
20. Napoli
21. Torino
22. Bologna
23. Verona
24. Siena
25. Pisa
26. Palermo
27. Sevilla
28. Valencia
29. Granada
30. Bilbao
31. San Sebastián
32. Malaga
33. Cenevre
34. Zürih
35. Lüzern
36. Basel
37. Bern
38. Salzburg
39. Innsbruck
40. Graz
41. Dresden
42. Leipzig
43. Frankfurt
44. Düsseldorf
45. Stuttgart
46. Bremen
47. Nürnberg
48. Hannover
49. Marsilya
50. Strazburg
51. Bordeaux
52. Toulouse
53. Lille
54. Gent
55. Anvers (Antwerpen)
56. Rotterdam
57. Lahey (Den Haag)
58. Utrecht
59. Haarlem
60. Kiev
61. Sarajevo
62. Mostar
63. Kotor
64. Cambridge
65. Oxford
66. Bath
67. Manchester
68. Liverpool
69. Glasgow
70. Belfast
71. Bergen
72. Gotenburg
73. Malmö
74. Sintra
75. Trieste
76. Lyon

### K0602_01 – Çiftlikte kullanılan bir makine veya araç söyle.
Granice: Traktör, biçerdöver, pulluk gibi çiftlikte kullanılan araç ve makineler sayılır; kürek, tırmık, orak gibi el aletleri sayılmaz.
Osnovni popis: Traktör; Biçerdöver; Pulluk; Römork; Yükleyici; Kültivatör; Balya makinesi; Sulama pompası; Süt sağma makinesi; Pulverizatör; Sağım robotu
Novi:
1. Ekim makinesi (Mibzer)
2. Gübre dağıtıcı (Gübre serpme makinesi)
3. Çayır biçme makinesi (Biçme makinesi)
4. Harman makinesi (Patoz)
5. Mısır silaj makinesi (Silaj makinesi)
6. Patates söküm makinesi (Patates hasat makinesi)
7. Pancar hasat makinesi
8. Pamuk toplama makinesi
9. Diskaro (Tarla diski)
10. Goble (Goble pulluğu)
11. Rotavatör
12. Yem karma makinesi (Yem mikseri)
13. Çay hasat makinesi
14. Çay toplama makası (Çay makinesi)
15. Palet traktör (Paletli traktör)
16. Teleskopik yükleyici
17. Biçerbağlar
18. Gübre tankeri (Sıvı gübre tankeri)
19. Mısır ekim makinesi
20. Üzüm hasat makinesi
21. Zeytin silkeleme makinesi (Zeytin silkeleyici)
22. Mısır biçme makinesi
23. Tarım dronu (Drone)

### K0603_01 – Yapıda yapıştırmak, boşluk doldurmak veya contalamak için kullanılan bir malzeme veya ürün söyle.
Granice: İnşaat veya tadilatta kullanılan madde ya da ürün sayılır; alet ve boya sayılmaz.
Osnovni popis: Silikon; Tutkal; Alçı; Harç; Epoksi; Montaj köpüğü; Şpakle; Derz dolgusu; Seramik yapıştırıcısı; Pencere kiti; Akrilik dolgu; Katran; Kazein tutkalı
Novi:
1. Poliüretan mastik
2. Mastik
3. Akrilik mastik
4. Silikon mastik
5. Derz harcı
6. Köpük bant
7. Conta
8. Contalama bandı
9. Teflon bant
10. Çift taraflı bant
11. Yapı bandı
12. Kağıt bant (Maskeleme bandı)
13. Sızdırmazlık macunu
14. Alçı macunu
15. Duvar macunu
16. Çatlak dolgusu
17. Çatlak onarım macunu
18. Ahşap macunu
19. Beyaz tutkal
20. Sıcak silikon
21. Kauçuk yapıştırıcı
22. Neopren yapıştırıcı
23. Hızlı yapıştırıcı (Japon yapıştırıcısı)
24. Montaj yapıştırıcısı
25. Çivisiz yapıştırıcı (Çivisiz tutkal)
26. Cam yapıştırıcısı
27. Camcı macunu
28. Sıvı conta
29. Sünger conta
30. Kauçuk conta
31. Lastik conta
32. Kapı contası
33. Pencere contası

### K0603_02 – Bir çatıyı veya dış duvarı kaplamak için kullanılan bir malzeme söyle.
Granice: Çatı veya dış cephe kaplaması sayılır; iç duvar boyası, çerçeve ve kirişler sayılmaz.
Osnovni popis: Kiremit; Cam; Arduvaz; Çinko; Bakır; Kurşun; Trapez sac; Şingıl; Fiber çimento; Alüminyum kompozit panel; Bitümlü membran; PVC membran; Ondüle levha; Saz
Novi:
1. Tuğla
2. Klinker tuğla (Cephe tuğlası)
3. Doğal taş
4. Mermer
5. Granit
6. Traverten
7. Ahşap kaplama
8. Ahşap cephe (Ahşap giydirme)
9. Ahşap kiremit
10. Cam giydirme cephe (Giydirme cephe)
11. Beton kiremit
12. Marsilya kiremiti
13. Alaturka kiremit
14. Çimento kiremit
15. Çatı sacı
16. Sandviç panel
17. Çelik kiremit
18. Galvaniz sac
19. Boyalı sac
20. Alüminyum levha
21. Polikarbonat
22. PVC kaplama
23. Sidin kaplama (Vinil sayding)
24. Sayding
25. Kireç taşı
26. Bazalt

### K0604_01 – Kapı veya pencere donanımına ait bir parçayı söyle.
Granice: Kapı ve pencerelere takılan tek tek donanım parçaları (menteşe, kilit, kol, sürgü vb.) sayılır; kapı veya pencerenin kendisi, cam ve duvara sabitleme malzemeleri (dübel, vida) sayılmaz.
Osnovni popis: menteşe; kilit; kapı kolu; kulp; sürgü; pencere kilidi; kapı kapatıcı; zincir kilit; kapı dürbünü; kilit silindiri; rozet; kapı durdurucu
Novi:
1. kapı topuzu
2. kapı tokmağı
3. kapı mandalı
4. pencere kulbu
5. pencere mandalı
6. pencere sürgüsü
7. pencere menteşesi
8. pencere fitili
9. anahtar deliği
10. yuvarlak kilit
11. kapı kilit dili
12. kilit plakası

### K0606_01 – Odaları süslemek için kullanılan bir ev tekstili ürününü söyle.
Granice: Perde, tül, yastık, battaniye ve benzeri kumaş ürünler sayılır. Halı ve kilim gibi yer kaplamaları, giysiler ve metreyle satılan ham kumaş sayılmaz.
Osnovni popis: Perde; Tül; Stor; Yastık; Kırlent; Battaniye; Yorgan; Nevresim takımı; Masa örtüsü; Minder
Novi:
1. Fon perde
2. Yastık kılıfı
3. Yatak örtüsü (Yatak çarşafı)
4. Çarşaf
5. Pike
6. Zebra perde
7. Plise perde
8. Banyo perdesi (Duş perdesi)
9. Koltuk örtüsü (Koltuk kılıfı)
10. Dantel perde
11. Polar battaniye
12. Masa yolluğu (Runner)

### K0606_02 – Evlerde kullanılan bir lamba veya aydınlatma armatürünü söyle.
Granice: Odalarda ve evin içinde kullanılan lambalar ve armatürler (tavan, duvar, masa, ayaklı) sayılır. Araç farları, sokak aydınlatması ve el feneri sayılmaz.
Osnovni popis: Avize; Abajur; Ampul; Masa lambası; Lambader; Aplik; Spot; Plafonyer; Gece lambası; Floresan; Lüster; Sarkıt; Gaz lambası; Petrol lambası
Novi:
1. Okuma lambası
2. Yer lambası
3. LED şerit
4. LED lamba
5. LED ampul
6. LED panel
7. Halojen lamba
8. Halojen ampul
9. Tasarruflu lamba
10. Başucu lambası
11. Komodin lambası
12. Ray spot
13. Gömme spot
14. Asma lamba
15. Banyo aplik
16. Ayna lambası
17. Lav lambası
18. Tuz lambası
19. Led avize
20. Kristal avize
21. Sensörlü lamba
22. Hareket sensörlü lamba
23. Akıllı ampul
24. Akıllı lamba

### K0701_01 – Evde bir şeyi tamir eden ya da kuran meslek sahibi kişileri söyle.
Granice: Evde tamir, bakım veya montaj için gelen zanaatkârlar (ör. elektrikçi, tesisatçı); şantiyedeki inşaat işçileri, sürücüler ve doktorlar hariç.
Osnovni popis: Elektrikçi; Tesisatçı; Boyacı; Marangoz; Çilingir; Kombi teknisyeni; Beyaz eşya teknisyeni; Sıvacı; Fayansçı; Cam ustası; Klima teknisyeni; Parkeci; Döşemeci; Bacacı; Asansör teknisyeni
Novi:
1. Doğalgaz tesisatçısı
2. Elektrik teknisyeni
3. Alarm teknisyeni
4. Anten teknisyeni (Uydu antenci)
5. Televizyon tamircisi
6. Bilgisayar tamircisi
7. Buzdolabı tamircisi
8. Bulaşık makinesi tamircisi
9. Kombi tamircisi
10. Mobilya montajcısı
11. Mutfak montajcısı
12. Duvar kağıdı ustası
13. Laminat parke ustası
14. Çatı ustası
15. Kepenk ustası
16. Panjurcu
17. Perde montajcısı (Perdeci)
18. Yalıtım ustası
19. Su yalıtımcısı
20. Tıkanıklık açma ustası (Kanal açma ustası)
21. Güneş paneli teknisyeni
22. Pencere ustası (PVC pencere ustası)

### K0702_01 – Bir doktor uzmanlık dalını (hangi konuda uzman olduğunu) söyle.
Granice: Hekimin uzmanlık alanı, ör. kalp doktoru; hemşireler, hastane bölümleri/servisleri ve muayene türleri sayılmaz.
Osnovni popis: Kardiyolog; Nörolog; Dermatolog; Ortopedist; Göz doktoru; Kulak burun boğaz uzmanı; Psikiyatrist; Pediatrist; Diş hekimi; Ürolog; Onkolog; Jinekolog; Dahiliye uzmanı; Anestezist; Plastik cerrah; Beyin cerrahı; Genel cerrah; Radyolog; Patolog; Endokrinolog; Gastroenterolog; Nefrolog; Hematolog; Pulmonolog; Kalp cerrahı; Alerji uzmanı; Enfeksiyon hastalıkları uzmanı; Hepatolog; Romatolog; Geriatri uzmanı; Fizyatrist; Adli tıp uzmanı
Novi:
1. Kardiyovasküler cerrah
2. Göğüs cerrahı
3. Çocuk cerrahı
4. Ortodontist
5. Periodontolog
6. Endodontist
7. Ağız ve çene cerrahı
8. Nükleer tıp uzmanı
9. Radyasyon onkoloğu
10. Tıbbi onkolog
11. Cerrahi onkolog
12. Spor hekimi
13. Acil tıp uzmanı
14. Yoğun bakım uzmanı
15. Palyatif bakım uzmanı
16. Ağrı uzmanı
17. Algolog
18. Uyku hekimi
19. Diyabet uzmanı
20. Obezite uzmanı
21. Mikrobiyolog
22. Tıbbi biyokimya uzmanı
23. Tıbbi genetik uzmanı
24. Halk sağlığı uzmanı
25. İş hekimi
26. Havacılık hekimi
27. El cerrahı
28. Omurga cerrahı
29. Damar cerrahı
30. Kalp ve damar cerrahı
31. Üroginekolog
32. Neonatolog
33. Perinatolog
34. Androlog
35. İnfertilite uzmanı
36. Tüp bebek uzmanı
37. Meme cerrahı
38. Venereolog
39. İmmünolog
40. Toksikolog
41. Plastik ve rekonstrüktif cerrah (Plastik ve estetik cerrah)
42. Aile hekimi
43. Pratisyen hekim
44. Çocuk hastalıkları uzmanı

### K0702_02 – Bir tıbbi alet veya cihazı (doktorların ya da hemşirelerin muayenede veya tedavide kullandığı) söyle.
Granice: İlaçlar, muayene türleri, görüntüleme cihazları (röntgen, MR, ultrason) ve hastane bölümleri sayılmaz.
Osnovni popis: Stetoskop; Tansiyon aleti; Termometre; Şırınga; Oksijen tüpü; Neşter; Steril eldiven; Sedye; Hasta yatağı; Defibrilatör; Ventilatör; Hasta monitörü; Glukometre; Pens; Dil basacağı; Pulse oksimetre; İnfüzyon pompası; Nebulizatör; Otoskop; Oftalmoskop; Refleks çekici
Novi:
1. Kan basıncı manşeti (Tansiyon manşeti)
2. İğne
3. Kanül
4. Branül
5. Kateter
6. Serum seti
7. Serum askısı
8. Sonda
9. Steril gaz
10. Sargı bezi (Sargı)
11. Bandaj
12. Flaster
13. Atel
14. Boyunluk
15. Koltuk değneği
16. Tekerlekli sandalye
17. Yürüteç
18. Elektrokardiyogram cihazı (EKG cihazı)
19. Aspiratör
20. Ambu (Ambu seti)
21. Laringoskop
22. Entübasyon tüpü
23. Ameliyat lambası
24. Cerrahi makas
25. Klemp
26. Cerrahi iğne
27. Sütür
28. Spekulum
29. Endoskop
30. Laparoskop
31. Kolonoskop
32. Otoklav
33. Sterilizatör
34. Kan alma tüpü
35. Lanset
36. İnsülin kalemi
37. İnsülin pompası
38. İnhaler
39. Oksijen konsantratörü
40. Oksijen maskesi
41. CPAP cihazı
42. Diş aynası
43. Diş frezi
44. İdrar torbası

### K0705_01 – Bir ödeme yönteminin ya da para hizmetinin adını söyle.
Granice: Yaygın ödeme şekilleri ve para gönderme veya para yönetme hizmetleri sayılır; banka adları, kripto borsaları ve tek bir ülkeye özel uygulamalar sayılmaz.
Osnovni popis: Nakit; Kredi kartı; Banka kartı; Banka havalesi; PayPal; Apple Pay; Google Pay; Western Union; Çek; Klarna; Revolut; Wise; Paysafecard
Novi:
1. Kapıda ödeme
2. Taksitli ödeme
3. Senet
4. SEPA transferi (SEPA)
5. Otomatik ödeme (Düzenli ödeme talimatı)
6. Temassız ödeme
7. NFC ile ödeme
8. Samsung Pay
9. Alipay
10. Amazon Pay
11. Skrill
12. Payoneer
13. Payconiq
14. Bancontact
15. iDEAL
16. Wero
17. Giropay
18. Lastschrift
19. Visa
20. Mastercard
21. American Express (Amex)
22. Maestro
23. MoneyGram
24. Ön ödemeli kart
25. Prepaid kart
26. Sanal kart
27. Dijital cüzdan
28. Peşin ödeme
29. Nakit avans
30. Mobil ödeme

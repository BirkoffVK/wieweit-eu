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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0101_01 – Söyle, denize ya da okyanusa dökülen bir nehrin adını.
Granice: Yalnızca doğrudan bir deniz ya da okyanusa (ör. Kuzey Denizi, Karadeniz, Akdeniz, Atlas Okyanusu, Manş Denizi) dökülen nehirler sayılır; başka bir nehre karışan kollar sayılmaz.
Osnovni popis: Ren; Tuna; Elbe; Seine; Loire; Weser; Rhône; Schelde; Sakarya; Kızılırmak; Yeşilırmak; Büyük Menderes; Meriç; Eider
Novi:
1. Ems (Ems Nehri)
2. Oder (Odra)
3. Garonne (Garonne Nehri)
4. Gironde
5. Adour (Adour Nehri)
6. Somme (Somme Nehri)
7. Orne (Orne Nehri)
8. Vilaine (Vilaine Nehri)
9. Charente (Charente Nehri)
10. Var (Var Nehri)
11. Aude (Aude Nehri)
12. Hérault (Herault)
13. Orb
14. Têt
15. Yser (IJzer)
16. Trave
17. Warnow
18. Peene
19. Seyhan (Seyhan Nehri)
20. Ceyhan (Ceyhan Nehri)
21. Gediz (Gediz Nehri)
22. Küçük Menderes (Küçükmenderes)
23. Bakırçay
24. Susurluk
25. Göksu (Göksu Nehri)
26. Dalaman Çayı (Dalaman)
27. Köprüçay
28. Manavgat (Manavgat Irmağı)
29. Çoruh (Çoruh Nehri)
30. Filyos (Filyos Çayı)
31. Bartın Çayı
32. Asi (Asi Nehri)
33. Dalyan Çayı
34. Eşen Çayı

### D0205_01 – Avrupa'daki en uzun nehirlerden birini adlandır.
Granice: Avrupa topraklarında akan büyük nehirler; Volga ve Tuna da sayılır. Yalnızca nehir adları sayılır, Avrupa dışındaki nehirler (ör. Nil, Amazon) sayılmaz.
Osnovni popis: Volga; Tuna; Ural; Dinyeper; Don; Kama; Pechora; Dinyester; Ren; Elbe; Visla; Loire; Oder
Novi:
1. Ems
2. Seine (Sen Nehri)
3. Garonne
4. Rhône (Ron Nehri)
5. Maas (Meuse)
6. Weser
7. Tisza (Tisa)
8. Sava
9. Drava (Drav)
10. Morava
11. Narva
12. Neva
13. Daugava (Batı Dvina)
14. Neman (Nemunas)
15. Prut
16. Meriç (Maritsa)
17. Inn
18. Main
19. Mosel
20. Neckar
21. Schelde
22. Po (Po Nehri)
23. Tiber (Tevere)
24. Ebro
25. Tajo (Tejo)
26. Duero (Douro)
27. Guadalquivir
28. Vardar
29. Kuzey Dvina
30. Oka
31. Svir
32. Vuoksi
33. Kemijoki
34. Göta älv
35. Severn
36. Thames (Temes)
37. Shannon
38. Tay

### D0206_01 – Söyle Avrupa'da bağımsız bir mikro devlet, bir enklav ya da bağımlı bir küçük bölge.
Granice: Sayılır: bağımsız mikro devletler, başka bir ülkenin içinde kalan ya da ana topraklarından kopuk küçük toprak parçaları (enklav, eksklav) ve Avrupa'daki bağımlı küçük bölgeler. Sayılmaz: büyük ülkeler ve bir ülkenin normal iç bölgeleri.
Osnovni popis: Monako; Vatikan; San Marino; Liechtenstein; Andorra; Cebelitarık; Jersey; Campione d'Italia; Büsingen am Hochrhein; Baarle; Kleinwalsertal; Jungholz; Llívia
Novi:
1. Guernsey
2. Man Adası (Isle of Man)
3. Alderney
4. Sark
5. Åland Adaları (Åland)
6. Faroe Adaları (Faroe)
7. Svalbard
8. Ceuta
9. Melilla
10. Kaliningrad
11. Samnaun
12. Livigno
13. Aynaroz (Athos Dağı)
14. Kuzey Kıbrıs
15. Helgoland
16. Akrotiri ve Dikelya
17. Transdinyester (Transnistria)
18. Kosova
19. Seborga
20. Sealand
21. Hans Adası
22. Pheasant Island (Fazan Adası)
23. Malta
24. Rockall

### D0301_01 – Söyle, uzun bir otoyol yolculuğunda sürücülerin yolda karşılaştığı bir nesneyi, yeri veya durumu.
Granice: Yolda karşılaşılan fiziksel nesne, yer ya da durum sayılır (ör. ücret gişesi, dinlenme tesisi); trafik işaretleri ve yol çizgileri sayılmaz.
Osnovni popis: Benzin istasyonu; Otoyol ücret gişesi; Dinlenme tesisi; Tünel; Köprü; Trafik sıkışıklığı; Yol çalışması; Hız kamerası; Sınır kontrol noktası; Acil durum telefonu; Otoyol kavşağı; Hayvan geçidi; Gürültü siperi
Novi:
1. Otopark (Park yeri)
2. Tır (Kamyon)
3. Yaya üst geçidi
4. Üst geçit
5. Alt geçit
6. Otoyol girişi
7. Bariyer
8. Trafik kazası (Kaza)
9. Sis
10. Buzlanma
11. Araç arızası (Arıza)
12. Çekici
13. Polis kontrolü
14. Şerit daralması
15. Şarj istasyonu (Elektrikli araç şarj istasyonu)
16. Otoyol marketi (Market)
17. Otoyol restoranı (Yol kenarı lokantası)
18. Kar küreme aracı
19. Kavşak
20. Yol kenarı çiçekçisi
21. Dağ geçidi
22. Lastik patlaması
23. Karavan

### D0302_01 – Say bir trenin vagonunda veya lokomotifinde bulunan bir parçayı (içeride ya da dışarıda).
Granice: Vagon veya lokomotifin herhangi bir parçası ya da donanımı sayılır; yiyecek, bilet ve kişisel eşyalar sayılmaz.
Osnovni popis: Kapı; Pencere; Koltuk; Tekerlek; Fren; Tuvalet; Pantograf; Far; Bagaj rafı; Klima; Çatı; Hoparlör; Priz; Tampon; Kupla; Sürücü kabini; Silecek; Kapı kolu; Dış ayna; Körük; Bogi; Kum kutusu
Novi:
1. Bagaj bölmesi
2. Zemin
3. Basamak (Merdiven)
4. Tutamak (Tutunma barı)
5. Askılık
6. Perde
7. Katlanır masa (Masa)
8. Yatak (Kuşet)
9. Kompartıman
10. Koridor
11. Radyatör
12. Lamba (Aydınlatma)
13. Bilgi ekranı (Ekran)
14. Acil durum freni
15. Acil çıkış
16. Yangın söndürücü
17. Motor
18. Transformatör
19. Akü
20. Kompresör
21. Dingil (Aks)
22. Süspansiyon
23. Fren diski
24. Fren balatası
25. Kaplin (Vagon bağlantısı)
26. Çeki kancası
27. Yakıt deposu
28. Korna (Düdük)
29. Kontrol paneli
30. Hız göstergesi
31. Makinist koltuğu
32. Çöp kutusu
33. Ayna
34. Bisiklet askısı
35. Tekerlekli sandalye rampası
36. Kol dayama yeri

### D0402_01 – Simplon ülkelerinde yollar veya demiryollarıyla geçilen, adıyla bilinen dağ geçitlerini söyle.
Granice: Yalnızca adıyla anılan dağ geçitleri sayılır; dağ silsileleri, tek zirveler ve sadece tünel adları sayılmaz.
Osnovni popis: Brenner Geçidi; Arlberg Geçidi; Semmering Geçidi; Galibier Geçidi; Tourmalet Geçidi; Izoard Geçidi; Lautaret Geçidi; Iseran Geçidi; Fernpass; Zigana Geçidi; Oberjoch Geçidi; Reschen Geçidi
Novi:
1. Simplon Geçidi (Simplonpass)
2. Gotthard Geçidi (Gotthardpass)
3. Grossglockner Yüksek Alp Yolu (Großglockner)
4. Timmelsjoch
5. Jaufen Geçidi
6. Katschberg Geçidi
7. Plöcken Geçidi
8. Silvretta Yüksek Alp Yolu
9. Flexenpass
10. Mont Cenis Geçidi (Col du Mont Cenis)
11. Küçük Saint Bernard Geçidi (Col du Petit-Saint-Bernard)
12. Büyük Saint Bernard Geçidi (Grand-Saint-Bernard)
13. Bonette Geçidi (Col de la Bonette)
14. Vars Geçidi (Col de Vars)
15. Allos Geçidi (Col d'Allos)
16. Turini Geçidi (Col de Turini)
17. Croix de Fer Geçidi (Col de la Croix de Fer)
18. Glandon Geçidi (Col du Glandon)
19. Madeleine Geçidi (Col de la Madeleine)
20. Colombière Geçidi
21. Aravis Geçidi (Col des Aravis)
22. Aubisque Geçidi (Col d'Aubisque)
23. Aspin Geçidi
24. Peyresourde Geçidi
25. Mont Ventoux
26. Schlucht Geçidi (Col de la Schlucht)
27. Bolu Dağı Geçidi (Bolu Dağı)
28. Gülek Boğazı (Kilikya Kapıları)
29. Belen Geçidi (Belen)
30. Kop Geçidi (Kop Dağı Geçidi)
31. Ilgaz Geçidi (Ilgaz Dağı)
32. Güzeldere Geçidi
33. Fırtına Geçidi
34. Sivrikaya Geçidi

### D0404_01 – Bir şehrin hemen yakınındaki adı olan bir tepe, kayalık veya manzara noktası söyle.
Granice: Şehir merkezine yaklaşık 15 km'den yakın, şehirden görülebilen ya da şehre hakim bir tepe, kaya veya seyir noktası sayılır; AT, BE, DE, FR, NL veya TR'de olmalı; büyük dağ sıraları, ormanlar ve vadiler sayılmaz.
Osnovni popis: Montmartre; Çamlıca Tepesi; Schlossberg (Graz); Fourvière; Kahlenberg; Mönchsberg; Drachenfels; Königstuhl; Teufelsberg; Pöstlingberg; Leopoldsberg; Kapuzinerberg; Croix-Rousse; Sint-Pietersberg; Pierre Loti Tepesi; Kadifekale; Ehrenbreitstein; Müggelberge; Birkenkopf; Ankara Kalesi; Cauberg
Novi:
1. Mont Valérien
2. Buttes-Chaumont
3. Notre-Dame de la Garde (Garde Tepesi)
4. Mont Faron
5. Mont Boron
6. Gaisberg
7. Hohensalzburg (Salzburg Kalesi)
8. Bisamberg
9. Hermannskogel
10. Wilhelminenberg
11. Insulaner
12. Lousberg
13. Venusberg
14. Monte Scherbelino
15. Olympiaberg
16. Uetliberg
17. Büyük Çamlıca
18. Küçük Çamlıca
19. Yuşa Tepesi
20. Yıldız Tepesi
21. Hıdırlık Kulesi
22. Tünektepe
23. Alâeddin Tepesi
24. Şeytan Sofrası
25. Viktoriapark

### D0405_01 – Bölgedeki bir sulak alanın, bataklığın, turbalığın veya nehir deltasının adını söyle.
Granice: Sayılır: doğal ya da yarı doğal sulak alanlar, bataklıklar, turbalıklar, göl kıyısı kamışlıkları, ırmak deltaları ve haliçler; yapay göletler, barajlar ve kanallar sayılmaz.
Osnovni popis: Vadden Denizi; Camargue; Neusiedl Gölü; Hohes Venn; Biesbosch; Donau-Auen; Brière; Marais Poitevin; Oostvaardersplassen; Zeeland Deltası; Elbe Sel Ovaları; Kızılırmak Deltası; Göksu Deltası; Gediz Deltası; Sultan Sazlığı
Novi:
1. Saeftinghe (Verdronken Land van Saeftinghe)
2. Weerribben-Wieden
3. De Peel (Peel Bataklığı)
4. Fochteloërveen
5. Zwin
6. Baie de Somme (Somme Körfezi)
7. Étang de Berre (Berre Gölü)
8. Étang de Thau (Thau Gölü)
9. Vaccarès (Vaccarès Gölü)
10. Brenne
11. Sologne
12. Grand-Lieu Gölü (Lac de Grand-Lieu)
13. Seewinkel
14. Rheindelta (Ren Deltası)
15. Steinhuder Meer
16. Spreewald
17. Oderbruch
18. Teufelsmoor
19. Federsee
20. Donaumoos
21. Murnauer Moos
22. Wollmatinger Ried
23. Akyatan Lagünü (Akyatan)
24. Tuz Gölü
25. Eber Gölü
26. Yumurtalık Lagünü
27. Seyfe Gölü
28. Kuş Cenneti Milli Parkı (Kuş Cenneti)
29. Manyas Kuş Cenneti (Kuş Gölü)
30. Uluabat Gölü (Apolyont Gölü)
31. Köyceğiz Gölü
32. Büyük Menderes Deltası
33. Meriç Deltası
34. Yeşilırmak Deltası
35. Ceyhan Deltası
36. Seyhan Deltası
37. Dalyan
38. Bafa Gölü
39. Işıklı Gölü
40. Akgöl
41. Kızören

### D0406_01 – Tatilcilerin iyi bildiği bir deniz veya körfezin adını söyle.
Granice: Denizler, körfezler ve koylar sayılır; göller ve nehirler sayılmaz.
Osnovni popis: Akdeniz; Karadeniz; Ege Denizi; Kuzey Denizi; Baltık Denizi; Adriyatik Denizi; Marmara Denizi; Manş Denizi; İyon Denizi; Antalya Körfezi; Kvarner Körfezi; Biskay Körfezi
Novi:
1. İrlanda Denizi
2. Keltik Denizi
3. Ligurya Denizi
4. Tiren Denizi
5. Alboran Denizi
6. Girit Denizi
7. Saros Körfezi
8. Edremit Körfezi
9. Gökova Körfezi
10. İzmir Körfezi
11. Kuşadası Körfezi
12. Güllük Körfezi
13. Fethiye Körfezi
14. İskenderun Körfezi
15. Mersin Körfezi
16. Bodrum Körfezi
17. Marmaris Körfezi
18. Datça Körfezi
19. Gemlik Körfezi
20. İzmit Körfezi
21. Erdek Körfezi
22. Lyon Körfezi
23. Morbihan Körfezi
24. Cenova Körfezi
25. Napoli Körfezi
26. Venedik Körfezi
27. Kotor Körfezi
28. Deutsche Bucht (Alman Körfezi)
29. Zuiderzee
30. Arcachon Körfezi
31. Mont-Saint-Michel Körfezi
32. Ölüdeniz
33. Wadden Denizi

### D0505_01 – Söyle: Denizde tatilde suda veya suyun üzerinde yapılan sporları ve etkinlikleri.
Granice: Suda veya suyun üzerinde yapılan spor ve etkinlikler sayılır; kumda yapılan sporlar (plaj voleybolu, plaj futbolu) ve kıyıda yapılan etkinlikler sayılmaz.
Osnovni popis: Yüzme; Sörf; Rüzgar sörfü; Uçurtma sörfü; Ayakta kürek (SUP); Tüplü dalış; Şnorkel; Jet ski; Muz teknesi; Parasailing; Su kayağı; Wakeboard; Kano; Yelkencilik; Flyboard; Sualtı avcılığı
Novi:
1. Pedallı bot (Su bisikleti)
2. Kürek çekme (Kürek)
3. Tekne turu (Kayık gezisi)
4. Balık tutma (Olta balıkçılığı)
5. Bodyboard
6. Şişme bot
7. Su topu (Sutopu)
8. Su jimnastiği (Aqua aerobik)
9. Su kaydırağı
10. Serbest dalış (Free diving)
11. Yat gezisi (Yat turu)
12. Gulet turu
13. Katamaran
14. Hidrofoil
15. Wing foil
16. Dragon boat
17. Rafting
18. Canoe polo
19. Su altı hokeyi
20. Triatlon
21. Açık su yüzme
22. Yüzen şişme yatak

### D0605_01 – Bir binanın taşıyıcı veya yapısal bir parçasını söyle.
Granice: Bir binanın inşaat yapısına ait parça ve elemanları sayılır (çatı, duvar, kiriş, temel, döşeme vb.); mobilya, dekorasyon, tesisat cihazları ve inşaat makineleri sayılmaz.
Osnovni popis: Çatı; Duvar; Kiriş; Temel; Döşeme; Tavan; Kolon; Merdiven; Balkon; Bacası; Oluk; Saçak; Çatı makası; Payanda; Lento; Hatıl; Söve; Parapet; Atkı
Novi:
1. Pencere
2. Kapı
3. Kemer
4. Tonoz
5. Kubbe
6. Dikme
7. Aşık
8. Mertek
9. Kirişleme
10. Çatı örtüsü
11. Kiremit
12. Çatı kaplaması
13. Şap
14. Sıva
15. Tuğla duvar
16. Taşıyıcı duvar
17. İstinat duvarı
18. Perde duvar
19. Bölme duvar
20. Zemin kat
21. Bodrum
22. Merdiven sahanlığı
23. Rampa
24. Eşik
25. Denizlik
26. Korkuluk
27. Kornişin
28. Silme
29. Çatı penceresi
30. Mahya
31. Çatı arası
32. Radye temel
33. Kazık temel
34. Sürekli temel
35. Tekil temel
36. Temel kirişi
37. Kolon başlığı
38. Kiriş ayağı
39. Konsol
40. Konsol balkon
41. Betonarme çerçeve
42. Çelik çerçeve
43. Ahşap çerçeve
44. Çatı eğimi
45. Cephe kaplaması
46. Yalıtım
47. Su yalıtımı
48. Izgara
49. Tavan arası
50. Kapı kasası
51. Pencere kasası
52. Pervaz
53. Lento kirişi
54. Dikmeler
55. Volta
56. Gergi çubuğu
57. Kuşak

### D0706_01 – Sanat, tasarım, müzik veya fotoğrafçılıkla ilgili bir meslek söyle.
Granice: Ana işi resim, tasarım, heykel, müzik veya fotoğraf üretmek olan meslekler sayılır; yazı, medya ve yazılım meslekleri sayılmaz.
Osnovni popis: Grafik tasarımcı; Ressam; Fotoğrafçı; Müzisyen; Şarkıcı; Heykeltıraş; Besteci; Gitarist; DJ; Moda tasarımcısı; İllüstratör; Animatör; İç mimar; Karikatürist; Kostüm tasarımcısı; Seramikçi; Dövmeci; Sanat restoratörü; Lutiye
Novi:
1. Piyanist
2. Kemancı
3. Orkestra şefi
4. Davulcu
5. Basçı
6. Trompetçi
7. Flütçü
8. Saksafoncu
9. Viyolonselci
10. Opera sanatçısı
11. Söz yazarı
12. Müzik yapımcısı
13. Aranjör
14. Orkestra üyesi
15. Koro şefi
16. Org çalan
17. Akordiyoncu
18. Klarnetçi
19. Arpçı
20. Bağlama sanatçısı (Saz sanatçısı)
21. Ud sanatçısı
22. Kanuncu
23. Neyzen
24. Kemençeci
25. Fotomuhabiri
26. Reklam fotoğrafçısı
27. Moda fotoğrafçısı
28. Film yönetmeni
29. Görüntü yönetmeni
30. Sanat yönetmeni
31. Tipograf
32. Ebru sanatçısı
33. Hattat
34. Tezhip sanatçısı
35. Minyatür sanatçısı
36. Çini ustası
37. Cam sanatçısı
38. Takı tasarımcısı
39. Kuyumcu
40. Mücevher tasarımcısı
41. Ürün tasarımcısı
42. Endüstriyel tasarımcı
43. Peyzaj mimarı
44. Mimar
45. Duvar ressamı
46. Sokak sanatçısı
47. Grafiti sanatçısı
48. Karakalem sanatçısı
49. Portre ressamı
50. Çizer
51. Mizah çizeri
52. Çizgi roman sanatçısı
53. Müzik öğretmeni
54. Ses mühendisi
55. Kayıt mühendisi
56. Düzenleyici
57. Beste yazarı
58. Prodüktör
59. Sahne tasarımcısı
60. Mekan tasarımcısı
61. Oyuncak tasarımcısı
62. Dekoratör
63. Floral tasarımcı

### D0801_01 – Fırında pişirilen ya da kavrulan, Simplon ülkelerinde bilinen bir yemek söyle.
Granice: Sadece hazır yemekler sayılır; tek malzemeler (un, et, patates gibi) ve sadece tatlandırıcılar sayılmaz, yemeğin fırında pişmesi ya da kavrulması esas olmalı.
Osnovni popis: Pizza; Lazanya; Börek; Lahmacun; Pide; Mussaka; Quiche; Gratan; Elmalı strüdel; Fırında tavuk; Sufle; Rosbif; Karnıyarık; Kumpir
Novi:
1. Gratin dauphinois (Dofine patates)
2. Coq au vin
3. Tarte flambée (Flammkuchen)
4. Schweinebraten (Domuz kızartması)
5. Schweinshaxe (Domuz incik)
6. Ente (Fırında ördek)
7. Wiener Schnitzel
8. Sauerbraten
9. Rinderrouladen
10. Königsberger Klopse
11. Tarte tatin
12. Croque monsieur
13. Croque madame
14. Clafoutis
15. Far Breton
16. Fırında makarna (Makarna fırın)
17. Fırında köfte
18. Fırın sütlaç
19. Sütlaç
20. Kazandibi
21. Fırında tavuk but
22. Fırında kuzu (Kuzu fırın)
23. Kuzu tandır (Tandır)
24. Hasanpaşa köfte
25. İmam bayıldı
26. Fırında levrek
27. Fırında sebze
28. Fırında balık
29. Fırında karides güveç
30. Güveç
31. Tepsi kebabı
32. İskender
33. Kuru fasulye
34. Kıymalı börek
35. Su böreği
36. Sigara böreği
37. Gözleme
38. Fırında mantı
39. Mantı
40. Ekmek
41. Simit
42. Poğaça
43. Açma
44. Pastane poğaçası
45. Baklava
46. Kek
47. Brownie
48. Fırında peynirli makarna
49. Fırında lahana
50. Pot-au-feu
51. Cassoulet
52. Ratatouille
53. Gratin de macaroni
54. Boeuf bourguignon
55. Hachis Parmentier
56. Tourte
57. Pâté en croûte
58. Kuchen
59. Apfelkuchen
60. Käsekuchen
61. Brezel
62. Pretzel
63. Bratwurst
64. Fırında somon
65. Rosti
66. Kaiserschmarrn
67. Semmelknödel

### D0804_01 – Mutfakta veya yemek odasında bulunan bir mobilya ya da sabit parça söyle.
Granice: Evlerde mutfak veya yemek odasında bulunan mobilya ve sabit parçalar (dolap, tezgâh, masa, sandalye vb.) sayılır; buzdolabı, ocak, fırın gibi cihazlar ve mutfak aletleri sayılmaz.
Osnovni popis: Masa; Sandalye; Dolap; Tezgâh; Evye; Çekmece; Büfe; Vitrin; Tabure; Raf; Banko; Ada
Novi:
1. Mutfak masası
2. Sehpa
3. Konsol
4. Bank (Bankı)
5. Köşe takımı (Köşe kanepe)
6. Kiler
7. Kiler dolabı
8. Askılık
9. Bar sandalyesi (Bar taburesi)
10. Sandalye takımı
11. Kitaplık
12. Servis arabası
13. Vitrinli dolap
14. Buffet
15. Yemek odası dolabı
16. Kahvaltı barı
17. Ocak altı dolabı
18. Çöp kutusu dolabı
19. Ekmek dolabı
20. Baharat rafı
21. Kapı
22. Ayna
23. Halı

### D0805_01 – Evde çöp kutusuna ya da geri dönüşüm kutusuna atılan bir nesneyi söyle.
Granice: Sadece evde atılan veya geri dönüşüme verilen somut nesneler sayılır; yiyecek artıkları, ev temizlik maddeleri ve ev işleri sayılmaz.
Osnovni popis: Cam şişe; Plastik şişe; Gazete; Karton kutu; Teneke kutu; Plastik poşet; Dergi; Kağıt; Plastik kap; Kağıt torba; Yumurta kolisi; Kağıt mendil; Sigara izmariti; Tetra Pak
Novi:
1. Pil
2. Ampul
3. Kırık tabak
4. Kırık bardak
5. Eski gazete
6. Ambalaj kağıdı
7. Hediye paketi
8. Naylon torba
9. Köpük ambalaj (Strafor)
10. Streç film
11. Alüminyum folyo (Alüminyum)
12. Kullanılmış yağ şişesi
13. Plastik tabak
14. Tek kullanımlık bardak (Kağıt bardak)
15. Pipet
16. Çatal bıçak
17. Eski kıyafet
18. Eski ayakkabı
19. Eski oyuncak
20. Kırık oyuncak
21. Boş sprey kutusu
22. Boş şampuan şişesi
23. Boş deterjan şişesi
24. Boş parfüm şişesi
25. Kapak
26. Şişe kapağı
27. Plastik kapak
28. Eski elektronik
29. Kablo
30. Cd
31. Eski telefon
32. Kutu
33. Koli
34. Katalog
35. Broşür
36. Zarf
37. Defter
38. Karton tabak
39. Dondurma kabı
40. Bebek bezi
41. Cam kavanoz kapağı
42. Su şişesi
43. Gazoz şişesi
44. Bira şişesi
45. Şarap şişesi
46. Bira kutusu
47. Çay poşeti
48. Kahve kapsülü
49. Filtre kahve filtresi
50. Mum
51. Süpürge torbası
52. Ağaç yaprağı

### D0901_01 – Pizzanın üstüne sık konan bir malzeme söyle.
Granice: Sadece pizzanın üstüne konan malzemeler sayılır (ör. peynir, et, sebze); pizza adları, hamur ve soslar sayılmaz.
Osnovni popis: Mozzarella; Salam; Mantar; Zeytin; Jambon; Ananas; Biber; Soğan; Mısır; Sucuk; Döner eti; Ton balığı; Sosis; Kapari; Roka; Feta; Karides
Novi:
1. Kaşar (Kaşar peyniri)
2. Cheddar
3. Parmesan (Parmigiano)
4. Gorgonzola
5. Keçi peyniri
6. Tulum peyniri
7. Bacon (Domuz pastırması)
8. Pastırma
9. Pepperoni
10. Kıyma
11. Tavuk
12. Hindi füme
13. Hardal
14. Domates
15. Domates dilimleri
16. Cherry domates
17. Kuru domates
18. Mantar dilimleri
19. Yeşil biber
20. Kırmızı biber
21. Acı biber
22. Jalapeño
23. Pul biber
24. Taze soğan
25. Sarımsak
26. Fesleğen
27. Kekik
28. Oregano
29. Maydanoz
30. Ispanak
31. Patlıcan
32. Kabak
33. Brokoli
34. Enginar
35. Artichoke
36. Anchovy (Hamsi)
37. Ançüez
38. Sardalya
39. Midye
40. Yengeç
41. Kalamar
42. Çam fıstığı
43. Ceviz
44. Armut
45. İncir
46. Bal
47. Prosciutto (Parma jambonu)
48. Rokfor
49. Ricotta
50. Burrata
51. Taze mozzarella
52. Yumurta
53. Patates
54. Pesto
55. Zeytin dilimleri

### D0902_01 – Simplon bölgesinde (Türkiye, Avusturya, Belçika, Almanya, Fransa, Hollanda) sığır, domuz veya tavuk etinin adı verilmiş bir kesim parçasını söyle.
Granice: Sadece adı verilmiş et kesim parçaları sayılır (ör. bonfile); sakatat, işlenmiş ürünler (sucuk, sosis, pastırma) ve genel terimler (et, kıyma, biftek) sayılmaz.
Osnovni popis: Bonfile; Antrikot; Pirzola; Kaburga; Kontrafile; Göğüs; Omuz; Baldır; Tavuk budu; Kanat; Domuz göbeği; Boyun; Rosto; Dana kuyruğu; Tomahawk
Novi:
1. Dana bonfile
2. Kuşbaşı
3. Kontrfile
4. T-bone (T-bone biftek)
5. Sirloin
6. Flank
7. Kuzu pirzola
8. Dana pirzola
9. Domuz pirzola
10. Domuz filetosu
11. Domuz kürek
12. Domuz but
13. Domuz kaburga
14. Dana kaburga
15. Dana incik
16. Incik (Osso buco)
17. Dana but
18. Dana boyun
19. Dana omuz
20. Dana dil
21. Sığır kuyruğu
22. Dana sırt
23. Dana göğüs
24. Dana dışfile
25. Dana içfile
26. Tavuk baget
27. Tavuk kanat
28. Tavuk pirzola
29. Tavuk bonfile
30. Tavuk sırtı
31. Tavuk boynu
32. Bütün tavuk
33. Culotte
34. Faux-filet
35. Rumsteak
36. Bavette
37. Onglet
38. Hampe
39. Paleron
40. Macreuse
41. Joue de boeuf
42. Basse côte
43. Schweinebauch (Domuz karın)
44. Nacken (Domuz boyun)
45. Eisbein (Domuz diz)
46. Haxe
47. Hüfte
48. Tafelspitz
49. Rinderfilet
50. Hochrippe
51. Roastbeef
52. Schulter
53. Kotelett
54. Spareribs
55. Karkas
56. Karkas but
57. Rosbif

### D1202_01 – Vücudun üst kısmına giyilen bir tişört, gömlek, bluz ya da benzeri bir üst giyim parçası söyle.
Granice: Yalnızca üst beden giysileri sayılır; pantolon, etek, ayakkabı, ceket ve mont sayılmaz.
Osnovni popis: Tişört; Gömlek; Bluz; Polo tişört; Atlet; Kazak; Pulover; Sweatshirt; Kapüşonlu sweatshirt; Hırka; Kırpık tişört; Tunik; Bodi
Novi:
1. Keten gömlek
2. Flanel gömlek
3. Oxford gömlek
4. Polo gömlek
5. Uzun kollu tişört
6. V yaka tişört
7. Fanila
8. Triko
9. Boğazlı kazak (Balıkçı yaka)
10. Yelek
11. Forma
12. Bolero
13. Şal
14. Kimono
15. Kaftan
16. Camisole
17. Korse
18. Büstiyer
19. Henley
20. Penye

### D1205_01 – Takılarda kullanılan ya da koleksiyon için toplanan bir değerli taş türünü söyle.
Granice: Sadece taş türünün adı sayılır; takının türü (yüzük, kolye vb.), metal veya işleme yöntemi sayılmaz.
Osnovni popis: Elmas; Zümrüt; Safir; Yakut; İnci; Ametist; Opal; Granat; Topaz; Akuamarin; Turkuaz; Yeşim; Mercan; Oniks; Akik; Kuvars; Lapis lazuli; Peridot; Tanzanit; Kehribar; Gagat
Novi:
1. Turmalin (Tourmaline)
2. Spinel
3. Aleksandrit (Alexandrit)
4. Sitrin (Citrin)
5. Morganit
6. Zirkon
7. Kalsedon
8. Jaspis (Jasper)
9. Sardonyks
10. Karneol
11. Hematit
12. Malahit
13. Ay taşı
14. Labradorit
15. Amazonit
16. Rodonit
17. Kunzit
18. Iolit
19. Apatit
20. Florit (Fluorit)
21. Obsidyen
22. Pirit
23. Jadeit
24. Aventurin
25. Kaplan gözü (Tigan gözü)
26. Şahin gözü
27. Kedi gözü
28. Pembe kuvars (Gül kuvars)
29. Dumanlı kuvars
30. Dağ kristali (Kristal)
31. Ametrin
32. Moissanit
33. Sedef
34. Sugilit
35. Sodalit
36. Larimar
37. Heliodor
38. Berilyum (Beril)
39. Rodokrozit
40. Güneş taşı
41. Almandin
42. Spessartit
43. Pirop
44. Kyanit

### D1301_01 – Simplon bölgesinde bilinen gerçek bir gangster ya da kanun kaçağının adını söyle.
Granice: Gerçekte yaşamış suçlular ve halk efsanesi kanun kaçakları sayılır; film, dizi ve kitaplardaki kurgusal karakterler sayılmaz.
Osnovni popis: Al Capone; Clyde Barrow; Bonnie Parker; Jesse James; Billy the Kid; John Dillinger; Dick Turpin; Robin Hood; Pablo Escobar; Joaquín Guzmán; Ned Kelly; Rob Roy; Jacques Mesrine; Cartouche; Vidocq; Çakırcalı Mehmet Efe
Novi:
1. Lucky Luciano (Charles Luciano)
2. Bugsy Siegel
3. Meyer Lansky
4. Frank Costello
5. Machine Gun Kelly
6. Baby Face Nelson
7. Pretty Boy Floyd
8. Ma Barker
9. Butch Cassidy
10. Sundance Kid
11. Jack the Ripper (Karındeşen Jack)
12. Alaattin Çakıcı (Çakıcı)
13. Sedat Peker
14. Abdullah Çatlı
15. Marc Dutroux
16. Michel Fourniret
17. Fritz Haarmann
18. Peter Kürten
19. Andreas Baader
20. Ulrike Meinhof
21. Gudrun Ensslin
22. Schinderhannes (Johannes Bückler)
23. Klaus Störtebeker (Störtebeker)
24. Louis Mandrin (Mandrin)
25. Jules Bonnot (Bonnot)
26. Charles Manson
27. Ted Bundy
28. Henri Charrière (Papillon)
29. Charles Sobhraj
30. Michael Kohlhaas
31. Mehmet Efe

### D1305_01 – Bir film müziğinden (film teması) ünlü olmuş bir şarkının adını söyle.
Granice: Şarkı, film sayesinde bilinen hâle gelmiş olmalı; sadece filmin adı, oyuncu veya yönetmen adı sayılmaz.
Osnovni popis: My Heart Will Go On; Hakuna Matata; Let It Go; Somewhere Over the Rainbow; Staying Alive; Eye of the Tiger; Skyfall; Moon River; Singin' in the Rain; Take My Breath Away; What a Feeling; Ghostbusters; Gonna Fly Now
Novi:
1. I Will Always Love You
2. Circle of Life
3. A Whole New World
4. Can You Feel the Love Tonight
5. Beauty and the Beast
6. Under the Sea
7. Colors of the Wind
8. When You Believe
9. Streets of Philadelphia
10. Lose Yourself
11. Footloose
12. Fame
13. The Time of My Life ((I've Had) The Time of My Life)
14. Danger Zone
15. Mrs. Robinson
16. The Sound of Silence
17. Raindrops Keep Fallin' on My Head
18. Men in Black
19. Goldfinger
20. Live and Let Die
21. Nobody Does It Better
22. A View to a Kill
23. No Time to Die
24. Supercalifragilisticexpialidocious
25. Do-Re-Mi
26. My Favorite Things
27. Edelweiss
28. Climb Ev'ry Mountain
29. Into the West
30. He's a Pirate
31. Unchained Melody
32. Gangsta's Paradise
33. Kiss from a Rose
34. Oh, Pretty Woman (Pretty Woman)
35. Chariots of Fire
36. Born to Be Wild
37. Don't You (Forget About Me)
38. The Power of Love
39. Evergreen
40. The Rose
41. Chim Chim Cher-ee

### D1401_01 – Simplon ülkelerinde tanınan bir kadın solo şarkıcı söyle.
Granice: Solo sanatçı olarak çalışan kadın şarkıcılar sayılır, hangi ülkeden olursa olsun; grup üyeleri, erkek sanatçılar ve oyuncu olup şarkı söylemeyenler sayılmaz.
Osnovni popis: Helene Fischer; Nena; Édith Piaf; Céline Dion; Madonna; Beyoncé; Adele; Lady Gaga; Shakira; Sezen Aksu; Vanessa Paradis; Marlene Dietrich; Lena Meyer-Landrut; Sarah Connor; Anouk; Nicole; Mireille Mathieu; Dalida; Carla Bruni; Sandra; Ajda Pekkan; Lara Fabian; Mylène Farmer; Françoise Hardy; Zaz; Angèle; Ina Müller; Juliette Gréco; Hildegard Knef; Lale Andersen; Gitte Haenning; Ilse DeLange; Trijntje Oosterhuis; Alizée; Jane Birkin; Vicky Leandros
Novi:
1. Ebru Gündeş
2. Hülya Avşar
3. Yıldız Tilbe
4. Sertab Erener
5. Hadise
6. Demet Akalın
7. Gülşen
8. Işın Karaca
9. Nilüfer
10. Bülent Ersoy
11. Aleyna Tilki
12. Hande Yener
13. Göksel
14. Sibel Can
15. Muazzez Ersoy
16. Zerrin Özer
17. Sıla
18. Funda Arar
19. Simge
20. Candan Erçetin
21. Nazan Öncel
22. Selda Bağcan
23. Nükhet Duru
24. Özlem Tekin
25. Aylin Aslım
26. Gülben Ergen
27. Tülay German
28. Sabahat Akkiraz
29. Emel Sayın
30. Rihanna
31. Katy Perry
32. Taylor Swift
33. Dua Lipa
34. Britney Spears
35. Whitney Houston
36. Mariah Carey
37. Tina Turner
38. Cher
39. Amy Winehouse
40. Rosalía
41. Anastacia
42. Alicia Keys
43. Pink
44. Kylie Minogue
45. Ariana Grande
46. Billie Eilish
47. Indila
48. Aya Nakamura
49. Amel Bent
50. Christina Stürmer
51. Andrea Berg
52. Beatrice Egli
53. Namika
54. Kate Bush
55. Dido
56. Lily Allen
57. Sade
58. Annie Lennox
59. Alanis Morissette
60. Gloria Gaynor
61. Donna Summer
62. Diana Ross
63. Aretha Franklin
64. Barbra Streisand
65. Dolly Parton
66. Shania Twain
67. Avril Lavigne
68. Yvonne Catterfeld
69. Michelle

### D1402_01 – Orkestra veya bandoda kullanılan, vurularak, sallanarak ya da kazınarak çalınan bir vurmalı enstrüman söyle.
Granice: Sadece vurularak, sallanarak veya kazınarak çalınan vurmalı çalgılar ve davul takımının parçaları sayılır; telli ve üflemeli çalgılar sayılmaz.
Osnovni popis: Davul; Zil; Tef; Büyük davul; Trampet; Tom-tom; Timpani; Üçgen; Ksilofon; Marimba; Vibrafon; Glokenşpil; Gong; Maraka; Kastanyet; Çıngırak; Yağmur sopası; Gıcırtı; Tahta blok; Çan; Bongo; Konga; Hi-hat
Novi:
1. Darbuka
2. Def
3. Bendir
4. Zilli maşa
5. Kaşıklar (Kaşık)
6. Crash zil (Çanak zil)
7. Ride zil
8. Splash zil
9. Floor tom
10. Kalimba
11. Cajón (Kajon)
12. Djembe (Cembe)
13. Claves
14. Agogo
15. Vibraslap
16. Cabasa
17. Shaker
18. Rüzgar çanı (Chimes)
19. Steel drum (Çelik davul)
20. Handpan
21. Tabla
22. Timbales
23. Bell tree
24. Sistrum

### D1502_01 – Spor dersine yanında getirdiği bir eşyanın adını söyle.
Granice: Öğrencinin spor veya beden eğitimi dersi için spor çantasında taşıdığı giysi ya da malzeme; kırtasiye ve günlük okul eşyaları sayılmaz.
Osnovni popis: Eşofman; Tişört; Şort; Spor ayakkabısı; Çorap; Havlu; Mayo; Şampuan; Deodorant; Terlik; Sweatshirt; Tarak; Saç tokası; Yüzme gözlüğü; Yüzme bonesi
Novi:
1. Spor çantası
2. Su şişesi
3. Matara
4. Yedek tişört
5. Yedek çorap
6. Spor sütyeni
7. Tayt
8. Yağmurluk
9. Rüzgarlık
10. Krampon
11. Futbol topu
12. Bileklik
13. Kafa bandı
14. Sabun
15. Duş jeli
16. Banyo havlusu
17. Diz koruyucu
18. Spor ceket
19. Ayakkabı torbası
20. Yedek ayakkabı
21. Yedek pantolon
22. Güneş kremi
23. Jimnastik ayakkabısı
24. Balet ayakkabısı

### D1506_01 – Çocukken 70'lerden 2000'lere kadar çizgi film dizilerinde izlediğin bir karakteri söyle.
Granice: Sadece animasyon (çizgi film) dizi veya filmlerindeki karakterler sayılır; 1970–2000'li yıllarda çocuk programlarında bölgedeki en az iki ülkede yayınlanmış olmalı; canlı oyuncular, reklam maskotları ve sadece tek bir ülkede bilinen karakterler sayılmaz.
Osnovni popis: Mickey Mouse; Donald Ördek; Tom ve Jerry; Şirinler; Bugs Bunny; Popeye; Scooby-Doo; Winnie the Pooh; Pikachu; Heidi; Asterix; Goku; Tenten; Kaptan Tsubasa; Pumuckl; Yogi Ayı; Tweety; Doraemon; Ninja Kaplumbağalar; Lucky Luke; Arı Maya; Wickie; Sailor Moon
Novi:
1. Pamuk Prenses
2. Sindirella (Cinderella)
3. Pinokyo
4. Bambi
5. Dumbo
6. Simba
7. Peter Pan
8. Alice
9. Pluto
10. Goofy
11. Daffy Duck
12. Porky Pig
13. Silvester
14. Roadrunner (Yol Koşucusu)
15. Wile E. Coyote
16. Pembe Panter
17. Taş Devri (Flintstones)
18. Hızlı Gonzales
19. Garfield
20. Snoopy
21. Alaaddin
22. Pocahontas
23. Herkül
24. Mulan
25. Tarzan
26. Spiderman
27. Batman
28. He-Man
29. Thundercats
30. Voltron
31. Transformers
32. Sevimli Ayıcıklar (Care Bears)
33. Scrooge McDuck (Amca Varyemez)
34. Ariel (Küçük Deniz Kızı)
35. Tom Sawyer
36. Nils Holgersson
37. Calimero
38. Barbapapa
39. Boule et Bill
40. Grendizer (Goldorak)
41. Candy Candy
42. Lady Oscar
43. Kaptan Majid
44. Inspektör Gadget
45. Taz
46. Remi
47. Sandy Bell
48. Sevimli Şirinler

### D1701_01 – Noel ağacına asılan veya etrafına konan süsleri söyle.
Granice: Ağaca asılan ya da ağacın etrafına yerleştirilen süsler sayılır; ağacın kendisi ve altına konan hediyeler sayılmaz.
Osnovni popis: Yıldız; Melek; Cam top; Işık zinciri; Simli saçak; Şeker kamışı; Kar tanesi; Kurdele; Çam kozalağı; Noel Baba figürü; Çan; Cam kuş; Zencefilli kurabiye; Elma
Novi:
1. Mum
2. Işık
3. Tel (Gümüş tel)
4. Tinsel
5. Fındıkkıran
6. Oyuncak asker
7. Ahşap süs
8. Kuş figürü
9. Fiyonk
10. Cam sarkıt
11. Buz sarkıtı
12. Kar küresi
13. Ren geyiği
14. Kardan adam
15. Lolipop
16. Kurabiye
17. Ökseotu
18. Ağaç eteği
19. Noel çorabı
20. Küçük hediye paketi
21. Şeker
22. Çikolata
23. Mini kızak

### D1703_01 – Baharda doğan bir çiftlik veya yaban hayvanı yavrusunu söyle.
Granice: Sayılır: çiftlik ve yaban hayvanlarının özellikle ilkbaharda doğan yavruları. Sayılmaz: yetişkin hayvanlar, hayvan grupları, sesler ve bitkiler.
Osnovni popis: kuzu; civciv; buzağı; oğlak; tay; tavşan yavrusu; ördek yavrusu; kaz yavrusu; domuz yavrusu; geyik yavrusu; tilki yavrusu; kurt yavrusu; kirpi yavrusu; leylek yavrusu; sincap yavrusu
Novi:
1. sıpa (eşek yavrusu)
2. malak (manda yavrusu)
3. piliç
4. hindi yavrusu
5. kuğu yavrusu
6. kırlangıç yavrusu
7. serçe yavrusu
8. kartal yavrusu
9. baykuş yavrusu
10. yaban domuzu yavrusu
11. ayı yavrusu
12. karaca yavrusu
13. vaşak yavrusu
14. kedi yavrusu
15. köpek yavrusu
16. iribaş (kurbağa yavrusu)
17. şahin yavrusu
18. yaban tavşanı yavrusu

### D1706_01 – Sonbaharda ve yağmurlu ya da serin havalarda insanların giydiği bir giysi veya aksesuar söyle.
Granice: Kıyafet ya da aksesuar sayılır (ayakkabı, şapka, eldiven dahil); yiyecekler, yazlık giysiler ve sadece spor ekipmanları sayılmaz.
Osnovni popis: Mont; Kaban; Yağmurluk; Trençkot; Atkı; Bere; Eldiven; Şapka; Kasket; Kazak; Hırka; Süveter; Polar; Rüzgarlık; Kapüşonlu; Fular; Bot; Çizme; Galoş; Panço
Novi:
1. Şemsiye
2. Yağmurluk pantolon
3. Lastik çizme (Yağmur botu)
4. Kovboy botu
5. Eşarp
6. Çoraplı bot
7. Yün çorap
8. Kalın çorap
9. Yün atkı
10. Deri eldiven
11. Deri ceket
12. Kot ceket
13. Bomber ceket
14. Blazer
15. Pardösü
16. Şişme mont
17. Kürk mont
18. Parka
19. Duffle coat
20. Yelek
21. Şişme yelek
22. Boğazlı kazak
23. Triko
24. Uzun kollu tişört
25. Termal içlik
26. Yağmurluk şapka
27. Fötr şapka
28. Kulaklık
29. Kulaklık (kulak koruyucu)
30. Kapüşon
31. Şal
32. Pelerin
33. Kış ayakkabısı
34. Süet bot
35. Chelsea bot
36. Kauçuk bot
37. Eşofman
38. Tayt
39. Kadife pantolon
40. Kot pantolon
41. Gabardin pantolon
42. Pantolon
43. Şemsiye çanta
44. Yağmurluk çanta

### D1801_01 – Söyle: Çizgili forma ile bilinen futbol kulüpleri hangileri?
Granice: Her ülkeden kulüp sayılır, ana forması çizgili olmalı (yatay ya da dikey); geçici, sadece özel maçlar için giyilen çizgili formalar sayılmaz.
Osnovni popis: Beşiktaş; Ajax; Juventus; Athletic Bilbao; Atlético Madrid; Celtic; Newcastle United; Werder Bremen; Club Brugge; Sturm Graz; RC Strasbourg; Willem II; Sparta Rotterdam; Cercle Brugge
Novi:
1. Fenerbahçe
2. Bursaspor
3. Eskişehirspor
4. Kocaelispor
5. Inter (Internazionale)
6. AC Milan (Milan)
7. Atalanta
8. Udinese
9. Cagliari
10. Sunderland
11. Sheffield United
12. Southampton
13. Stoke City
14. West Bromwich Albion (West Brom)
15. Brentford
16. Sporting Gijón
17. Red Star Belgrade (Kızıl Yıldız)
18. Go Ahead Eagles
19. Heracles Almelo
20. FC Groningen
21. Feyenoord

### D1803_01 – Bir futbol stadyumunda görülebilen fiziksel yapıları veya eşyaları söyle.
Granice: Sadece stadyumun yapısı ve sahadaki/sahanın çevresindeki nesneler sayılır (ör. tribün, koltuk, skor tabelası); taraftarların getirdiği eşyalar ve stadyum isimleri sayılmaz.
Osnovni popis: Tribün; Koltuk; Skor tabelası; Çim saha; Kale; Atletizm pisti; Projektör direği; Çatı; Loca; Dev ekran; Basın tribünü; Ayakta tribün; Açılır kapanır çatı; Çim ısıtma sistemi
Novi:
1. Korner bayrağı (Köşe bayrağı)
2. Üst direk (Üst köşe)
3. Kale ağı (Ağ)
4. Santra noktası (Santra)
5. Santra çemberi
6. Ceza sahası
7. Penaltı noktası
8. Yan çizgi
9. Taç çizgisi
10. Kale çizgisi
11. Yedek kulübesi (Yedekler kulübesi)
12. Teknik direktör alanı
13. Soyunma odası
14. Oyuncu tüneli (Tünel)
15. Spiker kabini
16. VIP localar
17. Vip tribünü
18. Kapalı tribün
19. Açık tribün
20. Misafir tribünü (Deplasman tribünü)
21. Ultras tribünü
22. Kordon
23. Güvenlik bariyeri
24. Turnike
25. Giriş kapısı
26. Bilet gişesi
27. Stadyum kafeterya
28. Büfe
29. Tuvalet
30. Aydınlatma
31. Stadyum lambaları
32. Saat
33. Hoparlör
34. Kamera
35. Tv kulesi
36. Yayın kabini
37. Medya merkezi
38. Basın odası
39. VAR odası
40. VAR monitörü
41. Hakem odası
42. Doping kontrol odası
43. Sağlık odası
44. Ambulans
45. Sahadaki reklam panoları (Reklam panosu)
46. LED reklam panosu
47. Bayrak direği
48. Kale arkası perdesi
49. Tribün merdiveni
50. Zemin ısıtma
51. Sulama sistemi
52. Çim sulama
53. Spor müzesi
54. Taraftar mağazası
55. Stadyum müzesi

### D1804_01 – Dünya Kupası finallerinde en az bir maç yapmış bir milli takımın adını söyle.
Granice: Yalnızca erkek A milli takımları sayılır; yalnızca elemelere katılmak, kadın takımları veya kulüp takımları sayılmaz. Tarihî ülkeler (ör. Sovyetler Birliği, Yugoslavya) sayılır, ancak en az bir Dünya Kupası maçı oynamış olmaları gerekir.
Osnovni popis: Brezilya; Arjantin; Almanya; İtalya; Fransa; İspanya; İngiltere; Hollanda; Portekiz; Belçika; Uruguay; Meksika; Türkiye; Avusturya; İsviçre; İsveç; Hırvatistan; Danimarka; Polonya; Japonya; Güney Kore; Kuzey Kore; Suudi Arabistan; İran; Avustralya; Katar; ABD; Kanada; Kosta Rika; Honduras; El Salvador; Panama; Haiti; Trinidad ve Tobago; Kolombiya; Şili; Peru; Paraguay; Ekvador; Bolivya; Kamerun; Nijerya; Gana; Senegal; Fas; Tunus; Cezayir; Mısır; Fildişi Sahili; Güney Afrika; Togo; Kongo Demokratik Cumhuriyeti; Yeni Zelanda; Kuveyt; Irak; İsrail; Rusya; Ukrayna; Sırbistan; Çekya; Macaristan; Romanya; Bulgaristan; Yunanistan; Norveç; İskoçya; Galler; Kuzey İrlanda; İrlanda; Slovakya; Slovenya; Bosna-Hersek; İzlanda; Sovyetler Birliği; Çekoslovakya; Yugoslavya
Novi:
1. Doğu Almanya
2. Hollanda Doğu Hint Adaları
3. Kuba
4. Endonezya
5. Angola
6. Birleşik Arap Emirlikleri
7. Çin
8. Jamaika
9. Karadağ
10. Zaire Milli Takımı

### D1903_01 – Avusturya, Belçika, Almanya, Fransa, Hollanda ve Türkiye'de tanınan bir spor giyim ya da spor ekipmanı markasının adını söyle.
Granice: Sadece markanın adı sayılır (spor giyim veya spor ekipmanı üreten marka); mağaza zincirleri, takımlar, sporcular ve tek bir ürün modeli sayılmaz.
Osnovni popis: Adidas; Nike; Puma; Asics; Reebok; Under Armour; Umbro; Kappa; Lotto; Fila; Hummel; Le Coq Sportif; Salomon; Head; Fischer; Atomic; Rossignol; Jack Wolfskin; Vaude; Mammut; The North Face; Wilson; Babolat; Yonex; Kinetix
Novi:
1. Mizuno
2. Diadora
3. Joma
4. Erima
5. Jako
6. Uhlsport
7. Kipsta
8. Decathlon
9. Quechua
10. New Balance
11. Brooks
12. Saucony
13. On Running (On)
14. Hoka
15. Merrell
16. Columbia
17. Lowa
18. Meindl
19. Hanwag
20. Scarpa
21. Ortovox
22. Schöffel
23. Odlo
24. Falke
25. Sergio Tacchini
26. Ellesse
27. Lacoste
28. Champion
29. Lonsdale
30. Everlast
31. Speedo
32. Arena
33. Beuchat
34. Cressi
35. Scubapro
36. Giant
37. Trek
38. Specialized
39. Cube
40. Cannondale
41. Scott
42. Bianchi
43. Gazelle
44. Batavus
45. Merida
46. Castelli
47. Sidi
48. Uvex
49. Alpina
50. Petzl
51. Deuter
52. Osprey
53. Tatonka
54. Fjällräven
55. Helly Hansen
56. Patagonia
57. Arc'teryx
58. Macron
59. Select
60. Molten
61. Mikasa
62. Spalding
63. Reusch
64. Vans
65. Converse
66. Skechers
67. Hi-Tec
68. Crivit
69. Lescon
70. Slazenger
71. Dunlop
72. Prince
73. Tecnifibre
74. Völkl
75. Blizzard
76. Elan
77. Dynastar
78. Lange
79. Nordica
80. Tecnica
81. Kneissl
82. Stöckli
83. Burton
84. Roxy
85. Quiksilver
86. Billabong
87. Rip Curl
88. O'Neill

### D1904_01 – Simplon bölgesinde tanınan bir koşucu veya sprinter söyle.
Granice: Gerçek atletizm sporcuları, koşu ve sprint dallarında (100 m, 200 m, 400 m, orta ve uzun mesafe, maraton) bölge genelinde tanınmış olmalı; yüzücüler, diğer branşlar, takım sporcuları ve yalnızca tek bir ülkede bilinen isimler sayılmaz.
Osnovni popis: Usain Bolt; Mo Farah; Eliud Kipchoge; Carl Lewis; Fanny Blankers-Koen; Armin Hary; Dafne Schippers; Marie-José Pérec; Dieter Baumann; Sifan Hassan; Katrin Krabbe; Gina Lückenkemper; Christine Arron; Jimmy Vicaut; Kevin Borlée; Ramil Guliyev; Ellen van Langen
Novi:
1. Haile Gebrselassie
2. Paula Radcliffe
3. Kenenisa Bekele
4. Tyson Gay
5. Asafa Powell
6. Justin Gatlin
7. Maurice Greene
8. Ben Johnson
9. Linford Christie
10. Florence Griffith Joyner (Flo-Jo)
11. Marion Jones
12. Shelly-Ann Fraser-Pryce
13. Allyson Felix
14. Wilma Rudolph
15. Jesse Owens
16. Michael Johnson
17. Noah Lyles
18. Christian Coleman
19. Wayde van Niekerk
20. Elvan Abeylegesse
21. Süreyya Ayhan
22. Polat Kemboi Arıkan
23. Yasemin Can
24. Rudolf Harbig
25. Paavo Nurmi
26. Emil Zátopek (Zatopek)
27. Abebe Bikila
28. Lasse Viren
29. Sebastian Coe
30. Steve Ovett
31. Roger Bannister
32. Hicham El Guerrouj
33. Noureddine Morceli
34. Wilson Kipsang
35. Dennis Kimetto
36. Kelvin Kiptum
37. Tirunesh Dibaba
38. Meseret Defar
39. Faith Kipyegon
40. Grete Waitz
41. Ingrid Kristiansen
42. Uta Pippig
43. Marita Koch
44. Renate Stecher
45. Christophe Lemaitre
46. Stéphane Diagana
47. Mehdi Baala
48. Femke Bol
49. Churandy Martina
50. Liemarvin Bonevacia
51. Dina Asher-Smith

### D1905_01 – Takım halinde oynanan bir spor dalının adını söyle.
Granice: Düzenli yarışmaları olan, birden fazla kişiden oluşan takımlarla oynanan sporlar sayılır; raket, sopa veya benzer aletlerle oynanan sporlar (tenis, badminton, kriket, beyzbol vb.) ve tek kişilik sporlar sayılmaz.
Osnovni popis: Futbol; Basketbol; Voleybol; Hentbol; Rugby; Amerikan futbolu; Sutopu; Futsal; Plaj voleybolu; Ultimate frisbee; Yakan top; Kabaddi; Korfbol; Sepak takrav
Novi:
1. Su polosu
2. Netbol
3. Dragon boat
4. Gaelic futbolu
5. Rugby ligi
6. Rugby 7
7. Avustralya futbolu (Australian rules football)
8. Kanada futbolu
9. Sandalye basketbolu
10. Golbol
11. Oturarak voleybol
12. Tchoukball
13. Kin-ball
14. Sualtı ragbisi
15. Sekizli kürek
16. Bayrak yarışı
17. Curling
18. Bobsled
19. Futbol tenisi

### D1906_01 – Tour de France'da yarışmış bir bisikletçi söyle
Granice: Gerçek bir bisikletçi olmalı, en az bir Tour de France etabına katılmış olmalı ve Simplon ülkelerinde tanınan biri olmalı; sadece takım yöneticileri, sponsorlar veya hiç yarışmamış isimler sayılmaz.
Osnovni popis: Eddy Merckx; Bernard Hinault; Jacques Anquetil; Joop Zoetemelk; Jan Ullrich; Lance Armstrong; Greg LeMond; Chris Froome; Bradley Wiggins; Tadej Pogačar; Erik Zabel; Marcel Kittel; Tom Boonen; Wout van Aert; Thomas Voeckler; Bernhard Eisel; Richard Virenque; Laurent Fignon; Johan Museeuw; Rudi Altig
Novi:
1. Miguel Indurain
2. Fausto Coppi
3. Gino Bartali
4. Raymond Poulidor
5. Louison Bobet
6. Lucien Van Impe
7. Federico Bahamontes
8. Charly Gaul
9. Felice Gimondi
10. Sean Kelly
11. Stephen Roche
12. Pedro Delgado
13. Marco Pantani
14. Alberto Contador
15. Andy Schleck
16. Frank Schleck
17. Carlos Sastre
18. Cadel Evans
19. Vincenzo Nibali
20. Geraint Thomas
21. Egan Bernal
22. Jonas Vingegaard
23. Remco Evenepoel
24. Mathieu van der Poel
25. Peter Sagan
26. Mark Cavendish
27. Fabian Cancellara
28. Thor Hushovd
29. Alexander Vinokourov
30. Floyd Landis
31. Bjarne Riis
32. Jens Voigt
33. Andreas Klöden
34. Dietrich Thurau
35. Tony Martin
36. John Degenkolb
37. André Greipel
38. Emanuel Buchmann
39. Nils Politt
40. Pascal Ackermann
41. Jean Robic
42. Octave Lapize
43. Roger Pingeon
44. Bernard Thévenet
45. Freddy Maertens
46. Rik Van Looy
47. Philippe Gilbert
48. Greg Van Avermaet
49. Thomas De Gendt
50. Bauke Mollema
51. Steven Kruijswijk
52. Tom Dumoulin
53. Dylan Groenewegen
54. Fabio Jakobsen
55. Jan Janssen
56. Hennie Kuiper
57. Gerrie Knetemann
58. Steven Rooks
59. Michael Boogerd
60. Robert Gesink
61. Peter Winnen
62. Erik Breukink

### D2001_01 – Doğada yaşayan bir sürüngen veya amfibi türünün adını söyle.
Granice: Sayılır: bölgede serbest yaşayan kurbağa, karakurbağa, semender, triton, yılan, kertenkele ve kaplumbağa türleri. Sayılmaz: hayvanat bahçesindeki, evcil veya yalnızca bölge dışında yaşayan türler.
Osnovni popis: Kurbağa; Karakurbağa; Yeşil kurbağa; Ağaç kurbağası; Semender; Ateş semenderi; Triton; Kertenkele; Duvar kertenkelesi; Engerek; Çayır yılanı; Sazlık kaplumbağası
Novi:
1. Kara semender (Benekli semender)
2. Alp semenderi
3. Küpeli su yılanı
4. Yılan kertenkelesi (Anguis)
5. Yeşil kertenkele
6. Dağ kertenkelesi
7. Çayır kertenkelesi
8. Orman kurbağası
9. Çayır kurbağası
10. Bataklık kurbağası
11. Göl kurbağası
12. Sarı karınlı kurbağa
13. Kırmızı karınlı kurbağa
14. Sivri burunlu kurbağa
15. Çukur kurbağası
16. Hardun
17. Akdeniz kaplumbağası
18. Kara kaplumbağası
19. Tosbağa
20. Mavi semender
21. Sarı yılan
22. Çizgili yılan
23. Kör yılan
24. Çıtlık yılan
25. Sürüngen kertenkele
26. Alaca yılan
27. Kara yılan
28. Kum kertenkelesi
29. Balkan semenderi
30. Kaya kertenkelesi
31. Anadolu kertenkelesi
32. Kızıl kurbağa

### D2002_01 – Büyük ya da dev boylu olarak bilinen bir köpek ırkının adını söyle.
Granice: Büyük veya çok büyük boylu olduğu bilinen her köpek ırkı sayılır; küçük ve orta boy ırklar sayılmaz.
Osnovni popis: Bernhardiner; Alman Dogu; Mastiff; Newfoundland; Kangal; Rottweiler; Leonberger; Bordo Dogu; Irish Wolfhound; Bullmastiff; Pireneler Dağ Köpeği; Kuvasz; Komondor; Hovawart
Novi:
1. Alaskan Malamute
2. Siberian Husky (Husky)
3. Samoyed
4. Akbaş
5. Tibet Mastiff
6. Cane Corso
7. Dogo Argentino
8. Presa Canario
9. Fila Brasileiro
10. Boerboel
11. Alman Boksör (Boxer)
12. Büyük İsviçre Dağ Köpeği
13. Berner Sennenhund (Bernese Dağ Köpeği)
14. Rodezya Aslan Köpeği (Rhodesian Ridgeback)
15. Deerhound
16. Borzoi (Rus Tazısı)
17. Afgan Tazısı
18. Greyhound
19. Napoliten Mastino (Neapolitan Mastiff)
20. Bloodhound
21. Weimaraner
22. Chow Chow
23. Akita
24. Orta Asya Çoban Köpeği (Alabai)
25. Kafkas Çoban Köpeği
26. Šarplaninac (Sharplaninac)
27. Maremma
28. Bouvier des Flandres
29. Beauceron
30. Dobermann
31. Alman Çoban Köpeği
32. Golden Retriever
33. Labrador Retriever
34. Pyrenean Mastiff
35. Tornjak

### D2005_01 – Sokan veya ısıran bir böcek ya da küçük hayvan adını söyle.
Granice: Sokan veya ısıran böcekler ve diğer küçük canlılar (örneğin akrep, kırkayak, kene) sayılır; memeli hayvanlar, yılanlar ve bitkiler sayılmaz.
Osnovni popis: Bal arısı; Eşek arısı; Yaban arısı; Sivrisinek; Karınca; Kene; Pire; Tahtakurusu; Akrep; At sineği; Bit; Kırkayak; Tatarcık
Novi:
1. Örümcek
2. Kara dul
3. Haç örümceği
4. Çıyan
5. Kızıl karınca
6. Ateş karıncası
7. Sinek
8. Karakurt
9. Denizanası
10. Deniz kestanesi
11. Uyuz akarı
12. Tarantula
13. Kızıl yaban arısı
14. Toprak arısı
15. Duvar arısı
16. Ağustos böceği
17. Orman karıncası
18. Tavşan sineği
19. Hamamböceği

### D2006_01 – Bir kedi ırkını söyle.
Granice: Herhangi bir tanınmış kedi ırkı sayılır; renkler, tüy desenleri, melez ve sokak kedileri sayılmaz.
Osnovni popis: Van kedisi; Ankara kedisi; Siyam kedisi; Pers kedisi; Maine Coon; Ragdoll; British Shorthair; Scottish Fold; Sfenks; Bengal kedisi; Norveç orman kedisi; Sibirya kedisi; Rus mavisi; Abesin kedisi; Birman kedisi; Burma kedisi; Himalaya kedisi; Chartreux; Manx; Devon Rex; Cornish Rex; Ekzotik kısa tüylü; Savannah; Sokoke; Somali; Balinese; Ocicat; Tonkinese
Novi:
1. Mısır Mau (Egyptian Mau)
2. Selkirk Rex
3. LaPerm
4. American Shorthair
5. American Curl
6. Amerikan Bobtail
7. Japanese Bobtail
8. Korat
9. Singapura
10. Havana Brown
11. Munchkin
12. Snowshoe
13. Oriental Shorthair
14. Peterbald
15. Donskoy
16. Pixie-bob
17. Chausie
18. Ragamuffin
19. Nebelung
20. Neva Masquerade
21. Burmilla
22. Bombay
23. British Longhair
24. Scottish Straight
25. Kurilian Bobtail
26. Cymric
27. Toyger

### D2102_01 – Bir çiçekçide buket için satılan bir kesme çiçek türünü söyle.
Granice: Sadece çiçekçilerin kesme çiçek olarak sattığı türler sayılır; saksıda satılan bitkiler ve kendiliğinden yetişen kır çiçekleri sayılmaz.
Osnovni popis: Gül; Lale; Karanfil; Orkide; Zambak; Gerbera; Ayçiçeği; Kasımpatı; Sümbül; Gladiol; Aster; Frezya; Lisyantus; Kalla; Antoryum
Novi:
1. Nergis
2. Papatya
3. Şakayık
4. Leylak
5. Mimoza
6. Şebboy
7. Ranunkulus
8. Anemon
9. Eustoma
10. Alstroemeria (Peru zambağı)
11. Gypsophila (Cipso)
12. Hortensia (Ortanca)
13. Delphinium
14. Lavanta
15. Okaliptüs
16. Protea
17. Limonyum
18. İris (Süsen)
19. Aslanağzı
20. Zinnia
21. Celosia
22. Sümbülteber
23. Kamelya

### D2104_01 – Evde, odada saksıda yetiştirilen bir ev bitkisi söyle.
Granice: Sadece evin içinde saksıda tutulan yeşil bitkiler sayılır; balkon ve bahçe bitkileri ile kaktüs ve sukulentler sayılmaz.
Osnovni popis: Orkide; Monstera; Kauçuk ağacı; Pothos; Filodendron; Barış zambağı; Afrika menekşesi; Begonya; Dracaena; Kentia palmiyesi
Novi:
1. Ficus (Benjamin incir; Süs inciri; Ficus benjamina)
2. Eğreltiotu (Boston eğreltiotu; Nephrolepis)
3. Areka palmiyesi (Areka; Bambu palmiyesi)
4. Yuka (Yucca; Palmiye zambağı)
5. Zamioculcas (ZZ bitkisi; Zamia; Para çiçeği)
6. Aglaonema (Çin herdemyeşili)
7. Antoryum (Anthurium; Flamingo çiçeği)
8. Kalatya (Calathea; Calatea)
9. Maranta (Dua eden bitki; Marantha)
10. Telgraf çiçeği (Tradescantia; Zebrina; Telgraf bitkisi)
11. Hoya (Mum çiçeği; Balmumu çiçeği)
12. Sarmaşık (Hedera; Süs sarmaşığı; English ivy)
13. Difenbakya (Dieffenbachia; Zehirli yaprak)
14. Fittonya (Fittonia; Mozaik bitkisi)
15. Peperomya (Peperomia)
16. Çiçek hanım (Kurdele çiçeği; Chlorophytum; Örümcek bitkisi)
17. Siklamen (Cyclamen)
18. Gloksinya (Gloxinia)
19. Bromelya (Bromeliad)
20. Gardenya (Gardenia)
21. Keman yapraklı incir (Ficus lyrata; Fiddle leaf fig)
22. Şeflera (Schefflera; Şemsiye ağacı)
23. Kroton (Croton; Codiaeum)
24. Alokazya (Alocasia; Fil kulağı)
25. Kolokazya (Colocasia)
26. Aspidistra (Dökme demir bitkisi)
27. Asparagus (Kuşkonmaz eğreltisi; Asparagus fern)
28. Singonyum (Syngonium; Ok başı bitkisi)
29. Çin gülü (Hibiskus; Hibiscus)
30. Küstüm çiçeği (Mimosa pudica; Utangaç bitki)
31. Venüs sinekkapan (Sinekkapan; Dionaea)
32. Pilea (Çin para bitkisi; Pilea peperomioides; Ufo bitkisi)
33. Para ağacı (Pachira; Pachira aquatica)
34. Şans bambusu (Lucky bamboo; Dracaena sanderiana)
35. Cennet kuşu (Strelitzia; Strelitzya)
36. Azalya (Azalea)
37. Fuşya (Küpe çiçeği; Fuchsia)
38. Papirüs (Cyperus; Şemsiye bitkisi)
39. Rhapis (Hanım palmiyesi; Lady palm)
40. Chamaedorea (Salon palmiyesi)
41. Streptokarpus (Streptocarpus)
42. Tillandsia (Hava bitkisi)

### D2105_01 – Yemek olarak yetiştirilen bir baklagil ya da yağlı tohumlu bitkinin adını söyle.
Granice: Tahıllar (buğday, arpa, mısır, pirinç vb.) sayılmaz; baklagiller ve yemek ya da yağ için yetiştirilen tohum bitkileri sayılır, bitkinin veya ürününün adı kabul edilir.
Osnovni popis: mercimek; nohut; fasulye; bezelye; bakla; soya; ayçiçeği; susam; yer fıstığı; keten; kanola; haşhaş; barbunya; börülce; lupin
Novi:
1. aspir (yalancı safran; aspir tohumu)
2. hardal (hardal tohumu)
3. hint yağı bitkisi (hint keneviri; ricinus)
4. kenevir (kendir; kenevir tohumu)
5. mürdümük
6. fiğ
7. burçak
8. maş fasulyesi (mung fasulyesi)
9. adzuki fasulyesi
10. taze fasulye (yeşil fasulye; çalı fasulyesi)
11. edamame
12. çemen (çemen otu; boy otu)
13. keçiboynuzu (harnup)
14. çörek otu
15. kabak çekirdeği (yağlı kabak)
16. çiya tohumu (chia)
17. kamelina (camelina)
18. demirhindi (tamarind)
19. pinto fasulyesi
20. şeker bezelyesi
21. ak fasulye

### D2301_01 – Söyle, Avusturya, Belçika, Almanya, Fransa, Hollanda veya Türkiye'de bir kral, imparator, sultan, prens ya da dükün yaşadığı (eski veya bugünkü) bir saray ya da konutu.
Granice: Sayılır: Bu ülkelerdeki hükümdar ailelerinin saray ve konutları. Sayılmaz: Yalnızca hükümdar olmayan soyluların konakları, kiliseler ve modern devlet binaları.
Osnovni popis: Schönbrunn Sarayı; Hofburg; Versay Sarayı; Topkapı Sarayı; Dolmabahçe Sarayı; Neuschwanstein Kalesi; Sanssouci Sarayı; Charlottenburg Sarayı; Nymphenburg Sarayı; Laeken Kraliyet Sarayı; Huis ten Bosch Sarayı; Fontainebleau Sarayı; Chambord Şatosu; Yıldız Sarayı; Beylerbeyi Sarayı; Herrenchiemsee Sarayı; Malmaison Şatosu; Ludwigsburg Sarayı; Het Loo Sarayı
Novi:
1. Belvedere Sarayı (Schloss Belvedere; Belvedere)
2. Hofburg Innsbruck (Innsbruck İmparatorluk Sarayı)
3. Ambras Kalesi (Schloss Ambras)
4. Laxenburg Sarayı (Schloss Laxenburg)
5. Eckartsau Sarayı (Schloss Eckartsau)
6. Esterházy Sarayı (Eisenstadt Sarayı)
7. Hellbrunn Sarayı (Schloss Hellbrunn)
8. Mirabell Sarayı (Schloss Mirabell)
9. Salzburg Residenz (Residenz Salzburg)
10. Artstetten Kalesi (Schloss Artstetten)
11. Hermesvilla
12. Brüksel Kraliyet Sarayı (Palais Royal; Koninklijk Paleis Brussel)
13. Belvedere Kalesi Brüksel (Château du Belvédère)
14. Ciergnon Şatosu (Château de Ciergnon)
15. Stuyvenberg Şatosu (Stuyvenberg Kalesi)
16. Prinsenhof Brugge (Prinsenhof)
17. Münih Rezidansı (Residenz München; Münchner Residenz)
18. Linderhof Sarayı (Schloss Linderhof)
19. Hohenschwangau Sarayı (Schloss Hohenschwangau)
20. Würzburg Rezidansı (Würzburger Residenz)
21. Dresden Rezidans Sarayı (Dresdner Residenzschloss)
22. Herrenhausen Sarayı (Schloss Herrenhausen)
23. Heidelberg Sarayı (Heidelberger Schloss; Heidelberg Kalesi)
24. Schwerin Sarayı (Schweriner Schloss)
25. Sigmaringen Sarayı (Schloss Sigmaringen)
26. Hohenzollern Kalesi (Burg Hohenzollern)
27. Cecilienhof Sarayı (Schloss Cecilienhof)
28. Yeni Saray Potsdam (Neues Palais)
29. Berlin Şehir Sarayı (Berliner Stadtschloss; Berlin Sarayı)
30. Benrath Sarayı (Schloss Benrath)
31. Augustusburg Sarayı (Schloss Augustusburg; Brühl Sarayı)
32. Wilhelmshöhe Sarayı (Schloss Wilhelmshöhe; Kassel Wilhelmshöhe)
33. Stuttgart Yeni Saray (Neues Schloss Stuttgart)
34. Karlsruhe Sarayı (Schloss Karlsruhe)
35. Mannheim Sarayı (Mannheimer Schloss)
36. Schleißheim Sarayı (Schloss Schleißheim)
37. Schwetzingen Sarayı (Schloss Schwetzingen)
38. Moritzburg Sarayı (Schloss Moritzburg)
39. Pillnitz Sarayı (Schloss Pillnitz)
40. Glienicke Sarayı (Schloss Glienicke)
41. Babelsberg Sarayı (Schloss Babelsberg)
42. Friedrichshof Sarayı (Schloss Friedrichshof)
43. Bückeburg Sarayı (Schloss Bückeburg)
44. Arolsen Sarayı (Schloss Arolsen)
45. Detmold Sarayı (Schloss Detmold)
46. Thurn und Taxis Sarayı (Schloss St. Emmeram)
47. Rheinsberg Sarayı (Schloss Rheinsberg)
48. Ludwigslust Sarayı (Schloss Ludwigslust)
49. Wartburg Kalesi (Wartburg)
50. Louvre Sarayı (Louvre; Palais du Louvre)
51. Tuileries Sarayı (Palais des Tuileries)
52. Saint-Cloud Sarayı (Château de Saint-Cloud)
53. Compiègne Sarayı (Château de Compiègne)
54. Blois Şatosu (Château de Blois)
55. Amboise Şatosu (Château d'Amboise)
56. Chenonceau Şatosu (Château de Chenonceau)
57. Vincennes Şatosu (Château de Vincennes)
58. Saint-Germain-en-Laye Şatosu (Château de Saint-Germain-en-Laye)
59. Büyük Trianon (Grand Trianon)
60. Küçük Trianon (Petit Trianon)
61. Pau Şatosu (Château de Pau)
62. Chantilly Şatosu (Château de Chantilly)
63. Rambouillet Şatosu (Château de Rambouillet)
64. Luxembourg Sarayı (Palais du Luxembourg)
65. Villers-Cotterêts Şatosu (Château de Villers-Cotterêts)
66. Dijon Dükler Sarayı (Palais des ducs de Bourgogne)
67. Nancy Dükler Sarayı (Palais ducal de Nancy)
68. Lunéville Şatosu (Château de Lunéville)
69. Meudon Şatosu (Château de Meudon)
70. Noordeinde Sarayı (Paleis Noordeinde)
71. Amsterdam Kraliyet Sarayı (Koninklijk Paleis Amsterdam; Paleis op de Dam)
72. Soestdijk Sarayı (Paleis Soestdijk)
73. Lange Voorhout Sarayı (Paleis Lange Voorhout)
74. Huis Doorn (Doorn Kalesi)
75. Binnenhof
76. Prinsenhof Delft
77. Çırağan Sarayı
78. Küçüksu Kasrı
79. Aynalıkavak Kasrı
80. Ihlamur Kasrı
81. Edirne Sarayı (Edirne Yeni Sarayı; Saray-ı Cedid-i Amire)
82. Eski Saray (Beyazıt Eski Sarayı)
83. Hidiv Kasrı
84. Adile Sultan Sarayı
85. Şale Köşkü
86. Harem (Topkapı Haremi)
87. Beşiktaş Sahil Sarayı
88. Blachernae Sarayı (Blahernai Sarayı)
89. Büyük Saray İstanbul (Bukoleon Sarayı)
90. Kuruçeşme Sarayı
91. Sadabad Köşkü (Kağıthane Sadabad)

### D2303_01 – Resmi bir makamın kişiye verdiği bir belgenin adını söyle.
Granice: Devlet dairesi, belediye, polis, konsolosluk, nüfus veya tapu dairesi gibi bir makamın düzenleyip kişiye verdiği belge, izin ya da kart sayılır; özel şirketlerin belgeleri, banka kartları, biletler ve okul diplomaları sayılmaz.
Osnovni popis: Pasaport; Kimlik kartı; Ehliyet; Vize; Oturma izni; Çalışma izni; Doğum belgesi; Evlilik cüzdanı; Araç ruhsatı; Tapu; İkamet belgesi; Vatandaşlık belgesi; Seyahat belgesi
Novi:
1. Ölüm belgesi (Ölüm raporu)
2. Adli sicil kaydı (Sabıka kaydı; Sabıka belgesi)
3. Silah ruhsatı (Silah taşıma ruhsatı)
4. Av ruhsatı (Avcılık belgesi)
5. İşyeri açma ruhsatı (İşletme ruhsatı)
6. Yapı ruhsatı (İnşaat ruhsatı)
7. İskan belgesi (Yapı kullanma izin belgesi)
8. Vergi levhası
9. Nüfus kayıt örneği (Vukuatlı nüfus kayıt örneği)
10. Aile cüzdanı
11. Mavi kart
12. Geçici koruma kimlik belgesi (Geçici koruma kimlik kartı)
13. Mülteci kimlik belgesi (Sığınmacı belgesi)
14. Askerlik terhis belgesi (Terhis belgesi)
15. Engelli kimlik kartı (Engelli kartı)
16. Seçmen kartı
17. Sosyal güvenlik kartı (SGK kartı)
18. Geçici pasaport (Acil durum pasaportu)
19. Hususi pasaport (Yeşil pasaport)
20. Diplomatik pasaport (Bordo pasaport)
21. Hizmet pasaportu (Gri pasaport)
22. Oturma kartı (Oturum kartı)
23. Boşanma kararı (Boşanma belgesi)
24. Veraset ilamı (Mirasçılık belgesi)
25. Apostil
26. Geçici kimlik belgesi (Geçici nüfus cüzdanı)
27. Alkol satış izni (Alkollü içki satış belgesi)
28. Park izni (Engelli park kartı)
29. Askerlik yoklama belgesi
30. Vergi kimlik numarası belgesi (Vergi numarası belgesi)

### D2402_01 – Say, Simplon bölgesinde tanınan gazete ve dergi adlarını.
Granice: Yalnızca gazete ve dergilerin adları sayılır; web siteleri, TV kanalları, muhabirler ve tek tek haber başlıkları sayılmaz.
Osnovni popis: Der Spiegel; Bild; Hürriyet; Die Zeit; Le Monde; Le Figaro; Kronen Zeitung; Frankfurter Allgemeine Zeitung; Stern; Cumhuriyet; Süddeutsche Zeitung; De Telegraaf; Der Standard; Libération; Le Parisien; Le Soir; Die Welt; Focus; Brigitte; Paris Match; Elle; Charlie Hebdo; Sabah; Sözcü; Milliyet; Le Point; L'Express; NRC Handelsblad; De Volkskrant; De Standaard; Algemeen Dagblad; Het Parool; Trouw; Vrij Nederland; Knack; Humo; Profil; Kurier; Die Presse; Frankfurter Rundschau; Der Tagesspiegel; Le Canard enchaîné; Falter
Novi:
1. Posta
2. Habertürk
3. Yeni Şafak
4. Akşam
5. Takvim
6. Türkiye
7. Star
8. Yeni Akit
9. Karar
10. BirGün (Birgün)
11. Evrensel
12. Dünya
13. Vatan
14. Yeni Asır
15. Fanatik
16. Fotomaç
17. Aydınlık
18. Yeni Çağ
19. Günaydın
20. Tercüman
21. Radikal
22. Zaman
23. Bugün
24. Hürriyet Daily News
25. Daily Sabah
26. Penguen
27. LeMan
28. Gırgır
29. Uykusuz
30. Tempo
31. Ekonomist
32. Atlas
33. Bilim ve Teknik
34. National Geographic Türkiye
35. Cosmopolitan
36. GQ
37. Vogue
38. Elele
39. Hayat
40. Newsweek Türkiye
41. Agos
42. Şalom
43. Handelsblatt
44. taz (Die Tageszeitung)
45. Bild am Sonntag
46. Berliner Zeitung
47. B.Z.
48. Berliner Morgenpost
49. Hamburger Abendblatt
50. Rheinische Post
51. WAZ (Westdeutsche Allgemeine Zeitung)
52. Kölner Stadt-Anzeiger
53. Münchner Merkur
54. Abendzeitung
55. Stuttgarter Zeitung
56. Stuttgarter Nachrichten
57. Sächsische Zeitung
58. Weser-Kurier
59. Hannoversche Allgemeine Zeitung
60. Junge Welt
61. Neues Deutschland
62. Welt am Sonntag
63. Der Freitag
64. Capital
65. Manager Magazin
66. WirtschaftsWoche
67. Cicero
68. Emma
69. Bunte
70. Gala
71. Bravo
72. Auto Bild
73. Kicker
74. Sport Bild
75. Computer Bild
76. GEO
77. P.M.
78. Eulenspiegel
79. Titanic
80. Hörzu
81. Apotheken Umschau
82. Schöner Wohnen
83. Landlust
84. Playboy
85. Men's Health
86. brand eins
87. Mosaik
88. Rheinpfalz (Die Rheinpfalz)
89. Schwäbische Zeitung
90. Badische Zeitung
91. Augsburger Allgemeine
92. Nürnberger Nachrichten
93. Neue Westfälische
94. Ruhr Nachrichten
95. Freie Presse
96. Leipziger Volkszeitung
97. Mitteldeutsche Zeitung
98. Märkische Allgemeine
99. Ostsee-Zeitung
100. Thüringer Allgemeine
101. Heute
102. Österreich
103. Salzburger Nachrichten
104. Kleine Zeitung
105. Tiroler Tageszeitung
106. Oberösterreichische Nachrichten
107. Vorarlberger Nachrichten
108. Wiener Zeitung
109. Die Furche
110. News
111. Trend
112. Format
113. De Morgen
114. Het Laatste Nieuws
115. Het Nieuwsblad (Nieuwsblad)
116. Gazet van Antwerpen
117. Het Belang van Limburg
118. De Tijd
119. La Libre Belgique
120. La Dernière Heure
121. Le Vif
122. Sudinfo
123. La Meuse
124. L'Echo
125. Grenz-Echo
126. Panorama
127. Dag Allemaal
128. Flair
129. Ciné Télé Revue
130. Moustique
131. Trends
132. Spirou
133. Tintin
134. La Croix
135. L'Humanité
136. Les Échos
137. L'Équipe
138. Aujourd'hui en France
139. 20 Minutes
140. Ouest-France
141. Sud Ouest
142. La Dépêche du Midi
143. La Voix du Nord
144. Le Progrès
145. Le Dauphiné libéré
146. Midi Libre
147. Nice-Matin
148. La Provence
149. Dernières Nouvelles d'Alsace
150. Le Télégramme
151. L'Est républicain
152. Marianne
153. L'Obs (Le Nouvel Observateur)
154. Courrier international
155. Télérama
156. Marie Claire
157. Madame Figaro
158. Vogue Paris
159. Closer
160. Voici
161. Gala France
162. Grazia
163. Science & Vie
164. Sciences et Avenir
165. Challenges
166. Le Monde diplomatique
167. Le Journal du dimanche
168. Valeurs actuelles
169. Causeur
170. Pilote
171. Rock & Folk
172. Les Inrockuptibles
173. Cahiers du cinéma
174. Première
175. Télé 7 jours
176. Télé Loisirs
177. Femme actuelle
178. Que choisir
179. 60 millions de consommateurs
180. Het Financieele Dagblad
181. Metro
182. De Limburger
183. Dagblad van het Noorden
184. Leeuwarder Courant
185. Eindhovens Dagblad
186. Brabants Dagblad
187. De Gelderlander
188. Noordhollands Dagblad
189. Leidsch Dagblad
190. Reformatorisch Dagblad
191. Nederlands Dagblad
192. Elsevier
193. De Groene Amsterdammer
194. Quote
195. Margriet
196. Libelle
197. Viva
198. Linda
199. Privé
200. Veronica Magazine
201. Donald Duck
202. Eppo

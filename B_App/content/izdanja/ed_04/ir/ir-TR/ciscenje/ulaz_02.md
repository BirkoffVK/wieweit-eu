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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\ciscenje\izlaz_02.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0705_02 – Şirketlerin veya kişilerin iş ve ticarette kullandığı bir belgenin ya da formun adını söyle.
Granice: Ticari işlerde, satışta, sözleşmede veya idari işlerde kullanılan resmi ya da yaygın belgeler sayılır; ofis eşyaları ve finans mesleklerine ait şeyler sayılmaz.
Osnovni popis: Fatura; Sözleşme; Teklif; Makbuz; Sipariş; Özgeçmiş; Sigorta poliçesi; Vergi beyannamesi; Garanti belgesi; Teminat mektubu; Proforma fatura; İrsaliye
Novi:
1. İhale şartnamesi
2. Teklif mektubu
3. Teklif formu
4. Sipariş formu
5. Sipariş onayı
6. Satış sözleşmesi
7. Kira sözleşmesi
8. İş sözleşmesi
9. Hizmet sözleşmesi
10. Ortaklık sözleşmesi
11. Gizlilik sözleşmesi
12. Vekaletname
13. İmza sirküleri
14. Ticaret sicil gazetesi
15. Vergi levhası
16. Faaliyet belgesi
17. Referans mektubu
18. Niyet mektubu
19. Teslim tutanağı
20. Teslimat belgesi
21. Sevk irsaliyesi
22. Gümrük beyannamesi
23. Konşimento
24. Menşe şahadetnamesi
25. Ihracat belgesi
26. Fiyat listesi
27. Ürün kataloğu
28. Satın alma talebi
29. Satın alma siparişi
30. Gider pusulası
31. Serbest meslek makbuzu
32. Müstahsil makbuzu
33. E-fatura
34. E-arşiv fatura
35. E-irsaliye
36. Perakende satış fişi
37. Yazar kasa fişi (Fiş)
38. İşe giriş bildirgesi
39. Hizmet belgesi
40. İhtarname
41. İtiraz dilekçesi
42. Dilekçe
43. Başvuru formu
44. Bildirim formu
45. Beyanname
46. KDV beyannamesi
47. Muhtasar beyanname
48. SGK bildirgesi
49. Toplantı tutanağı
50. Yönetim kurulu kararı
51. Esas sözleşme
52. Şirket kuruluş sözleşmesi
53. Ruhsat
54. İşyeri açma ruhsatı
55. Oda kayıt belgesi
56. Apostil
57. Noter onayı

### K0706_02 – Bir bilgisayar dosya türü veya dosya uzantısı söyle.
Granice: Belge, resim, ses, video, arşiv veya program dosyalarının yaygın türleri ve uzantıları. Programlama dilleri ve sistem dosyaları hariç.
Osnovni popis: PDF; JPG; PNG; MP3; MP4; DOCX; ZIP; XLSX; PPTX; TXT; GIF; EXE; RAR; HTML; CSV; WAV; AVI; MOV; ISO; PSD; SVG; BMP; TIFF; 7Z; MKV; EPUB; JSON; XML; DWG
Novi:
1. WebP
2. HEIC
3. RAW
4. ODT
5. ODS
6. ODP
7. RTF
8. EPS
9. AI
10. INDD
11. ICO
12. FLAC
13. AAC
14. OGG
15. WMA
16. M4A
17. MID (MIDI)
18. WEBM
19. FLV
20. WMV
21. MPEG (MPG)
22. TAR
23. GZ
24. DMG
25. APK
26. MSI
27. JAR
28. VCF
29. ICS
30. EML
31. TORRENT

### K0801_01 – Mikrodalga fırında ısıtılabilen ya da pişirilebilen bir yiyecek veya içecek söyle.
Granice: Sadece yiyecek ve içecekler sayılır; kaplar, tabaklar ve cihazlar sayılmaz.
Osnovni popis: Çorba; Pilav; Patlamış mısır; Patates; Süt; Çay; Kahve; Makarna; Pizza; Tavuk; Sebze; Çikolata; Ekmek; Balık; Lazanya; Omlet; Kakao; Tereyağı; Bebek maması
Novi:
1. Yulaf lapası (Yulaf ezmesi)
2. Hazır yemek
3. Dondurulmuş pizza
4. Patates püresi
5. Sütlaç
6. Puding
7. Kek
8. Muffin
9. Kurabiye
10. Poğaça
11. Börek
12. Pide
13. Lahmacun
14. Tost
15. Sandviç
16. Hamburger
17. Döner
18. Mantı
19. Dolma
20. Sarma
21. Köfte
22. Sosis
23. Peynir
24. Jambon
25. Sıcak çikolata
26. Ihlamur
27. Salep
28. Sıcak şarap (Glühwein)
29. Kakaolu süt
30. Mercimek çorbası
31. Domates çorbası
32. Sebze çorbası
33. Tavuk çorbası
34. Fasulye
35. Nohut
36. Mercimek
37. Kuskus
38. Mısır
39. Bezelye
40. Havuç
41. Brokoli
42. Ispanak
43. Karnabahar
44. Patlıcan
45. Kıyma
46. Biftek
47. Mantar
48. Konserve
49. Bal
50. Cappuccino
51. Latte

### K0801_02 – Simplon genelinde satılan bir ev aletleri markası söyle.
Granice: Sadece cihaz markaları sayılır (ör. ocak, buzdolabı, süpürge); mağaza ya da zincir adları sayılmaz.
Osnovni popis: Bosch; Siemens; Philips; Braun; Dyson; Samsung; LG; Miele; Tefal; Electrolux; AEG; Whirlpool; Beko; De'Longhi; Nespresso; Moulinex; Rowenta; Krups; Smeg; Arçelik; Kenwood; KitchenAid; Russell Hobbs; Gorenje; Severin
Novi:
1. Vestel
2. Arzum
3. Grundig
4. Zanussi
5. Candy
6. Hoover
7. Bauknecht
8. Liebherr
9. Vorwerk
10. Thermomix
11. Kärcher
12. Singer
13. Indesit
14. Ariston
15. Neff
16. Gaggenau
17. Profilo
18. Altus
19. Karaca
20. Sinbo
21. Sencor
22. Magimix
23. Dualit
24. Bomann
25. Clatronic
26. Taurus
27. Tristar
28. Inventum
29. Atag
30. Brandt
31. Haier
32. Hisense
33. Sharp
34. Panasonic
35. Xiaomi
36. Roborock
37. iRobot
38. Sage
39. Ninja
40. Fagor
41. Cecotec
42. Daewoo
43. Fakir
44. Regal
45. Goldmaster
46. Simfer

### K0802_01 – Tavada pişirilen bir yiyecek söyle.
Granice: Sadece yiyecek adları, tam tarifler değil; tavada kızartılan veya pişirilen yiyecekler.
Osnovni popis: Yumurta; Köfte; Patates; Pirzola; Tavuk but; Dana biftek; Sucuk; Sosis; Karides; Mantar; Kabak; Patlıcan; Biber; Soğan; Tost; Pankek; Hellim; Gözleme; Kalamar; Tofu; Ispanak; Muz
Novi:
1. Menemen
2. Balık
3. Somon
4. Hamsi
5. Levrek
6. Çupra
7. Şnitzel
8. Pastırma
9. Bacon
10. Kavurma
11. Kuşbaşı et
12. Tavuk göğsü
13. Tavuk kanat
14. Çıtır tavuk
15. Antrikot
16. Bonfile
17. Ciğer
18. Tavuk ciğeri
19. Mücver
20. Hamburger köftesi
21. Röşti
22. Poffertjes
23. Kaiserschmarrn
24. Fransız tostu
25. Croque monsieur
26. Quesadilla
27. Tortilla
28. Falafel
29. Börek
30. Sigara böreği
31. Midye tava
32. Ahtapot
33. Ton balığı
34. Sebze sote
35. Mantar sote
36. Tavuk sote
37. Sucuklu yumurta
38. Pastırmalı yumurta
39. Kıymalı yumurta
40. Brokoli
41. Pırasa
42. Havuç

### K0802_02 – Kaynar suda pişirilen bir yiyecek söyle.
Granice: Sadece yiyecek adları, tam tarifler ve çorbalar değil; suda haşlanan veya kaynatılan yiyecekler.
Osnovni popis: Makarna; Pirinç; Patates; Yumurta; Sosis; Tavuk; Brokoli; Karnabahar; Havuç; Mısır; Fasulye; Mercimek; Nohut; Kuskus; Mantı; Bezelye; Pırasa; Ispanak; Ravioli; Knödel; Kestane
Novi:
1. Erişte
2. Bulgur
3. Noodle
4. Gnocchi
5. Tortellini
6. Pancar
7. Kereviz
8. Lahana
9. Kuşkonmaz
10. Enginar
11. Bamya
12. Karides
13. Istakoz
14. Yengeç
15. Midye
16. Kerevit
17. Bratwurst
18. Frankfurter sosis
19. Beyaz sosis
20. Dana eti
21. Kuzu eti
22. Et
23. Kuru fasulye
24. Barbunya
25. Börülce
26. Bakla
27. Pelmeni
28. Spätzle
29. Dumpling
30. Gyoza
31. Mısır koçanı
32. Brüksel lahanası
33. Tatlı patates
34. Basmati pirinç
35. Kinoa
36. Işkembe
37. Paça
38. Şalgam

### K0804_01 – Yatak odasında bulunan bir mobilya veya yatak takımı parçası söyle.
Granice: Sadece yatak odasında bulunan eşyalar sayılır (mobilya ya da yatak takımı); banyo, mutfak veya oturma odası eşyaları sayılmaz.
Osnovni popis: Yatak; Gardırop; Komodin; Şifonyer; Yorgan; Nevresim; Çarşaf; Yastık; Battaniye; Şilte; Baza; Yastık kılıfı
Novi:
1. Çift kişilik yatak
2. Tek kişilik yatak
3. Ranza
4. Yatak başlığı
5. Yatak örtüsü
6. Yatak koruyucu
7. Alez
8. Pike
9. Sandık
10. Makyaj masası
11. Tuvalet masası
12. Dresuar
13. Portmanto
14. Puf
15. Ayakucu bankı
16. Gece lambası
17. Abajur
18. Çalar saat
19. Uyku maskesi
20. Perde
21. Halı
22. Beşik
23. Lastikli çarşaf
24. Kuş tüyü yorgan
25. Elyaf yorgan
26. Yün battaniye
27. Sürgülü dolap
28. Kapaklı baza
29. Boy aynası
30. Gece masası

### K0804_02 – Evi süslemek için duvara asılan veya rafa ya da masaya konan bir dekoratif eşya söyle.
Granice: Sadece süs amaçlı nesneler sayılır; mobilya, lamba ve günlük kullanım eşyaları sayılmaz.
Osnovni popis: Tablo; Ayna; Duvar saati; Vazo; Biblo; Fotoğraf çerçevesi; Yapay çiçek; Şamdan; Kilim; Makrome; Dream catcher
Novi:
1. Poster
2. Heykel
3. Mum
4. Duvar tabağı
5. Goblen
6. Kanvas tablo
7. Terrarium
8. Dekoratif kutu
9. Fener
10. Nazar boncuğu
11. Seramik obje
12. Porselen figürin
13. Kristal
14. Kuru çiçek
15. Çelenk
16. Kum saati
17. Dünya küresi
18. Hat levha
19. Levha
20. Ebru
21. Minyatür
22. Hayat ağacı
23. Duvar sticker'ı
24. Kukulu saat
25. Matruşka
26. Mozaik
27. Gemi maketi
28. Şişede gemi
29. Yapay bitki
30. Dekoratif ayna
31. Aile fotoğrafı

### K0805_01 – Evde düzenli olarak yapılan ev işlerinden birini söyle.
Granice: Sadece evde tekrarlanan (günlük, haftalık veya aylık) işler. Tek seferlik onarımlar, evin dışındaki işler ve ev temizliği maddeleri/aletleri sayılmaz.
Osnovni popis: bulaşık yıkamak; çamaşır yıkamak; süpürmek; yer silmek; toz almak; yemek pişirmek; alışveriş yapmak; çöp çıkarmak; yatak toplamak; çamaşır asmak; çamaşır katlamak; ütü yapmak; sofra kurmak; sofrayı toplamak; banyo temizlemek; tuvalet temizlemek; bitkileri sulamak; evcil hayvanı beslemek; buzdolabı temizlemek; çamaşır makinesi filtresini temizlemek
Novi:
1. bulaşık makinesini boşaltmak
2. bulaşık makinesini doldurmak
3. çamaşır makinesini çalıştırmak
4. yatak çarşafı değiştirmek
5. cam silmek
6. mutfak temizlemek
7. tezgâh silmek
8. ocağı temizlemek
9. elektrikli süpürge çekmek
10. paspas yapmak
11. çiçeklere bakmak
12. kahvaltı hazırlamak
13. akşam yemeği hazırlamak
14. fatura ödemek
15. evcil hayvanı gezdirmek
16. kedi kumunu temizlemek
17. odayı toplamak
18. ortalığı toplamak
19. evi havalandırmak
20. çamaşırları ayırmak
21. çöpü ayırmak
22. kurutma makinesini çalıştırmak
23. lavabo temizlemek
24. duşu temizlemek
25. mutfak dolaplarını silmek
26. halı silkelemek
27. bulaşıkları kurulamak
28. fırını temizlemek
29. yemek planı yapmak
30. dolap düzenlemek
31. posta kutusunu kontrol etmek

### K0806_01 – Bir kek yapmak için hamura konan gıda malzemelerinden birini söyle.
Granice: Yalnızca hamura konan gıda maddeleri sayılır (ör. un, yumurta). Kalıplar, fırın ve mutfak aletleri ile baharatlar sayılmaz.
Osnovni popis: Un; Yumurta; Şeker; Tereyağı; Süt; Kabartma tozu; Sıvı yağ; Çikolata; Kakao; Yoğurt; Limon; Badem; Fındık; Ceviz; Maya; Bal; Tuz; Meyve
Novi:
1. Vanilya
2. Vanilin
3. Portakal kabuğu
4. Portakal suyu
5. Krema
6. Labne
7. Krem peynir
8. Mascarpone
9. Kuru üzüm
10. Havuç
11. Kabak
12. Hindistan cevizi
13. Haşhaş
14. Fıstık
15. Antep fıstığı
16. Damla çikolata
17. Nişasta
18. Karbonat
19. Esmer şeker
20. Vanilyalı şeker
21. Tam buğday unu
22. Süzme yoğurt
23. Kayısı
24. Vişne
25. Böğürtlen
26. Yaban mersini
27. Çilek
28. Ahududu
29. Kahve
30. Kuş üzümü
31. Hurma
32. İncir
33. Kuru kayısı
34. Tahin
35. Pekmez
36. Akçaağaç şurubu
37. Susam
38. Yulaf
39. İrmik
40. Mısır unu
41. Süt tozu
42. Tarçın

### K0904_01 – Bir tropikal veya egzotik meyve söyle.
Granice: Sıcak iklim meyveleri veya bölgede ithal edilen meyveler; elma, armut, üzüm, çilek, kiraz ve turunçgiller sayılmaz.
Osnovni popis: Muz; Ananas; Mango; Avokado; Hindistan cevizi; Papaya; Ejderha meyvesi; Liçi; Marakuya; Guava; Yıldız meyvesi; Mangostan
Novi:
1. Kivi
2. Nar
3. Hurma
4. Rambutan
5. Durian
6. Jackfruit
7. Tamarind
8. Kaki
9. Şeker elması
10. Longan
11. Cherimoya
12. Guanabana
13. Passion meyvesi
14. Kızıl muz
15. Plantain
16. Acerola
17. Tamarillo
18. Physalis
19. Altın çilek
20. Feijoa
21. Kiwano
22. Dikenli incir
23. Pomelo
24. Noni
25. Pepino

### K0905_01 – Simplon ülkelerinde satılan alkolsüz bir içecek markası söyle.
Granice: Sadece alkolsüz içeceklerin marka adları sayılır (gazlı içecek, meyve suyu, enerji içeceği, ice tea); bira, şarap ve alkollü içecekler, ayrıca tek bir ülkeye özgü markalar ve içecek türleri (ör. kola, gazoz) sayılmaz.
Osnovni popis: Coca-Cola; Pepsi; Fanta; Sprite; Red Bull; Schweppes; Lipton; Tropicana; Capri-Sun; Tango; Orangina; Sinalco; Oasis
Novi:
1. Mirinda
2. 7UP
3. Mountain Dew
4. Dr Pepper
5. Monster Energy
6. Burn
7. Rockstar
8. Nestea
9. Fuze Tea
10. Rauch
11. Granini
12. Pfanner
13. Hohes C
14. Punica
15. Minute Maid
16. Ocean Spray
17. Rubicon
18. Ribena
19. Vimto
20. Lucozade
21. Bionade
22. Club-Mate
23. Mezzo Mix
24. Pepsi Max
25. Coca-Cola Zero
26. Canada Dry
27. Appletiser
28. Fever-Tree
29. Cappy
30. Powerade
31. Gatorade
32. Sunquick
33. Fritz-Kola

### K0906_01 – Türkiye'de ve Almanya, Fransa, Hollanda, Avusturya ve Belçika'da satılan bir bisküvi ya da kurabiye markası söyle.
Granice: Sadece marka adı; tek bir ürün adı (ör. Oreo Double) ve genel tür adları (ör. kraker) sayılmaz.
Osnovni popis: Oreo; Bahlsen; Leibniz; LU; Lotus; Tuc; Prince; Brandt
Novi:
1. Ülker
2. Eti
3. Şölen
4. Elvan
5. Delacre
6. Verkade
7. Peijnenburg
8. Bolletje
9. De Beukelaer
10. Jules Destrooper
11. Pim's
12. Saint Michel
13. Gerblé
14. Belvita
15. Lambertz
16. Griesson
17. Loacker
18. Manner
19. Mulino Bianco
20. Kambly
21. McVitie's
22. Fox's
23. Maryland
24. Milka
25. Balocco
26. Granola
27. BN

### K1001_01 – Araç torpido gözünde genellikle bulundurulan bir fiziksel eşya söyle.
Granice: Yalnızca fiziksel eşyalar sayılır; belgelerin hukuki ayrıntıları (ruhsat, sigorta poliçesi vb.) sayılmaz. Eşya yaygın olarak orada tutulmalı.
Osnovni popis: Mendil; El feneri; Güneş gözlüğü; Şarj kablosu; Yol haritası; Tamir bandı; Sakız; Çakı; Tükenmez kalem; Yedek anahtar; Yedek gözlük; Kulaklık; Powerbank; Şeker; İlk yardım çantası; Bozuk para; Lastik basınç ölçer
Novi:
1. Kullanım kılavuzu
2. Nemli mendil
3. Dezenfektan
4. Maske
5. Çakmak
6. Not defteri
7. Park kartı
8. Park diski
9. Otopark bileti
10. HGS kartı
11. Jeton
12. Kartvizit
13. Oto koku
14. Nane şekeri
15. CD
16. Mikrofiber bez
17. Pil
18. Yedek sigorta
19. AUX kablosu
20. USB bellek
21. Hafıza kartı
22. Tarak
23. Dudak koruyucu
24. Pusula
25. Gözlük kutusu
26. Kibrit
27. Eldiven
28. Navigasyon cihazı
29. Kaset
30. Buz kazıyıcı
31. Telefon şarj aleti
32. Islak mendil

### K1001_02 – Bir otomobil mağazasında satılan ve araca içeriden takılan ya da eklenen bir aksesuar söyle.
Granice: Yalnızca araç içine takılan veya eklenen aksesuarlar sayılır; motor veya şasi yedek parçaları sayılmaz.
Osnovni popis: Koltuk kılıfı; Paspas; Güneşlik; Telefon tutucu; Direksiyon kılıfı; Bel desteği; Boyun yastığı; Koltuk minderi; Oto parfüm; Araç şarj adaptörü; Bagaj filesi; Bagaj havuzu; Arka cam perdesi; Araç içi kamera; Direksiyon kilidi; Bardak tutucu; Ambiyans ışık; Taşınabilir buzdolabı; Bebek aynası
Novi:
1. Araç içi şarj cihazı
2. Teyp
3. Multimedya sistemi
4. Oto hoparlör
5. Subwoofer
6. Amplifikatör
7. Geri görüş kamerası
8. Park sensörü
9. Radar dedektörü
10. Navigasyon cihazı
11. Bluetooth kit
12. FM transmitter
13. Araç içi çöp kutusu
14. Koltuk arkası organizer
15. Vites topuzu
16. El freni kılıfı
17. Pedal seti
18. Emniyet kemeri kılıfı
19. Çocuk oto koltuğu
20. Isıtmalı koltuk kılıfı
21. Masaj minderi
22. Tablet tutucu
23. Oto süpürge
24. Cam güneşliği
25. LED şerit
26. Araç içi vantilatör
27. Kablosuz şarj
28. Çanta askısı
29. Araç içi tepsi

### K1002_01 – Bir otomobil markası söyle.
Granice: Simplon ülkelerinde satılmış veya satılan otomobil üreticisi markası (güncel ya da eski); tek bir model adı (ör. Golf) sayılmaz.
Osnovni popis: Volkswagen; Renault; Peugeot; Citroën; Opel; Ford; Toyota; Mercedes-Benz; BMW; Audi; Škoda; Fiat; SEAT; Dacia; Hyundai; Kia; Tofaş; Togg; Mazda; Honda; Nissan; Volvo; Porsche; Alfa Romeo; Tesla; Saab; Lancia; Trabant; Simca; Anadol; Wartburg
Novi:
1. Mini
2. Smart
3. Jeep
4. Chrysler
5. Dodge
6. Chevrolet
7. Cadillac
8. Suzuki
9. Mitsubishi
10. Subaru
11. Lexus
12. Infiniti
13. Daihatsu
14. Jaguar
15. Land Rover
16. Rover
17. MG
18. Bentley
19. Rolls-Royce
20. Aston Martin
21. Lotus
22. McLaren
23. Ferrari
24. Lamborghini
25. Maserati
26. Bugatti
27. Cupra
28. Lada
29. Moskvich
30. Zastava
31. Yugo
32. Tatra
33. Daewoo
34. SsangYong
35. Genesis
36. Polestar
37. BYD
38. Chery
39. Geely
40. DS
41. Alpine
42. Matra
43. Talbot
44. Autobianchi
45. Innocenti
46. Borgward
47. Maybach
48. NSU
49. DKW
50. Horch
51. Goggomobil
52. Messerschmitt
53. Isuzu
54. Pontiac
55. Oldsmobile
56. Plymouth
57. Buick
58. Hummer
59. Austin
60. Morris
61. Triumph
62. Vauxhall
63. Datsun
64. Tata
65. Koenigsegg
66. Spyker
67. DAF
68. Murat
69. Devrim
70. Lincoln
71. Pagani
72. Rimac

### K1002_02 – Küçük bir şehir arabası modeli söyle.
Granice: Kompakt, küçük şehir arabası modeli (ör. Twingo, Panda); bir cevap yalnızca bir modeldir, marka tek başına ve orta/üst sınıf modeller sayılmaz.
Osnovni popis: Twingo; 500; Panda; up!; Aygo; C1; 108; Ka; Picanto; i10; Fortwo; Corsa; Clio; Polo; Yaris; Sandero; Fiesta; Micra; Punto; Jazz; Mii; Citigo; Ignis; Zoe; Adam; Seicento
Novi:
1. Mini
2. Forfour
3. 107
4. 106
5. C2
6. C3
7. Twizy
8. R5
9. Uno
10. Arosa
11. Lupo
12. Fox
13. Atos
14. Getz
15. i20
16. Alto
17. Swift
18. iQ
19. Cuore
20. Pixo
21. Agila
22. Karl
23. Matiz
24. Spark
25. Spring
26. Saxo
27. AX
28. Ypsilon
29. Y10
30. Sirion
31. Splash
32. Celerio
33. Charade
34. Tico
35. 2CV
36. 126
37. Space Star
38. Colt
39. Ami
40. Morning
41. Trabant 601

### K1003_01 – Bir araba parçası söyle, zamanla aşınan ya da ömrü biten ve değiştirilmesi gereken.
Granice: Sadece parçalar sayılır; sıvılar (yağ, fren sıvısı, antifriz) ve lastikler sayılmaz.
Osnovni popis: Fren balatası; Akü; Silecek lastiği; Ampul; Buji; Triger kayışı; Hava filtresi; Yağ filtresi; Yakıt filtresi; Fren diski; Amortisör; Egzoz susturucusu; Serpantin kayışı; Fren hortumu; Rotil; Debriyaj balatası
Novi:
1. Fren kampanası
2. Fren pabucu
3. Debriyaj
4. Rulman
5. Teker rulmanı
6. Aks körüğü
7. Aks başı
8. Z rot
9. Salıncak burcu
10. Burç
11. Helezon yay
12. Alt salıncak
13. Termostat
14. Su pompası
15. Radyatör hortumu
16. Polen filtresi
17. Kabin filtresi
18. Dizel filtre
19. Kızdırma bujisi
20. Lambda sensörü
21. Ateşleme bobini
22. Enjektör
23. Yakıt pompası
24. Triger seti
25. Gergi rulmanı
26. Silecek kolu
27. Silecek motoru
28. Egzoz contası
29. Katalitik konvertör
30. Partikül filtresi
31. Motor takozu
32. Şanzıman takozu
33. Stabilizatör bağlantısı
34. Direksiyon rotu
35. Silindir kapak contası
36. Piston segmanı
37. Supap
38. Marş motoru

### K1003_02 – Bir akaryakıt veya motor yağı markası söyle, benzin istasyonlarında ya da yağ raflarında satılan.
Granice: Sadece akaryakıt ve motor yağı markaları sayılır; araba üreticileri sayılmaz.
Osnovni popis: Shell; BP; TotalEnergies; Castrol; Mobil; Esso; Aral; OMV; Opet; Petrol Ofisi; Avia; Jet; Eni; Texaco; Q8; Liqui Moly; Motul; Valvoline; Fuchs; Aytemiz; Petronas; Elf; Tamoil; Gulf
Novi:
1. Lukoil
2. Repsol
3. Cepsa
4. MOL
5. Orlen
6. Alpet
7. Moil
8. TP
9. Sunpet
10. Go
11. Kadoil
12. Starpet
13. Westfalen
14. Hem
15. Star
16. Tango
17. Tinq
18. Argos
19. Dats 24
20. Octa+
21. Dyneff
22. Intermarché
23. Leclerc
24. Carrefour
25. Auchan
26. Avanti
27. Turmöl
28. Pennzoil
29. Ravenol
30. Mannol
31. Motorex
32. Selenia
33. Eneos
34. Idemitsu
35. Wolf
36. Addinol
37. Comma
38. Millers
39. Meguin
40. Quaker State
41. Total Quartz
42. Turkuaz
43. Lotos
44. Gazprom

### K1004_01 – Bir ev garajında veya atölyesinde bulunabilecek bir alet söyle.
Granice: El aleti veya elektrikli alet (çekiç, matkap vb.); araba parçaları ve yedek parçalar sayılmaz.
Osnovni popis: Çekiç; Tornavida; Pense; Matkap; Testere; İngiliz anahtarı; Şerit metre; Taşlama makinesi; Daire testere; Zımpara makinesi; Kompresör; Keski; Mengene
Novi:
1. Eğe
2. Törpü
3. Levye
4. Kargaburun
5. Yan keski
6. Balyoz
7. Lastik çekiç
8. Demir testeresi
9. Dekupaj testere
10. Planya
11. Rende
12. Vidalama makinesi
13. Akülü vidalama
14. Şarjlı matkap
15. Darbeli matkap
16. Kırıcı delici
17. Spiral taşlama
18. Freze
19. Lokma takımı
20. Cırcırlı anahtar
21. Alyan anahtar
22. Kombine anahtar
23. Boru anahtarı
24. Papağan pense
25. Su terazisi
26. Gönye
27. Kumpas
28. El zımparası
29. Maket bıçağı
30. Silikon tabancası
31. Zımba tabancası
32. Çivi tabancası
33. Hava tabancası
34. Kaynak makinesi
35. Havya
36. Sıcak hava tabancası
37. Kriko
38. Perçin tabancası
39. Bileme taşı
40. Tezgâh testere
41. Balta
42. Kürek
43. Tırmık

### K1004_02 – Bir arabanın bagajında genellikle bulunan bir eşya söyle.
Granice: Günlük hayatta bagajda taşınan eşya; yedek lastik, kriko, reflektör gibi arıza ekipmanları sayılmaz.
Osnovni popis: Valiz; Alışveriş torbası; Şemsiye; Battaniye; Spor çantası; Bebek arabası; Kar küreği; Piknik sepeti; Su şişesi; Katlanır sandalye; Kayak çantası; Çadır
Novi:
1. Yedek ayakkabı
2. Alışveriş sepeti
3. Su kasası
4. İçecek kasası
5. Bagaj organizatörü
6. Yedek giysi
7. Mont
8. Piknik battaniyesi
9. Soğutucu çanta
10. Termos
11. Mangal
12. Kamp masası
13. Uyku tulumu
14. Sırt çantası
15. Bisiklet
16. Bisiklet taşıyıcı
17. Kayak
18. Snowboard
19. Kızak
20. Futbol topu
21. Top
22. Çanta
23. Laptop çantası
24. Oyuncak
25. Köpek taşıma kutusu
26. Evcil hayvan taşıyıcı
27. Çöp torbası
28. Temizlik bezi
29. Alet çantası
30. Tekerlekli sandalye
31. Şişme yatak
32. El pompası
33. Piknik masası
34. Sandalye
35. Havlu
36. Şişme bot
37. Paten
38. Spor ayakkabı

### K1005_01 – Evde prize takılıp şebeke elektriğiyle çalışan bir cihaz söyle.
Granice: Sadece prize takılarak şebeke elektriğiyle çalışan veya şarj olan cihazlar sayılır. Pille çalışanlar, USB ile beslenenler ve yalnızca kablo ya da adaptör sayılmaz.
Osnovni popis: Buzdolabı; Çamaşır makinesi; Bulaşık makinesi; Fırın; Mikrodalga fırın; Elektrikli süpürge; Ütü; Televizyon; Saç kurutma makinesi; Su ısıtıcısı; Kahve makinesi; Tost makinesi; Blender; Klima; Elektrikli ısıtıcı; Dondurucu; Masa lambası; Bilgisayar; Kurutma makinesi; Davlumbaz; Robot süpürge; Akvaryum ısıtıcısı; Tuz lambası
Novi:
1. Saç düzleştirici
2. Saç maşası
3. Elektrikli battaniye
4. Elektrikli ocak
5. Ocak
6. İndüksiyonlu ocak
7. Waffle makinesi
8. Ekmek yapma makinesi
9. Mutfak robotu
10. El mikseri
11. Doğrayıcı
12. Meyve sıkacağı
13. Fritöz
14. Airfryer
15. Yoğurt makinesi
16. Dondurma makinesi
17. Pirinç pişirici
18. Elektrikli düdüklü tencere
19. Çay makinesi
20. Çaydanlık
21. Türk kahvesi makinesi
22. Kahve değirmeni
23. Su sebili
24. Radyo
25. Müzik seti
26. Dekoder
27. Modem
28. Router
29. Yazıcı
30. Monitör
31. Projektör
32. Vantilatör
33. Nem alma cihazı
34. Hava temizleyici
35. Nemlendirici
36. Buharlı ütü
37. Dikiş makinesi
38. Kıyma makinesi
39. Epilatör
40. Şofben
41. Termosifon
42. Avize
43. Aplik
44. Gece lambası
45. Konvektör
46. Tavan vantilatörü
47. Mini buzdolabı
48. Şarap soğutucu
49. Elektrikli şömine

### K1005_02 – Evde USB kablosuyla şarj edilen veya USB'den beslenen bir cihaz söyle.
Granice: Sadece USB kablosuyla (USB-A, USB-C veya micro USB) şarj edilen ya da USB'den çalışan cihazlar sayılır. Şebeke fişiyle çalışan adaptörler ve yalnızca USB şarj aleti sayılmaz.
Osnovni popis: Akıllı telefon; Tablet; Dizüstü bilgisayar; Kablosuz kulaklık; Akıllı saat; Powerbank; Bluetooth hoparlör; Kablosuz fare; Oyun kumandası; Kablosuz klavye; E-kitap okuyucu; Elektrikli diş fırçası; Aksiyon kamerası; Fitness bandı; Şarjlı led fener; Elektrikli tıraş makinesi; USB'li mini buzdolabı; USB'li ısıtmalı battaniye
Novi:
1. USB vantilatör
2. USB lamba
3. Okuma lambası
4. Web kamerası
5. Mikrofon
6. Harici disk
7. USB bellek
8. Fare
9. E-sigara
10. LED şerit
11. Mini vantilatör
12. Boyun vantilatörü
13. El vantilatörü
14. El ısıtıcı
15. Isıtmalı eldiven
16. Isıtmalı yelek
17. Fincan ısıtıcı
18. Süt köpürtücü
19. Dijital kamera
20. Drone
21. Nintendo Switch
22. Steam Deck
23. VR gözlük
24. TWS kulaklık
25. AirPods
26. Kablosuz şarj aleti
27. Hava nemlendirici
28. Aroma difüzörü
29. Akıllı lamba
30. Bebek telsizi
31. Akıllı hoparlör
32. El süpürgesi
33. Mini süpürge
34. Fotoğraf makinesi
35. Hoparlör

### K1006_02 – Tipik bir oturma odasında bulunan elektronik bir cihaz söyle.
Granice: Çoğu evde oturma odasında bulunan elektronik cihaz. Mutfak aletleri ve kişisel bakım cihazları sayılmaz.
Osnovni popis: Televizyon; Oyun konsolu; Hoparlör; Modem; Soundbar; Subwoofer; Blu-ray oynatıcı; Uydu alıcısı; Akıllı hoparlör; Müzik seti; Projektör; Streaming-Stick; Dijital fotoğraf çerçevesi
Novi:
1. Akıllı televizyon
2. TV box
3. Apple TV
4. Fire TV Stick
5. Dekoder
6. Set üstü kutu
7. Wi-Fi tekrarlayıcı
8. Radyo
9. Pikap
10. Plak çalar
11. CD çalar
12. Ev sinema sistemi
13. Amfi
14. Amplifikatör
15. Alexa
16. Google Home
17. Klima
18. Vantilatör
19. Hava temizleyici
20. Termostat
21. Robot süpürge
22. Akıllı lamba
23. Dizüstü bilgisayar
24. Tablet
25. Uzaktan kumanda
26. Nintendo Switch
27. VR gözlük
28. Güvenlik kamerası
29. Sabit telefon
30. Elektrikli şömine
31. Karaoke
32. Gramofon
33. Bilgisayar

### K1101_01 – Yaygın bir hastalık söyle.
Granice: Yaygın, herkesin bildiği hastalıklar; nadir hastalıklar, yaralanmalar ve tek başına semptomlar (ör. baş ağrısı) sayılmaz.
Osnovni popis: Grip; Soğuk algınlığı; Kızamık; Suçiçeği; Kabakulak; Diyabet; Yüksek tansiyon; Astım; Migren; Alerji; Bronşit; Zatürre; Sinüzit; Kulak iltihabı; Mide yanması; Gastrit; Mantar enfeksiyonu; Boğaz iltihabı; İdrar yolu enfeksiyonu; Hepatit; Zona; Romatizma; Anemi; Osteoporoz; Depresyon; Kanser; Egzama; Akne; Gut
Novi:
1. Covid-19
2. Koronavirüs
3. Verem
4. Tüberküloz
5. Çocuk felci
6. Kızamıkçık
7. Boğmaca
8. Difteri
9. Tetanoz
10. Kuduz
11. Sıtma
12. Tifo
13. Menenjit
14. KOAH
15. Kalp krizi
16. Kalp yetmezliği
17. Felç
18. İnme
19. Epilepsi
20. Parkinson
21. Alzheimer
22. Demans
23. Multipl skleroz
24. Tiroid
25. Guatr
26. Ülser
27. Crohn
28. Çölyak
29. Kolit
30. Apandisit
31. Safra taşı
32. Böbrek taşı
33. Böbrek yetmezliği
34. Siroz
35. Yağlı karaciğer
36. Sarılık
37. Varis
38. Hemoroid
39. Uyuz
40. Sedef hastalığı
41. Vitiligo
42. Uçuk
43. Herpes
44. AIDS
45. HIV
46. Frengi
47. Obezite
48. Glokom
49. Katarakt
50. Miyopi
51. Ürtiker
52. Kızıl
53. Skolyoz
54. Bel fıtığı
55. Kireçlenme
56. Bademcik iltihabı
57. Mide gribi
58. Lösemi
59. Meme kanseri
60. Akciğer kanseri
61. Maymun çiçeği
62. Cüzzam
63. Kolera
64. Çiçek hastalığı
65. Kronik bronşit
66. Fibromiyalji
67. Lupus
68. Romatoid artrit

### K1103_01 – Sağlık hizmetlerinde çalışan, doktor olmayan bir meslek söyle.
Granice: Sadece sağlık alanındaki meslekler sayılır; doktorlar ve tıp uzmanlık dalları sayılmaz, vücut bölümleri de sayılmaz.
Osnovni popis: Hemşire; Eczacı; Psikolog; Fizyoterapist; Ebe; Diyetisyen; Paramedik; Optisyen; Radyoloji teknisyeni; Tıbbi laborant; Logoped; Podolog; Ergoterapist; Diş teknisyeni
Novi:
1. Hasta bakıcı
2. Hemşire yardımcısı
3. Sağlık memuru
4. Anestezi teknisyeni
5. Ameliyathane hemşiresi
6. Diş hijyenisti
7. Odyolog
8. Sosyal hizmet uzmanı
9. Tıbbi sekreter
10. Sağlık teknikeri
11. Biyomedikal mühendisi
12. Klinik psikolog
13. Psikoterapist
14. Manuel terapist
15. Osteopat
16. Kayropraktör
17. Akupunktur uzmanı
18. Eczane teknisyeni
19. Çocuk gelişimi uzmanı
20. Perfüzyonist
21. Radyoterapi teknisyeni
22. Ambulans şoförü
23. Yaşlı bakım uzmanı
24. Bakıcı
25. Evde bakım uzmanı
26. Yoğun bakım hemşiresi
27. İşitme cihazı uzmanı
28. Müzik terapisti
29. Sanat terapisti
30. Spor terapisti
31. Masör
32. Fizik tedavi teknikeri
33. Acil servis hemşiresi

### K1104_01 – Rahatlamak ve stresi azaltmak için yapılan bir etkinliği söyle.
Granice: Kişinin kendisinin yaptığı bir aktivite (spor, hobi, meditasyon vb.) sayılır; ilaç, bitki çayı ve tatil yeri sayılmaz.
Osnovni popis: Yoga; Meditasyon; Yürüyüş; Müzik dinlemek; Kitap okumak; Sauna; Türk hamamı; Masaj; Yüzmek; Nefes egzersizi; Bahçe işi; Resim yapmak; Örgü örmek; Enstrüman çalmak; Bisiklet sürmek; Kuş gözlemciliği; Akvaryum izlemek; Tai Chi; Pilates; Yapboz yapmak; Günlük yazmak
Novi:
1. Spa
2. Aromaterapi
3. Mum yakmak
4. Sıcak banyo
5. Koşu
6. Dans etmek
7. Şarkı söylemek
8. Yemek yapmak
9. Fotoğraf çekmek
10. Balık tutmak
11. Kamp yapmak
12. Piknik
13. Mandala boyamak
14. Seramik yapmak
15. El işi
16. Dikiş dikmek
17. Nakış
18. Tığ işi
19. Film izlemek
20. Dizi izlemek
21. Podcast dinlemek
22. Video oyunu oynamak
23. Satranç
24. Bulmaca çözmek
25. Sudoku
26. Sahilde yürümek
27. Köpek gezdirmek
28. At binmek
29. Dağ yürüyüşü
30. Orman banyosu
31. Germe hareketleri
32. Stretching
33. Qigong
34. Soğuk duş
35. Buz banyosu
36. Şekerleme
37. Gün batımı izlemek
38. Yıldız izlemek
39. Fitness
40. Origami

### K1105_01 – Sporda vücudu korumak için giyilen veya takılan koruyucu parçaları söyle.
Granice: Yalnızca vücutta giyilen ya da takılan koruyucu parçalar sayılır (ör. kask, dizlik). Top, raket, forma ve ayakkabı sayılmaz.
Osnovni popis: Kask; Dizlik; Dirseklik; Bilek koruyucu; Ağız koruyucu; Koruyucu gözlük; Yüz maskesi; İncik koruyucu; Göğüslük; Omuzluk; Boyunluk; Suspensuar
Novi:
1. Sırt koruyucu
2. Omurga koruyucu
3. Kaburga koruyucu
4. Kalça koruyucu
5. Eldiven
6. Kaleci eldiveni
7. Boks eldiveni
8. Ayak bileği koruyucu
9. Bilek bandajı
10. Diz bandajı
11. Burun koruyucu
12. Çene koruyucu
13. Kayak gözlüğü
14. Kulak koruyucu
15. Kulak tıkacı
16. Vücut zırhı
17. Hokey kaskı
18. Boks kaskı
19. Kinesio bant
20. Bandaj
21. Dişlik
22. Spor gözlüğü
23. Yüz siperi
24. Kayak kaskı
25. Motosiklet kaskı
26. Binici kaskı
27. Paten koruyucu

### K1106_01 – Banyoda bulunan bir eşyanın adını söyle.
Granice: Sadece eşyalar (mobilya, cihaz, aksesuar) sayılır; sabun, şampuan, diş macunu ve tuvalet kağıdı gibi bakım ürünleri sayılmaz.
Osnovni popis: Klozet; Lavabo; Küvet; Ayna; Havlu; Duş kabini; Batarya; Banyo paspası; Çamaşır sepeti; Havlu askılığı; Sabunluk; Tarak; Saç kurutma makinesi; Tıraş makinesi; Banyo tartısı; Duş perdesi; Klozet kapağı; Sünger; Tuvalet fırçası; Tuvalet kağıtlığı; Havalandırma fanı; Havlu kurutma radyatörü; Kese; Hamam tası
Novi:
1. Bide
2. Duş başlığı
3. El duşu
4. Duş seti
5. Küvet perdesi
6. Banyo dolabı
7. Banyo rafı
8. Duş rafı
9. Diş fırçalığı
10. Sıvı sabunluk
11. Çöp kovası
12. Bornoz
13. Duş taburesi
14. Tutunma barı
15. Makyaj aynası
16. Büyüteçli ayna
17. Aynalı dolap
18. Elektrikli diş fırçası
19. Rezervuar
20. Sifon
21. Boyler
22. Şofben
23. Termosifon
24. Kaymaz mat
25. Kirli sepeti
26. Leğen
27. Peştemal
28. Askı
29. Hijyenik duş
30. Taharet musluğu
31. Çamaşır makinesi
32. Banyo halısı

### K1106_02 – Bir parfüm veya koku markasının adını söyle.
Granice: Sadece parfüm- veya koku markalarının (firmaların) adları sayılır; tek tek kokuların adları (ör. "Chanel No. 5") ve sadece kıyafet markaları sayılmaz.
Osnovni popis: Chanel; Dior; Yves Saint Laurent; Gucci; Hugo Boss; Calvin Klein; Giorgio Armani; Lancôme; Guerlain; Hermès; Givenchy; Burberry; Prada; Versace; Dolce & Gabbana; Paco Rabanne; Jean Paul Gaultier; Davidoff; Thierry Mugler; Cacharel; Azzaro; Rochas; Bvlgari; Cartier; Estée Lauder; Ralph Lauren; Lacoste; Tom Ford; Kenzo; Acqua di Parma; Montblanc; Viktor&Rolf; 4711; Penhaligon's
Novi:
1. Nina Ricci
2. Issey Miyake
3. Jo Malone
4. Creed
5. Byredo
6. Diptyque
7. Maison Margiela
8. Narciso Rodriguez
9. Carolina Herrera
10. Chloé
11. Marc Jacobs
12. Michael Kors
13. Moschino
14. Mexx
15. Jil Sander
16. Joop!
17. Escada
18. Elizabeth Arden
19. Clinique
20. Shiseido
21. Salvatore Ferragamo
22. Roberto Cavalli
23. Trussardi
24. Valentino
25. Loewe
26. Balenciaga
27. Cerruti
28. Roger & Gallet
29. Yardley
30. Floris
31. Amouage
32. Xerjoff
33. Maison Francis Kurkdjian
34. Frederic Malle
35. Serge Lutens
36. Annick Goutal
37. L'Occitane
38. Yves Rocher
39. Oriflame
40. Avon
41. Farmasi
42. Rebul
43. Eyüp Sabri Tuncer
44. Nishane
45. Armaf
46. Rasasi
47. Al Haramain
48. Lattafa
49. Jovan
50. DKNY
51. Tommy Hilfiger
52. Replay
53. Police
54. Playboy
55. Biotherm
56. Sisley
57. Van Cleef & Arpels
58. Boucheron
59. Chopard
60. Lalique
61. Caron
62. Lolita Lempicka
63. Guess
64. Mancera
65. Montale
66. Kilian
67. Parfums de Marly
68. Initio
69. Rituals
70. Bath & Body Works

### K1201_01 – Bir mont, kaban veya ceket türü söyle.
Granice: Sadece giysi türleri (mont, kaban, ceket) sayılır; kumaşlar, malzemeler, markalar ve tek başına „kapüşonlu“ gibi stil adları sayılmaz.
Osnovni popis: Parka; Mont; Kaban; Trençkot; Bomber ceket; Anorak; Yağmurluk; Kot ceket; Deri ceket; Şişme mont; Polar ceket; Blouson; Softshell ceket; Pelerin; Redingot; Duffle coat; Pea coat; Ulster; Loden palto
Novi:
1. Manto
2. Pardösü
3. Frak
4. Smokin
5. Blazer
6. Ceket
7. Spor ceket
8. Tüvit ceket
9. Kaşe kaban
10. Kısa kaban
11. Kapüşonlu mont
12. Kuş tüyü mont
13. Biker ceket
14. Motosiklet montu
15. Windbreaker
16. Safari ceket
17. Harrington
18. Varsity ceket
19. Chesterfield palto
20. Kar montu
21. Kayak montu
22. Hardshell
23. Süet ceket
24. Panço
25. Bolero
26. Dolman
27. Kürk manto
28. Cape
29. Caban
30. Yelek
31. Şişme yelek
32. Yün palto
33. Kaşmir palto
34. Teddy mont
35. Shearling ceket
36. Takım elbise ceketi

### K1202_01 – Plajda, havuzda veya denizde giyilen ya da yanında götürülen bir eşya söyle.
Granice: Plajda veya havuzda giyilen ya da yanda taşınan eşyalar sayılır; yiyecek, içecek ve kitaplar sayılmaz.
Osnovni popis: Mayo; Bikini; Plaj havlusu; Güneş kremi; Güneş gözlüğü; Terlik; Güneş şapkası; Plaj şemsiyesi; Plaj çantası; Şezlong; Yüzme şortu; Yüzme bonesi; Yüzücü gözlüğü; Şnorkel maskesi; Pareo; Şişme yüzme simidi; Şişme flamingo
Novi:
1. Deniz gözlüğü
2. Palet
3. Plaj hasırı
4. Plaj matı
5. Plaj topu
6. Kova ve kürek
7. Su tabancası
8. Deniz yatağı
9. Şişme bot
10. Can yeleği
11. Kolluk
12. Deniz ayakkabısı
13. Plaj elbisesi
14. Kaftan
15. Wetsuit
16. UV tişört
17. Bornoz
18. Şapka
19. Kep
20. Güneş losyonu
21. Bronzlaştırıcı
22. Soğutucu çanta
23. Matkot
24. Frizbi
25. Sörf tahtası
26. Paddle board
27. Yüzme tahtası
28. Burun mandalı
29. Kulak tıkacı
30. Plaj çadırı
31. Su geçirmez telefon kılıfı
32. Şişme ada
33. Sandalet

### K1202_02 – Spor yapmak için giyilen bir kıyafet veya spor ayakkabısı söyle.
Granice: Spor ve antrenman için giyilen kıyafetler ve spor ayakkabıları sayılır; kot, gömlek ve elbise gibi günlük giysiler sayılmaz.
Osnovni popis: Eşofman; Tişört; Spor şortu; Spor ayakkabısı; Tayt; Eşofman altı; Atlet; Spor sütyeni; Kapüşonlu sweatshirt; Sweatshirt; Takım forması; Spor çorabı; Rüzgarlık; Bisiklet şortu; Tenis eteği; Bilek bandı; Bandana; Kol ısıtıcısı
Novi:
1. Forma
2. Futbol ayakkabısı
3. Krampon
4. Halı saha ayakkabısı
5. Basketbol ayakkabısı
6. Tenis ayakkabısı
7. Yürüyüş ayakkabısı
8. Trekking ayakkabısı
9. Dağ botu
10. Bisiklet forması
11. Bisiklet ayakkabısı
12. Koşu taytı
13. Koşu montu
14. Spor ceket
15. Eşofman üstü
16. Termal içlik
17. Kompresyon taytı
18. Kompresyon çorabı
19. Spor atlet
20. Crop top
21. Judo kıyafeti
22. Kimono
23. Karate kıyafeti
24. Dobok
25. Boks şortu
26. Jimnastik mayosu
27. Leotard
28. Bale ayakkabısı
29. Futbol forması
30. Futbol şortu
31. Futbol çorabı
32. Kaleci forması
33. Kayak pantolonu
34. Kayak eldiveni
35. Kayak botu
36. Paten
37. Tenis kıyafeti
38. Golf ayakkabısı
39. Ter bandı
40. Sneaker
41. Spor pantolon
42. Basketbol forması

### K1203_01 – Türkiye ve Batı Avrupa'da bilinen bir ayakkabı markasını söyle.
Granice: Ayakkabı üreten marka adı sayılır; mağaza zinciri (ör. Deichmann) ya da yalnızca giyim markası sayılmaz.
Osnovni popis: Nike; Adidas; Puma; Converse; Vans; Reebok; New Balance; Asics; Birkenstock; Dr. Martens; Clarks; Skechers; Timberland; Geox; Ecco; Bata; Lacoste; Kappa; Hush Puppies; Salamander; Hummel; Camper; Gabor; Tamaris; Ara; Kickers; Hogan; Tod's
Novi:
1. Crocs
2. UGG
3. Superga
4. Fila
5. Diadora
6. Mizuno
7. Saucony
8. Brooks
9. Under Armour
10. On Running
11. Hoka
12. Salomon
13. Merrell
14. Columbia
15. Keen
16. Teva
17. Havaianas
18. Rieker
19. Josef Seibel
20. Legero
21. Think
22. Lloyd
23. Högl
24. Paul Green
25. Sioux
26. Romika
27. Scholl
28. Dockers
29. Vagabond
30. Fly London
31. Mephisto
32. Paraboot
33. Pataugas
34. Aigle
35. Le Coq Sportif
36. Jordan
37. Lowa
38. Meindl
39. Hanwag
40. Scarpa
41. La Sportiva
42. Lumberjack
43. Flo
44. Hotiç
45. Derimod
46. Greyder
47. Kinetix
48. Jump
49. Polaris
50. Flogart
51. Hammer Jack
52. Tergan
53. Ziylan
54. Lotto
55. Joma
56. Jako
57. Umbro
58. Nero Giardini
59. Stonefly
60. Marco Tozzi
61. Caprice
62. Jana
63. Remonte
64. Bugatti
65. Buffalo
66. Guess
67. Steve Madden
68. Aldo
69. Bullboxer
70. Palladium
71. Mustang
72. Veja
73. Van Bommel
74. Gaastra
75. Nelson
76. Pierre Cardin
77. Ellesse

### K1204_01 – Bölgede bilinen bir giyim markasını söyle.
Granice: Giyim eşyası üreten veya satan bir marka ya da moda evi (mağaza zincirleri dahil); sadece kumaş üreticileri ve kişi isimleri sayılmaz.
Osnovni popis: Zara; H&M; Nike; Adidas; Puma; Levi's; Lacoste; Chanel; Louis Vuitton; Gucci; Hugo Boss; Tommy Hilfiger; Calvin Klein; Ralph Lauren; Mango; Benetton; Esprit; C&A; Primark; Diesel; The North Face; Burberry; Dior; Versace; Prada; Armani; Uniqlo; Mavi; LC Waikiki; Koton; Jack Wolfskin; Tom Tailor; s.Oliver; Vero Moda; Only; Jack & Jones; Pull&Bear; Bershka; Superdry; Carhartt; Fila; Kappa; Champion; Salomon; Wrangler; Lee; Bogner; Beymen; Vakko; Damat; DeFacto; Network; Colins; Hunkemöller; Wolford; Vaude; Palmers; Kiabi; Celio; Scotch & Soda; G-Star; Ellesse; Umbro; Ted Baker; Dickies
Novi:
1. Gap
2. Massimo Dutti
3. Stradivarius
4. Oysho
5. NA-KD
6. Gant
7. Fred Perry
8. Ben Sherman
9. Barbour
10. Stone Island
11. Moncler
12. Canada Goose
13. Napapijri
14. Colmar
15. Woolrich
16. Patagonia
17. Columbia
18. Helly Hansen
19. Fjällräven
20. Mammut
21. Schöffel
22. Marc O'Polo
23. Closed
24. Drykorn
25. Strellson
26. Windsor
27. Olymp
28. Eterna
29. Seidensticker
30. Brax
31. Gerry Weber
32. Betty Barclay
33. Bonprix
34. Orsay
35. Tally Weijl
36. New Yorker
37. Cecil
38. Street One
39. Mustang
40. Pepe Jeans
41. Replay
42. Guess
43. Armani Exchange
44. Valentino
45. Fendi
46. Saint Laurent
47. Balenciaga
48. Givenchy
49. Hermès
50. Max Mara
51. Moschino
52. Missoni
53. Kenzo
54. Sandro
55. Maje
56. Zadig & Voltaire
57. Morgan
58. Promod
59. Jennyfer
60. Camaïeu
61. Pimkie
62. Etam
63. Jules
64. Brice
65. Cache Cache
66. Okaïdi
67. Jacadi
68. Petit Bateau
69. IKKS
70. Kaporal
71. Le Temps des Cerises
72. Lee Cooper
73. Sinsay
74. Reserved
75. Cropp
76. House
77. Mohito
78. Next
79. Marks & Spencer
80. River Island
81. Topshop
82. New Look
83. Mexx
84. Suitsupply
85. WE Fashion
86. Zeeman
87. Miss Etam
88. Mudo
89. İpekyol
90. Twist
91. Machka
92. Adil Işık
93. Yargıcı
94. Ramsey
95. Altınyıldız
96. Kiğılı
97. Faik Sönmez
98. Park Bravo
99. Tudors
100. Collezione
101. US Polo Assn.
102. Lufian
103. Pierre Cardin
104. Sarar
105. Penti
106. Tezenis
107. Calzedonia
108. Intimissimi
109. Triumph
110. Sloggi
111. Schiesser
112. Mey
113. Falke
114. Desigual
115. Cos
116. & Other Stories
117. Weekday
118. Monki
119. Arket
120. Lindex
121. Vila
122. Selected
123. Tom Ford

### K1204_02 – Kumaş veya giysilerde kullanılan bir desen ya da baskı türünü söyle.
Granice: Kumaşın veya giysinin üzerindeki desen ya da baskı; kumaşın cinsi (pamuk, keten) ve giyim türü sayılmaz.
Osnovni popis: Çizgili; Kareli; Ekose; Puantiyeli; Çiçekli; Leopar; Zebra; Kamuflaj; Batik; Paisley; Vichy; Zikzak; Elmas desen; Kazayağı; İkat; Damask
Novi:
1. Balıkkılçığı
2. Baklava deseni
3. Geometrik desen
4. Soyut desen
5. Yılan derisi
6. Tropikal desen
7. Palmiye deseni
8. Yaprak deseni
9. Gül desenli
10. Papatya deseni
11. Lale deseni
12. Dantel desen
13. Kaplan desenli
14. Polka dot
15. Mermer desen
16. Tie-dye
17. Ombre
18. Degrade
19. Dalga desen
20. Petek desen
21. Daire desen
22. Dama
23. Pötikare
24. Pepita
25. Etnik desen
26. Kilim deseni
27. Nakışlı
28. Baskılı
29. Şal deseni
30. Bohem desen
31. Mandala
32. Spiral
33. Psikedelik
34. Gökkuşağı
35. Logo baskı
36. Monogram
37. Kelebek deseni
38. Meyve desenli
39. Hayvan desenli
40. Yıldız desenli
41. Nokta
42. Çiçek deseni
43. Zebra deseni

### K1301_01 – Simplon bölgesinde bilinen bir casus filminin ya da casus dizisinin adını söyle.
Granice: Film veya dizi adı; yalnızca karakter adları (ör. James Bond) sayılmaz.
Osnovni popis: Casino Royale; Skyfall; Dr. No; Goldfinger; Görevimiz Tehlike; Bourne Kimliği; Kingsman: Gizli Servis; Salt; Köprüdeki Casus; MI-5; Tinker Tailor Soldier Spy; Deutschland 83; Le Bureau des Légendes
Novi:
1. Tehlikeli Görev
2. Spectre
3. No Time to Die
4. Ölmek İçin Zaman Yok
5. Quantum of Solace
6. Moonraker
7. Octopussy
8. GoldenEye
9. Tomorrow Never Dies
10. Dünya Yetmez
11. Die Another Day
12. From Russia with Love
13. Thunderball
14. Live and Let Die
15. Austin Powers
16. Johnny English
17. Bourne Üstünlüğü
18. Bourne Ültimatom
19. Bourne Mirası
20. Jason Bourne
21. Atomic Blonde
22. Red Sparrow
23. Spy Game
24. Mr. & Mrs. Smith
25. True Lies
26. Gerçek Yalanlar
27. Spy
28. The Americans
29. Homeland
30. Alias
31. The Man from U.N.C.L.E.
32. The Night Manager
33. Slow Horses
34. Killing Eve
35. Fauda
36. Deutschland 86
37. Deutschland 89
38. Teşkilat
39. Kurtlar Vadisi
40. OSS 117
41. Get Smart
42. The Spy Who Loved Me

### K1302_01 – Masallarda ve efsanelerde geçen büyülü bir yaratık söyle.
Granice: Belirli bir karakterin adı değil (ör. Hansel, Rapunzel), yaratık türü. Türkiye, Almanya, Fransa, Hollanda, Avusturya veya Belçika'nın masallarında ya da efsanelerinde geçen, gerçek olmayan sihirli veya efsanevi varlıklar.
Osnovni popis: Cadı; Cüce; Dev; Peri; Ejderha; Kurtadam; Trol; Elf; Deniz kızı; Vampir; Cin; Ogre; Kobold; Krampus; Nix; Lindwurm
Novi:
1. Gnom
2. Goblin
3. Hobbit
4. Ent
5. Ork
6. Tek boynuzlu at
7. Hayalet
8. Şeytan
9. İblis
10. Gulyabani
11. Karakoncolos
12. Albastı
13. Anka kuşu
14. Zümrüdüanka
15. Simurg
16. Şahmaran
17. Tepegöz
18. Div
19. Pegasus
20. Kentaur
21. Minotor
22. Hydra
23. Sfenks
24. Grifon
25. Basilisk
26. Kraken
27. Hortlak
28. Zombi
29. Golem
30. Banshee
31. Leprechaun
32. Su perisi
33. Loreley
34. Heinzelmännchen
35. Wichtel
36. Klabautermann
37. Lutin
38. Melusine
39. Kelpie
40. Poltergeist
41. Titan
42. Öcü
43. Umacı
44. Deniz canavarı
45. Cerberus
46. Medusa
47. Harpi
48. Siren
49. Orman perisi

### K1304_01 – Bir film serisi söyle; en az üç filmi olan ve Simplon ülkelerinde bilinen seriler sayılır.
Granice: Tek film, dizi, kısa film ve yalnızca iki filmi olan seriler sayılmaz. Serinin farklı ülkelerdeki Türkçe adı da kabul edilir.
Osnovni popis: Harry Potter; Yüzüklerin Efendisi; Yıldız Savaşları; James Bond; Hızlı ve Öfkeli; Karayip Korsanları; Jurassic Park; Görevimiz Tehlike; Matrix; Indiana Jones; Terminatör; Rocky; Buz Devri; Zor Ölüm; Kung Fu Panda
Novi:
1. Mad Max
2. Alien
3. Predator
4. Rambo
5. Batman
6. Superman
7. Örümcek Adam
8. X-Men
9. Avengers
10. Yenilmezler
11. Iron Man
12. Thor
13. Kaptan Amerika
14. Hobbit
15. Ölümcül Silah
16. Beverly Hills Polisi
17. Geleceğe Dönüş
18. Taken
19. Çılgın Hırsız
20. Minyonlar
21. Shrek
22. Madagaskar
23. Oyuncak Hikayesi
24. Arabalar
25. Ejderhanı Nasıl Eğitirsin
26. Narnia Günlükleri
27. Açlık Oyunları
28. Alacakaranlık
29. Labirent
30. Testere
31. Çığlık
32. Halloween
33. Cuma 13
34. Elm Sokağı Kabusu
35. Son Durak
36. Paranormal Activity
37. Korku Seansı
38. Annabelle
39. Insidious
40. Arınma Gecesi
41. John Wick
42. Equalizer
43. Expendables
44. Ocean's Eleven
45. Rush Hour
46. Kötü Çocuklar
47. Men in Black
48. Austin Powers
49. American Pie
50. Scary Movie
51. Felekten Bir Gece
52. Transformers
53. Maymunlar Cehennemi
54. Star Trek
55. Pembe Panter
56. Asteriks
57. Taxi
58. Les Visiteurs
59. Recep İvedik
60. Hababam Sınıfı
61. Eyyvah Eyvah
62. Vizontele
63. Fantastik Canavarlar
64. Venom

### K1304_02 – Bir korku filminin canavarı veya kötü karakteri söyle; Simplon ülkelerinde bilinen karakterler sayılır.
Granice: Korku dışı filmlerdeki kötü karakterler, gerçek insanlar ve yalnızca kitapta geçen karakterler sayılmaz.
Osnovni popis: Freddy Krueger; Jason Voorhees; Drakula; Frankenstein canavarı; Michael Myers; Chucky; Pennywise; Mumya; Kurtadam; Leatherface; Ghostface; Nosferatu Orlok; Pinhead; Candyman; Valak; Sadako
Novi:
1. Jigsaw
2. Hannibal Lecter
3. Norman Bates
4. Pazuzu
5. Samara
6. Kayako
7. Toshio
8. Xenomorph
9. Gremlin
10. The Thing
11. Carrie
12. Cujo
13. Mr. Hyde
14. Slender Man
15. Babadook
16. Art the Clown
17. Annabelle
18. La Llorona
19. Jack Torrance
20. Damien
21. Tiffany
22. Hellraiser
23. Operanın Hayaleti
24. Zombi
25. Jeepers Creepers
26. Annie Wilkes

### K1306_01 – Son 15 yılda (2010'dan sonra) bir streaming platformunda yayınlanmış uluslararası bir dizinin adını söyle.
Granice: Yalnızca 2010 sonrası başlamış diziler sayılır, eski kült diziler ve filmler sayılmaz. Platformda ilk yayın veya dağıtım yeterlidir; Türkiye'de yayınlanıp yayınlanmadığı önemli değildir.
Osnovni popis: Stranger Things; Squid Game; La Casa de Papel; Dark; Narcos; The Crown; Bridgerton; The Witcher; Lupin; Peaky Blinders; Black Mirror; Wednesday; Ozark; Emily in Paris; Sex Education; Mindhunter; Ted Lasso; The Mandalorian; Succession; The Last of Us; House of the Dragon; The Bear; Elite; Shtisel
Novi:
1. Game of Thrones
2. Taht Oyunları
3. Vikings
4. The Walking Dead
5. Better Call Saul
6. Westworld
7. Chernobyl
8. Sherlock
9. Downton Abbey
10. The Handmaid's Tale
11. Tiger King
12. The Queen's Gambit
13. Hannibal
14. Homeland
15. True Detective
16. Fargo
17. Orange Is the New Black
18. House of Cards
19. The Boys
20. The Umbrella Academy
21. Cobra Kai
22. You
23. Locke & Key
24. Lucifer
25. 13 Reasons Why
26. Riverdale
27. The 100
28. Outlander
29. The Good Place
30. Brooklyn Nine-Nine
31. Fleabag
32. Killing Eve
33. Schitt's Creek
34. Yellowstone
35. Euphoria
36. Severance
37. Andor
38. Loki
39. WandaVision
40. The Morning Show
41. Foundation
42. Fallout
43. Shōgun
44. Baby Reindeer
45. Beef
46. Arcane
47. The Sandman
48. Altered Carbon
49. Berlin
50. Vis a Vis
51. Call My Agent
52. The Gentlemen
53. Slow Horses
54. Line of Duty
55. The Night Manager
56. Ragnarök
57. Borgen
58. The Bridge
59. Rita
60. Occupied
61. Warrior Nun
62. Sense8
63. Babylon Berlin
64. Deutschland 83
65. Kleo
66. Unorthodox
67. How to Sell Drugs Online (Fast)
68. Das Boot
69. Tribes of Europa
70. Bad Banks
71. Dogs of Berlin
72. Barbarians
73. Vienna Blood
74. Muhteşem Yüzyıl
75. Diriliş Ertuğrul
76. Kuruluş Osman
77. Kara Sevda
78. Çukur
79. Bir Başkadır
80. Atiye
81. Aşk 101
82. Sen Çal Kapımı
83. The Last Kingdom
84. Rick and Morty
85. The Blacklist
86. Gotham
87. Arrow
88. The Flash
89. Daredevil
90. The Punisher
91. The Rings of Power
92. His Dark Materials
93. Good Omens
94. Shadow and Bone
95. One Piece

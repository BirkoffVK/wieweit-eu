# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Simplon" (countries: AT, BE, DE, FR, NL, TR). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Türkçe.

Pregledaj svako pitanje i odluči. Izbaci pitanje ako:
- nije u opsegu igre (KO: vezano uz jednu zemlju ili jezik; IR: samo jedna zemlja regije ili vezano uz jezik; nac: ne pripada toj zemlji ili bi
  Nijemac / Francuz / Amerikanac dao iste odgovore);
- je mali zatvoreni skup (manje od ~15 mogućih odgovora) a nije dobra kratka lista;
- je isto pitanje kao postojeće ili kao drugo u paketu (redak „Sumnjivo“) – dvojbeno se izbacuje, rezerva to pokriva;
- granice nisu jasne ili je pitanje stručno / zbunjujuće.

Za zadržana pitanja:
- **odgovori_van**: netočni odgovori, izmišljeni nazivi, odgovori izvan pitanja ili izvan opsega, duplikati pod drugim imenom.
  Ne izbacuj pojmove samo zato što su iz drugog dijela svijeta (odgovori vrijede za Europu i obje Amerike) – mjerilo je pogled igrača.
- **rakete**: točno 2 odgovora (točni, poznati, ali neočekivani ili duhoviti) – samo ako trenutne (🚀) nisu dobre.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0802_01 – Name tavada pişirilen yiyecekler.
Granice: Sadece yiyecek adları, tam tarifler değil; tavada kızartılan veya pişirilen yiyecekler.
Odgovori: Yumurta; Köfte; Patates; Pirzola; Tavuk but; Dana biftek; Sucuk; Sosis; Karides; Mantar; Kabak; Patlıcan; Biber; Soğan; Tost; Pankek; Hellim 🚀; Gözleme; Kalamar; Tofu; Ispanak; Muz 🚀

### K0802_02 – Name kaynar suda pişirilen yiyecekler.
Granice: Sadece yiyecek adları, tam tarifler ve çorbalar değil; suda haşlanan veya kaynatılan yiyecekler.
Odgovori: Makarna; Pirinç; Patates; Yumurta; Sosis; Tavuk; Brokoli; Karnabahar; Havuç; Mısır; Fasulye; Mercimek; Nohut; Kuskus; Mantı; Bezelye 🚀; Pırasa; Ispanak; Ravioli; Knödel; Kestane 🚀

### K0803_02 – Simplon bölgesinde evde veya balkonda saksıda yetiştirilen bir bitki söyle.
Granice: Sadece saksı bitkileri, ev bitkileri ve balkon bitkileri; bahçe toprağına dikilen ağaçlar, çalılar ve sebzeler sayılmaz.
Sumnjivo: preklapanje 0.46
Odgovori: Kaktüs; Orkide; Sarısabır; Fesleğen; Sardunya; Sukulent; Menekşe; Begonya; Petunya; Ficus; Pothos; Kılıç bitkisi 🚀; Şans bambusu 🚀

### K0804_01 – Yatak odasında bulunan bir mobilya veya yatak takımı parçası söyle.
Granice: Sadece yatak odasında bulunan eşyalar sayılır (mobilya ya da yatak takımı); banyo, mutfak veya oturma odası eşyaları sayılmaz.
Odgovori: Yatak; Gardırop; Komodin; Şifonyer; Yorgan; Nevresim; Çarşaf; Yastık; Battaniye; Şilte 🚀; Baza 🚀; Yastık kılıfı

### K0804_02 – Evi süslemek için duvara asılan veya rafa ya da masaya konan bir dekoratif eşya söyle.
Granice: Sadece süs amaçlı nesneler sayılır; mobilya, lamba ve günlük kullanım eşyaları sayılmaz.
Odgovori: Tablo; Ayna; Duvar saati; Vazo; Biblo; Fotoğraf çerçevesi; Yapay çiçek; Şamdan; Kilim 🚀; Makrome 🚀; Dream catcher

### K0805_01 – Evde düzenli olarak yapılan ev işlerinden birini söyle.
Granice: Sadece evde tekrarlanan (günlük, haftalık veya aylık) işler. Tek seferlik onarımlar, evin dışındaki işler ve ev temizliği maddeleri/aletleri sayılmaz.
Odgovori: bulaşık yıkamak; çamaşır yıkamak; süpürmek; yer silmek; toz almak; yemek pişirmek; alışveriş yapmak; çöp çıkarmak; yatak toplamak; çamaşır asmak; çamaşır katlamak 🚀; ütü yapmak; sofra kurmak; sofrayı toplamak; banyo temizlemek; tuvalet temizlemek; bitkileri sulamak; evcil hayvanı beslemek; buzdolabı temizlemek; çamaşır makinesi filtresini temizlemek 🚀

### K0806_01 – Name bir kek yapmak için hamura konan gıda malzemelerinden birini.
Granice: Yalnızca hamura konan gıda maddeleri sayılır (ör. un, yumurta). Kalıplar, fırın ve mutfak aletleri ile baharatlar sayılmaz.
Odgovori: Un; Yumurta; Şeker; Tereyağı; Süt; Kabartma tozu; Sıvı yağ; Çikolata; Kakao; Yoğurt; Limon; Badem; Fındık; Ceviz; Maya; Bal; Tuz; Meyve; Bira 🚀; Mayonez 🚀

### K0901_02 – Söyle, ekmeğin ana malzeme olduğu bir yemek.
Granice: Ekmeğin ana malzeme olduğu pişirilmiş veya hazırlanmış yemekler. Ekmek türleri, sadece ekmeğin üstüne konan malzemeler ve hazır sandviç adları sayılmaz.
Sumnjivo: malo odgovora (8)
Odgovori: Semmelknödel; Ekmek çorbası; Arme Ritter; Ekmek kadayıfı; Brotpudding; Brotsuppe; Tirit 🚀; Wentelteefjes 🚀

### K0902_01 – Türkiye, Almanya, Avusturya, Fransa, Belçika ve Hollanda'da bilinen, ana malzemesi yumurta olan bir yemek söyle.
Granice: Yemeğin ana malzemesi yumurta olmalı. Hamur işleri (krep, pasta), tatlılar ve yumurtanın yalnızca süs veya garnitür olduğu yemekler sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Omlet; Sahanda yumurta; Çırpılmış yumurta; Menemen; Çılbır 🚀; Eggs Benedict; Doldurulmuş yumurta; Yumurta salatası; Senfli yumurta 🚀

### K0903_01 – Simplon ülkelerinden birkaçında Noel'de geleneksel olarak yenen bir yemek veya hamur işi söyle.
Granice: Sadece Noel'e bağlı geleneksel yemekler ve hamur işleri. En az iki Simplon ülkesinde Noel sofrasında yenmesi gerekir. Günlük yemekler, Türk tatlıları ve sadece bir ülkeye özgü olanlar sayılmaz.
Sumnjivo: malo odgovora (7)
Odgovori: Stollen; Kaz; Lebkuchen; Bûche de Noël; Speculoos 🚀; Vanillekipferl 🚀; Hindi

### K0904_01 – Bir tropikal veya egzotik meyve söyle.
Granice: Sıcak iklim meyveleri veya bölgede ithal edilen meyveler; elma, armut, üzüm, çilek, kiraz ve turunçgiller sayılmaz.
Odgovori: Muz; Ananas; Mango; Avokado; Hindistan cevizi; Papaya; Ejderha meyvesi; Liçi; Marakuya; Guava; Yıldız meyvesi 🚀; Mangostan 🚀

### K0905_01 – Simplon ülkelerinde satılan alkolsüz bir içecek markası söyle.
Granice: Sadece alkolsüz içeceklerin marka adları sayılır (gazlı içecek, meyve suyu, enerji içeceği, ice tea); bira, şarap ve alkollü içecekler, ayrıca tek bir ülkeye özgü markalar ve içecek türleri (ör. kola, gazoz) sayılmaz.
Odgovori: Coca-Cola; Pepsi; Fanta; Sprite; Red Bull; Schweppes; Lipton; Tropicana; Capri-Sun; Tango; Orangina; Sinalco; Oasis; Almdudler 🚀; Hohes C 🚀

### K0906_01 – Türkiye'de ve Almanya, Fransa, Hollanda, Avusturya ve Belçika'da satılan bir bisküvi ya da kurabiye markası söyle.
Granice: Sadece marka adı; tek bir ürün adı (ör. Oreo Double) ve genel tür adları (ör. kraker) sayılmaz.
Odgovori: Oreo; Bahlsen; Leibniz; LU; Lotus; Tuc; Verkade; Griesson; Prince 🚀; Brandt 🚀

### K1001_01 – Araç torpido gözünde genellikle bulundurulan bir fiziksel eşya söyle.
Granice: Yalnızca fiziksel eşyalar sayılır; belgelerin hukuki ayrıntıları (ruhsat, sigorta poliçesi vb.) sayılmaz. Eşya yaygın olarak orada tutulmalı.
Sumnjivo: preklapanje 0.33
Odgovori: Mendil; El feneri; Güneş gözlüğü; Şarj kablosu; Yol haritası; Tamir bandı; Sakız; Çakı; Tükenmez kalem; Yedek anahtar; Yedek gözlük 🚀; Kibrit 🚀; Kulaklık; Powerbank; Şeker; İlk yardım çantası; Bozuk para; Lastik basınç ölçer

### K1001_02 – Bir otomobil mağazasında satılan ve araca içeriden takılan ya da eklenen bir aksesuar söyle.
Granice: Yalnızca araç içine takılan veya eklenen aksesuarlar sayılır; motor veya şasi yedek parçaları sayılmaz.
Odgovori: Koltuk kılıfı; Paspas; Güneşlik; Telefon tutucu; Direksiyon kılıfı; Bel desteği; Boyun yastığı; Koltuk minderi; Oto parfüm; Araç şarj adaptörü; Bagaj filesi; Bagaj havuzu; Arka cam perdesi; Araç içi kamera; Direksiyon kilidi; Bardak tutucu; Ambiyans ışık; Taşınabilir buzdolabı 🚀; Bebek aynası 🚀

### K1002_01 – Söyle bir otomobil markası.
Granice: Simplon ülkelerinde satılmış veya satılan otomobil üreticisi markası (güncel ya da eski); tek bir model adı (ör. Golf) sayılmaz.
Odgovori: Volkswagen; Renault; Peugeot; Citroën; Opel; Ford; Toyota; Mercedes-Benz; BMW; Audi; Škoda; Fiat; SEAT; Dacia; Hyundai; Kia; Tofaş; Togg; Mazda; Honda; Nissan; Volvo; Porsche; Alfa Romeo; Tesla; Saab; Lancia; Trabant; Simca; Anadol 🚀; Wartburg 🚀

### K1002_02 – Söyle küçük bir şehir arabası modeli.
Granice: Kompakt, küçük şehir arabası modeli (ör. Twingo, Panda); bir cevap yalnızca bir modeldir, marka tek başına ve orta/üst sınıf modeller sayılmaz.
Odgovori: Twingo; 500; Panda; up!; Aygo; C1; 108; Ka; Picanto; i10; Fortwo; Corsa; Clio; Polo; Yaris; Sandero; Fiesta; Micra; Punto; Jazz; Mii; Citigo; Ignis; Zoe; Adam 🚀; Seicento 🚀

### K1003_01 – Bir araba parçası söyle, zamanla aşınan ya da ömrü biten ve değiştirilmesi gereken.
Granice: Sadece parçalar sayılır; sıvılar (yağ, fren sıvısı, antifriz) ve lastikler sayılmaz.
Odgovori: Fren balatası; Akü; Silecek lastiği; Ampul; Buji; Triger kayışı; Hava filtresi; Yağ filtresi; Yakıt filtresi; Fren diski; Amortisör; Egzoz susturucusu; Serpantin kayışı; Fren hortumu; Rotil 🚀; Debriyaj balatası 🚀

### K1003_02 – Bir akaryakıt veya motor yağı markası söyle, benzin istasyonlarında ya da yağ raflarında satılan.
Granice: Sadece akaryakıt ve motor yağı markaları sayılır; araba üreticileri sayılmaz.
Odgovori: Shell; BP; TotalEnergies; Castrol; Mobil; Esso; Aral; OMV; Opet; Petrol Ofisi; Avia; Jet; Eni; Texaco; Q8; Liqui Moly; Motul; Valvoline; Fuchs; Aytemiz; Petronas; Elf; Tamoil 🚀; Gulf 🚀

### K1004_01 – Bir ev garajında veya atölyesinde bulunabilecek bir alet söyle.
Granice: El aleti veya elektrikli alet (çekiç, matkap vb.); araba parçaları ve yedek parçalar sayılmaz.
Odgovori: Çekiç; Tornavida; Pense; Matkap; Testere; İngiliz anahtarı; Şerit metre; Taşlama makinesi; Daire testere; Zımpara makinesi; Kompresör; Keski 🚀; Mengene 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0101_01 – Söyle, denize ya da okyanusa dökülen bir nehrin adını.
Granice: Yalnızca doğrudan bir deniz ya da okyanusa (ör. Kuzey Denizi, Karadeniz, Akdeniz, Atlas Okyanusu, Manş Denizi) dökülen nehirler sayılır; başka bir nehre karışan kollar sayılmaz.
Sumnjivo: preklapanje 0.36
Odgovori: Ren; Tuna; Elbe; Seine; Loire; Weser; Rhône; Schelde 🚀; Sakarya; Kızılırmak 🚀; Yeşilırmak; Büyük Menderes; Meriç; Eider

### D0205_01 – Avrupa'daki en uzun nehirlerden birini adlandır.
Granice: Avrupa topraklarında akan büyük nehirler; Volga ve Tuna da sayılır. Yalnızca nehir adları sayılır, Avrupa dışındaki nehirler (ör. Nil, Amazon) sayılmaz.
Sumnjivo: preklapanje 0.31
Odgovori: Volga; Tuna; Ural 🚀; Dinyeper; Don 🚀; Kama; Pechora; Dinyester; Ren; Elbe; Visla; Loire; Oder

### D0206_01 – Söyle Avrupa'da bağımsız bir mikro devlet, bir enklav ya da bağımlı bir küçük bölge.
Granice: Sayılır: bağımsız mikro devletler, başka bir ülkenin içinde kalan ya da ana topraklarından kopuk küçük toprak parçaları (enklav, eksklav) ve Avrupa'daki bağımlı küçük bölgeler. Sayılmaz: büyük ülkeler ve bir ülkenin normal iç bölgeleri.
Odgovori: Monako; Vatikan; San Marino; Liechtenstein; Andorra; Cebelitarık; Jersey; Campione d'Italia; Büsingen am Hochrhein; Baarle 🚀; Kleinwalsertal; Jungholz 🚀; Llívia

### D0301_01 – Söyle, uzun bir otoyol yolculuğunda sürücülerin yolda karşılaştığı bir nesneyi, yeri veya durumu.
Granice: Yolda karşılaşılan fiziksel nesne, yer ya da durum sayılır (ör. ücret gişesi, dinlenme tesisi); trafik işaretleri ve yol çizgileri sayılmaz.
Odgovori: Benzin istasyonu; Otoyol ücret gişesi; Dinlenme tesisi; Tünel; Köprü; Trafik sıkışıklığı; Yol çalışması; Hız kamerası; Sınır kontrol noktası; Acil durum telefonu; Otoyol kavşağı; Hayvan geçidi 🚀; Gürültü siperi 🚀

### D0302_01 – Say bir trenin vagonunda veya lokomotifinde bulunan bir parçayı (içeride ya da dışarıda).
Granice: Vagon veya lokomotifin herhangi bir parçası ya da donanımı sayılır; yiyecek, bilet ve kişisel eşyalar sayılmaz.
Sumnjivo: preklapanje 0.36
Odgovori: Kapı; Pencere; Koltuk; Tekerlek; Fren; Tuvalet; Pantograf; Far; Bagaj rafı; Klima; Çatı 🚀; Hoparlör; Priz; Tampon; Kupla; Sürücü kabini; Silecek; Kapı kolu; Dış ayna; Körük; Bogi; Kum kutusu 🚀

### D0402_01 – Simplon ülkelerinde yollar veya demiryollarıyla geçilen, adıyla bilinen dağ geçitlerini söyle.
Granice: Yalnızca adıyla anılan dağ geçitleri sayılır; dağ silsileleri, tek zirveler ve sadece tünel adları sayılmaz.
Odgovori: Brenner Geçidi; Arlberg Geçidi; Semmering Geçidi 🚀; Galibier Geçidi; Tourmalet Geçidi 🚀; Izoard Geçidi; Lautaret Geçidi; Iseran Geçidi; Fernpass; Zigana Geçidi; Oberjoch Geçidi; Reschen Geçidi

### D0403_01 – Avusturya, Almanya, Belçika, Fransa, Hollanda veya Türkiye'de bir göl ya da nehirde bulunan, adı olan bir ada söyle.
Granice: Sadece tatlı su (göl veya nehir) içindeki adalar sayılır; deniz, koy veya kıyıya bitişik yarımadalar sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Île de la Cité; Donauinsel; Mainau; Herreninsel; Reichenau; Île Saint-Louis; Akdamar; Nonnenwerth 🚀; Île aux Cygnes 🚀

### D0404_01 – Bir şehrin hemen yakınındaki adı olan bir tepe, kayalık veya manzara noktası söyle.
Granice: Şehir merkezine yaklaşık 15 km'den yakın, şehirden görülebilen ya da şehre hakim bir tepe, kaya veya seyir noktası sayılır; AT, BE, DE, FR, NL veya TR'de olmalı; büyük dağ sıraları, ormanlar ve vadiler sayılmaz.
Odgovori: Montmartre; Çamlıca Tepesi; Schlossberg (Graz); Fourvière; Kahlenberg; Mönchsberg; Drachenfels; Königstuhl; Teufelsberg 🚀; Pöstlingberg; Leopoldsberg; Kapuzinerberg; Croix-Rousse; Sint-Pietersberg; Pierre Loti Tepesi; Kadifekale; Ehrenbreitstein; Müggelberge; Birkenkopf 🚀; Ankara Kalesi; Cauberg

### D0405_01 – Bölgedeki bir sulak alanın, bataklığın, turbalığın veya nehir deltasının adını söyle.
Granice: Sayılır: doğal ya da yarı doğal sulak alanlar, bataklıklar, turbalıklar, göl kıyısı kamışlıkları, ırmak deltaları ve haliçler; yapay göletler, barajlar ve kanallar sayılmaz.
Odgovori: Vadden Denizi; Camargue; Neusiedl Gölü; Hohes Venn; Biesbosch; Donau-Auen; Brière; Marais Poitevin 🚀; Oostvaardersplassen 🚀; Zeeland Deltası; Elbe Sel Ovaları; Kızılırmak Deltası; Göksu Deltası; Kuş Cenneti; Gediz Deltası; Sultan Sazlığı

### D0406_01 – Tatilcilerin iyi bildiği bir deniz veya körfezin adını söyle.
Granice: Denizler, körfezler ve koylar sayılır; göller ve nehirler sayılmaz.
Odgovori: Akdeniz; Karadeniz; Ege Denizi; Kuzey Denizi; Baltık Denizi; Adriyatik Denizi; Marmara Denizi 🚀; Manş Denizi 🚀; İyon Denizi; Antalya Körfezi; Kvarner Körfezi; Biskay Körfezi

### D0501_01 – Deniz tatili için bavula konulan bir şeyi söyle.
Granice: Eşya veya kıyafet olmalı; yiyecek ve içecekler sayılmaz.
Sumnjivo: preklapanje 0.43
Odgovori: Güneş kremi; Mayo; Bikini; Plaj havlusu; Güneş gözlüğü; Şapka; Terlik; Şort; Tişört; Plaj çantası; Yüzücü gözlüğü; Şnorkel maskesi; Pareo; Kum kalıbı seti 🚀; Yüzme kolluğu 🚀; Dudak koruyucu; After-sun losyonu; Diş fırçası; Diş macunu; Şampuan; Kitap; Kulaklık; Su geçirmez telefon kılıfı

### D0505_01 – Söyle: Denizde tatilde suda veya suyun üzerinde yapılan sporları ve etkinlikleri.
Granice: Suda veya suyun üzerinde yapılan spor ve etkinlikler sayılır; kumda yapılan sporlar (plaj voleybolu, plaj futbolu) ve kıyıda yapılan etkinlikler sayılmaz.
Odgovori: Yüzme; Sörf; Rüzgar sörfü; Uçurtma sörfü; Ayakta kürek (SUP); Tüplü dalış; Şnorkel; Jet ski; Muz teknesi; Parasailing; Su kayağı; Wakeboard; Kano; Yelkencilik; Flyboard 🚀; Sualtı avcılığı 🚀

### D0506_01 – Söyle Avrupa'daki büyük bir havalimanının adını veya bulunduğu şehri.
Granice: Uluslararası uçuşları olan, yolcu sayısı yüksek büyük havalimanları; Avrupa'da olmaları yeterli, Simplon ülkelerinde olmaları şart değil; küçük bölgesel ve kapalı havalimanları sayılmaz.
Sumnjivo: preklapanje 0.47
Odgovori: Frankfurt Havalimanı; Paris Charles de Gaulle Havalimanı; Amsterdam Schiphol Havalimanı 🚀; İstanbul Havalimanı; London Heathrow Havalimanı; Zürih Havalimanı; Wien Havalimanı; Münih Havalimanı; Brüksel Havalimanı; Berlin Brandenburg Havalimanı; Sabiha Gökçen Havalimanı; Antalya Havalimanı; Roma Fiumicino Havalimanı; Madrid Barajas Havalimanı; Barselona El Prat Havalimanı; Orly Havalimanı; Düsseldorf Havalimanı; Köln/Bonn Havalimanı; Hamburg Havalimanı; Esenboğa Havalimanı; İzmir Adnan Menderes Havalimanı; Lyon Saint-Exupéry Havalimanı; Nice Côte d'Azur Havalimanı; Salzburg Havalimanı; Milano Malpensa Havalimanı; Londra Gatwick Havalimanı; Prag Václav Havel Havalimanı; Kopenhag Kastrup Havalimanı; Cenevre Havalimanı; Marsilya Provence Havalimanı; Bordeaux-Mérignac Havalimanı; Toulouse-Blagnac Havalimanı; Stuttgart Havalimanı; Hannover Havalimanı; Nürnberg Havalimanı; Dortmund Havalimanı; Eindhoven Havalimanı; Rotterdam Lahey Havalimanı; Brüksel Charleroi Havalimanı; Liège Havalimanı; Graz Havalimanı; Innsbruck Havalimanı 🚀

### D0605_01 – Bir binanın taşıyıcı veya yapısal bir parçasını söyle.
Granice: Bir binanın inşaat yapısına ait parça ve elemanları sayılır (çatı, duvar, kiriş, temel, döşeme vb.); mobilya, dekorasyon, tesisat cihazları ve inşaat makineleri sayılmaz.
Odgovori: Çatı; Duvar; Kiriş; Temel; Döşeme; Tavan; Kolon; Merdiven; Pencere; Kapı; Balkon; Bacası; Oluk; Saçak; Çatı makası; Payanda; Lento; Hatıl 🚀; Söve 🚀; Parapet; Atkı

### D0706_01 – Sanat, tasarım, müzik veya fotoğrafçılıkla ilgili bir meslek söyle.
Granice: Ana işi resim, tasarım, heykel, müzik veya fotoğraf üretmek olan meslekler sayılır; yazı, medya ve yazılım meslekleri sayılmaz.
Odgovori: Grafik tasarımcı; Ressam; Fotoğrafçı; Müzisyen; Şarkıcı; Heykeltıraş; Besteci; Gitarist; DJ; Moda tasarımcısı; İllüstratör; Animatör; İç mimar; Karikatürist; Kostüm tasarımcısı; Seramikçi; Dövmeci 🚀; Sanat restoratörü; Lutiye 🚀

### D0801_01 – Fırında pişirilen ya da kavrulan, Simplon ülkelerinde bilinen bir yemek söyle.
Granice: Sadece hazır yemekler sayılır; tek malzemeler (un, et, patates gibi) ve sadece tatlandırıcılar sayılmaz, yemeğin fırında pişmesi ya da kavrulması esas olmalı.
Odgovori: Pizza; Lazanya; Börek; Lahmacun; Pide; Mussaka; Quiche; Gratan; Elmalı strüdel; Fırında tavuk; Sufle; Rosbif; Karnıyarık 🚀; Kumpir 🚀

### D0803_01 – Simplon bölgesinde bahçelerde ve parklarda sık dikilen bir ağaç ya da çalı söyle.
Granice: Yalnızca insanların ağaç veya çalı olarak tanıdığı bitkiler sayılır; çiçekler, otlar, sebzeler ve çimler sayılmaz.
Sumnjivo: preklapanje 0.48
Odgovori: Gül; Elma ağacı; Kiraz ağacı; Armut ağacı; Ceviz ağacı; Çam ağacı; Akçaağaç; Çınar; At kestanesi; Huş ağacı; Meşe; Kayın; Kavak; Söğüt; Ihlamur; Servi; Ladin; Ardıç; Defne; Şimşir; Ortanca; Leylak; Mersin; Akasya; Forsitya; Zakkum 🚀; Ginkgo 🚀

### D0804_01 – Mutfakta veya yemek odasında bulunan bir mobilya ya da sabit parça söyle.
Granice: Evlerde mutfak veya yemek odasında bulunan mobilya ve sabit parçalar (dolap, tezgâh, masa, sandalye vb.) sayılır; buzdolabı, ocak, fırın gibi cihazlar ve mutfak aletleri sayılmaz.
Odgovori: Masa; Sandalye; Dolap; Tezgâh; Evye; Çekmece; Büfe; Vitrin; Tabure; Raf; Banko 🚀; Ada 🚀

### D0805_01 – Evde çöp kutusuna ya da geri dönüşüm kutusuna atılan bir nesneyi söyle.
Granice: Sadece evde atılan veya geri dönüşüme verilen somut nesneler sayılır; yiyecek artıkları, ev temizlik maddeleri ve ev işleri sayılmaz.
Odgovori: Cam şişe; Plastik şişe; Gazete; Karton kutu; Teneke kutu; Plastik poşet; Dergi; Kağıt; Plastik kap; Kağıt torba; Yumurta kolisi; Kağıt mendil; Sigara izmariti 🚀; Tetra Pak 🚀

### D0901_01 – Pizzanın üstüne sık konan bir malzeme söyle.
Granice: Sadece pizzanın üstüne konan malzemeler sayılır (ör. peynir, et, sebze); pizza adları, hamur ve soslar sayılmaz.
Sumnjivo: preklapanje 0.35
Odgovori: Mozzarella; Salam; Mantar; Zeytin; Jambon; Ananas 🚀; Biber; Soğan; Mısır; Sucuk; Döner eti 🚀; Ton balığı; Sosis; Kapari; Roka; Feta; Karides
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30101_01 – Söyle, doğrudan bir denizin kıyısında bulunan bir şehrin ya da kasabanın adını.
Granice: Şehir veya kasaba doğrudan bir denize kıyısı olmalı; göl kıyısındaki yerler, nehir kıyısındaki yerler ve kıyısı olmayan yerler sayılmaz.
Sumnjivo: preklapanje 0.40
Odgovori: İstanbul; İzmir; Antalya; Marseille; Nice; Oostende; Den Haag 🚀; Kiel; Calais; Dunkerque; Le Havre; Brest; Toulon; Cannes; Mersin; Trabzon; Bodrum; Samsun; Kuşadası; Marmaris; Fethiye; Alanya; Cherbourg; Boulogne-sur-Mer; Saint-Malo; La Rochelle; Antibes; Saint-Tropez; Vlissingen; Cuxhaven; Flensburg; Wismar; Wilhelmshaven; Tekirdağ; İskenderun; Sinop; Ordu; Giresun; Rize; Blankenberge; Knokke-Heist 🚀; De Panne; Ajaccio; Hyères; Dieppe; Le Touquet; Lorient; Sète; Menton; Zandvoort; Den Helder; IJmuiden; Harlingen; Büsum; Sassnitz; Binz; Hoek van Holland

### D30102_01 – Avrupa ya da Asya'da nüfusu bir milyonu aşan bir şehri söyle.
Granice: Şehrin kendi nüfusu veya büyükşehir nüfusu bir milyonun üzerinde olmalı; ülke, eyalet veya bölge adları ve bir milyondan küçük şehirler sayılmaz.
Sumnjivo: preklapanje 0.37
Odgovori: İstanbul; Ankara; İzmir; Bursa 🚀; Berlin; Hamburg; München; Köln; Wien; Paris; London; Madrid; Roma; Moskova; Sankt Petersburg; Kazan 🚀; Kyiv; Minsk; Bakü; Tahran; Tokyo; Pekin; Şanghay; Mumbai; Yeni Delhi; Seul; Bangkok

### D30106_01 – Eski Sovyet cumhuriyetlerinden birinin başkentinin adını söyle.
Granice: Yalnızca bugün bağımsız olan 15 eski Sovyet cumhuriyetinin (Rusya dahil) resmi başkentleri sayılır; eyalet merkezleri ve eski başkentler sayılmaz.
Odgovori: Moskova; Kiev; Minsk; Tallinn; Riga; Vilnius; Kişinev; Tiflis; Erivan; Bakü; Astana 🚀; Taşkent; Bişkek 🚀; Duşanbe; Aşkabat

### D30202_01 – İki veya daha fazla ülkenin sınırında yer alan bir göl adını söyle.
Granice: Göl, en az iki ülkenin topraklarını paylaşmalı ya da aralarında sınır oluşturmalıdır; yalnızca tek bir ülkenin içinde kalan göller ve nehirler sayılmaz.
Odgovori: Bodensee; Cenevre Gölü; Lago Maggiore; Lugano Gölü; Neusiedler See 🚀; Ohrid Gölü; Prespa Gölü; Peipus Gölü 🚀; Şkodra Gölü; Doiran Gölü

### D30204_01 – Avrupa veya Asya'daki bir deniz, körfez ya da boğazın adını söyle.
Granice: Avrupa'da ya da Asya'da bulunan bir deniz, körfez, koy veya boğaz sayılır; okyanuslar, göller ve nehirler sayılmaz.
Sumnjivo: preklapanje 0.45
Odgovori: Akdeniz; Karadeniz; Ege Denizi; Marmara Denizi; Kuzey Denizi; Baltık Denizi; İstanbul Boğazı; Çanakkale Boğazı; Cebelitarık Boğazı; Manş Denizi; Adriyatik Denizi; İyon Denizi; Hazar Denizi 🚀; Azak Denizi 🚀; Tirenn Denizi; Kerç Boğazı; Øresund; Biskay Körfezi; Fin Körfezi; Botnia Körfezi; Hürmüz Boğazı; Bab-ül-Mendeb

### D30205_01 – Alpler'deki adı verilmiş bir dağ zirvesini adlandır.
Granice: Tek bir zirve sayılır, dağ sırası veya dağ grubu sayılmaz; Alpler içindeki her ülkenin zirvesi geçerlidir, Alpler dışındaki dağlar (ör. Pireneler, Kafkaslar) geçersizdir.
Sumnjivo: preklapanje 0.40
Odgovori: Mont Blanc; Matterhorn; Zugspitze; Großglockner; Eiger; Jungfrau; Watzmann; Mönch 🚀; Triglav 🚀; Dachstein; Ortler; Großvenediger; Monte Rosa; Piz Bernina; Weisshorn; Wildspitze; Piz Buin; Barre des Écrins; Grand Combin; Pelvoux

### D30401_01 – Tuzlu ya da mineralli suyu olan bir göl adını söyle.
Granice: Sadece suyu belirgin biçimde tuzlu, acı, sodalı ya da mineralli olan göller sayılır; deniz, kaplıca havuzu ve sadece içme suyu sunan göller sayılmaz.
Sumnjivo: malo odgovora (8)
Odgovori: Tuz Gölü; Van Gölü; Acıgöl; Burdur Gölü; Salda Gölü 🚀; Eber Gölü; Neusiedler See; Salziger See 🚀

### D30405_01 – Bölgenin yüksek dağlarında (Alpler) yaşayan yabani bir hayvanın adını söyle.
Granice: Sadece yüksek dağ bölgelerinde yaşayan yabani hayvanlar sayılır; evcil hayvanlar ve sadece ovalarda ya da şehirlerde yaşayan hayvanlar sayılmaz.
Sumnjivo: preklapanje 0.40
Odgovori: Dağ keçisi; Alp yaban keçisi; Alp marmotu; Altın kartal; Sakallı akbaba 🚀; Kar tavuğu; Vaşak; Kurt; Kızıl geyik; Dağ tavşanı 🚀

### D30603_01 – Binada ısıya, soğuğa, sese veya neme karşı yalıtım için kullanılan bir malzeme söyle.
Granice: Sadece yalıtım işlevi gören malzemeler sayılır; yapıştırıcılar, dolgu maddeleri, contalar ve çatı veya cephe kaplamaları sayılmaz.
Odgovori: Taş yünü; Cam yünü; Strafor; Ekstrüde polistiren; Poliüretan köpük; Mantar; Perlit; Köpüklü cam; Koyun yünü 🚀; Kenevir 🚀

### D30606_01 – Ev duvarlarında kullanılan bir boya rengini söyle.
Granice: Yalnızca renk adları sayılır (ton ve açıklık belirtenler de olur, örneğin "açık mavi"); marka adları, renk kodları ve sadece boya türleri (mat, parlak vb.) sayılmaz.
Odgovori: Beyaz; Krem; Fildişi; Bej; Gri; Açık gri; Antrasit 🚀; Siyah; Lacivert; Mavi; Açık mavi; Turkuaz; Yeşil; Zeytin yeşili; Nane yeşili 🚀; Sarı; Hardal sarısı; Kırmızı; Bordo; Turuncu; Şeftali; Pembe; Somon; Mor; Lila; Kahverengi; Taba; Kum rengi

### D30803_01 – Bahçede yaşayan ya da bahçede sık görülen bir hayvan söyle.
Granice: Bahçede, çiçeklikte, sebze bahçesinde veya çevresinde yaşayan ya da düzenli uğrayan böcek, kuş, sürüngen, kurbağa veya küçük memeli sayılır; çiftlik hayvanları ve bahçe dışında yaşayan hayvanlar sayılmaz.
Odgovori: Karınca; Solucan; Uğur böceği; Arı; Kelebek; Sinek; Örümcek; Kuş; Kedi; Serçe; Güvercin; Kirpi; Kurbağa; Kertenkele; Salyangoz; Çekirge; Sümüklü böcek 🚀; Köstebek 🚀; Karatavuk; Sincap; Eşek arısı; Güve; Ebabil; Yusufçuk; Ağaçkakan

### D31001_01 – Araç radyosu, hoparlör veya amplifikatör üreten bir marka söyle.
Granice: Sayılır: araca takılan ses ürünleri (radyo, hoparlör, amplifikatör) üreten markalar. Sayılmaz: araba üreticilerinin markaları, model adları ve araç ses sistemi üretmeyen markalar.
Odgovori: Blaupunkt; Pioneer; Sony; Bosch; Kenwood; JVC; Alpine; JBL; Panasonic; Clarion; Becker; Focal; Bose; Philips 🚀; Nakamichi; Infinity; Harman Kardon; Rockford Fosgate; Hertz; Grundig 🚀; Caliber; Mac Audio; Eton; Audison; Helix

### D31101_01 – Bir doktor muayenehanesinde kullanılan alet ve cihazları söyle.
Granice: Yalnızca muayene ve tedavide kullanılan araç ve cihazlar sayılır; ilaçlar, hastalıklar, mobilya ve diğer oda eşyaları sayılmaz.
Sumnjivo: preklapanje 0.40
Odgovori: Stetoskop; Termometre; Tansiyon aleti; Şırınga; Tartı; Boy ölçer; EKG cihazı; Ultrason cihazı; Otoskop; Oftalmoskop; Reflex çekici 🚀; Dil basacağı 🚀; Muayene feneri; Nabız oksimetresi; Glukometre; Nebulizatör; Röntgen cihazı; Defibrilatör; Lanset; Pens

### D31202_01 – Kıyafetlerin altına giyilen ya da uyurken giyilen bir iç giyim veya gece giysisi parçası söyle.
Granice: Dış giyim (tişört, pantolon, elbise vb.), plaj kıyafeti ve spor giysileri sayılmaz; iç çamaşırı ve uyku kıyafetleri sayılır.
Odgovori: iç çamaşırı; külot; sütyen; pijama; gecelik; don; boxer; slip; tanga; korse 🚀; jartiyer 🚀

### D31306_01 – Hastane, okul, ofis, polis karakolu ya da restoran gibi bir iş veya okul ortamında geçen bir dizinin adını söyle.
Granice: Sayılır: dizinin ana geçtiği yer bu mekânlardan biri olmalı (hastane, okul, ofis, karakol, restoran). Sayılmaz: sadece bir karakterin mesleğinin geçmesi, ana mekânı ev, sokak veya kent olan diziler.
Odgovori: Grey's Anatomy; Dr. House; Scrubs; Acil; Die Schwarzwaldklinik 🚀; In aller Freundschaft; Behzat Ç.; Hill Street Blues; The Office; Stromberg 🚀; Büro Büro; The Bear; Glee; Beverly Hills, 90210; Saved by the Bell; Sex Education; Elite; Kommissar Rex; Cheers

### D31404_01 – Türkiye'de ya da Almanya, Fransa, Hollanda, Avusturya ve Belçika'da sirkte veya sokakta gösteri yapan bir sanatçı türünü söyle.
Granice: Sadece gösteri sanatçısı türü sayılır (sirk, sokak ya da sahne gösterisi); müzisyenler, şarkıcılar, oyuncular ve belirli bir sirk ya da gösteri grubunun adı sayılmaz.
Odgovori: Jonglör; Palyaço; Akrobat; Sihirbaz; Pandomim sanatçısı; Ateş yutucu; Cambaz; Trapez sanatçısı; Kukla sanatçısı; Kontorsiyonist; Ventrilokist; Monosiklet sürücüsü; Canlı heykel 🚀; Kılıç yutucu 🚀; Hipnozcu

### D31801_01 – Söyle: Avusturya, Belçika, Almanya, Fransa, Hollanda ya da Türkiye'den hangi kulüpler UEFA Şampiyonlar Ligi'nde maç yaptı?
Granice: Sayılan kulüpler yalnızca bu altı ülkeden olmalı ve Şampiyonlar Ligi'nin grup aşamasında ya da eleme turlarında en az bir maç yapmış olmalı. Milli takımlar, Avrupa Kupası veya UEFA Kupası'ndaki maçlar ve Şampiyonlar Ligi'nde hiç oynamamış kulüpler sayılmaz.
Odgovori: Bayern Münih; Borussia Dortmund; Bayer Leverkusen; RB Leipzig; Schalke 04; Werder Bremen; VfB Stuttgart; Eintracht Frankfurt; Borussia Mönchengladbach; Red Bull Salzburg 🚀; Anderlecht; Club Brugge; Paris Saint-Germain; Olympique Marseille; Olympique Lyon; AS Monaco; Girondins Bordeaux; Ajax; PSV Eindhoven; Feyenoord 🚀; Galatasaray; Fenerbahçe; Beşiktaş

### D31902_01 – Kar veya buz sporlarında yarışmış ünlü bir sporcunun adını söyle.
Granice: Gerçek bir sporcunun adı ve soyadı yazılır; takım, antrenör veya sadece ülke adı sayılmaz. Sporcu AT, BE, DE, FR, NL veya TR'den olabilir; yalnızca kayak, kayak atlama, biatlon, kayak-kros ya da pateni gibi kar ve buz sporlarında yarışmış olmalı.
Odgovori: Marcel Hirscher; Hermann Maier; Toni Sailer; Magdalena Neuner; Annemarie Moser-Pröll; Felix Neureuther; Maria Höfl-Riesch; Georg Hackl; Claudia Pechstein; Sven Kramer; Ireen Wüst; Martin Fourcade; Jean-Claude Killy; Sven Hannawald 🚀; Thomas Morgenstern; Gregor Schlierenzauer; Anna Fenninger; Benjamin Raich; Katja Seizinger; Anni Friesinger; Marianne Timmer; Suzanne Schulting; Uschi Disl; Jens Weissflog; Martin Schmitt; Andreas Goldberger; Kjeld Nuis; Tessa Worley; Perrine Laffont; Jorien ter Mors; Evi Sachenbacher-Stehle; Sjinkie Knegt 🚀

### D32101_01 – Baharda çiçek açan bir ağaç veya çalı türünü söyle.
Granice: Baharda belirgin çiçekleriyle tanınan ağaç ve çalılar sayılır; yalnızca yaprak rengiyle öne çıkanlar, otsu bitkiler ve çiçekleri önemsiz türler sayılmaz.
Sumnjivo: preklapanje 0.33
Odgovori: Elma ağacı; Kiraz ağacı; Erik ağacı; Armut ağacı; Leylak; Magnolya; Kayısı ağacı; Badem ağacı; Şeftali ağacı; Forsitya; Erguvan 🚀; Kızılcık 🚀

### D32103_01 – Ormanda yenmesi tehlikeli, zehirli bir mantar söyle.
Granice: Ormanda doğal olarak biten ve yenildiğinde ciddi zehirlenmeye ya da ölüme yol açan mantarlar sayılır; yenebilir mantarlar ve kültür mantarları sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Sinek mantarı; Ölüm melekesi; Beyaz ölüm meleği; Şeytan mantarı; Zeytin mantarı 🚀; Kırışık mantar 🚀; Galerina; Cortinarius orellanus; Entoloma sinuatum
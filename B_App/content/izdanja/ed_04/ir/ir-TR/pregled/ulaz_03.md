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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0502_01 – Avrupa'da kısa bir şehir tatili (hafta sonu gezisi) için sıkça tercih edilen şehirleri söyle.
Granice: Sadece Avrupa'daki şehirler sayılır; ülke adları, bölgeler, köyler ve doğa alanları sayılmaz.
Odgovori: Paris; Amsterdam; Roma; Londra; Barselona; Prag; Viyana; Berlin; Budapeşte; Brüksel; Münih; Lizbon; Venedik; Istanbul; Madrid; Floransa; Milano; Kopenhag; Stockholm; Porto; Köln; Hamburg; Brugge 🚀; Krakow 🚀

### K0601_01 – Bahçede elle kullanılan bir alet söyle.
Granice: Sadece elle kullanılan bahçe ve tarla aletleri; motorlu aletler (çim biçme makinesi, motorlu testere, tırpan motoru) ve bahçe dışı aletler sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Kürek; Tırmık; Çapa; Budama makası; Bahçe çatalı; El çapası; Kazma; Bahçe testeresi 🚀; Ot sökücü 🚀

### K0602_01 – Çiftlikte kullanılan bir makine veya araç söyle.
Granice: Traktör, biçerdöver, pulluk gibi çiftlikte kullanılan araç ve makineler sayılır; kürek, tırmık, orak gibi el aletleri sayılmaz.
Odgovori: Traktör; Biçerdöver; Pulluk; Römork; Yükleyici 🚀; Kültivatör; Balya makinesi; Sulama pompası; Süt sağma makinesi; Pulverizatör; Sağım robotu 🚀

### K0603_01 – Yapıda yapıştırmak, boşluk doldurmak veya contalamak için kullanılan bir malzeme veya ürün söyle.
Granice: İnşaat veya tadilatta kullanılan madde ya da ürün sayılır; alet ve boya sayılmaz.
Odgovori: Silikon; Tutkal; Alçı; Harç; Epoksi; Montaj köpüğü; Şpakle; Derz dolgusu; Seramik yapıştırıcısı; Pencere kiti; Akrilik dolgu; Katran 🚀; Kazein tutkalı 🚀

### K0603_02 – Bir çatıyı veya dış duvarı kaplamak için kullanılan bir malzeme söyle.
Granice: Çatı veya dış cephe kaplaması sayılır; iç duvar boyası, çerçeve ve kirişler sayılmaz.
Odgovori: Kiremit; Cam; Arduvaz; Çinko; Bakır; Kurşun; Trapez sac; Şingıl; Fiber çimento; Alüminyum kompozit panel; Bitümlü membran; PVC membran; Ondüle levha 🚀; Saz 🚀

### K0604_01 – Name kapı veya pencere donanımına ait bir parçayı.
Granice: Kapı ve pencerelere takılan tek tek donanım parçaları (menteşe, kilit, kol, sürgü vb.) sayılır; kapı veya pencerenin kendisi, cam ve duvara sabitleme malzemeleri (dübel, vida) sayılmaz.
Odgovori: menteşe; kilit; kapı kolu; kulp; sürgü; pencere kilidi; kapı kapatıcı; zincir kilit; kapı dürbünü 🚀; kilit silindiri; rozet; kapı durdurucu 🚀

### K0605_01 – Simplon bölgesinde bilinen bir yol veya altyapı yapısını söyle.
Granice: Büyük yol, köprü, tünel, baraj ya da benzeri kamusal yapılar sayılır; tek bir binanın veya şehir sokağının adı sayılmaz.
Sumnjivo: malo odgovora (7)
Odgovori: Köprü; Tünel; Baraj; Otoyol; Kavşak; Viyadük 🚀; Dalgakıran 🚀

### K0605_02 – Simplon bölgesinde bilinen bir bina türünü, kullanım amacına veya biçimine göre söyle.
Granice: Bir binanın işlevi ya da görünüşüne göre adı sayılır (ör. konut, ibadet, sanayi); tek bir ülkeye özgü resmi adlar ve yapı malzemeleri sayılmaz.
Sumnjivo: malo odgovora (9)
Odgovori: Ev; Kilise; Cami; Fabrika; Okul; Hastane; Depo; Kümes 🚀; Samanlık 🚀

### K0606_01 – Odaları süslemek için kullanılan bir ev tekstili ürününü söyle.
Granice: Perde, tül, yastık, battaniye ve benzeri kumaş ürünler sayılır. Halı ve kilim gibi yer kaplamaları, giysiler ve metreyle satılan ham kumaş sayılmaz.
Odgovori: Perde; Tül; Stor; Yastık; Kırlent 🚀; Battaniye; Yorgan; Nevresim takımı; Masa örtüsü; Duvar halısı 🚀; Minder

### K0606_02 – Evlerde kullanılan bir lamba veya aydınlatma armatürünü söyle.
Granice: Odalarda ve evin içinde kullanılan lambalar ve armatürler (tavan, duvar, masa, ayaklı) sayılır. Araç farları, sokak aydınlatması ve el feneri sayılmaz.
Odgovori: Avize; Abajur; Ampul; Masa lambası; Lambader; Aplik; Spot; Plafonyer; Gece lambası; Floresan; Lüster; Sarkıt; Gaz lambası 🚀; Petrol lambası 🚀

### K0701_01 – Say evde bir şeyi tamir eden ya da kuran meslek sahibi kişileri.
Granice: Evde tamir, bakım veya montaj için gelen zanaatkârlar (ör. elektrikçi, tesisatçı); şantiyedeki inşaat işçileri, sürücüler ve doktorlar hariç.
Odgovori: Elektrikçi; Tesisatçı; Boyacı; Marangoz; Çilingir; Duvarcı; Kombi teknisyeni; Beyaz eşya teknisyeni; Sıvacı; Fayansçı; Cam ustası; Klima teknisyeni; Parkeci; Döşemeci 🚀; Bacacı 🚀; Asansör teknisyeni; Bahçıvan

### K0702_01 – Name bir doktor uzmanlık dalını (hangi konuda uzman olduğunu).
Granice: Hekimin uzmanlık alanı, ör. kalp doktoru; hemşireler, hastane bölümleri/servisleri ve muayene türleri sayılmaz.
Odgovori: Kardiyolog; Nörolog; Dermatolog; Ortopedist; Göz doktoru; Kulak burun boğaz uzmanı; Psikiyatrist; Pediatrist; Diş hekimi; Ürolog; Onkolog; Jinekolog; Dahiliye uzmanı; Anestezist; Plastik cerrah; Beyin cerrahı; Genel cerrah; Radyolog; Patolog; Endokrinolog; Gastroenterolog; Nefrolog; Hematolog; Pulmonolog; Kalp cerrahı; Alerji uzmanı; Enfeksiyon hastalıkları uzmanı; Hepatolog; Romatolog; Geriatri uzmanı; Fizyatrist; Adli tıp uzmanı 🚀; Androloğ 🚀

### K0702_02 – Name bir tıbbi alet veya cihazı (doktorların ya da hemşirelerin muayenede veya tedavide kullandığı).
Granice: İlaçlar, muayene türleri, görüntüleme cihazları (röntgen, MR, ultrason) ve hastane bölümleri sayılmaz.
Odgovori: Stetoskop; Tansiyon aleti; Termometre; Şırınga; Oksijen tüpü; Neşter; Steril eldiven; Sedye; Hasta yatağı; Defibrilatör; Ventilatör; Hasta monitörü; Glukometre; Pens; Dil basacağı 🚀; Pulse oksimetre; İnfüzyon pompası; Nebulizatör; Otoskop; Oftalmoskop; Refleks çekici 🚀

### K0703_01 – Eskiden yaygın olan ama bugün çok az kalmış ya da tamamen ortadan kalkmış bir meslek adını söyle.
Granice: Sadece Simplon ülkelerinde bilinen, geçmişte yaygın olan ve bugün nadiren görülen veya artık olmayan meslekler sayılır. Ahşap ve metal işleriyle ilgili el sanatları sayılmaz.
Odgovori: Fenerci; Santral operatörü; Telgrafçı; Arabacı; Tellal 🚀; Ayakkabı boyacısı; Bacacı; Sütçü; Buzcu 🚀; Makas bileyici

### K0703_02 – Kumaş, kıyafet veya halı üreten ya da onaran bir meslek adını söyle.
Granice: Sayılır: Kumaş, giysi, şapka, kürk, halı veya örgü üreten ya da tamir eden el sanatı veya zanaat meslekleri. Sayılmaz: Sadece satış yapan dükkân, fabrika işçiliği ve ayakkabıcılık.
Sumnjivo: malo odgovora (8)
Odgovori: Terzi; Dokumacı; Örücü; Halıcı; Şapkacı; Kürkçü 🚀; Boyacı; Keçeci 🚀

### K0705_01 – Bir ödeme yönteminin ya da para hizmetinin adını söyle.
Granice: Yaygın ödeme şekilleri ve para gönderme veya para yönetme hizmetleri sayılır; banka adları, kripto borsaları ve tek bir ülkeye özel uygulamalar sayılmaz.
Odgovori: Nakit; Kredi kartı; Banka kartı; Banka havalesi; PayPal; Apple Pay; Google Pay; Western Union; Çek; iDEAL; Klarna; Revolut; Wise; Bancontact; Paysafecard 🚀; Tikkie 🚀

### K0705_02 – Şirketlerin veya kişilerin iş ve ticarette kullandığı bir belgenin ya da formun adını söyle.
Granice: Ticari işlerde, satışta, sözleşmede veya idari işlerde kullanılan resmi ya da yaygın belgeler sayılır; ofis eşyaları ve finans mesleklerine ait şeyler sayılmaz.
Odgovori: Fatura; Sözleşme; Teklif; Makbuz; Sipariş; Özgeçmiş; Sigorta poliçesi; Vergi beyannamesi; Garanti belgesi; Teminat mektubu; Proforma fatura 🚀; İrsaliye 🚀

### K0706_02 – Bir bilgisayar dosya türü veya dosya uzantısı söyle.
Granice: Belge, resim, ses, video, arşiv veya program dosyalarının yaygın türleri ve uzantıları. Programlama dilleri ve sistem dosyaları hariç.
Odgovori: PDF; JPG; PNG; MP3; MP4; DOCX; ZIP; XLSX; PPTX; TXT; GIF; EXE; RAR; HTML; CSV; WAV; AVI; MOV; ISO 🚀; PSD 🚀; SVG; BMP; TIFF; 7Z; MKV; EPUB; JSON; XML; DWG

### K0801_01 – Name bir yiyecek veya içecek, mikrodalga fırında ısıtılabilir ya da pişirilebilir.
Granice: Sadece yiyecek ve içecekler sayılır; kaplar, tabaklar ve cihazlar sayılmaz.
Odgovori: Çorba; Pilav; Patlamış mısır; Patates; Süt; Çay; Kahve; Makarna; Pizza; Tavuk; Sebze; Çikolata; Ekmek; Balık; Lazanya; Omlet; Kakao; Tereyağı 🚀; Bebek maması 🚀

### K0801_02 – Name bir ev aletleri markası, Simplon genelinde satılır.
Granice: Sadece cihaz markaları sayılır (ör. ocak, buzdolabı, süpürge); mağaza ya da zincir adları sayılmaz.
Odgovori: Bosch; Siemens; Philips; Braun; Dyson; Samsung; LG; Miele; Tefal; Electrolux; AEG; Whirlpool; Beko; De'Longhi; Nespresso; Moulinex; Rowenta; Krups; Smeg; Arçelik; Kenwood; KitchenAid; Russell Hobbs; Gorenje 🚀; Severin 🚀
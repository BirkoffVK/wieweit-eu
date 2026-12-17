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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1004_02 – Bir arabanın bagajında genellikle bulunan bir eşya söyle.
Granice: Günlük hayatta bagajda taşınan eşya; yedek lastik, kriko, reflektör gibi arıza ekipmanları sayılmaz.
Odgovori: Valiz; Alışveriş torbası; Şemsiye; Battaniye; Spor çantası; Bebek arabası; Kar küreği; Piknik sepeti; Su şişesi; Katlanır sandalye; Kayak çantası 🚀; Çadır 🚀

### K1005_01 – Söyle: evde prize takılıp şebeke elektriğiyle çalışan bir cihaz.
Granice: Sadece prize takılarak şebeke elektriğiyle çalışan veya şarj olan cihazlar sayılır. Pille çalışanlar, USB ile beslenenler ve yalnızca kablo ya da adaptör sayılmaz.
Sumnjivo: preklapanje 0.35
Odgovori: Buzdolabı; Çamaşır makinesi; Bulaşık makinesi; Fırın; Mikrodalga fırın; Elektrikli süpürge; Ütü; Televizyon; Saç kurutma makinesi; Su ısıtıcısı; Kahve makinesi; Tost makinesi; Blender; Klima; Elektrikli ısıtıcı; Dondurucu; Masa lambası; Bilgisayar; Kurutma makinesi; Davlumbaz; Robot süpürge; Akvaryum ısıtıcısı 🚀; Tuz lambası 🚀

### K1005_02 – Söyle: evde USB kablosuyla şarj edilen veya USB'den beslenen bir cihaz.
Granice: Sadece USB kablosuyla (USB-A, USB-C veya micro USB) şarj edilen ya da USB'den çalışan cihazlar sayılır. Şebeke fişiyle çalışan adaptörler ve yalnızca USB şarj aleti sayılmaz.
Odgovori: Akıllı telefon; Tablet; Dizüstü bilgisayar; Kablosuz kulaklık; Akıllı saat; Powerbank; Bluetooth hoparlör; Kablosuz fare; Oyun kumandası; Kablosuz klavye; E-kitap okuyucu; Elektrikli diş fırçası; Aksiyon kamerası; Fitness bandı; Şarjlı led fener; Elektrikli tıraş makinesi; USB'li mini buzdolabı 🚀; USB'li ısıtmalı battaniye 🚀

### K1006_01 – Televizyon, ses cihazı veya ev aleti üreten bilinen bir marka söyle.
Granice: Sadece üretici markası, model adı değil. Marka televizyon, ses cihazı veya ev elektroniği/aleti üretmiş olmalı ve birden fazla Simplon ülkesinde bilinmeli.
Sumnjivo: preklapanje 0.44
Odgovori: Samsung; LG; Sony; Philips; Bosch; Siemens; Panasonic; Miele; Electrolux; Bose; Yamaha; Bang & Olufsen; Grundig; Thomson; Sharp; Toshiba; Hisense; Vestel; Arçelik; Beko; AEG; Whirlpool; Pioneer; JVC; Telefunken; Marantz; Blaupunkt 🚀; Denon 🚀

### K1006_02 – Tipik bir oturma odasında bulunan elektronik bir cihaz söyle.
Granice: Çoğu evde oturma odasında bulunan elektronik cihaz. Mutfak aletleri ve kişisel bakım cihazları sayılmaz.
Odgovori: Televizyon; Oyun konsolu; Hoparlör; Modem; Soundbar; Subwoofer; Blu-ray oynatıcı; Uydu alıcısı; Akıllı hoparlör; Müzik seti; Projektör; Streaming-Stick 🚀; Dijital fotoğraf çerçevesi 🚀

### K1101_01 – Name yaygın bir hastalık.
Granice: Yaygın, herkesin bildiği hastalıklar; nadir hastalıklar, yaralanmalar ve tek başına semptomlar (ör. baş ağrısı) sayılmaz.
Odgovori: Grip; Soğuk algınlığı; Kızamık; Suçiçeği; Kabakulak; Diyabet; Yüksek tansiyon; Astım; Migren; Alerji; Bronşit; Zatürre; Sinüzit; Kulak iltihabı; Mide yanması; Gastrit; Mantar enfeksiyonu 🚀; Boğaz iltihabı; İdrar yolu enfeksiyonu; Hepatit; Zona; Romatizma; Anemi; Osteoporoz; Depresyon; Kanser; Egzama; Akne; Gut 🚀

### K1101_02 – Name bir ilaç markası (tablet veya krem).
Granice: Simplon genelinde satılan bilinen tablet ve krem markaları; etken madde adları, şurup ve spreyler sayılmaz.
Odgovori: Aspirin; Nurofen; Voltaren; Bepanthen 🚀; Betadine; Imodium; Allegra; Canesten 🚀; Zovirax; Dolormin; Thomapyrin

### K1103_01 – Sağlık hizmetlerinde çalışan, doktor olmayan bir meslek söyle.
Granice: Sadece sağlık alanındaki meslekler zählt; Doktoren und medizinische Fachrichtungen (Uzmanlık dalları) zählen nicht, ebenso keine Körperteile.
Odgovori: Hemşire; Eczacı; Psikolog; Fizyoterapist; Ebe; Diyetisyen; Paramedik; Optisyen; Radyoloji teknisyeni; Tıbbi laborant; Logoped; Podolog; Ergoterapist 🚀; Diş teknisyeni 🚀

### K1104_01 – Name rahatlamak ve stresi azaltmak için yapılan bir etkinliği.
Granice: Kişinin kendisinin yaptığı bir aktivite (spor, hobi, meditasyon vb.) sayılır; ilaç, bitki çayı ve tatil yeri sayılmaz.
Odgovori: Yoga; Meditasyon; Yürüyüş; Müzik dinlemek; Kitap okumak; Sauna; Türk hamamı; Masaj; Yüzmek; Nefes egzersizi; Bahçe işi; Resim yapmak; Örgü örmek; Enstrüman çalmak; Bisiklet sürmek; Kuş gözlemciliği 🚀; Akvaryum izlemek 🚀; Tai Chi; Pilates; Yapboz yapmak; Günlük yazmak

### K1105_01 – Name sporda vücudu korumak için giyilen veya takılan koruyucu parçaları.
Granice: Yalnızca vücutta giyilen ya da takılan koruyucu parçalar sayılır (ör. kask, dizlik). Top, raket, forma ve ayakkabı sayılmaz.
Odgovori: Kask; Dizlik; Dirseklik; Bilek koruyucu; Ağız koruyucu; Koruyucu gözlük; Yüz maskesi; İncik koruyucu; Göğüslük; Omuzluk; Boks eldiveni; Boyunluk 🚀; Suspensuar 🚀

### K1105_02 – Name bilinen esneme ve kondisyon egzersizlerini.
Granice: Yalnızca adıyla anılan belirli hareketler sayılır (ör. şınav, çömelme). Genel kavramlar (ör. koşu, yüzme, fitness) ve spor dalları sayılmaz.
Odgovori: Şınav; Çömelme; Mekik; Plank; Barfiks; Öne adım; Köpek pozu; Güneşe selam; Dağcı; Burpee 🚀; Kedi-inek 🚀

### K1106_01 – Banyoda bulunan bir eşyanın adını söyle.
Granice: Sadece eşyalar (mobilya, cihaz, aksesuar) sayılır; sabun, şampuan, diş macunu ve tuvalet kağıdı gibi bakım ürünleri sayılmaz.
Odgovori: Klozet; Lavabo; Küvet; Ayna; Havlu; Duş kabini; Batarya; Banyo paspası; Çamaşır sepeti; Havlu askılığı; Sabunluk; Tarak; Saç kurutma makinesi; Tıraş makinesi; Banyo tartısı; Duş perdesi; Klozet kapağı; Sünger; Tuvalet fırçası; Tuvalet kağıtlığı; Havalandırma fanı; Havlu kurutma radyatörü; Kese 🚀; Hamam tası 🚀

### K1106_02 – Bir parfüm veya koku markasının adını söyle.
Granice: Sadece parfüm- veya koku markalarının (firmaların) adları sayılır; tek tek kokuların adları (ör. "Chanel No. 5") ve sadece kıyafet markaları sayılmaz.
Odgovori: Chanel; Dior; Yves Saint Laurent; Gucci; Hugo Boss; Calvin Klein; Giorgio Armani; Lancôme; Guerlain; Hermès; Givenchy; Burberry; Prada; Versace; Dolce & Gabbana; Paco Rabanne; Jean Paul Gaultier; Davidoff; Thierry Mugler; Cacharel; Azzaro; Rochas; Bvlgari; Cartier; Estée Lauder; Ralph Lauren; Lacoste; Tom Ford; Kenzo; Acqua di Parma; Montblanc; Viktor&Rolf; 4711 🚀; Penhaligon's 🚀

### K1201_01 – Name bir mont, kaban veya ceket türü.
Granice: Sadece giysi türleri (mont, kaban, ceket) zählen; kumaşlar, malzemeler, markalar und Stilbezeichnungen wie „kapüşonlu“ allein zählen nicht.
Odgovori: Parka; Mont; Kaban; Trençkot; Bomber ceket; Anorak; Yağmurluk; Kot ceket; Deri ceket; Şişme mont; Polar ceket; Blouson; Softshell ceket; Pelerin; Redingot; Duffle coat; Pea coat; Ulster; Janker 🚀; Loden palto 🚀

### K1202_01 – Say plajda, havuzda veya denizde giyilen ya da yanında götürülen bir eşya.
Granice: Plajda veya havuzda giyilen ya da yanda taşınan eşyalar sayılır; yiyecek, içecek ve kitaplar sayılmaz.
Odgovori: Mayo; Bikini; Plaj havlusu; Güneş kremi; Güneş gözlüğü; Terlik; Güneş şapkası; Plaj şemsiyesi; Plaj çantası; Şezlong; Yüzme şortu; Yüzme bonesi; Yüzücü gözlüğü; Şnorkel maskesi 🚀; Pareo; Şişme yüzme simidi; Şişme flamingo 🚀

### K1202_02 – Say spor yapmak için giyilen bir kıyafet veya spor ayakkabısı.
Granice: Spor ve antrenman için giyilen kıyafetler ve spor ayakkabıları sayılır; kot, gömlek ve elbise gibi günlük giysiler sayılmaz.
Odgovori: Eşofman; Tişört; Spor şortu; Spor ayakkabısı; Tayt; Eşofman altı; Atlet; Spor sütyeni; Kapüşonlu sweatshirt; Sweatshirt; Takım forması; Spor çorabı; Rüzgarlık; Bisiklet şortu; Tenis eteği; Bilek bandı; Bandana 🚀; Kol ısıtıcısı 🚀

### K1203_01 – Name Türkiye ve Batı Avrupa'da bilinen bir ayakkabı markasını.
Granice: Ayakkabı üreten marka adı sayılır; mağaza zinciri (ör. Deichmann) ya da yalnızca giyim markası sayılmaz.
Odgovori: Nike; Adidas; Puma; Converse; Vans; Reebok; New Balance; Asics; Birkenstock; Dr. Martens; Clarks; Skechers; Timberland; Geox; Ecco; Bata; Lacoste; Kappa; Hush Puppies; Salamander 🚀; Hummel 🚀; Camper; Gabor; Tamaris; Ara; Kickers; Hogan; Tod's

### K1204_01 – Bölgede bilinen bir giyim markasını söyle.
Granice: Giyim eşyası üreten veya satan bir marka ya da moda evi (mağaza zincirleri dahil); sadece kumaş üreticileri ve kişi isimleri sayılmaz.
Sumnjivo: preklapanje 0.33
Odgovori: Zara; H&M; Nike; Adidas; Puma; Levi's; Lacoste; Chanel; Louis Vuitton; Gucci; Hugo Boss; Tommy Hilfiger; Calvin Klein; Ralph Lauren; Mango; Benetton; Esprit; C&A; Primark; Diesel; The North Face; Burberry; Dior; Versace; Prada; Armani; Uniqlo; Mavi; LC Waikiki; Koton; Jack Wolfskin; Tom Tailor; s.Oliver; Vero Moda; Only; Jack & Jones; Pull&Bear; Bershka; Superdry; Carhartt; Fila; Kappa; Champion; Salomon; Wrangler; Lee; Bogner; Beymen; Vakko; Damat; DeFacto; Network; Colins; Hunkemöller 🚀; Wolford 🚀; Vaude; Palmers; Kiabi; Celio; Scotch & Soda; G-Star; Ellesse; Umbro; Ted Baker; Dickies

### K1204_02 – Kumaş veya giysilerde kullanılan bir desen ya da baskı türünü söyle.
Granice: Kumaşın veya giysinin üzerindeki desen ya da baskı; kumaşın cinsi (pamuk, keten) ve giyim türü sayılmaz.
Odgovori: Çizgili; Kareli; Ekose; Puantiyeli; Çiçekli; Leopar; Zebra; Kamuflaj; Batik; Paisley; Vichy; Zikzak; Elmas desen; Kazayağı 🚀; İkat 🚀; Damask

### K1205_01 – Name seyahatte eşya taşımak için kullanılan bir valiz, bavul veya çanta türünü.
Granice: Sadece seyahat bagajı ve seyahat çantaları sayılır; el çantası, omuz çantası, cüzdan ve günlük çanta sayılmaz.
Odgovori: Valiz; Sırt çantası; Kabin bavulu; Seyahat çantası; Tuvalet çantası; Portmanto; Ayakkabı çantası; Bavul düzenleyici; Elbise çantası 🚀; Yolculuk sandığı 🚀
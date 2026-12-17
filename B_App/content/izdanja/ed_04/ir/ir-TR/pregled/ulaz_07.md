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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1504_01 – Name bir oyuncak taşıt (araba, tren, uçak ve benzeri), ile çocuklar Simplon ülkelerinde oynardı.
Granice: Oyuncak olarak yapılmış taşıtlar (model araba, tren, uçak vb.); gerçek araçlar, tahta oyuncaklar ve bisiklet/scooter gibi ayrı oyuncak türleri sayılmaz.
Odgovori: Oyuncak araba; Model tren; Märklin; Hot Wheels; Matchbox; Oyuncak uçak; Oyuncak helikopter; Oyuncak kamyon; Oyuncak itfaiye arabası; Oyuncak otobüs; Oyuncak polis arabası; Oyuncak motosiklet; Oyuncak gemi; Bruder; Siku 🚀; Majorette 🚀; Schuco; Oyuncak tramvay; Oyuncak metro

### K1505_01 – Okula götürülebilecek bir meyve ya da sebze adını söyle.
Granice: Taze meyve veya sebze, çocuğun ara öğün olarak yanında getirebileceği türden; yemek, meyve suyu ve işlenmiş ürünler (reçel, cips vb.) sayılmaz.
Sumnjivo: preklapanje 0.30
Odgovori: Elma; Armut; Muz; Portakal; Mandalina; Üzüm; Çilek; Kiraz; Şeftali; Erik; Kayısı; Karpuz; Kavun; Kivi; Nar; Ananas; Ejder meyvesi 🚀; Havuç; Salatalık; Domates; Biber; Brokoli; Karnabahar; Mısır; Turp 🚀; Kereviz; Lahana; Pancar; Kabak; Marul

### K1506_02 – Söyle: Çocukların 1970'lerden 2000'lere kadar sık sık geçirdiği, bölgedeki en az üç ülkede bilinen bir çocukluk hastalığı.
Granice: Yaygın çocukluk hastalıkları ve rahatsızlıkları sayılır (bulaşıcı hastalıklar ve sık görülen enfeksiyonlar). Tedaviler, ilaçlar ve belirtiler (ör. ateş, öksürük) sayılmaz.
Sumnjivo: preklapanje 0.45
Odgovori: Kızamık; Su çiçeği; Kabakulak; Grip; Kulak iltihabı; Bademcik iltihabı; Kızamıkçık; Boğmaca; Zatürre; Ağız-el-ayak hastalığı 🚀; Kızıl hastalığı 🚀

### K1601_01 – Name bir akıllı telefon markası.
Granice: Telefonlarını Simplon ülkelerinde satan veya satmış olan üreticiler sayılır (güncel ya da eski). Sadece model adları (ör. iPhone Pro) ve telefon operatörleri (ör. Vodafone) sayılmaz.
Sumnjivo: preklapanje 0.30
Odgovori: Apple; Samsung; Nokia; Huawei; Xiaomi; Sony; Motorola; LG; Google; BlackBerry; Siemens 🚀; OnePlus; Oppo; Vivo; Asus; HTC; Sony Ericsson; Alcatel; Microsoft; Honor; Realme; Nothing; Wiko; Fairphone 🚀; Gigaset; Doro; Casper; Vestel; General Mobile; Palm

### K1601_02 – Name bir mobil ödeme veya bankacılık uygulaması.
Granice: Simplon ülkelerinde bir banka veya ödeme hizmeti tarafından kullanılan uygulama adları sayılır (uygulamanın adı, banka adı değil). Sadece cihaz ödeme servisleri ve bankaların kendi uygulamaları geçerlidir; ödeme yapılmayan genel finans uygulamaları (ör. borsa uygulamaları) sayılmaz.
Sumnjivo: preklapanje 0.44
Odgovori: PayPal; Apple Pay; Google Pay; Samsung Pay; Revolut; ING; Sparkasse; N26; bunq; Tikkie 🚀; Wero; Bancontact; Payconiq; KBC Mobile; Belfius; Rabobank; itsme 🚀; Lydia; Paylib; George; Ziraat Mobile; Garanti BBVA Mobil; İş Bankası Mobil; Yapı Kredi Mobil; Akbank Mobil; Papara; Tosla; Paycell; Wise

### K1603_01 – Simplon ülkelerinde çok bilinen bir video oyunu adı söyle.
Granice: Sadece oyunun adı sayılır; karakter, konsol, şirket veya oyun serisinin genel adı sayılmaz.
Sumnjivo: preklapanje 0.33
Odgovori: Tetris; Super Mario Bros.; Minecraft; Pac-Man; Pokémon; Grand Theft Auto; Counter-Strike; The Legend of Zelda; Portal; Stardew Valley; Untitled Goose Game 🚀; Goat Simulator 🚀

### K1603_02 – Simplon ülkelerinde aile içinde oynanan bir masa oyunu veya kart oyunu söyle.
Granice: Sadece oyunun adı sayılır; oyun parçası, kart destesi, oyuncak veya tek bir oyun hamlesi sayılmaz.
Sumnjivo: preklapanje 0.31
Odgovori: Satranç; Monopoly; Tavla; Uno; Domino; Scrabble; Briç; Pişti; Okey; Mensch ärgere dich nicht; Carcassonne; Skat 🚀; Doppelkopf 🚀

### K1604_01 – Bilgisayarda kullanılan, adı herkesçe bilinen bir program söyle.
Granice: Bilgisayara kurulan veya tarayıcıda açılan bir program; bilgisayar markaları ve internet siteleri sayılmaz.
Odgovori: Microsoft Word; Microsoft Excel; Google Chrome; Mozilla Firefox; Microsoft PowerPoint; Microsoft Outlook; Microsoft Paint; Not Defteri; Zoom; VLC Media Player; Adobe Acrobat Reader; Skype; Windows Media Player; Adobe Photoshop; Safari; Mayın Tarlası 🚀; Pasyans 🚀

### K1605_01 – Simplon bölgesinin birden fazla ülkesinde bilinen bir TV dizisinin adını söyle.
Granice: Sadece dizi adları, film değil. Dizi birkaç ülkede tanınmalı; yalnızca tek bir ülkeye özgü diziler sayılmaz.
Odgovori: Friends; Game of Thrones; Breaking Bad; The Office; Stranger Things; Peaky Blinders; Money Heist; Dark; Squid Game; Sherlock; Grey's Anatomy; The Big Bang Theory; Tatort; Babylon Berlin; Derrick; Das Boot; Spiral 🚀; Muhteşem Yüzyıl 🚀

### K1605_02 – Simplon bölgesinde yayın yapan bir televizyon kanalının veya yayın kuruluşunun adını söyle.
Granice: Sadece televizyon kanalları ve yayın kuruluşları; radyo kanalları sayılmaz. Kanal, bölgedeki bir ülkede yaygın olarak yayın yapmalı.
Odgovori: ARD; ZDF; RTL; TF1; France 2; ARTE; M6; Canal+; TRT 1; Show TV; Kanal D; Star TV; ATV; ORF 1; ORF 2; Sat.1; ProSieben; VOX; NPO 1; RTL 4; VRT; RTBF; VTM; Puls 4; ServusTV 🚀; Canvas 🚀

### K1606_01 – Bilinen bir siber saldırı veya internet dolandırıcılık türünün adını söyle.
Granice: Adı olan, belirli bir yöntem veya saldırı türü sayılır (ör. oltalama). Sayılmaz: genel kavramlar ("siber saldırı", "virüs"), tek tek marka veya kurum adları, kişisel güvenlik önerileri.
Odgovori: Oltalama; Fidye yazılımı; DDoS saldırısı; SMS ile oltalama; Sesli oltalama; Truva atı; Sosyal mühendislik; Adam ortada saldırısı; Solucan; Sahte yatırım dolandırıcılığı; Nijerya dolandırıcılığı 🚀; Kripto madenciliği korsanlığı 🚀

### K1701_01 – Name kışın açık havada, karda veya buzda yapılan spor ve eğlenceleri.
Granice: Sadece açık havada kar, buz veya soğukta yapılan spor ve boş zaman etkinlikleri sayılır; yaz etkinlikleri ve kapalı salon sporları sayılmaz.
Odgovori: Kayak; Snowboard; Kızak kayma; Buz pateni; Kayaklı koşu; Kayakla atlama; Kartopu savaşı; Kardan adam yapmak; Kar ayakkabısıyla yürüyüş; Bob kızağı yarışı; Kış yüzmesi 🚀; Kar bisikleti 🚀

### K1701_02 – Name Noel ve Advent döneminde Avrupa'nın bu bölgesinde bilinen şarkı veya ilahilerin adlarını.
Granice: Şarkı veya ilahinin adı sayılır; sadece tek bir ülkede bilinen veya Noel ile ilgisi olmayan parçalar sayılmaz.
Odgovori: Sessiz Gece; Jingle Bells; Ey Çam Ağacı; Last Christmas; All I Want for Christmas Is You; Rudolph the Red-Nosed Reindeer; We Wish You a Merry Christmas; Le Petit Papa Noël; Gelin Ey Müminler; Vom Himmel hoch; Kling, Glöckchen; Ding Dong Merrily on High 🚀; Vive le vent d'hiver 🚀

### K1702_01 – Söyle bir karnaval veya kostüm partisinde giyilen bir kostüm, karakter ya da kıyafet türü.
Granice: Kostüm, karakter veya kıyafet türü sayılır (ör. Cadı, Pierrot). Sadece kostümün markası, yılı veya tek bir film adı sayılmaz.
Odgovori: Cadı; Korsan; Prenses; Vampir; Hayalet; Palyaço; Süper kahraman; Zombi; Harlekin; Pierrot; Robin Hood; Narr; Krampus; Perchten 🚀; Gilles 🚀

### K1702_02 – Söyle bir köy şenliğinde veya kermeste oynanan bir oyun, yarışma ya da stand.
Granice: Oyunlar, yarışmalar ve standlar sayılır (ör. Tombala, Halka atma). Atlıkarınca, lunapark gezintileri ve yiyecek-içecek satan tezgâhlar sayılmaz.
Odgovori: Tombala; Halka atma; Halat çekme; Çuval yarışı; Ördek avı; Nişan atışı; Balon patlatma; Şişe devirme; Çarkıfelek; Yumurta kaşık yarışı; Yağlı direk; Yağlı güreş; Eşeğin kuyruğu 🚀; Pasta yeme yarışı 🚀

### K1703_01 – Name ilkbaharda bahçede veya tarlada yapılan işleri.
Granice: Bahar aylarında bahçe ve tarlada yaygın yapılan işler; kışın yapılan işler ve ev içi işler sayılmaz.
Sumnjivo: preklapanje 0.31
Odgovori: Budama; Ekim; Fidan dikimi; Çapalama; Sulama; Çim biçme; Yazlık çiçek dikimi; Gübreleme; Toprak sürme; Yabancı ot ayıklama; Malç serme; Ağaç aşılama 🚀; Sera havalandırma 🚀

### K1703_02 – Name Paskalya'da yenen tatlıları ve hamur işlerini.
Granice: Paskalya için özel olarak yapılan veya o döneme özgü tatlılar, çörekler ve pastalar; sıradan bisküvi, dondurma veya günlük ekmek sayılmaz.
Sumnjivo: malo odgovora (7)
Odgovori: Paskalya çikolatası yumurtası; Paskalya tavşanı; Paskalya çöreği; Paskalya şekerlemesi; Paskalya kurabiyesi; Paskalya kuzusu pastası 🚀; Paskalya ekmeği 🚀

### K1704_01 – Name resmi tatillerde genellikle kapalı kalan yer veya kurum türlerini.
Granice: Sadece yer ve kurum türleri (ör. banka, okul); tek tek firma adları ve her zaman açık olan yerler sayılmaz.
Odgovori: Banka; Okul; Devlet dairesi; Postane; Market; Mahkeme 🚀; Kütüphane; Müze; Noter; Borsa 🚀

### K1704_02 – Name Simplon ülkelerinde kutlanan dini bayram ve kutlamaların adlarını.
Granice: Sadece dini bayram ve kutlamaların adları (Hristiyan, Müslüman, Yahudi, Hindu vb.); haftanın günleri (ör. Pazar) ve genel terimler (ör. tatil, oruç ayı) sayılmaz.
Odgovori: Noel; Paskalya; Ramazan Bayramı; Kurban Bayramı; Büyük Cuma; Pentekost; Göğe Yükseliş; Yom Kippur; Epifani; Tüm Azizler Günü; Meryem Ana'nın Göğe Alınışı; Bedenin ve Kanın Kutsal Bayramı; Roş Haşana; Pesah; Hanuka; Divali 🚀; Purim 🚀

### K1705_01 – Düğün ya da evlilik için yeni evli çiftlere genellikle verilen bir hediye söyle.
Granice: Somut bir eşya ya da hizmet sayılır; nakit para (zarf) ve altın takı sayılmaz.
Odgovori: Tabak takımı; Çatal-bıçak takımı; Kahve takımı; Kahve makinesi; Havlu seti; Çarşaf takımı; Tencere seti; Şarap; Vazo; Çerçeve; Blender; Çiçek buketi; Mum seti; Ağaç fidanı 🚀; Konaklama çeki 🚀
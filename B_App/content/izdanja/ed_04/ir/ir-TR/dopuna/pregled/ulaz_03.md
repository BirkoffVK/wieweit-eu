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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-TR\dopuna\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1906_01 – Tour de France'da yarışmış bir bisikletçi söyle
Granice: Gerçek bir bisikletçi olmalı, en az bir Tour de France etabına katılmış olmalı ve Simplon ülkelerinde tanınan biri olmalı; sadece takım yöneticileri, sponsorlar veya hiç yarışmamış isimler sayılmaz.
Odgovori: Eddy Merckx; Bernard Hinault; Jacques Anquetil; Joop Zoetemelk; Jan Ullrich; Lance Armstrong; Greg LeMond; Chris Froome; Bradley Wiggins; Tadej Pogačar; Erik Zabel; Marcel Kittel; Tom Boonen; Wout van Aert; Thomas Voeckler 🚀; Bernhard Eisel 🚀; Richard Virenque; Laurent Fignon; Johan Museeuw; Rudi Altig

### D2001_01 – Doğada yaşayan bir sürüngen veya amfibi türünün adını söyle.
Granice: Sayılır: bölgede serbest yaşayan kurbağa, karakurbağa, semender, triton, yılan, kertenkele ve kaplumbağa türleri. Sayılmaz: hayvanat bahçesindeki, evcil veya yalnızca bölge dışında yaşayan türler.
Odgovori: Kurbağa; Karakurbağa; Yeşil kurbağa; Ağaç kurbağası 🚀; Semender; Ateş semenderi 🚀; Triton; Kertenkele; Duvar kertenkelesi; Engerek; Çayır yılanı; Sazlık kaplumbağası

### D2002_01 – Büyük ya da dev boylu olarak bilinen bir köpek ırkının adını söyle.
Granice: Büyük veya çok büyük boylu olduğu bilinen her köpek ırkı sayılır; küçük ve orta boy ırklar sayılmaz.
Odgovori: Bernhardiner; Alman Dogu; Mastiff; Newfoundland; Kangal; Rottweiler; Leonberger; Bordo Dogu; Irish Wolfhound 🚀; Bullmastiff; Pireneler Dağ Köpeği; Kuvasz; Komondor 🚀; Hovawart

### D2003_01 – Kıyılarda ve denizlerde yaşayan bir kuş adını söyle.
Granice: Kuşun asıl yaşam alanı deniz, deniz kıyısı, kumsal veya kıyıya çok yakın sığ sular olmalı; yalnızca göl ya da nehirlerde yaşayan kuşlar sayılmaz.
Sumnjivo: malo odgovora (6)
Odgovori: Martı; Karabatak; Deniz kırlangıcı; Deniz papağanı 🚀; Yelkovan; Kaşıkçı 🚀

### D2004_01 – Afrika'da doğal olarak yaşayan ve bir hayvanat bahçesinde görülebilen bir hayvanı söyle.
Granice: Sayılır: Afrika kıtasında doğal olarak yaşayan her hayvan türü. Sayılmaz: evcil hayvanlar, yalnızca Afrika dışında doğal yaşayan türler ve maymunlar.
Sumnjivo: preklapanje 0.44
Odgovori: Aslan; Zürafa; Zebra; Afrika fili; Gergedan; Su aygırı; Çita; Leopar; Deve kuşu; Nil timsahı; Sırtlan; Gnu; Ceylan; Oryx; Fenek tilkisi 🚀; Afrika penguen 🚀

### D2005_01 – Sokan veya ısıran bir böcek ya da küçük hayvan adını söyle.
Granice: Sokan veya ısıran böcekler ve diğer küçük canlılar (örneğin akrep, kırkayak, kene) sayılır; memeli hayvanlar, yılanlar ve bitkiler sayılmaz.
Sumnjivo: preklapanje 0.38
Odgovori: Bal arısı; Eşek arısı; Yaban arısı; Sivrisinek; Karınca; Kene; Pire; Tahtakurusu; Akrep; At sineği; Bit; Kırkayak 🚀; Tatarcık 🚀

### D2006_01 – Bir kedi ırkını söyle.
Granice: Herhangi bir tanınmış kedi ırkı sayılır; renkler, tüy desenleri, melez ve sokak kedileri sayılmaz.
Odgovori: Van kedisi; Ankara kedisi; Siyam kedisi; Pers kedisi; Maine Coon; Ragdoll; British Shorthair; Scottish Fold; Sfenks 🚀; Bengal kedisi; Norveç orman kedisi; Sibirya kedisi; Rus mavisi; Abesin kedisi; Birman kedisi; Burma kedisi; Himalaya kedisi; Chartreux; Manx 🚀; Devon Rex; Cornish Rex; Ekzotik kısa tüylü; Savannah; Sokoke; Somali; Balinese; Ocicat; Tonkinese

### D2102_01 – Bir çiçekçide buket için satılan bir kesme çiçek türünü söyle.
Granice: Sadece çiçekçilerin kesme çiçek olarak sattığı türler sayılır; saksıda satılan bitkiler ve kendiliğinden yetişen kır çiçekleri sayılmaz.
Odgovori: Gül; Lale; Karanfil; Orkide; Zambak; Gerbera; Ayçiçeği; Kasımpatı; Sümbül; Gladiol; Aster; Frezya; Lisyantus; Kalla 🚀; Antoryum 🚀

### D2103_01 – Ormanda yenmemesi gereken zehirli bir mantar söyle.
Granice: Sadece zehirli ya da ciddi zehirlenmeye yol açan yabani mantar türleri sayılır; yenebilir mantarlar ve mantar türü olmayan genel tanımlar sayılmaz.
Sumnjivo: malo odgovora (5)
Odgovori: Sinek mantarı; Yeşil ölüm mantarı; Yıkıcı melek mantarı 🚀; Pantera mantarı; Şeytan mantarı 🚀

### D2104_01 – Evde, odada saksıda yetiştirilen bir ev bitkisi söyle.
Granice: Sadece evin içinde saksıda tutulan yeşil bitkiler sayılır; balkon ve bahçe bitkileri ile kaktüs ve sukulentler sayılmaz.
Odgovori: Orkide; Monstera; Kauçuk ağacı; Pothos; Filodendron; Barış zambağı; Afrika menekşesi 🚀; Begonya; Dracaena; Kentia palmiyesi 🚀

### D2105_01 – Yemek olarak yetiştirilen bir baklagil ya da yağlı tohumlu bitkinin adını söyle.
Granice: Tahıllar (buğday, arpa, mısır, pirinç vb.) sayılmaz; baklagiller ve yemek ya da yağ için yetiştirilen tohum bitkileri sayılır, bitkinin veya ürününün adı kabul edilir.
Odgovori: mercimek; nohut; fasulye; bezelye; bakla; soya; ayçiçeği; susam; yer fıstığı 🚀; keten 🚀; kanola; haşhaş; barbunya; börülce; lupin

### D2301_01 – Söyle, Avusturya, Belçika, Almanya, Fransa, Hollanda veya Türkiye'de bir kral, imparator, sultan, prens ya da dükün yaşadığı (eski veya bugünkü) bir saray ya da konutu.
Granice: Sayılır: Bu ülkelerdeki hükümdar ailelerinin saray ve konutları. Sayılmaz: Yalnızca hükümdar olmayan soyluların konakları, kiliseler ve modern devlet binaları.
Odgovori: Schönbrunn Sarayı; Hofburg; Versay Sarayı; Topkapı Sarayı; Dolmabahçe Sarayı; Neuschwanstein Kalesi; Sanssouci Sarayı; Charlottenburg Sarayı; Nymphenburg Sarayı; Laeken Kraliyet Sarayı; Huis ten Bosch Sarayı; Fontainebleau Sarayı; Chambord Şatosu; Yıldız Sarayı; Beylerbeyi Sarayı; Herrenchiemsee Sarayı 🚀; Malmaison Şatosu 🚀; Ludwigsburg Sarayı; Het Loo Sarayı

### D2303_01 – Resmi bir makamın kişiye verdiği bir belgenin adını söyle.
Granice: Devlet dairesi, belediye, polis, konsolosluk, nüfus veya tapu dairesi gibi bir makamın düzenleyip kişiye verdiği belge, izin ya da kart sayılır; özel şirketlerin belgeleri, banka kartları, biletler ve okul diplomaları sayılmaz.
Odgovori: Pasaport; Kimlik kartı; Ehliyet; Vize; Oturma izni; Çalışma izni; Doğum belgesi; Evlilik cüzdanı; Araç ruhsatı; Tapu 🚀; İkamet belgesi; Vatandaşlık belgesi; Seyahat belgesi 🚀

### D2402_01 – Say, Simplon bölgesinde tanınan gazete ve dergi adlarını.
Granice: Yalnızca gazete ve dergilerin adları sayılır; web siteleri, TV kanalları, muhabirler ve tek tek haber başlıkları sayılmaz.
Odgovori: Der Spiegel; Bild; Hürriyet; Die Zeit; Le Monde; Le Figaro; Kronen Zeitung; Frankfurter Allgemeine Zeitung; Stern; Cumhuriyet; Süddeutsche Zeitung; De Telegraaf; Der Standard; Libération; Le Parisien; Le Soir; Die Welt; Focus; Brigitte; Paris Match; Elle; Charlie Hebdo; Sabah; Sözcü; Milliyet; Le Point; L'Express; NRC Handelsblad; De Volkskrant; De Standaard; Algemeen Dagblad; Het Parool; Trouw; Vrij Nederland; Knack; Humo; Profil; Kurier; Die Presse; Frankfurter Rundschau; Der Tagesspiegel; Le Canard enchaîné 🚀; Falter 🚀

### D2404_01 – Söyle klavyede bulunan bir tuş veya işaret.
Granice: Klavyedeki tuşlar, harfler ve rakamlar hariç; yazılı işaretler, noktalama işaretleri, özel semboller ve kontrol tuşları sayılır; kısayol kombinasyonları ve emojiler sayılmaz.
Odgovori: Enter; Shift; Ctrl; Alt; Tab; Esc; Boşluk; Backspace; Caps Lock; Delete; Home; End; Insert; Page Up; Page Down; Fn; Windows tuşu; Print Screen; Scroll Lock 🚀; Pause/Break 🚀; Nokta; Virgül; Noktalı virgül; Ünlem işareti; Soru işareti; Tire; Alt çizgi; Eğik çizgi; Ters eğik çizgi; At işareti; Diyez; Dolar işareti; Yüzde işareti; Ve işareti; Yıldız işareti; Artı işareti; Eşittir işareti; Parantez; Köşeli parantez; Süslü parantez; Tilde; Kesme işareti; Çift tırnak; Şapka işareti

### D2405_01 – Avrupa'da ana dili olarak konuşulan bir dil söyle.
Granice: Sayılır: Avrupa'da en az bir ülkede ana dil olarak konuşulan diller. Sayılmaz: Türk dilleri (Türkçe, Azerice vb.), Latince, Arapça ve diğer Avrupa dışı diller.
Odgovori: İngilizce; Fransızca; Almanca; İspanyolca; İtalyanca; Portekizce; Felemenkçe; Flamanca; Lehçe; Rusça; Ukraynaca; Romence; Yunanca; Macarca; Fince; İsveççe; Danca; Norveççe; Çekçe; Slovakça; Bulgarca; Sırpça; Hırvatça; Boşnakça; Slovence; Katalanca; Galiçyaca; Baskça; Galce; İrlandaca; İskoççe; Maltaca 🚀; Estonca; Letonca; Litvanca; İzlandaca 🚀; Arnavutça; Makedonca; Lüksemburgca
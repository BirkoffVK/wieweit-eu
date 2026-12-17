# Pregled kandidata (Sonnet agent) – korak 5

Igra: the Interrail league "Caucasus" (countries: AM, AZ, GE). Questions are valid for the WHOLE region – never only one country – and not bound to one language. Answers come from several countries of the region.
Jezik igre: Azərbaycan dili.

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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_07.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1802_01 – Name futbol çempionatı, liqası və ya kuboku (klub və ya milli səviyyədə), hansı ölkədə olursa-olsun.
Granice: Yalnız rəsmi adı olan çempionatlar, liqalar, kubok turnirləri və superkubok yarışları sayılır. Klub adları, stadionlar və oyunçular sayılmır.
Odgovori: Çempionlar Liqası; Avropa Liqası; Konfrans Liqası; Avropa Superkuboku; Dünya Kuboku; Avropa Çempionatı; Millətlər Liqası; İngiltərə Premyer Liqası; İngiltərə Kuboku; La Liqa; Kopa del Rey; Bundesliqa; DFB-Pokal; Seriya A; Koppa İtaliya; Liqa 1; Azərbaycan Premyer Liqası; Azərbaycan Kuboku; Ermənistan Premyer Liqası; Ermənistan Kuboku; Gürcüstan Ali Liqası; Gürcüstan Kuboku; Rusiya Premyer Liqası; Türkiyə Süper Liqi; Copa Libertadores 🚀; Dünya Klublar Kuboku 🚀

### K1803_01 – Deyin, futbol azarkeşlərinin geyindiyi, tutduğu və ya stadiona gətirdiyi əşyalar.
Granice: Yalnız azarkeşin özünün əşyaları (geyim, bayraq, atributlar, səs alətləri); oyunçuların oyun forması və stadion avadanlığı sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Bayraq; Şərf; Klub forması; Papaq; Pankart; Megafon; Təbil 🚀; Fişəng; Vuvuzela 🚀

### K1803_02 – Deyin, futbol stadionunun meydançasında, tribunalarında və ya avadanlığında olan hissələr və ya əşyalar.
Granice: Yalnız stadionun fiziki hissələri və avadanlığı (meydança, tribuna, darvaza, tablo və s.); oyunçuların və hakimin şəxsi əşyaları sayılmır.
Odgovori: Tribuna; Darvaza; Tor; Çəmən; Elektron tablo; Cərimə sahəsi; Mərkəz xətti; Künc bayrağı; Reklam lövhəsi; Ehtiyat skamyası; Projektor; Təhlükəsizlik hasarı; Ekran; Soyunma otağı; Cərimə nöqtəsi; İsidilən çəmən 🚀; Oyunçu tuneli 🚀

### K1804_01 – Adını çəkin: Ermənistan, Azərbaycan və ya Gürcüstan milli komandasında oynamış hücumçu (forvard).
Granice: Hücumçu – əsas mövqeyi hücumçu olan futbolçu, ən azı bir oyunda AM, AZ və ya GE milli komandasında oynamış. Yarımmüdafiəçilər, müdafiəçilər və məşqçilər sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Kvaratskhelia; Arveladze; Movsisyan; Keçbaia 🚀; Adamyan; Ananidze; Mçedlidze 🚀

### K1806_01 – Adlandırın futbolda oyunçunun topla icra etdiyi fint, hiylə və ya texniki manevr.
Granice: Yalnız topa nəzarət və rəqibi aldatmaq üçün edilən hərəkətlər sayılır; vuruş, ötürmə və oyun taktikası sayılmır.
Odgovori: Dribling; Fint; Kruyff dönüşü; Ayaq arasından keçirmə; Sombrero; Elastiko; Qayçı; Rulet; Maradona dönüşü 🚀; Jonqlyor 🚀

### K1903_01 – Adını çək idmançıların idman zamanı geyindiyi geyim və ya aksesuar.
Granice: Geyim və ya aksesuar, idman və ya məşq üçün xüsusi geyinilən (məsələn, zal, futbol, üzgüçülük, velosiped, xizək). Gündəlik adi geyim (cins şalvar, kostyum) və məşq avadanlığı (ağırlıq, əlcək) sayılmır.
Odgovori: idman köynəyi; şort; idman şalvarı; idman ayaqqabısı; trenirovka; futbol forması; qapüşonlu idman svitşotu; tayt; idman sinə bəndi; üzgüçülük kostyumu; kepka; baş bağı; əl bağı; üzgüçü papağı; velo şortu; xizək kostyumu; yağış gödəkçəsi; dalış kostyumu 🚀; sumo kəmərı 🚀

### K1904_01 – Adını deyin: suya girib üzmək üçün insanların getdiyi yerlərin növləri
Granice: Yalnız yer növləri (məsələn, dəniz, göl). Konkret hovuz, çimərlik və ya park adları, eləcə də üzgüçülük idman növü sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: dəniz; göl; çay; hovuz; çimərlik; aquapark; su anbarı 🚀; termal bulaq 🚀

### K1904_02 – Adını deyin: atletikada qaçış və ya sprint üzrə məşhur idmançılar
Granice: Yalnız real, dünyada tanınmış atletika qaçışçıları və sprinterləri. Digər idman növlərinin və ya uydurma adların yazılması sayılmır.
Odgovori: Usain Bolt; Carl Lewis; Jesse Owens; Michael Johnson; Wilma Rudolph; Abebe Bikila 🚀; Haile Gebrselassie; Mo Farah; Eliud Kipchoge; Emil Zátopek 🚀; Paavo Nurmi; Florence Griffith-Joyner

### K1905_01 – Adını çək məşhur basketbolçunu (oyunçunu, komandanın adını yox)
Granice: Sayılır: istənilən liqada və ya ölkədə oynamış və ya oynayan real basketbolçu. Klublar, komandalar və məşqçilər sayılmır.
Odgovori: Maykl Cordan; LeBron Ceyms; Kobi Brayant; Şakil O'Nil 🚀; Stiven Kari; Magik Consonn; Lerri Berd; Denis Rodman 🚀; Kərim Abdul-Cabbar; Yao Min; Dirk Novitski; Tim Dankan; Hakim Olacuvon; Yanis Antetokunmpo; Nikola Yokiç; Luka Donçiç; Kevin Durant; Uilt Çemberlen; Bill Rasel; Skotti Pippen; Allen Ayverson; Dražen Petroviç; Zaza Pakhulia; Torniké Şengeliya

### K2001_01 – Adını çək Qafqazın bağlarında və parklarında tez-tez görünən kiçik vəhşi məməliləri.
Granice: Yalnız kiçik vəhşi məməlilər; quşlar və ev heyvanları sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Kirpi; Sincab; Siçan; Siçovul; Köstəbək; Gəlincik; Dələ 🚀; Tarla siçanı; Yuxulu siçan 🚀

### K2001_02 – Adını çək Qafqazda çaylarda, göllərdə və ya Xəzər dənizində yaşayan vəhşi balıq növünü.
Granice: Yalnız təbii şəraitdə yaşayan balıq növləri; akvarium balıqları sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Sazan; Alabalıq; Xiş; Yayın; Nərə; Kilka 🚀; Kutum; Kefal; Qızılbalıq 🚀

### K2003_01 – Name şirin su göllərində və ya çaylarda yaşayan quşları.
Granice: Dəniz quşları sayılmır. Yalnız quşların adı, quşlar ümumi növ adı ilə (məsələn, "ördək") sayılır, cins və ya yaş fərqi ilə yazılanlar da qəbul olunur.
Sumnjivo: malo odgovora (6)
Odgovori: Ördək; Qu quşu; Qaz; Pelikan 🚀; Kormoran 🚀; Qaratoyuq

### K2003_02 – Name payızda cənuba uçub yazda geri qayıdan quşları.
Granice: Yalnız Qafqazda köçən quşlar sayılır. Qışda burada qalan quşlar və yalnız bir istiqamətdə uçan quşlar sayılmır.
Sumnjivo: malo odgovora (5)
Odgovori: Qaranquş 🚀; Turna; Ağ leylək; Bülbül; Sığırçın 🚀

### K2004_01 – Adını çək regionun zooparklarında görə biləcəyin meymun və ya meymunabənzər (primat) növünü.
Granice: Hər meymun və ya meymunabənzər növ (şimpanze, makaka, babun, lemur və s.) sayılır. Digər heyvanlar, məsələn, ayılar və ya pişiklər sayılmır.
Sumnjivo: preklapanje 0.40
Odgovori: Şimpanze; Qorilla; Orangutan; Makaka; Babun; Lemur; Qibbon; Kapuçin; Mandril; Gelada; Kolobus; Vervet; Tamarin; Sağuin 🚀; Hörümçək meymunu 🚀

### K2005_01 – Adını çək Qafqazda yaşayan kəpənək və ya güvə növünü.
Granice: Konkret növün adı (məsələn, limon kəpənəyi); cins, fəsil və ya təkcə "kəpənək" sözü sayılmır.
Odgovori: Ağ kələm kəpənəyi; Limon kəpənəyi; Tovuzquyruq; Apollon kəpənəyi; Tavus kəpənəyi; Qırmızı admiral; Kiçik ağ kələm kəpənəyi; Ölüm kəllisi güvəsi 🚀; Adi mavi; Böyük tovuz gözlü güvə 🚀; İpək kəpənəyi; Kiçik tütək

### K2006_01 – Adını çək at və ya poni cinsini.
Granice: Hər hansı at və ya poni cinsi (yerli və ya xarici) sayılır; eşşək, qatır və digər heyvanlar, eləcə də tək heyvanın adı sayılmır.
Odgovori: Qarabağ atı; Ərəb atı; Axaltəkə 🚀; İngilis cins atı; Şetland poni; Kabarda atı; Qarachay atı; Lipitsan; Kaspi atı 🚀; Friz atı; İspan atı; Mustang

### K2102_01 – Adını çək tarlada, yol kənarında və bağda özbaşına bitən alaq və yabani bitkini.
Granice: Yalnız özbaşına bitən alaq və yabani bitkilər sayılır; əkilən bitkilər (buğda, pomidor, kələm və s.) və çəmənlik çiçəkləri sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Gicitkan; Papatya; Dəvədabanı; Xaşxaş; Çobanyastığı; Yabani turp 🚀; Turşəng; Kəngər; At quyruğu 🚀

### K2104_01 – Adını çək evdə becərilən kaktus və ya sukkulent (ət-yarpaqlı) bitki növünü.
Granice: Sadəcə növ və ya cins adı sayılır (məsələn Aloe, Crassula). "Kaktus", "sukkulent" və ya "çiçək" kimi ümumi sözlər sayılmır.
Odgovori: Aloe vera; Crassula ovata; Echeveria 🚀; Schlumbergera; Kalanchoe; Opuntia; Echinocactus grusonii; Haworthia; Mammillaria; Lithops 🚀

### K2105_01 – Adını çək Qafqazda (Azərbaycan, Ermənistan, Gürcüstan) yemək üçün becərilən paxlalı və ya yağlı toxumlu tarla bitkisini.
Granice: Yalnız tarla bitkiləri: paxlalılar və yeyilən və ya yağı çıxarılan toxumlar. Taxıllar (buğda, arpa, qarğıdalı, düyü, çovdar), qarabaşaq, meyvə ağacları və qoz-fındıq sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Noxud; Mərcimək; Lobya; Günəbaxan; Paxla; Soya 🚀; Kolza 🚀

### K2106_02 – Adını çək Qafqazda hasar kimi və ya həyətlərdə bəzək üçün əkilən kol bitkisini.
Granice: Yalnız hasar və ya bəzək üçün əkilən kollar; meyvə üçün becərilən bağ bitkiləri və ağaclar sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Gül; Şimşad; Yasəmən; Hortenziya 🚀; Oleandr 🚀; Tuya; Ardıc; Liqustrum; Forsitiya
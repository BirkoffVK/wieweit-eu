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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0801_02 – Sadalayın Qafqazda satılan məişət cihazlarının markalarını
Granice: Yalnız məişət cihazlarının marka adları; mağaza, ticarət şəbəkəsi və ya ölkə adları sayılmır
Odgovori: Bosch; Samsung; LG; Philips; Tefal; Beko; Arçelik; Electrolux; Siemens; Whirlpool; Panasonic; Moulinex; Vestel; Ariston; Indesit; Gorenje; Kenwood; Braun; Midea; Haier; Candy; Delonghi; Miele; Smeg 🚀; Redmond 🚀; Scarlett; Vitek; Zanussi

### K0802_01 – Adını çək tavada bişirilən məhsulu.
Granice: Yalnız məhsulun adı, tavada bişirilən; tam reseptlər və yeməklərin adları (məsələn, dolma) sayılmır.
Sumnjivo: preklapanje 0.45
Odgovori: Kartof; Yumurta; Badımcan; Toyuq; Kotlet; Soğan; Qabaq; Kolbasa; Pomidor; Pendir 🚀; Ciyər 🚀

### K0802_02 – Adını çək suda qaynadılan məhsulu.
Granice: Yalnız məhsulun adı, suda qaynadılan və ya bişən; tam yeməklər (şorba, plov) sayılmır.
Odgovori: Makaron; Düyü; Kartof; Yumurta; Mal əti; Toyuq; Lobya 🚀; Mərci; Noxud; Bulqur; Şehriyə 🚀; Qarabaşaq

### K0803_01 – Adını çək Qafqazda bağda becərilən çiçək növünü.
Granice: Yalnız çiçəkli bitkilər; ağaclar, meyvə bitkiləri və tərəvəz sayılmır.
Sumnjivo: preklapanje 0.31
Odgovori: Qızılgül; Lalə; Nərgiz; Bənövşə; Zanbaq; Qərənfil; Xrizantema; Dalya; Petunya; Sünbül; Begonya; Lavanda; Gerber; Pion; Nilufər 🚀; Xəşxaş 🚀

### K0803_02 – Adını çək Qafqazda becərilən yeyilən meyvə verən ağacı və ya kolu.
Granice: Yalnız yeyilən meyvə verən ağaclar və kollar; çiçək, tərəvəz, bostan və ot bitkiləri sayılmır.
Sumnjivo: preklapanje 0.30
Odgovori: Alma; Armud; Gilas; Albalı; Ərik; Şaftalı; Gavalı; Nar; Əncir; Heyva; Fındıq; Qoz; Tut; Moruq; Böyürtkən; Qarağat; Xurma 🚀; İtburnu 🚀; Badam; Limon; Portağal; Qaragilə; Yemişan

### K0804_01 – Adını çək mətbəx və yemək otağı üçün mebel və onun sabit hissələrini (dolab, masa, stul və s.)
Granice: Sayılır: mətbəx və yemək otağında evdə istifadə olunan mebel və sabit hissələr. Sayılmır: soyuducu, soba kimi texnika və qab-qacaq.
Odgovori: Masa; Stul; Mətbəx dolabı; Tezgah; Bufet; Raf; Vitrin 🚀; Tabure; Skamya; Çəkməcə; Tumba; Barstul; Mətbəx adası 🚀; Kreslo

### K0805_01 – Adını çək Qafqazda məişət tullantılarına atılan və ya ayrıca təkrar emal edilən əşya.
Granice: Yalnız real tullantı və ya təkrar emal əşyaları (məsələn, şüşə, kağız, plastik, metal). Zibil qutuları, konteynerlər və yerlər sayılmır.
Odgovori: Plastik butulka; Şüşə butulka; Qəzet; Karton qutu; Plastik paket; Konserv qutusu; Şüşə banka; Süd qutusu 🚀; Batareya; İstifadə olunmuş bitki yağı 🚀; Yumurta qabı; Metal qapaq; Qida qalıqları

### K0806_01 – Adını çək Qafqazda yeyilən qoz-fındıq və ya toxum növü.
Granice: Yalnız yeyilən qoz-fındıq və toxumlar sayılır; yağlar, unlar, meyvələr və quru meyvələr sayılmır.
Odgovori: fındıq; qoz; badam; püstə; günəbaxan toxumu; qarpız toxumu; balqabaq toxumu; kəvər; şabalıd; çam fındığı; kaju; makadamiya; yer fındığı 🚀; küncüd; kətan toxumu 🚀; xaşxaş; çia toxumu

### K0901_01 – Adını çək Azərbaycanda, Gürcüstanda və ya Ermənistanda çörəyin üzərinə sürtülən yeyinti məhsullarını.
Granice: Yalnız çörəyin üzərinə sürtülən və ya yayılan yeyinti (yağ, mürəbbə, pasta, bal). Çörək növləri, hazır yeməklər və içkilər sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Kərə yağı; Mürəbbə; Bal; Şokolad kremi; Pendir; Qaymaq; Tahin 🚀; Zeytun pastası; Adjika 🚀

### K0902_01 – Name mal, donuz və ya quş ətinin adlı kəsimini.
Granice: Yalnız ətin adlı kəsimləri və hissələri (məsələn, bütöv əzələ parçaları). Bütöv heyvan, yemək (kabab, şaşlıq), kolbasa, daxili orqanlar (ürək, qaraciyər, ağciyər) və sümük sayılmır.
Odgovori: Filet; Bud; Qabırğa; Qanad; Döş; Qarın; Antrikot; Ayaq; Kürək; Boyun; Bonfile 🚀; Quyruq 🚀

### K0903_01 – Adını çək Qafqazda bişirilən və ya qovrulan balıq yeməyini.
Granice: Xam balıq yeməkləri (sashimi, carpaccio və s.) və xam balıq adları sayılmır; yalnız bişmiş, qovrulmuş, şişdə və ya plovda hazırlanmış yeməklər.
Sumnjivo: malo odgovora (7)
Odgovori: Balıq plovu; Balıq şişi; Nərə balığı şişi; Kilka qovurma 🚀; Qızardılmış balıq; Balıq şorbası; Balıq tortu 🚀

### K0905_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda içilən çay növünü, bitki çayını və ya çaya əlavə olunan dadı.
Granice: Yalnız çay növləri, bitki çayları və çaya əlavə dadlar; qəhvə, pivə və çay markaları sayılmır.
Odgovori: Qara çay; Yaşıl çay; Nanə çayı; Limonlu çay; Nanə-limon çayı; Papatya çayı; Ihlamur çayı; Adaçayı; Kəklikotu çayı; Qızılgül çayı; Yasəmən çayı; Bergamot çayı; Zəncəfil çayı; Ağ çay; Çakva çayı 🚀; Dağ çayı 🚀

### K0906_01 – Adını çək regionun bir neçə ölkəsində satılan peçenye və ya biskvit markasını.
Granice: Yalnız markanın adı, konkret məhsulun adı deyil; yalnız Azərbaycan, Ermənistan və ya Gürcüstanda satılan markalar.
Odgovori: Oreo; Ülker; Lotus; Choco Pie; Ritz; Tuc; McVitie's; LU; Eti 🚀; Yubileynoye; Roshen 🚀

### K1001_01 – Adını çək avtomobilin əlcək bölməsində adətən saxlanılan fiziki əşyaları.
Granice: Yalnız fiziki əşyalar, adətən əlcək bölməsində saxlanılanlar; sənədlərin hüquqi məlumatları və ya sənədlərin özü sayılmır.
Odgovori: Kağız salfet; Günəş eynəyi; Əl feneri; Qələm; Şarj kabeli; Saqqız; Konfet; Xırda pul; İlk yardım dəsti 🚀; Siqaret; Dezinfeksiya gel; Avtomobil xəritəsi; Ehtiyat açar; Təkər təzyiq ölçəni; İzolyasiya lenti; Çaxmaqlı bıçaq 🚀

### K1001_02 – Adını çək avtomobilin içinə əlavə edilən və ya quraşdırılan aksesuarları.
Granice: Yalnız avtomobilin daxilinə quraşdırılan və ya əlavə edilən əşyalar; mühərrikin ehtiyat hissələri sayılmır.
Odgovori: Döşəmə xalçası; Oturacaq çexolu; Uşaq oturacağı; Sükan çexolu; Telefon tutacağı; Avtomobil ətri; Videoqeydiyyatçı; Naviqator; Günəşlik 🚀; Boyun yastığı; Oturacaq yastığı; Bagaj xalçası; Arxa baxış kamerası; Siqaret yuvası adapteri; Mini soyuducu 🚀

### K1002_02 – Adını çək Qafqazda tanınan kiçik şəhər avtomobillərinin modelinin adını.
Granice: Yalnız kompakt şəhər avtomobili modelinin adı; marka adı, eyni modelin nəsilləri və heyvan adı olan modellər ayrıca sayılmır.
Odgovori: Kia Picanto; Hyundai i10; Toyota Aygo; Fiat 500; Renault Twingo; Smart Fortwo 🚀; Volkswagen up!; Škoda Citigo; Seat Mii; Peugeot 107; Citroën C1; Daewoo Matiz; Chevrolet Spark; Ford Ka; Suzuki Alto; Nissan Micra; Hyundai Atos; Toyota Yaris; Opel Corsa; Lada Oka 🚀

### K1003_01 – Adını çək avtomobilin məhdud ömrü olan, vaxtaşırı dəyişdirilməli hissələrini.
Granice: Yalnız avtomobil hissələri, məhdud ömrü olanlar; mayelər (yağ, antifriz, dizel) sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: Təkər 🚀; Əyləc kolodkası; Əyləc diski; Amortizator; Akkumulyator; Silgəc; Fənər lampası; Salon filtri 🚀

### K1003_02 – Adını çək avtomobil mühərrikinin içindəki və ya birbaşa mühərrikə bərkidilən hissələrini.
Granice: Yalnız mühərrikin içindəki və ya birbaşa mühərrikə bərkidilən hissələr; gövdə və şassi hissələri sayılmır.
Odgovori: Porşen; Şam; Silindr; Klapan; Turbo; Generator; Karbüratör 🚀; Karter 🚀; Yanacaq injektoru; Krank val; Paylayıcı val; Vaxt qayışı

### K1004_01 – Adını çək avtomobilin bagajında adətən saxladığın əşyaları.
Granice: Bagajda adətən saxlanılan və ya gündəlik yol üçün götürülən əşyalar. Təcili yardım və təkər ləvazimatları (ehtiyat təkər, domkrat, xəbərdarlıq üçbucağı) sayılmır.
Odgovori: Çamadan; Alış-veriş torbası; Uşaq arabası; İdman çantası; Şemsiyə; Su butulkası; Odeyal 🚀; Piknik səbəti; Buz qıran; Yağış plaşı; Qarpız; Motor yağı; Gitara futlyarı 🚀

### K1004_02 – Adını çək ev qarajında və ya emalatxanada təmir və işlər üçün istifadə olunan əl və ya elektrik alətlərini.
Granice: Ev qarajı və ya emalatxanada təmir üçün istifadə olunan əl və elektrik alətləri. Avtomobil hissələri, boya, yapışqan və bağ alətləri sayılmır.
Odgovori: Çəkic; Mişar; Burğu; Vintaçan; Açar; Kəlbətin; Lent metr; Bucaqlı dəyirman; Dəmir mişarı; Səviyyə ölçən; Tiski; Qaynaq aparatı; Perforator; Zımpara maşını; Kompressor; Rəndə 🚀; Lehimləmə ütüsü 🚀
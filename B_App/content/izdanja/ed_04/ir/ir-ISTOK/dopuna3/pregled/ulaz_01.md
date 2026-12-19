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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna3\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena (treći krug):** kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje kao postojeće ili loše pitanje. Preklapanje kratkog popisa samo po sebi nije dokaz istog pitanja – usporedi smisao pitanja.

## Pitanja

### D30106_01 – Adını çək Qafqaz regionunda qədim (təxminən eramızın VI əsrinə qədər olan dövrə aid) şəhərin, qalanın və ya arxeoloji qazıntı yerinin adını.
Granice: Üç ölkənin (Ermənistan, Azərbaycan, Gürcüstan) hər hansı birində yerləşən qədim şəhər, qala, məbəd və ya qazıntı sahəsi sayılır; müasir şəhərlər və yalnız orta əsr monastırları və kilsələri sayılmır.
Odgovori: Qobustan; Garni; Mtsxeta; Qəbələ; Erebuni; Uplistsixe 🚀; Vani; Armavir; Metsamor; Dmanisi 🚀; Qala; Nokalakevi; Qonio; Armazi

### D30204_01 – Adını çək Qara dəniz və ya Xəzər dənizi ilə birbaşa bağlı olan dəniz, körfəz və ya boğazı.
Granice: Sayılır: dənizlər, körfəzlər, buxtalar və boğazlar, Qara və ya Xəzər dənizi ilə birbaşa su əlaqəsi olanlar; Qara dəniz və Xəzər dənizinin özü də sayılır. Sayılmır: okeanlar, göllər, Aralıq dənizi və daha uzaq sular.
Sumnjivo: malo odgovora (7)
Odgovori: Qara dəniz; Xəzər dənizi 🚀; Bosfor 🚀; Azov dənizi; Kerç boğazı; Marmara dənizi; Çanaqqala boğazı

### D30301_01 – Adını çək uzun magistral yol səyahətində sürücünün qarşılaşdığı obyekt, yer və ya vəziyyət.
Granice: Sayılır: yolun üstündə və kənarında olan yerlər, obyektlər və hadisələr (məsələn, gişe, tunel, tıxac). Sayılmır: yol nişanları və yol xətləri, nəqliyyat vasitələri, şəhər adları.
Odgovori: Yanacaqdoldurma məntəqəsi; Tıxac; Yol təmiri; Körpü; Ödəniş gişesi; Dincəlmə zonası; Polis nəzarət postu; Sərhəd keçid məntəqəsi; Gömrük; Tunel; Dağ aşırımı; Yol qovşağı; Sürət kamerası; Duman; Qar və buz; Yol kənarı kafe 🚀; Yolda keçən inək sürüsü 🚀; Texniki xidmət stansiyası; Yol kənarı satıcılar

### D30504_01 – Adını çək Qafqazda ən məşhur meydanı, prospekti və ya küçəni.
Granice: Sayılır: şəhərin mərkəzindəki adlı meydan, prospekt, bulvar və ya tanınmış küçə. Sayılmır: binalar, parklar, bütün məhəllələr və tarixi qala-saraylar.
Odgovori: Rustaveli prospekti (Tbilisi); Respublika meydanı (Yerevan); Dənizkənarı bulvar (Bakı); Azadlıq meydanı (Tbilisi); Nizami küçəsi (Bakı); Fəvvarələr meydanı (Bakı); Abovyan küçəsi (Yerevan); Şəhidlər xiyabanı (Bakı); Şimal prospekti (Yerevan) 🚀; Batumi meydanı (Batumi) 🚀

### D30603_01 – Adını çək tikintidə və təmirdə yapışdırmaq, boşluqları doldurmaq və ya möhürləmək üçün istifadə olunan maddəni.
Granice: Sayılır: yapışqanlar, məhlullar, doldurucu və möhürləyici maddələr (ümumi adları və ya növləri). Sayılmır: alətlər, boyalar, konkret marka və şirkət adları.
Odgovori: Sement; Yapışqan; Alçı; Silikon; Şpaklyovka; Əhəng; Mastik; Epoksid; Montaj köpüyü; Bitum; Plitə yapışdırıcısı; Akril germetik; Gil 🚀; Kənəf lifi 🚀

### D31002_02 – Adını çək Qafqazda tanınan universal (vaqon), minivan və ya MPV modelinin adını.
Granice: Sayılır: universal kuzov (vaqon), minivan və MPV modelinin adı (markasız, yalnız model adı). Sedan, hetçbek və SUV sayılmır.
Odgovori: Passat Variant; Octavia Combi; Largus; Kalina Universal 🚀; Sharan; Zafira; Galaxy; Espace; Carnival; Vito; Transit; Kangoo; Doblo; Berlingo; Caddy; Logan MCV; Mazda 5 🚀; Previa

### D31202_01 – Adını çək alt paltarlarını və gecə geyimlərini (paltarın altında və ya yatmaq üçün geyilən paltarları)
Granice: Geyim paltarın altında geyilirsə və ya yatmaq üçün geyilirsə; üst geyimlər, idman geyimləri və ayaqqabılar sayılmır.
Odgovori: Mayka; Trusi; Sütyen; Pijama; Gecəlik; Kombinezon 🚀; Kolqot; Korset; Termo-paltar 🚀; Gecə xalatı

### D31204_01 – Adını çək geyim markasını ki, Azərbaycanda, Gürcüstanda və Ermənistanda mağazalarında və ya reklamında tez-tez rast gəlinir.
Granice: Geyim, ayaqqabı və ya aksesuar istehsal edən və ya satan beynəlxalq və ya regional brend (mağaza adı da sayılır). Yalnız bir ölkədə tanınan yerli marka, geyim satmayan şirkətlər və ümumi sözlər (məs. "paltar") sayılmır.
Sumnjivo: preklapanje 0.40
Odgovori: Zara; H&M; Adidas; Nike; LC Waikiki; Mango; Puma; Koton; DeFacto; Gucci; Levi's; Reserved; Massimo Dutti; Pull&Bear; Bershka; Stradivarius 🚀; Gap; Tommy Hilfiger; Calvin Klein; Versace; Hugo Boss; Lacoste; Converse; Reebok; Benetton; Diesel 🚀; Guess; Prada; Armani; Chanel; Dior; Ralph Lauren; The North Face; Columbia; Champion; Under Armour; Dolce & Gabbana; Esprit; Tom Tailor; Jack & Jones; Vero Moda

### D31205_01 – Adını çək Qafqazda zərgərlikdə işlənən və ya kolleksiya üçün toplanan qiymətli daşları.
Granice: Sayılır: mineral və ya üzvi mənşəli daşlar (məsələn, mirvari). Sayılmır: metallar, hazır zərgərlik məmulatları və daşa aid olmayan materiallar.
Odgovori: brilyant; zümrüd; mirvari; yaqut; safir; firuzə; ametist; mərcan; kəhrəba; qranat; əqiq; yəşm; opal; topaz; akvamarin; oniks; lazurit 🚀; yaspis; obsidian 🚀; turmalin; sitrin; aya daşı

### D31406_01 – Adını çək iyirmi və ya otuz yaşında vəfat etmiş, dünyada və Qafqazda tanınan məşhur musiqiçini.
Granice: Yalnız 20–39 yaşında vəfat etmiş musiqiçilər sayılır; 40 yaşdan yuxarı ölənlər, yalnız bir ölkədə tanınan yerli sənətçilər və musiqi ilə bağlı olmayan şəxslər sayılmır.
Odgovori: Volfqanq Amadeus Motsart; Fridrix Şopen; Kurt Kobeyn; Cimi Hendrix; Ceyms Morrison; Janis Coplin; Emi Vaynhaus; Viktor Tsoy 🚀; Franz Şubert; Jorj Bize; Corc Gershvin; Badi Holli 🚀; Otis Redinq

### D31501_01 – Adını çək musiqi dərslərində öyrədilən və ya məktəblilərin çalmağı öyrəndiyi musiqi alətini.
Granice: Musiqi aləti, Cənubi Qafqazda məktəb musiqi dərslərində çalmağı öyrədilən və ya tanış olan alətlərdən biridir; insan səsi, oxumaq və ən nadir ixtisas alətləri sayılmır.
Odgovori: pianino; gitara; skripka; fleyta; baraban; blokfleyt; ksilofon; violonçel; akkordeon; tar; kamança; aşıq sazı; pandur; klarnet; truba; aqmonika; balalayka; üçbucaq 🚀; def; duduk 🚀

### D31502_01 – Adını çək şagirdin idman dərsi üçün məktəb çantasında daşıdığı əşyanı.
Granice: Yalnız idman dərsində istifadə olunan və şagirdin özünə məxsus əşyalar sayılır (geyim, ayaqqabı, dəsmal, su butulkası və s.). Dərslik, dəftər, qələm və pənal sayılmır.
Odgovori: İdman forması; İdman ayaqqabısı; İdman köynəyi; İdman şortu; İdman corabı; Dəsmal; Su butulkası; Terlik; Dezodorant; Tarak; Sabun; Şampun; Atlama ipi 🚀; Ağız qoruyucusu 🚀

### D31504_01 – Adını çək yumşaq, doldurulmuş (plüş) oyuncaq kimi düzəldilən heyvan növünü.
Granice: Yalnız heyvan növləri sayılır (məsələn ayı, dovşan), yumşaq plüş oyuncaq kimi. Konkret brend adları, kuklalar və cizgi qəhrəmanları sayılmır.
Sumnjivo: preklapanje 0.31
Odgovori: Ayı; Dovşan; Pişik; İt; Fil; Meymun; Pinqvin; Ördək; Dinozavr; Timsah; Ahtapot 🚀; Kenquru 🚀; Ayıbalığı; Toyuq; Qurbağa; Balina

### D31505_01 – Adını çək Qafqazda məktəb tənəffüsündə uşaqların yediyi duzlu qəlyanaltını.
Granice: Şirniyyatlar və sendviçlər sayılmır. İçkilər və tam yeməklər də sayılmır. Yalnız şirin olmayan, əl ilə yeyilən qəlyanaltılar sayılır.
Sumnjivo: preklapanje 0.33
Odgovori: Kartof çipsi; Kraker; Popkorn; Duzlu fıstıq; Pretsel; Çörək çubuğu; Samsa; Çəbrək; Pirojki; Xaçapuri; Lobiani 🚀; Qovrulmuş noxud 🚀

### D31604_02 – Adını çək Qafqazda tanınan, 1975-ci ildən sonra yaranmış internet və ya texnologiya şirkətini.
Granice: Şirkət 1975-ci ildən sonra yaranmalıdır. Kompüter və noutbuk istehsalçıları sayılmır. Axtarış sistemi, sosial şəbəkə, video, musiqi, səyahət və ya tətbiq şirkətləri sayılır.
Sumnjivo: preklapanje 0.33
Odgovori: Google; YouTube; Facebook; Instagram; WhatsApp; Telegram; TikTok; Amazon; Netflix; Yandex; Uber; Spotify; Airbnb; Booking.com; Skype; Zoom; Snapchat; LinkedIn; X; Bolt 🚀; Avast 🚀

### D31903_01 – Adını çək idman geyimi, ayaqqabı və ya idman avadanlığı istehsal edən məşhur markaları.
Granice: Yalnız idman geyimi, ayaqqabı və ya idman avadanlığı istehsal edən şirkətlərin markası sayılır; mağaza zəncirləri və ümumi sözlər (məsələn, "idman") sayılmır.
Sumnjivo: preklapanje 0.40
Odgovori: Nike; Adidas; Puma; Reebok; Converse; Asics; New Balance; Kappa; Fila; Speedo; Jordan; The North Face; Champion; Under Armour; Lotto 🚀; Umbro; Wilson; Head; Hummel; Columbia; Spalding; Mikasa 🚀; Joma; Diadora; Mizuno; Yonex; Babolat; Macron; Salomon; Molten; Erima; Errea; Givova; Uhlsport

### D31904_01 – Adını deyin: yüngül atletikanın yarış və ya sahə növlərindən biri (pist, sahə və ya yol üzrə)
Granice: Yalnız rəsmi yüngül atletika növləri sayılır (qaçış, tullanma, atma, yeriş, çoxnövlü müsabiqələr); idmançıların adları və digər idman növləri sayılmır.
Odgovori: 100 metr; 200 metr; 400 metr; 800 metr; 1500 metr; 5000 metr; 10000 metr; Maraton; Yarım maraton; Estafet; 110 metr əngəllə qaçış; 400 metr əngəllə qaçış; 3000 metr maneəli qaçış; Uzunluğa tullanma; Üçadımla tullanma; Hündürlüyə tullanma; Şestlə tullanma; Nizə atma; Disk atma; Çəkic atma; Gülləni itələmə; Yeriş 🚀; Dekatlon; Heptatlon 🚀

### D31905_01 – Adını çək komanda idman növünü, ki, topla oynanır.
Granice: Yalnız topla oynanılan komanda idman növləri sayılır. Fərdi idman növləri, komandaların və oyunçuların adları, habelə topu raketka, bita və ya çubuqla vuran oyunlar sayılmır.
Sumnjivo: preklapanje 0.45
Odgovori: futbol; basketbol; voleybol; regbi; amerikan futbolu; handbol; futzal; mini-futbol; su polosu 🚀; netbol 🚀; qolbol

### D32305_01 – Adlandırın Qafqazda qədim sivilizasiyaların ilk dəfə hazırladığı və ya tikdiyi şeyləri.
Granice: Sayılır: Ermənistan, Azərbaycan və Gürcüstan ərazisində eramızın ilk əsrlərindən əvvəl və ya eramızın ilk əsrlərində yaranmış əşyalar, tikililər və texnologiyalar. Sayılmır: orta əsr və sonrakı tikililər, Qafqazdan kənar ixtiralar və şəxsi əşyalar.
Odgovori: Şərab istehsalı 🚀; Qvevri; Uplistsixe mağara şəhəri; Erebuni qalası; Urartu suvarma kanalları; Dəmirdən silah və alətlər 🚀; Vani qızıl əşyaları; Qədim sikkələr; Qobustan qaya təsvirləri; Kür-Araz keramikası

### D30101_01 – Adını çəkin: Qafqaz regionunda (Ermənistan, Azərbaycan, Gürcüstan) böyük çayın birbaşa sahilində yerləşən şəhərlər.
Granice: Şəhər öz ərazisi ilə Kür, Mtkvari, Rioni, Araz və ya Mingəçevir su anbarı kimi böyük çayın sahilində olmalıdır; kiçik çaylar, dəniz sahili və yalnız yaxınlıqda olan şəhərlər sayılmır.
Sumnjivo: kratak popis (8), preklapanje 0.62 sa 02.01.220 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Tbilisi; Gori 🚀; Kutaisi; Rustavi; Mingəçevir; Poti; Salyan; Culfa 🚀
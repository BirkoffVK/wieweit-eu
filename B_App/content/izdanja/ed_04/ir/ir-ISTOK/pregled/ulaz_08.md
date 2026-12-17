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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_08.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K2203_01 – Adını çək Cənubi Qafqazda (Azərbaycan, Gürcüstan, Ermənistan) doğulmuş və ya burada əsas elmi işini görmüş məşhur fizik və ya kimyaçının tam adını.
Granice: Yalnız fizik və ya kimyaçılar; riyaziyyatçılar, mühəndislər və bioloqlar sayılmır; region xaricində doğulub işləyən alimlər sayılmır; tam ad və ya soyad kifayətdir.
Sumnjivo: malo odgovora (8)
Odgovori: Lev Landau 🚀; Viktor Ambarsumyan; Artem Alikhanyan; Abram Alikhanov; Yuri Oganesyan 🚀; Elevter Andronikaşvili; Aleksandre Cavaxişvili; Ağahan Abbasov

### K2204_01 – Adını çək fizika, kimya və ya tibb üzrə Nobel mükafatı almış alimlərin.
Granice: Yalnız fizika, kimya və tibb üzrə Nobel mükafatı sahibləri, adı ilə; ədəbiyyat, sülh və iqtisad mükafatları sayılmır; hər alim bir dəfə.
Odgovori: Albert Eynşteyn; Mari Küri; Pyer Küri; Vilhelm Rentgen; Aleksandr Fleminq; İvan Pavlov 🚀; Quqlielmo Markoni 🚀; Nils Bor; Maks Plank; Verner Heyzenberq; Erviin Şredinger; Pol Dirak; Enriko Fermi; Riçard Feynman; Frensis Krik; Ceyms Uotson; Ernest Rezerford; Robert Koch; Lev Landau; Pyotr Kapitsa; Linus Poling; Otto Han; Santyaqo Ramon i Kajal; İrena Jolio-Küri

### K2205_01 – Adlandırın Qafqazda xatırlanan təbii fəlakət və ya fəlakət növü.
Granice: Konkret tarixi hadisə (zəlzələ, sel) və ya fəlakət növü (zəlzələ, sel, sürüşmə və s.). İnsan səbəbli hadisələr (qəza, müharibə) sayılmır.
Odgovori: zəlzələ; sel; Spitak zəlzələsi; uçqun; sürüşmə; quraqlıq; dolu; 2015 Tbilisi seli; Şamaxı zəlzələsi 🚀; Gəncə zəlzələsi 🚀

### K2206_01 – Name həndəsi fiqurları (düz, ikiölçülü fiqurları) onların adı ilə.
Granice: Sayılır: müstəvidəki həndəsi fiqurların adları, o cümlədən gündəlik şəkil adları (ürək, ulduz). Sayılmır: fəza cisimləri (kub, kürə, silindr), düsturlar, ölçü vahidləri.
Odgovori: üçbucaq; dördbucaq; kvadrat; düzbucaqlı; romb; paraleloqram; trapesiya; beşbucaq; altıbucaq; səkkizbucaq; onbucaq; dairə; yarımdairə 🚀; ellips; ulduz; ürək; uçurtma 🚀

### K2302_01 – Adını çək Qafqazda baş vermiş və ya regiona birbaşa təsir etmiş müharibə və ya döyüşü.
Granice: Müharibə və ya döyüş Qafqazda (Ermənistan, Azərbaycan, Gürcüstan və ya Şimali Qafqaz) baş vermiş və ya regiona birbaşa təsir etmiş olmalıdır. Ümumi anlayışlar, məsələn "Birinci Dünya müharibəsi" və ya "soyuq müharibə", sayılmır.
Odgovori: Qarabağ müharibəsi; 44 günlük müharibə; Rusiya–Gürcüstan müharibəsi; Abxaziya müharibəsi; Cənubi Osetiya müharibəsi; Qafqaz müharibəsi; Rusiya–İran müharibəsi; Rusiya–Osmanlı müharibəsi; Birinci Çeçen müharibəsi; İkinci Çeçen müharibəsi; Azərbaycan–Ermənistan müharibəsi; Qafqaz cəbhəsi; Sarıqamış döyüşü 🚀; Sardarabad döyüşü 🚀; Başabaran döyüşü; Kars mühasirəsi; Səfəvi–Osmanlı müharibələri

### K2303_01 – Adını çək dövlət və ya şəhər qurumunda (məktəb, xəstəxana, məhkəmə, idarə, xidmət) işlənilən peşə və ya vəzifəni.
Granice: Peşənin və ya vəzifənin adı, dövlət və ya bələdiyyə qurumunda işləyən peşə. Özəl şirkətdəki iş və ümumi sözlər (məsələn, "işçi") sayılmır.
Odgovori: müəllim; həkim; polis; tibb bacısı; məmur; hakim; prokuror; yanğınsöndürən; kitabxanaçı; gömrükçü; sərhədçi; sosial işçi; arxivçi 🚀; meşəbəy 🚀

### K2305_01 – Adını çəkin Qafqaz xalqlarının qədim miflərindən olan qəhrəman, tanrı və ya əfsanəvi məxluq
Granice: Qədim mif və ya qəhrəmanlıq eposunun surəti, Qafqazda və ya Qafqaz xalqları arasında tanınan; real tarixi şəxslər və müasir folklor sayılmır
Sumnjivo: malo odgovora (9)
Odgovori: Prometey; Almasti; Amirani; Hayk; Anahit; Div; Vişap 🚀; Dali 🚀; Soslan

### K2305_02 – Adını çəkin Qafqazda arxeoloji qazıntılarda tapılmış qədim əşya
Granice: Qədim qab, pul, alət və ya zinət əşyası, Azərbaycan, Ermənistan və ya Gürcüstan ərazisində tapılmış; müasir əşyalar və xarici muzeylərdəki tapıntılar sayılmır
Sumnjivo: malo odgovora (8)
Odgovori: Kür-Araz keramikası; Trialeti kuboku; Kolxida sikkələri; Vani qızıl əşyaları; Urartu bürünc qalxanları 🚀; Dmanisi daş alətləri; Şulaveri-Qora qabları 🚀; Metsamor gil fiqurları

### K2306_02 – Adlandırın 1945-ci ildən sonra Qafqazda cəmiyyəti dəyişmiş ictimai hərəkat, islahat və ya mədəni dəyişikliyi.
Granice: Yalnız 1945-ci ildən sonra baş vermiş, adı olan hərəkat, islahat və ya mədəni dəyişiklik; ümumi anlayışlar (məsələn, modernləşmə, şəhərləşmə) sayılmır.
Odgovori: Perestroyka; Qlasnost; Ərimə 🚀; Qızıl gül inqilabı; Məxmər inqilab; Xalq Cəbhəsi; Qarabağ hərəkatı; Dissident hərəkatı 🚀; Ekoloji hərəkat; Qadın hüquqları hərəkatı

### K2401_01 – Adlandırın: fantastika, fantasy və ya fantastik əsərlər yazan yazıçılar
Granice: Əsas yaradıcılığı elmi-fantastika, fantasy və ya fantastik əsərlər olan müəllif; hər ölkə və dövr; əsasən realist romanlar yazan yazıçılar sayılmır.
Odgovori: Tolkien; Co Rouling; Jül Vern; Stiven King; Corc Martin; Ayzek Azimov; Herbert Uells; Meri Şelli; Rey Bredberi; Artur Klark; Filip K. Dik; Frenk Herbert; Stanislav Lem; Nil Qeyman; Duqlas Adams; Ursula Le Quin; Arkadi və Boris Strugatski; Andjey Sapkovski; Terri Pratçett; Aleksandr Volkov; İvan Yefremov; Yevgeni Zamyatin; Kir Bulıçov 🚀; Vladimir Obruçev 🚀

### K2401_02 – Adlandırın: dünyada məşhur şairlər
Granice: Əsasən şeirləri ilə tanınan şair, hər ölkə və dövr; yalnız nasir və ya dramaturq kimi tanınanlar sayılmır.
Odgovori: Puşkin; Nizami Gəncəvi; Məhəmməd Füzuli; Mövlana Ruminin; Hafiz; Ömər Xəyyam; Sədi Şirazi; Firdovsi; Şota Rustaveli; Hovhannes Tumanyan; Səməd Vurğun; Mirzə Ələkbər Sabir; Molla Pənah Vaqif; İmadəddin Nəsimi; Şah İsmayıl Xətai; Sergey Yesenin; Mixail Lermontov; Lord Bayron; Höte; Dante Alighieri; Heinrich Heine; Rainer Maria Rilke; Viktor Hüqo; Federiko Qarsia Lorka; Pablo Neruda; Anna Axmatova; Aleksandr Blok; Vladimir Mayakovski; Taras Şevçenko; Adam Mitskeviç; Uolt Uitmen; Emili Dikinson; Avetik İsahakyan; Sayat-Nova 🚀; Mihai Eminesku 🚀

### K2402_01 – Adını çəkin: Qafqazın bir çox ölkəsində tanınan qəzet və ya jurnal.
Granice: Yalnız qəzet, jurnal və ya onların xəbər saytları sayılır; televiziya və radio kanalları sayılmır.
Odgovori: Azadlıq 🚀; Yeni Müsavat; Kommersant; Eurasianet; Civil.ge 🚀; Jam-news; Kviris Palitra; Rezonansi; Ekspress; Hraparak; Aravot; Azg; Kavkaz-Uzel

### K2402_02 – Adını çəkin: Qafqazda danışılan yerli dialekt və ya azlıq dili.
Granice: Yalnız bölgədə danışılan yerli dialektlər və azlıq dilləri sayılır; Azərbaycan, Gürcü və Erməni rəsmi dilləri sayılmır.
Odgovori: Udi; Lezgi 🚀; Talış; Tat; Svan; Mingrel; Laz; Abxaz; Osetin; Kürd (kurmanci); Tsaxur; Budux; Juhuri; Qarabağ ləhcəsi; Kist 🚀; Assur; Lak

### K2403_01 – Adlandırın kitab və ya nəşr növü (məsələn, atlas, reseptlər kitabı).
Granice: Janr və ya nəşrin növü sayılır, məsələn atlas, ensiklopediya, komiks, jurnal; konkret kitabın adı və müəllif sayılmır.
Odgovori: Atlas; Ensiklopediya; Lüğət; Komiks; Dərslik; Jurnal; Qəzet; Reseptlər kitabı; Fotoalbom; Kataloq; Broşür; Bioqrafiya; Gündəlik; Bülleten 🚀; Hekayələr toplusu; Telefon kitabçası 🚀

### K2403_02 – Adlandırın kitab əsasında çəkilmiş film.
Granice: Yalnız kitabın adı yazılır; filmin rejissoru, aktyoru və ümumi janr sayılmır.
Odgovori: Üç muşketyor 🚀; Robinzon Kruzo; Anna Karenina; Harri Potter; Don Kixot; Kapitanın qızı; Doktor Jivaqo; Cəngəllik kitabı; Pinokkio; Ağ Bim Qara Qulaq 🚀

### K2404_01 – Adını çək klaviatura işarələrindən düzəldilən emoticon növlərini (məsələn :) ).
Granice: Sayılır: klaviatura simvollarından ibarət emoticonların ümumi adları. Şəkilli emoji (🙂) və konkret simvol kombinasiyası (məsələn ":)") cavab deyil.
Odgovori: Təbəssüm; Qəmgin üz; Göz vurma; Böyük gülüş; Dil çıxarma; Ürək; Təəccüb; Qəzəb; Qəhqəhə; Bezginlik 🚀; Şən gözlər 🚀; Göz yaşı; Şübhə; Gözlük; Mat qalma

### K2405_01 – Adını çək şəhərdə gündəlik istifadə olunan nəqliyyat vasitəsini və ya xidməti ki, onu Qafqazın üç ölkəsinin hər birində demək olar ki, eyni adla bilirlər.
Granice: Yalnız nəqliyyat vasitəsi və ya şəhər xidməti sayılır; yer adları, şəxs adları və yalnız bir ölkəyə məxsus adlar sayılmır.
Odgovori: Taksi; Metro; Tramvay; Avtobus; Trolleybus; Minibus; Otel; Restoran; Kafe; Teleferik 🚀; Motel 🚀

### K2406_01 – Name Qafqazda uğur gətirdiyinə və ya bədbəxtlik gətirdiyinə inanılan əşya və ya əlaməti.
Granice: Yalnız xürafat, nəzər-muncuq və uğur əşyaları sayılır (həm Azərbaycanda, həm Ermənistanda, həm Gürcüstanda tanınanlar); dini duа və ayinlər sayılmır.
Odgovori: nəzər muncuğu; at nalı; qara pişik; sınmış güzgü; qırmızı sap; dörd yarpaqlı yonca; duz tökmək; bayquş; qarğa; Fatimənin əli; kəhrəba; masanın üstündə ayaqqabı 🚀; düşən çəngəl 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_05.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1303_01 – Adını çəkin: Qafqazda göstərilən uzunmüddətli gündəlik və ya həftəlik dram serialı (sabun opera və ya telenovela).
Granice: Uzun müddət davam edən gündəlik və ya həftəlik dram serialları və telenovelalar; tək filmlər, mini-seriallar, sitkomlar və xəbər proqramları sayılmır.
Sumnjivo: malo odgovora (5)
Odgovori: Sadə Mariya; Kara Sevda; Möhtəşəm Yüzyıl; Qadağan məhəbbət 🚀; Rubi 🚀

### K1303_02 – Adını çəkin: Qafqazda tanınan komediya seriyası (sitkom), yəni yumor üzərində qurulmuş seriallar.
Granice: Yalnız yumora əsaslanan seriallar və sitkomlar; dram, xəbər, şou və reallıq proqramları sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: Dostlar; Big Bang nəzəriyyəsi; Hər şeyi necə tanış oldum; Simpsonlar; Ofis; Kuxnya 🚀; Univer 🚀; Brooklyn 99

### K1304_01 – Adını çək qorxu filmlərinin canavarını, qatilini və ya şər personajını.
Granice: Yalnız qorxu filmlərinin personajları (canavar, qatil, vampir, ruh, kukla və s.). Aktyorların adları və filmlərin özləri sayılmır.
Odgovori: Drakula; Frankenşteynin canavarı; Freddi Kruger; Cason Vurhiz; Maykl Mayers; Pennivays; Çaki 🚀; Nosferatu; Samara 🚀; Mumiya; Qurd adam; Pinhead; Annabelle; Ksenomorf

### K1304_02 – Adını çək üç və ya daha çox filmdən ibarət məşhur film seriyasını.
Granice: Yalnız üç və ya daha çox filmi olan seriyalar. Tək film, iki hissəli film və TV serialları sayılmır.
Odgovori: Ulduz döyüşləri; Harri Potter; Həlqələrin Ağası; Ceyms Bond; Sürətli və Qəzəbli; Qeyri-mümkün missiya; Matrix; Karib dənizinin quldurları; Oyuncaq hekayəsi; Yura dövrü; Gələcəyə qayıdış; Terminator; Şrek; İndiana Cons; Rokki; Evdə tək qalmış 🚀; Buz dövrü; Kunq-fu Panda 🚀

### K1305_01 – Adını çək Gürcüstan, Ermənistan və ya Azərbaycan kökənli dünyaca tanınmış model, moda dizayneri və ya moda ikonasını.
Granice: Doğulma yeri və ya ailə kökü bu üç ölkəyə aid olmalıdır. Aktyor, müğənni və rejissorlar sayılmır, yalnız moda dünyası ilə bağlı şəxslər.
Sumnjivo: malo odgovora (5)
Odgovori: Demna Gvasalia; Guram Gvasalia 🚀; Kim Kardashian; Khloé Kardashian; Kourtney Kardashian 🚀

### K1306_01 – Deyin uşaqlıqda baxılan uşaq serialı və ya cizgi filminin adı
Granice: Yalnız uşaqlar üçün hazırlanmış seriallar və cizgi serialları sayılır, istənilən onillikdən; tək filmlər, kitablar və komikslər sayılmır.
Odgovori: Tom və Cerri; Ну, погоди!; Vinni-Pux; Çeburaşka; Kroko Gena 🚀; Yeralaş; Masha və Ayı; Smeshariki 🚀; Pokemon; DuckTales

### K1306_02 – Deyin son 15 ildə striminq platformalarında (Netflix, HBO Max, Disney+ və s.) çıxmış xarici serialın adı
Granice: Yalnız xarici serial adları sayılır; filmlər, Azərbaycan, Türkiyə və ya başqa yerli istehsallı seriallar və 15 ildən əvvəl yayımlanmış seriallar sayılmır.
Odgovori: Squid Game; Stranger Things; The Crown; Money Heist; Wednesday; The Witcher; Bridgerton; Dark 🚀; Black Mirror; Ted Lasso 🚀

### K1401_01 – Adını çəkin Qafqazda tanınan qadın solo müğənnilər
Granice: Yalnız qadın solo ifaçılar, istənilən ölkədən; qruplar və kişi müğənnilər sayılmır.
Sumnjivo: preklapanje 0.37
Odgovori: Madonna; Beyoncé; Shakira; Céline Dion; Whitney Houston; Mariah Carey; Adele; Rihanna; Lady Gaga; Britney Spears; Taylor Swift; Dua Lipa; Ariana Grande; Cher; Björk 🚀; Sevda Alekperova; Aygün Kazımova; Sirusho; Iveta Mukuchyan 🚀

### K1401_02 – Adını çəkin dünyanın məşhur rok qruplarını
Granice: Yalnız rok qrupları (solo ifaçılar və pop qrupları sayılmır); istənilən ölkədən.
Odgovori: Queen; Led Zeppelin; The Rolling Stones; Pink Floyd; AC/DC; Deep Purple; Scorpions; Metallica; The Beatles; U2; Nirvana; Guns N' Roses; Bon Jovi; Rammstein 🚀; Red Hot Chili Peppers; Gorillaz; Lordi 🚀

### K1402_01 – Adını çək Qafqazdan (Azərbaycan, Ermənistan, Gürcüstan) çıxmış dünyada tanınmış alətçalan musiqiçini (skripkaçı, pianoçu, violonçelçi, duduqçu və s.).
Granice: Sayılır yalnız instrumental ifaçılar, doğulduğu və ya əsas fəaliyyətini göstərdiyi yer AM, AZ və ya GE. Müğənnilər, dirijorlar və bəstəkarlar sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Mstislav Rostropoviç 🚀; Liana İsakadze; Lisa Batiaşvili; Eliso Virsaladze; Sergey Babayan; Tiqran Həmasyan; Civan Qasparyan; Vaqif Mustafazadə 🚀; Narek Həkobyan

### K1403_01 – Adını çək Cənubi Qafqazda məşhur olan rəqs növünü.
Granice: Rəqs növünün adı (xalq, bal, klub və ya səhnə rəqsi). Konkret rəqs hərəkəti, rəqs qrupu və ya musiqi əsərinin adı sayılmır.
Odgovori: Lezginka; Yallı; Kartuli; Xorumi 🚀; Köçari; Perçuli; Yarxuşta 🚀; Balet; Vals; Tango; Rumba; Samba; Cha-cha; Foksrot; Diskotek; Hip-hop; Breykdans; Tverk; Müasir rəqs; Caz rəqsi

### K1404_01 – Adını çək sirk nömrəsi və ya küçə ifaçısının növü (akrobat, klovn, jonqlyor, sehrbaz və s.).
Granice: Sayılır: sirk və ya küçədə ifa olunan nömrə, yaxud onu ifa edən ifaçı. Sayılmır: konsert məkanları, festival adları və teatr tamaşaları.
Odgovori: Klovn; Akrobat; Sehrbaz; Jonqlyor; Pantomima; Od uducu 🚀; Trapesçi; Heyvan təlimçisi; Ekvilibrist; Monosiklçi 🚀

### K1405_01 – Adını çək məşhur opera müğənnisini, Azərbaycanda, Gürcüstanda və ya Ermənistanda doğulmuş və ya bu ölkələrdə çıxış etmiş solisti.
Granice: Yalnız opera solistləri sayılır (xor müğənniləri, estrada və mugam ifaçıları sayılmır); müğənninin hansı dövrdə yaşadığı və hansı teatrda oxuduğu önəmli deyil.
Sumnjivo: malo odgovora (8)
Odgovori: Bülbül; Paata Burchuladze; Şövkət Ələkbərova; Nino Surguladze; Anita Rachvelishvili; Nino Machaidze; Hasmik Papian 🚀; Zurab Sotkilava 🚀

### K1406_01 – Adını çək dünyanın hər yerində tanınan məşhur albomu.
Granice: Yalnız albomun adı, qrupun və ya müğənnin adı yox. Yalnız studiya albomları; təkcə mahnılar, kompilyasiyalar və canlı yazılar sayılmır.
Odgovori: Thriller; The Dark Side of the Moon; Abbey Road; Nevermind; Hotel California; Back in Black; Rumours; Led Zeppelin IV; Sgt. Pepper's Lonely Hearts Club Band; The Wall; Like a Virgin; A Night at the Opera; Appetite for Destruction; Tubular Bells 🚀; Autobahn 🚀

### K1501_01 – Adını çək incəsənət dərslərində öyrənilən məşhur rəssamı.
Granice: Yalnız rəssamlar (rəsm əsərləri çəkənlər); heykəltəraşlar və memarlar sayılmır; istənilən dövr və millət.
Odgovori: Leonardo da Vinçi; Vinsent van Qoq; Pablo Pikasso; Klod Mone; Rembrandt; Salvador Dali; Rafael Sanzio; Qustav Klimt; Frida Kalo; Vasili Kandinski; Edvard Munk; Pierre-Auguste Renuar; Anri Matis; Andy Uorhol; Marc Şaqal; Fransisko Qoya; Sandro Botiçelli; Ivan Ayvazovski 🚀; Niko Pirosmani 🚀; Pol Qoken; Pol Sezann; Edqar Deqa; Yan Vermeer; Karavaccio; Diego Velaskes; Tisian; Hyeronimus Bosch; Əzim Əzimzadə; Tahir Salahov; Martiros Sarian; Ilya Repin; Hokusai; Piter Bryueqel; Cakson Pollok; Yoan Miró; Vasilii Kandinski; Kazimir Malevič; Mixail Vrubel; Bəhruz Kəngərli; Lado Qudiaşvili

### K1502_01 – Adını çək məktəb rəsm dərsində istifadə olunan material və ya aləti.
Granice: Rəsm dərsində istifadə olunan boya, fırça, kağız, gil və s.; adi qələm və karandaş sayılmır.
Odgovori: akvarel; guaş; tempera; plastilin; mum boyaq; fırça; palitra; albom kağızı; heykəltəraşlıq gili; yapışqan; qayçı; ağac kömürü 🚀; linoleum oyma bıçağı 🚀

### K1502_02 – Adını çək şagirdin məktəbə çantasında apardığı, qələm və dəftərdən başqa əşyanı.
Granice: Məktəbə gündəlik gətirilən əşyalar; qələm, karandaş, dəftər və pənal sayılmır.
Odgovori: su butulkası; nahar qutusu; dəsmal; idman forması; şlepkə; telefon; açar; alma; şokolad; sendviç; dərslik; qulaqlıq; əlcək; şərf; pul kisəsi; saç toqqası; kiçik oyuncaq; güzgü; metro kartı 🚀; inhalyator 🚀

### K1503_01 – Adını çək stol oyununu, ki, taxta lövhə üzərində daşlar, fiqurlar və ya kürəciklərlə oynanılır.
Granice: Oyun lövhə və ya taxta üzərində oynanılmalıdır; kart və kompüter oyunları sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: Şahmat; Dama; Nərd; Monopoli; Ludo 🚀; Yılan və nərdivan; Qo; Reversi 🚀

### K1503_02 – Adını çək məşhur video oyunu, personajı və ya oyun konsolunu, ki, Qafqazda uşaqlar onunla oynayıblar.
Granice: Konkret oyun adı, personaj və ya konsol; ümumi janr adları (məsələn, "arcade") və kart oyunları sayılmır.
Sumnjivo: preklapanje 0.33
Odgovori: Tetris; Super Mario; Pac-Man; Sonic; PlayStation; Nintendo; Sega Mega Drive; Dendy 🚀; Game Boy; Contra 🚀; Mortal Kombat; Prince of Persia

### K1504_01 – Adını çək uşaqların oynadığı oyuncaq nəqliyyat vasitəsi növünü (məsələn maşın, qatar, təyyarə və s.).
Granice: Yalnız oyuncaq nəqliyyat növünün ümumi adı; konkret marka, model və ya real nəqliyyat vasitəsinin adı sayılmır.
Odgovori: Oyuncaq maşın; Oyuncaq qatar; Oyuncaq təyyarə; Oyuncaq helikopter; Oyuncaq avtobus; Oyuncaq tank; Oyuncaq yük maşını; Oyuncaq motosiklet; Oyuncaq gəmi; Oyuncaq traktor; Oyuncaq samokat; Oyuncaq velosiped; Oyuncaq ekskavator; Oyuncaq kran; Oyuncaq tramvay 🚀; Oyuncaq raket 🚀
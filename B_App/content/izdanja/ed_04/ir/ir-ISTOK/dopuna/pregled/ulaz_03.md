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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D1706_01 – Adını çək Qafqazda (Ermənistan, Azərbaycan, Gürcüstan) soyuq və ya yağışlı payız havasında geyilən paltar və ya aksesuarı.
Granice: Sayılır: soyuq və ya yağışlı havada geyilən paltar və aksesuarlar; yay geyimləri və ayaqqabılar sayılmır.
Odgovori: Palto; Plaş; Gödəkçə; Şərf; Papaq; Əlcək; Sviter; Şal; Kürk; Qalın corab 🚀; Çuxa 🚀; Kepka

### D1803_01 – Sadalayın, futbol matçında fanatların stadionda yediyi və ya içdiyi yeməklər və içkilər.
Granice: Sayılır: stadionda və ya matç ətrafında fanatlara satılan yeməklər və içkilər (Azərbaycan, Gürcüstan, Ermənistan). Sayılmır: restoran menyuları və evdə hazırlanan yeməklər.
Odgovori: Pivə; Çay; Kola; Su; Limonad; Qazlı su; Meyvə şirəsi; Hamburger; Hot-dog; Şaurma; Sendviç; Pizza; Şiş kabab; Xaçapuri; Xinkali 🚀; Çərəz 🚀; Çips; Qarğıdalı; Dondurma; Şokolad

### D1901_01 – Adını çək Olimpiya Oyunlarına ev sahibliyi etmiş şəhər.
Granice: Sayılır: hər hansı yay və ya qış Olimpiya Oyunlarının həqiqətən keçirildiyi şəhər, ölkənin adı yox. Sayılmır: yalnız namizəd olmuş, amma oyun keçirməmiş şəhərlər.
Sumnjivo: preklapanje 0.30
Odgovori: Afina; Pekin; London; Moskva; Rio-de-Janeyro; Paris; Tokio; Barselona; Seul; Atlanta; Sidney; Mexiko şəhəri; Monreal; Münhen; Soçi; Vankuver; Los-Ancelos; Roma; Berlin; Melburn; Helsinki; Stokholm; Sapporo; İnnsbruk; Kalqari; Sarayevo; Lillehammer; Turin; Sankt-Moritz; Şamoni 🚀; Antverpen 🚀

### D1904_01 – Adını deyin: hovuzda və ya çimərlikdə istifadə olunan əşyalar
Granice: Sayılır: üzmək, çimmək və günəşdə istirahət üçün hovuz və çimərlikdə istifadə olunan əşyalar; sayılmır: yemək, geyim-kecim ümumi mənada, avtomobil və hovuzun tikinti hissələri.
Sumnjivo: preklapanje 0.40
Odgovori: Üzgüçülük eynəyi; Üzgəc; Üzgüçülük papağı; Şnorkel; Qol qanadları 🚀; Burun qısqacı 🚀; Qulaq tıxacı; Üzmə lövhəsi; Xilasedici halqa; Şişirilən döşək; Şezlonq; Çətir; Günəş kremi; Gün eynəyi; Çimərlik dəsmalı; Çimərlik topu; Çimərlik çantası; Şlepka; Qum vedrəsi; Sörf taxtası

### D1906_01 – Adını çək Tur de Fransda (Fransa turu) yarışmış velosipedçi.
Granice: Sayılır: real velosipedçi, ən azı bir dəfə Tur de Fransda start götürmüş. Sayılmır: komandalar, məşqçilər, digər idman növləri və Tur de Fransda heç vaxt yarışmamış şəxslər.
Odgovori: Lens Armstronq 🚀; Tadey Pogaçar; Erik Merks; Mark Kavendiş 🚀; Kris Froum; Marko Pantani; Pyotr Sagan; Migel Indurayn; Bernar Ino; Qreq Lemond; Yan Ulrix; Alberto Kontador; Vinçenzo Nibali; Yonas Vingeqoord

### D2001_01 – Adını çək Ermənistan, Azərbaycan və Gürcüstan təbiətində vəhşi yaşayan sürünən və ya suda-quruda yaşayan heyvanı.
Granice: Sayılır: qurbağa, semender, ilan, kərtənkələ, tısbağa, yalnız vəhşi təbiətdə yaşayanlar. Sayılmır: zooparkda, akvariumda və evdə saxlanılan heyvanlar, habelə ümumi sinif adları (məsələn, “sürünən”).
Sumnjivo: malo odgovora (9)
Odgovori: Gürz; Su ilanı; Göl qurbağası; Adi qurbağa; Divar kərtənkələsi 🚀; Yaşıl kərtənkələ; Xəzər tısbağası; Ağac qurbağası; Semender 🚀

### D2002_01 – Adını çək böyük və ya nəhəng it cinsini.
Granice: Cins iri və ya nəhəng it kimi tanınırsa sayılır. Kiçik və orta cinslər sayılmır, eləcə də cinsin adı yalnız ümumi "it" sözü olduqda.
Odgovori: Böyük Dan; Sankt-Bernar; Nyufaundlend; İngilis mastifi; Bullmastif; Kane Korso; Berner dağ iti; Anadolu çobanı; Bordo dogu; Boerboel; Pireney dağ iti; Leonberger 🚀; İrlandiya canavar iti 🚀

### D2003_01 – Adını çək Qafqazda sahillərdə və dənizdə yaşayan quşları.
Granice: Dəniz, göl və çay sahillərində yaşayan, suda ov edən və ya sahildə gəzən quşlar sayılır; ev və zoopark quşları sayılmır.
Sumnjivo: malo odgovora (5)
Odgovori: martı; çay qaranquşu; pelikan 🚀; flamingo 🚀; kormoran

### D2004_01 – Adını çək regionun zooparklarında görə biləcəyin iri və ya vəhşi pişik növünü.
Granice: Ev pişikləri sayılmır. Pişik ailəsindən olan vəhşi heyvanlar (aslan, pələng, bəbir və s.) sayılır, hansı zooparkda olduğu fərq etmir.
Sumnjivo: malo odgovora (9)
Odgovori: Aslan; Pələng; Bəbir; Gepard; Yaquar; Puma; Vaşaq; Manul 🚀; Qar bəbiri 🚀

### D2004_02 – Adını çək regionun akvariumlarında göstərilən dəniz heyvanını.
Granice: Yalnız dəniz və okean canlıları sayılır (balıqlar, dəniz məməliləri, sürünənlər, xərçəngkimilər, molyuskalar və s.). Şirin su balıqları və quru heyvanları sayılmır.
Odgovori: Delfin; Akula; Ahtapot; Dəniz ulduzu; Dəniz xərçəngi; Dəniz tısbağası; Medüza; Kalmar; Klounfiş; Şüa balığı; Dəniz aslanı 🚀; Dəniz atı 🚀; Dəniz kirpisi

### D2005_01 – Adını çək həşəratı və ya kiçik heyvanı ki, insanı sancır və ya dişləyir.
Granice: Sayılır: həşəratlar və digər kiçik heyvanlar (məsələn gənə, əqrəb, hörümçək), ki, insanı sancır və ya dişləyir. Sayılmır: iri məməlilər, quşlar, ilanlar.
Sumnjivo: malo odgovora (9)
Odgovori: Ağcaqanad; Arı; Əqrəb; Qarışqa; Gənə; Yaban arısı; Eşşək milçəyi; Birə 🚀; Karakurt 🚀

### D2006_01 – Adını çək pişik cinsini.
Granice: Yalnız təsdiqlənmiş pişik cinsinin adı sayılır (məsələn, Fars, Siam). Fərdi pişiklərin adları, "küçə pişiyi" kimi cins olmayan ifadələr və ümumi "pişik" sözü sayılmır.
Odgovori: Fars pişiyi; Siam pişiyi; Maine Coon; Sfinks; Şotland qatlanan; Britaniya pişiyi; Benqal; Reqdoll; Rus mavisi; Ankara pişiyi; Birma pişiyi; Əbəssin; Norveç meşə pişiyi; Van pişiyi 🚀; Menks 🚀

### D2104_01 – Adını çək evdə, otaqda və ya pəncərə yanında saxlanılan dekorativ yarpaqlı və ya çiçəkli bitkini.
Granice: Yalnız otaq bitkiləri sayılır; balkonda, bağda və ya açıq havada becərilən bitkilər, kəsilmiş çiçəklər və meyvə ağacları sayılmır.
Sumnjivo: preklapanje 0.36
Odgovori: Fikus; Monstera; Pothos; Sansevyera 🚀; Aloe; Kaktus; Orkide; Filodendron; Dratsena; Kalanxoe; Begoniya; Spatifilum; Afrika bənövşəsi 🚀; Pul ağacı

### D2203_01 – Adını çək istilik, təzyiq, çəki, uzunluq və ya vaxtı ölçmək üçün istifadə olunan cihazı.
Granice: Yalnız ölçmə cihazı və ya aləti sayılır (evdə, məktəbdə, sənayedə və ya gündəlik həyatda). Ölçü vahidləri (metr, kiloqram, dərəcə) və ölçü sistemləri sayılmır.
Odgovori: termometr; tərəzi; saat; ölçü lenti; barometr; sekundomer; spidometr; kompas; sayğac; tonometr 🚀; manometr; ampermetr; voltmetr; multimetr; pirometr; hidrometr 🚀; odometr; anemometr; hiqrometr; seysmoqraf; dozimetr; mikrometr; ştangensirkul; pedometr; dinamometr

### D2301_01 – Adını çək Qafqaz ölkələrində (Azərbaycan, Gürcüstan, Ermənistan) tarixən və ya indi işlənən kral, knyaz, bəy, xan və ya digər zadəgan titulunu.
Granice: Sayılır: hər dildə kral, zadəgan və knyaz rütbələri, həm tarixi, həm müasir. Sayılmır: dövlət vəzifələri (prezident, baş nazir), familiyalar və nəsil adları.
Odgovori: Knyaz; Kral; Şah; Xan; Bəy; Sultan; Çar; Hersoq; Qraf; Mirzə; Ağa; Mepe; Tsarevich; Begum; Tavadi; Batoni; Aznauri; Mtavari; Eristavi 🚀; Melik 🚀; Naxarar; Ishkhan

### D2305_01 – Adlandırın qədim mifologiyaların tanrılarını və tanrıçalarını.
Granice: Sayılır: istənilən qədim mədəniyyətin (yunan, roma, skandinav, misir, mesopotamiya, türk, fars, erməni, gürcü) tanrı və ya tanrıça adı. Sayılmır: qəhrəmanlar, insanlar, yarımtanrılar və müasir dinlərin tanrıları.
Odgovori: Zevs; Hera; Poseydon; Hadez; Afina; Apollon; Artemida; Ares; Afrodita; Hermes; Hefest; Demetra; Dionis; Hestia; Eros; Pan; Qaya; Kronos; Reya; Uran; Yupiter; Yuno; Neptun; Pluton; Minerva; Mars; Venera; Merkuri; Vulkan; Vesta; Diana; Serera; Bakxus; Kupidon; Yanus; Saturn; Fortuna; Odin; Tor; Loki; Freyja; Frigg; Balder; Tyr; Heymdal; Freyr; Njord; İdun 🚀; Bragi; Hel; Ra; Osiris; İsida; Set; Horus; Anubis; Ptah; Amon; Hatxor; Bastet 🚀; Thot; Nut; Geb; Şu; Tefnut; Maat; Sobek; Aton; Anu; Enlil; Enki; İştar; Marduk; Tiamat; Şamaş; Sin; Əhura Məzda; Mitra; Anahita; Aramazd; Anahit; Vahagn; Nane; Astğik; Tir; Mihr; Armazi; Dali; Zaden; Barbale; Tenqri; Umay; Ülgen

### D2306_01 – Adını çək 1960-cı ildən bəri Qafqazda uşaqlar arasında populyar olmuş oyuncağı, oyunu və ya dəbi.
Granice: Oyuncaq, oyun və ya qısa müddətli uşaq dəbi (kukla, kub, kart, cihaz); ümumi uşaq fəaliyyətləri (futbol, gizlənpaç) və yalnız bir ölkəyə məxsus yerli adlar sayılmır.
Odgovori: Rubik kubu; Lego; Barbi kuklası; Matryoşka; Playmobil 🚀; Tetris; Pokemon kartları; Tamaqoçi; Yo-yo; Transformerlər; Furby 🚀

### D2402_01 – Adını çəkin: Qafqazda gündəlik ünsiyyətdə istifadə olunan, aydın mənası olan əl və ya bədən jestlərini.
Granice: Sayılır: əl və ya bədən hərəkəti ilə verilən, regionda gündəlik istifadə olunan aydın mənalı jest. Sayılmır: sözlər, səslər, təkbaşına mimika (gülümsəmək, qaşqabaq), kar-lal işarə dili.
Sumnjivo: malo odgovora (8)
Odgovori: Sağ əlin ürək üzərinə qoyulması; Baş barmağın yuxarı qaldırılması; Başın yuxarı qaldırılıb dilin şaqqıldadılması 🚀; Başın aşağı-yuxarı tərpədilməsi; Başın bir yandan o biri yana çevrilməsi; Barmaq ucları birləşdirilib yuxarı qaldırılması 🚀; Əlin ayası ilə üfüqi kəsmək hərəkəti; Barmağın gicgahın yanında fırlanması

### D2404_01 – Adını çək klaviaturada olan xüsusi düymə və ya simvolu (hərf və rəqəm sayılmır).
Granice: Sayılır: klaviaturada görünən funksiya düymələri, idarəetmə düymələri və işarələr; hərflər, rəqəmlər və digər dillərdən olan işarələr sayılmır.
Odgovori: Enter; Shift; Tab; Caps Lock; Ctrl; Alt; Esc 🚀; Backspace; Delete; Boşluq; Home; End; Insert; Print Screen; Scroll Lock 🚀; #; _; +
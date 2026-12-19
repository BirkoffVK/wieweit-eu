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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0803_01 – Adını çək Qafqazda bağda, bostanda və ya bağçada yaşayan və ya tez-tez rast gəlinən həşərat və ya kiçik heyvanı.
Granice: Sayılır həşəratlar, ilbizlər, qurdlar, qurbağalar, kərtənkələlər, siçanlar və kirpi kimi kiçik canlılar; quşlar və iri heyvanlar sayılmır.
Odgovori: arı; kəpənək; qarışqa; milçək; ağcaqanad; hörümçək; ilbiz; torpaq qurdu; qurbağa; kərtənkələ; siçan; kirpi; çəyirtkə; cırcırama; xanımböcəyi; kələm kəpənəyi 🚀; may böcəyi; əqrəb 🚀

### D0804_01 – Adını çək yataq otağında adətən olan mebel və ya yataq ləvazimatını.
Granice: Yalnız yataq otağında adətən olan əşyalar sayılır (çarpayı, döşək, yorğan, balış, çarşaf, şkaf, komod və s.). Mətbəx, yemək otağı, həyət və hamam əşyaları, habelə mağaza adları sayılmır.
Odgovori: Çarpayı; Döşək; Balış; Yorğan; Ədyal; Çarşaf; Yastıqüzü; Döşək örtüyü; Yataq örtüyü; Pled; Şkaf; Komod; Tumba; Güzgü; Abajur; Yataq altı çekmece 🚀; Cehiz sandığı 🚀

### D0805_01 – Adını çək Qafqazda insanların evdə müntəzəm təkrarlanan ev işlərindən birini.
Granice: Yalnız evdə gündəlik və ya həftəlik təkrarlanan işlər; təmizlik vasitələri və alətləri, bir dəfəlik təmir və evdən kənar işlər sayılmır.
Odgovori: Qab-qacaq yumaq; Paltar yumaq; Ütü etmək; Süpürmək; Yerləri silmək; Xörək bişirmək; Alış-veriş etmək; Zibil çıxarmaq; Çarpayını yığışdırmaq; Otaqları yığışdırmaq; Süfrəni yığışdırmaq; Hamamı və tualeti yuymaq; Tozu silmək; Paltarları qatlamaq; Yataq örtüyünü dəyişmək; Ev heyvanlarını yemləmək; Ev bitkilərinə su vermək; Təndirdə çörək bişirmək 🚀; Ev quşlarına yem vermək 🚀

### D0806_01 – Adını çək Qafqazda tort bişirmək üçün lazım olan qida tərkib hissələrini.
Granice: Yalnız xəmirə və ya tortun üzərinə qoyulan qida məhsulları sayılır; qablar, formalar, alətlər və hazır tortlar sayılmır.
Sumnjivo: preklapanje 0.39
Odgovori: un; şəkər; yumurta; kərə yağı; duz; süd; qaymaq; qatıq; bal; maya; kakao; şokolad; vanil; limon; kulinar sodası 🚀; kabartma tozu; kişmiş; sirkə 🚀

### D0901_01 – Adını çək Qafqazda səhər yeməyində çox yeyilən və ya içilən çörək olmayan yeməyin və ya içkinin növünü.
Granice: Sayılır: yemək və ya içki, Azərbaycanda, Gürcüstanda və ya Ermənistanda səhər yeməyi üçün adi olan (çörək və xəmir məmulatları istisna); bişmiş ət yeməkləri və şorbalar sayılmır.
Sumnjivo: preklapanje 0.39
Odgovori: Çay; Qəhvə; Süd; Pendir; Sulguni; Yumurta; Zeytun; Bal; Mürəbbə; Kərə yağı; Qatıq; Matsoni; Ayran; Tan 🚀; Sıyıq; Xiyar; Pomidor; Jajik 🚀

### D0903_01 – Adını çək Qafqazın ən azı iki ölkəsində ənənəvi olan, əsas tərkibi ət olan şorba, güveç və ya plov tipli yeməyi.
Granice: Ət əsas tərkibdir və yemək şişdə, barbekyüdə, xəmirdə və ya kartof əsasında hazırlanmır; dolma və xəmir yeməkləri sayılmır.
Odgovori: Xaş; Kharcho; Bozbaş; Abgüşt; Xaşlama; Qovurma; Plov; Kufta; Çaxoxbili 🚀; Harisa 🚀; Piti

### D1001_01 – Adını çək avtomobil radiolarını, dinamiklərini və ya gücləndiricilərini istehsal edən markaları.
Granice: Sayılır: markalar ki, avtomobil radioları, dinamikləri və ya gücləndiriciləri istehsal edir. Sayılmır: avtomobil istehsalçıları və yalnız ev audio texnikası ilə tanınan markalar.
Odgovori: Pioneer; Sony; JVC; Kenwood; Alpine; JBL; Bose; Blaupunkt; Hertz; Focal; Rockford Fosgate; Clarion; Infinity; Harman Kardon; Kicker; Pyle; Eton; Helix; Mac Audio; Panasonic; Philips; Audison 🚀; Phoenix Gold 🚀; Ground Zero; Dynaudio; Eclipse

### D1002_01 – Adını çək Qafqazda satılan tam elektrik avtomobil modelinin adını.
Granice: Yalnız tam elektrik modellər (batareya ilə, benzin və ya dizel mühərriki olmadan) sayılır; hibrid və plug-in hibrid modellər sayılmır. Yeni və ya ikinci əl bazarda Qafqaz ölkələrində (Gürcüstan, Ermənistan, Azərbaycan) rast gəlinən modellər qəbul olunur, hər model yalnız bir dəfə.
Odgovori: Tesla Model 3; Tesla Model Y; Tesla Model S; Tesla Model X; Nissan Leaf; Volkswagen ID.3; Volkswagen ID.4; Hyundai Ioniq 5; Hyundai Kona Electric; Kia EV6; Kia Niro EV; BYD Atto 3; Renault Zoe; Porsche Taycan 🚀; Mini Cooper SE 🚀; Audi e-tron; Mercedes-Benz EQC; Polestar 2

### D1006_01 – Adını çək Cənubi Qafqazda satılan qulaqlıq və ya dinamik markalarını.
Granice: Yalnız marka (şirkət) adı. Model adları, mağaza adları və ölkə adları sayılmır. Qulaqlıq, qulaqcıq və ya dinamik (səs çıxarıcı) istehsal edən markalar.
Sumnjivo: preklapanje 0.33
Odgovori: Sony; JBL; Bose; Samsung; Apple; Xiaomi; Philips; Huawei; Beats; Marshall; Logitech; Panasonic; Yamaha; LG; Lenovo; Sennheiser; Harman Kardon; Anker; Creative; Pioneer; Jabra; Bang & Olufsen 🚀; Oppo; Vivo; OnePlus; Honor; Redmi; Razer; Audio-Technica; Skullcandy 🚀; Edifier; Soundcore; Denon; Technics; Realme; Hama; Defender

### D1101_01 – Adını çək: bədənin özü üçün vacib olan vitamin və ya mineral.
Granice: Yalnız vitaminlər və minerallar (adları və ya simvolları ilə, məsələn A və ya Ca); dərmanlar, qidalar və yeməklər sayılmır.
Sumnjivo: preklapanje 0.45
Odgovori: Vitamin A; Vitamin C; Vitamin D; Vitamin E; Vitamin K 🚀; Vitamin B1; Vitamin B2; Vitamin B3; Vitamin B6; Vitamin B9; Vitamin B12; Kalsium; Dəmir; Maqnezium; Sink; Kalium; Natrium; Fosfor; Yod 🚀; Selen; Mis; Manqan

### D1202_01 – Adını çək çimərlik və hovuz əşyalarını (çimmək üçün geyilən və ya çimərliyə, hovuza aparılan əşyaları)
Granice: Sayılır: çimmə geyimləri və çimərlikdə ya hovuz kənarında istifadə olunan əşyalar; sayılmır: idman geyimləri və üst geyim növləri
Odgovori: Bikini; Çimmə kostyumu; Çimmə şortu; Günəş eynəyi; Günəşdən qoruyucu krem; Çimərlik dəsmalı; Çətir; Çimərlik terlikləri; Çimərlik çantası; Üzgüçülük eynəyi; Üzgüçülük papağı; Şişirilə bilən çəmbər; Şişirilən flamingo 🚀; Hamaq 🚀; Qum vedrəsi və bel; Çimərlik topu; Çimərlik xalatı; Pareo; Şnorkel; Şezlonq; Su butulkası

### D1302_01 – Adını çək Qafqaz xalqlarının nağıllarında rast gəlinən sehrli əşyanı və ya nağıl məkanını.
Granice: Sayılır: nağıllarda tez-tez rast gəlinən sehrli əşyalar və məkanlar (qala, qüllə, meşə və s.). Sayılmır: nağıl personajları, heyvan növləri, adi gündəlik əşyalar, real şəhərlər və ölkələr.
Odgovori: Sehrli alma; Sehrli qılınc; Dirilik suyu 🚀; Dev qalası; Qırxıncı otaq 🚀; Sehrli güzgü; Qüllə; Sehrli at; Sehrli meşə; Uçan xalça

### D1305_01 – Adını çək Qafqaz ölkələrində (Gürcüstan, Ermənistan, Azərbaycan) tanınan və hansısa filmin musiqisi kimi məşhurlaşmış mahnını.
Granice: Mahnı filmdə səslənməli və ya filmin musiqisi üçün yazılmalıdır; yalnız filmin adı qəbul edilmir, mahnının adı tələb olunur.
Sumnjivo: malo odgovora (9)
Odgovori: My Heart Will Go On; Hakuna Matata; Let It Go; Under the Sea; Stayin' Alive; Take My Breath Away; Eye of the Tiger 🚀; Skyfall; Pesenka krokodila Gena 🚀

### D1405_01 – Adını çək bu regionun (Azərbaycan, Ermənistan, Gürcüstan) bəstəkarlarının yazdığı məşhur opera əsərinin adını. Yalnız operanın adı sayılır, bəstəkarın adı və ya başqa janr (balet, operetta) sayılmır.
Granice: 
Sumnjivo: malo odgovora (8)
Odgovori: Leyli və Məcnun; Koroğlu; Anuş; Almast; Abesalom və Eteri; Keto və Kote; Daisi 🚀; Şeyx Sənan 🚀

### D1506_01 – Adını çək uşaq televiziyasında göstərilən cizgi filminin (multfilmin) və ya cizgi serialın personajını.
Granice: Sayılır: personajlar cizgi filmlərdən və cizgi serialdan. Kitab və komiks personajları, eləcə də yalnız bir ölkədə tanınan personajlar sayılmır.
Odgovori: Qurd (Ну, погоди!); Dovşan (Ну, погоди!); Tom; Cerri; Pikaçu; Sünger Bob; Maşa; Goku; Skubi-Du; Mişka (Maşa və ayı); Leonardo (Ninja tısbağalar); Krosh (Smeshariki); Kot Leopold 🚀; Bolek 🚀

### D1604_01 – Adını çək proqramlaşdırma dilini.
Granice: Sayılır: adı olan proqramlaşdırma dilləri. Sayılmır: HTML, CSS kimi işarələmə dilləri, SQL kimi sorğu dilləri və konkret proqram vasitələri.
Odgovori: Python; Java; JavaScript; C; C++; C#; PHP; Basic; Pascal; Delphi; Ruby; Go; Kotlin; Swift; TypeScript; Rust; Perl; R; Lua; Scala; Haskell; Lisp; Dart; Scratch; Fortran; Erlang; Julia; Brainfuck 🚀; Whitespace 🚀

### D1701_01 – Adını çək Milad və ya Yeni il ağacına asılan və ya ətrafına qoyulan bəzək əşyasını.
Granice: Sayılır: ağaca asılan və ya onun ətrafına qoyulan bəzəklər. Sayılmır: ağacın özü, fiqurlar və simvollar (məsələn, Ata Milad, mələk, ulduz), yeməklər və içkilər.
Odgovori: Şar; Çələng işıqlar; Mişur; Hədiyyə qutuları; Gərləndə; Şüşə bəzək; Qar dənəsi; Zəng; Lent; Şam qozası; Muncuq zənciri; Ağacın altlığı; Buz sallaqları; Qızıl qoz 🚀; Kağız zəncir 🚀

### D1702_01 – Adını çək Qafqazda hər il təkrarlanan, adı olan musiqi, xalq və ya küçə mədəniyyəti festivallarını.
Granice: Yalnız adı olan, hər il keçirilən festivallar sayılır (musiqi, xalq və ya küçə mədəniyyəti); bir dəfəlik konsertlər, dini və dövlət bayramları, eləcə də yalnız vitrin və ya ticarət yarmarkaları sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Qəbələ Beynəlxalq Musiqi Festivalı; Bakı Caz Festivalı; Bakı Musiqi Festivalı; Tbilisi Caz Festivalı; Yerevan Caz Festivalı 🚀; Tbilisi Open Air; Tbilisoba 🚀

### D1703_01 – Adını çəkin: yazda bağda, bostanda və ya tarlada adətən görülən işlər.
Granice: Yalnız yazda (təxminən martdan mayadək) bağ, bostan və ya tarlada görülən əməliyyatlar sayılır. Məhsulun adı, alət və ya ev işləri sayılmır, yalnız görülən işin adı qəbul olunur.
Odgovori: Torpağı şumlamaq; Toxum səpmək; Kartof əkmək; Pomidor şitili əkmək; Alaq otlarını təmizləmək; Ağacları budamaq; Üzüm budamaq; Bitkiləri suvarmaq; Gübrələmək; Torpağı belləmək; Bostan əkmək; Qarpız əkmək; Qarğıdalı əkmək; Kələm əkmək; Ağacların gövdəsini əhənglə ağartmaq 🚀; Pambıq əkmək; Lobya əkmək; Yazlıq taxıl əkmək; Bağa dərman vurmaq (zərərvericilərə qarşı pürkləmək); Şitilxanaya plyonka örtmək; Bağdakı quru budaqları yığmaq; Tütün əkmək 🚀

### D1704_01 – Adını çək ictimai tətil gününü keçirmək üçün ən çox edilən istirahət fəaliyyətlərini.
Granice: Yalnız boş gündə adi istirahət və əyləncə fəaliyyətləri (evdə, təbiətdə, şəhərdə, ailə ilə); iş, təhsil və rəsmi mərasimlər sayılmır.
Odgovori: Qohumlara və ya dostlara getmək; Piknik; Mangal və ya kabab hazırlamaq; Dənizə və ya çimərliyə getmək; Parkda və ya bağda gəzmək; Evdə film və ya serial izləmək; Dağa və ya təbiətə gəzintiyə çıxmaq; Restorana və ya kafeyə getmək; Kino və ya teatra getmək; Muzey və ya tarixi abidələri gəzmək; Çayxanada oturmaq; Futbol və ya başqa idman oyununa baxmaq; Stolüstü oyun və ya kart oynamaq; Gün boyu yatmaq 🚀; Alış-veriş mərkəzinə getmək; Konsert və ya festivalda iştirak etmək; Kitab oxumaq; Musiqi dinləmək; Velosiped sürmək; Şəhərdə fotoqrafiya gəzintisi; Bağda və ya həyətdə işləmək; Tbilisi kükürdlü hamamında istirahət 🚀
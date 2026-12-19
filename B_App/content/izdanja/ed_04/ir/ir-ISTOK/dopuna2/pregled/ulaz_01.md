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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna2\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena za ISTOK:** Haiku na azerbajdžanskom piše prekratke popise. Kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje ili loše pitanje.

## Pitanja

### D20102_01 – Adını çək bu regionda keçmişdə paytaxt olmuş şəhəri.
Granice: Yalnız keçmiş paytaxtlar sayılır: keçmiş ölkənin, krallığın, knyazlığın və ya xanlığın mərkəzi. Hazırkı paytaxtlar (Bakı, Yerevan, Tbilisi) sayılmır.
Sumnjivo: preklapanje 0.46
Odgovori: Kutaisi; Mtskheta 🚀; Gəncə; Şuşa; Naxçıvan; Ani; Şamaxı; Quba; Şəki; Artaşat; Dvin 🚀; Lənkəran; Vağarşapat

### D20102_04 – Adını çək Avropa və ya Asiya ölkəsinin əhalisinə görə ikinci ən böyük şəhərini.
Granice: Şəhər həmin ölkədə bələdiyyə sərhədləri daxilində əhalisinə görə ikinci yerdədir (birinci yerdəki şəhər ölkənin ən böyük şəhəridir). Ölkə Avropada və ya Asiyada olmalıdır; Azərbaycan, Ermənistan və Gürcüstan da daxil olmaqla.
Odgovori: Sankt-Peterburq; Barselona; Ankara; Hamburq; Birmingem; Milan; Marsel; Krakov; Xarkov; Solonik; Göteborq; Lahor; Məşhəd; Porto; Qrats; Brno; Aarhus; Bergen; Yokohama 🚀; Kork; Gümrü; Jeneva; Novi Sad; Plovdiv; Espoo 🚀; Debrecen; Homel

### D20104_01 – Adını çək Qafqazda (Ermənistan, Azərbaycan və ya Gürcüstanda) sönmüş və ya aktiv vulkanı və ya vulkanik ərazini.
Granice: Sayılır: vulkanlar, vulkanik yaylalar və palçıq vulkanları (Ermənistan, Azərbaycan və ya Gürcüstanda). Sayılmır: vulkanik olmayan dağlar və ölkə adları.
Sumnjivo: malo odgovora (6)
Odgovori: Qobustan palçıq vulkanları 🚀; Kazbek; Aragats; Cavaxeti vulkanik yaylası 🚀; Lökbatan palçıq vulkanı; Abşeron palçıq vulkanları

### D20104_02 – Adını çək Asiyada tarixi və ya ənənəvi bölgəni.
Granice: Sayılır: Asiyada tarixi və ya ənənəvi regionlar. Sayılmır: ölkələr, şəhərlər və Qafqazın öz bölgələri.
Sumnjivo: malo odgovora (8)
Odgovori: Anadolu; Sibir; Mesopotamiya; Kürdüstan; Tibet; Şumer; Turan 🚀; Kiliksiya 🚀

### D20201_01 – Adını çək İpək Yolunun tarixi marşrutlarından keçən ölkələrdən birini, yəni Çin ilə Avropa arasında karvan yollarının üzərində olan ölkəni.
Granice: Sayılır: hər ölkə, tarixi İpək Yolu marşrutlarının (quru yolları, o cümlədən Qafqaz və Mərkəzi Asiya marşrutları) keçdiyi yer. Qafqazın üç ölkəsi də (Azərbaycan, Ermənistan, Gürcüstan) sayılır. Sayılmır: dəniz ticarət yolları üzərində olan, lakin quru İpək Yolu keçməyən ölkələr və şəhərlər.
Odgovori: Çin; Türkiyə; Özbəkistan; İran; Azərbaycan; Gürcüstan; Ermənistan; Qazaxıstan; Türkmənistan; Əfqanıstan; Suriyə; İtaliya; Monqolustan 🚀; Qırğızıstan; Tacikistan; İraq; Hindistan; Pakistan 🚀

### D20203_02 – Adını çək dənizin, körfəzin və ya okeanın sahilində yerləşən Avropa ölkəsinin paytaxtını.
Granice: Avropa ölkəsinin rəsmi paytaxtı, şəhər birbaşa dəniz, körfəz və ya okean sahilində olmalıdır. Çay, göl sahilindəki və ya sahildən uzaqda olan paytaxtlar, habelə Avropadan kənar şəhərlər sayılmır.
Sumnjivo: preklapanje 0.36
Odgovori: Lissabon; Dublin; Oslo; Stokholm; Helsinki; Kopenhagen; Tallin; Riqa; Reykyavik; Monako 🚀; Valleta 🚀

### D20205_01 – Adını deyin: Alp dağlarının tanınmış zirvələrindən biri.
Granice: Sayılır: Alp dağlarındakı adı olan tək zirvə, hansı ölkədə yerləşməsindən asılı olmayaraq. Sayılmır: dağ silsilələri, aşırımlar, şəhərlər.
Odgovori: Mont Blanc; Matterhorn; Eiger; Jungfrau; Monte Rosa; Zugspitze; Grossglockner 🚀; Triglav 🚀; Gran Paradiso; Ortler; Piz Bernina; Weisshorn; Finsteraarhorn; Dom; Dent Blanche

### D20205_02 – Adını deyin: Asiyada axan iri çaylardan biri.
Granice: Sayılır: Asiyadan axan və ya Avropa ilə ortaq olan adı olan böyük çay, xüsusilə uzun çaylar. Sayılmır: kiçik çaylar, çayların qolları, göllər.
Odgovori: Yantszı; Sarı çay; Mekonq; Qanq; İnd; Fərat; Dəclə; Yenisey; Ob; Lena; Amur; Brahmaputra; Ural 🚀; İrtış; İrravadi; Amudərya; Sırdərya; Salvin 🚀; Kolıma

### D20206_01 – Adını çək Yaxın Şərqin ölkəsini.
Granice: Sayılır hər ölkə, ümumi qəbul olunmuş Yaxın Şərq siyahısında olan (Türkiyə, İran, ərəb ölkələri, İsrail və s.); Qafqaz ölkələri, Mərkəzi Asiya və Avropa sayılmır.
Odgovori: Türkiyə; İran; İraq; Misir; İsrail; Səudiyyə Ərəbistanı; Suriya; İordaniya; Livan; Birləşmiş Ərəb Əmirlikləri; Yəmən 🚀; Küveyt; Qətər; Oman; Fələstin; Bəhreyn 🚀

### D20402_01 – Adını çək: Qafqazda hündürlüyü 3000 metrdən çox olan zirvələr
Granice: Yalnız adı olan ayrı-ayrı zirvələr, hündürlüyü 3000 m-dən yüksək. Silsilə, dağ masivi və ya dağ kəməri adları sayılmır. Hansı ölkədə yerləşməsi fərq etmir.
Sumnjivo: preklapanje 0.46
Odgovori: Elbrus; Kazbek; Bazardüzü; Şahdağ; Uşba 🚀; Aragats; Dıxtau; Koştantau; Şxara; Tetnuld 🚀; Gestola; Janqa; Dombay-Ülgen

### D20404_01 – Adını çək Qafqazda qorunan təbiət ərazisini (qoruq və ya milli park).
Granice: Adı ilə verilən qorunan təbiət ərazisi (qoruq, milli park, təbiət qoruğu) Ermənistanda, Azərbaycanda və ya Gürcüstanda; ümumi yer adı, dağ silsiləsi və ya tək ağac növü sayılmır.
Odgovori: Borjomi-Xaragauli Milli Parkı; Sevan Milli Parkı; Qazbegi Milli Parkı; Şahdağ Milli Parkı; Göygöl Milli Parkı; Hirkan Milli Parkı; Abşeron Milli Parkı; Zaqatala Dövlət Qoruğu; Tuşeti Milli Parkı; Dilican Milli Parkı; Kolxeti Milli Parkı; Mtirala Milli Parkı; Algeti Milli Parkı; Laqodexi Qoruğu; Satapliya Qoruğu; Xosrov Meşə Qoruğu; Ordubad Milli Parkı; Samur-Yalama Milli Parkı; Vaşlovani Milli Parkı 🚀; Gizilağac Dövlət Təbiət Qoruğu 🚀; Şirvan Milli Parkı; Şikahoğ Dövlət Qoruğu; Arevik Milli Parkı; Turyançay Təbiət Qoruğu; Altıağac Milli Parkı

### D20504_01 – Adını çək Qafqazda ən məşhur məscid, kilsə, sobor və ya sinaqoqu.
Granice: Ibadət binası olmalıdır, adı məlum və turistlərin ziyarət etdiyi olmalıdır; Gürcüstan, Ermənistan və ya Azərbaycanın istənilən şəhərindən ola bilər. Qədim xristian kilsə və monastırları, qala, qəsr və ümumi abidələr sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Təzəpir məscidi; Bibiheybət məscidi; Gövhərağa məscidi; Cümə məscidi (Tbilisi); Yerevan Göy məscidi 🚀; Sameba (Müqəddəs Üçlük Katedrali, Tbilisi); Surb Qriqor Lusavoriç katedrali (Yerevan); Aleksandr Nevski kilsəsi (Batumi) 🚀; Tbilisi Böyük sinaqoqu

### D20504_02 – Adını çək Qafqazda YUNESKO-nun Ümumdünya İrs Siyahısına daxil edilmiş yeri.
Granice: Yalnız Gürcüstan, Ermənistan və Azərbaycandakı yerlər sayılır; siyahıda olmayan və ya yalnız müvəqqəti siyahıya salınmış yerlər sayılmır. Hər yer üçün bir ad yazılır.
Odgovori: Qobustan qayaüstü təsvirləri; Bakının Divarla əhatələnmiş şəhəri (İçərişəhər); Yuxarı Svaneti 🚀; Mtsxeta tarixi abidələri; Gelati monastırı; Bagrati katedrali; Hağpat monastırı; Sanahin monastırı 🚀; Geğard monastırı; Ečmiadzin katedrali; Zvartnots kilsəsi

### D20804_01 – Adını çək evlərdə istifadə olunan lampa və ya işıq qurğusunun növünü.
Granice: Yalnız lampalar və işıq qurğuları (çilçıraq, abajur, divar və tavan işıqları və s.); ampullar, açarlar və kabellər sayılmır.
Odgovori: Çilçıraq; Abajur; Torşer; Plafon; Divar lampası; Spot 🚀; Asma lampa; Gecə lampası; LED lent; Neon işıq; Qəndil 🚀

### D20806_01 – Adını çək Qafqazda mağazalarda satılan makaron növlərinin adını, yəni makaronun formasını.
Granice: Yalnız makaron formasının (şəklinin) adı sayılır; sous, yemək adları və ümumi "makaron" sözü sayılmır.
Odgovori: Spagetti; Penne; Fusilli; Farfalle; Vermişel; Makaroni; Lazanya; Tagliatelle; Fettuccine; Linguine; Rigatoni; Rotini; Conchiglie 🚀; Orzo 🚀; Ravioli; Tortellini; Kapellini; Ziti

### D20901_01 – Adını çək Qafqazda sendviçin içinə və ya üstünə qoyulan ərzaq növünü.
Granice: Yalnız sendviçin içinə və ya üstünə qoyulan ərzaq (pendir, kolbasa, tərəvəz, sous, yağ və s.). Çörəyin özü, içkilər və hazır yeməklər sayılmır.
Sumnjivo: preklapanje 0.42
Odgovori: Pendir; Pomidor; Kolbasa; Xiyar; Soğan; Kərə yağı; Mayonez; Ketçup; Yumurta; Xardal; Cəfəri; Reyhan; Pastırma; Zeytun; Qaymaq; Acı bibər; Turşu kələm 🚀; Tkemali 🚀; Bal

### D20904_01 – Adını çək Qafqazda satılan tropik və ya isti iqlimli meyvəni.
Granice: Meyvə tropik və ya isti iqlimdə bitir və adətən idxal olunur; alma, nar, üzüm, armud, qarpız kimi yerli meyvələr sayılmır.
Odgovori: Banan; Ananas; Mango; Kivi; Papaya; Avokado; Kokos; Marakuya; Quava; Liçi; Pitaya; Tamarind 🚀; Karambol 🚀

### D20905_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda barlarda sifariş edilə bilən, stəkanda bir neçə tərkibin qarışdırılması ilə hazırlanan spirtli kokteyl və ya qarışıq içkini.
Granice: Yalnız tərkibində spirt olan və stəkanda qarışdırılan içkilər sayılır; təkcə spirtli içkilər (viski, konyak, araq, votka), pivə, şərab, qeyri-spirtli kokteyllər və kofe əsaslı içkilər sayılmır.
Odgovori: Mojito; Margarita; Gin tonic; Martini; Cosmopolitan; Pina colada; Bloody Mary; Aperol spritz; Sangria; Negroni; Daiquiri; Moscow Mule; Long Island; Cuba libre; Caipirinha; Whisky sour; Tequila sunrise; Old fashioned; Mimosa; Sex on the beach 🚀; Bellini 🚀

### D20906_01 – Adını çək regionun bir neçə ölkəsində satılan duzlu qəlyanaltını – çips, qoz-fındıq, toxum və ya oxşar məhsulu.
Granice: Duzlu və ya ədviyyatlı qəlyanaltılar sayılır (kartof və qarğıdalı çipsləri, qovrulmuş və duzlanmış qoz-fındıq, toxumlar, popkorn). Şirniyyat, peçenye, kraker, şokolad və ya yemək sayılmır.
Odgovori: Kartof çipsi; Günəbaxan toxumu; Fıstıq; Fındıq; Badam; Qoz; Popkorn; Lay's; Pistaçio; Doritos; Cheetos; Pringles; Qarğıdalı çipsi; Qovrulmuş noxud 🚀; Chipsy 🚀; Chio

### D21002_01 – Adını çək Qafqazda tanınan idman avtomobilinin modelinin adını.
Granice: Sayılır: yol üçün istehsal olunmuş idman avtomobilinin konkret model adı (məsələn, "911"). Sayılmır: yarış və ralli maşınları, tək marka adı (məsələn, yalnız "Porsche").
Odgovori: Porsche 911; Ford Mustang; Chevrolet Corvette; Mazda MX-5; Nissan GT-R; Toyota Supra; BMW M3; Lamborghini Aventador; Chevrolet Camaro; Lamborghini Huracán; Ferrari F40; Audi R8; Dodge Challenger; Mercedes-AMG GT; Lotus Elise; Honda S2000 🚀; Dodge Viper 🚀; Alfa Romeo 4C; Subaru BRZ; Nissan 370Z; McLaren 720S; Ferrari 488
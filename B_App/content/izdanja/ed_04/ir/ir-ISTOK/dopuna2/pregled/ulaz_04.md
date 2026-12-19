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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna2\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena za ISTOK:** Haiku na azerbajdžanskom piše prekratke popise. Kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje ili loše pitanje.

## Pitanja

### D20406_02 – Adını çək termal bulaqları, hamamları və ya sağaltma üçün istifadə olunan məşhur kurortu.
Granice: Hamamları, sanatoriyaları və ya isti/kükürdlü bulaqları ilə tanınmış şəhər və ya yer; təkcə adi bulaq və ya mineral su markası sayılmır.
Sumnjivo: kratak popis (7), preklapanje 0.71 sa 01.05.71 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Tbilisi; Borjomi; Tskaltubo 🚀; Cermuk; Arzni; İstisu; Naftalan 🚀

### D20406_03 – Adını çək məşhur mineral su bulağını və ya o bulağın adı ilə satılan mineral suyu.
Granice: Mineral su bulaqları və ya onların adı ilə satılan mineral su markaları; ümumi "mineral su" sözü sayılmır.
Sumnjivo: kratak popis (7), preklapanje 0.71 sa 01.05.71 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Borjomi; Cermuk; Arzni; Bjni; Nabeğlavi 🚀; Sairme 🚀; İstisu

### D20903_01 – Adını çək Qafqazda küçə tezgahlarında və ya sürətli yemək məntəqələrində hazırlanıb satılan yeməyi.
Granice: Yalnız tezgahda, kioskda və ya sürətli yemək məntəqəsində hazır satılan və tez yeyilən yeməklər sayılır; masa arxasında restoranda verilən tam yeməklər və içkilər sayılmır.
Sumnjivo: kratak popis (4), preklapanje 0.75 sa D1803_01 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Şaurma; Falafel; Qarğıdalı 🚀; Hot-dog 🚀

### D22005_01 – Adını çək Qafqazda yaşayan həşərat olmayan kiçik buğumayaqlı heyvanı (hörümçək, gənə və s.).
Granice: Hörümçək, gənə, əqrəb, yüzayaqlı və buna oxşar kiçik yerdə sürünən heyvanlar sayılır; həşəratlar (böcək, kəpənək, milçək, qarışqa və s.) sayılmır.
Sumnjivo: kratak popis (6), preklapanje 0.50 sa D0803_01 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Qarakurt 🚀; Tarantul 🚀; Hörümçək; Əqrəb; Gənə; Yüzayaqlı

### D22101_02 – Adını çək Qafqazın dağ meşələrində təbii bitən ağac növünü.
Granice: Ağac növü, Qafqaz dağlarının (Azərbaycan, Gürcüstan, Ermənistan) dağ meşələrində təbii şəkildə bitir. Şəhər parklarında əkilən ağaclar və yalnız düzənliklərdə bitənlər sayılmır.
Sumnjivo: kratak popis (9), preklapanje 0.67 sa 04.04.221 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Palıd; Şam; Ağcaqayın; Ardıc; Fıstıq; Qızılağac; Qafqaz şamı 🚀; Qafqaz ağcaqayını; Şərq çinarı 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna2\pregled\izlaz_03.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena za ISTOK:** Haiku na azerbajdžanskom piše prekratke popise. Kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje ili loše pitanje.

## Pitanja

### D22105_04 – Adını çək Qafqazda ənənəvi olaraq xəstəliklərin müalicəsində istifadə olunan dərman bitkisini.
Granice: Sayılır: ənənəvi və ya bitki mənşəli dərman kimi tanınan bitkilər. Hazır dərman tabletləri və zəhərli bitkilər sayılmır.
Sumnjivo: malo odgovora (5)
Odgovori: alo; zəncəfil; ardıc 🚀; jenşen; rəvənd 🚀

### D22106_01 – Adını çək Qafqazda yabanı kol və ağaclarda bitən meyvə növünü.
Granice: Yalnız yabanı bitən kol və ağacların meyvələri (itburnu, əzgil və s.). Bağda becərilən meyvələr (alma, armud, üzüm, gilas) və qoz-fındıq sayılmır.
Odgovori: itburnu; əzgil; dəniz itburnu; yabanı gavalı; böyürtkən; moruq; zirinc 🚀; üvəz; ardıc 🚀; yabanı armud; yabanı alma; zoğal; alça; tut

### D22203_01 – Adını çək məktəb fizikasında öyrənilən adlı qanunu, prinsipi və ya hadisəni.
Granice: Yalnız fizikada adı bir alimin və ya hadisənin adı ilə verilən qanun, prinsip və ya effekt sayılır; vahidlər, cihazlar və adsız anlayışlar (məsələn, sürtünmə, rezonans) sayılmır.
Odgovori: Om qanunu; Nyuton qanunları; Arximed qanunu; Kulon qanunu; Doppler effekti; Paskal prinsipi; Boyl-Mariott qanunu; Bernulli prinsipi 🚀; Huk qanunu; Faradey qanunu; Kirxhof qanunları; Fotoelektrik effekt; Kepler qanunları; Lenz qanunu; Snell qanunu; Ørsted effekti 🚀; Gey-Lüssak qanunu; Coul-Lenz qanunu

### D22402_01 – Adını çəkin: Qafqazın şəhərlərinə və ya regionlarına verilən məşhur qeyri-rəsmi ləqəb.
Granice: Yalnız geniş tanınan, adətən işlədilən ləqəblər; rəsmi adlar, tarixi adlar və şəxsi uydurmalar sayılmır.
Sumnjivo: malo odgovora (6)
Odgovori: Şərqin Parisi (Bakı); Küləklər şəhəri (Bakı) 🚀; Çəhrayı şəhər (Yerevan); Qara şəhər (Gümrü); Qarabağın mirvarisi (Şuşa); Ermənistanın İsveçrəsi (Dilican) 🚀

### D22405_01 – Adını çək Asiya, Afrika və ya Amerikada yaranmış və Qafqazda tanınan dünya dilini.
Granice: Yalnız Asiya, Afrika və ya Amerikada yaranmış dillər sayılır. Avropa mənşəli dillər (ingilis, fransız, ispan, portuqal, rus və s.) və dialektlər sayılmır.
Odgovori: Ərəb dili; Fars dili; Çin dili; Hind dili; İvrit dili; Yapon dili; Koreya dili; Urdu dili; Vyetnam dili; Malay dili 🚀; Suahili dili 🚀; Bəngal dili

### D20401_01 – Adını çək Qafqazda duzlu və ya mineral suyu olan gölü.
Granice: Adlı göllər, hansı ölkədə olduğu fərqi yoxdur; dənizlər, lagunalar sayılmır, çaylar və bulaq suyu sayılmır, yalnız göl olmalıdır.
Sumnjivo: kratak popis od Haikua (3) – dugi rep ga dopunjuje
Odgovori: Masazır gölü 🚀; Böyük Şor; Paliastomi 🚀

### D20401_02 – Adını çək Qafqazda yüksək dağlarda yerləşən və piyada yolla çatılan gölü.
Granice: Yüksək dağ gölləri, ora əsasən piyada yürüşlə və ya cığırla çatılır; avtomobil yolu ilə asan çatılan, şəhərin yanındakı göllər sayılmır.
Sumnjivo: kratak popis od Haikua (3) – dugi rep ga dopunjuje
Odgovori: Koruldi 🚀; Kari gölü; Gilli gölü 🚀

### D21006_01 – Adını çək Cənubi Qafqazda (Azərbaycan, Ermənistan, Gürcüstan) məişət elektronikası və ev texnikası satan tanınmış mağaza və ya mağaza şəbəkəsinin adını.
Granice: Yalnız konkret mağaza və ya mağaza şəbəkəsinin adı. Ümumi sözlər ("elektronika dükanı") və istehsalçı markaları (Samsung, Bosch) sayılmır.
Sumnjivo: kratak popis od Haikua (3) – dugi rep ga dopunjuje
Odgovori: Technodom 🚀; Kontakt Home 🚀; İrşad

### D21401_01 – Adını çəkin Qafqazda və rus dilli məkanda tanınan oğlan və qız pop qruplarını
Granice: Gənc müğənnilərdən ibarət pop qrupları (oğlan və ya qız qrupları) sayılır. Solo müğənnilər, qarışıq qruplar və tanınmayan yerli qruplar sayılmır.
Sumnjivo: kratak popis od Haikua (4) – dugi rep ga dopunjuje
Odgovori: Serebro; VIA Gra; Blestyashchie 🚀; Nu Virgos 🚀

### D21804_01 – Adını çəkin: Armeniya, Azərbaycan və ya Gürcüstan milli komandasında oynamış qapıçılar.
Granice: Sayılır: qapıçı, ən azı bir oyunda Armeniya, Azərbaycan və ya Gürcüstan milli komandasında oynamış futbolçu. Sayılmır: yalnız klub səviyyəsində oynamış qapıçılar və başqa ölkə komandaları.
Sumnjivo: kratak popis od Haikua (3) – dugi rep ga dopunjuje
Odgovori: Roman Berezovski 🚀; Kamran Ağayev; Giorgi Loria 🚀

### D22003_02 – Adını çək kənd həyətlərində və bağlarda insanların yaxınlığında yaşayan vəhşi quşu.
Granice: Əhli quşlar (toyuq, ördək, hinduşka, ev göyərçini) sayılmır. Yalnız təbii yaşayan vəhşi quşlar sayılır.
Sumnjivo: kratak popis od Haikua (4) – dugi rep ga dopunjuje
Odgovori: Leylək; Qaranquş; Bülbül 🚀; Qaratoyuq 🚀

### D22005_03 – Adını çək Qafqazda rast gəlinən böcək növünü.
Granice: Hər hansı böcək növü (Coleoptera) sayılır, o cümlədən bağda və tarlada rast gəlinən böcəklər; qarışqa, arı, çəyirtkə və kəpənək sayılmır.
Sumnjivo: kratak popis od Haikua (4) – dugi rep ga dopunjuje
Odgovori: Peyin böcəyi 🚀; Mayıs böcəyi 🚀; Xallı böcək; Kolorado böcəyi

### D22102_01 – Adını çək taxıl və digər əkin tarlalarında vəhşi bitən çiçəyi.
Granice: Yalnız tarlalarda, əkinlərin arasında vəhşi bitən çiçəklər. Bağ çiçəkləri, çəmənlik çiçəkləri (dağ və ya yayla çəmənlikləri) və əkilmiş çiçəklər sayılmır.
Sumnjivo: kratak popis od Haikua (4) – dugi rep ga dopunjuje
Odgovori: Qırmızı xaşxaş; Papatya; Mavi peyğəmbərçiçəyi 🚀; Göy kəpənəkgülü 🚀

### D20101_01 – Say Qafqazda Qara və ya Xəzər dənizinin birbaşa sahilində yerləşən şəhərləri.
Granice: Şəhər və ya qəsəbə dənizin birbaşa sahilində olmalıdır. Göl sahilindəki, çay boyundakı və dənizdən uzaq yaşayış məntəqələri sayılmır.
Sumnjivo: kratak popis (9), preklapanje 0.67 sa 03.02.220 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Bakı; Batumi; Sumqayıt; Lənkəran; Poti; Kobuleti; Astara 🚀; Siyəzən 🚀; Ələt

### D20103_01 – Deyin Qafqazda adı bir çayın adından gələn şəhər və ya kəndləri.
Granice: Yalnız yaşayış məntəqələri (şəhər, qəsəbə, kənd) sayılır, adı çayın adı ilə eyni və ya ondan törəmə olmalıdır; çayların özü və yalnız dağ, göl və ya başqa coğrafi adlar sayılmır.
Sumnjivo: kratak popis (6), preklapanje 0.67 sa 04.06.220 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Hrazdan; Göyçay; Tərtər; Ağsu 🚀; Qarasu; Ksani 🚀

### D20104_03 – Adını çək Qafqazda (Ermənistan, Azərbaycan və ya Gürcüstanda) dağ silsiləsini.
Granice: Sayılır: uzun dağ silsilələri və dağ sıraları (bir neçə zirvədən ibarət). Sayılmır: tək zirvələr, dağ keçidləri və ölkə adları.
Sumnjivo: kratak popis (8), preklapanje 0.62 sa 04.04.220 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Böyük Qafqaz; Kiçik Qafqaz; Talış dağları; Zəngəzur dağları; Suram silsiləsi; Lixi silsiləsi 🚀; Gəgəm silsiləsi 🚀; Murovdağ

### D20105_01 – Adını çək Qafqazda yayda sərin hava və təbiət üçün gedilən dağ şəhərini və ya kəndini.
Granice: Dağlarda yerləşən, yayda istirahət və dağ gəzintiləri üçün ziyarət olunan şəhər və ya kənd. Qış xizək kurortları və şəfalı su kurortları sayılmır.
Sumnjivo: kratak popis (8), preklapanje 0.50 sa K0202_01 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Dilican; Kazbeqi; Qəbələ; Lahıc 🚀; Xınalıq 🚀; Məstia; Uşquli; Omalo

### D20105_02 – Adını çək Qafqazda zəvvarların ziyarət etdiyi şəhəri, monastırı, kilsəni və ya müqəddəs yeri.
Granice: Dini ziyarət üçün gedilən şəhər, monastır, kilsə və ya müqəddəs yer. Yalnız turistik qalalar və muzeylər sayılmır.
Sumnjivo: kratak popis (8), preklapanje 0.50 sa 05.04.220 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Ejmiadzin; Mtsxeta; Xor Virap; Cvari; Gelati; Atəşgah 🚀; Bodbe 🚀; Tatev

### D20405_01 – Adını çək Qafqaz dağlarında yaşayan yabanı quş növünü.
Granice: Yalnız yabanı quşlar sayılır, ev quşları və dağlarda sadəcə bir dəfə görülən təsadüfi quşlar sayılmır. Quşun adı Qafqazın dağlıq ərazisində yaşaması kifayətdir.
Sumnjivo: kratak popis (4), preklapanje 0.50 sa 04.05.70 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Qartal; Saqqallı qartal 🚀; Kərkəs 🚀; Kəklik

### D20406_01 – Adını çək Kür çayına birbaşa tökülən çayı.
Granice: Yalnız Kür çayının birbaşa qolları (Gürcüstan, Ermənistan və ya Azərbaycan ərazisində); Kürün özü və Xəzər dənizi sayılmır.
Sumnjivo: kratak popis (7), preklapanje 0.71 sa 04.06.220 na kratkom popisu – provjeri je li isto pitanje
Odgovori: Alazani; Aragvi; Akstafa; Gəncəçay; Şəmkirçay 🚀; Debed 🚀; İori
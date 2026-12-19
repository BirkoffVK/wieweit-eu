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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna2\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


**Napomena za ISTOK:** Haiku na azerbajdžanskom piše prekratke popise. Kratak popis odgovora NIJE razlog za izbacivanje ako je mogući skup odgovora velik (≥ 15) – dugi rep ga poslije dopunjuje. Izbaci samo stvarno mali zatvoreni skup, stvarno isto pitanje ili loše pitanje.

## Pitanja

### D21101_01 – Adını çək: həkim kabinetində istifadə olunan tibbi alət və ya cihaz.
Granice: Yalnız alətlər və cihazlar sayılır; dərmanlar, məhlullar, sarğı materialları və insanlar sayılmır.
Odgovori: stetoskop; termometr; şprits; qayçı; tonometr; pinset; rentgen aparatı; ultrasəs aparatı; inhalyator; şpatel 🚀; elektrokardioqraf; otoskop; defibrilyator; pulsoksimetr; skalpel; glükometr; oftalmoskop; spirometr; avtoklav 🚀

### D21103_01 – Adını çək Qafqaz ölkələrində tanınan tibbi müalicə üsulunu və ya terapiyanı.
Granice: Yalnız müalicə üsulu, prosedur və ya terapiya sayılır. Dərman adları, xəstəlik adları, orqan adları, həkim ixtisasları və tibb peşələri sayılmır.
Odgovori: Akupunktur; Masaj; Cərrahiyyə; Fizioterapiya; Hijamə; Psixoterapiya; Homeopatiya; Radioterapiya; Kemoterapiya; Fitoterapiya; Balneoterapiya; Hemodializ; Osteopatiya; Hirudoterapiya 🚀; Lil terapiyası 🚀; Ozonoterapiya

### D21302_01 – Adını çək Qafqazda, yəni Azərbaycanda, Gürcüstanda və Ermənistanda çox tanınan, əl ilə çəkilmiş klassik uşaq cizgi filminin adını.
Granice: Sayılır yalnız əl ilə çəkilmiş klassik uşaq cizgi filmləri (tam metrajlı və ya qısa). Kompüter animasiyası, cizgi serialları, kitablar və radio tamaşaları sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: Tom və Cerri; Ağqar və yeddi cırtdan; Pinokkio; Bambi; Dumbo; Vinni-Pux; Çeburaşka 🚀; Qarlı kraliça 🚀

### D21306_01 – Adını çək Cənubi Qafqazda (Azərbaycan, Gürcüstan, Ermənistan) televiziyada göstərilmiş serialın adı, hansı əsasən xəstəxanada, məktəbdə, ofisdə, polis bölməsində və ya restoranda baş verir
Granice: Serial ən azı bir region ölkəsində televiziyada göstərilib və hadisələri iş yerində və ya məktəbdə cərəyan edir. Tək film, cizgi filmi və ya yalnız bir epizodun adı sayılmır; sezon nömrəsi və ya epizod adı da yararsızdır.
Sumnjivo: malo odgovora (7)
Odgovori: Qreyin anatomiyası; Ofis; Dr. Haus; Universitet 🚀; Scrubs 🚀; Brooklin 9-9; Interns

### D21402_01 – Adını çək vurmaqla, silkələməklə və ya sürtməklə çalınan musiqi alətini.
Granice: Sayılır: Qafqazda çalınan barabanlar, nağaralar, zillər, zənglər və s. Simli və nəfəsli alətlər sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Nağara; Dəf; Kös 🚀; Zil; Zəng; Dəmbək; Doli; Daira 🚀; Dhol

### D21404_01 – Adını çək festivala gedəndə özünlə gətirdiyin əşya.
Granice: Açıq havada festivalda və ya konsertdə lazım olan şəxsi əşyalar: çadır, yuxu ləvazimatı, geyim, işıq, gigiyena; yemək, içki və bilet sayılmır.
Odgovori: çadır; yuxu kisəsi; yataq döşəyi; fənər; baş fənəri; yağış plaşı; rezin çəkmə; günəş eynəyi; günəş kremi; papaq; termos; su butulkası; power bank; ilk yardım dəsti; dəsmal; tualet kağızı; ehtiyat paltar; katlanan stul; mini ventilyator; qulaq tıxacı 🚀; şişirilən balış 🚀

### D21902_01 – Adını çək qışda qarda və soyuqda adətən görülən əyləncələr və işlər, ki, idman növü sayılmır.
Granice: Sayılır: qarda və soyuqda gündəlik əyləncə və ya iş. Sayılmır: rəsmi idman növləri və yarışlar, o cümlədən xizək və buz idmanı.
Sumnjivo: malo odgovora (8)
Odgovori: Kirşə ilə sürüşmək; Qardan adam düzəltmək; Qar topu oyunu; Qar təmizləmək; Şinlə sürüşmək 🚀; Qar qalası tikmək; Qarda gəzinti; Qarda mələk çəkmək 🚀

### D22001_01 – Adını çək Qafqazda (Gürcüstan, Ermənistan, Azərbaycan) meşələrdə vəhşi yaşayan məməli, quş və ya sürünən heyvanı.
Granice: Yalnız təbii halda meşədə yaşayan vəhşi heyvanlar sayılır; ev heyvanları, şəhər quşları və açıq çöl heyvanları sayılmır.
Sumnjivo: preklapanje 0.40
Odgovori: Qonur ayı; Cır donuz; Qırmızı sincab; Maral; Cüyür; Vaşaq; Yabanı pişik; Ağacdələn; Fazan 🚀; Zağca 🚀

### D22001_02 – Adını çək Qafqazda (Gürcüstan, Ermənistan, Azərbaycan) quru çəmənlikdə (step) və ya səhrada vəhşi yaşayan heyvanı.
Granice: Yalnız təbii halda quru çəmənlikdə, step və ya səhrada yaşayan vəhşi heyvanlar sayılır; meşə, su və dağ heyvanları sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Əqrəb; Kərtənkələ; Çöl dovşanı; Kirpi; Çöl qartalı; Gürzə; Tısbağa; Ceyran 🚀; Drofa 🚀

### D22002_01 – Adını çək ev və həyəti qorumaq üçün saxlanılan it cinsini.
Granice: Yalnız it cinsləri, qoruyucu it kimi tanınanlar. Qafqaz itləri və çoban itləri sayılmır.
Odgovori: Doberman; Rottweiler; Şnauzer; Boksyor; Mastif; Bulmastif; Kanqal; Komondor 🚀; Fila Brasileiro 🚀; Dogo Argentino

### D22003_01 – Adını çək bayquş növünü.
Granice: Yalnız gecə ovlayan bayquşlar sayılır. Gündüz ovlayan qartal, şahin, tərlan və digər yırtıcılar sayılmır.
Sumnjivo: malo odgovora (6)
Odgovori: Qartal bayquş 🚀; Ağ bayquş 🚀; Qulaqlı bayquş; Kiçik bayquş; Meşə bayquşu; Ural bayquşu

### D22004_01 – Adını çək Amerikada və ya Avstraliyada təbii yaşayan, regionun zooparklarında görə biləcəyin vəhşi heyvanı.
Granice: Sadəcə Amerikadan və ya Avstraliyadan olan vəhşi heyvanlar sayılır; əhliləşdirilmiş heyvanlar və Afrikadan, Asiyadan və Avropadan olanlar sayılmır.
Sumnjivo: preklapanje 0.43
Odgovori: Kenquru; Koala; Lama; Yaquar; Puma; Flamingo; Emu; Dinqo 🚀; Vombat 🚀; Tapir; Kapibara; Makao; Tukan; Amerika bizonu

### D22004_02 – Adını çək Afrikada təbii yaşayan, regionun zooparklarında görə biləcəyin vəhşi heyvanı.
Granice: Sadəcə Afrikada təbii yaşayan vəhşi heyvanlar sayılır; Madaqaskar da daxil olmaqla; Asiya və Avropadan olan heyvanlar sayılmır.
Sumnjivo: preklapanje 0.44
Odgovori: Aslan; Zürafə; Zebra; Afrika fili; Qorilla; Şimpanze; Leopard; Gepard; Gnu; Antilopa; Kərgədan; Su aygırı; Timsah; Dəvəquşu; Hiena; Surikat 🚀; Okapi 🚀; Mandril

### D22004_03 – Adını çək Asiyada təbii yaşayan, regionun zooparklarında görə biləcəyin vəhşi heyvanı.
Granice: Sadəcə Asiyada təbii yaşayan vəhşi heyvanlar sayılır; Afrikadan və Amerikadan olan heyvanlar sayılmır.
Odgovori: Panda; Qaplan; Asiya fili; Asiya kərgədanı; Orangutan; Qibbon; Qırmızı panda 🚀; Qar pələngi; Hind tovuzu; Malayziya tapiri 🚀; Qar meymunu; Ayı

### D22005_02 – Adını çək Qafqazda çaylarda və göllərdə yaşayan balıq olmayan heyvanı.
Granice: Qurbağa, xərçəng, tısbağa, su samuru, qunduz, su ilanı və digər şirin su heyvanları sayılır; balıqlar və dəniz heyvanları sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Su ayısı 🚀; Qunduz 🚀; Qurbağa; Çay xərçəngi; Su tısbağası; Su samuru; Su ilanı

### D22006_01 – Adını çək evdə saxlanılan heyvanı.
Granice: Fermada saxlanılan heyvanlar, at və pişik cinsləri sayılmır; yalnız ev şəraitində sevgi və əyləncə üçün saxlanılan canlılar sayılır.
Odgovori: it; balıq; tutuquş; dovşan; hamster; dəniz donuzcuğu; kanareyka; tısbağa; kərtənkələ 🚀; ağ siçan 🚀

### D22102_02 – Adını çək yeyildikdə insan üçün zəhərli olan bitkini.
Granice: Yalnız bitkilər, bitkinin bir hissəsi yeyildikdə və ya qəbul edildikdə zəhərli təsir göstərən növləri. Göbələklər, heyvanlar və tam zərərsiz bitkilər sayılmır.
Sumnjivo: malo odgovora (5)
Odgovori: Dəli ot; Qara ban 🚀; Mayıs zanbağı; Tis ağacı; Su şüyüdü 🚀

### D22103_01 – Adını çək yeyəndə zəhərlənməyə və ya ağır xəstələnməyə səbəb olan meşə göbələyini.
Granice: Sayılır yalnız yeyildikdə təhlükəli və ya ölümcül olan göbələk növləri; sadəcə yeyilməyən, acı və ya xoşagəlməz göbələklər və ümumi "zəhərli göbələk" ifadəsi sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: ölüm mələk göbələyi; qırmızı xallı milçək göbələyi; ağ mələk; panter göbələyi; şeytan göbələyi 🚀; yalançı morel 🚀; qusduran russula; qabıqlı galerina; lifli göbələk

### D22105_02 – Adını çək bostan ailəsinə aid olan bitkini və ya onun meyvəsini.
Granice: Sayılır: bostan ailəsinə (qarpız, balqabaq, xiyar və s.) aid olan bitkilər və onların meyvələri. Bu ailəyə aid olduğu tanınmayan bitkilər sayılmır.
Sumnjivo: malo odgovora (6)
Odgovori: qarpız 🚀; yemiş; balqabaq; xiyar; kabak; lif 🚀

### D22105_03 – Adını çək çay kimi dəmləmək üçün yarpağı və ya çiçəyi istifadə olunan bitkini.
Granice: Sayılır: qara və yaşıl çay kolunun yarpağı sayılmır; yalnız bitki mənşəli, dəmləmə üçün istifadə olunan bitkilər sayılır.
Sumnjivo: malo odgovora (9)
Odgovori: nanə; adaçayı; itburnu; qızılgül; papatya; kəklikotu 🚀; limon nanəsi; qarağat yarpağı; İvan çayı 🚀
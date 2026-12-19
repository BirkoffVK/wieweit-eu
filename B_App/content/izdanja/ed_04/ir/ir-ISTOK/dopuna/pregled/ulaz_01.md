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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### D0103_01 – Sadalayın Qafqazda adında «ağ» və ya «qara» sözü olan yaşayış məntəqələri.
Granice: Yalnız Azərbaycan, Ermənistan və Gürcüstanda yerləşən şəhər və kəndlər sayılır. Adında ağ və ya qara mənasını verən söz olmalıdır (yerli dildə də). Ölkələr, bölgələr, dağlar və çaylar sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: Qarabağ; Ağdam; Spitak; Ağdaş; Ağstafa; Ağsu; Qaradağ 🚀; Tetritskaro 🚀

### D0104_01 – Adını çək Qafqazda (Ermənistan, Azərbaycan və ya Gürcüstanda) düzənlik, ovalıq, çöl və ya bataqlıq kimi adlı düz təbii ərazini.
Granice: Yalnız adı olan düz və ya az dağlıq təbii ərazilər (ovalıq, düzənlik, çöl, bataqlıq) sayılır; dağ silsilələri, dağlar, təpələr, tək şəhərlər və göllər sayılmır.
Odgovori: Muğan düzü; Şirvan düzü; Qarabağ düzü; Kür-Araz ovalığı; Ararat düzü; Kolxida ovalığı; Lənkəran ovalığı; Mil düzü; Salyan düzü; Samur-Dəvəçi ovalığı; Alazani vadisi; Kolxida bataqlıqları 🚀; Ceyrançöl 🚀

### D0201_01 – Adını çək Xəzər dənizində və ya regionun digər su hövzələrində yerləşən adalardan birini.
Granice: Sayılır: hər ölçüdə adı olan ada (dəniz, göl və ya çayda). Sayılmır: adsız qayalar, süni platformalar və yarımadalar.
Sumnjivo: malo odgovora (6)
Odgovori: Nargin; Pirallahı 🚀; Zira; Gil; Səngi-Muğan; Qum 🚀

### D0205_01 – Adını deyin: Avropanın ən uzun çaylarından biri.
Granice: Sayılır: Avropada axan böyük çaylar, o cümlədən Avropa-Asiya sərhədində axan çaylar. Sayılmır: göllər, kanallar, kiçik çaylar və Qafqazın çayları.
Odgovori: Volqa; Dunay; Dnepr; Don; Ural 🚀; Kama; Pechora 🚀; Reyn; Elba; Visla; Dnestr; Loara; Po; Rona; Sena; Odra; Tejo; Ebro

### D0301_01 – Adını çək Cənubi Qafqazda yollarda yanacaq doldurma stansiyalarının markalarını (brendlərini).
Granice: Sayılır: benzin və dizel satan yol stansiyalarının şirkət və ya brend adları Ermənistanda, Azərbaycanda və ya Gürcüstanda. Sayılmır: konkret stansiyanın yer adı, avtomobil markaları və yanacaq növləri.
Sumnjivo: malo odgovora (8)
Odgovori: SOCAR; Shell; Lukoil; Total; Gulf; Rompetrol; Gazprom 🚀; Wissol 🚀

### D0302_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda dəmir yolunda stansiyada və ya qatarda işləyən peşəni və ya vəzifəni.
Granice: Sayılır: dəmir yolu işçilərinin peşə və vəzifə adları, stansiyada və ya qatarda işləyənlər. Sayılmır: şirkət və stansiya adları, qatarda yalnız səyahət edən sərnişin, dəmir yolu ilə əlaqəsi olmayan peşələr.
Odgovori: Maşinist; Provodnik; Kassir; Stansiya rəisi; Növbətçi; Köməkçi maşinist; Yük işçisi; Siqnalçı; Relsçi; Mühafizəçi; Təmizlikçi; Bufetçi 🚀; Strelkaçı 🚀

### D0303_01 – Adını çək avtomobilin hər hansı hissəsi və ya əlavə avadanlığı
Granice: Avtomobilin istənilən detalı və ya aksesuarı, içəridə və ya kənarda (mühərrik, təkər, qapı, fənər, kondisioner və s.). Avtomobil markaları, modelləri, yanacaq növləri və yol qaydaları sayılmır.
Odgovori: Mühərrik; Təkər; Sükan; Əyləc; Əyləc pedalı; Qaz pedalı; Əl əyləci; Güzgü; Fənər; Stop-fənər; Siqnal; Kapot; Bagaj; Qapı; Pəncərə; Ön şüşə; Arxa şüşə; Silecək; Bamper; Radiator; Akkumulyator; Generator; Starter; Şam; Filtr; Amortizator; Disk; Spoyler; Ehtiyat təkər; Təhlükəsizlik kəməri; Oturacaq; Sürətlər qutusu; Debriyaj; Yanacaq çəni; Egzoz; Kardan valı; Mərkəzi qıfıl; Kondisioner; Radio; Sensor; Odometr; Kül qabı 🚀; Buksir qarmağı 🚀; Yanğınsöndürən; Qar zənciri

### D0304_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda hava limanı terminalında sərnişinin keçdiyi mərhələni və ya terminalda olan yeri.
Granice: Sayılır: sərnişinin terminalda keçdiyi mərhələlər (qeydiyyat, nəzarət, gediş və gəliş) və terminalda olan yerlər (zal, mağaza, kafe, xidmət məntəqəsi). Sayılmır: təyyarə, uçuş növləri, hava limanlarının və ya şəhərlərin adları.
Odgovori: Qeydiyyat; Təhlükəsizlik yoxlaması; Pasport nəzarəti; Gömrük; Gediş zalı; Gediş qapısı; Gəliş zalı; Bagaj təhvil masası; Bagaj lenti; Duty-free mağaza; Valyuta mübadilə məntəqəsi; Bilet kassası; İnformasiya masası; VIP zal; Kafe; Tualet; Namaz otağı 🚀; Uşaq oyun otağı 🚀

### D0401_01 – Adını çək Qafqazda qayıq gəzintisi, yelkənli üzmə və ya avarçəkmə üçün istifadə olunan təbii və ya süni gölü.
Granice: Yalnız göllər və bəndlə yaradılmış su anbarları sayılır; dənizlər, çaylar və hovuzlar sayılmır. Göl qayıq və ya su idmanı üçün açıq olmalıdır.
Sumnjivo: preklapanje 0.30
Odgovori: Sevan gölü; Mingəçevir su anbarı; Tbilisi su anbarı; Lisi gölü; Göygöl; Şamkir su anbarı; Jinvali su anbarı 🚀; Paliastomi gölü 🚀; Sarsang su anbarı; Hacıqabul gölü

### D0402_01 – Adını çək: Qafqazda avtomobil və ya dəmir yolu ilə keçilən dağ aşırımları
Granice: Yalnız adı olan dağ aşırımları (keçidləri), üzərindən yol və ya dəmir yolu keçən. Dağ silsilələri və tək zirvələr sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Jvari 🚀; Larsi; Roki; Mamison; Goderdzi; Vardenyats; Selim 🚀

### D0402_02 – Adını çək: Avropadakı adı olan buzlaqlar
Granice: Avropanın istənilən ölkəsindəki adı olan buzlaqlar, o cümlədən Gürcüstanın Qafqaz buzlaqları. Buzlaq olmayan qar sahələri və dağ adları sayılmır.
Odgovori: Aletsch; Vatnajökull; Mer de Glace; Pasterze; Jostedalsbreen; Morteratsch; Langjökull; Rhonegletscher; Gergeti; Chalaadi; Devdoraki 🚀; Hintereisferner 🚀

### D0404_01 – Adını çək Qafqazda bir şəhərin yanında və ya üstündə olan adlı təpəni, qayanı və ya baxış nöqtəsini.
Granice: Şəhərin yaxınlığında yerləşən adı olan təpə, qaya, dağ parkı və ya seyr meydançası sayılır; şəhərin içindəki küçə, meydan və binalar sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Mtatsminda; Narikala; Kartlis Deda 🚀; Dağüstü Park; Tsitsernakaberd; Jvari; Arin Berd 🚀

### D0405_01 – Adını çək Qafqazda bataqlığı, sulu təbii ərazini (göl-bataqlıq, lağun) və ya çay deltasını.
Granice: Sayılır: bataqlıq, sulu ərazi, lağun və ya çay deltası, Gürcüstan, Ermənistan və ya Azərbaycan ərazisində; dağ gölləri, süni su anbarları və qurudakı bataqlıqsız ərazilər sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: Kür deltası; Kolxida bataqlıqları; Qızılağac 🚀; Paliastomi gölü 🚀; Samur deltası; Hacıqabul gölü; Rioni deltası; Arpi gölü

### D0501_01 – Adını çək dəniz tətilinə gedəndə çamadana qoyulan əşyanı və ya geyimi.
Granice: Yalnız əşya və geyim sayılır; yemək və içki sayılmır, yalnız sahil tətili üçün aid olan şeylər.
Odgovori: Çimmə kostyumu; Günəş kremi; Dəsmal; Şlepkə; Günəş eynəyi; Günəş papağı; Şort; Plyaj çantası; Dodaq balzamı; Pareo; Şnorkel maskası; Şişirilən döşək; Aloe gel; Qum kürəyi və vedrəsi 🚀; Qulaq tıxacı 🚀

### D0502_01 – Adını çək Avropadan kənarda, regionun insanlarının istirahət üçün tez-tez getdiyi ölkəni.
Granice: Yalnız Avropadan kənardakı ölkələr sayılır; Avropada yerləşən ölkələr, o cümlədən Gürcüstan, Ermənistan, Azərbaycan, Türkiyə və Rusiya sayılmır.
Sumnjivo: preklapanje 0.38
Odgovori: Misir; Birləşmiş Ərəb Əmirlikləri; Tailand; Hindistan; Maldiv adaları; Yaponiya; Şri-Lanka; Vyetnam; Mərakeş; Tunis; İordaniya; İndoneziya; Malayziya; Amerika Birləşmiş Ştatları; Seyşel adaları 🚀; Kuba 🚀

### D0503_01 – Adını çək dağda və ya meşədə yolu tapmaq, istiqaməti və ya yerinizi müəyyən etmək üçün istifadə olunan vasitəni.
Granice: Sayılır: yerin, istiqamətin və ya marşrutun təyini üçün alət və ya material. Sayılmır: çadır, yemək, geyim və ümumi turist ləvazimatı.
Sumnjivo: malo odgovora (6)
Odgovori: Kompas; Xəritə; GPS naviqator; Telefon xəritə tətbiqi; Altimetr 🚀; Sekstant 🚀

### D0505_01 – Adlandırın dənizdə və ya sahildə tətil zamanı suda və ya su üzərində edilən idman və əyləncə növlərini.
Granice: Sayılır: suda və ya su üzərində edilən idman və əyləncə növləri, hətta sadə üzgüçülük də. Sayılmır: su parkının sürüşkənləri, hovuz üzgüçülük yarışları və suda olmayan fəaliyyətlər (məsələn, çimərlikdə voleybol).
Odgovori: Üzgüçülük; Sörfinq; Su xizəyi; Dalğıc; Şnorkel; Kayak; Yelkənçilik; Külək sörfinqi; Uçurtma sörfinqi; Su motosikleti; Banan qayığı 🚀; Paraşütlə uçuş; Sup-bord; Flayboard 🚀

### D0506_01 – Adlandırın: Avropanın böyük beynəlxalq hava limanları (limanın adı və ya şəhərin adı ilə)
Granice: Yalnız Avropada yerləşən, çoxlu beynəlxalq sərnişin daşıyan böyük hava limanları sayılır; limanın adı və ya onun şəhərinin adı qəbul olunur. Kiçik regional aeroportlar, bağlanmış limanlar və Asiya tərəfində yerləşən hava limanları sayılmır.
Odgovori: London Heathrow; Frankfurt; İstanbul Hava Limanı; Paris Şarl de Qoll; Amsterdam Sxiphol; Münhen; Madrid Barayas; Roma Fiumicino; Milan Malpensa; Barselona El Prat; Sürix; Vyana; Sankt-Peterburq Pulkovo; Moskva Şeremetyevo; Moskva Domodedovo; Varşava Şopen; Praqa Vatslav Havel; Budapeşt Ferenc Liszt; Bükreş Henri Koanda 🚀; Kiyev Boryspil; Oslo Qardermoen 🚀; Helsinki Vantaa; Stokholm Arlanda; Kopenhagen Kastrup; Brüssel; Lissabon Portela; Dublin; Düsseldorf; Berlin Brandenburg; Hamburq; Minsk

### D0605_01 – Adını çək binanın növünü təyinatına və ya formasına görə.
Granice: Sayılır: bina növləri (məsələn, ev, kilsə, zavod). Sayılmır: konkret tikili adı (məsələn, Qız qalası), binanın hissəsi və tikinti maşını.
Odgovori: ev; kilsə; məscid; məktəb; xəstəxana; mağaza; mehmanxana; mənzil binası; villa; zavod; anbar; teatr; muzey; vağzal; restoran; kafe; stadion; ofis; bank; hamam; qala; idman zalı; mədəniyyət evi; kottec; sanatoriya 🚀; karvansaray 🚀

### D0801_01 – Sadalayın Qafqazda mikrodalğalı sobada qızdırıla və ya bişirilə bilən yeməkləri və içkiləri
Granice: Yalnız yeməklər və içkilər sayılır (hazır və ya xam, qızdırılan və ya bişirilən); qablar, cihazlar və hazırlıq üsulları sayılmır.
Sumnjivo: preklapanje 0.43
Odgovori: Çörək; Süd; Çay; Qəhvə; Plov; Pizza; Makaron; Kartof; Düyü; Qarğıdalı; Yumurta; Omlet; Qayğanaq; Dolma; Qutab; Kabab; Toyuq; Ət; Balıq; Kolbasa; Pendir; Kərə yağı; Bal; Şokolad 🚀; Mərci şorbası; Lavaş; Xaçapuri; Xəngəl 🚀
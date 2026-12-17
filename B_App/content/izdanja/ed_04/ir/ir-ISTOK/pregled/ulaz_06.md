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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_06.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1504_02 – Adını çək uşaqların sahib olduğu oyuncaq kukla, fiqur və ya cizgi qəhrəmanını (real və ya uydurma).
Granice: Yalnız oyuncaq kuklalar, fiqurlar və ya oyuncaq şəklində təqdim olunan qəhrəmanlar sayılır; real insanların adı və ya yalnız kitab qəhrəmanı (oyuncaq olmadan) sayılmır.
Odgovori: Barbi; Ken; Matryoşka 🚀; Petruşka 🚀; Miki Maus; Donald Dak; Vinni-Pux; Pinokkio; Hörümçək adam; Supermen; Betmen; Hulk; Kapitan Amerika; Transformerlər; Şirinlər

### K1505_01 – Adını çək məktəbə uşaqların özü ilə gətirdiyi və ya məktəbdə aldığı alkoqolsuz içkini.
Granice: Yalnız alkoqolsuz içkilər sayılır; yemək və qida sayılmır. Evdə hazırlanmış və hazır alınmış içkilər də düşür.
Sumnjivo: preklapanje 0.33
Odgovori: Su; Şirə; Limonad; Süd; Kefir; Ayran; Kola; Kakao; Çay; Kompot; Tarxun 🚀; Matsoni 🚀

### K1506_01 – Adını çək uşaq kitablarından (əsərlərindən) olan və regionun bir neçə ölkəsində uşaqlıqdan tanınan personajı (qəhrəmanı).
Granice: Yalnız uşaq kitablarında yaranmış personajlar sayılır. Filmdəki və ya cizgi filmindəki personajlar yalnız kitabda da var olduqda qəbul olunur. Müəllifin adı və ya kitabın adı qəbul olunmur.
Odgovori: Vinni-Pux; Pinokkio; Buratino; Karlson; Pippi Uzunçorab; Mauqli; Dunno 🚀; Çipollino; Balaca şahzadə; Heidi; Robinzon Kruzo; Tom Soyer; Qulliver; Alisa; Emil 🚀

### K1601_01 – Adlandırın smartfon markalarını (telefon istehsalçılarını), hazırda və ya keçmişdə Qafqazda satılan.
Granice: Yalnız istehsalçının markası və ya şirkətin adı sayılır (məs. Samsung). Model adları (məs. iPhone, Galaxy) sayılmır.
Sumnjivo: preklapanje 0.46
Odgovori: Samsung; Apple; Xiaomi; Huawei; Nokia; Sony; LG; Motorola; Google; OnePlus; Oppo; Vivo; Realme; Honor; Tecno; Infinix; Lenovo; HTC; BlackBerry 🚀; Microsoft 🚀; ZTE; Asus; Alcatel; Meizu

### K1601_02 – Adlandırın Qafqazda istifadə olunan bank və ödəniş tətbiqlərinin adlarını (mobil bankçılıq və ya mobil ödəniş).
Granice: Yalnız tətbiqin adı sayılır, bankın adı yox (məs. "TBC Bank" yox, "TBC Pay" bəli).
Sumnjivo: malo odgovora (9)
Odgovori: TBC Pay; Bank of Georgia; Idram; Telcell 🚀; ABB Mobile; PASHA Mobile; Kapital Mobile; Ameriabank; M10 🚀

### K1603_01 – Adını çək bir videooyununun adını.
Granice: Yalnız oyunun adı, istənilən dövrdən; personajların və konsolların adları sayılmır.
Sumnjivo: preklapanje 0.33
Odgovori: Minecraft; Tetris; Pac-Man; Super Mario Bros.; Grand Theft Auto; Pokémon; Angry Birds; FIFA; Call of Duty; Counter-Strike; Fortnite; The Sims; The Witcher; Doom; Mortal Kombat; Assassin's Creed; Need for Speed; Dota 2; Prince of Persia 🚀; Lemmings 🚀; Stardew Valley

### K1604_01 – Adını çək kompüterə quraşdırılan proqramı, onu Qafqazda demək olar hər kəs işlədib.
Granice: Yalnız kompüter proqramlarının və tətbiqlərin adı (ofis, brauzer, media pleyer, arxivator, antivirus və s.); əməliyyat sistemləri, veb-saytlar və oyunlar sayılmır.
Odgovori: Microsoft Word; Microsoft Excel; Microsoft PowerPoint; Microsoft Paint; Notepad; Google Chrome; Mozilla Firefox; Opera; Internet Explorer; VLC media player; Windows Media Player; Winamp 🚀; WinRAR; 7-Zip; Adobe Photoshop; Adobe Acrobat Reader; Skype; Zoom; Kaspersky; Avast; uTorrent; CCleaner; Total Commander 🚀

### K1605_01 – Adını çək Qafqaz regionunda (Azərbaycan, Gürcüstan, Ermənistan) tanınan televiziya serialını.
Granice: Yalnız televiziya serialları (filmlər, cizgi filmləri və radio sayılmır); serialın ən çox istifadə olunan adı.
Odgovori: Möhtəşəm əsr; Qara sevda; Gümüş; Qurdlar vadisi; Yalı çapkını; Əmanət; Brigada; Univer 🚀; Şərlok Holms 🚀; Taxtlar oyunu; Dostlar; Breaking Bad; Ezel; Qaçış

### K1605_02 – Adını çək Qafqaz regionunda (Azərbaycan, Gürcüstan, Ermənistan) tanınan televiziya kanalını.
Granice: Yalnız televiziya kanalları (radio sayılmır); kanalın qısa ümumi adı; regionun ölkələrində və ya bölgədə geniş izlənən kanallar.
Odgovori: AzTV; ATV; Space TV; Lider TV; İctimai Televiziya; Xəzər TV; İdman TV 🚀; Rustavi 2; İmedi TV; Mtavari Arkhi; Formula TV; Maestro TV; Adjara TV 🚀; GPB; Armenia TV; Shant TV; Kentron TV; H1; Alpha; Birinci kanal; Rossiya 1; NTV; TNT; TRT 1; Show TV; Kanal D

### K1606_01 – Adını çək internetdə və telefonla həyata keçirilən dələduzluq və ya kiber hücum növünü.
Granice: Konkret, adı ilə tanınan növ (üsul və ya hücum tipi). Ümumi sözlər – "virus", "dələduzluq", "haker" – sayılmır.
Odgovori: Fişinq; Fidyə virusu; Troyan; Spyware; DDoS hücumu; Sosial mühəndislik; Smishing; Vişinq; SIM-kart mübadiləsi; Ponzi sxemi; Romantik dələduzluq; Lotoreya dələduzluğu; Nigeriya məktubu 🚀; Kart skimmeri 🚀; Keylogger; Brute-force hücumu; Man-in-the-middle; Deepfake dələduzluğu; Saxta onlayn mağaza; Pharming; Quishing; Credential stuffing

### K1701_01 – Name Milad və ya Yeni il ərəfəsində hər il göstərilən və ya izlənilən film, cizgi filmi və ya serial.
Granice: Sayılır: filmlər, cizgi filmləri və serialların adları, ən azı iki Qafqaz ölkəsində Milad və ya Yeni il vaxtı təkrar göstərilən və ya izlənilən. Sayılmır: yalnız bir dəfə göstərilən yeni premyeralar və yalnız bir ölkədə tanınan əsərlər.
Sumnjivo: malo odgovora (8)
Odgovori: Taleyin istehzası; Evdə tək; Karnaval gecəsi 🚀; Morozko; Milad nağılı; Elf; On iki ay; Die Hard 🚀

### K1702_01 – Adlandırın Qafqazda karnavalda və ya maskarad geyimlərində geyilən kostyumları, personajları və ya geyimləri.
Granice: Ermənistan, Azərbaycan və Gürcüstanda karnaval, bayram və ya maskarad üçün geyilən kostyum, personaj və ya geyim. Ümumi dünya kostyumları da sayılır. Kostyum olmayan geyim (məsələn, adi gündəlik paltar) sayılmır.
Odgovori: Kosa; Keçəl 🚀; Qarı; Ayı; Kadjebi 🚀; Berikaoba; Pirat; Zorro; Klovun; Arlekin; Cadı; Şeytan; Superqəhrəman; Skelet; Cin; Kral

### K1702_02 – Adlandırın Qafqazda kənd yarmarkasında və ya bayram tədbirində rast gəlinən oyunları, yarışları və ya tezgahları.
Granice: Ermənistan, Azərbaycan və Gürcüstan kəndlərindəki yarmarka və ya bayram tədbirlərində adi oyun, yarış və ya tezgah. Restoran, mağaza və ya musiqi konserti sayılmır.
Odgovori: Halqa atma; Nişan atma; İp çəkmə; Çuval yarışı; Yağlı dirək 🚀; Güləş; Daş qaldırma 🚀; At yarışı; Pambıq şəkər; Lotereya; Balon partlatma; Kabab satışı; Qol güləşi; Qaçış yarışı

### K1703_02 – Deyin: Qafqazda yazda doğulan ev və ya vəhşi heyvanın balasının adı
Granice: Yalnız heyvan balasının adı sayılır (bir söz); böyük heyvanın adı, heyvan qrupu və ya cins adı sayılmır.
Sumnjivo: malo odgovora (8)
Odgovori: Quzu; Cücə; Buzov; Oğlaq; Pişikcik; Ayı balası; Donuzcuq 🚀; Tülkü balası 🚀

### K1704_01 – Name ictimai tətil günləri bağlı olan müəssisə və ya qurum növlərini.
Granice: Yalnız növlər (məsələn bank, mağaza); konkret ünvanlar, şirkət və ya brend adları sayılmır.
Odgovori: Bank; Mağaza; Supermarket; Poçt; Dövlət idarəsi; Məktəb; Bazar; Muzey 🚀; Kitabxana; Poliklinika; Sığorta şirkəti; Notarius kontoru 🚀

### K1704_02 – Name dini bayram, müqəddəs gün və ya dini ayin günlərinin adlarını (istənilən dində).
Granice: Yalnız dini bayram və ya müqəddəs günlər; dünyəvi və milli bayramlar (məsələn Novruz, Müstəqillik günü) sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Ramazan bayramı; Qurban bayramı; Pasxa; Milad; Aşura; Məvlud; Vardavar 🚀; Təcəlli bayramı 🚀; Surb Tarkmanch

### K1705_01 – Adını çək Gürcüstan, Ermənistan və ya Azərbaycanda toyda gəlinin, damadın və ya qonaqların geyindiyi paltar, baş örtüyü, zərgərlik, gül və ya aksesuar.
Granice: Geyim və ya aksesuar (paltar, baş örtüyü, zinət əşyası, gül, üzük). Mərasim, yemək və ya adət sayılmır.
Odgovori: Gəlinlik; Duvak; Nikah üzüyü; Damad kostyumu; Gəlin buketi; Qızıl bilərzik; Kəlağay 🚀; Çələng; Papaq 🚀; Sinə gülü; Qızıl boyunbağı; Çoxa

### K1706_01 – Adını çək Gürcüstan, Ermənistan və ya Azərbaycanda tarlada və ya bağda becərilən və yay və ya payızda məhsulu yığılan bitkini.
Granice: Bitkinin adı (taxıl, tərəvəz, meyvə, texniki bitki). Məhsul yay və ya payızda yığılmalıdır. Yalnız bu üç ölkədə becərilən bitki sayılır; meşə ağacları, yabanı otlar və bağça çiçəkləri sayılmır.
Sumnjivo: preklapanje 0.47
Odgovori: Buğda; Arpa; Qarğıdalı; Günəbaxan; Pambıq; Tütün 🚀; Çay 🚀; Şəkər çuğunduru; Kartof; Pomidor; Xiyar; Badımcan; Kələm; Soğan; Sarımsaq; Yerkökü; Qarpız; Noxud; Yulaf; Alma; Armud; Nar; Üzüm; Fındıq; Şaftalı; Ərik; Gavalı; Heyva; Əncir; Gilas

### K1801_01 – Adlandırın əsas forması qırmızı olan futbol klublarını.
Granice: Klubun əsas forması əsasən qırmızı olan klublar, hansı ölkədə olmasından asılı olmayaraq. İkinci, üçüncü və ya xüsusi formalar sayılmır. Yalnız qırmızı detalları olan formalar da sayılmır.
Odgovori: Liverpool; Manchester United; Arsenal; Bavariya Münhen; Benfika; Milan; Flamengo; Olimpiakos 🚀; Spartak Moskva; Crvena zvezda; Bayer Leverkusen; Nottingham Forest 🚀; Standard Lyej

### K1801_02 – Adlandırın Çempionlar Liqasında oynamış Avropa futbol klublarını.
Granice: Klub ən azı bir oyunu Çempionlar Liqasında keçirmiş olmalıdır (qrup və ya seçmə mərhələ daxil). Avropa Liqası və ya Konfrans Liqası oyunları sayılmır.
Sumnjivo: preklapanje 0.38
Odgovori: Real Madrid; Barselona; Bavariya Münhen; Mançester Yunayted; Liverpul; Yuventus; Milan; İnter; Benfika; Porto; Sporting; Ayaks; PSV; Seltik; Olimpiakos; Qalatasaray; Fənərbağça; Beşiktaş; Şaxtyor Donetsk; Dinamo Kiyev; Spartak Moskva; Zenit; Krasnodar; Anderlext 🚀; Qarabağ 🚀
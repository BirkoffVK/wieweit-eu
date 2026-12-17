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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_04.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K1005_01 – Sadalayın, Cənubi Qafqazda evlərdə elektrik rozetkasına qoşulan cihazları.
Granice: Elektrik şəbəkəsindən işləyən məişət cihazları və qurğular. Yalnız batareya ilə işləyən cihazlar, USB ilə doldurulan cihazlar və kabellər, adapterlər sayılmır.
Odgovori: Soyuducu; Paltaryuyan maşın; Qabyuyan maşın; Ütü; Elektrik çaydanı; Televizor; Kompüter; Fen; Mikrodalğalı soba; Elektrik plitəsi; Ventilyator; Kondisioner; Elektrik süpürgəsi; Qəhvə maşını; Blender; Mikser; Elektrik qızdırıcısı; Lampa; Dondurucu; Ət maşını; Duş üçün elektrik boyleri; Lehimləmə ütüsü 🚀; Akvarium kompressoru 🚀; Printer

### K1005_02 – Sadalayın, Cənubi Qafqazda evlərdə USB kabeli ilə doldurulan və ya enerji alan cihazları.
Granice: USB portu (USB-A, USB-C, micro-USB) ilə doldurulan və ya enerji alan cihazlar. Adapterlər, kabellər və rozetkaya qoşulan cihazlar sayılmır.
Odgovori: Smartfon; Planşet; Power bank; Simsiz qulaqlıq; Smart saat; Elektron kitab oxuyucusu; Kamera; LED fənər; Oyun kontrolleri; Bluetooth dinamik; Kompüter siçanı; Klaviatura; USB mikrofon; Portativ ventilyator; USB ilə işıqlandırma; Elektrik diş fırçası; Dron; USB ilə isidilən fincan 🚀; USB ilə isidilən əlcək 🚀

### K1006_01 – Adını çək adətən qonaq otağında olan elektron cihazı.
Granice: Elektron cihaz, qonaq otağında adətən olan; mətbəx və hamam cihazları, işıqlandırma sayılmır.
Odgovori: Televizor; Radio; Soundbar; Subwoofer; Oyun konsolu; Router; Ağıllı dinamik; Qəbuledici; TV-box; DVD pleyer; Proyektor; Kaset pleyer 🚀; Vinil proqramçı 🚀

### K1101_02 – Adını çək: aptekdə satılan tanınmış dərman (tablet və ya krem).
Granice: Yalnız geniş tanınmış dərman adları, aptekdə tablet və ya krem kimi satılanlar. Şərbət, damcı, enjeksiyon və xüsusi (nadir) preparatlar sayılmır.
Odgovori: Aspirin; Analgin; Parasetamol; Panadol; No-şpa; Validol 🚀; Citramon 🚀; Nurofen; Askorbin; Aktivləşdirilmiş kömür; Suprastin; Klaritin; Dimedrol; Levomekol; Voltaren; Bepanten; Mezim; Furasilin; Tavegil; Zirtek; Fastum

### K1103_01 – Name peşələri, ​​sağlamlıq sahəsində işləyən (həkim-mütəxəssis ixtisasları istisna olmaqla).
Granice: Yalnız sağlamlıq sahəsindəki peşələr; kardioloq, cərrah və s. kimi həkim-mütəxəssis ixtisasları sayılmır; ümumi "həkim" sayılır.
Odgovori: həkim; tibb bacısı; eczaçı; feldşer; laborant; fizioterapevt; sanitar; dispetçer; masajçı; mama 🚀; protezçi; optometrist; qan götürən 🚀

### K1104_01 – Adını çək Qafqazda insanların stressdən qurtulmaq və sakitləşmək üçün etdikləri gündəlik fəaliyyəti, hobbini və ya istirahət üsulunu.
Granice: Fəaliyyət və ya hobbi sayılır; dərman bitkiləri, içkilər və yemək sayılmır.
Odgovori: çayxanada oturmaq; musiqi dinləmək; gəzinti; dağa qalxmaq; nərd oynamaq; hamama getmək; balıq tutmaq; kitab oxumaq; bağda işləmək 🚀; saz çalmaq; ailə ilə söhbət etmək; xalça toxumaq 🚀; dənizdə üzmək

### K1105_01 – Adını çək bədəni idman zamanı zədədən qoruyan geyimi və ya vasitəni.
Granice: Yalnız bədəni qoruyan geyim və ya qoruyucu vasitələr (baş, diz, dirsək, ağız, bel və s.); idman avadanlığı kimi raketka, top və ya çubuq sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Kaska; Dizlik; Dirsəklik; Ağız qoruyucusu 🚀; Baldır qoruyucusu; Sinə qoruyucusu; Bel qoruyucusu 🚀

### K1105_02 – Adını çək bədəni qızdırmaq, dartmaq və ya gücləndirmək üçün edilən məşhur məşq hərəkətini.
Granice: Yalnız adı olan konkret məşqlər və ya yoga pozaları; ümumi sözlər kimi "idman", "məşq", "qaçış" və ya "dartınma hərəkəti" sayılmır.
Odgovori: Şınav; Çömbəlmə; Planka; Oturma; Dartınma; Ölü qaldırma; Lunge; Burpi 🚀; Kobra pozası; Uşaq pozası 🚀

### K1106_01 – Adını çək əşyanı ki, Qafqazdakı evlərin hamamında tez-tez olur.
Granice: Yalnız əşyalar (alətlər, aksesuarlar, mebel). Sabun, şampun, diş məcunu kimi məhsullar, bitkilər və bədən təmizliyi vasitələri sayılmır.
Odgovori: Dəsmal; Güzgü; Duş başlığı; Vanna; Unitaz; Rakovina; Diş fırçası; Ayaqaltı matı; Vedrə; Süngər; Duş pərdəsi; Sabun qabı; Lif; Pemza daşı 🚀; Vantuz 🚀

### K1106_02 – Adını çək ətir markasını ki, Qafqazda (Ermənistan, Azərbaycan, Gürcüstan) mağazalarda satılır.
Granice: Yalnız marka adı, məhsulun adı (məsələn, "Sauvage") sayılmır. Yalnız ətir və parfüm markaları, geyim və ya saat markaları sayılmır, əgər ətir xətti yoxdursa.
Odgovori: Chanel; Dior; Gucci; Armani; Hugo Boss; Calvin Klein; Versace; Yves Saint Laurent; Givenchy; Dolce & Gabbana; Lacoste; Burberry; Prada; Bvlgari; Tom Ford; Avon; Hermès; Lancôme; Guerlain; Estée Lauder; Oriflame; Moschino; Azzaro; Paco Rabanne; Davidoff 🚀; Lattafa 🚀

### K1201_01 – Adını çək Qafqazda geniş geyilən isti palto və gödəkçə növünü.
Granice: Yalnız paltar növləri (palto, gödəkçə, parka və s.); materiallar, rənglər və markalar sayılmır.
Odgovori: Palto; Gödəkçə; Puxa gödəkçə; Parka; Dəri gödəkçə; Kürk palto; Anorak; Bomber; Şinel; Çuxa 🚀; Çərkəz paltarı; Tulup 🚀

### K1202_01 – Name idman geyimlərini (idman zamanı geyilən paltarları)
Granice: Yalnız idman və məşq zamanı geyilən paltar; ayaqqabı, papaq və digər aksesuarlar sayılmır.
Odgovori: idman şalvarı; şort; futbolka; idman kostyumu; svitşot; hudi; leqqinqs; üzgüçülük kostyumu 🚀; idman büstqalteri 🚀; velosiped şortu; jersi; qolsuz köynək; rəşgard; kompressiya şortu

### K1202_02 – Name üst geyim növlərini (bədənin yuxarı hissəsinə geyilən paltarları)
Granice: Bədənin yuxarı hissəsinə geyilən köynək, bluza, sviter və digər üst paltarlar; şalvar, ətək, gödəkçə və palto sayılmır.
Sumnjivo: preklapanje 0.33
Odgovori: köynək; futbolka; bluza; polo; sviter; hudi; kofta; svitşot; qolsuz köynək; kroptop; tunika 🚀; jilet 🚀

### K1203_01 – Adını çək ayaqqabı markasını və ya ayaqqabı istehsal edən şirkəti ki, Gürcüstanda, Ermənistanda və ya Azərbaycanda tanınır.
Granice: Yalnız ayaqqabı istehsal edən marka və ya şirkət sayılır; idman və ya geyim markası yalnız ayaqqabı da istehsal edirsə sayılır; ayaqqabı mağazaları və satış zəncirləri sayılmır.
Odgovori: Nike; Adidas; Puma; Reebok; Converse; Vans; Crocs; New Balance; Bata; Skechers; Timberland; Clarks; Geox; Dr. Martens; Asics; Birkenstock; Ugg; Fila; Kappa; Havaianas 🚀; Hush Puppies 🚀; Ecco; Salomon; Camper; Lotto; Hummel

### K1204_01 – Adını çək ev üçün parça əşyasını, ki, yataqda, hamamda və ya süfrədə işlənir.
Granice: Yalnız ev tekstili (yataq, hamam, süfrə, pəncərə); geyim və parça materialının adı sayılmır.
Sumnjivo: preklapanje 0.36
Odgovori: Dəsmal; Çarşaf; Yorğan; Balış üzü; Yastıq üzü; Pərdə; Süfrə örtüyü; Salfet; Xalça; Palaz; Adyal; Dəstərxan 🚀; Cecim 🚀

### K1204_02 – Adını çək parça üzərində naxış növünü, ki, geyimdə və ev parçalarında tez-tez rast gəlinir.
Granice: Yalnız naxışın adı (zolaq, damalı, buta və s.); parçanın rəngi və materialı sayılmır.
Odgovori: Zolaq; Damalı; Buta; Gül naxışı; Nöqtəli; Həndəsi; Leopard; Heyvan dərisi; Xallı 🚀; Zigzaq 🚀

### K1205_01 – Adını çək, səyahət zamanı əşyaları daşımaq üçün istifadə olunan çanta və ya çəmədanı.
Granice: Yalnız səyahət üçün əşya daşıyan çanta və ya çəmədan. Əl çantaları, portfel və gündəlik şəhər çantaları sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Çemodan; Valiz; Rüksak; Dəffel çantası 🚀; Kosmetika çantası; Paltar çantası; Heybə 🚀

### K1301_01 – Adını çək casus filminin və ya casus serialının adını.
Granice: Yalnız filmin və ya serialın adı. Personajların, aktyorların və rejissorların adları sayılmır.
Odgovori: Skyfall; Casino Royale; Goldfinger; Dr. No; From Russia with Love; Spectre; Mission: Impossible; The Bourne Identity; Kingsman: The Secret Service; Octopussy; Salt; Johnny English 🚀; Spy 🚀; Tinker Tailor Soldier Spy; Atomic Blonde; Mata Hari; Homeland; The Americans; Killing Eve; The Night Manager; Seventeen Moments of Spring

### K1301_02 – Adını çək real mafioz, quldur və ya qanunsuz hərəkətləri ilə tanınmış real şəxsin adını.
Granice: Yalnız real tarixi cinayətkarlar və ya xalq quldurları. Uydurma personajlar və əfsanəvi qəhrəmanlar sayılmır.
Odgovori: Al Capone; Pablo Escobar; Lucky Luciano; Joaquín Guzmán; Jesse James; Billy the Kid; John Dillinger; Koroğlu; Stenka Razin; Bugsy Siegel 🚀; Ned Kelly 🚀

### K1302_01 – Adını çək Qafqazda nağıllarda və əfsanələrdə rast gəlinən sehrli varlıqları – dev, pəri, cadu, cin, əjdaha və bu kimi məxluqları.
Granice: Yalnız nağıl və əfsanələrdəki sehrli varlıqlar sayılır; tanrılar, tarixi şəxslər, real insanlar və cizgi filmi personajları sayılmır.
Sumnjivo: malo odgovora (9)
Odgovori: Div; Pəri; Əjdaha; Cin; Cadu; Albastı; Vişap; Kaji 🚀; Aralez 🚀
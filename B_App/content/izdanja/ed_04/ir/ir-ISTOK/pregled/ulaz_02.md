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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_02.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0405_02 – Adını çək Gürcüstan, Ermənistan və ya Azərbaycanın milli park olmayan təbiət qoruğunu və ya qorunan ərazisini.
Granice: Yalnız dövlət qoruğu, təbiət qoruğu, qorunan landşaft və ya biosfer ehtiyatı adları; milli park adları sayılmır; şəhər parkları və bağlar sayılmır.
Odgovori: Qızılağac 🚀; Lagodexi; Tuşeti; Vaşlovani 🚀; Kolxeti; Zaqatala; Xosrov meşə qoruğu; Şikahoq; Kintrişi; Pşav-Xevsureti

### K0502_01 – Adını çək Avropada həftə sonu qısa səfər üçün region sakinlərinin tez-tez seçdiyi şəhəri.
Granice: Yalnız Avropadakı şəhərlər sayılır; ölkə adları, Cənubi Qafqaz şəhərləri (Bakı, Tiflis, İrəvan) və Türkiyə şəhərləri sayılmır.
Odgovori: Paris; London; Roma; Barselona; Praqa; Vyana; Berlin; Amsterdam; Budapeşt; Venesiya; Moskva; Milan; Madrid; Sankt-Peterburq; Kiyev; Varşava; Münhen; Florensiya; Afina; Lissabon; Brüssel; Kopenhagen; Stokholm; Dublin; Edinburq; Riqa; Tallin 🚀; Vilnüs; Krakov; Zaqreb; Dubrovnik 🚀; Sevilya; Nitsa; Porto

### K0601_01 – Adını çək bağçada və ya tarlada əllə işlədilən alətin adını.
Granice: Yalnız əllə işlədilən bağça və ya tarla alətləri; motorlu alətlər (benzinli ot biçən, motokultivator, elektrik budama alətləri) sayılmır.
Odgovori: Bel; Çapa; Oraq; Dırmıq; Külüng; Qayçı; Dəryaz 🚀; Əl mişarı; Çəngəl 🚀; Əl beli; Peyvənd bıçağı; Uzun budama qayçısı

### K0602_01 – Adını çək kənd təsərrüfatında istifadə olunan maşını.
Granice: Traktor, kombayn və tarlada, fermada işləyən texnika sayılır; əl alətləri (bel, oraq, əl bıçağı) sayılmır.
Odgovori: traktor; kombayn; kotan; biçən maşın; pulverizator; səpin maşını; motokultivator; pres; xırman maşını; suvarma qurğusu; damperli avtomobil; peyin yayan maşın; süd sağan aparat 🚀; dron 🚀

### K0602_02 – Adını çək evi təmizləmək üçün əl və ya elektrik ləvazimatını.
Granice: Ev təmizliyi üçün alətlər və cihazlar (süpürgə, silgi, tozsoran və s.) sayılır; kimyəvi təmizləyici vasitələr sayılmır.
Sumnjivo: preklapanje 0.42
Odgovori: süpürgə; döşəmə silgisi; tozsoran; süngər; fırça; əl süpürgəsi; buxarlı təmizləyici; pəncərə silgisi; robot-süpürgə 🚀; zibil kürəyi; xalça təmizləyici; yapışqanlı rulon 🚀

### K0603_01 – Adını çək damı və ya binanın xarici divarını örtmək üçün istifadə olunan materialı.
Granice: Yalnız dam və ya xarici divar üzünü örtən materiallar (kirəmit, suvaq, plitka və s.); daşıyıcı konstruksiya materialları (kərpic, beton, bloklar, karkas) sayılmır.
Odgovori: Kirəmit; Suvaq; Şifer; Sac; Plitka; Boya; Metlaxa 🚀; Plastik panel 🚀; Ruberoid; Mərmər; Tuf; Saman; Şindel; Gont; Qranit

### K0604_01 – Adını çək qapı və ya pəncərəyə taxılan bir hissəni.
Granice: Qapı və ya pəncərənin açılıb-bağlanmasını, bərkidilməsini və ya təhlükəsizliyini təmin edən metal və ya plastik hissə. Qapı və pəncərənin özü, şüşə və divar əşyaları sayılmır.
Odgovori: Menteşə; Kilid; Tutacaq; Sürgü; Qapı gözü 🚀; Qapı dayağı; Qapı yaxınlaşdırıcısı 🚀; Kilid silindri; Təhlükəsizlik zənciri; Conta

### K0605_01 – Adını çək binanın konstruktiv hissəsini və ya elementini.
Granice: Binanın quruluşuna aid hissə və ya element (dam, divar, tir, döşəmə, pəncərə və s.); tikinti maşını və alətləri sayılmır.
Odgovori: Dam; Divar; Tir; Döşəmə; Tavan; Pəncərə; Qapı; Sütun; Bünövrə; Pilləkən; Balkon; Çardaq; Çatı; Parapet; Baca 🚀; Eyvan 🚀

### K0605_02 – Adını çək Qafqazda tanınan böyük yol və ya mühəndis qurğusunu.
Granice: Körpü, tunel, bənd, estakada, yol kimi böyük qurğular; kiçik detallar və tikinti maşınları sayılmır.
Odgovori: Körpü; Tunel; Bənd; Avtomobil yolu; Estakada; Viaduk; Kanal; Yeraltı keçid; Dalğaqıran 🚀; Kəhriz 🚀

### K0606_01 – Adını çək otaqları bəzəyən parça əşyasını.
Granice: Yalnız ev interyerində istifadə olunan parça bəzək (pərdə, xalça, yastıq və s.); geyim, yataq dəsti və yorğan sayılmır.
Odgovori: Pərdə; Xalça; Yastıq; Tül; Süfrə örtüyü; Kilim; Palaz 🚀; Qobelen 🚀; Divan örtüyü; Kreslo örtüyü; Portyer

### K0606_02 – Adını çək otağın divarını örtən və ya bəzəyən materialı.
Granice: Divarın üzərinə qoyulan örtük, suvaq, boya və ya bəzək; pərdə, qobelen kimi parça əşyalar və döşəmə örtükləri sayılmır.
Odgovori: Boya; Oboy; Suvaq; Kafel; Şpaklyovka; Mozaika; Freska 🚀; Panel; Dekorativ daş 🚀; Dekorativ suvaq; Divar rəsmi

### K0701_01 – Adlandırın evə təmir və ya quraşdırma üçün gələn usta peşəsini.
Granice: Yalnız peşə adı, evə gəlib təmir və ya quraşdırma edən ustalar sayılır; mağaza satıcıları, kuryerlər və zavod işçiləri sayılmır.
Odgovori: Santexnik; Elektrik; Kilidçi; Dülgər; Boyaqçı; Kondisioner ustası; Qaz ustası; Məişət texnikası ustası; Kafelçi; Suvaqçı; Mebel ustası; Pəncərəçi; Antenaçı; Mühafizə sistemi ustası; Damçı; Peççi 🚀; Bacatəmizləyən 🚀

### K0702_02 – Adını çək adi, hamının bildiyi xəstəliyi.
Granice: Geniş yayılmış, tanınmış xəstəliklər. Simptomlar (öskürək, baş ağrısı) və ekspert sindromları sayılmır.
Odgovori: soyuqdəymə; qrip; angina; sətəlcəm; bronxit; astma; şəkərli diabet; hipertoniya; qastrit; mədə xorası; hepatit; otit; sinüzit; faringit 🚀; konyunktivit; sistit; miqren; anemiya; osteoxondroz; bəvasir; varikoz; kariyes; qızılca; suçiçəyi; allergiya; dermatit; ekzema; artrit; osteoporoz; kolit; insult; infarkt; xərçəng; qurdlar 🚀

### K0703_01 – Adını çək köhnə peşəni ki, keçmişdə geniş yayılmışdı, indi isə nadirdir və ya tamamilə itib.
Granice: Sayılır peşələr, ki, keçmişdə Qafqazda geniş yayılmışdı və indi nadirdir və ya yox olub. Müasir peşələr (məsələn, sürücü, proqramçı) sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Səqqa 🚀; Car çəkən; Sərraf; Fənərçi; Mirzə 🚀; Dəyirmançı; Buzçu

### K0703_02 – Adını çək sənəti ki, onda parça, geyim, xalça və ya keçə hazırlayır və ya təmir edirlər.
Granice: Sənətlər, ki, parça, geyim, xalça, corab, papaq, keçə və ya tikiş ilə bağlıdır. Ayaqqabı, dəri, ağac və metal sənətləri sayılmır.
Odgovori: Toxucu; Xalçaçı; Dərzi; Papaqçı; Keçəçi 🚀; Kürkçü; İpəkçi; Yorğançı 🚀; Corabçı; Naxışçı

### K0705_01 – Adını çək şirkətdəki şöbəni və ya vəzifəni.
Granice: Şirkət daxilində şöbə və ya vəzifə (məsələn, kadrlar, marketinq, direktor). Mühasibat və maliyyə peşələri sayılmır; şirkətdən kənar peşələr və ofis əşyaları sayılmır.
Odgovori: İnsan resursları (HR); Marketinq; Satış şöbəsi; Direktor; Menecer; Katib; Mühəndis; İT şöbəsi; Müştəri xidməti; Dizayner; Hüquq şöbəsi; Logistika şöbəsi; Sədr 🚀; Təsərrüfat şöbəsi 🚀

### K0705_02 – Adını çək şirkətlərin və adamların iş münasibətlərində istifadə etdiyi rəsmi sənədi.
Granice: Biznesdə və ya iş işlərində istifadə olunan sənəd (məsələn, qaimə, müqavilə). Pasport, şəxsiyyət vəsiqəsi və doğum haqqında şəhadətnamə kimi dövlət şəxsiyyət sənədləri sayılmır; ofis əşyaları sayılmır.
Odgovori: Qaimə; Müqavilə; Qəbz; Ərizə; Sifariş; Təklif; Əmək müqaviləsi; CV; Hesabat; Çek; Ticarət lisenziyası; Şirkət nizamnaməsi; Sertifikat; Ödəniş tapşırığı; Etibarnamə 🚀; Təhvil-təslim aktı 🚀

### K0706_01 – Adını çək kompüterin və ya telefonun hissəsini və ya cihazını.
Granice: Kompüterin, noutbukun və ya telefonun fiziki hissəsi və ya qurğusu; proqram və marka adları sayılmır.
Odgovori: Klaviatura; Monitor; Siçan; Prosessor; Operativ yaddaş; Sərt disk; SSD; Anakart; Videokart; Batareya; Ekran; Kamera; Hoparlör; Mikrofon; Qulaqlıq; Printer; Skaner; Router; Modem; Adapter; SIM-kart; Soyuducu (ventilyator); Termopasta 🚀; Qida bloku 🚀

### K0706_02 – Adını çək kompüter faylının növünü və ya fayl uzantısını.
Granice: Fayl növü və ya fayl uzantısı (məsələn, .pdf); proqram adları sayılmır.
Odgovori: PDF; TXT; DOCX; XLSX; PPTX; JPG; PNG; GIF; MP3; MP4; AVI; MKV; WAV; ZIP; RAR; 7Z; EXE; HTML; CSV; SVG; ISO 🚀; PSD 🚀

### K0801_01 – Sadalayın Qafqazda sobada və ya tandırda bişirilən və ya qovurulan hazır yeməkləri
Granice: Yalnız hazır yeməklər və şirniyyatlar; tək tərkib (un, pendir, ət) və qaynadılan yeməklər sayılmır
Sumnjivo: malo odgovora (9)
Odgovori: Pakhlava; Lahmacun; Piroq; Xaçapuri; Tandır kababı; Şəkərbura; Qapama 🚀; Gata; Kükü 🚀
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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\pregled\izlaz_01.json** (alat Write, ništa drugo ne pisati):

```json
{"izbaci": {"<id>": "<kratki razlog>"},
 "odgovori_van": {"<id>": ["<naziv>", "…"]},
 "rakete": {"<id>": ["<naziv>", "<naziv>"]}}
```


## Pitanja

### K0103_02 – Sadalayın Qafqazda adında müqəddəs şəxsin adı (məsələn Stepan, Nino, Pir, Bibi) olan şəhər və kəndləri.
Granice: Adında müqəddəs şəxsin adı olan yaşayış məntəqəsi sayılır; kilsə, monastır, küçə və ya məhəllə adları sayılmır.
Sumnjivo: malo odgovora (5)
Odgovori: Stepantsminda; Ninotsminda; Pirallahı 🚀; Bibiheybət 🚀; Pirşağı

### K0103_03 – Sadalayın Qafqazda adı «yeni» mənasını verən şəhər, kənd və ya rayon adlarını.
Granice: Adı azərbaycanca «yeni», gürcücə «axali» və ya ermənicə «nor» sözü ilə başlayan yaşayış məntəqəsi və ya rayon sayılır; küçə və ya ünvan adları sayılmır.
Sumnjivo: malo odgovora (6)
Odgovori: Akhaltsikhe; Akhalkalaki; Akhalgori 🚀; Yeni Suraxanı; Yenikənd; Nor Nork 🚀

### K0104_01 – Adını çək Ermənistan, Azərbaycan və ya Gürcüstanın ərazisindəki məşhur və ya ən yüksək dağ zirvəsini.
Granice: Yalnız tək zirvə sayılır; dağ silsilələri, massivlər və dağ bölgələri sayılmır. Qonşu ölkələrdəki (məsələn, Rusiya və Türkiyə) zirvələr sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Kazbek; Şxara; Tetnuldi; Uşba 🚀; Aragats; Bazardüzü 🚀; Şahdağ

### K0104_02 – Adını çək Qafqazın tarixi bölgəsini və ya əyalətini.
Granice: Yalnız ənənəvi, tarixən məlum olan adlı bölgələr və əyalətlər sayılır; ölkələrin özləri və yalnız yeni inzibati vahidlər sayılmır.
Sumnjivo: preklapanje 0.31
Odgovori: Kaxeti; Svanetiya; Qarabağ; İmeretiya; Kartli; Acarıstan; Samtsxe; Racha 🚀; Quriya; Samegrelo; Sünik; Lori; Tavuş; Şirvan; Muğan; Talış 🚀

### K0104_03 – Adını çək Qafqazda (Ermənistan, Azərbaycan və ya Gürcüstan) rəsmi olaraq qorunan milli parkı.
Granice: Yalnız rəsmi milli park sayılır; təbiət qoruqları (zapovednik), təbii rezervlər, meşə təsərrüfatı ərazilər və şəhər parkları sayılmır.
Odgovori: Borjomi-Xaraqauli; Kazbegi; Tusheti; Vaşlovani 🚀; Lagodexi; Algeti 🚀; Mtirala; Dilican; Sevan; Arevik; Hirkan; Göygöl; Şahdağ Milli Parkı

### K0105_01 – Adını çək qış idman turizmi üçün məşhur xizək və ya qar kurortunu.
Granice: Xizək, snoubord və qar idmanı üçün tanınmış dağ kurortları (Qafqazın üç ölkəsində). Yalnız qış turizminə yönəlmiş yerlər; yay istirahət yerləri və ümumi dağ kəndləri sayılmır.
Sumnjivo: malo odgovora (6)
Odgovori: Gudauri; Şahdağ; Bakuriani; Tsaghkadzor; Tufandağ 🚀; Hatsvali 🚀

### K0105_02 – Adını çək Qara dəniz və ya Xəzər sahilində yay istirahəti üçün məşhur çimərlik şəhərini və ya kurortunu.
Granice: Çimərlik və yay tətili üçün tanınmış sahil şəhəri və ya kurort. Yalnız dəniz sahilində olan yerlər; dağ kurortları və termal kurortlar sayılmır.
Odgovori: Batumi; Kobuləti; Mərdəkan; Nabran; Anaklia; Ureki 🚀; Qonio; Kvariati; Şıxov; Grigoleti 🚀

### K0105_03 – Adını çək Qara dəniz və ya Xəzər sahilində olan kiçik balıqçı və ya liman qəsəbəsini.
Granice: Kiçik sahil qəsəbə və ya balıqçı limanı. Böyük şəhərlər (Batumi, Bakı, Poti, Lənkəran və s.) sayılmır; yalnız dənizə birbaşa çıxışı olan yerlər.
Sumnjivo: malo odgovora (6)
Odgovori: Kulevi 🚀; Siyəzən 🚀; Astara; Neftçala; Anaklia; Sarpi

### K0202_01 – Adını çək Qafqazda dağlarda yerləşən və turistlərə tanış olan kəndi.
Granice: Yalnız kənd sayılır (şəhər, qəsəbə və kurort şəhərləri istisna); kəndin dağlıq ərazidə olması vacibdir.
Sumnjivo: malo odgovora (8)
Odgovori: Uşquli; Xınalıq 🚀; Lahıc 🚀; Qudauri; Omalo; Şatili; Gergeti; Tatev

### K0203_01 – Name Avropadan kənar bir ölkənin paytaxtını.
Granice: Ölkə Avropada olmamalıdır; Türkiyə, Rusiya və Cənubi Qafqaz ölkələri (Ermənistan, Azərbaycan, Gürcüstan) sayılmır; yalnız rəsmi paytaxt sayılır.
Odgovori: Vaşinqton; Pekin; Tokio; Qahirə; Yeni Dehli; Ottava 🚀; Kanberra 🚀; Tehran; Bağdad; Riyad; Seul; Banqkok; Hanoy; Cakarta; Manila; Abuca; Nayrobi; Addis-Əbəba; Meksiko; Buenos-Ayres; Braziliya; Lima; Santyaqo; Boqota; Havana; Əlcəzair; Tunis; Rabat; Tripoli; Doha; Əbu-Dabi; Kuveyt; Əmman; Beyrut; Dəməşq; Kabil; İslamabad; Dəkkə; Katmandu; Kolombo; Ulan-Bator; Astana; Daşkənd; Bişkek; Düşənbə; Aşqabad; Kuala-Lumpur; Pnom-Pen; Vyentyan; Pretoriya; Vellinqton; Maskat; Sana

### K0301_01 – Name yol nişanı və ya yol işarəsi (sürücülərin yollarda gördüyü hər hansı nişan və ya yol xətti), onun mənasına və ya adına görə.
Granice: Sayılır: yol nişanları (üçbucaq, dairə, kvadrat formalı) və yol xətləri. Sayılmır: svetofor işıqları, yol adları və marşrut nömrələri.
Odgovori: Dayan; Yol ver; Piyada keçidi; Sürət həddi; Dəmiryol keçidi; Park yeri; Hərəkət qadağandır; Dönmək qadağandır; Mərkəz xətti; Dalğalı yol 🚀; Yol işləri; Qalxan və enən yol 🚀; Heyvanlar keçə bilər

### K0302_01 – Adını çək qatarın vaqonunun və ya lokomotivinin hissəsini və ya avadanlığını.
Granice: Vaqonun və ya lokomotivin istənilən hissəsi, içəridə və ya xaricdə; stansiyanın relsləri, platformaları və binaları sayılmır.
Odgovori: Pəncərə; Qapı; Oturacaq; Təkər; Kupe; Koridor; Tualet; Tormoz; Əl tutacağı; Pantoqraf; Bufer; Sürücü kabinəsi; Körük 🚀; Bogi 🚀

### K0303_01 – Deyin avtomobil markası
Granice: Sərnişin avtomobillərinin markaları, Avropada satılan və ya orada istehsal olunan; yük maşınları və motosikletlər sayılmır
Odgovori: Toyota; Volkswagen; Mercedes-Benz; BMW; Audi; Renault; Peugeot; Citroën; Skoda; Hyundai; Kia; Ford; Opel; Fiat; Lada; Dacia; Seat; Volvo; Nissan; Honda; Mazda; Suzuki; Mitsubishi; Subaru; Lexus; Tesla; Porsche; Ferrari; Lamborghini; Bugatti 🚀; Smart 🚀; Jeep; Land Rover; Jaguar; Mini; Alfa Romeo; Maserati; Chery; BYD

### K0303_02 – Deyin yol hərəkəti qaydası pozuntusu
Granice: Sürücünün cərimə və ya saxlanılma ilə nəticələnə biləcək səhvi; yol-nəqliyyat qəzası özü və texniki nasazlıq (yalnız nəzarətsiz keçən hal) sayılmır
Odgovori: Sürət həddini aşmaq; Qırmızı işıqda keçmək; Sərxoş halda sürmək; Sürücülük vəsiqəsiz sürmək; Kəmər taxmadan sürmək; Sürücülük zamanı telefonla danışmaq; Yanlış yerdə park etmək; Piyada keçidində piyadaya yol verməmək; Qadağan olunmuş zolaqla getmək; Əks istiqamətdə sürmək; Dönmə işarəsi vermədən dönmək; Qadağan işarəsi altında ötmək; Texniki baxışı olmayan avtomobillə sürmək; Sürüşmə zolağında ötmək; Yol nişanı olmayan yerdə ötmək 🚀; Yolda yavaş getmək və minimum sürət pozmaq 🚀

### K0304_01 – Adını çək Gürcüstana, Ermənistana və ya Azərbaycana uçuş həyata keçirən aviaşirkəti.
Granice: Aviaşirkət sayılır, əgər Gürcüstan, Ermənistan və ya Azərbaycana (və ya bu ölkələr daxilində) müntəzəm reyslər həyata keçirirsə; aşağı qiymətli aviaşirkətlər də daxildir. Hava limanları və təyyarə istehsalçıları sayılmır.
Odgovori: AZAL; Türk Hava Yolları; Aeroflot; Qatar Airways; Emirates; Lufthansa; Pegasus Airlines; Wizz Air; flydubai; FlyOne Armenia 🚀; Georgian Airways 🚀

### K0305_01 – Adını çək ictimai nəqliyyatda (avtobus, tramvay, metro) sərnişinin sürüş zamanı adətən etdiyi işi.
Granice: Yalnız sərnişinin özünün sürüş zamanı etdiyi adi fəaliyyət. Bilet, stansiya, sürücünün işi və nəqliyyat vasitəsinin adı sayılmır.
Odgovori: Oturmaq; Telefonla danışmaq; Telefonda mesaj yazmaq; Qulaqlıqla musiqi dinləmək; Pəncərədən çöldəki mənzərəyə baxmaq; Kitab və ya qəzet oxumaq; Yuxulamaq; Dayanacaq düyməsinə basmaq; Yaşlıya və ya hamilə qadına yer vermək; Qapıya yaxınlaşmaq; Dayaqdan və ya tutacaqdan tutunmaq; Sərnişinlə söhbət etmək; Çantanı dizinin üstünə qoymaq; Qəlyanaltı yemək; Günəbaxan və ya qoz çərəzi çəkmək 🚀; Metroda ifaçıya musiqi dinləmək 🚀

### K0306_01 – Adını çək gəminin hər hansı bir hissəsini – içəridə və ya xaricdə olan.
Granice: Gəminin istənilən hissəsi (içəridə və ya xaricdə) sayılır; gəmi növləri, şirkətlər və ümumi sözlər (məsələn „gəmi“, „üzmək“) sayılmır.
Odgovori: göyərtə; sükan; gövdə; burun; arxa; mast; lövbər; bort; vint; ambar; kayut; baca; kapitan körpüsü; lyuk; trap; bayraq dirəyi; sükan çarxı; gəmi dibi; kil 🚀; illüminator 🚀

### K0401_02 – Adını çək Qafqazda bənd ilə yaradılmış süni su anbarını və ya gölü.
Granice: Yalnız bənd ilə yaradılmış süni su anbarları və göllər; təbii göllər sayılmır.
Sumnjivo: malo odgovora (7)
Odgovori: Mingəçevir su anbarı; Tbilisi dənizi 🚀; Şəmkir su anbarı; Enguri su anbarı; Yerevan su anbarı; Jinvali su anbarı; Sarsang su anbarı 🚀

### K0402_02 – Adını çək: Qafqazda turistlərin getdiyi təbii dərə, kanyon və ya mağara
Granice: Sayılır təbii dərələr, kanyonlar və təbii mağaralar. Süni tunellər, mədənlər və qayaya oyulmuş qədim məbəd-şəhərlər (məs. Vardzia, Xndzoresk) sayılmır.
Odgovori: Dariali dərəsi; Martvili kanyonu; Okatse kanyonu; Debed kanyonu; Sataplia mağarası; Prometey mağarası; Areni mağarası; Dəşbaşi kanyonu; Vorotan dərəsi; Azat dərəsi; Kruber mağarası 🚀; Azıx mağarası 🚀

### K0404_01 – Adını çək Qafqazda vadini və ya çay dərəsini.
Granice: Yalnız adı olan vadi və ya çay dərəsi; bütöv regionlar və dağ silsilələri sayılmır.
Odgovori: Kür vadisi; Araz vadisi; Alazan vadisi; Borjomi dərəsi; Ararat vadisi; Rion vadisi; Aragvi vadisi; Debed dərəsi 🚀; Pankisi dərəsi 🚀; Hrazdan dərəsi; Arpa vadisi
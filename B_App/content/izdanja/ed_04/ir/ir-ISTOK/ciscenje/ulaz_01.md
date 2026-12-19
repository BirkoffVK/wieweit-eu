# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga ISTOK

Igra: Interrail liga ISTOK – igrači iz regije (AZ, GE, AM); odgovori na azerbajdžanskom. Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na azerbajdžanskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0104_01 – Adını çək Ermənistan, Azərbaycan və ya Gürcüstanın ərazisindəki məşhur və ya ən yüksək dağ zirvəsini.
Granice: Yalnız tək zirvə sayılır; dağ silsilələri, massivlər və dağ bölgələri sayılmır. Qonşu ölkələrdəki (məsələn, Rusiya və Türkiyə) zirvələr sayılmır.
Osnovni popis: Kazbek; Şxara; Tetnuldi; Uşba; Aragats; Bazardüzü; Şahdağ
Novi:
1. Cəngi-Tau (Janga; Cənqi)
2. Tebulosmta (Tebulo)
3. Ailama
4. Qistola (Gistola)
5. Şota Rustaveli zirvəsi (Rustaveli zirvəsi)
6. Xustup (Khustup)
7. Azhdahak (Əjdahak; Ajdahak)
8. Smbataser
9. Qapıcıx (Kaputjugh)
10. Murovdağ (Murov)
11. Kəpəz (Kapaz)
12. Qutan
13. Babadağ

### K0104_02 – Adını çək Qafqazın tarixi bölgəsini və ya əyalətini.
Granice: Yalnız ənənəvi, tarixən məlum olan adlı bölgələr və əyalətlər sayılır; ölkələrin özləri və yalnız yeni inzibati vahidlər sayılmır.
Osnovni popis: Kaxeti; Svanetiya; Qarabağ; İmeretiya; Kartli; Acarıstan; Samtsxe; Racha; Quriya; Samegrelo; Sünik; Lori; Tavuş; Şirvan; Muğan; Talış
Novi:
1. Xevsureti (Xevsurətiya)
2. Pşavi
3. Tuşeti (Tuşetiya)
4. Cavaxeti (Cavaxetiya)
5. Meskheti (Meshetiya)
6. Aşağı Kartli (Kvemo Kartli)
7. Şida Kartli (Daxili Kartli)
8. Abxaziya
9. Cənubi Osetiya (Samaçablo)
10. Naxçıvan
11. Şəki
12. Qazax
13. Arran
14. Vayots Dzor (Vayots-Dzor)
15. Gegharkunik (Gegharquniq)
16. Şirak
17. Utik
18. Kolxida
19. İberiya
20. Qafqaz Albaniyası (Albaniya)
21. Mtiuleti
22. Leçxumi (Lechxumi)
23. Tao-Klarceti (Klarceti)
24. Yuxarı Qarabağ (Dağlıq Qarabağ)
25. Qəbələ
26. Quba

### K0104_03 – Adını çək Qafqazda (Ermənistan, Azərbaycan və ya Gürcüstan) rəsmi olaraq qorunan milli parkı.
Granice: Yalnız rəsmi milli park sayılır; təbiət qoruqları (zapovednik), təbii rezervlər, meşə təsərrüfatı ərazilər və şəhər parkları sayılmır.
Osnovni popis: Borjomi-Xaraqauli; Kazbegi; Tusheti; Vaşlovani; Lagodexi; Algeti; Mtirala; Dilican; Sevan; Arevik; Hirkan; Göygöl; Şahdağ Milli Parkı
Novi:
1. Kolxeti (Kolxida)
2. Cavaxeti (Javakheti)
3. Maçaxela (Machakhela)
4. Tbilisi Milli Parkı (Tbilisi parkı)
5. Arpi gölü (Arpi)
6. Ağgöl (Aggöl)
7. Ordubad
8. Şirvan
9. Qobustan
10. Samur-Yalama (Samur Yalama)
11. Abşeron
12. Altıağac

### K0105_01 – Adını çək qış idman turizmi üçün məşhur xizək və ya qar kurortunu.
Granice: Xizək, snoubord və qar idmanı üçün tanınmış dağ kurortları (Qafqazın üç ölkəsində). Yalnız qış turizminə yönəlmiş yerlər; yay istirahət yerləri və ümumi dağ kəndləri sayılmır.
Osnovni popis: Gudauri; Şahdağ; Bakuriani; Tsaghkadzor; Tufandağ; Hatsvali
Novi:
1. Goderdzi (Qoderdzi)
2. Tetnuldi (Mestia-Tetnuldi)
3. Mestia (Mestiya)
4. Didveli
5. Kokhta-Mitarbi (Kokhta)
6. Cermuk (Jermuk)

### K0105_02 – Adını çək Qara dəniz və ya Xəzər sahilində yay istirahəti üçün məşhur çimərlik şəhərini və ya kurortunu.
Granice: Çimərlik və yay tətili üçün tanınmış sahil şəhəri və ya kurort. Yalnız dəniz sahilində olan yerlər; dağ kurortları və termal kurortlar sayılmır.
Osnovni popis: Batumi; Kobuləti; Mərdəkan; Nabran; Anaklia; Ureki; Qonio; Kvariati; Şıxov; Grigoleti
Novi:
1. Bilgəh
2. Şüvəlan
3. Zağulba (Zaqulba)
4. Buzovna
5. Novxanı
6. Pirşağı
7. Amburan
8. Türkan
9. Lənkəran
10. Astara
11. Çakvi (Chakvi)
12. Maxinciauri (Makhinjauri)
13. Şekvetili (Shekvetili)
14. Supsa
15. Soxumi (Sukhumi)
16. Qaqra (Gagra)
17. Pitsunda (Pitsunda)
18. Yeni Afon (Novı Afon)
19. Poti
20. Sarpi

### K0105_03 – Adını çək Qara dəniz və ya Xəzər sahilində olan kiçik balıqçı və ya liman qəsəbəsini.
Granice: Kiçik sahil qəsəbə və ya balıqçı limanı. Böyük şəhərlər (Batumi, Bakı, Poti, Lənkəran və s.) sayılmır; yalnız dənizə birbaşa çıxışı olan yerlər.
Osnovni popis: Kulevi; Astara; Neftçala; Anaklia; Sarpi
Novi:
1. Supsa
2. Ələt (Alat)
3. Pirallahı
4. Şüvəlan
5. Maxinciauri
6. Çakvi
7. Şekvetili
8. Qonio
9. Kvariati
10. Zağulba

### K0202_01 – Adını çək Qafqazda dağlarda yerləşən və turistlərə tanış olan kəndi.
Granice: Yalnız kənd sayılır (şəhər, qəsəbə və kurort şəhərləri istisna); kəndin dağlıq ərazidə olması vacibdir.
Osnovni popis: Uşquli; Xınalıq; Lahıc; Omalo; Şatili; Gergeti; Tatev
Novi:
1. Cuta (Juta)
2. Adişi (Adishi)
3. Dartlo
4. Diklo
5. Mulaxi (Mulakhi)
6. Çajaşi (Chazhashi)
7. İpari (Ipari)
8. Qrız (Griz)
9. Laza
10. Buduq (Budug)
11. İlisu
12. Kiş (Kish)
13. Nic
14. Xndzoresk (Khndzoresk)
15. Areni
16. Yeqeqis (Yeghegis)
17. Halidzor
18. Gndevaz
19. Mutso

### K0203_01 – Adını çək Avropadan kənar bir ölkənin paytaxtını.
Granice: Ölkə Avropada olmamalıdır; Türkiyə, Rusiya və Cənubi Qafqaz ölkələri (Ermənistan, Azərbaycan, Gürcüstan) sayılmır; yalnız rəsmi paytaxt sayılır.
Osnovni popis: Vaşinqton; Pekin; Tokio; Qahirə; Yeni Dehli; Ottava; Kanberra; Tehran; Bağdad; Riyad; Seul; Banqkok; Hanoy; Cakarta; Manila; Abuca; Nayrobi; Addis-Əbəba; Meksiko; Buenos-Ayres; Braziliya; Lima; Santyaqo; Boqota; Havana; Əlcəzair; Tunis; Rabat; Tripoli; Doha; Əbu-Dabi; Kuveyt; Əmman; Beyrut; Dəməşq; Kabil; İslamabad; Dəkkə; Katmandu; Kolombo; Ulan-Bator; Astana; Daşkənd; Bişkek; Düşənbə; Aşqabad; Kuala-Lumpur; Pnom-Pen; Vyentyan; Pretoriya; Vellinqton; Maskat; Sana
Novi:
1. Kinşasa
2. Luanda
3. Lusaka
4. Harare
5. Qabarone (Gaborone)
6. Vindhuk (Windhuk)
7. Dakar
8. Akkra (Accra)
9. Yamusukro
10. Kampala
11. Dodoma
12. Kiqali
13. Maputo
14. Antananarivo
15. Port-Luis
16. Karakas
17. Montevideo
18. Asunsion
19. Sukre (La-Pas)
20. Kito
21. Corctaun (Georgetown)
22. Paramaribo
23. Panama
24. San-Xose
25. Managua
26. Tequsiqalpa
27. San-Salvador
28. Qvatemala
29. Kingston
30. Port-o-Prens
31. Santo-Domiqo
32. Nassau
33. Bandar Seri Begavan
34. Dili
35. Neypyido (Naypyidaw)
36. Pxenyan
37. Port-Moresbi
38. Suva
39. Mogadişu
40. Cibuti
41. Asmara
42. Xartum
43. Juba
44. Nciamena
45. Niamey
46. Bamako
47. Uaqadugu
48. Konakri
49. Frittaun
50. Monrovia
51. Lome
52. Porto-Novo
53. Librevil (Libreville)
54. Brazzavil
55. Yaunde
56. Bangi
57. Malabo
58. Timpu (Thimphu)
59. Male
60. Port-Vila
61. Apia
62. Nuku-Alofa
63. Manama

### K0301_01 – Adını çək yol nişanı və ya yol işarəsi (sürücülərin yollarda gördüyü hər hansı nişan və ya yol xətti), onun mənasına və ya adına görə.
Granice: Sayılır: yol nişanları (üçbucaq, dairə, kvadrat formalı) və yol xətləri. Sayılmır: svetofor işıqları, yol adları və marşrut nömrələri.
Osnovni popis: Dayan; Yol ver; Piyada keçidi; Sürət həddi; Dəmiryol keçidi; Park yeri; Hərəkət qadağandır; Dönmək qadağandır; Mərkəz xətti; Dalğalı yol; Yol işləri; Qalxan və enən yol; Heyvanlar keçə bilər
Novi:
1. Əsas yol
2. Ötmə qadağandır (Ötmək qadağandır)
3. Dayanmaq qadağandır
4. Park etmək qadağandır
5. Birtərəfli hərəkət
6. Dövrə hərəkəti
7. Təhlükəli döngə
8. Sürüşkən yol
9. Piyada yolu
10. Velosiped yolu
11. Avtomagistral
12. Yaşayış məntəqəsi
13. Dayanacaq
14. Ensiz yol
15. Uşaqlar
16. Qarşıdan gələn nəqliyyata üstünlük
17. Cüt davamlı xətt
18. Dayanma xətti
19. Dağ tökülməsi
20. Svetoforla tənzimləmə
21. Minimum sürət
22. Yük maşınları üçün qadağan

### K0302_01 – Adını çək qatarın vaqonunun və ya lokomotivinin hissəsini və ya avadanlığını.
Granice: Vaqonun və ya lokomotivin istənilən hissəsi, içəridə və ya xaricdə; stansiyanın relsləri, platformaları və binaları sayılmır.
Osnovni popis: Pəncərə; Qapı; Oturacaq; Təkər; Kupe; Koridor; Tualet; Tormoz; Əl tutacağı; Pantoqraf; Bufer; Sürücü kabinəsi; Körük; Bogi
Novi:
1. Avtobirləşdirici (Birləşdirici qurğu)
2. Tormoz sistemi
3. Elektrik mühərriki
4. Dizel mühərriki
5. Kompressor
6. Akkumulyator
7. Fənər (Proyektor)
8. İdarəetmə pultu (Sürücü pultu)
9. Sürət ölçən (Spidometr)
10. Düdük (Siqnal)
11. Qum qutusu
12. Təkər cütü (Oxlu təkər)
13. Bagaj rəfi
14. Stol (Masa)
15. Pilləkən
16. Tambur
17. Siqnal zənci (Təcili dayanma kranı)
18. Samovar (Titan)
19. Kupe qapısı
20. Yataq rəfi (Rəf)
21. Kondisioner
22. İsitmə sistemi
23. Transformator
24. Lampa
25. Pərdə
26. Vestibül

### K0303_01 – Adını çək avtomobil markası
Granice: Sərnişin avtomobillərinin markaları, Avropada satılan və ya orada istehsal olunan; yük maşınları və motosikletlər sayılmır
Osnovni popis: Toyota; Volkswagen; Mercedes-Benz; BMW; Audi; Renault; Peugeot; Citroën; Skoda; Hyundai; Kia; Ford; Opel; Fiat; Lada; Dacia; Seat; Volvo; Nissan; Honda; Mazda; Suzuki; Mitsubishi; Subaru; Lexus; Tesla; Porsche; Ferrari; Lamborghini; Bugatti; Smart; Jeep; Land Rover; Jaguar; Mini; Alfa Romeo; Maserati; Chery; BYD
Novi:
1. Chevrolet (Şevrole)
2. Daewoo (Deu)
3. Ravon
4. Lifan
5. Geely
6. Great Wall
7. Haval
8. Changan
9. JAC
10. Dongfeng
11. FAW
12. MG
13. SsangYong
14. Infiniti
15. Acura
16. Cadillac
17. Chrysler
18. Dodge
19. Buick
20. Lincoln
21. Hummer
22. GMC
23. Saab
24. Cupra
25. DS
26. Lancia
27. Aston Martin
28. Bentley
29. Rolls-Royce
30. McLaren
31. Pagani
32. Koenigsegg
33. Moskvich
34. UAZ
35. Niva
36. GAZ (Volga)
37. Proton
38. Tata
39. Mahindra
40. Isuzu
41. Daihatsu
42. Genesis
43. Polestar
44. NIO
45. Xpeng
46. Zeekr
47. Exeed
48. Maybach
49. Datsun
50. Rover
51. Lotus
52. Alpine
53. Trabant
54. Wartburg
55. ZAZ
56. Tofaş
57. Lynk & Co

### K0303_02 – Adını çək yol hərəkəti qaydası pozuntusu
Granice: Sürücünün cərimə və ya saxlanılma ilə nəticələnə biləcək səhvi; yol-nəqliyyat qəzası özü və texniki nasazlıq (yalnız nəzarətsiz keçən hal) sayılmır
Osnovni popis: Sürət həddini aşmaq; Qırmızı işıqda keçmək; Sərxoş halda sürmək; Sürücülük vəsiqəsiz sürmək; Kəmər taxmadan sürmək; Sürücülük zamanı telefonla danışmaq; Yanlış yerdə park etmək; Piyada keçidində piyadaya yol verməmək; Qadağan olunmuş zolaqla getmək; Əks istiqamətdə sürmək; Dönmə işarəsi vermədən dönmək; Qadağan işarəsi altında ötmək; Texniki baxışı olmayan avtomobillə sürmək; Sürüşmə zolağında ötmək; Yol nişanı olmayan yerdə ötmək; Yolda yavaş getmək və minimum sürət pozmaq
Novi:
1. Yol nişanlarına əməl etməmək
2. Sürət həddini 20 km/saatdan çox aşmaq
3. Qadağan olunmuş yerdə U-dönüşü etmək
4. Piyada keçidində park etmək
5. Dayanma xəttini keçmək
6. Svetoforun sarı işığında keçmək
7. Qeydiyyat nişanı olmadan sürmək
8. Nömrə nişanını gizlətmək
9. Uşaq oturacağı olmadan uşaq daşımaq
10. Dəbilqəsiz motosiklet sürmək
11. İcbari sığortasız sürmək
12. Qəza yerindən qaçmaq
13. Dəmiryol keçidində qaydanı pozmaq
14. Tıxacda zolaq dəyişmək
15. Yük daşıma qaydalarını pozmaq
16. Qaralanmış şüşə ilə sürmək
17. Yaşayış zonasında sürət həddini aşmaq
18. Avtomobili hərəkət zolağında saxlamaq
19. Narkotik təsirli halda sürmək
20. Ötmə zamanı qarşıdan gələn zolağa çıxmaq
21. Stop xəttini keçmək

### K0304_01 – Adını çək Gürcüstana, Ermənistana və ya Azərbaycana uçuş həyata keçirən aviaşirkəti.
Granice: Aviaşirkət sayılır, əgər Gürcüstan, Ermənistan və ya Azərbaycana (və ya bu ölkələr daxilində) müntəzəm reyslər həyata keçirirsə; aşağı qiymətli aviaşirkətlər də daxildir. Hava limanları və təyyarə istehsalçıları sayılmır.
Osnovni popis: AZAL; Türk Hava Yolları; Aeroflot; Qatar Airways; Emirates; Lufthansa; Pegasus Airlines; Wizz Air; flydubai; FlyOne Armenia; Georgian Airways
Novi:
1. Buta Airways (Buta)
2. Ryanair
3. Air Arabia
4. Air Astana
5. Fly Arystan
6. Ural Airlines
7. S7 Airlines
8. Red Wings
9. Pobeda
10. Ukraine International Airlines (UIA)
11. SkyUp
12. LOT (LOT Polish Airlines)
13. Austrian Airlines
14. Air France
15. KLM
16. Aegean Airlines
17. El Al
18. Israir
19. Iran Air
20. Mahan Air
21. Etihad
22. Gulf Air
23. Jazeera Airways
24. AnadoluJet
25. Eurowings
26. Belavia
27. airBaltic (Air Baltic)
28. Myway Airlines
29. Silk Way Airlines (Silk Way West)
30. Azimuth
31. Nordwind
32. ITA Airways
33. Middle East Airlines (MEA)
34. Armenia Airlines
35. Fly Baghdad
36. SCAT

### K0305_01 – Adını çək ictimai nəqliyyatda (avtobus, tramvay, metro) sərnişinin sürüş zamanı adətən etdiyi işi.
Granice: Yalnız sərnişinin özünün sürüş zamanı etdiyi adi fəaliyyət. Bilet, stansiya, sürücünün işi və nəqliyyat vasitəsinin adı sayılmır.
Osnovni popis: Oturmaq; Telefonla danışmaq; Telefonda mesaj yazmaq; Qulaqlıqla musiqi dinləmək; Pəncərədən çöldəki mənzərəyə baxmaq; Kitab və ya qəzet oxumaq; Yuxulamaq; Dayanacaq düyməsinə basmaq; Yaşlıya və ya hamilə qadına yer vermək; Qapıya yaxınlaşmaq; Dayaqdan və ya tutacaqdan tutunmaq; Sərnişinlə söhbət etmək; Çantanı dizinin üstünə qoymaq; Qəlyanaltı yemək; Günəbaxan və ya qoz çərəzi çəkmək; Metroda ifaçıya musiqi dinləmək
Novi:
1. Telefonda videoya baxmaq (Video izləmək)
2. Sosial şəbəkələrə baxmaq
3. Oyun oynamaq
4. Şəkil çəkmək
5. Gözləmək (Növbə gözləmək)
6. Düşünmək
7. Insanlara baxmaq (Adamlara baxmaq)
8. Ayaq üstə durmaq (Dayanmaq)
9. Ayağa qalxmaq
10. Su içmək
11. Saqqız çeynəmək
12. Saata baxmaq
13. Stansiyanı izləmək (Dayanacaqları izləmək)
14. Xəbərlərə baxmaq
15. Film izləmək
16. Güzgüyə baxmaq
17. Makiyaj etmək
18. Uşağı sakitləşdirmək
19. Başqalarının söhbətinə qulaq asmaq
20. Xəritəyə baxmaq
21. Qapıda dayanmaq
22. Əşyaları yığışdırmaq
23. Tutacaqdan yapışmaq
24. Sıxışmaq

### K0306_01 – Adını çək gəminin hər hansı bir hissəsini – içəridə və ya xaricdə olan.
Granice: Gəminin istənilən hissəsi (içəridə və ya xaricdə) sayılır; gəmi növləri, şirkətlər və ümumi sözlər (məsələn „gəmi“, „üzmək“) sayılmır.
Osnovni popis: göyərtə; sükan; gövdə; burun; mast; lövbər; bort; vint; ambar; kayut; baca; kapitan körpüsü; lyuk; trap; bayraq dirəyi; sükan çarxı; gəmi dibi; kil; illüminator
Novi:
1. Şpil
2. Xilas qayığı (Qayıq)
3. Xilas dairəsi
4. Xilas jileti
5. Radar
6. Mühərrik (Motor)
7. Kıç (Gəminin arxa hissəsi)
8. Sol bort
9. Sağ bort
10. Qazanxana (Mətbəx)
11. Maşın şöbəsi (Mühərrik şöbəsi)
12. Salon
13. Restoran
14. Kapitan kayutu
15. Ballast çəni
16. Yelkən
17. Halat
18. Lövbər zənciri
19. Bağlama halatı
20. Gəmi krani
21. Su xətti
22. Qayıq göyərtəsi
23. Mühərrik otağı

### K0401_02 – Adını çək Qafqazda bənd ilə yaradılmış süni su anbarını və ya gölü.
Granice: Yalnız bənd ilə yaradılmış süni su anbarları və göllər; təbii göllər sayılmır.
Osnovni popis: Mingəçevir su anbarı; Tbilisi dənizi; Şəmkir su anbarı; Enguri su anbarı; Yerevan su anbarı; Jinvali su anbarı; Sarsang su anbarı
Novi:
1. Araz su anbarı
2. Yenikənd su anbarı
3. Xaçınçay su anbarı
4. Ağstafaçay su anbarı
5. Taxtakörpü su anbarı
6. Sioni su anbarı
7. Şaori su anbarı
8. Xrami su anbarı
9. Algeti su anbarı
10. Cəvrula su anbarı
11. Axuryan su anbarı
12. Azat su anbarı
13. Marmarik su anbarı
14. Keçut su anbarı
15. Spandaryan su anbarı
16. Tolors su anbarı
17. Aparan su anbarı
18. Mantaş su anbarı
19. Ladzanuri su anbarı

### K0402_02 – Adını çək: Qafqazda turistlərin getdiyi təbii dərə, kanyon və ya mağara
Granice: Sayılır təbii dərələr, kanyonlar və təbii mağaralar. Süni tunellər, mədənlər və qayaya oyulmuş qədim məbəd-şəhərlər (məs. Vardzia, Xndzoresk) sayılmır.
Osnovni popis: Dariali dərəsi; Martvili kanyonu; Okatse kanyonu; Debed kanyonu; Sataplia mağarası; Prometey mağarası; Areni mağarası; Dəşbaşi kanyonu; Vorotan dərəsi; Azat dərəsi; Kruber mağarası; Azıx mağarası
Novi:
1. Garni dərəsi (Daş simfoniyası)
2. Arpa dərəsi (Amağu dərəsi)
3. Mozrov mağarası
4. Sakacia mağarası (Sakajia)
5. Kumistavi mağarası
6. Tsutsxvati mağarası
7. Navenaxevi mağarası
8. Damcılı mağarası
9. Tağlar mağarası
10. Qobustan mağaraları
11. Lastiver mağarası
12. Jermuk şəlalə dərəsi (Cermuk şəlalə dərəsi)

### K0404_01 – Adını çək Qafqazda vadini və ya çay dərəsini.
Granice: Yalnız adı olan vadi və ya çay dərəsi; bütöv regionlar və dağ silsilələri sayılmır.
Osnovni popis: Kür vadisi; Araz vadisi; Alazan vadisi; Borjomi dərəsi; Ararat vadisi; Rion vadisi; Aragvi vadisi; Debed dərəsi; Pankisi dərəsi; Hrazdan dərəsi; Arpa vadisi
Novi:
1. Xram dərəsi (Xrami dərəsi)
2. Ksani vadisi
3. Liaxvi dərəsi
4. Kvirila dərəsi
5. Enguri dərəsi
6. Kodori dərəsi
7. Aqstev dərəsi
8. Voğci dərəsi
9. Kasax dərəsi
10. Axuryan dərəsi
11. Dzoraget dərəsi
12. Samur dərəsi
13. Tərtər dərəsi
14. Həkəri dərəsi
15. Ağstafaçay dərəsi
16. Qanıx-Əyriçay vadisi (Qanıx-Həftəran vadisi)
17. Mtkvari vadisi
18. Qusarçay dərəsi

### K0405_02 – Adını çək Gürcüstan, Ermənistan və ya Azərbaycanın milli park olmayan təbiət qoruğunu və ya qorunan ərazisini.
Granice: Yalnız dövlət qoruğu, təbiət qoruğu, qorunan landşaft və ya biosfer ehtiyatı adları; milli park adları sayılmır; şəhər parkları və bağlar sayılmır.
Osnovni popis: Qızılağac; Lagodexi; Tuşeti; Zaqatala; Xosrov meşə qoruğu; Şikahoq; Kintrişi; Pşav-Xevsureti
Novi:
1. Qaragöl
2. Bəsitçay (Basutçay)
3. Korçay (Qorçay)
4. Türyançay
5. Pirqulu
6. İlisu
7. Qarayazı
8. Qobustan qoruğu (Qobustan)
9. Şahbuz
10. Arazboyu
11. Ajameti
12. Sataplia
13. Mariamcvari
14. Batsara-Babaneuri
15. Saguramo
16. Ktsia-Tabatskuri
17. Chachuna
18. Gardabani
19. Erebuni
20. Zəngəzur biosfer ehtiyatı
21. Gnişik
22. Ritsa
23. Pitsunda-Mıusera
24. Qumista
25. Kobuleti qorunan ərazisi

### K0502_01 – Adını çək Avropada həftə sonu qısa səfər üçün region sakinlərinin tez-tez seçdiyi şəhəri.
Granice: Yalnız Avropadakı şəhərlər sayılır; ölkə adları, Cənubi Qafqaz şəhərləri (Bakı, Tiflis, İrəvan) və Türkiyə şəhərləri sayılmır.
Osnovni popis: Paris; London; Roma; Barselona; Praqa; Vyana; Berlin; Amsterdam; Budapeşt; Venesiya; Moskva; Milan; Madrid; Sankt-Peterburq; Kiyev; Varşava; Münhen; Florensiya; Afina; Lissabon; Brüssel; Kopenhagen; Stokholm; Dublin; Edinburq; Riqa; Tallin; Vilnüs; Krakov; Zaqreb; Dubrovnik; Sevilya; Nitsa; Porto
Novi:
1. Zalsburq (Salzburg)
2. Bratislava
3. Belqrad
4. Saraybosna
5. Tirana
6. Sofiya
7. Bükreş
8. Lyubyana
9. Oslo
10. Helsinki
11. Reykyavik
12. Cenevrə
13. Sürix
14. Bern
15. Lion
16. Marsel
17. Hamburq
18. Köln
19. Frankfurt
20. Drezden
21. Vrotslav
22. Qdansk
23. Brno
24. Qraz
25. İnsbruk
26. Neapol
27. Turin
28. Verona
29. Bolonya
30. Pisa
31. Genuya
32. Palermo
33. Mayorka
34. Valensiya
35. Malaqa
36. İbiza
37. Qranada
38. Bilbao
39. Lüksemburq
40. Brügge
41. Antverpen
42. Roterdam
43. Haaqa
44. Monako
45. Kann
46. Strasburq
47. Bordo
48. Valletta
49. Budva
50. Kotor
51. Split
52. Mostar
53. Lvov
54. Odessa
55. Minsk
56. Kaunas
57. Poznan
58. Nürnberq
59. Stutqart
60. Düsseldorf
61. Santorini
62. Korfu
63. Rodos

### K0601_01 – Adını çək bağçada və ya tarlada əllə işlədilən alətin adını.
Granice: Yalnız əllə işlədilən bağça və ya tarla alətləri; motorlu alətlər (benzinli ot biçən, motokultivator, elektrik budama alətləri) sayılmır.
Osnovni popis: Bel; Çapa; Oraq; Dırmıq; Külüng; Qayçı; Dəryaz; Əl mişarı; Çəngəl; Peyvənd bıçağı; Uzun budama qayçısı
Novi:
1. Kətmən
2. Tırpan
3. Balta
4. Xış
5. Əl arabası (Qoşqu)
6. Su şlanqı
7. Leyka (Suvarma qabı)
8. Bağ bıçağı
9. Əl kultivatoru
10. Ağac qayçısı
11. Mala (Bağ malası)
12. Tişə
13. Yarğan
14. Dəmir dırmıq

### K0602_01 – Adını çək kənd təsərrüfatında istifadə olunan maşını.
Granice: Traktor, kombayn və tarlada, fermada işləyən texnika sayılır; əl alətləri (bel, oraq, əl bıçağı) sayılmır.
Osnovni popis: traktor; kombayn; kotan; biçən maşın; pulverizator; səpin maşını; motokultivator; pres; xırman maşını; suvarma qurğusu; damperli avtomobil; peyin yayan maşın; süd sağan aparat; dron
Novi:
1. Şum aqreqatı (Şumlayan maşın)
2. Kartof kombaynı
3. Pambıq yığan maşın
4. Üzüm yığan kombayn
5. Silos kombaynı
6. Kultivator
7. Diskli boron (Boron)
8. Traktor qoşqusu
9. Frontal yükləyici
10. Yem qarışdırıcı
11. Taxıl təmizləyən maşın
12. Şəkər çuğunduru kombaynı
13. Mineral gübrə səpən
14. Qarğıdalı kombaynı
15. Çəltik kombaynı
16. Yem biçən maşın
17. Sprinkler (Yağışlandırıcı)
18. Yük traktoru
19. Ot yığan maşın
20. Quru ot presi

### K0603_01 – Adını çək damı və ya binanın xarici divarını örtmək üçün istifadə olunan materialı.
Granice: Yalnız dam və ya xarici divar üzünü örtən materiallar (kirəmit, suvaq, plitka və s.); daşıyıcı konstruksiya materialları (kərpic, beton, bloklar, karkas) sayılmır.
Osnovni popis: Kirəmit; Suvaq; Şifer; Sac; Plitka; Boya; Metlaxa; Plastik panel; Ruberoid; Mərmər; Tuf; Saman; Şindel; Qranit
Novi:
1. Taxta (Ağac)
2. Profnastil
3. Bitum şindel
4. Sandviç panel
5. Fasad plitələri
6. Klinker
7. Dekorativ kərpic
8. Fibrosement
9. Sayding
10. Kompozit panel (Alubond)
11. Travertin
12. Əhəngdaşı
13. Şist
14. Membran
15. Polikarbonat
16. Şüşə
17. Mis dam
18. Sink
19. Daş üzlük (Üzlük daş)
20. Taxta üzlük
21. Gil kirəmit
22. Əhəng

### K0604_01 – Adını çək qapı və ya pəncərəyə taxılan bir hissəni.
Granice: Qapı və ya pəncərənin açılıb-bağlanmasını, bərkidilməsini və ya təhlükəsizliyini təmin edən metal və ya plastik hissə. Qapı və pəncərənin özü, şüşə və divar əşyaları sayılmır.
Osnovni popis: Menteşə; Kilid; Tutacaq; Sürgü; Qapı gözü; Qapı dayağı; Qapı yaxınlaşdırıcısı; Kilid silindri; Təhlükəsizlik zənciri; Conta
Novi:
1. Qapı qolu
2. Pəncərə dəstəyi
3. Rəzə
4. Dilçək
5. Pəncərə kilidi
6. Qapı kilidi
7. Qarmaq
8. Qanad
9. Moskit toru
10. Jaluzi
11. Qapı contası
12. Qapı eşiyi
13. Zəng
14. Qapı mandalı (Mandal)
15. Zəncir
16. Pəncərə sürgüsü
17. Qapı bağlayıcısı
18. Kilid qapağı
19. Qapı diyircəyi

### K0605_01 – Adını çək binanın konstruktiv hissəsini və ya elementini.
Granice: Binanın quruluşuna aid hissə və ya element (dam, divar, tir, döşəmə, pəncərə və s.); tikinti maşını və alətləri sayılmır.
Osnovni popis: Dam; Divar; Tir; Döşəmə; Tavan; Pəncərə; Qapı; Sütun; Bünövrə; Pilləkən; Balkon; Çardaq; Parapet; Baca; Eyvan
Novi:
1. Çatı (Taxta konstruksiya)
2. Karniz
3. Karkas
4. Armatur
5. Döşəmə plitəsi
6. Mərtəbə
7. Zirzəmi
8. Dəhliz (Koridor)
9. Tağ (Qövs)
10. Günbəz (Qübbə)
11. Pilləkən meydançası
12. Lift şaxtası
13. Tavan arası
14. Mansard
15. Vestibül
16. Qapı aralığı
17. Nov (Su novu)
18. Dayaq divar
19. Qapı çərçivəsi
20. Lodja (Loggiya)
21. Otaq
22. Dayaq tir

### K0606_01 – Adını çək otaqları bəzəyən parça əşyasını.
Granice: Yalnız ev interyerində istifadə olunan parça bəzək (pərdə, xalça, yastıq və s.); geyim, yataq dəsti və yorğan sayılmır.
Osnovni popis: Pərdə; Xalça; Yastıq; Tül; Süfrə örtüyü; Kilim; Palaz; Qobelen; Divan örtüyü; Kreslo örtüyü; Portyer
Novi:
1. Gəbə
2. Cecim
3. Pled
4. Xalça yolu (Yol xalçası)
5. Salfet
6. Dəsmal
7. Baldaxin
8. Dantel (Güpür)
9. Pəncərə pərdəsi
10. Qapı pərdəsi
11. Süfrə
12. Şəddə
13. Kəlağayı
14. Yastıq üzü

### K0606_02 – Adını çək otağın divarını örtən və ya bəzəyən materialı.
Granice: Divarın üzərinə qoyulan örtük, suvaq, boya və ya bəzək; pərdə, qobelen kimi parça əşyalar və döşəmə örtükləri sayılmır.
Osnovni popis: Boya; Oboy; Suvaq; Kafel; Şpaklyovka; Mozaika; Freska; Panel; Dekorativ daş; Dekorativ suvaq; Divar rəsmi
Novi:
1. Vinil oboy
2. Maye oboy
3. Şüşə oboy
4. Parça oboy
5. Qipsokarton (Gips lövhə)
6. Mat boya
7. Dekorativ boya
8. Venesiya suvağı
9. Ağac üzlük
10. Kərpic üzlük
11. Mərmər
12. Daş
13. Güzgü panel
14. 3D panel
15. Plastik panel
16. Əhəng (Ağardıcı)
17. Beton
18. Tekstil divar örtüyü
19. Qrafiti

### K0701_01 – Adını çək evə təmir və ya quraşdırma üçün gələn usta peşəsini.
Granice: Yalnız peşə adı, evə gəlib təmir və ya quraşdırma edən ustalar sayılır; mağaza satıcıları, kuryerlər və zavod işçiləri sayılmır.
Osnovni popis: Santexnik; Elektrik; Kilidçi; Dülgər; Boyaqçı; Kondisioner ustası; Qaz ustası; Məişət texnikası ustası; Kafelçi; Suvaqçı; Mebel ustası; Pəncərəçi; Antenaçı; Mühafizə sistemi ustası; Damçı; Peççi; Bacatəmizləyən
Novi:
1. Parketçi (Parket ustası)
2. Laminat ustası
3. Qaynaqçı
4. Tikinti ustası
5. Kərpicçi
6. Dəmirçi
7. Pərdə quraşdırıcısı
8. Qapı ustası
9. İsitmə sistemi ustası
10. Kombi ustası
11. Lift ustası
12. Domofon ustası
13. Kamera quraşdırıcısı
14. İnternet ustası
15. Kabel televiziya ustası
16. Kompüter ustası
17. Kanalizasiya ustası
18. Su sayğacı ustası
19. Qaz sayğacı ustası
20. İzolyasiya ustası
21. Şüşəçi
22. Daşyonan
23. Tavan ustası
24. Gips ustası

### K0702_02 – Adını çək adi, hamının bildiyi xəstəliyi.
Granice: Geniş yayılmış, tanınmış xəstəliklər. Simptomlar (öskürək, baş ağrısı) və ekspert sindromları sayılmır.
Osnovni popis: soyuqdəymə; qrip; angina; sətəlcəm; bronxit; astma; şəkərli diabet; hipertoniya; qastrit; mədə xorası; hepatit; otit; sinüzit; faringit; konyunktivit; sistit; miqren; anemiya; osteoxondroz; bəvasir; varikoz; kariyes; qızılca; suçiçəyi; allergiya; dermatit; ekzema; artrit; osteoporoz; kolit; insult; infarkt; xərçəng; qurdlar
Novi:
1. vərəm
2. malyariya
3. məxmərək
4. koronavirus (COVID-19)
5. meningit
6. epilepsiya
7. depressiya
8. difteriya
9. tetanus
10. quturluq
11. brusellyoz
12. tif
13. dizenteriya
14. revmatizm
15. podaqra
16. skolioz
17. qaraciyər sirrozu
18. böyrək daşı
19. appendisit
20. prostatit
21. piyelonefrit
22. qlaukoma
23. katarakta
24. miopiya
25. qotur
26. sarılıq
27. Parkinson xəstəliyi
28. Alsheimer xəstəliyi
29. şizofreniya
30. aritmiya
31. ateroskleroz
32. hipotoniya
33. boğmaca
34. poliomielit (uşaq iflici)
35. parotit
36. qastroenterit

### K0703_02 – Adını çək sənəti ki, onda parça, geyim, xalça və ya keçə hazırlayır və ya təmir edirlər.
Granice: Sənətlər, ki, parça, geyim, xalça, corab, papaq, keçə və ya tikiş ilə bağlıdır. Ayaqqabı, dəri, ağac və metal sənətləri sayılmır.
Osnovni popis: Toxucu; Xalçaçı; Dərzi; Papaqçı; Keçəçi; Kürkçü; İpəkçi; Yorğançı; Corabçı; Naxışçı
Novi:
1. Palazçı
2. Kilimçi
3. Gəbəçi
4. Kəlağayı ustası
5. Tikişçi
6. Parça boyayan
7. Şalçı
8. Əyirici
9. Tikmə ustası
10. Cecimçi

### K0705_01 – Adını çək şirkətdəki şöbəni və ya vəzifəni.
Granice: Şirkət daxilində şöbə və ya vəzifə (məsələn, kadrlar, marketinq, direktor). Mühasibat və maliyyə peşələri sayılmır; şirkətdən kənar peşələr və ofis əşyaları sayılmır.
Osnovni popis: İnsan resursları (HR); Marketinq; Satış şöbəsi; Direktor; Menecer; Katib; Mühəndis; İT şöbəsi; Müştəri xidməti; Dizayner; Hüquq şöbəsi; Logistika şöbəsi; Sədr; Təsərrüfat şöbəsi
Novi:
1. Satınalma şöbəsi
2. Təhlükəsizlik şöbəsi
3. Texniki şöbə
4. İstehsalat şöbəsi
5. Kargüzarlıq
6. Araşdırma və inkişaf (R&D)
7. Keyfiyyətə nəzarət
8. Planlaşdırma şöbəsi
9. Anbar
10. Layihə meneceri
11. Mühafizə
12. Vitse-prezident
13. Reklam şöbəsi
14. PR şöbəsi
15. Sistem administratoru
16. Proqramçı
17. Sekretar
18. Operator
19. Baş mühəndis
20. Müavin direktor
21. Prezident
22. İdarə heyəti
23. Mətbuat xidməti
24. Departament rəhbəri
25. Şöbə müdiri

### K0705_02 – Adını çək şirkətlərin və adamların iş münasibətlərində istifadə etdiyi rəsmi sənədi.
Granice: Biznesdə və ya iş işlərində istifadə olunan sənəd (məsələn, qaimə, müqavilə). Pasport, şəxsiyyət vəsiqəsi və doğum haqqında şəhadətnamə kimi dövlət şəxsiyyət sənədləri sayılmır; ofis əşyaları sayılmır.
Osnovni popis: Qaimə; Müqavilə; Qəbz; Ərizə; Sifariş; Təklif; Əmək müqaviləsi; CV; Hesabat; Çek; Ticarət lisenziyası; Şirkət nizamnaməsi; Sertifikat; Ödəniş tapşırığı; Etibarnamə; Təhvil-təslim aktı
Novi:
1. Smeta
2. Protokol
3. Əmr
4. Sərəncam
5. Arayış
6. Dəvətnamə
7. Xidməti qeyd
8. Anbar qəbzi
9. Yük sənədi (CMR)
10. Konossament
11. Gömrük bəyannaməsi
12. Əmək kitabçası
13. İş qrafiki
14. Bank çıxarışı
15. Anlaşma memorandumu
16. Texniki tapşırıq
17. Qeydiyyat şəhadətnaməsi
18. Kassa orderi
19. Avans hesabatı
20. Tender sənədləri
21. Əlavə razılaşma
22. Ştat cədvəli

### K0706_01 – Adını çək kompüterin və ya telefonun hissəsini və ya cihazını.
Granice: Kompüterin, noutbukun və ya telefonun fiziki hissəsi və ya qurğusu; proqram və marka adları sayılmır.
Osnovni popis: Klaviatura; Monitor; Siçan; Prosessor; Operativ yaddaş; Sərt disk; SSD; Anakart; Videokart; Batareya; Ekran; Kamera; Hoparlör; Mikrofon; Qulaqlıq; Printer; Skaner; Router; Modem; Adapter; SIM-kart; Soyuducu (ventilyator); Termopasta; Qida bloku
Novi:
1. Fləş yaddaş (Flaş yaddaş; USB flaş)
2. USB port
3. HDMI port
4. Touchpad (Taçpad)
5. Qulaqlıq yuvası
6. Şarj portu
7. Güc düyməsi
8. Ön kamera
9. Barmaq izi sensoru
10. Giroskop
11. Antena
12. Yaddaş kartı (SD kart)
13. Optik disk sürücüsü (DVD-ROM)
14. Veb-kamera
15. Joystik
16. Kabel
17. Kompüter korpusu
18. UPS
19. Wi-Fi modulu
20. Bluetooth modulu
21. Akselerometr
22. Səs düyməsi
23. Flaş

### K0706_02 – Adını çək kompüter faylının növünü və ya fayl uzantısını.
Granice: Fayl növü və ya fayl uzantısı (məsələn, .pdf); proqram adları sayılmır.
Osnovni popis: PDF; TXT; DOCX; XLSX; PPTX; JPG; PNG; GIF; MP3; MP4; AVI; MKV; WAV; ZIP; RAR; 7Z; EXE; HTML; CSV; SVG; ISO; PSD
Novi:
1. DOC
2. XLS
3. PPT
4. ODT
5. RTF
6. BMP
7. TIFF
8. WEBP
9. HEIC
10. RAW
11. MOV
12. WMV
13. FLV
14. WEBM
15. FLAC
16. OGG
17. AAC
18. M4A
19. MIDI
20. TAR
21. GZ
22. JSON
23. XML
24. PHP
25. PY
26. JS
27. CSS
28. DLL
29. BAT
30. MSI
31. APK
32. DMG
33. TTF
34. EPS
35. AI
36. ICO
37. TORRENT

### K0801_02 – Sadalayın Qafqazda satılan məişət cihazlarının markalarını
Granice: Yalnız məişət cihazlarının marka adları; mağaza, ticarət şəbəkəsi və ya ölkə adları sayılmır
Osnovni popis: Bosch; Samsung; LG; Philips; Tefal; Beko; Arçelik; Electrolux; Siemens; Whirlpool; Panasonic; Moulinex; Vestel; Ariston; Indesit; Gorenje; Kenwood; Braun; Midea; Haier; Candy; Delonghi; Miele; Smeg; Redmond; Scarlett; Vitek; Zanussi
Novi:
1. Hisense
2. TCL
3. Xiaomi
4. Dyson
5. Sharp
6. Toshiba
7. Sony
8. AEG
9. Rowenta
10. Krups
11. Severin
12. Bork
13. Polaris
14. Mystery
15. Supra
16. Hotpoint
17. Neff
18. Liebherr
19. Elica
20. Franke
21. Ardo
22. Atlant
23. Biryusa
24. Shivaki
25. Hyundai
26. Akai
27. Aurora
28. Daewoo
29. Hitachi
30. Russell Hobbs
31. Sencor
32. Zelmer
33. Hoover
34. Bomann
35. Zepter
36. Orion
37. Saturn
38. Elenberg

### K0802_02 – Adını çək suda qaynadılan məhsulu.
Granice: Yalnız məhsulun adı, suda qaynadılan və ya bişən; tam yeməklər (şorba, plov) sayılmır.
Osnovni popis: Makaron; Düyü; Kartof; Yumurta; Mal əti; Toyuq; Lobya; Mərci; Noxud; Bulqur; Şehriyə; Qarabaşaq
Novi:
1. Qarğıdalı
2. Çuğundur
3. Yerkökü
4. Gül kələm
5. Brokoli
6. Kələm
7. Balqabaq
8. Ispanaq
9. Sosiska
10. Kolbasa
11. Pelmen
12. Əriştə
13. Manka
14. Darı
15. Arpa
16. Buğda
17. Yarma
18. Yulaf
19. Balıq
20. Krevet
21. Xərçəng
22. Midiya
23. Quzu əti
24. Mal dili
25. Qaraciyər

### K0803_01 – Adını çək Qafqazda bağda becərilən çiçək növünü.
Granice: Yalnız çiçəkli bitkilər; ağaclar, meyvə bitkiləri və tərəvəz sayılmır.
Osnovni popis: Qızılgül; Lalə; Nərgiz; Bənövşə; Zanbaq; Qərənfil; Xrizantema; Dalya; Petunya; Sünbül; Begonya; Lavanda; Gerber; Pion; Nilufər; Xəşxaş
Novi:
1. Qadife (Tagetes)
2. Süsən (İris)
3. Qladiolus (Qılıncçiçək)
4. Astra (Aster)
5. Zinniya
6. Floks
7. Gülxətmi
8. Çobanyastığı (Papatya)
9. Hortenziya
10. Qarçiçəyi
11. Delfinium
12. Kosmos
13. Orxideya
14. Mimoza
15. Salvia
16. Yasəmən
17. Lilia
18. Kardelen

### K0803_02 – Adını çək Qafqazda becərilən yeyilən meyvə verən ağacı və ya kolu.
Granice: Yalnız yeyilən meyvə verən ağaclar və kollar; çiçək, tərəvəz, bostan və ot bitkiləri sayılmır.
Osnovni popis: Alma; Armud; Gilas; Albalı; Ərik; Şaftalı; Gavalı; Nar; Əncir; Heyva; Fındıq; Qoz; Tut; Moruq; Böyürtkən; Qarağat; Xurma; İtburnu; Badam; Limon; Portağal; Qaragilə; Yemişan
Novi:
1. Zoğal
2. Alça (Alıç)
3. Göyəm
4. Zeytun
5. Mandarin
6. Feyxoa
7. Nektarin
8. Püstə
9. Zirinc
10. Əzgil
11. Kivi
12. Qreypfrut
13. Üzüm
14. Şabalıd

### K0804_01 – Adını çək mətbəx və yemək otağı üçün mebel və onun sabit hissələrini (dolab, masa, stul və s.)
Granice: Sayılır: mətbəx və yemək otağında evdə istifadə olunan mebel və sabit hissələr. Sayılmır: soyuducu, soba kimi texnika və qab-qacaq.
Osnovni popis: Masa; Stul; Mətbəx dolabı; Tezgah; Bufet; Raf; Vitrin; Tabure; Skamya; Çəkməcə; Tumba; Barstul; Mətbəx adası; Kreslo
Novi:
1. Asma dolab (Üst dolab)
2. Alt dolab
3. Küncdivan (Mətbəx guşəsi)
4. Yemək masası
5. Mətbəx stolu
6. Bar piştaxtası
7. Servis arabası
8. Qatlanan masa
9. Qab rəfi
10. Servantka
11. Piştaxta
12. Çəkməcəli masa
13. Divar rəfi
14. Lavabo altı dolab
15. Qab-qacaq dolabı

### K0805_01 – Adını çək Qafqazda məişət tullantılarına atılan və ya ayrıca təkrar emal edilən əşya.
Granice: Yalnız real tullantı və ya təkrar emal əşyaları (məsələn, şüşə, kağız, plastik, metal). Zibil qutuları, konteynerlər və yerlər sayılmır.
Osnovni popis: Plastik butulka; Şüşə butulka; Qəzet; Karton qutu; Plastik paket; Konserv qutusu; Şüşə banka; Süd qutusu; Batareya; İstifadə olunmuş bitki yağı; Yumurta qabı; Metal qapaq; Qida qalıqları
Novi:
1. Makulatura (Kağız)
2. Plastik qapaq
3. Köhnə paltar (Tekstil)
4. Elektronika tullantısı
5. Köhnə mebel
6. Tikinti tullantısı
7. Avtomobil şini (Təkər)
8. Akkumulyator
9. Motor yağı
10. Flüoressent lampa
11. Civə termometri
12. Vaxtı keçmiş dərman
13. Aerozol qabı
14. Alüminium folqa
15. Penoplast
16. Budaqlar
17. Yarpaqlar
18. Meyvə qabığı
19. Çay qalıqları
20. Qəhvə yerləri
21. Yumurta qabığı
22. Sümük
23. Şüşə qırıqları
24. Siqaret kötüyü
25. Uşaq bezi
26. Köhnə kitablar
27. Plastik qab
28. Metal qırıntısı
29. Mis tel
30. Köhnə texnika

### K0806_01 – Adını çək Qafqazda yeyilən qoz-fındıq və ya toxum növü.
Granice: Yalnız yeyilən qoz-fındıq və toxumlar sayılır; yağlar, unlar, meyvələr və quru meyvələr sayılmır.
Osnovni popis: fındıq; qoz; badam; püstə; günəbaxan toxumu; qarpız toxumu; balqabaq toxumu; şabalıd; çam fındığı; kaju; makadamiya; yer fındığı; küncüd; kətan toxumu; xaşxaş; çia toxumu
Novi:
1. hindistan cevizi (kokos)
2. pekan (pekan qozu)
3. Braziliya qozu
4. qovun çiyiti (qovun toxumu)
5. qara küncüd
6. qabaq çiyiti (qabaq toxumu)
7. meşə fındığı
8. ənar toxumu

### K0902_01 – Adını çək mal, donuz və ya quş ətinin adlı kəsimini.
Granice: Yalnız ətin adlı kəsimləri və hissələri (məsələn, bütöv əzələ parçaları). Bütöv heyvan, yemək (kabab, şaşlıq), kolbasa, daxili orqanlar (ürək, qaraciyər, ağciyər) və sümük sayılmır.
Osnovni popis: Filet; Bud; Qabırğa; Qanad; Döş; Qarın; Antrikot; Ayaq; Kürək; Boyun; Bonfile; Quyruq
Novi:
1. Rostbif
2. Ribay
3. Kotlet
4. Çiyin
5. Sin
6. Bud-baldır
7. Dana budu
8. Qoyun budu
9. Belə
10. Bel

### K0905_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda içilən çay növünü, bitki çayını və ya çaya əlavə olunan dadı.
Granice: Yalnız çay növləri, bitki çayları və çaya əlavə dadlar; qəhvə, pivə və çay markaları sayılmır.
Osnovni popis: Qara çay; Yaşıl çay; Nanə çayı; Limonlu çay; Nanə-limon çayı; Adaçayı; Kəklikotu çayı; Qızılgül çayı; Yasəmən çayı; Bergamot çayı; Zəncəfil çayı; Ağ çay; Çakva çayı; Dağ çayı
Novi:
1. Meyvə çayı
2. Cökə çayı
3. Çobanyastığı çayı (romaşka çayı)
4. Gicitkən çayı
5. Itburnu çayı
6. Mərzəngüş çayı
7. Qırmızı çay
8. Oolong
9. Ballı çay
10. Armudu çay
11. Albalı çayı
12. Moruq çayı
13. Darçın çayı
14. Əzvay çayı
15. Masala çayı

### K0906_01 – Adını çək regionun bir neçə ölkəsində satılan peçenye və ya biskvit markasını.
Granice: Yalnız markanın adı, konkret məhsulun adı deyil; yalnız Azərbaycan, Ermənistan və ya Gürcüstanda satılan markalar.
Osnovni popis: Oreo; Ülker; Lotus; Choco Pie; Ritz; Tuc; McVitie's; LU; Eti; Yubileynoye; Roshen
Novi:
1. Bahlsen
2. Milka
3. Kinder
4. Jaffa
5. Maria
6. Konti
7. Bolero
8. Biskrem
9. Eti Petibör (Petibör)
10. Eti Browni
11. Ülker Çokokrem
12. Bake Rolz
13. Bonjour
14. Oreo Thins

### K1001_01 – Adını çək avtomobilin əlcək bölməsində adətən saxlanılan fiziki əşyaları.
Granice: Yalnız fiziki əşyalar, adətən əlcək bölməsində saxlanılanlar; sənədlərin hüquqi məlumatları və ya sənədlərin özü sayılmır.
Osnovni popis: Kağız salfet; Günəş eynəyi; Əl feneri; Qələm; Şarj kabeli; Saqqız; Konfet; Xırda pul; İlk yardım dəsti; Siqaret; Dezinfeksiya gel; Avtomobil xəritəsi; Ehtiyat açar; Təkər təzyiq ölçəni; İzolyasiya lenti; Çaxmaqlı bıçaq
Novi:
1. Nəm salfet
2. Eynək qabı
3. Qulaqlıq
4. Batareya
5. Dərman
6. Bıçaq
7. Qırmızı fənər
8. Spirt
9. Bandaj
10. Zibil torbası
11. Su butulkası
12. Qayçı
13. Nasos
14. Lent

### K1001_02 – Adını çək avtomobilin içinə əlavə edilən və ya quraşdırılan aksesuarları.
Granice: Yalnız avtomobilin daxilinə quraşdırılan və ya əlavə edilən əşyalar; mühərrikin ehtiyat hissələri sayılmır.
Osnovni popis: Döşəmə xalçası; Oturacaq çexolu; Uşaq oturacağı; Sükan çexolu; Telefon tutacağı; Avtomobil ətri; Videoqeydiyyatçı; Naviqator; Günəşlik; Boyun yastığı; Oturacaq yastığı; Bagaj xalçası; Arxa baxış kamerası; Siqaret yuvası adapteri; Mini soyuducu
Novi:
1. Maqnitola (radio)
2. Dinamik (səs sistemi)
3. Siqnalizasiya
4. Parktronik
5. Tonlama (pəncərə tonlaması)
6. Stəkan tutacağı
7. Pəncərə pərdəsi
8. Mini kompressor
9. GPS
10. Avtomobil şarjı
11. Oturacaq isidicisi
12. Rezin ayaqaltı
13. Antenna
14. Salon güzgüsü
15. Zibil qabı
16. Başlıq

### K1002_02 – Adını çək Qafqazda tanınan kiçik şəhər avtomobillərinin modelinin adını.
Granice: Yalnız kompakt şəhər avtomobili modelinin adı; marka adı, eyni modelin nəsilləri və heyvan adı olan modellər ayrıca sayılmır.
Osnovni popis: Kia Picanto; Hyundai i10; Toyota Aygo; Fiat 500; Renault Twingo; Smart Fortwo; Volkswagen up!; Škoda Citigo; Seat Mii; Peugeot 107; Citroën C1; Daewoo Matiz; Chevrolet Spark; Ford Ka; Suzuki Alto; Nissan Micra; Hyundai Atos; Toyota Yaris; Opel Corsa; Lada Oka
Novi:
1. Daewoo Tico (Tico)
2. Kia Morning
3. Kia Rio
4. Suzuki Swift
5. Suzuki Celerio
6. Suzuki Wagon R
7. Mitsubishi Mirage
8. Honda Jazz
9. Mazda 2
10. Opel Agila
11. Opel Adam
12. Fiat Panda
13. Fiat Uno
14. Fiat 126
15. Citroën C3
16. Peugeot 106
17. Peugeot 108
18. Volkswagen Polo
19. Volkswagen Lupo
20. Seat Arosa
21. Škoda Fabia
22. Renault Clio
23. Mini Cooper
24. Nissan Pixo
25. Lada Kalina
26. ZAZ-965 (Zaporojets)
27. ZAZ-968
28. Ravon Matiz
29. Smart Forfour
30. Tata Nano
31. Citroën Ami
32. Dacia Spring

### K1003_02 – Adını çək avtomobil mühərrikinin içindəki və ya birbaşa mühərrikə bərkidilən hissələrini.
Granice: Yalnız mühərrikin içindəki və ya birbaşa mühərrikə bərkidilən hissələr; gövdə və şassi hissələri sayılmır.
Osnovni popis: Porşen; Şam; Silindr; Klapan; Turbo; Generator; Karbüratör; Karter; Yanacaq injektoru; Krank val; Paylayıcı val; Vaxt qayışı
Novi:
1. Silindr başlığı
2. Mühərrik bloku
3. Porşen halqası
4. Şatun
5. Yağ nasosu
6. Su nasosu
7. Termostat
8. Yağ filtri
9. Hava filtri
10. Yanacaq nasosu
11. Klapan yayı
12. Vaxt zənciri
13. Işlənmiş qaz kollektoru
14. Qızdırma şamı
15. Alışdırma bobini
16. Starter
17. Silindr gilzası
18. Silindr başlığı contası
19. Maxovik
20. Yağ çəni
21. Lambda zondu
22. Radiator
23. Debriyaj

### K1004_01 – Adını çək avtomobilin bagajında adətən saxladığın əşyaları.
Granice: Bagajda adətən saxlanılan və ya gündəlik yol üçün götürülən əşyalar. Təcili yardım və təkər ləvazimatları (ehtiyat təkər, domkrat, xəbərdarlıq üçbucağı) sayılmır.
Osnovni popis: Çamadan; Alış-veriş torbası; Uşaq arabası; İdman çantası; Şemsiyə; Su butulkası; Odeyal; Piknik səbəti; Buz qıran; Yağış plaşı; Qarpız; Gitara futlyarı
Novi:
1. Kartof
2. Meyvə-tərəvəz
3. Futbol topu
4. Velosiped
5. Samokat
6. Çadır
7. Yataq kisəsi
8. Plaj çətiri
9. Plaj dəsmalı
10. Soyuducu çanta
11. Mangal
12. Kömür
13. Qatlanan stul
14. Qatlanan kreslo
15. Alətlər
16. Qar kürəyi
17. Qar zəncirləri
18. Benzin kanisteri
19. Su bidonu
20. Əl feneri
21. Meyvə qutusu
22. Balta

### K1004_02 – Adını çək ev qarajında və ya emalatxanada təmir və işlər üçün istifadə olunan əl və ya elektrik alətlərini.
Granice: Ev qarajı və ya emalatxanada təmir üçün istifadə olunan əl və elektrik alətləri. Avtomobil hissələri, boya, yapışqan və bağ alətləri sayılmır.
Osnovni popis: Çəkic; Mişar; Burğu; Vintaçan; Açar; Kəlbətin; Lent metr; Bucaqlı dəyirman; Dəmir mişarı; Səviyyə ölçən; Tiski; Qaynaq aparatı; Perforator; Zımpara maşını; Kompressor; Rəndə; Lehimləmə ütüsü
Novi:
1. Fayl
2. Şurupovert (akkumulyatorlu burğu)
3. Dairəvi mişar
4. Zəncirli mişar
5. Lobzik
6. Sac qayçısı
7. İncə kəlbətin
8. Yan kəsən
9. Boru açarı
10. Ayarlanan açar
11. İmbus açarı
12. Rezin çəkic
13. Balta
14. Kəski
15. Metal fırça
16. Mıxçıxaran
17. Domkrat
18. Stolyar tiski
19. Xətkeş
20. Kvadrat
21. Pərgar
22. Trafaret bıçağı
23. Elektrik rəndəsi
24. Frez
25. Yapışqan tapançası
26. Mıx tapançası
27. Qızdırıcı tapança
28. Əl burğusu
29. Texniki fen
30. Pərçim tapançası
31. Yivburan

### K1005_01 – Adını çək Cənubi Qafqazda evlərdə elektrik rozetkasına qoşulan cihazları.
Granice: Elektrik şəbəkəsindən işləyən məişət cihazları və qurğular. Yalnız batareya ilə işləyən cihazlar, USB ilə doldurulan cihazlar və kabellər, adapterlər sayılmır.
Osnovni popis: Soyuducu; Paltaryuyan maşın; Qabyuyan maşın; Ütü; Elektrik çaydanı; Televizor; Kompüter; Fen; Mikrodalğalı soba; Elektrik plitəsi; Ventilyator; Kondisioner; Elektrik süpürgəsi; Qəhvə maşını; Blender; Mikser; Elektrik qızdırıcısı; Lampa; Dondurucu; Ət maşını; Duş üçün elektrik boyleri; Lehimləmə ütüsü; Akvarium kompressoru; Printer
Novi:
1. Toster
2. Meyvə sıxan (şirəçıxaran)
3. Qəhvə dəyirmanı
4. Kombayn
5. Buxarlı ütü
6. Saç düzləyən
7. Saç maşını
8. Tıraş maşını
9. Trimmer
10. Su filtri
11. Hava nəmləndiricisi
12. Hava təmizləyicisi
13. Robot tozsoran
14. Yağ radiatoru
15. Konvektor
16. İnfraqırmızı qızdırıcı
17. Multibişirici
18. Düyü bişirən
19. Hava friteri
20. Gril
21. Sendviç aparatı
22. Dondurma maşını
23. Noutbuk
24. Modem
25. Radio
26. Musiqi mərkəzi
27. Tikiş maşını
28. Su pompası
29. Domofon
30. Elektrik yorğan
31. Elektrik zəng

### K1005_02 – Adını çək Cənubi Qafqazda evlərdə USB kabeli ilə doldurulan və ya enerji alan cihazları.
Granice: USB portu (USB-A, USB-C, micro-USB) ilə doldurulan və ya enerji alan cihazlar. Adapterlər, kabellər və rozetkaya qoşulan cihazlar sayılmır.
Osnovni popis: Smartfon; Planşet; Power bank; Simsiz qulaqlıq; Smart saat; Elektron kitab oxuyucusu; Kamera; LED fənər; Oyun kontrolleri; Bluetooth dinamik; Kompüter siçanı; Klaviatura; USB mikrofon; Portativ ventilyator; USB ilə işıqlandırma; Elektrik diş fırçası; Dron; USB ilə isidilən fincan; USB ilə isidilən əlcək
Novi:
1. Qulaqcıq (TWS qulaqlıq)
2. Fitnes qolbağı
3. GPS izləyici
4. Şarjlı fənər
5. Aksiyon kamerası (GoPro)
6. Veb kamera
7. Elektron siqaret (vape)
8. Elektrik ülgüc
9. Saç qırxan
10. Masa lampası
11. LED lent
12. Gecə lampası
13. Oyun pultu
14. Siçan
15. Xarici disk
16. Fləş yaddaş
17. Elektron qələm
18. Qrafik planşet
19. Naqilli qulaqlıq

### K1006_01 – Adını çək adətən qonaq otağında olan elektron cihazı.
Granice: Elektron cihaz, qonaq otağında adətən olan; mətbəx və hamam cihazları, işıqlandırma sayılmır.
Osnovni popis: Televizor; Radio; Soundbar; Subwoofer; Oyun konsolu; Router; Ağıllı dinamik; Qəbuledici; TV-box; DVD pleyer; Proyektor; Kaset pleyer; Vinil proqramçı
Novi:
1. Smart TV
2. Plazma televizor
3. Monitor
4. Kompüter
5. Noutbuk
6. Musiqi mərkəzi
7. Ev kinoteatrı
8. Videomaqnitofon
9. Kondisioner
10. Ventilyator
11. Telefon
12. Pult
13. Spiker
14. Karaoke sistemi (karaoke)
15. Antenna
16. Disk pleyer (CD pleyer)
17. Elektrik kamini
18. Hava təmizləyicisi
19. Nəzarət kamerası

### K1101_02 – Adını çək: aptekdə satılan tanınmış dərman (tablet və ya krem).
Granice: Yalnız geniş tanınmış dərman adları, aptekdə tablet və ya krem kimi satılanlar. Şərbət, damcı, enjeksiyon və xüsusi (nadir) preparatlar sayılmır.
Osnovni popis: Aspirin; Analgin; Parasetamol; Panadol; No-şpa; Validol; Citramon; Nurofen; Askorbin; Aktivləşdirilmiş kömür; Suprastin; Klaritin; Dimedrol; Levomekol; Voltaren; Bepanten; Mezim; Furasilin; Tavegil; Zirtek; Fastum
Novi:
1. Ketonal
2. Nimesil
3. Spazmalgon
4. Pentalgin
5. Teraflu
6. Coldrex
7. Antigrippin
8. Fervex
9. Strepsils
10. Lazolvan
11. Ambroksol
12. Amoksisilin
13. Sumamed
14. Nistatin
15. Linex
16. Smekta
17. Loperamid (İmodium)
18. Festal
19. Omeprazol
20. Almagel
21. Maalox
22. Korvalol
23. Valeriana
24. Persen
25. Glisin
26. Magne B6
27. Omega-3
28. Kardiomagnil
29. Fenistil
30. Pantenol
31. Solkoseril
32. Troksevazin
33. Finalgon
34. Aciklovir
35. Zovirax
36. Hidrokortizon
37. Klotrimazol
38. Betadin
39. Nazivin
40. Otrivin
41. Galazolin
42. Arbidol
43. Kagocel
44. Anaferon
45. Viferon
46. Tamiflu
47. Flukonazol

### K1103_01 – Adını çək peşələri, ​​sağlamlıq sahəsində işləyən (həkim-mütəxəssis ixtisasları istisna olmaqla).
Granice: Yalnız sağlamlıq sahəsindəki peşələr; kardioloq, cərrah və s. kimi həkim-mütəxəssis ixtisasları sayılmır; ümumi "həkim" sayılır.
Osnovni popis: həkim; tibb bacısı; eczaçı; feldşer; laborant; fizioterapevt; sanitar; masajçı; mama; protezçi; optometrist; qan götürən
Novi:
1. Stomatoloq (diş həkimi)
2. Psixoloq
3. Loqoped
4. Diyetoloq
5. Kinezioterapevt
6. Rentgen laborantı
7. Təcili yardım feldşeri
8. Hospital qulluqçusu
9. Baxıcı
10. Tibb qardaşı
11. Anestezist
12. Operasiya bacısı
13. Dərman satıcısı (aptek işçisi)
14. Kosmetoloq
15. Veteriner
16. Aptek müdiri
17. Tibb qeydiyyatçısı
18. Podoloq
19. Epidemioloq

### K1104_01 – Adını çək Qafqazda insanların stressdən qurtulmaq və sakitləşmək üçün etdikləri gündəlik fəaliyyəti, hobbini və ya istirahət üsulunu.
Granice: Fəaliyyət və ya hobbi sayılır; dərman bitkiləri, içkilər və yemək sayılmır.
Osnovni popis: çayxanada oturmaq; musiqi dinləmək; gəzinti; dağa qalxmaq; nərd oynamaq; hamama getmək; balıq tutmaq; kitab oxumaq; bağda işləmək; saz çalmaq; ailə ilə söhbət etmək; xalça toxumaq; dənizdə üzmək
Novi:
1. yoga
2. meditasiya
3. qaçış
4. velosiped sürmək
5. şahmat oynamaq
6. domino oynamaq
7. çiçək becərmək
8. it gəzdirmək
9. rəsm çəkmək
10. şeir yazmaq
11. yemək bişirmək
12. çay içmək
13. dostlarla görüşmək
14. qonaq getmək
15. alış-veriş
16. kinoya getmək
17. film izləmək
18. serial izləmək
19. video oyun oynamaq
20. teatra getmək
21. konsertə getmək
22. rəqs etmək
23. mahnı oxumaq
24. piano çalmaq
25. gitara çalmaq
26. kamança çalmaq
27. duduk çalmaq
28. parkda gəzmək
29. çimərliyə getmək
30. piknik
31. kabab bişirmək (mangal)
32. meşəyə getmək
33. kənddə vaxt keçirmək
34. məscidə getmək (namaz qılmaq)
35. kilsəyə getmək
36. sauna
37. masaj
38. yatmaq
39. naxış tikmək
40. foto çəkmək
41. krossvord həll etmək
42. kart oyunu
43. atçılıq
44. dulusçuluq
45. ağac oymaq
46. kolleksiya toplamaq
47. marka toplamaq
48. nəvələrlə oynamaq

### K1106_01 – Adını çək əşyanı ki, Qafqazdakı evlərin hamamında tez-tez olur.
Granice: Yalnız əşyalar (alətlər, aksesuarlar, mebel). Sabun, şampun, diş məcunu kimi məhsullar, bitkilər və bədən təmizliyi vasitələri sayılmır.
Osnovni popis: Dəsmal; Güzgü; Duş başlığı; Vanna; Unitaz; Rakovina; Diş fırçası; Ayaqaltı matı; Vedrə; Süngər; Duş pərdəsi; Sabun qabı; Lif; Pemza daşı; Vantuz
Novi:
1. Hamam şkafı
2. Çamaşır maşını
3. Su qızdırıcısı (boyler)
4. Ventilyator
5. Hamam halısı
6. Dəsmal asılqanı
7. Tualet kağızı tutacağı
8. Tualet fırçası
9. Rəf
10. Çamaşır səbəti
11. Zibil qabı
12. Kran
13. Qarışdırıcı
14. Duş kabinası
15. Bide
16. Xalat asılqanı
17. Tas
18. Çömçə
19. Saç qurutma maşını
20. Daraq
21. Radiator
22. Lampa
23. Stəkan

### K1106_02 – Adını çək ətir markasını ki, Qafqazda (Ermənistan, Azərbaycan, Gürcüstan) mağazalarda satılır.
Granice: Yalnız marka adı, məhsulun adı (məsələn, "Sauvage") sayılmır. Yalnız ətir və parfüm markaları, geyim və ya saat markaları sayılmır, əgər ətir xətti yoxdursa.
Osnovni popis: Chanel; Dior; Gucci; Armani; Hugo Boss; Calvin Klein; Versace; Yves Saint Laurent; Givenchy; Dolce & Gabbana; Lacoste; Burberry; Prada; Bvlgari; Tom Ford; Avon; Hermès; Lancôme; Guerlain; Estée Lauder; Oriflame; Moschino; Azzaro; Paco Rabanne; Davidoff; Lattafa
Novi:
1. Montblanc
2. Jean Paul Gaultier
3. Carolina Herrera
4. Issey Miyake
5. Kenzo
6. Nina Ricci
7. Thierry Mugler
8. Michael Kors
9. Marc Jacobs
10. Ralph Lauren
11. Tommy Hilfiger
12. Elizabeth Arden
13. Clinique
14. Creed
15. Maison Margiela
16. Narciso Rodriguez
17. Chloé
18. Cartier
19. Roberto Cavalli
20. Valentino
21. Joop!
22. Dunhill
23. Cerruti
24. Rochas
25. Lanvin
26. Yves Rocher
27. Rasasi
28. Armaf
29. Faberlic
30. Brocard
31. Novaya Zarya
32. Krasnaya Moskva
33. Dzintars
34. Guess
35. Diesel
36. Escada
37. Mexx
38. Byredo
39. Amouage
40. Montale
41. Nishane
42. Mancera
43. Initio
44. Xerjoff
45. Kilian
46. Mary Kay
47. Natura

### K1201_01 – Adını çək Qafqazda geniş geyilən isti palto və gödəkçə növünü.
Granice: Yalnız paltar növləri (palto, gödəkçə, parka və s.); materiallar, rənglər və markalar sayılmır.
Osnovni popis: Palto; Gödəkçə; Puxa gödəkçə; Parka; Dəri gödəkçə; Kürk palto; Anorak; Bomber; Şinel; Çuxa; Çərkəz paltarı; Tulup
Novi:
1. Plaş
2. Trençkot
3. Pencək
4. Jilet
5. Dublyonka
6. Qoyun dərisi paltosu
7. Yun palto
8. Aşağı gödəkçə
9. Flis gödəkçə
10. Jinsi gödəkçə
11. Qapüşonlu gödəkçə
12. Kamzol
13. Pançu
14. Pelerin
15. Arxalıq
16. Hərbi gödəkçə
17. Duffle palto
18. Külək gödəkçəsi
19. Yağış gödəkçəsi
20. Xalat

### K1202_01 – Adını çək idman geyimlərini (idman zamanı geyilən paltarları)
Granice: Yalnız idman və məşq zamanı geyilən paltar; ayaqqabı, papaq və digər aksesuarlar sayılmır.
Osnovni popis: idman şalvarı; şort; futbolka; idman kostyumu; svitşot; hudi; leqqinqs; üzgüçülük kostyumu; idman büstqalteri; velosiped şortu; jersi; qolsuz köynək; rəşgard; kompressiya şortu
Novi:
1. Eşofman
2. Eşofman şalvarı
3. Külək geçirməyən gödəkçə (vetrovka)
4. Futbol köynəyi
5. Futbol şortu
6. Basketbol köynəyi
7. Qaçış şortu
8. Termal alt paltarı
9. Kompressiya köynəyi
10. İdman corabı
11. Tayts
12. Yoga şalvarı
13. Üzgüçülük şortu
14. Gimnastika trikosu
15. Karate forması (kimono)
16. Dzüdo forması
17. Taekvondo forması
18. Güləş trikosu
19. Boks şortu
20. Velosiped köynəyi
21. Xizək kombinezonu
22. Tennis ətəyi
23. Tennis köynəyi
24. Balet trikosu
25. İdman gödəkçəsi

### K1202_02 – Adını çək üst geyim növlərini (bədənin yuxarı hissəsinə geyilən paltarları)
Granice: Bədənin yuxarı hissəsinə geyilən köynək, bluza, sviter və digər üst paltarlar; şalvar, ətək, gödəkçə və palto sayılmır.
Osnovni popis: köynək; futbolka; bluza; polo; sviter; hudi; kofta; svitşot; qolsuz köynək; kroptop; tunika; jilet
Novi:
1. Uzun qollu köynək
2. Qısa qollu köynək
3. Maykə
4. Cemper
5. Pulover
6. Boğazlı sviter
7. Qolf
8. Kapüşonlu kofta
9. Rəsmi köynək
10. Ağ köynək
11. Jinsi köynək
12. Flanel köynək
13. Pijama üstü
14. İdman köynəyi
15. Korset
16. Yelək

### K1203_01 – Adını çək ayaqqabı markasını və ya ayaqqabı istehsal edən şirkəti ki, Gürcüstanda, Ermənistanda və ya Azərbaycanda tanınır.
Granice: Yalnız ayaqqabı istehsal edən marka və ya şirkət sayılır; idman və ya geyim markası yalnız ayaqqabı da istehsal edirsə sayılır; ayaqqabı mağazaları və satış zəncirləri sayılmır.
Osnovni popis: Nike; Adidas; Puma; Reebok; Converse; Vans; Crocs; New Balance; Bata; Skechers; Timberland; Clarks; Geox; Dr. Martens; Asics; Birkenstock; Ugg; Fila; Kappa; Havaianas; Hush Puppies; Ecco; Salomon; Camper; Lotto; Hummel
Novi:
1. Under Armour
2. Merrell
3. Columbia
4. The North Face
5. Jack Wolfskin
6. Mizuno
7. Saucony
8. Brooks
9. Hoka
10. Joma
11. Umbro
12. Diadora
13. Champion
14. Lacoste
15. Tommy Hilfiger
16. Tamaris
17. Rieker
18. Remonte
19. Gabor
20. Salamander
21. Lloyd
22. Pikolinos
23. Marco Tozzi
24. Caprice
25. Ara
26. Tods
27. Church's
28. Ferragamo
29. Jimmy Choo
30. Christian Louboutin
31. Manolo Blahnik
32. Superga
33. Keds
34. Mephisto
35. Fitflop
36. Rockport
37. Caterpillar
38. Mustang
39. Gucci
40. Prada
41. Louis Vuitton
42. Versace
43. Armani
44. Balenciaga

### K1204_01 – Adını çək ev üçün parça əşyasını, ki, yataqda, hamamda və ya süfrədə işlənir.
Granice: Yalnız ev tekstili (yataq, hamam, süfrə, pəncərə); geyim və parça materialının adı sayılmır.
Osnovni popis: Dəsmal; Çarşaf; Yorğan; Balış üzü; Pərdə; Süfrə örtüyü; Salfet; Xalça; Palaz; Adyal; Dəstərxan; Cecim
Novi:
1. Yataq dəsti
2. Yorğan üzü
3. Yastıq
4. Döşək üzü
5. Pled
6. Çarpayı örtüyü
7. Divan örtüyü
8. Mətbəx dəsmalı
9. Üz dəsmalı
10. Hamam xalatı
11. Peştəmal
12. Qab dəsmalı
13. Qazan tutan
14. Önlük
15. Gecə pərdəsi
16. Jalüz
17. Roller pərdə
18. Duş pərdəsi
19. Divar xalçası
20. Kilim
21. Gəbə
22. Mütəkkə
23. Yun yorğan
24. Pambıq yorğan
25. Lələk yorğan
26. Lələk yastıq
27. Rezinli çarşaf
28. Yolluq
29. Dekorativ yastıq
30. Yataq örtüyü
31. Kəlağayı

### K1204_02 – Adını çək parça üzərində naxış növünü, ki, geyimdə və ev parçalarında tez-tez rast gəlinir.
Granice: Yalnız naxışın adı (zolaq, damalı, buta və s.); parçanın rəngi və materialı sayılmır.
Osnovni popis: Zolaq; Damalı; Buta; Gül naxışı; Nöqtəli; Həndəsi; Leopard; Heyvan dərisi; Xallı; Zigzaq
Novi:
1. Kvadrat
2. Dalğalı
3. Qaz ayağı
4. Çiçək
5. Palma
6. Paisley
7. Ornament
8. Üçbucaq
9. Dairə
10. Nöqtə
11. Ürək
12. Kamuflyaj
13. Zebra
14. Ilan dərisi
15. Romb
16. Şahmat
17. Şotland qəfəsi
18. Kareli
19. Qəfəs
20. İkat
21. Batik
22. Meandr
23. Tikmə
24. Qobelen
25. Pied-de-poule

### K1301_01 – Adını çək casus filminin və ya casus serialının adını.
Granice: Yalnız filmin və ya serialın adı. Personajların, aktyorların və rejissorların adları sayılmır.
Osnovni popis: Skyfall; Casino Royale; Goldfinger; Dr. No; From Russia with Love; Spectre; Mission: Impossible; The Bourne Identity; Kingsman: The Secret Service; Octopussy; Salt; Johnny English; Spy; Tinker Tailor Soldier Spy; Atomic Blonde; Mata Hari; Homeland; The Americans; Killing Eve; The Night Manager; Seventeen Moments of Spring
Novi:
1. No Time to Die
2. Quantum of Solace
3. Die Another Day
4. The World Is Not Enough
5. Tomorrow Never Dies
6. GoldenEye
7. Licence to Kill
8. The Living Daylights
9. A View to a Kill
10. Moonraker
11. The Spy Who Loved Me
12. Live and Let Die
13. Diamonds Are Forever
14. You Only Live Twice
15. Thunderball
16. On Her Majesty's Secret Service
17. The Bourne Supremacy
18. The Bourne Ultimatum
19. Jason Bourne
20. True Lies
21. Mr. & Mrs. Smith
22. Red Sparrow
23. The Man from U.N.C.L.E.
24. Argo
25. Bridge of Spies
26. Spy Game
27. Enemy of the State
28. North by Northwest
29. Get Smart
30. Austin Powers
31. Alias
32. 24
33. Prison Break
34. Archer
35. Spooks
36. Deutschland 83
37. Fauda
38. Slow Horses
39. Munich
40. The Gray Man
41. Red Notice
42. Mission: Impossible - Fallout
43. Mission: Impossible - Ghost Protocol
44. Mission: Impossible - Rogue Nation
45. Kingsman: The Golden Circle

### K1301_02 – Adını çək real mafioz, quldur və ya qanunsuz hərəkətləri ilə tanınmış real şəxsin adını.
Granice: Yalnız real tarixi cinayətkarlar və ya xalq quldurları. Uydurma personajlar və əfsanəvi qəhrəmanlar sayılmır.
Osnovni popis: Al Capone; Pablo Escobar; Lucky Luciano; Joaquín Guzmán; Jesse James; Billy the Kid; John Dillinger; Koroğlu; Stenka Razin; Bugsy Siegel; Ned Kelly
Novi:
1. Butch Cassidy
2. Sundance Kid
3. Bonnie and Clyde
4. Bonnie Parker
5. Clyde Barrow
6. Baby Face Nelson
7. Machine Gun Kelly
8. John Gotti
9. Carlo Gambino
10. Meyer Lansky
11. Frank Costello
12. Charles Manson
13. Jack the Ripper
14. Ted Bundy
15. Jeffrey Dahmer
16. Pancho Villa
17. Emiliano Zapata
18. Nestor Mahno
19. Salvatore Giuliano
20. Toto Riina
21. Carlos the Jackal
22. Whitey Bulger
23. Griselda Blanco
24. Frank Abagnale
25. Charles Ponzi
26. Bernie Madoff
27. Osama bin Laden
28. Qaçaq Nəbi
29. Qaçaq Kərəm
30. Qaçaq Süleyman
31. Qaçaq Hacı Qara
32. Qatır Məmməd
33. Kamo
34. Jaba Ioseliani

### K1304_01 – Adını çək qorxu filmlərinin canavarını, qatilini və ya şər personajını.
Granice: Yalnız qorxu filmlərinin personajları (canavar, qatil, vampir, ruh, kukla və s.). Aktyorların adları və filmlərin özləri sayılmır.
Osnovni popis: Drakula; Frankenşteynin canavarı; Freddi Kruger; Cason Vurhiz; Maykl Mayers; Pennivays; Çaki; Nosferatu; Samara; Mumiya; Qurd adam; Pinhead; Annabelle; Ksenomorf
Novi:
1. Leatherface
2. Ghostface
3. Jigsaw
4. Candyman
5. Predator
6. Sadako
7. Valak
8. Damien
9. Carrie
10. Hannibal Lecter
11. Norman Bates
12. Babadook
13. Slender Man
14. Wendigo
15. Krampus
16. La Llorona
17. Zombi
18. Vampir
19. Cadugər
20. Hortlaq
21. Skelet
22. Cin
23. Xəyal
24. Banshee
25. Count Orlok

### K1304_02 – Adını çək üç və ya daha çox filmdən ibarət məşhur film seriyasını.
Granice: Yalnız üç və ya daha çox filmi olan seriyalar. Tək film, iki hissəli film və TV serialları sayılmır.
Osnovni popis: Ulduz döyüşləri; Harri Potter; Həlqələrin Ağası; Ceyms Bond; Sürətli və Qəzəbli; Qeyri-mümkün missiya; Matrix; Karib dənizinin quldurları; Oyuncaq hekayəsi; Yura dövrü; Gələcəyə qayıdış; Terminator; Şrek; İndiana Cons; Rokki; Evdə tək qalmış; Buz dövrü; Kunq-fu Panda
Novi:
1. Hörümçək adam
2. İntiqam alanlar
3. Dəmir adam
4. Thor
5. Kapitan Amerika
6. Betmen
7. Supermen
8. X-adamlar
9. Kainat qoruyucuları
10. Hobbit
11. Narniya salnamələri
12. Aclıq oyunları
13. Alacakaranlıq
14. Divergent
15. Labirint qaçışı
16. Çığlıq
17. Cümə 13
18. Dəhşətli kabus
19. Halloween
20. Mişar
21. Paranormal fəaliyyət
22. Conjuring
23. İnsidiyoz
24. Təmizləmə
25. Yadplanetli
26. Yırtıcı
27. Robocop
28. Meymunlar planeti
29. Mad Max
30. Rambo
31. Ölümcül silah
32. Sərt qoz
33. Qara geyimli adamlar
34. John Wick
35. Taken
36. Madaqaskar
37. Dəhşətli mən
38. Maşınlar
39. Hotel Transilvaniya
40. Əjdahanı necə əhlilləşdirmək
41. Mumiya
42. Okeanın on bir
43. Çənələr
44. Kinq-Konq
45. Godzilla
46. Taksi
47. Minyonlar
48. Jumanji
49. Scooby-Doo

### K1306_01 – Adını çək uşaqlıqda baxılan uşaq serialı və ya cizgi filminin adı
Granice: Yalnız uşaqlar üçün hazırlanmış seriallar və cizgi serialları sayılır, istənilən onillikdən; tək filmlər, kitablar və komikslər sayılmır.
Osnovni popis: Tom və Cerri; Vinni-Pux; Çeburaşka; Kroko Gena; Yeralaş; Masha və Ayı; Smeshariki; Pokemon; DuckTales
Novi:
1. Nu, pogodi!
2. Luntik
3. Fiksiklər (Fixiki)
4. Kolobok
5. Maugli
6. Çip və Deyl
7. Pembe Panter
8. Kapitan Tsubasa
9. Dragon Ball
10. Naruto
11. Sailor Moon
12. Bakuqan
13. Digimon
14. SpongeBob
15. Dexter's Laboratory
16. Ben 10
17. Scooby-Doo
18. Pocoyo
19. Peppa Pig
20. Paw Patrol
21. Barni
22. Teletabbies
23. Sezam küçəsi
24. Mickey Mouse
25. Donald Duck
26. Winx Club
27. Bugs Bunny
28. Looney Tunes
29. Garfield
30. Sonic
31. Mutant Ninja Turtles
32. Simpsonlar
33. Spider-Man
34. Batman
35. Çipollino
36. Belka və Strelka

### K1306_02 – Adını çək son 15 ildə striminq platformalarında (Netflix, HBO Max, Disney+ və s.) çıxmış xarici serialın adı
Granice: Yalnız xarici serial adları sayılır; filmlər, Azərbaycan, Türkiyə və ya başqa yerli istehsallı seriallar və 15 ildən əvvəl yayımlanmış seriallar sayılmır.
Osnovni popis: Squid Game; Stranger Things; The Crown; Money Heist; Wednesday; The Witcher; Bridgerton; Dark; Black Mirror; Ted Lasso
Novi:
1. Narcos
2. Game of Thrones
3. Breaking Bad
4. Better Call Saul
5. The Mandalorian
6. House of the Dragon
7. The Last of Us
8. The Boys
9. Euphoria
10. The Walking Dead
11. Peaky Blinders
12. The Queen's Gambit
13. Sherlock
14. Vikings
15. Lucifer
16. Sex Education
17. You
18. Emily in Paris
19. Elite
20. Vis a Vis
21. The Handmaid's Tale
22. Westworld
23. Succession
24. The Office
25. Friends
26. Narcos: Mexico
27. Ozark
28. Mindhunter
29. Loki
30. WandaVision
31. Arcane
32. Cyberpunk: Edgerunners
33. Attack on Titan
34. Death Note
35. One Piece
36. Shadow and Bone
37. Vikings: Valhalla
38. All of Us Are Dead
39. Alice in Borderland
40. Hellbound
41. Kingdom
42. Vincenzo
43. Crash Landing on You
44. Heartstopper

### K1401_01 – Adını çəkin Qafqazda tanınan qadın solo müğənnilər
Granice: Yalnız qadın solo ifaçılar, istənilən ölkədən; qruplar və kişi müğənnilər sayılmır.
Osnovni popis: Madonna; Beyoncé; Shakira; Céline Dion; Whitney Houston; Mariah Carey; Adele; Rihanna; Lady Gaga; Britney Spears; Taylor Swift; Dua Lipa; Ariana Grande; Cher; Björk; Sevda Alekperova; Aygün Kazımova; Sirusho; Iveta Mukuchyan
Novi:
1. Katy Perry
2. Selena Gomez
3. Miley Cyrus
4. Billie Eilish
5. Alicia Keys
6. Christina Aguilera
7. Jennifer Lopez
8. Pink
9. Kylie Minogue
10. Amy Winehouse
11. Lana Del Rey
12. Sia
13. Rita Ora
14. Jessie J
15. Nicki Minaj
16. Cardi B
17. Doja Cat
18. Olivia Rodrigo
19. Sezen Aksu
20. Ajda Pekkan
21. Hadise
22. Sertab Erener
23. Gülşen
24. Brilliant Dadashova
25. Röya
26. Samira Əfəndi
27. Flora Kərimova
28. Zeynəb Xanlarova
29. Rübabə Muradova
30. Fərqanə Qasımova
31. Sevda Ələkbərzadə
32. Nigar Camal
33. Aysel Məmmədova
34. Allə Pugaçova
35. Zemfira
36. Natali
37. Alsou
38. Nino Katamadze
39. Tamar Gverdtsiteli
40. Sopho Khalvashi
41. Tamta
42. Katie Melua
43. Rosa Linn
44. Anna Vissi
45. Inna
46. Loreen
47. Conchita Wurst
48. Dalida
49. Edith Piaf
50. Helena Paparizou

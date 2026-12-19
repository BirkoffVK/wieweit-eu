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

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-ISTOK\dopuna\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### D0104_01 – Adını çək Qafqazda (Ermənistan, Azərbaycan və ya Gürcüstanda) düzənlik, ovalıq, çöl və ya bataqlıq kimi adlı düz təbii ərazini.
Granice: Yalnız adı olan düz və ya az dağlıq təbii ərazilər (ovalıq, düzənlik, çöl, bataqlıq) sayılır; dağ silsilələri, dağlar, təpələr, tək şəhərlər və göllər sayılmır.
Osnovni popis: Muğan düzü; Şirvan düzü; Qarabağ düzü; Kür-Araz ovalığı; Ararat düzü; Kolxida ovalığı; Lənkəran ovalığı; Mil düzü; Salyan düzü; Samur-Dəvəçi ovalığı; Alazani vadisi; Kolxida bataqlıqları; Ceyrançöl
Novi:
1. Qanıx-Əyriçay vadisi (Qanıx-Həftəran düzü; Alazan-Həftəran vadisi)
2. Gəncə-Qazax düzü (Gəncə-Qazax ovalığı)
3. Kartli düzü (Kartli ovalığı; Kartli vadisi)
4. Kaxetiya düzü (Kaxeti vadisi; Kaxetiya ovalığı)
5. Şirak düzü (Şirak çölü; Şirak ovalığı)
6. Qobustan düzü (Qobustan çölü)
7. Sədərək düzü (Sədərək ovalığı)
8. Arazboyu düzü (Araz ovalığı; Araz düzü)
9. Qanıx düzü (Alazan düzü)
10. Qusar maili düzənliyi (Qusar düzü)
11. Ağstafa düzü (Ağstafa ovalığı)
12. Şərur düzü (Şərur ovalığı)
13. Acınohur çölü (Acınohur düzü)
14. Qaradaş düzü
15. Qarayazı düzü (Qarayazı çölü; Qarayazı meşəsi)
16. Quba-Xaçmaz düzənliyi (Xəzərsahili düzənlik)
17. Aşağı Kartli düzü (Kvemo Kartli düzü)
18. Şida Kartli düzü (Şida Kartli ovalığı)
19. Samur-Yalama düzü (Samur-Yalama ovalığı)
20. Pambak çölü (Aparan düzü)

### D0205_01 – Adını deyin: Avropanın ən uzun çaylarından biri.
Granice: Sayılır: Avropada axan böyük çaylar, o cümlədən Avropa-Asiya sərhədində axan çaylar. Sayılmır: göllər, kanallar, kiçik çaylar və Qafqazın çayları.
Osnovni popis: Volqa; Dunay; Dnepr; Don; Ural; Kama; Pechora; Reyn; Elba; Visla; Dnestr; Loara; Po; Rona; Sena; Odra; Tejo; Ebro
Novi:
1. Oka
2. Moselle (Mozel)
3. Main (Mayn)
4. Neman (Nemunas)
5. Daugava (Qərbi Dvina)
6. Sava
7. Tisa (Tissa)
8. Drava (Drau)
9. Maas (Meuse)
10. Duero (Douro)
11. Qvadalkivir (Guadalquivir)
12. Qarona (Garonne)
13. Şeldt (Scheldt)
14. Vyatka
15. Qərbi Bug (Bug)
16. Narva
17. Prut
18. Sirett (Siret)
19. Morava
20. Vardar
21. Mariça (Evros; Meriç)
22. Inn
23. Şimali Dvina
24. Mezen
25. Onega
26. Neva
27. Volxov
28. Weser (Vezer)
29. Ems
30. Tibr (Tevere)
31. Adige
32. Arno
33. Vltava (Moldau)
34. Şannon (Shannon)
35. Temza (Thames)
36. Severn
37. Kuban
38. Terek

### D0302_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda dəmir yolunda stansiyada və ya qatarda işləyən peşəni və ya vəzifəni.
Granice: Sayılır: dəmir yolu işçilərinin peşə və vəzifə adları, stansiyada və ya qatarda işləyənlər. Sayılmır: şirkət və stansiya adları, qatarda yalnız səyahət edən sərnişin, dəmir yolu ilə əlaqəsi olmayan peşələr.
Osnovni popis: Maşinist; Provodnik; Kassir; Stansiya rəisi; Növbətçi; Köməkçi maşinist; Yük işçisi; Siqnalçı; Relsçi; Mühafizəçi; Təmizlikçi; Bufetçi; Strelkaçı
Novi:
1. Konduktor (Qatar rəisi; Vaqon rəhbəri)
2. Bilet nəzarətçisi (Nəzarətçi; Kontrolyor)
3. Vaqon təmirçisi (Slesar; Vaqon slesarı)
4. Elektrik (Elektrik montyoru; Kontakt şəbəkəsi elektriki)
5. Yol bələdçisi (Yol bələdçi)
6. Sürücü köməkçisi (Maşinist köməkçisi)
7. Lokomotiv briqadası (Lokomotiv briqadiri)
8. Vaqon yoxlayıcısı (Vaqon baxıcısı; Vaqonların texniki baxışçısı)
9. Qatar briqadiri (Briqadir)
10. Polis (Dəmir yolu polisi; Sərhəd keşikçisi)
11. Saxlayıcı (Qapıçı; Giriş nəzarətçisi)
12. Aşpaz (Vaqon-restoran aşpazı; Ofisiant)
13. Satıcı (Qatarda satıcı; Dəmiryol satıcısı)
14. Aparıcı (Elan işçisi; Diktor)
15. Xidmət məmuru (Məlumat bürosu işçisi; Məlumatçı)
16. Manevr dispetçeri (Manevrçi)
17. Dəmiryolçu (Dəmir yol işçisi)
18. Kassir köməkçisi (Biletsatan)
19. Texniki işçi (Mühəndis; Texnik)
20. Qatar komandiri
21. Poçt işçisi (Poçt vaqonu işçisi)
22. Həkim (Tibb işçisi; Medikal işçi)
23. Çay verən (Vaqon çaybişirəni; Çaycı)
24. Sərnişin xidməti işçisi

### D0303_01 – Adını çək avtomobilin hər hansı hissəsi və ya əlavə avadanlığı
Granice: Avtomobilin istənilən detalı və ya aksesuarı, içəridə və ya kənarda (mühərrik, təkər, qapı, fənər, kondisioner və s.). Avtomobil markaları, modelləri, yanacaq növləri və yol qaydaları sayılmır.
Osnovni popis: Mühərrik; Təkər; Sükan; Əyləc; Əyləc pedalı; Qaz pedalı; Əl əyləci; Güzgü; Fənər; Stop-fənər; Siqnal; Kapot; Bagaj; Qapı; Pəncərə; Ön şüşə; Arxa şüşə; Silecək; Bamper; Radiator; Akkumulyator; Generator; Starter; Şam; Filtr; Amortizator; Disk; Spoyler; Ehtiyat təkər; Təhlükəsizlik kəməri; Oturacaq; Sürətlər qutusu; Debriyaj; Yanacaq çəni; Egzoz; Kardan valı; Mərkəzi qıfıl; Kondisioner; Radio; Sensor; Odometr; Kül qabı; Buksir qarmağı; Yanğınsöndürən; Qar zənciri
Novi:
1. Porşen (Piston)
2. Silindr
3. Karbüratör (Karbyurator)
4. İnjektor
5. Yanacaq nasosu (Benzin nasosu)
6. Su nasosu
7. Termostat
8. Turbo (Turbokompressor)
9. Katalizator
10. Susdurucu (Qlushitel)
11. Salon filtri
12. Sükan reykası (Sükan sütunu)
13. Stabilizator
14. Şarovoy (Şarovoy opora)
15. Podşipnik (Rulman)
16. Cant (Təkər diski)
17. Təkər qapağı (Kolpak)
18. Domkrat (Qarğa ayağı)
19. Nömrə nişanı
20. Ön panel (Torpedo)
21. Spidometr (Sürət göstəricisi)
22. Tahometr
23. Siqaret yandırıcısı (Prikuritel)
24. USB portu
25. Naviqator (GPS)
26. Videoqeydiyyatçı (Registrator)
27. Park radarı (Parktronik)
28. Arxa kamera
29. Siqnalizasiya
30. Hava yastığı (Eyrbaq)
31. Baş dayağı
32. Qolçaq
33. Günəşlik
34. Salon güzgüsü
35. Duman fənəri
36. Povorotnik (Dönmə siqnalı)
37. Pəncərə qaldırıcı
38. Qapı dəstəyi
39. Qapı qıfılı
40. Lyuk (Dam lyuku)
41. Dam bagajı
42. Maşın xalçası
43. Oturacaq örtüyü (Çexol)
44. Uşaq oturacağı (Avtokreslo)
45. Soba (Salon sobası)
46. Oturacaq qızdırıcısı
47. Əlcək qutusu (Bardaçok)
48. İlk yardım qutusu (Aptekçə)
49. Qəza nişanı (Avariya nişanı)
50. Buksir tros
51. Kuzov (Gövdə)
52. Şassi
53. Yanacaq qapağı (Bak qapağı)
54. Yağ çubuğu
55. Dirsəkli val (Kolenval)
56. Paylayıcı val
57. Supap (Klapan)
58. Paylayıcı zəncir (Zaman kəməri)
59. Diferensial
60. Reduktor
61. Dam fənəri

### D0304_01 – Adını çək Gürcüstanda, Ermənistanda və ya Azərbaycanda hava limanı terminalında sərnişinin keçdiyi mərhələni və ya terminalda olan yeri.
Granice: Sayılır: sərnişinin terminalda keçdiyi mərhələlər (qeydiyyat, nəzarət, gediş və gəliş) və terminalda olan yerlər (zal, mağaza, kafe, xidmət məntəqəsi). Sayılmır: təyyarə, uçuş növləri, hava limanlarının və ya şəhərlərin adları.
Osnovni popis: Qeydiyyat; Təhlükəsizlik yoxlaması; Pasport nəzarəti; Gömrük; Gediş zalı; Gediş qapısı; Gəliş zalı; Bagaj təhvil masası; Bagaj lenti; Duty-free mağaza; Valyuta mübadilə məntəqəsi; Bilet kassası; İnformasiya masası; VIP zal; Kafe; Tualet; Namaz otağı; Uşaq oyun otağı
Novi:
1. Gözləmə zalı (Gözləmə otağı; Gözləmə sahəsi)
2. Biletlərin yoxlanması (Bilet nəzarəti)
3. Elektron tablo (Uçuş cədvəli; Uçuş tablosu)
4. Bagaj yoxlanışı (Rentgen; Çanta yoxlanışı)
5. Bagaj çəkisi (Bagaj çəkmə; Bagaj qəbulu)
6. Özünəqeydiyyat (Özünəxidmət qeydiyyatı; Kiosk)
7. Onlayn qeydiyyat (Elektron qeydiyyat)
8. Sərnişin xidmətləri (Xidmət məntəqəsi)
9. İtmiş əşyalar bürosu (İtmiş bagaj masası; Bagaj axtarış masası)
10. Apteka (Aptek; Tibb məntəqəsi)
11. Ana və uşaq otağı (Körpə otağı; Analıq otağı)
12. Siqaret otağı (Siqaret çəkmə yeri)
13. Sərnişin avtobusu (Avtobus; Shuttle)
14. Taksi (Taksi dayanacağı; Taksi sifarişi)
15. Dayanacaq (Avtomobil dayanacağı; Parkinq)
16. Bank (Bankomat; ATM)
17. SİM-kart satışı (Mobil operator; SİM satışı)
18. Kitab mağazası (Suvenir mağazası; Suvenir dükanı)
19. Dükan (Mağaza; Ticarət zonası)
20. Wi-Fi zonası (İnternet; Pulsuz Wi-Fi)
21. Telefon doldurma stansiyası (Şarj məntəqəsi; Şarj stansiyası)
22. Daşıyıcı (Hamal; Çanta daşıyıcısı; Bagaj arabası)
23. Metal detektor (Detektor qapısı; Skaner)
24. Viza masası (Viza; Elektron viza)
25. Gömrük bəyannaməsi (Gömrük məntəqəsi; Gömrük zonası)
26. Tranzit zal (Tranzit zona; Transfer)
27. Qarşılama zonası (Qarşılayıcılar zonası; Qarşılama zalı)
28. Otel masası (Mehmanxana masası; Otel rezervasiyası)
29. Otaq icarəsi (Hava limanı mehmanxanası; Kapsula otel)
30. Avtomobil icarəsi (Rent-a-car; Maşın icarəsi)
31. Yük sahəsi (Karqo)
32. Boarding (Minmə; Təyyarəyə minmə)
33. Boşqab (Qida zalı; Food court)
34. Polis məntəqəsi (Mühafizə; Təhlükəsizlik xidməti)
35. Kimyəvi təmizləmə
36. İnformasiya tablosu (Elan lövhəsi; Elanlar)
37. Səs yazısı (Anons; Elan sistemi)
38. Saatlar (Saat)
39. Meyvə-tərəvəz
40. Qaçış zolağı
41. Ödəniş terminalı (Terminal)
42. Təcili yardım (İlk yardım)
43. Qayıtma məntəqəsi (Vergi qaytarma; Tax free)
44. Vergisiz mağaza (Vergisiz alış-veriş)
45. Foto kabin (Foto)
46. Lift (Eskalator; Pilləkən)
47. Bagaj təhvili (Bagaj verilişi; Bagaj qəbulu zonası)
48. Bagaj çanta (Bagaj bükmə; Bagaj paketləmə)

### D0402_02 – Adını çək: Avropadakı adı olan buzlaqlar
Granice: Avropanın istənilən ölkəsindəki adı olan buzlaqlar, o cümlədən Gürcüstanın Qafqaz buzlaqları. Buzlaq olmayan qar sahələri və dağ adları sayılmır.
Osnovni popis: Aletsch; Vatnajökull; Mer de Glace; Pasterze; Jostedalsbreen; Morteratsch; Langjökull; Rhonegletscher; Gergeti; Chalaadi; Devdoraki; Hintereisferner
Novi:
1. Gorner (Gornergletscher)
2. Fiescher (Fiescherbuzlağı)
3. Unteraar
4. Argentière (Arjantyer)
5. Bossons
6. Tour
7. Perito Moreno
8. Svartisen
9. Nigardsbreen (Nigardsbreen buzlağı)
10. Briksdalsbreen
11. Folgefonna
12. Hardangerjøkulen
13. Myrdalsjökull
14. Eyjafjallajökull
15. Hofsjökull
16. Breiðamerkurjökull
17. Svínafellsjökull
18. Skaftafellsjökull
19. Storglaciären
20. Kebnekaise buzlağı
21. Marmolada buzlağı (Marmolada)
22. Presena
23. Forni
24. Adamello buzlağı
25. Ortler buzlağı
26. Vernagtferner
27. Gepatschferner
28. Pitztal buzlağı
29. Stubai buzlağı
30. Hintertux buzlağı
31. Kitzsteinhorn buzlağı
32. Dachstein buzlağı
33. Großglockner buzlağı
34. Zugspitze buzlağı (Schneeferner)
35. Höllentalferner
36. Allalin
37. Trift
38. Triftgletscher
39. Rhône buzlağı
40. Corbassière
41. Tsijiore Nouve
42. Mont Miné
43. Ghiacciaio del Miage (Miage)
44. Brenva
45. Géant buzlağı
46. Lys buzlağı
47. Ossoue
48. Maladeta
49. Aneto buzlağı
50. Pirineylər buzlağı
51. Triglav buzlağı
52. Skuta buzlağı
53. Zemu (Zemu buzlağı)
54. Qərbi Qaraqaya
55. Bezengi (Bezengi buzlağı)
56. Dıxsu (Dıxsu buzlağı)
57. Adıl-Su
58. Qaraqaya
59. Seeba
60. Maly Azau
61. Bolşoy Azau (Azau)
62. Terskol buzlağı (Terskol)
63. Elbrus buzlağı
64. Kazbek buzlağı (Qərqeti buzlağı)
65. Lekzir (Lekzir buzlağı)
66. Adişi (Adişi buzlağı)
67. Ušba buzlağı (Uşba)
68. Tviber
69. Ullu-Auz
70. Karagom (Karaqom)
71. Geneldon
72. Mna (Mna buzlağı)
73. Zopxito (Zopkhito)
74. Kirtişo
75. Çiaura (Çiaurisçeli)
76. Kolka (Koltsa)
77. Abano

### D0501_01 – Adını çək dəniz tətilinə gedəndə çamadana qoyulan əşyanı və ya geyimi.
Granice: Yalnız əşya və geyim sayılır; yemək və içki sayılmır, yalnız sahil tətili üçün aid olan şeylər.
Osnovni popis: Çimmə kostyumu; Günəş kremi; Dəsmal; Şlepkə; Günəş eynəyi; Günəş papağı; Şort; Plyaj çantası; Dodaq balzamı; Pareo; Şnorkel maskası; Şişirilən döşək; Aloe gel; Qum kürəyi və vedrəsi; Qulaq tıxacı
Novi:
1. Şalvar (Plyaj şalvarı)
2. Plyaj paltarı (Sarafan; Yay paltarı)
3. Plyaj köynəyi (Tişört; Yay köynəyi)
4. Sandal (Yay sandalı)
5. Çimərlik terliyi (Terlik; Vyetnamka)
6. Su ayaqqabısı (Mərcan ayaqqabısı)
7. Plyaj çətiri (Çətir; Günəşdən qoruyan çətir)
8. Plyaj həsiri (Həsir; Plyaj döşəyi)
9. Şəffaf çanta (Su keçirməz çanta; Quru çanta)
10. Su altı kamerası (Su keçirməz telefon qabı)
11. Qulaq tıxacları (Üzgüçülük qulaq tıxacı)
12. Üzgüçülük papağı (Rezin papaq)
13. Üzgəc (Üzgəclər; Ласты)
14. Şişmə çevrə (Şişirdilən çevrə; Üzgüçülük çevrəsi)
15. Şişmə top (Plyaj topu; Su topu)
16. Qolluq (Uşaq qolluqları; Şişmə qolluq)
17. Soyuducu çanta (Termos; Termo çanta)
18. Sürüşmə əleyhinə paltar (Lycra köynək; Rashguard)
19. Günəş sonrası krem (Bronz kremi; Bronzlaşdırıcı yağ)
20. Günəş yağı (Bədən yağı)
21. Dodaq qoruyucusu
22. Anti-mosquito (Sineksavar; Ağcaqanad əleyhinə krem)
23. Qalın cib (Pul qabı; Su keçirməz pul kisəsi)
24. Telefon qabı
25. Plyaj ayaqqabısı
26. Saman papaq (Plyaj şlyapası; Şlyapa)
27. Telefon şarj cihazı (Powerbank)
28. Kitab (Jurnal; Oxu kitabı)
29. Saç bağı (Saç aksesuarları; Saç bandı)
30. Dərman (Ilk yardım dəsti; Dərman qutusu)
31. Qıvrım (Qum çantası; Qum əleyhinə çanta)
32. Şüşə (Su şüşəsi; Termos şüşə)
33. Üz qoruyucusu (Başı örtmək; Üz örtüyü)
34. Dəstə (Mayo dəsti)
35. Geyinmək paltarı (Dəyişmək paltarı; Əlavə paltar)
36. Bürüncək (Pançno; Plyaj örtüyü)
37. Sandalet
38. Yastıq (Şişmə yastıq)
39. Qaz yandırıcı (Cibə sığan çadır; Plyaj çadırı)
40. Bədən suyu (Duş geli; Şampun)
41. Saç qurutma (Daraq; Fırça)
42. Parfüm (Odekolon)
43. Makiyaj (Kosmetika)

### D0505_01 – Adlandırın dənizdə və ya sahildə tətil zamanı suda və ya su üzərində edilən idman və əyləncə növlərini.
Granice: Sayılır: suda və ya su üzərində edilən idman və əyləncə növləri, hətta sadə üzgüçülük də. Sayılmır: su parkının sürüşkənləri, hovuz üzgüçülük yarışları və suda olmayan fəaliyyətlər (məsələn, çimərlikdə voleybol).
Osnovni popis: Üzgüçülük; Sörfinq; Su xizəyi; Dalğıc; Şnorkel; Kayak; Yelkənçilik; Külək sörfinqi; Uçurtma sörfinqi; Su motosikleti; Banan qayığı; Paraşütlə uçuş; Sup-bord; Flayboard
Novi:
1. Qayıq gəzintisi (Qayıqla gəzmək)
2. Su velosipedi (Katamaran; Su dəvəsi)
3. Skuter (Hidrosikl)
4. Rafting (Çayda raftinq)
5. Balıq tutmaq (Balıqçılıq; Qayıqdan balıq tutmaq)
6. Sualtı ov (Nizə ilə balıq ovu)
7. Akvalanq (Skuba dalışı; Akvalanqla dalış)
8. Kanoe (Kanoe sürmək)
9. Kürək çəkmək (Kürək qayığı; Qayıq kürəyi)
10. Su polosu (Su topu)
11. Su voleybolu
12. Gəmi gəzintisi (Yaxta gəzintisi; Yaxta)
13. Bodiboard (Bodiboarding)
14. Vindsörfinq (Yelkən taxtası)
15. Su atlayışı (Sudan tullanmaq; Qayadan tullanmaq)
16. Üzmə yarışı (Marafon üzgüçülüyü)
17. Sinxron üzgüçülük
18. Su gimnastikası (Akvaaerobika)
19. Sandal sürmək (Qayıq kirayəsi)
20. Şişirilən qayıq (Şişmə qayıq)
21. Çimmək (Dənizdə çimmək; Suda oynamaq)
22. Su topu oynamaq (Suda top oynamaq)
23. Xizək-sörf (Vakbord)
24. Gəmi ilə dəniz turu (Dəniz turu)
25. Delfinlə üzmək (Delfinlərlə üzgüçülük)
26. Dənizdə üzmək (Açıq suda üzgüçülük)
27. Əl ilə çimmək
28. Maska ilə üzmək (Maskalı üzgüçülük)

### D0506_01 – Adlandırın: Avropanın böyük beynəlxalq hava limanları (limanın adı və ya şəhərin adı ilə)
Granice: Yalnız Avropada yerləşən, çoxlu beynəlxalq sərnişin daşıyan böyük hava limanları sayılır; limanın adı və ya onun şəhərinin adı qəbul olunur. Kiçik regional aeroportlar, bağlanmış limanlar və Asiya tərəfində yerləşən hava limanları sayılmır.
Osnovni popis: London Heathrow; Frankfurt; İstanbul Hava Limanı; Paris Şarl de Qoll; Amsterdam Sxiphol; Münhen; Madrid Barayas; Roma Fiumicino; Milan Malpensa; Barselona El Prat; Sürix; Vyana; Sankt-Peterburq Pulkovo; Moskva Şeremetyevo; Moskva Domodedovo; Varşava Şopen; Praqa Vatslav Havel; Budapeşt Ferenc Liszt; Bükreş Henri Koanda; Kiyev Boryspil; Oslo Qardermoen; Helsinki Vantaa; Stokholm Arlanda; Kopenhagen Kastrup; Brüssel; Lissabon Portela; Dublin; Düsseldorf; Berlin Brandenburg; Hamburq; Minsk
Novi:
1. Paris Orli (Orli)
2. London Gatwick (Gatwick)
3. London Stansted (Stansted)
4. London Luton (Luton)
5. Manchester (Mançester)
6. Birmingham
7. Edinburq (Edinburgh)
8. Milan Linate (Linate)
9. Venesiya Marko Polo (Venesiya)
10. Neapol (Naples)
11. Katanya (Catania)
12. Palermo
13. Malaga (Malaga Kosta del Sol)
14. Palma de Malyorka (Palma)
15. Alikante (Alicante)
16. Valensiya (Valencia)
17. Sevilya (Sevilla)
18. Porto
19. Faro
20. Atina (Afina; Eleftherios Venizelos)
21. Selanik (Thessaloniki)
22. Krit (Heraklion)
23. Rodos
24. Korfu
25. Cenevrə (Geneva)
26. Bazel (Basel)
27. Zalsburq (Salzburg)
28. Köln-Bonn (Köln)
29. Ştutqart (Stuttgart)
30. Nürnberq
31. Leypsiq (Leipzig)
32. Hannover
33. Bremen
34. Charleroi
35. Rotterdam
36. Eyndhoven
37. Luxembourg (Lüksemburq)
38. Billund
39. Bergen (Flesland)
40. Göteborq (Landvetter)
41. Tallin
42. Riqa
43. Vilnüs
44. Krakov (Krakow)
45. Qdansk (Gdansk)
46. Bratislava
47. Sofiya
48. Belqrad (Nikola Tesla)
49. Zaqreb
50. Lyublyana
51. Tirana
52. İstanbul Sabiha Gökçən (Sabiha Gökçən)
53. Reykyavik (Keflavik)
54. Nitsa (Nice)
55. Marsel (Marseille)
56. Lion (Lyon)
57. Tuluza (Toulouse)
58. Bilbao
59. Tenerife
60. Las Palmas
61. Ibiza (Kopenhagen Ibiza)

### D0605_01 – Adını çək binanın növünü təyinatına və ya formasına görə.
Granice: Sayılır: bina növləri (məsələn, ev, kilsə, zavod). Sayılmır: konkret tikili adı (məsələn, Qız qalası), binanın hissəsi və tikinti maşını.
Osnovni popis: ev; kilsə; məscid; məktəb; xəstəxana; mağaza; mehmanxana; mənzil binası; villa; zavod; anbar; teatr; muzey; vağzal; restoran; kafe; stadion; ofis; bank; hamam; qala; idman zalı; mədəniyyət evi; kottec; sanatoriya; karvansaray
Novi:
1. bina
2. ibadətxana (sinaqoq)
3. türbə (məqbərə)
4. şəxsi ev (fərdi ev; həyət evi)
5. saray
6. qəsr
7. kazarma
8. məhkəmə binası (məhkəmə)
9. hökumət binası (inzibati bina)
10. bələdiyyə binası
11. kitabxana
12. universitet (institut)
13. uşaq bağçası (bağça)
14. dərman mağazası (aptek)
15. poliklinika (klinika)
16. doğum evi
17. poçt (poçt şöbəsi)
18. aeroport (hava limanı terminalı)
19. avtovağzal (avtobus vağzalı)
20. metro stansiyası
21. gömrük binası
22. yanğınsöndürmə stansiyası
23. polis idarəsi (polis bölməsi)
24. bazar (bazar binası)
25. ticarət mərkəzi (supermarket)
26. kinoteatr (kino)
27. sirk
28. opera teatrı (opera)
29. filarmoniya (konsert zalı)
30. rəsm qalereyası (qalereya)
31. planetarium
32. botanika bağı
33. oranjereya (istixana)
34. elektrik stansiyası
35. dəyirman (su dəyirmanı)
36. kənd təsərrüfatı binası (tövlə; ahıl)
37. qoyun damı
38. quşxana
39. tikinti
40. hostel
41. yataqxana
42. kempinq
43. mağara evi
44. daxma (koma)
45. çardaq
46. qüllə
47. minarə
48. körpü
49. fortifikasiya (müdafiə qülləsi)
50. mavzoley
51. monastır (manastır)
52. kafedral (katedral)
53. kapella (xaç)
54. pagoda
55. çayxana
56. emalatxana (sənətkarlıq emalatxanası)
57. studiya
58. laboratoriya
59. rəsədxana
60. radiostansiya (televiziya mərkəzi)
61. yaşayış kompleksi

### D0803_01 – Adını çək Qafqazda bağda, bostanda və ya bağçada yaşayan və ya tez-tez rast gəlinən həşərat və ya kiçik heyvanı.
Granice: Sayılır həşəratlar, ilbizlər, qurdlar, qurbağalar, kərtənkələlər, siçanlar və kirpi kimi kiçik canlılar; quşlar və iri heyvanlar sayılmır.
Osnovni popis: arı; kəpənək; qarışqa; milçək; ağcaqanad; hörümçək; ilbiz; torpaq qurdu; qurbağa; kərtənkələ; siçan; kirpi; çəyirtkə; cırcırama; xanımböcəyi; kələm kəpənəyi; may böcəyi; əqrəb
Novi:
1. tırtıl (kəpənək qurdu)
2. böcək
3. mamır böcəyi
4. Kolorado böcəyi (kartof böcəyi)
5. bağ qarışqası
6. yarasa
7. bit (yarpaq biti)
8. mənənə
9. tripslər
10. ağ milçək
11. tük qurdu
12. sürünən
13. gürzə
14. dəvədabanı
15. tısbağa
16. vaşaq
17. alaca qurbağa
18. səhra siçanı (çöl siçanı)
19. köstəbək
20. qunduz
21. dələ
22. yer arısı
23. eşşək arısı (zənbur)
24. bumblebee (böyük arı)
25. güvə
26. pərvanə
27. tarla çəyirtkəsi
28. xan qızı
29. gənə
30. cücü
31. bağ hörümçəyi
32. ağcaqanad sürfəsi
33. termit
34. gözəl böcək
35. ladybug
36. sarımsaq böcəyi
37. vəzəri böcək
38. oduncaq böcəyi
39. balqabaq böcəyi
40. yer böcəyi
41. qara böcək
42. mismar böcək
43. alma qurdu (alma güvəsi)

### D0804_01 – Adını çək yataq otağında adətən olan mebel və ya yataq ləvazimatını.
Granice: Yalnız yataq otağında adətən olan əşyalar sayılır (çarpayı, döşək, yorğan, balış, çarşaf, şkaf, komod və s.). Mətbəx, yemək otağı, həyət və hamam əşyaları, habelə mağaza adları sayılmır.
Osnovni popis: Çarpayı; Döşək; Balış; Yorğan; Ədyal; Çarşaf; Yastıqüzü; Döşək örtüyü; Yataq örtüyü; Pled; Şkaf; Komod; Tumba; Güzgü; Abajur; Yataq altı çekmece; Cehiz sandığı
Novi:
1. Çarpayı çərçivəsi (Çarpayı bazası)
2. Uşaq çarpayısı (Beşik)
3. İkimərtəbəli çarpayı
4. Divan (Kozetka; Çarpayı-divan)
5. Yataq dəsti (Çarpayı dəsti)
6. Yorğan üzü (Yorğan örtüyü)
7. Mələfə (Yataq mələfəsi)
8. Pambıq döşək (Yun döşək; Ortopedik döşək)
9. Döşək altlığı (Döşəkaltı)
10. Döşəkağı (Yorğan-döşək)
11. Çiyin yastığı (Boyun yastığı)
12. Yataq çarpayı örtüyü (Çarpayı üstü)
13. Pərdə (Yataq otağı pərdəsi)
14. Qalın pərdə (Blackout pərdə)
15. Planşet
16. Saat (Zəngli saat; Masa saatı)
17. Hava nəmləndirici (Nəmləndirici)
18. Xalça (Yataq otağı xalçası; Palaz)
19. Ayaqaltı (Çarpayı yanında xalça; Kiçik xalça)
20. Makiyaj masası (Tualet masası; Tualet stolu)
21. Kreslo (Kürsü; Yataq otağı kreslosu)
22. Puf (Oturacaq; Tabure)
23. Rəf (Kitab rəfi; Divar rəfi)
24. Çekmece (Çekmeceli komod)
25. Asılqan (Paltar asılqanı)
26. Gecə paltarı (Pijama; Gecə köynəyi)
27. Xalat (Hamam xalatı)
28. Yataq çantası
29. Qapı pərdəsi
30. Dolab (Paltar dolabı)
31. Otaq parfümü (Ətir)
32. Çarpayı yanı masası (Gecə masası)
33. Süfrə
34. Yataq təbəqəsi
35. Yataq taxtı (Taxt; Çarpayı taxtası)
36. Çarpayı başlığı (Başlıq)
37. Çarpayı ayağı
38. Ədyal tikmə (Tikmə örtük)

### D0805_01 – Adını çək Qafqazda insanların evdə müntəzəm təkrarlanan ev işlərindən birini.
Granice: Yalnız evdə gündəlik və ya həftəlik təkrarlanan işlər; təmizlik vasitələri və alətləri, bir dəfəlik təmir və evdən kənar işlər sayılmır.
Osnovni popis: Qab-qacaq yumaq; Paltar yumaq; Ütü etmək; Süpürmək; Yerləri silmək; Xörək bişirmək; Alış-veriş etmək; Zibil çıxarmaq; Çarpayını yığışdırmaq; Otaqları yığışdırmaq; Süfrəni yığışdırmaq; Hamamı və tualeti yuymaq; Tozu silmək; Paltarları qatlamaq; Yataq örtüyünü dəyişmək; Ev heyvanlarını yemləmək; Ev bitkilərinə su vermək; Təndirdə çörək bişirmək; Ev quşlarına yem vermək
Novi:
1. Yemək hazırlamaq (Naharı bişirmək; Nahar hazırlamaq)
2. Səhər yeməyi hazırlamaq (Səhər yeməyi bişirmək)
3. Çay dəmləmək (Çay hazırlamaq)
4. Süfrə açmaq (Süfrəni hazırlamaq; Süfrə qurmaq)
5. Qabları yerləşdirmək (Qab-qacağı yığışdırmaq)
6. Soyuducunu təmizləmək (Soyuducunu yığışdırmaq)
7. Mətbəxi təmizləmək (Mətbəxi yığışdırmaq)
8. Pəncərələri silmək (Pəncərə yumaq)
9. Xalça təmizləmək (Xalça yumaq; Xalçanı çırpmaq)
10. Tozsoranla təmizləmək (Tozsoran çəkmək; Tozsoranlamaq)
11. Mebelin tozunu almaq (Mebel silmək)
12. Paltarları asmaq (Paltarı sərmək; Paltar qurutmaq)
13. Paltarı yığışdırmaq (Paltar yığmaq; Şkafı yığışdırmaq)
14. Corabı yamamaq (Paltarı tikmək; Paltar yamamaq)
15. Ayaqqabı təmizləmək (Ayaqqabıya qulluq)
16. Çörək almaq (Bazara getmək; Bazar etmək)
17. Tərəvəz doğramaq (Tərəvəz təmizləmək)
18. Mürəbbə bişirmək (Qış tədarükü görmək; Turşu qoymaq)
19. Uşaqlara baxmaq (Uşaqları məktəbə hazırlamaq; Uşaq baxımı)
20. Dərs hazırlamaq (Uşaqlara kömək etmək)
21. Çarpayı düzəltmək (Yataq yığışdırmaq)
22. Həyəti süpürmək (Həyəti təmizləmək; Həyəti yığışdırmaq)
23. Pişiyə baxmaq (Pişiyə və ya itə yem vermək; İtə baxmaq)
24. Qurd yeməyi (Quşlara yem vermək)
25. Dükandan alış-veriş (Qida almaq)
26. Ödənişləri etmək (Kommunal ödəniş)
27. Sobanı yandırmaq (Kömür atmaq; Odun gətirmək)
28. Su gətirmək (Su doldurmaq)
29. Nan bişirmək (Xəmir yoğurmaq; Çörək yoğurmaq)
30. Pərdələri yumaq (Pərdə dəyişmək)
31. Mətbəx dəsmalını dəyişmək
32. Süfrə yumaq (Süfrə örtüyünü yumaq)

### D1001_01 – Adını çək avtomobil radiolarını, dinamiklərini və ya gücləndiricilərini istehsal edən markaları.
Granice: Sayılır: markalar ki, avtomobil radioları, dinamikləri və ya gücləndiriciləri istehsal edir. Sayılmır: avtomobil istehsalçıları və yalnız ev audio texnikası ilə tanınan markalar.
Osnovni popis: Pioneer; Sony; JVC; Kenwood; Alpine; JBL; Bose; Blaupunkt; Hertz; Focal; Rockford Fosgate; Clarion; Infinity; Harman Kardon; Kicker; Pyle; Eton; Helix; Mac Audio; Panasonic; Philips; Audison; Phoenix Gold; Ground Zero; Dynaudio; Eclipse
Novi:
1. Sony Xplod (Xplod)
2. Alpine Type-R
3. Pioneer TS
4. JL Audio (JL)
5. MB Quart (MB)
6. Morel
7. Polk Audio (Polk)
8. Boston Acoustics (Boston)
9. Dual
10. Sound Storm (Soundstorm)
11. Soundstream
12. Orion
13. Cadence
14. Power Acoustik
15. Boss Audio (Boss)
16. Planet Audio
17. Lanzar
18. Crunch
19. Cerwin-Vega (Cerwin Vega)
20. Directed Electronics
21. Massive Audio
22. Memphis Audio (Memphis)
23. DD Audio
24. Sundown Audio (Sundown)
25. Skar Audio (Skar)
26. Prology
27. Mystery
28. Supra
29. Avatar
30. Kicx
31. DL Audio
32. Pride
33. Ural
34. Alphard
35. Swat (Swat Audio)
36. Hyundai Mobis (Mobis)
37. Bosch (Bosch Blaupunkt)
38. Becker
39. Grundig
40. Telefunken
41. Magnat
42. Musway
43. Gladen
44. Match
45. Axton
46. Zapco
47. Vibe Audio (Vibe)
48. Mtx Audio (MTX)
49. Rockford
50. Fusion
51. Clarion Marine

### D1002_01 – Adını çək Qafqazda satılan tam elektrik avtomobil modelinin adını.
Granice: Yalnız tam elektrik modellər (batareya ilə, benzin və ya dizel mühərriki olmadan) sayılır; hibrid və plug-in hibrid modellər sayılmır. Yeni və ya ikinci əl bazarda Qafqaz ölkələrində (Gürcüstan, Ermənistan, Azərbaycan) rast gəlinən modellər qəbul olunur, hər model yalnız bir dəfə.
Osnovni popis: Tesla Model 3; Tesla Model Y; Tesla Model S; Tesla Model X; Nissan Leaf; Volkswagen ID.3; Volkswagen ID.4; Hyundai Ioniq 5; Hyundai Kona Electric; Kia EV6; Kia Niro EV; BYD Atto 3; Renault Zoe; Porsche Taycan; Mini Cooper SE; Audi e-tron; Mercedes-Benz EQC; Polestar 2
Novi:
1. BYD Dolphin (Dolphin)
2. BYD Seal (Seal)
3. BYD Han
4. BYD Tang
5. BYD Yuan Plus
6. Hyundai Ioniq (Ioniq Electric)
7. Hyundai Ioniq 6
8. Kia Soul EV (Soul EV)
9. Kia EV9
10. Kia EV3
11. Tesla Cybertruck
12. Volkswagen e-Golf (e-Golf)
13. Volkswagen ID.5
14. Volkswagen ID.Buzz (ID. Buzz)
15. Volkswagen e-Up (e-Up)
16. Audi Q4 e-tron (Q4 e-tron)
17. Audi e-tron GT
18. Audi Q8 e-tron
19. Mercedes EQA
20. Mercedes EQB
21. Mercedes EQE
22. Mercedes EQS
23. BMW i3
24. BMW i4
25. BMW iX
26. BMW iX3
27. Skoda Enyaq (Enyaq)
28. Renault Megane E-Tech (Megane E-Tech)
29. Peugeot e-208 (e-208)
30. Peugeot e-2008
31. Citroën ë-C4
32. Opel Corsa-e (Corsa-e)
33. Opel Mokka-e
34. Fiat 500e (500e)
35. Mazda MX-30
36. Jaguar I-Pace (I-Pace)
37. Volvo XC40 Recharge (Volvo C40)
38. Polestar 3
39. Ford Mustang Mach-E (Mach-E)
40. Chevrolet Bolt (Bolt)
41. Chevrolet Bolt EUV
42. Zeekr 001 (Zeekr)
43. Zeekr 007
44. Xpeng P7 (Xpeng)
45. Xpeng G6
46. Nio ET5 (NIO)
47. Nio ES6
48. Li Auto
49. Geely Geometry C (Geometry C)
50. Geely Galaxy E5
51. Chery eQ (Chery Omoda E5)
52. MG 4 (MG4)
53. MG ZS EV (MG ZS)
54. MG Marvel R
55. Ora Good Cat (Ora)
56. Wuling Mini EV (Hongguang Mini EV)
57. Dongfeng Nammi
58. Aiways U5
59. Lynk and Co
60. Smart EQ (Smart EQ fortwo)
61. Dacia Spring (Spring)
62. Honda e
63. Lucid Air
64. Rivian R1T
65. Lexus UX 300e
66. Toyota bZ4X (bZ4X)
67. Subaru Solterra
68. Cupra Born (Born)
69. Seat Mii electric
70. Zeekr X

### D1506_01 – Adını çək uşaq televiziyasında göstərilən cizgi filminin (multfilmin) və ya cizgi serialın personajını.
Granice: Sayılır: personajlar cizgi filmlərdən və cizgi serialdan. Kitab və komiks personajları, eləcə də yalnız bir ölkədə tanınan personajlar sayılmır.
Osnovni popis: Qurd (Ну, погоди!); Dovşan (Ну, погоди!); Tom; Cerri; Pikaçu; Sünger Bob; Maşa; Goku; Skubi-Du; Mişka (Maşa və ayı); Leonardo (Ninja tısbağalar); Krosh (Smeshariki); Kot Leopold; Bolek
Novi:
1. Çeburaşka (Çeburaşka (Qena Gena))
2. Qena Gena (Krokodil Gena)
3. Vinni Pux (Vinni-Pux)
4. Pyatachok (Donuz Pyatachok)
5. Karlson (Karlsson)
6. Malış (Malyş)
7. Nu pogodi qurd
8. Mikki Maus (Mickey Mouse)
9. Minni Maus
10. Donald Dak (Donald)
11. Quffi (Goofy)
12. Plutо (Pluto)
13. Danqa
14. Bugs Bunny (Bags Banni)
15. Daffy Dak
16. Porki Piq
17. Toti (Tweety; Tvity)
18. Sylvester (Silvestr)
19. Yoqi Ayı (Yogi Bear)
20. Flinstonlar (Fred Flintstone)
21. Pəncərə (Dora; Dora kəşfiyyatçı)
22. Peppa Piq (Peppa)
23. Brəddy
24. Pokemon (Eş; Ash)
25. Naruto (Naruto Uzumaki)
26. Sailor Moon (Usagi)
27. Doraemon (Nobita)
28. Şinçan (Shin-chan)
29. Luntik (Luntik)
30. Fiksiklər (Fiksiki; Nolik)
31. Smeşarikilər (Smeshariki; Kar-Karıç; Nyuşa)
32. Şrek (Eşşək)
33. Dəmir adam (Spiderman)
34. Elza (Anna)
35. Olaf (Olaf (Dondurulmuş))
36. Simba (Mufasa; Timon)
37. Bambi (Bambi)
38. Alisa (Alice)
39. Pinokkio (Pinocchio)
40. Sinderella (Zolushka)
41. Qar Ağ (Snow White)
42. Moana
43. Rapunzel (Ramponsel)
44. Nemo (Dori)
45. Vol-i (WALL-E)
46. Buzz Lightyear (Voodi; Woody)
47. Lightning McQueen (Çaçaçaçu; Şimşək Makkvin)
48. Mater (Metr)
49. Minyonlar (Minyon; Minions)
50. Qru (Gru)
51. Kung Fu Panda (Po)
52. Madagaskar (Aslan Alex; Alex)
53. Ice Age (Sid; Manni)
54. Skrat
55. Karamel
56. Hello Kitty
57. Barney
58. Telepuzikler (Tinki Vinki)
59. Dino
60. Rik və Morti (Rick and Morty)
61. Hərəkətçi Dörd
62. Mavi Smurflar (Smurf; Şirinlər)
63. Şirin (Gargamel; Azrael)
64. Vasya (Vasili)
65. Kot Matroskin (Matroskin)
66. Şarik (Pes Şarik)
67. Belka (Strelka)
68. Kapitoşka (Kapitoşka)
69. Ledi Bağ (Ledibağ; Ledi Bug)
70. Mavi pişik
71. Cin Qəhrəman (Qəhrəmanlı Pişik)

### D1604_01 – Adını çək proqramlaşdırma dilini.
Granice: Sayılır: adı olan proqramlaşdırma dilləri. Sayılmır: HTML, CSS kimi işarələmə dilləri, SQL kimi sorğu dilləri və konkret proqram vasitələri.
Osnovni popis: Python; Java; JavaScript; C; C++; C#; PHP; Basic; Pascal; Delphi; Ruby; Go; Kotlin; Swift; TypeScript; Rust; Perl; R; Lua; Scala; Haskell; Lisp; Dart; Scratch; Fortran; Erlang; Julia; Brainfuck; Whitespace
Novi:
1. Assembly (Assembler; Assembly dili)
2. COBOL (Kobol)
3. ALGOL (Alqol)
4. APL
5. Ada
6. Prolog
7. Smalltalk
8. Objective-C
9. Visual Basic (VB; VB.NET)
10. VBA
11. MATLAB (Matlab)
12. Groovy
13. Clojure
14. Elixir
15. F#
16. OCaml
17. Scheme
18. Racket
19. Crystal
20. Nim
21. Zig
22. V
23. Solidity
24. D
25. Ruby on Rails
26. Bash (Shell)
27. PowerShell
28. Awk
29. Tcl
30. Logo
31. Apex
32. ABAP
33. Forth
34. Eiffel
35. Modula-2
36. Oberon
37. Simula
38. BCPL
39. B
40. Hack
41. Coffeescript (CoffeeScript)
42. Elm
43. PureScript
44. ReScript
45. WebAssembly
46. GDScript
47. Vala
48. Verilog (VHDL)
49. Turbo Pascal
50. Free Pascal
51. Snap!
52. Blockly
53. 1C (1C Enterprise)
54. Lazarus

### D1701_01 – Adını çək Milad və ya Yeni il ağacına asılan və ya ətrafına qoyulan bəzək əşyasını.
Granice: Sayılır: ağaca asılan və ya onun ətrafına qoyulan bəzəklər. Sayılmır: ağacın özü, fiqurlar və simvollar (məsələn, Ata Milad, mələk, ulduz), yeməklər və içkilər.
Osnovni popis: Şar; Çələng işıqlar; Mişur; Hədiyyə qutuları; Gərləndə; Şüşə bəzək; Qar dənəsi; Zəng; Lent; Şam qozası; Muncuq zənciri; Buz sallaqları; Qızıl qoz; Kağız zəncir
Novi:
1. Işıqlı çələng (Elektrik çələngi; Girlyanda işıqları)
2. Sarkıtma (Asma bəzək; Asılqan bəzək)
3. Gümüşü yağış (Dəbilqə; Yağış)
4. Şokolad bəzəkləri (Konfet; Şirniyyat)
5. Alma bəzəyi (Plastik meyvə)
6. Fənər (Mini fənər)
7. Şam (Mum şam; Şamdan)
8. Mələk
9. Çətirlər (Mini çətir)
10. Yun bəzək (Sap bəzək; Toxunma bəzək)
11. Ağac bəzək (Taxta bəzək; Taxta oyuncaq)
12. Papaqlı oyuncaq (Köhnə oyuncaq; Retro oyuncaq)
13. Plastik oyuncaq (Oyuncaq bəzək)
14. Maşın oyuncaq (Mini avtomobil)
15. Təbrik kartı (Kartlar)
16. Gümüş zənciri (Qızıl zəncir; Metal zəncir)
17. Konfeti
18. Qar (Süni qar; Pambıq qar)
19. Pambıq (Süni pambıq)
20. Mini qutu (Mini hədiyyə; Mini hədiyyələr)
21. Lent bəzək (Atlas lent)
22. Kaman (Bant; Lent kamanı)
23. Ulduz bəzək (Mini ulduz)
24. Qar adamı (Qar adamı bəzəyi)
25. Ata Milad kuklası (Mini Ata Milad)
26. Qar qızı
27. Dəniz ulduzu
28. Dərin işıq (LED işıq; LED lampa)
29. Rəngli lampalar (Lampa; Lampalar)
30. Quş (Quş bəzək; Quşcuq)
31. Qoz (Qozlar; Gümüş qoz)
32. Kəpənək (Kəpənək bəzək)
33. Dama bəzək (Pul bəzək)
34. Süzmə (Naxışlı top; Naxışlı şar)
35. Xaç
36. Tac (Tac bəzək)
37. Meyvə bəzək (Qarpız bəzək)
38. Məktub
39. Ağacaltı (Ağac altı bəzək; Ağac ətəyi)
40. Ağac yubkası (Ağac örtüyü)
41. Mini ev (Mini kənd; Kənd modeli)

### D1703_01 – Adını çəkin: yazda bağda, bostanda və ya tarlada adətən görülən işlər.
Granice: Yalnız yazda (təxminən martdan mayadək) bağ, bostan və ya tarlada görülən əməliyyatlar sayılır. Məhsulun adı, alət və ya ev işləri sayılmır, yalnız görülən işin adı qəbul olunur.
Osnovni popis: Torpağı şumlamaq; Toxum səpmək; Kartof əkmək; Pomidor şitili əkmək; Alaq otlarını təmizləmək; Ağacları budamaq; Üzüm budamaq; Bitkiləri suvarmaq; Gübrələmək; Torpağı belləmək; Bostan əkmək; Qarpız əkmək; Qarğıdalı əkmək; Kələm əkmək; Ağacların gövdəsini əhənglə ağartmaq; Pambıq əkmək; Lobya əkmək; Yazlıq taxıl əkmək; Bağa dərman vurmaq (zərərvericilərə qarşı pürkləmək); Şitilxanaya plyonka örtmək; Bağdakı quru budaqları yığmaq; Tütün əkmək
Novi:
1. Torpağı yumşaltmaq (Torpağı kotanlamaq; Kotan çəkmək)
2. Torpağı kultivasiya etmək (Kultivator)
3. Şitil yetişdirmək (Şitil hazırlamaq)
4. Bibər əkmək (Bibər şitili əkmək)
5. Badımcan əkmək (Badımcan şitili əkmək)
6. Xiyar əkmək (Xiyar toxumu səpmək)
7. Soğan əkmək (Soğan şitili əkmək)
8. Sarımsaq əkmək
9. Kök əkmək (Yerkökü əkmək)
10. Çuğundur əkmək
11. Göyərti əkmək (Ispanaq əkmək; Cəfəri əkmək)
12. Mərci əkmək (Noxud əkmək)
13. Günəbaxan əkmək (Günəbaxan səpmək)
14. Düyü əkmək (Çəltik əkmək)
15. Yonca əkmək (Yem bitkisi əkmək)
16. Çayır biçmək (Ot biçmək)
17. Ağac əkmək (Ağac şitili əkmək; Fidan əkmək)
18. Meyvə ağaclarını tozlandırmaq (Tozlanmaya kömək etmək)
19. Çiçək ağaclarını qorumaq (Çiçəkləmə qorunması)
20. Peyvənd vurmaq (Ağac peyvəndi; Peyvəndləmək)
21. Quru yarpaqları yığmaq (Yarpaqları yandırmaq)
22. Çapa etmək (Çapalamaq; Alaq vurmaq)
23. Cücərti (Cücərti suvarmaq)
24. Suvarma kanalları açmaq (Arx açmaq; Arx təmizləmək)
25. Arxı təmizləmək (Su arxı hazırlamaq)
26. Damcılı suvarma qurmaq (Suvarma sistemi çəkmək)
27. Mulçalamaq (Torpağı örtmək)
28. Plyonka sərmək (İstixana hazırlamaq; İstixana qurmaq)
29. Çəpər çəkmək (Hasar çəkmək; Bağ hasarını təmir etmək)
30. Torpaq analizi (Torpağı yoxlamaq)
31. Kompost hazırlamaq (Peyin vurmaq; Peyin daşımaq)
32. Küllə gübrələmək (Kül vurmaq)
33. Torpağı hamarlamaq (Torpağı düzəltmək; Yer hazırlamaq)
34. Şitilxananı hazırlamaq (İstixana havalandırmaq)
35. Şitilləri sərtləşdirmək
36. Çiyələk əkmək (Çiyələk bağı salmaq)
37. Giləmeyvə kolları əkmək (Moruq əkmək; Qaragilə əkmək)
38. Üzüm tingi əkmək (Üzüm tinqi çəkmək; Üzüm bağı salmaq)
39. Üzüm üçün dayaq qoymaq (Tir qoymaq; Tel çəkmək)
40. Üzüm açmaq (Üzümü torpaqdan açmaq; Üzümü açmaq)
41. Üzümü bağlamaq (Çubuq bağlamaq)
42. Narıncı (Sitrus əkmək; Sitrus ağacı)
43. Çay əkmək (Çay kolu əkmək)
44. Fındıq əkmək (Fındıq bağı salmaq; Qoz əkmək)
45. Yarpaq çıxarmaq (Yarpaqları yığışdırmaq)
46. Quşlardan qorumaq (Quş qorxuluğu qoymaq; Qorxuluq qoymaq)
47. Arı ailəsini bağa çıxarmaq (Arıları çıxarmaq)
48. Mal-qaranı otlağa çıxarmaq (Otlağa çıxarmaq; Mal-qaranı yaylaya aparmaq)

### D1704_01 – Adını çək ictimai tətil gününü keçirmək üçün ən çox edilən istirahət fəaliyyətlərini.
Granice: Yalnız boş gündə adi istirahət və əyləncə fəaliyyətləri (evdə, təbiətdə, şəhərdə, ailə ilə); iş, təhsil və rəsmi mərasimlər sayılmır.
Osnovni popis: Qohumlara və ya dostlara getmək; Piknik; Mangal və ya kabab hazırlamaq; Dənizə və ya çimərliyə getmək; Parkda və ya bağda gəzmək; Evdə film və ya serial izləmək; Dağa və ya təbiətə gəzintiyə çıxmaq; Restorana və ya kafeyə getmək; Kino və ya teatra getmək; Muzey və ya tarixi abidələri gəzmək; Çayxanada oturmaq; Futbol və ya başqa idman oyununa baxmaq; Stolüstü oyun və ya kart oynamaq; Gün boyu yatmaq; Alış-veriş mərkəzinə getmək; Konsert və ya festivalda iştirak etmək; Kitab oxumaq; Musiqi dinləmək; Velosiped sürmək; Şəhərdə fotoqrafiya gəzintisi; Bağda və ya həyətdə işləmək; Tbilisi kükürdlü hamamında istirahət
Novi:
1. Qonaq çağırmaq (Qonaqlıq təşkil etmək; Ailəni toplamaq)
2. Şirniyyat bişirmək (Paxlava bişirmək; Pişirmək)
3. Plov bişirmək (Plov hazırlamaq)
4. Kabab bişirmək (Mangalda ət bişirmək)
5. Piknikə getmək (Təbiətdə yemək)
6. Çimərliyə getmək (Dənizə getmək; Dənizdə üzmək)
7. Gölə getmək (Göl kənarında istirahət; Gölün kənarında piknik)
8. Şəlalə görmək (Şəlaləyə getmək)
9. Dağa çıxmaq (Dağlarda gəzmək; Yürüş etmək)
10. Qala gəzmək (Qalaya getmək; Tarixi abidə ziyarəti)
11. Kəndə getmək (Kənd evinə getmək; Bağ evinə getmək)
12. Bağ evində istirahət (Dacha getmək; Dacada istirahət)
13. Qədim şəhər gəzintisi (Şəhər turu; Ekskursiya)
14. Muzeyə getmək (Sərgiyə getmək; Qalereyaya getmək)
15. Zooparka getmək (Hayvanat bağına getmək; Zoopark ziyarəti)
16. Lunaparka getmək (Əyləncə parkına getmək; Karuselə minmək)
17. Uşaqları parka aparmaq (Uşaqlarla oynamaq; Oyun meydançası)
18. Kino izləmək (Filmə getmək)
19. Futbol izləmək (Stadiona getmək; Matça getmək)
20. Futbol oynamaq (Voleybol oynamaq; Basketbol oynamaq)
21. Tennis oynamaq (Stolüstü tennis; Pinq-ponq)
22. Nərd oynamaq (Şahmat oynamaq; Domino oynamaq)
23. Kart oynamaq (Durak oynamaq; Poker)
24. Video oyunları oynamaq (Kompüter oyunu oynamaq; Playstation oynamaq)
25. Telefonla vaxt keçirmək (Sosial şəbəkədə vaxt keçirmək)
26. Tikmə tikmək (Xalçaçılıq; Toxuculuq)
27. Rəsm çəkmək (Rəsmlə məşğul olmaq; Hobbi ilə məşğul olmaq)
28. Musiqi çalmaq (Gitara çalmaq; Qarmon çalmaq)
29. Rəqs etmək (Rəqsə getmək; Rəqs gecəsi)
30. Qədim musiqi (Muğam dinləmək; Aşıq musiqisi dinləmək)
31. Masaj etdirmək (Masaja getmək)
32. İdman zalına getmək (Qaçış; Qaçışa çıxmaq)
33. Üzgüçülük hovuzu (Hovuza getmək; Hovuzda üzmək)
34. Balıq tutmaq (Balıqçılığa getmək; Göl balıqçılığı)
35. Ova getmək (Ov etmək)
36. At minmək (At gəzintisi; Atçılıq)
37. Velosiped gəzintisi (Skuter sürmək; Rolikdə sürmək)
38. Karting (Kartinqə getmək)
39. Tur ilə səyahət (Qonşu şəhərə getmək; Qısa səyahət)
40. Səyahətə çıxmaq (Qonşu ölkəyə getmək; Xaricə getmək)
41. Alış-veriş etmək (Bazara getmək; Ticarət mərkəzinə baxmaq)
42. Bayram süfrəsi (Bayram tədbiri; Bayram konserti)
43. Atəşfəşanlığa baxmaq (Atəşfişanlıq; Fişəng izləmək)
44. Parad izləmək (Bayram yürüşü; Paradda iştirak)
45. Dostlarla görüşmək (Dostlarla oturmaq; Dostlarla çay içmək)
46. Qəhvəxanaya getmək (Kafeyə getmək; Qəhvə içmək)
47. Dondurma yemək (Şirniyyat yemək; Şirniyyatxanaya getmək)
48. Ziyarətgaha getmək (Ziyarət; Məscidə getmək; Kilsəyə getmək)
49. Qəbiristanlığa getmək (Qəbir ziyarəti; Ata-baba qəbrini ziyarət etmək)
50. Evdə təmizlik (Evdə təmir; Evi səliqəyə salmaq)
51. Qalereya (Teatr tamaşasına getmək; Opera dinləmək)

### D1706_01 – Adını çək Qafqazda (Ermənistan, Azərbaycan, Gürcüstan) soyuq və ya yağışlı payız havasında geyilən paltar və ya aksesuarı.
Granice: Sayılır: soyuq və ya yağışlı havada geyilən paltar və aksesuarlar; yay geyimləri və ayaqqabılar sayılmır.
Osnovni popis: Palto; Plaş; Gödəkçə; Şərf; Papaq; Əlcək; Sviter; Şal; Kürk; Qalın corab; Çuxa; Kepka
Novi:
1. Çətir (Yağış çətiri)
2. Yağışlıq (Yağış paltarı; Plaş-yağışlıq)
3. Rezin çəkmə (Çəkmə; Su keçirməz çəkmə)
4. Qalın çəkmə (Qış çəkməsi; Ботинка)
5. Yun şərf (Boyun örtüyü)
6. Kardiqan (Toxunma jaket; Jilet)
7. Qalın köynək (Flanel köynək)
8. Qalın şalvar (Kord şalvar; Cins şalvar)
9. Parka (Pufer; Duvet gödəkçə)
10. Kapüşon (Kapüşonlu sviter; Kapüşonlu köynək)
11. Qalın əlcək (Barmaqsız əlcək; Yun əlcək)
12. Dərili əlcək (Dəri əlcək)
13. Qalın palto (Qış paltosu; Dəri palto)
14. Kürk yaxalıq (Kürk papaq; Papaq kürk)
15. Yağışa davamlı çanta (Çanta; Arxa çanta)
16. Bürünc (Yorğan; Plaid)
17. Termo alt paltar (Termo geyim; Alt köynək)
18. Kolqotka (Qalın kolqot; Şalvar altlığı)
19. Uzunboğaz corab (Üst corab; Qamaşlar; Qamaş)
20. Ayaqqabı (Qapalı ayaqqabı; Krossovka)
21. Yüksək ayaqqabı (Bot; Botinka)
22. Qara çəkmə (Dəri çəkmə)
23. Kürk çəkmə (Valenki; Uqq)
24. Papaqlı gödəkçə (Bomber gödəkçə; Bomber)
25. Qalın jaket (Pencək; Kostyum pencəyi)
26. Qalın bürüncək (Pançu; Pançno)
27. Papaq-şərf dəsti (Dəst)
28. Kəmər (Ayaqqabı örtüyü; Qalosh)
29. Yağış papağı (Yağışlıq papaq)
30. Tüklü gödəkçə (Tüklü palto; Puxlu)
31. Papaqlı palto (Kapüşonlu palto)
32. Kasket (Kasket papaq)
33. Çalma (Baş şalı)
34. Əlcək-papaq dəsti

### D1803_01 – Sadalayın, futbol matçında fanatların stadionda yediyi və ya içdiyi yeməklər və içkilər.
Granice: Sayılır: stadionda və ya matç ətrafında fanatlara satılan yeməklər və içkilər (Azərbaycan, Gürcüstan, Ermənistan). Sayılmır: restoran menyuları və evdə hazırlanan yeməklər.
Osnovni popis: Pivə; Çay; Kola; Su; Limonad; Qazlı su; Meyvə şirəsi; Hamburger; Hot-dog; Şaurma; Sendviç; Pizza; Şiş kabab; Xaçapuri; Xinkali; Çərəz; Çips; Qarğıdalı; Dondurma; Şokolad
Novi:
1. Fındıq (Qoz; Fıstıq)
2. Noxud (Qovrulmuş noxud)
3. Kraker (Suxarik; Suxari)
4. Quru meyvə (Qurudulmuş meyvə)
5. Pitsa dilimi (Piroqqa; Piroq)
6. Lavaş (Lavaş-kabab; Lülə lavaş)
7. Qutab (Qutab)
8. Çiy köftə (Xəmir)
9. Piroşki (Pirojki)
10. Çeburek (Çiburek)
11. Kətə (Şirin çörək; Simit)
12. Gözleme (Bulka; Çörək)
13. Xaş (Şorba)
14. Mtsvadi (Şaşlık)
15. Çvişdari (Qoz çörəyi)
16. Çurçxela (Çurçxela)
17. Qatıq (Ayran; Doğ)
18. Kvas (Kvass; Çörək kvası)
19. Natəxtari (Tarxun; Limonad Tarxun)
20. Borjomi (Borjomi mineral suyu)
21. Narzan (Nabeqlavi)
22. Gürcü pivəsi (Kazbeqi; Natakhtari; Argo)
23. Azərbaycan pivəsi (Xəzər; Baku Beer; Xırdalan)
24. Ermənistan pivəsi (Kilikia; Erebuni; Kotayk)
25. Araq (Konyak; Şərab)
26. Gürcü şərabı (Saperavi; Kindzmarauli)
27. Çaça (Çaça içkisi)
28. Soyuq çay (İsti çay; Kofe)
29. Qəhvə (Türk qəhvəsi; Espresso)
30. Kakao (İsti şokolad)
31. Enerji içkisi (Red Bull; Burn)
32. Peçenye (Biskvit; Vafli)
33. Çipslər (Lays; Pringles)
34. Sosiska (Sosiskalı sandviç; Hot-doq)
35. Kolbasa (Salami; Kolbasa sendviçi)
36. Fries (Kartof fri; Kartof)
37. Nuggets (Toyuq nuggetsi; Tikə toyuq)
38. Wrap (Rulet; Dürüm)
39. Quru balıq (Balıq; Suxarik balıq)

### D1906_01 – Adını çək Tur de Fransda (Fransa turu) yarışmış velosipedçi.
Granice: Sayılır: real velosipedçi, ən azı bir dəfə Tur de Fransda start götürmüş. Sayılmır: komandalar, məşqçilər, digər idman növləri və Tur de Fransda heç vaxt yarışmamış şəxslər.
Osnovni popis: Lens Armstronq; Tadey Pogaçar; Erik Merks; Mark Kavendiş; Kris Froum; Marko Pantani; Pyotr Sagan; Migel Indurayn; Bernar Ino; Qreq Lemond; Yan Ulrix; Alberto Kontador; Vinçenzo Nibali; Yonas Vingeqoord
Novi:
1. Egan Bernal (Egan Berral)
2. Primoz Roglic (Primož Roglič; Roglic)
3. Geraint Tomas (Geraint Thomas)
4. Fabio Aru
5. Bradley Wiggins (Bredli Viqqins; Wiggins)
6. Cadel Evans (Kadel Evans)
7. Andy Schleck (Andi Şlek; Schleck)
8. Frank Schleck
9. Carlos Sastre (Karlos Sastre)
10. Oscar Pereiro
11. Floyd Landis (Floyd Landis)
12. Alex Zülle
13. Richard Virenque (Virenk)
14. Laurent Jalabert (Jalabert)
15. Jacques Anquetil (Ankketil)
16. Fausto Coppi (Fausto Koppi)
17. Louison Bobet
18. Laurent Fignon (Fignon)
19. Stephen Roche
20. Pedro Delgado (Pedro Delqado)
21. Robert Millar
22. Marcel Kittel (Kittel)
23. Andre Greipel (Greipel)
24. Alexander Kristoff (Kristoff)
25. Arnaud Demare
26. Fernando Gaviria (Qaviria)
27. Caleb Ewan (Ewan)
28. Dylan Groenewegen (Groenewegen)
29. Jasper Philipsen (Philipsen)
30. Wout van Aert (Van Aert)
31. Mathieu van der Poel (Van der Poel)
32. Remco Evenepoel (Evenepoel)
33. Julian Alaphilippe (Alaphilippe)
34. Thibaut Pinot (Pinot)
35. Romain Bardet (Bardet)
36. Nairo Quintana (Quintana)
37. Rigoberto Uran (Uran)
38. Richie Porte (Porte)
39. Tom Dumoulin (Dumoulin)
40. Tejay van Garderen
41. Thomas De Gendt (De Gendt)
42. Tony Martin (Martin)
43. Fabian Cancellara (Cancellara)
44. Tom Boonen (Boonen)
45. Philippe Gilbert (Gilbert)
46. Michal Kwiatkowski (Kwiatkowski)
47. Rafal Majka (Majka)
48. Warren Barguil
49. Tim Wellens
50. Adam Yates (Simon Yates)
51. Tao Geoghegan Hart
52. Matteo Trentin
53. Jakob Fuglsang (Fuglsang)
54. Mikel Landa (Landa)
55. Enric Mas (Mas)
56. Joao Almeida
57. Aleksandr Vlasov (Vlasov)
58. Aleksey Lutsenko (Lutsenko)
59. Aleksandr Vinokurov (Vinokurov; Alexandre Vinokourov)
60. Andrey Kashechkin (Kashechkin)
61. Maksim Iglinsky
62. Aleksandr Kolobnev
63. Denis Menchov (Menşov)
64. Vladimir Karpets
65. Paolo Savoldelli
66. Ivan Basso (Basso)
67. Gilberto Simoni
68. Michele Scarponi
69. Damiano Cunego
70. Andreas Kloden (Klöden)
71. Erik Zabel (Zabel)
72. Jens Voigt (Voigt)
73. Tom Simpson
74. Raymond Poulidor (Poulidor)
75. Luis Ocana
76. Joop Zoetemelk
77. Lucien Van Impe
78. Roger Pingeon

### D2002_01 – Adını çək böyük və ya nəhəng it cinsini.
Granice: Cins iri və ya nəhəng it kimi tanınırsa sayılır. Kiçik və orta cinslər sayılmır, eləcə də cinsin adı yalnız ümumi "it" sözü olduqda.
Osnovni popis: Böyük Dan; Sankt-Bernar; Nyufaundlend; İngilis mastifi; Bullmastif; Kane Korso; Berner dağ iti; Anadolu çobanı; Bordo dogu; Boerboel; Pireney dağ iti; Leonberger; İrlandiya canavar iti
Novi:
1. Alabay (Orta Asiya çoban iti; Orta Asiya alabay)
2. Qafqaz çoban iti (Qafqaz ovçarkası; Kavkazskaya ovçarka)
3. Qampr (Ermənistan Qamprı; Armenian Gampr)
4. Nağı (Nağı iti; Gürcü çoban iti)
5. Akbaş (Akbaş çoban iti)
6. Alman dogu (Alman Dogası)
7. Alman çoban iti (Alman ovçarkası)
8. Rotveyler (Rottweiler)
9. Dobermann (Doberman)
10. Boksçu (Boxer)
11. Hovavart
12. Rodeziya ridgebek (Ridgeback)
13. Tosa İnu (Tosa)
14. Neapol mastifi (Neapolitan mastiff; Mastino)
15. Tibet mastifi (Tibet dogu; Tibetan mastiff)
16. İspan mastifi (Spanish mastiff)
17. Fila Brasileiro (Fila)
18. Aidi
19. Çexiya canavar iti (Çexiya canavar iti)
20. Sibir haski (Haski)
21. Alyaska malamutu (Malamut)
22. Samoyed (Samoyed iti)
23. Akita (Akita-inu)
24. Böyük İsveçrə dağ iti (Grosser Schweizer; Swiss Mountain)
25. Appenzeller
26. Entlebucher
27. Beauceron (Boser)
28. Briar (Briard)
29. Boston terrier
30. Kuvasz (Kuvas)
31. Komondor (Komondor iti)
32. Pitbul (Pit bull; American Pit Bull)
33. Amerikan staffordşir
34. Kanada eskimos iti
35. Rus qara terrier (Qara terrier)
36. Moskva gözətçi iti
37. Volkodav (Volkodav iti)
38. Cənubi Rus ovçarkası (Güney rus çoban iti)
39. Kanarya dogu (Presa Canario)
40. Presa Mallorquin
41. Alapaha
42. Bulldog (Amerikan bulldoq)
43. Şotland çoban iti (Collie; Koli)
44. Böyük Pireney
45. Qrenlend iti
46. Aljir iti
47. Əfqan tazısı (Afghan Hound)
48. İrland setteri (Setter)
49. Rus tazısı (Borzoy; Borzoi)
50. Salyuki (Saluki)
51. Sloughi
52. Azawakh

### D2004_02 – Adını çək regionun akvariumlarında göstərilən dəniz heyvanını.
Granice: Yalnız dəniz və okean canlıları sayılır (balıqlar, dəniz məməliləri, sürünənlər, xərçəngkimilər, molyuskalar və s.). Şirin su balıqları və quru heyvanları sayılmır.
Osnovni popis: Delfin; Akula; Ahtapot; Dəniz ulduzu; Dəniz xərçəngi; Dəniz tısbağası; Medüza; Kalmar; Klounfiş; Şüa balığı; Dəniz aslanı; Dəniz atı; Dəniz kirpisi
Novi:
1. Orka (Qatil balina)
2. Beluqa (Ağ balina)
3. Narval
4. Mavi balina (Balina)
5. Kaşalot
6. Delfin-şüşəburun (Şüşəburun delfin)
7. Dəniz bəbiri
8. Dəniz ayısı (Fil balığı; Dəniz fili)
9. Pinqvin (Pinqvinlər)
10. Suiti (Suiti; Suitilər)
11. Mors
12. Manati (Dəniz inəyi)
13. Dugong
14. Dəniz ilanı (Mürəbbə; Muren)
15. Barrakuda
16. Tunec (Tuna)
17. Skumbriya (Skumbriya; Uskumru)
18. Sardina (Sardalya)
19. Hamsi (Hamsi balığı)
20. Mərcan balığı (Meymun balığı)
21. Dəniz bıçağı (Şərq balığı)
22. Dəniz nasosu
23. Qılınc balığı (Mərmi balığı; Qılıncbalıq)
24. Marlin
25. Balıq-bıçaq (Mola-mola; Ay balığı)
26. Dəniz hınıs (Hınqır; Hamsa)
27. Elektrik şüası (Manta; Manta şüası)
28. Dəniz əjdahası (Dəniz əjdaha balığı)
29. Krevet (Karides; Karidesli)
30. Lobster (Omar)
31. Midiya (Midye)
32. İstiridyə (Ostrica)
33. Sepiya (Mürekkep balığı)
34. Nautilus
35. Yengəc (Yengeç; Molyusk)
36. Dəniz salyanqozu (Salyanqoz; Dəniz ilbizi)
37. Dəniz iguanası
38. Piranha
39. Çəkic başlı köpək balığı (Çəkic köpək balığı; Çəkiş balığı)
40. Pələng köpək balığı
41. Balina köpək balığı (Balina akulası)
42. Qırmızı balıq (Qırmızı mərcan balığı)
43. Lionfish (Şir balığı; Aslan balığı)
44. Qaya balığı (Skorpion balığı)
45. Anemon (Aktiniya; Dəniz anemonu)
46. Mərcan (Mərcan polipi)
47. Dəniz xiyarı
48. Dəniz qartalı (Dəniz kərtənkələsi)
49. Zürafə balığı
50. Dəniz çaylağı (Çaynak)
51. Xəzər suitisi (Xəzər suiti)
52. Xəzər nərəsi (Nərə; Nərə balığı)
53. Qara dəniz delfini (Afalina)
54. Qara dəniz akulası (Katran)
55. Qaya yengəci (Dəniz yengəci)
56. Şəkil balığı (Zərqanad)
57. Kefal (Kefal balığı)
58. Dəniz sevgi balığı

### D2006_01 – Adını çək pişik cinsini.
Granice: Yalnız təsdiqlənmiş pişik cinsinin adı sayılır (məsələn, Fars, Siam). Fərdi pişiklərin adları, "küçə pişiyi" kimi cins olmayan ifadələr və ümumi "pişik" sözü sayılmır.
Osnovni popis: Fars pişiyi; Siam pişiyi; Maine Coon; Sfinks; Şotland qatlanan; Britaniya pişiyi; Benqal; Reqdoll; Rus mavisi; Ankara pişiyi; Birma pişiyi; Əbəssin; Norveç meşə pişiyi; Van pişiyi; Menks
Novi:
1. Sibir pişiyi (Sibir)
2. Abissin
3. Kornish reks (Korniş reks)
4. Devon reks
5. Skottish fold
6. Skottish straight
7. Selkirk reks
8. Burmilla
9. Tonkin pişiyi
10. Havana qəhvəyi
11. Orient (Oriental)
12. Balinez
13. Somali
14. Tayland pişiyi (Korat)
15. Mısır mau (Egyptian Mau; Mau)
16. Ocicat
17. Exotic Shorthair (Ekzotik)
18. Himalay pişiyi (Himalayan)
19. Snoushu (Snowshoe)
20. Amerikan şorthair (American Shorthair)
21. Amerikan kerli (American Curl)
22. Amerikan bobtayl
23. Yapon bobtayl (Japanese Bobtail)
24. Kuril bobtayl (Kuril Bobtail)
25. Peterbald (Peterbold)
26. Donskoy sfinks (Don sfinks; Donskoy)
27. Ukrayna levkoy
28. Neva maskarad (Neva Masquerade)
29. Nibelung
30. Chartreux (Şartre)
31. Britaniya uzuntük
32. Avropa qısa tük (European Shorthair)
33. Ragamuffin
34. Toyger
35. Savannah (Savanna pişiyi)
36. Chausie
37. Serengeti
38. Bambino
39. Minskin
40. Munchkin (Mançkin)
41. Laperm
42. Singapore (Singapura)
43. Tiffany (Chantilly)
44. Kimrik (Cymric)
45. Norveç meşə
46. Pixiebob
47. Chinchilla (Şinşilla pişiyi)
48. Selkirk
49. York Chocolate
50. Cey
51. Mavi Rus

### D2203_01 – Adını çək istilik, təzyiq, çəki, uzunluq və ya vaxtı ölçmək üçün istifadə olunan cihazı.
Granice: Yalnız ölçmə cihazı və ya aləti sayılır (evdə, məktəbdə, sənayedə və ya gündəlik həyatda). Ölçü vahidləri (metr, kiloqram, dərəcə) və ölçü sistemləri sayılmır.
Osnovni popis: termometr; tərəzi; saat; ölçü lenti; barometr; sekundomer; spidometr; kompas; sayğac; tonometr; manometr; ampermetr; voltmetr; multimetr; pirometr; hidrometr; odometr; anemometr; hiqrometr; seysmoqraf; dozimetr; mikrometr; ştangensirkul; pedometr; dinamometr
Novi:
1. cəkic
2. rulet (ölçü ruleti; metr)
3. xətkeş (linyayka)
4. transportir (bucaqölçən)
5. sirkul
6. kaliper (ştangen)
7. nivelir (səviyyə ölçən; su səviyyəsi)
8. teodolit
9. taxometr
10. bazar tərəzisi
11. dəqiq tərəzi (laboratoriya tərəzisi)
12. qum saatı
13. təqvim
14. xronometr
15. metronom
16. termostat
17. sensor
18. vakuummetr
19. sfiqmomanometr
20. oksimetr (pulsoksimetr)
21. qlükometr (qlükoza ölçən)
22. stetoskop
23. elektrokardioqraf (EKQ)
24. spirometr
25. termograf
26. higrometr (nəmlik ölçən)
27. psixrometr
28. barograf
29. alitmetr (hündürlük ölçən)
30. variometr
31. qiblənümə
32. qlobus
33. radar
34. sonar (exolot)
35. lidar
36. fotometr (lüksmetr)
37. qalvanometr
38. ommetr
39. vattmetr
40. su sayğacı
41. qaz sayğacı
42. taksimetr
43. taxoqraf
44. yol sayğacı
45. nöqtə
46. şkala
47. sismometr
48. pH metr (pH-metr)
49. refraktometr
50. densimetr
51. alkoqolometr (spirt ölçən)
52. areometr
53. viskozimetr
54. kolorimetr
55. spektrometr (spektrometer)
56. mikroskop
57. teleskop
58. qeyri ölçmə

### D2301_01 – Adını çək Qafqaz ölkələrində (Azərbaycan, Gürcüstan, Ermənistan) tarixən və ya indi işlənən kral, knyaz, bəy, xan və ya digər zadəgan titulunu.
Granice: Sayılır: hər dildə kral, zadəgan və knyaz rütbələri, həm tarixi, həm müasir. Sayılmır: dövlət vəzifələri (prezident, baş nazir), familiyalar və nəsil adları.
Osnovni popis: Knyaz; Kral; Şah; Xan; Bəy; Sultan; Çar; Hersoq; Qraf; Mirzə; Ağa; Mepe; Tsarevich; Begum; Tavadi; Batoni; Aznauri; Mtavari; Eristavi; Melik; Naxarar; Ishkhan
Novi:
1. İmperator
2. Şahzadə (Şahzadə xan)
3. Şahzadə xanım (Prinsessa)
4. Əmir (Əmirəlümra)
5. Emir
6. Vəzir (Böyük vəzir)
7. Bəylərbəyi (Bəylərbəyi)
8. Xaqan (Xaqan)
9. Xanım (Xanımlar; Ağa xanım)
10. Nəvvab (Nəvab)
11. Seyid (Seyyid)
12. Ağa bəy (Ağabəy)
13. Xan qızı (Xan oğlu)
14. Bəyzadə (Bəy oğlu)
15. Bəyim (Bəyimxanım)
16. Ağazadə
17. Mülkədar (Torpaq sahibi; Mülkədarlıq)
18. Kənd ağsaqqalı (Ağsaqqal)
19. Kəxda (Kətxuda)
20. Sərdar (Sərdar)
21. Sərkərdə
22. Hakim
23. Baron
24. Markiz
25. Vikont
26. Çarina (Çariça)
27. İmperatriça
28. Dedofali (Gürcü kraliçası; Dedofali)
29. Moxevi
30. Amilaxvari (Amilaxvar)
31. Mouravi (Mouravi)
32. Saeristavo
33. Ostatı (Üstad)
34. Tavad-aznauri
35. Tanuter (Tanutər)
36. Sparapet (Spaparapet)
37. Tagavor (Tagavor; Erməni kralı)
38. Tagavorazn
39. Aspet (Aspet)
40. Bdeaşx (Bdeaşx)
41. Marzban (Marzban)
42. Sepuh (Sepuh)
43. Azat (Azat)
44. Hazarapet (Hazarapet)
45. Şirvanşah (Şirvanşahlar)
46. Atabəy (Atabəylər)
47. İldənizlər
48. Elxan (İlxan)
49. Şah İsmayıl (Səfəvi şahı)
50. Pir (Pirzadə)
51. Xəlifə (Xəlifələr)
52. Sultan əl-Möhtərəm

### D2305_01 – Adlandırın qədim mifologiyaların tanrılarını və tanrıçalarını.
Granice: Sayılır: istənilən qədim mədəniyyətin (yunan, roma, skandinav, misir, mesopotamiya, türk, fars, erməni, gürcü) tanrı və ya tanrıça adı. Sayılmır: qəhrəmanlar, insanlar, yarımtanrılar və müasir dinlərin tanrıları.
Osnovni popis: Zevs; Hera; Poseydon; Hadez; Afina; Apollon; Artemida; Ares; Afrodita; Hermes; Hefest; Demetra; Dionis; Hestia; Eros; Pan; Qaya; Kronos; Reya; Uran; Yupiter; Yuno; Neptun; Pluton; Minerva; Mars; Venera; Merkuri; Vulkan; Vesta; Diana; Serera; Bakxus; Kupidon; Yanus; Saturn; Fortuna; Odin; Tor; Loki; Freyja; Frigg; Balder; Tyr; Heymdal; Freyr; Njord; İdun; Bragi; Hel; Ra; Osiris; İsida; Set; Horus; Anubis; Ptah; Amon; Hatxor; Bastet; Thot; Nut; Geb; Şu; Tefnut; Maat; Sobek; Aton; Anu; Enlil; Enki; İştar; Marduk; Tiamat; Şamaş; Sin; Əhura Məzda; Mitra; Anahita; Aramazd; Anahit; Vahagn; Nane; Astğik; Tir; Mihr; Armazi; Dali; Zaden; Barbale; Tenqri; Umay; Ülgen
Novi:
1. Persefona (Persefon)
2. Nike (Nika)
3. Hekate (Hekata)
4. Nemesis
5. Eol (Eolus)
6. Helios (Helios)
7. Selena (Selene)
8. Eos (Eos)
9. Nyukta (Nyx; Nyks)
10. Tanatos (Thanatos)
11. Hipnos (Hypnos)
12. Morfey
13. Moirlar (Moira; Moirai)
14. Hebe (Hebe)
15. İris
16. Asklepi (Asklepios)
17. Nereus (Triton)
18. Amfitrita
19. Tetis
20. Okean (Okeanos)
21. Hiperion
22. Titan (Atlas)
23. Prometey
24. Priap (Priapus)
25. Silenus
26. Faun (Faunus)
27. Lares (Lar)
28. Penatlar
29. Flora (Flora)
30. Aurora (Aurora)
31. Luna (Luna)
32. Sol (Sol)
33. Bellona (Bellona)
34. Pomona
35. Terra (Tellus)
36. Ops
37. Proserpina (Proserpina)
38. Libitina
39. Konkordiya
40. Viktoriya (Victoria)
41. Qefest (Gefest)
42. Ravana
43. Brahma (Vişnu; Şiva)
44. Amaterasu (Susanoo; Tsukuyomi)
45. Qaliya
46. Perun (Perun)
47. Veles (Veles)
48. Dazhbog (Dazhbog)
49. Svarog (Svarog)
50. Mokosh (Mokosh)
51. Rod
52. Svantovit
53. Çernobog (Belobog)
54. Yarilo
55. Lada (Lada)
56. Kupala (Kupala)
57. Marena (Morena)
58. Odinn
59. Ullr (Ull)
60. Vidar (Vali)
61. Sif (Sif)
62. Skadi (Skadi)
63. Hod
64. Forseti (Forseti)
65. Aegir (Ran)
66. Njörðr
67. Surt
68. Mani
69. Mut (Mut)
70. Sekhmet (Sekhmet)
71. Neftida (Nephthys)
72. Neit (Neith)
73. Selket (Serket)
74. Atum (Atum)
75. Khnum (Xnum)
76. Khonsu (Xonsu)
77. Min
78. Mont (Montu)
79. Apis (Apis)
80. Bes (Bes)
81. Taweret (Tauret)
82. Seshat
83. Ammut
84. Ra-Horakhti
85. Nammu (Nammu)
86. Ninhursag (Ninhursag)
87. Ninurta (Ninurta)
88. Nergal (Nergal)
89. Nabu (Nebo)
90. Adad (Hadad)
91. Dagan (Dagon)
92. Ereshkigal (Ereşkiqal)
93. Dumuzi (Dumuzi)
94. Anşar (Ansar)
95. Kişar
96. Apsu (Abzu)
97. Lahmu
98. Humbaba
99. Kybele (Kibela)
100. Zurvan (Zurvan)
101. Ahriman (Angra Mainyu; Əhriman)
102. Verethragna (Vərəthraqna)
103. Rashnu (Raşnu)
104. Sraosha (Sraoşa)
105. Haoma (Haoma)
106. Xvarenah
107. Ardvisura (Ardvi Sura)
108. Atar (Atar)
109. Tiştrya (Tistrya)
110. Vayu (Vayu)
111. Ormuzd (Hörmüz)
112. Təngri (Tanrı Tengri)
113. Ərlik (Erlik)
114. Kayra (Kayra Xan)
115. Ak Ana (Ak Ana)
116. Kün Ana (Ay Dede; Ay Dede)
117. Yer-Sub (Yer-Su)
118. Mintaka
119. Hayk (Hayk Nahapet)
120. Aray (Ara Gözəl; Ara)
121. Nar
122. Spandaramet (Spandaramet)
123. Tsovinar (Tsovinar)
124. Ar (Ari)
125. Amanor (Amanor)
126. Vanatur (Vanatur)
127. Barsamin (Baarşamin)
128. Gisane
129. Tork Angeł (Tork Angel)
130. Kaci (Kaci)
131. Gaci (Gatsi)
132. Adgilis Deda
133. Aïnina (Ainina)
134. Aldı-mıdı
135. Apsat
136. Kviria (Kviria)
137. Mindort-batoni (Mindort-Batoni)
138. Ochopintre (Oçopintre)
139. Samdzimari (Samdzimari)
140. Tutarçela (Tutarchela)
141. Adgilis
142. Giorgi

### D2404_01 – Adını çək klaviaturada olan xüsusi düymə və ya simvolu (hərf və rəqəm sayılmır).
Granice: Sayılır: klaviaturada görünən funksiya düymələri, idarəetmə düymələri və işarələr; hərflər, rəqəmlər və digər dillərdən olan işarələr sayılmır.
Osnovni popis: Enter; Shift; Tab; Caps Lock; Ctrl; Alt; Esc; Backspace; Delete; Boşluq; Home; End; Insert; Print Screen; Scroll Lock; #; _; +
Novi:
1. Windows (Win; Windows düyməsi; Start düyməsi)
2. Fn (Fn düyməsi)
3. Page Up (PgUp)
4. Page Down (PgDn)
5. Num Lock (NumLock)
6. Pause (Pause/Break; Break)
7. Menu (Kontekst menyusu düyməsi)
8. Sol ox (Yuxarı ox; Aşağı ox; Sağ ox)
9. Ox düymələri (Ox)
10. F1
11. F2
12. F3 (F4; F5)
13. F6 (F7; F8; F9; F10; F11; F12)
14. Qısa yol (Control)
15. Alt Gr (AltGr)
16. Əlavə (@)
17. Qara xətt (Şaquli xətt)
18. Num Enter (Numpad Enter)
19. Print Scrn (PrtSc; PrtScr)
20. Sys Rq (SysRq)

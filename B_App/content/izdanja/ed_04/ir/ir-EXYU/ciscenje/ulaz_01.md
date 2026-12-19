# Čišćenje dugog repa (Sonnet agent) – IR ed_04, liga EXYU

Igra: Interrail liga EXYU – igrači iz regije (HR, SI, BA, RS, ME, MK, XK); odgovori na hrvatskom (srpski/bosanski oblici istog imena su aliasi, ne novi odgovori). Igrač upiše jedan odgovor,
rjeđi TOČAN odgovor donosi više kilometara – zato netočan ili izmišljen odgovor na popisu šteti igri (igrač dobije bodove za krivo).

Za svako pitanje dobivaš osnovni popis (samo za usporedbu) i **nove odgovore s brojevima** (dugi rep; u zagradi aliasi). Označi nove odgovore koje treba
IZBACITI:
- netočno, izmišljeno ili ne postoji; u dvojbi izbaci;
- ne odgovara pitanju ili granicama (druga kategorija, preopćenito, preusko-tehnički naziv koji nitko ne bi napisao);
- isti pojam kao odgovor s osnovnog popisa ili drugi novi odgovor (množina, drugi zapis, prijevod) – zadrži jedan;
- alias je zapravo drugi pojam (spaja različite stvari) – izbaci cijeli odgovor;
- nije na hrvatskom (osim vlastitih imena koja se tako pišu).
Ne izbacuj točne rijetke odgovore samo zato što su rijetki – baš oni su dugi rep. Ako granice pitanja ograničavaju na regiju, stvari izvan regije su van.

Izlaz: JSON datoteka **C:\B_U_26\wieweit-eu\B_App\content\izdanja\ed_04\ir\ir-EXYU\ciscenje\izlaz_01.json** (alat Write, ništa drugo), oblik `{"<id>": [brojevi za izbaciti], …}` – svako pitanje iz paketa, i s praznim popisom.

## Pitanja

### K0101_02 – Navedi poznate prirodne vodopade (slapove) na području bivše Jugoslavije.
Granice: Vrijedi: Samo prirodni slapovi u cijeloj regiji. Ne vrijedi: brane, hidroelektrane, fontane ni umjetne kaskade.
Osnovni popis: Veliki slap; Skradinski buk; Štrbački buk; Kravice; Savica; Peričnik
Novi:
1. Rastoke (Slunjske Rastoke; Slunj)
2. Roški slap (Roški)
3. Manojlovac slap (Manojlovac)
4. Pliva slap (Jajce slap; Vodopad u Jajcu)
5. Boka (Slap Boka)
6. Kozjak slap (Slap Kozjak)
7. Rinka (Slap Rinka)
8. Šumik (Slap Šumik)
9. Virje (Slap Virje)
10. Gostilje (Gostiljski vodopad)
11. Lisine (Lisinski vodopad; Vodopad Lisine)
12. Skakavac (Slap Skakavac)
13. Mirusha (Mirušini vodopadi; Mirusha vodopadi)
14. Ripaljka (Vodopad Ripaljka)
15. Sopotnica (Vodopad Sopotnica)
16. Jelovarnik (Vodopad Jelovarnik)
17. Martin Brod (Martinbrodski slapovi)
18. Milančev buk (Milančev slap)
19. Slap Čedca (Čedca)
20. Bijeli potok (Sunčani slap)
21. Slapovi Une (Una slapovi)
22. Slapovi Plive
23. Slap Svici
24. Veliki Prštavac (Prštavac)
25. Mali Prštavac
26. Čikola slapovi
27. Slap Šum

### K0103_01 – Navedi mjesto na prostoru bivše Jugoslavije u čijem je nazivu „planina“, „brdo“, „gora“ ili „vrh“.
Granice: Računaju se naselja, gradovi i općine čiji naziv sadrži riječ za planinu, brdo, goru ili vrh (uključujući oblike poput Podgorica). Ne računaju se planine i brda kao zemljopisni objekti bez naselja.
Osnovni popis: Podgorica; Nova Gorica; Velika Gorica; Podgora; Vrhovine; Brdo pri Kranju; Brdovec
Novi:
1. Vrhnika
2. Višnja Gora
3. Podbrdo
4. Planina pri Sevnici
5. Planina pri Ajdovščini
6. Gorica
7. Podgorač
8. Goričan
9. Vrhpolje
10. Podgorje
11. Podgrad
12. Zagorje ob Savi
13. Gornja Radgona
14. Brdarica
15. Vrhovo
16. Vrh

### K0103_02 – Navedi mjesto na prostoru bivše Jugoslavije u čijem je nazivu svetac (Sveti, Sveta, Sv., Šent-, Sankt ili San).
Granice: Računaju se naselja i gradovi čiji naziv sadrži ime sveca ili oblik Sveti/Sveta/Šent. Ne računaju se naselja koja se zovu samo po blagdanu ili danu (npr. Sveta Nedelja).
Osnovni popis: Sveti Stefan; Sveti Ivan Zelina; Šentjur; Sveti Martin na Muri; Sveti Filip i Jakov; Šentvid; Sveti Rok; Sveti Nikole
Novi:
1. Sveti Juraj
2. Sveti Križ Začretje
3. Šentilj
4. Šentjernej
5. Šentrupert
6. Šentlenart
7. Šentjanž
8. Šentjošt
9. Šentvid pri Stični
10. Sveta Marija
11. Sveti Petar u Šumi
12. Sveti Lovreč
13. Sveti Ilija
14. Sveti Đurđ
15. Sveti Križ
16. Sveti Tomaž
17. Sveti Jurij ob Ščavnici
18. Sveti Andraž v Slovenskih goricah
19. Sveti Ivan Žabno
20. Sveti Petar Orehovec
21. Sveti Juraj na Bregu
22. Sveti Naum
23. Sveti Marko
24. Sveti Vlaho
25. Šentlovrenc

### K0103_04 – Navedi mjesto na prostoru bivše Jugoslavije u čijem je nazivu „novi“, „nova“ ili „novo“.
Granice: Računaju se gradovi, općine i naselja čiji naziv sadrži pridjev novi/nova/novo (npr. Novi Sad, Novo Mesto). Ne računaju se nazivi u kojima „nov“ nije pridjev „novi“ u značenju „nov“.
Osnovni popis: Novi Sad; Novo Mesto; Novi Pazar; Nova Gorica; Novi Beograd; Nova Gradiška; Novigrad; Novi Travnik; Novi Marof; Novi Vinodolski; Novo Sarajevo; Novi Grad; Nova Varoš; Novo Brdo; Novi Bečej
Novi:
1. Novi Kneževac
2. Novi Itebej
3. Novi Karlovci
4. Novi Slankamen
5. Novi Žednik
6. Novo Selo
7. Nova Kapela
8. Nova Rača
9. Novi Golubovci
10. Novo Čiče
11. Novo Virje
12. Nova Bukovica
13. Novi Zagreb
14. Novo Miloševo
15. Novi Banovci
16. Novigrad Podravski
17. Nova Cerkev
18. Nova Vas
19. Nova Pazova
20. Novi Jankovci
21. Novi Kozjak
22. Novo Goričko

### K0104_01 – Navedi poznati ili visoki planinski vrh na prostoru bivše Jugoslavije.
Granice: Samo pojedinačni, imenovani vrh; ne cijeli planinski lanac, ne planina kao cjelina, ne naselje ni nacionalni park.
Osnovni popis: Triglav; Dinara; Maglić; Bjelašnica; Mangart; Đeravica; Bobotov kuk; Zla kolata; Golem Korab; Titov vrh; Midžor; Škrlatica; Grintovec; Sveti Jure; Pančićev vrh; Ljuboten; Vaganski vrh; Zelena glava
Novi:
1. Jalovec
2. Krn
3. Kanin
4. Špik
5. Prisojnik
6. Stol
7. Razor
8. Storžič
9. Kočna
10. Skuta
11. Ojstrica
12. Snežnik
13. Nanos
14. Uršlja gora
15. Peca
16. Volujak
17. Kom Vasojevićki
18. Kom Kučki
19. Vranica
20. Prenj
21. Cincar
22. Troglav
23. Kamešnica
24. Sinjal
25. Snježnik
26. Risnjak
27. Vojak
28. Sljeme
29. Pločno
30. Šator
31. Rtanj
32. Šiljak
33. Orjen
34. Jezerca
35. Maja Rosit
36. Solunska glava
37. Pelister
38. Jakupica
39. Kopaonik
40. Veliki Rudoka
41. Čvrsnica
42. Durmitor
43. Velika Kapela
44. Visočica

### K0104_02 – Navedi povijesnu pokrajinu ili tradicionalno imenovano regiju na prostoru bivše Jugoslavije.
Granice: Samo tradicionalna, povijesna ili zemljopisna imena regija i pokrajina; ne cijeli države, ne republike, ne gradovi ni općine, ne upravne jedinice novijeg datuma.
Osnovni popis: Istra; Dalmacija; Slavonija; Vojvodina; Lika; Banat; Srem; Međimurje; Hercegovina; Šumadija; Hrvatsko zagorje; Bačka; Baranja; Gorski kotar; Kordun; Podravina; Posavina; Dalmatinska Zagora; Bosanska krajina; Sandžak; Kranjska; Štajerska; Koroška; Primorska; Boka kotorska; Metohija; Dolenjska; Gorenjska; Prekmurje; Pomoravlje; Zeta; Bela krajina; Polimlje
Novi:
1. Banija
2. Pokuplje
3. Turopolje
4. Žumberak
5. Ravni kotari
6. Bukovica
7. Kvarner
8. Hrvatsko primorje
9. Konavle
10. Pelješac
11. Bosanska Posavina
12. Semberija
13. Podrinje
14. Romanija
15. Raška
16. Stari Vlah
17. Toplica
18. Mačva
19. Negotinska krajina
20. Timok
21. Podunavlje
22. Pešter
23. Tikveš
24. Povardarje
25. Pelagonija
26. Polog
27. Ovče Pole
28. Poreče
29. Mariovo
30. Prespa
31. Drenica
32. Kosovo
33. Notranjska
34. Savinjska
35. Posavje
36. Zasavje
37. Kras
38. Brkini
39. Goriška
40. Prlekija
41. Slovenske gorice
42. Haloze
43. Moslavina
44. Krbava
45. Livanjsko polje
46. Rudine
47. Brda
48. Crmnica
49. Paštrovići
50. Banjani
51. Vasojevići
52. Kuči
53. Bilogora
54. Gacko

### K0105_02 – Navedi skijaško ili zimskosportsko središte u regiji.
Granice: Skijaška središta sa žičarama i stazama, poznata turistima; ne sama planina bez skijališta.
Osnovni popis: Kopaonik; Kranjska Gora; Jahorina; Bjelašnica; Zlatibor; Krvavec; Vlašić; Mavrovo; Sljeme; Vogel; Rogla; Mariborsko Pohorje; Golte; Bjelolasica; Platak; Divčibare
Novi:
1. Cerkno
2. Kanin
3. Kope
4. Maribor Pohorje
5. Črna na Koroškem
6. Zatrnik
7. Španov vrh
8. Soriška planina
9. Kolašin 1600
10. Kolašin 1450
11. Žabljak
12. Savin kuk
13. Brezovica
14. Popova Šapka
15. Ravna planina
16. Blidinje
17. Igman
18. Kupres
19. Stara planina
20. Babin Zub
21. Goč
22. Crni vrh
23. Tornik
24. Zlatar
25. Mrkopalj
26. Ravna Gora
27. Ponikva
28. Pelister
29. Kruševo
30. Rudno
31. Rogla Zreče
32. Rakitovec
33. Trije kralji

### K0105_03 – Navedi malo obalno ribarsko mjesto ili luku.
Granice: Male obalne ribarske luke i mjesta s ribarskom tradicijom; ne veliki gradovi i ne otoci.
Osnovni popis: Piran; Perast; Izola; Rabac; Primošten; Orebić; Lovran; Mali Ston; Mošćenička Draga; Vrsar; Karlobag; Čavtat; Bigova; Prčanj
Novi:
1. Tribunj
2. Biograd na Moru
3. Pirovac
4. Rogoznica
5. Omiš
6. Makarska
7. Slano
8. Mlini
9. Zaton
10. Kumbor
11. Risan
12. Dobrota
13. Stoliv
14. Petrovac
15. Ulcinj
16. Pristan
17. Ankaran
18. Portorož
19. Volosko
20. Bakar
21. Kraljevica
22. Senj
23. Jablanac
24. Starigrad
25. Vinjerac
26. Rovinj
27. Fažana
28. Poreč
29. Novigrad
30. Kostrena
31. Zadar
32. Marina
33. Brsečine
34. Trpanj
35. Stari Bar
36. Đenovići
37. Krašići
38. Bijela

### K0106_01 – Navedi industrijske gradove na području bivše Jugoslavije.
Granice: Gradovi poznati po teškoj industriji, metalurgiji, rudarstvu ili brodogradnji; ne računaju se gradovi koji su samo luke, sveučilišta ili turistička mjesta.
Osnovni popis: Zenica; Tuzla; Kakanj; Banovići; Breza; Lukavac; Mostar; Sisak; Kutina; Pula; Split; Rijeka; Velenje; Trbovlje; Hrastnik; Zagorje ob Savi; Jesenice; Ravne na Koroškem; Bor; Majdanpek; Smederevo; Pančevo; Kragujevac; Lazarevac; Obrenovac; Kostolac; Pljevlja; Nikšić; Kosovska Mitrovica; Obilić
Novi:
1. Slavonski Brod
2. Vukovar
3. Osijek
4. Kraljevica
5. Trogir
6. Šibenik
7. Kraljevo
8. Kruševac
9. Valjevo
10. Priboj
11. Prijepolje
12. Užice
13. Čačak
14. Šabac
15. Loznica
16. Smederevska Palanka
17. Niš
18. Leskovac
19. Vranje
20. Zaječar
21. Raška
22. Zvornik
23. Jajce
24. Vitez
25. Travnik
26. Bugojno
27. Ugljevik
28. Gacko
29. Banja Luka
30. Prijedor
31. Ljubija
32. Vareš
33. Doboj
34. Maribor
35. Celje
36. Kranj
37. Idrija
38. Mežica
39. Šoštanj
40. Kidričevo
41. Slovenj Gradec
42. Bar
43. Podgorica
44. Zvečan
45. Kosovo Polje
46. Veles
47. Tetovo
48. Prilep
49. Kičevo
50. Kavadarci
51. Bitola
52. Radoviš
53. Probištip
54. Kratovo
55. Makedonska Kamenica
56. Negotino
57. Žitište

### K0201_03 – Navedi prvu razinu upravne podjele (županiju, pokrajinu, entitet ili distrikt) jedne od država regije.
Granice: Imenovana jedinica prve razine upravne podjele jedne od država regije (npr. županija u Hrvatskoj, pokrajina u Srbiji, entitet u BiH, distrikt). Općine, gradovi i druge niže jedinice se ne računaju.
Osnovni popis: Vojvodina; Republika Srpska; Federacija Bosne i Hercegovine; Istarska županija; Splitsko-dalmatinska županija; Osječko-baranjska županija; Međimurska županija; Brčko distrikt
Novi:
1. Zagrebačka županija
2. Krapinsko-zagorska županija
3. Sisačko-moslavačka županija
4. Karlovačka županija
5. Varaždinska županija
6. Koprivničko-križevačka županija
7. Bjelovarsko-bilogorska županija
8. Primorsko-goranska županija
9. Ličko-senjska županija
10. Virovitičko-podravska županija
11. Požeško-slavonska županija
12. Brodsko-posavska županija
13. Zadarska županija
14. Šibensko-kninska županija
15. Vukovarsko-srijemska županija
16. Dubrovačko-neretvanska županija
17. Grad Zagreb
18. Kanton Sarajevo
19. Tuzlanski kanton
20. Zeničko-dobojski kanton
21. Unsko-sanski kanton
22. Posavski kanton
23. Bosansko-podrinjski kanton
24. Srednjobosanski kanton
25. Hercegovačko-neretvanski kanton
26. Zapadnohercegovački kanton
27. Kanton 10
28. Osrednjeslovenska regija
29. Gorenjska regija
30. Podravska regija
31. Savinjska regija
32. Pomurska regija
33. Goriška regija
34. Obalno-kraška regija
35. Jugovzhodna Slovenija
36. Posavska regija
37. Zasavska regija
38. Primorsko-notranjska regija
39. Koroška regija
40. Skopski regija
41. Pelagonijski regija
42. Polog regija
43. Vardarski regija
44. Istočni regija
45. Jugoistočni regija
46. Jugozapadni regija
47. Severoistočni regija
48. Kosovo i Metohija
49. Južnobanatski okrug
50. Srednjobanatski okrug
51. Sjevernobanatski okrug
52. Sjevernobački okrug
53. Zapadnobački okrug
54. Južnobački okrug
55. Sremski okrug
56. Mačvanski okrug
57. Beogradski okrug
58. Grad Beograd
59. Kolubarski okrug
60. Podunavski okrug
61. Braničevski okrug
62. Šumadijski okrug
63. Pomoravski okrug
64. Borski okrug
65. Zaječarski okrug
66. Zlatiborski okrug
67. Moravički okrug
68. Raški okrug
69. Rasinski okrug
70. Nišavski okrug
71. Toplički okrug
72. Pirotski okrug
73. Jablanički okrug
74. Pčinjski okrug

### K0202_02 – Navedi planinski prijevoj (sedlo) na prostoru bivše Jugoslavije, poznat po cesti ili planinskom putu.
Granice: Imenovani prijevoji i sedla cesta ili planinskih staza; ne planine, ne vrhovi i ne tuneli.
Osnovni popis: Vršič; Ljubelj; Vratnik; Ivan sedlo; Predel; Veliki Alan; Mali Alan; Kapela; Sozina
Novi:
1. Korensko sedlo
2. Trojane
3. Črnivec
4. Pavličevo sedlo
5. Čakor
6. Makljen
7. Krstac
8. Jabuka
9. Čemerno
10. Romanija
11. Kolovrat
12. Podkoren
13. Jezerski vrh
14. Mrzla Vodica
15. Oštarije
16. Prezid
17. Čakor prijevoj
18. Ostrovo
19. Prevalac

### K0202_03 – Navedi planinsko selo ili naselje na prostoru bivše Jugoslavije, poznato turistima.
Granice: Sela i planinska naselja u gorama ili na planinskim visoravnima; ne gradovi, ne nacionalni parkovi i ne ski-centri bez naselja.
Osnovni popis: Kranjska Gora; Trenta; Ribčev Laz; Stara Fužina; Solčava; Zlatibor; Mavrovo; Galičnik; Lukomir; Brezovica; Kolašin
Novi:
1. Bohinj
2. Zgornje Jezersko
3. Jezersko
4. Log pod Mangartom
5. Podkoren
6. Mojstrana
7. Logarska dolina
8. Luče
9. Robanov kot
10. Bovec
11. Begovo Razdolje
12. Mrkopalj
13. Baške Oštarije
14. Zavižan
15. Štirovača
16. Žabljak
17. Šavnik
18. Plužine
19. Njeguši
20. Vuča
21. Plav
22. Gusinje
23. Rugova
24. Restelica
25. Magarevo
26. Malovište
27. Lazaropole
28. Jance
29. Umoljani
30. Trnovo
31. Blidinje
32. Kupres
33. Babanovac
34. Brzeće
35. Mokra Gora
36. Sirogojno
37. Divčibare
38. Kaluđerske Bare
39. Zaovine
40. Mitrovac
41. Babin Zub
42. Topli Do
43. Dojkinci
44. Zlatar
45. Planica
46. Vrata
47. Krma
48. Kot

### K0301_01 – Navedi nešto što vozači na dugom putovanju autocestom u bivšoj Jugoslaviji vide ili susreću na cesti.
Granice: Računaju se objekti, mjesta i situacije na autocesti ili uz nju (npr. naplatna postaja, odmorište). Ne računaju se gradovi, tuneli ni nazivi tvrtki.
Osnovni popis: naplatna postaja; odmorište; benzinska crpka; granični prijelaz; policijska kontrola; radovi na cesti; prometna gužva; prometna nesreća; brzinska kamera; ležeći policajac; most; restoran uz cestu; motel; servis za vozila; stoka na cesti; prodavači voća uz cestu
Novi:
1. zaustavna traka
2. promjenjivi prometni znakovi
3. zvučne barijere
4. kamioni
5. vučna služba
6. divljač na cesti
7. bura
8. magla
9. parkiralište
10. parkiralište za kamione
11. punionica za električna vozila
12. elektronska naplata cestarine
13. hitna pomoć
14. policijska patrola
15. poledica
16. snijeg
17. zatvorena traka
18. zaštitna ograda
19. prometni znakovi
20. reklamni panoi
21. smjerokazi
22. zatvaranje autoceste
23. privremena regulacija prometa
24. toaleti uz cestu
25. bankina
26. usporeni promet
27. kišna cesta
28. vjetar
29. tunel zatvoren

### K0301_02 – Navedi poznate cestovne tunele u bivšoj Jugoslaviji koje koriste automobili.
Granice: Računaju se imenovani cestovni tuneli kroz planine, brda ili ispod njih na području bivše Jugoslavije. Ne računaju se željeznički tuneli, pothodnici ni tuneli u gradovima bez posebnog imena.
Osnovni popis: Učka; Karavanke; Ljubelj; Mala Kapela; Sveti Rok; Sozina; Vrmac
Novi:
1. Tuhobić
2. Sveti Ilija
3. Brinje
4. Plasina
5. Golovec
6. Šentvid
7. Podmilj
8. Dekani
9. Markovec
10. Kastelec
11. Ivan
12. Pećine
13. Trojane
14. Predor Karavanke

### K0302_01 – Navedi dijelove ili opremu vagona i lokomotive, unutrašnje ili vanjske.
Granice: Vrijedi bilo koji dio ili oprema vagona ili lokomotive, unutra ili vani. Ne vrijede cijeli vlakovi, tračnice, kolodvori ni signali uz prugu.
Osnovni popis: pantograf; kotač; prozor; vrata; sjedalo; odbojnik; kvačilo; kabina strojovođe; reflektor; zahod; bogi; klima-uređaj; pepeljara
Novi:
1. kočnica
2. osovina
3. opruga
4. vučna kuka
5. harmonika
6. polica za prtljagu
7. ležaj
8. kupe
9. hodnik
10. stolić
11. ručica za kočenje u nuždi
12. brzinomjer
13. manometar
14. ovjes
15. šasija
16. vučni motor
17. transformator
18. kompresor
19. sirena
20. brisač
21. osvjetljenje
22. grijanje
23. ventilacija
24. rukohvat
25. zvonce
26. peć
27. dizelski motor
28. kotačni slog
29. okretno postolje
30. stepenice
31. naslon
32. vješalica
33. zavjesa
34. razglas
35. ekran
36. vjetrobran
37. amortizer
38. vučna poluga
39. pregrada
40. pisoar
41. umivaonik
42. spavaće kolo

### K0303_01 – Navedi marku osobnih automobila koja se prodaje ili proizvodi u Europi.
Granice: Samo marke osobnih automobila (ne kamioni, motocikli, autobusi ni modeli kao nazivi); marka mora biti stvarno prisutna na europskom tržištu ili proizvedena u Europi.
Osnovni popis: Volkswagen; Mercedes-Benz; BMW; Audi; Opel; Renault; Peugeot; Citroën; Fiat; Škoda; Zastava; Ford; Toyota; Hyundai; Kia; Dacia; Seat; Lada; Tesla; Volvo; Mazda; Honda; Nissan; Suzuki; Mitsubishi; Subaru; Porsche; Ferrari; Lamborghini; Jaguar; Land Rover; Alfa Romeo; Lancia; Mini; Smart; Chevrolet; Cadillac; Jeep; Dodge; Chrysler; Lexus; BYD; MG; Saab; Bugatti; Lotus; McLaren; Aston Martin; Maserati; Bentley; Rolls-Royce; Ssangyong; Daewoo; Cupra; Polestar; Infiniti; Genesis; Chery; Abarth; Alpine; DS; Trabant; Tatra
Novi:
1. Rover
2. Vauxhall
3. Lincoln
4. GMC
5. Ram
6. Buick
7. Pontiac
8. Isuzu
9. Daihatsu
10. Tata
11. Mahindra
12. Geely
13. Great Wall
14. Lynk & Co
15. Nio
16. Koenigsegg
17. Pagani
18. Rimac
19. Morgan
20. Alpina
21. Maybach
22. Rivian
23. Lucid
24. Wartburg
25. Moskvič
26. GAZ
27. Simca
28. Talbot
29. Matra
30. Innocenti
31. De Tomaso
32. Hummer
33. Austin
34. KGM
35. Oldsmobile
36. Plymouth
37. Mercury
38. Peugeot Citroën
39. Autobianchi
40. Lada Niva
41. Brabus
42. Opel Vauxhall
43. MG Rover
44. Fisker
45. XPeng
46. Zeekr
47. Leapmotor
48. Dongfeng
49. Seat Cupra

### K0303_02 – Navedi prekršaj u vožnji zbog kojeg vozača može zaustaviti ili kazniti policija.
Granice: Samo ponašanje vozača tijekom vožnje (ne parkiranje, ne prometne nesreće, ne dokumenti i ne tehnički pregled); radnja mora biti kažnjiva u većini zemalja regije.
Osnovni popis: prekoračenje dopuštene brzine; vožnja pod utjecajem alkohola; vožnja bez vezanja sigurnosnog pojasa; korištenje mobitela za vrijeme vožnje; vožnja na crveno svjetlo; vožnja pod utjecajem droga; vožnja bez vozačke dozvole; nepropisno preticanje; nepoštivanje znaka STOP; nepoštivanje prednosti prolaska; vožnja bez obvezne osiguranja; vožnja preblizu vozilu ispred; vožnja u suprotnom smjeru; bijeg s mjesta prometne nesreće; nepravilno osiguravanje djeteta u autu; vožnja s neupaljenim svjetlima po lošem vidljivosti; prekomjerno dimljenje ispušnih plinova; vožnja unatrag na autocesti
Novi:
1. vožnja po zaustavnoj traci
2. nepropisno okretanje
3. nepropisno prestrojavanje
4. nepropisno skretanje
5. neuključivanje žmigavca
6. nepropuštanje pješaka na pješačkom prijelazu
7. vožnja bez zimske opreme
8. vožnja bez kacige
9. ometanje vozila hitnih službi
10. vožnja pod utjecajem lijekova
11. odbijanje alkotesta
12. vožnja po pješačkoj stazi
13. zaustavljanje na autocesti
14. preticanje preko pune crte
15. preticanje na pješačkom prijelazu
16. neprilagođena brzina
17. utrkivanje na cesti
18. nepaljenje svjetala danju
19. vožnja po nogostupu
20. vožnja preko pune crte
21. pretjecanje u koloni
22. vožnja pod utjecajem narkotika
23. nepropisno zaustavljanje
24. uklanjanje s mjesta nesreće
25. vožnja u kontrasmjeru

### K0304_01 – Navedi nešto što se radi ili nalazi u putničkom terminalu zračne luke.
Granice: Koraci putovanja i mjesta u terminalu (šalteri, kontrole, izlazi, prodajni i uslužni sadržaji); ne nazivi zračnih luka, aviokompanija, zrakoplova ni gradova.
Osnovni popis: check-in; sigurnosna kontrola; putovnička kontrola; carinska kontrola; ukrcaj; izlaz za ukrcaj; traka za prtljagu; šalter za prtljagu; duty free; čekaonica; informacije; mjenjačnica; bankomat; kafić; restoran; toalet; ljekarna; kolica za prtljagu; odlasci i dolasci; taksi stajalište; molitvena soba; vaga za prtljagu
Novi:
1. ukrcajna karta
2. samoposlužni check-in
3. kiosk za prijavu
4. X-ray
5. detektor metala
6. skeniranje tijela
7. kontrola prtljage
8. kontrola tekućina
9. turistička informacija
10. trgovine
11. suveniri
12. pokretne stepenice
13. autobus do zrakoplova
14. shuttle
15. lounge
16. VIP salon
17. dječja igraonica
18. soba za dojenje
19. ured za izgubljeni prtljag
20. informacijski ekran
21. razglas
22. Wi-Fi
23. punionica za mobitel
24. klupe
25. fast food
26. kiosk
27. rent-a-car
28. parkiralište
29. autobusna stanica
30. vlak
31. policija
32. hitna pomoć
33. povrat PDV-a
34. carinska deklaracija
35. dvorana dolazaka
36. dvorana odlazaka
37. izgubljeni prtljag

### K0304_02 – Navedi proizvođača ili poznati model putničkog zrakoplova.
Granice: Proizvođači i poznati modeli putničkih zrakoplova (avioni za prijevoz putnika); ne nazivi aviokompanija, zračnih luka ni vojnih aviona.
Osnovni popis: Airbus; Boeing; Embraer; ATR; Bombardier; Fokker; Tupolev; Iljušin; Antonov; Jakovljev; Sukhoi Superjet; Airbus A320; Boeing 737; Boeing 747; Boeing 777; Boeing 787; Airbus A380; Airbus A330; Boeing 727; Concorde; Antonov An-2; Douglas DC-9
Novi:
1. Airbus A319
2. Airbus A321
3. Airbus A350
4. Airbus A340
5. Airbus A310
6. Airbus A300
7. Airbus A220
8. Boeing 767
9. Boeing 757
10. Boeing 707
11. Boeing 717
12. Boeing 737 MAX
13. Boeing 737-800
14. Lockheed TriStar
15. McDonnell Douglas
16. MD-80
17. MD-11
18. Douglas DC-3
19. Douglas DC-10
20. Douglas DC-8
21. Douglas DC-6
22. Caravelle
23. Vickers Viscount
24. De Havilland Comet
25. Dash 8
26. CRJ-900
27. Embraer E190
28. ERJ-145
29. Saab 340
30. Saab 2000
31. BAe 146
32. Avro RJ
33. Dornier 328
34. Tupolev Tu-134
35. Tupolev Tu-154
36. Iljušin Il-62
37. Iljušin Il-86
38. Iljušin Il-96
39. Jakovljev Jak-42
40. Tupolev Tu-144
41. Tupolev Tu-204
42. Comac C919
43. Comac
44. Convair
45. Lockheed Constellation
46. Bombardier C Series
47. Short
48. Cessna
49. Pilatus
50. Beechcraft
51. Britten-Norman

### K0305_01 – Navedi nešto što putnici najčešće rade dok se voze autobusom, tramvajem ili metroom.
Granice: Radnje putnika tijekom vožnje (ne kupnja karte, ne ponašanje vozača i ne radnje na stajalištu).
Osnovni popis: Gledati kroz prozor; Gledati u mobitel; Slušati glazbu; Razgovarati; Čitati knjigu; Čitati novine; Spavati; Pisati poruke; Igrati igrice na mobitelu; Gledati film ili seriju; Držati se za rukohvat; Stajati uz vrata; Ustupiti mjesto; Jesti; Nositi kupovinu; Gledati na sat; Pratiti najave stanica; Učiti za ispit; Plesti; Brijati se
Novi:
1. Provjeravati kartu
2. Validirati kartu
3. Razgovarati telefonom
4. Slušati podcast
5. Promatrati ljude
6. Šminkati se
7. Provjeravati red vožnje
8. Odgovarati na e-poštu
9. Raditi na laptopu
10. Fotografirati
11. Pratiti društvene mreže
12. Pritiskati tipku za stanicu
13. Čitati e-knjigu
14. Rješavati križaljku
15. Sanjariti
16. Pozdravljati poznanike
17. Čekati svoju stanicu
18. Pogledati kartu
19. Ustupati mjesto starijima
20. Slikati kroz prozor

### K0401_01 – Navedi umjetno jezero nastalo izgradnjom brane na rijeci u bivšoj Jugoslaviji.
Granice: Samo jezera nastala branom (akumulacije); prirodna jezera se ne računaju.
Osnovni popis: Jablaničko jezero; Bilećko jezero; Modrac; Ramsko jezero; Peručko jezero; Vlasinsko jezero; Perućačko jezero; Gazivode; Batlava; Mavrovo; Tikveš; Kozjak; Vogršček
Novi:
1. Buško blato
2. Salakovac
3. Zvorničko jezero
4. Višegradsko jezero
5. Zaovine
6. Lokvarsko jezero
7. Bajer
8. Sabljaci
9. Butoniga
10. Varaždinsko jezero
11. Dubrava jezero
12. Čakovec jezero
13. Ptujsko jezero
14. Gruža
15. Ćelije
16. Zavoj
17. Barje
18. Lisina
19. Bovan
20. Grlište
21. Međuvršje
22. Prvonek
23. Vrutci
24. Rovni
25. Đerdapsko jezero
26. Srebrno jezero
27. Badovac
28. Radoniq
29. Ujmani
30. Glažnja
31. Mladost
32. Lipkovo
33. Strezevo
34. Matka
35. Globočica
36. Špilje
37. Debarsko jezero
38. Krupac
39. Slano
40. Vrtac
41. Otilovići
42. Ričice
43. Mavčiče
44. Moste
45. Ćepić polje
46. Mostarsko blato
47. Sniježnica
48. Boračko jezero

### K0402_02 – Navedi klisure, kanjone ili špilje u bivšoj Jugoslaviji koje posjećuju turisti.
Granice: Vrijede imenovane prirodne klisure, kanjoni i špilje; umjetni tuneli i rudnici ne vrijede.
Osnovni popis: Postojnska jama; Vintgar; Đerdap; Škocjanske jame; Paklenica; Matka; Tara; Piva; Vjetrenica; Veternica; Resavska pećina; Lazarev kanjon; Zrmanja; Baredine; Stopića pećina; Treska; Lipska pećina; Tolminska korita
Novi:
1. Predjama
2. Križna jama
3. Pekel
4. Pivka jama
5. Planinska jama
6. Županova jama
7. Rakov Škocjan
8. Divje babe
9. Snežna jama
10. Dovžanova soteska
11. Iški Vintgar
12. Mostnica
13. Kamniška Bistrica
14. Bijambare
15. Vrelo Bosne
16. Rakitnica
17. Kanjon Neretve
18. Kanjon Une
19. Kanjon Drine
20. Kanjon Plive
21. Prokoško
22. Rugova
23. Gadime
24. Mirusha
25. Morača
26. Nevidio
27. Komarnica
28. Mala rijeka
29. Cetina kanjon
30. Rječina
31. Mrežnica
32. Cerovačke špilje
33. Manita peć
34. Modrič
35. Samograd
36. Vela spila
37. Biserujka
38. Lokvarka
39. Šipun
40. Grapčeva špilja
41. Modra špilja
42. Zlotska pećina
43. Sićevačka klisura
44. Jerma
45. Uvac
46. Ovčar Banja
47. Prekonoga
48. Rajkova pećina
49. Risovača
50. Potpećka pećina
51. Bogovinska pećina
52. Demir Kapija
53. Vrelo pećina
54. Radika
55. Sopota
56. Slap Savica

### K0403_02 – Navedi poluotok ili rt na području bivše Jugoslavije.
Granice: Samo imenovani poluotoci, rtovi i uvale s vlastitim imenom. Otoci se ne ubrajaju.
Osnovni popis: Istra; Pelješac; Luštica; Savudrija; Kamenjak; Prevlaka; Strunjan; Debeli rtič
Novi:
1. Marjan
2. Lapad
3. Klek
4. Rt Madona
5. Rt Ploče
6. Zlatni rat
7. Rt Oštro
8. Rt Platamuni
9. Ratac
10. Oštra
11. Sveti Stefan
12. Babin Kuk
13. Barbariga
14. Ćiovo
15. Kamenovo
16. Rt Gradina
17. Rat
18. Punta Križa
19. Rt Planka

### K0404_02 – Navedi dolinu rijeke ili nazvanu dolinu na prostoru bivše Jugoslavije.
Granice: Nazvane doline; cijele regije i planinski lanci se ne računaju.
Osnovni popis: Neretva; Vardar; Morava; Soča; Savinja; Ibar; Zeta; Mirna; Nišava; Kupa
Novi:
1. Logarska dolina
2. Vrata
3. Trenta
4. Krma
5. Radovna
6. Zgornjesavska dolina
7. Lepena
8. Planica
9. Una
10. Bosna
11. Vrbas
12. Drina
13. Sava
14. Drava
15. Mura
16. Sana
17. Pliva
18. Cetina
19. Krka
20. Zrmanja
21. Rječina
22. Dobra
23. Lim
24. Piva
25. Tara
26. Morača
27. Zapadna Morava
28. Južna Morava
29. Timok
30. Kolubara
31. Pčinja
32. Lepenac
33. Drim
34. Bregalnica
35. Radika
36. Treska
37. Crna Reka
38. Sutjeska
39. Dolina Sutjeske
40. Kotorski zaljev
41. Polog
42. Pelagonija
43. Dolina Jadra
44. Dolina Sane
45. Dolina Mrežnice

### K0405_01 – Navedi divlju životinju koja je u regiji ugrožena ili zaštićena.
Granice: Samo divlje životinje, poznate kao ugrožene ili zaštićene vrste; ne kućni ljubimci ni domaće životinje.
Osnovni popis: Mrki medvjed; Euroazijski ris; Vuk; Vidra; Divlja mačka; Glavata želva; Dobri dupin; Europska jegulja; Čovječja ribica; Bjeloglavi sup; Orao krstaš; Dalmatinski pelikan; Moruna
Novi:
1. Šakal
2. Divokoza
3. Alpski svizac
4. Alpski kozorog
5. Dabar
6. Orao zmijar
7. Suri orao
8. Sova ušara
9. Crna roda
10. Mramorna pastrva
11. Ohridska pastrva
12. Barska kornjača
13. Tetrijeb gluhan
14. Kuna zlatica
15. Kuna bjelica
16. Sivi sokol
17. Egipatski sup
18. Riđa čaplja
19. Veliki tetrijeb
20. Pjegavi orao
21. Eja močvarica
22. Orao ribar
23. Sokol selac
24. Zeleni gušter
25. Poskok
26. Tvor
27. Alpski vuk
28. Planinska rovka
29. Šumska rovka
30. Divlja svinja

### K0405_02 – Navedi zaštićeno područje u regiji koje je park prirode, krajinski park, posebni rezervat prirode ili biosferni rezervat, a nije nacionalni park.
Granice: Samo imenovana zaštićena područja s ovim nazivima; nacionalni parkovi se ne broje.
Osnovni popis: Kopački rit; Lonjsko polje; Medvednica; Papuk; Učka; Vransko jezero; Žumberak – Samoborsko gorje; Hutovo Blato; Blidinje; Sečoveljske soline; Logarska dolina; Golija-Studenica; Uvac; Carska bara
Novi:
1. Telašćica
2. Lastovsko otočje
3. Velebit
4. Biokovo
5. Dinara
6. Kozjanski park
7. Škocjanske jame
8. Notranjski park
9. Goričko
10. Strunjan
11. Ljubljansko barje
12. Škocjanski zatok
13. Zasavica
14. Obedska bara
15. Deliblatska peščara
16. Gornje Podunavlje
17. Ludaš
18. Slano Kopovo
19. Stara planina
20. Bardača
21. Bijambare
22. Piva
23. Jasen
24. Ezerani
25. Cerkniško jezero
26. Kolpa
27. Radensko polje
28. Tikvara

### K0502_01 – Navedi europski grad izvan bivše Jugoslavije u koji ljudi iz regije rado idu na vikend-izlet.
Granice: Samo gradovi u Europi izvan bivše Jugoslavije, ne države; gradovi iz regije ne računaju.
Osnovni popis: Beč; Budimpešta; Venecija; Prag; Rim; Pariz; Berlin; London; Amsterdam; Barcelona; Milano; Firenca; Salzburg; Graz; Bratislava; Krakov; Madrid; München; Trst; Brugge
Novi:
1. Klagenfurt
2. Villach
3. Linz
4. Innsbruck
5. Sopron
6. Szeged
7. Pécs
8. Brno
9. Varšava
10. Verona
11. Padova
12. Bolonja
13. Napulj
14. Torino
15. Lisabon
16. Istanbul
17. Atena
18. Solun
19. Sofija
20. Bukurešt
21. Dresden
22. Hamburg
23. Köln
24. Frankfurt
25. Zürich
26. Bern
27. Lyon
28. Nica
29. Bruxelles
30. Kopenhagen
31. Stockholm
32. Dublin
33. Edinburgh
34. Tirana
35. Sevilla
36. Valencia
37. Bergamo
38. Maastricht
39. Luzern
40. Interlaken
41. Ženeva
42. Basel
43. Genova
44. Udine
45. Gorizia
46. Lille
47. Porto
48. Granada
49. Gdańsk
50. Wrocław
51. Helsinki
52. Oslo
53. Moskva
54. Beograd

### K0601_01 – Navedi ručni alat za rad u vrtu ili na polju.
Granice: Samo alati koji se koriste rukom u vrtu, na gredici ili u polju; bez motornih strojeva (npr. motorna kosilica, motorna pila, motokultivator).
Osnovni popis: lopata; grablje; motika; vile; kosa; srp; vrtlarske škare; lopatica; ašov; ručna pila; kramp; okopavač; čapa
Novi:
1. sjekira
2. kantica za zalijevanje
3. škare za živicu
4. škare za granje
5. kosir
6. srpić
7. mala vila
8. kolica
9. metla
10. sito
11. vrtni nož
12. oštrilica
13. brusni kamen
14. kosijer
15. sadilica za lukovice
16. ručni kultivator
17. vrtna vila
18. grabljice
19. čekić
20. nož za cijepljenje
21. škarice
22. rezač
23. ručna sijačica
24. mali kramp

### K0602_01 – Navedi poljoprivredno vozilo ili stroj koji se koristi na farmi.
Granice: Traktori, priključni strojevi i vozila za rad na poljoprivrednom gospodarstvu; ručni alati ne ubrajaju se.
Osnovni popis: Traktor; Kombajn; Plug; Prikolica; Sijačica; Prskalica; Drljača; Kultivator; Balirka; Tanjurača; Sadilica; Utovarivač; Greblica; Muzilica
Novi:
1. Rasipač gnojiva
2. Kosilica
3. Mulčer
4. Sjenokosilica
5. Prevrtač sijena
6. Silažni kombajn
7. Berač kukuruza
8. Cisterna za gnojovku
9. Rasipač stajskog gnoja
10. Podrivač
11. Valjak
12. Freza
13. Rotofreza
14. Berač krumpira
15. Vadilica krumpira
16. Sadilica krumpira
17. Atomizer
18. Čelni utovarivač
19. Teleskopski rukovatelj
20. Miješalica stočne hrane
21. Sušara
22. Okretni plug
23. Drobilica
24. Mlin čekićar
25. Čistilica žita
26. Sakupljač kamenja
27. Pneumatska sijačica
28. Balirka za okrugle bale

### K0603_02 – Navedi ljepilo, masu za popunjavanje ili brtvilo koje se koristi u gradnji ili popravcima kuće.
Granice: Samo materijal ili vrsta proizvoda za lijepljenje, popunjavanje ili brtvljenje; ne alat, ne boja i ne sama građevina.
Osnovni popis: silikon; poliuretanska pjena; kit; glet; epoksi; kontaktno ljepilo; ljepilo za pločice; ljepilo za drvo; akril; bitumenska masa; mastiks; ljepilo za tapete
Novi:
1. cementno ljepilo
2. fleksibilno ljepilo
3. fugirna masa
4. mort
5. vapneni mort
6. gips
7. špahtla masa
8. masa za izravnavanje
9. tekuća guma
10. hidroizolacija
11. teflon traka
12. kudelja
13. sanitarni silikon
14. montažno ljepilo
15. tekući čavli
16. superljepak
17. dvokomponentno ljepilo
18. PVC ljepilo
19. ljepilo za stiropor
20. ljepilo za parket
21. ljepilo za linoleum
22. poliuretansko ljepilo
23. brtvena traka
24. bitumenska traka
25. cement
26. vapno

### K0604_01 – Navedi dio ili okov vrata ili prozora, koji se koristi u svakodnevnom životu u cijeloj regiji.
Granice: Dijelovi i okovi vrata i prozora (šarke, brave, kvake, zasuni, okviri, pragovi, kapci); ne ključevi, ne tiple, vijci ni staklo.
Osnovni popis: šarka; brava; kvaka; ručka; zasun; cilindar; dovratnik; prag; okvir; krilo; štok; špijunka; stoper; kapak
Novi:
1. zatvarač
2. samozatvarač
3. lanac
4. rozeta
5. ključanica
6. patent brava
7. brtva
8. kuka
9. roletna
10. škure
11. žaluzine
12. klupica
13. nadvratnik
14. okov
15. limitator
16. panti
17. reza
18. rolo
19. sigurnosni lanac
20. prozorska ručica
21. kvaka prozora
22. stakleni dio
23. komarnik
24. griljaža
25. okvir prozora

### K0605_01 – Navedi dio zgrade ili kuće, konstrukcijski dio ili element.
Granice: Samo konstrukcijski dijelovi i elementi samog objekta (zgrade ili kuće); ne uređaji, ne prostorije, ne materijali.
Osnovni popis: Krov; Zid; Temelj; Strop; Greda; Stup; Pod; Prozor; Vrata; Stepenice; Balkon; Dimnjak; Fasada; Ograda; Oluk; Sljeme; Pregrada; Parapet; Krovni rog; Zabat; Nadvoj
Novi:
1. Rogovi
2. Rožnjača
3. Nadstrešnica
4. Trijem
5. Terasa
6. Lođa
7. Erker
8. Vijenac
9. Mansarda
10. Potkrovlje
11. Podrum
12. Prizemlje
13. Kat
14. Temeljna ploča
15. Armatura
16. Podest
17. Stubište
18. Ložište
19. Luk
20. Svod
21. Kupola
22. Okapnica
23. Atika
24. Serklaž
25. Nosivi zid
26. Međukatna konstrukcija
27. Naglavnica
28. Krovni prozor
29. Streha
30. Ploča

### K0605_02 – Navedi veliku građevinu za promet ili vodu.
Granice: Velike građevine kao što su mostovi, tuneli, brane, ceste i kanali; ne vozila, ne stanice, ne kuće, ne mjesta po imenu.
Osnovni popis: Most; Tunel; Cesta; Autocesta; Brana; Stari most; Brankov most; Gazela; Pelješki most; Đerdapska brana; Karavanke; Viadukt; Nadvožnjak; Podvožnjak; Obilaznica; Kanal; Višegradska ćuprija; Nasip
Novi:
1. Prevodnica
2. Akvedukt
3. Petlja
4. Vodotoranj
5. Gat
6. Lukobran
7. Pristanište
8. Luka
9. Pruga
10. Žičara
11. Žeželjev most
12. Varadinski most
13. Most na Adi
14. Most slobode
15. Zmajski most
16. Tromostovje
17. Latinska ćuprija
18. Kameni most
19. Črni Kal
20. Maslenički most
21. Krčki most
22. Most dr. Franje Tuđmana
23. Brana Mratinje
24. Brana Peruća
25. Brana Zvornik
26. Brana Bajina Bašta
27. Akumulacija
28. Jaz
29. Ustava
30. Kružni tok
31. Raskrižje
32. Željeznički most
33. Pješački most
34. Mol
35. Marina
36. Hidroelektrana
37. Uspinjača
38. Ćuprija Arslanagića

### K0606_01 – Navedi vrste svjetiljki i rasvjetnih tijela koja se koriste u domu.
Granice: Broje se svjetiljke i rasvjetna tijela za stan ili kuću; ne broje se žarulje, prekidači i javna rasvjeta na ulicama.
Osnovni popis: luster; stolna lampa; podna lampa; zidna svjetiljka; plafonjera; spot; noćna lampica; LED traka; neonska cijev; lampion; lampa od himalajske soli
Novi:
1. viseća svjetiljka
2. stropna svjetiljka
3. ugradbena svjetiljka
4. tračnica sa spotovima
5. lampa s abažurom
6. lava lampa
7. radna lampa
8. svjetiljka za čitanje
9. LED panel
10. fluorescentna svjetiljka
11. ukrasna lampa
12. senzorska svjetiljka
13. zidna aplika
14. dječja noćna lampa
15. svijećnjak
16. uljanica
17. petrolejka
18. lampa sa šeširom
19. kuglasta lampa

### K0606_02 – Navedi vrste zidnih obloga, tapeta, žbuka i zidnih ukrasa za unutarnje zidove stana ili kuće.
Granice: Broje se zidne obloge, tapete, žbuke i zidni ukrasi za unutarnje zidove; ne broje se boje i podne obloge.
Osnovni popis: tapeta; vinilna tapeta; flizelin tapeta; žbuka; gipsana žbuka; venecijanski štuk; keramičke pločice; gipskartonska ploča; drvena lamperija; mural; freska; tapiserija; zidni tepih; pluto tapeta
Novi:
1. štuko
2. dekorativna žbuka
3. mikrocement
4. fototapeta
5. zidna naljepnica
6. zidni panel
7. 3D paneli
8. zidne letvice
9. drvena obloga
10. obloga od opeke
11. kamena obloga
12. klinker pločice
13. ukrasno kamenje
14. plutena obloga
15. tekstilna obloga
16. jutena tapeta
17. tapeta od stakloplastike
18. bambus tapeta
19. strukturalna žbuka
20. mineralna žbuka
21. mozaik
22. drvene lamele
23. štukature
24. rozete
25. zidne lajsne
26. stiropor ukrasi

### K0702_01 – Navedi česту bolest ili tegobu koju ljudi u regiji često imaju.
Granice: Samo česte i poznate bolesti; ne stručni nazivi rijetkih sindroma, ne pojedinačni simptomi kao kašalj ili glavobolja.
Osnovni popis: prehlada; gripa; angina; upala pluća; bronhitis; astma; alergija; dijabetes; visoki tlak; migrena; žgaravica; čir na želucu; bubrežni kamenac; upala mokraćnog mjehura; hemoroidi; kila; reuma; artroza; osteoporoza; infarkt; moždani udar; rak; ospice; vodene kozice; zauške; šarlah; hepatitis; anemija; upala uha; sinusitis; karijes; išijas; štucavica; mamurluk
Novi:
1. upala krajnika
2. depresija
3. anksioznost
4. visok kolesterol
5. pretilost
6. gastritis
7. giht
8. herpes
9. šindre
10. psorijaza
11. akne
12. konjunktivitis
13. skolioza
14. hernija diska
15. Alzheimerova bolest
16. Parkinsonova bolest
17. epilepsija
18. aritmija
19. proširene vene
20. žučni kamenci
21. upala slijepog crijeva
22. celijakija
23. sindrom iritabilnog crijeva
24. peludna groznica
25. Lymska bolest
26. trovanje hranom
27. COVID-19
28. hipotireoza
29. hipertireoza
30. katarakta
31. glaukom
32. kratkovidnost
33. angina pektoris
34. ateroskleroza
35. upala zglobova
36. upala žučnog mjehura

### K0703_01 – Navedi zanimanje koje je nekada bilo često, a danas je rijetko ili nestalo.
Granice: Samo zanimanja koja su danas nestala ili gotovo nestala; ne vrijede današnja uobičajena zanimanja, zanati iz obrade drva i metala te tekstilni zanati.
Osnovni popis: kočijaš; vodonoša; telefonist; paljač; pisar; kiridžija; lađar; mjenjač; telegrafist
Novi:
1. ložač
2. strojopisac
3. stenograf
4. splavar
5. ćumurdžija
6. bunardžija
7. ledar
8. nosač
9. kondukter
10. kolporter
11. konjovodac
12. konjušar
13. sakupljač krpa
14. ulični pisar
15. mljekar
16. čistač cipela
17. prodavač vode
18. ložač parnih lokomotiva
19. brijač
20. dimnjačar
21. kovčežar
22. daktilografkinja

### K0703_02 – Navedi zanat koji izrađuje, krpi ili ukrašava tkaninu, odjeću, pletivo, šešire ili tepihe.
Granice: Samo zanati koji rade s tkaninama, odjećom, pletivom, šeširima ili tepisima; ne vrijede trgovci tekstilom ni zanimanja u tvornicama.
Osnovni popis: krojač; tkalac; šivač; vezilja; pletilja; čipkarica; kožuhar; šeširdžija; tepihar; bojadžija; predilja; gajtandžija
Novi:
1. kapar
2. klobučar
3. fesar
4. abadžija
5. čohar
6. tapetar
7. šatorar
8. jedrar
9. rukavičar
10. kudeljar
11. pletar
12. čarapar
13. kalpakčija
14. ćurčija
15. vunar
16. klekljarica
17. pamučar

### K0705_01 – Navedi način plaćanja ili novčanu uslugu koja se koristi u više zemalja bivše Jugoslavije.
Granice: Samo načini plaćanja ili usluge za upravljanje novcem (npr. gotovina, kartica, virman, online usluge). Ne zanimanja, ne same banke ni valute.
Osnovni popis: Gotovina; Platna kartica; Virman; Uplatnica; PayPal; Visa; Mastercard; Western Union; Revolut; Maestro; Ček; Apple Pay
Novi:
1. Google Pay
2. Internet bankarstvo
3. Mobilno bankarstvo
4. Trajni nalog
5. Izravno terećenje
6. Obročna otplata
7. Beskontaktno plaćanje
8. Diners
9. American Express
10. Plaćanje pouzećem
11. Bankovni prijenos
12. SEPA prijenos
13. SWIFT prijenos
14. MoneyGram
15. Wise
16. Skrill
17. Paysafecard
18. Keks Pay
19. Flik
20. IPS
21. Bankomat
22. Gotovinski polog
23. Bitcoin
24. Poklon bon
25. Samsung Pay
26. Paysera
27. DinaCard

### K0705_02 – Navedi poslovni dokument ili obrazac koji se koristi u firmama ili kod ljudi u cijeloj regiji.
Granice: Samo pisani dokumenti ili obrasci za poslovanje i novčane poslove (npr. račun, ugovor, potvrda). Ne zakoni, ne tvrtke ni digitalne aplikacije.
Osnovni popis: Račun; Ugovor; Predračun; Ponuda; Potvrda; Izvod; Punomoć; Narudžbenica; Otpremnica; Platni nalog; Specifikacija; Dostavnica; Zapisnik; Opomena; Priznanica
Novi:
1. Uplatnica
2. Ček (ček)
3. Mjenica (menica)
4. Ugovor o djelu
5. Kupoprodajni ugovor (ugovor o kupoprodaji)
6. Ugovor o zakupu (ugovor o najmu)
7. Ugovor o kreditu
8. Putni nalog
9. Radni nalog
10. Blagajnički izvještaj
11. Zahtjev
12. Molba
13. Žalba
14. Rješenje
15. Uvjerenje
16. Ovlaštenje
17. Jamstvo (garancija)
18. Garantni list (jamstveni list)
19. Platna lista (isplatna lista; obračun plaće)
20. Polica osiguranja (polica)
21. Storno račun
22. Porezna prijava (poreska prijava)
23. Izjava
24. Zadužnica
25. Primka
26. Izdatnica
27. Inventurna lista
28. Otkaz
29. Prijavnica
30. Dopis
31. Bilanca
32. Nalog za isplatu
33. Ponudbeni list
34. Kamatni obračun
35. Dnevnik blagajne
36. Radna knjižica
37. Račun-otpremnica
38. Kasa račun
39. Zahtjev za kredit
40. Rješenje o godišnjem odmoru

### K0706_02 – Navedi vrstu ili nastavak datoteke na računalu ili telefonu.
Granice: Ubrajaju se nastavci datoteka (npr. .pdf, .jpg) i vrste datoteka; ne ubrajaju se nazivi programa, mape ni sustava datoteka.
Osnovni popis: .pdf; .docx; .jpg; .png; .mp3; .mp4; .txt; .zip; .xlsx; .exe; .gif; .doc; .mov; .avi; .rar; .pptx; .bat; .ai
Novi:
1. .xls
2. .ppt
3. .wav
4. .csv
5. .html (.htm)
6. .apk
7. .iso
8. .7z
9. .svg
10. .psd
11. .flac
12. .mkv
13. .wmv
14. .bmp
15. .tiff (.tif)
16. .odt
17. .rtf
18. .json
19. .xml
20. .dll
21. .py
22. .js
23. .css
24. .sql
25. .mpg
26. .3gp
27. .webp
28. .heic
29. .ogg
30. .aac
31. .m4a
32. .wma
33. .eps
34. .dmg
35. .msi
36. .log
37. .ini
38. .tmp
39. .torrent
40. .epub
41. .ttf
42. .php
43. .jar
44. .cpp
45. .dwg
46. .indd
47. .mid
48. .pps
49. .pages
50. .ods
51. .odp

### K0801_01 – Navedi jela koja se peku u pećnici i poznata su u cijeloj bivšoj Jugoslaviji.
Granice: Samo gotova jela (slana ili slatka), ne pojedinačni sastojci; jelo mora biti pripremljeno pečenjem u pećnici.
Osnovni popis: Burek; Pizza; Musaka; Gibanica; Štrudla; Zeljanica; Sirnica; Krompiruša; Pečena janjetina; Pečena svinjetina; Pečeni krumpir; Tavče gravče; Štrukli
Novi:
1. Lazanje (lasagne)
2. Pečena piletina (pečeni pileći batak)
3. Punjene paprike
4. Prebranac
5. Bundevara (pita od bundeve)
6. Jabučna pita (jabukovača)
7. Pečena riba
8. Pečena patka
9. Janjetina ispod peke (janjetina pod pekom)
10. Teletina ispod peke
11. Pogača
12. Savijača
13. Punjene tikvice
14. Pečeni patlidžan
15. Zapečeni makaroni
16. Zapečeni krumpir (gratinirani krumpir)
17. Kuglof
18. Gužvara
19. Povitica
20. Orahnjača
21. Makovnjača
22. Pečena rebra
23. Mlinci s puretinom (mlinci)
24. Čvarkuša
25. Cannelloni (kanelon)
26. Maslenica
27. Pita od mesa (mesnica)
28. Pita od sira
29. Pečene paprike
30. Zapečena tjestenina
31. Pečena bundeva
32. Pečena prasetina (prasetina)
33. Rolat
34. Pečeno povrće
35. Zapečeni rižoto
36. Punjeni patlidžani

### K0801_02 – Navedi hrane i pića koje se mogu zagrijati ili kuhati u mikrovalnoj pećnici u cijeloj bivšoj Jugoslaviji.
Granice: Samo hrana i pića, ne kuhinjski predmeti i ne posude; mora se moći zagrijati ili pripremiti u mikrovalnoj pećnici.
Osnovni popis: Mlijeko; Kava; Čaj; Juha; Kokice; Jaje; Kaša; Palenta; Pasulj; Sarma; Ćevapi; Pljeskavica; Gulaš; Pire krumpir; Kroasan; Rižoto; Kukuruz; Smrznuto povrće; Čokolada
Novi:
1. Pizza
2. Burek
3. Tjestenina
4. Riža
5. Lazanje
6. Kruh
7. Pecivo
8. Sendvič
9. Hrenovke (hrenovka)
10. Kobasice
11. Hamburger
12. Pita
13. Palačinke
14. Puding
15. Kakao
16. Instant juha
17. Instant tjestenina
18. Punjene paprike
19. Riblji štapići
20. Njoki
21. Brokula
22. Mahune
23. Cvjetača
24. Kestenje
25. Pečena jabuka
26. Ostaci ručka
27. Kuhani krumpir
28. Kefir
29. Voda
30. Maslac
31. Griz
32. Pirjano povrće
33. Kobasica
34. Hot dog
35. Sir

### K0802_01 – Navedi namirnicu koja se kuha ili krčka u vodi.
Granice: Samo jednostavne namirnice ili jela od jedne namirnice koja se kuhaju ili krčkaju u vodi; ne složeni recepti, juhe ni pečeno.
Osnovni popis: Jaje; Krumpir; Riža; Špageti; Makaroni; Grah; Leća; Njoki; Kukuruz; Mahune; Cvjetača; Kačamak; Ječam
Novi:
1. Tjestenina
2. Brokula
3. Mrkva
4. Kupus
5. Heljda
6. Proso
7. Griz
8. Hrenovke
9. Kobasice
10. Cikla
11. Slanutak
12. Grašak
13. Špinat
14. Tikvice
15. Rezanci
16. Knedle
17. Šparoge
18. Kelj
19. Blitva
20. Bob
21. Kus-kus
22. Bulgur
23. Kuhana piletina
24. Kuhana govedina
25. Kuhano meso
26. Poriluk
27. Celer
28. Dagnje
29. Kuhana šunka
30. Gljive
31. Batat
32. Zob
33. Mlinci
34. Prokulice
35. Artičoke

### K0802_02 – Navedi namirnicu koju pripremaš u tavi.
Granice: Samo namirnice (ne cijela jela ni recepti) koje se obično prže ili peku u tavi; ne roštilj ni pećnica.
Osnovni popis: Jaje; Šnicla; Piletina; Krumpir; Palačinka; Tikvice; Patlidžan; Lignje; Slanina; Pljeskavica; Kačkavalj
Novi:
1. Kobasica
2. Hrenovka
3. Jetra (jetrica)
4. Riba
5. Sir
6. Pohani sir
7. Kotlet
8. Gljive
9. Paprika
10. Luk
11. Mljeveno meso
12. Šunka
13. Tost
14. Srdele
15. Oslić
16. Pastrva
17. Meso
18. Ćufte
19. Cvjetača
20. Pileća krilca
21. Bubrezi
22. Mortadela
23. Brokula
24. Kukuruz
25. Pohane tikvice
26. Pohani patlidžan
27. Mesne okruglice
28. Pržena jaja

### K0803_01 – Navedi povrće koje se često uzgaja u vrtu na području bivše Jugoslavije.
Granice: Samo jestivo povrće iz vrta; ne začinsko bilje (peršin, bosiljak, kopar) i ne voće.
Osnovni popis: rajčica; paprika; krastavac; krumpir; mrkva; luk; češnjak; kupus; kelj; cvekla; grah; grašak; tikvica; bundeva; salata; špinat; blitva; rotkvica; celer; poriluk; karfiol; brokula; patlidžan; bamija
Novi:
1. kukuruz šećerac
2. korijen peršina (peršinov korijen)
3. pastrnjak
4. mahune
5. ljutika
6. mladi luk
7. radič
8. endivija
9. matovilac
10. rukola
11. koraba (kohlrabi)
12. ljuta paprika (feferoni)
13. patisoni
14. batat
15. artičoka
16. hren
17. bob
18. slanutak
19. leća
20. ledena salata
21. raštika (raštan)
22. kineski kupus
23. cikla
24. ogurak
25. lubenica
26. dinja
27. crveni luk

### K0803_02 – Navedi voćku ili grm s jestivim plodovima koji se uzgaja u vrtu na području bivše Jugoslavije.
Granice: Samo biljke s jestivim plodovima (drveće, grmlje, vinova loza, jagoda); ne povrće, ne začinsko bilje i ne jednogodišnje biljke.
Osnovni popis: jabuka; kruška; šljiva; trešnja; višnja; breskva; marelica; orah; lješnjak; kesten; dud; dunja; smokva; kupina; malina; ribiz; borovnica; aronija; grožđe; jagoda
Novi:
1. ogrozd
2. nektarina
3. mirabela
4. kivi
5. naranča
6. mandarina
7. limun
8. maslina
9. badem
10. nar
11. kaki (hurma)
12. brusnica
13. josta
14. dren (drenjak)
15. mušmula
16. oskoruša
17. grejp
18. ribizl
19. žutika

### K0804_01 – Navedi namještaj ili fiksni dio opreme kuhinje ili blagovaonice koji se nalazi u domovima na prostoru bivše Jugoslavije.
Granice: Samo namještaj i fiksni dijelovi kuhinje ili blagovaonice (stolovi, stolice, ormarići, sudoper, šarke); ne kuhinjski uređaji, posuđe, pribor ni tekstil.
Osnovni popis: Stol; Stolica; Kuhinjski ormarić; Kredenac; Vitrina; Sudoper; Polica; Radna ploča; Klupa; Ručka; Ugaona klupa; Šarka
Novi:
1. Gornji ormarići (visilice)
2. Donji ormarići
3. Kuhinjski stol
4. Barska stolica
5. Barski stol
6. Kuhinjski otok
7. Komoda
8. Ladica
9. Razvlačni stol
10. Taburet
11. Bife
12. Kuhinjska jedinica (kuhinjski element)
13. Slavina
14. Servirni stolić
15. Stalak za vino
16. Ormarić za začine
17. Špajza
18. Klupica
19. Stolica na ljuljanje
20. Ladičar

### K0804_02 – Navedi dekorativni predmet koji se u domovima na prostoru bivše Jugoslavije vješa na zid ili stavlja kao ukras u prostoriju.
Granice: Samo dekorativni predmeti za ukrašavanje doma (slike, kilimi, ukrasni tanjiri, figurice); ne namještaj, svjetiljke, satovi ni ogledala, ne uporabni predmeti.
Osnovni popis: Slika; Kilim; Ikona; Figurica; Ukrasna vaza; Fotografija; Svijećnjak; Plakat; Ukrasni tanjir; Grafika; Vez
Novi:
1. Goblen
2. Tapiserija
3. Umjetno cvijeće
4. Okvir za slike
5. Makrame
6. Hvatač snova
7. Lutka
8. Lončanica
9. Božićni ukrasi
10. Kristal
11. Porculanska figurica
12. Anđeo
13. Kip (skulptura)
14. Bista
15. Suvenir
16. Magnet za hladnjak
17. Globus
18. Milje (heklani milje)
19. Svijeća
20. Pletena košara
21. Rezbarija
22. Ukrasna boca
23. Amfora
24. Zidni tanjur
25. Pano
26. Maketa
27. Suhi aranžman
28. Koralj
29. Školjke

### K0805_01 – Navedi predmet koji se u kućanstvu baca u kantu za otpad ili reciklažu.
Granice: Samo konkretni predmeti koji se bacaju ili recikliraju; ne materijali (npr. plastika, papir), ne vrste otpada i ne mjesta odlaganja.
Osnovni popis: Staklena boca; Plastična boca; Limenka; Konzerva; Novine; Karton; Tetrapak; Baterija; Papirnata vrećica; Plastična vrećica; Staklenka; Pelene; Plastična čaša; Aluminijska folija; Plastični čep; Kutija za pizzu; Cigareta; Stari kišobran; Zubna četkica
Novi:
1. Papirnata čaša
2. Žarulja
3. Štedna žarulja
4. Vrećica od čipsa
5. Kutija od cigareta
6. Stara odjeća
7. Stara cipela
8. Spužva
9. Papirnati ubrus
10. Maramica
11. Vrećica čaja
12. Kosti
13. Razbijeno staklo
14. Stari mobitel
15. Jednokratni brijač
16. Plastična slamka
17. Plastični pribor
18. Plastična posuda
19. Aluminijska posuda
20. Boca deterdženta
21. Časopis
22. Letak
23. Plastična folija
24. Jogurt čašica
25. Kutija od tableta
26. Limenka od piva
27. Ostaci hrane
28. Ljuska jajeta
29. Kavin talog
30. Tuba
31. Krpa
32. Stara igračka
33. Pokvareni aparat
34. Stari časopisi

### K0806_01 – Navedi sastojak koji se koristi za pečenje kolača u zemljama bivše Jugoslavije.
Granice: Samo namirnice, koje ulaze u tijesto ili krem za kolač; ne posuđe ni alati, ne gotovi kolači ni njihovi nazivi, ne robne marke.
Osnovni popis: Brašno; Šećer; Jaja; Maslac; Mlijeko; Ulje; Kvasac; Prašak za pecivo; Sol; Kakao; Čokolada; Orah; Limun; Jogurt; Lješnjak; Badem; Med; Kiselo vrhnje; Vrhnje za šlag; Mak; Džem; Suhe šljive; Rum; Skuta; Griz
Novi:
1. Vanilin šećer
2. Vanilija
3. Smeđi šećer
4. Cimet
5. Jabuke
6. Grožđice
7. Kokos
8. Škrob (gustin)
9. Puding u prahu
10. Margarin
11. Pavlaka
12. Mascarpone
13. Krem sir
14. Žumanjak
15. Bjelanjak
16. Bundeva
17. Mrkva
18. Banane
19. Višnje
20. Marelice
21. Jagode
22. Pekmez
23. Kuvertura
24. Kikiriki
25. Sezam
26. Zobene pahuljice
27. Kukuruzno brašno
28. Integralno brašno
29. Soda bikarbona
30. Korica limuna
31. Korica naranče
32. Aroma
33. Želatina
34. Marcipan
35. Kandirano voće
36. Konjak
37. Liker
38. Vino
39. Kava
40. Kefir
41. Kokosovo brašno
42. Voda

### K0901_01 – Navedi hranu ili piće koje se tipično jede ili pije za doručak u zemljama bivše Jugoslavije.
Granice: Ne broje se sam kruh ni peciva kao vrste (njih pokriva drugo pitanje). Mora se tipično jesti ili piti za doručak, ne samo kao međuobrok.
Osnovni popis: Kajmak; Pekmez; Kačkavalj; Kajgana; Kuhano jaje; Turska kava; Čaj; Mlijeko; Jogurt; Med; Maslac; Ajvar; Čajna kobasica; Slanina; Sir; Pašteta; Žitne pahuljice; Rakija; Pršut
Novi:
1. Burek
2. Kefir
3. Nutella
4. Eurokrem
5. Argeta
6. Salama
7. Šunka
8. Jaja na oko
9. Omlet
10. Palačinke
11. Sirni namaz
12. Krem sir
13. Kiselo vrhnje
14. Skuta
15. Instant kava (nes kava)
16. Kava s mlijekom (bijela kava)
17. Cappuccino
18. Kakao
19. Voćni sok
20. Sok od naranče
21. Voće
22. Zobena kaša
23. Müsli
24. Cornflakes
25. Popara
26. Surutka
27. Kobasice
28. Hrenovke
29. Sir u vrhnju
30. Pita
31. Griz
32. Banana
33. Jabuka
34. Čokoladni namaz
35. Namaz od jetre
36. Cedevita

### K0902_01 – Navedi dio goveđeg, svinjskog ili pilećeg mesa (rez) koji ima svoj naziv.
Granice: Samo nazivi dijelova i rezova mesa goveda, svinje ili peradi; ne kobasice, ne suhomesnati proizvodi, ne gotova jela.
Osnovni popis: file; pileća prsa; pileći batak; pileće krilo; kotlet; rebra; plećka; koljenica; slabina; šnicla; biftek; ramstek; pečenica; karbonada; kare; lopatica; vrat; bedro; trbušina
Novi:
1. but
2. lungić
3. odrezak
4. leđa
5. podplećka
6. goveđi rep
7. goveđi obraz
8. entrekot
9. t-bone
10. pileća leđa
11. pileći vrat
12. zabatak
13. karabatak
14. stražnji but
15. prednji but
16. svinjski but
17. butić
18. svinjska rebarca
19. juneća koljenica
20. pileća bedra
21. pileća zadnjica
22. kuka
23. rump
24. sirloin
25. vratni dio

### K0903_01 – Navedi jelo ili grickalicu koje se kupuje na ulici, na štandu ili u brzoj prehrani.
Granice: Samo hrana koja se prodaje na štandovima, u pekarama za poneti ili u brzim restoranima; ne jela koja se kuhaju kod kuće.
Osnovni popis: ćevapi; burek; pljeskavica; kebab; pizza; pečeni kukuruz; sladoled; kokice; hot dog; zeljanica; kesten
Novi:
1. hamburger
2. sendvič
3. pomfrit
4. krafna
5. palačinka
6. vafl
7. lepinja
8. kifla
9. sirnica
10. krompiruša
11. pita
12. pecivo
13. gyros
14. falafel
15. shawarma
16. tortilja
17. wrap
18. čips
19. kikiriki
20. šećerna vata
21. jabuka u karamelu
22. pržene lignje
23. ražnjići
24. kobasica
25. cheeseburger
26. tost
27. langoš
28. krempita
29. mini pizza
30. sendvič s pršutom
31. pohani sir
32. slana peciva

### K0903_02 – Navedi jelo koje se jede za određeni blagdan ili proslavu.
Granice: Samo jela vezana uz blagdan ili slavlje (npr. Božić, Uskrs, Bajram, slava); ne obična svakodnevna jela, čak i ako se ponekad jedu na svečanostima.
Osnovni popis: sarma; česnica; fritule; povitica; baklava; pečenica; pinca; hurmašice; slavski kolač; tufahije; bakalar na bijelo
Novi:
1. makovnjača
2. štrudla
3. kuhano vino
4. paprenjaci
5. medenjaci
6. licitar
7. kroštule
8. krafne
9. uštipci
10. pogača
11. pisanice
12. uskršnja šunka
13. koljivo (žito)
14. pečeno prase (prasetina)
15. ruska salata
16. vanilice
17. somun
18. hurme
19. tulumbe
20. šampita
21. posni grah
22. torta
23. rođendanska torta
24. svadbena torta
25. kiflice
26. orasnice
27. kuhana šunka
28. mlinci s puretinom
29. hren
30. kolači
31. riba
32. pihtije
33. gužvara

### K0905_01 – Navedi marku flaširane mineralne ili izvorske vode koja se prodaje na prostoru bivše Jugoslavije.
Granice: Samo nazivi marki flaširane vode; ne računaju se pojmovi kao „mineralna voda“ bez marke, gazirani sokovi ni pivo.
Osnovni popis: Jamnica; Radenska; Knjaz Miloš; Rogaška; Donat; Kiseljak; Cetinska; Pelister
Novi:
1. Jana
2. Heba
3. Aqua Viva
4. Gorski izvor
5. Voda Voda
6. Prolom voda
7. Lipički studenac
8. Rugova
9. Bonaqua
10. Evian
11. Perrier
12. San Pellegrino
13. Aqua Panna
14. Römerquelle
15. Vöslauer
16. Gerolsteiner
17. Katlanovska

### K0906_01 – Navedi slani grickalicu, čips ili orašasti grickalicu koja se prodaje na prostoru bivše Jugoslavije.
Granice: Samo slani grickalice (čips, štapići, kokice, pereci, kikiriki, sjemenke); ne slatke grickalice, keksi i čokolada.
Osnovni popis: Čips; Smoki; Lay's; Pringles; Cheetos; Doritos; Kikiriki; Pereci; Slane kokice; Pržene suncokretove sjemenke; Pistacije; Bučine koštice
Novi:
1. Flips
2. Slani štapići
3. Bademi
4. Indijski oraščići
5. Orasi
6. Miks orašastih plodova
7. Tortilja čips
8. Ruffles
9. Chio
10. Estrella
11. Bake Rolls
12. Sirni štapići
13. Grisini
14. Krekeri
15. Tuc
16. Pržen slanutak
17. Čvarci
18. Kikiriki u ljusci
19. Mini pereci
20. Čips od povrća
21. Crunchips
22. Lješnjaci
23. Pom Bär
24. Kokice s maslacem

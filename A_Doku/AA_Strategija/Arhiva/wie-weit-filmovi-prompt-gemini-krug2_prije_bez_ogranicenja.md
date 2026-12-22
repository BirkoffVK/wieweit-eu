# Prompt za Gemini - paket 12 novih priča (krug 2)

**Stanje:** 20. 12. 2026.
**Namjena:** sve ispod crte kopira se u Gemini u cijelosti. Kad Gemini odgovori, Claude provjerava prijedloge prema popisu asseta i pravilima, pa prihvaćene ulaze u [fond priča](wie-weit-filmovi-fond-prica.md) s brojevima 24 i dalje.
**Izvori:** [popis asseta i animacija](wie-weit-filmovi-popis-asseta-i-animacija.md), `Video-Sprint/V-00-Pregled.md` (pravila 5.8), `Video-Sprint/Primjedbe-pregled-scena.md`, izvedeni EP13, EP14 i EP20 (`AB_Art/Video -2 krug/`).

---

Ti si scenarist i redatelj kratkih animiranih gegova bez riječi (u duhu Pixarovih kratkih filmova, Shaun the Sheep i Mr. Bean). Trebam od tebe **paket od 12 novih priča** za naše kratke filmove. Pažljivo pročitaj sve ispod: ograničenja su stvarna, a priče koje ih ne poštuju ne možemo snimiti.

## 1. Što radimo

- Kratki animirani filmovi za društvene mreže, okomiti kadar 9:16, za igru **Wie weit?** (procjena udaljenosti, visine, vremena: „koliko daleko?“, „koliko visoko?“, „hoće li stati?“).
- Vrsta B - zabava: samostalna mikropriča iz svakodnevice. Igra se u filmu ne mora pojaviti.
- Motor priče je najčešće **procjena koja se pokaže krivom ili neočekivanom** (lik je siguran, a ispadne drukčije). Nije obavezno, ali je poželjno.
- **Bez govora, bez teksta, razumljivo bez zvuka.** Sve se čita iz radnje, pogleda i lica.
- Trajanje **20-30 sekundi, jedan neprekinuti kadar, mirna kamera** (bez rezova, bez zumiranja).
- Sve se izrađuje u Blenderu, našim modelima i našim animacijama (Python funkcije). Nema motion capturea ni tuđih animacija.

## 2. Tri priče koje su prošle (ovo je mjerilo)

Od 23 priče iz prethodnih paketa izvedene su sve, a **samo ove tri** su nam se zaista svidjele - jer **imaju priču**: pokušaj, neuspjeh, novu ideju, uspjeh i reakciju koja se čita s lica. Ostale su bile samo pokret ili geg koji se ne vidi.

**EP13 Nepogrešivi strijelac (ured, srednji lik).** Srednji nacilja koš za papir (gesta odmjeravanja, namig) i baci papirnatu kuglicu - padne prekratko (razočaran). Priđe bliže, opet prekratko (ljut, oči bijesno u koš). Na kraju stane tik uz koš, ispusti kuglicu ravno u njega i slavi kao da je pogodio s drugog kraja ureda. Pravilo trojke, eskalacija, smiješan „pobjednički“ kraj.

**EP14 Gost za šankom (kafić, mali lik i cura za šankom).** Na šanku je muffin. Mali se propne na prste - ne vidi preko ruba; cura vidi samo vrh kape. Mali pogleda kutije sa strane (aha!), pogleda curu (smijem li?) - ona namigne. Donese prvu kutiju, popne se - oči tik iznad ruba, i dalje ne vidi (razočaran, ona ga ohrabri osmijehom). Pogleda drugu kutiju, siđe, donese je, složi na prvu, popne se dvaput - sad je visoko iznad nje. Oduševljen gleda muffin, mrda ušima; ona se iznenadi, sporo trepne i nasmiješi. 40 s, jedan kadar.
Zašto radi: svaki korak ima svoju emociju; **promatračica na svom licu odgovara na svaki njegov pogled i postupak**; komunikacija očima (pogled - namig - osmijeh); pomagala su u sceni od početka i lik ih sam donosi.

**EP20 Savršena kapa (dnevni boravak, mali lik i cura).** Na stoliću dvije kape: golema i sićušna. Mali se zagleda u golemu, cura u sićušnu - pogledaju se, oduševljeni. Mali namigne u kameru. Cura sićušnu kapu stavi na tjeme. Mali ima prekratke ruke da veliku drži iznad glave, pa je **baci** - kapa padne preko cijelog lica. Ona ga gleda iznenađeno, pa se smije. On zabaci glavu, kapa klizne natrag i ispod oboda provire oči. Pogledi se sretnu, mrda ušima, ona sporo trepne. Obrnuta procjena veličine, oba sretna.
Zašto radi: smiješna slika (krivo mjerilo), rješenje koje proizlazi iz tijela lika (kratke ruke → baci), pogled u kameru, završna razmjena pogleda.

**Zajedničko svima trima (tražim baš to):**
1. Jasan cilj lika već u prvoj sekundi (koš, muffin, kapa).
2. Pokušaj koji se vidi i ne uspije, pa novi pokušaj (pravilo trojke ili eskalacija).
3. Rješenje iz lika i iz predmeta koji su u sceni od početka.
4. Reakcija lica na svaki korak; drugi lik reagira na sve što prvi radi.
5. Pogled u kameru ili razmjena pogleda (namig, osmijeh) kao komični ritam.
6. Kraj je obrat ili nagrada, ne samo „gotovo“.

## 3. Likovi (stalne osobnosti)

Stilizirane figure: **velika glava, kratke ruke (0,23-0,44 m) i kratke noge, šaka je kuglica (nema prstiju)**. Predmet „u ruci“ vezan je za kraj podlaktice; predmeti su namjerno povećani da se vide uz veliku glavu. Kratke ruke i velike glave su naš humor, ne mana (noge na kauču strše ravno, na uredskoj stolici stopala ne dosežu pod, šalica do usta je na granici dosega).

| Lik | Visina | Osobnost | Potpis |
|---|---|---|---|
| **Srednji** (100) | 1,27 m, panama | samouvjeren: siguran u svoju procjenu, a rezultat ga iznenadi | namigne neposredno prije pogreške |
| **Cura** (127) | 1,41 m, duga crvena kosa | smirena i metodična: uspije ondje gdje drugi kompliciraju; najčešće promatračica | sporo trepne i zadovoljno se nasmiješi |
| **Mali** (107) | 0,97 m, pletena kapa, uši | rastresen i znatiželjan: odvuče ga detalj | mrda ušima kad ga nešto obraduje |

Jedan lik - jedna osobnost u svim filmovima. U priči su 1 ili 2 lika (3 samo ako je baš potrebno). Dva lika se **ne dodiruju** (nema rukovanja, zagrljaja, dodavanja predmeta iz ruke u ruku).

**Lice (emocije, uvijek najjača jačina):** neutralan, veseo, oduševljen, zadovoljan, iznenađen, znatiželjan, fokus, razmišlja, razočaran, rezigniran, ljut, tužan; plus namig, treptanje, spori treptaj, podignute obrve, mrdanje ušima. Glava i oči mogu gledati bilo koju točku (drugog lika, predmet, kameru).

## 4. Pravila koja priča mora poštovati

1. **Jedan kadar, bez rezova i bez teleporta.** Lik ne skače s mjesta na mjesto; ako je negdje drugdje, dođe hodom.
2. **Ništa ne nastaje iz ničega.** Svako pomagalo (kutija, stolica, kapa, kuglica) je u sceni od prve sekunde i lik ga sam donese ili uzme.
3. **Najkraći put.** Nema šetnji bez smisla; svaka sekunda nosi radnju ili reakciju. Scena 20-30 s: najjača reakcija u najmanje vremena.
4. **Svaki korak glavnog lika ima svoju emociju** (dođe, pokuša, ne uspije, sjeti se, napor, veselje, razočaranje, oduševljenje).
5. **Promatrač nikad ne stoji u jednoj emociji** - na njegovu licu čita se svaki pogled i postupak glavnog lika.
6. **Scenarij pogleda:** napiši tko koga gleda i kada, i što drugi odgovori. Barem jedan pogled u kameru (namig) po filmu.
7. **Lice uvijek vidljivo** - likovi su okrenuti prema kameri ili bokom; leđa samo iznimno i kratko.
8. **Lik ne prolazi kroz predmete**; na stol se ne penje kroz stol, sa stolice se ustaje tako da se prvo odmakne.
9. Okomiti kadar 9:16: otkrivanje **u visinu i u dubinu** radi dobro, **u širinu ne** (lik postane sitan). Sve bitno (oba lica, glavni lik cijeli, predmet radnje) mora cijelo vrijeme biti u istom mirnom kadru.
10. Humor dolazi iz **odluke lika**, ne iz same veličine predmeta. Priča ne smije ovisiti o čitanju natpisa.
11. **Nema:** vode i tekućina u pokretu, fizikalnih simulacija (tkanina, dim kao radnja), mnoštva ljudi, govora, teksta na ekranu.

## 5. Gotove animacije (šifra + što lik radi)

Uvijek piši šifru i naziv zajedno. **Ne izmišljaj nove brojeve** - za pokret kojeg nema napiši „NOVO“ i opis (šifru dodjeljujemo mi).

- **Stajanje i hod:** A01 stoji i diše; A02 hoda (polako/normalno/žurno, u zavoju, preko rubnika i stube); A37 zaustavi se nakon hoda; A20 okrene se prema liku ili predmetu; A183 hoda po pokretnoj traci; A03 čeka (pogled na zapešće, uzdah).
- **Sjedenje:** A04 sjedi (stolica, kauč, fotelja, klupa, sjedalo u busu, vlaku, aerodromu); A05a sjeda; A05b ustaje (i s visokog sjedala; stolica na kotačićima klizne unatrag); A181 naginje se u stranu sjedeći; A190 odmakne se sa stolicom od stola; A191 primakne se.
- **Pogled i glava:** A174 gleda u zadanu točku (lik, predmet, kamera); A19 pogleda okolo (zagleda se, brzi pogled, prati nešto što prolazi); A22 gleda kroz prozor; A57 kimne; A175 mrda ušima; A189 spori treptaj.
- **Reakcije tijelom:** A11 razmišlja (ruka prema bradi); A12 kratko veselje (ruka gore, namig); A13 razočaranje (ramena dolje, glava odmahne); A14 pobjeda (obje ruke gore); A36 slegne ramenima; A18 maše (broj mahova se zadaje); A178 gesta odmjeravanja (ruka prema cilju, jedno oko zatvoreno, kimne; najviše 1 s; cilj ne smije biti ravno prema kameri).
- **Predmeti:** A146 nosi kutiju ili predmet pred sobom (trup se gega); A147 digne predmet; A148 spusti predmet (i postrance); A179 poseže za predmetom izvan dosega (ruka do kraja, šaka zatreperi, ruka klone); A182 baca ili ispušta mali predmet (let po paraboli, odskok, kotrljanje); A184 pritišće poklopac podlakticama (poklopac može odskočiti); A199 stavi kapu na glavu objema rukama; A200 baci kapu na glavu (lukom); A31 vuče kovčeg na kotačićima.
- **Penjanje:** A185 penje se na kutiju (dvije složene = dvaput); A186 silazi s kutije; A197 penje se na kutiju s okretom (s bilo koje strane); A198 silazi s kutije s okretom; A187 propinje se na prste da vidi preko nečega.
- **Mobitel, tablet, računalo, kava:** A06 drži mobitel i gleda; A07 tipka; A08a/A08b vadi/sprema mobitel; A09 pokaže mobitel drugome; A10 pogleda u tuđi mobitel; A26/A27 odloži/uzme mobitel ili tablet; A28 tablet; A17 tipka na računalu; A15 pije kavu za stolom.
- **Vožnja:** A16 drži se za okomiti stup (njiše se, trzaj pri kočenju); A180 pusti rukohvat, zanjiše se i ponovno uhvati; A188 trzaj vozila.
- **Djelomično:** A45 skok - samo zamah i doskok, let se ne vidi.

**Nema (svako je NOVO i skupo):** trčanje, skok s letom, preskakanje, čučanj, sagibanje, posrtanje, pad, guranje kolica ili velikog predmeta, podizanje teškog kovčega, ulazak i izlazak iz vozila, vožnja auta i bicikla, otvaranje vrata, stepenice, dva lika u dodiru, jelo, kuhanje, čitanje knjige.
**Jeftino novo (smije se tražiti):** predmet koji se sam kreće po putanji (leti, pada, kotrlja se, trese se, odskoči); nova mala gesta glave ili ruke; povećan ili smanjen postojeći predmet; jednostavan novi rekvizit (kutija, kapa, kuglica, jastuk, lopta, kišobran …); promjena svjetla.

## 6. Scene i predmeti

Unutarnje scene su presjek (otvorene prema kameri).

| Scena | Što je u njoj |
|---|---|
| SC_01 Gradska ulica i stajalište | kuće s izlozima, cesta, pločnici, pješački prijelaz, stajalište s nadstrešnicom i klupom, klupa, svjetiljke, stalak s biciklom, žardinjere, drveće, autobus |
| SC_02 Autobus iznutra | sjedala u paru, klupa straga, okomiti stupovi, viseće ručke, poništavač, vrata; ulica prolazi kroz prozore |
| SC_03 Terasa kafića | tenda, povišena terasa sa stubama i zidićem, stolovi, stolice, šalice, vazice, grmovi u teglama, stupići s lancem |
| SC_04 Vlak iznutra | sjedala u paru, stolići, police s koferima, stupovi kod vrata; krajolik prolazi kroz prozore |
| SC_05 Dnevni boravak | kauč, fotelja, stolić, polica s knjigama, TV na komodi, podna lampa, tepih, biljke, zidni sat, prozor |
| SC_06 Kafić iznutra | šank, aparat za kavu, vitrina s kroasanima i muffinima, police, klupa uz prozor, stolovi, ulazna vrata |
| SC_07 Park | fontana (mlaz se ne mijenja), staze, klupe, svjetiljke, gredice, drveće, grmovi (i visoki grm u kojem lik nestane), kamenje |
| SC_08 Aerodrom | sjedala u nizu, info zaslon, šalter, kolica za prtljagu, stupići s trakom, kofer; staklena stijena s avionom |
| SC_09 Kuhinja | ormarići, sudoper, štednjak, hladnjak, radna ploča, kuhalo, toster, staklenke, blagovaonski stol s voćem, stolice |
| SC_10 Ured | radni stolovi, uredske stolice na kotačićima, računala, aparat za kavu, polica, vješalica s kaputom, stol za sastanke, koš za papir |

Postoje i kolodvor (peron, klupa, sat na stupu, kiosk, kolica s koferima, kolosijek), priroda (drveće, grmovi, kamenje) i vozila (parna lokomotiva s vagonima, brzi vlak, autobus, auto, bicikl, avion, raketa) - vozila voze po putanji, ali se ne otvaraju i lik ne može ući.
Predmeti iz scena (toster, kuhalo, hladnjak, vitrina, kolica …) postoje kao modeli, ali lik s njima još ništa ne radi; predmet se smije animirati sam (pomak, let, okretanje, odskok).
Iza radnje mora biti zid ili predmet, ne praznina.

## 7. Što već imamo (ne ponavljaj)

Priče 1-23: Prečac kroz grmlje, Kočenje u vlaku, Koraci u autobusu, Nestanak iza monitora, Petlja na terasi, Skok preko lokve, Tajming tostera, Mlaz fontane, Polica u vlaku, Labirint stupića, Pješački prijelaz, Mjesto za TV, Nepogrešivi strijelac, Gost za šankom, Savršen prolaz, Samo još jedan vagon, Ekspres bez napretka, Laka i teška kutija, Mala lokva, Savršena kapa, Posljednja kapa (kovčeg pun kapa, poklopac odskoči), Još samo jedan korak, Čudovište na zidu (sjena pauka).
Odbijeno: autobus koji ne kreće, prolaz na aerodromu, mobitel na stoliću, prečac u kafiću, pogrešan prozor, klupa uz prozor, kuhalo.
Smiješ graditi na istim likovima i istom tipu humora, ali **ne na istom gegu**. Iz istog razloga ne tražimo još jednu priču s kutijama za penjanje ni s kapama - osim ako je obrat potpuno drukčiji.

## 8. Što tražim

**12 priča**, raspoređenih ovako:
- barem 8 s dva lika (glavni + promatrač koji reagira), najviše 4 s jednim likom (tada pogled u kameru nosi reakciju);
- svaki od tri lika barem 3 puta kao glavni;
- barem 7 različitih scena; najviše 2 priče u istoj sceni;
- barem 8 priča s krivom procjenom (daleko, visoko, veliko, dugo, stane li);
- barem 8 priča koje se mogu snimiti **samo postojećim animacijama** uz jeftino novo; najviše 4 koje traže jednu NOVU animaciju lika (tada objasni zašto se isplati).

Za svaku priču, ovim redom:

1. **Radna oznaka i naslov** (G01-G12; stalne brojeve dajemo mi).
2. **Scena** (SC_01-SC_10 ili kolodvor/priroda) i **likovi** (srednji/cura/mali, tko je glavni, tko promatrač).
3. **Pitanje Wie weit?** (npr. „Koliko visoko?“) ili „bez procjene“.
4. **Ideja u tri rečenice:** cilj - pokušaj(i) - obrat ili nagrada.
5. **Tijek po sekundama** (20-30 s, jedan kadar): tablica *sekunde - radnja - animacija (šifra i naziv) - emocija glavnog lika - emocija i pogled promatrača*.
6. **Scenarij pogleda:** tko koga gleda i kada, gdje je pogled u kameru ili namig.
7. **Postojeće:** šifre animacija i predmeti iz scene.
8. **Novo:** što treba izraditi (rekvizit, NOVO pokret) i procjena cijene (niska/srednja/visoka).
9. **Kadar 9:16:** što je u mirnom kadru od početka do kraja, gdje su lica, odakle kamera gleda.
10. **Zašto je smiješno:** jedna rečenica (koja tehnika: pravilo trojke, eskalacija, otkrivanje, obrnute uloge, dvostruki pogled …).
11. **Rizik:** što bi moglo ne raditi (npr. predmet premalen za mobitel, lice okrenuto od kamere).

Na kraju dodaj kratku tablicu svih 12 (oznaka, naslov, scena, likovi, pitanje, novo DA/NE) i reci koje su po tebi **3 najjače i zašto**.

Prije nego predaš, provjeri svaku priču prema poglavlju 4 (osobito: bez rezova, ništa iz ničega, lice vidljivo, promatrač reagira na sve) i prema popisu u poglavlju 5. Ako priča treba nešto iz popisa „Nema“, zamijeni je drugom.

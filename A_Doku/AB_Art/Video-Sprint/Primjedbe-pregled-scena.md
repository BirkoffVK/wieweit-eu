# Primjedbe s pregleda scena (osnova za uputu v2)

Kresimirove primjedbe i komentari s pregleda generiranih scena (`Video-Out-clean`). Ovo nije dio postojećih uputa (V-00-Pregled, sprintovi). Kad se prođu sve dosad generirane scene, iz ovoga nastaje **uputa v2** za izradu sljedećih scena.

Uz svaku stavku: opće pravilo (vrijedi za sve scene) i primjer iz epizode gdje je uočeno.

> **20. 12.: primjedbe iz EP14 prenesene su u `V-00-Pregled.md`, odjeljak 5.8** (režija, kretanje, glava i kadar) - vrijede već sada.

## 1. Priča

- **Priča mora biti moguća u stvarnom svijetu.** Fizika i ponašanje predmeta kakvi stvarno jesu.
  - EP08 Mlaz fontane izbačen: fontana ne mijenja jačinu mlaza (20. 12.).
- **Izbačeno se ne briše.** Skripta, .blend, clean i dokumenti idu u `Arhiva/` u istoj mapi; broj priče se ne dodjeljuje ponovo.
- **Pokušaj se vidi, ne reže.** Kad lik nešto rješava (npr. ne vidi preko šanka), prikažemo pokušaje redom: prvi ne uspije, lik doda još nešto i pokuša opet. Nema reza na gotovo stanje. Primjer EP14: kutija, pa druga kutija.

## 2. Likovi

- **Pravi lik za ulogu.** Ako priča kaže baka, lik mora biti baka.
  - EP02: putnik nije bila baka (čeka broj lika).
- **Lice se u pravilu uvijek vidi.** Likove postaviti sa strane / prema kameri; leđa samo iznimno, nikad dok lik nešto izražava.
  - EP07: veliki lik (100) stavljen sa strane stola, ne leđima kameri.
- **Likovi reagiraju pogledom.** Lik prati očima i glavom ono što se događa (predmet u letu, drugog lika).
  - EP07: mali prati kriške pogledom od tostera do tanjura.
  - EP09: mali pogleda veliku kad ona spusti ruku.
  - EP10: likovi se gledaju dok prolaze kroz labirint.
- **Svaka emocija koju želimo pokazati mora imati dodan izraz lica.** Bez izraza emocija ne postoji. Kako: tablica `emocije.json` + `EM.emocija(...)`, upute u `V-00-Pregled.md` 5.3a.
  - EP13: nakon 1. promašaja razočaran, nakon 2. ljut, nakon ubačaja oduševljen (20. 12.).
- **Emocija ima tijek, ne samo jednu sličicu:** izraz + pokret tijela (odmahivanje glavom) i prijelaz u sljedeće stanje.
  - Izraz mora biti dovoljno jak da se vidi na udaljenosti kamere; tablični „ljut" (ravna usta, obrve malo dolje) je preslab - EP13: namrštena usta, obrve skroz dolje.
  - EP13 v2: razočaran (tužno lice, glava lijevo-desno dok hoda) → fokus; ljut → rezigniran kad ubaci (20. 12.).
- **Svaki lik mora imati obrve - bez njih nema emocije** (20. 12.). Lik3 ima kost i sidrište obrva, ali ne i obrvu; u čistim scenama se dodaje (clean_epizoda.py), za LKU/Unity ide u sprint s tablicom emocija.
- **Usta ljutnje su namrštena (tuzna), nikad otvorena/široka** - ta su osmijeh i čine izraz veselim (EP13, 192. sličica, 20. 12.).
- **Lik pokazuje namjeru tijelom.** Ako žuri, ubrza.
  - EP10: onaj koji se provlači pokušava ubrzati.

- **Uzor interakcije: EP10 aerodrom (20. 12., „to je interakcija koja nam treba").** Dva lika istovremeno u radnji, svjesni jedan drugoga: gledaju se dok prolaze, jedan pokušava ubrzati, okreti su postupni, a kamera drži oba lica. Tako slagati i ostale scene s dva lika.

## 3. Animacija

- **Bez skokova položaja i smjera.** Nijedan okret ni pomak u jednoj ili dvije sličice; okret ide kroz animaciju okretanja ili luk pri hodu.
  - EP10: okret za 90° u dvije sličice zamijenjen postupnim zavojem.
- **Bez petlji i sukoba animacija.** Dvije animacije ne smiju istovremeno upravljati istim kostima (npr. disanje cijelog filma preko ustajanja ili praćenja pogledom).
  - EP04: animacija je upala u petlju kad se lik ustaje.
- **Pokret koji je poanta mora se vidjeti cijeli.** Npr. let u skoku, ne samo odraz i doskok.
  - EP06: prikazati let; dva skoka - prvi uspješno preko lokve, drugi u lokvu.
- **Rekviziti u mjerilu.** Predmet koji je poanta ne smije biti prevelik.
  - EP06: lokva na 20 % prethodne veličine.

- **Lik nikad ne stoji u stolu.** Prije ustajanja se sa stolicom odmakne od stola i ustaje u slobodnom prostoru.
  - EP04: lik je nakon ustajanja stajao u stolu (20. 12.).
- **Likovi koji komuniciraju okrenuti su jedan prema drugome**, ne leđima; tako postaviti i kameru da se vide oba izraza u portretu.
  - EP11: klupa na desnu stranu kadra (kraći hod, kraća scena), lica s izrazima moraju stati u portret (20. 12.).
  - EP14: kamera s ruba šanka, mali dolazi s desne strane, barista na rubu šanka - oba lica; kutije uz šank; druga kutija leži vodoravno (20. 12.).
- **Lik koji promatra prati drugoga očima i glavom cijelo vrijeme** (ne samo na ključnim mjestima), i ima emocije dok gleda. EP14 barista (20. 12.).
- **Emocije traju kroz cijelu radnju**, ne samo na vrhuncima: dok lik hoda, nosi ili se penje - samo lice (`glava=False`), da ne smeta pokretu. EP14 (20. 12.).
  - EP11: klupa prebačena na stranu stajališta - likovi koji na kraju komuniciraju završe blizu jedan drugome (20. 12.).

## 4. Predmeti u sceni

- **Predmet iz priče mora biti u sceni.** Ako likovi piju kavu, šalica je tu.
  - EP05: nedostajala šalica kave.
- **Predmet je tamo gdje je radnja.** Ne daleko na drugom kraju prostorije.
  - EP07: toster na velikom stolu gdje sjedi mali, ne na radnoj ploči.

- **Što treba za priču, mora biti blizu.** Dovoljno blizu likova da se vidi pri najvećem mogućem zumu kamere; predmet ne smije svojom udaljenošću tjerati kameru u široki kadar.
  - EP04: zidna polica s lokomotivom bila je 2 m iza stola, kadar se raširio i lik je postao sitan; polica premještena tik iza stola (20. 12.).

- **Lik nikad ne prolazi kroz predmete.** Put lika slagati oko predmeta u sceni, posebno oko onih koji kasnije igraju ulogu u priči.
  - EP12: 100 je hodao kroz lampu koja mu kasnije zaklanja ekran; sada dolazi sa strane (20. 12.).

- **Bez rezova nema ni teleporta:** lik do novog mjesta dohoda (rezovi su bili maskirali skok položaja).
  - EP13: lik je između bacanja skakao bliže košu; sada dohoda, koš stoji gdje on na kraju ubaci kuglicu (20. 12.).
- **Pomagala su u sceni od početka.** Kutije, stolice i slično stoje negdje sa strane i lik ih donese (A146-A148). Ne pojavljuju se skrivanjem ili otkrivanjem. Primjer EP14.
- **Predmet koji lik nosi je ispred njega i ne ulazi u lika** (stražnja ploha 3 cm ispred trbuha), okreće se s likom; šake na bočnim plohama. EP14 (20. 12.).
- **Lik obilazi predmete i pult, ne prolazi kroz njih**: put hoda ide preko točaka uz rub (staza uz pult), i dok nosi. EP14 (20. 12.).
- **Okret je uvijek postepen**: nikad okret u jednoj ili dvije sličice; okret na mjestu najviše oko 8°/sličici (180° oko 1,75 s). ~~Na svakom uglu puta lik stane i okrene se.~~ EP14 (20. 12., dopunjeno isti dan).
- ~~**Ljudi idu najkraćim putem po glatkoj krivulji** (B-spline/Bézier), ne ravno-okret-ravno i ne zaobljeni uglovi: krivulja počinje u smjeru u kojem lik gleda i završava u smjeru u kojem treba stati; od više inačica bira se ona koja ne dira prepreke i ima najblaži zavoj. Okret na mjestu samo kad je cilj iza leđa.~~ **Zamijenjeno 20. 12.** pravilom „uvijek najkraći put, pokret se prilagodi mjestu“ (dolje, EP14 put i trajanje).
- **S predmetom u rukama lik se okreće od prepreke**, ne kroz nju (kutija ne prolazi kroz pult). EP14 (20. 12.).
- **Predmet ne treba „namještati“**: lik ga nosi kratkim putem (okret od pulta), spusti ga postrance kako ga nosi (bez zakretanja predmeta) i odmah se penje sa strane (A197), ~~obiđe je u luku~~. EP14 (20. 12.).
- ~~**S težim teretom luk je dulji i puno blaži** na mjestu gdje lik skreće (druga kutija oko hrpe).~~ **Odbačeno 20. 12.**: luk produljuje film; drugu kutiju zakrenuti tako da je put s njom najkraći. EP14.
- **Kad lik shvati rješenje, prvo pogleda prema njemu** (glava i oči na predmet), pa krene; dok ide, gleda u njega. EP14 kutije (20. 12.).
- **Dok nosi, trup se lagano gega** (malo, ali se vidi) - potpuno miran trup se primijeti. A146 (20. 12.).
- **Glava lika koji prati pogledom ne trza**: glavu vodi samo jedan izvor (pogled), ne i disanje ni emocija; na kraju skripte `zagladi_kost(lik, "glava", ...)` za svakog lika. EP14 (20. 12.).
- **Kadar obuhvaća cijelo područje radnje** (likovi, pult, sve kutije od početka do kraja). EP14 (20. 12.).
- **Pri penjanju i silaženju stopalo se prvo digne iznad ruba, pa ide preko**; stopalo na plohi se drži na svakoj sličici (ne klizi, ne tone); na prstima vrh prstiju ostaje na plohi. A185, A186, A187 (20. 12.).
- **Svaki korak lika ima svoju emociju, uvijek `jak`** (dođe, ne vidi, sjeti se, napor pri dizanju, nosi, zadovoljan, penje se, razočaran, ne odustaje, oduševljen). EP14 (20. 12.).

## 5. Kamera

- **Kamera pokazuje sve što lik vidi i na što reagira**, zajedno s likom.
  - EP07: sa strane - vide se mali, toster i let kruha.
- **Kut prema radnji.** Sa strane kad je radnja ustajanje / sjedanje / rad za stolom; ukoso sprijeda i odozgo kad lik ide prema kameri.
  - EP04: kamera sa strane da se vidi što lik radi.
  - EP06: ukoso sprijeda i odozgo (slika 20. 12.).
  - EP09: preko hodnika prema prozoru, oba lika i polica u kadru (slika 20. 12.).
- **Kadar počinje dovoljno rano i traje dovoljno dugo.** Vidi se dolazak lika; scena se drži dok lik ne ode.
  - EP05: kamera malo nazad da se vidi dolazak; scena traje dok veliki lik ne ode.
- **Iz kadra se mora razumjeti cijela priča.** Gledatelj ne smije morati izaći iz okvira kamere da shvati što se događa: sve što pokreće radnju (npr. autobus koji dolazi) mora biti u kadru od početka.
  - EP11: autobus je prve 4 s izvan kadra, lica oba lika većinu vremena okrenuta od kamere (20. 12.).
- **Kamera se ne miče kad sve stane u jedan kadar.** Ako cijela radnja stane u portret, kamera stoji mirno.
  - EP04: pogled ukoso straga sa strane, stol, monitor i lik u jednom kadru (slika 20. 12.).
- **Lik sam u sceni: kamera prati lika zajedno s rekvizitima koje koristi**; lik i rekvizit uvijek u kadru, u sredini.
  - EP13: kamera prati lika i koš (20. 12.).
- **Točka fokusa na pola puta između lika i rekvizita; kamera se samo pomiče, ne skače i ne zumira previše.** Visina i kut takvi da oboje stanu od prve sličice.
  - EP13: kamera je skakala i zumirala, koš nakon 1. promašaja izašao iz kadra (20. 12.).
- **Bez rezova u prvoj verziji.** Jedna neprekinuta kamera; rezove i trajanje odlučuje Kresimir nakon pregleda.

## 6. Čista scena (_clean)

- Ostaju samo likovi i predmeti s kojima je interakcija; aktivni predmeti sa svojim materijalima, ostalo bijelo, pod jedna ravna bijela ploha.
- Pomoćni rekviziti ne nastaju iz ničega: postoje od početka, imaju materijal i lik s njima nešto radi (EP14 kutija).
- Bez teleporta likova.
- Kad lik hoda po dvije različite trake, trake imaju materijal, ostatak scene ne.

## 7. Način rada

- Samo .blend, bez mp4; Kresimir pregledava u svom Blenderu.
- Bez testiranja i mjerenja; složi, spremi na disk, javi.
- Ništa nenaručeno; riješiti točno ono što je traženo.
- Svaki rezultat odmah predati na pregled (put do datoteke), i kad nije savršen; ne pitati o varijantama koje Kresimir ne može vidjeti.
- **EP14, 20. 12. (put i trajanje):** granica okreta 2°/sličici daje petlje (put 26 m umjesto 8 m, film 79 s) - odbačeno; trajanje je bitno, bez šetnji bez smisla. **Uvijek najkraći put; pokret (dizanje, spuštanje, penjanje, silazak) prilagodi se mjestu i smjeru u kojem se lik zatekne** - za to nove šifre (A197 penjanje s okretom, A198 silazak s okretom). Kutija se diže i spušta i postrance; okret za kutiju postavi se tako da je put s njom najkraći (EP14: druga kutija zakrenuta 90°).
- **EP14, 20. 12. (glava, kadar):** glava malog povremeno trza - više izvora piše istu kost (pogled, emocije, dizanje kutije), skokovi do 60° u sličici. Na kraju skripte `zagladi_kost(lik, "glava", 1, KRAJ)` (alati.py: izgladi i najviše 3°/sl. lokalno); okret na mjestu najviše ~8°/sl. Kadar bliže: kamera izračunata iz cijelog filma (sve bitno u kadru, rub 5 %), ne napamet.
- **EP14, 20. 12. (emocije, pogledi):** u filmovima uvijek **najjače emocije (`jak`)** - slab i srednji se na udaljenosti kamere ne vide. Mala scena treba scenarij pogleda: koga lik gleda i kad (kutija, šankerica, muffin), što drugi lik odgovori (namig, osmijeh); pogled u lik sa strane = glava do 70°, ostatak oči; glava se na kraju zagladi.
- **EP14, 20. 12. (lice drugog lika):** u 20-30 s scene najjače oružje i najjača reakcija u najmanje vremena. Drugi lik ne smije stajati u jednoj emociji: na njegovu licu čita se svaki pogled i postupak glavnog lika (luk: ne uspije - razočaran, smisli - zamišljen, uspije korak - veseo, opet ne uspije - razočaran, novi pokušaj - znatiželjan, uspjeh - oduševljen). Nova emocija `znatizeljan`.

- **EP17, 20. 12. (pozadina):** gdje iza radnje u kadru nema ničega (tamna praznina), na kraj se stavlja bijeli zid; provjera: zrake kroz cijeli kadar moraju nešto pogoditi.
- **EP17, 20. 12. (kamera):** kamera se ne zumira na stopala ni lice ako se tada ne vide oba lika i stup - mirni kadar koji pokazuje cijelu šalu (lik hoda, a stoji uz isti stup; druga klizi pokraj) vrijedi više od krupnih planova.
- **EP20, 20. 12. (doseg):** prije pokreta izmjeri doseg lika (107: ruka 0,23 m, velika glava). Što lik ne može dohvatiti, ne radi rezom ni teleportom nego drugim pokretom s novom šifrom (A200: kapu baci umjesto da je navuče).
- **20. 12. (izbor):** EP13, EP14 i EP20 Kresimiru se sviđaju - imaju priču - i idu u sljedeći krug. Mjerilo za ostale: jasna priča (pokušaj, preokret, reakcija), ne samo pokret.

## 8. Geminijev pregled MP4 probe (21. 12.)

Kresimir je poslao 8 brzih MP4 (540x960, `AB_Art/Video-MPEG-proba/`) Geminiju na pregled. Ispod: što Gemini traži i Claudeova provjera prema fondu priča i skriptama. Oznake: **[P]** popraviti (jasna greška ili dobitak), **[K]** Kresimirova odluka (Gemini traži ono što je Kresimir izbacio ili nije odlučeno), **[N]** ne raditi.

### Opća pravila za uputu v2 (iz ovog pregleda)

- **Mobitel:** mali rekvizit koji nosi priču mora biti krupan (EP14 muffin +40-50 %); ništa bijelo na bijelom podu (EP13 kuglice u boji); kamera bliže, bez praznog zida i poda (EP28 20-25 % bliže).
- **Lice prema kameri:** put lika i položaj rekvizita tako da je lik u 3/4 profilu, ne leđima (EP14, EP29) i ne u čistom boku (EP27); likovi se ne zaklanjaju.
- **Tempo:** prazni hod (nošenje, hodanje) 25-30 % brže; cilj 10-20 s (EP20 s 10 s je najbolji).
- **Završni obrat mora se vidjeti:** Gemini nije prepoznao krajeve koji u skripti postoje (EP26 zalet i trk, EP27 spori treptaj i uši) - na mobitelu se slabi završni pokreti ne čitaju; kraj jače i dulje.

### Po epizodi

- **EP14 Gost za šankom (40 s):** [P] hod po kutije brže (cilj 26-28 s); [P] muffin veći 40-50 %; [P] put s kutijom zakrenuti da lice ne bude leđima (0:14, 0:26).
- **EP20 Savršena kapa (10 s):** [P] velika kapa malo udesno, cijela na stoliću; [P] obrve malog na 0:02 uzbuđene, ne ljute; [K] plava kapa cure tamnija/jača boja.
- **EP13 Nepogrešivi strijelac (13 s):** [K] kraj: Gemini traži slavlje (kuglica uđe, obje ruke gore - to je izvorna priča), a u v2 (20. 12.) Kresimir je odlučio *ljut → rezigniran kad ubaci*; [P] kuglice u boji (žuti zgužvani papir) da se vidi let.
- **EP26 Vuci, ne guraj! (14,75 s):** skripta ima namig, zalet (A45), trk (A173) i otvaranje u zadnji tren - Gemini je to vidio kao „mirno ušeta“: [P] zalet i trk jači i brži, proklizavanje kroz vrata; [P] cura ne smije zapeti u okvir (0:04-0:05) ni prilaziti leđima; [P] prejako bijelo svjetlo na podu ispred stola; [K] zid kafića oko vrata (inače se vrata mogu obići). Skripta je `ep26_vuci_ne_guraj.py` (druga sesija) - za izmjene nova skripta krug 2.
- **EP27 Autobus pomaže (16,5 s):** [P] razmaknuti likove (mali zaklanja curu 0:02-0:08), kamera 20-30° prema njima (3/4 lica); [P] cura se pri saginjanju glavom ne smije zabiti u deblo; [P] bacanje kamena 1 s jasnog zamaha i vidljiv let; [P] jači kraj: mali skoči/ruke gore + uši (ima samo uši), cura pogleda za busom pa spori treptaj (postoji, ne čita se).
- **EP28 Cijeli kauč je moj (17,5 s):** [K] kraj: Gemini vidi „osmijeh u kameru“ - Kresimir je tražio *tužan pogled u kameru* (razočaran); ako se razočaran na mobitelu čita kao osmijeh, izraz pojačati (rezigniran/ljut); [K] mali ponovno upali TV pred nosom srednjeg (izvorna priča: „903 upali TV“; sada TV ostaje ugašen); [P] noge malog prolaze kroz noge srednjeg na 0:04 (točka guranja na rub jastuka); [P] kamera 20-25 % bliže.
- **EP29 Borba s hladnjakom (16 s):** [K] nema obrata - priča je pojednostavljena po Kresimiru (20. 12.: bez vrata koja se zatvaraju, bez klizanja stolice; 21. 12. cura izbačena), pa je to obična radnja; treba li EP29 obrat ili ostaje; [P] 0:01-0:11 mali leđima - hladnjak zakrenuti/kamera tako da je mali u 3/4 profilu; [P] desna noga siječe naslon stolice pri penjanju (0:09); [P] stolica zaklanja tijelo kad spušta tortu (0:13).
- **EP25 Zadnji dodir (7,2 s):** [K] Gemini traži izvorni kraj (namig, ponosno potapša četvrti kofer, kofer padne, srednji u šoku, mali slavi) - Kresimir ga je 20. 12. izbacio (*kraj: srednji samo pogleda u kameru, 6,3 s*). Gemini ga smatra najjačim dijelom.

### Geminijev redoslijed

EP20 → EP25 → EP28 → EP27 → EP13 (EP14, EP26, EP29 nakon toga).

### Izvedeno 21. 12. (Kresimir: „idemo kako je Gemini predložio, redom“ - i [K] točke po Geminiju)

- EP20 `ep20_savrsena_kapa.py` v3 (kapa 10 cm udesno, mali oduševljen prije bacanja, FP007 mala kapa jače plava); puna soba nije dodana (krug 2: bijeli pod i zid).
- EP25 nova `ep25_kofer_krug2.py`: izvorni kraj (A14, namig u kameru, A207 tapšanje, pad četvrtog, A203 šok + ljut, mali A209 + uši), 11 s.
- EP28 `ep28_kauc_krug2.py`: mali iz ležanja upali TV (A211) dok srednji stiže do TV-a; srednji ostaje ljut; mali 10 cm dalje od kauča pri guranju; objektiv 35 mm; 18,5 s.
- EP27 nova `ep27_lopta_krug2.py`: likovi razmaknuti, kamera smjer 85 (bilo 115), češer dalje od drveta, bacanje 1,2 s + let tik pokraj lopte, autobus 2 s kasnije, mali A14 + 2 poskoka; 18,5 s.
- EP13 nova `ep13_strijelac_krug2.py`: žute kuglice, slavlje (A14, oduševljen) nakon ubačaja; 13,5 s.
- Ostaje: EP14, EP26, EP29.

### Izvedeno 22. 12. (ostatak pregleda: EP14, EP26, EP29)

- EP14 nova `ep14_gost_krug2.py`: 27,5 s (hodanje i nošenje x0,6, ostalo x0,69), muffin 45 % veći, kutije spušta ukoso prema pultu umjesto leđima.
- EP26 nova `ep26_vrata_krug2.py`: bijesan zalet i trk, cura otvori u zadnji tren, proklizavanje u kafić (nova A220), cura sjeverno od otvora u profilu, stropno svjetlo iznad stola na 35 %. Zid kafića nije dodan (pravilo čiste scene: samo pod i daleki zid).
- EP29 `ep29_hladnjak_krug2.py`: isti Kresimirov pogled obiđe 20,5° ulijevo (profil umjesto leđa), penje se 5 cm dalje od naslona, razočarano lice u kameru. Obrat (Kresimir 22. 12.): srednji malom iza leđa ukrade tortu, oko 20 s.
- EP28: smjer guranja jastuka ispravljen (računao se s početnog mjesta malog, ne s mjesta uz kauč).

### Izvedeno 22. 12., v3 (Geminijev skupni popis; provjereno na sličicama)

- EP13: kuglice su žute (od 21. 12.), samo nova oznaka videa.
- EP14: dok nosi kutije gleda muffin, pa mu se vidi profil umjesto potiljka.
- EP26: cura se pred vratima okrene kameri; panama se stvarno nakrivi (ključ je bio u komentaru); stropna svjetla 14 W, visilica 10 W.
- EP27: vrh luka lopte tek iza cure, prolazi iznad njezine glave.
- EP28: srednji ljut od okreta do kraja (izraz je kretao od osmijeha); objektiv 40 i 2,5° ulijevo (44 mu je rezalo glavu).
- EP29: cijeli hladnjak u kadru, mali se razočaran okrene kameri.
- Izlaz: `mp4_proba.py -- spremi v3` piše `EPNN-<Mjesto>_v3_…mp4`.
- Popis asseta usklađen (A176, A177, A146, A147 van iz poglavlja 4; uši; savijanje trupa).
- Ne izvodi se: samozatvarajuća vrata i klizanje stolice u EP29 (Kresimir izbacio 20. 12., umjesto toga krađa torte). Zid oko vrata u EP26: ne dodaje se (Kresimir 22. 12.). Otvoreno: MP4 za EP30-EP32.

### EP30 krug 2 (22. 12.)

- Priča ista (Kresimir). Nova `ep30_senzor_krug2.py`, finalni modeli FP040-FP046.
- Prije: oba lika cijeli film leđima kameri, prekidač se nije vidio, mrak je bio siv, zasloni nisu svijetlili na lica. Sada kamera sprijeda, stolovi jedan uz drugi, 100 ispod lampe u sredini, 104 desno uz zid s prekidačem.

### EP46 v1 (Kresimir 22. 12.)

- Šalica više na stol, laktovi ulaze u tijelo, mobitel se na stolu ne smije okretati. Ispravljeno u v2; laktovi i mobitel u zajedničkim alatima (`popravi_laktove`, `_kljuc_mobitel`, `A06`), pa vrijedi za svaku sljedeću gradnju.

### Skečevi EP13-EP29 (Kresimir 23. 12.)

- Šešir pri ulasku kroz vrata (EP26): okret oko središta kugle glave, i u A208. Nagib smanjen na 10° i 5°.
- Svjetlo neujednačeno ili prejako: ista rasvjeta u EP13, 14, 20, 25-29 (`skec_svjetlo.py`); EP30 je uzor i nije diran.
- „Z-fighting“ na aerodromu (EP25): treperile su sjene zbog previše svjetala, riješeno istom rasvjetom.
- Stare scene su u `Video -2 krug/Arhiva/*_prije_svjetla_2026-12-23.blend`, stari videi u `Video-MPEG-proba/Arhiva/Skecevi_prije_svjetla_2026-12-23`. Čeka: ponovno snimanje i pregled.
- EP28 (Kresimir 23. 12.): televizor se nije vidio. Kamera dalje i 15° ulijevo, cijeli TV i zaslon s logom u kadru od početka do kraja; scena složena iznova (v4), čeka snimanje.
- EP27 (Kresimir 29. 12.): cura prepolako hoda po kamen. Hod dvaput brži (`brzina=2.0`), sve iza njega i autobus 30 sličica ranije; 414 sličica (17,25 s), scena složena iznova (v4), čeka snimanje. Zvuk (`zvuk_ep27_v2.py`) nakon hoda treba pomaknuti.
- EP27 (29. 12.): likovi, drvo i kamen lebdjeli su 12 cm iznad poda. Pod je sada na visini pločnika, autobus i pad kamena također, lopta na početku 5 cm više, cura hoda po tlu. Snimljeno i zvuk složen 29. 12. (`zvuk_ep27_v3.py`).

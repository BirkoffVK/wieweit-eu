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


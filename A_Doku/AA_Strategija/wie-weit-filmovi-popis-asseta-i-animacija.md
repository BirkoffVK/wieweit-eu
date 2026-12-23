# Wie weit? – Što imamo za kratke filmove (likovi, animacije, scene, vozila, rekviziti)

**Stanje:** 19. 12. 2026.
**Namjena:** podloga za smišljanje priča. Tekst se cijeli zalijepi AI-ju koji predlaže ideje (ChatGPT, Gemini).
**Izvori:** `A_Doku/AB_Art/blender/oglas/KATALOG_ANIMACIJA.md` (mjerodavan za šifre), `POPIS_REKVIZITA.md` i skripte u `oglas/kompleti/` i `oglas/vozila/`.
**Pravilo ažuriranja** (Kresimir, 19. 12. 2026.): čim se animacija, rekvizit, scena ili vozilo izradi ili doda, isti dan se upisuje i u katalog i ovdje. Oba popisa moraju imati iste šifre i ista stanja.

---

## 0. Kako koristiti ovaj popis

- Sve što je ovdje navedeno kao **gotovo** možeš slobodno koristiti i kombinirati.
- **Novo je dopušteno.** Smiješ tražiti novu animaciju, rekvizit ili kulisu ako priča to zaslužuje. Ali to moraš jasno napisati pod "Novo", ne pod "Postojeće".
- Najbolje ideje koriste ono po čemu su naši likovi posebni (poglavlje 1.2), a ne ono što bi mogao snimiti bilo tko.

**Šifre animacija (vrijedi za sve nas):**

- Svaki pokret koji koristimo ima **jednu šifru**, od A01 nadalje (zadnja A224, popravi kapu jednom rukom; A223 zanjiše se i uhvati stup), i ona se nikad ne mijenja.
- Uvijek piši šifru i naziv zajedno, npr. "A36 slegne ramenima".
- Tri su stanja: **gotovo** (poglavlje 2), **planirano** (poglavlje 3), **prijedlog** (prilog na kraju).
- **Ne izmišljaj nove brojeve.** Za animaciju koje nema na popisu napiši "NOVO" i opis. Šifru dodjeljujemo mi; sljedeća slobodna je A225.
- Ako imaš stariji popis u kojem je A19 "zaustavljanje", a A37 "trčanje", on više ne vrijedi: A19 je pogled okolo, A37 zaustavljanje nakon hodanja, trčanje je A173.

Uz svaku ideju napiši:

1. **Scena:** koja od SC_01–SC_10 (ili "nova kulisa").
2. **Postojeće:** koje gotove animacije (šifra i naziv) i rekvizite koristi.
3. **Novo:** što bi trebalo izraditi i zašto se isplati.
4. **Kadar 9:16:** što se vidi u okomitom kadru i gdje je lice lika.

---

## 1. Likovi (Pawn3)

### 1.1. Osnovno

- Tridesetak likova, profili 100–130. Izgled, odjeća, kape i lice uređuju se u Unityju, pa se lik izvozi u Blender.
- Tri građe: **mala** (visina oko 0,86 m), **srednja** (oko 1,17 m), **velika** (oko 1,32 m). Probni likovi: 107 (mali), 100 (srednji), 104 (veliki).
- Stilizirane figure: velika glava, kratke ruke (0,23–0,44 m) i kratke noge (0,19–0,36 m).
- **Šaka je kuglica.** Nema prstiju ni zgloba šake. Predmet je "u ruci" tako da je vezan za kraj podlaktice.
- Kostur: korijen, tijelo, glava, nadlaktica i podlaktica, natkoljenica i potkoljenica, stopalo. Ruke i noge vodi IK. Bez posebnih kukova.
- **Savijanje trupa (od 21. 12. 2026.):** trup ima tri dijela (tijelo, trbuh, prsa) i 8 vodoravnih rezova, pa se leđa mogu zaobliti: pogrbljen, zavaljen, ležeći na jastuku, nagnut u stranu. Za sada ga imaju likovi u EP24 i EP28 (`trup3.py`); ostali scenariji ga mogu tražiti, a dodaje se liku u skripti epizode.
- Sve animacije su naše Python funkcije. Ista funkcija radi na svakom liku jer sama mjeri lika i namještaj. Ne koristimo tuđe animacije.

### 1.2. Po čemu su posebni (ovo je naš stil, ne mana)

- Na kauču koljena ne dosežu rub, pa noge stoje **ravno naprijed**, kao kod djeteta.
- Na uredskoj stolici **stopala ne dosežu pod** (velikom liku vise, malom su ispružena).
- Za stolom mali lik sjedi nisko, tipkovnica mu je gotovo u visini ramena.
- Kratke ruke: šalica do usta i mobitel na stolu često su na granici dosega.
- Predmeti u ruci su namjerno povećani da se vide uz veliku glavu: mobitel oko 2 puta, šalica 1,8 puta.
- Kovčeg se prilagodi vlasniku: veliki lik vuče gotovo pravu veličinu, mali upola manji.
- Likovi su široki: na klupi u parku ima mjesta za dvoje.
- Glave dvaju likova ne smiju se dotaknuti (velike glave, šeširi).
- Krupni kadar ekrana mobitela "preko ramena" moguć je samo sa strane; odozgo i straga glava pokrije mobitel.

### 1.3. Lice

| Šifra | Izraz | Stanje |
|---|---|---|
| F01 | Neutralan | gotovo |
| F02 | Veseo | gotovo |
| F03 | Zadovoljan | gotovo |
| F04 | Smijeh | gotovo |
| F05 | Tužan | gotovo |
| F06 | Iznenađen | gotovo |
| F07 | Ljut | gotovo |
| F08 | Pospan | gotovo |
| F09 | Razmišlja | gotovo |
| F12 | Namigivanje | gotovo |
| F13 | Treptanje | gotovo |
| F15 | Podizanje obrva | gotovo |
| F10 | Zbunjen | prijedlog |
| F11 | Razočaran | prijedlog |
| F14 | Zijevanje | prijedlog |
| F16 | Strah | prijedlog |
| F17 | Ponos | prijedlog |
| F18 | Dosada | prijedlog |
| F19 | Koncentracija | prijedlog |
| F20 | Olakšanje | prijedlog |

- **Usta:** osmijeh, ravna, tužna, otvorena, oblik O, široka, mala.
- **Oči:** pogled u bilo koju točku, i ravno u kameru (A174).
- **Uši:** mrdanje ušima (A175).
- Uz kapu se obrve ne vide.

---

## 2. Gotove animacije

Sve navedeno je izrađeno i probano na malom, srednjem i velikom liku.

| Šifra | Što lik radi | Napomena |
|---|---|---|
| A01 | Stoji i diše | prebacuje težinu, trepće; likovi ne dišu u taktu |
| A02 | Hoda | po zadanom putu, i u zavoju; brzina se zadaje (polako, normalno, žurno); stopala ne klize; od 19. 12. i gore i dolje preko rubnika ili stube (`po_tlu=True`, dulji korak preko ruba) |
| A03 | Čeka | pogleda na "sat" na zapešću (bez sata), uzdahne, pogleda niz ulicu |
| A04 | Sjedi | stolica, kauč, fotelja, klupa, sjedalo u busu, vlaku i na aerodromu |
| A05a | Sjeda | na sva ista sjedala |
| A05b | Ustaje | od 19. 12. i s visokog sjedala (noge vise, lik sklizne do poda); stolica na kotačićima može kliznuti unatrag (`odgurni=` u metrima) |
| A06 | Drži mobitel i gleda ga | objema rukama, glava spuštena prema ekranu |
| A07 | Tipka po mobitelu | objema rukama ili jedna drži, druga kucka; sjedeći i stojeći |
| A08a | Vadi mobitel iz džepa | mobitel "izraste" iz šake kod džepa |
| A08b | Sprema mobitel u džep | |
| A09 | Pokaže mobitel drugome | okrene ekran prema njemu i pruži ga |
| A10 | Pogleda u tuđi mobitel | nagne se, iznenađen pa smijeh |
| A11 | Razmišlja | glava nagnuta, slobodna ruka prema bradi |
| A12 | Kratko veselje | slobodna ruka gore, veseo izraz, namig |
| A13 | Razočaranje | ramena dolje, glava odmahne, tužan izraz |
| A14 | Pobjeda | obje ruke gore, smijeh |
| A15 | Pije kavu za stolom | uzme šalicu, otpije zatvorenih očiju, vrati je na tanjurić |
| A16 | Drži se za okomiti stup u vožnji | u busu i vlaku, tijelo se njiše s vozilom (jače: `njihanje=2`); od 19. 12. trzaj pri kočenju ili kretanju (`trzaj`, naprijed ili natrag u naslon), i sjedeći |
| A17 | Tipka na računalu | sjedi za uredskim stolom, šake naizmjence kucaju |
| A18 | Maše | ruka uz glavu, tri maha, veseo izraz; od 19. 12. broj mahova i širina se zadaju (`broj=1` = jedan mali mah) |
| A19 | Pogleda okolo | tri vrste pogleda: zagleda se, brzi pogled očima, prati nešto što prolazi |
| A20 | Okrene se prema liku ili predmetu | glava krene prva, stopala se premjeste u dva koraka |
| A22 | Gleda kroz prozor | glava prema prozoru, oči prate nešto vani |
| A26 | Odloži mobitel na stol | isto radi i s tabletom |
| A27 | Uzme mobitel sa stola | isto radi i s tabletom |
| A28 | Koristi tablet | kao mobitel, veći uređaj |
| A31 | Vuče kovčeg na kotačićima | zauzeta ruka se ne njiše, kotačići ostaju na tlu |
| A36 | Slegne ramenima | šake van i gore ("ne znam"), glava nagnuta |
| A37 | Zaustavi se nakon hoda | trup po inerciji ode naprijed pa se umiri |
| A174 | Gleda u zadanu točku | glava i oči prema drugom liku, predmetu ili kameri (pogled u kameru) |
| A175 | Mrda ušima | kratko titranje ušiju; samo likovi s ušima; mali (FL107), srednji (FL100) i cura (FL127) ih imaju (napomena od 19. 12. da ih 107 nema više ne vrijedi) |
| A57 | Potvrdno klimanje glavom | 22°, jedan ili više kimova, preko bilo koje poze (gotovo 19. 12.) |
| A178 | Gesta odmjeravanja | ruka prema cilju, jedno oko zatvoreno, kratko kimanje; najviše 1 s; cilj naprijed, gore, dolje, u stranu; varijanta s namigom (lik 100) (gotovo 19. 12.). Cilj ne smije biti ravno prema kameri (ruka se skrati u dubinu) |
| A45 | Skakanje: samo zamah i doskok, bez leta | djelomično (gotovo 19. 12.): čučne i zamahne rukama, rez na vrhu zamaha, doskok u raskorak; let se ne animira |
| A179 | Poseže za predmetom izvan dosega | sjedeći ili stojeći: ruka do kraja, trup se nagne, šaka zatreperi, ruka klone na stol (gotovo 19. 12.) |
| A180 | Pusti rukohvat, zanjiše se i ponovno uhvati | uz stup (A16): zaljulja se, pola koraka, ruka natrag na stup; jeftina zamjena za A47 (gotovo 19. 12.) |
| A181 | Naginje se u stranu sjedeći | trup i glava u stranu, poza se drži (gotovo 19. 12.) |
| A182 | Baca ili ispušta mali predmet iz šake | zamah i let po paraboli s odskokom i kotrljanjem, ili samo ispusti (gotovo 19. 12.) |
| A183 | Hoda po pokretnoj traci | hod A02 koji putuje s trakom; stajanje na traci (gotovo 19. 12.) |
| A184 | Pritišće poklopac podlakticama | podlaktice i poklopac se spuštaju zajedno; poklopac može odskočiti (gotovo 19. 12.) |
| A185 | Penje se na kutiju | noga na rub, ruke na vrh, odgurne se; dvije složene kutije = dvaput (gotovo 20. 12.) |
| A186 | Silazi s kutije | unatrag, licem naprijed (gotovo 20. 12.) |
| A187 | Propinje se na prste | da vidi preko nečega (gotovo 20. 12.) |
| A188 | Trzaj vozila | trup se trgne pri kočenju ili kretanju (gotovo 19. 12.) |
| A189 | Spori treptaj | potpis lika 104 (gotovo 19. 12.) |
| A190 | Odmakne se sa stolicom od stola | sjedeći, prije ustajanja (gotovo 20. 12.) |
| A191 | Primakne se sa stolicom stolu | sjedeći, nakon sjedanja (gotovo 20. 12.) |
| A197 | Penje se na kutiju s okretom | s bilo koje strane (licem ili bokom), usput se okrene kamo gleda gore (gotovo 20. 12.) |
| A198 | Silazi s kutije s okretom | na bilo koju stranu, usput se okrene kamo dalje ide (gotovo 20. 12.) |
| A199 | Stavi kapu na glavu | sa stola objema rukama, glava se nagne u kapu; velika kapa preko očiju (gotovo 20. 12., EP20) |
| A200 | Baci kapu na glavu | lik kratkih ruku: digne pred prsa, baci lukom, kapa padne odozgo (gotovo 20. 12., EP20) |
| A173 | Trči | po putu, trup naprijed, visoki korak, ruke savijene; može i s predmetom u rukama (gotovo 20. 12., EP24) |
| A201 | Pritisne veliko dugme | jednom rukom, trup se nagne koliko treba (gotovo 20. 12., EP24) |
| A176 | Padne | naprijed na koljena i ruke, poleži, ustane (gotovo 20. 12., EP33) |
| A177 | Gura velik predmet | objema rukama, trup nagnut, titra od napora (gotovo 20. 12., EP26, EP32) |
| A202 | Gurne ili pritisne jednom rukom | prekidač, vrata, kofer, vrata hladnjaka, zaslon; stoji ili sjedi (gotovo 20. 12., EP25, EP26, EP29, EP30, EP33) |
| A203 | Ruke na usta | šok, obje šake pred usta (gotovo 20. 12., EP25) |
| A204 | Ruke na glavu | užas, obje šake na tjeme (gotovo 20. 12., EP32) |
| A205 | Pokrije oči | obje šake pred oči, glava dolje (gotovo 20. 12., EP32) |
| A206 | Trzne se | trzaj šoka, korak unatrag (ili na mjestu, i sjedeći) (gotovo 20. 12., EP25, EP26, EP30, EP32) |
| A207 | Potapše predmet | dlanom tapše ili lupka (kofer, televizor) (gotovo 20. 12., EP25, EP28) |
| A208 | Popravi kapu | obje šake na obod, vrati nakrivljenu kapu (gotovo 20. 12., EP26) |
| A209 | Poskakuje na mjestu | uzaludni skokovi, ruke gore i mlatara (gotovo 20. 12., EP27, EP30) |
| A210 | Raširi se sjedeći | ruke po naslonu kauča, zavali se (gotovo 20. 12., EP28) |
| A211 | Klikne daljinskim | ruka s daljinskim prema cilju, kratki klik (gotovo 20. 12., EP28) |
| A212 | Visi na ručki | ručka se kreće (kolica), noge u zraku (gotovo 20. 12., EP32) |
| A213 | Premjesti predmet rukom | s jednog mjesta na stolu na drugo, lukom (zvono preko kroasana) (gotovo 20. 12., EP31) |

**Slaganje i osobnost:**

- Animacije se nižu jedna za drugom (npr. A02 dođe, A37 zaustavi se, A20 okrene se, A36 slegne ramenima).
- Reakcije gornjeg dijela tijela (A11, A12, A13, A14, A18, A36) rade i sjedeći i stojeći.
- Svaka animacija ima brzinu, jačinu i veličinu pokreta te lijevu ili desnu ruku. Tako isti pokret može izgledati živahno ili tromo.
- Njihanje od vožnje može se dodati i likovima koji sjede.

---

## 3. Planirano, ali još nije izrađeno

Dogovoreno kao sljedeće, ali funkcije ne postoje. U ideji se vodi kao **novo**.

| Šifra | Animacija | Napomena |
|---|---|---|
| A21 | Ubrzano hoda | zapravo A02 s većom brzinom; već se može zadati |
| A23 | Ustane i krene hodati | spoj A05b i A02 |
| A24 | Penje se stepenicama | |
| A25 | Silazi stepenicama | |
| A29 | Čita knjigu | |
| A30 | Okrene stranicu knjige | |
| A32 | Nosi torbu ili kovčeg u ruci | |
| A33 | Otvara vrata | |
| A34 | Zatvara vrata | |
| A35 | Pokazuje rukom prema predmetu ili smjeru | |

---

## 4. Čega nema

Za ovo ne postoji ništa. Može se tražiti, ali je nova izrada. Šifre su iz proširenog popisa u prilogu.

- **Kretanje:** skok s letom (A45; zamah i doskok su gotovi), preskakanje (A46), čučanj (A44, izrađen 23. 12. za EP51: `A44_cucni`), sagibanje (A43), posrtanje (A47).
- **Teški predmeti:** podizanje kovčega (A120), guranje kolica (A127, A151).
- **Geste glave:** odmahivanje (A58). Kimanje (A57) je gotovo od 19. 12.
- **U vozilu:** držanje za viseću ručku (A119), ulazak i izlazak iz autobusa, vlaka i auta (A108–A113), vožnja auta (A114) i bicikla (A117).
- **Dva lika u dodiru:** rukovanje (A59), zagrljaj (A60), high five (A61), predaja i primanje predmeta (A62, A63).
- **Hrana:** jelo (A93, A94), kuhanje (A103).
- **Voda i druge fizikalne simulacije:** nema.

**Gruba procjena cijene novoga** (Claudeova procjena, nije izmjereno):

| Cijena | Što |
|---|---|
| Niska | nova gesta glave ili ruke (kimanje, pokazivanje, poza dosezanja); predmet koji se sam kreće po zadanoj putanji (leti, pada, kotrlja se, trese se); promjena svjetla; nova kamera; povećan ili smanjen postojeći predmet |
| Srednja | novi jednostavan rekvizit ili kulisa; lik koji se kreće zajedno s predmetom (stolica na kotačićima); vozilo koje dolazi ili odlazi |
| Visoka | novo kretanje cijelog tijela (trk, skok, pad); kontakt dvaju likova; precizno rukovanje predmetom; nova cijela scena |

---

## 5. Scene

Deset gotovih scena. Unutarnje scene su otvorene s jedne strane (presjek), kamera gleda s te strane. Svaka ima kamere 16:9 i 9:16.

| Scena | Što je u njoj |
|---|---|
| **SC_01 Gradska ulica i stajalište** | četiri kuće u boji s izlozima, cesta, pločnici, pješački prijelaz; stajalište sa staklenom nadstrešnicom, klupom i znakom BUS; još jedna klupa, ulične svjetiljke, stalak s biciklom, žardinjere, drveće; autobus na cesti |
| **SC_02 Unutrašnjost autobusa** | sjedala u paru, klupa straga, šest okomitih stupova, viseće ručke koje se njišu, rukohvat uz zid, poništavač karata, dvoja dvokrilna vrata; kroz prozore prolazi ulica (animirano) |
| **SC_03 Terasa kafića** | kuća s kafićem i tendom, povišena terasa sa stubama i zidićem, okrugli i četvrtasti stolovi, stolice, šalice s tanjurićem, vazice, grmovi u teglama, stupići s lancem |
| **SC_04 Unutrašnjost vlaka** | sjedala u paru, stolići uz prozor, stalak i police s koferima, dva okomita stupa kod vrata, čelna vrata; kroz prozore prolazi krajolik (animirano) |
| **SC_05 Dnevni boravak** | kauč s tri mjesta, fotelja, stolić, polica s knjigama, televizor na komodi, podna lampa, tepih, biljke, slike, zidni sat, prozor sa zavjesama i vrtom |
| **SC_06 Kafić iznutra** | šank, aparat za kavu, vitrina s kroasanima i muffinima, zidne police, klupa uz prozor, stolovi i stolice, ostava iza luka, ulazna vrata, tri lučna prozora prema ulici |
| **SC_07 Park** | fontana s mlazovima na popločenom trgu, zavojite staze, klupe, svjetiljke, gredice s tulipanima, drveće, grmovi, kamenje, trava, ograda s ulazima; oko parka ceste i kuće |
| **SC_08 Aerodrom** | čekaonica s nizovima po tri sjedala, info zaslon, šalter, kolica za prtljagu, stupići s trakom, kofer na kotačićima; staklena stijena s pogledom na avion, rukav i čunjeve |
| **SC_09 Kuhinja** | ormarići, sudoper, štednjak, napa, hladnjak, radna ploča, kuhalo, toster, staklenke, kuhače, blagovaonski stol s voćem, stolice, lučni prolaz u hodnik |
| **SC_10 Ured** | radni stolovi s ladičarom, uredske stolice, računala, komoda s aparatom za kavu i šalicama, zidna polica, vješalica s kaputom, stol za sastanke, dva prozora |

**Postoji i izvan numeriranih scena:**

- **Kolodvor (komplet):** peron, nadstrešnica, zgrada kolodvora, sat na stupu, svjetiljke, klupa, kolica i koferi, ploča voznog reda, kiosk za karte, tunel, žardinjere, stupovi kontaktne mreže, telegrafski stupovi, ograda, kolosijek. Složen je kao izložba, nije uređena scena s kamerama.
- **Priroda (komplet):** tri okrugla drva, dvije jele, dvije masline, četiri grma, visoki grm u kojem lik nestane (gotovo 19. 12., `PR_Grm_Veliki`), trava, tulipani, cvjetići, kamenje, oblaci, brijeg, more, nebo.
- **Karta DACH** s prugama i vozilima: zaseban sustav, nije predmet ovih priča.

---

## 6. Vozila

| Vozilo | Napomena |
|---|---|
| Parna lokomotiva s tenderom | tri putnička vagona (crveni, zeleni, žuti), animirana para iz dimnjaka |
| Moderni brzi vlak | četiri kola |
| Gradski autobus | bijelo-plavi |
| Auto | kompaktni hatchback, boja se mijenja |
| Bicikl | boja okvira se mijenja; stoji u stalku u SC_01 |
| Avion | putnički mlažnjak, boja livreje se mijenja, kotači se mogu sakriti za let |
| Raketa s lansirnom rampom | |

- Kotači se okreću, vozilo može voziti po putanji.
- Vrata i prtljažnik su nacrtani, **ne otvaraju se**. Vozila nemaju unutrašnjost; autobus i vlak iznutra su zasebne scene (SC_02, SC_04).
- Lik zasad ne može ući u vozilo, izaći iz njega ni voziti bicikl.

---

## 7. Rekviziti s kojima lik već radi

| Rekvizit | Što lik može |
|---|---|
| Mobitel | vaditi (A08a), držati (A06), tipkati (A07), pokazati drugome (A09), odložiti na stol (A26), uzeti (A27), spremiti (A08b) |
| Tablet | držati i tipkati (A28), odložiti (A26), uzeti (A27) |
| Šalica s tanjurićem | piti za stolom (A15) |
| Kovčeg na kotačićima | vući (A31) |
| Računalo (monitor i tipkovnica) | tipkati sjedeći (A17) |
| Sjedala svih vrsta | sjesti (A05a), sjediti (A04), ustati (A05b) |
| Okomiti stup u busu i vlaku | držati se u vožnji (A16) |

Ekrani mobitela, tableta, laptopa, monitora i televizora mogu prikazivati sliku ili video iz igre.

**Finalni modeli (21. 12. 2026.):** likovi i predmeti iz filmova izabranih za finale imaju šifru i vode se u `A_Doku/AB_Art/blender/oglas/finalni/` (katalog `KATALOG_FINALNIH.md`): likovi FL100, FL107, FL127; koš FP001, papirnata kuglica FP002, kartonska kutija FP003, muffin FP004, tanjurić FP005, šank FP006, kapa FP007, stolić FP008, kofer FP009, veliko dugme FP010, tablet FP011, stalak tableta FP012, moderni vlak FP013, autobus FP014, auto FP015; stol, stolica, računalo i sitnice za ured FP040-FP043, stropna lampa sa senzorom FP044, zidni prekidač FP045, komad uredskog zida FP046, karta DACH FK01. Ti se modeli dorađuju i koriste u svakom sljedećem filmu.

Ostali predmeti iz scena (toster, fontana, aparat za kavu, vitrina, hladnjak, kolica za prtljagu, bicikl …) postoje kao modeli, ali lik s njima još ništa ne radi. Predmet se može animirati sam (pomak, let, okretanje) bez nove animacije lika.

---

## 8. Kadar i tehnika

- Primarni format je okomiti 9:16. Otkrivanje u visinu i u dubinu radi dobro; otkrivanje u širinu ne, jer lik postane sitan.
- Lice i reakcija moraju ostati čitljivi na ekranu mobitela.
- Film mora biti razumljiv bez govora, bez teksta i bez zvuka.
- Natpisi u scenama (BUS, KOLODVOR, KARTE, VOZNI RED) postoje, ali priča ne smije ovisiti o čitanju teksta.
- 24 sličice u sekundi; kadrovi obično traju 1–3 s.

---

## Prilog: prošireni popis animacija (A38–A173, A176–A177)

**Ništa od ovoga nije izrađeno.** To su prijedlozi za buduće potrebe, sa šiframa koje su već dodijeljene. Ako priča treba neku od njih, navedi je šifrom i nazivom pod "Novo". Mnoge su varijante ili spojevi istih funkcija, pa nisu sve jednako skupe (vidi procjenu u poglavlju 4).

### Paket C – Kretanje i položaji tijela

| Šifra | Animacija |
|---|---|
| A38 | Zaustavljanje nakon trčanja |
| A39 | Okretanje za 90° |
| A40 | Okretanje za 180° |
| A41 | Hodanje unatrag |
| A42 | Hodanje bočno |
| A43 | Sagibanje prema predmetu |
| A44 | Čučanje (izrađeno 23. 12.) |
| A45 | Skakanje |
| A46 | Preskakanje prepreke |
| A47 | Posrtanje i vraćanje ravnoteže |
| A48 | Naslanjanje na zid |
| A49 | Stajanje prekriženih ruku |
| A50 | Sjedenje s prekriženim nogama |
| A51 | Protezanje tijela |
| A52 | Ležanje |
| A53 | Ustajanje iz ležećeg položaja |
| A173 | Trčanje (gotovo 20. 12., poglavlje 2) |

### Paket D – Društvene interakcije

| Šifra | Animacija |
|---|---|
| A54 | Razgovor u stojećem položaju |
| A55 | Razgovor u sjedećem položaju |
| A56 | Slušanje sugovornika |
| A57 | Potvrdno klimanje glavom |
| A58 | Odmahivanje glavom |
| A59 | Rukovanje |
| A60 | Zagrljaj |
| A61 | High five |
| A62 | Predavanje predmeta drugom liku |
| A63 | Primanje predmeta |
| A64 | Zajedničko smijanje |
| A65 | Prijateljsko zadirkivanje |
| A66 | Pozivanje drugog lika rukom |
| A67 | Pljeskanje |
| A68 | Pokazivanje odobravanja |
| A69 | Dva lika istovremeno igraju duel |
| A70 | Skupina likova navija ili slavi |

### Paket E – Emocije i komične reakcije

| Šifra | Animacija |
|---|---|
| A71 | Iznenađenje |
| A72 | Dramatično iznenađenje |
| A73 | Zbunjenost |
| A74 | Češkanje po glavi prilagođeno dosegu ruke |
| A75 | Nestrpljivo čekanje |
| A76 | Smijanje cijelim tijelom |
| A77 | Ljutnja |
| A78 | Tuga i spuštanje glave |
| A79 | Strah |
| A80 | Poskakivanje od veselja |
| A81 | Umor |
| A82 | Zijevanje |
| A83 | Dosada |
| A84 | Olakšanje |
| A85 | Ponosan stav |
| A86 | Sram ili nelagoda |
| A87 | Pretjerana komična reakcija na poraz |

### Paket F – Hrana, kafić i kuhinja

| Šifra | Animacija |
|---|---|
| A88 | Uzimanje šalice sa stola (dio A15) |
| A89 | Odlaganje šalice na stol (dio A15) |
| A90 | Miješanje kave žličicom |
| A91 | Pijenje iz čaše |
| A92 | Pijenje iz boce |
| A93 | Jedenje sendviča |
| A94 | Jedenje priborom za jelo |
| A95 | Sipanje napitka u šalicu |
| A96 | Nošenje pladnja |
| A97 | Posluživanje hrane i pića |
| A98 | Otvaranje hladnjaka |
| A99 | Zatvaranje hladnjaka |
| A100 | Uzimanje hrane iz hladnjaka |
| A101 | Rezanje hrane |
| A102 | Miješanje hrane u posudi |
| A103 | Kuhanje |
| A104 | Pranje posuđa |
| A105 | Brisanje stola |
| A106 | Postavljanje posuđa na stol |
| A107 | Uporaba aparata za kavu |

### Paket G – Putovanja i promet

| Šifra | Animacija |
|---|---|
| A108 | Ulazak u autobus |
| A109 | Izlazak iz autobusa |
| A110 | Ulazak u vlak |
| A111 | Izlazak iz vlaka |
| A112 | Ulazak u automobil |
| A113 | Izlazak iz automobila |
| A114 | Vožnja automobila |
| A115 | Vožnja autobusa |
| A116 | Vožnja vlaka |
| A117 | Vožnja bicikla |
| A118 | Guranje bicikla |
| A119 | Držanje za viseći rukohvat |
| A120 | Podizanje kovčega |
| A121 | Spuštanje kovčega |
| A122 | Odlaganje prtljage na policu |
| A123 | Uzimanje prtljage s police |
| A124 | Predavanje putne karte |
| A125 | Provjera putne karte |
| A126 | Čekanje u redu |
| A127 | Guranje kolica s prtljagom |
| A128 | Ukrcavanje u zrakoplov |
| A129 | Sjedenje za upravljačem vozila |

### Paket H – Digitalni uređaji i uredski rad

| Šifra | Animacija |
|---|---|
| A130 | Korištenje računalnog miša |
| A131 | Pisanje olovkom |
| A132 | Pregledavanje dokumenata |
| A133 | Listanje dokumenata |
| A134 | Telefoniranje |
| A135 | Fotografiranje mobitelom |
| A136 | Snimanje videa mobitelom |
| A137 | Pomicanje sadržaja na zaslonu |
| A138 | Okretanje mobitela u horizontalni položaj |
| A139 | Spremanje mobitela u torbu (u džep je A08b) |
| A140 | Otvaranje prijenosnog računala |
| A141 | Zatvaranje prijenosnog računala |
| A142 | Pokazivanje zaslona računala drugom liku |
| A143 | Prezentiranje pred grupom |
| A144 | Pisanje po ploči |
| A145 | Korištenje slušalica |

### Paket I – Radne aktivnosti (Artisan Kingdom)

| Šifra | Animacija |
|---|---|
| A146 | Nošenje kutije |
| A147 | Podizanje kutije s poda |
| A148 | Odlaganje kutije |
| A149 | Uzimanje predmeta s police |
| A150 | Postavljanje predmeta na policu |
| A151 | Guranje kolica |
| A152 | Vučenje kolica |
| A153 | Metenje |
| A154 | Čišćenje površine |
| A155 | Pranje prozora |
| A156 | Uporaba čekića |
| A157 | Uporaba pile |
| A158 | Uporaba odvijača |
| A159 | Uporaba ključa |
| A160 | Bušenje |
| A161 | Bojanje kistom |
| A162 | Bojanje valjkom |
| A163 | Mjerenje metrom |
| A164 | Kopanje lopatom |
| A165 | Zalijevanje biljaka |
| A166 | Sadnja biljaka |
| A167 | Branje plodova |
| A168 | Rad za radnim stolom |
| A169 | Rad na blagajni |
| A170 | Pakiranje proizvoda |
| A171 | Predavanje proizvoda kupcu |
| A172 | Primanje novca ili kartice |

### Naknadno dodane šifre (po redu dodjele)

Nove šifre idu ovdje, na kraj, bez obzira na temu.

| Šifra | Animacija | Stanje |
|---|---|---|
| A174 | Pogled u zadanu točku (drugi lik, predmet ili kamera) | gotovo, vidi poglavlje 2 |
| A175 | Mrdanje ušima | gotovo, vidi poglavlje 2 |
| A176 | Pad (lik padne na tlo) | gotovo 20. 12., vidi poglavlje 2 |
| A177 | Guranje velikog predmeta (kofer, kutija) | gotovo 20. 12., vidi poglavlje 2 |
| A178 | Gesta odmjeravanja | gotovo 19. 12. (`odmjeri`, sve tri građe), vidi poglavlje 2 |
| A179 | Poseže za predmetom izvan dosega | gotovo 19. 12., vidi poglavlje 2 |
| A180 | Pusti rukohvat, zanjiše se i ponovno uhvati | gotovo 19. 12., vidi poglavlje 2 |
| A181 | Naginje se u stranu sjedeći | gotovo 19. 12., vidi poglavlje 2 |
| A182 | Baca ili ispušta mali predmet iz šake | gotovo 19. 12., vidi poglavlje 2 |
| A183 | Hoda po pokretnoj traci | gotovo 19. 12., vidi poglavlje 2 |
| A184 | Pritišće poklopac podlakticama | gotovo 19. 12., vidi poglavlje 2 |
| A185 | Penje se na kutiju | gotovo 20. 12., vidi poglavlje 2 |
| A186 | Silazi s kutije | gotovo 20. 12., vidi poglavlje 2 |
| A187 | Propinje se na prste | gotovo 20. 12., vidi poglavlje 2 |
| A188 | Trzaj vozila | gotovo 19. 12., vidi poglavlje 2 |
| A189 | Spori treptaj | gotovo 19. 12., vidi poglavlje 2 |
| A190 | Odmakne se sa stolicom od stola | gotovo 20. 12., vidi poglavlje 2 |
| A191 | Primakne se sa stolicom stolu | gotovo 20. 12., vidi poglavlje 2 |
| A197 | Penje se na kutiju s okretom | gotovo 20. 12., vidi poglavlje 2 |
| A198 | Silazi s kutije s okretom | gotovo 20. 12., vidi poglavlje 2 |
| A199 | Stavi kapu na glavu | gotovo 20. 12., vidi poglavlje 2 |
| A200 | Baci kapu na glavu | gotovo 20. 12., vidi poglavlje 2 |
| A201 | Pritisne veliko dugme | gotovo 20. 12., vidi poglavlje 2 |
| A202 | Gurne ili pritisne jednom rukom | gotovo 20. 12., vidi poglavlje 2 |
| A203 | Ruke na usta | gotovo 20. 12., vidi poglavlje 2 |
| A204 | Ruke na glavu | gotovo 20. 12., vidi poglavlje 2 |
| A205 | Pokrije oči | gotovo 20. 12., vidi poglavlje 2 |
| A206 | Trzne se | gotovo 20. 12., vidi poglavlje 2 |
| A207 | Potapše predmet | gotovo 20. 12., vidi poglavlje 2 |
| A208 | Popravi kapu | gotovo 20. 12., vidi poglavlje 2 |
| A209 | Poskakuje na mjestu | gotovo 20. 12., vidi poglavlje 2 |
| A210 | Raširi se sjedeći | gotovo 20. 12., vidi poglavlje 2 |
| A211 | Klikne daljinskim | gotovo 20. 12., vidi poglavlje 2 |
| A212 | Visi na ručki | gotovo 20. 12., vidi poglavlje 2 |
| A213 | Premjesti predmet rukom | gotovo 20. 12., vidi poglavlje 2 |

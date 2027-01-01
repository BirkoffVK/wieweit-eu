# 109-08 – Nalazi završnog pregleda (28. 12. 2026.)

Pregledano uživo na `test.wieweit.com` (prava baza): račun Proba3 na mobitelu (375 × 812), račun Proba4 u Krešimirovu Chromeu na računalu. Popravci A1–A8 izvedeni isti dan (dolje); igra, Worker i funkcija `fahrt` objavljeni 28. 12. navečer.

## A – Popraviti prije otvaranja

| # | Nalaz | Uzrok | Prijedlog |
|---|---|---|---|
| A1 | **Istočno od Njemačke novi dan kasni.** Igra dan računa po satu igrača, a baza ga pusti tek u njemačku ponoć. Dotad piše „Još nema voznog reda“: Novi Zeland oko 12 h, Australija (Sydney) oko 10 h, Gruzija, Armenija i Azerbajdžan 3 h, Turska 2 h, Finska, Baltik, Rumunjska, Moldavija, Bugarska, Grčka i Ukrajina 1 h | pravilo `daily_offers_visible` koristi `game_today()` bez igre (Europe/Berlin); dogovoreno je „promjena dana prema zoni domicilne države“, a funkcija `fahrt` to već poštuje | pravilo na `game_today(igra)`; isto provjeriti u ostalim funkcijama koje zovu `game_today()` bez igre |
| A2 | **`/nz/` se ruši** („Something went wrong.“, „Reload“ ne pomaže) | igra bez ijednog objavljenog dana dobije prazan početni datum → `Invalid time value` (`tageLaden` u `lib/server.ts`, `heutigerTagFuer` u `components/spiel/allgemein.ts`). Prvi dan NZ je 29. 12. | bez dana zadržati početak iz podataka igre i pokazati „Još nema voznog reda“. Vrijedi za svaku novu igru |
| A3 | **Novi gost kojem Cloudflare traži klik može ostati bez igre.** Kvačica je na mobitelu odrezana (188 od 300 točkica), iznad je samo „Lädt …“. Bez klika ili kad ga Cloudflare odbije: „Još nema voznog reda“ ili sirova engleska poruka „captcha protection …“; nema ponovnog pokušaja ni prijave u račun | `lib/turnstile.ts` (`left:50%` prepolovi širinu; greška i istek završavaju bez tokena), `Spiel.tsx` (prikaz bez dana nema izbornik računa) | puna širina, rečenica iznad kvačice, jasna poruka na jeziku igrača i gumb „Pokušaj ponovno“ |
| A4 | **SAD, Kanada i Meksiko vide „KO-NA“, Australija „KO-OC“** umjesto naziva; po istom podatku i Srednja i Južna Amerika „KO-SA“ | u bazi je `igre.kurz` = šifra igre za IG058, IG059 i IG060 | upisati North America, Australia and New Zealand, Central and South America |
| A5 | **Klasični duel: brojač „4/3“ i „5/3“**, na svih 39 jezika | tekst `duell.kopf_runde` ima upisano „/3“, runda ima 5 pitanja | broj pitanja kao podatak |
| A6 | **Rezultat klasičnog duela na mobitelu:** krugovi protivnika izlaze izvan kartice | raspored za 3 kruga | prelomiti ili smanjiti krugove |
| A7 | **Popis kolodvora: krive regije.** Slavonija piše „Saarska“, ostalo su šifre (DA, IK, SJ, SR), Austrija 1–9 | `worker/src/bahnhof.ts:37` uvijek traži `region.DE_…`; nazivi za AT, CH, HR i GB postoje | tražiti po zemlji kolodvora |
| A8 | **Balkan, pitanje o planinama: „Prokletije“ se ne može upisati.** Igra svaki put pita „Prokletije ili Bjeshkët e Nemuna?“, a to je ista planina | dva odgovora za isti pojam | spojiti u jedan; potražiti ostale takve parove u IR i KO listama |

### Popravci A1–A8 (28. 12. 2026.)

| # | Što je napravljeno | Stanje |
|---|---|---|
| A1 | dan je vidljiv čim počne po njemačkom datumu **ili** po zoni karte igre. „Ili“ je važno: karta KO-NA ide po Chicagu, pa bi samo zona karte uzela dan igračima u New Yorku | **radi u bazi**; kao gost provjereno: NZ i AU imaju 29. 12., HR 28. 12. |
| A2 | igra bez dana zadržava početak iz svojih podataka i piše „Još nema voznog reda“ | u kodu, isprobano na `/nz/` |
| A3 | kvačica cijela (300 točkica) i u sredini, rečenica iznad, jedan automatski ponovni pokušaj, istekla kvačica se obnavlja do 5 min. Nakon neuspjeha poruka i gumb „Učitaj ponovno“, a zaglavlje, „?“ i račun rade i bez dana. Jezik zemlje se postavlja prije prijave gosta (inače je sve bilo njemačko) | u kodu, tekstovi na 39 jezika u bazi, isprobano s Cloudflareovim probnim ključevima |
| A4 | `kurz` = naziv za IG058, IG059, IG060 | **radi u bazi** |
| A5 | novi tekst `duell.kopf_frage` („{p}/{n}“) na 39 jezika; stari `duell.kopf_runde` ostaje do objave | tekst u bazi, ostalo u kodu |
| A6 | na mobitelu tema u svom retku, krugovi ispod | u kodu, izmjereno na 375 točkica |
| A7 | regija po zemlji kolodvora; zemlja bez naziva regija ima jedan popis pod svojim nazivom, nikad šifre | u Workeru, provjereno na popisima 43 zemlje |
| A8 | **nije spajano u bazi:** takvih parova ima svugdje (samo 29. 12. u 24 igre), pa je popravljeno prepoznavanje. Naziv odgovora ima prednost pred istim dodatnim zapisom drugog odgovora; od dva odgovora istog naziva vrijedi prvi. Zajednički zapis dvaju odgovora („Izetbegović“) i dalje pita | u kodu, traži objavu funkcije `fahrt` |

Usput: izbor zemlje na mobitelu – nazivi u dva retka više ne prelaze u susjedni gumb, „Deutschland“ se ne lomi.

Migracije (u `Done/`): `20261228320000_109_08_dan_po_zoni_i_nazivi.sql`, `20261228320100_109_08_tekstovi.sql`.

Ostaje po njemačkom danu (igru ne blokira): „danas“ u ligama (`meine_ligen_heute`), obavijesti, punjenje karata (`fahrscheine_*`) i arhiva (`reisen_offen`).

**Nakon objave provjereno uživo (28. 12. navečer):** verzija igre 20261228175313, `fahrt` verzija 105, regije HR/CH/AT/NO/DE, nazivi triju KO igara, kvačica i rečenica na `/nz/` (cijela, na engleskom), tekstovi i stil duela u objavljenim datotekama. **Nije viđeno uživo:** Novi Zeland s prijavljenim igračem i brojač u stvarnom klasičnom duelu.

## B – Sitnije

| # | Nalaz |
|---|---|
| B1 | Stranica „nije pronađeno“ je crna, engleska i bez povratka u igru (N9 iz Sprinta 109) |
| B2 | „Lädt …“ pri učitavanju je njemački na svim adresama (poznato: React traži isti tekst kao build) |
| B3 | Duel: velika ocjena je ocjena zadnje igrane vrste (Skretnica ili klasični), a ne piše koje; nakon klasičnog duela skoči s 994 na 984 i omjer s 4 : 4 na 0 : 1 |
| B4 | Prije izbora vrste duela prikazano je 5 rundi po 3 pitanja; klasični ima 3 runde po 5 |
| B5 | „međusobno“ u rezultatu Skretnice osvježi se tek nakon ponovnog otvaranja |
| B6 | hr: „Ovi duelovi čekaju te“ → „Ovi dueli čekaju te“ |
| B7 | Skretnica hr: „Koja tamna bobica …?“ kao točan odgovor ima „Sok od bazge“ (sok nije bobica) |
| B8 | „Listopad“ kao odgovor na mjesec dobiva Raketu – provjeriti poznatost kratkih zatvorenih lista |

### Popravci B1–B8 (28. 12. 2026., čeka objavu igre i Workera)

| # | Što je napravljeno | Stanje |
|---|---|---|
| B1 | nepostojeća adresa daje stranicu u izgledu igre na jeziku posjetitelja („Stranica ne postoji.“, gumb „Na današnju vožnju“ → „/“); status ostaje 404. Nestala skripta ili slika dobiva samo kratki tekst | u Workeru, isprobano na hr, de, fr i en |
| B2 | umjesto „Lädt …“ tri točke bez teksta dok jezik zemlje nije poznat; poslije je tekst na jeziku igrača | u kodu, isprobano |
| B3 | uz ocjenu piše vrsta: „Ocjena · Skretnica“ ili „Ocjena · Klasični“ (postojeći tekstovi, 39 jezika). Uz Skretnicu nema krivulje ni klasičnog omjera protivnika | u kodu, isprobano s lažnim podacima |
| B4 | dok vrsta i teme nisu izabrane, tablice rundi nema | u kodu, isprobano s lažnim podacima |
| B5 | omjer se čita ponovno kad se promijeni stanje duela | u kodu; prijelaz na kraj stvarnog duela nije viđen |
| B6 | „Ovi dueli čekaju te“ | **u bazi** |
| B7 | pitanje `HR3-11.04.02-036`: odgovori su sada bobice (Borovnica, Kupina, Dud, **Bazga**) | **u bazi** |
| B8 | u listama do 15 odgovora (ed_03 i ed_04) Raketa skinuta s najpoznatijeg odgovora: 768 odgovora. Mjeseci (cs, ca, fi, hr, lt, mt, pl) nemaju Raketu i jednako su poznati; ukrajinski je zadržavaju za stare nazive. Usput: češkoj listi nedostajalo je 7 mjeseci, malteškoj rujan, „sječanj“ je sada zapis uz siječanj | **u bazi**; vrijedi za dane koji se tek slože |

Migracije (u `Done/`): `20261228330000_109_08_b_tekst_i_pitanje.sql`, `20261228330100_109_08_b_rakete_kratke_liste.sql` (drugi sadrži puni popis, pa se može vratiti).

**Nađeno usput, nije dirano:**

- **Prekratke nacionalne liste.** U paketima je 753 od 10.080 mjesta ed_03 i nekoliko u ed_04 s najviše 5 priznatih odgovora, od toga 13 s **jednim** (npr. `13.06.HR02` „Navedi lik iz hrvatske TV serije“ priznaje samo Dudeka). Najviše: Latvija 64, Gruzija 58, Rumunjska 43, Ukrajina i Belgija 41, Armenija 40; Hrvatska 6. Točan odgovor igrača ondje većinom nije bio priznat. **Riješeno 28. 12.**, vidi C3.
- Krivulja ocjene uz klasični duel miješa oba duela (`duell_profil`, polje `verlauf`).
- hr „Odaberi 3 tema“ → „teme“ (`duell.themen_waehlen`).

## C – Odluke

| # | Pitanje |
|---|---|
| C1 | Island i Kuba nisu imali zajedničku igru – **odlučeno i izvedeno 28. 12.:** Island = Europe + Nordic; Kuba = Srednja i Južna Amerika + Interrail Meksiko i Srednja Amerika. Interrail Karibi ostaje u bazi, ali ga nitko ne dobiva. |
| C2 | Novi Zeland nije imao Interrail igru – **odlučeno i izvedeno 28. 12.:** dobiva Interrail Australija. |
| C3 | Prekratke nacionalne liste – **odlučeno 28. 12.: dopuniti sve; izvedeno isti dan**, vidi „C3 – dopuna“ niže. |

### C1, C2 – tko dobiva koju igru

`ir_regije.dijelovi` su zemlje na karti (obrisi, izrada pitanja). Tko igru dobiva, a nije na karti, piše u `igraci_plus`; tko je na karti, a ne dobiva je, u `igraci_bez` (funkcija `igra_zemlje`, SQL `20261228350000_109_08_c1_c2_igre_zemalja` u `Done/`). Ta dva polja se zasad ne uređuju u adminu.

### C3 – dopuna (28. 12. 2026., u bazi)

- Sva 753 mjesta (42 zemlje; 744 u ed_03, 9 u ed_04): 11033 novih odgovora (12773 tekstova po jezicima), 127 krivih starih odgovora ugašeno (glagol kao jezero, izmišljene pasmine pasa, strane marke), 140 odgovora dobilo zapise koje igrači stvarno pišu.
- Put: Sonnet agent piše po zemlji → drugi Sonnet agent provjerava svaki redak (izbačeno oko 880) → Claude pregledao izbačeno, vratio točno, dopisao. Činjenice su iz znanja modela, bez weba; izvorni govornici nisu gledali.
- Sada u paketima nema pitanja s 1 ili 2 odgovora; s 3–5 ih je 42 od 753. To su stvarno zatvorene stvari (zračne luke, domaće pasmine pasa, premijeri, regije, riječ za kružni tok).
- Preusko pitanje prošireno je umjesto da ostane s jednim odgovorom (13): `05.06.AM01` hoteli, `04.02.MD01` brda i ravnice, `17.04.AZ02` običaji Novruza, `10.04.LU01` oznake država na autima, `24.05.LV03` službeni jezici uz Baltik, `20.02.EE01`, `20.02.LV01`, `20.02.LT01`, `20.02.BA01` lovački psi, `20.02.EE02` stvari za psa, `03.04.MK01` gradovi Balkana sa zračnom lukom, `01.03.UA02` mjesta na „Нов“, `09.03.FI03` (samo granice).
- Radna mapa: `B_App/content/izdanja/ed_03/nac/dopuna_kratkih/` (UPUTA, PROVJERA, izlaz, provjera, spoji.mjs). SQL: `20261228340000_109_08_c3_kratke_liste_001…008` u `Done/`. Dani složeni prije dopune nosili su stare popise; ispravljeno 29. 12., vidi niže.

### C3 – složeni dani (29. 12. 2026.)

- Nalaz (Krešimir, danas u hrvatskoj igri): `15.01.HR05` priznaje samo 5 starih odgovora. Dan nosi vlastitu kopiju pitanja (`daily_offer_content.full_day`), a svi dani do 5. 2. složeni su 28. 12. u 12:33 UTC, prije C3 (18:25 UTC). Pogođeno 596 dana u 62 igre.
- `15.01.HR05`: pitanje prošireno na vrtić i školu, lista s 15 na 89 odgovora; ista lista u današnjem danu. Preračun u 13:05: od 4 vožnje 2 su dobile priznatu pjesmu (+62 km svaka); druge 2 imaju više upisa bez izabranog kandidata, pa im pravilo 04a ne priznaje ništa dok igrač ne izabere. SQL `20261229150000_hr_pjesme_001`, preračun `20261229151000_…_002`; radna mapa `B_App/content/izdanja/ed_03/nac/dopuna_hr_pjesme/`.
- Ostali pogođeni dani bez vožnji ponovno složeni s istom rutom i paketom: `20261229152000_dani_osvjezi.sql`.
- 9 praznih pitanja (7 FI, TR, AM) i 3 kratke liste (HU zračne luke, IE žestoka pića, SI pasmine pasa) dopunjeni isti dan: `20261229160000_prazne_liste_12.sql`, `20261229161000_fi_obala.sql`; radna mapa `B_App/content/izdanja/ed_03/nac/dopuna_praznih/`. Pitanja bez smisla zamijenjena pod istom šifrom: `17.01.TR01` (božićni sajmovi → običaji za Novu godinu), `24.04.FI02` boje, `10.04.FI01` oznake zemalja na autima, `04.01.FI02` kamenje i rude, `21.05.FI01` kaše, `04.03.FI01` što se nađe na morskoj obali. Nakon toga 0 praznih pitanja u svim složenim danima nacionalnih liga. Odgovori su Claudeovo znanje (zračne luke i dio armenskih marki provjereni na webu); izvorni govornici nisu gledali.
- 240 nacionalnih pitanja od 29. 12. do 3. 1. sa 6–9 odgovora pregledano i dopunjeno: 4.322 nova odgovora (4.981 tekst), 79 krivih starih ugašeno, 6 pitanja zamijenjeno, 16 prošireno. Složeno 154 od 155 dana; današnji hrvatski dan ima vožnje, pa mu je samo dodan „Istarski gonič“. SQL `20261229170000`, `171000`, `172000` u `Done/`; radna mapa `B_App/content/izdanja/ed_03/nac/dopuna_6do9/`. Provjera 378 dana (3.024 pitanja): 0 praznih, 0 razlika prema katalogu; 13 pitanja ostaje s 1–5 i 18 sa 6–9 odgovora, većinom zatvorene liste.
- KO od 29. 12. do 3. 1.: svih 48 pitanja jasno, najmanje 50 odgovora; pregledana su pitanja i najčešći odgovori, ne cijele liste.
- IR od 29. 12. do 3. 1. (1.200 pitanja, 25 regija) pregledano i ispravljeno, **u bazi od 29. 12.** (`20261229180000_ir_pregled_001…003.sql` u `Done/`): 2.824 nova odgovora, 127 ugašenih, 4.375 dopunjenih ili ispravljenih zapisa, 14 pitanja s novim tekstom ili granicama. Razlikovne riječi osvježene i 149 od 150 dana ponovno složeno (`20261229181000_ir_pregled_dani_001…003`); današnji Interrail Balkan ima vožnju, pa mu je samo dodano 7 odgovora (`20261229182000_exyu_danas_dopuna.sql`). Provjera 174 KO i IR dana (1.392 pitanja): 0 praznih; jedina razlika prema katalogu su 3 ugašena mjesta koja u današnjem Balkanu ostaju. Radna mapa `B_App/content/izdanja/ed_03/ir/pregled_29_12/`. Odgovori su iz znanja modela, bez weba, osim novog britanskog premijera i prvog ministra Walesa.
- Najveći nalazi IR: Kavkaz `06.05.70` i `06.02.71` imaju ukrajinske nazive na azerbajdžanskom popisu, `01.06.220` samo 3 odgovora; Balkan (JIE) `07.04.70` grčke i bugarske nazive u rumunjskom popisu; liga Simplon ima u tekstu pitanja „zemlje Simplona“ (do 3. 1. ispravljena 3 pitanja).
- Liga Simplon: preostalih 37 pitanja (4 u ed_03, 33 u ed_04) više ne spominje „zemlje Simplona“, nego šest zemalja (Turska, Njemačka, Austrija, Francuska, Belgija, Nizozemska) ili nijednu ako mjesto nije bitno; `14.05.EE01` bez hrvatske riječi. 186 tekstova, SQL `20261229190000_simplon_tekst.sql`; 21 dan ponovno složen (`20261229191000_simplon_dani.sql`); radna mapa `B_App/content/izdanja/ed_04/ir/simplon_tekst_29_12/`. Popisi odgovora nisu mijenjani, prijevode nisu gledali izvorni govornici.
- **Dani 4. 1. – 5. 2. 2027., brza provjera i dopuna (29. 12., u bazi):**
  - 604 nacionalna pitanja s manje od 10 odgovora: 8.865 novih odgovora (10.492 teksta), 115 krivih starih ugašeno. Sada ih 531 ima 10 i više; 57 ima 6–9, a 16 najviše 5 (stvarno zatvorene liste: zračne luke, premijeri, domaće pasmine). Pitanja čije su granice isključivale očite točne odgovore preformulirana su (npr. `07.05.RO01`, `04.05.SK01`, `19.06.BE01`, `03.01.IE02`). Put: Sonnet piše → drugi Sonnet provjerava → Claude spaja.
  - Tekstovi pitanja, sve lige i jezici (53.180): 47 na krivom jeziku i 91 s pomiješanim pismom ispravljeni; 2.824 granice bile su u uglatim zagradama koje igrač vidi, zagrade maknute.
  - Nazivi odgovora: 4.554 ispravljena (pomiješano pismo ili latinica u bg, el, mk, uk, hy, ka); stari latinični naziv ostaje kao dodatni zapis.
  - SQL `20261229200000_liste_604`, `201000_tekst_i_pismo`, `202000_kurz_604`, `203000_zagrade_ostatak`, `204000_dani_604` u `Done/`; radna mapa `B_App/content/izdanja/ed_04/nac/dopuna_604/`. Složeno 979 dana. Provjera svih 3.496 dana od 30. 12. do 5. 2. (27.968 pitanja): 0 praznih, 0 razlika prema katalogu, 0 zagrada.
  - **Nije pregledano:** sadržaj nacionalnih popisa koji su već imali 10 i više odgovora te IR i KO od 4. 1.. Sve je iz znanja modela, bez weba.
  - Švicarska (KO, ed_03): od 435 naziva bez francuskog, talijanskog ili njemačkog zapisa 388 ne nedostaje, jer isti naziv već nosi drugi odgovor istog pitanja; upisano je preostalih 47 (`20261229210000_ch_prijevodi`, radna mapa `B_App/content/izdanja/ed_03/ko/ch_prijevodi_29_12/`).
  - `18.03.190` (IR-JIE, 15. 1.) prošireno sa stadiona s imenom tvrtke na sve nogometne stadione pet zemalja: 56 odgovora umjesto 5 (`20261229211000_stadioni_jie`). Nakon toga ponovno složeno 57 dana (`213000_dani_ch_jie`).
- **Školska lektira i pjesme, sve lige (29. 12., u bazi i u danima):**
  - Povod: njemačko pitanje dana `24.03.DE01` imalo je samo 48 odgovora, sada 538 (dopunjen i današnji dan). Odluka Krešimira: škola = od 1. razreda osnovne do kraja gimnazije, vrijede sva djela iz nastave materinjeg jezika, domaći i strani autori.
  - 66 pitanja (nacionalna lektira i školski pisci, `24.03.71` za V4 na pet jezika, AU02, SV03): 13.122 nova odgovora, novi tekst i granice pitanja. Pitanja o lektiri imaju 112–538 odgovora. Izmišljeni i dvostruki stari odgovori ugašeni, imena autora maknuta iz aliasa.
  - 20 pitanja o pjesmama koje se „uče napamet“ sada traži **poznatu** pjesmu ili pjesmicu: 2.209 novih odgovora, 72–279 po zemlji; isto i tekst hrvatskog `15.01.HR05`.
  - Tri pitanja imala su ostatke hrvatskog u tekstu (`21.01.IS01`, `03.01.LT02`, `11.04.70` sq), ispravljeno.
  - SQL `20261229220000_lektira_*`, `222000…222002_kurz`, `223000_dani_lektira` (41 dan), `240000_pjesme_*`, `241000…241500`, `242000_dani_pjesme` (20 dana), `243000_hr_poznate_pjesme` u `Done/`; radne mape `B_App/content/izdanja/ed_03/nac/lektira_29_12/` i `pjesme_29_12/`. Kontrola svih dana do 5. 2.: 0 praznih, 0 razlika prema katalogu, 0 zagrada.
  - **Nesigurno:** popisi su iz znanja modela i drugog čitanja, bez službenih popisa lektire i bez izvornih govornika. Najslabije: Gruzija, Armenija, Azerbajdžan, stari finski odgovori (`24.03.FI01`), latvijske i danske pjesme.
  - Knjige kosovskih pisaca `24.03.XK01` 11 → 171 i paragvajske knjige `24.03.PY02` 12 → 241 (svaki popis pročitao drugi agent; na webu potvrđeno oko 130 kosovskih i oko 100 paragvajskih naslova, ostalo je iz znanja). SQL `20261229250000_knjige_*`, `251000_kurz_knjige`, `252000_dani_knjige`; 6. 1. i 8. 1. ponovno složeni. Radna mapa `B_App/content/izdanja/ed_03/nac/knjige_xk_py_29_12/`.
  - Ostaci obrade u nazivima i dodatnim zapisima (`volleyball → ვოლეიბოლი`, alias `familiarity 4 -> Toby`) očišćeni: 35 zapisa, SQL `20261229260000_ostaci_obrade`, `261000_kurz_ostaci`, `262000_dani_ostaci` (23 dana). Oko 25.700 zapisa ima dodatni zapis „-“; igra ga preskače (`erkennen.ts`), pa ostaju. Gruzijski naziv za povlačenje konopa (`19.01.30_019`) nije potvrđen.
  - **Otvorena pitanja s prekratkim popisom, 30. 12. – 3. 1.** (kontrola KO, IR, nacionalne): KO u redu; 166 jako kratkih pitanja dopunjeno s 13.639 odgovora (agenti pišu, drugi agenti provjeravaju; dio provjeren samo iz znanja), krivi odgovori ugašeni, 6 tekstova s hrvatskim riječima ispravljeno. Poljske pasmine ostaju na 6 (toliko ih je), mađarskim vjetrovima proširena je granica na vjetrove s mađarskim imenom. SQL `2026123010–1330*`, svi dani ponovno složeni, nijedan zaključan; do 5. 2. 0 praznih i 0 razlika prema katalogu. Radna mapa `B_App/content/izdanja/ed_03/nac/dopuna_A_30_12/`.
  - **Otvoreno:** ≈ 520 umjereno kratkih pitanja istih dana (`ed_03/nac/kontrola_30_12/`), dani od 4. 1. nisu tako pregledani.
  - **Srpski i crnogorski tekstovi (30. 12.):** pregledana sva 1.434 pitanja i granice na srpskom (Srbija, Crna Gora, Balkan; ed_03 i ed_04), ispravljen 181 (hrvatske riječi, pomiješana ekavica i ijekavica), 77 dana do 5. 2. ponovno složeno, 0 zaključanih. Skripta i stanje prije: `ed_03/nac/srpski_30_12/`. Isti dan i **odgovori** (119.549 naziva pretraženo po riječima): 787 upisa u 277 pitanja, srpski naziv glavni, hrvatski ostaje alias; 21 dvojnik spojen (`aktiv=false`), 70 dana do 5. 2. ponovno složeno, 0 zaključanih. Popis: `odgovori_razlike.txt`, `spajanja.txt`. Vlastita imena i naslovi djela nisu dirani; Balkan ed_04 kratke oblike dobiva tek pri puštanju.

## Radi

- Vožnja dana Hrvatska i Interrail Balkan od početka do bilance, tipfeleri, istek vremena, postignuća, Učenje (stanica do kraja).
- Klasični duel (kreće za 0,4 s, 27. 12. je pucao) i Skretnica između Proba3 i Proba4: ista pitanja, točan rezultat, ocjena, red čekanja, prihvaćanje ne troši kartu.
- Lige, Putnik, Statistika, Duel; početna stranica u 18 zemalja; javne stranice svih 62 otvorene zemlje, naslovi i jezici; nijedan tekst sučelja ne nedostaje na 39 jezika; UK zatvoren.

## Nije pregledano

- Izazov prijatelja poveznicom: duel je odigran i čeka, ali poveznica nije otvorena na drugom računu.
- Vožnja zajedničke igre (Europe), plaćanje, prijava putem Googlea i Applea, stvaran mobitel, mjerenje brzine i pristupačnosti.
- Odbijanje kvačice viđeno je samo u ugrađenom pregledniku; koliko igrača ga stvarno dobije nije poznato.

## Podaci nastali pregledom

- Proba3: vožnja Hrvatska 28. 12., Učenje hr → de stanica 1, klasični duel 13 : 10 i Skretnica 9 : 10 protiv Proba4.
- Proba4: vožnja Balkan 28. 12. (Prizren → Ogulin, 607 km), otvoren duel Skretnica (5 točnih) koji čeka protivnika, „moje igre“ promijenjene obilaskom zemalja.

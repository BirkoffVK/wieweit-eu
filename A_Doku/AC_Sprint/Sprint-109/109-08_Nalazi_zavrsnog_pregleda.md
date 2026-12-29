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
- Radna mapa: `B_App/content/izdanja/ed_03/nac/dopuna_kratkih/` (UPUTA, PROVJERA, izlaz, provjera, spoji.mjs). SQL: `20261228340000_109_08_c3_kratke_liste_001…008` u `Done/`. Već objavljeni dani ostaju kakvi jesu.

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

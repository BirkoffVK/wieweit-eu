# Sprint 72 – ponovljeni UI/UX pregled: admin.wieweit.com (8. 12. 2026.)

Pregled admina nakon što su izmjene Sprinta 72 (72-09 … 72-12) izgrađene i objavljene.
Pregled igre (test.wieweit.com) je u [72_Ponovljeni_pregled_test_2026-12-08.md](72_Ponovljeni_pregled_test_2026-12-08.md).

- **Što je pregledano:** svih 18 stranica admina (Danas, Sadržaj × 6, Editor, Igrači × 2, Prijevod × 4, Rad × 5, Pomoć) na **PC širini (1280 × 800)** na **hrvatskom**, glavne stranice na **njemačkom** radi usporedbe prijevoda, te glavne stranice na **mobitelu (375 × 812)** na hrvatskom.
- **Samo gledanje:** ništa nije spremljeno, obrisano, objavljeno ni generirano. Otvoreni su jedno pitanje u Editoru, jedno pitanje u Odgovorima dana i kartica jednog testnog igrača („Weichendachs“).
- **Snimke:** 54 snimke u mapi [`snimke/`](snimke/), imena počinju s `admin-`. PC snimke su umanjene (1280 px prikazano na 800 px).
- **Bez snimke:** Rad › Testni podaci – obrazac prikazuje privatnu e-adresu; opisan je samo tekstom.

---

## 1. Sažetak

**Opći dojam:** admin je uredan i dosljedan – šest područja lijevo (na mobitelu dolje), kartice podstranica na vrhu, ⓘ uz svaki naslov. Izmjene Sprinta 72 su vidljive: Editor više nema gumb „Spremi“ u svakom retku, AI blok u Odgovorima se sklapa, zaglavlje na mobitelu je u jednom redu, nazivi i putanje su na jeziku sučelja. Prijevod de ↔ hr se poklapa na svim uspoređenim stranicama.

**Najvažnije što još nije dobro:**

| # | Nalaz | Gdje |
|---|---|---|
| 1 | **Značka „994“ i poruka „Nema ništa za provjeru 🎉“ na istom ekranu.** Danas kaže „Čeka te: 994 – Provjeri odgovore“, klik vodi na stranicu koja kaže da nema ničega (filtar „Otvoreno · od 07.12.2026“ je mali gumb desno). | Danas, Sadržaj › Odgovori |
| 2 | **Opasni gumbi nisu označeni kao opasni.** „Zamijeni buduće pakete“ (briše pakete) je glavni žuti gumb; „Obriši dane …“, „Izbriši račun …“, „Blokiraj“ izgledaju kao obični sporedni gumbi. | Plan igre, Igrači |
| 3 | **Stari pojam „Bundesliga“** (i „Regio lige“) i dalje u adminu: skupina paketa u AI provjeri, tablica zauzetosti i zakupa, tekst pravila o voznim kartama. | Odgovori, Partneri, Pravila |
| 4 | **Stranice se učitavaju 5–10 s** uz samo „Učitava se …“: Pitanja, Editor (popis), Brojevi. | Sadržaj, Editor, Rad |
| 5 | **„Pojedinačno“ i dalje ima engleski naziv jezika** „Croatian (hr-HR, Croatia)“, dok Batch ispravno piše „hrvatski (Hrvatska) (hr-HR)“. | Prijevod › Pojedinačno |
| 6 | **Kvačice stoje iznad svog natpisa**, centrirane (izdanja ed_01 / ed_02, „odobreno“, „Iznova složi …“). | Plan igre, Editor |
| 7 | **Kartica igrača: tablica „Zadnje vožnje“ je odrezana** na pola retka, bez klizača. | Igrači |
| 8 | **Editor na mobitelu:** otvoreno pitanje je ispod cijelog filtra (cijeli prvi zaslon), a tablica odgovora pokazuje samo šifru, naziv i početak aliasa – učestalost i „Isključi“ su izvan zaslona. | Editor, mobitel |

Svi nalazi po prioritetu su u poglavlju 8.

---

## 2. Što iz Sprinta 72 radi (72-09 … 72-12)

| Izmjena | Stanje |
|---|---|
| **72-09** Editor PC: pitanje lijevo i najšire, stupci se ne lome | ✅ |
| Tablica odgovora: nema „Spremi“ u retku, „Isključi“ stane cijeli | ✅ |
| Adresa pitanja `?frage=01:01.01.04` – izravna poveznica radi | ✅ |
| Jedan gumb „Spremi izmjene (n)“ i žuto označeni reci | ⚪ nije provjereno (tražilo bi izmjenu podataka) |
| Mobitel: popis pitanja kao kartice | ⚪ popis na mobitelu nije snimljen (otvoreno je pitanje izravno) |
| Mobitel: polja filtra pune širine | ✅ |
| **72-10** AI blok se sklapa („Sklopi“) | ✅ |
| Paketi „Pitanja 1–2 · 3–4 · 5–6 · 7–8“ | ✅ |
| Brojač „1 od 59 · ukupno otvoreno 994 · od …“ | ⚠️ kad filtar ne vrati ništa, redak se ne vidi – ostaje samo „Nema ništa za provjeru“ uz značku 994 |
| **72-11** Putanje na hrvatskom („Sadržaj › Pitanja“, „Sadržaj › Plan igre“) | ✅ |
| Jedan pojam „AI“ („AI provjera“, „AI pomoć“); „Važenje (K1)“, „Vrsta odgovora (K2)“ | ✅ |
| „Lige prijatelja“ u Testnim podacima | ✅ |
| Nazivi jezika na jeziku sučelja – Batch, Jezici u igri, Pitanja | ✅ |
| Nazivi jezika na jeziku sučelja – Pojedinačno | ❌ i dalje „Croatian (hr-HR, Croatia)“ |
| Nazivi kolodvora umjesto šifri u Zalihi („Magdeburg · Saarbrücken“) | ✅ |
| Pomoć: „Šest područja“ | ✅ |
| **72-12** Zaglavlje na mobitelu u jednom redu (logo · ? · ☰) | ✅ |
| Rad ima vlastitu ikonu (ključ) | ✅ |
| Poveznice u boji sustava (Pomoć, Imena i lige) | ✅ |
| Polja za datum i izbornici u istom stilu | ✅ |
| „Izbor foldera traži Chrome ili Edge“ kao neutralna obavijest | ✅ |
| Partneri: zamrznut prvi stupac | ⚪ nije provjereno (nisam pomicao tablicu vodoravno) |

---

## 3. PC širina · hrvatski

### 3.1 Danas

<img src="snimke/admin-hr-pc-01-danas.jpg" width="700">

**Dobro:** na prvi pogled stanje sustava (zelena točka, „Noćni poslovi izvršeni · Raspored igre do 7. siječnja“), jedan zadatak koji čeka i četiri današnja broja. Zadatak je poveznica na pravo mjesto.

**Nije dobro:**
- „994 Provjeri odgovore · 0 sa sigurnim prijedlogom“ vodi na stranicu koja kaže „Nema ništa za provjeru“ (vidi 3.2).
- Puno praznog prostora ispod; ovdje bi stali i „Raspored dostaje još 30 dana“ i „Slobodni paketi: 18 dana“ iz Zalihe – to su jedina dva roka koja admin stvarno mora pratiti.
- Naslov kartice preglednika pri svakom učitavanju nakratko pokaže njemački „WieWeit? – Quiz · Admin“, pa tek onda hrvatski.

### 3.2 Sadržaj › Odgovori

<img src="snimke/admin-hr-pc-02-odgovori.jpg" width="700">

**Dobro:** AI provjera objašnjena u tri koraka; paketi imaju različite nazive i broj otvorenih; blok se može sklopiti; „Primijeni“ je onemogućen dok nema teksta.

**Nije dobro:**
- **Značka 994 ↔ „Nema ništa za provjeru. 🎉“** Razlog je filtar „Otvoreno · od 07.12.2026“, koji je mali gumb desno. Poruka bi trebala glasiti npr. „Nema novih od 07. 12. · ukupno otvoreno 994 – prikaži sve“.
- Skupina paketa zove se „Bundesliga“.
- Tri koraka upute u jednom odlomku teksta; čitljivije kao tri retka.
- Zbroj paketa je 237 + 250 + 255 + 252 = 994 – dobro se slaže, ali to nigdje ne piše.

### 3.3 Sadržaj › Odgovori dana

| | |
|---|---|
| <img src="snimke/admin-hr-pc-03-odgovori-dana.jpg" width="420"> | <img src="snimke/admin-hr-pc-04-odgovori-dana-otvoreno.jpg" width="420"> |
| Popis pitanja dana | Otvoreno pitanje |

**Dobro:** osam pitanja dana s brojem vožnji, odgovora na popisu, nepriznatih i praznih; otvoreno pitanje pokazuje sve odgovore s brojem, udjelom i rijetkošću; filtar po danu i jeziku putnika.

**Nije dobro:**
- Gramatika brojeva: **„1 službenih vožnji“**, **„2 vožnji“** (treba „1 službena vožnja“, „2 vožnje“).
- Šifra (`kat_dede_e01_01_01_04`) i brojevi u istom sivom retku – broj nepriznatih, koji je jedini zanimljiv, ne ističe se (npr. pitanje 5 ima „1 nepriznato“).
- Otvorena tablica ima vlastiti mali klizač unutar kartice; odgovori s brojem 0 prikazani su istom težinom kao oni koji su danas dani.

### 3.4 Sadržaj › Pitanja

<img src="snimke/admin-hr-pc-05-pitanja.jpg" width="700">

**Dobro:** tri glavna broja na vrhu; kartice jezika (Njemački · master / Engleski / Hrvatski); tablica po grupi s težinom.

**Nije dobro:**
- **Učitavanje ~6–10 s** uz samo „Učitava se …“.
- „Lernen: riječi“ – modul se u igri na hrvatskom zove „Učenje“.
- Stupac „Nikad igrana“ jednak je stupcu „Aktivna“ u gotovo svim redcima (81.610 od 81.622) – trenutno ne nosi informaciju.
- Nazivi grupa su njemački, a područja hrvatska („01 Deutsche Städte & Regionen · Geografija“) – prihvatljivo (master je njemački), ali mješavina u istom retku.

### 3.5 Sadržaj › Plan igre

| | |
|---|---|
| <img src="snimke/admin-hr-pc-06-plan-igre.jpg" width="420"> | <img src="snimke/admin-hr-pc-07-plan-igre-dno.jpg" width="420"> |
| Vrh | Dno |

**Dobro:** tri pločice stanja („U redu“, „Rute do 05. 12. 2027.“, „Slobodni paketi 18“) i zelena poruka „Plan igre je potpun – nema posla“; svaka radnja ima rečenicu objašnjenja; brisanje dana je na dnu s upozorenjem „Nepovratno“.

**Nije dobro:**
- **„Zamijeni buduće pakete“ je glavni žuti gumb**, a po opisu „briše sve ostale“ pakete. Uz zelenu poruku „nema posla“ najistaknutiji gumb na stranici ne bi smio biti onaj koji briše.
- **„Obriši dane …“** (nepovratno) izgleda kao običan sporedni gumb, nije crven.
- **Kvačice izdanja stoje iznad natpisa**, centrirane („☐ / ed_01 (1.497 pitanja)“), odvojene od izbornika ciljne skupine.
- Ciljna skupina kaže „1.665 pitanja“, izdanja 1.497 + 168 = 1.665, a označeno je samo ed_02 (168) – pločica ipak kaže „1.665 pitanja skupine“. Nije jasno iz koliko se pitanja paketi stvarno slažu.
- „Obriši“ ovdje, „Izbriši račun“ u Igračima.

### 3.6 Sadržaj › Zaliha

| | |
|---|---|
| <img src="snimke/admin-hr-pc-08-zaliha.jpg" width="420"> | <img src="snimke/admin-hr-pc-09-zaliha-dno.jpg" width="420"> |
| Vrh | Dno |

**Dobro:** najjasnija stranica admina – „Raspored dostaje još 30 dana“, „Slobodni paketi 18 dana“, „81.622 pitanja za duel“; sljedeći dani s pravim nazivima kolodvora; putanje na hrvatskom.

**Nije dobro:**
- Težina se ovdje zove „lako / srednje / teško“, u Editoru „lagano / srednje / teško“.
- Naslov kartice „WieWeit?“ – bez objašnjenja da je to naziv igre.
- 18 dana paketa je manje od 30 dana rasporeda – to je upozorenje, a prikazano je istom bojom kao ostalo.

### 3.7 Sadržaj › Mreža

| | |
|---|---|
| <img src="snimke/admin-hr-pc-10-mreza.jpg" width="420"> | <img src="snimke/admin-hr-pc-11-mreza-kolodvori.jpg" width="420"> |
| Postavke igre | Kolodvori |

**Dobro:** napomena na vrhu kaže kada promjena djeluje; tablica kolodvora s vrstom, regijom, kvačicama i brojem veza; pretraga.

**Nije dobro:**
- Vrlo duga stranica: postavke igre, pa kolodvori, sve u jednom nizu – bez sadržaja ili sidara.
- Polja postavki su u retku desno, daleko od natpisa lijevo (na 1280 px oko 400 px praznine).
- „deploya Workera“, „builda igre“ – žargon; u redu za jednog admina, ali nije jezik ostatka sučelja.

### 3.8 Editor

| | |
|---|---|
| <img src="snimke/admin-hr-pc-12-editor-popis.jpg" width="420"> | <img src="snimke/admin-hr-pc-13-editor-pitanje.jpg" width="420"> |
| Popis pitanja | Otvoreno pitanje |
| <img src="snimke/admin-hr-pc-14-editor-odgovori.jpg" width="420"> | <img src="snimke/admin-hr-pc-15-editor-odgovori2.jpg" width="420"> |
| AI pomoć i odgovori | Tablica odgovora |

**Dobro:** popis je čitljiv – pitanje lijevo i najšire, brojevi desno, ništa se ne lomi; otvoreno pitanje ima tri pločice (odgovori, bez učestalosti, težina), „Natrag na popis“ i šifru u adresi; u tablici odgovora „Isključi“ stane; legenda razina (A–F) objašnjena je iznad tablice; izvor svakog odgovora („wiki“, „claude“) je vidljiv.

**Nije dobro:**
- **Popis se učitava ~9 s.**
- Filtar ostaje iznad otvorenog pitanja i zauzima trećinu zaslona; kad je pitanje otvoreno, filtar nije potreban.
- **Polje naziva je preusko**: „Rüsselsheim am Main“, „Hattersheim am Main“ odrezani, iako je desno od aliasa prazan prostor.
- Stupac „Razina“ pokazuje „–“ u svakom retku, a učestalost je broj – nije jasno čemu služi izbornik kad je broj upisan.
- „Isključi“ u svakom retku djeluje odmah (nisam kliknuo) – nema oznake hoće li tražiti potvrdu.
- Kvačica „odobreno (smije u pakete)“ je iznad svog natpisa.
- Zaglavlja „bez učestalosti“ i „isključeni“ malim slovom, ostala velikim.

### 3.9 Igrači

| | |
|---|---|
| <img src="snimke/admin-hr-pc-16-igraci-trazi.jpg" width="420"> | <img src="snimke/admin-hr-pc-17-igrac-kartica.jpg" width="420"> |
| Pretraga | Kartica igrača |
| <img src="snimke/admin-hr-pc-18-igrac-voznje.jpg" width="420"> | <img src="snimke/admin-hr-pc-19-igrac-radnje.jpg" width="420"> |
| Lige i zadnje vožnje | Radnje |
| <img src="snimke/admin-hr-pc-20-imena-lige.jpg" width="420"> | |
| Imena i lige | |

**Dobro:** jedno polje za nadimak, broj gosta, e-poštu ili ID; kartica igrača ima četiri pločice i sve podatke u jednom stupcu; radnje su poredane od bezazlenih (vozne karte) do konačnih (brisanje računa) i svaka ima objašnjenje; „Admin radnje za ovog igrača“ kao dnevnik; „Imena i lige“ s vlasnikom kao poveznicom.

**Nije dobro:**
- **Tablica „Zadnje vožnje“ je odrezana** – zadnji redak se vidi napola i nema klizača.
- **„Izbriši račun …“ i „Blokiraj“ nisu crveni** – izgledaju kao „Osvježi“.
- Stupac „Liga“ pokazuje „de“ – to je jezik / ciljna skupina, ne liga.
- „6 duela · 2 P · 1 N · 3 I“ – kratice bez objašnjenja.
- „Zavičaj“ ovdje, „Matični kolodvor“ u igri.
- Prazna stranica pretrage: samo polje. Ovdje bi stali zadnji prijavljeni ili zadnje pregledani igrači.
- U „Imena i lige“ gumb „Preimenuj“ u svakom retku – popis od 20 istih gumba.

### 3.10 Prijevod

| | |
|---|---|
| <img src="snimke/admin-hr-pc-21-prijevod-batch.jpg" width="420"> | <img src="snimke/admin-hr-pc-22-prijevod-pojedinacno.jpg" width="420"> |
| Batch | Pojedinačno |
| <img src="snimke/admin-hr-pc-23-prijevod-sucelje.jpg" width="420"> | <img src="snimke/admin-hr-pc-24-jezici-u-igri.jpg" width="420"> |
| Sučelje | Jezici u igri |

**Dobro:** Batch je podijeljen na numerirane korake („1. Izvoz paketa“, „2. Učitavanje rezultata“); „Izbor foldera traži Chrome ili Edge“ je neutralna obavijest; Pojedinačno pokazuje postotak po vrsti sadržaja; Sučelje pokazuje ključ, njemački izvornik i polje prijevoda, s brojačem „prevedeno 1.510 od 1.510 · zastarjelo 0 · od AI-ja 63“; Jezici u igri imaju sve jezike s postotkom po vrsti i kvačicom „U izborniku“.

**Nije dobro:**
- **Pojedinačno: „Croatian (hr-HR, Croatia)“** – engleski naziv; Batch na istoj temi piše „hrvatski (Hrvatska) (hr-HR)“.
- **Pojedinačno: „100 %“ uz „prevedeno 136.208 od 136.294“** – nedostaje 86; zaokruživanje skriva ostatak. Treba „99,9 %“ ili „nedostaje 86“.
- Batch: „Model ChatGPT: luna“ i „Model Claude: claude-haiku-5-5“ su slobodna tekstna polja – lako je upisati pogrešno.
- Batch: polja veličine paketa stoje ispod kvačica bez vlastitog natpisa; „Sučelje admina“ se na 1280 px jedva smjesti u red (na njemačkom prelazi u drugi red).
- Sučelje: polje prijevoda zauzima samo lijevih 65 % širine; nema vidljivog gumba „Spremi“ dok se ne počne pisati (nije provjereno kako se sprema).
- Jezici u igri: **„Uspjesi“** – u igri se zovu „Postignuća“. Njemačke varijante imaju „Uspjesi 0 %“, a engleske „Duel 0 %“ uz „Odgovori Kataloga 98 %“ – nule nisu objašnjene (izvornik? nije prevedeno?).
- Kvačice u tablici su sitne (meta za klik ~13 px).

### 3.11 Rad › Partneri

| | |
|---|---|
| <img src="snimke/admin-hr-pc-25-partneri.jpg" width="420"> | <img src="snimke/admin-hr-pc-26-partneri-zakupi.jpg" width="420"> |
| Zauzetost po tjednima | Zakupi |

**Dobro:** zauzetost po tjednima u jednoj tablici, zauzeta polja obojena i s imenom partnera; „+“ u slobodnom polju; zakupi ispod s ugovorom i stanjem; izvoz u PDF i CSV.

**Nije dobro:**
- **Obje tablice imaju vodoravni klizač već na 1280 px**, iako bi 12 tjedana stalo uz uže stupce.
- Skupina „Bundesliga“; stupac „Liga: Bundesliga“ u zakupima.
- „pješice“ malim slovom, ostala vozila velikim („Bicikl“, „Autobus“ …).
- Polje „Standardni CPM“ je prazno uz gumb „Spremi“ – ne vidi se trenutna vrijednost.
- „Kontakti/tje“ – zaglavlje odrezano.

### 3.12 Rad › Brojevi

| | |
|---|---|
| <img src="snimke/admin-hr-pc-27-brojevi.jpg" width="420"> | <img src="snimke/admin-hr-pc-28-brojevi-tijek.jpg" width="420"> |
| Pločice | Tijek po danu |

**Dobro:** brzi rasponi (7 / 30 / 90 dana, od početka); petnaest pločica s podnaslovom što broj znači; redak „Dnevno stanje izračunato: … · danas uživo“; tablica po danu; izvoz u CSV i PDF.

**Nije dobro:**
- **„Ukupno igrača 307“ i odmah do toga „Novi u razdoblju 352“** – novih je više nego ukupno. Brojevi mjere različito (vjerojatno gosti / testni podaci), ali to nigdje ne piše.
- „WAU“, „MAU“, „Ljepljivost“ – kratice i doslovan prijevod; razumljivo tek uz podnaslov.
- „Povratak nakon 30 dana: – · od 0 novih“ – prazna pločica; bolje „još nema podataka“.
- Pločice s naslovom u dva reda („Povratak nakon 7 dana“) više su od susjednih, pa red nije poravnat.
- Tablica „Tijek“ ima 13 stupaca brojeva bez razdjelnika tisućica u zaglavlju i bez isticanja današnjeg (nepotpunog) dana.

### 3.13 Rad › Pravila

| | |
|---|---|
| <img src="snimke/admin-hr-pc-29-pravila.jpg" width="420"> | <img src="snimke/admin-hr-pc-30-pravila-vozila.jpg" width="420"> |
| Pravila igre | Vozila i vozne karte |

**Dobro:** svako pravilo je rečenica s jedinicom i primjerom („0,015 = 1,5 % trase“); uz vozne karte piše zadana vrijednost; vozila s ikonom, pragom rijetkosti, km i bojom u jednoj tablici; „promijenjeno 04. 12. 11:34“ uz naslov.

**Nije dobro:**
- Vrlo duga stranica s desecima polja; gumb za spremanje nije vidljiv dok se ne dođe do kraja odjeljka (nije provjereno gdje je).
- **„Bundesliga + danas otvorene Regio lige“** u tekstu pravila o voznim kartama.
- Nazivi vozila su njemački („zu Fuß“, „Fahrrad“) uz tehničku šifru – ispravno (master), ali bez napomene da se prijevod uređuje u Prijevod › Sučelje.
- „Cilj: duljina trase (km) = 1000“, a Mreža kaže „Trasa dana: najmanje 700, najviše 1000“ – dva mjesta za srodne brojeve.

### 3.14 Rad › Sustav

| | |
|---|---|
| <img src="snimke/admin-hr-pc-31-sustav.jpg" width="420"> | <img src="snimke/admin-hr-pc-32-sustav-dno.jpg" width="420"> |
| Baza podataka | Poslovi, greške, ključevi |

**Dobro:** veličina baze, red preračuna i greške brojanja u tri pločice; najveće tablice; raspored poslova sa zadnjim izvođenjem i trajanjem; noćni prolazi; „Nema grešaka“; ključevi servera bez prikaza vrijednosti; „Stanje: 08. 12. 12:29 · Osvježi“.

**Nije dobro:**
- Stanje poslova je engleski **„succeeded“** u svakom retku; bolje zelena kvačica / „uspjelo“.
- Raspored u cron zapisu („20 23 * * *“) – nečitljivo; dovoljno „svaki dan u 00:20“.
- 824 MB bez ikakve granice (koliko je dopušteno na planu baze?) – broj bez mjerila.

### 3.15 Rad › Testni podaci *(bez snimke)*

**Dobro:** tri pločice (300 testnih igrača, 3.844 vožnje, 20 liga prijatelja); obrazac „Stvori testne podatke“ s razumnim zadanim vrijednostima; brisanje je u zasebnoj kartici ispod s objašnjenjem što se briše.

**Nije dobro:**
- „Stvori testne podatke“ je glavni žuti gumb i djeluje na živu bazu – bez potvrde (nije kliknuto).
- Privatna e-adresa testnog računa stalno je vidljiva u obrascu.
- Na proizvodnom adminu ova kartica ne bi smjela postojati ili bi trebala biti jasno označena „samo test“.

### 3.16 Pomoć

<img src="snimke/admin-hr-pc-33-pomoc.jpg" width="700">

**Dobro:** šest područja, svako u jednoj rečenici i s poveznicom; uvodna rečenica kaže gdje je navigacija na mobitelu i na računalu.

**Nije dobro:** „Svaka izmjena je u dnevniku“ (Editor) i „sustav i zapisnik“ (Rad) – dva naziva za isto (njem. „Protokoll“).

---

## 4. PC širina · njemački

| | |
|---|---|
| <img src="snimke/admin-de-pc-01-heute.jpg" width="420"> | <img src="snimke/admin-de-pc-02-antworten.jpg" width="420"> |
| Heute | Inhalte › Antworten |
| <img src="snimke/admin-de-pc-03-spielplan.jpg" width="420"> | <img src="snimke/admin-de-pc-04-bestand.jpg" width="420"> |
| Spielplan | Bestand |
| <img src="snimke/admin-de-pc-05-zahlen.jpg" width="420"> | <img src="snimke/admin-de-pc-06-system.jpg" width="420"> |
| Zahlen | System |
| <img src="snimke/admin-de-pc-07-uebersetzung.jpg" width="420"> | <img src="snimke/admin-de-pc-08-hilfe.jpg" width="420"> |
| Übersetzung › Batch | Hilfe |

**Dobro:** promjena jezika u zaglavlju odmah mijenja cijelo sučelje i naslov kartice; izgled je isti kao na hrvatskom; nazivi jezika su na njemačkom („Kroatisch (Kroatien) (hr-HR)“).

**Nije dobro:** isti nalazi kao na hrvatskom (994 ↔ „Nichts zu prüfen“, „Bundesliga“, kvačice iznad natpisa, „Spieler gesamt 307 / Neue im Zeitraum 352“). U Batchu „Oberfläche Admin“ pada u drugi red s vlastitim poljem – red kvačica nije poravnat.

---

## 5. Mobitel · hrvatski

| | | | |
|---|---|---|---|
| <img src="snimke/admin-hr-mob-01-danas.jpg" width="170"> | <img src="snimke/admin-hr-mob-13-izbornik.jpg" width="170"> | <img src="snimke/admin-hr-mob-02-odgovori.jpg" width="170"> | <img src="snimke/admin-hr-mob-03-odgovori-dana.jpg" width="170"> |
| Danas | Izbornik ☰ | Odgovori | Odgovori dana |
| <img src="snimke/admin-hr-mob-04-plan-igre.jpg" width="170"> | <img src="snimke/admin-hr-mob-05-mreza.jpg" width="170"> | <img src="snimke/admin-hr-mob-06-editor.jpg" width="170"> | <img src="snimke/admin-hr-mob-07-editor-pitanje.jpg" width="170"> |
| Plan igre | Mreža | Editor | Editor – pitanje |
| <img src="snimke/admin-hr-mob-08-editor-odgovori.jpg" width="170"> | <img src="snimke/admin-hr-mob-09-brojevi.jpg" width="170"> | <img src="snimke/admin-hr-mob-10-partneri.jpg" width="170"> | <img src="snimke/admin-hr-mob-11-pravila.jpg" width="170"> |
| Editor – odgovori | Brojevi | Partneri | Pravila |
| <img src="snimke/admin-hr-mob-12-jezici.jpg" width="170"> | | | |
| Jezici u igri | | | |

**Dobro:**
- Zaglavlje u jednom redu (logo · ? · ☰); jezik, e-pošta i odjava iza ☰.
- Donja navigacija sa šest područja i značkom 994; aktivno područje u boji.
- Stranica nije šira od zaslona (provjereno: 375 / 375 px); filtri i polja su pune širine.
- „Danas“ na mobitelu je odličan – sve bitno na jednom zaslonu.
- Kartice podstranica lome se u dva reda, ali ostaju čitljive.

**Nije dobro:**
- **Editor:** otvoreno pitanje počinje tek ispod cijelog filtra (pet polja + gumb = cijeli prvi zaslon). Kad je pitanje otvoreno, filtar treba sklopiti.
- **Editor – odgovori:** tablica pokazuje šifru, naziv i pola aliasa; razina, učestalost, izvor i „Isključi“ su iza vodoravnog pomaka. Za mobitel: redak kao kartica (naziv + učestalost, ostalo na dodir).
- **Jezici u igri:** vide se tri stupca od osam; kvačica „U izborniku“ je skroz desno. Naziv jezika lomi se u četiri reda („austrijski / njemački / de-AT · / varijanta od / de-DE“).
- **Partneri:** od tablice zauzetosti vide se dva tjedna.
- **Kvačice iznad natpisa** (Plan igre: izdanja; Editor: „odobreno“) – na mobitelu izgleda kao da kvačica pripada retku iznad.
- **Odgovori dana:** „Dan“ i polje datuma, „Jezik putnika“ i izbornik zbijeni u redu bez razmaka; „1 službenih vožnji“.
- **Brojevi:** filtar zauzima cijeli prvi zaslon; prve brojke tek nakon pomicanja.
- „AI provjera · Deutsch (Deutschland)“ – naslov, oznaka jezika, ⓘ i „Sklopi“ lome se u četiri komada.
- „ć“ u naslovima („AI pomoć“) ispisan tanjim, zamjenskim fontom – isti nalaz kao u igri.
- Pomoć nema stavku u donjoj navigaciji (samo „?“ u zaglavlju) – u redu, ali Pomoć kaže „šest područja – na mobitelu dolje“, a „?“ je gore.

---

## 6. Prijevod: njemački ↔ hrvatski

**Zaključak:** na svim uspoređenim stranicama svaki njemački tekst ima hrvatski par istog značenja; nije ostao njemački tekst sučelja (osim namjerno njemačkog sadržaja: pitanja, nazivi grupa, nazivi vozila u masteru).

| Njemački | Hrvatski | Ocjena |
|---|---|---|
| Heute · Inhalte · Editor · Spieler · Übersetzung · Betrieb · Hilfe | Danas · Sadržaj · Editor · Igrači · Prijevod · Rad · Pomoć | ✅ |
| Sprache · Abmelden | Jezik · Odjava | ✅ |
| System läuft · Nachtjobs durchgelaufen · Spielplan bis 7. Januar | Sustav radi · Noćni poslovi izvršeni · Raspored igre do 7. siječnja | ✅ |
| Wartet auf dich · Antworten prüfen · Älteste · 0 mit sicherem Vorschlag | Čeka te · Provjeri odgovore · Najstariji · 0 sa sigurnim prijedlogom | ✅ |
| Heute bisher · Aktive Spieler · Fahrten · Duelle · Antworten | Danas dosad · Aktivni igrači · Vožnje · Dueli · Odgovori | ✅ |
| Antworten · Antworten des Tages · Fragen · Spielplan · Bestand · Netz | Odgovori · Odgovori dana · Pitanja · Plan igre · Zaliha · Mreža | ✅ |
| KI-Prüfung · Zuklappen · Eingaben pro Prompt · Anwenden | AI provjera · Sklopi · Unosa po promptu · Primijeni | ✅ |
| Für dich · Filter: Offen · ab … · Nichts zu prüfen | Za tebe · Filtar: Otvoreno · od … · Nema ništa za provjeru | ✅ |
| Spielplan & Generator · Paket-Einstellungen · Zielgruppe · Ausgaben für Pakete | Plan igre i generator · Postavke paketa · Ciljna skupina · Izdanja za pakete | ✅ |
| Prüfung des Spielplans: In Ordnung · Strecken bis · Freie Pakete | Provjera plana: U redu · Rute do · Slobodni paketi | ✅ |
| Künftige Pakete ersetzen · Neue Paketrunde | Zamijeni buduće pakete · Novi krug paketa | ✅ |
| Spielplan reicht noch 30 Tage · Die nächsten Tage · veröffentlicht | Raspored igre dostaje još 30 dana · Sljedeći dani · objavljeno | ✅ |
| Partner · Zahlen · Regeln · System · Testdaten | Partneri · Brojevi · Pravila · Sustav · Testni podaci | ✅ |
| Aktive heute · Spieler gesamt · Neue im Zeitraum · Rückkehr nach 1 Tag | Aktivni danas · Ukupno igrača · Novi u razdoblju · Povratak nakon 1 dana | ✅ |
| Klebrigkeit · Private Ligen · Abo aktiv | Ljepljivost · Privatne lige · Aktivna pretplata | ✅ (doslovno, ali dosljedno) |
| Datenbank · Größe gesamt · Neuberechnung wartet · Zählfehler · Größte Tabellen | Baza podataka · Ukupna veličina · Preračun čeka · Greške brojanja · Najveće tablice | ✅ |
| Batch · Einzeln · Oberfläche · Sprachen im Spiel | Batch · Pojedinačno · Sučelje · Jezici u igri | ✅ |
| Zielsprache · Zielordner wählen · Pakete exportieren · Ergebnisse einlesen | Ciljni jezik · Izaberi ciljni folder · Izvoz paketa · Učitavanje rezultata | ✅ |
| Sechs Bereiche – auf dem Handy unten, am Computer links | Šest područja – na mobitelu dolje, na računalu lijevo | ✅ |

**Što treba ispraviti u hrvatskom:**

| Sada | Problem | Prijedlog |
|---|---|---|
| „1 službenih vožnji“, „2 vožnji“ | oblik uz broj | „1 službena vožnja“, „2 vožnje“ (oblici za 1 / 2–4 / 5+) |
| „Croatian (hr-HR, Croatia)“ (Pojedinačno) | engleski | „hrvatski (Hrvatska) (hr-HR)“ kao u Batchu |
| „Uspjesi“ (Jezici u igri) | u igri „Postignuća“ | „Postignuća“ |
| „Lernen: riječi“ (Pitanja) | u igri „Učenje“ | „Učenje: riječi“ |
| „lagano“ (Editor) ↔ „lako“ (Zaliha, Pitanja) | dva naziva | svugdje „lako“ |
| „Obriši dane“ ↔ „Izbriši račun“ | dva glagola | svugdje „Izbriši“ |
| „dnevnik“ ↔ „zapisnik“ (Pomoć) | dva naziva za „Protokoll“ | jedan |
| „Zavičaj“ (Igrači) | u igri „Matični kolodvor“ | „Matični kolodvor“ |
| „pješice“ (Partneri) | malo slovo među velikima | „Pješice“ |
| „succeeded“ (Sustav) | engleski | „uspjelo“ / kvačica |
| „Bundesliga“, „Regio lige“ | stari pojmovi (oba jezika) | ukloniti / zamijeniti nazivom igre |
| naslov kartice pri učitavanju „WieWeit? – Quiz · Admin“ | njemački bljesne prije hrvatskog | zadani naslov bez jezika („WieWeit? · Admin“) |

---

## 7. Usporedba s pravilom „sve iz admina“

Stranice pokrivaju sve što igra koristi: pitanja i odgovori (Editor), plan i paketi (Plan igre), mreža i kolodvori (Mreža), pravila i vozila (Pravila), tekstovi sučelja i jezici (Prijevod), partneri, igrači. Iz samog sučelja ostaju nejasne dvije stvari:
- **Editor ima samo karticu „Katalog“** – pitanja duela i riječi Učenja ne vide se kao kartice za uređivanje.
- **Sučelje (Prijevod):** ne vidi se kako se sprema pojedini prijevod (gumb se vjerojatno pojavi tek pri izmjeni – nije provjereno).

---

## 8. Svi nalazi po prioritetu

### A – ispraviti

1. Značka 994 ↔ „Nema ništa za provjeru“ (Danas → Odgovori); poruka mora spomenuti filtar i ukupan broj.
2. Opasni gumbi: „Zamijeni buduće pakete“ kao glavni žuti; „Obriši dane …“, „Izbriši račun …“, „Blokiraj“ bez crvene boje.
3. „Bundesliga“ / „Regio lige“ u Odgovorima, Partnerima i Pravilima.
4. Pojedinačno: engleski naziv jezika; „100 %“ uz 136.208 od 136.294.
5. Kartica igrača: odrezana tablica „Zadnje vožnje“.
6. Brojevi: „Ukupno igrača 307“ ↔ „Novi u razdoblju 352“ bez objašnjenja.
7. Gramatika brojeva: „1 službenih vožnji“, „2 vožnji“.

### B – vidljivo, ne sprječava rad

8. Učitavanje 5–10 s: Pitanja, Editor, Brojevi.
9. Kvačice iznad natpisa (Plan igre, Editor).
10. Editor: filtar iznad otvorenog pitanja; preusko polje naziva; stupac „Razina“ uvijek „–“.
11. Editor na mobitelu: tablica odgovora izvan zaslona.
12. Partneri: vodoravni klizač na 1280 px; prazno polje CPM; „Kontakti/tje“ odrezano.
13. Jezici u igri: neobjašnjene nule; sitne kvačice; na mobitelu tri od osam stupaca.
14. Plan igre: nejasno iz koliko se pitanja paketi slažu (1.665 ↔ označeno 168).
15. Zaliha: 18 dana paketa < 30 dana rasporeda bez upozorenja; ta dva roka nisu na „Danas“.
16. Sustav: „succeeded“, cron zapis, veličina baze bez granice.
17. Testni podaci: glavni gumb djeluje na živu bazu; privatna e-adresa stalno vidljiva.

### C – sitnice

18. Nazivi iz tablice u poglavlju 6 (Uspjesi, Lernen, lagano / lako, Obriši / Izbriši, dnevnik / zapisnik, Zavičaj, pješice).
19. Naslov kartice preglednika bljesne na njemačkom.
20. „ć“ u tanjem fontu u naslovima (isti font kao u igri).
21. Igrači: „Liga: de“, „2 P · 1 N · 3 I“; prazna stranica pretrage; 20 gumba „Preimenuj“.
22. Brojevi: kratice WAU / MAU, „Ljepljivost“; neporavnate pločice; prazna pločica „–“.
23. Mreža i Pravila: vrlo duge stranice bez sadržaja; polja daleko od natpisa.
24. Batch: modeli kao slobodan tekst; polja bez natpisa; red kvačica se lomi.
25. Mobitel: zbijen filtar u Odgovorima dana; naslov „AI provjera“ u četiri komada; filtar Brojeva preko cijelog zaslona.

---

## 9. Što nije provjereno

- Sve što mijenja podatke: spremanje u Editoru („Spremi izmjene (n)“, žuto označeni reci), „Isključi“, odluke o odgovorima (kartica odgovora – filtar nije vratio nijedan), generiranje paketa i dana, novi zakup, vozne karte, blokada, brisanje, testni podaci, izvoz / učitavanje prijevoda.
- Izvozi (CSV, PDF, JSON) – preuzimanje datoteka.
- Partneri: zamrznut prvi stupac pri vodoravnom pomicanju.
- Editor na mobitelu: popis pitanja kao kartice.
- Engleski jezik admina; tamni način; čitač zaslona; pravi mobitel.
- Njemački na mobitelu (izgled je isti, razlikuju se samo duljine tekstova).

## 10. Tragovi

- Jezik admina vraćen je na hrvatski.
- U pretragu igrača upisan je „Weichendachs“ (testni igrač) – bez ikakve radnje nad njim.
- Ništa drugo nije promijenjeno.

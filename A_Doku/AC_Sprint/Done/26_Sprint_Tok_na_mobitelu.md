# 26 — Sprint: Tok vožnje i duela na mobitelu

> **Stanje:** ugrađen 24. 11. 2026 – čeka Kresimirov test na iPhoneu i Androidu (testna lista u odj. 9). Nova verzija od 23. 11. 2026; **stari broj: 26**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Igrač na mobitelu nakon odgovora ne smije skrolati: gumb za dalje uvijek vidljiv, karta manje zaklonjena, pitanje i polje stanu uz tipkovnicu.

**Opseg:** 13 nalaza (težina 4: 0 · 3: 3 · 2: 6 · 1: 4) · veličina: srednji.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **A4:** tipkanje je dopušteno već tijekom 5 s čitanja (Kresimir 23. 11.).

### Odluke Kresimira 24. 11. 2026 (prije početka)
- **B1 / M1 / E2 / MOB-02:** gumb za dalje **fiksno iznad donje navigacije** (vožnja i duel); kartice gradova i ostalo skrolaju se ispod.
- **B2:** okvir „Mit der nächsten Antwort“ **zatvoren po zadanom**, otvara se dodirom („Wie weit komme ich?“).
- **A4:** polje otvoreno od prve sekunde; **5 s čitanja + 30 s** (odbrojavanje 30 s kreće nakon 5 s; ukupno najviše 35 s).
- **B3 test:** Kresimir ima **iPhone (Safari)** i **Android (Chrome)**.
- **E2:** u duelu odmah objašnjenje uz **točan i vlastiti odabrani** odgovor; ostala dva na dodir.
- **B6:** tijekom vožnje i duela u zaglavlju **samo logo** (bez natpisa „Wie weit?“).
- **B7:** legenda vozila **samo slike i „+79 km“**; naziv na dodir / tooltip.
- **L5:** pitanje za uklanjanje člana **u retku člana**; „Entfernen“ crven, „Abbrechen“ glavni.

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| B1 | **3** | Nakon odgovora gumb „Nächste Frage“ je na 856 px, a zaslon ima 800 px (minus navigacija 60 px) – skrolanje nakon svakog od 8 odgovora (05, 06). Na manjim mobitelima još gore. (Fitts, heuristika 7) | Gumb uvijek vidljiv: fiksno iznad donje navigacije ili odmah ispod retka s vozilom. |
| M1 | **3** | Gumb za dalje nakon odgovora, položaj na zaslonu visine 800 px: **832 · 1167 · 856 · 735 · 832 px**, „Zur Tagesbilanz“ 988 px. Vidljiv bez skrolanja bio je jednom u šest pitanja; nakon Rakete je zaslon i pol niže (kartice prijeđenih mjesta). Jača potvrda B1. | Kao B1: gumb fiksno iznad donjeg ruba; kartice mjesta ispod njega. |
| E2 | 2 | Nakon odgovora četiri objašnjenja guraju „Nächste Frage“ ispod donje navigacije (13) – skrolanje do 15 puta. | Gumb fiksno dolje; objašnjenje samo za točan i odabrani odgovor, ostala na dodir. |
| B2 | 2 | Okvir „Mit der nächsten Antwort“ (8 redaka) pokriva oko trećine karte i imena mjesta (05, 07). (heuristika 8, Miller) | Zatvoren po zadanom („Wie weit komme ich?“), otvara se dodirom; ili samo 3 retka. |
| B3 | **3** ? | Pitanje + polje + tipkovnica: polje je na ≈ 540 px; uz otvorenu tipkovnicu (oko 300 px) pitanje i polje vjerojatno ne stanu zajedno na manjem mobitelu. **Provjeriti na pravom mobitelu.** | U fazi pitanja sakriti traku karte i sitne oznake, polje odmah ispod pitanja. |
| B4 | 2 | Nakon Rakete gumb „Nächste Frage“ pojavio se tek nakon nekoliko sekundi (animacija vožnje), bez mogućnosti preskakanja. (heuristika 3, 7) | Gumb odmah; dodir preskače animaciju. |
| B6 | 1 | Zaglavlje tijekom vožnje na 380 px: „Wie weit?“ i „23.497 km² · 45 %“ se dodiruju. | Tijekom vožnje samo logo bez natpisa. |
| B7 | 1 | Legenda vozila: 8 stupaca na 380 px, imena se dodiruju („zu Fuß Fahrrad“), brojevi bez jedinice (02). | Manji natpisi ili 2 × 4; „+79 km“. |
| A4 | 2 | Prije svakog pitanja 5 s polje za unos je zaključano („Lies die Frage …“). Tko brzo čita, čeka 8 × 5 s. (Doherty, heuristika 7) | Dopustiti tipkanje odmah; vrijeme za čitanje neka samo ne troši 30 s. |
| I5 | 2 | Nakon odigranog izazova piše „**Fertig!**“ i odmah ispod jedini gumb „**Zurückziehen**“ (24) – glavna radnja nakon završetka je povlačenje. (heuristika 5 – sprečavanje greške) | „Fertig – X ist dran (noch 24 Std.)“; „zurückziehen“ kao mala poveznica na dnu. |
| J6 | 1 | Freundesliga – dan (26): datum piše dvaput; „‹“ ostaje u gornjem redu, a datum i „›“ padaju u novi; ruta je odrezana („Neuruppin → Köln · …“). | Jedan red „‹ Mo., 23.11. ›“, ispod „1 von 2 gefahren“; ruta u drugom redu retka. |
| M5 | 1 | Duga imena („Gummersbach“) dodiruju rub gumba u izboru triju kolodvora (34). | Manja slova za duga imena ili prijelom. |
| L5 | 2 | Uklanjanje člana (33): pitanje se pojavi ispod gumba „Freunde einladen“, ne uz redak; **„Ja“ je glavni žuti gumb**, „Abbrechen“ sporedni. (heuristika 5) | Pitanje u retku člana; „Entfernen“ neutralno ili crveno, „Abbrechen“ glavni. |

## 4. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

| Oznaka | T | Što | Prijedlog |
|---|---|---|---|
| MOB-02 (novo) | 3 | Donja navigacija i sadržaj dijele isti donji prostor (snimke 05, 06, 10, 13, 14, 27, 37). | Sadržaj dobiva donji razmak = visina navigacije + `env(safe-area-inset-bottom)`. Fiksni gumb za dalje sjedi **iznad** navigacije, nikad ispod. |
| MOB-04 (novo) | 2 | Karta u fazi unosa zauzima velik dio zaslona i natječe se s pitanjem (snimke 34, 35, 01). | Dok igrač tipka, glavni su pitanje i polje; karta je glavna tek nakon odgovora. Poklapa se s prijedlogom uz B3. |
| A11Y-03 (novo) | 3 | Kad se uvede fiksni gumb, fokus tipkovnice može završiti ispod fiksnih dijelova. | Pri izvedbi paziti da fokusirani element nije zaklonjen (WCAG 2.2, 2.4.11); konačna provjera u Sprintu 31. |

- **Širine:** 320 / 360 / 380 / 414 px. Procjena je rađena na 360 / 380 / 414; 320 px je novo.
- **B3 ne smije ostati „vjerojatno“:** sprint nije gotov dok se pitanje + polje + tipkovnica ne provjere na pravom mobitelu.

## 5. Kriteriji prihvaćanja (prijedlog; testira Kresimir)
- Na 320 / 360 / 380 / 414 px gumb za dalje je nakon **svakog** odgovora vidljiv bez skrolanja – u vožnji i u duelu.
- Nijedan zadnji element stranice nije ispod donje navigacije.
- Uz otvorenu tipkovnicu: pitanje čitljivo, polje vidljivo, slanje dostupno; zatvaranje tipkovnice ne pomiče zaslon naglo.
- Cijela dnevna vožnja može se odigrati jednom rukom na mobitelu širine oko 360 px.
- Pravi mobitel: Android (Chrome) i iPhone (Safari) – **otvoreno:** koji su uređaji dostupni za test.

## 6. Uz to
B3 provjeriti na pravom mobitelu (Kresimirov test) prije i poslije.

## 7. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.

## 8. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije prije izmjena: `B_App/web/_tmp/sprint26-vorher-2026-11-24/` (`.txt`). `tsc` prolazi; igra nije pokretana.
- **B1 / M1 / B4** (`Partie.tsx`): gumb „Nächste Frage“ / „Zur Tagesbilanz“ pojavljuje se odmah nakon odgovora (i za vrijeme
  animacije); na mobitelu fiksno iznad donje navigacije (`.weiter-leiste`), na računalu u toku stranice. Dodir za vrijeme animacije
  dovrši vožnju i ide dalje. Razmak `.leiste-platz` da kartice gradova ne ostanu ispod gumba.
- **E2** (`Duell.tsx`): isti fiksni gumb u duelu; objašnjenje odmah samo uz točan i vlastiti odgovor, ostala na dodir (ⓘ).
- **B2** (`spiel/Teile.tsx`): putokaz zatvoren – gumb „Wie weit komme ich?“ na karti; dodir otvara/zatvara 8 redaka.
- **A4 / B3** (`Partie.tsx`): polje i „Senden“ otvoreni od prve sekunde, fokus odmah; za vrijeme čitanja traka puna s „30 s“,
  zatim 30 s; odgovor stigao za vrijeme čitanja više se ne odbacuje. Dok tipkovnica je otvorena (dodirni zaslon < 900 px),
  karta i redak „Selten gewinnt“ se skrivaju; povratak s odgodom 300 ms da se „Senden“ ne pomakne ispod prsta.
- **B6**: usred vožnje na mobitelu (< 600 px) samo logo, bez natpisa „Wie weit?“. **B7**: legenda bez naziva (naziv kao tooltip i
  za čitač zaslona), „+79 km“.
- **I5**: „9 von 15 · X ist dran · noch 24 Std.“; povlačenje kao mala poveznica „Herausforderung zurückziehen“.
- **J6** (`Ligen.tsx`): „‹ datum ›“ u zasebnom redu (44 px gumbi), datum se ispod ne ponavlja; ruta člana se lomi umjesto da se reže.
- **L5**: pitanje za uklanjanje u retku člana; „Abbrechen“ glavni, „Entfernen“ crven.
- **M5**: duga imena kolodvora se lome (`overflow-wrap`, `hyphens`), na ≤ 360 px manja slova.
- **MOB-02 / A11Y-03**: stranica već ima donji razmak za navigaciju; dodan `scroll-padding-bottom` da fokus ne završi ispod fiksnih dijelova.

## 9. Testna lista za Kresimira (iPhone Safari + Android Chrome, `npm run mobil`)
1. Cijela vožnja: nakon **svakog** odgovora (i nakon Rakete) „Nächste Frage“ vidljiv dolje bez skrolanja, iznad navigacije; dodir
   za vrijeme vožnje odmah ide na sljedeće pitanje; zadnje pitanje „Zur Tagesbilanz“.
2. Kartice gradova („Tach! …“) mogu se skrolati i ne ostaju skrivene ispod gumba.
3. Pitanje: polje radi odmah (bez „Lies die Frage …“); odgovor u prve 2 s se priznaje; traka pokazuje „30 s“ pa odbrojava.
4. **Tipkovnica otvorena:** pitanje, opis i polje vidljivi zajedno, karta nestane; „Senden“ radi na prvi dodir; zatvaranje
   tipkovnice ne pomiče zaslon naglo.
5. Karta nakon odgovora: „Wie weit komme ich?“ zatvoren, dodir otvara popis, drugi dodir zatvara.
6. Zaglavlje tijekom vožnje: samo logo, km²/% i 🔊 se ne dodiruju (360–414 px).
7. Legenda na početnom zaslonu: slike + „+… km“, ništa se ne preklapa.
8. Duel: nakon odgovora gumb dolje vidljiv; objašnjenje uz točan i tvoj odgovor, ostala na ⓘ; nakon odigranog izazova
   „9 von 15 · X ist dran · noch … Std.“ i mala poveznica za povlačenje.
9. Freundesliga (s Aboom): „‹ datum ›“ u jednom redu; ruta člana cijela; ✕ kod člana → pitanje u retku, „Abbrechen“ žut, „Entfernen“ crven.
10. Izbor Tagesdreiecka s dugim imenom (npr. Gummersbach) – ime unutar gumba.

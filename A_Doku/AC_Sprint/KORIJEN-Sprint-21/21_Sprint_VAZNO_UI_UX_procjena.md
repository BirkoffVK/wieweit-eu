# 21 — VAŽNO: Sprint cjelovita procjena UI/UX (zlatna pravila)

> **Odluka Kresimira 22. 11. 2026:** kad se završe Sprintovi 16–20, napraviti novu procjenu cijelog UI/UX po poznatim
> pravilima i iskustvu dobrog UX-a i UI-a. Ova pravila su **zlatno pravilo** projekta – vrijede za svaki budući sprint,
> ne samo za ovaj. Prebaciti u `A_Doku/AC_Sprint/21_Sprint_VAZNO_UI_UX_procjena.md`.
> **Stanje:** procjena izvedena 23. 11. 2026 – sve u mapi `../Arhive-Not-Done/Sprint21 - prva kontrola/` (pregled: `00_README.md`). Dodana pravila 1.7 i 1.8.
> **Od 23. 11. 2026** ovaj dokument stoji u `KORIJEN-Sprint-21/`; sprintovi koji slijede su 25–36 u korijenu `AC_Sprint/` (pravni tekstovi i objava: 35 i 36, prije 07 i 08).

---

## 1. ZLATNA PRAVILA DOBROG UI/UX-a

### 1.1 Nielsenovih 10 heuristika – osnova svake stručne procjene
1. **Igrač uvijek vidi što se događa** – stanje, učitavanje, spremljeno ili ne.
2. **Jezik igrača, ne programera.**
3. **Kontrola i izlaz** – odustati, vratiti se, poništiti.
4. **Dosljednost** – isti gumb uvijek izgleda i radi isto.
5. **Sprječavanje grešaka** je bolje od poruka o greškama.
6. **Prepoznavanje umjesto pamćenja** – ne tjerati igrača da pamti gdje je nešto.
7. **Brzi putevi za iskusne**, bez smetnje početnicima.
8. **Jednostavnost** – svaki višak elementa krade pažnju.
9. **Jasne poruke o greškama** – što se dogodilo i što sad.
10. **Pomoć gdje treba**, kratka.

Svaki nalaz dobiva **težinu 0–4** (0 = nije problem, 1 = kozmetika, 2 = manji, 3 = veći, 4 = katastrofa) i popravlja se
od najtežeg.

### 1.2 Zakoni iz psihologije sučelja
- **Fittsov zakon:** što je cilj veći i bliži, lakše ga je pogoditi (zato dodirne površine ≥ 44 px – Sprint 15).
- **Hickov zakon:** više izbora = sporija odluka (zato je Tagesdreieck s 3 stanice dobar).
- **Jakobov zakon:** ljudi očekuju da stranica radi kao one koje već znaju (račun gore desno, navigacija dolje na mobitelu).
- **Millerovo pravilo:** u glavi držimo samo nekoliko stvari odjednom → grupirati informacije.
- **Doherty:** odgovor ispod 0,4 s djeluje trenutno; sporije prekida tok.
- **Gestalt-načela:** što je blizu ili izgleda slično, oko vidi kao cjelinu → raspored kartica i razmaci.
- **Mjerila projekta (odluka Kresimira 24. 11. 2026, Sprint 31):** dodirna površina **najmanje 44 × 44 px** (Apple/Google;
  WCAG 2.2 AA traži 24 px – mi strože, zbog starijih igrača); **slova najmanje 12 px** (ljestvica od 5 veličina u
  `globals.css`: `--fs-xs` 12 px … `--fs-xl`); boje, razmaci i zaobljenja samo iz varijabli „temelja izgleda“.

### 1.3 Pristupačnost – WCAG 2.2, razina AA
- Kontrast teksta **najmanje 4,5 : 1** (veliki tekst i elementi sučelja 3 : 1).
- Sve dostupno **tipkovnicom i čitačem zaslona**.
- **Ne oslanjati se samo na boju.**
- Poštovati **„smanji pokrete“** (prefers-reduced-motion).
- **Mjerilo projekta (24. 11. 2026):** kontrast običnog teksta **4,5 : 1 u svijetloj i tamnoj temi** (provjeriti i sitne natpise);
  fokus uvijek vidljiv i **nikad zaklonjen** fiksnim dijelovima (2.4.11); **jedan `h1` po prikazu**, naslovi redom.
- U Njemačkoj od lipnja 2025. vrijedi zakon o pristupačnosti (BFSG) za digitalne usluge prema potrošačima; male tvrtke
  (Kleinstunternehmen) su za usluge, koliko znamo, izuzete – **provjeriti prije objave** (Claude nije pravnik). Pravila se
  svejedno isplati poštovati: koriste svima, i starijim igračima.

### 1.4 Platformske smjernice
- **Apple Human Interface Guidelines** i **Google Material Design** – i za web igru daju dobre mjere (dodirne površine,
  razmaci, tipografija) i navike koje igrači donose s mobitela.

### 1.5 Brzina – Core Web Vitals (Google ih koristi i za SEO)
- Glavni sadržaj prikazan za **manje od 2,5 s**.
- Reakcija na dodir **unutar 200 ms**.
- Stranica **ne skače** dok se učitava.

### 1.6 Igre posebno
- **Prvi dolazak (onboarding):** novi igrač za nekoliko sekundi shvaća što radi.
- **Povratna informacija na svaku radnju** (zvuk, animacija, poruka).
- **Dnevna navika bez pritiska:** serija dana da – prijetnje i lažna hitnost ne.
- **Bez manipulativnih obrazaca (dark patterns):** skriveno otkazivanje, zbunjujući gumbi i slično – EU ih sve strože
  kažnjava; otkaz jednim klikom već imamo.

### 1.7 Tekst u igri – svaka riječ mora zaslužiti mjesto
> Odluka Kresimira 23. 11. 2026 (nakon procjene, vidi `../Arhive-Not-Done/Sprint21 - prva kontrola/03_Tekst_pravilo_1-7_i_strozi_prolaz.md`).

**Polazno pitanje za svaku riječ i rečenicu: može li se bez nje?** Sve što je samo po sebi jasno, ili nije presudno a
igrač će to ionako vidjeti i shvatiti u sljedećem koraku, ne ide u sučelje. Primjer: „15 Fragen“ – bez „je 20 Sekunden“.

1. **Jedan blok = jedna rečenica, najviše 12 riječi.** Druga rečenica samo ako bez nje igrač pogriješi.
2. **Ne objašnjavati ono što zaslon pokazuje** ili će pokazati u sljedećem koraku (gumb, brojač, odbrojavanje).
3. **Ne ponavljati:** ista obavijest jednom po zaslonu, ne uz svaki redak.
4. **Pravila, granice, privatnost i tehnika idu u „?“ ili iza „ⓘ“**, ne u tok igre.
5. **Ne govoriti iz kuta programera** („auf dem Server“, „von diesem Gerät“, „Stand 14:53“).
6. **Natpis umjesto rečenice** gdje god može.
7. **Proba prije svakog novog teksta:** pročitati zaslon bez te rečenice. Ako igrač i dalje zna što učiniti, rečenica ne ide.

**Ostaje i kad je dugo:** ono bez čega igrač nešto nepovratno izgubi ili plati (brisanje, otkaz, rok, cijena), što je
pravno obvezno, i ono što igri daje šarm (kartice gradova).

### 1.8 Prvo mobitel
> Odluka Kresimira 23. 11. 2026 (načelo projekta; prijedlog iz ChatGPT-ove revizije procjene).

**Igra se projektira za mobitel i jednu ruku; računalo je prilagodba.**

1. **Glavna radnja je uvijek vidljiva i dohvatljiva** – ne smije nestati iza karte, tipkovnice ili donje navigacije.
2. **Svaki novi ili promijenjeni zaslon slaže se prvo za 360 px**, provjerava na 320, 380 i 414 px, pa tek onda na računalu.
3. **Ništa bitno se ne skriva zato što nema mjesta**, i tijesno mjesto se ne rješava manjim slovima.
4. **Bez vodoravnog skrolanja stranice** (karta je iznimka).
5. **Fiksni dijelovi** (donja navigacija, gumb za dalje) ne prekrivaju sadržaj i poštuju sigurni rub zaslona.
6. **Pokret prstom samo uz gumb** koji radi isto.

Test na pravom mobitelu ide u testnu listu svakog sprinta koji mijenja zaslon.

### 1.9 Objašnjenja preko ⓘ (Tipp)
> Odluka Kresimira 25. 11. 2026: „uvodimo na sva mjesta u app i obavezno za nove stranice i opcije koje će doći“.

**Pojam koji igraču nije odmah jasan objašnjava se jednom rečenicom iza ⓘ – ne stalnim tekstom na ekranu (pravilo 1.7).**

1. Jedna zajednička komponenta `Tipp` (`web/components/Tipp.tsx`): dodir ili klik otvara oblačić, jer na mobitelu nema „prelaska mišem“.
2. Otvoren je najviše jedan; zatvara se dodirom izvan, tipkom Esc, drugim ⓘ ili pomicanjem stranice.
3. Tekst i oznaka za čitač zaslona uvijek u datoteci jezika (`tipp.*`); jedna kratka rečenica, najviše dvije.
4. Dodirna površina 44 px; ⓘ nikad unutar gumba ili poveznice.
5. **Obavezno za svaku novu stranicu i opciju:** pri izradi se pita koji pojmovi trebaju ⓘ – i ništa više (ⓘ nije mjesto za upute).
6. Oblačići se ne otvaraju sami (vodič pri prvom dolasku je posebna stvar – uvod u 3 koraka).

---

## 2. Kako se radi procjena (Sprint 21)
1. **Stručna procjena po heuristikama (1.1):** cijela igra, svaki nalaz s težinom 0–4 i snimkom (mobitel 360/380/414 px i
   računalo 1280 px, svijetla i tamna tema) – kao Sprint 15, samo šire.
2. **Glavni zadaci korak po korak (cognitive walkthrough):** prvi dolazak, dnevna vožnja, prijava, ulazak u Freundesligu,
   duel, otkaz pretplate. Za svaki: broj koraka i gdje igrač zapinje.
3. **Automatske provjere:** Lighthouse i axe – pristupačnost (1.3), brzina (1.5), kontrast.
4. **Test s pravim ljudima:** prema Nielsenu je **5 igrača dovoljno** da se otkrije većina problema (obitelj, djeca,
   prijatelji). Daš im zadatak i šutiš dok rade; bilježiš gdje zapnu.
5. **Izvještaj:** popis nalaza po težini → prijedlog popravaka → Kresimir odlučuje → izvedba (kao Sprint 15).

**Pravila rada (kao Sprint 15):** build, preglednik i snimke samo uz izričitu dozvolu Kresimira (za ovaj sprint su nužni –
pitati na početku); ništa se ne briše; odluke s Kresimirom, **prijedlog Claude** nije odluka; na kraju „Što je ugrađeno“
+ testna lista.

## 3. Otvoreno – prioriteti (pitanje za Kresimira)
Što je najvažnije: da novi igrač odmah shvati igru (onboarding), da se dobro igra na mobitelu, ili da bude pristupačno i
za starije? Prema tome se slažu prioriteti nalaza.

## 4. Opseg
Cijela igra i sve stranice: Heute (vožnja, Tagesbilanz), Freunde (Freundesligen), Duell, Reisen, Bahnhöfe, Karte, Mehr,
Fahrgast (račun, Abo, Fahrtenbuch, Erfolge), zaključana Regio stranica, pozivnice. Pravni tekstovi (Sprint 07) i objava
(Sprint 08) nisu dio procjene, ali se nalazi bilježe za njih.

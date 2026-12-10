# Sprint 72 – ponovljeni UI/UX pregled: test.wieweit.com (8. 12. 2026.)

Pregled igre nakon što su izmjene Sprinta 72 (72-01 … 72-12) izgrađene i objavljene na testu.
Admin (admin.wieweit.com) **nije** dio ovog dokumenta – slijedi zasebno.

- **Što je pregledano:** test.wieweit.com kao **gost** i kao **prijavljen** igrač (testni račun „Kresimir-Test“), na **mobitelu (375 × 812)** i na **PC širini (1280 × 800)**, na **njemačkom (de-DE)** i **hrvatskom (hr-HR)**.
- **Vožnja dana:** dan 38, Magdeburg → Saarbrücken, 700 km. Odvožena je cijela službena vožnja na njemačkom (8 pitanja), zatim ista vožnja „samo iz zabave“ na hrvatskom – pitanja su ista, pa je prijevod uspoređen jedan na jedan.
- **Snimke:** 125 snimki u mapi [`snimke/`](snimke/). Imena: `gost-` / `prij-` (gost / prijavljen), `de` / `hr` (jezik), `mob` / `pc` (širina).
- PC snimke su umanjene (prikaz 1280 px snimljen na 800 px), zato je tekst na njima sitniji nego uživo.

---

## 1. Sažetak

**Opći dojam:** izmjene Sprinta 72 su vidljive i rade – igra je preglednija nego u prvom pregledu, osobito tijek pitanja (preskakanje s potvrdom, stoperica, točkice), bilanca dana, Duel i Putnik. Hrvatsko sučelje je cjelovito: u sučelju nisam našao nijedan zaostali njemački tekst.

**Najvažnije što još nije dobro (redom po težini):**

| # | Nalaz | Gdje |
|---|---|---|
| 1 | **Slova „ć“ i „đ“ ispisuju se drugim, tanjim fontom** (Sljedeće, stići, prijeđeno, Postignuća, Veće) – font naslova nema te znakove. | cijelo hr sučelje |
| 2 | **PC: stranica je ~15 px šira od prozora** → vodoravni klizač, gumb jezika uz sam rub. | svi ekrani, oba jezika |
| 3 | **„60 % der Strecke erobert / trase osvojeno“ zbunjuje**: odvoženo je 355 od 700 km (51 %), a 60 % je zapravo 6 od 10 dohvatljivih polja (tako piše u ⓘ). | bilanca dana, Danas |
| 4 | **Hrvatski bez padeža uz imena i razine**: „Polazak iz Magdeburg“, „Danas od Magdeburg“, „355 km do Bamberg“, „još 2 do Drvo / Bakar / Kamen / Zlato“. | Danas, bilanca, Postignuća |
| 5 | **Stranice Putovanja / Kolodvori koriste stare pojmove**: „Bundesliga“, „Regio-Liga“, „Tagesdreieck / dnevni trokut“, filtar „Alle 81 / Bundesliga 81“; „Jetzt spielen / Igraj sada“ i nakon odvožene vožnje. | /reisen/, /bahnhof/ |
| 6 | **Karta u vožnji**: ikona vozila prekriva naziv kolodvora, nazivi odrezani na rubu karte („Lutherstadt Wittenbe“, „cken“), kružić čvora preko „Bamberg“ / „Mannheim“; „Ganze Strecke“ i dalje zumira bliže nego „Kamera folgt“. | vožnja, Danas |
| 7 | **„Tvoja karta“ i Statistika prikazuju različite brojke** kod prijavljenog (9,5 % / 6 od 81 / 1 dan nasuprot 91,8 % i 33 vožnje) – jedno čita uređaj, drugo bazu. | Tvoja karta |
| 8 | **Istek vremena i preskakanje izgledaju isto** („Signalstörung“), a stoperica na 1 s ima bijeli tekst na svijetloj podlozi. | vožnja |
| 9 | **Učenje se otvara 5–9 s** na „Lädt … / Učitava …“. | Lernen |
| 10 | **Prijelazni izgled na početku pitanja**: nakratko zaglavlje + kartica („Frage 2/8“ u dva reda, točkice izvan okvira), pa skok na puni zaslon. | vožnja, mobitel |

Popis svih nalaza po prioritetu je u poglavlju 9.

---

## 2. Što iz Sprinta 72 radi (potvrđeno na testu)

| Izmjena | Stanje |
|---|---|
| Uvod: „Verstanden“ kao sporedni gumb, uvod se više ne prikazuje ponovno | ✅ |
| Preskakanje pitanja traži potvrdu „Wirklich überspringen?“ | ✅ |
| Stoperica „30 s · Start in 4 s“ prije početka odbrojavanja | ✅ |
| Preskočeno pitanje ima vlastitu točkicu | ✅ (ali je sitna, izgleda kao slovo „c“) |
| Escape zatvara „Wie weit komme ich?“ | ✅ |
| Nazivi na karti stalne, čitljive veličine | ✅ |
| Snimka vožnje: prvi prolaz cijela trasa, drugi izbliza | ✅ |
| Bilanca dana počinje od vrha; na mobitelu datum / trasa / km | ✅ |
| Oznaka „der Strecke erobert“ uz postotak | ✅ (značenje i dalje nejasno – nalaz 3) |
| Gost: „Duell starten – mit Konto“, „Fahrten sichern“ s rečenicom | ✅ |
| Ponuda sponzora ispod putnog dnevnika | ✅ |
| Duel: „Wertung / Ocjena 1000“, kartice Duelle · Rangliste, poveznica „Statistik ›“, tekst za prazan popis | ✅ |
| Duel: „Runda 2 od 5 · Odaberi područje“, odabrani odgovor jasno označen | ✅ |
| Jedan izbornik jezika + „Weitere Spracheinstellungen / Više postavki jezika“ | ✅ |
| Polje nadimka oblikovano, opasni gumbi crveni i na dnu | ✅ |
| Putokaz „Heute › Fahrgast › …“ | ✅ (ponaša se kao povijest – nalaz u 3.12) |
| Postignuća: kartice se ne preklapaju, „9,5 %“ s jednom decimalom | ✅ |
| „Tvoji jezici: Deutsch (Deutschland) · njemački“ | ✅ |
| Učenje: obojene oznake linija, „✕ Abbrechen / Odustani“ u kvizu | ✅ |
| Zamjenska slika dok se fotografija kolodvora učitava | ✅ |
| Prekidač zvuka u Putniku | ✅ |
| Statistika: „Deutschland erobert“ sada 91,8 % (prije 0 %) | ✅ |

---

## 3. Gost · njemački · mobitel

### 3.1 Heute – prvi dolazak

| | |
|---|---|
| <img src="snimke/gost-de-mob-01-heute-uvod.jpg" width="240"> | <img src="snimke/gost-de-mob-02-heute-dno.jpg" width="240"> |
| Uvod i kartica dana | Dno stranice |

**Dobro:** uvod je kratak, „Verstanden“ je sporedni gumb pa glavni gumb ostaje „Losfahren“; jasno se vidi trasa dana i udaljenost; donja navigacija s pet stavki je čitljiva.

**Nije dobro:**
- Pri učitavanju se nakratko pojavi gumb / kartica „Verbinde …“, pa sadržaj skoči (pomak izgleda).
- Naslov „FAHRT DES TAGES · TAG 38 / EINE FAHRT PRO TAG ⓘ“ lomi se nespretno u dva reda.

### 3.2 Pitanje i odgovor

| | | |
|---|---|---|
| <img src="snimke/gost-de-mob-03-pitanje1.jpg" width="220"> | <img src="snimke/gost-de-mob-05-odgovor1-karta.jpg" width="220"> | <img src="snimke/gost-de-mob-10-pitanje2.jpg" width="220"> |
| Pitanje 1 | Odgovor 1 s kartom | Pitanje 2 |
| <img src="snimke/gost-de-mob-11-odgovor2.jpg" width="220"> | <img src="snimke/gost-de-mob-13-odgovor4.jpg" width="220"> | <img src="snimke/gost-de-mob-14-pitanje5-dugo.jpg" width="220"> |
| Odgovor 2 | Odgovor 4 | Dugo pitanje 5 |
| <img src="snimke/gost-de-mob-16-odgovor5-sponzor.jpg" width="220"> | <img src="snimke/gost-de-mob-17-odgovor6.jpg" width="220"> | <img src="snimke/gost-de-mob-20-odgovor8.jpg" width="220"> |
| Odgovor 5 (sponzor) | Odgovor 6 | Odgovor 8 |

**Dobro:** pitanje zauzima cijeli zaslon, polje za unos je veliko; stoperica najprije piše „30 s · Start in 4 s“, pa igrač stigne pročitati; nakon odgovora odmah se vidi koliko km donosi i gdje je vozilo; dugo pitanje stane bez pomicanja.

**Nije dobro:**
- **Prijelazni izgled:** na početku svakog pitanja nakratko se vidi obična stranica (zaglavlje + kartica, „Frage 2/8“ u dva reda, točkice izlaze iz okvira), pa tek onda puni zaslon.
- „+46 km“ se lomi – „km“ ostane sam u sljedećem redu; isto „Stufe 1“.
- Kartica kolodvora nakon odgovora lomi se u dva reda.
- Tijekom službene vožnje **nema gumba za izlaz** (postoji samo u vožnji iz zabave).
- Procjene rijetkosti ponegdje su nevjerojatne („Am häufigsten: Watzmanngletscher / Benziner / Estrich / Fahrrad, Traktor“) – vidi poglavlje 8.

### 3.3 Karta tijekom vožnje i „Wie weit komme ich?“

| | |
|---|---|
| <img src="snimke/gost-de-mob-06-karta-ganze-strecke.jpg" width="240"> | <img src="snimke/gost-de-mob-07-panel-wie-weit.jpg" width="240"> |
| „Ganze Strecke“ | Ploča „Wie weit komme ich?“ |

**Dobro:** nazivi su stalne veličine i čitljivi; ploča se zatvara tipkom Escape.

**Nije dobro:**
- „Ganze Strecke“ i dalje prikazuje **bliži** izrez nego „Kamera folgt“ – naziv obećava suprotno.
- Boje polja mijenjaju se između pogleda (narančasto / plavo / zeleno / maslinasto) bez objašnjenja.
- Ikona vozila prekriva naziv kolodvora (Zerbst → „rbst“); nazivi su odrezani na rubu karte.
- Zadnji red ploče „Wie weit“ skriven je iza prekidača.

### 3.4 Preskakanje, pogrešan odgovor, istek vremena

| | | |
|---|---|---|
| <img src="snimke/gost-de-mob-08-preskoci-potvrda.jpg" width="220"> | <img src="snimke/gost-de-mob-12-preskoceno.jpg" width="220"> | <img src="snimke/gost-de-mob-15-pogresan-odgovor.jpg" width="220"> |
| Potvrda preskakanja | Preskočeno | Pogrešan odgovor |
| <img src="snimke/gost-de-mob-18-stoperica-kraj.jpg" width="220"> | <img src="snimke/gost-de-mob-19-istek-vremena.jpg" width="220"> | |
| Stoperica pri kraju | Istek vremena | |

**Dobro:** potvrda „Wirklich überspringen?“ sprječava slučajno preskakanje; pogrešan odgovor jasno je označen i igra odmah ide dalje.

**Nije dobro:**
- **Istek vremena i preskakanje prikazuju istu poruku „Signalstörung“** – igrač ne zna je li sam preskočio ili mu je isteklo vrijeme.
- Na 1 s tekst stoperice je bijel na svijetloj podlozi – ne vidi se.
- Točkica preskočenog pitanja je sitna i izgleda kao slovo „c“.

### 3.5 Bilanca dana (Tagesbilanz)

| | | |
|---|---|---|
| <img src="snimke/gost-de-mob-21-tagesbilanz-vrh.jpg" width="220"> | <img src="snimke/gost-de-mob-22-tagesbilanz-sredina.jpg" width="220"> | <img src="snimke/gost-de-mob-23-tagesbilanz-dnevnik.jpg" width="220"> |
| Vrh | Sredina | Putni dnevnik |
| <img src="snimke/gost-de-mob-24-replay-blizu.jpg" width="220"> | <img src="snimke/gost-de-mob-25-postotak-objasnjenje.jpg" width="220"> | <img src="snimke/gost-de-mob-42-heute-nakon-voznje.jpg" width="220"> |
| Snimka izbliza | Objašnjenje postotka (ⓘ) | Heute nakon vožnje |

**Dobro:** bilanca počinje od vrha, s datumom, trasom i kilometrima; snimka vožnje najprije pokaže cijelu trasu, pa krene izbliza; gostu je „Fahrten sichern“ ponuđen s jednom rečenicom objašnjenja; ponuda sponzora je ispod dnevnika i ne smeta.

**Nije dobro:**
- **„60 % der Strecke erobert“** – odvoženo je 355 od 700 km. ⓘ objašnjava da je to 6 od 10 dohvatljivih polja, ali oznaka „der Strecke“ navodi na kilometre. Prijedlog: „60 % der Felder erobert (6 von 10)“.
- **„355 km bis Bamberg“**, a dnevnik i „Durchfahren“ završavaju na Bayreuthu – cilj i dnevnik se ne slažu.
- Na mobitelu u snimci vožnje nema naziva „Bayreuth“ (na PC-u ga ima); „Lutherstadt Wittenberg“ je odrezan desno, „Saarbrücken“ lijevo („cken“); kružić čvora leži preko „Bamberg“ i „Mannheim“.

### 3.6 Freunde

<img src="snimke/gost-de-mob-26-freunde.jpg" width="240">

**Dobro:** gostu je jasno rečeno što dobiva s računom; nema praznih popisa bez objašnjenja.

**Nije dobro:** ⓘ uz naslov pada u zaseban red na mobitelu.

### 3.7 Duell (gost)

| | |
|---|---|
| <img src="snimke/gost-de-mob-27-duell.jpg" width="240"> | <img src="snimke/gost-de-mob-28-duell-rangliste.jpg" width="240"> |
| Duell | Rangliste |

**Dobro:** „Duell starten – mit Konto“ odmah kaže što treba; kartice Duelle · Rangliste i poveznica „Statistik ›“ su pregledne; prazan popis ima tekst.

**Nije dobro:** ništa bitno.

### 3.8 Lernen

| | | |
|---|---|---|
| <img src="snimke/gost-de-mob-29-lernen-ucitava.jpg" width="220"> | <img src="snimke/gost-de-mob-30-lernen-popis.jpg" width="220"> | <img src="snimke/gost-de-mob-31-lernen-linija.jpg" width="220"> |
| Učitavanje | Popis linija | Linija |
| <img src="snimke/gost-de-mob-32-lernen-kviz.jpg" width="220"> | <img src="snimke/gost-de-mob-33-lernen-tocno.jpg" width="220"> | <img src="snimke/gost-de-mob-34-lernen-nakon-prekida.jpg" width="220"> |
| Kviz | Točan odgovor | Nakon prekida |

**Dobro:** oznake linija su u boji; kviz ima „✕ Abbrechen“; točan odgovor jasno je potvrđen; nakon prekida napredak ostaje.

**Nije dobro:**
- **Otvaranje traje 5–9 s** na „Lädt …“ bez ikakvog napretka.
- „1 Tage in Folge“ – gramatika (treba „1 Tag“).
- Oznaka „123 · Zahlen“ ispisana je dvaput.
- „Abbrechen“ na mobitelu zauzima cijeli vlastiti red.

### 3.9 Reisen (putovanja)

| | | | |
|---|---|---|---|
| <img src="snimke/gost-de-mob-35-reisen-vrh.jpg" width="170"> | <img src="snimke/gost-de-mob-36-reisen-dno.jpg" width="170"> | <img src="snimke/gost-de-mob-37-reisen-dan.jpg" width="170"> | <img src="snimke/gost-de-mob-38-reisen-dan-karta.jpg" width="170"> |
| Vrh | Dno | Stranica dana | Karta dana |

**Dobro:** popis dana je čitljiv, stranica dana ima kartu i tijek.

**Nije dobro:**
- **Zastarjeli pojmovi:** „Bundesliga“, „Regio-Liga“, „Tagesdreieck“, „im Dreieck“ – igra to više ne koristi.
- „Jetzt spielen“ se nudi i kad je današnja vožnja već odvožena.
- Na stranici jučerašnjeg dana piše „Vorläufig bis Mitternacht“.

### 3.10 Bahnhöfe (kolodvori)

| | | |
|---|---|---|
| <img src="snimke/gost-de-mob-39-bahnhoefe.jpg" width="220"> | <img src="snimke/gost-de-mob-40-bahnhof-magdeburg.jpg" width="220"> | <img src="snimke/gost-de-mob-41-bahnhof-steckbrief.jpg" width="220"> |
| Popis | Magdeburg | Steckbrief |

**Dobro:** stranica kolodvora ima fotografiju, kartu i osnovne podatke; dok se fotografija učitava, vidi se zamjenska slika.

**Nije dobro:**
- Filtar „Alle 81 / Bundesliga 81“ – dva gumba s istim brojem, a „Bundesliga“ je stari pojam.
- **Redovi u „Steckbrief“ nemaju oznake** (broj stanovnika, visina – samo brojevi).
- Fotografije se učitavaju dulje od 5 s.

### 3.11 Pomoć i dijalog računa

| | |
|---|---|
| <img src="snimke/gost-de-mob-43-pomoc.jpg" width="240"> | <img src="snimke/gost-de-mob-44-konto-dijalog.jpg" width="240"> |
| „So funktioniert's“ | Dijalog računa (gost) |

**Dobro:** pomoć je kratka i u koracima; prijava bez lozinke (poveznica e-poštom).

**Nije dobro:**
- Iza dijaloga računa **stranica se i dalje pomiče**.
- Gost odmah vidi velik zeleni gumb „Abo“ – prije nego što uopće ima račun.
- „Kein Passwort.“ je preškrto; bolje cijela rečenica („Du brauchst kein Passwort – wir schicken dir einen Link.“).

### 3.12 Fahrgast (gost)

| | | |
|---|---|---|
| <img src="snimke/gost-de-mob-45-fahrgast-vrh.jpg" width="220"> | <img src="snimke/gost-de-mob-46-fahrgast-sredina.jpg" width="220"> | <img src="snimke/gost-de-mob-47-fahrgast-dno.jpg" width="220"> |
| Vrh | Sredina | Dno |

**Dobro:** jedan izbornik jezika, ispod njega „Weitere Spracheinstellungen“; prekidači za tamni način i zvuk su na jednom mjestu; opasni gumbi su crveni i na dnu.

**Nije dobro:**
- „Wie das Spiel (Deutsch (Deutschlar“ – odrezano i s dvostrukim zagradama.
- „Sponsor werden“ je u zadanoj plavoj boji preglednika (neoblikovana poveznica).
- „Dezember 2026 · 1“ – broj iza mjeseca nije objašnjen (broj odvoženih dana).
- Prekidači „Dunkel: aus“ i „Ton: an“ izgledaju različito (jedan s obrubom, drugi bez).
- Putokaz se ponaša kao povijest („Heute › So funktioniert's › Fahrgast › Erfolge“) i lomi se u dva reda.

### 3.13 Erfolge, Deine Karte, Statistik (gost)

| | | |
|---|---|---|
| <img src="snimke/gost-de-mob-48-erfolge.jpg" width="220"> | <img src="snimke/gost-de-mob-49-karta.jpg" width="220"> | <img src="snimke/gost-de-mob-50-statistik-gost.jpg" width="220"> |
| Erfolge | Deine Karte | Statistik (gost) |

**Dobro:** kartice postignuća se više ne preklapaju; „9,5 %“ s jednom decimalom; gost umjesto prazne statistike dobiva objašnjenje.

**Nije dobro:** ništa bitno na ovoj širini.

---

## 4. Gost · hrvatski · mobitel

Ista vožnja odvožena je ponovno „samo iz zabave“ na hrvatskom.

### 4.1 Bilanca i Danas

| | | | |
|---|---|---|---|
| <img src="snimke/gost-hr-mob-01-bilanca-vrh.jpg" width="170"> | <img src="snimke/gost-hr-mob-02-bilanca-sredina.jpg" width="170"> | <img src="snimke/gost-hr-mob-03-dnevnik.jpg" width="170"> | <img src="snimke/gost-hr-mob-04-danas-ponovno.jpg" width="170"> |
| Bilanca – vrh | Sredina | Putni dnevnik | Danas |

**Dobro:** sve je prevedeno; datum u hrvatskom obliku („utorak, 8. prosinca 2026.“); nazivi mjesta skraćeni su smisleno („Wittenberg“, „Halle“).

**Nije dobro:**
- **Tanji font za „ć“ i „đ“** – vidi se u „Sljedeće“, „prijeđeno“, „stići“.
- **Bez padeža:** „Danas od Magdeburg“, „Polazak iz Magdeburg“, „355 km do Bamberg“.
- Muški rod: „Danas si već vozio“, „Prošao si“ – bolje bezlično („Današnja vožnja je odvožena“).
- „razina 1“ ostaje sama u redu.

### 4.2 Pitanja i odgovori

| | | | |
|---|---|---|---|
| <img src="snimke/gost-hr-mob-05-pitanje1.jpg" width="170"> | <img src="snimke/gost-hr-mob-06-mislis-li-na.jpg" width="170"> | <img src="snimke/gost-hr-mob-07-odgovor1.jpg" width="170"> | <img src="snimke/gost-hr-mob-08-pogresan.jpg" width="170"> |
| Pitanje 1 | „Misliš li na …?“ | Odgovor 1 | Pogrešan odgovor |
| <img src="snimke/gost-hr-mob-09-krov-vrlo-rijedak.jpg" width="170"> | <img src="snimke/gost-hr-mob-10-saale-most.jpg" width="170"> | <img src="snimke/gost-hr-mob-11-odgovor8.jpg" width="170"> | <img src="snimke/gost-hr-mob-12-bilanca-zabava.jpg" width="170"> |
| „krov“ – vrlo rijedak | „Saale most“ | Odgovor 8 | Bilanca vožnje iz zabave |

**Dobro:** pitanja su ista kao na njemačkom i prevedena istim značenjem; prijedlog „Misliš li na …?“ radi i na hrvatskom; vožnja iz zabave jasno je označena i ima izlaz.

**Nije dobro:**
- **Pisanje odgovora nije ujednačeno:** „bobby car“, „kabriolet“, „romobil“ malim slovom, a „Fizioterapija“, „Karlov most“ velikim.
- „Aletschgletscher“ nije preveden (ledenjak Aletsch).
- „Saale most“ – nespretno (most na Saali); uz to je „Stari most“ odbijen (sadržaj, poglavlje 8).
- „pješice“ malim slovom među odgovorima koji počinju velikim.
- „krov“ ocijenjen kao „vrlo rijedak“ odgovor – nevjerojatno.

### 4.3 Prijatelji, Duel, Učenje

| | | |
|---|---|---|
| <img src="snimke/gost-hr-mob-13-prijatelji.jpg" width="220"> | <img src="snimke/gost-hr-mob-14-suigraci.jpg" width="220"> | <img src="snimke/gost-hr-mob-15-duel.jpg" width="220"> |
| Prijatelji | Suigrači | Duel |
| <img src="snimke/gost-hr-mob-16-ucenje.jpg" width="220"> | <img src="snimke/gost-hr-mob-17-ucenje-linija.jpg" width="220"> | <img src="snimke/gost-hr-mob-18-ucenje-kviz.jpg" width="220"> |
| Učenje | Linija | Kviz |

**Dobro:** sve prevedeno, bez njemačkih ostataka; „Odustani“ u kvizu; nazivi linija jasni.

**Nije dobro:** isti nalazi kao na njemačkom (sporo otvaranje Učenja, dvostruka oznaka „123 · Brojevi“), uz font za „ć“.

### 4.4 Putovanja i kolodvor

| | | |
|---|---|---|
| <img src="snimke/gost-hr-mob-19-putovanja.jpg" width="220"> | <img src="snimke/gost-hr-mob-20-kolodvor.jpg" width="220"> | <img src="snimke/gost-hr-mob-21-kolodvor-slika.jpg" width="220"> |
| Putovanja | Kolodvor | Fotografija kolodvora |

**Dobro:** stranice su prevedene; fotografija se na kraju učita (samo sporo).

**Nije dobro:** „dnevni trokut“, „Bundesliga“, „Regio-liga“ – stari pojmovi i u prijevodu; „Igraj sada“ nakon odvožene vožnje; „Na dan“ zvuči nespretno (bolje „Tog dana“ / „Dan“).

### 4.5 Pomoć

| | | |
|---|---|---|
| <img src="snimke/gost-hr-mob-22-pomoc.jpg" width="220"> | <img src="snimke/gost-hr-mob-23-pomoc-detalji.jpg" width="220"> | <img src="snimke/gost-hr-mob-24-pomoc-detalji2.jpg" width="220"> |
| Pomoć | Detalji | Detalji (nastavak) |

**Dobro:** pravila su cijela prevedena i razumljiva; ista struktura kao na njemačkom.

**Nije dobro:** font za „ć / đ“ u naslovima.

### 4.6 Putnik i Postignuća

| | | | |
|---|---|---|---|
| <img src="snimke/gost-hr-mob-25-putnik-vrh.jpg" width="170"> | <img src="snimke/gost-hr-mob-26-putnik-sredina.jpg" width="170"> | <img src="snimke/gost-hr-mob-27-putnik-dno.jpg" width="170"> | <img src="snimke/gost-hr-mob-28-postignuca.jpg" width="170"> |
| Putnik – vrh | Sredina | Dno | Postignuća |

**Dobro:** izbornik jezika, prekidači i postavke prevedeni; „Tvoji jezici“ pokazuje i izvorni i hrvatski naziv jezika.

**Nije dobro:**
- „Postani sponzor“ u zadanoj plavoj boji.
- Zamjenski tekst „Mjesto ili poštanski“ odrezan (nedostaje „broj“).
- **„još 2 do Drvo / Bakar / Kamen / Zlato“** – bez padeža; prijedlog oblika koji ga ne traži: „još 2 · razina Bakar“.
- „Prikaži na mreži“ je dvosmisleno (misli se: prikaži moj nadimak drugima).
- „Izbriši zavičaj“ uz polje „Matični kolodvor“; „Izbriši“ i „Obriši“ pomiješano.

---

## 5. Gost · PC širina (1280)

### 5.1 Hrvatski

| | |
|---|---|
| <img src="snimke/gost-hr-pc-01-bilanca.jpg" width="420"> | <img src="snimke/gost-hr-pc-02-bilanca-sredina.jpg" width="420"> |
| Bilanca | Bilanca – sredina |
| <img src="snimke/gost-hr-pc-03-dnevnik.jpg" width="420"> | <img src="snimke/gost-hr-pc-04-danas.jpg" width="420"> |
| Putni dnevnik | Danas |
| <img src="snimke/gost-hr-pc-05-pitanje.jpg" width="420"> | <img src="snimke/gost-hr-pc-06-odgovor.jpg" width="420"> |
| Pitanje | Odgovor |
| <img src="snimke/gost-hr-pc-07-duel.jpg" width="420"> | <img src="snimke/gost-hr-pc-08-prijatelji.jpg" width="420"> |
| Duel | Prijatelji |
| <img src="snimke/gost-hr-pc-09-ucenje.jpg" width="420"> | <img src="snimke/gost-hr-pc-10-putnik.jpg" width="420"> |
| Učenje | Putnik |

### 5.2 Njemački

| | |
|---|---|
| <img src="snimke/gost-de-pc-01-fahrgast.jpg" width="420"> | <img src="snimke/gost-de-pc-02-fahrgast-dno.jpg" width="420"> |
| Fahrgast | Fahrgast – dno |
| <img src="snimke/gost-de-pc-03-tagesbilanz.jpg" width="420"> | <img src="snimke/gost-de-pc-04-reisen.jpg" width="420"> |
| Tagesbilanz | Reisen |
| <img src="snimke/gost-de-pc-05-bahnhof.jpg" width="420"> | <img src="snimke/gost-de-pc-06-reisen-dan.jpg" width="420"> |
| Bahnhof | Stranica dana |
| <img src="snimke/gost-de-pc-07-konto-dijalog.jpg" width="420"> | |
| Dijalog računa | |

**Dobro (PC općenito):** navigacija je u zaglavlju i uvijek vidljiva; sadržaj je u jednom stupcu razumne širine; karta u bilanci je velika i na njoj se vide svi nazivi (i „Bayreuth“); kartica dana slaže podatke lijevo, postotak desno; pitanje i odgovor čitljivi su bez pomicanja.

**Nije dobro:**
- **Stranica je ~15 px šira od prozora** (širina sadržaja 1281–1285 px, a vidljivo 1266 px): zaglavlje računa s punom širinom zaslona ne oduzimajući okomiti klizač → pojavljuje se vodoravni klizač, a gumb jezika je uz sam rub. Na oba jezika, na svim ekranima.
- Putnik: pločice statistike u neujednačenim redovima (zadnji red napola prazan).
- Kolodvor: fotografija ostavlja prazan desni dio; stranica dana ima prazan treći stupac.
- Svi nalazi o tekstu s mobitela vrijede i ovdje (padeži, font „ć / đ“, stari pojmovi).

---

## 6. Prijavljen · hrvatski · mobitel

Nakon prijave vožnja gosta (355 km, 60 %) preuzeta je kao službena vožnja računa – **to radi ispravno**.

### 6.1 Danas

<img src="snimke/prij-hr-mob-01-danas.jpg" width="240">

**Dobro:** vožnja gosta je sačuvana; kartica dana, „Pokreni duel“, podnevni vlak i „Pozovi prijatelje“ logično su poredani; kvačica na ikoni računa pokazuje da je igrač prijavljen.

**Nije dobro:** „355 km do Bamberg“ (padež); „60 % trase osvojeno“ (nalaz 3).

### 6.2 Duel – popis, runda, pitanja

| | | | |
|---|---|---|---|
| <img src="snimke/prij-hr-mob-02-duel.jpg" width="170"> | <img src="snimke/prij-hr-mob-03-duel-runda.jpg" width="170"> | <img src="snimke/prij-hr-mob-04-duel-pitanje.jpg" width="170"> | <img src="snimke/prij-hr-mob-05-duel-tocno.jpg" width="170"> |
| Popis duela | Odabir područja | Pitanje | Točno |
| <img src="snimke/prij-hr-mob-06-duel-netocno.jpg" width="170"> | <img src="snimke/prij-hr-mob-07-duel-pitanje3.jpg" width="170"> | <img src="snimke/prij-hr-mob-08-duel-runda3.jpg" width="170"> | |
| Netočno | Pitanje 3 | Runda 3 | |

**Dobro:** „Runda 2 od 5 · Odaberi područje“ jasno kaže gdje je igrač; odabrani odgovor ima jasan okvir; točno / netočno razlikuju se bojom i znakom; nakon tri pitanja igra se vraća na pregled runde.

**Nije dobro:**
- U popisu piše samo **„Otvoreni duel“ – bez imena protivnika**; dva takva retka ne mogu se razlikovati.
- „Pokreni duel“ **odmah** počinje tražiti protivnika, bez ikakve potvrde ili objašnjenja.
- „Vožnje +1 ✓“ uz vozne karte – nejasno što znači.
- Sadržaj pitanja: pitanje otkriva odgovor („Kojim simbolom ≥ pišemo …“), nespretan tekst („izmjenjivač gravitacije“), pitanje o Stihlu u području Znanost (poglavlje 8).

### 6.3 Statistika

| | |
|---|---|
| <img src="snimke/prij-hr-mob-09-statistika.jpg" width="240"> | <img src="snimke/prij-hr-mob-10-statistika-dno.jpg" width="240"> |
| Vrh | Dno |

**Dobro:** devet pločica s glavnim brojkama; „Njemačka osvojena 91,8 %“ sada je ispravno; područja poredana od najjačeg; prekidač „od maks. / točno“.

**Nije dobro:**
- **Nazivi područja su odrezani** („Znanje i teh…“, „Sport i slob…“), iako bi stali u dva reda ili uz užu traku.
- Mnogo sklopljenih odjeljaka na dnu (Odgovori, Tijek, Vožnje, Najbolje vožnje, Karta, Nizovi, Radar, Duel) bez ikakvog sažetka u naslovu – ne zna se isplati li se otvarati.

### 6.4 Putnik

| | | | |
|---|---|---|---|
| <img src="snimke/prij-hr-mob-11-putnik-vrh.jpg" width="170"> | <img src="snimke/prij-hr-mob-12-putnik-kalendar.jpg" width="170"> | <img src="snimke/prij-hr-mob-13-putnik-postavke.jpg" width="170"> | <img src="snimke/prij-hr-mob-14-putnik-test.jpg" width="170"> |
| Vrh | Kalendar | Postavke | Test (prototip) |

**Dobro:** nadimak i „Račun i pretplata“ na vrhu; bodovi i razina s trakom napretka; pretplata s datumom isteka i dvije korisne poveznice; kalendar s kilometrima po danu; „Tvoji prijavljeni odgovori“ sa stanjem „provjerava se“.

**Nije dobro:**
- „prosinac 2026. · 8“ – broj nije objašnjen.
- **„Tvoji jezici“ pokazuje njemački, iako igrač igra na hrvatskom** – nije jasno odnosi li se to na sučelje ili sadržaj.
- „Pseudo-jezik [xx] uključen“ u odjeljku Test – igraču nerazumljivo (u redu ako odjeljak ostaje samo na testu).
- „Izbriši zavičaj“ ↔ „Matični kolodvor“; „Izbriši“ ↔ „Obriši“.

**Dijalog „Račun i pretplata“** (bez snimke – prikazuje e-adresu): pregledan je; stanje pretplate i odjava su jasni; i ovdje se stranica iza dijaloga pomiče.

### 6.5 Postignuća i Tvoja karta

| | | |
|---|---|---|
| <img src="snimke/prij-hr-mob-15-postignuca.jpg" width="220"> | <img src="snimke/prij-hr-mob-16-postignuca-popis.jpg" width="220"> | <img src="snimke/prij-hr-mob-17-karta.jpg" width="220"> |
| Postignuća | Popis | Tvoja karta |

**Dobro:** „Skoro postignuto“ na vrhu daje sljedeći cilj; kartice imaju razinu, udio igrača i napredak.

**Nije dobro:**
- **„Tvoja karta“ pokazuje 9,5 % / 6 od 81 / 1 dan, a Statistika 91,8 % i 33 vožnje** – karta čita podatke uređaja, statistika bazu. Prijavljenom igraču mora vrijediti baza.
- „još 10 do Bakar“, „još 6 do Kamen“ (padež).
- „Postignuća“ – „ć“ u tanjem fontu upravo u naslovu.

---

## 7. Prijavljen · njemački (mobitel) i PC širina (oba jezika)

### 7.1 Njemački, mobitel

| | | | |
|---|---|---|---|
| <img src="snimke/prij-de-mob-04-heute.jpg" width="170"> | <img src="snimke/prij-de-mob-02-duell.jpg" width="170"> | <img src="snimke/prij-de-mob-03-statistik.jpg" width="170"> | <img src="snimke/prij-de-mob-01-fahrgast.jpg" width="170"> |
| Heute | Duell | Statistik | Fahrgast |

**Dobro:** promjena jezika u zaglavlju odmah mijenja cijelo sučelje, bez odjave; svi tekstovi imaju par u oba jezika (vidi tablicu u poglavlju 8); Fahrgast je uredan – jezik, prekidači, bodovi, Erfolge, Abo, Fahrscheine.

**Nije dobro:**
- Heute: na karti „Lutherstadt“ odrezan desno, „cken“ lijevo, čvor između Jene i Bamberga bez naziva (Bayreuth); kružić preko „Mannheim“.
- Duell: dva retka „Offenes Duell“ bez imena protivnika.
- Statistik: „Wissen & Te…“, „Sport & Frei…“, „Kultur & Me…“, „Bunt gemis…“ odrezano.
- Fahrgast: „Fahrten +1 ✓“ nejasno; prekidači „Dunkel: aus“ (bez obruba) i „Ton: an“ (s obrubom) izgledaju kao dvije različite vrste gumba.

### 7.2 Njemački, PC

| | |
|---|---|
| <img src="snimke/prij-de-pc-01-heute.jpg" width="420"> | <img src="snimke/prij-de-pc-02-duell.jpg" width="420"> |
| Heute | Duell |
| <img src="snimke/prij-de-pc-03-statistik.jpg" width="420"> | <img src="snimke/prij-de-pc-04-fahrgast.jpg" width="420"> |
| Statistik | Fahrgast |
| <img src="snimke/prij-de-pc-05-erfolge.jpg" width="420"> | |
| Erfolge | |

### 7.3 Hrvatski, PC

| | |
|---|---|
| <img src="snimke/prij-hr-pc-01-danas.jpg" width="420"> | <img src="snimke/prij-hr-pc-06-duel.jpg" width="420"> |
| Danas | Duel |
| <img src="snimke/prij-hr-pc-02-statistika.jpg" width="420"> | <img src="snimke/prij-hr-pc-03-statistika-dno.jpg" width="420"> |
| Statistika | Statistika – dno |
| <img src="snimke/prij-hr-pc-04-putnik.jpg" width="420"> | <img src="snimke/prij-hr-pc-05-putnik-postavke.jpg" width="420"> |
| Putnik | Putnik – postavke |

**Dobro:** Danas / Heute na PC-u je najbolji ekran – velika karta s cijelom trasom i svim nazivima, ispod kartica dana i velik gumb duela; Statistika s pločicama u dva reda po šest i dugim trakama je pregledna; Putnik slaže bodove i Postignuća u jedan red; kalendar s kilometrima; Erfolge s „Fast geschafft“ i tri kartice u redu.

**Nije dobro:**
- Vodoravni klizač (stranica šira od prozora) – na svim ekranima.
- Statistika hr: **„Sport i slobodno …“ je odrezano i na PC-u**, gdje mjesta ima napretek – širina stupca naziva je premala.
- Duel: popis duela je vrlo širok i prazan; dva „Otvoreni duel“ bez imena.
- Putnik – postavke: „Tvoji jezici: Deutsch (Deutschland) · njemački“ dok je sučelje hrvatsko.
- Statistika – dno: osam sklopljenih odjeljaka zaredom bez sažetka.

---

## 8. Prijevod: njemački ↔ hrvatski

**Zaključak:** hrvatsko sučelje je **cjelovito** – na svim pregledanim ekranima svaki njemački tekst ima hrvatski par i nigdje nije ostao njemački tekst sučelja. Značenje je svugdje isto. Greške su u **gramatici umetnutih imena**, **rodu** i nekoliko nespretnih izraza.

### 8.1 Usporedba glavnih pojmova (u redu)

| Njemački | Hrvatski | Ocjena |
|---|---|---|
| Heute · Freunde · Duell · Reisen · Lernen | Danas · Prijatelji · Duel · Putovanja · Učenje | ✅ |
| Fahrgast | Putnik | ✅ |
| Konto & Abo | Račun i pretplata | ✅ |
| Sprache der Oberfläche / Weitere Spracheinstellungen | Jezik sučelja / Više postavki jezika | ✅ |
| Dunkel: aus · Ton: an | Tamno: isključeno · Zvuk: uključen | ✅ |
| Bahnpunkte · Stufe 9 | željeznički bodovi · razina 9 | ✅ |
| Erfolge | Postignuća | ✅ |
| Dein Abo · endet am 20.12.2026 · Verwalten | Tvoja pretplata · završava 20. 12. 2026. · Upravljaj | ✅ |
| Komplette Statistik › · Alle Tage im Fahrtenbuch › | Potpuna statistika › · Svi dani u putnom dnevniku › | ✅ |
| Fahrscheine · Details | Vozne karte · Detalji | ✅ |
| Mittagszug 12:31–12:43 | Podnevni vlak 12:31–12:43 | ✅ |
| Duell starten · Freund herausfordern | Pokreni duel · Izazovi prijatelja | ✅ |
| Duelle · Rangliste · Wertung | Dueli · Ljestvica · Ocjena | ✅ |
| Offenes Duell · Du bist dran · Runde 3 von 5 | Otvoreni duel · Na redu si · runda 3 od 5 | ✅ |
| abgelaufen (24 Stunden ohne Zug) – zählt nicht | isteklo (24 sata bez poteza) – ne broji se | ✅ |
| Ergebnis teilen · Nochmal fahren – nur zum Spaß | Podijeli rezultat · Vozi ponovno – samo iz zabave | ✅ |
| Freunde einladen · Neue Fahrkarten in 11 h 41 min | Pozovi prijatelje · Nove vozne karte za 11 h 41 min | ✅ |
| Mehr zum Tag | Više o danu | ✅ |
| Offizielle Fahrten · km gesamt · Weiteste Fahrt | Službene vožnje · km ukupno · Najdulja vožnja | ✅ |
| Deutschland erobert · Serie (Tage) · Längste Serie | Njemačka osvojena · Niz (dani) · Najduži niz | ✅ |
| Geblitzt · Ø pro Tag · Bester Tag | Uhvaćen radarom · Ø dnevno · Najbolji dan | ✅ |
| Stark · Ausbaufähig · Bereiche | Jako · Ima prostora · Područja | ✅ |
| Geografie, Wissen & Technik, Sport & Freizeit, Natur & Tiere, Kultur & Medien, Bunt gemischt, Alltag, Regional, Essen & Zuhause | Geografija, Znanje i tehnika, Sport i slobodno vrijeme, Priroda i životinje, Kultura i mediji, Šareno izmiješano, Svakodnevica, Regionalno, Hrana i dom | ✅ |
| Seltenste Antworten · Fahrzeuge | Najrjeđi odgovori · Vozila | ✅ |
| Replay · 3/8 | Snimka · 3/8 | ✅ |
| Ein Spiel von dabrory.games · Prototyp · Impressum · Datenschutz | Igra tvrtke dabrory.games · prototip · Impresum · Zaštita podataka | ✅ |
| Heimatbahnhof · Bahnhofsseite | Matični kolodvor · Stranica kolodvora | ✅ |

### 8.2 Što treba ispraviti

| Hrvatski sada | Problem | Prijedlog |
|---|---|---|
| „Polazak iz Magdeburg“, „Danas od Magdeburg“, „355 km do Bamberg“ | ime u nominativu iza prijedloga | oblik bez padeža: „Polazak: Magdeburg“, „Danas: Magdeburg → Saarbrücken“, „355 km · cilj Bamberg“ |
| „još 2 do Drvo / Bakar / Kamen / Zlato“ | isto, uz naziv razine | „još 2 · razina Bakar“ |
| „Danas si već vozio“, „Prošao si“ | muški rod | „Današnja je vožnja odvožena“, „Prijeđeno:“ |
| „Na dan“ | nespretno | „Tog dana“ ili „Dan“ |
| „Prikaži na mreži“ | dvosmisleno (internet / mreža pruga) | „Prikaži me drugim igračima“ |
| „Izbriši zavičaj“ uz „Matični kolodvor“ | dva naziva za isto | „Izbriši matični kolodvor“ |
| „Izbriši“ / „Obriši“ | neujednačeno | svugdje „Izbriši“ |
| „dnevni trokut“, „Bundesliga“, „Regio-liga“ | zastarjeli pojmovi (i u njemačkom izvorniku) | ukloniti na oba jezika |
| „Mjesto ili poštanski“ | odrezano | kraći tekst: „Mjesto ili pošt. broj“ |
| naslov kartice preglednika „WieWeit? – Quiz“, logo „– Quiz“ | ostaje njemački / engleski na hr | „WieWeit? – kviz“ |
| „Pseudo-jezik [xx] uključen“ | nerazumljivo igraču | samo na testu, ili sakriti |
| „Aletschgletscher“ | odgovor nije preveden | „ledenjak Aletsch“ |
| „Saale most“ | nespretno | „most na Saali“ |
| „bobby car“, „kabriolet“, „romobil“, „pješice“ ↔ „Fizioterapija“, „Karlov most“ | neujednačeno veliko / malo početno slovo odgovora | jedno pravilo za sve odgovore |

### 8.3 Njemački

Njemački je izvornik i uredan je. Tri sitnice: „1 Tage in Folge“ (→ „1 Tag“), „Kein Passwort.“ (preškrto), „Wie das Spiel (Deutsch (Deutschlar“ (dvostruke zagrade, odrezano).

### 8.4 Sadržaj pitanja (za pregled sadržaja, nije UI)

- „Stari most“ je na hrvatskom odbijen, a predložen je „Saale most“.
- Procjene rijetkosti: „krov“ kao „vrlo rijedak“; „Fizioterapija“, „Münster“, „Beč“ kao „rijedak“; „Am häufigsten: Watzmanngletscher / Benziner / Estrich / Fahrrad, Traktor“ – ne odgovara onome što bi igrači stvarno upisali.
- Duel: pitanje otkriva odgovor („Kojim simbolom ≥ pišemo …“); nespretan izraz „izmjenjivač gravitacije“; pitanje o Stihlu u području Znanost.
- Izbornik jezika nudi samo 8 jezika (de-DE / AT / CH, en-AU / CA / GB / US, hr-HR).

---

## 9. Svi nalazi po prioritetu

### A – ispraviti prije lansiranja

1. Font: „ć“ i „đ“ u zamjenskom, tanjem fontu (cijelo hr sučelje; isto će vrijediti za druge jezike s dijakritikom).
2. PC: stranica 15 px šira od prozora – vodoravni klizač.
3. „60 % der Strecke erobert“ – oznaka ne odgovara onome što se mjeri (polja, ne kilometri).
4. „Tvoja karta“ kod prijavljenog čita uređaj umjesto baze (9,5 % ↔ 91,8 %).
5. Hrvatski padeži uz imena kolodvora i razina (preoblikovati rečenice da padež nije potreban – rješava i ostale jezike).
6. Stari pojmovi na stranicama Putovanja / Kolodvori (Bundesliga, Regio-Liga, Tagesdreieck) i „Jetzt spielen“ nakon odvožene vožnje.
7. Istek vremena ↔ preskakanje: ista poruka; stoperica na 1 s nevidljiva.
8. „355 km bis Bamberg“ ↔ dnevnik završava na Bayreuthu.

### B – vidljivo, ali ne smeta igri

9. Karta: vozilo preko naziva, nazivi odrezani na rubu, čvor preko naziva, „Bayreuth“ bez naziva na mobitelu.
10. „Ganze Strecke“ zumira bliže od „Kamera folgt“; boje polja se mijenjaju između pogleda.
11. Prijelazni izgled na početku pitanja (skok izgleda); „Verbinde …“ pri učitavanju.
12. Učenje: 5–9 s učitavanja.
13. Duel: „Otvoreni duel“ bez imena protivnika; „Pokreni duel“ odmah traži protivnika.
14. Statistika: odrezani nazivi područja (i na PC-u); osam sklopljenih odjeljaka bez sažetka.
15. Dijalog računa: stranica iza njega se pomiče; gost vidi velik gumb „Abo“.
16. Nema izlaza iz službene vožnje.
17. Steckbrief kolodvora bez oznaka redova; fotografije spore.
18. „Tvoji jezici“ pokazuje njemački uz hrvatsko sučelje.

### C – sitnice

19. Lomljenje: „+46 km“, „Stufe 1 / razina 1“, naslov „FAHRT DES TAGES · TAG 38 …“, ⓘ u zasebnom redu, kartica kolodvora u dva reda.
20. Točkica preskočenog pitanja sitna („c“).
21. „1 Tage in Folge“; „123 · Zahlen“ dvaput; „Abbrechen“ u vlastitom redu.
22. Putokaz kao povijest, u dva reda.
23. „Sponsor werden / Postani sponzor“ u zadanoj plavoj; prekidači Dunkel / Ton različitog izgleda; „Dezember 2026 · 8“ bez objašnjenja; „Fahrten +1 ✓“ nejasno.
24. PC: neujednačeni redovi pločica u Putniku; prazan prostor uz fotografiju kolodvora i na stranici dana.
25. Naslov kartice preglednika i „– Quiz“ u logu ne prate jezik.
26. Hrvatski izrazi iz tablice 8.2.

---

## 10. Što nije provjereno

- Osnivanje lige, izazov prijatelju poveznicom, dijeljenje rezultata (otvara sustavski dijalog).
- Plaćanje i promjena pretplate; brisanje računa.
- „Više postavki jezika“ (nije snimljeno); poruka neposredno nakon prijave (prijavu je obavio Kresimir).
- Prava tipkovnica na mobitelu (prekriva li polje za unos), čitač zaslona, tamni način.
- Ostali jezici (en i dr.); stvarni uređaji – sve je rađeno u pregledniku s oponašanom širinom.
- Cijeli duel do kraja (odigrana je jedna runda).

## 11. Tragovi na testnom računu

- Službena vožnja dana 38 (355 km, 60 %) – odvozio ju je ovaj pregled.
- Otvoreni duel protiv „Protivnik“ – stoji na rundi 3 od 5, na potezu je Kresimir-Test.
- Jezik sučelja vraćen je na hrvatski (hr-HR).
- Napredak u Učenju iz gostujućeg dijela ostao je lokalno u pregledniku.

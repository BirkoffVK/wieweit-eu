# Sprint 72 – UI/UX pregled: test.wieweit.com i admin.wieweit.com

Pregled: 7. 12. 2026. (dan 37). Status: **8. 12. svi podsprintovi izvedeni u kodu** (redom 01, 03, 02, 08, 09, 04, 05, 06, 10, 11, 12, 07); zapis „Izvedeno“ ispod svakog. SQL izveden (Done/). Build + deploy igre, Workera i admina radi Kresimir.

## Kako je pregledano

- **test.wieweit.com** – kao gost (de-DE) i kao prijavljeni korisnik (hr-HR, račun Kresimir-Test), na PC-u (1024 i 1280 px) i na mobitelu (375 × 812 px, emulacija).
- **admin.wieweit.com** – prijavljen kroz Cloudflare Access, sučelje hr-HR, na PC-u (1280 px) i na mobitelu (375 px). Samo čitanje: ništa nije spremano ni pokretano.
- Odigrano: jedna službena vožnja dana (Göttingen, 328 km, 57 %), početak vožnje „samo iz zabave“ na mobitelu, jedno pitanje u Lernen, tri pitanja duela.
- Screenshotovi su ostali u Claudeovoj sesiji, nisu spremljeni u repozitorij.

**Ostalo iza pregleda na testnom računu:** službena vožnja dana 37 i otvoreni duel protiv „Protivnik“ (runda 2 od 5).

## Što nije provjereno

- Osnivanje lige, izazov prijatelju, dijeljenje rezultata, plaćanje pretplate, zvuk.
- Jezici osim de-DE i hr-HR; tablet.
- Pravi mobitel s tipkovnicom (emulacija ne pokazuje koliko tipkovnica pokriva pitanje).
- U adminu: spremanje, generatori, izvoz/uvoz paketa, stvaranje i brisanje testnih podataka.
- Čitač ekrana (provjerena su samo imena elemenata u stablu pristupačnosti).

## Što radi dobro (ne dirati)

Tamni način; povratna informacija na odgovore u vožnji, duelu i Lernen; stranica postignuća; kartica za provjeru odgovora u adminu s tipkovničkim prečacima; „Brojevi“ u adminu.

---

# Dio A – igra (test.wieweit.com)

## 72-01 Početak vožnje i preskakanje pitanja

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| „Los geht's“ na kartici „So geht's“ samo zatvara karticu; igra kreće tek na „Abfahrt in Göttingen“. Na ekranu su dva jednako jaka žuta gumba. | Gumb radi ono što piše; jedna glavna radnja po ekranu. | „Los geht's“ pokreće vožnju, ili se zove „Verstanden“ i nije glavni gumb. |
| Kartica „So geht's“ prikazuje se i nakon odigrane vožnje (kod „Nochmal fahren“). | Upute samo dok trebaju. | Prikazati samo prije prve vožnje; poslije je dostupna preko „?“. |
| „Nächste Frage“ tijekom pitanja preskače pitanje bez potvrde (0 km, „Signalstörung – der Zug steht“). Isti natpis poslije odgovora znači „dalje“. | Sprečavanje pogrešaka; isti natpis = ista radnja. | Tijekom pitanja „Überspringen“ kao sporedan gumb, s potvrdom ili „poništi“ nekoliko sekundi. |
| Štoperica stoji na „30 s“ (sivo) dok igrač ne počne tipkati; nigdje ne piše da čeka. | Vidljivost stanja sustava. | Kratka oznaka „počinje s prvim slovom“ ili vidljivo odbrojavanje vremena čitanja. |
| Preskočeno pitanje i buduće pitanje imaju istu sivu točkicu u nizu od 8. | Stanje se mora razlikovati. | Preskočeno označiti drukčije (npr. prekrižena ili s upozorenjem). |

**Izvedeno 8. 12. (kod, čeka build + deploy):** kartica „So geht's“ ima sporedan gumb „Verstanden“ (ključ `intro.verstanden`, `intro.los` uklonjen); uvod se označi viđenim i pri „Abfahrt“; tijekom pitanja „Überspringen“ → drugi dodir u roku od 3 s „Wirklich überspringen?“ (`frage.ueberspringen`, `frage.ueberspringen_sicher`); štoperica za vrijeme čitanja „30 s · Start in 5 s“ (`frage.uhr_startet`); preskočeno pitanje = točkica s crvenim isprekidanim rubom. Napomena: štoperica ne čeka na prvo slovo – kreće nakon vremena čitanja (`lesezeit_s`), nalaz je bio krivo protumačen. Prijevodi novih ključeva upisani u sve potpune jezične datoteke (32 + de-DE; sr-ME samo „Razumijem“, ostale datoteke „samo razlike“ nasljeđuju osnovu); `intro.los` uklonjen svugdje – build ih prenosi u bazu (`texte-sync`, novi ključevi).

## 72-02 Karta tijekom vožnje

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Natpisi kolodvora: u „Kamera folgt“ presitni za čitanje; u „Ganze Strecke“ i u replayu ogromni i preklapaju se (Eisenach/Erfurt, Weimar/Jena). | Čitljivost. | Veličinu natpisa vezati uz ekran, ne uz zum karte; sakriti natpise koji se sudaraju. |
| „Ganze Strecke“ zumira bliže nego „Kamera folgt“, umjesto da pokaže cijelu trasu. | Kontrola radi ono što obećava. | „Ganze Strecke“ = cijela prijeđena trasa stane u okvir. |
| Tijekom pitanja karta nestane, nakon odgovora se vrati, pa cijeli ekran skače. Na PC-u je ispod pitanja prazan prostor. | Stabilan raspored. | Na PC-u karta stalno vidljiva; na mobitelu rezervirati njezinu visinu. |
| Nakon zadnjeg pitanja oznaka na karti kaže „Lauf an der Pegnitz“, a pozdrav ispod „Grüß Gott! Nürnberg“. | Dosljednost prikaza. | Pozdrav prikazati tek kad animacija stigne do tog kolodvora, ili uskladiti oba. |
| Escape ne zatvara panel „Wie weit komme ich?“. | Standardne tipke. | Escape zatvara panel. |
| Replay na ekranu rezultata zumira toliko da se ne vidi gdje je vlak u Njemačkoj. | Kontekst. | Replay u prikazu cijele trase. |

**Izvedeno 8. 12. (kod, čeka build + deploy):**
- Natpisi kolodvora i malih mjesta imaju stalnu veličinu na ekranu (12,5 px, odabrani 15 px, mala mjesta 11 px) bez obzira na zum (`Karte.tsx` mjeri kartu u px); natpis koji bi se preklopio s važnijim prvo se pokuša s druge strane točke, inače se ne crta (redom: Von/Nach, prijeđeni kolodvori, ostali, mala mjesta). Vrijedi za sve karte (vožnja, rezultat, statistika).
- „Ganze Strecke“: kadar najmanje 320 jedinica širok – nikad bliže od „Kamera folgt“.
- Karta tijekom pitanja (odluka Kresimira 8. 12.): **ostaje bez karte** (60-10) – namjerno.
- Pozdrav kolodvora (kartica s „Grüß Gott! …“) tek za kolodvore koje je vlak stvarno prošao; redak „Neu: …“ i dalje javlja osvojena polja (polje se osvaja na granici, prije kolodvora).
- Escape zatvara panel „Wie weit komme ich?“.
- Replay (odluka Kresimira 8. 12.): prvi prolaz cijela trasa, drugi blizak zum na vozilo.

## 72-03 Ekran rezultata (Tagesbilanz)

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Na mobitelu kartica rezultata pokazuje samo „57 %“; datum, trasa i „328 km bis Nürnberg“ vide se samo na PC-u. | Isti sadržaj na svim uređajima. | Na mobitelu vratiti redak s trasom i kilometrima. |
| „57 %“ nema oznaku čega (objašnjenje je iza ⓘ). | Broj bez oznake nije informacija. | Npr. „57 % der Strecke“. |
| Sedam gumba podjednake težine: Ergebnis teilen, Nochmal fahren, Duell starten, Freunde einladen, Fahrten sichern, Bahnpunkte, Deine Statistik. | Vizualna hijerarhija. | Jedan glavni gumb („Ergebnis teilen“), ostalo sporedno ili niže. |
| Gostu je „Duell starten“ najveći gumb na ekranu, a onemogućen je. | Onemogućen gumb ne smije biti glavni. | Gostu gumb otvara prijavu („Duell starten – mit Konto“). |
| „Fahrten sichern“ stoji sam u praznoj kartici. | Bez praznih okvira. | Spojiti s retkom prijave ili dati rečenicu objašnjenja. |
| „Dein Logo hier? Sponsor werden“ stoji iznad rezultata. | Sadržaj igrača prije oglasa. | Premjestiti ispod rezultata ili u podnožje. |
| Nakon „Zur Tagesbilanz“ stranica se otvorila pomaknuta na dno (Fahrtenbuch), ne na vrh. | Novi ekran počinje od vrha. | Pomak na vrh pri prijelazu. |
| „Italien“ kao zemlja za odmor označena je „sehr selten“ (oznaka dolazi od vozila, ne od stvarne rijetkosti). | Naziv mora odgovarati onome što igrač vidi. | Provjeriti nazive stupnjeva ili ih vezati uz kilometre („+77 km“). |

**Izvedeno 8. 12. (kod, čeka build + deploy):**
- Mobitel: kartica rezultata opet pokazuje datum, trasu i „328 km bis …“ – uzrok je bio CSS (kasnije pravilo `es-grid` prepisivalo je mobilni jedan stupac, lijevi stupac dobivao 0 px).
- Ispod postotka oznaka „der Strecke erobert“ (`bilanz.proz_oznaka`).
- Hijerarhija (odluka Kresimira 8. 12.): **duel ostaje jedina žuta radnja** (56-05a); Podijeli / Vozi ponovno ostaju mali u kartici.
- Gost: „⚔️ Duell starten – mit Konto“ (`duell.starten_mit_konto`) otvara prijavu umjesto onemogućenog gumba (Tagesbilanz i kartica duela na Heute); napomena „Duelle starten mit Konto“ za gosta otpada.
- „Fahrten sichern“: u kartici rečenica „Anmelden – deine Fahrten auf allen Geräten“ (postojeći ključ `konto.anmelden_titel`).
- Sponzor (odluka Kresimira 8. 12.): ponuda „Dein Logo hier? Sponsor werden“ premještena ispod Putnog dnevnika; prodani logo ostaje uz vozilo.
- Pomak (odluka Kresimira 8. 12., zamjenjuje Sprint 58): nakon vožnje Tagesbilanz počinje od vrha; dnevnik otvoren ispod, bez automatskog pomaka.
- „Italien sehr selten“: oznaka NE dolazi od vozila – to je rijetkost odgovora s popisa (`seltenheit_start` ≥ 0,8, prikaz u vožnji dok server nema udio igrača). Pitanje je sadržaja (procjena rijetkosti), ne sučelja – ostaje za provjeru sadržaja.
- Prijevodi novih ključeva u svim potpunim jezičnim datotekama.

## 72-04 Duel

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| „1000 Poredak“ na kartici i „1000. mjesto“ u duelu – ocjena je prikazana kao mjesto na ljestvici. | Točnost naziva. | „Ocjena 1000“; mjesto tek kad igrač uđe na ljestvicu. |
| „Statistika“ izgleda kao kartica uz „Dueli“ i „Ljestvica“, a vodi na opću statistiku vožnji. | Kartice mijenjaju sadržaj na mjestu. | Prava kartica sa statistikom duela, ili poveznica izvan trake s karticama. |
| Prazne kartice (Dueli, Lige) nemaju nikakav tekst. | Prazno stanje objašnjava što dalje. | „Još nema duela – pokreni prvi.“ |
| Izbor kategorije na početku runde nema uputu. | Uvijek reći što se traži. | Naslov „Odaberi područje“. |
| Štoperica kreće čim se pitanje pojavi. Jednom prvi klik na odgovor nije prošao (treće pitanje, odmah nakon prikaza) – nije ponovljeno. | Sprečavanje pogrešaka. | Provjeriti postoji li namjerna kratka blokada; ako da, prikazati je. |
| Gost: „Duell starten“ i „Freund herausfordern“ izgledaju onemogućeno, objašnjenje je sitnim tekstom iznad. | Onemogućeno mora reći zašto, na samom gumbu. | Gumb vodi na prijavu. |

**Izvedeno 8. 12. (kod čeka build + deploy igre; SQL izveden i u `Done/`):**
- Ocjena (Elo) više nije „mjesto“: de „Wertung 1000“, hr „Ocjena 1000“, en „Rating 1000“ … u svim jezicima (9 ključeva: `duell.st_rang`, `duell.rang_text`, `duell.rang_aenderung`, `duell.st_verlauf_sr`, `duell.st_rang_max`, `tipp.duell_rang_max`, `tipp.duell_rang_label`, `tipp.duell_platz`, `tipp.duell_rangliste`); „Platz / Mjesto“ na ljestvici ostaje. SQL `Done/20261208140000_sprint72_04_duell_wertung.sql` (prijevodi qa = 'ki').
- Kartice duela: samo „Duelle · Rangliste“; „Statistik ›“ je poveznica desno (vodi na stranicu Statistik).
- Prazan popis duela: „Noch keine Duelle – starte dein erstes.“ (`duell.liste_leer`). Lige su već imale tekst (`ligen.leer`).
- Izbor područja: „Runde 1 von 5 · Wähle ein Gebiet“ (`duell.gebiet_waehlen`).
- Prvi klik: namjerne blokade nema (odgovor se šalje odmah, gumbi zaključani tek nakon slanja). Odabrani odgovor je imao samo tanki rub dok server provjerava – sada podloga i deblji rub, da se odmah vidi da je dodir prošao.
- Gost: umjesto dva onemogućena gumba jedan „⚔️ Duell starten – mit Konto“ koji otvara prijavu; sitna napomena iznad otpada.

## 72-05 Profil (Fahrgast / Putnik) i račun

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Tri izbornika jezika s kružnim opcijama: „Muttersprache: Wie die Oberfläche“, „Sprache der Oberfläche: Wie das Spiel“, „Sprache der Fragen: Wie die Oberfläche“. | Razumljive opcije. | Jedan izbornik „Jezik“ i „Napredno“ za ostalo. |
| Polje nadimka je sirovo HTML polje; uz „Ort“ stoji prazan gumb bez natpisa. | Dosljedan izgled kontrola. | Polja u stilu ostatka aplikacije; prazan gumb ukloniti ili mu dati sadržaj. |
| „Obriši sve spremljene vožnje“ i „Obriši današnje vožnje“ (testni dio) izgledaju kao obični gumbi. | Opasne radnje se vizualno razlikuju. | Crveni obrub i potvrda. |
| Dijalog „Konto & Abo“ miješa prijavu, pretplatu, preuzimanje i brisanje podataka; „Odjava“ i „Obriši račun …“ izgledaju kao ostali gumbi. | Grupiranje po namjeri; opasno odvojeno. | Brisanje računa na dno iza razmaka, crveno. |
| Ikona osobe na PC-u odmah otvara dijalog preko profila; na mobitelu otvara samo profil. | Isto ponašanje na svim uređajima. | Ikona otvara profil; dijalog samo na „Konto & Abo“. |
| Na mobitelu profil nema „natrag“ ni putanju, a u donjoj navigaciji ništa nije označeno. | Korisnik zna gdje je. | Ista putanja „Heute › Fahrgast“ kao na PC-u. |
| Statistika kaže „0 % Njemačka osvojena“, rezultat dana „8,7 % Deutschlands erobert“, profil gosta „9 %“. | Isti podatak – isti broj. | Jedan izvor i jedno zaokruživanje. |
| Na kartici „Postignuća“ značke prekrivaju naslov na širini oko 640 px. | Ništa se ne smije preklapati. | Značke ispod naslova na uskim širinama. |

**Izvedeno 8. 12. (kod čeka build + deploy igre; SQL izveden i u `Done/`):**
- Jezik: na vidiku samo „Sprache der Oberfläche“ (+ tema); materinji jezik (Lernen) i jezik pitanja pod „Weitere Spracheinstellungen“ (`fahrgast.sprache_mehr`). Zadane opcije kažu koji je to jezik: „Wie das Spiel (Deutsch)“, „Wie die Oberfläche (Hrvatski)“ – bez kruga.
- Polje nadimka u stilu ostalih polja. „Prazan gumb uz Ort“ – u kodu je ondje izbornik zemlje (Deutschland / Österreich / Schweiz); dobio je granicu širine. Ako se i dalje vidi prazan, treba snimka.
- Opasne radnje: brisanje računa / podataka na dnu dijaloga iza crte, crveni obrub (potvrda ostaje puni crveni gumb); u testnom dijelu „Obriši sve / današnje vožnje“ crveni obrub, potvrde crvene (prije žute).
- Ikona osobe: ponašanje ne ovisi o uređaju nego o prijavi – gost otvara dijalog prijave („Anmelden“), prijavljeni profil. Pregled je na PC-u bio gost, na mobitelu prijavljen. Ostaje.
- Fahrgast / upute otvoreni izravno (adresa, osvježavanje): put „‹ Heute › Fahrgast“ i označen „Heute“ u navigaciji; Karte / Erfolge / Statistik „‹ Heute › Fahrgast › …“.
- „0 % Deutschland erobert“: tablica `spiel_felder` u bazi bila je **prazna** – statistika i Erfolgi površine računali su s 0. Napunjena iz builda (81 polje, 356.338 km²; SQL `Done/20261208150000_sprint72_05_spiel_felder.sql`). Skripta `npm run supabase:erfolge` upisivala je redni broj polja umjesto šifre – ispravljena. Osvojeni dio zemlje svugdje s jednom decimalom (`landProzText`). Tagesbilanz i dalje računa iz vožnji na ovom uređaju, statistika iz baze – može se razlikovati kod drugog uređaja.
- Erfolge-kartica: dva stupca tek od 720 px, značke se nikad ne crtaju preko naslova.
- Erfolgi koji ovise o površini vjerojatno nisu dodijeljeni dok je tablica bila prazna – **odluka Kresimira 8. 12.: ništa se ne dodjeljuje naknadno** („samo dodaj“, novi događaji računaju ispravno).

## 72-06 Jezik i tekstovi sučelja

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Poruka nakon prijave na njemačkom u hrvatskom sučelju: „Angemeldet ✓ Deine Fahrten von diesem Gerät wurden übernommen.“ | Dosljednost jezika. | Prevesti ključ. |
| „Tvoji jezici: Deutsch (Deutschland)“ u hrvatskom sučelju. | Isto. | Naziv jezika na jeziku sučelja ili provjeriti što polje pokazuje. |
| Adresa ostaje `/de/…` i kad je sučelje hrvatsko. | Adresa odgovara sadržaju. | Odluka: preusmjeriti na `/hr/` ili prihvatiti. |
| Prijevodi odgovora na hrvatski mjestimice doslovni („ljubavni kostić“, „pčelinji ubod“, „svinjsko uho“). | Sadržaj, ne sučelje. | Proslijediti u provjeru prijevoda, nije dio ovog sprinta. |

**Izvedeno 8. 12. (kod čeka build + deploy igre):**
- Poruka nakon prijave / odjave / brisanja: sprema se kao ključevi (ne gotov tekst) i slaže tek pri prikazu – nakon osvježavanja na jeziku računa (prije: tekst složen na jeziku gosta, de-DE). Ključ je bio preveden; problem je bio trenutak slaganja.
- „Tvoji jezici“ (odluka Kresimira 8. 12.): izvorni naziv + naziv na jeziku sučelja, kad se razlikuje – „Deutsch (Deutschland) · njemački“ (Intl, bez novih tekstova). Prijevod natpisa je točan (izvor „Deine Sprachen“).
- Adresa `/de/` (odluka Kresimira 8. 12.): **ostaje** – označava igru (kartu), ne jezik sučelja.
- Prijevodi odgovora: nije dio ovog sprinta (provjera sadržaja).

## 72-07 Lernen, Reisen i sitnice izgleda

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Lernen: na popisu linija nedostaju ikone (ostaje prazan prostor lijevo od naziva); u detalju linije ikona postoji („123“). | Dosljednost. | Vratiti ikone na popis. |
| Lernen: kviz nema gumb za izlaz. | Korisnik uvijek može izaći. | „× Prekini“ kao u vožnji. |
| Reisen i stranice kolodvora: slike se učitavaju kasno, do tada stoji sivi okvir. | Vidljivost stanja. | Boja ili zamućena sličica dok se slika učitava. |
| Zaglavlje i podnožje razlikuju se između igre i stranica Reisen (pomak zaglavlja, drugi sadržaj podnožja). | Dosljednost. | Jedno zaglavlje i jedno podnožje. |
| Poveznice u zadanoj plavoj boji preglednika: „Reisen“ u rezultatu, „Sponsor werden“, „Stranica kolodvora“. | Dosljedan izgled poveznica. | Stil poveznice iz sustava. |
| Na mobitelu nema gumba za zvuk (na PC-u postoji). | Iste mogućnosti na svim uređajima. | Zvuk u profil ili u zaglavlje. |
| Gumbi glavne navigacije nemaju ime u stablu pristupačnosti (samo unutarnji tekst). | Pristupačnost. | Provjeriti čitačem ekrana. |

**Izvedeno 8. 12. (kod čeka build igre + deploy Workera):**
- Lernen, popis linija: oznaka linije imala je bijela slova bez pozadine (pozadina samo u detalju linije) – sada u boji linije.
- Lernen, kviz: „✕ Abbrechen“ desno u retku broja pitanja – natrag na liniju; već dani odgovori ostaju spremljeni, vožnja (i Kontrolni kolodvor) se ne broji.
- Reisen / stranice kolodvora: slika dok se učitava ima rezervirano mjesto u boji igre (prijelaz teal → siva) i stalan omjer 3 : 2 – bez sivog praznog okvira i bez skakanja.
- Poveznice u igri bez klase (npr. „Reisen“ u rezultatu) i `a.klein` („Stranica kolodvora“) u boji sustava `--link`; „Sponsor werden“ već ima svoj stil (`.sp-frei`).
- Zvuk na mobitelu: ispod 400 px 🔊 nije u zaglavlju (namjerno), a nije bio ni u Fahrgastu (bio je u bivšoj stranici „Mehr“) – sada u Fahrgastu uz temu.
- Navigacija: ime gumba je vidljivi natpis (+ skriveni broj duela) – to jest ime u stablu pristupačnosti; `aria-label` bi sakrio broj. Nije nalaz; čitačem ekrana nije provjereno.
- Zaglavlje / podnožje igra ↔ Reisen: oba iz istog izvora (`kopf.css`, iste klase); podnožje Reisena namjerno ima i poveznice Arhiv / Kolodvori. Pomak zaglavlja iz koda nije vidljiv – treba snimka ako se još vidi.

---

# Dio B – admin (admin.wieweit.com)

## 72-08 Brzina i stanje učitavanja

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Svaka stranica se učitava 3–7 s. | Odziv sustava. | Vidi sljedeći redak. |
| U mreži svako predučitavanje stranice vraća 404: `…/__next.<stranica>.__PAGE__.txt` (npr. `/inhalte/antworten/__next.inhalte.antworten.__PAGE__.txt`). Vjerojatan uzrok sporosti – **nije potvrđeno**. | – | Provjeriti build/deploy (nazivi datoteka statičkog izvoza na Cloudflareu). |
| „Plan igre“ je za vrijeme učitavanja potpuno prazan; ostale stranice pišu „Učitava se …“. | Uvijek pokazati stanje. | Ista oznaka učitavanja svugdje. |
| Naslov kartice preglednika je „admin.titel“. | Neprevedeni ključ. | Naslov po stranici („Editor – WieWeit Admin“). |

**Izvedeno 8. 12. (kod, čeka build + deploy admina i igre):**
- 404 potvrđen: Next 16 statični export sprema podatke za predučitavanje u podmape (`__next.inhalte/antworten/__PAGE__.txt`), a preglednik traži `__next.inhalte.antworten.__PAGE__.txt`. Nova skripta `web/scripts/next-segmente.mjs` nakon builda doda kopije pod nazivom s točkama – `postbuild` u admin-app i web te zadnji korak `build:alle`. Isti problem imala je i igra (`/de/`, impressum, datenschutz). Je li to i uzrok sporosti, vidi se nakon deploya.
- Plan igre: dok podaci ne stignu „Učitava se …“ (`allgemein.laedt`) – Generator je do tada vraćao `null` (prazna stranica).
- Nakon deploya (Kresimir 8. 12.): admin općenito brži; ostale dvije spore stranice:
  - Pitanja: „canceling statement due to statement timeout“ – `admin_fragen_uebersicht` spajao Katalog bez `zielgruppe` (odgovori dvostruko, brojke prevelike) i Duel preko 400 tisuća tekstova. Novo: Katalog 2,16 s → 0,86 s, Duel 1,7 s → 0,58 s.
  - Plan igre: `admin_zielgruppen_uebersicht` i `admin_generator_stand` brojali pitanja preko pogleda `katalog_fragen_spiel` (~2,1 s po pozivu, 6–8 poziva) – sada izravno iz `katalog_fragen` s istim uvjetom.
  - SQL: `supabase/migrations/20261208120000_sprint72_08_admin_fragen_brzina.sql`.
- Naslov kartice: po stranici, npr. „Odgovori · Sadržaj · WieWeit? – kviz · Admin“ (Gruppe / Shell); layout pri buildu dobiva tekstove admina (de-DE), pa ni prije učitavanja nema „admin.titel“.

## 72-09 Editor

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Mobitel: tablica lomi pitanja slovo po slovo, stranica je šira od ekrana (412 px na 375), donja navigacija odrezana („Ra“). | Responzivnost. | Na uskom ekranu retke prikazati kao kartice (šifra + pitanje + 2 broja). |
| Mobitel: izbornik „Ciljna skupina“ izlazi iz kartice. | Isto. | Širina 100 %. |
| PC: pitanja poravnata desno; „lagan/o“, „srednj/e“ i šifra („01.01./01“) lome se u dva reda. | Tekst lijevo; bez nepotrebnog prelamanja. | Pitanje lijevo i najšire; uski stupci bez prelamanja. |
| PC: u tablici odgovora desni gumb je odrezan („Isklju…“). | Ništa se ne smije odrezati. | Uža polja ili vodoravni pomak tablice. |
| „Spremi“ u svakom retku odgovora (80 gumba), bez oznake što je promijenjeno. | Vidljivost stanja. | Jedan „Spremi izmjene (n)“; promijenjeni reci označeni. |
| Pitanje se otvara bez promjene adrese: „natrag“ u pregledniku ne radi, nema izravne poveznice. | Navigacija preglednika mora raditi. | Šifra pitanja u adresi. |

**Izvedeno 8. 12. (kod, čeka build + deploy admina):**
- Mobitel: popis pitanja kao kartice (kvačica, šifra, pitanje preko cijele širine, ispod „Odgovori · Bez pv · Odobreno“ s natpisom); izdanje, težina i isključeni skriveni. Polja filtra (i „Ciljna skupina“) na mobitelu pune širine – vrijedi za sve filtre admina.
- PC: pitanje lijevo i najšire, ostali stupci bez prelamanja (prije `a-umbruch` lomio sve).
- Tablica odgovora: uža polja naziva i aliasa, nema više gumba „Spremi“ u retku – „Isključi“ stane.
- Jedan gumb „Spremi izmjene (n)“ (lijepi se gore pri pomicanju) + „Poništi“; promijenjeni reci žuto označeni; izmjene ostaju i nakon „Isključi“ / KI-pomoći; prazan naziv se ne sprema (`admin.ed_spremi_izmjene`, `admin.ed_gespeichert_n`, `admin.ed_naziv_prazan`; `admin.ed_gespeichert_kod` uklonjen; de/en/hr).
- Adresa: `/editor/katalog/?frage=02:01.01.01` – „natrag“ u pregledniku zatvara pitanje, poveznica otvara pitanje izravno.

## 72-10 Sadržaj › Odgovori

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Glavni posao (kartica s odgovorom) je ispod velikog bloka „AI provjera“. | Najčešći zadatak na vrh. | Kartica gore, AI blok sklopiv. |
| Četiri paketa se sva zovu „Pitanja“ (237 / 250 / 255 / 252 otvoreno). | Različite stvari – različiti nazivi. | „Paket 1–4“ ili naziv po sadržaju. |
| Značka kaže 994, kartica „1 od 59“ (filtar „Otvoreno · od 06.12.2026“ se jedva vidi). | Brojevi se slažu ili su objašnjeni. | „59 od 994 · filtar: od 06. 12.“ na jednom mjestu. |
| Polje „Razlog kod „Krivo““ je sirovi izbornik, a gumb se zove „Netočno“. | Dosljedna terminologija i izgled. | Jedan pojam; izbornik u stilu ostalih. |
| Gumb „Alias od …“ odrezan. | Čitljiv natpis. | Kraći natpis ili širi gumb. |

**Izvedeno 8. 12. (kod čeka build + deploy admina; SQL izveden i u `Done/`):**
- AI blok (odluka Kresimira 8. 12.): ostaje na vrhu, ali se sklapa u jedan redak („Sklopi / Otvori“, uz broj otvorenih); stanje se pamti u pregledniku.
- Paketi: „Pitanja 1–2 · 3–4 · 5–6 · 7–8“ – uzrok: paketi su koristili `admin.app_fragen`, koji je od 62-01 naziv kartice bez brojeva. Novi ključ `admin.app_ki_paket_fragen`.
- Brojač: „1 od 59 · ukupno otvoreno 994 · od 06.12.2026“ u jednom retku (značka u izborniku = sve otvoreno, kartica = filtar).
- Razlog odbijanja: hr „Razlog kod „Netočno““ (bilo „Krivo“, gumb „Netočno“) – baza + datoteka (`Done/20261208160000_sprint72_10_admin_netocno.sql`); izbornik u stilu ostalih polja.
- Gumbi odluke: rešetka se prilagođava širini, natpis se lomi umjesto da se reže.
- Novi ključevi admina (de/en/hr): `admin.app_ki_paket_fragen`, `admin.app_offen_gesamt`, `admin.app_ki_aufklappen`, `admin.app_ki_zuklappen`.

## 72-11 Jezik i nazivi u adminu

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Njemačke putanje u hrvatskom tekstu: „Inhalte › Fragen“, „Inhalte › Spielplan“ (Zaliha). | Dosljednost jezika. | Putanje ispisivati iz prijevoda navigacije. |
| „KI-pomoć“, „K1 važenje“, „K2 odgovori“ uz „AI provjera“ i „Prijedlog (LLM)“. | Jedan pojam po stvari. | Odabrati jedan („AI“). |
| „Freundesligen“ u Testnim podacima; engleski nazivi jezika u Batchu („Croatian (hr-HR, Croatia)“); „bosanski (Bosnien und Herzegowina)“ u Jezicima u igri. | Isto. | Nazivi jezika na jeziku sučelja. |
| Nazivi mjesta kao tehničke šifre: „goettingen · berchtesgaden“ (Zaliha), „Zavičaj: goettingen“ (Igrači). | Govoriti jezikom korisnika. | Naziv kolodvora, šifra kao sporedni podatak. |
| Pomoć kaže „Pet područja“, a nabraja šest. | Točnost. | Ispraviti broj. |
| Igrači: „Ocjena u duelu: – · još nema duela“ za račun koji u igri ima duel i ocjenu 1000. | Isti podatak – isti prikaz. | Provjeriti odakle admin čita. |

**Izvedeno 8. 12. (kod čeka build + deploy admina; SQL izveden i u `Done/20261208170000_sprint72_11_admin_nazivi.sql`):**
- Putanje u hr tekstu: „Sadržaj › Pitanja“, „Sadržaj › Plan igre“ (de/en su već bili na svom jeziku).
- Jedan pojam za AI: de „KI“, en/hr „AI“ (prije LLM / KI / AI izmiješano); oznaka strojnog prijevoda u Pitanjima više nije upisana u kodu (`admin.ki_marke`). K1/K2 s nazivom: „Važenje (K1)“, „Vrsta odgovora (K2)“. Ključevi KI-prompta nisu dirani.
- hr „Freundesligen“ → „lige prijatelja“ (Testni podaci).
- Nazivi jezika na jeziku sučelja admina (`sprachNameIn`): Batch (engleski naziv ostaje samo u promptu), Jezici u igri, kartice jezika u Pitanjima (prije lang dokumenta = jezik builda).
- Nazivi kolodvora u Zalihi i Igračima iz mreže u bazi (`lib/orte.ts`, `admin_netz`) – tekstovi `ort.<id>` od Sprinta 64 ne postoje; regija zavičaja kao naziv („Bayern“), ne „DE|BY“.
- Pomoć: „Šest područja“.
- Ocjena u duelu: admin čita ocjenu tek od prvog ZAVRŠENOG duela, igra pokazuje početnih 1000 – tekst sada „još nema završenog duela (početak: 1000)“.

## 72-12 Izgled i navigacija admina

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Zaglavlje na mobitelu zauzima tri reda (logo, jezik + „?“, odjava). | Štednja prostora. | Jezik i odjava iza jedne ikone. |
| „Danas“ i „Rad“ imaju istu ikonu. | Ikona razlikuje stavke. | Druga ikona za „Rad“. |
| Poveznice u zadanoj plavoj boji (Pomoć, Imena i lige). | Dosljedan izgled. | Stil poveznice iz sustava. |
| Polja za datum i neki izbornici nisu stilizirani (Odgovori dana, Partneri). | Isto. | Isti stil polja. |
| Polja s brojevima i kvačice u Batchu nisu povezani s natpisima (u stablu pristupačnosti „150“, „on“). | Pristupačnost; klik na natpis. | `label` za svako polje. |
| Poveznice bočne navigacije nemaju ime u stablu pristupačnosti. | Pristupačnost. | Provjeriti čitačem ekrana. |
| „Izbor foldera traži Chrome ili Edge“ prikazano kao crvena pogreška. | Pogreška ≠ obavijest. | Neutralna obavijest; gumb onemogućen s objašnjenjem. |
| Partneri: tablica zauzetosti ima vodoravni pomak bez zamrznutog prvog stupca. | Kontekst pri pomicanju. | Zamrznuti stupac „Mjesto“. |

**Izvedeno 8. 12. (kod čeka build + deploy admina):**
- Zaglavlje na mobitelu u jednom retku: logo · ? · ☰; igra, jezik, e-pošta i odjava iza ☰ (zatvara se pri promjeni stranice). Na računalu sve kao prije.
- Rad: vlastita ikona (ključ), Danas ostaje sunce.
- Poveznice u sadržaju u boji sustava (`--link`), ne zadana plava.
- Polja za datum i izbornici bez vlastitog stila – isti izgled kao filtri (pravilo niske težine, postojeći stilovi imaju prednost).
- Batch: polja veličine paketa imaju vlastito ime (`admin.app_ub_paket_groesse`); kvačice su već bile u natpisu.
- Bočna / donja navigacija: `aria-label` na svakoj poveznici. Čitačem ekrana nije provjereno.
- „Izbor foldera traži Chrome ili Edge“: neutralna obavijest (gumb onemogućen), ne crvena pogreška.
- Partneri: prvi stupac tablice zauzetosti zamrznut pri vodoravnom pomicanju.
- Novi ključevi admina (de/en/hr): `admin.app_menue`, `admin.app_ub_paket_groesse`.

---

## Predloženi redoslijed

1. **72-01, 72-03** – početak vožnje i ekran rezultata: vidi ih svaki igrač svaki dan.
2. **72-02** – karta.
3. **72-08** – brzina admina (ako se 404 potvrdi kao uzrok, mala izmjena s velikim učinkom).
4. **72-09** – Editor (mobitel i tablice).
5. **72-04, 72-05, 72-06** – duel, profil, jezik.
6. **72-10, 72-11, 72-12, 72-07** – ostalo.

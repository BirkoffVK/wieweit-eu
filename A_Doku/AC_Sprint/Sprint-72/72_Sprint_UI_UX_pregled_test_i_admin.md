# Sprint 72 – UI/UX pregled: test.wieweit.com i admin.wieweit.com

Pregled: 7. 12. 2026. (dan 37). Status: **prijedlog – čeka odluku Kresimira** (koji podsprintovi, kojim redom).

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

## 72-02 Karta tijekom vožnje

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Natpisi kolodvora: u „Kamera folgt“ presitni za čitanje; u „Ganze Strecke“ i u replayu ogromni i preklapaju se (Eisenach/Erfurt, Weimar/Jena). | Čitljivost. | Veličinu natpisa vezati uz ekran, ne uz zum karte; sakriti natpise koji se sudaraju. |
| „Ganze Strecke“ zumira bliže nego „Kamera folgt“, umjesto da pokaže cijelu trasu. | Kontrola radi ono što obećava. | „Ganze Strecke“ = cijela prijeđena trasa stane u okvir. |
| Tijekom pitanja karta nestane, nakon odgovora se vrati, pa cijeli ekran skače. Na PC-u je ispod pitanja prazan prostor. | Stabilan raspored. | Na PC-u karta stalno vidljiva; na mobitelu rezervirati njezinu visinu. |
| Nakon zadnjeg pitanja oznaka na karti kaže „Lauf an der Pegnitz“, a pozdrav ispod „Grüß Gott! Nürnberg“. | Dosljednost prikaza. | Pozdrav prikazati tek kad animacija stigne do tog kolodvora, ili uskladiti oba. |
| Escape ne zatvara panel „Wie weit komme ich?“. | Standardne tipke. | Escape zatvara panel. |
| Replay na ekranu rezultata zumira toliko da se ne vidi gdje je vlak u Njemačkoj. | Kontekst. | Replay u prikazu cijele trase. |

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

## 72-04 Duel

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| „1000 Poredak“ na kartici i „1000. mjesto“ u duelu – ocjena je prikazana kao mjesto na ljestvici. | Točnost naziva. | „Ocjena 1000“; mjesto tek kad igrač uđe na ljestvicu. |
| „Statistika“ izgleda kao kartica uz „Dueli“ i „Ljestvica“, a vodi na opću statistiku vožnji. | Kartice mijenjaju sadržaj na mjestu. | Prava kartica sa statistikom duela, ili poveznica izvan trake s karticama. |
| Prazne kartice (Dueli, Lige) nemaju nikakav tekst. | Prazno stanje objašnjava što dalje. | „Još nema duela – pokreni prvi.“ |
| Izbor kategorije na početku runde nema uputu. | Uvijek reći što se traži. | Naslov „Odaberi područje“. |
| Štoperica kreće čim se pitanje pojavi. Jednom prvi klik na odgovor nije prošao (treće pitanje, odmah nakon prikaza) – nije ponovljeno. | Sprečavanje pogrešaka. | Provjeriti postoji li namjerna kratka blokada; ako da, prikazati je. |
| Gost: „Duell starten“ i „Freund herausfordern“ izgledaju onemogućeno, objašnjenje je sitnim tekstom iznad. | Onemogućeno mora reći zašto, na samom gumbu. | Gumb vodi na prijavu. |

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

## 72-06 Jezik i tekstovi sučelja

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Poruka nakon prijave na njemačkom u hrvatskom sučelju: „Angemeldet ✓ Deine Fahrten von diesem Gerät wurden übernommen.“ | Dosljednost jezika. | Prevesti ključ. |
| „Tvoji jezici: Deutsch (Deutschland)“ u hrvatskom sučelju. | Isto. | Naziv jezika na jeziku sučelja ili provjeriti što polje pokazuje. |
| Adresa ostaje `/de/…` i kad je sučelje hrvatsko. | Adresa odgovara sadržaju. | Odluka: preusmjeriti na `/hr/` ili prihvatiti. |
| Prijevodi odgovora na hrvatski mjestimice doslovni („ljubavni kostić“, „pčelinji ubod“, „svinjsko uho“). | Sadržaj, ne sučelje. | Proslijediti u provjeru prijevoda, nije dio ovog sprinta. |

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

---

# Dio B – admin (admin.wieweit.com)

## 72-08 Brzina i stanje učitavanja

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Svaka stranica se učitava 3–7 s. | Odziv sustava. | Vidi sljedeći redak. |
| U mreži svako predučitavanje stranice vraća 404: `…/__next.<stranica>.__PAGE__.txt` (npr. `/inhalte/antworten/__next.inhalte.antworten.__PAGE__.txt`). Vjerojatan uzrok sporosti – **nije potvrđeno**. | – | Provjeriti build/deploy (nazivi datoteka statičkog izvoza na Cloudflareu). |
| „Plan igre“ je za vrijeme učitavanja potpuno prazan; ostale stranice pišu „Učitava se …“. | Uvijek pokazati stanje. | Ista oznaka učitavanja svugdje. |
| Naslov kartice preglednika je „admin.titel“. | Neprevedeni ključ. | Naslov po stranici („Editor – WieWeit Admin“). |

## 72-09 Editor

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Mobitel: tablica lomi pitanja slovo po slovo, stranica je šira od ekrana (412 px na 375), donja navigacija odrezana („Ra“). | Responzivnost. | Na uskom ekranu retke prikazati kao kartice (šifra + pitanje + 2 broja). |
| Mobitel: izbornik „Ciljna skupina“ izlazi iz kartice. | Isto. | Širina 100 %. |
| PC: pitanja poravnata desno; „lagan/o“, „srednj/e“ i šifra („01.01./01“) lome se u dva reda. | Tekst lijevo; bez nepotrebnog prelamanja. | Pitanje lijevo i najšire; uski stupci bez prelamanja. |
| PC: u tablici odgovora desni gumb je odrezan („Isklju…“). | Ništa se ne smije odrezati. | Uža polja ili vodoravni pomak tablice. |
| „Spremi“ u svakom retku odgovora (80 gumba), bez oznake što je promijenjeno. | Vidljivost stanja. | Jedan „Spremi izmjene (n)“; promijenjeni reci označeni. |
| Pitanje se otvara bez promjene adrese: „natrag“ u pregledniku ne radi, nema izravne poveznice. | Navigacija preglednika mora raditi. | Šifra pitanja u adresi. |

## 72-10 Sadržaj › Odgovori

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Glavni posao (kartica s odgovorom) je ispod velikog bloka „AI provjera“. | Najčešći zadatak na vrh. | Kartica gore, AI blok sklopiv. |
| Četiri paketa se sva zovu „Pitanja“ (237 / 250 / 255 / 252 otvoreno). | Različite stvari – različiti nazivi. | „Paket 1–4“ ili naziv po sadržaju. |
| Značka kaže 994, kartica „1 od 59“ (filtar „Otvoreno · od 06.12.2026“ se jedva vidi). | Brojevi se slažu ili su objašnjeni. | „59 od 994 · filtar: od 06. 12.“ na jednom mjestu. |
| Polje „Razlog kod „Krivo““ je sirovi izbornik, a gumb se zove „Netočno“. | Dosljedna terminologija i izgled. | Jedan pojam; izbornik u stilu ostalih. |
| Gumb „Alias od …“ odrezan. | Čitljiv natpis. | Kraći natpis ili širi gumb. |

## 72-11 Jezik i nazivi u adminu

| Nalaz | Pravilo | Prijedlog |
|---|---|---|
| Njemačke putanje u hrvatskom tekstu: „Inhalte › Fragen“, „Inhalte › Spielplan“ (Zaliha). | Dosljednost jezika. | Putanje ispisivati iz prijevoda navigacije. |
| „KI-pomoć“, „K1 važenje“, „K2 odgovori“ uz „AI provjera“ i „Prijedlog (LLM)“. | Jedan pojam po stvari. | Odabrati jedan („AI“). |
| „Freundesligen“ u Testnim podacima; engleski nazivi jezika u Batchu („Croatian (hr-HR, Croatia)“); „bosanski (Bosnien und Herzegowina)“ u Jezicima u igri. | Isto. | Nazivi jezika na jeziku sučelja. |
| Nazivi mjesta kao tehničke šifre: „goettingen · berchtesgaden“ (Zaliha), „Zavičaj: goettingen“ (Igrači). | Govoriti jezikom korisnika. | Naziv kolodvora, šifra kao sporedni podatak. |
| Pomoć kaže „Pet područja“, a nabraja šest. | Točnost. | Ispraviti broj. |
| Igrači: „Ocjena u duelu: – · još nema duela“ za račun koji u igri ima duel i ocjenu 1000. | Isti podatak – isti prikaz. | Provjeriti odakle admin čita. |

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

---

## Predloženi redoslijed

1. **72-01, 72-03** – početak vožnje i ekran rezultata: vidi ih svaki igrač svaki dan.
2. **72-02** – karta.
3. **72-08** – brzina admina (ako se 404 potvrdi kao uzrok, mala izmjena s velikim učinkom).
4. **72-09** – Editor (mobitel i tablice).
5. **72-04, 72-05, 72-06** – duel, profil, jezik.
6. **72-10, 72-11, 72-12, 72-07** – ostalo.

# Pregled ekrana igre WieWeit? – 26. 12. 2026.

Gdje: `https://test.wieweit.com` (objavljena igra, prava baza), ugrađeni preglednik.
Veličine: mobilno 375 × 812, široko 1440 × 900. Sučelje njemačko, osim gdje piše drukčije.
Popravci nisu rađeni. Nalazi su razrađeni u [Sprint 106](../Sprint-106/106_Sprint_Popravci_nakon_pregleda_ekrana.md).

**Kako je mjereno:** „vrijeme“ = od otvaranja stranice do kraja zadnjeg zahtjeva (Performance API u stranici); za radnje unutar igre od klika do kraja zadnjeg zahtjeva. „Hladno“ = prvo otvaranje nakon učitavanja stranice. Greške konzole i odbijeni zahtjevi (HTTP ≥ 400) čitani su na svakom ekranu.

**Stanje dijelova pregleda**

| Dio | Stanje |
|---|---|
| Ekrani kao gost, mobilno | gotovo |
| Ekrani kao gost, široko | gotovo (vožnja u širokom prikazu ide uz dio s računom) |
| Svih 52 igre iz kataloga | gotovo – sve se otvaraju |
| Pet računa s probom od 7 dana, Freundesliga s pet članova, Konto | gotovo 27. 12. (odjeljci 5.1, 5.2) |
| Duel i Skretnica između probnih računa | gotovo 27. 12. – **klasični duel ne kreće** (5.3) |
| Lige i dueli na osam jezika (de, en, tr, sr, mk, es, fr, it), mobilno i široko | gotovo 27. 12. (5.4); meksičke igre nema |
| Fahrgast, Statistik, Erfolge, Lernen s probom; vožnja u širokom prikazu | gotovo 27. 12. (5.5) |
| Svih 52 igre na računu s probom | gotovo 27. 12. – sve se otvaraju (5.6) |

## 1. Sažetak

**Dopuna 27. 12. (računi s probom, lige, dueli):**
- **Ne radi – blokada:** klasični duel se ne može pokrenuti ni na jednom jeziku. Nakon izbora triju tema „Los geht's“ čeka 8 s i javlja „Etwas ist schiefgelaufen.“ (`duell_themen_waehlen`, HTTP 500, prekoračenje vremena u bazi). Fahrschein je potrošen. → Sprint 106-01.
- **Radi:** prijava kodom, proba od 7 dana, lige s pet članova (osnivanje, kod, poveznica, tablica, uklanjanje, izlazak, preimenovanje, nova poveznica), Skretnica do kraja između dva računa na svih osam jezika, Statistik / Fahrtenbuch / Lernen s probom (sve otključano), vožnja u širokom prikazu, svih 52 igre na probnom računu.
- **Greške prikaza:** ocjena na pregledu Duella uvijek „1000“; „Bitte zuerst anmelden“ odmah nakon prijave; „noch 8 Tage“ za probu od 7 dana; množina („1 juste1 · 2 juste2“, „1 acertadas“, „1 sbagliate“, „1 Mitglieder“); zvjezdica u odgovoru Skretnice; njemački naziv jezika i datum u makedonskom sučelju.
- **Odluke:** proba daje samo 3 lige (pretplata 20) – P7; gumb probe samo u Fahrgastu – P8; ostalo P9–P12.
- **Sporo:** `/ko-eu/` 2,9 s i `/hu/` 2,8 s (oba `fahrt` 1,9–2,5 s), `/pl/` 1,7 s, Lernen 1,9 s (`lern_version` 1,2 s). Sve ostalo ispod 1,4 s.

**Radi:** sve se otvara. Nijedan ekran igre nije prazan ni srušen, nijedan zahtjev prema bazi nije odbijen. Vožnja dana prolazi do kraja (8 pitanja, karta, bilanca, Fahrtenbuch). Svih 52 igre iz kataloga (1 KO, 12 IR, 39 nacionalnih) pokazuju današnji polazak i gumb za polazak. Pravne stranice, `/cancel/`, `/withdraw/`, `/pricing/`, Reisen, kolodvor i javni Erfolgi otvaraju se za 0,1–1,4 s.

**Ne radi kako treba (kod):**
1. Izbor zemlje pri prvom dolasku i izbor jezika u Lernenu izlaze izvan zaslona na 375 px (desni stupac odrezan).
2. Nazivi zemalja i jezika: kodovi umjesto naziva (AM, AZ, GE; at, chd, chf, us, au, cae, caf …) i krivi nazivi („中文“ za švicarski talijanski, „Sanskrit“ za Čile, „Korsisch“ za Kolumbiju, „فارسی“ za Peru).
3. Zastava uz zemlju slaže se iz jezika igre: Moldavija 🇷🇴, Crna Gora 🇷🇸, Kosovo 🇦🇱, Irska 🇬🇧, Belgija 🇳🇱 – u izboru zemlje, zaglavlju, na kartici igre i u izborniku „Alle Länder“ (slike 01, 42, 65, 66). Ostale 34 zemlje su u redu.
4. Tri ikone na javnoj stranici Erfolga ne postoje (404).
5. Natpisi kolodvora na karti vožnje se preklapaju.
6. Čarobnjak Fahrgasta broji 3 koraka, pokaže 2 i pojavi se opet nakon novog otvaranja.

**Sporo (> 2 s):** uzrok je gotovo uvijek Edge funkcija `fahrt` (čitanje današnje vožnje), koja se zove pri svakom otvaranju igre i traje 0,1–2,6 s. Najsporije: `/ko-eu/` 3,5 s, Duell hladno 3,3 s, prvo otvaranje `/de/` nakon izbora zemlje 2,9 s, Statistik hladno 2,7 s, `/cz/` 2,6 s, `/ir-jie/` 2,5 s, Lernen hladno 2,4 s (jednom „Lädt …“ dulje od 3 s), `/ua/` 2,3 s, `/be/` 2,2 s, prvi odgovor u vožnji 2,0 s.

## 2. Ekrani – gost, mobilno (375 px)

| # | Ekran | Stanje | Vrijeme | Napomena | Slika |
|---|---|---|---|---|---|
| 1 | `/` (početna adresa) | u redu | 0,3 s | preusmjerava novog posjetitelja na `/ir-dach/` – pitanje P3 | – |
| 2 | Dobrodošlica – izbor zemlje | **greška** | odmah | prozor širok 399 px na 375 px, desni stupac odrezan; AM, AZ, GE kao kod; zastave po jeziku igre (Belgija 🇳🇱, Irska 🇬🇧, Kosovo 🇦🇱, Crna Gora 🇷🇸, Moldavija 🇷🇴); UK u popisu (G2 još nije uključen) | 01 |
| 3 | `/de/` nakon izbora zemlje | **sporo** | 2,9 s | prvi dijelovi nakon 0,8 s; `verzija.json` 515 ms, `fahrt` 739 ms | 03 |
| 4 | Čarobnjak prve vožnje, 9 koraka | u redu | odmah | koraci 1–2 naslovnica, 3 prvo pitanje, 4 nakon odgovora, 5–9 bilanca | 02, 04, 09 |
| 5 | Heute – naslovnica | u redu | – | tri kartice igara, polazak, vozila, Duell | 03 |
| 6 | Vožnja – pitanje | u redu | odmah | start bez poziva poslužitelju; brojač 30 s radi | 04 |
| 7 | Vožnja – prvi odgovor | **sporo** | 2,0 s | `fahrt` 1468 + 1126 ms (hladno) | 05 |
| 8 | Vožnja – daljnji odgovori | u redu | 0,7–1,1 s | `fahrt` 134–598 ms; „Meinst du: Tommy Haas?“ radi | 05 |
| 9 | Vožnja – odbijen odgovor | u redu | 0,7 s | „zählt nicht“ | 06 |
| 10 | Vožnja – preskakanje | u redu | odmah | traži drugi dodir unutar par sekundi | 07 |
| 11 | Karta tijekom vožnje | **greška** | – | natpisi se preklapaju („Würzburg“ preko „Bayreuth“, „Paderborn/Kassel“); oblačić „Wie weit komme ich?“ pokriva km dugog naziva | 05, 07, 08 |
| 12 | Kraj vožnje | u redu | 0,9 s | – | 08 |
| 13 | Dnevna bilanca | u redu, pitanje | 0,9 s | kartica piše „Paderborn · 416 km“, a zaglavlje vožnje i Fahrtenbuch „Bad Pyrmont“ – pitanje P1 | 10, 11, 12 |
| 14 | Freunde (Freundesligen) | u redu | 0,6 s | `meine_ligen` 397 ms; gostu „Liga gründen“ otvara prijavu (po pravilima) | 13 |
| 15 | Konto & Abo – prijava | u redu | odmah | kvačica 16+, Google, Apple, e-pošta s kodom, preuzimanje i brisanje podataka | 14 |
| 16 | Fahrgast | u redu, sitnice | 0,7 s | naslov „Fahrscheine“ bez sadržaja; gost nema vidljiv izbor jezika sučelja | 15, 16 |
| 17 | Fahrgast – čarobnjak | **greška** | – | piše 1 / 3, pokaže 2 koraka; nakon novog otvaranja kreće opet; u koraku 2 označena kartica dijelom izvan zaslona | 43 |
| 18 | „Deine Spiele wählen“ | u redu | odmah | vodi u Fahrgast → Meine Spiele | 43 |
| 19 | Izbornik ▾ „Alle Länder“ | u redu, sitnice | odmah | 39 zemalja; dio naziva njemački (Albanien, Armenien, Aserbaidschan, Bosnien und Herzegowina, Georgien, Nordmazedonien, Kosovo), ostali izvorni; iste zastave kao u dobrodošlici | 42 |
| 20 | Erfolge (u igri) | u redu | 0,7 s | `mein_fortschritt` 414 ms | 17 |
| 21 | Duell | u redu | 0,9 s | „Duell – mit Konto“, Wertung 1000, Duelle / Rangliste | 18 |
| 22 | ❓ izbornik uputa | u redu | odmah | 11 stavki: So geht's, Erste Fahrt, Duell, Weiche, Lernen, Freunde, Fahrgast, Statistik, Mehrere Spiele, Neue Antwort, Konto | – |
| 23 | ❓ → Weiche | **greška** (gost) | 0,3 s | otvori Duell, vodič se ne pojavi; u adresi ostane stari `tab=dnevnik` | 45 |
| 24 | Lernen – uvod (5 koraka) i izbor jezika | **greška** | 0,9 s | popis jezika: kodovi i krivi nazivi (vidi sažetak), miješano njemački i izvorni nazivi, izlazi izvan zaslona | 19 |
| 25 | Lernen – pregled s kartom | u redu | 0,9 s | `lern_karta_lesen` 567 ms; isti krivi nazivi u oba izbornika jezika | 20 |
| 26 | Lernen – linije bez pretplate | u redu | odmah | „Zahlen“, 1 i 2 otvoreni, 3–10 zaključani („3 Stationen gratis“) | 21, 22 |
| 27 | Lernen – stanica, pitanje | u redu | odmah | odgovaranje radi | 23 |
| 28 | Statistik (gost) | **sporo** | 2,7 s hladno | `fahrt` 1977 ms, `meine_favoriten` 1713 ms, `duell_fahrtenbuch` 782 ms, `journeys` 560 ms | 24 |
| 29 | Fahrtenbuch (kalendar) | u redu | 0,3 s toplo | 26. 12. = 416 km; naslov stranice „Statistik“ | 44 |
| 30 | Upute „So geht's“ | u redu | 0,7 s | – | 25 |
| 31 | `/de/reisen/` | u redu, sitnice | 1,4 s | „Tag 2605“, a igra „Tag 11“ – pitanje P2; čipovi jezika dvostruki i dijelom engleski | 26 |
| 32 | `/de/bahnhof/bayreuth/` | u redu | 0,6 s | – | 27 |
| 33 | `/de/erfolge/` (javno) | **greška** | 0,5 s | 404: `weichensteller.webp`, `schnellzug.webp`, `fehlerfrei.webp` | 28 |
| 34 | `/impressum/` | u redu | 0,4 s | – | 29 |
| 35 | `/terms/` | u redu | 0,4 s | – | 30 |
| 36 | `/privacy/` | u redu | 0,2 s | – | 31 |
| 37 | `/refunds/` | u redu | 0,2 s | – | 32 |
| 38 | `/pricing/` | u redu, sitnica | 0,4 s | tablica 529 px u okviru od 310 px – stupac Family tek nakon pomicanja ustranu | 33 |
| 39 | `/cancel/` | **greška** (sitna) | 0,1 s | polje datuma preko natpisa „bestimmten Tag“ | 34 |
| 40 | `/withdraw/` | u redu | 0,1 s | – | 35 |
| 41 | Popis jezika pravnih stranica | sitnica | – | dio naziva engleski (Irish, Armenian, Icelandic, Georgian, Macedonian, Maltese) | 30 |

## 3. Ekrani – gost, široko (1440 px)

Nijedan ekran nema vodoravno pomicanje stranice. Sadržaj je u stupcu širokom oko 850 px.

| # | Ekran | Stanje | Vrijeme | Napomena | Slika |
|---|---|---|---|---|---|
| 1 | Heute s bilancom | u redu | 1,7 s | `fahrt` 808 ms; isto preklapanje natpisa na karti | 46 |
| 2 | Freunde | u redu, sitnica | 0,6 s | podnožje leži preko ukrasnog krajolika, poveznice se teško čitaju (isto na Duellu, Statistiku, uputama) | 47 |
| 3 | Duell | **sporo** | 3,3 s hladno | `fahrt` 2627 ms | 48 |
| 4 | Lernen | **sporo** | 2,4 s; jednom > 3 s | `fahrt` 1860 ms; pri prvom otvaranju „Lädt …“ još nakon 3 s | 49, 53 |
| 5 | Fahrgast | u redu | 0,7 s | čarobnjak opet 1 / 3 | 50 |
| 6 | Statistik / Fahrtenbuch | u redu | 0,6 s toplo | – | 51 |
| 7 | Erfolge | u redu | 1,4 s | – | 52 |
| 8 | Upute | u redu | 1,2 s | – | 64 |
| 9 | `/de/reisen/` | u redu, sitnica | 1,0 s | red čipova s vodoravnim klizačem, odabrani čip odrezan | 54 |
| 10 | `/de/bahnhof/bayreuth/` | u redu | 0,7 s | – | 55 |
| 11 | `/de/erfolge/` | **greška** | 0,4 s | iste tri ikone 404 | 56 |
| 12 | `/pricing/` | u redu | 0,5 s | cijela tablica vidljiva | 57 |
| 13 | `/cancel/` | u redu | 0,1 s | – | 58 |
| 14 | `/impressum/`, `/terms/`, `/privacy/`, `/refunds/`, `/withdraw/` | u redu | 0,15–0,35 s | – | 59–63 |

## 4. Katalog – otvara li se svaka igra (gost, mobilno)

Sve 52 igre: stranica se otvori, pokaže današnji polazak i gumb za polazak, nijedan zahtjev odbijen. Dan vožnje svugdje 11.
Vožnja do kraja odvožena je samo u `/de/` (službena vožnja gosta; u ostalima bi svaka proba ostala u bazi).

| Igra | Polazak danas | Vrijeme | | Igra | Polazak danas | Vrijeme |
|---|---|---|---|---|---|---|
| `/ko-eu/` | Toulouse | **3,5 s** (`fahrt` 2163 ms) | | `/fr/` | Angoulême | 0,9 s |
| `/ir-dach/` | Delsberg | 0,7 s | | `/es/` | Vinaroz | 0,9 s |
| `/ir-exyu/` | Žabalj | 1,4 s | | `/pt/` | Odemira | 1,3 s |
| `/ir-benelux/` | prikazan | 1,6 s | | `/it/` | Piacenza | 0,7 s |
| `/ir-brit/` | prikazan | 1,3 s | | `/dk/` | Horsens | 1,0 s |
| `/ir-fr/` | prikazan | 1,7 s | | `/ee/` | Narva | 0,9 s |
| `/ir-iber/` | prikazan | 1,3 s | | `/fi/` | Kotka | 1,5 s |
| `/ir-apen/` | prikazan | 1,2 s | | `/lt/` | Varėna | 0,8 s |
| `/ir-nord/` | prikazan | 1,2 s | | `/lv/` | Rīga | 0,7 s |
| `/ir-v4/` | prikazan | 1,4 s | | `/no/` | Sortland | 0,7 s |
| `/ir-jie/` | prikazan | **2,5 s** | | `/se/` | Karlstad | 0,8 s |
| `/ir-istok/` | prikazan | 1,4 s | | `/cz/` | Kolín | **2,6 s** |
| `/ir-tr/` | München (Mynihu) | 1,4 s | | `/hu/` | Szombathely | 0,8 s |
| `/de/` | Bayreuth | 2,9 s prvi put; 1,7 s | | `/pl/` | Bogatynia | 0,9 s |
| `/at/` | Linz | 1,9 s | | `/sk/` | Piešťany | 0,8 s |
| `/ch/` | Glarus | 1,1 s | | `/ua/` | Луганськ | **2,3 s** |
| `/hr/` | Daruvar | 0,9 s | | `/al/` | Lezhë | 1,0 s |
| `/ba/` | Orahovica Donja | 1,1 s | | `/bg/` | Враца | 1,2 s |
| `/me/` | Pljevlja | 0,8 s | | `/gr/` | Κατερίνη | 0,8 s |
| `/mk/` | Пробиштип | 1,1 s | | `/md/` | Stăuceni | 0,7 s |
| `/rs/` | Šabac | 0,6 s | | `/ro/` | Baia | 1,0 s |
| `/si/` | Črnomelj | 1,0 s | | `/am/` | Գյումրի | 0,8 s |
| `/xk/` | Vitia | 0,7 s | | `/az/` | Lerik | 0,7 s |
| `/be/` | Charleroi | **2,2 s** | | `/ge/` | გალი | 0,8 s |
| `/nl/` | Groningen | 0,7 s | | `/tr/` | Anamur | 0,9 s |
| `/gb/` | Oxford | 0,8 s | | `/ie/` | Waterford | 0,6 s |

Kod `/be/`, `/cz/`, `/ua/` i `/ir-jie/` nijedan pojedini zahtjev nije trajao dulje od 1 s – vrijeme je zbroj više zahtjeva; točan uzrok nije izdvojen.
Slike: 36 (KO-EU), 37 (IR-DACH), 38 (IR-Balkan), 39 (HR), 40 (IR-Simplon), 41 (AM).

**Opažanja pri otvaranju igara** (možda namjerno – pitanje P4):
- Otvaranje adrese druge igre mijenja stanje gosta: `/hr/`, `/ba/`, `/mk/`, `/si/`, `/xk/` … prebace jezik sučelja na jezik te igre i zamijene „moje igre“.
- IR igra izvan mojih igara dodaje četvrtu karticu; dvije kartice INTERRAIL su na 375 px stisnute (slika 40).
- `<html lang>` ne prati jezik sučelja (ostaje `de-DE` dok je sučelje hrvatsko, armensko …).
- `/am/`: kartica zemlje piše „AM“ umjesto naziva (slika 41).

## 5. Pet računa s probom od 7 dana i lige (27. 12. 2026.)

Pet računa otvoreno je kodom na e-poštu (adrese `nova.rjesenja+proba1…5@gmail.com`, popis u odjeljku 6). Odjeljci 5.1–5.3 mobilno (375 px); 5.4–5.6 mobilno i široko (1440 px), kako piše uz redak.

### 5.1 Prijava i proba

| # | Ekran / radnja | Stanje | Vrijeme | Napomena | Slika |
|---|---|---|---|---|---|
| 1 | Konto & Abo → kod na e-poštu | u redu | odmah | adresa s plusom prolazi | 67 |
| 2 | Upis koda, prijava | u redu | 0,35–0,4 s | `verify` 215 ms; gost postaje račun, ime `Gast-…` ostaje | 68 |
| 3 | Prozor odmah nakon prijave → „Abo“ | **greška** | – | ispod „Angemeldet als …“ piše „Bitte zuerst anmelden“, gumb u zaglavlju i dalje „Anmelden“; ispravno tek nakon ponovnog otvaranja stranice (ponovljeno na računima 1 i 5) | 69 |
| 4 | Fahrgast s računom | u redu | 0,7 s | pojave se Fahrscheine (5 + 2), Züge, kartica „Konto & Abo“ | 70 |
| 5 | Konto: „Weiteren Anmeldeweg hinzufügen“ | u redu | odmah | vide se gumbi Google i Apple (samo prikaz; spajanje isprobava Krešimir) | 71 |
| 6 | Konto & Abo → Abo | pitanje | odmah | samo cijene (3,99 / 29,99, Family 7,98 / 59,98); gumba za probu ovdje nema – pitanje P8 | 72 |
| 7 | Fahrgast → „7 Tage gratis“ | u redu | 0,45 s | `probe_starten` 241 ms; bez potvrde, jedan dodir | 73 |
| 8 | Kartica nakon pokretanja | **greška** | – | piše „Probe · noch 8 Tage“ za probu od 7 dana; u prozoru Konto „Probe bis 3. Januar 2027“ (u bazi kraj 3. 1. 2027. 07:58 UTC) | 73, 74 |
| 9 | Novi gost: obavijest „Wenn du spielst, gelten …“ | u redu, sitnica | – | poveznice vode na `/terms/?sprache=` i `/privacy/?sprache=` (prazan parametar) | 75 |

### 5.2 Liga s pet računa

| # | Ekran / radnja | Stanje | Vrijeme | Napomena | Slika |
|---|---|---|---|---|---|
| 1 | Freunde, bez liga | u redu | 0,44 s | – | 76 |
| 2 | Osnivanje lige (račun 1) | u redu | 0,67 s | `liga_erstellen` 215 ms; „1 Mitglieder“ (jednina) | 77 |
| 3 | „Einladen“ → nadimak → pozivnica | u redu, sitnice | odmah | nakon upisa nadimka tablica i dalje piše `Gast-929103` (novi nadimak tek nakon ponovnog otvaranja); „Einladung kopiert ✓“ ispisuje se na dnu, ispod „Liga verlassen“ | 78 |
| 4 | Ulazak kodom (račun 2) | u redu | 1,07 s | kod se sam piše velikim slovima; prije ulaska zove se `fahrt` (640 ms) | 79, 80 |
| 5 | Ulazak poveznicom `…/de/?einladung=KOD` (računi 3, 4) | u redu | otvaranje 0,9 s, ulazak 0,5–0,7 s | bez nadimka član ulazi kao `Gast-…` | 81, 82 |
| 6 | Krivi kod | u redu | 0,15 s | „Einladungscode gibt es nicht.“ | 83 |
| 7 | Tablica dana, pet članova | u redu | 0,26 s | kruna uz osnivača; četiri kartice (Tag, Monat, Statistik, Gruppe) – „Gruppe“ pada u drugi red | 84 |
| 8 | Kartice Monat, Statistik, Gruppe | u redu | 0,14–0,23 s | Monat: račun 1 ima 26 Bahnpunkte od 26. 12. | 87, 88, 89 |
| 9 | Freunde → Mitspieler | u redu | odmah | četiri suigrača s nazivom lige | 86 |
| 10 | Kartica člana | u redu | odmah | Wertung 1000, S·U·N, Bahnpunkte, „Herausfordern“, „Blockieren“ | 90 |
| 11 | Uklanjanje člana (osnivač) | u redu, sitnica | 0,42 s | potvrda „… aus der Liga entfernen?“; ✕ padne ispod okvira potvrde; uklonjeni ide u „Entfernte Mitglieder“ s gumbom „Wieder zulassen“ | 91, 92 |
| 12 | Uklonjeni član otvara poveznicu | u redu | – | „Du wurdest aus dieser Liga entfernt. Nur der Organisator kann dich wieder zulassen.“ | 93 |
| 13 | Izlazak iz lige (račun 5) | u redu | 0,31 s | potvrda „Liga … verlassen? Ja / Abbrechen“; ponovni ulazak poveznicom radi, nadimak se ne pita opet | 94 |
| 14 | „Wieder zulassen“, „Umbenennen“, „Neuer Link“ | u redu | – | stari kod nakon „Neuer Link“ više ne vrijedi („Einladungscode gibt es nicht“); preimenovanje nema „Abbrechen“ | 95 |
| 15 | Granica broja liga na probi | **pitanje** | – | nakon treće lige gumb „Liga gründen“ je siv: „Du hast schon die meisten Ligen (3).“ – vidi dolje | 85 |

**Granice (`liga_grenzen`), pročitano iz baze:** s pretplatom 20 osnovanih / 50 članstava / 100 članova po ligi; bez pretplate 3 / 10 / 100. Funkcija pita `recht(…, 'abo')`, a to pravo ima samo zapis `abo` – **proba (`probe`) ga nema**. Račun na probi zato ima iste granice kao igrač bez pretplate (3 lige), dok tekst uz pretplatu obećava „bis zu 20 eigene Ligen“. Statistik, Fahrtenbuch i Lernen probu priznaju (`recht(…, 'premium')`). Je li to namjerno – pitanje P7.

**Zastave u ligama:** u tablici lige, na kartici člana i u popisu suigrača nema zastava. Čipovi „Deutschland / Gemeinsam / Interrail / Gesamt“ su tekst. Za Sprint 106-04 iz liga nema dopune.

**Nastalo u bazi (ostaje):** liga „Proba pregled 5“ (kod `8KXLL8`, pet članova: Proba1 osnivač, Proba2 … Proba5) i prazne lige „Proba granica 2“ i „Proba granica 3“ računa 1.

### 5.3 Duel i Skretnica između dva probna računa (njemački, mobilno)

Igrali su računi 4 (Proba4) i 5 (Proba5). Jedan pokrene duel i odigra, drugi ga dobije ponuđenog iz reda čekanja.

| # | Ekran / radnja | Stanje | Vrijeme | Napomena | Slika |
|---|---|---|---|---|---|
| 1 | Duell s računom na probi | u redu | 1,08 s | `fahrt` 435 ms; Wertung 1000, Fahrscheine, „Duell starten“, „Freund herausfordern“ | 96 |
| 2 | „Duell starten“ → izbor „◀ Weiche / Klassisch ▶“ | u redu | 0,9 s | `duell_red`, `duell_offen_erstellen`; troši 1 Fahrschein; jednom `meine_duelle` 927 ms i `duell_detail` 924 ms | 97 |
| 3 | Klassisch → „Wähle 3 Themen“ (24 teme) | u redu | odmah | – | 98 |
| 4 | Klassisch → „Los geht's“ | **NE RADI** | 8,1–8,2 s, zatim greška | `duell_themen_waehlen` HTTP 500, „Etwas ist schiefgelaufen.“; ponovljeno 2× de, 1× en, 1× tr; Fahrschein potrošen, duel ostaje „Gegner wird gesucht · Du bist dran · Runde 1“ | 99, 110 |
| 5 | Weiche → „3 Bereiche wählen“ (8 područja) → „Los geht's“ | u redu | 0,25–0,5 s | `weiche_starten` 244–504 ms | 100 |
| 6 | Weiche – tvrdnja, „◀ Falsch / Richtig ▶“, 90 s | u redu, sitnice | 0,05–0,3 s po odgovoru | `weiche_zug` 52–294 ms; uz svaki odgovor još `duell_dran`, `gruppe_dran`, `meine_duelle`; jedan odgovor prikazan sa zvjezdicom („\*Schwarm“) | 101, 102 |
| 7 | Kraj: „N richtig · Dein Duell wartet jetzt auf einen Gegner“ | u redu | – | – | 103 |
| 8 | Drugi račun: „Diese Duelle warten auf dich: Proba4 Weiche – Annehmen“ | u redu | 0,13 s | `duell_red_prihvatiti` 126 ms; ista pitanja | 104, 105 |
| 9 | Rezultat, promjena ocjene, „Revanche / Teilen / Freund herausfordern“, međusobni omjer | u redu | – | 6 : 5; ocjena u duelu točna (1016 / 984) | 106 |
| 10 | Pregled Duella nakon duela | **greška prikaza** | – | Wertung i dalje piše „1000“, crta grafa se pomiče (isto na svim jezicima) – pitanje P9 | 112, 116 |
| 11 | Rangliste | u redu | – | „Rangliste ist leer. Noch 10 Duelle bis zur Rangliste.“ | 107 |

**Uzrok greške u retku 4 (pročitano iz baze, samo čitanje):** `duell_themen_waehlen` za svaku temu i razinu zove `duell_frei`, a taj upit čita cijelu tablicu `duell_fragen` (oko 1,1 milijun redaka, 1,76 s po pozivu) jer jezik duela dolazi iz podupita pa se indeks po jeziku ne koristi. Tri teme prelaze granicu naredbe od 8 s. Razrada u Sprintu 106-01.

### 5.4 Lige i dueli po jezicima (27. 12., računi 4 i 5)

Jezik sučelja i duela slijedi igru zemlje (adresa `/gb/`, `/tr/` …). **Meksičke igre nema** u popisu zemalja (oznaka `mxs` postoji samo u Lernenu) – španjolski je pregledan na igri `/es/` („español de España“); pitanje P11.
Na svakom jeziku: stranica Duella mobilno i široko, Skretnica do kraja između dva računa, tablica lige „Proba pregled 5“ mobilno i široko. Klasični duel nije ponavljan na svim jezicima – greška iz 5.3 ne ovisi o jeziku (provjereno de, en, tr).

| Jezik (igra) | Duell, otvaranje | Skretnica | Rezultat | Liga | Nalaz na tom jeziku | Slike |
|---|---|---|---|---|---|---|
| njemački `/de/` | 1,08 s | u redu („Weiche“) | Proba4 6 : 5 | u redu, 0,26 s | zvjezdica u odgovoru | 96–107 |
| engleski `/gb/` | 1,36 s (`fahrt` 519 ms) | u redu („Switch“) | Proba5 3 : 0 (nula su moji promašeni dodiri, ne greška igre) | u redu, mobilno i široko | čip lige „Germany“ | 109–116 |
| turski `/tr/` | 0,87 s | u redu („Makas“) | Proba4 3 : 1 | u redu, mobilno i široko | put „Rakip: Rakip“; gumbi rezultata nejednake visine; podnožje tik uz navigaciju | 117–123 |
| srpski `/rs/` (latinica) | 0,91 s | u redu („Skretnica“) | Proba4 3 : 2 | u redu, mobilno i široko | – | 124–129 |
| makedonski `/mk/` | 0,65 s | u redu („Скретница“), `weiche_starten` 309 ms, `weiche_zug` 73–98 ms | 1 : 1, pobjeda Proba5 (manje krivih) | u redu, mobilno i široko | „Дуел: 🇲🇰 Mazedonisch (Nordmazedonien)“ – naziv jezika njemački; datum u ligi „So., 27.12.“ njemački | 130–135 |
| španjolski `/es/` | 0,58 s | u redu („Cambio“), 306 ms, 63–106 ms | Proba5 2 : 1 | u redu, mobilno i široko | „1 acertadas“ | 136–141 |
| francuski `/fr/` | 0,60 s | u redu („Aiguillage“), 440 ms, 67–105 ms | Proba4 2 : 1 | u redu, mobilno i široko | „1 juste1 · 2 faux“, „2 juste2“ (red iznad: „2 juste(s)“) | 142–147 |
| talijanski `/it/` | 0,56 s | u redu („Scambio“), 341 ms, 61–109 ms | Proba5 3 : 2 | u redu, mobilno i široko | „1 sbagliate“ | 148–153 |

**Zajedničko svim jezicima:** tekstovi Duella, Skretnice i lige su prevedeni (osim navedenog); ćirilica i dijakritici se prikazuju ispravno; ocjena na pregledu ostaje „1000“; član lige vidi čip zemlje u kojoj je liga osnovana na svom jeziku („Germany“, „Almanya“, „Nemačka“, „Германија“, „Alemania“, „Allemagne“, „Germania“) – pitanje P10; četiri kartice lige („Gruppe“) padaju u drugi red i u širokom prikazu.

### 5.5 Račun s probom: Fahrgast, Statistik, Erfolge, Lernen, vožnja u širokom prikazu

| # | Ekran | Stanje | Vrijeme | Napomena | Slika |
|---|---|---|---|---|---|
| 1 | Fahrgast (račun 4) | u redu | 0,8 s | `fahrt` 468 ms; Meine Spiele, Mein Fortschritt, Fahrscheine, Profil, Einstellungen, „Dein Abo: Probe · noch 7 Tage“ | 154 |
| 2 | Fahrgast → Profil → „Ändern“ → „Land“ | sitnica | odmah | u popisu kodovi AM, AZ, GE; 42 stavke, bez HR, RS, GB | – |
| 3 | Statistik – Überblick (račun 1) | u redu | 0,6 s | proba otključava svih pet kartica; uz najbolju vožnju „Tag 2605“ (P2); „0 % der Karte erobert“, a kartica Karte piše 12,5 % (P12) | 155 |
| 4 | Statistik – Fahrtenbuch | u redu | 0,1 s | `duell_fahrtenbuch` 116 ms, `meine_favoriten` 109 ms (toplo; jučer hladno 1,7 s) | 156 |
| 5 | Statistik – Karte | u redu, pitanje | 0,1 s | „12,5 % · 8 von 81 Feldern“ (8 / 81 = 9,9 %); ispod „0 von 453 Bahnhöfen“; zemlje kodovima (AL, AM, AT …) – P12 | 157 |
| 6 | Statistik – Wissen | u redu | 0,1 s | područja, rijetki odgovori, vrijeme po odgovoru | 158 |
| 7 | Statistik – Duell | u redu | 0,4 s | `duell_profil` 375 ms; bez duela „Statistik nach dem ersten Duell.“ | 159 |
| 8 | Erfolge | u redu | 1,3 s | `fahrt` 447 ms | 160 |
| 9 | Lernen s probom | u redu | 1,9 s | `lern_version` 1218 ms; **svih 10 linija otključano**, nema „3 Stationen gratis“; isti krivi nazivi jezika kao gostu (106-03) | 161 |
| 10 | Lernen – linija 5 | u redu | 0,6 s | `lern_saetze` pozvan dvaput (621 i 624 ms); otvara se „Fahrt nach Human being“ | 162 |
| 11 | Heute s računom, široko (račun 2) | u redu | 0,56 s | oblačić „Alle Anleitungen findest du hier“ 3 / 3 opet (P6) | 163 |
| 12 | Vožnja u širokom prikazu, 8 pitanja | u redu | prvi odgovor 1,1 s (`fahrt` 746 + 370 ms), dalje ispod 1 s | pitanje gore, karta ispod; na ovoj ruti natpisi se ne preklapaju; „Element of Crime“ odbijen kao njemački bend (sadržaj) | 164, 165, 167 |
| 13 | Karta nakon pet odgovora | pitanje | – | zaglavlje karte „Büdingen 295 km“, a oznaka zadnjeg kolodvora „Fulda“ – isto kao P1 | 166 |
| 14 | Dnevna bilanca, široko | u redu, pitanja | 0,6 s | „Aachen → Potsdam · 765 km · 📍 Jena · 493 km · 64 %“; „Deine Karte: 10 von 81 Feldern · 10,8 %“ (račun 1: 8 polja = 12,5 %) – P12; „Neues Andenken: State Champion“ i „Neuer Erfolg: Souvenir · Holz“ – engleski nazivi u njemačkom sučelju | 168 |
| 15 | Liga nakon vožnje, široko | u redu | 0,3 s | Proba2 prvi, 64 %, 493 km, ruta na karti lige; na popisu liga kartica piše „1/5 gefahren · du 1. · Monat 3. · Proba1 64 %“ – ime uz postotak čita se kao da je Proba1 odvozio 64 % | 169 |

### 5.6 Katalog na računu s probom (račun 3, mobilno, dan vožnje 12)

Sve 52 igre se otvaraju, pokazuju današnji polazak i gumb za polazak; nijedan zahtjev odbijen. Vožnja je odvožena samo u `/de/` (račun 2).

| Igra | Polazak | Vrijeme | | Igra | Polazak | Vrijeme |
|---|---|---|---|---|---|---|
| `/ko-eu/` | Neapel | **2,9 s** (`fahrt` 1898 ms) | | `/fr/` | Bressuire | 1,2 s |
| `/ir-dach/` | Sitten | 0,7 s | | `/es/` | Alicante | 0,5 s |
| `/ir-exyu/` | Skënderaj | 0,9 s | | `/pt/` | Arcos de Valdevez | 0,6 s |
| `/ir-benelux/` | Bastenaken | 0,8 s | | `/it/` | Pescara | 0,5 s |
| `/ir-brit/` | Tralee | 0,8 s | | `/dk/` | Hjørring | 0,7 s |
| `/ir-fr/` | Fribourg | 0,9 s | | `/ee/` | Maardu | 0,5 s |
| `/ir-iber/` | Don Benito | 1,3 s | | `/fi/` | Kauhava | 0,5 s |
| `/ir-apen/` | Grosseto | 0,8 s | | `/lt/` | Panevėžys | 0,6 s |
| `/ir-nord/` | Nurmijärvi | 1,1 s | | `/lv/` | Jelgava | 0,6 s |
| `/ir-v4/` | Uście nad Łabą | 0,8 s | | `/no/` | Narvik | 0,8 s |
| `/ir-jie/` | Xanthi | 1,2 s | | `/se/` | Växjö | 0,6 s |
| `/ir-istok/` | Sagaredscho | 0,9 s | | `/cz/` | Karlovy Vary | 0,5 s |
| `/ir-tr/` | Klagenfurt | 0,8 s | | `/hu/` | Győr | **2,8 s** (`fahrt` 2499 ms) |
| `/de/` | Aachen | 0,6 s | | `/pl/` | Ostróda | 1,7 s (`fahrt` 1013 ms) |
| `/at/` | Reutte | 0,6 s | | `/sk/` | Liptovský Mikuláš | 0,7 s |
| `/ch/` | Zermatt | 0,7 s | | `/ua/` | Запоріжжя | 0,7 s |
| `/hr/` | Osijek | 0,5 s | | `/al/` | Tepelenë | 0,8 s |
| `/ba/` | Visoko | 1,1 s | | `/bg/` | Крумовград | 0,6 s |
| `/me/` | Nikšić | 0,6 s | | `/gr/` | Λάρισα | 0,6 s |
| `/mk/` | Гевгелија | 0,6 s | | `/md/` | Căușeni | 0,7 s |
| `/rs/` | Sombor | 0,4 s | | `/ro/` | Ploiești | 0,7 s |
| `/si/` | Ptuj | 0,8 s | | `/am/` | Մասիս | 0,8 s |
| `/xk/` | Podujevë | 0,6 s | | `/az/` | Quba | 0,8 s |
| `/be/` | Mechelen | 0,8 s | | `/ge/` | ყვარელი | 0,8 s |
| `/nl/` | 's-Hertogenbosch | 0,5 s | | `/tr/` | Niksar | 0,8 s |
| `/gb/` | Belfast | 0,6 s | | `/ie/` | Castlebar | 0,5 s |

Sporo je ono gdje je Edge funkcija `fahrt` bila hladna (`/ko-eu/`, `/hu/`, `/pl/`) – isti uzrok kao kod gosta (106-06 i 106-07); jučer spori `/cz/`, `/ua/`, `/be/`, `/ir-jie/` danas su 0,5–1,2 s.
**Opažanje (P4 vrijedi i za račun):** otvaranje adrese druge igre i prijavljenom igraču mijenja jezik sučelja i „moje igre“. Nakon obilaska račun 3 u „Meine Spiele“ ima Europe / **Simplon** / Deutschland umjesto Europe / DACH / Deutschland (zadnja otvorena IR igra bila je `/ir-tr/`).
Slike: 170 (KO-EU), 171 (HR).

## 6. Podaci nastali pregledom – ukloniti prije otvaranja (plan izdanja G1)

| Što | Oznaka | Nastalo |
|---|---|---|
| Gost (od 27. 12. račun 1, vidi dolje) | `Gast-929103` | 26. 12. 2026. 12:00 UTC, profil ugrađenog preglednika |
| Vožnja gosta | `/de/`, 26. 12., Bayreuth → Rostock, 416 km, 59 %, 26 bodova, Stufe 1, Andenken „Feiertagsfahrer“ | – |
| Lernen gosta | de → en, linija „Zahlen“, 1 odgovor | – |

**Pet probnih računa – OSTAJU** (Krešimir 26. 12.: ne brisati, ne ulaze u G1 dok ne kaže drukčije). Adrese i Fahrgast-brojevi upisuju se ovdje nakon dijela 5.

| # | Adresa | Fahrgast-Nr. | Proba do |
|---|---|---|---|
| 1 | `nova.rjesenja+proba1@gmail.com` | `Gast-929103` (jučerašnji gost pregleda – prijavom je postao račun, vožnja od 26. 12. ostala uz njega) | 3. 1. 2027. |
| 2 | `nova.rjesenja+proba2@gmail.com` | `Gast-342656` | 3. 1. 2027. |
| 3 | `nova.rjesenja+proba3@gmail.com` | `Gast-521788` | 3. 1. 2027. |
| 4 | `nova.rjesenja+proba4@gmail.com` | `Gast-810820` | 3. 1. 2027. |
| 5 | `nova.rjesenja+proba5@gmail.com` | `Gast-839448` | 3. 1. 2027. |

Nadimci u ligi i duelu: Proba1 … Proba5. **Nastalo 27. 12. uz te račune (ostaje u bazi):**
- lige „Proba pregled 5“ (kod `8KXLL8`, pet članova), „Proba granica 2“ i „Proba granica 3“ (samo račun 1);
- osam odigranih duela Skretnice između Proba4 i Proba5 (de, en, tr, sr, mk, es, fr, it) i nekoliko započetih klasičnih duela koji su zbog greške prebačeni na Skretnicu; ocjene nakon pregleda Proba4 994, Proba5 1006; potrošeni Fahrscheini (računi 4 i 5 imaju još po 1; pokretanje duela troši jedan, prihvaćanje ne);
- vožnja računa 2 u `/de/` 27. 12.: Aachen → Jena, 493 km, 64 %, 25 bodova, Andenken „State Champion“;
- račun 3: „moje igre“ promijenjene obilaskom kataloga (Europe / Simplon / Deutschland);
- račun 1: otvorena linija 5 u Lernenu (bez odgovora).

## 7. Pitanja za Krešimira (odluke, ne greške koda)

- **P1** Bilanca: mjesto dolaska „Paderborn · 416 km“ na kartici, „Bad Pyrmont“ u zaglavlju vožnje i Fahrtenbuchu. Što je točno mjesto za 416 km? **Odlučeno 27. 12.: svugdje mora biti isti naziv → Sprint 106-12 A.**
- **P2** `/de/reisen/` piše „Tag 2605“, igra „Tag 11“. Treba li isti broj? **Odlučeno 27. 12.: broj dana se igračima ne prikazuje nigdje → Sprint 106-14.**
- **P3** `/` vodi novog posjetitelja na `/ir-dach/`, prije izbora zemlje. Namjerno? **Odlučeno 27. 12.: najprije izbor zemlje; nacionalnu ligu bira igrač, IR i KO se dodjeljuju same → Sprint 106-05.**
- **P4** Otvaranje adrese druge igre mijenja jezik sučelja i „moje igre“ gosta. Namjerno i za igrača koji samo slijedi tuđu poveznicu? **Odlučeno 27. 12.: jezik sučelja po poveznici je u redu, ne mijenja se; IR liga kojoj igračeva zemlja ne pripada igraču se ne prikazuje (P4a) → Sprint 106-05.**
- **P5** Sadržaj: polasci dana 26. 12. su Луганськ (`/ua/`) i გალი (`/ge/`) – mjesta na okupiranom području; odgovor „Montabaur“ odbijen za „Stadt an Autobahn“. Samo napomena. **Odlučeno 27. 12.: karte i mjesta po međunarodno priznatim granicama (službeni podaci) – ostaje kako jest.**
- **P6** Čarobnjaci: nakon prve vožnje dva čarobnjaka zaredom; oblačić „Alle Anleitungen findest du hier“ vraća se pri svakom otvaranju dok se ne zatvori; ukrasni avion i leptir prelaze preko teksta. **Odlučeno 27. 12.: jedan čarobnjak odjednom, oblačić samo jednom, ukras nikad preko teksta → Sprint 106-15.**
- **P7** Proba od 7 dana: račun smije osnovati samo 3 lige (kao bez pretplate), a ponuda obećava „bis zu 20 eigene Ligen“. Treba li proba dati iste granice kao pretplata? (slika 85) **Odlučeno 27. 12.: ostaje 3 lige na probi; mijenja se samo tekst ponude → Sprint 106-11.**
- **P8** Gumb „7 Tage gratis“ postoji samo na kartici u Fahrgastu; u prozoru Konto & Abo → Abo su samo cijene. Treba li biti na oba mjesta? (slika 72) **Odlučeno 27. 12.: na oba mjesta → Sprint 106-08 d.**
- **P9** Ocjena „1000“ na pregledu Duella ne mijenja se nakon duela (u duelu i na rezultatu se mijenja). Namjerno do desetog duela ili greška prikaza? (slike 112, 116) **Odlučeno 27. 12.: greška; pregled pokazuje stvarnu ocjenu → Sprint 106-09 a.**
- **P10** Liga osnovana na njemačkoj igri: članovi koji igraju na drugoj igri vide čip „Deutschland“ na svom jeziku. Treba li član vidjeti svoju zemlju ili zemlju lige? **Odgovor 27. 12.: jezik i zemlja su dva pojma i ne miješaju se (duel određuje jezik); čip je naziv igre Vožnje, dakle zemlja lige – ostaje → Sprint 106-10 f i Pravila.**
- **P11** Meksički španjolski: u popisu zemalja nema meksičke igre (`mxs` samo u Lernenu). Planira li se prije otvaranja? **Odgovor 27. 12.: igre za cijelu Ameriku (bez Brazila) će se raditi; to je posao novih zemalja, nije dio Sprinta 106.**
- **P12** **Odlučeno 27. 12.: postotak ostaje po površini (tako ga kod već računa), Überblick 0 % je greška → Sprint 106-13.** Postotak karte: račun 1 „8 von 81 Feldern · 12,5 %“, račun 2 „10 von 81 Feldern · 10,8 %“, a Überblick istog računa „0 % der Karte erobert“. Koji se postotak računa iz čega (polja, površina, kolodvori)?

## 8. Što nije pregledano

- Klasični duel nakon izbora tema (ne kreće – 5.3); zato ni runde, rezultat ni ocjena klasičnog duela.
- Rangliste s više od 10 duela; izazov prijatelju poveznicom („Freund herausfordern“) i „Revanche“.
- Meksički španjolski (igra ne postoji).
- Lige s pravim rezultatima više članova istog dana (odvozio je samo račun 2) i kraj mjeseca u ligi.
- Spajanje dvaju računa (isprobava Krešimir sam).
- Vožnja do kraja u ostalih 51 igri (provjereno samo otvaranje i polazak).
- Plaćanje (Paddle), stvarno slanje obrazaca `/cancel/` i `/withdraw/`.
- Drugi preglednici i pravi mobitel; sva mjerenja su s jedne brze veze.

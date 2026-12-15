# 41 – Testni plan za zatvoreni online test (test.wieweit.com)

> Verzija 27. 11. 2026, 18:30. Za ispis: svaki redak ima stupce **OK** (✓ / ✗) i **Napomena**. Redoslijed odjeljaka je i
> preporučeni redoslijed testiranja: prvo ono što tester vidi prvi dan. Dani u igri: Bundesliga počinje 16. 11. (danas Tag 12),
> Regio lige 20. 11. Testni računi: `nova.rjesenja@gmail.com` = tester (Testmodus), ukućani = obični igrači.
> Nalaze upisivati u `A_Doku/AC_Sprint/ZZ_kasnije/42_Dnevnik_testa.md` (datum, uređaj, korak, što se dogodilo).

Uređaji za svaki prolaz: **Android (Chrome + instalirana app)**, **iPhone (Safari)**, **računalo (Chrome)**. Mobitele testirati
**preko mobilnih podataka**, ne Wi-Fi.

Oznake: 🔴 = mora raditi za test · 🟡 = važno · ⚪ = lijepo da radi

---

## 0. Prije početka (Kresimir, jednom)

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 0.1 | `https://test.wieweit.com` u pregledniku na računalu | Naslovnica, „Tag N“ u zaglavlju, bez grešaka u konzoli (F12) | | |
| 0.2 | `view-source:` naslovnice → traži `noindex` | `<meta name="robots" content="noindex…">` postoji; `/robots.txt` zabranjuje sve | | |
| 0.3 | Supabase → Authentication → URL Configuration | Site URL `https://test.wieweit.com`, Redirect `https://test.wieweit.com/**` | | |
| 0.4 | Admin (lokalno, `python -m http.server 8090` u `B_App/admin`) → Einstellungen → Testmodus | Popis e-mailova testera točan | | |
| 0.5 | `npm run supabase:tage -- --trocken` (web/) | Prvi redak = današnji dan, stanice iste kao na naslovnici | | |

---

## 1. Prvi dolazak – gost (bez prijave) 🔴

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 1.1 | Otvori `test.wieweit.com` na mobitelu (mobilni podaci) | Učita se za < 3 s; karta i 8 vozila ispod; nema vodoravnog skrolanja | | |
| 1.2 | Kartica „So geht's“ (3 retka) → „Los geht's“ | Kartica nestane, ostaje izbor polazišta | | |
| 1.3 | Zaglavlje: „Tag N“, „?“, Anmelden, zvuk, mjesec (tamni način) | Sve vidljivo, gumbi ≥ 44 px, ništa ne izlazi iz ruba | | |
| 1.4 | „?“ (Regeln) | Otvore se pravila; „Zurück“ vraća na naslovnicu | | |
| 1.5 | Mjesec (tamni način) | Boje se promijene, sve čitljivo; ostaje nakon ponovnog učitavanja | | |
| 1.6 | Zvuk uključi/isključi | Ikona se mijenja; pri vožnji zvuk vozila ima/nema | | |
| 1.7 | Red liga: Bundesliga, Regio Nord/Ost/Südwest … | Regio lige bez prijave: dodir pokazuje poruku da treba prijava (ne ruši se) | | |
| 1.8 | Kao gost: Freunde, Duell, Fahrgast (ikona osobe) | Freunde/Fahrgast nude prijavu; Duell dostupan i gostu (jedan gumb) | | |
| 1.9 | Gost **ne vidi** testne gumbe (izbor dana, „Tag zurücksetzen“, „Test:“ redak) | Nema ih nigdje | | |

---

## 2. Vožnja (Bundesliga, 8 pitanja) 🔴

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 2.1 | Odaberi polazište (1 od 3) | Karta se pojavi, odredišta (2) se nude | | |
| 2.2 | Odaberi odredište | Prikaže se trasa, km do cilja, „Fahrt starten“ / kreće prvo pitanje | | |
| 2.3 | Pitanje 1/8: tekst, brojač (30 s), polje, „Senden“ | Tipkanje moguće od prve sekunde; brojač teče | | |
| 2.4 | Upiši **čest** odgovor (npr. „Berlin“ na Stadt-pitanje) | Prepoznat; vozilo sporo (Fahrrad/Bus); km mali; rijetkost riječju (häufig) | | |
| 2.5 | Upiši **rijedak** točan odgovor | Brže vozilo (Zug/Flugzeug); km veći; „selten“ | | |
| 2.6 | Upiši tipfeler („Münhcen“) | „Meinst du München?“ → Ja → prihvaćen | | |
| 2.7 | Upiši krivi/nepoznat odgovor | Signalstörung (0 km), ne ruši se; može se kandidirati („Melden“) | | |
| 2.8 | Ne upiši ništa, pusti brojač do 0 | Automatski „ohne Eingabe“, ide dalje | | |
| 2.9 | Karta tijekom vožnje | Vlak se pomiče, polja kroz koja prolazi boje se; natpis km do cilja | | |
| 2.10 | Lokalno pitanje (1 od 8, mjesto na trasi) | Pitanje o mjestu na trasi; radi kao ostala | | |
| 2.11 | Gumb „Nächste Frage“ na mobitelu | Uvijek vidljiv (fiksno dolje), ne treba skrolati | | |
| 2.12 | Sponzorsko vozilo (Meta/Musterfirma „ANZEIGE“) kad se dobije | Logo + „Anzeige“ uz odgovor; dodir logotipa ne ruši | | |
| 2.13 | Zatvori preglednik usred vožnje → otvori ponovo | Vožnja se nastavlja gdje je stala (ne kreće iznova) | | |
| 2.14 | Mobilni podaci isključeni usred pitanja → uključi | Poruka o mreži, nakon povratka nastavlja; nema dvostrukog slanja | | |
| 2.15 | Radar (> 110 % samo s Raketom) | Ako se dogodi: poruka „geblitzt“, vožnja završava prema pravilu | | |

---

## 3. Tagesbilanz (kraj vožnje) 🔴

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 3.1 | Nakon 8. pitanja | Tagesbilanz: km, % od mogućeg, osvojena polja (km² samo u detaljima), popis odgovora | | |
| 3.2 | Svaki odgovor: vozilo, km, rijetkost, „Alle Antworten“ | Otvara popis odgovora pitanja (nakon zatvaranja dana puni popis) | | |
| 3.3 | Usporedba (od 10 vožnji) / vlastiti prosjek | Prikaz bez greške i kad je prvi dan („noch nicht“) | | |
| 3.4 | „+ N Bahnpunkte“ | Vidljivo odmah, isti broj kasnije u Fahrgastu | | |
| 3.5 | „Teilen“ | Dijeljenje otvara sistemski dijalog (mobitel) / kopira tekst; slika za dijeljenje | | |
| 3.6 | Tri sljedeća koraka (Freunde, Duell, Regio) | Gumbi vode na prave stranice | | |
| 3.7 | „Nochmal fahren – nur zum Spaß“ | Nova vožnja istog dana, **bez** upisa (Fahrtenbuch ostaje stara) | | |
| 3.8 | „Deine Statistik ›“ (prijavljen) | Otvara Statistik | | |
| 3.9 | Replay (ako postoji) | Animacija odgovora, 0,75 s po koraku | | |
| 3.10 | Sutradan: isti račun, otvori igru | Novi dan, jučerašnja vožnja u Fahrtenbuchu; jučer besplatno vidljiv | | |

---

## 4. Prijava i račun 🔴

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 4.1 | Anmelden → e-pošta → „Code senden“ | E-pošta od `noreply@mail.wieweit.com` stiže < 1 min (provjeri spam) | | |
| 4.2 | Upiši kod | Prijavljen; gost-vožnje ovog uređaja prebačene na račun (poruka „verschoben“) | | |
| 4.3 | „Mit Google anmelden“ (test-user) | Povratak na test.wieweit.com prijavljen; ime iz Googlea | | |
| 4.4 | Google s računom koji **nije** test user | Googleova poruka „app nije verificirana / nemaš pristup“ – očekivano | | |
| 4.5 | Prijava na drugom uređaju istim računom | Isti podaci (vožnje, Bahnpunkte, lige) | | |
| 4.6 | Isti račun, isti dan, drugi uređaj → pokušaj druge službene vožnje | „already_completed“ / vožnja nije službena, poruka jasna | | |
| 4.7 | Fahrgast → Spitzname promijeni | Sprema; vidljiv u Freunde-ligi; zabranjeni/predugi nazivi odbijeni | | |
| 4.8 | Heimatbahnhof / mjesto | Sprema; prikaz u kartici igrača | | |
| 4.9 | Abmelden | Postaje gost; „Anmelden“ se vraća; nema tuđih podataka | | |
| 4.10 | Konto löschen (tek na kraju testa, posebnim računom!) | Potvrda; podaci obrisani; igra kreće kao novi gost | | |

---

## 5. Fahrgast (profil) 🟡

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 5.1 | Fahrgast na mobitelu | Sve kartice vidljive bez vodoravnog skrolanja: Erfolge + Bahnpunkte, Fahrscheine (jedan redak), Statistik, lige, Abo, Meldungen, Konto | | |
| 5.2 | Kartica Erfolge: razina (Stufe + broj), „noch N bis …“ | Brojevi odgovaraju Erfolge-stranici | | |
| 5.3 | Fahrscheine 🎫 N 👥 N ⓘ Details | Details otvara pregled karata i prozora | | |
| 5.4 | Statistik pločice (dodirljive) | Otvaraju odgovarajući odjeljak Statistike | | |
| 5.5 | Kartica Abo (Konto bez Aboa) | „7 Tage gratis“ / Abo gumb; bez skočnih prozora | | |
| 5.6 | Meldungen (prijavljeni odgovori) | Popis s statusom (offen / anerkannt / abgelehnt) | | |

---

## 6. Fahrtenbuch, favoriti, ponovna vožnja 🟡

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 6.1 | Fahrtenbuch (kalendar) | Odvoženi dani s km/%; danas + jučer otvoreni; stariji zaključani bez Aboa | | |
| 6.2 | Dodir na odvoženi dan | Detalji: trasa, odgovori, „x % gleich“ (koliko igrača isto) | | |
| 6.3 | ★ Favorit | Zvjezdica ostaje nakon ponovnog učitavanja; red „★ Favoriten“ | | |
| 6.4 | „Diesen Tag fahren“ – jučer | Vožnja jučerašnjeg dana „nur zum Spaß“; „Zurück zu heute“ vraća | | |
| 6.5 | „Diesen Tag fahren“ – prije 3 dana bez Aboa | Zaključano s gumbom Abo (bez skočnog prozora) | | |
| 6.6 | Propušten dan (nije vožen) | Označen kao „spielbar“, može se odvesti (ne službeno) | | |

---

## 7. Freundesliga 🔴

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 7.1 | Freunde → „Liga gründen“ (prijavljen) | Ime lige; liga se pojavi; ti si osnivač | | |
| 7.2 | Pozivnica (link/kod) → drugi račun na drugom uređaju | Pridruživanje radi; član vidljiv obojici | | |
| 7.3 | Granice: 3 lige / 10 članova | Prekoračenje daje jasnu poruku | | |
| 7.4 | Tablica dana: članovi, %, km, „Fahren“ za one koji nisu vozili | Redak „ich“ označen; tvoj % desno | | |
| 7.5 | Dodir člana → njegovi odgovori | Pitanje + odgovor + km + mjesto u ligi + najbolji odgovor lige; **ništa ne izlazi iz kartice (Android nalaz 27. 11.)** | | |
| 7.6 | Kartica igrača (dodir imena) | Spitzname, razina, značke (do 3), Heimatbahnhof; blokiranje | | |
| 7.7 | Karta lige / statistika lige | Učita se; nema grešaka kad liga ima 1 člana | | |
| 7.8 | Mjesečna tablica, Tagessieger (+10 Bahnpunkte) | Nakon dana s ≥ 2 vožnje: pobjednik označen | | |
| 7.9 | Regio čip u Freundeslizi | Prebacuje prikaz lige na Regio dan | | |
| 7.10 | Kao gost: Freunde | Poziv na prijavu; pozivnica preko linka vodi na prijavu pa u ligu | | |
| 7.11 | Napusti ligu / osnivač uklanja člana | Potvrda („Abbrechen“ glavni, „Entfernen“ crven); liga ostaje | | |

---

## 8. Gruppenfahrscheine i grupni izazov 🟡

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 8.1 | Fahrgast → Fahrscheine → zaliha (start 5 obične, 2 grupne) | Brojevi; rok besplatnih 7 dana | | |
| 8.2 | Freundesliga → kartica „Gruppe“ → izazov (do 5 protivnika, 2 teme × 5 pitanja) | Troši 1 grupnu kartu; protivnici dobiju obavijest u ligi | | |
| 8.3 | Protivnik odigra | Rezultat kad su svi gotovi; Bahnpunkte za grupni izazov | | |
| 8.4 | Prozori: Frühzug 05:00–05:09 (×3), Pendlerzug 07:01–07:13 (×2), Mittagszug, Feierabendzug | Vožnja u prozoru daje više karata; „HeuteZeile“ pokazuje stanje | | |
| 8.5 | Zona iz IP-a (Worker `/api/zone`) | Prozor po lokalnom vremenu igrača | | |

---

## 9. Duell 🔴

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 9.1 | Duell → jedan gumb „Duell starten“ (i gost) | Traži protivnika / otvoreni duel | | |
| 9.2 | Izazov prijatelju linkom (`?duell=KOD`) na drugi uređaj | Protivnik otvara link → duel se nudi; i gost može | | |
| 9.3 | Tema iz Kataloga (01–05 su u bazi) | Ponuđene teme = grupe 01–05; ponuđena tema se ne ponavlja u duelu | | |
| 9.4 | Runde: 20 s po pitanju, 4 odgovora, objašnjenja nakon odgovora | Točan zelen, krivi crven, objašnjenje čitljivo | | |
| 9.5 | Oba igrača online → po rundama | Čekanje na protivnika jasno prikazano; nitko ne zapne | | |
| 9.6 | Protivnik odgovara kasnije (do 24 h) | Rezultat tek kad su oba gotova; tuđi odgovori tek tada | | |
| 9.7 | Nakon duela: Revanche / Teilen / poziv u ligu | Sva tri rade | | |
| 9.8 | Duell-statistika (Duell → Statistik, Statistik → Duell) | Elo, dueli, protivnici (popis zatvoren, gumb „Gegner (n)“) | | |
| 9.9 | 5 duela zaredom s istim protivnikom | Pitanja se ne ponavljaju | | |

---

## 10. Regio lige 🟡

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 10.1 | Prijavljen → Regio Nord/Ost/West/Südwest/Bayern | Besplatno uz prijavu; 6 pitanja; dan 8 (start 20. 11.) | | |
| 10.2 | Vožnja Regio | Kao Bundesliga, bez Rückfahrta; karta regije | | |
| 10.3 | Prelazak Regio → Bundesliga → Regio | **Ne ruši se** (nalaz O1 Sprinta 21) | | |
| 10.4 | Regio stranica `/de/regio/nord/` (Reisen) | Javna stranica dana s trasom (bez odgovora dok dan traje) | | |

---

## 11. Erfolge, Bahnpunkte, proslava 🟡

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 11.1 | Fahrgast → Erfolge | 15 Erfolga × 8 razina + zbirka Andenken; postotak igrača | | |
| 11.2 | Prva vožnja dana / cilj / 7 dana zaredom | Bahnpunkte po pravilu (km÷10, cilj +20, 7 dana +50, Raketa +10) | | |
| 11.3 | Nova razina Erfolga | **Proslava** (konfeti, fanfara, Teilen/Weiter) najviše jednom dnevno; „+ N weitere“ otvara popis | | |
| 11.4 | Guthaben → zamjena 200 → 1 Fahrschein / 500 → 1 Gruppenfahrschein | Stanje se smanji, karta se doda | | |
| 11.5 | Javna stranica `/de/erfolge/` | Katalog + % igrača, bez osobnih podataka | | |

---

## 12. Statistik (prijavljen) ⚪

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 12.1 | Gost → Statistik | Ništa / poziv na prijavu | | |
| 12.2 | Konto: 12 pločica pregleda + Wissen ukratko + gumb Abo/„7 Tage gratis“ | Pločice koje su klikabilne otvaraju odjeljak (pravilo dodirljivosti) | | |
| 12.3 | Odjeljci od „Seltenste Antworten“ naniže sklopljeni | Klik na naslov otvara/zatvara (samo Abo/proba) | | |
| 12.4 | Histogrami u % (ne km) | Dani u tjednu, 24 sata, zadnjih 14 dana vs prosjek | | |
| 12.5 | „Alle“ lige | Imena kolodvora Regio liga ispravna (ne šifre) | | |
| 12.6 | Wissen po 9 područja → teme/grupe Kataloga | Dva stupnja, dodir otvara | | |

---

## 13. Abo i proba (Paddle sandbox) 🟡

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 13.1 | Fahrgast → „7 Tage gratis“ | Proba aktivna 7 dana; Fahrtenbuch i Statistik otključani | | |
| 13.2 | Abo (Paddle u novoj kartici, test kartica 4242…) | Nakon plaćanja Abo aktivan; Fahrscheine 300 + 60 | | |
| 13.3 | Abo verwalten → portal (otkaz jednim klikom, „Doch behalten“) | Portal se otvara; otkaz vrijedi do kraja razdoblja | | |
| 13.4 | Paket Fahrscheina (2000 + 600) | Kupnja prolazi; stanje se poveća | | |
| 13.5 | Konto löschen s aktivnim Aboom | Poruka „abo_laeuft“ – prvo otkazati | | |

---

## 14. Reisen i Bahnhöfe (javne stranice) ⚪

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 14.1 | Reisen → današnji dan | Stranica dana: trasa, stanice, bez odgovora dok dan traje | | |
| 14.2 | Jučerašnji dan | Najčešći odgovori po pitanju (javno) | | |
| 14.3 | Bahnhof stranica (npr. `/de/bahnhof/freiburg/`) | Tekst + slike (252 slike); tražilica kolodvora | | |
| 14.4 | `/sitemap.xml`, `/robots.txt` | Robots zabranjuje sve dok je INDEXIEREN=0 | | |
| 14.5 | Zaglavlje i navigacija na Reisen/Bahnhof/Erfolge | Iste SVG ikone i raspored kao u igri (mobitel dolje, računalo ikona + natpis u redu); tamni način | | |

---

## 15. Testmodus (samo testeri) 🔴

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 15.1 | Prijavljen `nova.rjesenja@gmail.com` (PC i mobitel, hladni start PWA-a) | Izbor dana na naslovnici, „Test:“ redak u pitanju, Mehr → Test odjeljak | | |
| 15.2 | Broj kao odgovor („175“) | Prihvaćen kao km vozila; „0“ = ništa | | |
| 15.3 | „Tag zurücksetzen“, „Feier testen“ | Rade | | |
| 15.4 | `?tag=60` u adresi | Tester: dan 60; ostali: današnji dan | | |
| 15.5 | Ukućanin (Google test user, nije na popisu) | **Ništa** od gore navedenog | | |
| 15.6 | Admin → Einstellungen → Testmodus: dodaj/makni adresu | Vrijedi nakon ponovne prijave/učitavanja (≤ 60 s na serveru) | | |

---

## 16. PWA, mreža, dva uređaja ⚪

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 16.1 | Android: ponuda „Installieren“ → instaliraj | Ikona na početnom zaslonu, otvara bez adresne trake | | |
| 16.2 | iPhone: Safari → Teilen → „Zum Home-Bildschirm“ | Ikona, otvara se kao app | | |
| 16.3 | Novi deploy → app otvorena dulje od 15 min (Sprint 40) | Sama se tiho osvježi na novu verziju | | |
| 16.4 | Loša mreža (2G/zračni način usred vožnje) | Jasna poruka, bez gubitka vožnje | | |
| 16.5 | Dva uređaja, isti račun, istodobno | Nema dvostrukih vožnji; drugi uređaj javlja „other_device“ | | |
| 16.6 | Brzina prvog dolaska na mobilnim podacima | Karta i 3D ikone < 3–4 s | | |

---

## 17. Tekstovi i izgled (uz sve gore) ⚪

| # | Korak | Očekivano | OK | Napomena |
|---|---|---|---|---|
| 17.1 | Svaki ekran na mobitelu | Ništa ne izlazi iz ruba, bez vodoravnog skrolanja, gumbi ≥ 44 px | | |
| 17.2 | Njemački tekstovi | Bez hrvatskih/engleskih riječi, bez tehničkih ključeva (`xyz.abc`) | | |
| 17.3 | Pravilo 1.7 | Nigdje zid teksta; ⓘ najviše 1–2 rečenice | | |
| 17.4 | Tamni način na svim ekranima | Kontrast u redu (teal/žuta) | | |

---

## Što raditi s nalazom

1. Zapiši u dnevnik: datum, uređaj (Android/iPhone/PC), broj koraka (npr. 7.5), što se dogodilo, snimka zaslona.
2. Težina: 🔴 blokira igru · 🟡 smeta · ⚪ sitnica.
3. Claude popravlja → build + deploy (Kresimir) → označi korak ponovno.

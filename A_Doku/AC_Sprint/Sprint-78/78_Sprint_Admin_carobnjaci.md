# Sprint 78 – Admin po poslovima: čarobnjaci

Složeno 10. 12. 2026 na Kresimirov zahtjev („novi koncept podataka i iskustvo oko otvaranja novih igara i održavanja jezičnih paketa
trebalo bi pokazati u adminu – svi ti procesi grupirani u smislene čarobnjake“). Status: **nacrt za pregled – ništa se ne izvodi prije potvrde.**
Preduvjet: Sprint 77 deployan i 77-10 (slaganje kroz admin) gotov. Stanje baze 10. 12.: 3 karte (DE 81, HR 83, GB 91 kolodvor), 7 jezika pitanja,
4 igre (3 aktivne), 12 „ciljnih skupina“ (sad izvori pitanja), 49 jezika sučelja (8 u izborniku); `rute`, `pakete` i raspored su još **prazni**.

## Odluke Kresimira (10. 12. 2026)

1. **Popis čarobnjaka (Č1–Č9) prihvaćen.** Č1 „Pokretanje igre“ izveden kao prva verzija (Sadržaj › Pokretanje igre, 77-10).
2. **Sav sadržaj u bazi – build samo za kod.** „Nijedna promjena sadržaja bilo gdje ne smije tražiti novi build. Idemo se riješiti datoteka.“
   Veličina podataka nije problem. → **dio 78-00 „Sadržaj bez builda“ ide PRVI** (popis: `78-00_Sadrzaj_bez_builda_popis.md`), jer o njemu ovise
   Č2 „Nova karta“ i Č4 „Novi jezik sučelja“.
3. **Obrisi država i regija u bazi (Natural Earth), ciljano tržište:** Europa + Turska + Azerbajdžan + ostale post-sovjetske republike koje spadaju
   u Europu (Gruzija, Armenija, Bjelorusija, Ukrajina, Moldova, Baltik) + Rusija + Kazahstan + Sjeverna, Srednja i Južna Amerika (s Karibima) + Australija i
   Novi Zeland. **Azija i Afrika za sada ne** (složeni jezici i pisma). Procjena: ~80 država, 10–15 MB (pojednostavljeno za prikaz) + manja mjesta 2–3 MB.
4. **Nova karta poluautomatski:** kandidati za kolodvore iz Wikidate (prijedlog po pravilima: stanovnici, razmak, obvezna mjesta), veze algoritmom,
   obris iz baze; sve kao nacrt dok karta nije „spremna“. GeoNames samo jednokratno (manja mjesta), ne uživo.

5. **Noćni poslovi (10. 12.):**
   - Svi poslovi koji zatvaraju dan igre (rijetkost, statistika, bodovi/Erfolgi, znanje, produženje rasporeda) **spajaju se u jedan satni posao
     po igri** – svaka igra se zatvara kad po zoni njezine karte prođe ponoć (Amerike, Rusija, Australija). `duell-ablauf` i `details-loeschen` ostaju.
   - **Obavijest o odgovorima: c)** – samo kad se nakupi (prag), najviše jednom dnevno; prag i vrijeme podesivi u adminu.
   - **Moderacija po igri / jeziku:** pregled otvorenih odgovora **po igrama**; čisti se igra po igra s LLM promptovima kao dosad (KI-provjera).
   - Detalji odgovora brišu se nakon **15 dana** (igrači ih vide u statistici) – ostaje.
   - Automatsko produženje rasporeda **15 dana unaprijed**; inače produženje kroz čarobnjak (u pravilu jednom tjedno za sve igre).
   - Noćni poslovi su pauzirani od 77-02 i uključuju se tek nakon spajanja (78-01).
   - **Izvedeno 10. 12. (78-01a):** `Done/20261210380000_sprint78_01_tag_abschluss.sql` – `fortschritt_nacht` i `wissen_nacht` računaju „jučer“ po zoni
     igre (`game_today(igra)`), `statistik_nacht` zaključuje dan tek kad je prošao u svim aktivnim igrama (`igre_heute_min()`); četiri noćna posla
     zamijenjena jednim `wieweit-tag-abschluss` (svaki sat u :15: bodovi/Erfolgi, znanje, statistika, `tage_erzeugen` 15 dana unaprijed po igri).
     E-poruka: postavke `mail_antworten_schwelle` (20) i `mail_antworten_zeit` (09:00) u adminu › Pravila › „Rad – e-pošta adminu“ (tekstovi u bazi);
     Edge šalje najviše jednom dnevno od tog sata kad je otvorenih ≥ prag, s brojem po igri (`antworten_offen_pro_igra()`). Poslovi: `wieweit-stuendlich`,
     `wieweit-duell-ablauf`, `wieweit-details-loeschen`, `wieweit-tag-abschluss` – **svi pauzirani** dok Kresimir ne objavi Edge; uključivanje = 78-01b.
     Pregled otvorenih odgovora po igri u adminu dolazi s izbornikom „Moderacija“ (78-05).

Cilj: 48+ jezika sučelja i više karata, a nova igra = karta + jezik. Admin danas ima **6 grupa i 25 kartica složenih po tablicama**
(što je u bazi), a ne po **poslovima** (što Kresimir radi). Jedan posao (npr. nova igra) prolazi kroz 6–8 kartica u 4 grupe.

---

## 1. Stanje admina danas

Oznake: ✅ u skladu s novim modelom · ⚠️ radi, ali naziv ili logika iz starog modela · ❌ pokvareno ili suvišno.

| Izbornik › kartica | Što radi | Tablice / funkcije | Novi model |
|---|---|---|---|
| **Danas** | semafor sustava, zadaci (odgovori, partneri, plan < 14 dana), brojke dana | `admin_heute` | ✅ po igri; zadatak „plan“ treba gledati **sve** aktivne igre |
| Sadržaj › Odgovori | moderacija: KI-provjera (paketi promptova) + ručni pregled, preračun | `admin_queue`, `admin_decide`, `admin_ki_*`, Edge `preracun` | ✅ |
| Sadržaj › Odgovori dana | odgovori po pitanju za dan | `admin_antworten_tag` | ⚠️ izbornik **„ciljna skupina“** se u bazi zanemaruje (77-06c) – ukloniti; dan = igra + datum |
| Sadržaj › Pitanja (Fragen) | pregled sadržaja po jeziku: Duel po temi, Vožnja po grupi, Lernen; „Šifra“ | `admin_inhalt_sprachen`, `admin_fragen_uebersicht`, `admin_code_info` | ⚠️ tekst „njemački = master“ (ukinuto 10. 12.); samo čitanje – preklapa se s Editorom i Izdanjima |
| Sadržaj › Izdanja | izdanja Vožnje i Duela **po ciljnoj skupini**: status, prijevod, odobreno, dana | `admin_izdanja_pregled`, `admin_izdanje_status_setzen`, `admin_duell_izdanje_status_setzen` | ⚠️ „skupina“ = **izvor pitanja**; ne pokazuje koje igre koriste izdanje |
| Sadržaj › Raspored | **čarobnjak** igra → od datuma + dana → pregled; tablica po danima, „Promijeni“ dan | `admin_raspored*`, `admin_rute`, `admin_pakete` | ✅ (77-09); nema brisanja budućih dana ni „složi što nedostaje“ |
| Sadržaj › Paketi | paketi jezika igre po izvoru; „Složi pakete za igru“ | `admin_pakete`, `admin_pakete_igra` | ✅ |
| Sadržaj › Rute | rute karte, „Složi N ruta“, „Nova ruta“ na karti | `admin_rute`, Edge `rute` / `ruta_neu` | ✅ (karta se izvodi iz igre u zaglavlju) |
| Sadržaj › Zaliha (Bestand) | sažetak po igri: plan dana, duel-pitanja, rezerva | `admin_bestand` | ⚠️ preklapa se s Danas i Rasporedom – suvišno |
| Sadržaj › Igre i karte | igre (nova = karta + jezik, izvori, broj prvog dana), karte (zona, pravila rute), jezici (sučelje, oznake uređaja) | `igre`, `karte`, `jezici`, `admin_igra_*`, `admin_karta_speichern`, `admin_jezik_speichern` | ✅ matični podaci – ali tri različita pojma na jednoj kartici, a izvori se biraju iz `zielgruppen` |
| Sadržaj › Mreža | kolodvori, veze, tekstovi kolodvora, slike, „Nazivi po jeziku“ (Wikidata) | `admin_netz*`, `netz_orte/kanten/texte`, Storage `bahnhof` | ✅ po karti; karta se bira preko igre |
| Editor › Katalog | pitanja i odgovori Vožnje **po ciljnoj skupini** i izdanju: tekst, K1/K2, odgovori, aliasi, pv, KI-pomoć, premjesti/kopiraj, odobrenje | `admin_ed_*` | ⚠️ „skupina“ = izvor; odobrenje samo pitanje po pitanje |
| Editor › Grupe | nazivi 24 grupe / 144 podgrupe po skupini | `gruppen_namen`, `admin_gruppen_namen` | ⚠️ po izvoru (ili po jeziku?) – vidi Pitanja za Kresimira |
| Igrači › Traži | kartica igrača, Fahrscheini, blokada, izvoz, brisanje | `admin_spieler*`, `admin_sperre*` | ✅ |
| Igrači › Imena i lige | novi nadimci i lige, uklanjanje / preimenovanje | `admin_namen`, `admin_liga_umbenennen` | ✅ |
| Prijevod › Batch | izvoz paketa promptova u folder, povrat rezultata (Vožnja, Duel, Lernen, kolodvori, sučelje) | `admin_uebersetzen_offen`, `admin_*_offen`, `*_speichern` | ⚠️ iz doba „de = master“; nova metoda (Haiku batch + Claude u chatu) ga ne koristi za sadržaj – ostaje za **sučelje i kolodvore** |
| Prijevod › Pojedinačno | prijevod kopiranjem u chat | `admin_uebersetzen_*` | ⚠️ isto kao Batch |
| Prijevod › Sučelje | tekstovi sučelja igre i admina po jeziku, uređivanje, zastarjelo | `ui_texte`, `admin_ui_*` | ✅ |
| Prijevod › Jezici u igri | stanje prijevoda po jeziku sučelja + kvačica „u izborniku“ | `ui_sprachen`, `admin_sprachen_stand`, `admin_sprache_menue_setzen` | ✅ – ali nema „novi jezik sučelja“ |
| Rad › Partneri | zakupi vozila po tjednu, izvještaji, logo | `admin_partner*`, `sponsor_buchungen.spiel` | ❌ izbornik **„skupina“** se zanemaruje, novi zakup ima zadanu igru `"de"` (stara šifra) – treba **igra** |
| Rad › Statistika | brojke po danu i igri, Fahrscheini | `admin_statistik*`, `admin_fahrscheine` | ✅ |
| Rad › Pravila | postavke igre, pravila po igri (`spiel_regeln`), Erfolge | `admin_einstellungen*`, `admin_regeln*`, `admin_erfolg*` | ⚠️ pravila su **po igri**, a nalaze se daleko od Igre i karte |
| Rad › Sustav | veličina baze, noćni poslovi, dnevnik, povrati | `admin_system`, `admin_protokoll_liste`, `admin_erstattungen` | ✅ |
| Rad › Testni podaci | **čarobnjak** igra → raspon (i budući) → parametri → pregled → pokreni; brisanje | Edge `testdaten`, `admin_testdaten_stand` | ✅ (77-09) |
| Pomoć | kratki opis grupa | – | ⚠️ opisuje stari raspored |

**Glavni nalazi**
1. **Admin je složen po tablicama, ne po poslovima.** Sadržaj ima 10 kartica u kojima se miješaju moderacija (Odgovori), sadržaj (Pitanja, Izdanja),
   planiranje (Raspored, Paketi, Rute) i matični podaci (Igre, Mreža).
2. **„Ciljna skupina“ više ne postoji kao pojam igre**, ali se još vidi u Editoru, Izdanjima, Grupama, Odgovorima dana i Partnerima.
   U novom modelu to je **izvor pitanja** (`de-DE`, `en-GB`, `de-AT` …) koji igra uzima preko `igre.quellen`. Stupci `zielgruppen.aktiv` i
   `zielgruppen.izdanja` su zastarjeli (zamijenio ih je `igre.quellen`), a novi izvor se u adminu ne može ni napraviti.
3. **Postavke jedne igre razbacane su po 4 grupe:** Igre i karte (Sadržaj), Pravila (Rad), Partneri (Rad), Jezici u igri (Prijevod), Raspored (Sadržaj).
4. **Dva značenja riječi „jezik“:** jezik pitanja (`jezici`, 7: de, at, ch, hr, sr, bs, en) i jezik sučelja (`ui_sprachen`, 49). Oboje se zove „jezik“,
   na različitim karticama. Treba dosljedno: **jezik pitanja** i **jezik sučelja**.
5. **Nitko ne kaže „je li igra spremna“.** Za novu igru treba provjeriti 10-ak stvari (karta aktivna, nazivi i tekstovi kolodvora na jeziku, rute,
   gotovo izdanje izvora, paketi, raspored, pravila, duel-pitanja na jeziku, jezik sučelja u izborniku). Danas je to znanje u glavi i u chatu.
6. **Promjene koje traže build/deploy** (mreža, tekstovi kolodvora, jezik u izborniku) ne vide se u adminu kao „čeka objavu“.
7. Sitno pokvareno nakon 77: Partneri (skupina, `"de"`), Odgovori dana (skupina), Pitanja (tekst o masteru), Zaliha (duplikat).

---

## 2. Poslovi koje Kresimir stvarno radi

| # | Posao | Koliko često | Danas: kartice kroz koje prolazi | Gdje boli |
|---|---|---|---|---|
| P1 | **Nova karta** (AT, CH, RS, BA …): kolodvori, veze, nazivi i tekstovi kolodvora po jeziku, slike, pravila rute, obris | rijetko (po zemlji) | Claude (prvo punjenje iz Wikidate + obris) → Igre i karte → Mreža (više podkartica) → Prijevod › Batch (tekstovi) → Rute (probne) → build/deploy | nema popisa „što još nedostaje“; obris je datoteka koju admin ne vidi |
| P2 | **Nova igra** = karta + jezik (npr. `IG004-K-DE-L-hr`) | nekoliko puta mjesečno | Igre i karte → (Izdanja: je li izvor gotov) → Pravila → Rute → Paketi → Raspored → Testni podaci → Igre i karte („Aktivna“) | 6–8 kartica u 3 grupe; lako zaboraviti korak (9. 12.: Kresimir nije vidio kvačicu „Aktivna“) |
| P3 | **Novi izvor / jezik pitanja** (varijanta en-US, bliski jezik sr/bs, novi jezik es/tr): Vožnja + Duel | po planu jezika | Claude u chatu po *metodi prijevoda* (izvoz, Haiku batch, pregled, SQL) → Editor (odobrenje, pitanje po pitanje) → Grupe (nazivi) → Izdanja („gotovo“) → Igre i karte (izvor u igri) | skriptni dio (kopija izvora) nema gumb; odobrenje 165 pitanja jedno po jedno; nema pregleda „izvor X: gdje je stao“ |
| P4 | **Novi jezik sučelja** (do 49): sučelje igre, Erfolgi, nazivi i tekstovi kolodvora, Lernen | po planu jezika | Prijevod › Batch (izvoz/povrat) → Sučelje (ispravci) → Mreža › Nazivi po jeziku (po karti!) → Jezici u igri (kvačica) → build/deploy | nazivi kolodvora po svakoj karti zasebno; novi jezik se ne može dodati u adminu |
| P5 | **Novo izdanje pitanja** (ed_03 …) za izvor: odabir, odgovori, nazivi grupa, prijevod u ostale izvore, odobrenje, uključivanje u igre | mjesečno ili rjeđe | Editor (premjesti / kopiraj) → Grupe → Izdanja → Igre i karte (izvori) → Paketi → Raspored („zamijeni od“) | redoslijed se ne vidi; nakon izdanja treba ručno sjetiti se paketa i rasporeda |
| P6 | **Raspored** – produžiti, zamijeniti od datuma, promijeniti dan | tjedno (noćni posao produžuje) | Raspored (čarobnjak); ako nema ruta/paketa → Rute / Paketi | po igri jedna po jedna; nema brisanja budućih dana |
| P7 | **Dnevna smjena** – moderacija odgovora, odgovori dana, imena, sustav | dnevno | Danas → Odgovori (KI paketi) → Odgovori dana → Imena i lige → Sustav | radi; treba samo jasan redoslijed na Danas |
| P8 | **Testiranje** – testni igrači i vožnje, provjera, brisanje | po sprintu | Testni podaci (čarobnjak) | ✅ |
| P9 | **Partner / sponzor** – novi zakup, izvještaj | po prodaji | Partneri | izbor skupine umjesto igre (❌) |
| P10 | **Igrači** – podrška, brisanje, blokada | po potrebi | Igrači | ✅ ostaje pojedinačno uređivanje |
| P11 | **Pravila i Erfolgi** | rijetko | Rad › Pravila | ✅ pojedinačno; pravila igre pripadaju igri |

---

## 3. Prijedlog čarobnjaka

### Zajednički okvir (za sve čarobnjake)
- Koraci lijevo (1 … N), desno sadržaj koraka; dolje „Natrag · Dalje“; zadnji korak **Pregled → Pokreni → Napredak → Rezultat** (kao Testni podaci).
- **Stanje svakog koraka računa baza** (✅ gotovo / ⚠️ nedostaje / ⏳ čeka build), a ne pamti se u čarobnjaku – čarobnjak je ujedno
  **popis za provjeru**: može se zatvoriti i nastaviti sutra, a ponovno otvaranje pokazuje gdje se stalo. Adresa nosi čarobnjak i predmet
  (`/carobnjak/igra/?igra=IG004-K-DE-L-hr&korak=5`).
- Korak koji je već gotov može se preskočiti; svaki korak ima poveznicu „Uredi pojedinačno“ na postojeću karticu.
- Svaka radnja ide kroz postojeće `admin_*` funkcije (provjera + dnevnik); samo vlastiti dijalog (`Dialog.tsx`), nikad `confirm`.

### Č1 – Pokretanje igre (karta + jezik) · P2 · *u izradi, ovdje cjelovit popis koraka*
| Korak | Što se bira / vidi / pokreće | Postojeće | Nedostaje |
|---|---|---|---|
| 1 Karta i jezik | karta (samo aktivne ili „u pripremi“) + jezik pitanja; šifra se složi sama; upozorenje ako igra već postoji | `admin_igra_neu` | – |
| 2 Spremnost karte | nazivi i tekstovi kolodvora na jeziku igre (x / 83), pravila rute; poveznica na Č2 ako nedostaje | `admin_netz` | `admin_igra_spremnost` (vidi dolje) |
| 3 Izvori pitanja | izvor + izdanje; nude se samo **gotova** izdanja na jeziku igre, s brojem pitanja i „dovoljno za N dana“ | `igre.quellen`, `admin_izdanja_pregled` | filtar izvora po jeziku (`zielgruppen.sprache` → `jezici`) |
| 4 Duel | koliko duel-pitanja ima jezik igre i iz kojeg izvora | `admin_bestand` (dio) | izbor izvora duela po jeziku u adminu (danas funkcija `duell_quelle_jezik`) |
| 5 Pravila igre | kopiraj od postojeće igre ili zadano; poveznica na Pravila | `admin_regeln*` | „kopiraj od igre“ |
| 6 Rute | broj ruta karte; „Složi N ruta“ ako ih je manje od dana rasporeda | Edge `rute` | – |
| 7 Paketi | broj paketa po izvoru; „Složi pakete“ | `admin_pakete_igra` | – |
| 8 Raspored | od datuma + broj dana (pregled prvih 7) | `admin_raspored_anwenden` | – |
| 9 Postavke | naziv, kratko ime, broj prvog dana (1000–9999), ulaz, redoslijed u Fahrgastu | `admin_igra_speichern` | – |
| 10 Pregled i aktiviranje | cijeli popis ✅/⚠️; **veliki prekidač „Igra aktivna“**; po želji „napravi testne podatke“ (Č8); podsjetnik build + deploy | `admin_igra_speichern {aktiv}` | – |

### Č2 – Nova karta · P1
| Korak | Što | Postojeće | Nedostaje |
|---|---|---|---|
| 1 Osnovno | šifra (VELIKA slova), naziv, zona, izvorni jezik | `admin_karta_speichern` | – |
| 2 Kolodvori i veze | broj kolodvora i veza; **provjera mreže**: nepovezani kolodvori, izolirani dijelovi, kolodvori bez Q-broja; „Uredi u Mreži“ | `admin_netz*` | `admin_karta_spremnost` (provjera povezanosti) |
| 3 Nazivi po jeziku | za svaki jezik sučelja u izborniku: koliko naziva postoji; prijedlog iz Wikidate za cijelu kartu | `NetzNamen` | – |
| 4 Tekstovi kolodvora | pozdrav + rečenica: izvorni jezik (wiki zemlje) pa prijevodi; stanje po jeziku; izvoz za prijevod | `netz_texte`, Prijevod › Batch (kolodvori) | – |
| 5 Slike i činjenice | koliko kolodvora ima odobrenu sliku | `netz_orte` | brojač u spremnosti |
| 6 Pravila rute i probne rute | min/max km, zračna linija; „Prijedlog rute“ na karti (bez spremanja), pa „Složi N ruta“ | Edge `ruta_neu`, `rute` | – |
| 7 Obris karte | postoji li `karte_<karta>.json` u objavljenoj igri | – | build piše popis obrisa (npr. `daten/karten-index.json`) koji admin čita |
| 8 Pregled i aktiviranje | ✅/⚠️ + „Karta aktivna“; **⏳ čeka build igre i deploy Workera** dok build ne objavi promjene | `karte.aktiv` | oznaka zadnje objave (build upisuje vrijeme u bazu) |

Prvo punjenje (kolodvori iz Wikidate, obris) i dalje radi Claude u chatu (dogovor 9. 12.) – čarobnjak pokazuje što je stiglo i što nedostaje.

### Č3 – Novi izvor pitanja (jezik ili varijanta) · P3
Prijevod sadržaja ostaje u chatu po *metodi prijevoda* (Haiku batch + Claude pregled). Čarobnjak preuzima **sve što nije model**: osnovu, kopiju,
odobrenje, uključivanje – i pokazuje gdje je izvor stao.

| Korak | Što | Postojeće | Nedostaje |
|---|---|---|---|
| 1 Izvor | novi izvor (npr. `en-US`): jezik pitanja, područje, naziv; ili postojeći | – | `admin_izvor_neu` (danas se `zielgruppen` ne može uređivati u adminu) |
| 2 Polazni izvor i vrsta | iz kojeg izvora (en-GB, hr-HR …), koje izdanje, Vožnja / Duel | – | – |
| 3 Kopija (skriptni korak metode) | kopija u novi izvor (`qa='00'`, `freigabe=false`), izostavljanje geografije zemlje izvora (pravilo 11: popis s brojem odgovora) | `admin_ed_kopieren` (po jednom pitanju) | `admin_izvor_kopieren` (skupno) |
| 4 Prilagodba / prijevod | stanje: „čeka chat (Claude po metodi)“ ili „stiglo N pitanja“; opcionalno izvoz za vanjski model | Prijevod › Batch | – |
| 5 Nazivi grupa | 24 + 144 naziva na jeziku izvora (crveno = nedostaje) | `admin_gruppen_namen` | – |
| 6 Odobrenje | broj neodobrenih po grupi; **„Odobri sve u grupi / izdanju“**; poveznica u Editor za pojedinačno | `admin_ed_freigabe` | `admin_ed_freigabe_skupno` |
| 7 Izdanje gotovo | status izdanja Vožnje i Duela | `admin_izdanje_status_setzen`, `admin_duell_izdanje_status_setzen` | – |
| 8 U igru | koje igre mogu uzeti izvor (isti jezik); „Dodaj izvor igri“ ili „Otvori Pokretanje igre“ (Č1) | `admin_igra_speichern {quellen}` | – |

### Č4 – Novi jezik sučelja · P4
| Korak | Što | Postojeće | Nedostaje |
|---|---|---|---|
| 1 Jezik | izbor iz 49 ili novi kod (npr. `uk-UA`), naziv, pismo, grupa u izborniku | `ui_sprachen` | `admin_ui_sprache_neu` |
| 2 Stanje | postotak: sučelje igre, Erfolgi, Lernen, nazivi kolodvora **po svakoj karti**, tekstovi kolodvora | `admin_sprachen_stand` | stupci po karti |
| 3 Prijevod | izvoz paketa → povrat (sučelje, kolodvori, Lernen) | Prijevod › Batch | – |
| 4 Provjera | nedostajući ključevi, krive zamjene `{…}`, zastarjelo | `admin_ui_stand`, Sučelje | – |
| 5 Nazivi kolodvora | Wikidata prijedlog za sve aktivne karte odjednom | `NetzNamen` | skupni prijedlog za više karata |
| 6 U izbornik | kvačica „u izborniku“; ⏳ čeka build + deploy | `admin_sprache_menue_setzen` | oznaka objave |

### Č5 – Novo izdanje pitanja · P5
1 Izvor i novo izdanje (Vožnja ili Duel) → 2 izbor pitanja (premjesti / kopiraj iz drugog izdanja; „5 od 7“ po grupi) → 3 odgovori i KI-pomoć (Editor)
→ 4 nazivi grupa → 5 izvori koji su varijante ovog izvora: „prenesi u …“ (vodi u Č3, korak 3) → 6 odobrenje (skupno) → 7 izdanje gotovo
→ 8 igre koje koriste izvor: zamijeni izdanje u `quellen` → 9 paketi (novi krug) → 10 raspored „zamijeni od datuma“.
Postojeće: `admin_ed_umziehen`, `admin_ed_kopieren`, Editor, Izdanja, Paketi, Raspored. Nedostaje: `admin_izdanje_neu` (danas izdanja nastaju SQL-om), skupno odobrenje.

### Č6 – Raspored (postoji, proširiti) · P6
Dodati: **više igara odjednom** (sve aktivne do istog datuma), korak „nedostaju rute / paketi → složi ovdje“ umjesto poveznice,
**brisanje budućih dana bez vožnji** (`admin_raspored_loeschen(igra, od)`; stari `admin_tage_erzeugen` / `admin_tage_loeschen` provjeriti i arhivirati).

### Č7 – Dnevna smjena (nije čarobnjak, nego redoslijed na Danas) · P7
Danas pokazuje redom: 1 odgovori na čekanju (KI paket → ručno), 2 odgovori dana (jučer), 3 nova imena i lige, 4 semafor sustava, 5 raspored < 14 dana
(po svakoj aktivnoj igri, poveznica u Č6), 6 partneri koji ističu. Zaliha (Bestand) se ukida – brojke idu na Danas i u karticu igre.

### Č8 – Testni podaci (postoji) · P8
Dodati samo: poziv iz Č1 (korak 10) i „sve aktivne igre“ u jednom prolazu.

### Č9 – Novi zakup partnera · P9
1 igra → 2 vozilo → 3 tjedni (slobodni označeni) → 4 partner (ime, link, logo) → 5 cijena / TKP / garancija → 6 pregled → spremi.
Postojeće: `admin_partner_speichern` (pravila u bazi). Nedostaje: ukloniti izbor skupine, zadana igra iz zaglavlja (umjesto `"de"`).

### Ostaje pojedinačno uređivanje (bez čarobnjaka)
Odgovori (moderacija), Editor (pitanje po pitanje), Mreža (kolodvor po kolodvor), Rute, Paketi, Tekstovi sučelja, Igrači, Statistika, Pravila, Erfolgi, Sustav.

### Prijedlog novog izbornika
| Grupa | Sadržaj |
|---|---|
| **Danas** | dnevna smjena (Č7), semafor, zadaci |
| **Čarobnjaci** | Pokretanje igre · Nova karta · Novi izvor pitanja · Novi jezik sučelja · Novo izdanje · Raspored · Testni podaci · Novi zakup – svaki s popisom „u tijeku“ (npr. „IG004 – 7/10“) |
| **Igre** | popis igara → **kartica igre** s podkarticama: Postavke · Izvori · Raspored · Pravila · Partneri · Statistika (sve što pripada igri na jednom mjestu) |
| **Sadržaj** | Vožnja (Editor) · Duel · Lernen (pregled) · Izvori i izdanja · Nazivi grupa · Paketi · Šifra |
| **Karte** | Karte · Mreža · Kolodvori (nazivi, tekstovi, slike) · Rute |
| **Jezici** | Jezici pitanja · Jezici sučelja (stanje + izbornik) · Tekstovi sučelja · Prijevod (izvoz / povrat) |
| **Moderacija** | Odgovori · Odgovori dana · Imena i lige |
| **Igrači** | Traži |
| **Rad** | Statistika · Pravila i Erfolgi · Sustav |

Zaglavlje: izbor **igre** ostaje (Raspored, Statistika, Moderacija); kartice Karte i Jezici imaju vlastiti izbor karte / jezika umjesto da ga izvode iz igre.

### Što nedostaje u bazi i kodu (zbirno)
| # | Što | Za |
|---|---|---|
| B1 | `admin_igra_spremnost(igra)` – jedan poziv vraća popis provjera ✅/⚠️ s brojkama | Č1, kartica igre, Danas |
| B2 | `admin_karta_spremnost(karta)` – povezanost mreže, nazivi/tekstovi po jeziku, slike, rute | Č2, Č4 |
| B3 | `admin_izvor_neu`, `admin_izvor_kopieren` (skupna kopija, `qa='00'`, bez odobrenja, popis izostavljene geografije) | Č3, Č5 |
| B4 | `admin_ed_freigabe_skupno(izvor, izdanje, grupa?)` | Č3, Č5 |
| B5 | `admin_izdanje_neu(izvor, vrsta)` | Č5 |
| B6 | `admin_raspored_loeschen(igra, od)`; arhivirati `admin_tage_erzeugen/loeschen` ako ih ništa ne koristi | Č6 |
| B7 | `admin_ui_sprache_neu(kod, naziv, …)` | Č4 |
| B8 | Izvor duela po jeziku u tablici (umjesto funkcije) + uređivanje | Č1 |
| B9 | Oznaka objave: build upisuje vrijeme zadnje objave + popis obrisa karata → admin pokazuje „⏳ čeka build“ | Č2, Č4 |
| B10 | `zielgruppen` → pojam **izvor**: ukloniti `aktiv`, `izdanja`; nazivi u adminu „izvor pitanja“ | sve |
| K1 | Komponenta `Carobnjak` (koraci, stanje iz baze, pregled, napredak, rezultat) | sve |

---

## 4. Podsprintovi (redoslijed po koristi)

| # | Što | Baza | Kod |
|---|---|---|---|
| 78-01 | **Pospremanje nakon 77**: Partneri igra umjesto skupine (i zadano `"de"`), Odgovori dana bez skupine, Pitanja bez „master“, „ciljna skupina“ → „izvor pitanja“ u Editoru, Izdanjima, Grupama, Igre i karte; Zaliha ukinuta (brojke u Danas); Danas: plan za sve aktivne igre | – | admin, tekstovi |
| 78-02 | **Okvir čarobnjaka** (`Carobnjak`) + Raspored i Testni podaci prebačeni na njega | – | admin |
| 78-03 | **Spremnost** igre i karte (B1, B2) | SQL | – |
| 78-04 | **Č1 Pokretanje igre** na okviru i spremnosti (koraci 1–10), kopija pravila od igre, izvor duela (B8) | SQL (B8, kopija pravila) | admin |
| 78-05 | **Novi izbornik** (Danas · Čarobnjaci · Igre · Sadržaj · Karte · Jezici · Moderacija · Igrači · Rad) + **kartica igre** | – | admin, tekstovi, Pomoć |
| 78-06 | **Č6 Raspored+**: više igara, složi što nedostaje, brisanje budućih dana (B6) | SQL | admin |
| 78-07 | **Č3 Novi izvor pitanja** (B3, B4, B10) – prvi stvarni prolaz: en-US/CA/AU s diska (`_tmp/en_varijante/final`) | SQL | admin |
| 78-08 | **Č5 Novo izdanje** (B5) | SQL | admin |
| 78-09 | **Č4 Novi jezik sučelja** (B7, stanje po karti, skupni Wikidata nazivi) | SQL | admin |
| 78-10 | **Č2 Nova karta** + oznaka objave (B9) – prvi stvarni prolaz: AT ili CH | SQL, build | admin, web build |
| 78-11 | **Č9 Novi zakup partnera** | – | admin |
| 78-12 | Pomoć i `ANLEITUNG.md` po novom izborniku; izvor istine ažuriran | – | dokumenti |

Svaki podsprint: SQL izvodi Claude (`migrations/` → `Done/`), build + `npx wrangler@4 deploy` admina Kresimir.

## Pitanja za Kresimira
1. **Nazivi grupa** (Editor › Grupe): po izvoru (`de-AT` vlastiti nazivi) ili po jeziku pitanja (`de` zajednički za DE/AT/CH)?
2. **Izvor duela:** jedan izvor po jeziku (danas) ili po igri (npr. `IG004-K-DE-L-hr` igra duel iz `hr-HR`)?
3. **Zaglavlje:** ostaje izbor igre za cijeli admin ili samo u Moderaciji / Igrama?
4. Treba li čarobnjak Č3 nuditi i vanjski model (izvoz za ChatGPT/Gemini) ili samo „čeka chat“?

### 78-01 – pospremanje nakon 77 (10. 12. 2026) ✅ (čeka build admina)
- Partneri: bez izbora skupine; novi zakup – zadana igra iz zaglavlja (umjesto `"de"`); baza je već po igri (77-06c).
- Odgovori dana: bez izbora skupine; dan = igra iz zaglavlja (`p_spiel`) + datum.
- Pitanja: bez „mastera“ – svaki jezik sa svojim brojkama.
- Tekstovi admina (de/en/hr, baza + `de-DE.json`): „ciljna skupina“ → **„izvor pitanja“** u Editoru, Grupama, Izdanjima (17 ključeva,
  `Done/20261210390000_sprint78_01_texte_izvor.sql`); KI-promptovi Editora zadržavaju „Zielgruppe“ (publika za model).
- Zaliha ukinuta (`Bestand.tsx` i stranica → `_arhiva/kod_2026-12-10/admin-app/`); Danas: zadatak „raspored“ i pločice plan / paketi / duel
  za **sve aktivne igre** (poveznice na Raspored i Pakete).

### 78-02 – okvir čarobnjaka (10. 12. 2026) ✅ (čeka build admina)
- `components/Carobnjak.tsx`: koraci sa stanjem (✅ gotovo · ⚠️ nedostaje · ⏳ čeka objavu), prijeđeni korak (ili svaki, „slobodno“ = popis za
  provjeru) se može otvoriti, korak u adresi (`useKorak`, `?korak=N`; Raspored po igri `?korak-<igra>=N`), Natrag · Dalje, traka napretka sa
  „Zaustavi“ (`NapredakTraka`), sažetak izbora. Tekstovi `admin.cb_stanje_*`.
- Testni podaci i Raspored („Složi raspored“: 1 razdoblje · 2 pregled novih / postojećih / dana s vožnjama · 3 rezultat) prebačeni na okvir.

### 78-03 – spremnost igre i karte (10. 12. 2026) ✅
- `Done/20261210400000_sprint78_03_spremnost.sql` + `…400100_…03b…`: `admin_karta_spremnost(karta)` (osnovno, mreža s povezanošću, objava
  geometrije, obris, nazivi i tekstovi po jeziku, slike, pravila rute, rute) i `admin_igra_spremnost(igra)` (karta, izvori + mogući izvori na
  jeziku igre, duel, pravila, rute, paketi, raspored, postavke, jezik sučelja u izborniku, aktivna) – svaki dio sa `stanje`.
- Nazivi kolodvora su samo informacija (prazan naziv = izvorni); stanje karte po **tekstovima** na jezicima igara karte.
- Provjereno (kao admin, u transakciji): IG004 (hr na DE karti) – karta ✅ (81/81 tekstova), izvori ✅, duel ✅ 11.841, rute/paketi/raspored ⚠️.

### 78-04 – Č1 Pokretanje igre (10. 12. 2026) ✅ (čeka build admina)
- 10 koraka na okviru, stanje iz `admin_igra_spremnost`, svaki korak se može otvoriti: 1 igra (postojeća ili **nova**: karta + jezik + naziv →
  `admin_igra_neu`, upozorenje ako kombinacija postoji) · 2 karta · 3 izvori pitanja (gotova izdanja na jeziku igre, spremanje `quellen`) i duel ·
  4 pravila (**kopija od druge igre** → `admin_regeln_speichern`) · 5 raspon · 6 rute · 7 paketi · 8 postavke (naziv, kratko ime, broj dana 1,
  ulaz) + jezik sučelja u izborniku + aktiviranje · 9 pregled (s popisom što je još otvoreno) → pokretanje · 10 napredak i rezultat.
- Tekstovi `admin.start_*` (37 novih, de/en/hr u bazi).

### 78-05 – novi izbornik i kartica igre (10. 12. 2026) ✅ (čeka build admina)
- 9 grupa po poslovima: **Danas · Čarobnjaci** (Pokretanje igre, Raspored, Testni podaci) **· Igre** (Pregled, Igre i karte, Partneri)
  **· Sadržaj** (Editor, Pitanja, Izdanja, Nazivi grupa, Paketi) **· Karte** (Mreža, Rute) **· Jezici** (Jezici u igri, Tekstovi sučelja, Prijevod
  skupno / pojedinačno) **· Moderacija** (Odgovori s brojem otvorenih, Odgovori dana, Imena i lige) **· Igrači · Rad** (Statistika, Pravila, Sustav).
- Adrese stranica ostale iste; grupu i kartice određuje adresa (`GRUPPEN` + `gruppeVon` u `Shell.tsx`; `Gruppe` bez popisa po grupi).
  Na mobitelu se donja traka pomiče vodoravno. Pomoć prikazuje opis svake grupe (tekstovi `admin.nv_*`).
- **Kartica igre** (`/igre/`, `IgrePregled.tsx`): svaka igra s pločicama stanja (karta, pitanja i duel, pravila, rute, paketi, raspored, postavke,
  aktivna) iz `admin_igra_spremnost`; klik otvara korak u Pokretanju (`/inhalte/start/?igra=…&korak=N`).

### 78-06 – Č6 Raspored+ (10. 12. 2026) ✅ (čeka build admina)
- `Done/20261210400400_sprint78_06_raspored_loeschen.sql`: `admin_raspored_loeschen(igra, od)` – briše samo **buduće** dane (najranije sutra
  u zoni karte) **bez vožnji**, upis u dnevnik; stare `admin_tage_erzeugen` / `admin_tage_loeschen` (nekorištene; brisanje je brisalo i vožnje)
  uklonjene, definicije u `_arhiva/kod_2026-12-10/sql/`.
- Raspored po igri: kad nema ruta / paketa – gumbi „Složi 30 ruta“ / „Složi jedan krug paketa“ u koraku 1; „Obriši buduće dane“ (dijalog).
- **Sve aktivne igre do istog datuma** (`RasporedSve.tsx`, iznad rasporeda kad u zaglavlju nije izabrana jedna igra): 1 do datuma (+14 / +28 / +56)
  · 2 pregled po igri (od kada, koliko dana, slobodni paketi) · 3 napredak (zaustavi) i rezultat po igri.

### 78-07 – Č3 Novi izvor pitanja (10. 12. 2026) ✅ (čeka build admina)
- `Done/20261210410000_sprint78_07_izvor.sql` + `…410100_…07b…`: **B10** – `zielgruppen` bez `aktiv` i `izdanja` (zamijenio ih je `igre.quellen`;
  `admin_izdanja_pregled` računa „u igri“ iz igara); **B3** – `admin_izvor_neu`, `admin_izvor_geografija` (pravilo 11: grupe 01/02/05 i `geltung`
  izvan područja, `izvor_geltung_passt`), `admin_izvor_kopieren` (skupno, qa '00', bez odobrenja, bez izostavljenih); **B4** –
  `admin_ed_freigabe_skupno` (po grupi ili sve; samo pitanja s tekstom na jeziku izvora); `admin_izvor_stand` (po izdanju: pitanja, tekst,
  pregledano, odobreno, neodobreno po grupi, status Vožnje i Duela – Duel `ed_02` ↔ Vožnja `02`, nazivi grupa, igre istog jezika).
- Provjereno (admin, transakcija): en-GB ed_02 → en-US: 26 kandidata, 20 predloženo za izostavljanje; en-US stanje 164 pitanja, Duel 13.160 (neaktivno).
- Čarobnjak `/carobnjaci/izvor/` (`Izvor.tsx`, 9 koraka): izvor (postojeći / novi) · polazni izvor i izdanje · geografija (tablica, označeno =
  izostavlja se) · kopija · prijevod / prilagodba (stanje + uputa za chat) · nazivi grupa · odobrenje (po grupi / sve) · izdanje gotovo (Vožnja, Duel) ·
  u igru (izvor igri istog jezika, tek kad je izdanje gotovo). Tekstovi `admin.iz_*` (60).

### 78-08 – Č5 Novo izdanje (10. 12. 2026) ✅ (čeka build admina)
- `Done/20261210410300_sprint78_08_izdanje_neu.sql`: **B5** `admin_izdanje_neu` (globalno, sljedeći broj u `katalog_editionen`); stanje izvora +
  pitanja bez aktivnog odgovora i sva globalna izdanja.
- Čarobnjak `/carobnjaci/izdanje/` (`Izdanje.tsx`, 10 koraka): izvor i izdanje (ili novo) · pitanja (x / 168; Editor ili uvoz u chatu) · odgovori ·
  nazivi grupa · varijante (poveznica u Č3 s polaznim izvorom) · odobrenje · gotovo · igre prebaciti na novo izdanje · novi krug paketa · raspored
  „zamijeni od datuma“. Tekstovi `admin.izn_*` (26).

### 78-09 – Č4 Novi jezik sučelja (10. 12. 2026) ✅ (čeka build admina)
- `Done/20261210410500_sprint78_09_ui_sprache.sql`: **B7** `admin_ui_sprache_neu(kod, osnova)`; `admin_ui_sprache_stand(kod)` – sučelje igre
  (x / 1.541), zamjene `{…}` drukčije od njemačkog (popis ključeva), Erfolgi, nazivi i tekstovi kolodvora **po karti**.
- Čarobnjak `/carobnjaci/jezik/` (`JezikSucelja.tsx`, 6 koraka): jezik (postojeći / novi s osnovom) · stanje · prijevod (Prijevod skupno ili chat) ·
  provjera · nazivi kolodvora – **prijedlog iz Wikidate za sve aktivne karte odjednom** (samo egzonimi, prazno = izvorni) i spremanje ·
  izbornik jezika (vrijedi odmah, bez builda). Tekstovi `admin.js_*` (39).

### 78-10 – Č2 Nova karta + obrisi ciljanog tržišta (10. 12. 2026) ✅ (čeka build admina)
- `tools/obrisi_ne.py` (Natural Earth 10m, javna domena; regije = admin_1; udaljena područja izostavljena po šifri – Aljaska, Havaji, Kanari, Azori,
  Madeira, prekomorska Francuska, Svalbard, karipska Nizozemska, Galápagos, Ceuta/Melilla – i po udaljenosti od glavnine; Rusija preko 180°;
  najviše 960 px). **89 država** (Europa, TR, AZ, GE, AM, KZ, RU, Sjeverna/Srednja/Južna Amerika s Karibima, AU, NZ) u
  `public.obrisi_zemalja` (`Done/20261210410700_sprint78_10_obrisi_zemalja.sql`; SQL po državi u korijenskom `_arhiva/obrisi_ne/`, 8 MB, nije u gitu).
- `admin_obrisi_zemalja()`, `admin_karta_obris_iz_zemlje(karta, zemlja)`; Mreža prima `?karta=` (karta još bez igre).
- Čarobnjak `/carobnjaci/karta/` (`Karta.tsx`, 9 koraka): osnovno (nova karta: šifra, naziv, zona, jezik, adresa kolodvora) · obris (Natural Earth
  jednim klikom) · kolodvori i veze (povezanost, bez veze, izvan mreže, bez Q-broja) · nazivi po jeziku · tekstovi kolodvora · slike · pravila rute
  i rute · **Objavi mrežu** (polja, bez builda) · pregled i aktiviranje. Tekstovi `admin.ka_*` (53). B9 (oznaka builda) više ne treba – objava je u bazi.
- Za provjeru u radu: „Objavi mrežu“ za karte s mnogo regija (npr. GB 232, SI 183) – vrijeme Edgea.

### 78-11 – Č9 Novi zakup partnera (10. 12. 2026) ✅ (čeka build admina)
- Čarobnjak `/carobnjaci/zakup/` (`Zakup.tsx`, 6 koraka): igra (zadano iz zaglavlja) · vozilo · tjedni (26 tjedana, zauzeti ✕ po igri + vozilu, provjera
  slobodnih) · partner (ime, link, logo u Storage „partner“) · cijena / TKP (zadano standard) / garancija / bilješka · pregled → spremi
  (`admin_partner_speichern`; pravila u bazi). Tekstovi `admin.zk_*` + postojeći `admin.pa_*`.

### 78-12 – Pomoć i uputa (10. 12. 2026) ✅
- `admin-app/ANLEITUNG.md`: devet područja, tablica svih 8 čarobnjaka, Spiele › Übersicht, Moderation, slike Erfolga/vozila, e-pošta s pragom,
  nadimci, tagesabschluss po zoni; Zaliha uklonjena. Pomoć u adminu: opis grupe Čarobnjaci za svih 8.
- `wie-weit-izvor-istine.md`: obrisi država (`obrisi_zemalja`), izvori pitanja (`zielgruppen` bez aktiv/izdanja, `katalog_editionen`).

### Sprint 78 – zaključak (10. 12. 2026)
- Izvedeno: 78-00a … l (sadržaj bez builda), 78-01a (noćni poslovi u satni posao, e-pošta s pragom), 78-01 … 78-12 (pospremanje, okvir,
  spremnost, Č1–Č9, izbornik 9 grupa, kartica igre, 89 obrisa). `tsc` igra / admin / Worker i `deno check` Edge prolaze.
- **Čeka Kresimira:** jedan build i deploy – igra (`web`: `npm run build`), Worker (`npm run deploy`), Edge (`fahrt`), admin (build + `npx wrangler@4 deploy`).
- **Nakon deploya Edgea:** 78-01b – uključiti `wieweit-stuendlich`, `wieweit-duell-ablauf`, `wieweit-details-loeschen`, `wieweit-tag-abschluss` (Claude).
- Nakon builda provjeriti u pregledniku: igra iz `/daten/*` (prvo otvaranje, kopija na uređaju), stranice kolodvora i Reisen iz `worker_daten`,
  slike `/erfolge/*`, `/fahrzeuge/*`, čarobnjaci (posebno Pokretanje i „Objavi mrežu“ za kartu s mnogo regija).

### Deploy 10. 12. 2026
- Igra, Worker i Edge objavljeni (Kresimir). Na workers.dev odgovaraju /daten/verzija.json, /daten/igre.json, /daten/heimat/index.json, /fahrzeuge/zug.webp, /erfolge/fahrten.webp, /de/bahnhof/, /hr/.
- Admin: build je pao na starim tipovima u .next (stranica Zaliha) – .next obrisan, build prolazi; deploy (wrangler) treba ponoviti.
- 78-01b: Done/20261210411100_sprint78_01b_poslovi_an.sql – wieweit-stuendlich, -duell-ablauf, -details-loeschen, -tag-abschluss aktivni.
- Ispravak nakon deploya: admin_bestand traje ~9,4 s (admin poziv 8 s) → Danas i „Raspored za sve aktivne igre“ padali su bez poruke. Novo admin_vorrat (0,04 s; Done/20261210411200_sprint78_vorrat.sql), Heute.tsx i RasporedSve.tsx ga koriste; ostale nove funkcije ≤ 0,5 s. Admin ponovno buildan – čeka deploy.
- Prvi prolaz nakon uključivanja: wieweit-duell-ablauf 13:40 UTC uspješno.
- Admin ponovno objavljen (Kresimir) – Danas pokazuje zadatak „Raspored“ i zalihu za sve 3 aktivne igre.
- IG001 preimenovana kao ostale igre: naziv „WieWeit? · Deutschland“, kratko „Deutschland“ (`Done/20261210411300_igra_ig001_naziv.sql`).
- Pokretanje igre stajalo na 5. koraku (prazna crvena traka): nakon Sprinta 77 `authenticated` nije imao SELECT na `netz_orte`/`netz_kanten` (count/head upit pada bez poruke); isto `netz_texte`, `ui_sprachen` (Novi jezik sučelja) bez ovlasti i policyja. Vraćeno samo za admina (`Done/20261210411400_sprint78_netz_select.sql`, `…411500_sprint78_admin_select.sql`), bez deploya. Zatim korak „Strecken“: Edge (service_role) bez EXECUTE na `rute_einfuegen` i `karta_netz_hash` → `…411600_sprint78_edge_grants.sql`; provjereno da sad sve RPC-e koje zovu Edge, admin i igra smiju pozvati.
- **Sljedeće (Kresimir):** Čarobnjaci › Pokretanje igre za DE, HR, GB (rute → paketi → raspored); zatim satni posao produžuje raspored 15 dana.

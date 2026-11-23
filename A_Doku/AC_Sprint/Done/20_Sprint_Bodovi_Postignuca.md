# 20 — Sprint Bodovi i postignuća

> **Tko izvodi:** Claude (Opus) u sesiji s PC-om. Prebaciti u `A_Doku/AC_Sprint/20_Sprint_Bodovi_Postignuca.md`.
> **Izvor:** Kresimir 22. 11. 2026 (s mobitela): „treba nam sprint za bodove i trebam definirati postignuća u podacima o
> računu i inače u igri“.
> **Stanje:** ✅ izveden 23. 11. 2026 (odluke u 5a, izvedba u 7, testna lista u 8). Odjeljci 2–4 su polazni prijedlog.
> **Redoslijed (prijedlog Claude):** 16 Bahnhöfe → 17 Reisen → 18 Freundesligen → 19 Duell → **20 Bodovi i postignuća** →
> pretplata. (Bodovi i postignuća koriste vožnje, lige i duele, zato poslije njih.)

## 0. Prije početka
`B_App/CLAUDE.md`, `content/regeln.yaml` (km, radar, Rakete), `15_…` (Fahrgast, skokovi), `18_…`, `19_…`; kod: Fahrgast
(`BilanzTeil`), Tagesbilanz, `supabase/functions/fahrt` (službena vožnja, preračun). Pravila rada kao Sprint 15.

## 1. Načela (prijedlog Claude)
- **Samo službeno:** bodovi i postignuća samo iz službenih vožnji (prva vožnja dana), završenih duela i stvarnih radnji;
  „Nur zum Spaß“, testni dani i geblitzt (📸) ne donose ništa.
- **Računa server** (baza / Edge funkcija), nikad preglednik; svaka dodjela jednom (idempotentno), preračun vožnje
  (naknadno priznat odgovor) ispravlja bodove.
- **Bez pritiska i bez kupnje:** nema bodova koji se kupuju; prosječni igrač bez pretplate može postići sve osnovno
  (načelo Kresimira 22. 11. 2026 za lige, ovdje isto kao prijedlog); bez lažne hitnosti („samo još danas!“).
- **Račun:** bodovi i postignuća vezani su uz Fahrgast-profil (i anonimni ih skuplja; s prijavom se prenose kao vožnje).

## 2. Bodovi (prijedlog Claude)
- **Naziv:** npr. „Bahnpunkte“ ili „Fahrgastpunkte“ (odlučiti; bez tuđih marki – ne „Meilen“ à la avioprijevoznik).
- **Izvori:**
  | Radnja | Bodovi (prijedlog) |
  |---|---|
  | službena vožnja dana | km vožnje ÷ 10 (Bundesliga i Regio isto) |
  | cilj dosegnut | +20 |
  | Serie: svaki 7. dan zaredom | +50 |
  | Rakete 🚀 | +10 po Raketi |
  | predani neprepoznat odgovor priznat (moderacija) | +15 |
  | duel: pobjeda / neriješeno / poraz (završen) | +30 / +15 / +5 |
  | Freundesliga: najdalje od svih danas (≥ 3 vozača) | +10 |
- **Razine** (iz ukupnih bodova), nazivi iz vozila igre: zu Fuß → Fahrrad → Bus → Auto → Zug → Schnellzug → Flugzeug →
  Rakete (pragovi rastu, npr. 0 / 100 / 300 / 700 / 1500 / 3000 / 6000 / 12 000).
- **Gdje se vidi:** Fahrgast (ukupno, razina, traka do sljedeće razine, popis zadnjih bodova), Tagesbilanz („+57 Punkte“),
  Freundesliga (razina uz ime – odlučiti), kartica igrača u „Deine Mitspieler“ (Sprint 18).
- **Čemu služe:** zasad samo prikaz i napredak (razina, postignuća). Ništa se ne otključava bodovima (odlučiti).

## 3. Postignuća – „Erfolge“ (prijedlog Claude)
- **Definicije u gitu:** `content/erfolge.yaml` – `id`, `name`, `text`, `emoji`, `gruppe`, `stufe` (bronze/silber/gold),
  `bedingung` (vrsta + brojevi), `geheim` (vidi se tek kad je postignuto), `punkte` (bonus bodova). Promjena popisa =
  promjena datoteke, kao `regeln.yaml`.
- **Prijedlog popisa (~30):**
  - *Fahrten:* Erste Fahrt · 7 / 30 / 100 / 365 offizielle Fahrten · Serie 7 / 30 / 100 Tage.
  - *Strecke:* Ziel erreicht · 10× Ziel erreicht · 1000 / 10 000 / 100 000 km gesamt · Deutschland 25 / 50 / 75 / 100 %
    erobert · jedes Bundesland mindestens ein Feld · ein ganzes Bundesland erobert.
  - *Antworten:* Erste Rakete 🚀 · 10 / 50 Raketen · Perfekte Fahrt (alle Fragen mit Treffer) · Seltenste Antwort des Tages ·
    Antwort eingereicht und anerkannt.
  - *Bahnhöfe:* 10 / 40 / alle 81 Bahnhöfe befahren · Heimatbahnhof im Tagesdreieck gespielt.
  - *Duell:* Erster Sieg · 10 / 50 Siege · 5 Siege in Folge · Perfektes Duell (15/15).
  - *Freundesliga:* Erste Freundesliga (beigetreten) · Freundesliga gegründet · Tagessieger in der Freundesliga ·
    in 3 Freundesligen · 10 Mitspieler.
  - *Geheim (primjer):* Geblitzt 📸 (šaljivo, bez bodova) · Fahrt um Mitternacht (vožnja između 23:55 i 00:05).
- **U podacima o računu (Fahrgast):** novi odjeljak **„Erfolge“** (i pilula u skokovima): mreža značaka – postignute u boji s
  datumom, nepostignute sive s napretkom („23 / 30 Fahrten“), geheim kao „?“. Izvoz podataka (DSGVO) ih sadrži.
- **U igri:** nakon vožnje / duela kratka obavijest „Neuer Erfolg: …“ (u Tagesbilanzu, ne usred pitanja); uz ime u
  Freundesligi i na kartici igrača do 3 odabrane značke (odlučiti); dijeljenje teksta („Ich habe … erreicht“).
- **Unazad:** pri uvođenju jednokratni izračun iz postojećih službenih vožnji (testni podaci se brišu prije objave).

## 4. Model podataka (prijedlog Claude)
| Tablica | Polja |
|---|---|
| `punkte_buchungen` | `id`, `user`, `quelle` (`fahrt` / `ziel` / `serie` / `rakete` / `antwort` / `duell` / `liga` / `erfolg`), `ref` (npr. journey id, duel id), `punkte`, `am`; **jedinstveno (`user`, `quelle`, `ref`)** → bez dvostrukog upisa; preračun = ispravak iste stavke |
| `punkte_stand` | `user`, `summe`, `stufe`, `aktualisiert` (zbroj, osvježava se uz svaku dodjelu) |
| `erfolge_erreicht` | `user`, `erfolg_id`, `am`, `kontext` (npr. dan, duel) |
| `erfolge` | kopija `content/erfolge.yaml` u bazi (puni `npm run supabase:erfolge`) |

Dodjela: funkcija `bewerten(user, anlass)` poziva se nakon službene vožnje, preračuna, završenog duela, priznatog odgovora,
ulaska u ligu; noćni cron za Serie i provjeru. Igra čita `mein_fortschritt()` (bodovi, razina, postignuća s napretkom).

## 5. Pitanja za Kresimira
- **B1** Naziv bodova („Bahnpunkte“, „Fahrgastpunkte“, nešto drugo)?
- **B2** Izvori i iznosi bodova (tablica u 2) – što izbaciti / dodati?
- **B3** Razine s nazivima vozila – da? Vide li se u Freundesligi i kod drugih igrača?
- **B4** Služe li bodovi ičemu osim prikaza (npr. tablica bodova u Freundesligi, sezona po mjesecu)?
- **E1** Popis postignuća – što ostaje, što dodati (vlastite ideje)? Koliko ih za početak?
- **E2** Tajna postignuća – da / ne?
- **E3** Značke uz ime u Freundesligi – da (do 3 odabrane) / ne?
- **E4** Računaju li se Regio vožnje za postignuća (Regio je zasad s Aboom – vidi faza pretplate)?
- **E5** Unazad iz postojećih vožnji – da?

## 5a. Odluke Kresimira 23. 11. 2026
- **B4 Svrha:** bodovi motiviraju igrače i objektivno pokazuju znanje, upornost i sve ostalo – „ljudi vole biti extra u nečemu“.
  Ništa se ne kupuje i ništa se ne otključava bodovima.
- **B1 Naziv:** **Bahnpunkte**.
- **B2 Izvori i iznosi:** prihvaćeno kako je u tablici (odjeljak 2).
- **B3 Razine** s nazivima vozila (zu Fuß … Rakete): da, i **vide ih drugi igrači** (uz ime).
- **E1 Postignuća:** **svih ~30** iz odjeljka 3; poslije se vidi kako se ispunjavaju i koliko je za koje potrebno (pragove
  podesiti po stvarnim podacima).
- **E2 Tajna postignuća:** da – Claude pravi popis prijedloga (odjeljak 5b).
- **E3 Značke uz ime:** da (do 3 odabrane).
- **E4 Regio:** svaka Regio liga ima **svoje liste i svoja postignuća**; **ukupan zbroj** Bahnpunkte pokazuje se za sve lige
  zajedno. **Sva postignuća moraju biti dostižna i bez pretplate** (vidi otvoreno pitanje u 5b).
- **E5 Unazad:** ne – još nema podataka koje treba čuvati (sve radi lokalno s dev bazom; testni podaci se brišu).

- **Regio besplatno uz prijavu (23. 11. 2026):** „Regio trebamo isto ponuditi besplatno uz prijavu – ako smo besplatni,
  onda smo besplatni; bitno je što više posjeta, samo s posjetama mogu prodavati znakove na vozilima.“ → Regio
  postignuća su dostižna bez pretplate. Ugrađeno odmah: migracija `20261123150000_regio_kostenlos.sql` (`recht` 'spiel' =
  prijavljen), ekran za goste „Die Regio-Ligen sind kostenlos …“, tekst greške u `fahrt` (vrijedi nakon sljedećeg deploya).
- **Mjesečna tablica Bahnpunkte u Freundesligi:** da.
- **Bahnpunkte po ligi** (uz ukupan zbroj, zbroj po ligi – Bundesliga, Regio Nord …): da.
- **Tajna postignuća:** popis iz 5b kao početni prijedlog (Kresimir nije ništa izbacio).

## 5b. Za potvrdu (Claude, 23. 11. 2026) – odgovoreno gore
- **Tajna postignuća – prijedlog (bez bodova ili s malo bodova, za šalu, bez pritiska):**
  Fahrt um Mitternacht (vožnja započeta 23:55–00:05) · Frühaufsteher (službena vožnja prije 6:00) · Geblitzt 📸 (prvi radar,
  0 bodova) · Punktlandung (cilj točno 99,5–100,5 %) · Knapp daneben (99,0–99,4 % – za dlaku) · Doppelrakete (2 Rakete u
  jednoj vožnji) · Einsamer Wolf (jedini igrač dana s nekim priznatim odgovorom) · Heimspiel (polazak s Heimatbahnhofa) ·
  Feiertagsfahrer (vožnja 24./25./26. 12. ili 1. 1.) · Gleichstand (neriješeni duel) · Aufholjagd (duel dobiven nakon
  zaostatka poslije 3. runde).
- **Regio i pretplata:** Regio lige su zasad samo s Aboom (proba 14 dana). „Sva postignuća dostižna bez pretplate“ i
  „svaka Regio liga ima svoja postignuća“ se sudaraju. Mogućnosti: (a) Regio postignuća se ne broje u „sva“ (dodatak
  za pretplatnike), (b) Regio postignuća dostižna i u probnom razdoblju (14 dana), (c) odluka u fazi pretplate.
- **Mjesečna tablica Bahnpunkte u Freundesligi** (prijedlog Claude uz B4) – da / ne?
- **Bodovi po Regio ligi:** uz ukupan zbroj i zbroj po ligi (Bundesliga, Regio Nord …) – prijedlog Claude: da.

## 6. Nije u sprintu
Kupovina bodova, nagrade izvan igre, javna rang-lista svih igrača, sezone (osim ako B4 = da).

## 7. Stanje provedbe (Claude, 23. 11. 2026)
- **Popis:** `content/erfolge.yaml` – 8 razina (zu Fuß 0 · Fahrrad 100 · Bus 300 · Auto 700 · Zug 1500 · Schnellzug 3000 ·
  Flugzeug 6000 · Rakete 12 000), iznosi Bahnpunkte (tablica iz 2), **50 Erfolga**: 29 po ligi (Fahrten, Strecke, Antworten,
  Bahnhöfe) + 10 zajedničkih (Duell, Freundesliga) + 11 tajnih. Liga-postignuća vrijede zasebno
  za Bundesligu i svaku Regio ligu. U bazu: `npm run supabase:erfolge` (web/) – i polja svih liga (površina, Bundesland),
  zatim preračun svih igrača.
- **Baza:** migracija `20261123160000_sprint20_bahnpunkte_erfolge.sql` + `…160100_sprint20_zeitplan.sql` (noću 0:20).
  Tablice `punkte_buchungen` (jedna stavka po izvoru, ispravlja se pri preračunu), `erfolge`, `erfolge_erreicht` (nikad se
  ne oduzima), `fortschritt_stand` (vrijednosti za napredak), `spiel_felder`, `fortschritt_konfig`; `profiles.abzeichen`.
  Sve računa `fortschritt_berechnen(user)` iz izvornih tablica; okidači: vožnja i njezini odgovori (i preračun), završen
  duel, ulazak/izlazak iz lige, odluka moderacije; noćni cron za zatvoreni dan (Tagessieger, Rarität, Einsamer Wolf).
  Greška u računanju nikad ne zaustavlja vožnju. Za igru: `mein_fortschritt`, `abzeichen_setzen`, `spieler_info`,
  `liga_monat`, `fahrt_punkte`; DSGVO izvoz `daten_export_fortschritt`.
- **Pravila iz koda (prijedlog Claude, potvrdio Kresimir 23. 11. 2026 – sva četiri „ok“):** samo službene vožnje bez radara donose bodove i broje se;
  Serie po ligi (dani zaredom sa službenom vožnjom); „Rarität“ i „Einsamer Wolf“ tek od 10 službenih vožnji dana;
  Tagessieger samo u Bundesligi (Freundesliga je nad Bundesligom), od 3 vozača; bonus postignuća bronze 10 / silber 25 /
  gold 50 (Jahreskarte 100), tajna 0–10; „Knapp daneben“ = ≥ 95 % bez cilja; „Punktlandung“ = cilj s najviše 0,5 % viška.
- **Prikaz:** Fahrgast → novi odjeljak **„Erfolge & Bahnpunkte“** (pilula „Erfolge“): razina s trakom do sljedeće,
  zbroj po ligi i ovaj mjesec, kartice po ligi + „Duell & Freunde“, Erfolge po skupinama (postignuti u boji s datumom,
  ostali sivi s napretkom „23 / 30“, tajni ❓), dodir na postignuti = značka (★, do 3), „Letzte Bahnpunkte“.
  Tagesbilanz: **„+130 Bahnpunkte · … gesamt · Stufe …“** i „Neuer Erfolg: …“ (dodir → Erfolge). Freundesliga: razina i
  značke uz ime (tablica dana, „Deine Mitspieler“) i nova kartica **„Monat“** (mjesečna tablica Bahnpunkte, ‹ › mjeseci).
- **Provjera:** lokalni Postgres 16 (sve migracije redom) – 38 provjera, 0 grešaka (vožnje, Serie, cilj, Rakete,
  Volltreffer, tajna, radar, preračun, zamijenjena vožnja, Regio vlastiti popis i zbroj, Tagessieger, mjesečna tablica,
  spieler_info samo za suigrače, duel, značke, noćni izračun, sigurni okidač, DSGVO); provjere duela i dalje 0 grešaka.
  `tsc` prolazi. Skripta: `web/_tmp/sprint20-provjera/sprint20_lokalna_provjera.py.txt`.

- **23. 11. 2026:** migracije `…160000_sprint20_…` i `…160100_…_zeitplan` izvršene, `fahrt` deployan (Kresimir).

## 8. Testna lista za Kresimira
Pripremno: SQL Editor redom `20261123160000_sprint20_bahnpunkte_erfolge.sql`, `20261123160100_sprint20_zeitplan.sql`;
`web/`: `npm run supabase:erfolge -- --trocken` (50 Erfolge, polja 6 liga), zatim `npm run supabase:erfolge`; deploy `fahrt`
(tekst Regio); ponovno pokrenuti server.
1. Fahrgast → pilula **Erfolge**: razina „🚶 zu Fuß“ (ili viša), traka do sljedeće, kartice Bundesliga / Regio … / Duell & Freunde.
2. Odvoziti službenu vožnju: u Tagesbilanzu **„+… Bahnpunkte“** i „Neuer Erfolg: Erste Fahrt“; dodir vodi na Erfolge.
3. Erfolge: postignuti u boji s datumom, ostali sivi s napretkom; tajni ❓ „Geheimer Erfolg“.
4. Dodir na postignuti Erfolg → ★ (do 3); u Freundeslizi i „Deine Mitspieler“ (drugi uređaj) uz tvoje ime razina i značke.
5. Freundesliga → **Monat**: mjesečna tablica Bahnpunkte svih članova, ‹ › za mjesece.
6. Regio liga (prijavljen): vožnja → vlastiti „Erste Fahrt“ u kartici te lige; zbroj po ligi raste, ukupan zbroj = zbroj svih.
7. Duel do kraja → „Erster Duellsieg“ (ili Gleichstand ❓), +30 / +15 / +5.
8. Ulazak u Freundesligu / osnivanje → „Mitspieler“, „Gründer“.
9. Fahrgast → Daten → izvoz: sadrži `fortschritt` (Bahnpunkte, Erfolge, Abzeichen).
10. Mobitel 360 px i tamna tema: kartice Erfolga čitljive, gumbi ≥ 44 px.

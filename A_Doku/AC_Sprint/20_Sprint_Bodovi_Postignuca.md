# 20 — Sprint Bodovi i postignuća

> **Tko izvodi:** Claude (Opus) u sesiji s PC-om. Prebaciti u `A_Doku/AC_Sprint/20_Sprint_Bodovi_Postignuca.md`.
> **Izvor:** Kresimir 22. 11. 2026 (s mobitela): „treba nam sprint za bodove i trebam definirati postignuća u podacima o
> računu i inače u igri“.
> **Stanje:** NACRT za razgovor – sve u odjeljcima 2–4 je **prijedlog Claude** dok Kresimir ne odluči (odjeljak 5).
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

## 6. Nije u sprintu
Kupovina bodova, nagrade izvan igre, javna rang-lista svih igrača, sezone (osim ako B4 = da).

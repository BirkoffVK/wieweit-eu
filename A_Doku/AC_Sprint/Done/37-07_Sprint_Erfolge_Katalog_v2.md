# 37-07 — Sprint: katalog Erfolga v2 (uniformnost, zbirka Andenken), zatim proslava i javna stranica

> **Stanje:** katalog v2 **izveden 26. 11. 2026** (Claude) – **SQL 37-07 i 37-07b izvršen (26. 11.)**, test otvoren (odj. 4 i 6); red liga na Heute (odj. 7) u testu.
> Proslava i javna stranica: izvedene u 37-08.
> Prethodi: 37-06 / 37-06b (`37-06_Sprint_Erfolge_Bahnpunkte.md`).

## 1. Odluke Kresimira 26. 11. 2026
- **Uniformnost:** svaki Erfolg ima **točno 8 razina** (Holz … Diamant). Erfolgi koji to ne mogu smisleno – van.
- „Ne treba biti previše Erfolga, nego fino umjereno, ali da motiviraju na dolazak i znače prestiž u našem svijetu.“
- Povremeni i jednokratni (Meilensteine) i tajni zajedno u **jednu zbirku** („Andenken“, više od 8 stavki) – zbirka je jedan Erfolg.
- Simulacija prosječnog igrača: 10 dana / 3 mjeseca / 1 godina – **13 % nakon 10 dana je u redu** („puno bolje i ima smisla“).
- **Proslava:** najviše **1 dnevno** (ostalo „+ još N“), ne pretjerivati. **Javna stranica Erfolga** za objavu – bez DSGVO podataka.

## 2. Katalog v2 (15 Erfolga × 8 razina + zbirka)
| Skupina | Erfolg | Pragovi (Holz → Diamant) |
|---|---|---|
| Fahren | Fahrten | 5 · 25 · 75 · 150 · 300 · 500 · 750 · 1000 |
| Fahren | Serie | 3 · 7 · 14 · 21 · 30 · 50 · 100 · 200 |
| Fahren | Kilometer | 5k · 15k · 30k · 60k · 100k · 150k · 250k · 400k |
| Fahren | Ziel erreicht | 1 · 5 · 10 · 20 · 35 · 50 · 75 · 100 |
| Karte | Bahnhöfe (sve lige, 333) | 25 · 50 · 81 · 120 · 160 · 200 · 260 · 333 |
| Wissen | Raketen | 1 · 5 · 15 · 30 · 60 · 100 · 150 · 250 |
| Wissen | Volltreffer | 5 · 20 · 40 · 75 · 125 · 200 · 300 · 500 |
| Wissen | Rarität | 1 · 3 · 7 · 12 · 20 · 35 · 60 · 100 |
| Duell | Duellsiege | 5 · 20 · 50 · 100 · 175 · 250 · 400 · 600 |
| Duell | Siegesserie | 3 · 4 · 5 · 6 · 7 · 8 · 10 · 12 |
| Duell | Duell-Rang (Elo) | 1050 · 1100 · 1150 · 1200 · 1300 · 1400 · 1500 · 1600 |
| Gemeinsam | Liga-Tagessieger | 1 · 3 · 7 · 12 · 20 · 35 · 60 · 100 |
| Gemeinsam | Gruppensieg | 1 · 2 · 4 · 7 · 12 · 20 · 35 · 50 |
| Züge | Pünktlich (bilo koji od 4 prozora) | 1 · 3 · 7 · 15 · 30 · 50 · 75 · 100 |
| Sammlung | **Andenken** (22 stavke; broji zbroj svih događaja – 37-07b) | 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000 |

Werber (1 · 2 · 3 · 5 · 10 · 15 · 20 · 25) neaktivan dok nema praćenja pozivnica. Bahnpunkte po razini 5 · 10 · 20 · 30 · 50 · 75 · 100 · 150.

**Andenken – stavke:** Gründer · Vereinsmeier (3 Freundesligen) · Herausforderer (prvi grupni izazov) · Regio-Reisender (sve Regio lige) ·
Landesmeister (cijela savezna zemlja) · Kartograf (cijela karta jedne lige) · Mitautor · Perfektes Duell · Volle Zehn · Großer Tag · Tagesbester ·
tajni: Mitternacht · Frühaufsteher · Geblitzt · Punktlandung · Knapp daneben · Doppelrakete · Einsamer Wolf · Heimspiel · Feiertag · Gleichstand · Aufholjagd.

**Izbačeno** (u bazi neaktivno): Erobert po ligi (karta se popuni za ~3 mjeseca → stavka Kartograf), Duelle gespielt, Mitspieler, Freundesligen,
Frühzug, Pendlerzug, Mittags-/Feierabendzug (→ Pünktlich); ostali jednokratni → stavke zbirke.

## 3. Simulacija prosječnog igrača (Claude, 2.000 igrača)
Pretpostavke: igra 6 od 7 dana; Bundesliga svaki igrani dan, svoja Regio liga 70 %; ~2 duela dnevno (50 % pobjeda); jedna Freundesliga
(6 članova), grupni izazov 2× tjedno; prozor 25 % dana; stope iz testnih podataka (0,3 Rakete po vožnji, 50 % Volltreffer, 280 km, cilj 10 %).

| | 10 dana | 3 mjeseca | 1 godina |
|---|---|---|---|
| razina (od 120) | 16 = **13 %** | 49 = **41 %** | 81 = **67 %** |
| Erfolga s barem Holz | 11 / 15 | 14 / 15 | 15 / 15 |
| Diamant | 0 | 0,01 | 0,03 |

Bahnhöfe staje na razini 4 bez istraživanja drugih Regio liga (prestiž); Duell-Rang raste samo dobrim igračima.
Skripta simulacije: `B_App/_tmp/3707_teile/simulacija_erfolge.py` (`python3 simulacija_erfolge.py`).

## 4. Izvedba kataloga v2 (Claude, 26. 11. 2026)
- **Baza:** `20261127120000_sprint37_07_katalog.sql` (nakon 37-06b; dvaput izvedeno lokalno, s 150 testnih igrača ~0,2 s po igraču):
  stupci `text_eins` (tekst kad je prag 1) i `sammlung` (stavka zbirke); katalog v2 upisan (prepisuje 37-06); izbačeni neaktivni;
  **dosegnute razine i značke obrisane** (testni podaci); izračun: Bahnhöfe iz svih liga, Landesmeister / Kartograf iz bilo koje lige,
  Pünktlich = svi prozori, zbirka = broj skupljenih stavki; `mein_fortschritt` (stavke zbirke, text_eins), značke samo za Erfolge (ne stavke),
  Tagesbilanz „Neues Andenken“, admin: točno 8 pragova (stavka 1), text_eins; `erfolge_laden` + `ausgemustert`.
- **Izvor:** `content/erfolge.yaml` (familien + teile + ausgemustert; stara: `B_App/_tmp/erfolge_37_06.yaml`); `npm run supabase:erfolge`
  provjerava 8 / 1 prag. Sastavljač migracije: `B_App/_tmp/3707_teile/zusammensetzen.py`.
- **Igra:** `Erfolge.tsx` – tekst kod praga 1, kartica Andenken s popisom stavki („7 von 22 Andenken ▾“), Tagesbilanz; skupina „Sammlung“.
- **Admin:** „Text bei 1“, oznaka „Andenken“ kod stavki, provjera 8 / 1 prag.
- **Ikona:** nova `andenken` (kofer s naljepnicama) – `A_Doku/AB_Art/blender/`, `web/public/erfolge/andenken.webp`. Pünktlich koristi sat (pendlerzug).
- Provjereno: `tsc`, `texte:pruefen` „Sve u redu“, `texte:admin`. Igra nije pokretana.

**Za Kresimira:**
1. SQL Editor: `20261127120000_sprint37_07_katalog.sql` → Run.
2. Admin (Ctrl+F5) → Erfolge → „Alle neu berechnen“.
3. Test: 15 Erfolga s 8 točkica; Andenken s popisom stavki (tajne „???“ s nagovještajem); „Zum ersten Mal das Ziel erreicht.“ kod praga 1;
   Bahnhöfe broji sve lige; značke (stavke zbirke se ne mogu odabrati); admin: pragovi s 7 brojeva → greška; Text bei 1 spremanje.

## 5. Slijedi (dogovoreno): proslava i javna stranica
- **Proslava** najviše 1 dnevno (najviša nova razina; ispod „+ još N“), velika značka, malo konfeta, fanfara, „Teilen“ / „Weiter“;
  i za razine iz duela, grupnog izazova i noćnog preračuna (pri sljedećem otvaranju); baza pamti dan zadnje proslave.
- **Javna stranica `wieweit.com/erfolge/`** (Worker): svi Erfolgi i zbirka s razinama i „x % der Spieler“, svaki Erfolg vlastita adresa i slika
  za pregled; „Teilen“ vodi na stranicu Erfolga – bez podataka o igraču.

## 6. 37-07b – zbirka broji zbroj svih događaja (odluka Kresimira 26. 11. 2026, 18:27)
> „andenken treba brojati sve koji se dogode i to zbrajati i taj zbroj onda idemo u 8 stupa, 1, 10, 25, 50, 100, 200, 500, 1000.“

- **Pravilo brojanja:** svaka stavka s pragom 1 broji se **svaki put** (svaka ponoćna vožnja, svaki remi, svaka Punktlandung …);
  stavke s pragom > 1 (Vereinsmeier – 3 Freundesligen, Regio-Reisender – sve Regio lige) su jednokratni koraci i broje se **jednom**.
  Dosegnuta stavka broji barem 1. Zbirka = zbroj → razine **1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000**.
- **Simulacija** (isti model kao odj. 3, 2.000 igrača): zbroj ~7 nakon 10 dana (Holz), ~70 nakon 3 mjeseca (Bronze), ~270 nakon godinu (Gold),
  ~540 nakon 2 godine (Platin); Diamant (1000) za ~4 godine. Ukupno svih Erfolga: 12 % · 40 % · 67 % (nepromijenjeno).
  Najviše donose remi i Aufholjagd u duelima, Herausforderer (grupni izazovi), Einsamer Wolf i Knapp daneben.
- **Izvedba (Claude):** migracija `20261127130000_sprint37_07b_andenken_zaehlen.sql` – funkcija `andenken_anzahl`, `fortschritt_berechnen`
  (zbroj umjesto broja stavki), `mein_fortschritt` (uz svaku stavku `anzahl`), novi pragovi i „Dein erstes Andenken.“ (text_eins);
  razine zbirke se brišu i slažu ponovno. 37-07 sastavljač ažuriran (isti izračun). yaml v2: pragovi zbirke.
  Igra: popis stavki „7 von 22 Arten ▾“, uz svaku „13×“. Nove ikone nisu potrebne.
- Provjereno lokalno: 37-07 + 37-07b dvaput zaredom, preračun svih, zbroj = zbroj po stavkama (npr. 1 + 3 + 13 + 5 + 3 = 25 → Kupfer),
  tajne bez broja dok nisu otkrivene; `tsc`, `texte:pruefen`, `texte:admin`. Igra nije pokretana.

**Za Kresimira:**
1. SQL Editor: `20261127130000_sprint37_07b_andenken_zaehlen.sql` → Run (nakon 37-07; ako 37-07 još nije pokrenut, pokreni oba redom).
2. Admin (Ctrl+F5) → Erfolge → „Alle neu berechnen“.
3. Test: kartica Andenken – vrijednost je zbroj, točkice 1 · 10 · 25 …; popis stavki pokazuje „N×“; tajne bez broja dok nisu otkrivene;
   u adminu Andenken ima pragove 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000.

## 7. Izbor lige na Heute umjesto zaglavlja (odluka Kresimira 26. 11. 2026, 18:48 – „slažem se sa svim ovim rebalansom“)
- **Zaglavlje bez izbornika lige** (bio je jedini izbor lige; izvan Heute zbunjivao – npr. Freunde „Regio Ost“, a karta Bundesliga).
- **Heute:** ispod zaglavlja red tipki **samo s danas otvorenim ligama** (Bundesliga + Regio lige današnjeg trokuta), ✓ = danas odvoženo;
  na početku (prije vožnje) iznad Tagesdreiecka, na Tagesbilanzu umjesto naslova lige (naslov ostaje za čitač zaslona). Kad je danas
  otvorena samo Bundesliga – nema reda (Tagesbilanz pokazuje naslov kao prije). Usred vožnje nema izbora (kao prije).
- **Tagesbilanz:** gumbi za ostale današnje lige ostaju; gumb „Regio-Ligen / Andere Ligen“ (otvarao izbornik) otpada – tada samo „Freunde einladen“.
- Freunde i Duell bez izbora lige (Freunde: čipovi dana + natpis lige na karti); Reisen (Worker) već ima poveznice na ostale lige;
  Fahrtenbuch pokazuje sve lige; Fahrgast ima svoj izbor.
- Kod: `LigaWahl.tsx` (nova `LigaLeiste`, ChipLeiste kao u Freundeslizi), `Teile.tsx` / `spiel/Teile.tsx` (zaglavlja), `Partie.tsx`,
  `Tagesbilanz.tsx`, `globals.css`; uklonjeno 5 nekorištenih tekstova. Stare datoteke: `B_App/_tmp/liga_wahl_alt/`. `tsc`, `texte:pruefen` ✓.
- **Test:** zaglavlje bez lige (računalo i mobitel); Heute prije vožnje – red „Bundesliga · Regio …“, dodir mijenja ligu; nakon vožnje ✓;
  Tagesbilanz – red umjesto naslova, odbrojavanje desno/ispod; dan bez otvorene Regio lige – nema reda, naslov „Bundesliga“.
- **Dopuna 26. 11. (19:13, odluka Kresimira):** na **Tagesbilanzu nema reda tipki** – „gumbi dolje ostaju, gornje makni“; naslov lige
  opet kao prije. Red tipki ostaje samo na početku (prije vožnje), gdje je jedini izbor lige.

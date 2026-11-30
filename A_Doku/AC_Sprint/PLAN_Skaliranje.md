# Skaliranje – poznata ograničenja i pragovi

Stanje: 29. 11. 2026 (razgovor Kresimir – Claude Code nakon pada KI-Prüfunga; izmjene 45-P1 … P3 u `45_Sprint_Admin_aplikacija.md`).
Ovo nije sprint, nego popis: što bi zapelo kad igra naraste i kod koje veličine. **Ništa se ne gradi unaprijed – gradi se kad mjerenje pokaže.**

## Mjerilo

- dokle.eu (uzor za mehaniku; tržište HR/RS/BiH, oko 15 milijuna ljudi): **254.051 završena partija u jednom danu** (snimka zaslona Kresimira, 29. 11. 2026).
- WieWeit? cilja DACH (oko 100 milijuna). Jedan igrač = do 2 vožnje dnevno (Bundesliga + Regio).

## Načela (odluke Kresimira 29. 11. 2026)

1. **Brojati usput, ne preračunavati.** Što se može povećati za 1 kad podatak nastane, ne zbraja se iznova.
2. **Ništa teško često.** Posao „za sve“ najviše jednom dnevno (noć).
3. **Dekoracija ne smije opterećivati bazu** (Erfolgi, Bahnpunkte): osvojeno ostaje, sitna odstupanja su u redu.
4. **Bit igre su odgovori i zabava kod rješavanja kviza** – tu mora biti brzo i točno.

## Izmjereno (29. 11. 2026, 12.437 vožnji, baza ukupno oko 160 MB)

- Redak odgovora: 192 bajta podataka (šifra pitanja 16, upis 10, ime odgovora 10, pokušaji 18 …) – nema viška.
- `journey_answers` 55 MB, od toga oko 33 MB prazan prostor od masovnih izmjena iz razvoja (puni se novim redcima).
- Stvarna potrošnja: **oko 4–5 KB po vožnji** (odgovori + vožnja + Bahnpunkte + indeksi).
- Sadržaj koji ne ovisi o igračima (dani, duel-pitanja, statistika odgovora): oko 120 MB godišnje.

| Vožnji dnevno | Godišnje (sve se čuva) |
|---|---|
| 1.000 | 1,5–2 GB |
| 10.000 | 15–18 GB |
| 300.000 | 450–500 GB |

## Ograničenja – redom kojim bi zapela

| # | Što | Zašto | Prag (procjena) | Smjer rješenja |
|---|---|---|---|---|
| 1 | **Ponoćni preračun dana** (konačna rijetkost → sve vožnje dana u red) | red se obrađuje sporo: nekoliko stotina vožnji po satu (Edge `fahrt`, satni posao) + vožnje igrača koji otvori igru | 5.000–10.000 vožnji dnevno | preračun u bazi u obrocima ili konačna rijetkost bez preračuna svih (npr. samo prikaz), odluka o pravilu igre |
| 2 | **„Im Vergleich“** (`tagesstand`: histogram i usporedba dana) | računa se iz vožnji dana pri svakom pozivu (nakon vožnje i svakih 5 min dok je otvoreno) – provjeriti `reisen_histogramm` | deseci tisuća vožnji dnevno | histogram kao brojači po razredu km (kao dokle.eu: 20 stupaca) – +1 pri kraju vožnje |
| 3 | **Statistik igrača, tablice Freundesliga** (`meine_statistik`, `liga_tabelle`, `meine_ligen_heute`, `spieler_info`) | zbrajaju povijest pri svakom otvaranju | kad `meine_statistik` najaktivnijeg igrača prijeđe oko 0,5 s | brojači po igraču (dogovoreno 29. 11.: tek tada) |
| 4 | **Noćni prolaz Erfolga** (`fortschritt_nacht`) | jedan dan u jednom upitu | 100.000+ vožnji dnevno | obroci po ligi / po dijelu igrača |
| 5 | **Satni „Stand“ odgovora** (`stats_berechnen` za danas) | briše i slaže statistiku dana iznova | 100.000+ vožnji dnevno | brojač po odgovoru pri kraju vožnje |
| 6 | **Prostor** | sve se čuva zauvijek | 10.000+ vožnji dnevno (cijena, ne kvar) | pravilo čuvanja – vidi „Otvorene odluke“ |

Upis vožnje (ono što igrač čeka) je nakon 45-P2 lagan i ne ovisi o veličini baze.

## Odluke Kresimira 29. 11. 2026

- **Ponoćni preračun ukinut (45-P4):** konačna rijetkost ne mijenja rezultat – „kako je bilo, bilo je“; preračunava se samo vožnja igrača čiji je predloženi
  odgovor priznat. Ograničenje br. 1 time nestaje (provedeno u Edge `fahrt`, prekidač `SELTENHEIT_AUS_SPIELERN`).
- **Detaljna povijest 15 dana:** rezultat vožnje (km, %, polja) ostaje trajno, detalji odgovora se nakon 15 dana brišu. S time baza ovisi o broju
  aktivnih igrača, ne o vremenu: 300.000 vožnji dnevno × 15 dana × oko 3 KB detalja ≈ 13 GB, plus oko 1,5 KB trajno po vožnji.
  **Nije provedeno – prije brisanja treba (redom):**
  1. Fahrtenbuch za dane starije od 15: prikaz samo rezultata (i pravilo za Abo-arhiv `fahrtenbuch_archive`).
  2. `meine_statistik` (čita odgovore iz povijesti) → brojači po igraču.
  3. Stranice kolodvora / Reisen: provjeriti čitaju li `journey_answers` starijih dana ili samo `answer_daily_stats`.
  4. Puni izračun Erfolga pri spajanju računa (Raketen, „perfekt“ čita iz odgovora) – nakon brisanja ne smije smanjiti brojke.
  5. Noćni posao brisanja u obrocima (`journey_answers` → kaskadno `answer_entries`), prvo na kopiji / testnom danu.

## Prije lansiranja (jeftino sada, skupo kasnije)

- [ ] Odluka o čuvanju odgovora.
- [x] Mjerenje u adminu (System): veličina baze i najvećih tablica, duljina reda za preračun (`recalc_jobs` queued), trajanje noćnih poslova,
      broj redaka u `fortschritt_fehler`. → 45-02a (`admin_system`, Betrieb › System), kod gotov 29. 11. 2026.
- [ ] Točka 1 i 2: provjera mjerenjem s umjetnim danom od 10.000 vožnji (test, ne produkcija).

## Odluka Kresimira 29. 11. 2026 (navečer): brojači SADA, prije nastavka admina

Povod: Betrieb › Zahlen → statement timeout već s oko 300 igrača i 12.000 vožnji. „Prebacujemo sve što se može na brojače – ako dođemo do 10.000 vožnji,
a cilj mi je i više, ovo neće raditi.“

**Načelo:** stranica čita gotove brojeve. Broj je ili brojač koji se poveća kad se nešto dogodi, ili ga noćni posao jednom izračuna i spremi.
Dnevne vrijednosti = **jedan redak po danu i ligi** (`statistik_tag`): današnji se povećava uživo, u ponoć se zaključi; tjedan / mjesec / ukupno = zbroj redaka.
„Različiti igrači u razdoblju“ (WAU, MAU, povratak) ne mogu se zbrojiti iz dana → noćni posao ih računa iz male tablice aktivnosti (`aktiv_tag`).

| Korak | Što | Stanje |
|---|---|---|
| **K1a** | statistika: tablice `aktiv_tag`, `aktiv_erst`, živi brojači dana (vožnja, duel) + punjenje iz povijesti | ✅ izvedeno (Kresimir 29. 11.; početno stanje brojača točno) |
| **K1b** | noćno zaključivanje dana iz brojača (WAU, MAU, ukupno, povratak, nizovi, lige, Abo) + `admin_statistik` čita samo retke; gumb „Zeitraum neu berechnen“ ukinut (oba admina) | ✅ izvedeno (Kresimir 29. 11.: Zahlen se otvara na klik) |
| **K2** | „Im Vergleich“, broj vožnji dana, histogram na Reisen: `fahrt_histogramm` (121 razred po 1 %), +1 pri kraju vožnje; `reisen_fahrten` / `reisen_histogramm` / `reisen_vergleich` čitaju brojače (isti potpisi) | ✅ izvedeno (Kresimir 29. 11.) |
| **K5a** | udio odgovora dana: `frage_zaehler` (po pitanju: vožnje, pogoci) + `answer_daily_stats.n` +1 pri kraju vožnje; `apply_recalc` pomiče brojače za svaki dan; satni `stats_berechnen` još slaže iznova (= provjera brojača) | izvedeno (Kresimir 29. 11.; provjera 1 = 0 redaka); provjera 2 na živoj vožnji još otvorena |
| K5b | `stats_berechnen` (isti potpis, Edge se ne dira) = usklađivanje `n_total` / `share` / `seltenheit` iz brojača; `daily_summary` iz `fahrt_histogramm` + `frage_zaehler` + brojač smjerova (`summary_fahrt`) | izvedeno (Kresimir 29. 11.); provjere s dna migracije nakon nove vožnje još otvorene |
| **K3a** | Bahnpunkte kao brojači: `punkte_stand` (ukupno), `punkte_monat` (po mjesecu), okidač na `punkte_buchungen`. Nalaz: `liga_tabelle` i dnevni dio „moje lige danas“ ne ovise o veličini baze (indeks igrač + dan) – povijest čitaju `fs_summe` i mjesečni zbroj | izvedeno (Kresimir 29. 11.); rezultat provjere još nije javljen |
| **K3b** | `fs_summe` čita `punkte_stand` (time i `spieler_info`, `mein_fortschritt`, profil); `liga_monat` i `meine_ligen_heute` čitaju `punkte_monat`; `regio` od današnjih ponuda | izvedeno (Kresimir 29. 11.); rezultat provjere još nije javljen |
| **K4a** | Statistik igrača: „besser als“ iz `fahrt_histogramm` umjesto brojanja svih vožnji dana za svaku igračevu vožnju | izvedeno (Kresimir 29. 11.) |
| **K4b1** | `spieler_wissen` (jedan redak po igraču i ligi: zbrojevi + kratke liste), `wissen_fahrt` pri kraju vožnje (šesti blok okidača), punjenje iz povijesti – preduvjet za K7 | izvedeno (Kresimir 29. 11.; punjenje bez grešaka) |
| **K4b2** | noćni prolaz zatvorenog dana (`wissen_nacht`, pg_cron 23:45 UTC): „nur du“, „seltenste“, prosječni udio istog odgovora | izvedeno (Kresimir 29. 11.; posao pg_cron br. 5) |
| **K4c** | `meine_statistik` čita `spieler_wissen` (Wissen, Antworten, Raketen, „nur du“); odgovori vožnji se više ne čitaju. Ostaje: „anerkannt“ (prije K7), vožnje bez čitanja `public_day` | ✅ izvedeno i potvrđeno u igri (Kresimir 29. 11.: iste brojke, otvara se na klik) |
| **K6a** | Reisen: `reisen_tag` i `reisen_fragen` iz brojača (`frage_zaehler.pos` novo) | izvedeno (Kresimir 29. 11.; dio sa statistikom dana ≥ 20 vožnji nije provjeren) |
| **K6b** | stranice kolodvora: brojač po danu i kolodvoru `bahnhof_tag` (polazak, odredište, prolaz, Endstation), sedmi blok okidača | izvedeno (Kresimir 29. 11.) |
| **K6c** | `bahnhof_seite` čita `bahnhof_tag` i `frage_zaehler` (do sada: sve vožnje lige po stranici) | izvedeno (Kresimir 29. 11.) |
| **K6d** | `admin_heute`: brojke dana iz brojača | izvedeno (Kresimir 29. 11.) |
| K6e | `admin_fahrscheine` (uvjet po datumu bez indeksa) | izmjereno 30. 11.: 108 ms za 30 dana (5.225 stranica) – **odluka Kresimira 30. 11.: ostaje, „kad app zaživi, vidjet ćemo“**. Samo admin (Betrieb › Zahlen, na klik); raste s igračima × danima → kad mjerenje pokaže: dnevni brojač u `statistik_tag` ili indeks po datumu. Ponoviti mjerenje istim upitom (dokument 45, „K6e – mjerenje“) |
| **K7a** | `fahrt_merkmale` (Raketen, perfekt – trajno) + `fortschritt_berechnen` otporan na brisanje detalja | izvedeno (Kresimir 29. 11.; rezultati provjera nisu javljeni) |
| **K7b** | Statistik „anerkannt“ bez `answer_entries` | izvedeno (Kresimir 29. 11.; rezultati provjera nisu javljeni) |
| **K7c** | Fahrtenbuch: starija vožnja bez detalja → poruka (Edge `fahrt` + tekst) | izvedeno (Kresimir 29. 11.; rezultati provjera nisu javljeni) – build igre zbog teksta još čeka |
| **K7d** | brisanje detalja starijih od 15 dana u obrocima (`details_loeschen`, pg_cron noću) | izvedeno (Kresimir 29. 11.; rezultati provjera nisu javljeni) |

**Stanje na kraju 29. 11. 2026:** K1 … K7 napisani i izvedeni – Kresimir: „sve migracije su izvršene“ (K6e čeka mjerenje). Neprovjereno na živim podacima: prva vožnja kroz sve blokove okidača i noćni prolazi – vidi „Stanje na kraju 29. 11. 2026“ u dokumentu 45. Admin se nastavio (45-01d2b, 45-02a … c2b2).

Admin (45-01d2b izvještaji partnera, 45-02) čeka dok K1 … K4 ne završe. Nakon svakog koraka usporedba brojača sa starim izračunom, dok je baza mala.

**Nakon K1b ostaje u statistici izvan brojača:** `admin_fahrscheine` (karte po danu, čita tablicu karata) i `statistik_fahrzeuge_berechnen`
(prikazi vozila partnera, noću za jedan dan iz odgovora tog dana) → K6. Stara `statistik_tag_werte` / `statistik_tag_berechnen` ostaju u bazi, nitko ih ne zove.


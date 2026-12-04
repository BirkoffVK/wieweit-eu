# 37-10 — Sprint: statistika igrača (jedna stranica s odjeljcima)

> **Stanje:** dogovor 27. 11. 2026 (09:00), potvrđeno 09:06 (odj. 7) i **izvedeno isti dan** (Claude); 37-10b (dva stupnja, raspored
> Kataloga po područjima) izveden 10:15 – čeka `npm run data`, SQL i test (odj. 9 i 10).
> Prethodi: Fahrgast „Bilanz“ (9 pločica po ligi, Sprint 15 / test 24. 11.), 37-01 (Duell-statistika), 37-05 (pregledi = Abo + proba).

## 1. Odluke Kresimira 27. 11. 2026
- „Ovo je statistika koju mi pokazujemo sad. Tu trebamo dodati puno više … da svaka od ovih card bude klikabilna i vodi na detaljniji
  pregled … imamo puno podataka u bazi.“
- **Oblik:** **jedna stranica s odjeljcima** (ne zasebne stranice po kartici).
- **Lige:** zadano **sve lige zajedno**, čipovi za pojedinu ligu.
- **Razine:** **Gast ne vidi ništa**; **Konto vidi malo**, a na većini odjeljaka je **gumb za Abo**; **Abo vidi sve**;
  **proba (prvih 7 dana) vidi kao Abo**. *Napomena:* mijenja odluku od 24. 11. „Abo se ne reklamira“ – za statistiku vrijedi gumb za Abo.
- **Sadržaj:** prihvaćeni svi prijedlozi Claude (odj. 3); prioritet prve verzije: **Wissen, usporedba sa svima, kalendar, top 5 vožnji**.

## 2. Kako izgleda
- **Fahrgast:** 9 pločica ostaje; **svaka pločica je dodirljiva** i otvara stranicu **Statistik** na svom odjeljku (`ansicht=statistik#…`).
- **Stranica Statistik** (nova, kao stranica Erfolge – „‹“ natrag na Fahrgast): gore čipovi **Alle · Bundesliga · Regio …**, ispod pločice
  kao **skokovi** na odjeljke, zatim odjeljci redom. Mobitel prvo; uz pojmove ⓘ (pravilo 1.9); malo teksta (pravilo 1.7).
- Sve brojke računa baza jednim upitom: **`meine_statistik(p_spiel)`** (`null` = sve lige); razina (Konto / Abo) se provjerava u bazi –
  zaključani odjeljci ne šalju podatke u preglednik.

## 3. Odjeljci
| # | Odjeljak | Sadržaj | Izvor u bazi |
|---|---|---|---|
| A | **Übersicht** | 9 pločica (kao sada) + nova pločica **Wissen** (najjače područje) – skokovi | `journeys` |
| B | **Fahrten** | **kalendar** (kvadratić po danu, boja = %), broj po ligi, doba dana (jutro / podne / večer / noć), Ø trajanje vožnje | `journeys` (`hin_started_at`, `hin_completed_at`, `hin_result`) |
| C | **Beste Fahrten** | **top 5** (datum, liga, od → do, km, %) – dodir = taj dan u Fahrtenbuchu | `journeys` |
| D | **Karte** | „Deutschland erobert“ + **po saveznoj zemlji** (%), kolodvori x / N, najčešća polazišta i odredišta, gumb Deine Karte | `hin_result.felder`, `spiel_felder.bl`, `bahnhof_land` |
| E | **Serien** | trenutni i najdulji niz, povijest nizova (od 3 dana) | `journeys` |
| F | **Geblitzt** | popis dana s radarom | `hin_result.radar` |
| G | **Verlauf & Vergleich** | krivulja % kroz vrijeme (tjedni prosjek) uz **prosjek svih igrača**; „besser als x % der Spieler“ (percentil po danu, prosjek) | `journeys`, `daily_summary.hin_proz_avg` |
| H | **Wissen** | **jake i slabe strane po 8 područja** (Ø udio km od najboljeg mogućeg); **10 najrjeđih odgovora** („nur 2 % gleich“); koliko puta koje vozilo; Ø vrijeme odgovora; oprošteni tipfeleri; pitanja bez odgovora | `journey_answers` (`vehicle`, `km`, `recognition`, `answered_at`), `answer_daily_stats` (`share`), područje iz `daily_offer_content` |
| I | **Duell** | samo poveznica na postojeću Duell-statistiku (37-01) | – |

## 4. Razine (prijedlog Claude – potvrditi, odj. 7)
| Odjeljak | Gast | Konto | Abo / proba (7 dana) |
|---|---|---|---|
| A Übersicht (pločice) | – | ✓ | ✓ |
| H Wissen – najjače i najslabije područje (1 redak) | – | ✓ | ✓ |
| B, C, D, E, F, G, H (ostatak) | – | naslov + 1 redak „što je unutra“ + **gumb Abo** | ✓ |
| I Duell (poveznica) | – | ✓ (postojeća pravila 37-01) | ✓ |

- **Gast:** umjesto stranice jedna kartica „Statistik mit Konto“ + gumb za prijavu (kao na drugim mjestima za goste).
- **Gumb Abo:** otvara Abo (Paddle) kao u Fahrgastu; ako proba još nije korištena – „7 Tage gratis testen“ (postojeća proba, 37-05).
- Pravo: `recht('premium')` (Abo + proba) – postojeće; nova prava nisu potrebna.

## 5. Izvedba (plan)
- **Baza:** migracija `…_sprint37_10_statistik.sql` – `meine_statistik(p_spiel text)` (security definer, samo vlastiti podaci);
  za Konto vraća samo A + jedan redak H, za Abo/probu sve; indeksi po potrebi (`journeys(owner_id)`, `journey_answers(journey_id)` postoje).
  Lokalna provjera na Postgresu 16 s testnim podacima (`npm run testdaten`-oblik), vrijeme upita za igrača s 60+ vožnji.
- **Igra:** nova `components/Statistik.tsx` (stranica, odjeljci, kalendar, krivulja kao SVG – bez novih biblioteka), pločice u
  `Fahrgast.tsx` dodirljive, `Spiel.tsx` (ansicht `statistik`, natrag na Fahrgast), `lib/server.ts` (tip + poziv), `globals.css`.
- **Tekstovi:** sve u `web/texte/de-DE.json` (`stat2.*`, `tipp.stat_*`); `npm run texte:pruefen`.
- Redoslijed izvedbe (prioritet): A + H + G + B (kalendar) + C → zatim D, E, F.

## 6. Izvan sprinta / kasnije
- Javna statistika igre (Mediadaten za igrače) – kasnije (Sprint 22: samo admin).
- Usporedba s Freundesligom na ovoj stranici – Freunde već imaju svoju statistiku (37-02).

## 7. Odluke Kresimira 27. 11. 2026 (09:06) – otvorena pitanja riješena
- **„Abo se ne reklamira“ (24. 11.) znači: bez iznenadnih skočnih prozora s Aboom.** „Naravno da nudimo Abo, to nam treba – mi živimo od Aboa.“
  Gumb za Abo na zaključanim odjeljcima je u redu.
1. **Konto:** pločice + jedan redak Wissen (najjače / najslabije područje) – kako je predloženo.
2. **Gumb:** „Mit Abo freischalten“ + „7 Tage gratis testen“ dok proba nije korištena – dogovoreno.
3. **Wissen po području:** Ø udio km od najboljeg mogućeg („x % vom Max.“).
4. **Doba dana:** 4 dijela – Morgens 05–10, Mittags 11–16, Abends 17–22, Nachts 23–04 (zona igrača, `profiles.zeitzone`).

## 8. Izvedba (Claude, 27. 11. 2026)
- **Baza:** `supabase/migrations/Done/20261127170000_sprint37_10_statistik.sql` – `meine_statistik(p_spiel)` (stable, security definer, samo
  `auth.uid()`; gost → `{stufe:'gast'}`; Konto → `uebersicht`, `wissen_kurz`, `spiele`, `probe_moeglich`; Abo/proba `recht('premium')` → i
  `kalender` (365 dana), `ligen`, `tageszeit`, `dauer_s`, `beste` (5), `karte_info` (po saveznoj zemlji iz `spiel_felder.bl`, kolodvori,
  česta polazišta / odredišta), `serien` (≥ 3 dana), `blitz`, `verlauf` (tjedno: ti i `daily_summary.hin_proz_avg` istih dana),
  `besser_als`, `wissen` (područja iz `public_day.hin[].bereich`, udio km = km / (0,125 × duljina trase), najrjeđi iz
  `answer_daily_stats.share`, vozila, Ø vrijeme odgovora, oprošteni tipfeleri, bez odgovora)). Sve lige: karta / „erobert“ = Bundesliga.
  Lokalno (Postgres 16, sve migracije redom, testni podaci 2 igrača × 11 dana): Konto / proba / anon odbijen / Regio bez vožnji, ~18 ms.
- **Igra:** `components/Statistik.tsx` (novo: `StatistikAnsicht`, `statistikOeffnen(odjeljak, liga)`, čipovi lige, pločice-skokovi,
  odjeljci Wissen · Verlauf · Fahrten (kalendar 26 tjedana, lige, doba dana, trajanje) · Beste Fahrten · Karte · Serien · Geblitzt,
  poveznica na Duell; zaključani odjeljci s gumbom Abo / proba); `Fahrgast.tsx` (9 pločica → gumbi na odjeljak, liga pločice);
  `Navi.tsx` / `Spiel.tsx` (prikaz `statistik`, natrag na Fahrgast); `lib/server.ts` (`MeineStatistik`, `meineStatistik`); `globals.css` (`.st-*`).
- **Tekstovi:** `pfad.statistik`, `stat2.*` (52), `tipp.stat_vom_max`, `tipp.stat_besser`. `tsc` (web, worker), `texte:pruefen` ✓.
  Stare datoteke: `B_App/_tmp/vor_37_10/`. Igra nije pokretana.
- Nije u ovoj verziji: dodir na najbolju vožnju → taj dan u Fahrtenbuchu (Fahrtenbuch je po ligi; kasnije).

## 9. Za Kresimira (test)
1. SQL Editor: `20261127170000_sprint37_10_statistik.sql` → Run.
2. **Fahrgast** (Ctrl+F5): dodir na bilo koju od 8 pločica → stranica **Statistik** na tom odjeljku, liga pločice odabrana; „‹“ natrag.
3. **Konto bez Aboa:** pločice + „Stark / Ausbaufähig“; ostali odjeljci: naslov, jedan redak, „Mit Abo freischalten“ (otvara Abo) i
   „7 Tage gratis testen“ (pokrene probu → stranica se odmah otključa).
4. **Abo / proba:** kalendar (zadnjih 26 tjedana), lige, doba dana, trajanje; top 5; karta po saveznoj zemlji, kolodvori, česta mjesta;
   nizovi; radar; tijek (ti / svi) i „Besser als … %“ (ⓘ); Wissen – trake po području (ⓘ), najrjeđi odgovori, vozila, tempo.
5. Čipovi „Alle · Bundesliga · Regio …“ mijenjaju brojke; **gost** vidi samo „Deine Statistik siehst du mit Konto.“ + Anmelden.
6. Mobitel (360–420 px), svijetla i tamna tema.

## 10. 37-10b – područja u dva stupnja i raspored Kataloga (odluke Kresimira 27. 11. 2026, 09:20–09:59)
> „Sviđa mi se što si grupirao u 9 područja … i ovdje 9 područja i sve u dva stupnja tako da se otvore i podgrupe.“
> „Da, ta podjela je u redu. Pitanja koja su sada u bazi su sva testna … sada pripremamo framework. Sve što se radi s pitanjima mora biti
> provedeno i u editoru.“
- **Raspored 24 grupe Kataloga → 8 područja, točno 3 po području** (svaki dan po jedno pitanje iz svakog područja – zalihe ujednačene,
  ~180 pitanja po području); upisano u `content/katalog/e01/gruppen.yaml` (`bereich`), Regio Katalog ga nasljeđuje:
  Geografie 01 · 02 · 05 | Natur & Tiere 04 · 20 · 21 | **Essen & Zuhause** 08 · 09 · 11 | **Sport & Freizeit** 15 · 18 · 19 |
  Kultur & Medien 13 · 14 · 24 | Wissen & Technik 10 · 16 · 22 | Alltag 06 · 07 · 12 | Bunt gemischt 03 · 17 · 23 | Regional = pitanja s rute.
- **Preimenovano** (samo naziv, ključ isti): `essen` „Essen & Trinken“ → **„Essen & Zuhause“**, `sport` „Sport“ → **„Sport & Freizeit“**.
- **Nalaz:** dosad su sva pitanja Kataloga imala `bereich: null` → plan (`npm run plan`) ih je preskakao; u igri su bila samo stara testna
  pitanja (`content/kategorien/`). S rasporedom Katalog ulazi u plan (pitanja `bereit` + `freigabe`) – plan pokreće Kresimir.
- **Editor:** kartica „Područja“ – prijedlog = ovaj raspored (`public/editor.js` `PRIJEDLOG`, isto `scripts/regio-testfragen.mjs`);
  brojač pokazuje **grupe i pitanja po području** (provjera ujednačenih zaliha). Polje `bereich` po pitanju i dalje može nadjačati grupu.
- **Igra – dva stupnja:** nova komponenta `components/BereichBaum.tsx` (područje s trakom, dodir otvara podgrupe):
  - **Duell → Statistik** (puni popis, Abo): teme duela grupirane po području (tema 01–24 → područje iz `katalog_gruppen`); Konto i dalje
    najjača / najslabija tema.
  - **Statistik → Wissen**: područje → grupe Kataloga (grupa iz šifre pitanja `kat_[regio_]eNN_GG_PP_QQ`).
  - `build-data.mjs` dodaje u podatke igre `katalog_gruppen` (grupa → područje iz `gruppen.yaml`); `lib/typen.ts`.
- **Baza:** `20261127170000_sprint37_10_statistik.sql` (ista datoteka – još nije pokrenuta): `wissen.bereiche[].gruppen`; lokalna pitanja
  `route` → `regional`. Lokalno provjereno (Postgres 16).
- Provjereno: `tsc` (web), `texte:pruefen`, `node --check` (editor, build-data). Stare datoteke: `B_App/_tmp/vor_37_10b/`.

**Za Kresimira (uz odj. 9):**
1. `npm run data` u `web/` (ili `npm run dev`) – podaci igre dobivaju raspored grupa (bez toga teme duela stoje nerazvrstane).
2. SQL Editor: `20261127170000_sprint37_10_statistik.sql` → Run (ako je već pokrenut – još jednom).
3. Duell → Statistik (Abo): 9 područja s trakama; dodir otvara teme (▸ → ▾); Konto: dvije teme kao prije.
4. Statistik → Wissen: područja; dodir otvara grupe Kataloga (za stara testna pitanja nema podgrupa).
5. Editor (`npm run editor` u `editor/`) → Područja: svih 24 grupa ima područje; brojač „… gr. / … pit.“.
6. Nazivi „Essen & Zuhause“ i „Sport & Freizeit“ (izbor teme u duelu, statistika).

## 11. 37-10c – Statistik kompakt i Duell na istoj stranici (Kresimir 27. 11. 2026, 11:34)
- Zahtjev: stranicu Statistik složiti niže (posebno mobitel); na mobitelu se podgrupe u statistici po područjima nisu otvarale; statistika
  duela na istoj stranici, a s Duella poveznica na stranicu Statistik.
- **Izvedba:**
  - `BereichBaum.tsx`: umjesto `<details>` gumb sa stanjem (`aria-expanded`) – na iPhoneu se `<summary>` s rešetkom nije otvarao (Duell i Statistik).
  - `Statistik.tsx`: novi odjeljak **Duell** (postojeća statistika duela 37-01: pločice, teme u dva stupnja, protivnici) na dnu stranice
    + 10. pločica „⚔️ Duell“ u pregledu (skok). Tekst `stat2.s_duell`; `stat2.duell_link` više nije potreban (uklonjen).
  - `Duell.tsx`: kartica „Statistik“ otvara stranicu Statistik na odjeljku Duell (`statistikOeffnen("duell")`).
  - `globals.css` (blok „Statistik kompakt“): pločice 3 / 5 stupaca i niže, manji naslovi i razmaci, niži redovi lista i stabla.
- Stare datoteke: `B_App/_tmp/vor_statistik_kompakt/`. `tsc`, `texte:pruefen` ✓.

**Test (mobitel i računalo):**
1. Statistik → Wissen: dodir na područje otvara grupe Kataloga (iPhone!), ponovni dodir zatvara; isto u statistici duela (teme).
2. Pregled: 10 pločica (računalo 5 × 2, mobitel 3 × 3 + „Duell“ preko cijele širine); „Duell“ skače na odjeljak Duell.
3. Duell → kartica „Statistik“ otvara stranicu Statistik na odjeljku Duell; „natrag“.
4. Stranica je vidljivo niža na mobitelu, a ništa nije natrpano.
5. **Tagesbilanz (odluka Kresimira 11:39):** na kraju Tagesbilanza poveznica **„Deine Statistik ›“** (`bilanz.statistik_link`) – otvara
   stranicu Statistik s ligom te vožnje; tijekom vožnje i na početnoj ništa (pravilo 1.7). Test: nakon vožnje, dno Tagesbilanza → Statistik
   (čip lige odabran); gost vidi „Statistik mit Konto“ + Anmelden.


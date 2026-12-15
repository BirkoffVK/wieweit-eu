# 61 — Sprint: Paketi pitanja i trase dana (od 1. 11. 2026) + testni podaci

> **Stanje:** dogovor 4. 12. 2026 (Kresimir) – izvedba **nakon Sprinta 60**. Plan po koracima napraviti prije početka.
> Veza: `Done/59_Sprint_Katalog_u_bazi.md` › 3b; ovdje prelaze bivši koraci 59-05 … 59-08 (rijetkost, odabir, sastavljanje dana u bazi) po novom pravilu.

## Dogovor

- **Paketi pitanja odvojeni od trasa.** Pitanja se slože **jednom** – po 8 za dan, po jedno iz svakog od 8 područja (geografie, natur, essen, sport, kultur,
  wissenschaft, alltag, offen) – i spreme u bazu. ~1.600 pitanja ≈ 200 dana bez ponavljanja; nakon toga se miješaju i dijele ponovno.
- **Trase se generiraju posebno za svaki dan** (Von → cilj, jedan smjer; ~81 kolodvor glavne karte).
- **Igra samo spoji paket pitanja i trasu dana** i prikaže ih.
- **Novi raspored od 1. 11. 2026** (Tag 1 = 1. 11.).
- **Testni podaci:** ~300 igrača koji su vozili zadnjih 30 dana, s ligama, duelima i ostalim; **Kresimirov račun umiješan u sve** (pregled statistika – svi mogući
  i nemogući prikazi).

## Odluke prije izvedbe

- **Bez laganih pitanja iz Lernena u vožnji dana** (Kresimir 4. 12. 2026): ABCD pitanja ne idu u glavnu igru „Fahren“ – svih 8 dnevnih pitanja
  su otvorena pitanja iz Kataloga (rijetkost odgovora = km). Lernen ostaje zaseban modul.

- **Gdje se slaže** (Kresimir 4. 12.): **u bazi + gumb u adminu.** Baza noću sama slaže dane unaprijed; admin ima gumb „Tage erzeugen“ i prikaz dokle plan seže.
  Trase se zasad generiraju skriptom na računalu (karta je još u datotekama, Sprint 57) i jednom učitaju u bazu.
- **Cilj (Kresimir 4. 12.): sve što treba pokrenuti mora se moći pokrenuti iz admina, a svi podaci su u bazi.** Skripte na računalu samo za prvo punjenje.
- **Težina 8 pitanja:** **5 leicht + 2 mittel + 1 schwer** (bivše lokalno pitanje postaje lagano); po jedno iz svakog od 8 područja; najviše jedno iz iste podgrupe;
  najviše jedna kratka lista dnevno. Težina = percentil lakoće (`leichtigkeit`) kao dosad u `katalog.mjs` (4/7 leicht, 2/7 mittel, 1/7 schwer).
- **Trasa:** **700–1000 km** kao dosad (krivudava, preko usputnih gradova), Von → cilj, jedan smjer.

## Stanje sadržaja (4. 12. 2026)

`bereit` 1.186 pitanja (e01): geografie 161 · essen 160 · kultur 152 · natur 151 · wissenschaft 149 · sport 148 · offen 135 · alltag 130.
Teška pitanja gotovo samo u geografie (50), offen (40), natur (39), alltag (38). → **jedan krug ≈ 130 dana bez ponavljanja** (ograničava alltag), ne 200;
nakon kruga pitanja se miješaju i slaže novi krug. Više dana = više `bereit` pitanja (e02, pregled statusa).

**Otkriće:** igra danas uzima dane iz build datoteka (`content/plan` → `data/spiel.json`), ne iz baze → korak 61-04.

## Koraci (mali podsprintovi; SQL i pokretanje – Kresimir)

| Korak | Što | Tko pokreće |
| --- | --- | --- |
| 61-01 | **Paketi pitanja u bazi:** težina po percentilu, rijetkost odgovora (ista formula kao `katalog.mjs`), tablica `tag_pakete` (krug, broj, 8 šifri), funkcija `pakete_erzeugen(spiel)` | SQL, zatim `select pakete_erzeugen('de')` |
| 61-02 | **Trase dana:** skripta `npm run trassen` (od 1. 11. 2026, npr. 400 dana; 700–1000 km; Von ravnomjerno po kolodvorima, ne isti Von unutar 7 dana) → tablica `tag_trassen` | SQL + skripta |
| 61-03 | **Dan u bazi:** `tag_erstellen(spiel, datum)` = trasa dana + sljedeći paket → `daily_offers` / `daily_offer_content` (oblik Sprinta 60, s premosnicom `trassen`), `katalog_objave`; `tage_erzeugen` + noćni posao (30 dana unaprijed) + gumb u adminu; Tag 1 = 1. 11. | SQL, admin deploy |
| 61-03b | **Trase iz admina:** mreža pruga (kolodvori, veze, pravila trase) u bazu; generator trasa kao funkcija na serveru (isti kod kao `trassen.mjs`); gumb „Trassen erzeugen“ u adminu. Skripta ostaje samo za prvo punjenje | SQL, deploy funkcije, admin deploy |
| 61-04 | **Igra čita dane iz baze** (javni dio, bez odgovora) umjesto iz `data/spiel.json`; `content/plan` i `plan.mjs` → arhiva | build + deploy |
| 61-05 | SQL funkcije koje čitaju `public_day.trassen` / `regio_offen` – prepisati na novi oblik | SQL |
| 61-06 | Testni podaci: ~300 igrača, 30 dana, lige, dueli, Erfolgi; Kresimirov račun u svemu | SQL / skripta |
| 61-07 | Pregled statistika s Kresimirom, ispravci | – |

## Stanje izvedbe

- **61-01** ✅ 4. 12. – `select pakete_erzeugen('de')` → **139 paketa** (krug 1).
- **61-02** ✅ 4. 12. – `tag_trassen` + `npm run trassen`: 400 dana (1. 11. 2026 – 5. 12. 2027), 700–984 km, prosjek 748, svaki kolodvor 5–6× Von.
- **61-03** – SQL pokrenut 4. 12. (funkcije, noćni posao `wieweit-tage-erzeugen` 00:10 UTC); admin Generator (Inhalte › Bestand) čeka build + deploy.
- **61-04** (kod 4. 12.): igra učitava dane iz baze (`tageLaden` u `lib/server.ts`, poziva `Spiel.tsx`); `build-data` bez obaveznog plana;
  `content/spiele.yaml` start = 2026-11-01; `plan.mjs`, `supabase-tage.mjs`, `dreieck.mjs`, `objava.mjs`, `content/plan/` → `B_App/_tmp/sprint61_vorher/`;
  `B_App/CLAUDE.md` ažuriran. Redoslijed objave: prvi raspored u bazi → odmah build:alle + Worker deploy (+ admin).
- **61-03 / 61-04** ✅ 4. 12. – stari dani Sprinta 60 obrisani (uz 1 testnu vožnju 3. 12., Kresimirova potvrda), `tage_erzeugen` od 1. 11., igra, Worker i admin objavljeni.
- **61-03b** (kod 4. 12.): mreža u bazi (`netz_orte`, `netz_kanten`, `spiele.start`, `spiele.trasse` – migracija `20261204180000_sprint61_03b_netz.sql`),
  prvo punjenje `npm run supabase:netz` (81 kolodvor, 74 smije biti Von/cilj, 153 veze); generator `web/lib/trassen.ts` (kopira ga `supabase:sync`),
  Edge Function `fahrt` radnja `trassen { spiel, tage }` (samo admin, aal2); admin Generator: gumb „Strecken erzeugen“. `trassen.mjs` → arhiva.
- **61-03c** (kod 4. 12., odluka Kresimira: „admin radi bez chata i bez prčkanja po kodu“): admin Generator preuređen – provjera plana
  (`admin_plan_pruefen`: datumi bez trase, datumi bez dana, dani sa starim brojanjem, doseg plana i trasa) s gumbom uz svaki problem;
  „Spieltage erzeugen“ od–do + „ersetzen“; trase popunjavaju rupe od Taga 1 pa dodaju nove dane (`lib/trassen.ts` `fehlendeDaten`);
  „Tage löschen“ (i vožnje) uz pregled i potvrdu upisom početnog datuma; sve radnje u `admin_protokoll`. Migracija `20261204190000_sprint61_03c_admin_plan.sql`.
  Admin „Heute“: posao koji još nije radio nije smetnja.
- **61-03c / 61-03d** ✅ 4. 12. – admin Generator objavljen; prvi „Fehlende Tage erzeugen“ javio timeout → 61-03d (težina u `katalog_stufen`,
  rijetkost samo po pitanju, admin slaže po 10 dana); nakon toga plan složen iz admina, provjera zelena. **Plan igre radi bez chata i bez skripti.**
- **61-05** (kod 4. 12.): 8 SQL funkcija na novi oblik dana (`20261204210000_sprint61_05_funktionen_neuer_tag.sql`) – pitanja iz `fragen`
  (prije `hin`: prazni tekstovi u moderaciji, Reisen pitanja, statistici/znanju), duljina iz `trasse`. Ostaju bez učinka (nema Regio igara):
  `regio_offen`, Regio grane u `liga_tabelle`, `liga_statistik`, `meine_ligen_heute`, `recht`, `mein_status`, `fortschritt_*` (metrika regio_ligen) –
  čistiti tek kad se te funkcije ionako mijenjaju. Premosnica `trassen` u danu može ostati (mala).
- **61-06** (kod 4. 12.): testni podaci iz admina – **Betrieb › Testdaten** (stanje, obrazac, napredak s „Anhalten“, brisanje).
  Server: `fahrt` radnja `testdaten` (`supabase/functions/fahrt/testdaten.ts`; koraci spieler → tag → ligen → duelle → fortschritt; loeschen),
  simulacija u `web/lib/testdaten.ts` (ista logika kao igra, kopira `supabase:sync`); SQL `20261204220000_sprint61_06_testdaten.sql`
  (`testdaten_spieler`, `testdaten_als_gast`, `admin_testdaten_stand`, `testdaten_aufraeumen`). Admin (Kresimir) po želji u svemu
  (vožnje s oznakom `hin_result.testdaten`, 4 lige, 25 duela, 3 izazova). Statistike se pune okidačima kao kod prave vožnje.
  `testdaten.mjs` i `supabase/testdaten/testdaten_hilfe.sql` → `B_App/_tmp/sprint61_vorher/`.
- **61-06 dopuna** (4. 12., odluka Kresimira: „pitanja su pregledana, Duell-master u bazu, nikakav test“): `npm run supabase:duell` čita
  `content/duell-master/duell_de_GG.json` (81.622 s `claude_1 = ok`; 217 otvorenih vani), id `duell_de_GG_PP_QQ_NNN`, tema = GG, quelle `duell-master`;
  na kraju `duell_fragen_nur_quelle('duell-master')` – stari YAML paketi i testna pitanja neaktivni. Testni dueli samo s pravim pitanjima
  (`testdaten_duell_fragen`, do 400 po temi). Testni dani se pri ponovnom pokretanju dopunjuju do zadanog broja (ne udvostručuju).
- **61-06** ✅ 4. 12. – testni podaci iz admina rade (300 igrača, ~3.800 vožnji, 20 liga, dueli s pravim Duell-master pitanjima); 81.622 duel-pitanja u bazi.
  Ostaje **61-07** (zajednički pregled statistika i ispravci).

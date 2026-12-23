# Sprint 100 – brzina otvaranja: `worker_daten`, `orte_sprache`, Worker bez čekanja

Stanje: **u izvedbi** (23. 12. 2026). Polazište: [NALAZ_2026-12-23_sporo-otvaranje.md](../NALAZ_2026-12-23_sporo-otvaranje.md) (mjerenje druge sesije).
Redoslijed: 100 → 101 → 102 (sva tri diraju put učitavanja). Kresimir builda i testira kad su sva tri gotova.

## Problem
Anonimni igrač ima `statement_timeout = 3s`. Dvije funkcije traju dulje pa ih baza uvijek prekine:

| Funkcija | Traje | Posljedica |
|---|---|---|
| `worker_daten()` | 15,9 s | Worker nema sadržaj; svaki zahtjev čeka ~3,2 s; `/de/reisen/`, kolodvori, `/at/`, `/ir-dach/` → 404; `/` uvijek na `/de/` |
| `orte_sprache()` za KO-EU | > 50 s | nazivi kolodvora na jeziku igrača se ne učitaju (503), prelazak na Europu čeka |

## Podsprintovi

| # | Što | Gdje |
|---|---|---|
| 100-01 | `orte_sprache`: `with j as materialized` – jezik igre se računa jednom, ne za svaki od ~17.700 redaka | SQL |
| 100-02 | `worker_daten` kao gotov rezultat: tablica `worker_daten_snimka` (jedan redak: verzija + JSON); `worker_daten_izracun()` = dosadašnje tijelo (ubrzani dio `orte`: `fl`, `dom`, `sa` materialized); `worker_daten_osvjezi()` računa samo kad se verzija sadržaja (karte.igre.regeln) promijenila; pg_cron svake minute; `worker_daten()` samo čita snimku i vraća i njezinu verziju (`_v`) | SQL |
| 100-03 | Worker: slike (`/erfolge/…`, `/fahrzeuge/…`, `/krajolici/…`) i `/robots.txt` ne čekaju sadržaj; nakon greške novi pokušaj tek za 60 s; zadnji dobar sadržaj pod stalnim ključem u Cache API-ju (poslužuje se dok novi ne stigne); snimka starije verzije se koristi, ali ne sprema pod novu verziju | `worker/src/index.ts`, `inhalt.ts` |
| 100-04 | Igra: nazivi kolodvora na jeziku igrača (`ortsSpracheLaden`) ne zadržavaju prikaz dulje od 1 s; nakon greške sljedeće otvaranje pokuša ponovno (oznaka „učitano“ tek nakon uspjeha) | `web/components/Spiel.tsx`, `web/lib/liga.ts` |
| 100-05 | Provjera: vremena funkcija u bazi (odmah); vremena stranica kao u nalazu (nakon objave) | – |

## Pravila
- Snimku ne puni okidač (pravilo: okidač nikad ne pokreće puni izračun) – zakazani posao, i to samo kad se verzija promijeni.
- `worker_daten_izracun` i `worker_daten_osvjezi` nisu dostupne anonimnom ključu.

## Izvedba (23. 12. 2026)

| # | Što je napravljeno | Provjera |
|---|---|---|
| 100-01 | `Done/20261223200100_sprint100_01_orte_sprache.sql` – izveden | `orte_sprache('IG001-K-KO-EU-L-en','de')`: > 50 s → **0,31 s** |
| 100-02 | `Done/20261223200200_sprint100_02_worker_daten_snimka.sql` – izveden; tablica `worker_daten_snimka`, `worker_daten_izracun()`, `worker_daten_osvjezi(p_sila)`, pg_cron `wieweit-worker-daten` (svake minute); prvo punjenje ručno | rezultat **isti do bajta** kao stara funkcija (md5 `b6cea7bd…`, 17.547.885 znakova); izračun ~6 s (zakazani posao, bez granice od 3 s); `worker_daten()`: 15,9 s → **0,42 s** |
| 100-03 | `worker/src/inhalt.ts`: pauza 60 s nakon greške / 15 s dok je snimka starija; zadnji dobar sadržaj pod `__daten/worker_daten?v=zadnji`; snimka starije verzije se koristi, ali ne sprema pod novu. `worker/src/index.ts`: slike odmah (prije tekstova i sadržaja), `robots.txt` bez sadržaja | typecheck (osim stare strane greške `bilanz.ueber` u `seiten.ts:318`) |
| 100-04 | `web/lib/liga.ts` `ortsSpracheLaden`: „učitano“ tek nakon uspjeha, zahtjev u tijeku dijeljen; `web/components/Spiel.tsx`: nazivi (najviše 1 s) i dani usporedo | typecheck |
| 100-05 | baza izmjerena (gore); stranice – nakon objave (build web + Worker), ista mjerenja kao u nalazu | čeka objavu |

Napomena: snimka je 17,5 MB JSON-a (svi kolodvori svih karata s tekstovima i nazivima na svim jezicima). Worker je učita jednom po verziji
sadržaja. Smanjenje (npr. nazivi po jeziku tek na zahtjev) – poseban posao kasnije.

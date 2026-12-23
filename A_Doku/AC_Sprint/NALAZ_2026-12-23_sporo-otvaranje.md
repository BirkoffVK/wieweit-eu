# Nalaz 23. 12. 2026: igra se sporo otvara (test.wieweit.com, gost)

Samo mjerenje; kod, baza i Worker nisu mijenjani. Popravke unosi sesija u VS Codeu.

## Uzrok
Dvije funkcije u bazi traju dulje od granice za anonimni ključ (`anon`: `statement_timeout = 3s`). Baza ih prekine nakon 3 s (57014).

| Funkcija | Traje | Posljedica |
|---|---|---|
| `worker_daten()` | 15,9 s | Worker nema sadržaj (`inhalt()` prazan), ništa se ne sprema u cache, pa **svaki** zahtjev koji ga čeka ponovno gubi ~3,2 s |
| `orte_sprache()` za KO-EU | > 50 s (prekinuto) | `/daten/orte/IG001-…_de.json` → 503 nakon 3,2 s; prelazak na Europu čeka, nazivi ostaju na jeziku karte |

## Izmjereno
| Što | Vrijeme |
|---|---|
| `/` → 302 | 3,1–3,3 s |
| `/de/` (statično) | 0,1–0,3 s |
| slike vozila, znakova, krajolici | 1,9–3,4 s |
| početna: prvi prikaz pri otvaranju `/` | 3,9 s (od toga 3,3 s preusmjeravanje) |
| prelazak na Europu | ~4,4 s |
| Lernen | ~1,1 s (`lern_version` 0,72 s, pa tek onda paketi 0,58 s) |
| Duell | ~0,25 s |
| odgovor na pitanje (`fahrt`) | 0,86 s (ostali pozivi 0,18–1,0 s) |

## Nije samo sporo, nego i pokvareno (prazan `inhalt()`)
- `/de/reisen/`, `/de/bahnhof/paderborn/`, `/ir-dach/`, `/at/` → 404; `/de/bahnhof/` i `sitemap.xml` gotovo prazni
- `/` vodi na `/de/` i za hr, en-GB i it preglednik

## Popravci, redom
1. **`orte_sprache`**: `with j as (` → `with j as materialized (`. Sada se `igra_jezici` / `igra_jezik_za` računaju za svaki od 17.667 redaka. Izmjereno s tom izmjenom: 39 ms.
2. **`worker_daten`, dio `orte`** (8,7 s): za svaki od 1.906 kolodvora iznova se raspakiraju `felder` svih 52 karata. `fl` i `dom` → `materialized`, a `s` izračunati jednom:
   ```sql
   sa as materialized (
     select s2.id, jsonb_object_agg(sp.id, jsonb_build_array(s2.x, s2.y, fl.a)) as s
       from st s2 join sp on sp.karta = s2.karta
       left join fl on fl.karta = s2.karta and fl.id = s2.id
      group by s2.id
   )
   -- u 'orte':  's', (select sa.s from sa where sa.id = st.id)
   ```
   Izmjereno: 8,7 s → 0,97 s, rezultat isti (md5 jednak).
3. **`worker_daten` ne računati u zahtjevu.** I nakon točke 2 ostatak vjerojatno prelazi 3 s (`karten` 1,6 s, `orteSprachen` 1,0 s, ostalo nije mjereno po dijelovima). Gotov JSON držati u tablici, obnavlja ga zakazani posao kad se promijeni verzija (ne okidač), a `worker_daten` ga samo pročita.
4. **Worker** (`B_App/worker/src/index.ts`, `inhalt.ts`):
   - slike (`BILD`, `KRAJOLIK`) i `/robots.txt` ne trebaju sadržaj → u uvjet `ohneInhalt`
   - nakon neuspjeha ne pokušavati na svakom zahtjevu, nego npr. tek nakon 60 s; zadnji dobar sadržaj čuvati i pod stalnim ključem i poslužiti ga dok se novi ne učita
5. **Igra** (`B_App/web/components/Spiel.tsx`, `ortsSpracheLaden`): prikaz ne treba čekati nazive dulje od npr. 1 s. `ORTE_GELADEN` se upisuje prije uspjeha, pa se nakon greške više ne pokušava (`web/lib/liga.ts`).

## Provjera nakon popravka
`/` i `/fahrzeuge/bus.webp` ispod 0,3 s, `/de/reisen/` i `/ir-dach/` 200, `/daten/orte/IG001-K-KO-EU-L-en_de.json` 200, `/` s `Accept-Language: hr` vodi na hrvatsku igru.

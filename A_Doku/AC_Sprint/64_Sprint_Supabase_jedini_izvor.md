# Sprint 64 – Supabase kao jedini izvor istine (ostatak datoteka iz builda)

> **Stanje:** prijedlog za razgovor (5. 12. 2026). Povod – Kresimir: „Supabase ostaje jedini izvor istine. Ako još nešto nemamo u Supabaseu
> nego čitamo iz pomoćnih datoteka kod builda, treba razmisliti da se i to prebaci. Što je zastarjelo mijenja se i ide u arhivu.“
> Prvi korak napravljen u **63-08** (doc 63): build igre više ne čita Katalog, kategorije, plan dana ni Lernen; admin Bestand čita bazu.

## Što se pri buildu / deployu još čita iz datoteka

| Podatak | Datoteka | Tko čita | Već u bazi? | Prijedlog |
|---|---|---|---|---|
| Izdanja igre (naziv, jezik, zona, dan 1, poddomene) | `content/spiele.yaml` | build igre, Edge (`typen`), editor | da – `public.spiele` (zrcalo) | igra i Edge čitaju `spiele`; datoteka samo za prvo punjenje → arhiva |
| Pravila (vozila, vrijeme, radar, 1000 km, 8 pitanja) | `content/regeln.yaml` | build igre → `spiel.json`; Edge preko `supabase:sync` (`SPIELDATEN`) | ne | nova tablica `spiel_regeln` (jsonb po igri), uređivanje u adminu (Betrieb › Regeln); Edge čita bazu umjesto kopije |
| Mreža (stanice, veze) | `content/routen/orte.yaml`, `netz_de.yaml` | build igre, Edge (`SPIELDATEN`), Worker | da – `netz_orte`, `netz_kanten` (61-03b) | build / Worker čitaju bazu; YAML samo za uvoz nove karte |
| Tekst po gradu | `content/routen/texte_de.yaml` | build igre | ne | tablica `stanica_texte` (šifra stanice × jezik) – prijevod kroz Übersetzung |
| Slike i činjenice kolodvora | `content/routen/bahnhof_medien.yaml` | Worker | djelomično (Sprint 16) | provjeriti; sve u bazu, Worker čita bazu |
| Grupa → područje | `content/katalog/e01/gruppen.yaml` | build igre (statistika) | da – `katalog_gruppen` | čitati iz baze |
| Karta (obrisi zemlje), manja mjesta, polja (Voronoi) | `web/data/karte_*.json`, `orte_klein.json` | build igre, Edge (površine polja) | ne | geometrija = **statična datoteka** (kao slika), ali se računa iz mreže u bazi; površine polja u bazu (`netz_orte.km2`) |
| Tekstovi sučelja (49 jezika) | `web/texte/*.json`, `web/texte-admin/*.json` | build igre i admina | ne | zasebna odluka: ostaju u gitu (dio koda) ili baza + prijevod iz admina |
| Izvori sadržaja | `content/katalog/`, `duell-master/`, `lernen/`, `erfolge.yaml`, `sponsoren.yaml` | samo skripte prvog punjenja | da | nakon punjenja uređivanje samo u adminu; datoteke → arhiva (odluka: kada) |

## Otvorena pitanja za Kresimira

1. Redoslijed: najprije pravila + mreža (Edge prestaje ovisiti o `supabase:sync`), zatim tekstovi stanica i Worker?
2. Geometrija karte – ostaje statična datoteka (prijedlog) ili i ona u bazu?
3. Tekstovi sučelja – ostaju u gitu ili u bazu?
4. Izvorne datoteke sadržaja (Katalog, duell-master, Lernen) – u arhivu odmah ili nakon prvog punjenja HR / druge karte?

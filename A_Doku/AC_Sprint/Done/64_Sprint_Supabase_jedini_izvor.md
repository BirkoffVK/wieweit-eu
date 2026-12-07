# Sprint 64 – Supabase kao jedini izvor istine (ostatak datoteka iz builda)

> **Stanje:** prijedlog za razgovor (5. 12. 2026). Povod – Kresimir: „Supabase ostaje jedini izvor istine. Ako još nešto nemamo u Supabaseu
> nego čitamo iz pomoćnih datoteka kod builda, treba razmisliti da se i to prebaci. Što je zastarjelo mijenja se i ide u arhivu.“
> Prvi korak napravljen u **63-08** (doc 63): build igre više ne čita Katalog, kategorije, plan dana ni Lernen; admin Bestand čita bazu.

## Dogovor (Kresimir 5. 12. 2026)

Redoslijed prihvaćen: **64-01** pravila → **64-02** mreža, polja, grupe → **64-03** tekstovi stanica → **64-04** slike kolodvora.
Obrisi karte i tekstovi sučelja ostaju datoteke. Glavno: jedan izvor istine i da Kresimir zna gdje je –
karta: `A_Doku/AA_Strategija/wie-weit-izvor-istine.md` (ažurira se sa svakim korakom).

- **64-00** ✅ (5. 12.): arhivirano `orte_at`, `orte_ch`, `orte_regio`, `de_*.yaml`, `web/data/supabase-tage.json`, `trassen-de.json`;
  čitanje uklonjeno iz `spiele.mjs`, `build-data.mjs` i pripreme Workera (provjereno: build 81 stanica / 81 polje, Worker 81 stanica s medijima).
  Napisana karta izvora istine.
- **64-01a** ✅ (5. 12., izvedeno: SQL, Edge, admin, igra + Worker bez grešaka): pravila igre u bazu. `20261206090000_sprint64_01a_regeln.sql`: tablica `spiel_regeln` (jsonb po igri, napunjena
  vrijednostima iz `regeln.yaml`), `spiel_regeln_lesen` (javno), `admin_regeln`, `admin_regeln_speichern` (granice, poredak vozila,
  dnevnik staro → novo). Edge `fahrt` čita pravila iz baze na početku zahtjeva (60 s cache); `supabase:sync` ih više ne kopira.
  Build igre čita bazu (bez veze: pravila iz zadnjeg builda uz upozorenje). Admin: **Betrieb › Regeln** – kartica „Pravila igre“
  (brojke, vozila, raketa, povijest promjena). `regeln.yaml` → `_arhiva/content/`.
  Redoslijed: **SQL → Edge deploy → admin deploy → build igre**. Otvoreno (64-01b, po potrebi): igra učitava pravila iz baze i pri
  pokretanju, da prikaz ne čeka build.
- **64-02a/b** ✅ (5. 12., izvedeno): mreža, igre i grupe iz baze. `20261206100000_sprint64_02a_netz_spiele.sql`: `netz_orte` + `land`, `einwohner_tsd`,
  `wikipedia`, `reihenfolge` (redoslijed iz `orte.yaml` – o njemu ovise boje polja); `spiele` + `kurz`, `einstieg`, `domain`;
  `spiel_daten_lesen()` (javno, jedan poziv: igre, mreža, grupe Kataloga, pravila). Build igre čita samo bazu (kopija odgovora u
  `data/baza-stand.json` za build bez veze); više ne čita `spiele.yaml`, `orte.yaml`, `netz_de.yaml`, `gruppen.yaml`.
  Worker uzima saveznu zemlju / Wikipediju iz builda (`orte_info` u `data/spiele/<igra>.json`), ne iz `orte.yaml`.
  Edge dobiva mrežu i površine polja kao dosad preko `supabase:sync` – ali sada izvedene iz baze. Polja ostaju izračun builda
  (mreža iz baze + statični obrisi karte). Provjereno lokalno: `data/spiele/de.json`, `spiel.json` i Worker `daten.json` identični prijašnjima.
  `supabase:netz` dopunjen (novi stupci) – služi samo za prvo punjenje nove karte.
- **64-02c** ✅ (5. 12., izvedeno; Kresimir: „cilj je imati sve što app koristi u adminu, da ne moram ići u SQL niti s tobom raspravljati“):
  `20261206110000_sprint64_02c_admin_netz.sql` – `admin_netz`, `admin_netz_ort_speichern`, `admin_netz_kante_speichern`, `admin_spiel_speichern`
  (provjera + dnevnik). Admin **Inhalte › Netz**: postavke igre (naziv, kratki naziv, jezik, zona, poddomena, raspon trase dana; dan 1 samo
  prikaz – o njemu ovisi broj svakog dana), popis kolodvora s pretragom, uređivanje i novi kolodvor, veze po kolodvoru (km, nova veza s
  prijedlogom zračne udaljenosti, uklanjanje). `orte.yaml` i `netz_de.yaml` → `_arhiva/content/routen/`; `spiele.yaml` označen „nije izvor istine“
  (čita ga još samo editor i skripte prvog punjenja – odluka u Sprintu 46). Redoslijed: SQL 64-02a → SQL 64-02c → admin deploy → build igre → Worker.
- **64-03a** ✅ (5. 12., SQL izveden): tekstovi gradova u bazu. `20261206120000_sprint64_03a_netz_texte.sql`: `netz_texte` (kolodvor × jezik, `qa` mensch/ki;
  81 tekst iz `texte_de.yaml`), `spiel_daten_lesen` + `texte` (jezik igre), `admin_netz` + `texte`, `admin_netz_text_speichern`. Build igre čita
  tekstove iz baze (Worker preko builda). Admin Inhalte › Netz → kolodvor: „Tekst u igri“ po jeziku (izvor = jezik igre). Provjereno lokalno:
  `data/spiele/de.json` identičan. `texte_de.yaml` (252 mjesta, uklj. bivše Regio) → `_arhiva/content/routen/`.
- **64-03b** ✅ (5. 12., SQL izveden; Kresimir: „sav sadržaj koji prikazujemo korisniku mora moći biti na jeziku koji igrač želi … ako prijevodi nisu baš uvijek
  top, to će nam oprostiti, ako sve drugo može jasno pročitati“; pozdrav ostaje izvoran): nazivi kolodvora po jeziku.
  `20261206130000_sprint64_03b_namen_sprachen.sql`: `netz_orte.wikidata` (81 Q-broj, provjereno preko de.wikipedia), `netz_texte.name`
  (egzonim; null = izvorni naziv), `admin_netz_namen_speichern`; `spiel_daten_lesen` + `texte_i18n`. Admin Inhalte › Netz: kartica
  „Nazivi kolodvora po jeziku“ (jezici = ciljevi Übersetzunga; „Prijedlog iz Wikidate“ – samo naziv koji se razlikuje od njemačkog, bez
  zagrada; srpski latinicom `sr-el`), kod kolodvora polje Wikidata i naziv po jeziku; pozdrav na drugim jezicima samo prikaz (izvoran).
  Proba pravila: hr 4, en 7, it 28, pl 26, sr 3, el 80 naziva.
- **64-03c** ✅ (5. 12., SQL izveden): rečenice kolodvora kroz **Übersetzung › Batch** (nova vrsta „Tekstovi kolodvora“, šifra `N:<igra>:<kolodvor>`).
  `20261206140000_sprint64_03c_netz_uebersetzen.sql`: `admin_netz_offen` (izvor = jezik igre + hr/en; popis naziva ciljnog jezika iz 64-03b),
  `admin_netz_uebersetzung_speichern` (qa = ki; ljudski tekst se ne prepisuje; naziv ostaje), `admin_uebersetzen_stand` + `netz`.
  Prompt (`netzPromptBauen`): isti ton, nazivi mjesta točno iz popisa NAMES, lokalne riječi (Kölsch, „Moin moin“) ostaju, bez „Start/Ziel“.
  Pozdrav se ne prevodi. Provjera pri povratu = ista kao Katalog (`pruefen`).
- **64-03d** (5. 12.): prikaz na jeziku igrača, bez SQL-a. Build igre slaže `public/daten/orte/<igra>_<jezik>.json` (naziv `n`, rečenica `t`)
  iz `texte_i18n`. **Igra** (`lib/liga.ts` `ortsSpracheLaden`, poziv u `Spiel.tsx` uz `spracheBereit`): pri pokretanju za jezik sučelja učita
  datoteku i zamijeni naziv u objektima stanica (ST dijeli iste objekte → karta, „Heute ab“, Tagesbilanz, Teilen, Fahrtenbuch …) i rečenicu
  u oblačiću. **Worker** (`src/orteSprache.ts`, `vorbereiten.mjs` → `daten.orteSprachen`): polja `n` / `tx` postaju getteri po jeziku zahtjeva
  (kolačić `wieweit_ui`) – stranice kolodvora, Reisen. Bez prijevoda izvorni naziv / tekst; pozdrav izvoran. Lernen (ciljni jezik njemački)
  namjerno zadržava njemačke nazive (`ORT_NAME`).
- **64-04a** (5. 12.): slike i činjenice kolodvora u bazu i Storage. `20261206150000_sprint64_04a_bahnhof_medien.sql`: `netz_orte` + `einwohner`,
  `einwohner_stand`, `hoehe_m` (činjenice kao **brojevi** – dosad tekst „263.703 Einwohner“; rečenicu slaže tekst sučelja `bahnhof.einwohner` /
  `bahnhof.hoehe`, dodan u 33 osnovna jezika → odmah na svim jezicima, bez KI-ja) + `bild_datei`, `bild_autor`, `bild_lizenz`, `bild_lizenz_url`,
  `bild_seite`, `bild_freigabe`; bucket `bahnhof` (javan, upload samo admin, 2 MB); `spiel_daten_lesen`, `admin_netz`, `admin_netz_ort_speichern`
  dopunjeni. Jednokratno `npm run supabase:bahnhof` (web/) šalje 81 sliku iz `web/public/bahnhof/` u Storage. Build → `orte_info` → Worker
  (`vorbereiten.mjs`: slika = javni URL Storagea, `bahnhof.ts`: činjenice iz brojeva, og:image prihvaća puni URL). Admin Netz → kolodvor:
  stanovnici, stanje, visina, slika (pregled, nova slika, autor, licenca, Commons, odobrenje). Provjereno lokalno: Worker dobiva istih 81 kolodvora.
  `bahnhof_medien.yaml` → arhiva. **`web/public/bahnhof/` (51 MB) ide u arhivu nakon `supabase:bahnhof`.**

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

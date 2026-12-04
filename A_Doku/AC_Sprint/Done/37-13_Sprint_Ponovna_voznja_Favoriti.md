# 37-13 — Sprint: ponovna vožnja i favoriti (ostatak usporedbe s Dokleom)

> **Stanje:** odluka Kresimira 27. 11. 2026 (12:35) i **izvedeno isti dan** (Claude) – čeka SQL i test (odj. 4).
> Prethodi: 37-12 odj. 5 (nalaz: logika „nur zum Spaß“ postoji, ali igrač je ne može pokrenuti – samo Testmodus).

## 1. Odluke Kresimira 27. 11. 2026 (12:35)
- „Može, riješi te točke 1–3“: **ponovna vožnja danas**, **vožnja starijih dana iz Fahrtenbucha**, **favoriti dana**.
- **Tjedni izazov: ne treba.** „Dokle je shvatio da igra traje prekratko i pokušava zadržati korisnike – to je ok, ali mi imamo duele.“
- **Avatari:** „vidjet ćemo“ (kasnije).

## 2. Što igrač dobiva
1. **„Nochmal fahren – nur zum Spaß“** na kraju Tagesbilanza: ista ruta danas još jednom, bez zapisa (ne ulazi u lige, rijetkost ni
   statistiku). Na početnoj stoji postojeća napomena „Heute schon gefahren – jetzt nur zum Spaß“.
2. **„Diesen Tag fahren – nur zum Spaß“** u Fahrtenbuchu:
   - uz otvorenu stariju vožnju (ponovno) i na **danima bez vožnje** (propušteni dan – prazni prošli dani su sada dodirljivi, iscrtkani);
   - samo gdje je dan otvoren: **jučer za sve, stariji dani uz Abo / probu** (isto pravilo kao detalji Fahrtenbucha);
   - druga liga (Regio) se učita sama i otvori taj dan; na početnoj „Nur zum Spaß – offiziell zählt nur heute“ + **„Zurück zu heute“**;
     isti gumb je i na kraju Tagesbilanza tog dana.
3. **Favoriti:** zvjezdica ☆/★ u otvorenom danu Fahrtenbucha; iznad kalendara red „★ Favoriten“ (dodir otvara dan); u kalendaru mala ★.
   Po ligi; spremljeno na serveru (vrijedi na svim uređajima), najviše 500.

## 3. Izvedba (Claude, 27. 11. 2026)
- **Baza:** `supabase/migrations/Done/20261127200000_sprint37_13_favoriten.sql` – tablica `fahrt_favoriten` (RLS bez politika), funkcije
  `meine_favoriten()` i `favorit_setzen(p_spiel, p_d, p_an)` (samo vlastito, ne budući dan). Lokalno: dvaput pokrenuto, dodaj / ukloni,
  izravan pristup tablici i anon odbijeni.
- **Igra:** `spiel/allgemein.ts` (`TAG_EVENT`, `tagFahren`, `tagFuerDatum`, `tagWunschNehmen`), `Spiel.tsx` (prijelaz na dan; dan za ligu
  koja se tek učitava), `Tagesbilanz.tsx` (Nochmal fahren, Zurück zu heute), `Partie.tsx` (Zurück zu heute na početnoj drugog dana),
  `Fahrtenbuch.tsx` (gumb za vožnju, prazni dani, favoriti), `Fahrgast.tsx` (liga u Fahrtenbuch), `lib/server.ts`, `globals.css`, tekstovi
  (`bilanz.nochmal`, `spiel.zu_heute`, `fahrtenbuch.tag_fahren`, `fahrtenbuch.favorit*`). Stare datoteke: `B_App/_tmp/vor_37_13/`.
  `tsc`, `texte:pruefen` ✓. Igra nije pokretana.
- **Nalaz (postojeće, nije mijenjano):** adresa `?tag=N` otvara bilo koji dan iz podataka igre, i budući – bez zapisa, ali sadržaj budućih
  dana je vidljiv. Zatvoriti prije objave (Sprint 36: npr. `?tag` samo uz Testmodus, a u igri samo dani ≤ danas).

## 4. Za Kresimira (test)
1. SQL Editor: `20261127200000_sprint37_13_favoriten.sql` → Run.
2. Nakon današnje vožnje: dno Tagesbilanza → „Nochmal fahren – nur zum Spaß“ → početna s napomenom; vožnja bez zapisa (lige / statistika
   nepromijenjeni); nakon osvježavanja stranice opet službeni rezultat.
3. Fahrtenbuch: jučer (bez Aboa) i stariji dan (Abo / proba) → „Diesen Tag fahren“ → igra na tom danu, „Nur zum Spaß … · Zurück zu heute“;
   na kraju Tagesbilanza „Zurück zu heute“. Stariji dan bez Aboa: gumba nema.
4. Propušteni dan (bez vožnje, iscrtkan) → dodir → „Diesen Tag fahren“.
5. Regio liga u Fahrtenbuchu (gumb lige) → stariji dan → igra prijeđe u tu ligu na taj dan.
6. Favoriti: ☆ → ★ u danu, red „★ Favoriten“ iznad kalendara, ★ u kalendaru; drugi uređaj / osvježavanje – ostaje; ponovni dodir uklanja.
7. Mobitel i računalo, svijetla i tamna tema.

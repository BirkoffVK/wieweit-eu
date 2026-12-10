# 77-06 – Raspored (dan igre) i vožnja; funkcije u bazi

Dio Sprinta 77. Tek **igra** spaja datum, rutu i paket. Stare vožnje se ne mijenjaju.

## Raspored = `daily_offers` (O2: fizički naziv ostaje)

```text
daily_offers  id · igra → igre (umjesto country) · game_date · day_no · ruta → rute · paket → pakete
              · stations (start, cilj – iz rute) · public_day · status · plan_version · rules_version …
              jedinstveno (igra, game_date) i (igra, day_no)
daily_offer_content  full_day (puni oblik: ruta + pitanja s odgovorima na jeziku igre) – kao danas
```

- `day_no` = `igre.prvi_dan_nr` + (datum − prvi datum u rasporedu igre) – O6; nema zasebne postavke „Dan 1“ ni prenumeriranja ruta.
- **Jedan redak po igri i datumu.** `public_day` / `full_day` slažu se iz rute + paketa na jeziku igre (`tag_fragen_bauen(paket, jezik)`).
- Promjena rute ili paketa za dan = novi `public_day` / `full_day` tog dana; odigrane vožnje imaju svoju rutu i paket (niže).
- **Briše se:** `daily_offer_gruppe`, `daily_offer_gruppe_content`, `tag_gruppe_waehlen`, `tage_gruppe`, `tage_gruppe_zg`, `tag_gruppe_erstellen`,
  `tag_gruppe_speichern`, `admin_tage_gruppe_erzeugen`, `haupt_zielgruppe`, `zielgruppe_waehlen`, `zielgruppe_merken`, `spieler_zielgruppe` …
  te stare tablice `spiele`, `zielgruppen`, `spiel_zielgruppen`.

## Vožnja (`journeys`)

- Novi stupci: `igra`, `ruta`, `paket`, `jezik` (iz igre u trenutku vožnje); `zielgruppe` se briše.
- Rezultat (`hin_result`, `rueck_result`: km, postotak, bodovi, vozilo, krajnja postaja) i **rijetkost odgovora** zapisuju se kad je vožnja gotova
  i ne mijenjaju se kasnijim preračunom statistike.
- `journey_answers` ostaje: šifra pitanja, upis, prepoznavanje, vrijeme.
- Jedna službena vožnja po `(owner_id, daily_offer_id)` = po igraču, igri i danu (kao danas).

## Ostale funkcije (139 čita dan, igru ili skupinu – popis 10. 12.)

Skupine:
1. **Vožnja i dan:** `tag_erstellen`, `complete_hin`, `complete_rueck`, `fahrt_punkte`, `kandidat_*`, `recalc_*`, `apply_recalc`, `details_loeschen` …
2. **Statistika i ljestvice:** `statistik_*`, `liga_*`, `meine_*`, `reisen_*`, `bahnhof_*`, `fortschritt_*`, `wissen_*`, `antwort_zaehler_fahrt`, `zaehler_neu_aus_fahrten`.
3. **Duel:** po jeziku igre (O4): `duelle.zielgruppe` → `jezik`, `duell_suchen`, `duell_frei`, `duell_runde_vorbereiten`, `duell_skupina_laden`, `duell_zielgruppe_pruefen`.
4. **Admin:** `admin_plan_*`, `admin_trassen_liste`, `admin_tage_*`, `admin_izdanja_pregled`, `admin_zielgruppe*`, `admin_spiel_*`, `admin_statistik_spiele`, `admin_heute` …
5. **Sponzori, partneri, lige:** `sponsoren`, `partner_*`, `ligen.spiel` → `igra`.

Svaka skupina = zaseban SQL (77-06a … 77-06e). Pravilo: funkcija prima **šifru igre**; karta i jezik čitaju se iz `igre`.
Noćni posao slaganja dana (`wieweit-tage-erzeugen`) slaže dane **po igri** iz rasporeda; ostaje pauziran do 77-10.

## Izvedeno 10. 12. 2026 ✅

- **06a** `Done/20261210220000_sprint77_06a_raspored_voznja.sql`: `daily_offers.country` → **`igra`** (+ `ruta`, `paket`, NOT NULL, veze);
  `journeys` + `igra`, `ruta`, `paket`, `jezik` (bez `zielgruppe`); veze sa `spiele` na `igre` (lige, duel, sponzori, pravila);
  `spiel_regeln` za sve 4 igre; pomoćne: `standard_spiel`, `standard_zone`, `spiel_zone`, `spiel_haupt` (= igra), `spiel_sprache` (= jezik igre),
  nova `spiel_karta`; raspored: `upsert_day`, **`raspored_tag(igra, datum, ruta, paket)`**, `raspored_brojevi` (redni broj = `prvi_dan_nr` +
  dani od prvog datuma, pomak kad se upiše raniji dan), `raspored_naechste_ruta` / `raspored_naechstes_paket` (kružno po šifri),
  `tage_erzeugen(igra, od, do)`, admin `admin_raspored_anwenden`, `admin_raspored_tag`, `admin_raspored`; `complete_hin` sprema igru, rutu,
  paket, jezik; `tag_erstellen` obrisan; cron `wieweit-tage-erzeugen` → po aktivnim igrama (pauziran). 68 funkcija: `country` → `igra` mehanički.
- **06b** `Done/20261210230000_sprint77_06b_mreza_karta.sql`: `karte.jezik` (izvorni jezik karte); admin Mreža (8 funkcija, `p_spiel` = šifra karte;
  `admin_netz` vraća `karta` s popisom igara); polja kolodvora preko `spiel_karta`; **`spiel_daten_lesen`**: `igre` + `netz`/`texte`/`texte_i18n` po karti.
- **06c–e** `Done/20261210240000_sprint77_06cde_igra_duel_brisanje.sql`: `profiles.igra` + `igra_setzen(igra)` (Fahrgast); duel po jeziku
  (`duelle.jezik`, `gruppen_duelle.jezik`, `duell_quelle_jezik`, `spieler_duell_jezik`, 9 funkcija duela); 23 funkcije sa `spiele` na `igre`
  (admin popisi, partneri, statistika, fortschritt, `recht`/`mein_status` bez premium i Regija, `meine_spiele`, `anzeige_sprache`, `reisen_fragen`,
  `admin_antworten_tag`, `admin_bestand`, `admin_izdanja_pregled`); katalog (`admin_ed_entfernen`, `katalog_kat_id_umschreiben`) na `pakete`;
  **obrisano**: 26 funkcija (stari plan, skupine igrača, Regio), tablice `spiele`, `spiel_zielgruppen`, `tag_trassen`, `tag_pakete`,
  `daily_offer_gruppe(_content)`, `bahnhof_land`, `profiles.zielgruppe`, `sponsor_buchungen.zielgruppe`.
- **06f** `Done/20261210250000_sprint77_06f_ostaci.sql`: `fs_alle_fahrten`, `fs_fahrten_fenster`, `liga_tabelle` bez Regija; `sponsoren` bez skupine; `admin_frage` bez skupina dana.
- Provjera: nijedna funkcija ne čita `spiele`, `country`, stare tablice; `zielgruppen` ostaje kao popis **izvora** kataloga.
  Test (poništen): ruta + paketi + `tage_erzeugen('IG002…', 10.–12. 12.)` + raniji dan 9. 12. → dani 2595–2598, rute i paketi redom, 8 pitanja na hrvatskom.
- Otvoreno za kasnije: tekstovi duela de-AT / de-CH spremljeni su s jezikom `de` – prikaz za igrača s jezikom `at` / `ch` (kad te igre budu aktivne) treba `duell_inhalt` preko izvora.
  `admin_antworten_tag` ima zastarjelu zadanu vrijednost `p_spiel = 'de'` (poziv iz admina uvijek šalje igru).

## Gotovo kad

- Nijedna funkcija ne čita `spiele`, `zielgruppen`, `country`, `daily_offer_gruppe`.
- Testni dan za IG002 (ručno, SQL) → `public_day` s rutom HR i pitanjima na hrvatskom; vožnja sprema igru, rutu i paket.

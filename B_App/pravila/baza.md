# Sadržaj bez builda i rad na bazi

Preseljeno doslovno iz `B_App/CLAUDE.md` 22. 12. 2026. Noviji datum vrijedi ispred starijeg.

## Sadržaj bez builda (Sprint 78-00, 10. 12. 2026) – vrijedi ispred starijih odlomaka niže

**Sav sadržaj je u bazi (Supabase) i uređuje se u adminu; build i deploy samo za promjenu KODA.** U gitu su samo kod i alati.
- Igra: podaci igre, obris karte, nazivi kolodvora po jeziku, zavičaj – iz Workera `/daten/*` (`igre.json`, `igra/<igra>.json`,
  `karta/<KARTA>.json`, `orte/<igra>_<jezik>.json`, `heimat/<LAND>.json`, `texte/<jezik>.json`, `verzija.json`); `lib/liga.ts` drži kopiju na
  uređaju po verziji. Nema `web/data/`, `public/daten/`, `build-data.mjs`, `npm run data`.
- Worker: stranice (Reisen, kolodvori, Erfolgi, sitemap, ljuska igre za svaku aktivnu kartu) iz `worker_daten()` (`src/inhalt.ts`); `daten.json`
  nosi samo CSS. Slike Erfolga i vozila: Storage `erfolge` / `fahrzeuge`, Worker ih poslužuje na `/erfolge/<ikona>.webp`, `/fahrzeuge/<id>.webp`.
- Edge `fahrt`: mreža i polja iz `karta_geometrie` (admin › Netz › „Objavi mrežu“), zavičaj i zabranjene riječi iz baze.
- Tekstovi: baza `ui_texte`; u repozitoriju samo `web/texte/de-DE.json` i `web/texte-admin/de-DE.json` (ugrađena rezerva + novi ključevi;
  build ih registrira i osvježava iz baze). Novi tekst admina: ključ u `texte-admin/de-DE.json` + upis u `ui_texte` (de/en/hr).
- Promjene `inhalt_verzija` (okidači na tablicama sadržaja) prazne predmemoriju Workera i kopiju igre; igrač vidi promjenu za ≤ 60 s.
- Zavičaj nove zemlje: `python tools/orte_plz.py <LAND>` → SQL u `supabase/migrations/` → izvesti.
- Stari kod, YAML, generirani podaci: `B_App/_arhiva/kod_2026-12-10/`; veliki izvozi (duel/katalog ed_01, slike, stari podaci): `../_arhiva/` (nije u gitu).
- Popis i stanje: `../A_Doku/AC_Sprint/Done/Sprint-78/78-00_Sadrzaj_bez_builda_popis.md`.

## Rad na bazi dok igrači igraju (Sprint 98, Kresimir 17. 12. 2026)

Nova izdanja i sadržaj pripremaju se uz igru u tijeku. Instanca ima ≈ 1 GB RAM-a (shared_buffers 256 MB) uz bazu od 4,5+ GB: puni prolaz
kroz veliku tablicu ide s diska i istiskuje iz memorije podatke igrača. Prostor je jeftin, procesor i memorija nisu.
- **Uvijek po izvoru (i izdanju), nikad cijela tablica** – u funkcijama, preračunima, brojanjima i skriptama. Filtar mora pogoditi indeks
  ili particiju prozora (`zielgruppe`, `edition`). Primjer: `katalog_stufen_aktualisieren(izvor, izdanje)`; cijela verzija bez argumenata samo
  iznimno.
- **Nikad `VACUUM FULL` dok igra radi** (zaključa cijelu tablicu i za čitanje – 44 s na `katalog_antworten_text`). Nakon velikih upisa
  `VACUUM (ANALYZE)`; FULL samo uz dogovor s Kresimirom, noću.
- **Veliki UPDATE / INSERT po izvoru i u obrocima** (≤ 1 MB SQL-a po zahtjevu), ne jedna naredba preko svih izvora.
- **Teške admin funkcije s `pg_advisory_xact_lock`** (dvije iste se ne vrte istodobno); igrači nikad ne čekaju na takvo zaključavanje.
- Nova ili promijenjena funkcija nad velikim tablicama: prije predaje `EXPLAIN (ANALYZE)` za jedan izvor; ako se pojavi milijunski međurezultat
  ili sort na disk, prepisati redoslijed spoja. Potrošnja: `extensions.pg_stat_statements` (samo čitanje).
- **Stranica admina pri otvaranju ne broji** (Sprint 107): brojke su iz snimke `admin_stanje` (vrste `izvor`, `weiche`, `pitanja`), uz njih piše starost,
  a gumb broji dio po dio (izvor × jezik). Ima li sadržaja uopće pita se s `exists` preko indeksa.
- Plan i mjerenja: `../A_Doku/AC_Sprint/Sprint-98/98_Sprint_Zdravlje_baze_admin_funkcije.md`.

## Pravila

- **Ne kopirati Dokle:** ni izgled, ni fontove, ni tekstove, ni nazive vozila. Preuzimamo samo mehaniku.
- Sadržaj se mijenja u YAML datotekama, ne u kodu.
- Skripte nikad ne pregaze ručno uređenu kategoriju: ako datoteka postoji, pišu `<id>.neu.yaml`.
  Usporedi u VS Codeu, prenesi što želiš, pa `.neu.yaml` obriši.
- Wikidata je CC0; pregledi s Wikimedia API-ja šalju User-Agent `wieweit-dev/0.1 (https://wieweit.com)`.
- Nikakvi osobni podaci igrača u repozitoriju.
- Bez tuđih marki i logotipa u igri (vozila neutralna, npr. Schnellzug, ne ICE); marka samo kao označeni sponzor.
- SEO od prvog deploya: server-renderiran HTML, title/description/canonical, OpenGraph, schema.org JSON-LD,
  sitemap, robots, hreflang de-DE/de-AT/de-CH (detalji u sažetku, poglavlje 5).

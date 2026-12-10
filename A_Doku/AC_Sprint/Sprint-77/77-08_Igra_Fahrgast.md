# 77-08 – Igra: izbor igre u Fahrgastu

Dio Sprinta 77. Kresimir 10. 12.: igra je ono što se bira u Fahrgastu; sve ostalo čita njezine postavke.

## Fahrgast (`web/components/Fahrgast.tsx`)

- Izbornik **„Igra“** (umjesto „jezik pitanja“ / ciljne skupine): popis aktivnih igara (`igre_aktivne()`), naziv + karta + jezik
  (npr. „Hrvatska · hrvatski“). Izbor se sprema u profil (`profiles.igra`, prijavljeni) ili na uređaj (gost).
- Jezik sučelja ostaje zaseban izbor (ne mijenja igru).

## Prvi dolazak (bez izbora)

`igra_fuer_geraet(jezici uređaja)`: `de-AT` → jezik `at`, `de-CH` → `ch`, `hr-HR` → `hr` … → prva aktivna igra s tim jezikom
(ako ih je više: igra čija karta = država uređaja, npr. `hr-DE` → `IG004-K-DE-L-hr` kad bude aktivna). Jezik koji ne nudimo → `IG003-K-GB-L-en`.

## Igra (`web/components/Spiel.tsx`, `web/lib/server.ts`, `web/lib/liga.ts`)

- `daten.spiel` → `daten.igra` (karta, jezik, naziv, Dan 1 iz `igra_laden`).
- Dani: `daily_offers` po igri – **bez** spajanja s pitanjima skupine (`tage_gruppe_zg`), bez `ohne_gruppe`, bez prijevoda pitanja (`fragen_texte`).
- Karta: obris `web/data/karte_<karta>.json` po šifri karte (DE, HR, GB).
- Putanje `/de/`, `/hr/`, `/gb/` (O3): **adresa uvijek nosi kartu izabrane igre** (igra na karti HR → `/hr/`); promjena igre u Fahrgastu
  mijenja i adresu. Ulaz bez izbora – prva aktivna igra te karte.
- Sve kombinacije moraju raditi: karta (iz igre), jezik pitanja (iz igre) i jezik sučelja (zaseban izbor) – npr. karta DE + pitanja hr + sučelje en.
- Prikaz dana: „Dan 2595“ – redni broj iz `day_no` (O6).
- Zahtjevi prema Edgeu nose `igra`.

## Izvedeno 10. 12. 2026 ✅ (kod; `tsc` prolazi; čeka zajednički deploy)

Nalaz: igra je već imala izbor igre – **„liga“** (lib/liga.ts, „Meine Spiele“ u Fahrgastu, do 3 igre, zastavice u zaglavlju, putanja `/de/` `/hr/` `/gb/`).
Build (77-07) sada daje lige po **šifri igre**, pa je liga = igra. Izvedeno:
- `lib/server.ts`: obrisana skupina igrača (`inhaltGruppeLaden`, `zielgruppe_waehlen`, `zielgruppe_merken`, `tage_gruppe_zg`, `zielgruppenLaden`,
  prijevod pitanja `fragen_texte`); **dani po `daily_offers.igra`**, interni broj dana od prvog datuma u rasporedu (`D.spiel.start` = prvi `game_date`),
  **`tagAnzeige(n)`** = broj iz rasporeda (2595 …); zahtjevi prema Edgeu nose `igra` (+ `sprache` = jezik igre); `igraMerken(igra)` → `igra_setzen`
  (prijavljeni; baza po njoj bira jezik duela); nazivi tema duela po **izvoru igre** (`gruppen_namen` za `quelle`); sponzori `sponsoren(p_spiel)`;
  vožnje igrača čitaju `journeys.igra`.
- `components/Spiel.tsx`: bez usklađivanja „jezika pitanja“ iz profila, bez poruke „za skupinu nema pitanja“; promjena igre → `igraMerken`;
  naslov dana `tagAnzeige`. `Teile.tsx` (testni izbor dana) i `Ansichten.tsx` (popis vožnji) prikazuju broj iz rasporeda.
- `components/Fahrgast.tsx`: **izbornik „jezik pitanja“ (skupine) uklonjen** – jezik pitanja dolazi iz igre; igre se biraju u „Meine Spiele“.
- `lib/typen.ts`: `SpielInfo` + `karta`, `jezik`, `prvi_dan_nr`, `quelle`; `ohne_gruppe` uklonjen. `build-data.mjs`: igra nosi `quelle` (izvor pitanja).
- Prvi dolazak: Worker „/“ bira igru po jeziku preglednika (igre imaju `sprache` = jezik sučelja jezika igre) → putanja karte → prva igra te karte.
- Otvoreno za kasnije: naziv igre u izborniku je naziv jezika (`ligaName` = `sprachName(sprache)`) – dvije igre istog jezika na različitim kartama
  (npr. IG002 HR+hr i IG004 DE+hr, kad bude aktivna) trebat će naziv s kartom.

## Gotovo kad

- Igrač u Fahrgastu promijeni igru → karta, ruta i pitanja dana mijenjaju se zajedno; jezik sučelja ostaje.

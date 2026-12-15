# Izvor istine – gdje živi koji podatak

> **Pravilo (Kresimir 5. 12. 2026):** Supabase je jedini izvor istine. Igra, admin i Edge funkcija čitaju bazu; što se mijenja, mijenja se u
> adminu. **Od 78-00 (Kresimir 10. 12. 2026): nijedna promjena sadržaja ne traži build.** U gitu su samo kod i alati; build i deploy samo za kod.
> Što zastari ide u `B_App/_arhiva/` (kod, mali podaci) ili u korijenski `_arhiva/` (veliki izvozi, nije u gitu) – ništa se ne briše.
> **Stanje: 10. 12. 2026 (Sprint 77: vlastite šifre karta/jezik/igra/ruta/paket; Sprint 78-00: sadržaj bez builda).**
> Kako podatak stiže do igre: Worker `/daten/*` (RPC iz baze, predmemorija po `inhalt_verzija`), Edge čita bazu (60 s cache), admin RPC.

## 1. U bazi – izvor je Supabase

| Podatak | Gdje u bazi | Kako se mijenja | Tko koristi | Datoteka u gitu |
|---|---|---|---|---|
| **Karte** (zona, jezik karte, adresa stranica kolodvora, **obris**) | `karte` (`kod` DE/HR/GB, `zeitzone`, `bahnhof_pfad`, `obris`) | admin Čarobnjaci › Nova karta; Igre i karte (obris: učitavanje SVG/JSON) | igra (`/daten/karta/<KARTA>.json`), Worker, admin | – |
| **Obrisi država ciljanog tržišta** (89: Europa, TR, Kavkaz, KZ, RU, Amerike, AU/NZ; regije = admin_1) | `obrisi_zemalja` | `tools/obrisi_ne.py` (Natural Earth) → SQL; u kartu jednim klikom (Nova karta, korak 2) | admin | alat `tools/obrisi_ne.py` (SQL u korijenskom `_arhiva/obrisi_ne/`) |
| **Izvori pitanja** (jezik teksta + područje, npr. en-US) | `zielgruppen` (78-07: bez `aktiv`/`izdanja` – koje izvore igra uzima: `igre.quellen`); izdanja globalno `katalog_editionen` | Čarobnjaci › Novi izvor pitanja, Novo izdanje | Editor, paketi, igre | – |
| **Igre** (karta + jezik, dan 1, poddomena) | `igre` (`IG001-K-DE-L-de`), `jezici` | admin Igre i karte / čarobnjak Pokretanje | igra (`/daten/igre.json`, `/daten/igra/<igra>.json`), Edge, Worker | – |
| Mreža (kolodvori, veze) | `netz_orte`, `netz_kanten` | admin › Netz | generator ruta, Edge i igra preko objavljene geometrije | – |
| **Geometrija karte** (mreža za igru, polja, površine, manja mjesta) | `karta_geometrie`, `mjesta_klein` | admin › Netz › **„Objavi mrežu“** (Edge `karta_objavi`, Voronoi iz `web/lib/karta.ts`) | igra (`igra_daten`), Edge (bodovanje), Worker | – |
| **Rute** (karta + start + cilj + kolodvori) | `rute` (`HR-R00042`) | admin › Rute (generator, ruta s karte) | raspored | – |
| **Paketi pitanja** (po jeziku) | `pakete` (`hr-P00017`) | admin › Paketi | raspored | – |
| **Raspored** (igra + datum → ruta + paket) | `daily_offers` | admin › Raspored (čarobnjak); satni posao `wieweit-tag-abschluss` produžuje 15 dana | igra, Edge, Worker (stranice dana) | – |
| Katalog pitanja i odgovori | `katalog_fragen`, `katalog_antworten` + `_text`, `katalog_objave`, `katalog_gruppen` | admin Editor › Katalog, Antworten, Übersetzung | igra (preko dana), Edge, admin | – (ed_01 izvoz u `../_arhiva/katalog-ed01/`) |
| Duel-pitanja (42 jezika/skupine, 14. 12. 2026) | `duell_fragen`, `duell_optionen`, `duell_texte` (po jeziku) | admin (Übersetzung) | igra (duel), admin | radne datoteke `content/duell-master/` (ed_01 izvoz u `../_arhiva/duell-ed01/`) |
| Lernen | `lern_begriffe`, `lern_woerter`, `lern_saetze`, `lern_fragen(_text)` | admin (Übersetzung › Batch) | igra (Lernen) | radne datoteke `content/lernen/` |
| Šifre sadržaja | `inhalt_codes` | automatski | admin | – |
| **Pravila igre** (pitanja, sekunde, km, vozila, raketa, radar, rijetkost) | `regeln` (79: jedan skup za sve igre; `spiel_regeln` = pogled po igri); po karti samo `karte.trasse` (generator ruta) | admin › Pravila | Edge (60 s), igra (`igra_daten`), Worker (vozila) | – |
| Pravila odgovora (alias, krivo, trajno) | `answer_rules` | admin Antworten | Edge | – |
| Tekstovi i nazivi kolodvora po jeziku | `netz_texte` (kolodvor × jezik) | admin › Netz, Übersetzung › Batch | igra (`/daten/orte/<igra>_<jezik>.json`), Worker (`worker_daten`) | – |
| Slike i činjenice kolodvora | `netz_orte` (podaci slike, odobrenje); Storage `bahnhof` | admin › Netz → kolodvor | Worker (samo odobrene) | – |
| Erfolgi (obitelji, pragovi, tekstovi) | `erfolg_familien`, `erfolg_texte`, `fortschritt_konfig` | admin › Pravila › Erfolgi | igra, Worker, baza | – |
| **Ikone Erfolga, slike vozila** | Storage `erfolge`, `fahrzeuge` (`<ime>.webp`) | admin › Pravila (Erfolgi, vozila: učitaj sliku) | igra i Worker preko `/erfolge/…`, `/fahrzeuge/…` | – (dizajn: `web/public/erfolge/rand/`, `geheim.webp`) |
| Partneri / sponzori (zakup, logo) | tablice partnera, Storage `partner` | admin Partner | igra, Worker | – |
| **Zavičaj** (države, pokrajine, mjesta) | `heimat_regionen`, `heimat_orte` | `tools/orte_plz.py <LAND>` → SQL (GeoNames) | igra (`/daten/heimat/…`), Edge (provjera) | alat `tools/orte_plz.py` |
| **Zabranjene riječi u nadimku** | `spitzname_sperre` | admin › Pravila › Nadimci | Edge | – |
| **Tekstovi sučelja igre i admina** | `ui_texte`, `ui_sprachen` (`im_menue`) | novi ključ: `de-DE.json` → build ga registrira; tekst i prijevod: admin Übersetzung | igra i Worker (`/daten/texte/…`), admin (`admin_ui_texte`) | samo `web/texte/de-DE.json`, `web/texte-admin/de-DE.json` (ugrađena rezerva) |
| Postavke (Fahrschein, prozori, e-pošta o odgovorima) | `fahrschein_einstellungen` | admin › Pravila | Edge, baza | – |
| Igrači, vožnje, dueli, Fahrscheini, pretplate | tablice igre | igra, admin (Spieler) | igra, admin | – |
| Testni podaci | testne tablice / oznake | admin › Testdaten (čarobnjak) | admin | – |

## 2. Još u datotekama

Ništa od sadržaja igre. Izvan igre ostaju radne datoteke alata (ne pakiraju se, nitko ih ne čita pri radu igre): `content/duell-master/`,
`content/translate/`, `content/klassifikation/`, `content/source-liste/`, `content/lernen/`, `content/katalog/` (druga sesija).

## 3. Ostaje u gitu

| Što | Gdje | Zašto |
|---|---|---|
| Kod igre, admina, Workera, Edge funkcije, SQL migracije | `B_App/web`, `admin-app`, `worker`, `supabase/` | kod; izvedene migracije u `supabase/migrations/Done/` |
| Njemački tekstovi kao ugrađena rezerva i mjesto novih ključeva | `web/texte/de-DE.json`, `web/texte-admin/de-DE.json` | build ih registrira u bazi i osvježava iz baze |
| Dizajn (ikone sučelja, rub i „geheim“ Erfolga, CSS, fontovi, zvukovi) | `web/public/`, `web/app/` | dio koda |
| Alati | `B_App/tools/` (npr. `orte_plz.py`) | punjenje baze iz vanjskih izvora |

## 4. Arhiva

- `B_App/_arhiva/` (u gitu, popis u README): stari duel tijek i generator, Regio, stare rute, YAML sadržaja, stari editor i admin,
  `kod_2026-12-10/` (78-00: `spieldaten.ts`, `orte.ts`, `build-data.mjs`, `felder.mjs`, `web/data/`, jezične kopije tekstova, slike Erfolga i vozila).
- `_arhiva/` u korijenu (nije u gitu): duel ed_01, katalog ed_01, `web-public/bahnhof`, `web-data`, `web-public-daten`, `web-public-orte`.
Ništa od toga ne koriste igra, admin, Edge ni Worker.

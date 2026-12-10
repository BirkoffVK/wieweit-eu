# Izvor istine – gdje živi koji podatak

> **Pravilo (Kresimir 5. 12. 2026):** Supabase je jedini izvor istine. Igra, admin i Edge funkcija čitaju bazu; što se mijenja, mijenja se u
> adminu. Datoteke u gitu su samo (a) kod, (b) alati za **prvo punjenje** nove igre / karte, (c) statične slike i obrisi karte.
> Što zastari ide u `B_App/_arhiva/` (ništa se ne briše). Ovaj dokument se ažurira sa svakim korakom Sprinta 64.
> **Stanje: 9. 12. 2026 (Sprint 74: izdanja, pitanja dana po skupini, čarobnjak Plan pitanja, Rute).**

## 1. Već u bazi – izvor je Supabase

| Podatak | Gdje u bazi | Kako se mijenja | Tko koristi | Datoteka u gitu (samo prvo punjenje) |
|---|---|---|---|---|
| Dani igre – **trasa** (8+ kolodvora, po karti) | `tag_trassen` (`trasse.ids`, km), `daily_offers` (igra + datum + kolodvori, `public_day` / `daily_offer_content`) | admin **Inhalte › Rute** (dopuna ruta; Rute po danima; „Promijeni“ → prozor s kartom: polazište i cilj, Edge `trasse_aendern` – 74-06d/e); noću `wieweit-tage-erzeugen` | igra, Edge, Worker (stranice dana) | – (obris karte `web/data/karte_<igra>.json` = statična geometrija) |
| Dani igre – **pitanja po ciljnoj skupini** (8 po danu) | `daily_offer_gruppe` (javno) + `daily_offer_gruppe_content` (puno, samo server), `tag_pakete` (paketi po igri i skupini), `katalog_objave`; `journeys.zielgruppe` (74-03/04) | admin **Inhalte › Plan igre › Plan pitanja** (čarobnjak: skupina → gotova izdanja → od datuma + broj dana → pregled → potvrda; 74-05); ispod Stanje igre (upozorenja) | igra (`tage_gruppe`), Edge (`tag_gruppe_waehlen`: jezik igrača → skupina, inače glavna s prijevodom) | – |
| **Ciljne skupine** (jezik + područje, 12; izdanja po skupini) | `zielgruppen` (`izdanja` = koja izdanja plan / noćno slaganje uzima, `aktiv` = skupina u igri), `spiele.zielgruppe` (glavna skupina igre) | čarobnjak Plan pitanja (postavlja izdanja i `aktiv`) | generator paketa, tag_erstellen, Editor, Izdanja | – (definicije: `A_Doku/AA_Strategija/wie-weit-ciljne-skupine-i-ed02.md`) |
| **Status izdanja po skupini** (u pripremi → gotovo → arhiva) | `katalog_izdanje_status` (bez retka = u pripremi); brojke iz Kataloga (`katalog_izdanja_zahlen`) | admin **Inhalte › Izdanja** (74-01/02: prijevod, odobrenje, dana, u igri od–do; „Izdanje gotovo“ samo kad je sve prevedeno i odobreno) | čarobnjak Plan pitanja (nudi samo gotova izdanja) | – |
| Katalog pitanja i odgovori | `katalog_fragen`, `katalog_antworten` + `_text` (po jeziku), `katalog_objave`, `katalog_gruppen`, `katalog_stufen`; svaki redak nosi **ciljnu skupinu** – ključ (izdanje, skupina, šifra), šifra jedinstvena unutar skupine (71-01b), kat_id = `kat_<skupina>_e<izdanje>_<šifra>` | admin **Editor › Katalog** (71-02…04b: tekst, odgovori, aliasi, razine A–F, KI-pomoć, premještanje izdanja, kopija u skupinu), Antworten, Übersetzung; novi odgovori igrača dobivaju šifru u bazi | igra (preko dana), Edge, admin | `content/katalog/` ⚠️ zastarjelo (stari editor i YAML → `_arhiva` u 71-05); uvoz iz YAML-a (`supabase-katalog.mjs`) već u `_arhiva/kod_2026-12-07/`; radne datoteke ed_02 de-DE: `content/klassifikation/de-DE/` |
| Duel-pitanja | `duell_fragen`, `duell_optionen`, `duell_texte` | admin (Übersetzung) | igra (duel), admin | `content/duell-master/` |
| Lernen | `lern_begriffe`, `lern_woerter`, `lern_saetze`, `lern_fragen(_text)` | admin (Übersetzung › Batch) | igra (Lernen) | `content/lernen/` |
| Šifre sadržaja | `inhalt_codes` | automatski (okidači, dodjela novih šifri) | admin (Pregled šifre) | – |
| Mreža (stanice s podacima za stranice kolodvora, veze, redoslijed) | `netz_orte`, `netz_kanten` | admin **Inhalte › Netz** (kolodvori, veze; provjera + dnevnik) | generator trasa i dana, build igre (karta, polja), Worker (preko builda), Edge (preko builda + `supabase:sync`) | – (`orte.yaml`, `netz_de.yaml` u arhivi; nova karta: `routen/orte_<igra>.yaml` + `npm run supabase:netz`) |
| Erfolge | tablice Erfolga | admin (Erfolge) | igra, Worker | `content/erfolge.yaml` |
| Partneri / sponzori | tablice partnera (zakup, logo u Storageu) | admin Partner | igra, Worker | `content/sponsoren.yaml` |
| Igrači, lige, vožnje, dueli, Fahrscheini, pretplate | tablice igre | igra, admin (Spieler) | igra, admin | – |
| **Pravila igre** (pitanja po vožnji, 30 s, 1000 km, vozila, raketa, radar, rijetkost) | `spiel_regeln` (jsonb po igri) | admin Betrieb › Regeln (provjera + dnevnik) | Edge (bodovanje, 60 s), build igre → `spiel.json` (prikaz) | – (`regeln.yaml` u arhivi) |
| Pravila odgovora (alias, krivo, trajno) – po jeziku upisa, alias po šifri (65-04b1/b2) | `answer_rules` | admin Antworten | Edge | – |
| Izdanja igre (naziv, kratko ime, jezik, zona, dan 1, poddomena, trokut trase; **`land` = zemlja karte**, 74-06c) | `spiele` | admin **Inhalte › Netz** (dan 1 samo prikaz) | baza, admin, build igre (`spiel_daten_lesen`), Worker (preko builda) | `content/spiele.yaml` ⚠️ označen „nije izvor istine“ – čita ga još samo editor i skripte prvog punjenja (odluka Sprint 46) |
| Tekstovi gradova (pozdrav + rečenica u oblačiću, stranice kolodvora) i **nazivi kolodvora po jeziku** (egzonimi) | `netz_texte` (kolodvor × jezik: name, gruss, text, qa); Q-broj u `netz_orte.wikidata` | admin Inhalte › Netz (kolodvor; „Nazivi po jeziku“ s prijedlogom iz Wikidate); prijevod rečenica: Übersetzung › Batch („Tekstovi kolodvora“); prikaz na jeziku igrača: build → `public/daten/orte/<igra>_<jezik>.json` → igra i Worker | build igre → `spiel.json` (jezik igre), Worker (preko builda) | – (`texte_de.yaml` u arhivi) |
| Slike i činjenice kolodvora (stanovnici, visina) | `netz_orte` (brojevi + podaci slike, odobrenje); slike u Storageu, bucket `bahnhof` | admin Inhalte › Netz → kolodvor | Worker (stranice kolodvora, Reisen) preko builda | – (`bahnhof_medien.yaml` u arhivi; `web/public/bahnhof/` u arhivu nakon `supabase:bahnhof`) |
| **Tekstovi sučelja igre i admina** (gumbi, poruke, greške, tooltipi; 49 jezika igre, 3 admina) | `ui_texte` (bereich × ključ × jezik, množina, qa, zastarjelo), `ui_sprachen` | novi ključ: kod (`de-DE.json`) → build jednom u bazu; tekst i prijevod: admin Übersetzung › Sučelje (65-00b), Batch (65-00c) | build piše `web/texte*/` (zrcalo) → igra, Worker, admin | `web/texte/`, `web/texte-admin/` = zrcalo, ne uređivati postojeće tekstove |
| **Jezici u izborniku igre** (koji se jezici nude igraču) | `ui_sprachen.im_menue` | admin Übersetzung › Jezici u igri (66-01: tablica stanja prijevoda + kvačica) | build piše `web/data/ui-sprachen-menue.json` → `public/daten/texte/index.json` (igra; testeri `alle.json`), Worker `daten.menue` | `web/data/ui-sprachen-menue.json` = zrcalo |
| Grupa Kataloga → područje (statistika) | `katalog_gruppen` (najnovije aktivno izdanje) | admin (Katalog) | build igre → `spiel.json` | `content/katalog/e0x/gruppen.yaml` – build ga više ne čita |
| Testni podaci | testne tablice / oznake | admin Betrieb › Testdaten | admin | – |

## 2. Još u datotekama – plan prijenosa (Sprint 64)

| Podatak | Datoteka danas | Tko čita | Problem | Cilj |
|---|---|---|---|---|
| Polja (površine) i manja mjesta | računa build (`felder.mjs`) iz mreže u bazi + obrisa karte; `web/data/orte_klein.json` | igra, Edge (preko `supabase:sync`) | izvedeni podatak – ispravno je da ga računa build | ostaje (dogovor: geometrija = statična datoteka) |

## 3. Ostaje u gitu (dogovor 5. 12. 2026)

| Što | Gdje | Zašto |
|---|---|---|
| Kod igre, admina, Workera, Edge funkcije, SQL migracije | `B_App/web`, `admin-app`, `worker`, `supabase/` | kod; izvedene migracije u `supabase/migrations/Done/` |
| Tekstovi sučelja | – | **65-00a: preseljeni u bazu** (`ui_texte`) – vidi odjeljak 1; datoteke su zrcalo |
| Obrisi karte (zemlja, savezne zemlje) | `web/data/karte_de.json` | statična geometrija, kao slika; ne uređuje se |
| Slike (logo, kolodvori do 64-04, zvukovi) | `web/public/` | statične datoteke |

## 4. Arhiva (`B_App/_arhiva/`, popis u njezinom README)

Stari duel tijek i generator, `routenfragen/`, `kategorien/`, Regio liste i točke, `orte_at` / `orte_ch`, stare fiksne rute, `regeln.yaml` (64-01a), `orte.yaml` i `netz_de.yaml` (64-02c), `texte_de.yaml` (64-03a), `bahnhof_medien.yaml` (64-04a), stari pregledi
skripti, stare verzije build skripti. Ništa od toga ne koriste igra, admin, Edge ni Worker.

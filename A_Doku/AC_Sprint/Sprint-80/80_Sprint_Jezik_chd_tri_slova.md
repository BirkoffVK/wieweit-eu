# Sprint 80 – Švicarski njemački „chd“ (oznake jezika do 3 slova)

Složeno 11. 12. 2026 na Kresimirov zahtjev: „ovo što je sada ch je u stvari chd švicarski njemački, a trebat će nam i švicarski francuski i
talijanski. promijeni oznaku ch u chd. treba urediti i izbornik za odabir jezika u igri gdje Njemačka, Austrija i Švicarska posebno, a u
Švicarskoj će biti tri službena jezika.“

## Odluke Kresimira (11. 12. 2026)

1. **Oznake jezika sadržaja su naše oznake: 2 ili 3 mala slova** (`^[a-z]{2,3}$`). Postojeće ostaju (de, at, hr, en, sr, bs); tri slova
   iznimno, kad dvoslovna oznaka nije dovoljna.
2. **ch → chd** (švicarski njemački). Kasnije **chf** (švicarski francuski) i **chi** (švicarski talijanski) – nisu dio ovog sprinta.
   „ch“ je usput službena ISO oznaka jezika chamorro – i zato van.
3. Oznake sučelja ostaju po standardu preglednika (de-CH; kasnije fr-CH, it-CH) – mijenja se samo oznaka sadržaja.
4. Šifra aktivne igre **IG006-K-CH-L-ch → IG006-K-CH-L-chd** (preporuka „a“, dok igra nema vožnji).

## Stanje prije (11. 12. 2026, iz baze)

- Redaka s „ch“: duell_texte 60.175 · katalog_antworten_text 12.390 · duell_fragen 12.035 · katalog_fragen_text 165 · netz_texte 45 ·
  pakete 36 (`ch-P…`) · jezici, zielgruppen, karte, igre po 1. Vožnje i dueli igrača na „ch“: 0.
- Igra IG006-K-CH-L-ch aktivna; šifra i u JSON-u 30 dana (`daily_offers.public_day`, `daily_offer_content.full_day`), `igre.kurz/naziv`.
  Veze na `igre.kod`, `jezici.kod`, `pakete.kod` imaju `ON UPDATE CASCADE`.

## Redoslijed (važno)

Worker i Edge danas prihvaćaju samo šifru igre s 2 slova jezika – prepis podataka prije deploya koda ugasio bi švicarsku igru.
Zato: **80-01 provjere u bazi → 80-02 kod (build + deploy) → 80-03 prepis ch → chd → 80-04 izbornik.**

## 80-01 Baza: provjere 2–3 slova (bez promjene podataka)

- Ograničenja: `jezici_kod_check`, `netz_texte_sprache_check` → `^[a-z]{2,3}$`; `pakete_kod_check` → `^[a-z]{2,3}-P\d{5}$`;
  `pakete_kod_jezik` → `split_part(kod, '-P', 1) = jezik` (prije `left(kod, 2)`).
- 11 funkcija s `'^[a-z]{2}$'` za jezik sadržaja → `'^[a-z]{2,3}$'`: admin_netz_text_speichern, admin_netz_namen_speichern,
  admin_netz_uebersetzung_speichern, admin_netz_offen, admin_netz_offen_karta, complete_hin, admin_izvor_neu, admin_uebersetzen_offen,
  admin_uebersetzung_speichern, admin_lernen_speichern, admin_lernen_offen. Provjere oznaka sučelja (`xx-YY`) ostaju.
- `pakete_kod_naechster`: broj iz šifre preko `split_part(kod, '-P', 2)` (prije `substr(kod, 5)` – puklo bi na „chd-P…“).
- `duell_quelle_jezik`: de-CH → `'chd'` tek u 80-03 (zajedno s podacima).

## 80-02 Kod: provjere 2–3 slova (build + deploy igre, admina, Workera, Edgea)

- Worker `src/daten.ts`: šifra igre `…-L-[a-z]{2,3}` i jezik u `/daten/orte/<igra>_<jezik>.json`.
- Edge `fahrt/index.ts`: `SPIEL_RE`, provjera jezika; `fahrt/testdaten.ts`.
- Admin: `UebersetzungBatch.tsx` (ID_RE), `Testdaten.tsx`, `Netz.tsx`, `Izvor.tsx` (jezik izvora), `Igre.tsx` (kod jezika).
- Igra: `lib/liga.ts` – „ch“ upisan izravno → „chd“.

## 80-03 Prepis ch → chd (nakon deploya 80-02)

- `jezici.kod` ch → chd (kaskada: igre, karte, pakete.jezik, journeys, duelle, gruppen_duelle); `pakete.kod` ch-P… → chd-P… (kaskada:
  daily_offers, journeys); `pakete_kod_jezik` privremeno skinuti i vratiti.
- `sprache` ch → chd: zielgruppen, katalog_fragen_text, katalog_antworten_text, duell_fragen, duell_texte (po dijelovima), netz_texte.
- `duell_quelle_jezik`: de-CH → chd.
- Igra IG006-K-CH-L-ch → …-chd (kaskada) + `igre.kurz/naziv` + JSON dana (`public_day`, `full_day`). `admin_protokoll` ostaje (povijest).
  `igre_kod_slozen` (kod = IG…-K-<karta>-L-<jezik>) privremeno skinuti – jezik (kaskada iz `jezici`) i kod moraju se promijeniti zajedno.

## 80-04 Izbornik jezika u igri po zemlji (otvoreno – razgovor)

Njemačka, Austrija, Švicarska kao posebne skupine; u Švicarskoj Deutsch / Français / Italiano. Otvorena pitanja:
1. Svi jezici po zemlji ili samo DACH (ostali po jeziku kao danas – `sprachGruppen` u `web/lib/texte.ts`)?
2. fr-CH / it-CH u izborniku odmah ili tek uz sadržaj (kvačica „U izborniku“)?

## Stanje

- **80-01 izvedeno 11. 12.** (`Done/20261211140000_sprint80_01_jezik_2_3_slova.sql`): 3 ograničenja + `pakete_kod_jezik`, 11 funkcija
  (provjera: 0 ostalo na 2 slova), `pakete_kod_naechster` (test: ch-P00037).
- **80-02 u kodu 11. 12., čeka build + deploy:** Worker `daten.ts` (igra, orte), Edge `fahrt/index.ts` (`SPIEL_RE`), igra `lib/liga.ts`
  (at / ch / chd), admin `Netz.tsx`, `Izvor.tsx`, `Igre.tsx` (provjera + polje 3 znaka), `UebersetzungBatch.tsx`. Namjerno bez promjene:
  jezik koji igrač tipka (`sprachAus`, testni igrači – jezik preglednika, 2 slova), `Testdaten.tsx`, Worker `/de/` putanje.
- **80-02 deployano 11. 12.** (Kresimir: igra, Worker, Edge fahrt, admin).
- **80-03 izvedeno 11. 12.** (`Done/20261211150000_sprint80_03_ch_u_chd.sql`, jedna transakcija). Provjera: „ch“ nigdje (59 stupaca, JSON dana 0);
  chd: duell_texte 60.175 · katalog_antworten_text 12.390 · duell_fragen 12.035 · katalog_fragen_text 165 · netz_texte 45 · pakete 36 ·
  30 dana igre; igra **IG006-K-CH-L-chd** aktivna; `duell_quelle_jezik` de-CH → chd; sljedeći paket chd-P00037.
- 80-04 čeka razgovor.

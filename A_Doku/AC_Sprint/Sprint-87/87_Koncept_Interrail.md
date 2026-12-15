# Sprint 87 – Interrail: posebne linije kroz više zemalja (KONCEPT)

Složeno 12. 12. 2026 (razgovor s Kresimirom). Status: **zamijenjeno** – Kresimir 12. 12.: linije (Orient Express, Baltic …) ne trebaju;
Sprint 87 je sada razrada u `87-01_Koncept_Voznja_tri_razine.md` i `87-01a_Interrail_popis_regija.md` (27 IR igara i karata). Ovaj dokument ostaje kao prva ideja.

## Ideja (Kresimir 12. 12.)

- **Posebne linije** kroz više zemalja, npr. **Orient Express** (Njemačka → Austrija → Mađarska → Rumunjska → Bugarska → Turska),
  **Baltic** (Poljska → Litva → Latvija → Estonija) i slično.
- **Ista pitanja, prevedena 1:1** na jezike zemalja kroz koje linija prolazi – kao Švicarska (jedan izvor, osnovni + dodatni jezici).
- **Posebne zemlje i posebna pitanja**, ali **ista ljestvica** za sve igrače linije, bez obzira na jezik.
- To otvara druge zemlje: igrač iz Turske, Mađarske ili Litve igra na svom jeziku još prije nego što njegova zemlja ima vlastitu igru.

## Što već imamo (temelj)

- Igra s više jezika (Sprint 81): `zielgruppen.sprache` + `dodatni_jezici`, `igra_jezici`, `igra_jezik_za`, jedna ljestvica, odgovor vrijedi na svakom jeziku igre.
- Obrisi 89 država (78) – karte se mogu složiti čarobnjakom.
- Prijevod 1:1 Haiku batchom (metoda), druga sesija.

## Pitanja za razgovor

| # | Pitanje | Mogućnosti |
|---|---|---|
| K1 | Što je linija u bazi | (a) vlastita karta (npr. `IR-ORIENT`) sa spojenom mrežom više zemalja; (b) niz postojećih karata s graničnim prijelazima |
| K2 | Kako igrač dolazi do linije | (a) zasebna igra u izborniku zemalja (84); (b) posebni dani / tjedni u postojećoj igri; (c) sezonski događaj |
| K3 | Ljestvica | jedna po liniji (svi jezici) – ili i doprinos ljestvici matične igre |
| K4 | Pitanja | vlastiti izvor po liniji (zemlje na liniji, kultura, hrana, putovanje) – osnovni jezik (de ili en?) → 1:1 na sve jezike linije |
| K5 | Novi jezici (tr, hu, ro, bg, pl, lt, lv, et …) | trebaju: sučelje (prijevod `ui_texte`), oznaka jezika, duel? (samo ako linija ima duel) |
| K6 | Kolodvori | nazivi i tekstovi na svim jezicima linije (kao CH), slike |
| K7 | Ruta dana | uvijek dio linije (npr. jedna dionica dnevno, cijela linija u tjednu) ili cijela linija |
| K8 | Izgled | boje prelaze iz zemlje u zemlju (86): pri prelasku granice tijekom vožnje paleta i krajolik se glatko pretope (0,8–1,2 s) prema stvarnom napretku – potvrdio Kresimir 12. 12. |

## Sljedeći korak

Razgovor o K1–K3 (oblik), zatim izbor prve linije i procjena posla (karta, pitanja, jezici).

# 57 — Sprint: Karte za Hrvatsku i UK (nove glavne igre `hr` i `gb`)

> **Stanje:** dokument 2. 12. 2026, nije započet. Redoslijed (odluka Kresimira 2. 12. 2026): **56 sučelje → 57 karte → 58 kraj vožnje**.
> Povod: Kresimir 2. 12. – „nešto što nam svakako treba su karte za Hrvatsku i UK“; uz Lernen na hr/en (Sprint 52) i
> prostornu pripadnost pitanja (Sprint 54) to je put do prve igre izvan Njemačke.
> Okvir nove glavne igre bez izmjene koda: Sprint 44-07 (`content/spiele.yaml`, komentar uz `spielPfade`).

## 1. Dogovoreno (Kresimir, 2. 12. 2026)

- **Hrvatska prva, zatim UK** (engleski se radi najprije na UK).
- **5 regija u Hrvatskoj** (za Regio karte i lige): Sjeverna Hrvatska · Slavonija · Središnja Hrvatska i Zagreb · Istra i Kvarner · Dalmacija.
- **Otoci kao pruge:** trajektne linije (npr. Split – Supetar/Brač, Split – Hvar, Zadar – Preko, Rijeka – Cres/Lošinj, Dubrovnik – …)
  ulaze u mrežu kao obične veze; na karti isprekidano, u igri vrijede kao pruga.
- Postupak kao za Njemačku, bez agenata – Claude radi sam, Kresimir gleda nacrt.

## 2. Što nastaje (po igri, putanje iz 44-07)

| Datoteka | Sadržaj | Alat |
| --- | --- | --- |
| `content/routen/orte_hr.yaml` | ~81 kolodvor (gradovi, mjesta, turističke/ikonske točke), polja kao `orte.yaml` (`id, name, lat, lon, land` = regija, `typ`, `einwohner_tsd`, `wikipedia`) + `verbotene_verbindungen` (preko mora bez trajekta, preko BiH) | GeoNames + ručni izbor |
| `content/routen/netz_hr.yaml` | mreža (Gabrielov graf, najdulja veza prilagođena zemlji) + **trajektne veze** | `tools/netz.py hr` – dopuna: popis `faehren` u `orte_hr.yaml` ulazi u mrežu bez obzira na graf |
| `web/data/karte_hr.json` | obris Hrvatske, regije, susjedi sivo (SI, HU, RS, BA, ME, IT preko mora), more | Natural Earth (javna domena), kao `karte_de.json` – nova mala skripta `tools/karte_land.py` (iz izvornika, ne iz karte DE) |
| `web/data/karte_hr-regio-<regija>.json` + `netz_hr-regio-*.yaml` | 5 Regio karata, ~50 kolodvora po regiji (`orte_regio.yaml` s `regio`) | `tools/karte_regio.py`, `tools/netz.py` |
| `content/spiele.yaml` | `hr` (`pfad: /hr/`, `sprache: hr-HR`, `zeitzone: Europe/Zagreb`, `dreieck: {…}`) + 5 Regio igara `hr-regio-*` | ručno |
| `routen/texte_hr.yaml` | tekstovi ruta/kolodvora na hrvatskom | ručno |

Isto za UK: `orte_gb.yaml`, `karte_gb.json`, regije (prijedlog niže), `pfad: /en/`, `sprache: en-GB`, `zeitzone: Europe/London`.

## 3. Koraci (mali podsprintovi; nakon svakog Kresimir gleda)

| Korak | Što |
| --- | --- |
| **57-01** | Hrvatska: popis ~81 kolodvora po 5 regija + trajektne linije (tablica za pregled prije karte) |
| **57-02** | Karta `karte_hr.json` (obris, regije, susjedi, more, otoci) + mreža `netz_hr.yaml` s trajektima; prikaz u igri lokalno (`npm run data`) |
| **57-03** | Igra `hr` u `spiele.yaml`: trokut dana prilagođen veličini zemlje, provjera plana (`npm run plan -- --spiel hr`), Lernen linije na hr karti (kasnije) |
| **57-04** | 5 Regio karata i mreža za Hrvatsku |
| **57-05 … 08** | UK isto: kolodvori, karta, mreža (trajekti za otoke po potrebi), igra `gb`, Regio karte |

Pitanja za te igre nisu dio ovog sprinta: koja pitanja vrijede gdje daje Sprint 54 (klasifikacija), prijevod po pravilu Master 0.

## 4. Otvoreno (odluka Kresimira pri nacrtu)

1. **Trokut dana za Hrvatsku:** Njemačka ima trase 700–1000 km; Hrvatska je dugačka ~500 km zračno. Prijedlog: `dreieck: { min_km: 350, max_km: 550, min_luft: 180 }`
   i manji `ziel_km` – odluka nakon prvog plana.
2. **Oznake kolodvora:** postojeći kolodvori imaju id po imenu (`muenchen`); ranije predložene šifre `HR-ZAG` / `GB-LON` – prijedlog:
   id ostaje po imenu (isti format, alati rade bez izmjene), šifra zemlje dolazi iz igre.
3. **Regije UK:** prijedlog 5 – Scotland · North England · Midlands & Wales · South West · London & South East (Sjeverna Irska uz Škotsku ili kasnije).
4. **BiH koridor (Neum):** veza Dalmacija – Dubrovnik ide obalom kroz Neum (zračna udaljenost) – prihvatljivo kao pruga?

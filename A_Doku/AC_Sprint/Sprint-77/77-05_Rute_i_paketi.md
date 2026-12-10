# 77-05 – Rute i paketi sa šiframa

Dio Sprinta 77. Ruta i paket **nemaju datum** i postoje sami za sebe; mogu se ponavljati (bez kontrole – Kresimir 10. 12.).

## Tablice

```text
rute    kod (PK, ^[A-Z]{2}-R\d{5}$, npr. HR-R00042) · karta → karte · von · ziel (≠ von) · ids text[] (kolodvori redom, von … ziel)
        · ueber text[] · km · luft_km · quelle (generator | ručno) · angelegt
pakete  kod (PK, ^[a-z]{2}-P\d{5}$, npr. hr-P00017) · jezik → jezici · fragen text[] (8 šifri pitanja iz kataloga, redom)
        · quelle { quelle, izdanje } · runde (krug miješanja) · angelegt
```

Šifra se slaže sama: sljedeći broj po karti (rute) odnosno po jeziku (paketi). Pitanje u paketu = šifra iz kataloga + jezik paketa (O1);
tekst i odgovori uzimaju se na jeziku paketa (`katalog_fragen_text` / `katalog_antworten_text`, `sprache` = jezik paketa).

## Generatori

- **Rute:** današnji generator (Edge `trassen`, `trassen_ersetzen`, `trasse_aendern` + `tools/netz.py`) slaže rute **po karti** u `rute`,
  bez datuma. Ručna ruta (start + cilj iz admina, prozor s kartom) = nova ruta s `quelle = ručno`.
- **Paketi:** `pakete_erzeugen(jezik, quelle, izdanje)` – isti algoritam kao danas (krug: svako pitanje jednom prije ponavljanja,
  raspodjela težine po područjima), upis u `pakete`. Krug je **način miješanja, ne zabrana** – u bazi nema provjere ponavljanja.
- Dvostruke stare inačice (`pakete_erzeugen` ×2, `admin_pakete_ersetzen` ×2) brišu se.

## Koraci

1. SQL: tablice `rute`, `pakete` + RLS (samo admin i server); funkcije za sljedeću šifru.
2. Generator ruta (Edge) i paketa (baza) pišu u nove tablice.
3. `tag_trassen`, `tag_pakete` – brišu se (prazne nakon 77-02).

## Izvedeno 10. 12. 2026 (baza i generator ruta) ✅ – Edge i admin u 77-07 / 77-09

- `Done/20261210210000_sprint77_05_rute_pakete.sql`: tablice `rute` (šifra `^[A-Z]{2}-R\d{5}$`, prefiks = karta; von/ziel vezani na `netz_orte`)
  i `pakete` (šifra `^[a-z]{2}-P\d{5}$`, prefiks = jezik; `quelle`, `izdanje`, `runde`, `nr`, 8 pitanja).
- Funkcije: `rute_kod_naechster`, `pakete_kod_naechster`, `rute_einfuegen(karta, rute jsonb)` (šifre dodjeljuje baza, zaključavanje po karti),
  `pakete_erzeugen_jezik(jezik, quelle, izdanje)` (algoritam kao prije + pitanje mora imati tekst na jeziku paketa),
  admin: `admin_pakete_igra(igra)` (krug po svakom izvoru igre), `admin_rute(karta)`, `admin_pakete(jezik)`.
- Test (poništen): hr/hr-HR → 18 paketa `hr-P00001…18`, de/de-DE → 19, en/en-GB → 19, hr/de-DE (IG004) → 19 `hr-P00019…37`.
- `web/lib/trassen.ts`: `trassenErzeugen` (po datumima) → **`rutenErzeugen({ …, bisher, anzahl, karta })`** – razmak polazišta (7) i cilja (1)
  računa se po redoslijedu ruta, ne po datumu; ručna ruta (wunschVon / wunschZiel) ostaje. Edge kopija (`supabase:sync`) i radnje u 77-07.

## Gotovo kad

- Admin može složiti N ruta za kartu i N paketa za jezik; šifre `HR-R00001…`, `hr-P00001…`.

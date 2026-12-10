# Duel ed_02 hr-HR – nova pitanja (9. 12. 2026)

Dogovor Kresimir – Claude 9. 12. 2026: duel ed_02 za ciljnu skupinu **hr-HR** piše se iznova na hrvatskom (Master 0 za duel ukinut),
**jedno duel pitanje po svakom pojmu** iz Kataloga hr-HR ed_02 (165 pitanja, 11.863 aktivnih odgovora). Model: **Sonnet** (pilot Haiku vs Sonnet
u `../duell_ed02_pilot/`, v1 i v2; odabran Sonnet v2). Šifra duel pitanja: `HR-<pitanje>-<broj odgovora>` (npr. `HR-01.02.12-007`).

## Datoteke
- `baza.json` – izvoz iz baze (samo čitanje): hr-HR ed_02, aktivna pitanja i odgovori (naziv, aliasi, pv).
- `pakete_bauen.mjs` → `pakete/p_NNN.txt` (287 paketa, ≤ 60 pojmova; pitanje, granice, pojmovi, hrvatska perspektiva po grupi, popisi
  ostalih pitanja grupe za distraktore) + `plan.json`. 4 pitanja pilota preskočena – preuzeta iz `pilot_sonnet/`.
- `PROMPT_generiranje_hr-HR.md` – uputa (v2): činjenica (distraktori iz iste kategorije) / kategorija (distraktori izvan), samo sigurne činjenice.
- `aus/p_NNN.tsv` – izlaz agenata (Q/R/F redci).
- `pruefen.mjs` → `stanje.txt`, `nalazi.tsv`, `fehlt.txt`.

## Tijek
1. Generiranje: Sonnet agenti po 3 paketa, valovi po 12 agenata.
2. `node pruefen.mjs` → nepotpune pakete ponoviti.
3. Provjera činjenica (Sonnet) → ispravci.
4. Konačna datoteka za upis u bazu (upis = poseban korak, tablice duela još nemaju ciljnu skupinu / izdanje – dogovor).

## Stanje 9. 12. 2026 navečer – komplet gotov (nije u bazi)
- Generirano svih 287 paketa (+ 4 pilota). Pravilo 7a (uvjerljivi distraktori, bez skripti) vrijedi od p_112.
- Provjera Sonnetom paketa 1–111 (`PROMPT_provjera_hr-HR.md` → `provjera/p_NNN.tsv`, samo ispravljeni blokovi s retkom `#  šifra  razlog  napomena`);
  moji ispravci nalaza skripte: `provjera/skripta_nalazi.tsv`.
- `node zusammenfuehren.mjs` → `final/duell_hr-HR_ed02.tsv` (jedan redak po pitanju, za Excel), `final/fragen.tsv` (Q/R/F),
  `final/ispravci.tsv` (staro → novo, 1.065 ispravaka); `node pruefen.mjs final` → `nalazi_final.tsv` (0 nalaza).
- Za ljudski pregled: `final/nesigurno.md`.
- 9. 12. kasno: izbačena 22 sporna pitanja (`ausschluss.tsv`, „11 spornih“ – parovi sinonima i duplikati oba) → **11.841 pitanje**.
- **Upis u bazu IZVEDEN 9. 12. 2026** (datoteke u `migrations/Done/`; 11.841 pitanje, 47.364 odgovora, 59.205 tekstova, sve aktiv = false): `supabase/migrations/20261209300000_duel_ed02_hrHR_01_struktura.sql`
  (stupac `duell_fragen.zielgruppe`, funkcija `duell_skupina_laden`) + `20261209300100_duel_ed02_hrHR_02_upis_01…09.sql` (iz `node upis_bauen.mjs`).
  Pitanja ulaze **neaktivna** – uključivanje traži izbor duel-pitanja po skupini (danas duell_frei ne gleda jezik) = posebna odluka.

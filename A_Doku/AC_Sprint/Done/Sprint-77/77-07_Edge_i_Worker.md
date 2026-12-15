# 77-07 – Edge `fahrt` i Worker čitaju igru

Dio Sprinta 77.

## Edge `fahrt` (`B_App/supabase/functions/fahrt/`)

- Zahtjev nosi **`igra`** (šifra) umjesto `spiel`, `sprache`, `zielgruppe`. `spielAus`, `sprachAus`, `gruppeAus` → `igraAus`.
- Dan: `daily_offers` po `(igra, game_date)`; zona iz karte igre (`zonenDatum`).
- **Briše se:** `gruppeWaehlen`, `gruppeStatus`, `gruppeSprache`, `mitGruppe`, `tagSprache` (prijevod dana), grane „glavna skupina / skupina / prijevod“
  u `tagLadenVoll`, `tagFuerFahrt`, greška `keine_fragen_gruppe`. Pitanja su već na jeziku igre.
- Moderacija (`answer_rules`, `answer_reviews`) – jezik iz igre.
- `hin` / `fahrt` / `rueck` upisuju `igra`, `ruta`, `paket`, `jezik` u vožnju.
- `trassen`, `trassen_ersetzen`, `trasse_aendern` → rade s kartom i tablicom `rute` (77-05); promjena rute dana = raspored (77-09).
- `testdaten.ts`: sve aktivne igre (danas samo `SPIEL = "de"`).
- `_shared/spieldaten.ts`, `_shared/lib/*` – igra umjesto spiel.

## Worker (`B_App/worker/`)

- O3: **adresa nosi oznaku karte**, sadržaj je na jeziku sučelja igrača (i jeziku pitanja gdje se prikazuju pitanja).
  Stranice kolodvora: `/hr/…` za kolodvore karte HR, `/gb/…` za GB, `/de/…` za DE – bez obzira na jezik; tekst iz `netz_texte` (karta + jezik).
  Današnje jezične putanje (`/en/station/…`, `/hr/kolodvor/…` za njemačke kolodvore) preusmjeriti na putanju karte.
- Jezik stranice: izbor igrača (kolačić / parametar), inače jezik igre karte; tražilice dobivaju jezične inačice (`hreflang`).
- Sponzori po igri.

## Izvedeno 10. 12. 2026 ✅ (kod; čeka zajednički deploy)

**Build podataka (web):**
- `web/scripts/build-data.mjs`: ide kroz **aktivne igre** (`spiel_daten_lesen().igre`); mreža, tekstovi i obris karte po **karti** igre
  (`DB.netz[karta]`, `DB.texte[karta]`, `data/karte_<karta>.json`); datoteke po **šifri igre** (`data/spiele/IG001-K-DE-L-de.json`,
  `public/daten/<igra>.json`, `public/daten/karte_<igra>.json`, `public/daten/orte/<igra>_<jezik>.json`); stare datoteke (de/hr/gb, Regio) se brišu.
  Objekt igre ima i `karta`, `jezik`, `prvi_dan_nr`. Pokrenuto 10. 12.: IG001 81 / IG002 48 / IG003 62 kolodvora.
- `web/scripts/supabase-sync.mjs`: provjera `data/spiele/*.json` (ne više `de.json`); `spieldaten.ts` po šifri igre. Pokrenuto.
- `web/lib/trassen.ts` → Edge kopija (`rutenErzeugen`).

**Edge `fahrt`** (`index.ts`, `testdaten.ts`; `deno check` prolazi):
- Igre iz baze (`igrenLaden`: karta, zona karte, jezik; zamjenjuje `zonenLaden` / `spiele`); `STANDARD` = prva igra; `spielAus(b)` prima `b.igra`
  (ili stari `b.spiel`), uzorak `^IG\d{3}-K-[A-Z]{2}-L-[a-z]{2}$`.
- Dan po `daily_offers.igra`; **obrisano**: skupine (`gruppeAus`, `gruppeWaehlen`, `gruppeStatus`, `gruppeSprache`, `mitGruppe`), prijevod dana
  (`tagSprache`, `tag_sprache_texte` u Edgeu), `tagFuerFahrt`, greška `keine_fragen_gruppe`. Odluke moderacije po jeziku igre.
- `complete_hin` dobiva `igra` (ne `country`, ne `zielgruppe`); preračun vožnje čita `daily_offers.igra`; noćni izvještaj po igri.
- Rute: stare radnje `trassen`, `trassen_ersetzen`, `trasse_aendern` → **`rute { karta, anzahl }`** i **`ruta_neu { karta, von?, ziel?, seed?, speichern }`**
  (generator `rutenErzeugen`, upis `rute_einfuegen`); dan dobiva rutu kroz raspored (admin → baza).
- `testdaten.ts`: igra iz `b.igra` (inače prva aktivna), mreža po karti, vožnje upisuju `igra`, `ruta`, `paket`, `jezik`.

**Worker** (`tsc` prolazi):
- `scripts/vorbereiten.mjs`: zadana igra = prva iz builda (`spiel-voll.json`), obris po karti igre, datoteke po jeziku `<igra>_<jezik>.json`. Pokrenuto (3 igre, 191 mjesto).
- `index.ts`: `p_spiel` (šifra igre) uvijek ide u bazu; ruta SVG karte prima šifru igre.
- **O3 – adresa nosi kartu** (`sprachpfad.ts` prepisan): `/de/bahnhof/…` (DE), `/hr/kolodvor/…` (HR), **`/gb/station/…`** (GB); stara `/en/station/…`
  i kolodvor na tuđoj karti → 301 na adresu karte kolodvora; jezik stranice = kolačić `wieweit_ui`, bez njega jezik karte; popis kolodvora na adresi
  karte = kolodvori te karte; sitemap: jedna adresa po kolodvoru; `hreflang` bez jezičnih adresa; promjena jezika na stranici = samo ponovno učitavanje.

## Gotovo kad

- `rg "zielgruppe|spielAus|sprachAus" supabase/functions worker/src` – nema pogodaka osim komentara o povijesti.

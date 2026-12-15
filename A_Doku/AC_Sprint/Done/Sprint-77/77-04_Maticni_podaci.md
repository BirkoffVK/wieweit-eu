# 77-04 – Matični podaci: karte, jezici, igre

Dio Sprinta 77. Pravilo: **VELIKA slova = karta, mala = jezik.** Šifra igre: `IG001-K-HR-L-hr`.

## Tablice

```text
karte   kod (PK, ^[A-Z]{2}$: DE, HR, GB, AT, CH …) · naziv · drzava · zeitzone · trasse { min_km, max_km, min_luft } · aktiv · angelegt
jezici  kod (PK, ^[a-z]{2}$: de, hr, en, at, ch, sr, bs …) · naziv · ui_sprache (npr. at → de-AT, ch → de-CH) · geraet text[] (npr. at ← {de-AT}) · sortierung
igre    kod (PK, ^IG\d{3}-K-[A-Z]{2}-L-[a-z]{2}$) · nr (jedinstven) · karta → karte · jezik → jezici · naziv · aktiv
        · prvi_dan_nr (četveroznamenkast, npr. 2595 – O6; Dan 1 se ne prikazuje kao 1)
        · quellen jsonb [{ quelle, izdanje }] (O5) · sortierung · einstieg · regeln (iz spiel_regeln) · angelegt
        provjera: kod = 'IG' || lpad(nr,3,'0') || '-K-' || karta || '-L-' || jezik
```

## Prijelaz iz današnjih tablica

| Danas | Novo |
|---|---|
| `spiele` de / hr / gb (`land`, `zeitzone`, `trasse`, `start`, `einstieg`) | `karte` DE / HR / GB (zona, pravila rute) + `igre` IG001 / IG002 / IG003 (Dan 1, ulaz) |
| `zielgruppen` (12: jezik + područje) | `jezici` (de, hr, en, at, ch, sr, bs) + igre: aktivne de-DE, hr-HR, en-GB → IG001–IG003; ostale samo ako karta postoji (hr-DACH → `IG004-K-DE-L-hr`, neaktivna) |
| `zielgruppen.izdanja` | `igre.quellen` |
| `spiel_zielgruppen` | nestaje (igra = karta + jezik) |
| `netz_orte`, `netz_kanten`, `netz_texte`.`spiel` (de/hr/gb) | stupac `karta` (DE/HR/GB) |
| `spiel_regeln`, `spiel_felder`.`spiel` | `igre.regeln` / stupac `igra` (ili `karta`, ovisno o sadržaju – odluka pri izvedbi, zapis ovdje) |
| `ui_sprachen.spiel`, `sponsor_*`.`spiel/zielgruppe`, `gruppen_namen.zielgruppe`, `duell_*`.`zielgruppe` | `igra` ili `jezik` (duel → jezik, O4) |

Stare tablice `spiele`, `zielgruppen`, `spiel_zielgruppen` brišu se u 77-06 kad ih nijedna funkcija više ne čita.

## Koraci

1. SQL: nove tablice + RLS (čitanje svima, pisanje samo admin funkcijama), punjenje iz današnjih podataka.
2. Funkcije: `igra_laden(kod)`, `igre_aktivne()` (za Fahrgast), `igra_fuer_geraet(text[])` (uređaj `de-AT` → jezik `at` → prva aktivna igra s tim jezikom; inače `IG003…en`),
   admin: `admin_igra_speichern`, `admin_igra_neu` (sljedeći broj, šifra se slaže sama), `admin_karta_speichern`, `admin_jezik_speichern`.
3. Mreža (`netz_*`) prebaciti na kartu.

## Izvedeno 10. 12. 2026 ✅

- `Done/20261210200000_sprint77_04_karte_jezici_igre.sql`: tablice `karte` (DE, HR, GB – zona i pravila rute iz `spiele`), `jezici`
  (de, at, ch, hr, sr, bs, en – `ui_sprache`, `geraet`), `igre` (provjera da šifra = `IG` + broj + `-K-` + karta + `-L-` + jezik; jedna igra po paru karta + jezik).
- Igre: `IG001-K-DE-L-de`, `IG002-K-HR-L-hr`, `IG003-K-GB-L-en` (aktivne), `IG004-K-DE-L-hr` (neaktivna, izvor de-DE / 02); svima `prvi_dan_nr = 2595` (mijenja se u adminu).
- Mreža i polja: `netz_orte`, `netz_kanten`, `netz_texte`, `spiel_felder` – stupac `spiel` → **`karta`** (DE/HR/GB), veze na `karte`.
- Funkcije: `igra_laden`, `igre_aktivne`, `igra_fuer_geraet`; admin: `admin_igra_neu`, `admin_igra_speichern`, `admin_karta_speichern`, `admin_jezik_speichern`.
- `…200100_sprint77_04b`: uređaj s varijantom bez igre pada na osnovni jezik (de-AT → IG001, ne engleski). Provjera: de-AT/de-CH → IG001,
  hr-DE → IG002 (IG004 neaktivna), en-US/fr-FR → IG003.
- `spiel_regeln` (pravila igre, jedan redak `de`) i `ui_sprachen` ostaju; pravila prelaze na igru u 77-06/77-07.

## Gotovo kad

- `select * from igre` daje IG001-K-DE-L-de, IG002-K-HR-L-hr, IG003-K-GB-L-en (aktivne) i neaktivne igre.
- Mreža svih karata čita se po šifri karte.

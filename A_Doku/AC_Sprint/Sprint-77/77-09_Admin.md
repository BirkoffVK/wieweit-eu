# 77-09 – Admin: Igre, Karte, Rute, Paketi, Raspored, Testdaten

Dio Sprinta 77. Sve što igra koristi uređuje se u adminu (pravilo projekta).

## Nove i promijenjene kartice

| Kartica | Što | Danas |
|---|---|---|
| **Igre** (nova, Inhalte) | popis igara (šifra, karta, jezik, aktivna, Dan 1, izvori pitanja); „Nova igra“ – izbor karte i jezika, broj i šifra se slažu sami | `SpielNeu.tsx`, dio `Netz.tsx` (Spremi, Aktivna), `ZielgruppenBereit.tsx`, `Gruppen.tsx` |
| **Karte / Mreža** | kolodvori, veze, zona, pravila rute – po karti | `Netz.tsx` |
| **Rute** | popis ruta karte (šifra, start → cilj, km, koliko puta u rasporedu); „Složi N ruta“; „Nova ruta“ (prozor s kartom: start i cilj) | `Rute.tsx`, `RutenKarte.tsx` (rute po danima) |
| **Paketi** (nova) | popis paketa jezika (šifra, 8 pitanja, izvor/izdanje); „Složi N paketa“ | dio `Generator.tsx`, `PlanPitanja.tsx` |
| **Raspored** | čarobnjak: igra → od datuma + broj dana → rute (sljedeće neiskorištene ili ručno) + paketi → pregled → potvrda; tablica po danima s promjenom rute ili paketa za jedan dan | `PlanPitanja.tsx`, `Spielplan.tsx`, `Rute.tsx` (Promijeni) |
| **Izdanja** | izdanja po igri (izvori pitanja) | `Izdanja.tsx` (po skupini) |
| **Testdaten** | testni igrači i vožnje za **sve aktivne igre**; brisanje uključuje i goste bez vožnje | `Testdaten.tsx` (samo karta de) |

Izbornici „skupina“ u ostalim karticama (Fragen, Antworten, Bestand, Heute, Statistik, Editor) → **igra** ili **jezik** prema značenju
(statistika dana = igra; sadržaj pitanja = izvor/jezik).

## Koraci

1. Nove kartice Igre, Paketi; Rute i Raspored prerađeni; stare (`Gruppen`, `ZielgruppenBereit`, dio `Generator`) u `_arhiva`.
2. Tekstovi admina (de, en, hr) za nove kartice – `admin.*` ključevi u bazu.
3. Testdaten (`fahrt/testdaten.ts`) za sve igre.

## Izvedeno 10. 12. 2026 ✅ (kod; `tsc` prolazi; čeka build + deploy admina)

Kartice Inhalte (`components/Gruppe.tsx`): Antworten · Odgovori dana · Fragen · Izdanja · **Raspored** (/inhalte/spielplan/) · **Paketi** (/inhalte/pakete/, nova) ·
**Rute** · Bestand · **Igre i karte** (/inhalte/igre/, nova) · **Mreža**.
- **Igre i karte** (`components/Igre.tsx`): igre (sve; uređivanje naziva, kratkog imena, ulaza, aktivna, broj prvog dana 1000–9999, izvori pitanja
  izvor + izdanje), **nova igra** (karta + jezik → šifra se slaže sama); karte (naziv, zona, pravila rute, izvorni jezik, aktivna; nova karta);
  jezici (naziv, jezik sučelja, oznake uređaja; novi jezik). Baza `Done/20261210260000_sprint77_09_karta_jezik_admin.sql`: nova karta prima izvorni jezik,
  oznake uređaja se mogu isprazniti.
- **Raspored** (`components/Raspored.tsx`, omotač `Spielplan.tsx`): stanje igre (do kada, dana unaprijed, ruta karte, paketa jezika – upozorenje s
  poveznicom ako ih nema); **čarobnjak** od datuma + broj dana + „zamijeni postojeće“ (potvrda) → `admin_raspored_anwenden` po 10 dana s napretkom;
  tablica po danima (datum, broj dana 2595…, ruta, km, paket, vožnje) i **„Promijeni“** (ruta i/ili paket) za dan bez vožnji → `admin_raspored_tag`.
- **Paketi** (`components/Paketi.tsx`): paketi jezika igre po izvoru (šifra, izvor · izdanje, krug), klik → 8 pitanja s tekstom na jeziku igre;
  **„Složi pakete za igru“** → `admin_pakete_igra`.
- **Rute** (`components/Rute.tsx`, `RutenKarte.tsx`): izbor karte, popis ruta karte (šifra, polazište → cilj, kolodvori, km, izvor, „Na karti“),
  **„Složi N ruta“** (Edge `rute`), **„Nova ruta“** na karti (Edge `ruta_neu`: prijedlog / drugi prijedlog / spremi). Obris karte iz `web/data/karte_<karta>.json`.
- **Mreža** (`components/Netz.tsx`): izbor karte; sve `admin_netz*` sa šifrom karte; postavke igre uklonjene – sažetak karte + „Uredi kartu“ (Igre i karte).
- **Testdaten** (`components/Testdaten.tsx`) – **čarobnjak** (Kresimir 10. 12.): igra → raspon od–do (**i budući dani**; prikaz koliko dana ima raspored) →
  svi parametri (registrirani, gosti, vožnji po danu, lige, duelli, udjeli jezika, testni računi) s objašnjenjem → pregled → pokreni (napredak) → rezultat;
  brisanje zasebno. Edge `testdaten.ts`: korak `tag` i duelli/lige primaju buduće datume; brisanje preračunava statistiku i budućih dana.
- `lib/orte.ts`: nazivi kolodvora po karti (šifra igre → karta).
- Tekstovi: 175 novih ključeva (de/en/hr) u `web/texte-admin/`, 80 zastarjelih obrisano.
- U `_arhiva/kod_2026-12-10/admin-app/components/`: `PlanPitanja.tsx`, `Generator.tsx`, `SpielNeu.tsx`, `ZielgruppenBereit.tsx`.
- Otvoreno za kasnije: izbornici „skupina“ u Fragen / Antworten / Bestand / Editor ostaju po **izvoru** pitanja (katalog) – rade; broj korištenja rute
  u rasporedu (admin_rute) i `admin_testdaten_stand` po igri – sitnice; sljedeći sprint: čarobnjaci za ostale poslove u adminu (Kresimir 10. 12.).

## Gotovo kad

- Iz admina se bez SQL-a može: napraviti igru, složiti rute i pakete, složiti raspored za 30 dana, promijeniti rutu ili paket jednog dana, napraviti i obrisati testne podatke.

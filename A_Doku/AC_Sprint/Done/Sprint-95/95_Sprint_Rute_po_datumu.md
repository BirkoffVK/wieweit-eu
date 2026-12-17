# Sprint 95 - Rute: dva gumba (Obriši, Složi rute), ruta po karti i datumu

Dogovor s Kresimirom 17. 12. 2026. Dvije odvojene radnje, ista komponenta u čarobnjaku Nova karta, čarobnjaku lige (KO / IR / nac) i Inhalte › Rute.
Pitanja (paketi) se ni u jednoj radnji ne diraju.

## Gumb 1 - Obriši rute
- Briše sve rute karte. Ostaju samo rute dana s vožnjama (povijest igrača).
- Dani bez vožnji ostaju (s pitanjima), ali bez rute - igra ih ne nudi dok ne dobiju rutu.

## Gumb 2 - Složi rute (postojeći generator)
- Polja: **od datuma** (i prošlost), **broj dana**, kvačica **„Pregazi dane bez vožnji“**.
- Za svaki datum jedna nova ruta, ista za sve igre karte (neovisno o jeziku). Upisuje se u plan karte i na dan, ako dan postoji.
- Preskače: dane s vožnjama; bez kvačice i datume koji već imaju rutu.

## Stanje 17. 12. 2026
95-01…03 izvedeni i deployani (SQL u `migrations/Done/` 20261217100000 / 110000 / 120000, Edge `fahrt`, admin). Plan karte napunjen iz sadašnjih
dana (420 datuma, 13 karata). Uklonjeno: `raspored_naechste_ruta`, `admin_raspored_rute_zamijeni`, `admin_rute_nekoristene_brisati`,
`admin_rute_bez_voznji`, `admin_raspored_bez_voznji`. Komponenta: `RutenDerKarte` + `rutenSlozen` (Rute.tsx) u Karta.tsx, Liga.tsx, Inhalte › Rute, Raspored.tsx.

## Izvedba
- **95-01 SQL:** `rute_plan (karta, datum, ruta)` (prijenos sadašnjih ruta dana); `daily_offers.ruta` smije biti prazna (dan bez rute se ne nudi);
  `admin_rute_obrisati(karta)`; `rute_plan_upisati(karta, od, rute[], pregazi)`; raspored uzima rutu iz plana; stare funkcije
  (`admin_raspored_rute_zamijeni`, `admin_rute_nekoristene_brisati`, `admin_rute_bez_voznji`, `admin_raspored_bez_voznji`) van; tekstovi de / en / hr.
- **95-02 Edge `fahrt` `rute`:** parametri `od`, `dana`, `pregazi`; generira i upisuje u plan.
- **95-03 Admin:** jedna komponenta (Rute.tsx) u Karta.tsx, Liga.tsx, Inhalte › Rute, Raspored.tsx; build + deploy.

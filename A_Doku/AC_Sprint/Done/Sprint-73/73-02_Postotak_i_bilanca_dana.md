# 73-02 Postotak osvojene trase i bilanca dana

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlja 3.5, 4.1, 6.1.
Aplikacija: `B_App/web`. Tekstovi: da (de master + svi jezici).

## Odluka Kresimira (8. 12.)

> Mijenja se **oznaka**, ne mjera. Mjeri se udaljenost u km od maksimalno moguće trase; statistike i prikazi su u % osvojene trase.

## Što je viđeno (dan 38, Magdeburg → Saarbrücken, 700 km)

- Kartica: „355 km bis Bamberg“, „6 Felder erobert ⓘ“, **„60 % ⓘ · der Strecke erobert“** (hr: „60 % · trase osvojeno“).
- ⓘ uz postotak objašnjava postotak kao **6 od 10 dohvatljivih polja**.
- 355 km od 700 km = 51 %, ne 60 %.

Dakle oznaka („der Strecke“), objašnjenje ⓘ („polja“) i odluka („km od maksimalno moguće trase“) trenutno govore tri različite stvari.

## Nalazi

| # | Nalaz | Snimke | Što napraviti | Gdje (pretpostavka) |
|---|---|---|---|---|
| 1 | Oznaka i ⓘ ne opisuju isto što i odluka. | [bilanca de](../Sprint-72/snimke/gost-de-mob-21-tagesbilanz-vrh.jpg) · [ⓘ objašnjenje](../Sprint-72/snimke/gost-de-mob-25-postotak-objasnjenje.jpg) · [danas hr pc](../Sprint-72/snimke/prij-hr-pc-01-danas.jpg) | **Prvo u kodu pročitati kako se postotak stvarno računa** (brojnik i nazivnik). Zatim uskladiti oznaku i tekst ⓘ s odlukom: „% maksimalno moguće trase (km)“. Ako kod računa polja, a ne km – **stati i javiti Kresimiru**, ne mijenjati mjeru bez pitanja. | `web/components/spiel/Tagesbilanz.tsx`, `web/lib/spieldaten.ts`; ključevi teksta uz postotak |
| 2 | **„355 km bis Bamberg“**, a putni dnevnik i „Durchfahren“ završavaju na Bayreuthu. Na PC karti redoslijed je Jena → Bayreuth → Bamberg. | [bilanca vrh](../Sprint-72/snimke/gost-de-mob-21-tagesbilanz-vrh.jpg) · [dnevnik](../Sprint-72/snimke/gost-de-mob-23-tagesbilanz-dnevnik.jpg) · [karta pc](../Sprint-72/snimke/prij-de-pc-01-heute.jpg) | Provjeriti koji je kolodvor zadnji dosegnut i zašto dnevnik staje jedan ranije (ili kartica ide jedan dalje). Jedan izvor za oba prikaza. | `Tagesbilanz.tsx`, `Fahrtenbuch.tsx` |
| 3 | Lomljenje: „+46 km“ („km“ sam u redu), „Stufe 1“ / „razina 1“ sam u redu. | [odgovor](../Sprint-72/snimke/gost-de-mob-05-odgovor1-karta.jpg) · [bilanca hr](../Sprint-72/snimke/gost-hr-mob-01-bilanca-vrh.jpg) | Nerazdvojni razmak između broja i jedinice / riječi i broja (`white-space: nowrap`). | `spiel/Teile.tsx`, `globals.css` |
| 4 | Naslov „FAHRT DES TAGES · TAG 38 / EINE FAHRT PRO TAG ⓘ“ lomi se nespretno na mobitelu. | [heute](../Sprint-72/snimke/gost-de-mob-01-heute-uvod.jpg) | Dva namjerna retka (prijelom na „·“), ⓘ uz drugi. | `Spiel.tsx` / `spiel/Teile.tsx` |

## Ne dirati

Bilanca počinje od vrha, datum / trasa / km na mobitelu, snimka vožnje (prvi prolaz cijela trasa, drugi izbliza), „Fahrten sichern“ s rečenicom – potvrđeno da radi.

## Gotovo kad

- Oznaka, ⓘ i Statistika („Ø pro Tag“, „Bester Tag“) opisuju isti postotak istim riječima, na de / hr / en.
- Kolodvor u „… km bis X“ jednak je zadnjem retku dnevnika.

## Izvedeno (8. 12. 2026)

**Nalaz u kodu:** postotak se računao kao **površina** osvojenih polja ÷ površina svih polja do kojih je trasa mogla stići (`lib/felder.ts` `wertung`) – ni km ni broj polja. Kresimir (8. 12.): **sve prebaciti na duljinu** i preračunati stare vožnje.

**02a – izračun (kod)**
- `web/lib/fahrt.ts` `endeBerechnen`: `proz = 100 × prijeđeni km ÷ duljina trase`; polja / km² ostaju (karta, „N Felder erobert“). `RECHEN_VERSION` 2 → 3.
- `npm run supabase:sync` izveden → `supabase/functions/_shared/lib/fahrt.ts` usklađen.
- `web/lib/speicher.ts`: komentar. „Deutschland erobert“ / „Tvoja karta“ ostaju površina (udio Njemačke, ne trasa).

**02b – stare vožnje (SQL)** `supabase/migrations/20261208180000_sprint73_02b_proz_po_km.sql`
- `journeys.hin_result.proz` (i `hin_result_start`) = km ÷ `full_day.trasse.km`, `calc_version = 3`; radar ostaje 0.
- iznova složeni: `fahrt_histogramm` (hin), `daily_summary.hin_proz_avg`, `statistik_tag` (`proz_schnitt`, `proz_summe`).
- Erfolgi / Bahnpunkte se ne diraju (osvojeno ostaje). Na `journeys` postoje samo okidači za INSERT – izmjena ih ne pokreće.
- Provjereno 8. 12. (samo čitanje): 3.911 vožnji, sve imaju km i duljinu trase; Ø 81,0 % (površina) → 76,6 % (km).

**02c – tekstovi (SQL)** `supabase/migrations/20261208181000_sprint73_02c_tekstovi_proz.sql` + `web/texte/{de-DE,hr-HR,en-GB}.json`
- `tipp.prozent` – de „So viel deiner heutigen Strecke hast du geschafft – gemessen in km.“ / hr „Koliki je dio današnje trase prijeđen – mjereno u km.“
- `bilanz.proz_oznaka` – „der Strecke geschafft“ / „trase prijeđeno“ / „of the route covered“
- `bilanz.erobert`, `teilen.erobert`, `klient.erobert` (Worker), `fahrtenbuch.der_moeglichen_flaeche` – „{proz} der Strecke“ / „{proz} trase“ / „{proz} of the route“
- `regeln.r3` – „… Gewertet wird, wie viel der Strecke du schaffst – in km.“
- `stat.schnitt_tag` – „Ø Strecke pro Tag“ / „Ø trase po danu“ / „Ø route per day“ („Bester Tag“ ostaje)
- ostalih 46 jezika: `veraltet = true` → **prevesti u adminu: Übersetzung › Batch** (prevodi nedostajuće i zastarjele).

**02d – ostali nalazi (kod)**
- **#2 Bamberg / Bayreuth:** „… km bis X“ pokazivao je *polje* u kojem je vlak stao (vlak je stao u polju Bamberga prije samog kolodvora), a dnevnik kolodvore kroz koje je prošao. `components/spiel/Tagesbilanz.tsx`: jedan izvor `durchfahren` → „km bis X“, dijeljeni tekst, oznaka na karti i „Durchfahren“ = zadnji stvarno dosegnuti kolodvor. Endstation (polje) u bazi i statistici ostaje.
- **#3 prijelomi:** `web/lib/spieldaten.ts` nova `fest()` – razmak uz broj nerazdvojan; primijenjeno u `kmText`, `km2Text`, `prozText` (svi prikazi km / %), te „· ukupno 1.402 · razina 9“ i „noch N bis Stufe X“ (`components/Erfolge.tsx`).
- **#4 naslov kartice dana:** `web/app/globals.css` – na mobitelu dva retka („Fahrt des Tages · Tag 38“ / „Eine Fahrt pro Tag ⓘ“), bez prijeloma unutar dijela; ⓘ uz drugi.
- `npx tsc --noEmit` bez grešaka.

**Izvedeno na produkciji (Claude, 8. 12., na zahtjev Kresimira)**
1. ✅ Deploy Edge funkcije `fahrt` (`npx supabase functions deploy fahrt --remote=… --use-api`).
2. ✅ `…73_02b_proz_po_km.sql` – provjera: 3.910 vožnji `calc_version 3`, Ø 76,6 %, max 100; 1 vožnja s radarom ostaje v2 / 0 %. Dan 38: 50,8 % (355 / 700 km); histogram i `daily_summary` usklađeni.
3. ✅ `…73_02c_tekstovi_proz.sql` – de / hr / en upisani, ostali jezici `veraltet`. Obje datoteke premještene u `migrations/Done/`.

4. ✅ `…73_02c2_prijevod_proz.sql` (Done/) – Claude preveo 8 ključeva za 32 jezika + ⓘ za es-MX i sr-ME (qa = 'ki'); provjera: 0 zastarjelih. Zrcala `web/texte/*.json` usklađena; varijante bez vlastitog retka nasljeđuju osnovni jezik. Batch u adminu nije potreban.

**Još za Kresimira**
- Build igre (`npm run build`) pa worker (`npm run deploy`).

**Otvoreno:** lokalno spremljeni rezultati gosta (preglednik, `wieweit:de:ergebnisse`) ostaju po površini dok se dan ne odigra ponovno – samo prikaz na uređaju gosta, baza je ispravna.

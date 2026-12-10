# Sprint 77 – Čista baza i vlastite šifre (karta · jezik · igra · ruta · paket · raspored)

Složeno 10. 12. 2026 prema razgovoru s Kresimirom. Status: **nacrt za pregled – ništa se ne izvodi prije potvrde.**

## Zašto

Danas isti ključ nosi više značenja: `de` je istovremeno igra, karta, jezik i država (`daily_offers.country` je zapravo igra),
a **dan** je istovremeno datum, ruta i paket pitanja (`tag_trassen` = `(spiel, datum)`, pitanja = `(dan, ciljna skupina)`).
Zato svaka promjena jezika ili karte dira sve ostalo, a pravilo „skupina = jedna karta“ nigdje nije provedeno
(10. 12. obrisan ostatak: 31 dan + 37 paketa hr-HR na njemačkoj karti).

Kresimir 10. 12.: „Kad pišemo HR velikim slovima to je karta, hr malim slovima to je jezik.“ Ruta i paket pitanja ne smiju imati datum
u ključu – tek **igra** spaja datum, rutu i pitanja. Tako dobivamo potpunu autonomiju u organiziranju podataka i jasne pojmove.

## Odluke Kresimira (10. 12. 2026)

1. **Čista baza:** sve što je sada u bazi od igranja je razvoj – **svi računi, vožnje, dani, rute, paketi i statistike smiju se obrisati**.
   **Admin račun ostaje** (`kontakt@wieweit.com`, tablica `admins`) – ne dira se.
2. **Čuva se sadržaj:** pitanja (Vožnja, Duel, Lernen) s prijevodima, kolodvori i mreža s prijevodima, tekstovi sučelja i sve ostalo ručno uređeno.
3. **Duel ed_01** mora biti sačuvan **izvan baze** (datoteka) – ne mora biti u bazi, ali pitanja se ne smiju izgubiti.
4. **Pravilo slova:** VELIKA = karta (`HR`, `DE`, `GB`, `AT`, `CH`), mala = jezik (`hr`, `de`, `en`, `at`, `ch`, `sr`, `bs`).
   Varijante su vlastiti jezik: de-AT → `at`, de-CH → `ch`.
5. **Ruta** = karta + kolodvori + start + kraj, **bez datuma**; šifra nosi prefiks karte.
6. **Paket pitanja za vožnju** = šifre pitanja i odgovori, **bez datuma**; pitanja nose jezik na kojem su napisana.
7. **Igra** = karta koju prikazuje + jezik pitanja, šifra **`IG001-K-HR-L-hr`** (broj · karta · jezik). Igra je matični podatak:
   igrač je bira u **Fahrgastu**, a sve ostalo (vožnja, duel, statistika, Worker, admin) čita njezine postavke. Igra zamjenjuje ciljnu skupinu.
8. **Raspored:** za jedan dan sprema se igra → ruta + paket.
9. **Bez kontrola ponavljanja:** ista ruta i isti paket smiju se pojaviti na više dana; nema provjere u bazi koja bi to branila.
10. **Stare vožnje se ne mijenjaju:** vožnja pamti datum, igru, rutu i paket koje je stvarno igrala, te rezultat.
11. Za ovo treba i **promjena admina**.

## Novi model

| Pojam | Šifra (primjer) | Sadrži | Danas |
|---|---|---|---|
| **Karta** | `HR` | naziv, država, zona, pravila rute (min/max km, zračna linija), kolodvori i veze (`netz_*`) | `spiele` (dio) |
| **Jezik** | `hr` | naziv, jezik sučelja koji mu odgovara (`at` → `de-AT`), oznake uređaja koje vode na njega (`de-AT` → `at`) | `zielgruppen.sprache` |
| **Igra** | `IG002-K-HR-L-hr` | broj, karta, jezik, naziv, aktivna, Dan 1, izvori pitanja (izdanja), redoslijed u izborniku, ostale postavke igre | `spiele` + `zielgruppen` + `spiel_zielgruppen` |
| **Ruta** | `HR-R00042` | karta, start, kraj, kolodvori redom, km, zračna linija | `tag_trassen` (ključ s datumom) |
| **Paket** | `hr-P00017` | jezik, 8 pitanja redom (šifra pitanja + jezik), krug (miješanje) | `tag_pakete`, `daily_offer_gruppe` |
| **Raspored (dan igre)** | – | igra + datum → ruta + paket; dan N; objavljeni oblik dana (javni i puni) | `daily_offers` (+ `daily_offer_gruppe`) |
| **Vožnja** | – | igrač, datum, igra, ruta, paket, rezultat | `journeys` (veza samo na dan) |

Primjeri igara (početno stanje nakon 77-04):

| Igra | Karta | Jezik | Danas | Stanje |
|---|---|---|---|---|
| `IG001-K-DE-L-de` | DE | de | de-DE na karti de | aktivna |
| `IG002-K-HR-L-hr` | HR | hr | hr-HR na karti hr | aktivna |
| `IG003-K-GB-L-en` | GB | en | en-GB na karti gb | aktivna |
| `IG004-K-DE-L-hr` | DE | hr | hr-DACH | neaktivna |
| … | | | | neaktivne dok nema karte ili sadržaja (AT, CH, RS, BA) |

Posljedice:
- **Raspored ima jedan redak po igri i datumu**, pa sve što danas visi o danu (`daily_offer_id`: ljestvica, brojači, moderacija, statistika)
  automatski postaje „po igri i datumu“. Logika „glavna skupina / skupina / prijevod“ (`daily_offer_gruppe`, `tag_gruppe_waehlen`,
  `tage_gruppe_zg`, prijevod dana u Edgeu) **nestaje**.
- **Ljestvica dana = igra + datum** – ista ruta i ista pitanja, uvijek poštena. Ostale ljestvice (karta, ruta, pitanje, liga, mjesec)
  računaju se iz vožnji kad zatrebaju; vožnja i odgovori spremaju sve činjenice (vidi 77-06).
- Rijetkost odgovora i bodovi zapisuju se u vožnju kad je gotova – kasniji preračun statistike ne mijenja staru vožnju.

## Podsprintovi

| # | Što | Dokument |
|---|---|---|
| 77-01 | Duel ed_01: izvoz iz baze u datoteke (svi jezici), provjera, brisanje iz baze | `77-01_Duel_ed01_izvoz.md` |
| 77-02 | Reset baze: svi računi osim admina, igranje, plan igre, statistike | `77-02_Reset_baze.md` |
| 77-03 | Ostaci razvoja: odbačene tablice i funkcije | `77-03_Ostaci_razvoja.md` |
| 77-04 | Matični podaci: karte, jezici, igre (šifre) | `77-04_Maticni_podaci.md` |
| 77-05 | Rute i paketi sa šiframa, generatori | `77-05_Rute_i_paketi.md` |
| 77-06 | Raspored (dan igre) i vožnja; funkcije u bazi | `77-06_Raspored_i_voznja.md` |
| 77-07 | Edge `fahrt` i Worker čitaju igru | `77-07_Edge_i_Worker.md` |
| 77-08 | Igra: izbor igre u Fahrgastu | `77-08_Igra_Fahrgast.md` |
| 77-09 | Admin: Igre, Karte, Rute, Paketi, Raspored, Testdaten | `77-09_Admin.md` |
| 77-10 | Ponovno slaganje kroz admin i provjera | `77-10_Slaganje_i_provjera.md` |

**Redoslijed:** 01 → 02 → 03 (čista baza) → 04 → 05 → 06 (baza) → 07 → 08 → 09 (kod) → **jedan zajednički deploy** → 10.
Između 06 i deploya igra ne radi – to je u redu jer nije produkcija (Kresimir 10. 12.).
SQL izvodi Claude (`npx supabase db query --remote`), izvedeno u `migrations/Done/`; build i deploy Kresimir.

## Odluke O1–O6 (prije početka 77-04)

Kresimir 10. 12.: **O1, O2, O4, O5 potvrđeni** kako je predloženo.
- **O3:** adresa nosi **oznaku karte** (`/de/`, `/hr/`, `/gb/` – i stranice kolodvora iz Workera), a sve prikazuje na igračevu **jeziku sučelja**
  i **jeziku pitanja**. Igra `IG004-K-DE-L-hr` je na `/de/`. Tko želi drukčiju kombinaciju (npr. sučelje en, pitanja hr, karta DE) – mora moći.
- **O6:** **zona na karti** (igra je nasljeđuje). **Dan 1 se ne prikazuje kao 1:** igra ima **broj prvog dana** – nevažan četveroznamenkasti broj
  (npr. 2595 ili 3678), da igra ne izgleda „friško“. Redni broj dana = broj prvog dana + broj dana od prvog datuma u rasporedu.
Sponzori se prodaju po igri (77-02: `sponsor_buchungen` se briše).

| # | Pitanje | Prijedlog Claudea |
|---|---|---|
| O1 | **Šifra pitanja s jezikom.** Katalog danas: `kat_hrhr_e02_01_01_13` = izvor (hr-HR) + izdanje + šifra; tekst je u tri jezika (de, en, hr). | Katalog (sadržaj, skupina A) ostaje kakav jest. Paket ima jezik u šifri (`hr-P00017`), a pitanje u paketu je **šifra + jezik paketa** – tekst se uzima na tom jeziku. Preimenovanje šifri u katalogu (npr. `hr-…`) zasebno, kasnije, ako zatreba. |
| O2 | **Nazivi tablica.** | Nove tablice po novim pojmovima: `karte`, `jezici`, `igre`, `rute`, `pakete`. `daily_offers` ostaje fizički (veze iz ~25 tablica i ~60 funkcija), ali dobiva stupce `igra`, `ruta`, `paket` i u dokumentaciji se zove **raspored**. `spiele`, `zielgruppen`, `spiel_zielgruppen`, `tag_trassen`, `tag_pakete`, `daily_offer_gruppe(_content)` se brišu. |
| O3 | **Adresa igre.** Danas `/de/`, `/hr/`, `/gb/` biraju kartu. | Igra se pamti u profilu (prijavljeni) ili na uređaju (gost). Putanje ostaju kao ulaz: `/hr/` → prva aktivna igra karte HR, ako igrač još nije izabrao. Stranice kolodvora (`/hr/kolodvor/…`) ostaju po karti i jeziku. |
| O4 | **Duel i lige.** | **Duel po jeziku igre** (`hr` igra protiv `hr`; pitanja duela po jeziku: de, at, ch, hr, sr, bs, en). **Liga po igri** (ista ruta i pitanja → poštena tablica). |
| O5 | **Izvori pitanja igre.** Danas `zielgruppen.izdanja` (npr. `02`). | Igra ima popis izvora: izvor (današnja oznaka u katalogu, npr. `de-DE`) + izdanje. Npr. `IG004-K-DE-L-hr` uzima `de-DE / 02` na hrvatskom. |
| O6 | **Zona i Dan 1.** | Zona na karti (igra je nasljeđuje), Dan 1 na igri. |

## Što se ne radi u ovom sprintu

- Ljestvica po karti (svi jezici zajedno) – kasnije, iz podataka vožnji.
- Preimenovanje šifri pitanja u katalogu i duelu (O1) – posebna odluka.
- Novi jezici i karte (AT, CH, RS, BA) – igre se mogu upisati kao neaktivne; sadržaj i karte prema planu jezika.
- Lernen – ne dira se (Kresimir 9. 12.).

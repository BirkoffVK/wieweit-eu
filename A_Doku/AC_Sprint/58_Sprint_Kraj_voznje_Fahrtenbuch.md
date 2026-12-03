# 58 — Sprint: Kraj vožnje otvara Fahrtenbuch

> **Stanje:** **izvedeno 2. 12. 2026** (Kresimir je na mobitelu prijavio da se nakon vožnje ništa ne otvara – zato odmah, prije 57). Provjereno lokalno
> (Edge, 390 px, `NEXT_PUBLIC_WIEWEIT_LOKAL=1`): vožnja do kraja → „Zur Tagesbilanz“ → Fahrtenbuch otvoren i u vidu, bez grešaka u konzoli; ponovno učitavanje → zatvoren.
> Kod: `Partie.tsx` (`frisch`), `Tagesbilanz.tsx` (`buchRef`). Usput ispravljeno: na računalu (≥ 900 px) natpisi karte bili su na rubu prozora (56-02: `position: static` → `relative`).
> Prvotno: Redoslijed (odluka Kresimira 2. 12. 2026): **56 sučelje → 57 karte → 58 kraj vožnje**.
> Kresimir 2. 12.: „kada se završi vožnja igra treba otvoriti Fahrtenbuch i fokusirati se na to.“ Potvrđeno istog dana („i da kraj vožnje“).

## 1. Sada

Na kraju dnevne vožnje igra pokazuje **Tagesbilanz** (`web/components/spiel/Tagesbilanz.tsx`): rezultat → Teilen → „Noch Lust?“ → Bahnpunkte,
usporedba → „Entdecke deine heutige Strecke“ → **Fahrtenbuch** (`<details className="strecke-heute fb-buch">`). Fahrtenbuch je od 25. 11.
**uvijek zatvoren** pri učitavanju (odluka iz testa 24./25. 11.) i stoji nisko na stranici – igrač ga lako propusti.

## 2. Novo

- **Odmah nakon zadnjeg odgovora dnevne vožnje** Fahrtenbuch dana je **otvoren**, a stranica se **pomakne na njega** (glatko; fokus na naslov
  zbog tipkovnice i čitača zaslona). Rezultat (postotak) ostaje vidljiv gore – na mobitelu kao sažeti redak iznad Fahrtenbucha.
- Ovo **zamjenjuje** pravilo „pri učitavanju uvijek zatvoren“ samo za trenutak završetka vožnje. Kad se Tagesbilanz kasnije ponovno otvori
  (povratak isti dan, Reisen, stari dan iz Fahrtenbucha), ostaje dosadašnje ponašanje (zatvoren).
- Vrijedi za glavnu igru i Regio; ponovna vožnja „nur zum Spaß“ (37-13) isto otvara svoj Fahrtenbuch.

## 3. Koraci

| Korak | Što |
| --- | --- |
| **58-01** | `Tagesbilanz`: prop „upravo završeno“ iz toka vožnje → `<details open>` + `scrollIntoView` / fokus; ostalo nepromijenjeno |
| **58-02** | Test: mobitel (360 px) i računalo – vožnja do kraja, Fahrtenbuch otvoren i u vidu; povratak na Tagesbilanz → zatvoren |

## 4. Otvoreno

1. ~~Redoslijed odjeljaka~~ – riješeno u 56-05a (2. 12.): Fahrtenbuch je odmah ispod duela i reda liga, ostalo je u „Više o danu“. Zapis: ostaje li Teilen / Bahnpunkte iznad Fahrtenbucha (pomak preko njih), ili Fahrtenbuch dolazi odmah ispod rezultata?
   Prijedlog: **odmah ispod rezultata**, Teilen i ostalo ispod – uskladiti sa 56-05 (obrazac stranice Tagesbilanz).

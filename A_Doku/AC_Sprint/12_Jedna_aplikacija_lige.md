# 12 — Jedna aplikacija za sve lige (refaktoring Spiel.tsx)

## Odluke Kresimira (20. 11. 2026)
- **Jedna aplikacija:** Bundesliga i Regio lige u istoj igri i na istoj stranici; liga se bira u igri, bez ponovnog
  učitavanja (varijanta 2 – ne zasebne izvedbe po ligi s poveznicama).
- **Refaktoring `web/components/Spiel.tsx`** sada, zajedno s prelaskom na aktivnu ligu.
- **Rückfahrt izbaciti** iz koda igre (glavna igra samo Hinfahrt od 20. 11., Regio nikad nije imao); stari kod u
  `_tmp`, ništa se ne briše.
- **Fahrtenbuch: sve lige u jednom kalendaru** (dan s oznakom po ligi; dodir otvara vožnje toga dana).
- **Provjera:** Claude smije za ovaj zahvat napraviti build i proći glavne tijekove u svom pregledniku (playwright,
  u svom okruženju).
- Arhitektura mora biti spremna za **dvoboj** i **pozivnice u privatne lige** (vidi 06b odluke): aktivna „igra“
  nije samo Bundesliga/Regio nego kasnije i privatna liga (tablica nad Bundesligom) te dvoboj (vlastita pitanja).

## Prijedlog provedbe (Claude, 20. 11. 2026)
1. Aktivna liga kao stanje igre: Bundesliga ugrađena (brzo prvo otvaranje), Regio podaci i karta se učitavaju tek
   kad se liga odabere (`data/spiele/<liga>.json` bez odgovora); kod promjene lige igra se iznova složi.
2. Sve vrijednosti koje se sada računaju jednom pri učitavanju (mreža, polja, pravila, Tag 1, ključevi u pregledniku)
   postaju vrijednosti aktivne lige.
3. `components/spiel/`: ljuska (prikazi, liga), Partie (tijek dana), spremanje na server, Tagesbilanz, Auswertung,
   sitni dijelovi.
4. Adrese: igra na `/`, liga u igri; `/de/regio/<ime>/` ostaje ulaz koji otvara istu igru s tom ligom
   (Google, stare poveznice). Kasnije isto za pozivnicu (`/liga/<kod>`) i dvoboj (`/duell/<kod>`).
5. Izbornik liga uz „Tag N“: Bundesliga, Nord, Ost … sa ✓ (danas odigrano) i 🔒 (bez prava); kasnije i privatne lige.

## Redoslijed
Najprije zatvoriti test kupnje 06b (Paddle), zatim ovaj refaktoring; zatim pozivnice → dvoboj → privatne lige → Zeitreise.

## Što je ugrađeno (20. 11. 2026)
- **Aktivna liga:** `web/lib/liga.ts` (žive vrijednosti D, ST, FM, KARTE, SPIEL_ID, REGIO, SPEICHER_PREFIX; `ligaLaden`,
  `ligaSetzen`, `LIGA_EVENT`, `ligaAusUrl`). `lib/spieldaten.ts` ih samo prosljeđuje, pa ostali kod uvozi kao prije.
  Pravilo: podatke lige čitati pri iscrtavanju ili u funkciji, nikad u konstanti modula (`speicher.ts`, `server.ts`,
  `Karte.tsx`, `Ansichten.tsx` prepravljeni).
- **Podaci:** `build-data` piše `public/daten/<liga>.json` i `karte_<liga>.json` za sve lige (u Supabase načinu bez
  odgovora); u igru je ugrađena uvijek glavna igra (`data/spiel.json`, `data/karte.json`). `public/daten/` je u .gitignore.
- **Igra:** `components/Spiel.tsx` = ljuska (učitavanje lige, `key = liga`, prikazi, Regio zaključavanje);
  `components/spiel/` = `Partie` (dan, samo Hinfahrt), `Tagesbilanz`, `Antworten` (popis odgovora, kandidatura),
  `Teile` (zaglavlje igre, karta, legenda, brojač, tekst pitanja), `allgemein` (ključevi, Tag N po ligi, pomoćne).
  Stari kod: `web/_tmp/Spiel-vor-refaktoringa-2026-11-20.tsx.txt`. `lib/fahrt.ts` (dijeli se sa serverom) nije diran –
  server i dalje poznaje Rückfahrt za stare vožnje.
- **Izbornik liga** (`components/LigaWahl.tsx`) u zaglavlju svih prikaza: ✓ danas odigrano (ovaj uređaj), 🔒 bez prava;
  usred vožnje skriven (promjena lige bi prekinula vožnju). Na mobitelu: „Regio“ se izostavlja, tema je u Mehr, Tag u karti.
- **Adrese:** `/` Bundesliga, `/de/regio/<ime>/` (statično, `app/de/regio/[regio]/page.tsx`); promjena lige mijenja adresu
  bez ponovnog učitavanja, natrag u pregledniku vraća prethodnu ligu. Mehr → „Ligen“ mijenja ligu u igri.
- **Fahrtenbuch:** vožnje svih liga u jednom kalendaru (oznake B/N/O/W/S/By), dan pokazuje vožnje svih liga; imena stanica
  iz lige vožnje. Bilanca u Fahrgastu = aktivna liga („Region erobert“ u Regio). `meineFahrten()` vraća sve lige (polje spiel),
  `serverFahrt(datum, spiel?)`.
- **Build:** jedan build (`npm run build` = `npm run build:alle`); `npm run regio -- nord mobil` sada samo pokreće
  `npm run mobil` (liga u igri ili `/de/regio/nord/`). Sve Regio ulazne stranice su u buildu (zaštita: Abo/proba).
- **Provjera (Claude, svoje okruženje, lokalni način):** tsc, next build (/, /de/regio/{nord,ost,west,suedwest,bayern});
  playwright: vožnja Bundesliga (8 pitanja) → Tagesbilanz; promjena na Regio Nord (adresa /de/regio/nord/, Tag 1,
  6 pitanja) → Tagesbilanz; natrag → Bundesliga; ✓ u izborniku za obje lige; izravno /de/regio/bayern/; Mehr → Ligen;
  Karte i Regeln u Regio; mobitel 360–414 px (zaglavlje stane). Nema grešaka u konzoli.
  **Nije provjereno (treba server):** Fahrtenbuch svih liga, Regio zaključavanje s Aboom/probom, službena vožnja.

## Testna lista (Kresimir)
1. `npm run mobil` (build-data se pokreće sam) → igra otvara Bundesligu; gore desno izbornik „Bundesliga ▾“.
2. Izbornik → Regio Nord: bez ponovnog učitavanja, adresa `/de/regio/nord/`, Tag 1, karta regije.
   Bez Aboa/probe: stranica „Regio-Ligen gibt es mit dem Abo“; s Aboom: 6 pitanja → Tagesbilanz.
3. Natrag u pregledniku → Bundesliga; izbornik pokazuje ✓ kod odigranih liga, 🔒 kod liga bez prava.
4. `http://localhost:3000/de/regio/bayern/` izravno → Regio Bayern.
5. Usred vožnje (pitanje) izbornika nema; nakon Tagesbilanza opet je tu.
6. Bundesliga vožnja do kraja (službena vožnja na serveru): Tagesbilanz bez Rückfahrta, „Ergebnis teilen“ bez Rück reda.
7. 👤 Fahrgast → Fahrtenbuch: vožnje Bundeslige i Regio u istom kalendaru (oznake B/N…); dan s dvije vožnje pokazuje obje;
   detalji Regio vožnje s imenima regionalnih kolodvora. Bilanca pokazuje samo aktivnu ligu.
8. Mehr → Ligen → odabir lige; Mehr → „Fahrplanänderungen“ ima unos od 20.11.
9. Mobitel: zaglavlje stane (liga, ?, 👤), izbornik se otvara preko sadržaja.
10. Za objavu: `npm run build:alle` → `web/out/` sadrži `/`, `/de/regio/<ime>/` i `out/daten/`.

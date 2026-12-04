# Nastavak – 4. 12. 2026 (večer)

> Stanje kad je Kresimir stao (u vlaku). **Ništa iz 61-03 deploya i 61-04 još nije pokrenuto.**

## Gotovo danas

- **60-11 čišćenje** Regio / Rückfahrt – izvedeno i objavljeno (SQL `20261204130000_sprint60_11_regio_aus_der_basis.sql` pokrenut, deploy gotov).
- **Lagana pitanja iz Lernena** – otpada (ABCD ne ide u „Fahren“); zapisano u dokument 61.
- **61-01** ✅ paketi pitanja u bazi – `pakete_erzeugen('de')` → 139 paketa.
- **61-02** ✅ trase dana – `tag_trassen` + `npm run trassen` (400 dana od 1. 11. 2026).
- **61-03** SQL pokrenut (`20261204160000_sprint61_03_tag_erstellen.sql`: `tag_erstellen`, `tage_erzeugen`, admin funkcije, noćni posao 00:10 UTC).
  Admin kod (Generator u Inhalte › Bestand) napisan – **build + deploy admina NIJE napravljen**.
- **61-04** kod napisan (igra čita dane iz baze, start 1. 11., stari plan arhiviran u `B_App/_tmp/sprint61_vorher/`) – **NIJE objavljeno**.

## Sljedeće (Kresimir, redom; 1. i 2. bez stanke)

1. SQL Editor: `select public.tage_erzeugen('de', '2026-11-01', public.game_today() + 30, true);`
   → ako u rezultatu ima `"gesperrt"`: stari dani s vožnjama – Claude piše SQL za brisanje (tek uz potvrdu).
2. `B_App/web`: `npm run build:alle` → deploy Workera.
3. Admin: build + `npx wrangler@4 deploy` → Bestand pokazuje Generator.
4. Provjera u igri: „Fahrt des Tages · Tag 34“ (4. 12.), „Heute ab …“.

## Zatim (Claude)

- **61-03b** – mreža pruga u bazu, generator trasa kao funkcija na serveru, gumb „Trassen erzeugen“ u adminu
  (cilj Kresimira: sve iz admina, svi podaci u bazi – nove karte, zemlje, jezici).
- **61-05** – SQL funkcije s `public_day.trassen` / `regio_offen` prepisati.
- **61-06** – testni podaci (~300 igrača, 30 dana, lige, dueli; Kresimirov račun u svemu); `testdaten.mjs` se piše iznova.
- **61-07** – pregled statistika.
- Kasnije: `npm run pageviews -- --edition 02` (više `bereit` pitanja = dulji krug paketa).

Plan i stanje: `61_Sprint_Paketi_pitanja_i_trase.md`.

# 37-03 — Sprint: kartica igrača (svuda ista) i izazov na duel svima

> **Stanje:** napisano i izvedeno 25. 11. 2026 (Claude), čeka Kresimirov test – odjeljci 7 i 8.
> **Izvor:** razgovor 25. 11. 2026 – „negdje se može kliknuti na drugog igrača, negdje ne; svaki izlistan igrač treba biti klikabilan“.

## 1. Odluke Kresimira (25. 11. 2026)
1. **Jedna kartica igrača, svuda ista** – otvara se s bilo kojeg imena; zamjenjuje „rasklapanje“ kod Mitspieler.
2. **Razine:** Abo vidi sve, Konto i Gast manje – podjelu predlaže Claude prema tome što je dostupno.
3. **Duel svima** – izazov se može poslati svakom igraču (i s ljestvice svih igrača): „fora je da se ljudi umrežavaju“. Blokada vrijedi.
4. **Privatnost:** detaljna statistika se može sakriti, osnovna ne – opcija u Kontu.

## 2. Gdje se otvara
Freunde › Mitspieler · tablica dana lige · Monat (Bahnpunkte) · Statistik lige · Duell › Rangliste · Lieblings-/Angstgegner ·
protivnik u otvorenom duelu. (Popis duela i kartica „Jetzt ein Duell?“ i dalje otvaraju duel; legenda karte lige ističe vožnju.)

## 3. Sadržaj po razini (prijedlog Claude)
| | Gast (gleda) | Konto | Abo |
|---|---|---|---|
| Ime, stupanj, značke, Duell-rang, S/U/N | ✓ | ✓ | ✓ |
| Zajedničke lige | ✓ | ✓ | ✓ |
| Bahnpunkte, Heimat (samo uz zajedničku ligu/duel) | – | ✓ | ✓ |
| Međusobni omjer duela | – | ✓ | ✓ |
| Današnja vožnja (uz zajedničku ligu) | – | ✓ | ✓ |
| Detaljno: vožnje, Ø %, najbolja vožnja, točnost u duelu, najjača tema | – | – | ✓ (osim ako je igrač sakrio) |
| Gumbi: Duell herausfordern / Zum Duell, Blockieren | ✓ | ✓ | ✓ |

- Gost umjesto ostalog vidi redak „Mehr mit Konto“ + „Anmelden“. Abo se ne reklamira (Konto ne vidi da postoji „detaljno“).
- Igrač bez zajedničke lige i duela (npr. s ljestvice): samo javno (ime, stupanj, značke, rang) + gumbi.
- „Detaljnu statistiku sakrij“ (Konto, Fahrgast): sakriva „Detaljno“ i najjaču temu u retku protivnika u duelu.

## 4. Podaci
- `profiles.statistik_privat` (novo, zadano isključeno) + `statistik_privat_einstellen(p_an)`.
- `spieler_karte(p_user)` – sve iz tablice 3, server reže po razini i privatnosti.
- `duell_herausfordern` – bez uvjeta zajedničke lige (liga se upisuje ako postoji); blokada, duel koji već traje i granica ostaju.
- `duell_rangliste` – redak ima i `user` (za karticu). `duell_profil` (protivnik) – bez teme kad je igrač sakrio statistiku.
- Migracija: `supabase/migrations/Done/20261125160000_sprint37_03_spieler_karte.sql`.

## 5. Izvan sprinta
- **37-04 Fahrscheini** (odluke 25. 11. navečer): Abo **300 ili 400 mjesečno** – postavka u bazi, početno 300, „vidjet ćemo kad
  pustimo u rad“ (300 = 10 + 2 besplatna dnevno, 400 = 13 + 2); **paket 2000 za 30 €** jednokratno, bez roka („oni troše najviše
  pitanja, neka to ekstra i plate“). Ostala pravila Fahrscheina od 24./25. 11. vrijede.
- Gost i slanje izazova (dogovor 24. 11.: samo prijavljeni) – usklađuje se u 37-04.

## 6. ⓘ (zlatno pravilo 1.9)
Uz „Detaljnu statistiku sakrij“ (Fahrgast) i na pločicama kartice gdje pojam nije sam po sebi jasan (S/U/N, Bahnpunkte).

## 7. Izvedba (25. 11. 2026)
- **Baza:** `supabase/migrations/Done/20261125160000_sprint37_03_spieler_karte.sql` – stupac `profiles.statistik_privat`,
  `statistik_privat_einstellen`, `spieler_karte`; izmijenjene `duell_herausfordern` (svima), `duell_rangliste` (+ `user`),
  `duell_profil` (tema skrivena uz privatnost). Sintaksa provjerena parserom (pglast); na bazi nije pokrenuto.
- **Igra:**
  - `web/components/SpielerKarte.tsx` (novo): `SpielerKarteHost` (jedna kartica za cijelu igru, montirana u `Spiel.tsx`),
    `SpielerName` (ime kao gumb), `spielerOeffnen`. Kartica: ime, stupanj, značke, pločice Rang · S·U·N · Bahnpunkte (ⓘ), redci
    Heute / Gegeneinander / Heimat / Gemeinsam in, „Detaljno“ (Abo), gumbi „Zum Duell herausfordern“ ili „Zum laufenden Duell“,
    „Blockieren“ (s pitanjem) / „Blockierung aufheben“. Esc i dodir izvan zatvaraju; fokus se vraća.
  - Imena kao gumbi: tablica dana lige, Monat (Bahnpunkte), Statistik lige, Rangliste, Lieblings-/Angstgegner, protivnik u duelu.
  - Mitspieler: redak otvara karticu (staro rasklapanje s izazovom/blokadom maknuto; „Aufheben“ u popisu blokiranih ostaje).
  - Fahrgast: prekidač „Detaillierte Statistik für andere verbergen“ (ⓘ) uz „online“.
  - `lib/server.ts`: događaj za otvaranje duela premješten iz `Duell.tsx` (bez kružnog uvoza), tipovi i pozivi kartice.
- **Tekstovi:** 13 novih (`spieler.*`, `fahrgast.statistik_privat`, `tipp.statistik_privat`, `ligen.st_beste`).
- **Bez migracije:** imena se mogu kliknuti, ali kartica javlja grešku (funkcija `spieler_karte` ne postoji); izazov i dalje samo
  Mitspielerima iz lige.
- `tsc` prolazi, `npm run texte:pruefen` „Sve u redu“. Kopije prije izmjena: `B_App/_tmp/variante-c-vorher-2026-11-25/` (`*.vor-37-03`).

## 8. Što testirati (Kresimir)
1. **SQL Editor:** pokrenuti `20261125160000_sprint37_03_spieler_karte.sql`.
2. **Svako ime otvara karticu:** Freunde › Mitspieler, tablica dana lige (i tvoje ime), Monat, Statistik lige, Duell › Rangliste,
   Lieblings-/Angstgegner, protivnik u zaglavlju otvorenog duela. Mobitel: panel odozdo; računalo: prozor u sredini.
3. **Sadržaj po razini:** Konto – Rang, S·U·N, Bahnpunkte, „Heute: …“ (zajednička liga), „Gegeneinander …“, Heimat, Gemeinsam in;
   Abo – još Fahrten, Ø %, Beste, „… % Treffer im Duell · stark in …“; Gast (privatni prozor) – samo osnovno + „Mehr … mit Konto“.
4. **Igrač s ljestvice bez zajedničke lige:** samo osnovno + „Zum Duell herausfordern“ – izazov radi (duel svima).
5. **Duel koji već traje:** umjesto izazova „Zum laufenden Duell“ – otvara taj duel.
6. **Blockieren:** pitanje → blokiran; na kartici „Blockierung aufheben“; popis Mitspieler se osvježi.
7. **Privatnost:** Fahrgast › „Detaillierte Statistik für andere verbergen“ uključiti; drugi (Abo) vidi „Detaillierte Statistik
   verborgen.“, a u retku protivnika u duelu nema „stark in …“.
8. Esc / dodir izvan / ✕ zatvaraju karticu; tamna tema.

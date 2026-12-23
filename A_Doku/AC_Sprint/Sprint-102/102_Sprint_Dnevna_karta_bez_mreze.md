# Sprint 102 – dnevna karta bez mreže: samo današnja trasa, polja uvijek

Stanje: **u izvedbi** (23. 12. 2026). Preduvjet: Sprintovi 100 i 101.

## Odluke Kresimira (23. 12. 2026)
- Podjela na polja prikazuje se uvijek; „osvojeno ranije“ i sve što se tiče polja ostaje.
- Kolodvori i veze koji ne sudjeluju u današnjoj vožnji potpuno nestaju – s velike karte i s male karte u pozadini; igra ih ni ne učitava.
- Mala karta (pozadina) crta samo današnji plan veza i današnju trasu.
- Promjena u adminu je u redu – Kresimir ionako ponovno objavljuje sve karte.

## Polazište
- Igra učitava za kartu cijelu mrežu (`igra_daten.netz`: KO-EU 64 KB, oko 450 kolodvora i 1.000 veza) i crta je sivo ispod trase.
- Polja uz trasu igra računa tako da za svaku točku trase traži najbliži kolodvor među svim kolodvorima (`feldBei`, `feldFolge`).
- Najbliži kolodvor neke točke trase uvijek je u skupu kolodvora koji su dovoljno blizu trase. Ako je R najveća udaljenost točke trase
  od njoj najbližeg kolodvora (uz korak uzorkovanja), svaki kolodvor koji može biti najbliži nekoj točki leži najviše R od trase.
  Skup „svi kolodvori unutar R od trase“ (koridor) daje **isti** rezultat kao cijela mreža.
- Server (`fahrt`) mrežu čita izravno iz `karta_geometrie` – ne mijenja se, računa i dalje s cijelom mrežom; igra s koridorom dobiva
  iste brojke.

## Podsprintovi

| # | Što | Gdje |
|---|---|---|
| 102-01 | `rute.koridor`: kolodvori koridora `[id, x, y]` (kolodvori trase uvijek unutra), km veza trase redom, hash mreže. `ruta_koridor_izracun(karta, ids)` u SQL-u; okidač na `rute` (jedna ruta – malo); `rute_koridor_osvjezi()` (pg_cron svake minute: rute bez koridora ili sa starim hashom nakon „Objavi mrežu“); preračun svih postojećih ruta | SQL |
| 102-02 | `tage_koridori(igra)` → `{ ruta: koridor }` za dane igre; `igra_daten.netz` bez koordinata i veza: samo `id`, naziv, vrsta (za nazive i izbor matičnog kolodvora) | SQL |
| 102-03 | igra: dan nosi koridor (`tageLaden`); mreža dana (`tagNetz`) = koridor + veze trase; vožnja, polja, kraj vožnje, karta lige, statistika lige, ponovna vožnja starijeg dana na mreži dana | `web/lib`, `web/components` |
| 102-04 | crtanje: velika karta – polja uvijek, od kolodvora i veza samo trasa dana; mala karta u pozadini – samo trasa dana; „Moja karta“ (statistika) – samo polja | `Karte.tsx`, `Pozadina.tsx`, `Ansichten.tsx`, `spiel/Teile.tsx` |
| 102-05 | provjera: za uzorak dana usporediti niz polja s koridorom i s cijelom mrežom (mora biti isti) | skripta, samo čitanje |

## Izvedba (23. 12. 2026)

| # | Što je napravljeno | Provjera |
|---|---|---|
| 102-01 | `Done/20261223210100_sprint102_01_rute_koridor.sql` + `Done/20261223210200_sprint102_01b_koridor_redoslijed.sql` – izvedeni: `rute.koridor`, `ruta_koridor_izracun`, `rute_koridor_osvjezi` (pg_cron `wieweit-rute-koridor` svake minute, 120 ruta, najprije dani najbliži danas), `tage_koridori` (ruta bez koridora za dane do sutra izračuna se odmah). Svih **1.554** ruta iz rasporeda ima koridor | jedna ruta ~38 ms; koridor prosječno 15 kolodvora, najviše 3,7 KB (KO-EU mreža 64 KB) |
| 102-01b | kolodvori koridora u **redoslijedu mreže** (točka točno na pola puta: igra uzima prvi u popisu) | – |
| 102-02 | `20261223210300_sprint102_02_igra_daten_bez_mreze.sql` – **napisan, NIJE izveden**: izvodi se tek nakon objave igre i Workera (stara igra bez koordinata ne radi); podiže verziju „karte“ | – |
| 102-03 | `web/lib/tagNetz.ts` (novo, samo preglednik): `tagNetz`, `netzAusPfad`, `LEERES_NETZ`; `web/lib/server.ts` `tageLaden` + `tage_koridori`; `web/lib/typen.ts` `Tag.ruta`, `Tag.koridor`; `web/lib/tagplan.ts` dan bez koridora → greška plana; `Partie.tsx` vožnja, polja i kraj na mreži dana; `LigaExtras.tsx` karta i statistika lige, popis odgovora | typecheck |
| 102-04 | `spiel/Teile.tsx` (KartenRahmen): od mreže samo trasa – tijekom vožnje do vlaka, poslije cijela; `Pozadina.tsx` + `lib/pozadina.ts`: mala karta samo trasa (bez vožnje samo obris); `Ansichten.tsx` „Moja karta“ i `LigaExtras` statistika lige: samo polja; `Karte.tsx`: okvir „cijela karta“ bez mreže i debljina linija po širini karte | typecheck |
| 102-05 | `scratchpad/p102/provjera.mjs` – isti kod igre (`web/lib/netz.ts`, `felder.ts`, `tagNetz.ts`), cijela mreža iz `karta_geometrie` prema koridoru, za **svih 1.554 ruta**: trasa (kolodvori, x, y, km), niz polja (`feldFolge`, točno) i polje kraja vožnje na 5 mjesta | **1.554 / 1.554 isto** (prva verzija bez redoslijeda: 242 razlike od 0,0001 km na granici – ispravljeno u 102-01b) |

Tajna cilja: dosad se trasa gubila među svim kolodvorima; sada se prije vožnje vidi samo polazište, tijekom vožnje prijeđeni dio,
nakon vožnje cijela trasa (velika i mala karta).

## Što se ne mijenja
- Server (`fahrt`), generator trasa, admin mreže, stranice kolodvora (Worker koristi svoju `worker_daten`).
- Manja mjesta uz trasu (`klein`) i tekstovi kolodvora ostaju u paketu igre (mogu se smanjiti poslije, posebno).

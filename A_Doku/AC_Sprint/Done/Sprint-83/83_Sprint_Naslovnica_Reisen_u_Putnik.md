# Sprint 83 – Naslovnica: Reisen prelazi u Putnik (4 gumba u navigaciji)

Složeno 12. 12. 2026 (razgovor s Kresimirom). Status: **izveden u kodu 12. 12. – čeka build/deploy (igra → Worker).** Dio plana nove verzije (83 → 84 → 85 → 86, 87 usporedno, 88 zadnji).

## Cilj

Navigacija ima samo **4 osnovna gumba**; Reisen (javne stranice putovanja) otvara se iz Putnika (👤 u zaglavlju).

## Zatečeno stanje

- Navigacija igre: `web/components/Navi.tsx:27-35` – Heute - Freunde - Duell - **Reisen** (poveznica na Worker `/<igra>/reisen/`) - Lernen.
- Ista navigacija na stranicama Workera (Reisen, kolodvori, Erfolgi): `worker/src/seiten.ts:190-…` (HTML, ikone kao SVG).
- Putnik: `web/components/Fahrgast.tsx` – pločice bilance (`#fg-bilanz`, 725-…), među njima „Deine Karte“ (760).
- Lernen u navigaciji ovisi samo o `NEXT_PUBLIC_WIEWEIT_LERNEN`; jezici bez Lernena (at, chd, chf, chi – `jezici.lernen = false`) – provjeriti što
  igrač tada vidi (prazan Lernen ili gumb ostaje).

## Koraci

### 83-01 Igra: navigacija bez Reisena
- `Navi.tsx`: Reisen izlazi iz `PUNKTE` → **Heute - Freunde - Duell - Lernen**.
- Igra bez Lernena za jezik igrača: gumb Lernen se ne pokazuje (odluka O1).

### 83-02 Putnik: ulaz u Reisen
- `Fahrgast.tsx`: nova pločica **Reisen** uz „Deine Karte“ (ista veličina, ikona `IconReisen`), poveznica `reisenUrl()` (Worker).
- Ključ teksta: postojeći `navi.reisen` (bez novih tekstova, ako je moguće).

### 83-03 Worker: ista navigacija
- `seiten.ts`: navigacija na Worker stranicama = ista 4 gumba; na stranicama Reisen nijedan gumb nije označen kao aktivan,
  a u zaglavlju je put natrag na Putnik (`?ansicht=fahrgast`).

### 83-04 Provjera i deploy
- `npm run texte:pruefen`; build igre → Worker. Provjera na 375 px: 4 gumba, Reisen iz Putnika, povratak iz Reisena.

## Odluke (prije izvedbe)

| # | Pitanje | Prijedlog |
|---|---|---|
| O1 | Igra bez Lernena (at, chd, chf, chi) – 3 gumba ili 4. gumb nešto drugo? | 3 gumba (ništa ne nadomještati – bez lažne stavke). |
| O2 | Gdje u Putniku | Pločica uz „Deine Karte“ (obje vode na kartu / putovanja). |

## Napomena

Druga sesija skraćuje tekstove sučelja – ovaj sprint ne mijenja postojeće tekstove; novi tekst samo ako je nužan i najkraći mogući.

## Izvedeno (12. 12. 2026, Claude Code)

- **O1 riješeno bez odluke:** Lernen radi za svakog igrača (materinji jezik se izvodi iz jezika sučelja, bez podrške → en – `lib/lernen.ts` `mutterAus`),
  pa igre bez Lernena nema; navigacija je uvijek **Heute - Freunde - Duell - Lernen** (`NEXT_PUBLIC_WIEWEIT_LERNEN=0` i dalje skriva Lernen → 3 gumba).
- **83-01** `web/components/Navi.tsx`: Reisen izašao iz `PUNKTE`.
- **83-02** `web/components/Fahrgast.tsx` (`BilanzTeil`): 10. pločica **Reisen** uz „Deine Karte“ (`IconReisen`, `reisenUrl(liga.id)` – Reisen izabrane igre),
  tekst postojeći `navi.reisen` (bez novih tekstova). CSS (`globals.css`): na mobitelu (3 stupca) pločica Reisen zauzima cijeli red, na PC-u 5 + 5.
- **83-03** `worker/src/seiten.ts`: Reisen izašao iz navigacije Worker stranica; povratak u Putnik je postojeća ikona 👤 u zaglavlju (`?ansicht=fahrgast`).
- **Provjera:** `tsc` igra i Worker bez grešaka. **Čeka:** `web` `npm run build` → `worker` `npm run deploy`; pregled na 375 px.

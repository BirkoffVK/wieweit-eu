Nastavljamo rad na projektu „Wie weit?“ (dnevni kviz za DACH, wieweit.com). Projektna mapa: `C:\B_U_26\wieweit-eu`.
Komunikacija na hrvatskom. Prije rada pročitaj `B_App/CLAUDE.md` (pravila: ne testirati bez mog zahtjeva, git/deploy/SQL radim ja,
tekstovi samo u `web/texte/de-DE.json`, ništa ne brisati – premještanje u `B_App/_tmp` je u redu) i
`A_Doku/AC_Sprint/39_Inhalt_QA_Katalog.md`, odjeljak 8 (Testmodus samo za testere).

## Stanje

Igra je od danas (27. 11. 2026) online na `https://test.wieweit.com` (Cloudflare Worker `wieweit`, Supabase dev projekt
`fjbgvvpywfjjprdkdnxv`). Sprint 39 je uveo **Testmodus samo za račune s popisa `testmodus_emails`** (Admin → Einstellungen):
- baza: `public.bin_tester()` (authenticated; čita e-poštu iz JWT-a, anonimni nikad), `public.ist_tester(uuid)` (service_role),
  migracija `supabase/migrations/Done/20261127210000_sprint39_testmodus.sql` – izvršena;
- igra: `web/lib/testmodus.ts` (živa vrijednost `TESTMODUS` + događaj `wieweit:testmodus`), `useTestmodus()` u
  `web/components/spiel/allgemein.ts`, provjera `testmodusPruefen()` u `web/lib/server.ts` (poziva se u `sitzung()`, u
  `kontoLaden()`, pri `abmelden()` i – od 17:44 – u `sb().auth.onAuthStateChange`); komponente Spiel, Partie, Tagesbilanz,
  Ansichten (Mehr) čitaju hook;
- Edge Function `fahrt`: `ist_tester(uid)` po zahtjevu (AsyncLocalStorage), deployana.

## Problem

Isti račun (`nova.rjesenja@gmail.com`, nije anoniman; SQL potvrđuje `tester_email` = true, `ist_tester` = true,
`bin_tester` ima execute za authenticated):
- **na računalu** (Chrome, prijava tijekom sesije) Testmodus radi – vide se „Test: 15 … 175“, „Test: mittel“, izbor dana;
- **na Androidu** (Chrome / instalirana PWA, sesija već spremljena pri pokretanju, i nakon novog builda i deploya u 17:44)
  testnih gumba nema, a sve ostalo s tim računom radi (Fahrgast, podaci, vožnja).

Telefon je spojen USB-om na računalo; u Chromeu je `chrome://inspect/#devices` dostupan (USB-Debugging uključen).

## Zadatak

1. Pronađi uzrok zašto na Androidu `TESTMODUS` ostaje `false`. Sumnje: (a) `testmodusPruefen` se pokrene prije nego je
   token osvježen i RPC vrati 401, a ponovna provjera ne stigne; (b) `onAuthStateChange` se registrira nakon `INITIAL_SESSION`;
   (c) hook `useTestmodus` ne reagira jer je komponenta montirana prije događaja; (d) stari JS u PWA cacheu.
   Za dijagnostiku smiješ voditi mene kroz DevTools (`chrome://inspect` → Console) ili predložiti privremeni ispis u
   konzolu – ali bez tajnih ključeva u chatu (publishable ključ je javan, secret nikad).
2. Popravi tako da Testmodus pouzdano radi i kad je sesija već spremljena (hladni start PWA-a), i kad korisnik u istoj
   sesiji mijenja račun. Minimalna promjena, bez novih tekstova u kodu.
3. Provjere koje smiješ pokrenuti: `node node_modules/typescript/bin/tsc --noEmit -p .` u `web/`, `npm run texte:pruefen`.
   Build (`npm run build` u web/) i deploy (`npm run deploy` u worker/) pokrećem ja – reci mi kad.
4. Na kraju: kratka testna lista za mobitel (hladni start, prijava, odjava, drugi račun bez Testmodusa), dopuna u
   `A_Doku/AC_Sprint/39_Inhalt_QA_Katalog.md` (odj. 8, nalaz + ispravak) i jedan redak u
   `A_Doku/AA_Strategija/wie-weit-stanje.md` (27. 11., iza unosa „17:28 – prvi online nalaz“). Sigurnosne kopije promijenjenih
   datoteka u `B_App/_tmp/vor_39b_testmodus/`.

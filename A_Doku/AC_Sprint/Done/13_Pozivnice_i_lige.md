# 13 — Pozivnice i privatne lige (osnova)

> **Naziv (odluka Kresimira 20. 11. 2026, ugrađeno u Sprintu 15):** igrač privatne lige vidi kao **„Freundesliga“**
> (množina „Freundesligen“); navigacija 👥 **„Freunde“**. Bundesliga = glavna igra, Regio-Liga = regionalna igra.
> U kodu, bazi i URL-u imena ostaju (`ligen`, `liga_*`, `?ansicht=ligen`, `?einladung=`).

## Odluke Kresimira (20. 11. 2026, večer)
- **Lige i dvoboji nisu samo za pretplatnike.** Svaki **prijavljeni član** (račun s e-poštom) smije kreirati i
  organizirati ligu, pozivati i igrati; isto za **dvoboj** (organizirati i igrati smije svaki registrirani član).
- **Pozvani može biti gost** (bez registracije). Gost igra i vidi tablicu, ali ne poziva i ne kreira (prijedlog Claude,
  prihvaćen).
- **Bez pretplate** u ligi vidi samo **danas i jučer**; **pretplatnici vide više** (cijela povijest lige, statistika) i
  **imaju više liga**.
- **Liga do 100 članova.**
- Ograničenja po članu (prijedlog Claude, brojevi u bazi – `liga_grenzen`): bez pretplate kreira do 2 lige i član je u
  najviše 5; s pretplatom kreira do 10 i član je u najviše 30.
- Liga je **tablica nad Bundesligom** (ista dnevna igra, ne troši pitanja).
- Redoslijed: pozivnice zajedno s osnovnom ligom → dvoboj (koristi iste pozivnice) → ostatak liga (povijest, statistika,
  Zeitreise).

## Pozivnica (prijedlog Claude, prihvaćen)
- Kod od 6 znakova bez lako zamjenjivih (0/O, 1/I); poveznica `…/?einladung=<KOD>` (radi lokalno, u kućnoj mreži i
  online; kasnije ljepše `/liga/<KOD>` preko Workera), ručni upis koda u igri.
- **Liga:** jedna stalna poveznica; vlasnik je može obnoviti (stara prestaje vrijediti).
- **Dvoboj:** poveznica za jedan dvoboj, 48 h ili dok se ne popune mjesta (u sprintu dvoboja).
- Pozvani vidi „X lädt dich in die Liga ‚…‘ ein – N Mitspieler“ → **Mitspielen**; traži se samo nadimak (ime u tablici).
- Članovi vide samo nadimke (ili „Fahrgast-…“), nikad e-poštu; izlazak iz lige uvijek, vlasnik može ukloniti člana.
- Zaštita: ograničen broj krivih kodova po satu.

## Što je ugrađeno (20. 11. 2026)
- **Baza** `supabase/migrations/Done/20261120240000_sprint13_ligen.sql` (idempotentno, lokalno provjereno):
  tablice `ligen`, `liga_mitglieder`, `einladungen`, `einladung_fehlversuche` (bez izravnog pristupa igrača);
  funkcije `meine_ligen`, `liga_erstellen`, `einladung_info`, `liga_beitreten`, `liga_verlassen`,
  `liga_verwalten` (umbenennen / link_neu / entfernen), `liga_tabelle`, `ligen_merge`; ograničenja `liga_grenzen`;
  okidač: vlasnik izašao/obrisan → najstariji prijavljeni član postaje organizator, bez članova liga se arhivira.
  Lokalno provjereno: gost ne kreira; 3. liga bez Aboa odbijena, s Aboom prolazi; gost ulazi kodom (i malim slovima);
  tablica danas (radar na dnu), starije bez Aboa odbijeno; ne-član ne vidi tablicu; gost ne upravlja; novi link poništava
  stari; vlasnik izlazi → nasljednik; spajanje gost→račun prenosi članstvo i vlasništvo; nakon 20 krivih kodova blokada.
- **Funkcija `fahrt`:** `zusammenfuehren` zove i `ligen_merge` (deno check prolazi) – treba deploy.
- **Igra:** nova stavka navigacije **👥 Ligen** (`web/components/Ligen.tsx`): popis mojih liga, „Liga gründen“
  (prijavljeni), upis koda, tablica Heute/Gestern (s Aboom ‹ › stariji dani), „Freunde einladen“ (dijeljenje ili kopija,
  kod), organizator: preimenovanje, novi link, uklanjanje člana; „Liga verlassen“. Poveznica `…/?einladung=KOD` otvara
  karticu pozivnice (nadimak ako ga nema, „Mitspielen“). `tsc` prolazi.
- **Provjera u pregledniku (Claude, s lažnim serverom):** pozivnica kao gost → nadimak → tablica; prijavljen → gründen →
  pozivnica s kodom; novi link pita potvrdu; krivi kod; mobitel 380 px (5 stavki navigacije stane).

## Testna lista (Kresimir)
1. SQL Editor: `20261120240000_sprint13_ligen.sql` (smije dvaput); `npx supabase functions deploy fahrt`.
2. `npm run mobil` → 👥 **Ligen**. Prijavljen: „Liga gründen“ → ime → otvara se liga s kodom i „Freunde einladen“.
3. „Freunde einladen“: na mobitelu izbornik dijeljenja, na računalu „Einladung kopiert“; poveznica izgleda
   `http://<adresa>/?einladung=KOD`.
4. Privatni prozor (gost) → zalijepi poveznicu → kartica „… lädt dich in die Liga … ein“ → nadimak → Mitspielen →
   tablica s oba člana (gost označen „Gast“). Gost ne vidi „Freunde einladen“ ni „Liga gründen“.
5. Odvozi Bundesligu u oba prozora → tablica Heute pokazuje oba rezultata (%, km, km²), redoslijed po %.
6. „Gestern“ radi; bez Aboa nema ‹ ›, s Aboom (tvoj račun) ‹ › stariji dani.
7. Organizator: Umbenennen; Neuer Einladungslink (stari kod više ne radi); ✕ uklanja člana.
8. Treća liga bez Aboa: poruka o ograničenju (2 lige); s Aboom prolazi.
9. Krivi kod u „Einladungscode“ → „Diesen Einladungscode gibt es nicht (mehr).“
10. Gost se kasnije prijavi e-poštom (Fahrgast → Konto) → i dalje je u ligi (nakon deploya funkcije `fahrt`).
11. „Liga verlassen“ kod organizatora → drugi član postaje organizator (👑).

## Naziv (odluka Kresimira 20. 11. 2026)
Privatna liga se u igri zove **„Freundesliga“** (Regio ostaje „Regio-Liga“, glavna igra „Bundesliga“). Tekstove mijenja
Sprint 15 (`15_Sprint_UX_Konto_Freundesliga.md`, dio D); imena u kodu i bazi ostaju (`ligen`, `liga_*`).

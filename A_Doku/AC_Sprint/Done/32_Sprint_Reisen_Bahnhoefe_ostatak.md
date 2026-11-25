# 32 — Sprint: Reisen i Bahnhöfe + ostatak pregleda

> **Stanje:** ugrađen 24. 11. 2026 (osim točaka koje traže Kresimirov pregled – odj. 9). Bez migracije. Nova verzija od 23. 11. 2026; **stari broj: 31**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Popravci na stranicama Workera i ono što u tri kruga procjene nije moglo biti pregledano.

**Opseg:** 8 nalaza (težina 4: 0 · 3: 0 · 2: 2 · 1: 5 · bez težine: 1) · veličina: manji.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **Odluke Kresimira 24. 11. 2026:** Paddle u **novoj kartici**; nakon otkaza „**Doch behalten**“; popis kolodvora s **tražilicom** i
  Tagesdreieckom kao jedan redak po ligi.

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| K1 | 2 | Popis Bahnhöfe: 252 poveznice, 6512 px, **bez tražilice**; „Heute im Tagesdreieck“ je odlomak s 18 poveznica. | Polje „Bahnhof suchen“ (filtrira popis u pregledniku); Tagesdreieck kao 6 redaka, po jedan za ligu. |
| K4 | 1 | Bahnhof je danas u Tagesdreieck, a statistika kaže „0 × im Tagesdreieck“ (broje se samo završeni dani). | „heute zum 1. Mal“ ili ubrojiti današnji dan. |
| K5 | 1 | Reisen: „16. November · Tag 909“ – testni dan u dev-bazi. | Očistiti prije objave (Sprint 35). |
| K6 | 1 | Na Reisen i Bahnhof stranicama prijavljeni igrač izgleda odjavljen (👤 bez ✓, nema izbornika lige). | Mali skript koji znak prijave čita iz pohrane preglednika (bez poziva serveru). |
| N2 | 1 | Nakon otkaza piše „Gekündigt zum 20. Dezember 2026“, bez mogućnosti „Abo fortsetzen“. | Poveznica „Doch behalten“ (preko Paddlea). |
| N3 | 2 | Pitanje prije brisanja računa ne kaže što biva s **aktivnom pretplatom** ni s **ligama koje igrač organizira**. | Dodati po rečenicu samo kad vrijedi: „Dein Abo endet sofort.“ / „Deine Freundesligen gehen an das nächste Mitglied.“ (provjeriti što poslužitelj stvarno radi). |
| N4 | 1 | „Zahlung & Rechnungen“ i „Abo kündigen“ otvaraju Paddle u **istom** prozoru – igrač napušta igru; povratak ovisi o Paddleovoj stranici (nije provjereno). | Provjeriti u ovom sprintu; po potrebi novi prozor. |
| N5 | – | Admin: interni alat za jednu osobu, nije gledan u pregledniku. | Najniži prioritet; pregled kad Kresimir otvori admin u ugrađenom pregledniku. |

## 4. Još nepregledano
„Meine Daten herunterladen“ (sprema datoteku), Paddle-stranice „Zahlung & Rechnungen“ i otkaz, admin u pregledniku (treba Kresimirova prijava).
Vožnja s nezavršenom Bundesligom pri promjeni lige prebačena je u Sprint 25, uz O1.

## 5. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

- Preuzimanje podataka, Paddle i admin **ne označiti riješenima dok se stvarno ne prođu** – dokument sam nije dokaz.
- Poruka nakon otkaza mora razlikovati **otkazanu obnovu** od **gubitka pristupa odmah** (uz N2, N3).

## 6. Kriteriji prihvaćanja (prijedlog; testira Kresimir)
- Popis Bahnhöfe ima tražilicu.
- Preuzeta datoteka s podacima sadrži ono što igra o igraču sprema.
- Paddle: put tamo i natrag u igru je jasan.
- Pitanje prije brisanja računa kaže što biva s pretplatom i s ligama koje igrač organizira – onako kako poslužitelj stvarno radi.

## 7. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira. Može teći usporedno sa Sprintom 33 ako ne mijenja glavne tokove.

## 8. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije: `B_App/web/_tmp/sprint32-vorher-2026-11-24/`. `tsc` prolazi (web, worker); ništa nije pokretano.
- **K1** (`worker/src/bahnhof.ts`, `stil.ts`): „🎫 Heute im Tagesdreieck“ kao popis, jedan redak po ligi; polje „Bahnhof suchen“
  filtrira sve popise u pregledniku (bez umlauta/naglasaka, otvara „A–Z“, skriva prazne naslove).
- **K4**: na stranici kolodvora uz „× im Tagesdreieck“ oznaka „+ heute“ kad je kolodvor danas u trokutu.
- **K6** (`worker/src/seiten.ts`): prijavljeni igrač na Reisen/Bahnhof stranicama vidi „👤✓“ (iz pohrane preglednika, bez servera).
  Izbornik lige na Worker-stranicama nije dodan (traži podatke liga u stranici – po potrebi kasnije).
- **N2 / N4** (`Abo.tsx`): Paddle („Zahlung & Rechnungen“, „Abo kündigen“) u novoj kartici; po povratku se Abo osvježi; nakon
  otkaza gumb „Doch behalten“ (Paddle portal).
- **N3** (`Fahrgast.tsx`): pitanje prije brisanja dodaje – samo kad vrijedi – „Du hast ein laufendes Abo – kündige es zuerst“
  (poslužitelj tada odbija brisanje) i „Deine Freundesliga(n) geht/gehen an das nächste Mitglied“ (okidač u bazi).
- **K5** (testni „Tag 909“) → čišćenje u Sprintu 35/36.

## 9. Testna lista i pregled za Kresimira
1. `/de/bahnhof/` (Worker `npm run dev`): tražilica filtrira („mun“ → München); Tagesdreieck po ligi u redovima.
2. Stranica kolodvora koji je danas u trokutu: „… + heute“.
3. Prijavljen → otvori Reisen: 👤✓.
4. Abo (sandbox): „Zahlung & Rechnungen“ i „Abo kündigen“ otvaraju novu karticu; povratak osvježi Abo; nakon otkaza „Doch behalten“.
5. Brisanje računa s Aboom / s vlastitom Freundesligom: odgovarajuća rečenica u pitanju.
6. **Još nepregledano (samo ti):** „Meine Daten herunterladen“ – sadrži li datoteka sve; Paddle-stranice; admin (N5).

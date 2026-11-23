# 32 — Sprint: Reisen i Bahnhöfe + ostatak pregleda

> **Stanje:** nije započet – čeka Kresimirov znak. Nova verzija od 23. 11. 2026; **stari broj: 31**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Popravci na stranicama Workera i ono što u tri kruga procjene nije moglo biti pregledano.

**Opseg:** 8 nalaza (težina 4: 0 · 3: 0 · 2: 2 · 1: 5 · bez težine: 1) · veličina: manji.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- Nema posebnih odluka; vrijede zlatna pravila.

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

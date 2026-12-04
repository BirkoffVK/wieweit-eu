# 37-12 — Sprint: Statistik v2 (ideje iz usporedbe) i kartica Aboa

> **Stanje:** dokument 27. 11. 2026 (12:05, Claude) prema odlukama Kresimira od 11:57; **potvrđeno 12:03 i izvedeno** (Claude) –
> čeka SQL i test (odj. 9–10).
> Prethodi: 37-10 / 37-10b / 37-10c (stranica Statistik, `meine_statistik`), 37-05 (Abo + proba = pregledi).
> Usporedba s Dokleom (snimke 27. 11.): **preuzimamo samo ideje**, izgled i tekstovi su naši (pravilo projekta).

## 1. Odluke Kresimira 27. 11. 2026 (11:57)
- „Želim sve osim vlastitih naziva ikona“ – **vlastiti nazivi / ikone vozila: ne** (i zbog prodaje vozila partnerima).
- **Točka 10 „gdje staneš“:** samo po **duljini** – kod nas **% duljine rute**, bez mjesta, samo brojevi.
- **Kartica Aboa** u Fahrgastu (ideja koja nije statistika): **da**.
- **Profilna slika:** razgovaramo – možda **naši avatari** koje igrač bira (odj. 6, otvoreno).

## 2. Statistik – novo (sve iz postojećih podataka, dopuna `meine_statistik`)
| # | Što | Gdje na stranici | Izvor |
|---|---|---|---|
| A1 | **Ukupno km**, medijan, najkraća vožnja, **puta do cilja** | Pregled (pločica „Gesamt-km“) + Fahrten | `journeys.hin_result` (km, trasa) |
| A2 | **Dani iznad prosjeka** (x od y), **dani u najboljih 10 %** | Verlauf & Vergleich | `daily_summary`, percentil po danu (kao `besser_als`) |
| A3 | **Točno %** (x od y), **točno iz prve %**, Ø pokušaja; zanimljivosti: **najbrži odgovor**, **najviše km jednim odgovorom**, **najduži odgovor** | novi odjeljak **Antworten** | `journey_answers` (`canonical`, `attempts`, `answered_at`, `km`) |
| A4 | **Originalnost:** odgovori koje nitko drugi nije dao (broj) + Ø % igrača s istim odgovorom; uz to postojeći „najrjeđi“ | Antworten | `answer_daily_stats` |
| A5 | **Po redu pitanja** (1–8, Regio 1–6): Ø km po mjestu pitanja | Wissen | `journey_answers.position` |
| A6 | **Km po danu u tjednu** (Mo–So) | Fahrten | `journeys` |
| A7 | **Vozila u %** uz postojeće brojke | Wissen | `journey_answers.vehicle` |
| A8 | **Zadnji promašaji** (5): datum, pitanje, tvoj odgovor | Antworten | `journey_answers` (`canonical is null`, `raw_answer`) |
| B10 | **Gdje staneš:** razdioba kraja vožnje u **% duljine rute** (10 stupaca: 0–10 % … 90–100 %, posebno „Ziel“) – samo brojevi | Fahrten | `hin_result.km` / duljina trase |
| C | **Najčešće početno slovo** tvojih (priznatih) odgovora – 5 slova s brojem | Antworten (na dnu) | `journey_answers.canonical` |

**Razine (prijedlog):** Konto vidi pločicu „Gesamt-km“ u pregledu; sve ostalo u otključanim odjeljcima (Abo / proba) – kao do sada.
Novi odjeljak **Antworten** dobiva pločicu-skok u pregledu (pregled tada 11 pločica: računalo 6 + 5 ili 4 × 3 – riješiti u izvedbi).

## 3. Moje prijave odgovora (B9)
- Igrač vidi što se dogodilo s odgovorima koje je prijavio na provjeru (kandidati, Sprint 04a) i s neprepoznatim odgovorima u moderaciji:
  **čeka · priznato (danas / trajno / Schreibweise) · nije priznato** (+ kratki razlog, ako ga je Kresimir upisao), zadnjih 14 dana.
- Izvor: `answer_entries` (vlastite vožnje) → `answer_reviews.status`, `reason`. Postojeće – samo nova funkcija za čitanje (vlastiti podaci).
- **Prijedlog mjesta:** mala kartica u **Fahrgastu**, samo kad postoji barem jedna prijava; **vidi i Konto** (povjerenje, ne Abo-sadržaj).

## 4. Kartica Aboa u Fahrgastu (D)
- **Abo / proba:** kartica na vrhu Fahrgasta (uz Bahnpunkte / Erfolge ili ispod njih): **„Dein Abo“** · do kada (proba: još x dana) ·
  što uključuje u 3 retka s poveznicama (**Statistik** → stranica Statistik, **Fahrtenbuch / ältere Tage** → Fahrtenbuch, …) ·
  **Verwalten / Kündigen** (postojeći Paddle tok iz dijaloga Konto & Abo).
- **Konto bez Aboa (prijedlog):** ista kartica, mirna ponuda – što Abo donosi + „Mit Abo freischalten“ / „7 Tage gratis testen“
  (bez skočnog prozora – odluka 09:06).
- **Gast:** ništa (Konto prvo).

## 5. Ponovna vožnja – pojašnjenje (pitanje Kresimira 11:57 i 12:03)
- **Ispravak (12:05):** logika postoji („Heute schon gefahren – jetzt nur zum Spaß“: bez zapisa, ne ulazi u lige ni rijetkost), ali
  **igrač je ne može pokrenuti** – jedini gumb je „Tag zurücksetzen“ u Testmodusu (dno Tagesbilanza); stariji dani također samo kroz
  Testmodus (izbor dana). Prijedlog za kasnije: gumb „Nochmal fahren (nur zum Spaß)“ na kraju Tagesbilanza i „Diesen Tag fahren“ u
  Fahrtenbuchu (stariji dani uz Abo). **Odluka Kresimira 12:03: „idemo po planu sprinta, a ostalo poslije“.**
- **Nemamo (kod njih postoji):** favorite dana (zvjezdica) i tjedni izazov. **Nisu u ovom sprintu** – posebna odluka (veće teme).

## 6. Avatari (otvoreno – razgovor)
Prijedlog za razgovor (nije odluka):
- **Bez vlastitih fotografija** (moderacija, privatnost, maloljetnici) – samo **naši avatari**, isti stil kao Blender ikone (37-06).
- Npr. 24–36 likova (putnici, životinje, likovi uz vozila); igrač bira u Fahrgastu; vidi se u ligama, Freunde, Duellu, kartici igrača.
- Otvaranje: dio odmah, dio kroz **Stufe / Erfolge** (motivacija), možda nekoliko samo uz Abo – ili svi besplatni („ako smo besplatni …“).
- Pitanja: koliko likova i koji stil · besplatno / otključavanje / Abo · zamjenjuje li avatar razinu (šesterokut) uz ime ili ide uz nju.

## 7. Izvedba (plan, nakon potvrde)
- **Baza:** nova migracija `…_sprint37_12_statistik_v2.sql` – `meine_statistik` dopunjena (A1–A8, B10, C); nova `meine_meldungen()`
  (B9, security definer, samo vlastito); lokalno Postgres 16 s testnim podacima.
- **Igra:** `Statistik.tsx` (odjeljak Antworten, dopune Fahrten / Verlauf / Wissen, SVG trake bez biblioteka), `Fahrgast.tsx`
  (kartica Aboa, kartica prijava), `lib/server.ts` (tipovi, pozivi), `globals.css`; tekstovi u `de-DE.json` (pravilo 1.7, ⓘ najviše 1–2 rečenice).
- Provjere: `tsc`, `texte:pruefen`, lokalni SQL. Za Kresimira: SQL Editor + test (lista u odj. 8 nakon izvedbe).

## 8. Odluke Kresimira 27. 11. 2026 (12:03)
1. Opseg odj. 2 i razine – **da**.
2. „Moje prijave“ kao kartica u Fahrgastu, i za Konto – **da**.
3. Kartica Aboa i za Konto bez Aboa – **da, bez skočnog prozora**.
4. Avatari – razgovor kasnije (poseban sprint).

## 9. Izvedba (Claude, 27. 11. 2026)
- **Baza:** `supabase/migrations/Done/20261127180000_sprint37_12_statistik_v2.sql` – `meine_statistik` (cijela funkcija iz 37-10 + dopune):
  `uebersicht.gesamt_km` (i Konto); za Abo/probu `fahrten_mehr` (medijan, najkraća, do cilja), `halt` (11 stupaca: 0–10 % … 90–100 % duljine,
  cilj), `wochentage`, `vergleich` (dani iznad prosjeka svih, dani u najboljih 10 %), `antworten` (gesamt, richtig, erste, versuche,
  einzig = `answer_daily_stats.n = 1`, gleich_schnitt, meiste_km, laengste, schnellste, fehler 5, buchstaben 5), `positionen`;
  nova `meine_meldungen()` (vlastiti kandidati: `answer_entries` → `answer_reviews`, 14 dana, najviše 10; anon odbijen).
  Lokalno (Postgres 16, testni podaci): Abo / Konto / anon, ~24 ms; `meine_meldungen` s testnim kandidatom ✓.
- **Igra:** `Statistik.tsx` – pregled 12 pločica (+ km gesamt, + Antworten; računalo 6 × 2, mobitel 3 × 4); Fahrten: medijan · najkraća ·
  cilj, „Wie weit du kommst“ (stupci % duljine, cilj žuto), km po danu u tjednu; Verlauf: dani iznad prosjeka / najboljih 10 %;
  Wissen: vozila u %, km po pitanju; novi odjeljak **Antworten** (5 pločica, 3 zanimljivosti, zadnji promašaji, početna slova).
  `FahrgastKarten.tsx` (novo): **AboKarte** (Abo / proba: stanje + Verwalten → dijalog Konto & Abo; Konto: „Mit Abo freischalten“ +
  „7 Tage gratis testen“; poveznice Statistik i Fahrtenbuch) ispod Bahnpunkte / Erfolge; **MeldungenKarte** ispod Fahrtenbucha (samo
  kad postoje prijave). `lib/server.ts` (tipovi, `meineMeldungen`), `globals.css`, tekstovi (`stat2.*`, `abokarte.*`, `meldung.*`, `tipp.*`).
- Stare datoteke: `B_App/_tmp/vor_37_12/`. `tsc`, `texte:pruefen` ✓. Igra nije pokretana.

## 10. Za Kresimira (test)
1. SQL Editor: `20261127180000_sprint37_12_statistik_v2.sql` → Run (nakon 37-10; zamjenjuje funkciju iz 37-10).
2. **Statistik:** pregled 12 pločica (km gesamt, Antworten skače na odjeljak); Konto vidi „km gesamt“, ostalo zaključano s gumbom.
3. **Abo / proba:** Fahrten – medijan / najkraća / „am Ziel“, stupci „Wie weit du kommst“, km po danu; Verlauf – „x von y Tagen über dem
   Schnitt“, „… besten 10 %“; Wissen – % ispod vozila, „km nach Frage“; Antworten – pločice (ⓘ), najbrži / najviše km / najduži,
   zadnji promašaji, početna slova.
4. **Fahrgast:** kartica Aboa (Abo: „aktiv bis …“ / „endet am …“, proba „noch x Tage“, Verwalten otvara dijalog; Konto: dva gumba, bez
   skočnog prozora); poveznice Statistik i Fahrtenbuch.
5. **Moje prijave:** nakon vožnje s nepriznatim odgovorom (kandidat) kartica „Deine gemeldeten Antworten“ – „wird geprüft“; nakon odluke u
   adminu „anerkannt (als …)“ / „nicht anerkannt · razlog“. *Pazi:* razlog iz admina igrač vidi – pisati ga za igrača.
6. Mobitel i računalo, svijetla i tamna tema.

## 11. 37-12b – dopune statistike (odluka Kresimira 27. 11. 2026, 12:23: „napravi svih ovih 8“)
| # | Što | Izvedba |
|---|---|---|
| 1 | Najbolja vožnja → Fahrtenbuch | redak u „Beste Fahrten“ je gumb: otvara Fahrgast, ligu te vožnje i taj dan (`fahrtenbuchOeffnen`, `?fahrt=`) |
| 2 | Ti protiv svih po danu | „Letzte 14 Tage“: stupci tvoj % po danu, crtica = prosjek svih; dan ispod prosjeka prigušen (Verlauf) |
| 3 | Kad igraš po satu | „Wann du fährst“: 24 stupca (zona igrača), najjači sat žut – **zamjenjuje 4 dijela dana** |
| 4 | Raketen | istaknuta kartica na vrhu „Antworten“: broj Raketa + zadnja (odgovor, pitanje, datum), ⓘ |
| 5 | Datum uz rekorde | pločice „Weiteste Fahrt“ i „Bester Tag“: „18.11. · Tag 12“ (i Konto) |
| 6 | Pogodak po području | Wissen: prekidač **„vom Max.“ / „richtig“** – stablo (područja i grupe) u izabranoj mjeri |
| 7 | Antworten | redak: „x× falsch eingegeben · y× ohne Eingabe · z gemeldete Antworten anerkannt“ (isteklo vrijeme se u podacima ne razlikuje od praznog polja – zato „ohne Eingabe“) |
| 8 | Rijetkost po danu | Fahrtenbuch, otvoreni dan: uz svako pogođeno pitanje „x % gleich“ (`meine_fahrt_gleich`) |

- **Baza:** nova migracija `20261127190000_sprint37_12b_statistik.sql` (cijela `meine_statistik` + dopune; nova `meine_fahrt_gleich(p_datum, p_spiel)`).
  Lokalno (Postgres 16): sve nove vrijednosti, anon odbijen.
- **Igra:** `Statistik.tsx`, `Fahrgast.tsx` (`fahrtenbuchOeffnen`), `Fahrtenbuch.tsx` (udio istih), `lib/server.ts`, `globals.css`, tekstovi
  (`stat2.*`, `tipp.stat_raketen`; uklonjeni `stat2.tz_*`). Stare datoteke: `B_App/_tmp/vor_37_12b/`. `tsc`, `texte:pruefen` ✓.

**Za Kresimira (test 37-12b):** SQL Editor → `20261127190000_sprint37_12b_statistik.sql` → Run (nakon 37-12). Zatim:
1. Statistik → Beste Fahrten: dodir na redak → Fahrgast, liga i dan otvoreni u Fahrtenbuchu.
2. Verlauf: „Letzte 14 Tage“ – stupci u %, crtica prosjeka, dani ispod prosjeka blijeđi.
3. Fahrten: „Wann du fährst“ – 24 stupca, oznake 0 · 3 · 6 …, najjači sat žut.
4. Antworten: kartica Raketen (ako ih ima); redak falsch / ohne Eingabe / anerkannt.
5. Pregled: ispod „Weiteste Fahrt“ i „Bester Tag“ datum i Tag N.
6. Wissen: prekidač „vom Max.“ / „richtig“ mijenja trake i brojke (i u otvorenim grupama).
7. Fahrtenbuch: otvoreni dan – uz pogođena pitanja „x % gleich“.

**Ispravak 12:34 (Kresimir: „sve ide u %, ništa u km“):** „Wie weit du kommst“ i „Wann du fährst“ – udio vožnji u % (visina prema
najvećem stupcu); dani u tjednu – Ø % („Nach Wochentag (Ø %)“); redak iznad: „Median x %“ i „schwächste x %“ umjesto km. Prazne oznake
(24 sata) zauzimaju redak – stupci u istoj liniji. Migracija `20261127190000_…` dopunjena (`median_proz`, `schwaechste`,
`wochentage[].proz`) – **u SQL Editoru još jednom Run**. Lokalno provjereno.

**Ispravak 12:46 (Kresimir):** popis po ligama u „Fahrten“ – Bundesliga + **„Regio – alle Regionen“** zbirno (ponderirani prosjek po broju
vožnji), umjesto retka po regiji. „Nach Wochentag (Ø %)“ pokazuje 0 % dok se dopunjena migracija `20261127190000_…` ne pokrene još jednom
(polje `wochentage[].proz` dolazi tek s njom).

**Ispravci 12:51–12:52 (Kresimir):** „Beste Fahrten“ / Radar / Karte kod „Alle“ – imena kolodvora svih liga u kojima je igrač vozio
(prije su Regio kolodvori stajali kao šifra, npr. „dessau_rosslau“). Odjeljak Duell: popis protivnika **zatvoren**, otvara se gumbom
„Gegner (n) ▸“ (vrijedi i na stranici Duell). Verlauf: **ti = teal, svi = žuta** (bolji kontrast). Bez SQL-a.

**Ispravak 12:54 (Kresimir):** Antworten – Raketen kao **pločica uz ostale** (roza ostaje, „zuletzt: …“ sitno); pločica „Versuche pro Frage“
uklonjena; pločice više ne izgledaju dodirljivo (bez efekta pri prelasku). Otvoreno za razgovor: trebaju li pločice otvarati popise.

**Odluka 12:58 (Kresimir): „Ako je neka pločica klikabilna, mora nešto raditi ili nije klikabilna.“** Antworten:
**Raketen** → popis svih Raketa (najviše 30: odgovor, pitanje, datum) · **richtig** → skok na „Letzte Fehlversuche“ · **nur du** → popis
odgovora koje si dao samo ti (najviše 30) · **gleiche Antwort** → skok na „Seltenste Antworten“ (Wissen) · **beim ersten Versuch** – samo
prikaz. Popis se otvara ispod pločica, ponovni dodir zatvara; ⓘ ostaje zaseban. Pravilo upisano u `B_App/CLAUDE.md`. Migracija
`20261127190000_…` dopunjena (`raketen.liste`, `einzig_liste`) – **još jednom Run**. Lokalno provjereno.

**Odluka 13:57 (Kresimir): poglavlja na sklapanje** – „od Seltenste Antworten do dolje svi sakriveni iza naslova; jednostavnije, a to se
ne gleda baš često“. Otvoreni: pregled (pločice) i vrh Wissena (područja). Zatvoreni (naslov ▸ = gumb): u Wissenu „Seltenste Antworten“,
„Fahrzeuge“, „Nach Frage“; poglavlja Antworten, Verlauf, Fahrten, Beste Fahrten, Karte, Serien, Geblitzt, Duell. Pločica u pregledu, skok iz
Fahrgasta / Duella i skokovi iz pločica „Antworten“ otvaraju ciljano poglavlje. Bez Aboa poglavlja ostaju otvorena (naslov + jedan redak +
gumb za Abo). Bez SQL-a.

**Ispravak 12:16 (Kresimir):** stupci „po redu pitanja“ bili su u km – sada u **% ostvarenih najviše mogućih km** (kao „vom Max.“ u
Wissen; `positionen[].proz`), naslov „Nach Frage (vom Max.)“. Ista migracija `20261127180000_…` je dopunjena – **u SQL Editoru još
jednom Run**. Lokalno provjereno.

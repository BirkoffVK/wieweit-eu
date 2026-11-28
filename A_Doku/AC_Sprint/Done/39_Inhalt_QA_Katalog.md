# Sprint 39 – QA sadržaja Kataloga (Gemini-verzija), put u dev bazu i Testmodus za testere

> Datum: 27. 11. 2026 (14:30–15:30). Odluka Kresimira 14:31: „kreni, ja neću pregledavati ništa“ – Gemini-oznaka „Spremno“ je
> QA, Claude radi drugi (formalni + jezični) prolaz i sam primjenjuje ispravke. Kontekst: dokument 38 (blokada 1: plan dana).

## 1. Nalaz prije posla

- `content/katalog/e01` (1430 YAML, 20. 11.) je **stariji** od Gemini-Excela u `content/source-liste/DE-DE` (25 datoteka, 25. 11.):
  `00 Katalog pitanja - kontrolirana verzija.xlsx` (1440 pitanja, sva „Spremno“, list `Audit_Protokoll` s 556 izmjena) +
  `01…24 … - prosirena verzija.xlsx` (86.068 odgovora: 84.424 `Aktivno`, 1.644 `Neaktivno`).
- Svi YAML-i su `status: entwurf` → `npm run plan` ne bi uzeo **nijedno** pitanje Kataloga. Ponovni uvoz status ne mijenja
  (čuva uređeno), u editoru nema skupne promjene → trebala je opcija uvoza.
- 10 YAML-a koje Python-YAML ne čita (`{ name: Wer wird Millionär?, … }`) `js-yaml` u igri čita bez greške – nije problem.

## 2. Formalna provjera (skripta, svih 25 datoteka)

| Provjera | Rezultat |
|---|---|
| prazna pitanja / bez interpunkcije / dvostruki razmaci | 0 |
| duplikati pitanja (cijeli katalog) | 0 |
| šifre pitanja i odgovora (format, pripadnost, dvostruke) | 0 grešaka |
| pitanja s „Spremno“ | 1440 / 1440 |
| odgovori s neispravnim statusom | 0 |
| **odgovori bez učestalosti** | 85.336 – očekivano, uvoz procjenjuje iz ranga (`pv_quelle: rang`), 732 imaju Wikipediju |
| pitanja s < 10 aktivnih odgovora | 37 (sve zatvoreni skupovi: Grand Slam, 4 Fälle, Edelgase, Planeten …) → `kurzliste` |
| pitanje sadrži svoj odgovor | 55 – bezopasno („Region Stuttgart“ → Stuttgart je najčešći = 0 km) |
| „(z. B. …)“ u pitanju | 22 – Gemini ih namjerno zadržao („nužni primjeri“); primjeri su najčešći odgovori, a igrač traži rijetke → **ostaju** |
| `Neaktivno` čije je ime alias nekog aktivnog odgovora | 1.221 od 1.644 (Gemini spojio sinonime: Metzger → Fleischer, Couch → Sofa); ostalih 423 = uljezi (Heidelberg na „-burg“, Bodensee izvan DE) |
| **sudar aliasa među aktivnim odgovorima** | 184 (npr. „Türgriff“ ima alias „Türklinke“, a „Türklinke“ je zaseban odgovor; „Frankfurt“ alias dvaju odgovora) → riješeno u uvozu (odj. 4) |

## 3. Jezični i sadržajni prolaz (Claude pročitao svih 1440 pitanja + popis svih 1644 `Neaktivno`)

Kvaliteta pitanja je dobra: jednostavan Alltagsdeutsch, DACH-formulacije gdje treba („im DACH-Raum“, AT/CH grupe). Nađeno:

| Šifra | Nalaz | Što je napravljeno |
|---|---|---|
| 18.02.01 | „Nenne einen bekannten Verein aus der 2. Fußball-Bundesliga.“ – sastav lige se mijenja svake sezone (HSV, Köln 2025 u 1. ligi) | preformulirano: „Nenne einen Verein, der in der 2. Fußball-Bundesliga spielt oder gespielt hat.“ (Excel 00 + 18, Audit_Protokoll) |
| 17.06.08 | „Bauernregel- oder Wettermonat im Herbst“ – miješa mjesece, Lostage i stare nazive mjeseci, nejasno | status u Excelu → `Prüfen` (ne ide u plan dok se ne preformulira) |
| 18.05.02, 23.01.09 | „aktueller Nationalspieler“, Ministerpräsident „früher oder heute“ | vremenski ovisno, ali prihvatljivo (igra je „danas“); označiti kod novog izdanja |
| 24.01.04 | Kafka kao „Schriftsteller aus Österreich“ | prihvatljivo (Prag, Austro-Ugarska) |
| 03.05.02 | „echte U-Bahn“ – 4 odgovora | ispravno (Berlin, Hamburg, München, Nürnberg); `kurzliste` |

`Neaktivno` provjereno po popisu: nisam našao isključen ispravan odgovor koji nema aktivnog sinonima. Uobičajeni uzorci:
sinonim (Krankenschwester, Tram, Kettensäge), kratice (RCD, HU, TK), ženski oblici zanimanja (alias), stvarni uljezi (Rügen
„izvan Njemačke“, Drač kao „Hafenstadt am Mittelmeer“, Severn u Nordsee).

## 4. Ugrađeno (bez pokretanja uvoza – samo `--trocken`)

1. **`web/scripts/katalog.mjs`:** odgovori `status: Neaktivno` **ne ulaze u igru** (ni u plan, build, pruefen); ostaju u YAML-u.
2. **`editor/scripts/import.mjs`:**
   - `--freigabe`: pitanje sa `status_katalog: Spremno`, koje je još `entwurf` i nije objavljeno → `status: bereit` + `freigabe: true`;
     uz to, ako nije ručno postavljeno: ≤ 12 aktivnih odgovora → `kurzliste: true` + `komplett: true`, ≤ 20 → `komplett: true`.
   - alias koji je ime ili alias **drugog aktivnog** odgovora istog pitanja ostaje samo kod češćeg (ranijeg) odgovora – 184 sudara → 2.
   - provjera duplikata preskače `Neaktivno` (1450 lažnih prijava → 2).
3. **`web/scripts/plan.mjs`:** `MAX_TAGE` 40 → **60** (dokument 38: ≥ 45–60 dana rezerve).
4. **Excel:** 18.02.01 preformulirano, 17.06.08 → `Prüfen`, oba zapisana u `Audit_Protokoll` (00). Original: `B_App/_tmp/vor_qa_inhalt/`.
5. `B_App/CLAUDE.md`: odjeljak „Izdanja i objava“ dopunjen (QA sadržaja, `Neaktivno`, `--freigabe`).

Suhi prolaz (`node scripts/import.mjs --trocken --freigabe`): 1440 pitanja, 86.033 odgovora, novih 0 / dopunjenih 1440, kratkih 24,
duplikata 2, **1439 pitanja → bereit + freigabe** (17.06.08 ostaje `entwurf`).

Pravilo pri uvozu (nepromijenjeno): uređeno u editoru ostaje (pitanje ako ≠ `frage_quelle`, granice, područje, Rakete, Wikipedija).
Jackpot (🚀 2 po pitanju) i `leichtigkeit` već postoje u svih 1440 YAML-a iz ranijeg rada – uvoz ih čuva.

## 5. Za Kresimira – redoslijed (≈ 10 minuta, bez odluka)

```
cd B_App/editor
npm run import -- --freigabe          # Gemini-verzija u YAML + 1439 → bereit (izvješće: content/katalog/e01/uvoz-izvjesce.md)
cd ../web
npm run pruefen                       # očekivano: upozorenja „zu kurz“ i „jackpot“, bez „kollision“ grešaka
npm run plan -- --ueberschreiben      # 60 dana Bundeslige (dani 1–20 su testni, smiju se pregaziti)
npm run plan:regio                    # po potrebi, ako Regio treba više dana
npm run data
npm run supabase:tage -- --trocken    # pogledati; onda bez --trocken
```

Ako `pruefen` javi „kollision“ ili `plan` stane prije 60 dana – zalijepi ispis, popravljam.

## 5a. Nakon prvog pokretanja (Kresimir 14:50)

- `pruefen`: 2 greške „doppelt“ – „Universum / Das Universum“ (13.06.10) i „Die drei ??? / Die drei !!!“ (15.06.02): normalizacija u igri
  briše član i znakove pa su isti ključ → u Excelu (13, 15) rjeđi odgovor `Neaktivno` + alias kod češćeg; **ponoviti `npm run import -- --freigabe`**.
- `plan`: stao na danu 45 („ne mogu naći trokut“). Uzrok: izbor je uvijek uzimao **najmanje korištenu** stanicu iz uzorka kao prvu, a
  stanice u sredini Njemačke (Kassel, Göttingen, Erfurt, Fulda …) gotovo nemaju partnere na ≥ 450 km zračno – nakon 44 dana su jedine
  s 0 upotreba i blokiraju uzorak. Ispravak u `plan.mjs`: prva je najmanje korištena stanica **koja u uzorku ima dva partnera**;
  dijagnostika (kopija logike izvan repozitorija) daje 60 dana. Nuspojava ostaje: 15 središnjih gradova se nikad ne pojavljuje kao
  stanica (s MIN_LUFT 450 ni ne mogu) – ako ih Kresimir želi, odluka o MIN_LUFT ~400 ili iznimci za sredinu (kasnije).
- Ponoviti: `npm run import -- --freigabe` → `pruefen` (0 grešaka) → `plan -- --ueberschreiben` (60 dana) → `data` → `supabase:tage`.

## 5b. Drugi prolaz (15:00–15:10) – gotovo

- `pruefen` 0 grešaka. `plan` stao na **54 dana** – ne zbog pitanja nego zbog pravila „svaki dan barem jedna kurzliste“: nasumičan izbor
  uz ~50 preostalih kratkih lista nije pogodio nijednu u 400 pokušaja. **Odluka Kresimira 15:06: pravilo ublažiti.** Ugrađeno: kratka
  lista se bira ciljano (jedno područje dnevno), bez nje dan ide dalje → 60 dana. Katalog ima 53 kratke liste (≤ 12 aktivnih); za dulje
  planove prag ≤ 15 ili ostaviti ovako.
- Dani 1–11 (dev): `--ueberschreiben` ih lokalno pregazi, u bazi ostaju odigrani – nebitno; kod prave objave `start` u `spiele.yaml` =
  dan objave = Tag 1, plan od dana 1 u novu bazu (Kresimir 15:06).
- **Izvršeno (Kresimir 15:09): import --freigabe, plan 60 dana, data, supabase:tage – osnovni dani su u dev bazi.** Blokada 1 iz dok. 38 riješena.

## 6. Duel-pitanja (≈ 40.000)

Isti princip, odvojen tok: `npm run duell` (editor) iz Excela → `content/duell/`, `npm run supabase:duell -- --trocken` pa bez;
uzima samo `freigabe: true`. Mogu u obrocima kako QA napreduje – baza se ne mora puniti odjednom. Produkcijska baza se poslije radi
iznova istim skriptama (odluka 14:07: dvije baze tek prije javne objave).

### 6a. Pregled Hydrogen-odgovora, grupe 01–06 (Kresimir 15:41, `content/duell-generator/odgovori_hydrogen`)

- 154 datoteka, 18.552 zapisa, 1.540 duplikata → **≈ 17.000 jedinstvenih pitanja** (01: 1.979 · 02: 3.196 · 03: 3.106 · 04: 2.743 ·
  05: 2.853 · 06: 3.127), 60–90 % aktivnih pojmova grupe. Projekcija za 24 grupe ≈ 65–80.000 (Kresimir: „80.000 pojmova … više nego dovoljno“).
- Kvaliteta (uzorak 30 + sva NICHT-pitanja): upotrebljivo – tečan Alltagsdeutsch, bez odavanja pojma, distraktori iz kategorije, točna
  objašnjenja; 36 % leicht / 42 % mittel / 22 % schwer; `nicht_dazu` 1,4 %.
- Greške iz ručnog lijepljenja: 22 datoteke s više JSON blokova zaredom; `04/odgovor_duell_de_04_04_02.json` = zalijepljen chat-prompt
  (podgrupa nedostaje); `01/odgovor_duell_de_01_03_04.json` samo 9 od 113 (odrezan odgovor); 22 pitanja s točnim odgovorom među
  krivima (NICHT-pitanja); 18 neispravnog oblika; ~1.300 „moguće curenje“ (većina lažno: „-heim“ kod „Stadt auf -heim“; pravo:
  „Borussia **Dortmund**“, „**Radeberg**er“, „Ribbeck im **Havelland**“).
- **`2_sastavi_i_provjeri_excel.py` popravljena** (kopija prije: `_tmp/duell_qa/…_vor_27_11.py`): čita više JSON blokova, ograde i
  `.md/.txt`; duplikati šifri → prvi vrijedi; zapisi bez 7 polja preskočeni; nepoznate šifre ignorirane; prazan odgovor javlja
  „ponoviti u Hydrogenu“; **sumnjivi redci idu u Excel sa `status: unsicher`** (točan među krivima, cijeli pojam u pitanju, prazno
  objašnjenje, krivi typ/težina, NICHT bez velikih slova, duplikat opcija, duljina) – uvoz ih ne pušta u igru; curenje dijela pojma
  ostaje `ok` + upozorenje; paketi se traže i u `done/`. Probni prolaz: 01: 2.782 ok / 43 unsicher / 107 nedostaje (01_03_04);
  02: 2.264 ok / 46 unsicher / 2 nedostaje.
- Dalje (Kresimir): ponoviti 01_03_04 i 04_04_02 u Hydrogenu → `python 2_sastavi_i_provjeri_excel.py` → Excel iz `gotovi_excel/` u
  `content/duell/eingang/` → `npm run duell -- --freigabe` (editor/) → `npm run supabase:duell` (web/).

### 6b. Uvoz u dev bazu (16:08–16:25) – gotovo

- `npm run duell` je paket uzimao iz stupca `paket` (generator piše ime grupe `de-01` za sve podgrupe) → 25 datoteka se pregazilo u jedan
  YAML (481 pitanja). **Popravak `editor/scripts/duell.mjs`:** paket = ime datoteke (`de_01_03_03`). Krivi `de-01…05.yaml` u
  `_tmp/duell_qa/de_krivi_paketi_27_11/`.
- `supabase:duell` s 9.656 pitanja odjednom → `statement timeout` (funkcija red po red). **Migracija
  `20261127220000_sprint39_duell_laden.sql`:** `duell_fragen_laden` skupno (jedan insert … on conflict) + `duell_fragen_deaktivieren(p_ids)`;
  skripta šalje obroke po 1.500 i na kraju deaktivira ono čega više nema. ✅ SQL izvršen, uvoz prošao (Kresimir 16:24):
  **novih 9.604, ažuriranih 52 (testna), neaktivnih 720 (stara)**; po temi 01: 3.361 · 02: 3.144 · 03: 2.101 · 04: 638 · 05: 389.
- Otvoreno: Exceli za ostatak 03–06 (`python 2_sastavi_i_provjeri_excel.py` sad nalazi pakete u `done/`) → još ≈ 7.000; ponoviti
  Hydrogen za 01_03_04 i 04_04_02; grupe 07–24 po istom putu.

## 7. Testna lista (nakon uvoza i plana)

1. `npm run pruefen` bez grešaka „kollision“ / „doppelt“ za Katalog.
2. `npm run plan -- --ueberschreiben` daje 60 dana; ispis „Katalog – spremnih 1439“, svaki dan barem jedna kurzliste.
3. Editor (`npm run editor`): pitanje 07.03.02 – „Metzger“ ima status Neaktivno, „Fleischer“ alias Metzger; 18.02.01 novi tekst;
   17.06.08 ostaje entwurf; 19.06.07 (Grand Slam) ima kvačice komplett + kratka lista.
4. Lokalno (`npm run mobil`), Testmodus: vožnja s novim danom; odgovor „Metzger“ na 07.03.02 prepoznat kao Fleischer; „Heidelberg“
   na „Stadt auf -burg“ (01.03.02) **nije** prihvaćen.
5. `npm run supabase:tage -- --trocken`: odigrani dani se ne mijenjaju; novi dani 21–60 upisani.

## 8. Testmodus samo za testere (odluka Kresimira 15:13–15:15: „testni modus samo ja … ili 5 maila u adminu“)

**Što je ugrađeno**
- Migracija `20261127210000_sprint39_testmodus.sql`: postavka `testmodus_emails` (tip `emails`, područje „Testmodus“ u Admin →
  Einstellungen, do 5 adresa odvojenih zarezom, predispunjeno `nova.rjesenja@gmail.com`); `admin_einstellung_setzen` provjerava oblik;
  `bin_tester()` (igra, prijavljeni korisnik po e-pošti iz JWT-a; anonimni nikad), `ist_tester(uid)` (Edge Function, service_role).
  Provjereno na lokalnom Postgresu (tester / drugi / anonimni, 6 adresa → greška, prazno = nitko).
- Igra: `lib/testmodus.ts` (živa vrijednost + događaj), `useTestmodus()` u `allgemein.ts`; `lib/server.ts` postavlja stanje nakon
  sesije, u `kontoLaden` (prijava/odjava) i pri `abmelden`. Komponente Spiel, Partie, Tagesbilanz, Ansichten (Mehr) čitaju hook.
  Bez servera (`NEXT_PUBLIC_WIEWEIT_LOKAL=1`) Testmodus je uvijek uključen. `?tag=N` u budućnost samo za testere (nalaz 37-13 zatvoren).
- Edge Function `fahrt`: `WIEWEIT_TESTMODUS` je sada glavni prekidač (0 = nitko; zadano uključeno), po zahtjevu `ist_tester(uid)`
  (predmemorija 60 s), `AsyncLocalStorage` – bez dijeljenja među zahtjevima. `deno check` prolazi.
- Admin: područje „Testmodus“ u Einstellungen (tekstovi `admin.es_bereich_test`, `admin.es_fehler_einstellung_emails`, `npm run texte:admin`).
- `tsc` (web) ✓, `texte:pruefen` ✓. Sigurnosne kopije: `B_App/_tmp/vor_39_testmodus/`.

**Za Kresimira** (✅ izvršeno 15:29: SQL + deploy `fahrt`)
1. SQL Editor: `20261127210000_sprint39_testmodus.sql`.
2. `npm run supabase:sync` (web/) → deploy `fahrt` (naredba u CLAUDE.md).
3. Admin → Einstellungen → „Testmodus“: provjeriti adresu, po želji dodati do 4 adrese ukućana.

**Testna lista**
1. Gost (neprijavljen): naslovnica bez izbora dana, Mehr bez „Test“ odjeljka, Tagesbilanz bez „Tag zurücksetzen“; broj kao odgovor
   („30“) nije prihvaćen kao km.
2. Prijava s nova.rjesenja@gmail.com: bez ponovnog učitavanja (najkasnije nakon otvaranja Fahrgasta) pojave se testni gumbi; broj kao
   odgovor radi; „Feier testen“ radi; `?tag=60` otvara dan 60.
3. Prijava drugim računom (npr. Google testni): ništa od toga; `?tag=60` otvara današnji dan.
4. Odjava: gumbi nestaju.
5. Admin: `testmodus_emails` → „a@b.de, c@d.com“ sprema malim slovima bez razmaka; 6 adresa ili „kriva adresa“ → poruka o grešci;
   prazno → ni ti nemaš Testmodus (vrati adresu).

**Nalaz 39b (27. 11. 2026, online): na Androidu Testmodus ostaje isključen**
- Simptom: isti račun (nova.rjesenja@gmail.com) – na računalu (prijava tijekom sesije) testni gumbi rade; na Androidu (Chrome / PWA,
  sesija već spremljena pri pokretanju) ih nema, a Edge Function (`ist_tester` po uid) i sve ostalo s računom rade.
- Uzrok (dva dijela):
  1. `bin_tester()` je čitao e-poštu i `is_anonymous` iz **claimova JWT-a**. Access token nosi stanje iz trenutka izdavanja – spremljena
     sesija s tokenom izdanim dok je igrač još bio gost (prije povezivanja e-poštom / Googleom) ili prije osvježenja kaže „anonimno, bez
     e-pošte“ → `false`, iako `auth.users` (pa i Edge Function) kaže „tester“.
  2. Igra je pamtila rezultat **po korisniku** (`testerFuer = user.id`): prvi (pogrešni) `false` blokirao je svaku sljedeću provjeru,
     pa ni osvježen token (`TOKEN_REFRESHED`) nije ništa promijenio do ponovnog učitavanja. Istodobne provjere (sitzung,
     `INITIAL_SESSION`, kontoLaden) mogle su se i pregaziti – kasniji odgovor starije provjere.
  Sumnje (b) i (c) otpadaju: Supabase šalje `INITIAL_SESSION` svakom novom slušaču, a `useTestmodus()` čita živu vrijednost pri
  montiranju i sluša događaj. (d) otpada: igra nema service workera, Cloudflare HTML statičnih datoteka revalidira.
- Ispravak:
  - Migracija `20261127230000_sprint39b_bin_tester.sql`: `bin_tester()` = `ist_tester(auth.uid())` – igra i server odlučuju isto, iz
    `auth.users`, bez obzira na starost tokena.
  - `lib/server.ts`: provjera se pamti **po access tokenu** (novi token = nova provjera); vrijedi samo zadnja pokrenuta provjera
    (`pruefNr`); poziv iz `onAuthStateChange` odgođen `setTimeout(…, 0)` (preporuka supabase-js – bez poziva klijenta u callbacku).
  - `tsc` ✓, `texte:pruefen` ✓, bez novih tekstova. Sigurnosne kopije: `B_App/_tmp/vor_39b_testmodus/`.

- **Drugi dio nalaza (18:10, provjereno na telefonu preko USB-a / DevTools):** nakon SQL-a i deploya telefon prepoznaje testera
  (`bin_tester` → `200 true`, na naslovnici „Testmodus · Tag“), ali u pitanju nema retka „Test: 15 … 175“. Uzrok: pravilo za mobitel
  iz Sprinta 26 (B3/MOB-04) – dok je polje za odgovor u fokusu (tipkovnica), `globals.css` skriva i `.test-zeile`; polje se na
  mobitelu odmah fokusira, pa redak nije bio vidljiv nikad. Ispravak: `.test-zeile` maknut iz tog pravila (zaglavlje i traka napretka
  se i dalje skrivaju). „Test: leicht“ u retku iznad pitanja (`.wo`) i dalje se skriva uz otvorenu tipkovnicu – kao i „Selten gewinnt“.
  Broj kao odgovor (km) radio je i prije – skriven je bio samo podsjetnik.
  **Potvrđeno nakon deploya (Android, Chrome, preko USB-a):** `.test-zeile` u pitanju vidljiva (`display: block`) uz otvorenu
  tipkovnicu; na naslovnici „Testmodus · Tag“.

**Za Kresimira (39b)**
1. SQL Editor: `20261127230000_sprint39b_bin_tester.sql`.
2. `npm run build` (web/) → `npm run deploy` (worker/). Edge Function se ne mijenja.

**Testna lista 39b (mobitel)**
1. Hladni start PWA-a (aplikaciju zatvoriti i iz popisa nedavnih) s već prijavljenim testnim računom: testni gumbi (izbor dana,
   „Test: 15 … 175“) bez ručne prijave.
2. Isto u Chromeu (ne PWA) nakon zatvaranja kartice.
3. Odjava: gumbi nestaju odmah; kao gost ih nema.
4. Ponovna prijava kodom ili Googleom: gumbi se pojave bez ponovnog učitavanja.
5. Prijava drugim računom (nije na popisu): gumbi se ne pojave; povratak na testni račun → pojave se.
6. PWA ostaviti u pozadini > 1 h pa vratiti: gumbi ostaju.

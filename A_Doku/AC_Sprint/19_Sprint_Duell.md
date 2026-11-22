# 19 — Sprint Duell

> **Tko izvodi:** Claude (Opus) u sesiji s PC-om. Prebaciti u `A_Doku/AC_Sprint/19_Sprint_Duell.md`.
> **Izvor:** razgovor s Kresimirom 20. i 22. 11. 2026 (s mobitela).
> **Stanje:** odluke za otvorene teme donesene 22. 11. 2026 (odjeljak 5); P9 (Abo za duel) u fazi pretplate.
> **Redoslijed:** 16 Bahnhöfe → 17 Reisen → 18 Freundesligen → **19 Duell** → 20 Bodovi i postignuća → pretplata i opseg
> besplatnog/plaćenog. Treba li Abo za duel, odlučuje se tek u fazi pretplate.
> **Preduvjet:** Sprint 18 Freundesligen – **prijatelji su članovi privatnih liga** (odluka Kresimira 22. 11. 2026),
> popis „Deine Mitspieler“ i blokiranje.

## 0. Prije početka (obavezno)
1. `B_App/CLAUDE.md`; `A_Doku/AC_Sprint/18_Sprint_Freundesligen.md`; `13_Pozivnice_i_lige.md` (pozivnice, funkcije
   `liga_*` kao uzor); `11_Izdanja_i_objava.md` (izdanja, `freigabe`); `09_Editor_Aplikacija.md` (uvoz iz Excela); `15_…`.
2. Pročitati stvarni kod: `web/components/Ligen.tsx`, `Konto.tsx`, `Fahrtenbuch.tsx`, `lib/server.ts`, migracije 13 i 18.

**Pravila rada (kao Sprint 15):** komunikacija na hrvatskom, tekstovi u igri njemački („du“); git, deploy, SQL Editor i
`npm install` samo Kresimir; build i preglednik samo uz izričitu dozvolu; `tsc`, `deno check`, generatori i provjera
migracija na lokalnom Postgresu dopušteni; ništa se ne briše (staro u `_tmp`); tajne nikad u chat; odluke s Kresimirom
(„odluka Kresimira, datum“), **prijedlog Claude** nije odluka; na kraju „Što je ugrađeno“ + testna lista, README tablica,
po potrebi `B_App/CLAUDE.md`.

## 1. Odluke Kresimira
- **20. 11. 2026 (koncept):** samo tipovi „Was gehört dazu?“ i „Was gehört nicht dazu?“, 4 odgovora, samo provjerljive i
  jednoznačne činjenice; uz svaki od 4 odgovora jedna rečenica objašnjenja; duel je asinkron; pitanja se troše po paru
  igrača; sprema se u Fahrtenbuch.
- **20. 11. 2026 (večer):** organizirati i igrati duel smije svaki prijavljeni član.
- **22. 11. 2026:**
  - **Prijatelji su privatne lige** (nema zasebne liste prijatelja); netko može biti u više privatnih liga. Protivnik za
    duel s prijateljem bira se iz članova mojih Freundesliga (Sprint 18).
  - **Duel mora biti moguć asinkrono.**
  - **Bez prijatelja igra upari dva nasumična igrača** – u pravilu **samo igrače koji su online**, uz **potvrdu da igrač
    sudjeluje** (oba potvrde prije početka).
  - **Format:** 5 rundi × 3 pitanja, 20 s po pitanju, tko otvara rundu bira područje.
  - **Duel samo za prijavljene**; nasumično uparivanje samo među prijavljenima.
  - **Rok za potez: 24 sata.**
  - **Prikazuje se ime koje igrač ima** (Spitzname, inače Fahrgast-…); e-pošta nikad.
  - **Nema e-pošte za duel.** E-pošta se šalje samo kad mora (kod za prijavu); obavijesti poput „Du bist dran“ ne idu
    e-poštom, samo u igri.
  - **Pitanja:** testna mogu biti bilo kakva; **prva prava pitanja radi ChatGPT** po formatu iz 3a (čišćenje ovdje prije
    uvoza, kao Katalog).
- *Napomena Claude (za potvrdu):* pravilo „nema e-pošte osim nužne“ dira i postojeću e-poruku o kraju probe
  (`probeErinnern`, Sprint 06b) – ostaje li ona (kao nužna obavijest prije kraja besplatnog razdoblja) ili se ukida?
  Odluka u fazi pretplate; do tada se ne dira.

## 2. Tijek duela
- **Duel = 5 rundi × 3 pitanja** (15 pitanja). Oba igrača odgovaraju na ista 3 pitanja runde. Tko otvara rundu, bira jedno
  od 3 ponuđena područja (geografie, natur, essen …); otvaranje se izmjenjuje.
- **20 sekundi po pitanju**, odgovor = jedan od 4 gumba; točno = 1 bod. Vrijeme mjeri server (`gezeigt_um` → odgovor).
- **Asinkrono:** svatko igra svoj potez kad stigne; **rok 24 h po potezu**. *Prijedlog Claude:* kad rok istekne, duel
  završava – tko nije odigrao, gubi; ako nijedan nije igrao, „abgelaufen“ bez rezultata.
- **Neriješeno:** QuizDuell poznaje neriješeno (u rangu donosi bodove samo protiv jačeg protivnika). *Prijedlog Claude:*
  isto – neriješeno ostaje neriješeno, bez dodatnog pitanja; u rangu pola pobjede (vidi P6).
- **Izazov člana lige** (popis „Deine Mitspieler“, Sprint 18; i iz tablice lige): igrač A izazove → B prihvati ili odbije
  (u igri) → A otvara prvu rundu.
- **Nasumični protivnik:** samo online igrači koji traže protivnika; kad se nađe par, oba dobiju „Gegner gefunden –
  Mitspielen?“ i potvrde (npr. u 30 s); tek tada duel kreće, dalje asinkrono s rokom 24 h. Blokirani (Sprint 18) se nikad
  ne uparuju. Nakon duela po želji „In eine Freundesliga einladen“ (pozivnica lige).
  *Prijedlog Claude (tehnika):* „online“ = otvoren ekran „Zufälliger Gegner“ koji šalje znak svakih ~5 s (bez Realtimea).
- **„Du bist dran“ – samo u igri:** oznaka na 👥 Freunde (i kratko na Heute) s imenom protivnika i preostalim vremenom.
- **Nakon odgovora:** odmah točan odgovor i 4 rečenice objašnjenja. Odgovor protivnika vidi se tek kad je i on odigrao rundu.
- **Fahrtenbuch:** završeni dueli u kalendaru (dan završetka), s protivnikom i rezultatom.

## 3. Model podataka

### 3a. Pitanja duela – sadržaj u gitu (kao Katalog) – ujedno specifikacija za ChatGPT
`B_App/content/duell/e01/<id>.yaml` – izdanja kao Katalog (Sprint 11), id `duell_e01_NNNN`:
```yaml
id: duell_e01_0001
typ: dazu              # dazu = točno jedan pripada | nicht_dazu = točno jedan ne pripada
frage: "Welcher ist ein Schweizer Kanton?"
bereich: geografie     # jedno od 8 područja
schwierigkeit: leicht  # leicht | mittel | schwer
liste: kat_e01_01_02_03   # po želji: popis iz Kataloga iz kojeg je pitanje izvedeno
antworten:             # točno 4; redoslijed miješa server
  - { text: "Glarus",      richtig: true,  erklaerung: "Glarus ist einer der 26 Schweizer Kantone." }
  - { text: "Vorarlberg",  richtig: false, erklaerung: "Vorarlberg ist ein österreichisches Bundesland." }
  - { text: "Elsass",      richtig: false, erklaerung: "Das Elsass liegt in Frankreich." }
  - { text: "Südtirol",    richtig: false, erklaerung: "Südtirol ist eine Provinz in Italien." }
quelle: "wikidata:Q23058"   # ili poveznica na izvor
status: entwurf        # entwurf | bereit
freigabe: false        # u igru samo bereit + freigabe; nakon objave veroeffentlicht (kao Katalog)
```
- **Excel za ChatGPT:** jedan redak po pitanju – id, typ, frage, bereich, schwierigkeit, 4 × (text, richtig, erklaerung),
  quelle. Uvoz u YAML (`npm run import -- --duell` ili zasebna naredba); čišćenje i provjera izvora ovdje prije uvoza.
- **Pravilo točnosti:** krivi odgovor mora sigurno biti kriv; za pitanja izvedena iz naših popisa samo **zatvoreni i
  potpuni popisi** (`typ: geschlossen`, `komplett: true`).
- `npm run pruefen`: točno 4 odgovora, točno 1 točan (dazu) ili točno 1 netočan (nicht_dazu), svaki ima objašnjenje,
  nema duplikata, ispravna polja.

### 3b. Baza (Supabase) – igrači nemaju izravan pristup tablicama, sve preko funkcija `duell_*`
| Tablica | Polja (glavna) |
|---|---|
| `duell_fragen` | `id`, `edition`, `typ`, `frage`, `bereich`, `schwierigkeit`, `antworten` (jsonb s `richtig` i `erklaerung` – **nikad u preglednik prije odgovora**), `aktiv`, `gespielt`, `richtig_anteil` – puni `npm run supabase:duell` iz YAML-a |
| `duelle` | `id`, `art` (`liga` / `zufall`), `liga_id` (zajednička liga, ako izazov iz lige), `spieler_a`, `spieler_b`, `status` (`angefragt` / `laeuft` / `beendet` / `abgelaufen` / `abgelehnt`), `runde`, `am_zug`, `frist` (24 h), `punkte_a`, `punkte_b`, `sieger` (null = neriješeno), `erstellt`, `beendet` |
| `duell_runden` | `duell_id`, `nr` (1–5), `bereich`, `gewaehlt_von`, `fragen` (3 id-a), `erstellt` |
| `duell_antworten` | `duell_id`, `runde`, `pos` (1–3), `user`, `gezeigt_um`, `antwort` (0–3 ili null = isteklo), `richtig`, `zeit_ms` |
| `duell_gesehen` | `user`, `frage_id`, `am` – pravilo ponavljanja prema P3b |
| `duell_suche` | `user`, `seit`, `zuletzt_da` (znak „online“), `angebot` (predloženi par i rok potvrde) |
| `duell_wertung` | `user`, `rating`, `duelle`, `siege`, `remis`, `niederlagen`, `aktualisiert` (P6) |

Funkcije (security definer, kao lige): `duell_herausfordern(user)` (samo član zajedničke lige, nije blokiran),
`duell_annehmen` / `duell_ablehnen`, `duell_suchen()` / `duell_bestaetigen()`, `duell_runde_waehlen(bereich)`,
`duell_frage(duell, runde, pos)` (bilježi `gezeigt_um`, vraća pitanje bez rješenja), `duell_antworten(…)` (provjera 20 s +
tolerancija, vraća rješenje i objašnjenja), `meine_duelle`, `duell_detail`; cron: istekli rokovi (24 h) → završetak i
rang; istekle ponude u `duell_suche`. Rezultat duela javlja se Sprintu 20 (bodovi i postignuća).

## 4. (Prijatelji = Freundesligen → Sprint 18)

## 5. Odluke Kresimira 22. 11. 2026 (večer) – otvorene teme
- **P3b Potrošnja pitanja – kombinacija:** nikad isto pitanje u istom paru igrača; istom igraču ponovno tek nakon
  **60 dana**; velik fond (ChatGPT izdanja + pitanja izvedena iz naših zatvorenih i potpunih popisa); prelaka/preteška
  pitanja van po statistici (`richtig_anteil`).
- **Nitko online – čekati, pa otvoreni duel:** do 60 s traži se online igrač; ako ga nema, igrač može ostaviti
  **otvoren duel** – odigra prvu rundu, a prvi sljedeći igrač koji traži protivnika preuzme ga (rok 24 h).
- **P6 Rang – svi dueli** (i s prijateljima) mijenjaju Elo-rang (start 1000; pobjeda 1, neriješeno ½, poraz 0).
- **P7 Ograničenje – do 5 istodobnih duela** bez pretplate (broj u bazi, konačno u fazi pretplate).
- **Istekao rok (24 h) – duel se poništava:** bez rezultata i bez promjene ranga (ne „tko nije igrao gubi“).
- **Neriješeno ostaje neriješeno** (½ u rangu), bez dodatnog pitanja.
- **Pitanja – prije izvedbe razgovor (Kresimir 22. 11. 2026):** duel-pitanja graditi iz **naših postojećih pitanja s
  puno odgovora** (content, i sve Regio lige) i to dati ChatGPT-u na generiranje; testna pitanja (bilo kakva) Claude
  pravi sam i stavlja u bazu.
- **Pitanja – odluke Kresimira 22. 11. 2026 (razgovor):**
  - **Smjer: od pojma prema pitanju.** Svaki pojam (odgovor) s naših popisa je odgovor, a pitanje se tek kreira; broji
    se po pojmovima, ne po pitanjima Kataloga (Katalog DE ≈ 44 000 pojmova / ≈ 34 000 različitih; Regio ≈ 52 000 /
    ≈ 35 000; stanje 22. 11. 2026).
  - **Spoileri nisu problem:** igrači smiju u duelu učiti odgovore – poredak u dnevnoj igri ionako ovisi o odgovorima
    drugih igrača.
  - **Regio pitanja = posebno područje „Regional“** (tko otvara rundu može birati), ne miješaju se u ostala područja.
  - **Tipovi:** „Was gehört dazu?“ i „Was gehört nicht dazu?“ **podjednako**.
  - **Jedno pitanje po pojmu po svakom popisu** (pojam na više popisa dobije više pitanja).
  - **Prvi krug: samo poznatiji pojmovi (pv ≥ 1000)** – ≈ 24 000 DE + ≈ 30 000 Regio.
  - **Uz svaki od 4 odgovora jedna rečenica** (zašto točan / zašto netočan).
  - **Prvu pripremu radi ChatGPT iz svojih podataka u chatu**, u paketima od 500 pojmova po ligi (Bundesliga + 5 Regio);
    Kresimir pušta s mobitela, Excel datoteke skida na PC; ispravci kasnije kod nas (uvoz s provjerama).
    Prompt i model podataka: `19a_Prompt_ChatGPT_Duell_Fragen.md`.

## 5b. 19a ugrađeno (Claude, 22. 11. 2026)
- Prompt i model podataka za ChatGPT: `19a_Prompt_ChatGPT_Duell_Fragen.md` (Excel `duell_<paket>.xlsx`, list „Fragen“
  s 25 stupaca, list „Protokoll“; paketi od 500 pojmova po ligi).
- Uvoz i provjera: `editor/scripts/duell.mjs` (`npm run duell` u `editor/`) – `content/duell/eingang/*.xlsx` →
  `content/duell/<liga>/<paket>.yaml` (+ `.neu.yaml` ako paket postoji), izvještaj `content/duell/pruefbericht.md`;
  pogreške (F) i upozorenja (W) opisane u `content/duell/README.md`. Uvezena datoteka seli u `eingang/importiert/`.
  Provjereno na probnoj datoteci (ispravan redak, redak s pogreškama, preskočen redak) – probni izlaz u
  `web/_tmp/duell-importtest-2026-11-22/`.
- 50 testnih pitanja (25 `dazu`, 25 `nicht_dazu`, 2 „Regional“): `content/duell/test/test-001.yaml` – provjera 0 pogrešaka.
- **U bazu idu sa 19b** (tablica `duell_fragen` i punjenje iz YAML-a) – još nije napravljeno.

## 5a. Polazni tekst otvorenih tema (arhiva)
- **P3b Potrošnja pitanja** (Kresimir: „pitanja će se brzo potrošiti, a jedna igra je malo – moramo razgovarati“).
  Duel = 15 pitanja; igrač s 3 duela dnevno ≈ 1350 pitanja mjesečno. Mogućnosti:
  1. nikad isto pitanje unutar para, istom igraču ponavljanje nakon N dana (QuizDuell ponavlja pitanja);
  2. veliki fond: izdanja od ChatGPT-a (npr. 3000+) i pitanja izvedena iz naših zatvorenih popisa;
  3. ograničenje broja duela (veza s P7 i fazom pretplate – načelo 22. 11.: prosječni igrač bez pretplate);
  4. statistika po pitanju (`richtig_anteil`) – preteška/prelaka van, težina za uparivanje.
- **Nitko nije online** za nasumični duel (osobito na početku): čekati, odustati ili iznimno otvoriti duel kojemu se
  netko pridruži kasnije?
- **P6 Jačina igrača.** *Prijedlog Claude:* Elo-rang u `duell_wertung` – start 1000; pobjeda 1, neriješeno 0,5, poraz 0;
  K = 32 za prvih 20 duela, zatim 16. Računaju se svi dueli ili samo nasumični (otvoreno). Uparivanje: najbliži rang među
  online igračima, raspon se širi s vremenom čekanja. Prikaz: broj + razina (neutralni nazivi, bez marki) – uskladiti s
  razinama iz Sprinta 20.
- **P7 Ograničenja:** istodobni dueli po igraču – Kresimir razmišlja (načelo: prosječni igrač bez pretplate).
- **P9 (faza pretplate):** Abo za duel.

## 6. Koraci (nakon odjeljka 5)
- **19a** model pitanja: YAML + Excel format za ChatGPT, uvoz, `pruefen`, testna pitanja (bilo kakva).
- **19b** baza duela, funkcije, uparivanje (online + potvrda), rang, cron rokova – provjera na lokalnom Postgresu.
- **19c** igra: prikaz „Duell“ (popis duela, izazov/prihvat, „Du bist dran“ u igri, izbor područja, pitanje s 20 s,
  rješenje s objašnjenjima, rezultat), nasumični protivnik, Fahrtenbuch.
- **19d** dokumentacija i testna lista.
- Sadržaj paralelno: ChatGPT pravi prvo izdanje duel-pitanja po formatu 3a.

## 7. Nije u sprintu
Freundesligen i blokiranje (Sprint 18), bodovi i postignuća (Sprint 20), e-pošta i web-push obavijesti, pretplata/Abo za
duel, javna rang-lista, turniri.

## 8. Testna lista za Kresimira (dopuniti nakon izvedbe)
1. SQL Editor: migracija Sprinta 19.
2. Dva računa u istoj Freundesligi: izazov → prihvat → 5 rundi naizmjence, izbor područja, 20 s po pitanju,
   objašnjenja nakon odgovora.
3. „Du bist dran“ s imenom protivnika u igri; rok 24 h (test s kraćim rokom).
4. Nasumični protivnik: oba online → „Gegner gefunden“ → potvrda → duel.
5. Rezultat, neriješeno, rang; duel u Fahrtenbuchu.
6. Blokiran igrač ne može izazvati ni biti uparen; igrač izvan zajedničke lige ne može biti izazvan.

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

- **23. 11. 2026 (testiranje):** **dueli i za goste** (mijenja „duel samo za prijavljene“ od 22. 11.) – prekidač
  `duell_konst()->'gaeste'` (migracija `20261123110000_sprint19c_duell_gaeste.sql`); prije objave odlučiti ostaje li.
  Gost koji se kasnije prijavi zadržava duele, odgovore i rang (`duell_merge` u `ligen_merge`). **Otvoreni duel odmah**,
  bez čekanja 60 s (gumb „Offenes Duell starten“ vidljiv od početka traženja).

- **23. 11. 2026 – NOVI TOK „cijeli duel odjednom, svatko svojim tempom“** (mijenja izmjenu rundi i 20 s od 22. 11.):
  izazivač ne čeka protivnika – odmah odigra svih 5 rundi × 3 pitanja i sam bira područje svake runde (1 od 3); protivnik
  dobiva izazov tek kad izazivač završi i igra **ista pitanja** kad hoće i kojom brzinom hoće (može prekinuti i nastaviti;
  rok 24 h); **bez vremena po pitanju** (prekidač `duell_konst()->'zeitlimit'` = false; vrijeme kasnije, npr. kad su oba
  online); **nitko ne vidi tuđe odgovore ni bodove dok oba ne završe**, tada oba vide rezultat. Migracija
  `20261123120000_sprint19c_duell_ganz.sql` (postojeći aktivni testni dueli se prekidaju). Odjeljak 2 niže opisuje stari tok.
- **23. 11. 2026 (nakon prvog testa):** protivnik dobiva **ista pitanja** koja je izazivač izabrao (potvrđeno); **20 s po
  pitanju**, bez odgovora ili prekasno = netočno (`zeitlimit` = true, migracija `…130000_sprint19c_duell_zeitlimit.sql`);
  između pitanja smije se prekinuti. **Nakon duela:** ⚔️ Revanche (tko klikne igra prvi, i bez zajedničke lige),
  📤 Teilen (tekst rezultata), 👥 poziv protivnika u svoju Freundesligu **u igri** (protivnik ga vidi na vrhu 👥 Freunde:
  „Mitspielen“ / „Nein danke“; poziva igrač s računom) – migracija `…140000_sprint19c_duell_danach.sql`.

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
    Prompt i model podataka: `19a_Prompt_ChatGPT_Duell_Fragen.md` (od 23. 11. zamijenjen promptima V9, vidi 5e).
  - **23. 11. 2026 – ulaz su naši izvorni Excel popisi** (`content/source-liste/DE-DE`, `DE-R1` … `DE-R5`; jedna
    datoteka po grupi i ligi): svaki prihvaćeni odgovor je točan odgovor jednog duel-pitanja; ChatGPT ne koristi
    svoje podatke ni kodove (verzija 4 prompta; verzije 1–3.1 su davale stare kodove i loše pakete).

## 5b. 19a ugrađeno (Claude, 22. 11. 2026)
- Prompt i model podataka za ChatGPT: `19a_Prompt_ChatGPT_Duell_Fragen.md` (Excel `duell_<paket>.xlsx`, list „Fragen“
  s 25 stupaca, list „Protokoll“; paketi od 500 pojmova po ligi).
- Uvoz i provjera: `editor/scripts/duell.mjs` (`npm run duell` u `editor/`) – `content/duell/eingang/*.xlsx` →
  `content/duell/<liga>/<paket>.yaml` (+ `.neu.yaml` ako paket postoji), izvještaj `content/duell/pruefbericht.md`;
  pogreške (F) i upozorenja (W) opisane u `content/duell/README.md`. Uvezena datoteka seli u `eingang/importiert/`.
  Provjereno na probnoj datoteci (ispravan redak, redak s pogreškama, preskočen redak) – probni izlaz u
  `web/_tmp/duell-importtest-2026-11-22/`.
- 50 testnih pitanja (25 `dazu`, 25 `nicht_dazu`, 2 „Regional“): `content/duell/test/test-001.yaml` – provjera 0 pogrešaka.
- **U bazu idu sa 19b** – ✅ vidi 5c.

## 5c. 19b ugrađeno (Claude, 23. 11. 2026) – baza duela
- **Migracija** `supabase/migrations/Done/20261123100000_sprint19b_duell.sql` (idempotentna) + raspored
  `20261123100100_sprint19b_duell_zeitplan.sql` (pg_cron svakih 10 min `duell_ablauf()` – izravno u bazi, bez tajnog ključa).
- **Tablice** (igrači nemaju izravan pristup): `duell_fragen`, `duelle`, `duell_runden` (ponuda 3 područja spremljena,
  izabrano područje, 3 pitanja, redoslijed odgovora isti za oba igrača), `duell_antworten` (vrijeme mjeri server),
  `duell_gesehen`, `duell_suche`, `duell_wertung`. Brojke na jednom mjestu: `duell_konst()`.
- **Funkcije za igru (RPC iz preglednika, kao lige):** `duell_herausfordern(user)`, `duell_annehmen`, `duell_ablehnen`
  (izazvani odbija / izazivač povlači), `duell_suchen()` (svakih ~5 s: warten | gefunden | start), `duell_bestaetigen(duell, ja)`,
  `duell_suche_beenden()`, `duell_offen_erstellen()`, `duell_runde_waehlen(duell, bereich)`, `duell_frage(duell)`
  (bez rješenja; ponovni poziv = isto pitanje s preostalim vremenom), `duell_antworten(duell, runde, pos, antwort)`
  (rješenje + 4 objašnjenja), `duell_detail(duell)`, `meine_duelle()`, `duell_dran()` (oznaka „Du bist dran“),
  `duell_fahrtenbuch(von, bis)`. `daten_export()` dopunjen duelima i rangom.
- **Pitanja u bazu:** `npm run supabase:duell` u `web/` (`-- --trocken` pregled, `-- --ohne-test` bez testnih) –
  samo status ok + freigabe + bez pogrešaka; područje: Regio → `regional`, inače grupa Kataloga (gruppen.yaml, dok je
  prazan prijedlog editora). Testna pitanja: 52 (dodana 2 Regio pitanja i `bereich` za 13 testnih grupa bez Kataloga);
  po području: geografie 18 · natur 11 · wissenschaft 7 · essen 4 · regional 4 · kultur 3 · alltag 3 · sport 2.
  Područje s manje od 3 slobodna pitanja se ne nudi (sport zasad nije u ponudi).
- **Prijedlozi Claude (nisu odluke, u `duell_konst()`):** K = 32 za prvih 20 duela, zatim 16; tolerancija 3 s na 20 s;
  „online“ = znak u zadnjih 15 s; potvrda para 30 s; najviše 1 vlastiti otvoreni duel; kad nema dovoljno neviđenih pitanja,
  najprije se ublaži pravilo 60 dana, zatim pravilo para (radije starije pitanje nego prekid duela); istekla potvrda para:
  ako su oba još online, upare se ponovno.
- **Provjera (Claude, lokalni Postgres 16, sve migracije redom):** 78 provjera, 0 grešaka – prava (gost, izvan lige,
  blokirani), tijek 5 × 3 s izmjenom poteza, skriveni odgovori protivnika do vlastite runde, 20 s (kasni odgovor, napušteno
  pitanje), rok 24 h → poništen bez ranga, Elo, Fahrtenbuch, pitanja se u paru ne ponavljaju, granica 5, nasumični par
  (potvrda, odbijanje, istek, offline, blokada), otvoreni duel, brisanje računa, DSGVO izvoz, 5 duela istog para s 52
  pitanja bez prekida. Skripta: `web/_tmp/sprint19b-provjera/sprint19b_lokalna_provjera.py.txt`.

### Testna lista 19b (Kresimir)
1. SQL Editor: `20261123100000_sprint19b_duell.sql` → Run (bez greške); zatim `20261123100100_sprint19b_duell_zeitplan.sql`.
2. `select jobname, schedule, active from cron.job;` → postoji `wieweit-duell-ablauf`, `*/10 * * * *`, active.
3. `web/`: `npm run supabase:duell -- --trocken` (52 pitanja), zatim `npm run supabase:duell` → „novih 52“.
4. Table Editor → `duell_fragen`: 52 retka, `test = true`, `aktiv = true`.
5. Igra se još ne mijenja (prikaz duela je 19c) – ostalo kao prije.

## 5d. 19c ugrađeno (Claude, 23. 11. 2026) – duel u igri
- **Gdje:** prikaz **👥 Freunde** (`components/Ligen.tsx`) – na vrhu traka „⚔️ Du bist dran …“ (ako ima duela na potezu),
  odjeljak **„⚔️ Duelle“** između liga i „Deine Mitspieler“ (rang, „🎲 Zufälliger Gegner“, popis duela: na potezu prvo,
  aktivni, završeni zadnjih 30 dana), u kartici Mitspielera gumb **„⚔️ Zum Duell herausfordern“** (ne za goste i blokirane).
  Otvoren duel zamjenjuje popis (`components/Duell.tsx`).
- **„Du bist dran“ samo u igri:** crveni broj na 👥 Freunde u navigaciji (`Navi` prop `marke`, `useDuellDran` u
  `Spiel.tsx`: pri otvaranju, povratku u karticu, svake 2 min i nakon svake radnje u duelu); nema e-pošte.
- **Duel:** zaglavlje (ja · stanje · protivnik s rangom), sljedeći korak (prihvati/odbij, povuci izazov, izbor 1 od 3
  područja, „Los geht’s“ za nastavak runde, čekanje s rokom), pregled 5 rundi (✓/✗ moji i protivnikovi; protivnikovi
  „?“ dok ne odigram rundu; dodir otvara pitanja s točnim odgovorom i objašnjenjima). Pitanje: traka 20 s (zadnjih 5 s
  crveno), 4 velika gumba, nakon odgovora ✓/✗ (znak + boja) i 4 objašnjenja, „Nächste Frage“ / „Weiter“; isteklo vrijeme
  šalje se samo.
- **Nasumični protivnik:** okvir „Suche Gegner …“ (znak svakih 5 s, prekid „Suche beenden“ ili napuštanjem prikaza),
  „Gegner gefunden: ime · Rang – Mitspielen?“ s odbrojavanjem 30 s, nakon 60 s ponuda „Offenes Duell starten“.
- **Fahrtenbuch:** ⚔️ u danu kalendara (dan završetka duela); dodir na dan pokazuje „Duell gegen X · 9 : 7 gewonnen“.
- **Nazivi područja (prijedlog Claude):** 🗺️ Geografie · 🌿 Natur & Tiere · 🍽️ Essen & Trinken · ⚽ Sport · 🎭 Kultur & Medien ·
  🔬 Wissen & Technik · 🏠 Alltag · 🎲 Bunt gemischt · 📍 Regional.
- **Provjera (Claude):** `tsc --noEmit` prolazi; build i preglednik nisu pokretani (pravilo rada). Stare verzije datoteka:
  `web/_tmp/sprint19c-vorher-2026-11-23/`.
- **Novi tok 23. 11. (odluka Kresimira):** cijeli duel odjednom, svatko svojim tempom, bez 20 s, rezultat tek kad su oba
  gotova (migracija `…120000_sprint19c_duell_ganz.sql`; lokalno 34 provjere novog toka, 0 grešaka – skripta
  `web/_tmp/sprint19b-provjera/sprint19c_lokalna_provjera_ganz.py.txt`). Prikaz: bez trake vremena, „Weiterspielen“,
  tekstovi novog toka, „x : ?“ dok traje, naslov „⚔️ Duell“.
- **Dopuna 23. 11. (odluke Kresimira):** dueli i za goste (migracija `…110000_sprint19c_duell_gaeste.sql`, prekidač
  `gaeste`; gumb izazova i za goste, gost vidi odjeljak „Duelle“); otvoreni duel odmah. Lokalno 87 provjera, 0 grešaka
  (+ gost izaziva / prihvaća, gost → račun zadržava duel, prekidač isključen = samo s računom).
- **Nije u 19c:** kratka oznaka „Du bist dran“ na Heute (zasad samo broj na 👥 Freunde i traka u Freunde), dueli za
  igrača bez ijedne službene vožnje u Fahrtenbuchu (Fahrtenbuch se prikazuje tek od prve vožnje).

## 5e. Dva prolaza i prompti V9 (odluka Kresimira 23. 11. 2026)
- Duel-pitanja nastaju u dva prolaza: **Gemini** prvi popis (`19a_Prompt_V9_1_prvi_prolaz.md`), **ChatGPT** neovisna
  QA-provjera (`19a_Prompt_V9_2_QA_kontrola.md`) → `duell_<liga>_<gruppe>_QA.xlsx`. Stari prompt (v7) premješten u
  `_tmp/19a-vorher-2026-11-23/`.
- Nema ograničenja ponavljanja netočnih odgovora (V9) – izvještaj uvoza više ne broji „češće od 3×“.
- **Kad Kresimir javi da su pitanja u Excelu, ona su odobrena:** `npm run duell -- --freigabe` (iz `B_App/editor`) –
  pitanja sa status ok i bez pogreške (F) dobiju `freigabe: true`. U `eingang/` ide samo QA-datoteka.
- Iskustvo: detaljni QA jedne podgrupe (~300 pitanja) traje oko 1 sat.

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

## 8. Testna lista za Kresimira (19c, 23. 11. 2026)
Pripremno – SQL Editor redom (svaka datoteka cijela → Run): `20261123110000_sprint19c_duell_gaeste.sql` (ako još nije),
`20261123120000_sprint19c_duell_ganz.sql` (ako još nije), **`20261123130000_sprint19c_duell_zeitlimit.sql`**,
**`20261123140000_sprint19c_duell_danach.sql`**. Dva igrača u istoj Freundesligi (računalo + mobitel; mogu biti i gosti).
Osvježiti stranicu na oba uređaja.
1. 👥 Freunde → Deine Mitspieler → dodirni igrača → **„⚔️ Zum Duell herausfordern“** → odmah „Runde 1 von 5 – wähle ein Gebiet“.
2. Izazivač: bira područje, 3 pitanja s **trakom 20 s** (zadnjih 5 s crveno); nakon odgovora ✓/✗ i 4 objašnjenja; jedno
   pitanje pustiti da istekne → „⏱ Zeit abgelaufen“ = netočno. Između pitanja zatvoriti duel i vratiti se →
   „Weiterspielen“ nastavlja na sljedećem pitanju.
3. Drugi uređaj **ne vidi ništa** dok izazivač ne završi svih 5 rundi; izazivač vidi „Fertig! …“ i stanje „x : ?“.
4. Drugi uređaj (osvježiti): crveni broj na 👥 Freunde, traka „Du bist dran – Duell gegen …“ → **Annehmen** → **ista pitanja**
   (ista područja), 20 s po pitanju, bez biranja; izazivačevi odgovori i bodovi skriveni.
5. Kad drugi završi: oba vide rezultat (🏆 Gewonnen / Verloren / Unentschieden, Rang → …), ✓/✗ oba igrača po rundama;
   dodir na rundu → pitanja s „du“ i imenom protivnika.
6. **Nakon duela:** „⚔️ Revanche“ → novi duel, ti igraš prvi; „📤 Teilen“ → izbornik dijeljenja (mobitel) ili kopiran tekst.
7. **Poziv u Freundesligu** (protivnik koji NIJE u tvojoj ligi, npr. nasumični): ispod rezultata „👥 In „…“ einladen“ →
   kod protivnika na vrhu 👥 Freunde „… lädt dich nach eurem Duell in die Freundesliga … ein“ → „Mitspielen“ → član lige.
8. **Zurückziehen**: izazivač usred svog igranja („Herausforderung zurückziehen“) ili nakon slanja; **Ablehnen** kod drugog.
9. Nasumično: oba „🎲 Zufälliger Gegner“ → potvrda → prvi igra cijeli duel, drugi kad dobije „Du bist dran“.
   Jedan sam: „Offenes Duell starten“ (odmah) → odigrati svih 5 rundi → drugi igrač „Zufälliger Gegner“ preuzima.
10. Fahrgast → Fahrtenbuch: ⚔️ na današnjem danu s rezultatom.
11. Gost s duelom se prijavi (Fahrgast → Anmelden): duel ostaje.
12. Mobitel 360 px i tamna tema: duel se čita, gumbi se lako pogađaju.

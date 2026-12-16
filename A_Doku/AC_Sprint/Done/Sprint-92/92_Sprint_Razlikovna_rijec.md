# Sprint 92 – Razlikovna riječ pri unosu odgovora

Razgovor Kresimir – Claude, 15. 12. 2026. Povod: talijanski nazivi u Vožnji. Mnogi odgovori imaju po dvije ili tri riječi,
počinju istom riječju („Lago di Garda“, „Lago di Como“, „Lago Maggiore“; „Museo …“, „Parco …“, „Maratona di …“), a razliku nosi tek
druga ili treća riječ. Igrač ima 35 sekundi i napiše samo „Garda“. Igra mu treba pomoći, ali ne smije pogađati umjesto njega („Lago“ nije odgovor).

**Izvodi Claude Code u VS Codeu.** SQL i deploy nakon svakog podsprinta. Status: **dogovoreno 15. 12. 2026 (O1–O12)** – cilj: unos, prepoznavanje i podrška igraču riješeni za svaki jezik.
Podsprintovi su numerirani redom izvedbe: 92-01 → 92-10
(pismo i nastavci prije razlikovne riječi, jer razlikovna riječ uspoređuje riječi već svedene na latinicu i korijen).

## Stanje danas (pregled 15. 12. 2026)

- Prepoznavanje: jezgra `web/lib/erkennen.ts` (kopija u `supabase/functions/_shared/lib/`, sinkronizira `web/scripts/supabase-sync.mjs`)
  + modul po jeziku. Vlastiti modul imaju samo **de, en, hr, sr, bs, sl**. Svi ostali jezici, uključujući talijanski, idu kroz
  `erkennen/allgemein.ts`: mala slova, bez dijakritike, interpunkcija, udvojena slova. **Bez članova, bez veznika, bez nastavaka.**
- Za odgovor od više riječi postoji samo zadnji korak jezgre (`grund: teil`):
  - jedna riječ, točno napisana, od 4 slova naviše → „Meinst du X?“;
  - **nema tipfelera** („Gardda“ ne prolazi);
  - **ne razlikuje zajedničku riječ od razlikovne**: „Lago“ predloži najčešće jezero;
  - dolazi tek na kraju, iza „klang“.
- Članovi na početku nisu uklonjeni: „il Cid“, „la Traviata“ – igrač koji napiše „Cid“ ne dobiva ništa (kratka riječ = samo točno, a ključ je „il cid“).
- **Lista neprihvatljivih unosa postoji**: `answer_rules` s `kind = 'falsch'` (iz moderacije, po pitanju i jeziku; danas 402 retka, svi `de`).
  Igra je **ne koristi pri prepoznavanju** – `fahrt` učitava samo `dauerhaft` i `alias`; `falsch` služi samo za status u Fahrtenbuchu („abgelehnt“).

### Mjerenje – talijanski, skupina it-IT (Vožnja, `katalog_antworten_text`, samo čitanje, 15. 12. 2026)

| | broj |
|---|---|
| pitanja / odgovora | 302 / 41.945 |
| odgovora od više riječi | 25.711 (61 %) |
| … od toga prva riječ ista kao kod drugog odgovora istog pitanja | 14.545 |
| odgovora s barem jednom razlikovnom riječju (≥ 5 slova, samo u tom odgovoru pitanja) | 20.411 |
| razlikovnih riječi ukupno (budući sadržaj liste B) | ≈ 30.600 |
| razlikovna riječ je ujedno točan naziv drugog odgovora | 0 |
| bez razlikovne riječi od ≥ 5 slova | 5.300 (1.288 imaju razlikovnu od 4 slova, npr. „Como“, „Iseo“) |

Najčešći zajednički počeci: il 259, la 237, maratona 205, giorno 199, museo 185, parco 149, the 148, pantaloni 126, vacanza 121, pasta 115, …
Bez razlikovne riječi ostaju osobe s istim prezimenom ili imenom (Ivan / Aleksej Karamazov, Tom Jones / Tom Buchanan) – to je ispravno:
tu igrač mora napisati više.

## Odluke (Kresimir, 15. 12. 2026)

| # | Odluka |
|---|---|
| O1 | Kad igrač upiše **razlikovnu riječ**, igra **pita** „Meinst du Lago di Garda?“ – ne prihvaća odmah. Pitanje je u redu, to je pomoć. |
| O2 | Razlikovna riječ prepoznaje se **i s tipfelerom** (ista tolerancija kao za cijeli naziv: 1 slovo od 5, 2 od 9). |
| O3 | **Zajednička riječ sama ne vrijedi**: „Lago“, „Museo“, „Parco“ ne daju ni prijedlog. |
| O4 | **Članovi i veznici** se rješavaju: člana na početku („il“, „la“, „l'“) i veznika u sredini („di“, „del“, „della“) igrač ne mora pisati. |
| O5 | **Oboje: pravilo u kodu i lista u bazi (B).** Baza smije narasti (ispod 10 GB nije problem). Jezik bez igrača ne razvija se dalje – trošak liste je zato prihvatljiv. |

## Rješenje

### Pojam
**Razlikovna riječ** odgovora = riječ iz naziva ili aliasa (bez članova i veznika) koja se **unutar istog pitanja i jezika pojavljuje samo u tom odgovoru**,
i ima **najmanje 4 slova**. „Garda“ i „Maggiore“ jesu, „Lago“ nije (ima je više odgovora), „di“ nije (veznik).

### Gdje živi (O5)
- **Lista u bazi** = izvor istine: novi stupac `kurz text[]` u `katalog_antworten_text` (po odgovoru i jeziku, kao `aliase`).
  Puni je generator (92-07), uređuje se u adminu. Vidljivo je što igra prihvaća kao pitanje.
- **Pravilo u kodu** = jezgra prepoznavanja: koristi `kurz` iz baze; za odgovor bez liste (novi odgovor iz moderacije tijekom dana,
  jezik bez generirane liste) **izračuna razlikovne riječi iz popisa dana istim kodom**. Tako ništa ne ostaje bez pomoći.
- Generator i igra koriste **isti TypeScript kod** (jedan izvor pravila), ne zaseban SQL ili Python.

### Redoslijed u jezgri (`erkennen()`)
1–4 ostaju (točno, zapis, kostur, tipfeler cijelog naziva) – **točan naziv uvijek pobjeđuje**.
Novi korak 5 **zamjenjuje stari korak 7 (`teil`)** i dolazi **prije** „knapp“ i „klang“:
- ulaz se rastavi na riječi, članovi i veznici se izbace;
- svaka riječ ulaza mora biti riječ odgovora (točno ili s tipfelerom), **barem jedna mora biti razlikovna** tog odgovora;
- jedan takav odgovor → `vorschlag` („Meinst du X?“), razlog `teil` ili `teil:tippfehler:<d>`;
- samo zajedničke riječi → `nichts`, razlog `teil:gemeinsam` (O3);
- razlikovna od 4 slova samo točno (pravilo kratkih riječi), tipfeler od 5 slova (O2).

## Podsprintovi

| # | Što | Gdje |
|---|---|---|
| 92-01 | **Mjerenje svih jezika** (samo čitanje, skripta u `B_App/_tmp/razlikovna/`, kao mjerenje it-IT gore) po skupini i jeziku sadržaja: (a) udio naziva od više riječi, (b) koliko odgovora dijeli riječ s drugim odgovorom istog pitanja, (c) koliko dobiva razlikovnu riječ (≥ 5 / 4 slova), (d) koliko ostaje bez nje, (e) **50 najčešćih kratkih riječi u nazivima** (kandidati za članove i veznike) i najčešći počeci. Izlaz: `README.md` s tablicom po jeziku. Iz (e) Claude sastavi liste članova i veznika (92-02); iz (b)–(c) slijedi redoslijed jezika (najveća korist prva, O9). | skripta |
| 92-02 | **Članovi i veznici po jeziku** (O4): u modulima prepoznavanja lista članova na početku i veznika (prvo **it**, zatim po 92-01: es, pt, fr, ro, …). Novi moduli `erkennen/it.ts` … ili lista u `allgemein.ts` po jeziku – izbor pri izvedbi, ali jedna lista po jeziku na jednom mjestu. Upis u `MODULE` i `DATEIEN`. **Pažnja:** `normalisieren` je ujedno ključ moderacije (`normalized` u `answer_rules`, `answer_reviews`, `journey_answers`). Novi modul zato dobiva `schluessel = ALLGEMEIN.normalisieren` (ključevi u bazi ostaju isti), ili se ključevi tog jezika preračunaju u istom podsprintu. Njemački se ne mijenja. | igra, Edge |
| 92-03 | **Pismo (O12).** U jezgri jedna funkcija `latinica()`: ćirilica (ru, uk, bg, mk, sr, be), grčki, armenski, gruzijski → latinica po standardnoj transliteraciji, primijenjena na **unos i na listu**. Usporedba na razini kostura, gdje se izjednačuju česte inačice transliteracije (w = v, kh = h, ch = č = c, sh = š = s, zh = ž = z, j = y = i, ts = c, ä/ya/ja). Novi korak u jezgri iza razine 2 („Schreibweise“): latinični kostur unosa = latinični kostur naziva → prihvaćeno, razlog `pismo`. Vrijedi i za razlikovnu riječ (92-05) i nastavke (92-04). Ručni latinični aliasi hy/ka (dorada 14.–15. 12.) ostaju. Strani nazivi (Moskva / Moscow) i dalje su aliasi. | igra, Edge |
| 92-04 | **Nastavci po jeziku (O11).** Svaki jezik s padežima, množinom ili članom na kraju riječi dobiva `stamm` u svom modulu (lista nastavaka, najdulji prvi, ostaje barem 3 slova – oblik kao `ENDUNGEN_HR`). Jezici: **fi, et, hu, lt, lv, pl, cs, sk, ru, uk, el, ro, sq, is, ga, tr, az, hy, ka, sv, nb, da, nl, mt** (konačni popis po 92-01; bg i mk imaju član na kraju). Liste nastavaka piše Claude u chatu, bez Batcha. **Provjera bez igrača:** skripta primijeni `stamm` na sve odgovore svakog pitanja tog jezika i broji **sudare** (dva različita odgovora istog pitanja dobiju isti korijen). Sudar > 0,5 % odgovora → nastavak se skraćuje dok ne padne ispod. Ključ moderacije kao u 92-02 (`schluessel` ostaje stari, ili preračun u istom podsprintu). | igra, Edge, skripta |
| 92-05 | **Jezgra: korak razlikovne riječi** (gore) umjesto `teil`; tipfeler na riječi (O2); zajednička riječ ništa (O3). `indexBauen` gradi po odgovoru skup riječi i razlikovnih riječi (iz `kurz` ili izračunato). Primjeri za provjeru u `web/lib/testdaten.ts` (tablica niže). Isti kod u igri i Edgeu (`supabase-sync.mjs`). | igra, Edge |
| 92-06 | **Baza: stupac `kurz`** (`text[]`, null = nije generirano) + `kurz_rucno boolean default false` u `katalog_antworten_text`. `tag_fragen_bauen` šalje `r` uz `a` (i u `l` po jeziku). Tip `Antwort` dobiva `r?: string[]`; `naJeziku()` u `fahrt` spaja `r` svih jezika igre kao što spaja aliase. | baza, Edge, igra |
| 92-07 | **Generator liste B:** admin akcija (Edge, samo admin) „Razlikovne riječi“ po skupini i jeziku – računa istim kodom iz 92-05 i upisuje `kurz` gdje `kurz_rucno = false`. Gumb u adminu uz izdanje / jezik; korak u čarobnjacima nakon dopune odgovora (novi izvor pitanja, dopuna IR liste). Prvi prolaz: it-IT i it-APEN, zatim **sve skupine i svi jezici** redom iz 92-01 (O10). **Upis u dijelovima, ne odjednom:** po skupini i jeziku (velike skupine u manjim paketima), jer svaki UPDATE ostavlja staru verziju retka dok je autovacuum ne oslobodi. Upis svih 2,58 mil. redaka odjednom privremeno bi gotovo udvostručio `katalog_antworten_text` (832 MB, 15. 12. 2026). U dijelovima se oslobođeno mjesto troši za sljedeći dio. Upisuju se samo retci kojima se `kurz` stvarno mijenja. Očekivani trajni rast: oko 50–100 MB (≈ 3 % baze od 3,39 GB). Isto pravilo vrijedi za preračun ključeva moderacije u 92-02 i 92-04. | Edge, admin |
| 92-08 | **Admin: uređivanje `kurz`** u Editoru › Katalog po odgovoru (dodati, obrisati; ručna izmjena postavlja `kurz_rucno = true`, generator je više ne dira). Admin ostaje vizualno kakav jest – samo polje uz aliase. | admin |
| 92-09 | **Lista neprihvatljivih u prepoznavanju (O8):** `fahrt` učitava i `falsch` iz `answer_rules` (po pitanju i jeziku); unos koji je već odbijen nikad ne dobiva prijedlog ni prihvaćanje, razlog `falsch`. | Edge, igra |
| 92-10 | **Upute:** pravilo „nakon dopune odgovora pokrenuti generator razlikovnih riječi“ u `wie-weit-ir-dopuna-uputa.md` i `wie-weit-metoda-prijevod-sadrzaja.md` (korak 6); `B_App/CLAUDE.md` odjeljak „Provjera odgovora“ dopuniti. | dokumenti |

### Primjeri za provjeru (92-03, 92-04, 92-05)

| Popis (dio) | Unos | Očekivano |
|---|---|---|
| Lago di Garda, Lago di Como, Lago Maggiore | Garda | „Meinst du Lago di Garda?“ |
| isto | Gardda | „Meinst du Lago di Garda?“ (tipfeler) |
| isto | Lago | ništa (`teil:gemeinsam`) |
| isto | Como | „Meinst du Lago di Como?“ (4 slova, točno) |
| isto | Lago Garda / Garda lago | „Meinst du Lago di Garda?“ |
| isto | lago di garda | prihvaćeno odmah (`exakt`) |
| Garda (mjesto), Lago di Garda | Garda | prihvaćeno `Garda` (točan naziv pobjeđuje) |
| il Cid, … | Cid | prihvaćeno odmah (član na početku, O6) |
| Lago di Iseo, … | Isso | ništa (4 slova samo točno, O7) |
| (fi) Helsinki, Tampere | Helsingissä | prihvaćeno `Helsinki` (nastavak, O11) – ako lista nastavaka uključuje izmjenu k/g; inače pitanje |
| (ro) București | Bucureștiul | prihvaćeno (član na kraju, O11) |
| (ru) Москва, Казань | Moskva / Moskwa | prihvaćeno `Москва` (pismo, O12) |
| (el) Αθήνα | Athina / Athena | prihvaćeno (pismo, O12) |
| (ka) თბილისი | Tbilisi | prihvaćeno (pismo, O12) |
| (ru) Нижний Новгород, Великий Новгород | Nizhny | „Meinst du Нижний Новгород?“ (pismo + razlikovna riječ) |
| Ivan Karamazov, Aleksej Karamazov | Karamazov | ništa (zajednička) |
| Ivan Karamazov, Aleksej Karamazov | Aleksej | „Meinst du Aleksej Karamazov?“ |

## Odluke iz razgovora (Kresimir, 15. 12. 2026, drugi krug)

| # | Odluka |
|---|---|
| O6 (P1) | Član na početku: **prihvaća se odmah** („Cid“ = „il Cid“) – isti naziv bez člana, kao njemački der/die/das. |
| O7 (P2) | Razlikovna riječ od 4 slova („Como“, „Iseo“): pitanje samo kod **točnog** zapisa. |
| O8 (P3) | **Lista `falsch` se uključuje** u prepoznavanje (92-09 više nije otvoren). |
| O9 (P4) | Redoslijed jezika po mjerenju 92-01. |
| O10 (P5) | **Sustav vrijedi za svaki unos igrača, na svakom jeziku.** Igrač danas piše odgovor samo u Vožnji (`components/spiel/Partie.tsx`) – kontinent (152), IR i nacionalna pitanja, sve iz `katalog_antworten_text`; Duel, Skretnica i Lernen su izbor ponuđenog. Zato: generator za **sve skupine i sve jezike**, a svaki novi unos igrača u budućnosti mora ići kroz isto prepoznavanje (jezgra + modul jezika + `kurz` + `falsch`). |

### Što je jezično ovisno, a što nije (O10)
- **Nije ovisno o jeziku:** razlikovna riječ (brojanje riječi unutar pitanja – položaj riječi nije važan: „Lago di Garda“ i „Hyde Park“ jednako),
  tipfeler, lista `kurz`, lista `falsch`. To radi za svih 55 jezika čim postoji generator.
- **Ovisno o jeziku, ručno jednom po jeziku:** lista članova (na početku) i veznika (u sredini). Sastavlja je Claude u chatu iz mjerenja 92-01
  (najčešće kratke riječi u nazivima tog jezika), bez Batcha; kratka lista po jeziku.
- **Ovisno o jeziku, također u ovom sprintu (Kresimir 15. 12.: „uključi u isti sprint – onda je pitanje unosa, prepoznavanja i podrške riješeno“):**
  - **pismo** – unos na drugom pismu od liste – 92-03;
  - **nastavci** (padeži, množina, član na kraju riječi) – 92-04.

| # | Odluka |
|---|---|
| O11 | **Nastavci za sve jezike koji ih imaju**, po uzoru na postojeće module (`de.ts`, `suedslawisch.ts`: „Zagrebu = Zagreb“). Isti naziv u drugom padežu ili s članom na kraju **prihvaća se odmah** (razina `variante`, kao danas u de/hr) – ako vodi na točno jedan odgovor; inače igra pita. |
| O12 | **Pismo nije prepreka**: unos latinicom za listu na ćirilici, grčkom, armenskom ili gruzijskom (i obrnuto) prihvaća se **odmah**, ako vodi na točno jedan odgovor – po uzoru na `suedslawisch.ts` (ćirilica = latinica). |

## Stanje izvedbe

| # | Stanje | Napomena |
|---|---|---|
| 92-01 | ✅ 15. 12. | `B_App/_tmp/razlikovna/README.md` – sve skupine (es-PE, es-VE, fr-BE, ru-RU ponovljene uz `enable_nestloop = off`: nove skupine bez statistike planera → nested loop i 524). |
| 92-02 | ✅ kod, `supabase:sync` izveden (čeka deploy `fahrt` i build igre) | Jedna datoteka `web/lib/erkennen/funktionswoerter.ts`: liste po jeziku (it, es, ca, pt, fr, ro, mt, sq, ga, el, bg, mk, nl, lb, da, nb, sv, is, fi, et, hu, lv, lt, pl, cs, sk, tr, az, hy, ka, en) + omotač `mitFunktionswoertern` oko modula jezika (ili općeg). Član na početku pada (ostaje barem jedna riječ), članovi i veznici u sredini padaju. **Ključ moderacije ostaje stari** (`schluessel` = stari normalisieren / schluessel modula) – ništa u bazi se ne preračunava. Njemački bez liste. Provjera sudara: `_tmp/razlikovna/sudari.ts` (podaci `dump.py` → `daten/`, 54 jezika): najviše 0,07 % (pt, ca, fr-BE), skoro sve su duplikati u popisu („Responsabile del deposito“ / „Responsabile deposito“) – igra tu pita. da/nb/sv bez „de“ kao člana (De Rossi ≠ Rossi). |
| 92-03 | ✅ kod, `supabase:sync` izveden (čeka deploy `fahrt` i build igre) | `web/lib/erkennen/pismo.ts`: `latinica()` (ćirilica ru/uk/bg/mk/sr/be, grčki, armenski, gruzijski) + `latKostur()` (w = v, kh = h, ch = c, sh = s, zh = z, ts = c, j = y = i, ou = u, th = t …). Jezgra: korak 2b iza „Schreibweise“, **samo kad su unos i naziv na različitom pismu** – `pismo` (isti kostur, i kratke riječi: Rim = Рим) ili `pismo:tippfehler:<d>` (od 5 slova, kao razina 4: Athena = Αθήνα, Yerevan = Երևան, Charkiw = Харків). Strani nazivi (Moscow) i dalje aliasi. Sudari (`FELD=lat node sudari.ts`): ru 0,09 %, uk 0,12 %, bg 0,11 %, mk 0,15 %, el 0,11 % – većinom duplikati u popisu; pravi (Крыша / Крыса) vode na pitanje, ne na krivi odgovor. |
| 92-04 | ✅ kod, `supabase:sync` izveden (čeka deploy `fahrt` i build igre) | `web/lib/erkennen/endungen.ts`: nastavci za fi, et, hu, lt, lv, pl, cs, sk, ru, uk, bg, mk, el, ro, sq, is, ga, tr, az, hy, ka, sv, nb, da, nl, mt (zapis kao `skelett`: bez dijakritike, udvojena slova spojena) + `mitEndungen` (stamm modula). `MODULE` = vlastiti / opći modul → nastavci → članovi i veznici. Ključ moderacije ostaje stari. Sudari (`FELD=stamm`): 0,04–0,22 % po jeziku, većinom jednina / množina istog pojma (Krūmynas / Krūmynai, Dağ / Dağlar); pravi parovi su kratke riječi (Bar / Bari, Ski / Skien), a njih jezgra ionako prima samo točno. Primjeri: Helsinkiin, Tampereella, Москве, Krakowie, Warszawie, Prahou, İstanbul'da, Αθήνας, Vilniuje, Stockholms, Пловдивът → `variante`; Helsingissä (k/g), Bucureștiul, Budapesten → `tippfehler`. Otvoreno: latinični unos s nastavkom za popis na drugom pismu (Moskve → Москва) – ide kroz toleranciju u 92-05, ako ne prođe, dopuna. |
| 92-05 | ✅ kod, `supabase:sync` izveden (čeka deploy `fahrt` i build igre) | `erkennen.ts`: `woerterBauen` (riječi po odgovoru, razlikovna = samo u tom odgovoru, od 4 slova; iz `Antwort.r` kad ga baza pošalje – tip dodan, puni 92-06), `teilSuchen` (svaka riječ unosa = riječ odgovora, točno ili tipfeler 1/5, 2/9, drugo pismo preko latiničnog kostura; barem jedna razlikovna) umjesto starog koraka 7. Redoslijed: 1 exakt → 2 Schreibweise → 2b pismo → **2c točna razlikovna riječ** (prednost pred kosturom i tipfelerom drugog naziva: „domino“ → pita San Domino, ne prihvaća Comino – pravilo 3) → 2d pismo s tipfelerom → 3 kostur → 4 tipfeler → **5 razlikovna s tipfelerom** → 6 knapp → 7 klang. Kratki unos ide kroz isti korak (Como). Razlozi: `teil`, `teil:tippfehler:<d>`, `teil:mehrere`, `teil:gemeinsam` (samo kad je riječ u više odgovora; kratka riječ jednog odgovora ostaje `kurz`). `razlikovneRijeci(frage)` = isti izračun za generator 92-07. Primjeri: `web/scripts/erkennen-pruefen.ts` (umjesto `testdaten.ts`, koji je generator testnih dana) – 27/27. Na podacima (`_tmp/razlikovna/razl_test.ts`, svaka razlikovna riječ kao unos): it 53.223/53.227, de 55.047/55.049, fi 54.041/54.041, es, en, pl ≥ 99,99 %, ru/el/hy ≥ 99,86 % vodi na svoj odgovor; ostatak je točan naziv istog pojma (Multitool = Multi-tool, express = Экспресс). Opći modul: armenska i grčka interpunkcija (՝ ՛ ՞ ։ ·) = razmak. |
| 92-06 | ✅ baza (izvedeno 15. 12.), Edge kod (čeka deploy `fahrt`) | Migracija `Done/20261215200000_sprint92_06_kurz.sql`: `katalog_antworten_text.kurz text[]` (null = nije generirano), `kurz_rucno boolean not null default false`; `tag_fragen_bauen` šalje `r` uz odgovor i u `l` po jeziku. Edge `naJeziku`: `r` = unija svih jezika igre, samo kad ga ima svaki jezik (inače jezgra računa sama). Tip `Antwort.r` (92-05). Već složeni dani (`daily_offer_gruppe_content`) nemaju `r` – za njih jezgra računa iz popisa dana, isti rezultat. |
| 92-07 | ✅ kod i baza (izvedeno 15. 12.), **prvi upis izveden 15. 12.**; čeka deploy `fahrt` + admina | Migracije `Done/20261215210000_sprint92_07_kurz_generator.sql` (`admin_kurz_quelle` – N pitanja iza kursora, `admin_kurz_setzen` – samo promijenjeni retci bez `kurz_rucno`, `admin_kurz_stand` – stanje za admin; prve dvije samo service_role) i `…220000_sprint92_07_tekstovi.sql` (hr/en). Edge `fahrt` radnja `razlikovne { zielgruppe, sprache, od, limit }` (admin, 40 pitanja po pozivu, modul = `jezici.ui_sprache`). Admin: `components/RazlikovneRijeci.tsx` u Inhalte › Izdanja ispod svake skupine – stanje po jeziku i „Generiraj“ (ponavlja poziv do kraja). Prvi upis bez admina: `_tmp/razlikovna/generiraj.ts` (isti kod; bez `--upis` samo brojke). Suho it-IT: 302 pitanja, 41.945 odgovora, 36.325 s riječima (87 %), 53.227 riječi ≈ 377 KB, 9 s. Ukupno 133 para skupina × jezik, 2.755.092 aktivna odgovora. `ANALYZE` kataloga 15. 12. (zastarjela statistika planera → nested loop i 524). Tekst za čarobnjake (korak nakon dopune) – 92-10. |
| 92-07 upis | ✅ 15. 12. | `generiraj.ts --upis`: svih 133 para skupina × jezik, 2.755.092 retka s `kurz` (2,28 mil. s barem jednom riječju, ostali `{}` = generirano, bez riječi); drugi prolaz mijenja 0 redaka. `VACUUM` nakon serija. Tablica `katalog_antworten_text` 832 → 1.055 MB, baza 4,43 GB – više od procjene (50–100 MB): obični VACUUM oslobađa mjesto za ponovnu upotrebu, ali ne smanjuje datoteku; `VACUUM FULL` (zaključava tablicu) samo uz dogovor. U pozadinskoj ljusci CLI je vraćao prazne rezultate (nije razjašnjeno) – upis je zato išao u prvom planu, ništa krivo nije upisano. Admin: generator i u čarobnjacima Novi izvor (korak 8) i Novo izdanje (korak 7), prije „Izdanje gotovo“. |
| 92-08 | ✅ baza (izvedeno 15. 12.), admin kod (čeka deploy admina) | Migracija `Done/20261215230000_sprint92_08_kurz_editor.sql`: `admin_ed_frage` vraća `kurz` i `kurz_rucno` po odgovoru; nova `admin_ed_antwort_kurz(zg, ed, code, kurz[])` – ručna izmjena (`kurz_rucno = true`, dnevnik `ed_kurz`), `null` = vrati generatoru (`kurz = null`, igra računa sama do sljedećeg „Generiraj“); tekstovi hr/en. Editor › Katalog: stupac „Razlikovne“ uz aliase (odvojeno s `;`, sprema se s ostalim izmjenama retka), ✋ = ručno, ↺ = vrati generatoru, prazno polje s natpisom „automatski“ = nije generirano. Naziv / aliasi / pv spremaju se samo kad su stvarno promijenjeni. |
| 92-09 | ✅ kod, `supabase:sync` izveden (čeka deploy `fahrt` i build igre) | Edge `extrasLaden` učitava i `answer_rules` `kind = 'falsch'` → `FALSCH` po „pitanje\|jezik“ (ključevi moderacije); `indexMitFalsch` na oba mjesta prepoznavanja (živi odgovor, završna obrada vožnje). Popis odbijenih **nikad ne ide u preglednik** (samo u indeksu na serveru). Jezgra: korak odmah iza točnog naziva – ključ moderacije unosa u `falsch` → `nichts`, razlog `falsch`. **Točan naziv s popisa ipak vrijedi** (zastarjelo pravilo ne smije blokirati odgovor koji je u međuvremenu na popisu) – sve ostalo (pismo, razlikovna riječ, kostur, tipfeler, Meinst du) je blokirano. Primjeri u `erkennen-pruefen.ts` (29/29). |
| 92-10 | ✅ 15. 12. | `wie-weit-ir-dopuna-uputa.md`: korak 7 „Razlikovne riječi“ (svaki jezik lige, prije objave); `wie-weit-metoda-prijevod-sadrzaja.md`: korak 6 – nakon upisa Vožnje generator za skupinu i sve jezike; `B_App/CLAUDE.md` › „Provjera odgovora“: odjeljak Sprint 92 (redoslijed u jezgri, članovi/veznici, nastavci, pismo, razlikovna riječ i generator, falsch, primjeri), zastarjelo „ponudi najčešći“ precrtano. |

**Sprint 92 gotov i deployan (15. 12. 2026)** – Edge `fahrt`, igra i admin objavljeni (Kresimir). `VACUUM FULL katalog_antworten_text` izveden (46 s): 1.055 → 822 MB, svih 2.755.092 `kurz` na mjestu; baza 4,20 GB. `Izvor.tsx` / `Izdanje.tsx` vraćeni na malu izmjenu (samo formatiranje – admin ne treba novi deploy).

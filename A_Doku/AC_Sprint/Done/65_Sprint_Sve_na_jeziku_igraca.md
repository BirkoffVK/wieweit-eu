# Sprint 65 – Sve na jeziku igrača

> **Odluke Kresimira (5. 12. 2026):**
> „Sav sadržaj koji prikazujemo korisniku mora moći biti na jeziku koji igrač želi. Tek tada smo dosljedni.“
> „Ako je cijela igra na jeziku igrača, onda su i odgovori na jeziku igrača i to igra mora tako provjeravati.“
> „Ništa ne smije biti hardkodirano i sve što igra govori, javlja ili pokazuje mora ići kroz switch jezika.“
> „Prije prijevoda na hrvatski ili engleski sve mora biti spremno.“
> Iznimke po dogovoru: lokalni pozdrav kolodvora (izvoran), imena partnera (marka), Lernen (jezik je ono što se uči), upisi igrača.
>
> **Stanje:** plan nakon potpune provjere (5. 12. 2026) – kod igre, Workera, Edge funkcije i zadnjih verzija svih 360 funkcija baze.

## 1. Što već prati jezik igrača ✅

- Tekstovi sučelja (`t()`, 49 jezika), tooltipi (ⓘ), upute, pravne stranice, tekst za dijeljenje, poruke Edge funkcije (kodovi → `server.*`).
- Brojevi i datumi (format jezika sučelja), vozila (`fahrzeug.*`), Paddle (locale jezika sučelja).
- Erfolge (`erfolg_text` + `ui_sprache_von`), značke na kartici igrača.
- Nazivi i rečenice kolodvora (64-03d), činjenice kolodvora (64-04a) – nakon builda i unosa u adminu.
- Duel-teme i područja (ključevi → tekst u klijentu).

## 2. Nalazi – što još NE prati jezik igrača ❌

### A. Vožnja dana (najveće)
1. **`tag_erstellen` slaže dan na njemačkom** (`ft.sprache = 'de'`, `t.sprache = 'de'`) – pitanje, granice, nazivi odgovora i aliasi
   u `daily_offer_content.full_day` / `daily_offers.public_day`. Šifre postoje (pitanje `kat_e…`, odgovor `k`).
2. **Prepoznavanje odgovora (Edge `antwort`)** traži samo njemačke nazive i aliase; normalizacija je njemačka
   (`web/lib/erkennen.ts`: članovi der/die/das, ä→ae, Kölner Phonetik).
3. **Spremljene njemačke kopije:** `journey_answers.canonical`, `answer_daily_stats.canonical` (statistika po njemačkom nazivu!),
   `answer_reviews.canonical/sample`, `answer_rules.canonical/display`, `spieler_wissen.listen` (starije stavke bez šifre).
   Edge `fahrt` traži odgovor po njemačkom nazivu (`f.antworten.findIndex((a) => a.n === z.canonical)`).
4. **Prikazi koji čitaju te kopije:** `liga_antworten` (odgovori u ligi), `meine_meldungen` (pitanje i odgovor iz `public_day`),
   Edge `fahrt` (pitanja i popis odgovora nakon vožnje, `pruefung[].als`), `meine_statistik` (samo jezik igre).
5. **Moderacija novih odgovora:** prijedlozi igrača i pravila (alias / krivo / trajno) nemaju jezik – hrvatski upis ne smije postati
   njemački alias.

### B. Duel i grupni izazov
6. `duell_frage`, `duell_antwort_intern`, `duell_detail`, `gruppe_*` – tekst na **jeziku igre** (`spiel_sprache`), ne igrača.
   Prijevodi postoje (`duell_texte`).

### C. Stranice Workera
7. `reisen_fragen` (Reisen, stranica kolodvora): pitanje i granice njemački (`full_day`), top odgovori na jeziku igre.
8. Nazivi saveznih zemalja upisani u kod: `worker/src/bahnhof.ts` `LAENDER`.

### D. Upisano u kod / tekst mimo izbora jezika
9. **Greške baze kao njemački tekst ili kod bez prijevoda** – zadnje verzije funkcija koje igrač poziva:
   `complete_hin` („Tag ist schon vorbei“, „Tag nicht veröffentlicht“ …), `kandidat_waehlen`, `favorit_setzen`, `abzeichen_setzen`,
   `sprachen_einstellen`, `liga_verwalten`, `liga_erstellen` / `liga_beitreten` (`%`), te kodovi bez prefiksa koje igra prikazuje sirove:
   `liga_kein_mitglied`, `liga_antworten_*`, `liga_spiel_*`, `spieler_karte_*`, `duell_profil_kein_zugriff`, `duell_rangliste_kein_mitglied`.
   Pravilo 44-02 (`podrucje:kod` → `db.*`) tu nije provedeno do kraja.
10. **E-pošta s kodom za prijavu** (Supabase Auth predložak `supabase/templates/code_*.html`) – samo njemački.
11. **Pokrajine i zemlje** (`web/lib/regionen.ts`, generirano iz GeoNames): Bundesländer / Kantone / „Deutschland“ u Fahrgastu (Heimat) i Statistici.
12. Testmodus / bilješke prepoznavanja („nicht auf der Liste“, „Meinst du – ja“, `grund` u `erkennen.ts`) – samo testeri, ali tekst u kodu.
13. Skriveni blok „Neuigkeiten“ (`web/components/Ansichten.tsx` 218–238) – njemački, prije ponovnog uključivanja u tekstove.
14. `erfolg_text` traži točan jezik (`hr-HR`) – bez rezerve `de-AT → de-DE` / `bs-BA → hr-HR`.

### E. Tekstovi sučelja
15. hr-HR i en-GB potpuni; **30 ostalih jezika nema po 108 novijih ključeva** (prikazuje se njemački). Varijante (de-AT, bs-BA, sr-ME …) nasljeđuju osnovu.

### Namjerno izvorno (bez promjene)
Pozdrav kolodvora, imena partnera, Lernen (brojevi riječima u `lib/zahlen.ts` – uči se njemački), upisi igrača (imena, lige),
manja mjesta na karti (vlastita imena iz GeoNames), prompti za KI u adminu (jezično neutralni, engleski).

## 3. Plan (mali podsprintovi; SQL izvodi Kresimir nakon svakog)

| Korak | Što | Rješava |
|---|---|---|
| **65-00a** | Tekstovi sučelja igre i admina u bazu (`ui_texte`, `ui_sprachen`): build sinkronizira nove ključeve iz koda i piše datoteke iz baze (zrcalo); prvo punjenje `npm run supabase:texte` (Kresimir 5. 12.: varijanta 1 – novi ključ iz koda, tekst dalje samo u adminu; promjena vidljiva nakon builda; i admin tekstovi u bazi) | temelj za D9–D11 |
| **65-00b** | Admin Übersetzung › Sučelje (`components/UiTexte.tsx`): pregled po jeziku (nedostaje / zastarjelo / KI), pretraga, uređivanje (i njemačkog izvora → prijevodi zastarjeli), množina po oblicima jezika, provjera zamjena `{…}` u bazi. `20261206170000_sprint65_00b_ui_sync_neu.sql`: sync vraća nove ključeve → build za njih prenosi i prijevode iz datoteka | ✅ izvedeno: 65-00a (SQL + `supabase:texte`: 43.456 + 3.289 tekstova) |
| **65-00c** | Batch vrste „Sučelje igre“ / „Sučelje admina“ (`uiPromptBauen` / `uiPruefen`; `20261206180000_sprint65_00c_ui_batch.sql`: `admin_ui_offen`, `admin_ui_uebersetzung_speichern`): nedostaje ili zastarjelo, izvor de + pomoć en/hr, množina po oblicima ciljnog jezika (šifra `U:<područje>:<ključ>#<oblik>`), zamjene `{…}` provjeravaju i admin i baza, ljudski prijevod ostaje dok ne zastari; jezik = puni kod (hr-HR) | E15 · ✅ 65-00b izveden |
| **65-01** | `20261206190000_sprint65_01_fehler_codes.sql`: `complete_hin`, `complete_rueck`, `kandidat_waehlen`, `liga_verwalten`, `abzeichen_setzen`, `sprachen_einstellen`, `favorit_setzen` šalju kodove. Igra (`lib/server.ts`): `dbText` prevodi i gole kodove (`db.<kod>`), nepoznata poruka → opća poruka (nikad sirov tekst); greške prijave (Supabase Auth, engleski) → `auth.<kod>`; sve PostgREST greške kroz `dbFehler`. Tekstovi: 26 `db.*`, 9 `auth.*`, 3 `server.*` (svi kodovi Edge funkcije sada imaju tekst). Admin: poruka Wikidate kroz tekst | D9 · ✅ 65-00c izveden |
| **65-02a** | `20261206200000_sprint65_02a_tag_sprache.sql`: `fragen_texte` (igra: pitanje + granice po id-u na jeziku), `tag_sprache_texte` (Edge: cijeli dan po šiframa). Igra šalje jezik sučelja uz svaki poziv servera i nakon učitavanja dana zamijeni pitanja/granice. Edge (`tagSprache`): dan na jeziku igrača – prepoznavanje nad prevedenim nazivima i aliasima, spremanje i statistika po šifri i **izvornom nazivu** (`Antwort.o`), vožnja i popis odgovora na jeziku igrača, preračun zadržava priznati odgovor. Bez prijevoda ostaje izvorni tekst | A1, A2 (nazivi), A3 (vožnja) · ✅ 65-01 izveden |
| **65-02b** | `20261206210000_sprint65_02b_anzeige_sprache.sql`: `anzeige_sprache()` (jezik sučelja iz profila, inače jezik igre); `meine_statistik`, `liga_antworten` (odgovor, najbolji u ligi, najčešći), `meine_meldungen` (pitanje, odgovor) – naziv po šifri na jeziku igrača. Otvoreno za 65-04: razlog odbijanja prijedloga (`answer_reviews.reason`, slobodan tekst moderacije/KI-ja, prikaz u Fahrgastu) → izbor razloga kao kod | A4 · ✅ 65-02a izveden |
| **65-02** | Dan na jeziku igrača: dan u bazi nosi šifre; tekst pitanja, granica i popisa odgovora po jeziku iz `katalog_*_text` (rezerva: izvor) – igra ga traži s jezikom sučelja, Edge vraća vožnju na jeziku igrača | A1, A4 |
| **65-03** | Prepoznavanje na jeziku igrača: indeks naziva + aliasa po jeziku (`katalog_antworten_text`), sve spremanje i usporedba po **šifri odgovora** (`antwort_kod`), statistika `answer_daily_stats` po šifri. **Pravila pogrešaka po jeziku – zaseban modul za svaki jezik** (Kresimir 5. 12.: „nema smisla pisati ogromnu funkciju koja prepoznaje sve jezike“): zajednička jezgra (udaljenost, tipfeleri, „Meinst du?“) + po jeziku vlastita datoteka (članovi, dijakritika, glasovna pravila – de: umlaut, Kölner Phonetik; hr: č/ć/š/ž/đ …). Detalji: razgovor prije 65-03 (niže) | A2, A3 |
| | **Odluke Kresimira 6. 12. (razgovor 65-03):** moduli **de + hr + en + sr/bs/sl** (ostali jezici: opći modul – mala slova, bez dijakritike, interpunkcija, udaljenost); hr padeži (Zagrebu, Splitom) **prihvaćaju se odmah** ako vode na točno jedan odgovor; upis bez kvačica (cevapcici, sljiva, Djakovo; đ = d = dj) **odmah kao točan**; ekavica / ijekavica (mleko / mlijeko) **prihvaća se odmah**. Jezgra (redoslijed razina, kratke riječi samo točno, točan zapis pobjeđuje, „Meinst du?“, tipfeleri, dio naziva) zajednička; modul po jeziku: članovi, dijakritika, kostur, nastavci, zvuk, ključ `normalized`. Njemački modul identičan sadašnjem kodu (ključevi postojećih prijedloga i pravila se ne mijenjaju). Razlog prepoznavanja kao kod (umjesto njemačkog teksta). | |
| **65-03a** | Jezgra + modul de (izdvojen iz `erkennen.ts`, isti rezultat – provjera skriptom nad svim nazivima i aliasima Kataloga) + opći modul; izbor modula po jeziku igrača (Edge, igra); razlog prepoznavanja kao kod; `supabase:sync` kopira i podmapu | A2 · napisan 6. 12.: `lib/erkennen.ts` (jezgra, `modulFuer`, `indexBauen(frage, sprache = frage.sprache)`), `lib/erkennen/modul.ts`, `de.ts`, `allgemein.ts`; `Frage.sprache` (Edge `mitSprache` u `tagLadenVoll`: jezik popisa); razlog kao kod; tsconfig `allowImportingTsExtensions`. Provjera: stari i novi njemački – 1.665 pitanja Kataloga, 1.536.211 upisa (nazivi, aliasi, varijante) – **0 razlika**. Bez SQL-a · ✅ izveden 6. 12. (deploy `fahrt` + igre) |
| **65-03b** | Modul hr + sr/bs (zajednička južnoslavenska osnova: kvačice, đ = dj, padeži, ije/je/e; sr ćirilica = latinica) i sl (č/š/ž, padeži) | A2 · napisan 6. 12.: `lib/erkennen/suedslawisch.ts` (osnova) + `hr.ts`, `sr.ts`, `bs.ts`, `sl.ts`. Bez kvačica i đ = d = dj → točno (`exakt`); ćirilica → latinica; ije/je → e (hr/sr/bs); nastavci (hr: -ovima … -u, sl: -ami … -u; stem ≥ 3); zvuk = suglasnički kostur. Nova opcija modula `kurzVariante`: riječi do 4 slova smiju kroz kostur/nastavke (reka = Rijeka, Puli = Pula), tipfeleri i dalje ne. Njemački opet 0 razlika. Bez SQL-a; deploy `fahrt` |
| **65-03c** | Modul en (the/a/an, -s/-es/-ies, britanski / američki zapis, zvuk) | A2 · napisan 6. 12.: `lib/erkennen/en.ts` – the/a/an, & = and, apostrof se briše (Women's = Womens), café = cafe; colour = color, centre = center, -ise = -ize, -yse = -yze, catalogue = catalog, ae/oe = e, ph = f, ck = k, udvojena slova; množina (-ies = -y, zatim do dvaput -es/-s/-e: shoes, glasses, tomatoes, horses); zvuk Soundex pune duljine; `kurzVariante` (cats = Cat). Njemački 0 razlika. Bez SQL-a; deploy `fahrt` |
| **65-03d** | Ključ `normalized` po jeziku upisa (Edge – prijedlozi i pravila; admin „slično na popisu“) | A2, A5 · napisan 6. 12.: modul dobiva `schluessel` (hr/sr/bs/sl/en: kostur bez nastavka – ćevapi / cevapa / ћевапи, mlijeko / mleko, colour / colours = jedan prijedlog i jedno pravilo; de i opći: `normalisieren`, ključevi u bazi isti). Edge: `journey_answers.normalized` i `kandidat_upisi.norm` po jeziku popisa; **preračun vožnje na jeziku vožnje** (`journeys.sprache` – alias priznat na hr vrijedi i pri preračunu). Admin: „slično na popisu“ modulom jezika upisa (admin-app tsconfig `allowImportingTsExtensions`). Bez SQL-a; deploy `fahrt` + admin |
| **65-04a** | Razlog odluke kao KOD (Kresimir 5. 12.: „KI mora izabrati jedan od mogućih razloga koje imamo prevedene na sve jezike“). `20261206220000_sprint65_04a_grund_kod.sql`: `answer_reviews.grund_kod`, `moderation_grund_ok` (odbijanje: passt_nicht, grenzen, sachlich_falsch, zu_allgemein, unvollstaendig, kein_begriff, unangemessen; priznato: schreibweise, synonym, fehlt_in_liste, aktuell), `admin_vorschlaege` (nevaljan kod → ide adminu), `admin_decide` + `p_grund` (slobodni tekst = interna bilješka), `meine_meldungen` → kod. Prompt `admin.llm_prompt_kod`; admin izbor razloga pri odbijanju; igra tekst `moderation.grund_*` na jeziku igrača. Načelo: KI u igru nikad ne vraća slobodan tekst – samo izbor s popisa ili podatke koje provjeravamo | A5 (dio) · ✅ 65-02b izveden |
| **65-04b1** | `20261206230000_sprint65_04b1_moderation_sprache.sql`: `journeys.sprache` (Edge šalje uz `complete_hin`), `answer_reviews.sprache` i `answer_rules.sprache` (jedinstveno s jezikom – isti upis na dva jezika = dva prijedloga), `kandidat_eintragen` i `review_entscheiden` s jezikom. Edge: odluke moderacije (alias / krivo / trajno) primjenjuju se samo na jeziku na kojem su nastale (izvorni jezik na izvornom popisu, jezik igrača na prevedenom). Postojeći retci = de | A5 (podaci) · ✅ 65-04a i 65-04b1 izvedeni |
| **65-04b2** | Moderacija po jeziku – admin i KI. `20261207000000_sprint65_04b2_moderation_admin_sprache.sql`: `admin_frage` (pitanje, granice, popis na jeziku upisa + `liste` [{k, n}]), `admin_queue` / `admin_ki_paket` + `sprache`, `admin_ki_pakete` / `admin_ki_paket` + `p_sprache`, `admin_vorschlaege` (alias = šifra ili naziv s popisa), `admin_decide` / `review_entscheiden` + `p_kod`, `regel_kod` (zadana šifra ostaje; inače po nazivu na jeziku upisa, pa de). Admin: oznaka i filtar jezika u Antworten, alias bira odgovor sa šifrom; KI prompt novi ključ `admin.llm_prompt_sprache` (+ `admin.p_sprache`, `admin.p_liste_kod`) – blok po pitanju i jeziku, popis „Code: Name“. Edge bez promjene (04b1 već veže alias po šifri na jeziku upisa). Stari ključ `admin.llm_prompt_kod` nekorišten | A5 · ✅ izveden 6. 12. (SQL + deploy admina) |
| **65-04** | Moderacija po jeziku: prijedlozi i pravila s jezikom (hr upis → hr alias iste šifre), admin Antworten po jeziku; razlog odbijanja kao kod (tekst na jeziku igrača) | A5 |
| **65-05** | Duel i grupni izazov na jeziku igrača (`duell_inhalt(…, jezik igrača)`) | B6 · napisan 6. 12.: `20261207010000_sprint65_05_duell_sprache.sql` – `duell_frage`, `duell_antwort_intern`, `duell_detail`, `gruppe_frage`, `gruppe_antwort_intern`, `gruppe_detail` (doslovne kopije iz 63-02) čitaju tekst na `coalesce(anzeige_sprache(), spiel_sprache(…))`; točnost po `duell_optionen` (jezik ne utječe na bodove); bez prijevoda izvorni tekst. Teme već kroz tekstove (`duell.thema_*`). Otvoreno za kasnije: izbor pitanja po jeziku (prednost pitanjima s prijevodom) |
| **65-06** | Worker: Reisen / kolodvor pitanja i odgovori po jeziku zahtjeva; savezne zemlje kroz tekstove | C7, C8 · napisan 6. 12.: `20261207020000_sprint65_06_reisen_sprache.sql` – `reisen_fragen(…, p_sprache)` (pitanje, granice, najčešći odgovori po šifri na jeziku zahtjeva), `reisen_tag(…, p_sprache)`; Worker šalje `aktuelleSprache()`. Savezne zemlje: ključevi `region.DE_<kod>` (16, `web/texte/de-DE.json`; isti oblik za 65-07 AT/CH), `worker/src/bahnhof.ts` `landName`. `bahnhof_seite` bez promjene (lokalnih pitanja nema od S60). SQL + deploy Workera |
| **65-07** | Pokrajine i zemlje (`regionen`) kroz tekstove; e-pošta za prijavu po jeziku (predložak s granama po `user_metadata.sprache`); `erfolg_text` rezerva po osnovi jezika; testne bilješke kao kodovi | D10–D14 |
| **65-07a** | Napisan 6. 12.: pokrajine AT/CH i zemlje kao tekstovi (`region.AT_*`, `region.CH_*`, `land.DE/AT/CH`; DE iz 65-06), `lib/regionen.ts` (+ generator `tools/orte_plz.py`) `regionName` / `landName` preko `tId`; Fahrgast (Heimat, izbor zemlje) i Statistik. `20261207030000_sprint65_07a_erfolg_text_rezerva.sql`: `erfolg_text` – točan jezik → lanac `ui_sprachen.basis` → isti jezik bez zemlje → osnova (po polju). Testne bilješke kao kodovi (`nicht_auf_liste`, `keine_antwort`; `Test …` ostaje – okidači baze) | D11, D12, D14 |
| **65-07b** | Napisan 6. 12.: e-pošta s kodom po jeziku – igra upisuje `user_metadata.sprache` (`lib/server.ts` `mailSpracheMerken`: pri sesiji ako se razlikuje, prije koda za povezivanje, nakon prijave); predlošci `supabase/templates/code_*.html` s granama de / hr / en (ostali jezici engleski), predmet u `supabase/README.md`. Kresimir kopira u Supabase → Authentication → Emails → Templates. Otvoreno: blok „Neuigkeiten“ (D13) tek pri ponovnom uključivanju | D10 |
| **65-08** | Provjera: igra cijela na hr-HR i en-GB (ručni prolaz + `texte:pruefen`); popuniti 108 ključeva za ostale jezike kad se uvode | E15 · 6. 12.: automatska provjera gotova (hr/en: nedostaju samo 54 nova ključa `region.*`/`land.*` → Batch; admin prompt namjerno samo de; tekst u kodu – samo lažni nalazi). Ručni prolaz: **`65-08_Prolaz_hr_en.md`** (Kresimir). **Prijevod sučelja 6. 12.** (Kresimir: agenti, SQL umjesto Batcha): 30 jezika × 157 tekstova (Haiku, skriptna provjera zamjena i množine, Sonnet povratni prijevod 626 redaka → 15 ispravaka), pokrajine / zemlje iz Wikidate za 32 jezika (1.694 naziva) – `20261207040000_ui_prijevod_30_jezika.sql` (`qa = 'ki'`, ljudski prijevod se ne prepisuje); e-pošta s kodom na 31 jeziku (predlošci + predmet u `supabase/README.md`) |

Tek nakon 65-08: prijevod sadržaja na hr / en (Übersetzung › Batch) i probna igra.

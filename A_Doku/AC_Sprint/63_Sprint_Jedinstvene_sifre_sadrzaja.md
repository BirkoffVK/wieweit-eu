# 63 — Sprint: Jedinstvene šifre sadržaja (pitanje i odgovor isti broj u svakom jeziku)

> **Stanje:** dogovor 4. 12. 2026 (Kresimir) – plan po koracima; izvedba korak po korak (SQL i objava: Kresimir).
> Veza: `Done/62_Sprint_Jezik_sadrzaja_admin.md` (jezik sadržaja), cilj „sve iz admina, svi podaci u bazi“ (Sprint 61).

## Cilj (Kresimir 4. 12. 2026)

**Jedan šifarski sustav za sav sadržaj.** Isto pitanje ima isti broj na svakom jeziku, svaki odgovor ima svoju šifru; tekst je
samo „odjeća“ na jeziku. Igra radi sa šiframa – sustav i igra napravljeni za njemački rade isto na hrvatskom, engleskom i bilo kojem jeziku.

## Odluke (Kresimir 4. 12. 2026)

1. **Duel kao Lernen:** pitanje `D-GG-PP-QQ-NNN` (današnja master šifra bez „DE“), odgovori `…-1` … `…-4`, tekst po jeziku u zasebnoj tablici.
2. **Statistika po šifri** preko svih jezika (uz mogući pregled po jeziku).
3. **Prijelaz:** testni podaci (dueli, vožnje) se brišu i nakon prijelaza iznova stvaraju iz admina – bez prevođenja starih zapisa.
4. **Novi odgovori igrača** (u produkciji igrači upisuju nove riječi): kad se prihvate u popis, **dobivaju šifru** (sljedeći slobodni broj).
5. **Uvijek dva koraka:** (1) **dodjela šifre** novom odgovoru / pitanju, (2) **prijevod na ciljane jezike**.
6. **Prijevod iz admina:** izbor izvornog i ciljnog jezika → admin složi **prompt** (kopira se u međuspremnik) → prijevod u KI → odgovor
   se zalijepi u admin → prevedeni tekstovi se upisuju u bazu (pod istim šiframa). Isti obrazac kao KI-Prüfung.
7. **Šifra jedinstvena u cijeloj bazi (varijanta A, Kresimir 4. 12.):** svaka šifra pitanja i odgovora postoji jednom u cijeloj bazi;
   isti pojam u dva pitanja = dvije šifre (prevodi se dvaput – jeftini modeli to rade dobro). Formati se ne sudaraju (Katalog `GG.PP.QQ` / `_NNN`,
   Duel `D-…` / `-1…-4`, Lernen `W-…`); baza to čuva zajedničkim registrom šifri (63-04).
8. **Izvorni jezik** zapisan na svakom pitanju / pojmu (danas de; pitanja nastala na drugom jeziku – taj jezik).

## Stanje prije (pregled 4. 12.)

| | Ista šifra u svim jezicima | Odgovori sa šiframa | Igra radi sa šiframa |
| --- | --- | --- | --- |
| Lernen | ✅ `W-PP-NNNN` | ✅ (ometači su šifre) | ✅ |
| Katalog | ✅ `GG.PP.QQ` | ✅ `GG.PP.QQ_NNN` u bazi | ❌ vožnja pamti **tekst** odgovora (statistika, moderacija, rijetkost po tekstu) |
| Duel | ❌ šifra s jezikom (`duell_de_…`) | ❌ 4 odgovora kao tekst u JSON-u | ❌ |

## Koraci (mali podsprintovi)

| Korak | Što |
| --- | --- |
| **63-01** | **Duel – model:** `duell_fragen` (pitanje bez teksta: tema, težina, vrsta, veza na Katalog GG.PP.QQ, izvorni jezik, pregled, aktivno), `duell_optionen` (šifra odgovora, točan), `duell_texte` (šifra, jezik → pitanje / odgovor / objašnjenje); upis Duell-mastera u novi oblik |
| **63-02** | **Duel – igra:** SQL funkcije duela čitaju novi oblik (tekst na jeziku igre); stari oblik i testni dueli van; testni dueli iznova iz admina |
| **63-03** | **Katalog – igra po šifri odgovora:** dan nosi šifru uz svaki odgovor, vožnja sprema šifru, statistika i rijetkost po šifri, odluke moderacije po šifri (vrijede u svim jezicima) |
| **63-04** | **Čvrstoća modela:** izvorni jezik na pitanju / pojmu; šifra Kataloga jedinstvena preko izdanja (indeks u bazi), `kat_id` jedinstven |
| **63-05** | **Korak 1 – dodjela šifre:** odgovor igrača prihvaćen u popis (moderacija) → nova šifra odgovora u `katalog_antworten` + tekst na jeziku igrača, oznaka „nije preveden“ |
| **63-06** | **Korak 2 – prijevod iz admina:** Inhalte › Übersetzen – vrsta (Katalog-pitanja / odgovori, Duel, Lernen), izvorni → ciljni jezik, popis neprevedenog, prompt u međuspremnik (paketi), lijepljenje odgovora, provjera formata, upis u bazu, dnevnik |
| **63-07** | Admin Fragen: status prijevoda po šifri; testni podaci iznova; pregled s Kresimirom |

## Stanje izvedbe

- **63-01** (kod 4. 12.): migracija `20261205100000_sprint63_01_duell_modell.sql` – svi (testni) dueli i stara neaktivna pitanja van;
  `duell_fragen` šifra `D-GG-PP-QQ-NNN`, `katalog_code`, `sprache` = izvorni jezik, `edition`, `pruefung`; nove tablice `duell_optionen`
  (šifra odgovora, točan; redni broj miješan po šifri) i `duell_texte` (šifra + jezik); postojeća pitanja prenesena; `duell_master_laden`
  za `npm run supabase:duell`; admin pregled duela po jeziku iz `duell_texte`. Stari stupci `frage` / `antworten` ostaju do 63-02.
- **63-01** ✅ 4. 12. – nakon dva ispravka (prijenos u SQL-u preteži → struktura u SQL-u, punjenje skriptom; `master_id` bez indeksa
  usporavao brisanje) `npm run supabase:duell`: 81.622 pitanja u novom obliku.
- **63-02** (kod 4. 12.): migracija `20261205110000_sprint63_02_duell_spiel.sql` – `spiel_sprache`, `duell_inhalt(šifra, jezik)`;
  6 funkcija duela i grupnih izazova čitaju tekst na jeziku igre (nema prijevoda → izvorni jezik); stari stupci `frage` / `antworten`
  i funkcije `duell_fragen_laden` / `duell_fragen_deaktivieren` otpadaju. Izbor pitanja po jeziku (samo pitanja s tekstom) – s prvim prijevodima.
- **63-02** ✅ 4. 12. – SQL pokrenut; testni dueli iznova iz admina s novim šiframa (uz dopunu 61-06b: Fahrschein za testne izazivače
  preko `testdaten_fahrschein`; greške testnih podataka sada se u adminu vide s pravim tekstom).
- **Kresimir 4. 12.:** novi tijek klasičnog duela (3 područja na početku, igra bez prekida, uvijek asinkrono – Sprint 47 W3/W4/W10/W11)
  **dolazi nakon Sprinta 63**, zajedno s Weiche („idemo kako smo planirali“). Do tada duel ostaje 5 rundi × 3 pitanja s izborom teme po rundi.
- **63-03 podjela (Kresimir 4. 12. „idemo“):** 63-03a dan i vožnja nose šifru odgovora · 63-03b statistika i rijetkost po šifri ·
  63-03c moderacija po šifri · 63-03d prikaz po šifri na jeziku igre.
- **63-03a** (kod 4. 12.): migracija `20261205140000_sprint63_03a_antwort_kod.sql` – `journey_answers.antwort_kod` puni **okidač**
  (iz dana: `fragen[].antworten[answer_index].k`; inače po nazivu – `katalog_antwort_kod`), pa se igra i server ne mijenjaju;
  `tag_erstellen` dodaje `k` uz svaki odgovor u punom danu; dopuna postojećih dana i vožnji.
- **63-03a** ✅ 4. 12. – SQL pokrenut; svih 28.115 priznatih odgovora vožnji ima šifru odgovora.
- **63-03b** (kod 4. 12.): `20261205150000_sprint63_03b_stats_kod.sql` – nalaz: bodovanje ne koristi statistiku igrača (45-P4), a dan = jedna igra
  = jedan jezik (tekst 1 : 1 sa šifrom) → ključ brojanja ostaje, `answer_daily_stats.antwort_kod` puni okidač (iz dana, inače iz Kataloga);
  pregledi preko dana i jezika rade po šifri. Preračun i funkcije statistike se ne mijenjaju.
- **63-03c** (kod 4. 12.): `20261205160000_sprint63_03c_regeln_kod.sql` – `answer_rules` / `answer_reviews`: `antwort_kod` (cilj aliasa, okidač
  `regel_kod`), `answer_rules.sprache` (jezik upisa); `fahrt` (`frageMitExtras`) veže alias uz odgovor po šifri, bez šifre po nazivu;
  `Antwort.k` u `lib/typen.ts`. Otvoreno za kasnije: jedinstvenost odluke (question_id, normalized) → s jezikom, kad stigne drugi jezik.
- **63-03b / 63-03c** ✅ 4. 12. – SQL pokrenut (63-03c nakon ispravka okidača: vrsta odluke preko `to_jsonb(new)`), `fahrt` objavljen.
  Nastavak: `NASTAVAK_2026-12-05.md` → 63-03d.
- **63-03d** (kod 5. 12., Kresimir: „nova igra dolazi jako brzo – ne odgađaj“): `20261205170000_sprint63_03d_anzeige_kod.sql` –
  `katalog_antwort_text` / `katalog_frage_text` (tekst po šifri na jeziku), `wissen_sprache` (popisi znanja na jeziku izabrane igre),
  `reisen_fragen` (najčešći odgovori po šifri), `wissen_fahrt` / `wissen_nacht_fahrt` spremaju `kod` i `q` uz tekst, `meine_statistik` prikazuje
  popise na jeziku izabrane igre. Bez prijevoda / šifre ostaje spremljeni tekst. Duel već radi po jeziku (63-02).
- **63-04** (kod 5. 12.): `20261205180000_sprint63_04_code_register.sql` – registar `inhalt_codes` (Katalog pitanje/odgovor, Duel pitanje/odgovor,
  Lernen pojam/rečenica/opis); okidači na svim tablicama sadržaja; šifra zauzeta drugom vrstom → upis odbijen (ista vrsta = ponovni upis istog
  sadržaja smije); `quelle_sprache` na katalog_fragen, katalog_antworten, lern_begriffe; jedinstveni indeksi šifre Kataloga preko izdanja i `kat_id`.
- **63-03e** (kod 5. 12., Kresimir: „ako nešto može generirati problem, riješimo odmah“): `20261205190000_sprint63_03e_kod_direkt.sql` –
  `fahrt` šalje `antwort_kod` izravno (vožnja i preračun), testni podaci isto; `complete_hin` / `apply_recalc` / `antwort_zaehler_fahrt` upisuju šifru
  izravno; okidači 63-03a/b ostaju samo zaštita (šifra postoji → ne traže; statistika bez čitanja punog dana – samo indeksirani Katalog).
- **63-03e** ✅ 5. 12. – SQL (s 63-03d i 63-04) pokrenut, `fahrt` objavljen.
- **63-05** (kod 5. 12.): `20261205200000_sprint63_05_kod_vergabe.sql` – `katalog_antwort_neu` (postoji li već → ta šifra; inače sljedeća slobodna
  `GG.PP.QQ_NNN`, zaključavanje po pitanju, `neu = 'spieler'`, tekst na jeziku upisa); `regel_kod`: dauerhaft na odluci → dodjela šifre;
  postojeće dauerhaft odluke dobivaju šifru; `fahrt` dodaje šifru novom odgovoru u igri (`frageMitExtras`).
- **63-05** ✅ 5. 12. – SQL i `fahrt` objavljeni.

## Pravila prompta za prijevod (Kresimir 5. 12. 2026)

- **Jezično neutralan:** upute uvijek na engleskom; na vrhu `SOURCE:` (master **de + hr + en** – samo jezici koji za te šifre postoje,
  koji nedostaje ide bez njega) i `TARGET:` (jezik i zemlja, npr. Spanish – es-ES, Spain); jedna rečenica što se prevodi.
- **Kontekst bez viška tokena:** Katalog-odgovori grupirani po pitanju (pitanje jednom kao naslov, ispod šifra + naziv na de/hr/en);
  Katalog-pitanja (pitanje + granice); Duel (pitanje, 4 odgovora s oznakom točnog, objašnjenja); Lernen – postojeći paket (`content/lernen/PROMPT_prijevod_jezika.md`).
- **Samo prijevod:** bez aliasa, bez Wikipedije, ništa dodano; vlastita imena / marke kakve bi izvorni govornik upisao; točan odgovor duela ostaje točan.
- **Izlaz po šiframa** (TAB): `šifra · prijevod · [objašnjenje – samo duel-odgovori] · ?` (`?` = model nije siguran). Admin provjerava: svaka šifra točno
  jednom, nema stranih šifri ni praznih prijevoda; retci s `?` za pregled, ostalo se upisuje pod istim šiframa.
- **Rijetkost** dolazi iz odgovora igrača (skupljaju se uvijek – i upisi koji još nisu na popisu: `answer_entries` / `answer_reviews`); Wikipedia je
  gotova i pokreće se lokalno kad je sadržaj spreman – nije dio prijevoda.
- **63-06** (kod 5. 12.): `20261205210000_sprint63_06_uebersetzen.sql` (`admin_uebersetzen_stand`, `admin_uebersetzen_offen`, `admin_uebersetzung_speichern`;
  vrste katalog_antwort / katalog_frage / duell; qa = 'ki') + admin **Inhalte › Übersetzen** (ciljni jezik, pločice po vrsti s % prevedenog,
  paket → prompt po pravilima gore → kopiranje → lijepljenje → provjera po šiframa → upis). Lernen (vlastiti paket W/S/F) → **63-06b**.
- **Prompt dotjeran nakon prve probe (5. 12.):** samo jedan izvorni jezik → `SOURCE: German (master)` bez rečenice o više jezika i bez `de:` u retcima
  (~15 % manje tokena); pravilo „svaka šifra i kad je prijevod isti kao izvor“; „pojašnjenje u zagradi se prevodi, ime ostaje“. Šifre ostaju pune (sigurnost).

## 63-06c / 63-06d – prijevod kao zasebna opcija admina, batch, neovisno o modelu (Kresimir 5. 12. 2026)

- **Nova stavka izbornika „Übersetzung“** (uz Heute / Inhalte / Spieler / Betrieb); kartica Übersetzen iz Inhalte seli onamo.
- **Izvoz iz baze po vrsti sadržaja, za sav sadržaj:** Katalog-pitanja, Katalog-odgovori (po pitanju), Duel-pitanja (Weiche se ne prevodi – generira se iz
  prevedenih duel-pitanja), Lernen (63-06d). **Uvijek jedan ciljni jezik po izvozu.** Mali paketi (prijedlog: odgovori ~150, pitanja ~60, duel ~25, Lernen ~30).
- **Gumb „Zielordner wählen“** – admin piše datoteke u folder koji korisnik izabere na svom računalu (Chrome/Edge: File System Access; inače ZIP).
- **Neovisno o modelu:** isti prompt za sve; spremaju se (1) neutralni promptovi `.txt` po paketu, (2) batch omotnice `batch_claude_….jsonl` i
  `batch_openai_….jsonl` (isti prompt, samo omotnica), (3) manifest šifri po paketu.
- **Povrat:** učitavanje rezultata u bilo kojem obliku (Claude batch, ChatGPT batch, obični `.txt` odgovori s imenom paketa) → ista provjera → upis pod istim šiframa.
- **Održavanje:** isti tijek za ono što je novo / nepreveđeno (npr. novi odgovori iz 63-05). Kopiranje u chat ostaje kao brza opcija za pojedinačne dopune.
- **63-06c** (kod 5. 12.): `20261205220000_sprint63_06c_uebersetzen_batch.sql` (`admin_uebersetzen_offen` + `p_nach`); admin: nova grupa izbornika
  **Übersetzung** (kartice **Batch** i **Einzeln**; Inhalte › Übersetzen uklonjen), `lib/uebersetzung.ts` (prompt + provjera zajednički),
  `UebersetzungBatch.tsx` (Zielordner wählen, izvoz `<jezik>/<vrsta>/<paket>.txt` + `batch_claude_…jsonl` + `batch_openai_…jsonl` + `manifest_…json`,
  povrat iz foldera: Claude/ChatGPT batch rezultati ili `<paket>.antwort.txt`, provjera, upis). Sljedeće: **63-06d Lernen**.
- **63-06d** (kod 5. 12.): `20261205230000_sprint63_06d_lernen_uebersetzen.sql` (`admin_lernen_offen` – paket pojmova bez riječi na ciljnom jeziku:
  riječ, rečenice, opis na de/hr/en + leksikon ometača; `admin_lernen_speichern` – upis u `lern_woerter` / `lern_saetze` / `lern_fragen_text`, qa = 'ki';
  `admin_uebersetzen_stand` + Lernen). Admin: Übersetzung › Batch ima vrstu **Lernen** (paket 30 pojmova); prompt prema pilotu es-ES
  (`content/lernen/PROMPT_prijevod_jezika.md`, jezično neutralan; W redak dobiva i lemu), manifest nosi podatke za provjeru; provjera kao
  `prijevod_pruefen.py` (jedna praznina ≤ 3 riječi, 3 ometača iz leksikona, ometač ≠ praznina, šifre kao njemačke osim uz `ablenker`,
  3 kriva zapisa ≠ lema, opis bez leme) – neispravni retci se ne upisuju i vraćaju se u sljedećem izvozu. Einzeln ostaje bez Lernena.
  Sljedeće: **63-07**.
- **63-07a** (kod 5. 12.): `20261205240000_sprint63_07a_status_prijevoda.sql` (`admin_fragen_uebersicht` – Katalog po grupi i s odgovorima;
  `admin_code_info` – jedna šifra na svim jezicima: pitanje + odgovori, duel + 4 opcije, Lernen riječ + rečenice + opis, oznaka KI = qa 'ki').
  Admin: Inhalte › Fragen – stupac „Odgovori s tekstom“ i kartica „Pregled šifre“. Ostatak 63-07: testni podaci iznova (Betrieb › Testdaten) i pregled s Kresimirom.
- **63-08** (Kresimir 5. 12.: Supabase = jedini izvor istine): `20261205250000_sprint63_08_bestand_iz_baze.sql` (`admin_bestand` + `katalog`: spremna pitanja,
  težine, paketi, slobodni paketi = dani rezerve). Admin Bestand čita bazu (bez `bestand.json`); build igre više ne čita Katalog, `kategorien/`, plan dana
  ni `lernen.json` (0,4 s). Arhivirano: `content/kategorien/`, `tools/wikidata_kategorie.py`, stare verzije u `_arhiva/kod_2026-12-05/`. Ostatak → **Sprint 64**.

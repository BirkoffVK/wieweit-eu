# 59 — Sprint: Katalog pitanja u bazi (ed_01 + ed_02, njemački master; igra čita bazu)

> **Stanje:** plan (3. 12. 2026, Claude). Izvodi se podsprint po podsprint – nakon svakog Kresimir pokreće SQL / skriptu i javlja; tek onda sljedeći.
> Odluke Kresimira 1. i 3. 12. 2026:
> - `pv_hinweis: fehlt` → **pv_monat = 1** (u našoj procjeni vrlo rijedak pojam).
> - `mehrdeutig`: pojmovima koje Claude smatra poznatima **posjećenost procjenjuje Claude ovdje u razgovoru, bez agenata**; ostali → 1.
> - Nova pitanja (Sprint 54) generira i provjerava Claude u razgovoru, bez agenata; idu u bazu **nakon** dohvata posjećenosti, kao **ed_02**.
> - Što je čisto → u bazu kao **ed_01**.
> - **Igra čita bazu; sve skripte i SQL za pitanja žive na bazi.** Naše liste (datoteke u repozitoriju) ostaju ovdje.
> - Njemački ed_01 i ed_02 = **master za ostale jezike**; ništa se ne prevodi dok njemački nije u bazi.
> Veze: `53_…` (nadopuna, „Nakon sprinta – katalog u bazu“), `54_…` (pripadnost pitanja, 23 nova), `46_…` (editor na webu – kasnije uređuje bazu),
> `52_…` (Lernen – isti obrazac: migracija + upis, verzija / aktiv / qa).

## 1. Polazno stanje (3. 12. 2026)

| | |
| --- | --- |
| Katalog e01 | 1.642 pitanja (1.265 `bereit`), ~123.700 odgovora; `npm run pruefen`: 0 grešaka, 164 upozorenja |
| Posjećenost (de.wikipedia, 60 dana do 2. 12.) | 89.833 odgovora s Wikipedije · **21.341 `fehlt`** · **14.216 `mehrdeutig`** |
| Sprint 54 | klasifikacija svih 1.642 (`e01/klassifizierung.tsv`); **23 nova šira pitanja** (NEU) + 461 odgovor samo za njih (SIRE) u `_tmp/sprint54/GG.tsv` |
| Baza | nema tablica Kataloga; u bazu idu samo **gotovi dani** (`supabase:tage` → `daily_offers` + `daily_offer_content`); `objava.mjs` upisuje `veroeffentlicht` u YAML |
| Tok danas | YAML → `katalog.mjs` (rijetkost iz pv) → `plan.mjs` (raspored, pravila 4:2:1 + lokalno, 8 područja, `basis`, `kurzliste`, pauza 30–60 dana) → `build-data` → `supabase:tage` → `fahrt` čita `daily_offer_content` |

## 2. Cilj

1. Sadržaj ed_01 bez praznih posjećenosti (pravila iznad); ed_02 (23 pitanja) provjeren i izmjeren.
2. Njemački Katalog (ed_01 + ed_02) **u tablicama baze**, ključ = šifra pitanja / odgovora (prijevodi i oznake kasnije su tablice uz šifru).
3. **Rijetkost, odabir pitanja dana i sastavljanje dana rade funkcije u bazi** (SQL + noćni posao), ne skripte nad datotekama.
4. Igra i server čitaju dan iz baze kao i danas (`daily_offers` / `daily_offer_content`) – format dana se ne mijenja, pa `fahrt`, Worker i admin rade dalje.
5. Datoteke u repozitoriju ostaju kao naše liste (nastanak, arhiva); nakon prijenosa **izvor istine za igru je baza**.

## 3. Podsprintovi

| Korak | Što | Tko pokreće | Gotovo kad |
| --- | --- | --- | --- |
| **59-01** | ed_01: `fehlt` → 1; `mehrdeutig` – Claudeova procjena za poznate, ostali → 1 | Claude (datoteke) | nijedan odgovor ed_01 bez `pv_monat`; `npm run pruefen` 0 grešaka |
| **59-02** | ed_02: 23 nova pitanja – Claude provjerava formulaciju, granice i odgovore u razgovoru → `content/katalog/e02/…` | Claude; zatim Kresimir `npm run pageviews` | ed_02 izmjeren, pravila 59-01 primijenjena |
| **59-03** | Shema Kataloga u bazi (migracija) | Kresimir: SQL Editor | tablice postoje, provjera prolazi |
| **59-04** | Prijenos njemačkog ed_01 + ed_02 u bazu (`npm run supabase:katalog`) | Kresimir: skripta | brojevi u bazi = brojevi u datotekama (SQL provjera) |
| **59-05** | Rijetkost i pravila odabira kao funkcije u bazi | Kresimir: SQL | izbor za probne datume prolazi pravila (SQL test) |
| **59-06** | Sastavljanje dana u bazi + objava (zamjena za `supabase:tage` / `objava.mjs`) + noćni posao | Kresimir: SQL | baza sama slaže dane unaprijed; dan istog oblika kao danas |
| **59-07** | Igra / build / editor bez Kataloga iz datoteka; lokalni prototip iz snimke baze | Claude kod; Kresimir build + deploy | igra radi samo s bazom; lokalni način radi |
| **59-08** | Usporedni tjedan, gašenje starog puta, zapis | Kresimir + Claude | tjedan dana iz baze bez razlike u igri; stare skripte označene kao arhiva |

### 59-01 — ed_01 bez praznih posjećenosti (datoteke, prije baze)
- `fehlt` (21.341): `pv_monat: 1`, `pv_quelle: keine` (vidljivo da nije mjereno), `pv_hinweis` ostaje.
- `mehrdeutig` (14.216): Claude prolazi **po pitanju** (kontekst pitanja odlučuje: „Spandau“ u pitanju o Berlinu ≠ nepoznat pojam) i za poznate
  upisuje procjenu `pv_monat` na ljestvici izmjerenih odgovora istog pitanja (`pv_quelle: claude`); nepoznati → `1`, `pv_quelle: keine`.
  Paketi po grupi (24 grupe), nalaz u izvješću `e01/pv-procjena-59-01.md` (koliko poznatih / nepoznatih po grupi, primjeri) – Kresimir pregleda uzorak.
- Formula rijetkosti se ne mijenja (`katalog.mjs`: udio u zbroju pv pitanja); pv = 1 → rijetkost ≈ 0,95.
- Kopija prije: `B_App/_tmp/katalog_vorher_59-01/`.

**✅ 59-01 izvedeno 3. 12. 2026:** `fehlt` 21.340 → 1 · `mehrdeutig` 14.215: **13.680 procjena Claudea** (po pitanju, u razgovoru, bez agenata) + 535 nepoznatih → 1;
nijedan odgovor ed_01 bez `pv_monat`; `npm run pruefen` 0 grešaka (164 upozorenja kao prije). Alat `B_App/tools/pv59.py` (export / apply, `--edition`),
procjene `B_App/_tmp/sprint59/pv_e01_GG.tsv`, izvješće s brojkama po grupi i uzorkom za pregled `content/katalog/e01/pv-procjena-59-01.md`.

### 59-02 — ed_02 (23 nova pitanja Sprinta 54)

**✅ 59-02 izvedeno 3. 12. 2026 (čeka Kresimirov dohvat posjećenosti):** `content/katalog/e02/` – 23 pitanja (šifra = sljedeća slobodna u podgrupi preko e01+e02,
npr. 07.04.07 → **07.04.11**), 2.430 odgovora (1.655 starih s već izmjerenom posjećenošću + **775 novih**, `pv_monat: null`), `e02/gruppen.yaml`, `e02/klassifizierung.tsv`
(welt 17 · kontinent:EU 6, universal). Claudeova provjera u razgovoru (`_tmp/sprint59/ed02_dopune.tsv`): **policijska zvanja (26) izbačena iz „militärischer Dienstgrad“**,
„Tracht“ izbačena (sama kategorija), svjetska/europska pitanja s tankim popisom dopunjena (~450 odgovora: Sportler, Fernsehsender, Krimiserie, Straßenbahn, Insel in Europa,
Nationalgericht …), jackpotovi gdje su nedostajali (Pfarrer Braun, Mord ist ihr Hobby, Nadia Comăneci, Magnus Carlsen). `npm run pruefen -- --auch-pruefen` (nova opcija:
provjerava i status `pruefen`): 0 grešaka. Generator: `B_App/tools/ed02.py`.
**Sljedeće:** Kresimir `npm run pageviews -- --edition 02` (u `editor/`) → Claude `python tools/pv59.py export|apply --edition e02` (ista pravila) → status `bereit`.
- Claude u razgovoru provjerava svako NEU pitanje: formulacija (šire i lakše od izvornog), granice, popis = stari odgovori (nove šifre) + SIRE;
  ispravci i dopune odmah, nalaz u `_tmp/sprint54/ed02-provjera.md`.
- Upis kao **izdanje e02**: `content/katalog/e02/GG/GG.PP.QQ.yaml` + `e02/gruppen.yaml` + `e02/klassifizierung.tsv` (iz KL redaka);
  oznaka `entstanden: { aus: <šifra e01>, prolaz: s54 }`; status `pruefen` dok posjećenost nije izmjerena.
- Kresimir: `npm run pageviews` (dohvaća samo nove odgovore – ostalo je u cacheu), zatim Claude primijeni pravila 59-01 na ed_02 → status `bereit`.

### 59-03 — Shema (migracija `…_sprint59_03_katalog.sql`)

**✅ Napisano 4. 12. 2026:** `B_App/supabase/migrations/Done/20261204100000_sprint59_03_katalog.sql` – 7 tablica (`katalog_editionen`, `katalog_gruppen`, `katalog_fragen`
s izračunatim `kat_id`, `katalog_fragen_text`, `katalog_antworten`, `katalog_antworten_text`, `katalog_objave`); RLS: igrači bez prava, admin čita (`is_admin()`),
piše samo service_role. Provjereno u PGliteu (dvaput zaredom, 7 tablica, RLS uključen). **✅ Kresimir izveo 4. 12. 2026 – 7 tablica, RLS true.**
Isti obrazac kao Lernen (Sprint 52): ključ = šifra, svaki redak `version`, `aktiv` (false = povučeno), `qa`, `geaendert`; čitanje samo
server (`service_role`) i admin – **igrači ne čitaju popise odgovora** (kao danas: preglednik nikad ne dobiva popis prije zatvaranja dana).

| Tablica | Sadržaj |
| --- | --- |
| `katalog_editionen` | `ed_01`, `ed_02` … (naziv, status, datum) |
| `katalog_gruppen` | grupa / podgrupa po izdanju, `bereich` |
| `katalog_fragen` | šifra (PK, npr. `e01:01.01.01` ili `edition` + `code`), izdanje, grupa, podgrupa, status, `freigabe`, `leichtigkeit`, `schwierigkeit`, `typ`, `komplett`, `kurzliste`, `modus`, `basis`; iz Sprinta 54: `geltung`, `antworten_art`, `vorlage`; `entstanden_aus` |
| `katalog_fragen_text` | (pitanje, jezik): `frage`, `grenzen` – danas samo `de` (master) |
| `katalog_antworten` | šifra odgovora (PK), pitanje, `status` (Aktivno / neaktivno), `jackpot` |
| `katalog_antworten_text` | (odgovor, jezik): `name`, `aliase[]`, `artikel`, `pv_monat`, `pv_quelle` (wiki / claude / keine), `pv_hinweis`, `pv_zeitraum` – posjećenost ide uz jezik (svaka zemlja svoja Wikipedia) |
| `katalog_objave` | (pitanje, igra, dan, datum) – zamjenjuje `veroeffentlicht` u YAML-u; pitanje se ne vraća automatski |

Id u igri ostaje **`kat_e01_GG_PP_QQ`** (statistika, moderacija `answer_rules`, `frage_zaehler`, admin već koriste taj ključ) – baza ga daje kao izračunati stupac.

### 59-04 — Prijenos njemačkog (jednokratno po izdanju)

**✅ Napisano 4. 12. 2026:** `B_App/web/scripts/supabase-katalog.mjs` (`npm run supabase:katalog`, `--trocken`, `--edition 02`). `--trocken`: 2 izdanja, 336 grupa/podgrupa,
1.665 pitanja, 126.176 odgovora, 346 objava. **✅ Kresimir izveo 4. 12. 2026 – sve tablice upisane bez greške (2 / 336 / 1.665 / 1.665 / 126.176 / 126.176 / 346).**
**Sprint 59 (korak A) gotov.** e02 se u bazi dopunjuje kad prođe `npm run pageviews -- --edition 02` (+ `supabase:katalog -- --edition 02`).
- `web/scripts/supabase-katalog.mjs` (`npm run supabase:katalog`, `--trocken`, `--edition e01|e02`): datoteke → tablice (upsert po šifri),
  `veroeffentlicht` → `katalog_objave`. Ponovno pokretanje je bezopasno.
- SQL provjera: broj pitanja / odgovora / objava po izdanju = brojevi iz `--trocken`.
- **Nakon prijenosa ed_01 / ed_02 izmjene idu u bazu** (admin / editor – Sprint 46); datoteke se više ne vraćaju u bazu osim novih izdanja.

### 59-05 — Rijetkost i pravila odabira u bazi
- `katalog_seltenheit(frage)` – ista formula kao `katalog.mjs` (udio pv, 0,05–0,95, jackpot) – view `katalog_antworten_start`.
- `katalog_kandidaten(spiel, datum)` – `bereit` + `aktiv` + `freigabe`, pripadnost (`geltung`) odgovara igri (`land:DE` za de), nije objavljeno.
- `katalog_auswahl(spiel, datum)` – pravila plana: po vožnji 4 leicht + 2 mittel + 1 schwer + 1 lokalno, po jedno iz svakog od 8 područja,
  isti `basis` ne isti dan, barem jedna `kurzliste`, najviše jedno iz iste podgrupe, pauza 30–60 dana. Brojke iz `regeln.yaml` → tablica pravila igre.
- SQL test: 60 probnih datuma, svaka pravila provjerena upitom.

### 59-06 — Dan se slaže u bazi
- `tag_erstellen(spiel, datum)`: stanice i trase dana (Tagesdreieck – vidi otvoreno pitanje 3) + `katalog_auswahl` → `daily_offers` (javni dio) i
  `daily_offer_content` (puni dan s popisima) u **istom obliku kao danas**; upis u `katalog_objave`.
- Noćni posao (`pg_cron`, kao postojeći noćni prolazi): dani N dana unaprijed (draft), objava u zadano vrijeme.
- `supabase:tage` i `objava.mjs` za Katalog prestaju (ostaju za Regio dok i on ne prijeđe – vidi otvoreno pitanje 4).

### 59-07 — Igra bez Kataloga iz datoteka
- `build-data` / `plan.mjs` više ne čitaju `content/katalog` za igru; `pruefen` provjerava bazu (ili snimku baze).
- **Lokalni prototip** (`NEXT_PUBLIC_WIEWEIT_LOKAL=1`, bez servera): `npm run snimka` povuče iz baze dane i popise u `data/` (samo lokalno, ne u git).
- `fahrt`, Worker (Reisen), admin (moderacija, Antworten) – bez izmjene jer čitaju dan i ključeve `kat_…` kao i dosad; provjeriti.

### 59-08 — Usporedba i gašenje starog puta
- Tjedan dana: baza slaže dane, stari put samo `--trocken` za usporedbu (broj pitanja, pravila, oblik dana).
- Zatim stare skripte za Katalog → `_tmp/` (arhiva), README i `B_App/CLAUDE.md` ažurirani.

## 3a. Odluke Kresimira 3. 12. 2026 (nakon plana)

- **Kreće se s 59-01 i 59-02.**
- **Stari podaci iz baze se brišu** (dani, vožnje, testni računi – prije 59-06; točan popis tablica u 59-06 na potvrdu).
- **Nove vožnje: jednoznačno između dvije točke** – nema više izbora između tri kolodvora (Tagesdreieck otpada) → zaseban sprint (veže se uz ideju
  „bez izbora kolodvora na početku“ iz NASTAVAK 2. 12.).
- **Novi testni podaci:** ~300 korisnika koji su vozili zadnjih 30 dana; u bazi se generira zadnjih 30 dana, a za Kresimirov testni račun
  **svi mogući i nemogući pregledi** (rubni slučajevi) → zaseban sprint nakon 59-06.
- Otvoreno pitanje 4 (ostala pitanja – zasebni sprintovi): **prihvaćeno**. Pitanje 1 (šifre ed_02): za 59-02 uzet prijedlog (nastavak e01 brojanja) – lako se mijenja do 59-04.

## 3b. Dogovor Kresimira 4. 12. 2026 (razgovor u vlaku) – novi oblik igre i redoslijed

**Igra:** jedna vožnja dnevno, **uvijek jedan smjer**, ista za sve; igrač na početku vidi samo **„Vozi od: X“**, **do kud je vožnja išla saznaje tek na kraju**
(razlog za gledanje karte); **nema Rückfahrta** (već ukinut); **vozila ostaju na glavnom ekranu** (pozicije za kasniju prodaju); **regio lige i regio karte se ukidaju**
(ostaju glavna igra, dvije duel igre i Lernen); **lokalno pitanje se ukida** – svih 8 pitanja dana iz Kataloga, jednaka po vrsti, generator bira iz 8 područja
(geografie, natur, essen, sport, kultur, wissenschaft, alltag, offen – po 3 grupe).
**Generator:** paketi pitanja **odvojeni od trasa** – pitanja se slože jednom (8 po danu; ~1.600 pitanja ≈ 200 dana bez ponavljanja, poslije se miješaju) i spreme u bazu;
trase se generiraju posebno za svaki dan; igra spaja paket i trasu dana. Novi raspored **od 1. 11. 2026** (Tag 1 = 1. 11.).
**Baza:** stari dani i vožnje se brišu; generiraju se novi testni podaci (~300 igrača s ligama, duelima i ostalim; Kresimirov račun umiješan u sve – pregled statistika).
**Redoslijed:** **A** = Sprint 59 (Katalog u bazu: 59-03, 59-04) → **B** = Sprint 60 (igra: jedna trasa, „vozi od“, 8 pitanja, bez regio, bez lokalnog pitanja,
brisanje starih podataka) → **C** = Sprint 61 (paketi pitanja i trase od 1. 11. + testni podaci). Lernen na glavnoj karti – razgovor nakon toga.
Posljedica za ovaj sprint: 59-05 … 59-08 (rijetkost, odabir, sastavljanje dana u bazi) prelaze u Sprint 61 po novom pravilu; ovdje ostaju **59-03 i 59-04**.

## 4. Otvorena pitanja (odluka Kresimira prije 59-03)

> **Stanje 4. 12.:** 1 – uzet prijedlog · 2 – **svih ~1.665 (e01 + e02) sa statusom, u pakete idu samo `bereit`** (prijedlog, Kresimir nije imao primjedbu) ·
> 3 – zastarjelo: trase dana generiraju se posebno po danu (Sprint 61), Tagesdreieck otpada · 4 – prihvaćeno (zasebni sprintovi; regio i lokalna pitanja otpadaju) ·
> 5 – prijedlog vrijedi dok Kresimir ne kaže drukčije (izmjene nakon prijenosa u bazi).

1. **Šifre ed_02:** nova pitanja dobivaju sljedeću slobodnu šifru u podgrupi **e01** brojanja (šifra jedinstvena preko izdanja, npr. `01.03.11`) – prijedlog;
   ili vlastito brojanje u e02 (tada je ključ uvijek izdanje + šifra).
2. **Što ide u ed_01 u bazi:** svih 1.642 pitanja sa statusom (igra nudi samo `bereit`) – prijedlog; ili samo 1.265 `bereit`.
3. **Stanice i trase dana** (Tagesdreieck, mreža, polja) su karta, ne pitanja: ostaju u `plan.mjs` / datotekama dok karte ne prijeđu (Sprint 57) – prijedlog;
   baza tada preuzima plan stanica kao tablicu dana unaprijed, a pitanja bira sama.
4. **Ostala pitanja u planu:** stare kategorije (`content/kategorien`, miješaju se s Katalogom), pitanja s rute (`routenfragen`, lokalna) i Regio katalozi –
   u ovaj sprint ili zasebno (prijedlog: zasebno, nakon 59-08, istim obrascem). Duell (`duell-master`, 81.839) i Weiche – zasebni sprintovi.
5. **Nakon prijenosa:** izmjene ed_01 / ed_02 samo u bazi (admin / editor) – prijedlog; datoteke ostaju arhiva i mjesto nastanka novih izdanja.

# Wie weit? – editor (Sprint 09)

Lokalni alat za bazu pitanja. **Nikad se ne objavljuje**: radi samo na tvom računalu.
Odluke i plan: `A_Doku/AC_Sprint/Done/09_Editor_Aplikacija.md`.

## Baza pitanja

- **Ulaz:** Excel datoteke od ChatGPT-a u `content/source-liste/`
  - `00 Katalog pitanja.xlsx`: 24 grupe, 144 podgrupe, 1440 pitanja
  - `GG ….xlsx` po grupi, s listovima `GG.PP` i odgovorima
  - datoteke s „izvorne liste“ u imenu se preskaču
- **Baza:** YAML u gitu, `content/katalog/`
  - `gruppen.yaml`: grupe i podgrupe; polje `bereich` je jedno od 8 područja igre
  - `GG/GG.PP.QQ.yaml`: jedno pitanje i svi njegovi odgovori, svaki odgovor u jednom retku
  - `uvoz-izvjesce.md`: izvješće zadnjeg uvoza
- **Rijetkost se ne sprema.** Build je računa iz `pv_monat` (posjećenost de.wikipedia, mjesečno):
  - udio = pv / zbroj pv pitanja
  - r = 1 − ln(1 + 100·udio) / ln(101)
  - km = duljina trase × (1,5 % + 11 % × r)

## Naredbe (iz `B_App/editor`)

```
npm install                      ← jednom
npm run editor                   ← editor u pregledniku: http://localhost:8095 (zaustavljanje: Ctrl+C)
npm run import                   ← uvoz iz content/source-liste → content/katalog (+ izvješće)
npm run import -- --trocken      ← samo izvješće u konzoli, ništa se ne piše
npm run pageviews                ← posjećenost Wikipedije (jezik igre, de: de.wikipedia) za odgovore koji je još nemaju (treba internet)
npm run pageviews -- --frage 01.01.01   ← samo jedno pitanje (ili --untergruppe 01.02, --gruppe 02)
npm run pageviews -- --alle      ← ponovno izmjeriti sve (npr. jednom godišnje)

Regio pitanja (Sprint 10b) – isto, s --regio <nord|ost|west|suedwest|bayern>:
npm run import -- --regio nord   ← content/source-liste/regio/nord/ → content/katalog-regio/nord/
npm run pageviews -- --regio nord --gruppe 07
npm run editor -- --regio nord   ← editor nad Regio pitanjima (naslov „Editor · Regio nord“)

Igra (44-08, odluka Kresimira 28. 11. 2026 – jezik sučelja odvojen od igre): `--spiel <igra>` za editor i sve skripte (uvoz, procjena,
posjećenost, duel) – `de` (zadano), `de-regio-nord` …, kasnije `hr` …; `--regio <ime>` ostaje kao kratica. Putanje po igri dolaze iz
`web/scripts/spiele.mjs → spielPfade` (pravilo imena u zaglavlju `content/spiele.yaml`); posjećenost s Wikipedije jezika igre
(`de` → de.wikipedia.org, predmemorija `.cache/wiki.json`; drugi jezik `.cache/wiki_<jezik>.json`). Naslov editora pokazuje igru.
```

## Editor (09c)

`npm run editor`, pa u pregledniku otvori http://localhost:8095. Sluša samo na ovom računalu i sprema izravno u YAML; povijest čuva git.

**Pitanja**
- **Popis lijevo**, s filtrima:
  - grupa i podgrupa, status, područje;
  - prekratki popisi, bez posjećenosti, bez granica;
  - pretraga po pitanju, šifri ili odgovoru.
- **Desno** se uređuje pitanje:
  - tekst, granice, status, područje, tip, težina, smjer, `komplett`, kratka lista;
  - odgovori: ime, aliasi, članak; dodavanje i uklanjanje.
- **Spremanje:** gumb „Spremi“ ili Ctrl+S.
  - Provjera prije spremanja: duplikati imena i aliasa, šifre, prazna polja.
  - Ako je datoteka u međuvremenu promijenjena (npr. uvozom), editor odbija spremanje i traži ponovno učitavanje.
- **Promjena imena ili članka** briše izmjerenu posjećenost tog odgovora. Ponovno je izmjeriš u Alati → Posjećenost.
- **Stupci r i % trase:** početna rijetkost i dio trase iz posjećenosti (bez posjećenosti = 0,95).
- **Status za sve s filtra:** skupna promjena statusa (npr. cijela podgrupa → „spremno“).
- **Izvoz za ChatGPT:** pitanja s trenutnog filtra kao gotov zadatak za produljenje popisa (postojeći odgovori, sljedeća šifra, isti Excel format).

**Područja:** 24 grupe → 8 područja igre. Gumb „Preuzmi prijedlog“ popuni prazna polja Claudeovim prijedlogom; vrijedi tek nakon „Spremi područja“.

**Moderacija (09d):** odluke „Dauerhaft“ i „Alias von …“ iz admina koje još nisu u YAML-u (`answer_rules.yaml_done_at`).
- Čita bazu s `SUPABASE_SECRET_KEY` iz `web/.env.local`, samo na serveru editora; ključ nikad ne ide u preglednik.
- **Upiši:**
  - novi odgovor ide na kraj popisa (kategorije i rute: `seltenheit_start: 0,95`, `quelle: "spieler <datum>"`; Katalog: `pv_monat: null`);
  - alias se dodaje uz postojeći odgovor;
  - odluka se zatim označi kao gotova.
- **Kategorije i pitanja s rute** mijenjaju se kao tekst: dodaju se ili mijenjaju samo potrebni retci, format i komentari ostaju.
- **Pitanje iz Kataloga** u igri ima `question_id` `kat_GG_PP_QQ` (uvodi 09e).
- **„Već u YAML-u“** samo označi. **„Samo označi“** označi bez upisa (npr. testni podaci).
- Nakon upisa: `npm run pruefen` u `web/`, pa commit.

**Alati (09f)**
- **Zalihe:**
  - Katalog po statusu, koliko je spremno i koliko ih je već u planu;
  - broj dana u planu i do kojeg datuma;
  - tablica područje × težina (slobodno / spremno);
  - procjena za koliko dana ima slobodnih pitanja iz Kataloga.
- **Gumbi:**
  - sadržaj: Uvoz iz Excela, Posjećenost;
  - igra (`web/`): Provjera sadržaja (`pruefen`), Plan: novi dani, Plan: sve iznova (pita za potvrdu – prepisuje i objavljene dane), Podaci za igru (`data`);
  - Supabase: Dani: probno (`--trocken`), Dani: pošalji (pita za potvrdu).
- **Redoslijed:** spremno → Provjera → Plan: novi dani → Podaci za igru → Dani: probno → Dani: pošalji. Commit radi Kresimir.

## Posjećenost (09b)

Za svaki odgovor:
- **Članak:** prvo polje `artikel` ako postoji, inače ime, pa aliasi.
  - Preusmjeravanja se slijede („Koeln“ → „Köln“).
  - Višeznačne stranice (Begriffsklärung) se prepoznaju.
- **Posjećenost:** medijan dnevnih pregleda u zadnjih 60 dana × 30 → `pv_monat`, uz `pv_quelle: wiki`.
  - Članak i posjećenost dolaze u istom zahtjevu, 50 članaka odjednom: oko 100 zahtjeva za 5000 odgovora, 2–3 minute.
  - Wikimedia od 2026. ograničava broj zahtjeva po satu. Kod HTTP 429 skripta čeka koliko Wikipedija traži (Retry-After), a ako odbijanje potraje, sprema napredak i staje. Kasnije ponovno pokreneš i nastavlja gdje je stala.
  - 60 dana i sezona: rijetkost ovisi samo o udjelima unutar pitanja, a sezona pogađa slično sve odgovore istog pitanja.
- **Procjena iz Excela (ChatGPT)** zamjenjuje se izmjerenim brojem. Izvješće pokazuje koliko su se razlikovale.
- **`pv_hinweis`:**
  - `fehlt`: nema članka;
  - `mehrdeutig`: samo višeznačna stranica;
  - `alias`: članak je nađen preko aliasa.
  - Kod `fehlt` i `mehrdeutig` je `pv_monat: null`, a procjena ostaje kao `pv_excel`, da se u jednom pitanju ne miješaju procjene i mjerenja.
- **Ispravak:** u YAML-u (kasnije u editoru) upiši `artikel: Essen (Stadt)`, pa ponovno `npm run pageviews`. Ponovo se obrađuju samo neriješeni odgovori.
- **Cache:** `editor/.cache/wiki.json`, nije u gitu. Izvješće: `content/katalog/pageviews-izvjesce.md` (s filtrom `pageviews-izvjesce-<filtar>.md`, npr. `--gruppe 07` → `…-07.md`). Grupe pokretati **jednu za drugom u jednom prozoru** – više prozora odjednom znači više zahtjeva prema Wikipediji i brže odbijanje (HTTP 429); cache se spaja, pa se ništa ne gubi ni tada.

**Uvoz se smije ponavljati.** Kad stigne nova grupa ili dopunjena lista:
- nastaju nove datoteke;
- postojećim pitanjima se dodaju novi odgovori (prepoznaju se po šifri `GG.PP.QQ_RRR`);
- posjećenost se upiše samo gdje je još nema;
- sve što je uređeno ostaje: tekst pitanja, `grenzen`, `bereich`, `typ`, `komplett`, `status`, imena i aliasi.

## Polja pitanja

| polje | značenje |
|---|---|
| `status` | `entwurf` → `pruefen` → `bereit` (samo `bereit` ide u plan dana); `verlaengern` = poslati ChatGPT-u na produljenje; `inaktiv` |
| `status_katalog` | status iz Excela (samo informacija) |
| `grenzen` | kratko pravilo što se priznaje (predlaže LLM, potvrđuje Kresimir) |
| `bereich` | jedno od 8 područja; prazno = uzima se iz `gruppen.yaml` |
| `typ`, `komplett`, `modus` | kao u `content/kategorien` (vidi `B_App/CLAUDE.md`) |
| `pv_zeitraum` | razdoblje zadnjeg mjerenja posjećenosti |
| `antworten[].pv_monat` | mjesečna posjećenost (medijan); `null` = nema mjerenja |
| `antworten[].pv_quelle` | `wiki` = izmjereno; bez polja = procjena iz Excela |
| `antworten[].artikel` | naslov članka kad se razlikuje od imena (može se upisati ručno) |
| `antworten[].pv_hinweis` / `pv_excel` | vidi Posjećenost |
| `antworten[].jackpot` | 🚀 Raketa (2 po pitanju: točno, poznato, ali neočekivano ili duhovito) |
| `leichtigkeit` | lakoća 1–10 (koliko lako odrasla osoba nabroji 3 odgovora); iz nje igra računa težinu 4 : 2 : 1 |

## Od pitanja do igre (09e)

1. U editoru: područja grupa spremljena, pitanje dovršeno (granice, 2 Rakete, lakoća), status **spremno**.
2. U `web/`: `npm run pruefen` (0 grešaka), zatim `npm run plan` (novi dani; Katalog ima prednost, svako pitanje samo jednom).
3. `npm run build` / `npm run supabase:tage` kao i dosad – ili sve preko kartice Alati.

U igri pitanje ima id `kat_GG_PP_QQ`. Početnu rijetkost i težinu računa `web/scripts/katalog.mjs` (posjećenost, lakoća 4 : 2 : 1).

## Sljedeći koraci

- Sprint 10a – Regio-spremno (`A_Doku/AC_Sprint/Done/10_Regio.md`).

## Promjene 20. 11. 2026 (odluke Kresimira)

- **Izvorne liste:** `content/source-liste/DE-DE/` (glavna igra) i `content/source-liste/DE-<liga>/` (Regio; liga u
  `content/spiele.yaml`, Nord = R1). `npm run import -- --regio nord` čita `DE-R1/` (katalog po grupi
  „R1 00 Katalog pitanja - Grupa GG.xlsx“, šifre `R1.GG.PP.QQ` → u bazi `GG.PP.QQ`).
- **Obrisani odgovori se pamte** u polju `entfernt` pitanja (editor ga puni sam pri spremanju); ponovni uvoz ih ne vraća.
- **Privremena procjena učestalosti iz ranga:** `npm run schaetzung [-- --regio nord]` – `pv_monat = 30 000 · 0,82^mjesto`
  po šifri (_001 = najčešći), `pv_quelle: rang`; uvoz to radi sam za nova pitanja. Pitanja s Wikipedijom (01–06) se ne diraju.
  **Wikipedija ostaje:** `npm run pageviews` kasnije zamjenjuje `rang` (i stari `zufall`) mjerenjem.
- Ispravci sadržaja i njihovi originali: `_arhiva/content/_tmp/korekture-2026-11-20/` (README s popisom).

## Izdanja i objava (Sprint 11, 20. 11. 2026)

- `--edition 02` (ili `WIEWEIT_EDITION`) za editor i sve alate; zadano 01. Baza `content/katalog/e<NN>/`, izvor `source-liste/DE-DE/E<NN>/`.
- Uvoz uvijek sve: pitanje i odgovori iz Excela, naše izmjene ostaju (frage_quelle, umbenannt, entfernt, eigen – editor ih bilježi sam).
  Objavljena pitanja su zaključana. `UVOZ_DIFF=1 npm run import -- --trocken` = što bi se promijenilo.
- Editor: kvačica „smije se objaviti“ (`freigabe`, sama kod prelaska u bereit), popis objava samo za čitanje.
- Detalji i testna lista: `A_Doku/AC_Sprint/Done/11_Izdanja_i_objava.md`.

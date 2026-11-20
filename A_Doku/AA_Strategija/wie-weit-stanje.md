# Wie weit? – stanje projekta (20. 11. 2026, 09:35)

Projektna mapa: `C:\B_U_26\wieweit-eu` (A_Doku = dokumentacija, B_App = sadržaj i igra). Glavni dokument: `A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`. Pravila za rad: `B_App/CLAUDE.md`. Web stranica studija: `C:\B_U_26\website` (aktivna: `dabrory-games-web/`).
Ovo stanje postoji dvaput: u projektu (`claude/wieweit-stanje.md`) i na disku (`A_Doku/AA_Strategija/wie-weit-stanje.md`) – sadržaj je isti.
**Koncept i sprintovi: `A_Doku/AC_Sprint/` – README, 00_MASTERPLAN, sprintovi 01–10.** Dokumente je predložio ChatGPT; **odluke se donose zajedno s Kresimirom** (pravilo u `AC_Sprint/README.md`): prije sprinta Claude prolazi pretpostavljena pravila, potvrđeno se upisuje s oznakom „odluka Kresimira, datum“. Stanje provedbe na kraju svakog sprint dokumenta i u tablici u `AC_Sprint/README.md`.

## Način rada s Claudeom
- **Ne testirati (build, preglednik, testovi iz sprintova) ako Kresimir to izričito ne traži.** Nakon koraka Claude napiše **što Kresimir treba testirati** (testne liste na kraju sprint dokumenata); Kresimir testira sam (`npm run mobil`, prije toga zaustaviti server). Claude pokreće samo `tsc --noEmit`, `deno check`, parser za SQL i generatore (plan, build-data, pruefen, supabase:sync, `tools/orte_plz.py`, `npm run daten` u worker). U **svom kontejneru** Claude provjerava migracije na lokalnom Postgresu 16 (`/tmp/pgdata`, port 5499, korisnik postgres, baza `t5` s testnim podacima; `03e_zeitplan` se preskače jer traži pg_cron/Vault), Worker (`wrangler dev` + lažni Supabase) i editor (playwright, lažna baza/Wikipedija) – to nije test igre kod Kresimira.
- **Git radi samo Kresimir** – Claude ne pokreće ni `git status`. Ništa ne commitati ni pushati. Deploy na Supabase, SQL u SQL Editoru, `npm install` i upload/deploy pokreće Kresimir.
- **Rad s PC-a:** mape `wieweit-eu` i `website` su spojene; male izmjene Claude radi izravno (`device_bash`, python read-modify-write, md5 prije/poslije); nove/veće datoteke: kontejner → `/mnt/user-data/outputs` → `device_commit_files` (**prije prepisivanja datoteke koja je mijenjana i izravno na uređaju: najprije je stageati natrag** – inače se izgubi izmjena). Brisanje nije dozvoljeno (premještanje u `_tmp` je u redu). Na uređaju (Linux VM) postoji `node` – Claude njime smije pokrenuti probne (`--trocken`) i jednokratne skripte nad sadržajem. `tsc` na uređaju: `node node_modules/typescript/bin/tsc --noEmit -p .` (web/, worker/).
- **Windows Controlled Folder Access** ponekad blokira upis u `website\dabrory-games-web` – tada datoteku ostaviti u `website\_tmp\…`.
- **Tajne** (`sb_secret_…`, lozinka baze, Scaleway/Zoho ključevi, `WIEWEIT_CRON_SECRET`, kasnije Anthropic API ključ) nikad u chat; secret samo u `web/.env.local`, nikad s prefiksom `NEXT_PUBLIC_`.
- **Supabase CLI:** `--remote=fjbgvvpywfjjprdkdnxv`; kod `secrets set` je zadano odabrano **No** → strelicom na Yes.
- **Testmodus ostaje** (`TESTMODUS` u `Spiel.tsx`; secret `WIEWEIT_TESTMODUS=1`; prije puštanja isključiti oboje).
- Javno ne ide dok sve nije istestirano. Marketinga još nema.

## Hosting i e-pošta – odluke
1. **Cloudflare + Supabase (Frankfurt)**; pravila provodi baza. Jedan Cloudflare **Worker „wieweit“** (`B_App/worker/`) služi statičnu igru i slaže javne stranice `/de/reisen/*`, `/de/bahnhof/*`, `sitemap.xml`, `robots.txt` iz baze (javni ključ, samo zbirni podaci); `/de/regio/…` rezervirano.
2. **Provjera odgovora na serveru** – popisi odgovora ne idu u preglednik.
3. **Računi na dabrory.games.** (Cloudflare račun je još na Nova.rjesenja@gmail – kasnije premjestiti.)
4. **E-pošta ✅ (18. 11.):** Scaleway TEM (`noreply@mail.wieweit.com`), moderacija → `kontakt@wieweit.com`, ljudska pošta Zoho Mail Free (EU).
- Troškovi: `claude/wieweit-kosten-erloese.md` (≈ 50–100 €/mj kod 10 000 igrača dnevno; realna konverzija 2–5 %). Moderacija preko Haiku API-ja ≈ 2–4 $/mj kod 10 000 igrača; procjena težine cijelog Kataloga: Haiku ≈ 0,30 $, Sonnet ≈ 6 $.

## DNS / Scaleway / logo
- DNS wieweit.com: Zoho MX/SPF/DKIM, `_dmarc p=none`; `mail.` Scaleway. Web (wieweit.com/www) još nije povezan.
- Scaleway: projekt `wieweit`, TEM Verified; **API ključ istječe 18. 11. 2027.**
- Dabrory logo i stranica: Worker „dabrory-games“. Wie weit? logo ✅.

## Sprintovi 02–05 ✅
- **02 Supabase** (wieweit-dev, ref `fjbgvvpywfjjprdkdnxv`): baza, Edge Function `fahrt` (deploy `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api --no-verify-jwt` iz `B_App`), račun e-poštom, Fahrgast.
- **03** odgovori, moderacija (admin lokalno, `python -m http.server 8090`), preračun, rijetkost od 50 vožnji, pg_cron.
- **04 Reisen:** jedan kandidat po pitanju, puni popis nakon zatvaranja dana, javni podaci (`reisen_konst()`), „Im Vergleich“, navigacija, Worker `/de/reisen/`.
- **05 stanice:** `/de/bahnhof/…` (migracija 05b – **Kresimir još treba pokrenuti**), 30 novih tekstova stanica čekaju odobrenje. Kasnije 05f.
- **Testni podaci:** `npm run testdaten` u `web/` (`--loeschen`).

## Sprint 09 – Editor ✅ 09a–09f (19. 11.) – detalji i testne liste: `A_Doku/AC_Sprint/09_Editor_Aplikacija.md`
- **Tijek:** Excel od ChatGPT-a (`content/source-liste/`) → `npm run import` → **YAML u gitu** `content/katalog/GG/GG.PP.QQ.yaml` (+ `gruppen.yaml`); uvoz se ponavlja i ne pregazi uređeno. Uvezeno: grupe 01–06 = 360 pitanja, 11 615 odgovora (Katalog: 1440 pitanja, 24 grupe).
- **Posjećenost:** `npm run pageviews` (de.wikipedia, 60 dana, 50 članaka po zahtjevu; 8524 od 11 615 odgovora izmjereno). Samo početna rijetkost; konačno odlučuju igrači; bez članka = 0,95.
- **Editor:** `npm run editor` → http://localhost:8095: Pitanja (filtri, uređivanje, 🚀, lakoća, skupni status, izvoz za ChatGPT), Područja (prijedlog 24 → 8 čeka „Preuzmi prijedlog“ + „Spremi“), Moderacija (Dauerhaft/Alias iz baze u YAML), Alati (zalihe; uvoz, posjećenost, pruefen, plan, data, supabase:tage probno/pravo).
- **Rakete i lakoća:** Claude je za svih 360 pitanja izabrao 2 Rakete i dao `leichtigkeit` 1–10.
- **09e – igra:** **kontinuirano bodovanje za sva pitanja** (km = trasa × (1,5 % + 11 % × r), `RECHEN_VERSION = 2`, vozilo samo prikaz, Raketa fiksna); Katalog u plan/build/pruefen preko `web/scripts/katalog.mjs` – id `kat_GG_PP_QQ`, samo `status: bereit`, prednost pred starim kategorijama (miješa se), svako pitanje samo jednom, jedno dnevno iz podgrupe, težina percentili 4 : 2 : 1 iz lakoće. **Treba deploy funkcije `fahrt`.**
- Sadržajne greške u listama (Bondi Beach, Strasbourg, Rügen, duplikati ŽSSK/ZSSK, „Sonderpreis Baumarkt“ …) upisane u `09_…`.

## Sprint 10 – Regio – `A_Doku/AC_Sprint/10_Regio.md`
- **Odluke (19. 11.):** Regio igre u paketu pretplate, svaka sa svojim kolodvorima i kartom, pitanja regionalna + opća, svatko igra svaku. Naziv **Regio**, oznake `de-regio-<ime>`, URL `/de/regio/<ime>/…`, statistika po igri + ukupno.
- **5 regija (odluka Kresimira 19. 11., 23:55):** **Nord** (SH, HH, HB, NI) · **Ost** (Berlin + bivši DDR: BB, MV, SN, ST, TH) · **West** (NRW, RLP, Saarland) · **Südwest** (BW, Hessen) · **Bayern**. Prijašnji nacrt s 10 liga ostaje samo kao povijest u `06_…`.
- **10a ✅ (noć 19./20. 11.):** migracija `20261120090000_sprint10a_regio.sql` (tablica `spiele`, FK `daily_offers.country`, javne funkcije s `p_spiel default 'de'`; provjereno lokalno – identični rezultati prije/poslije), `fahrt` po izdanju (zasad samo `de`), igra `SPIEL`, `supabase-tage --spiel`, Worker `/de/regio/…` „uskoro“. **Treba pokrenuti migraciju.** Za igrače se ništa ne mijenja.
- **Odluke 20. 11.:** kolodvori potvrđeni (`content/routen/orte_regio.yaml`, 171 novo mjesto; ukupno Nord 49, Ost 55, West 51, Südwest 49, Bayern 48). Po regiji **1440 Regio pitanja** po istim kategorijama (ChatGPT, isti Excel format). Regio: **6 pitanja, bez Rückfahrta** (Kresimirova ideja); glavna igra zasad ostaje 8 + 8 s Rückfahrtom (otvoreno).
- **10b ✅ (20. 11. prijepodne):**
  - **Igre i podaci:** `content/spiele.yaml` (igre, zemlje, start = Tag 1, `regio_regeln`).
  - **Mreže:** `tools/netz.py regio`.
  - **Karte:** `tools/karte_regio.py` (izrez karte DE).
  - **Plan:** `npm run plan:regio`; Tagesdreieck 300–400 km, 6 pitanja 3 : 2 : 1. Trenutno 40 **testnih** dana po regiji s posuđenim općim pitanjima (`--opce`, `test_opce`).
  - **Igra po igri:**
    - lokalno `npm run regio -- nord mobil`;
    - oznaka „Regio Nord“, „Nur Hinfahrt“, spremanje po igri;
    - Mehr → Spiele;
    - `npm run build:alle` → `out/de/regio/<ime>/`.
  - **Server `fahrt`:**
    - SPIELDATEN po igri, `country` = igra;
    - Rückfahrt u Regio igri odbijen;
    - cron po igri.
  - **Ostalo:**
    - migracija `20261120150000_sprint10b_regio_spiele.sql` (5 redaka, aktiv = false);
    - `supabase:tage --spiel nord [--test]`;
    - editor `--regio nord` (uvoz, posjećenost, editor, moderacija).
  - **Provjere:** za glavnu igru podaci i `rules_version` ostali su identični; `tsc` i `deno check` prolaze.
  - Detalji i testna lista: `10_Regio.md`.
- **Otvoreno:** glavna igra (8 + 8 ili manje bez Rückfahrta?), stvarni start Regio igara, Fahrgast po igri, premium provjera (Sprint 06), lokalna pitanja i tekstovi za nove kolodvore, Worker stranice po regiji.

## Sljedeći koraci
1. **Kresimir (20. 11.):** testne liste u `09_…` (09a–d, 09e) i `10_…` (10a, **10b**); SQL Editor: migracije 05b, 10a, 10b; `npm run supabase:sync` + deploy `fahrt`; editor: „Preuzmi prijedlog“ + „Spremi područja“, prva pitanja „spremno“, greške u listama; ručni test 04/05; tekstovi stanica; ChatGPT: grupe 07–24, zatim Regio pitanja po regiji (`content/source-liste/regio/<regija>/`).
2. Zatim po dogovoru: Sprint 06 (Fahrtenbuch, cijene – „s odmornom glavom“), 05f, 07, 08.
3. ChatGPT paralelno: grupe 07–24 (format kao 01–06).
4. **Posao prije objave** – popis u `08_…` (admin, Worker deploy i domene, `INDEXIEREN="1"`, Fahrtenbuch-prava na serveru, Turnstile, Supabase Pro, Testmodus isključiti, email rate limit, anonimni profili, testni podaci, migracija 10a).

## Koncept (AC_Sprint)
- **Tagesdreieck** (3 stanice, 6 smjerova); **jedna službena vožnja** po identitetu i danu; „Nur zum Spaß“ bez zapisa.
- **Danas + jučer besplatno**, starije = **Meine Fahrtenbuch** (pretplata, cijena otvorena); Regio u paketu.
- **Sprintovi:** 01–05 ✅ · 09 ✅ · 10 🟡 (10a ✅, 10b ✅ – čeka test i Regio pitanja) · 06 Fahrtenbuch i pretplata · 07 SEO, privatnost, operativa · 08 migracija, QA, lansiranje.

## Odluke Kresimira uz AC_Sprint (17. 11. 2026)
1. Tipfeleri i sinonimi → trajni aliasi; novi točni odgovori vrijede taj dan, u stalni popis tek uz odobrenje.
2. ~~Glasanje~~ – otpada 19. 11.
3. Testovi iz sprintova se ne pokreću; Claude piše popis za ručni test.
4. Git samo Kresimir.
5. Rijetkost konačna tek u ponoć.
6. Naplata Paddle (vjerojatno); pravni tekstovi na kraju.
7. Moderacija: Kresimir samo odobrava; admin gotov lokalno.

## Igra – pravila
- **Bodovanje kontinuirano** (09e); **radar iznad 110 %** (samo s Raketama). Duljine popisa: otvorene 100+, ostale 30+, `komplett` bez minimuma. Stil: svatko zna 3–5 odgovora. Cilj: pitanja se ne ponavljaju (Katalog: svako jednom).
- Rückfahrt: 4 h (poslije 19:30 → 1 h), start do 23:30 (Europe/Berlin), drugim putem, Streckenmeister.

## Prototip (`B_App/web`, `B_App/worker`, `B_App/editor`)
- web: `npm run mobil`; `npm run build` (`build:alle` za objavu s Regio); `npm run regio -- nord mobil`; `npm run plan:regio`; `npm run pruefen`; `npm run plan` (`-- --ueberschreiben`); `npm run supabase:tage` (`-- --trocken`, `-- --spiel de`); `npm run supabase:sync`; `npm run testdaten`.
- worker: `npm run dev` (localhost:8787), `npm run deploy` (samo kod objave).
- editor: `npm run editor` (8095), `npm run import`, `npm run pageviews` (za Regio `-- --regio nord`).
- Funkcija `fahrt`: akcije antwort, hin, rueck, fahrt, kandidat, tagesstand, zusammenfuehren, profil, konto_loeschen, preracun (+ cron); `spiel` (zadano `de`).

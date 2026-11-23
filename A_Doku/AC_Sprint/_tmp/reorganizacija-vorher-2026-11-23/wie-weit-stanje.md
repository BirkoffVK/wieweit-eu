# Wie weit? – stanje projekta (23. 11. 2026, 16:10 – nakon procjene UI/UX)

Projektna mapa: `C:\B_U_26\wieweit-eu` (A_Doku = dokumentacija, B_App = sadržaj i igra). Glavni dokument:
`A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`. Pravila za rad: `B_App/CLAUDE.md`. Web stranica studija:
`C:\B_U_26\website` (aktivna: `dabrory-games-web/`).
Ovo stanje postoji dvaput: u projektu (`claude/wieweit-stanje.md`) i na disku (`A_Doku/AA_Strategija/wie-weit-stanje.md`)
– sadržaj je isti. Prethodna verzija (20. 11.): `A_Doku/AA_Strategija/arhive/wie-weit-stanje_2026-11-20.md`.
**Sprintovi: `A_Doku/AC_Sprint/`** – tablica stanja u `README.md`, redoslijed u `PLAN_sljedeci_sprintovi.md`
(u projektu `claude/wieweit-sljedeci-sprintovi.md`). Odluke se donose zajedno s Kresimirom („odluka Kresimira, datum“);
prijedlog Claude nije odluka.

## Ukratko – gdje smo
- **Sprintovi 01–18 gotovi i istestirani** (Kresimir 23. 11.). **Sve migracije do `20261124110000_sprint23_sponsoren.sql`
  izvršene, `npm run supabase:sponsoren` pokrenut, `fahrt` deployan** (23. 11.). Pravo testiranje s više korisnika tek kad prva verzija ode na internet.
- **Sprint 19 Duell ✅** (23. 11.): izazivač odmah igra cijeli duel (5 × 3, bira područja), protivnik kasnije ista pitanja;
  20 s po pitanju; rezultat kad su oba gotova; i za goste; nakon duela Revanche / Teilen / poziv u ligu.
- **Regio lige besplatne uz prijavu** (odluka 23. 11.: „ako smo besplatni, onda smo besplatni“ – posjete → sponzori).
- **Sprint 20 Bahnpunkte i Erfolge ✅ izveden (23. 11.)** – migracije i deploy gotovi; `npm run supabase:erfolge` i test
  (lista u `20_…`, odj. 8). Prijedlozi Claude (bonus 10/25/50, Rarität od 10 vožnji, Tagessieger samo Bundesliga,
  Knapp daneben ≥ 95 %) potvrđeni.
- **Sprint 22 Statistika i Mediadaten ✅ izveden (23. 11.)** – admin „Statistik“ (aktivni = vožnja ili duel, dan / tjedan /
  mjesec, povratak D1/D7/D30, Regio kao približne regije, CSV, ispis u PDF), noćni snimak; Cloudflare Web Analytics
  pripremljen (token prazan do objave). Migracije izvršene (23. 11.); **čeka test** (lista u `22_…`, odj. 10).
- **Sprint 23 Sponzori na vozilima ✅ izveden (23. 11.)** – mjesto = vozilo u ligi; logo + „Anzeige“ nakon odgovora,
  u Tagesbilanzu, legendi i Fahrtenbuchu; „Dein Logo hier?“; **povijest ostaje** (knjiga zakupa se nikad ne briše);
  prikazi iz vožnji, klikovi, admin izvještaj i ponuda mjesta. Migracija i `supabase:sponsoren` (testni zakup Musterfirma)
  gotovi (23. 11.); **čeka test** (lista u `23_…`, odj. 4).
- **Sprint 24 Zvuk ✅ izveden (23. 11.)** – 17 zvukova koje je generirao Claude (`web/public/klang/`, zamjenjivi po imenu),
  🔊/🔇 u zaglavlju i Mehr; vozilo / Signalstörung, cilj, radar, Erfolg, duel. Bez migracije i deploya; čeka test (`24_…`, odj. 4).
- **Sprint 21 – procjena UI/UX gotova (23. 11., tri kruga)**: mapa `A_Doku/AC_Sprint/Sprint21 - prva kontrola/`
  (README, izvještaj, odluke, pravilo za tekst, sprint-dokumenti 25–31, 37 snimaka). 87 nalaza; **jedan težine 4: igra se
  ruši pri povratku iz Regio lige u Bundesligu (O1, prvo u Sprintu 25)**; prema zlatnim pravilima 🟢 4 · 🟡 15 · 🔴 6.
  Sprint 25 čeka Kresimirov znak. Iz prvog kruga: Najvažnije: nema uvoda za novog igrača; nakon vožnje se ne vide Bahnpunkte, usporedba je pogrešna i
  **u bazi nema aktivnih Erfolga** (provjeriti, `npm run supabase:erfolge`); na mobitelu skrolanje do „Nächste Frage“;
  Teilen na dnu, duel skriven; tekstovi još kažu „Regio mit dem Abo“. **Nalazi i sprintovi 25–31 prihvaćeni (Kresimir
  23. 11.)**; dodan prolaz po tekstu (odj. 7: previše teksta, cilj oko trećine). Odluke 23. 11. nakon drugog i trećeg kruga:
  duel po rundama kad su oba igrača online; teme duela = 24 grupe Kataloga (jednom ponuđena se u duelu ne ponavlja);
  **zlatno pravilo 1.7 – tekst u igri** („može li se bez te riječi?“). **Sprint 25 još ne kreće – čeka Kresimirov znak.**
- **Redoslijed (odluka Kresimira 23. 11.):** sprintovi 25–31 (iz 21a) → 21b test s 5 ljudi → 07 → 08. **Ne žurimo online** – sve lokalno, na internet tek u 07/08.
- **Duel-pitanja:** dva prolaza (Gemini prvi popis, ChatGPT QA; prompti `19a_Prompt_V9_1_…` i `…_2_…`); kad Kresimir javi
  da su pitanja u Excelu, ona su odobrena → `npm run duell -- --freigabe` (iz `B_App/editor`); u `eingang/` samo `_QA.xlsx`.
- Javno ne ide dok sve nije istestirano. Marketinga još nema.

## Način rada s Claudeom
- **Ne testirati (build, preglednik, testovi iz sprintova) ako Kresimir to izričito ne traži.** Nakon koraka Claude
  napiše **što Kresimir treba testirati** (testne liste na kraju sprint dokumenata); Kresimir testira sam
  (`npm run mobil`, prije toga zaustaviti server). Claude pokreće samo `tsc --noEmit`, `deno check`, parser za SQL i
  generatore. U **svom kontejneru** Claude provjerava migracije na lokalnom Postgresu 16 (`/tmp/pgdata`, port 5499,
  baza `t5`; `03e_zeitplan` se preskače – pg_cron/Vault), Worker (`wrangler dev` + lažni Supabase) i editor
  (playwright) – to nije test igre kod Kresimira.
- **Git radi samo Kresimir** – Claude ne pokreće ni `git status`. Deploy na Supabase/Cloudflare, SQL u SQL Editoru,
  `npm install` pokreće Kresimir.
- **Rad s PC-a:** mape `wieweit-eu` i `website` su spojene; male izmjene izravno (`device_bash`, python
  read-modify-write, md5 prije/poslije); veće datoteke: kontejner → `/mnt/user-data/outputs` → `device_commit_files`
  (datoteku mijenjanu na uređaju prije prepisivanja najprije stageati natrag). **Ništa se ne briše** (premještanje u
  `_tmp` je u redu). `tsc` na uređaju: `node node_modules/typescript/bin/tsc --noEmit -p .` (web/, worker/).
  **Pouka 23. 11.:** `device_commit_files` čita spremljenu kopiju iz outputs, koja kasni nekoliko sekundi – nakon izmjene
  u outputs pričekati i poslije commita provjeriti md5 na uređaju; istu datoteku ne mijenjati naizmjence preko
  `device_bash` i commita (stara verzija može pregaziti novu).
- **Windows Controlled Folder Access** ponekad blokira upis u `website\dabrory-games-web` – tada u `website\_tmp\…`.
- **Tajne** (`sb_secret_…`, lozinka baze, Scaleway/Zoho/Paddle ključevi, `WIEWEIT_CRON_SECRET`, Anthropic API ključ)
  nikad u chat; secret samo u `web/.env.local`, nikad s prefiksom `NEXT_PUBLIC_`.
- **Supabase CLI:** `--remote=fjbgvvpywfjjprdkdnxv`; kod `secrets set` je zadano **No** → strelicom na Yes.
- **Testmodus ostaje** (`TESTMODUS` u `Spiel.tsx`; secret `WIEWEIT_TESTMODUS=1`; prije puštanja isključiti oboje).
- Tekstovi u igri njemački („du“); **zlatna pravila UI/UX** (`21_Sprint_VAZNO_UI_UX_procjena.md`, odj. 1) vrijede za
  svaki sprint.

## Hosting, e-pošta, plaćanje
- **Cloudflare + Supabase (Frankfurt)** (wieweit-dev, ref `fjbgvvpywfjjprdkdnxv`; dev projekt se briše pri pravom
  startu). Pravila provodi baza; provjera odgovora na serveru (Edge Function `fahrt`). Worker „wieweit“
  (`B_App/worker/`) služi igru i slaže javne stranice (`/de/reisen/*`, `/de/bahnhof/*`, `/de/regio/…`, sitemap, robots).
- Računi na dabrory.games (Cloudflare račun još na Nova.rjesenja@gmail – kasnije premjestiti).
- **E-pošta:** Scaleway TEM (`noreply@mail.wieweit.com`, **API ključ istječe 18. 11. 2027.**), ljudska pošta Zoho Mail
  Free (`kontakt@wieweit.com`). **E-pošta samo kad mora** (kod za prijavu) – odluka 22. 11.; otvoreno: e-poruka o kraju
  probe (`probeErinnern`) – odlučuje se u fazi pretplate.
- DNS wieweit.com: Zoho MX/SPF/DKIM, `_dmarc p=none`; `mail.` Scaleway. Web (wieweit.com/www) još nije povezan.
- **Paddle:** Abo 3,99 €/mj ili 29,99 €/god, proba 14 dana, otkaz jednim klikom – ugrađeno (06b), testirano u sandboxu.
- Troškovi: `claude/wieweit-kosten-erloese.md` (≈ 50–100 €/mj kod 10 000 igrača dnevno; konverzija 2–5 %).
  Ideja besplatno + sponzori (vozila kao reklamna mjesta): `claude/wieweit-ideja-besplatno-sponzori.md`.

## Sprintovi – pregled
| Sprint | Sadržaj | Stanje |
|---|---|---|
| 01–05 | Tagesdreieck, identitet i službena vožnja, odgovori/moderacija/preračun, Reisen, stanice | ✅ |
| 06 | Fahrtenbuch (kalendar, prava pristupa) i pretplata (Paddle) | ✅ ugrađeno; cijene/opseg konačno u fazi pretplate |
| 09 | Editor-aplikacija (uvoz, posjećenost, moderacija → YAML, Katalog, kontinuirano bodovanje) | ✅ |
| 10 | Regio – 5 regija (Nord, Ost, West, Südwest, Bayern), 6 pitanja, bez Rückfahrta | ✅ (Regio pitanja: sadržaj u tijeku) |
| 11 | Izdanja (e01), freigabe/veroeffentlicht | ✅ |
| 12 | Jedna aplikacija za sve lige (izbornik liga, Rückfahrt uklonjen) | ✅ |
| 13 | Pozivnice i privatne lige | ✅ |
| 14–15 | UX pregled i UX sprint (Konto/Anmelden, Freundesliga, Mehr, gumbi 44 px) | ✅ |
| 16 | Bahnhöfe – stranice kolodvora (171 tekst, 252 slike) | ✅ |
| 17 | Reisen – dnevne stranice za sve lige | ✅ |
| 18 | Freundesligen (granice 3/10, „Deine Mitspieler“, blokiranje) | ✅ |
| **19** | **Duell** | ✅ (tok „cijeli duel odjednom“, 20 s, gosti, nakon duela) |
| **20** | **Bahnpunkte i Erfolge** | ✅ izveden 23. 11. – migracije i deploy gotovi, čeka test |
| **22** | **Statistika i Mediadaten** (admin) | ✅ izveden 23. 11. – migracije izvršene, čeka test |
| **23** | **Sponzori na vozilima** | ✅ izveden 23. 11. – migracija i `supabase:sponsoren` gotovi, čeka test |
| **24** | **Zvuk** | ✅ izveden 23. 11. – bez migracije, čeka test |
| 21 | **VAŽNO:** cjelovita procjena UI/UX | gotova 23. 11. (mapa `Sprint21 - prva kontrola/`), nalazi prihvaćeni; 25 čeka znak |
| 25–31 | Ispravci iz procjene (greške i tekstovi · mobitel · prvi dolazak · Tagesbilanz · navigacija i Duell · pristupačnost · Reisen / Bahnhöfe i ostatak) – dokumenti u `Sprint21 - prva kontrola/` | 25 čeka Kresimirov znak |
| – | Pretplata, opseg besplatnog/plaćenog | odgođeno do kraja gornjih |
| 07 / 08 | SEO, privatnost, operativa / migracija, QA, lansiranje | nakon 21 (tada prvi put online) |

## Sprint 19 Duell – `A_Doku/AC_Sprint/19_Sprint_Duell.md`
- **Tok (odluke 23. 11.):** izazivač odmah igra cijeli duel (5 rundi × 3 pitanja, sam bira područja), protivnik dobiva
  izazov tek tada i igra **ista pitanja** kad hoće; **20 s po pitanju**, bez odgovora = netočno; rezultat i tuđi odgovori
  tek kad su oba gotova; rok 24 h po igraču; Elo za sve duele; **i gosti** (prekidač `gaeste`); otvoreni duel odmah.
- **Nakon duela:** ⚔️ Revanche, 📤 Teilen, 👥 poziv protivnika u Freundesligu (u igri, `liga_direkt_einladungen`).
- **Pitanja:** 52 testna u bazi; Gemini (prompt `19a_Prompt_V9_1_…`) → ChatGPT QA (`19a_Prompt_V9_2_…`) →
  `_QA.xlsx` u `content/duell/eingang/` → `npm run duell -- --freigabe` (editor/) → `npm run supabase:duell` (web/).
- Migracije 19b + 19c (`…110000_gaeste`, `…120000_ganz`, `…130000_zeitlimit`, `…140000_danach`) izvršene.

## Sprint 20 Bahnpunkte i Erfolge – `A_Doku/AC_Sprint/20_Sprint_Bodovi_Postignuca.md`
- **Odluke 23. 11.:** Bahnpunkte (vožnja km÷10, cilj +20, 7 dana zaredom +50, Raketa +10, priznat odgovor +15, duel
  30/15/5, Tagessieger u Freundeslizi +10); razine s nazivima vozila vide i drugi; svih ~30 postignuća + tajna (ukupno 50);
  značke uz ime (do 3); svaka Regio liga vlastiti popis + ukupan zbroj; mjesečna tablica u Freundeslizi; bez unazad.
- **Izvedeno:** `content/erfolge.yaml` → `npm run supabase:erfolge`; baza računa sve sama (`fortschritt_berechnen`,
  okidači + noćni cron); prikaz: Fahrgast „Erfolge & Bahnpunkte“, Tagesbilanz „+… Bahnpunkte“, razina/značke uz ime,
  Freundesliga „Monat“. Lokalno 38 provjera, 0 grešaka; `tsc` prolazi.

## Sadržaj (paralelno)
- Katalog Bundesliga: izdanje e01, 24 grupe / 1440 pitanja; Regio pitanja po regiji; rezerva ≈ 150 dana.
- Posao: ChatGPT grupe i Regio pitanja → čišćenje ovdje prije uvoza; Wikipedia-provjera (~7500 pitanja, ne čeka se);
  češljanje ponavljanja Regio ↔ Bundesliga; duel-pitanja (Sprint 19).

## Posao prije objave (popis u `08_…`)
Admin online, Worker deploy i domene, `INDEXIEREN="1"` (Google tek nakon prvog Tagesdreiecka), Fahrtenbuch-prava na
serveru, Turnstile, Supabase Pro, Testmodus isključiti, email rate limit, anonimni profili, testni podaci van, pravni
tekstovi (na kraju), novi Supabase projekt umjesto dev, testna duel-pitanja van (`npm run supabase:duell -- --ohne-test`),
testni sponzor van (`npm run supabase:sponsoren -- --ohne-test`), token Cloudflare Web Analytics.

## Igra – pravila (sažetak)
- **Tagesdreieck** (3 stanice dnevno); **jedna službena vožnja** po identitetu i danu (kod dvije vrijedi starija);
  „Nur zum Spaß“ bez zapisa. **Bundesliga: samo Hinfahrt, 8 pitanja; Regio lige: 6 pitanja** (Rückfahrt uklonjen).
- **Bodovanje kontinuirano** (km = trasa × (1,5 % + 11 % × rijetkost), `RECHEN_VERSION = 2`); vozilo samo prikaz;
  **radar iznad 110 %** (samo s Raketama). Rijetkost konačna u ponoć; početna iz Wikipedia-posjećenosti.
- Novi točni odgovori vrijede taj dan, u stalni popis uz odobrenje; tipfeleri/sinonimi = trajni aliasi; moderacija:
  Kresimir odobrava (admin lokalno, LLM-pomoć).
- Pitanja se ne ponavljaju (Katalog: svako jednom); javno po pitanju samo najčešći odgovori.
- **Danas + jučer besplatno**, starije dane s pretplatom; **Regio lige besplatne uz prijavu** (23. 11.); Freundesligen:
  svaki prijavljeni smije osnovati i pozvati (bez Aboa samo danas/jučer); načelo: **prosječni igrač ne treba pretplatu**,
  „ako smo besplatni, onda smo besplatni“.

## Prototip (`B_App/web`, `B_App/worker`, `B_App/editor`)
- web: `npm run mobil`; `npm run build` / `build:alle`; `npm run plan` / `plan:regio`; `npm run pruefen`;
  `npm run supabase:tage` (`-- --trocken`, `-- --spiel <igra>`); `npm run supabase:sync`; `npm run testdaten`
  (`--loeschen`).
- worker: `npm run dev` (localhost:8787), `npm run deploy` (samo kod objave).
- editor: `npm run editor` (8095), `npm run import`, `npm run pageviews` (`-- --regio <ime>`), **`npm run duell`**.
- web: **`npm run supabase:duell`** (`-- --trocken`, `-- --ohne-test`) – duel-pitanja u bazu; **`npm run supabase:erfolge`** (`-- --trocken`) – Erfolge, razine i polja liga u bazu + preračun; **`npm run supabase:sponsoren`** (`-- --trocken`, `-- --ohne-test`) – zakupi sponzora (`content/sponsoren.yaml`).
- Edge Function `fahrt`: deploy `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api
  --no-verify-jwt` iz `B_App`. Detalji akcija i naredbi: `B_App/CLAUDE.md`.

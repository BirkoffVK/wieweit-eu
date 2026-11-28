# 38 — Procjena spremnosti za prvi online test u zatvorenom krugu

> **Stanje:** procjena Claude, 27. 11. 2026 (14:30), na zahtjev Kresimira („koliko je app spremna za prvo testiranje online u strogo
> zatvorenom krugu testera“). Pretpostavke (dogovor 14:07): **dev Supabase projekt**, **poddomena**, 5–10 ukućana i prijatelja, Testmodus
> uključen za Kresimira. **Procjena je prijedlog, odluke su Kresimirove.**
> Što sam provjerio: kod (web, worker, Edge Function, admin), svih 63 migracija, dokumenti 35 / 36, stanje projekta. Pokrenuo sam samo
> dopuštene provjere: `tsc` (web ✓, worker ✓), `texte:pruefen` ✓ i **svih 59 migracija (bez 4 zeitplan) redom na praznoj bazi** u svom
> kontejneru ✓ (57 tablica, 269 funkcija, **sve tablice imaju RLS**, nijedna security-definer funkcija bez `search_path`).
> Igru u pregledniku nisam pokretao – točke „ručno“ niže mora provjeriti Kresimir.

## 1. Ocjena ukratko
**Žuto – ide, uz 5 blokada koje su posao od pola dana do dana** (SQL-ovi su izvršeni, 14:17). Temelj je zdrav: migracije prolaze od nule, prava u bazi su stroga
(gost smije čitati samo `daily_offers` i `spiele` te javne funkcije Reisen / Bahnhof / Erfolge), tajne nisu u kodu, Worker ne treba tajni
ključ. Ono što blokira nije kvaliteta koda nego **operativa**: plan dana je prekratak, domena još ne postoji, a pola današnjih sprintova
čeka SQL. Sve nakon toga (37-05 … 37-13, Partner, Mediadaten) je sadržaj za testere, ne uvjet za početak.

| Područje | Ocjena | Zašto |
|---|---|---|
| Baza (migracije, RLS, prava) | 🟢 | prolaze na praznoj bazi; RLS svugdje; anon samo javno |
| Igra (vožnja, Tagesbilanz, lige, Fahrgast) | 🟢 | Sprintovi 25–32 i 37 … 37-04 testirani |
| Duell | 🟡 | radi; samo 52 testna pitanja – testeri će brzo iscrpiti teme (to je poznato) |
| Prijava (e-pošta kod, Google) | 🟢 | oboje radi na test.wieweit.com s mobitela (27. 11. 16:49) |
| Plan dana (Bundesliga) | 🔴 | **20 dana, do 5. 12. 2026** – test bi stao za 8 dana |
| Domena i Worker | 🟢 | **test.wieweit.com → Worker wieweit, online 27. 11. 16:45** |
| Sprintovi 37-05 … 37-13 | 🟡 | izvedeni, nekoliko SQL-ova nije pokrenuto, netestirani – smiju ići u test „kakvi jesu“ |
| Testmodus | 🟡 | svi testeri vide testne gumbe i mogu birati dan – prihvatljivo samo u zatvorenom krugu |
| Abo / Paddle | 🟢 | sandbox; testeri mogu „kupiti“ bez novca; proba 7 dana radi |
| Admin | 🟢 | lokalno kod Kresimira; online tek za objavu (Cloudflare Access) |
| Sigurnost protiv zloupotrebe (Turnstile, rate limit) | 🟡 | nema – za 10 poznatih ljudi nije potrebno; obavezno prije javne objave |
| Pravni tekstovi, SEO | ⚪ | nebitno za zatvoreni krug; `INDEXIEREN=0` i `noindex` već drže tražilice vani |

## 2. Blokade – bez ovoga test ne može početi (redom)
1. ~~**Plan dana.**~~ **Riješeno 27. 11. 15:09 (dok. 39): Katalog uvezen, 60 dana, `supabase:tage` upisan.** `content/plan/de` ima 20 dana (zadnji 5. 12.). Regio lige imaju 22–35. Katalog od danas ima područja (37-10b), pa
   `npm run plan` (web/) sada uzima 1440 pitanja Kataloga – cilj: **najmanje 60 dana** Bundeslige, zatim `npm run plan:regio`,
   `npm run data`, pa **`npm run supabase:tage`** (dani u bazu). Pazi: dani koji su već odigrani se ne smiju mijenjati (skripta to čuva –
   provjeriti `-- --trocken`).
   **Dopuna 15:30 (dok. 39):** Katalog je bio sav `entwurf` (Gemini-Excel neuvezen) – plan bi dao 0 pitanja. Pripremljeno: uvoz
   `--freigabe`, `Neaktivno` van igre, `MAX_TAGE` 60. Redoslijed naredbi: `39_Inhalt_QA_Katalog.md`, odj. 5.
2. ~~SQL koji još nije pokrenut~~ – **riješeno (potvrda Kresimira 14:17: svi SQL-ovi do 37-13 izvršeni; dokumentacija je kasnila).**
   Ostaje samo `npm run data` ako nije bilo nakon 37-10b.
3. ~~**Build i Worker na poddomeni.**~~ **Riješeno 27. 11. 16:45** (Auth URL-ovi, Google test users, deploy, Custom Domain). `npm run build` (web/), `npm run deploy` (worker/) na npr. `test.wieweit.com` (Cloudflare: Worker →
   Custom Domain). `INDEXIEREN` ostaje `0`. Supabase Auth: **Site URL i Redirect URLs** dodati poddomenu (inače kod iz e-pošte i Google
   vraćaju na localhost). Google Cloud: Authorized redirect URI ostaje Supabase, ali **OAuth consent „Testing“** znači da se samo upisani
   testni računi smiju prijaviti Googleom – **upisati e-pošte testera** ili prebaciti na „In production“.
4. **Edge Function `fahrt`** – `npm run supabase:sync` (web/) pa deploy (naredba u CLAUDE.md); provjeriti da su secrets `WIEWEIT_TESTMODUS=1`
   i `WIEWEIT_CRON_SECRET` postavljeni, i da cron `wieweit-stuendlich` stvarno zove funkciju (Supabase → Logs).
5. ~~**E-pošta za prijavu kodom**~~ **Riješeno 27. 11. 16:49 (Android, mobilni podaci; i Google prijava radi).** (Scaleway TEM) – radi li s prave domene? Jedna probna prijava s mobitela izvan kućne mreže.
6. **Ručna provjera cijelog toka na poddomeni, s mobitela preko mobilnih podataka** (ne Wi-Fi): gost → vožnja → Tagesbilanz → prijava
   kodom → Fahrgast → Freundesliga s pozivnicom → duel udvoje. Tek nakon toga pozivati testere.

## 3. Preporučeno prije testa, ali ne blokira
- **Testmodus ostaje uključen** (odluka: tako Kresimir vidi gumbe; testerima objasniti da ih ne diraju). Alternativa za pola sata posla:
  testni gumbi i izbor dana samo kad je prijavljen admin (`is_admin()`) – **preporučujem**, jer „Tag zurücksetzen“ ili izbor budućeg dana
  u rukama ukućana kvari test. Isto za `?tag=N` (nalaz 37-13: otvara i buduće dane).
- **Testni podaci:** testni igrači `@testdaten.wieweit.invalid`, testni sponzor Musterfirma / Meta i 52 testna duel-pitanja ostaju u dev-u
  – u redu za zatvoreni krug, ali testerima reći da su pitanja probna („okvir, ne sadržaj“).
- **Ligen „Kresimir-Test“ i slične** – očistiti ili zadržati kao demo; Spitzname „Kresimir-Test“ djeluje neozbiljno prema testerima.
- **Trigger-funkcije (`fs_trg_*`, `journeys_start_werte` …) imaju zadano pravo izvođenja za `anon`.** PostgREST ih ne može pozvati
  (trigger-tip), pa nema rupe – ali za red: jedna migracija s `revoke execute … from public, anon` (prije javne objave).
- **Kratke upute testerima** (pola stranice, njemački): što je igra, jedna službena vožnja dnevno, kako prijaviti odgovor, kako poslati
  povratnu informaciju (WhatsApp grupa ili e-pošta), što je Testmodus i da ga ne diraju.
- **Dnevnik testa:** jedan dokument u koji Kresimir skuplja nalaze s datumom (kao kod Sprinta 21) – to postaje ulaz za Sprint 34.

## 4. Smije pričekati (nije uvjet za zatvoreni krug)
- Turnstile, email rate limit, čišćenje anonimnih profila, Supabase Pro, admin online, `INDEXIEREN=1`, pravni tekstovi, Web Analytics,
  novi produkcijski projekt, brisanje testnih podataka – sve iz popisa „Posao prije objave“ (36, odj. 4) vrijedi za **javnu** objavu.
- Partner / Mediadaten / PDF, proslava, Erfolge katalog v2, Statistik v2, favoriti – u testu „kakvi jesu“; nalazi idu u dnevnik.
- Avatari, Werber, „Partner werden“, logo partnera u „Alle Antworten“.

## 5. Što ne mogu procijeniti iz koda (ručno, Kresimir)
- Brzina na mobilnim podacima (prvi dolazak, učitavanje karte i 3D ikona).
- Ponašanje kod loše mreže usred vožnje (prekid, povratak – kod ima zaštitu, ali nije testirano online).
- Dva uređaja isti račun istog dana („other_device“ / „already_completed“ – kod postoji).
- Proslava Erfolga i prozori Fahrscheina (Frühzug 05:00 …) u stvarnom vremenu.
- Google prijava s mobitela na pravoj domeni (25-0, odj. 8.1).

## 6. Prijedlog redoslijeda (2–3 dana Kresimirova posla)
1. SQL (blokada 2) → `npm run plan`, `plan:regio`, `data`, `supabase:tage` (blokada 1) → kratki lokalni pogled da igra radi s novim danima.
2. Odluka: Testmodus samo za admina (odj. 3, prva točka) – ako da, Claude to ugradi (pola sata, bez SQL-a).
3. Poddomena + Worker deploy + Auth Redirect URLs + Google testni računi (blokada 3) → Edge Function (4) → e-pošta (5).
4. Ručni prolaz s mobitela (6) → upute testerima → pozivnice.
5. Test 2–3 tjedna, dnevnik nalaza → Sprint 34 (završna korekcija) → odluka „ide / ne ide“ → Sprint 35 / 36 (produkcijski projekt).

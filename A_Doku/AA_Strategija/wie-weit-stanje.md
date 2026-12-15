# Wie weit? – stanje projekta (28. 11. 2026 – online zatvoreni test na test.wieweit.com; 37 … 40 gotovi i u `Done/`)

Projektna mapa: `C:\B_U_26\wieweit-eu` (A_Doku = dokumentacija, B_App = sadržaj i igra). Glavni dokument:
`A_Doku/AA_Strategija/wie-weit-projekt-sazetak.md`. Pravila za rad: `B_App/CLAUDE.md`. Web stranica studija:
`C:\B_U_26\website` (aktivna: `dabrory-games-web/`).
Sažetak je 23. 11. napisan iznova (načela projekta, igra danas, zarada, prijava, put do objave); verzija od 16. 11. je u
`A_Doku/AA_Strategija/arhive/wie-weit-projekt-sazetak_2026-11-16.md`.
Ovo stanje postoji dvaput: u projektu (`claude/wieweit-stanje.md`) i na disku (`A_Doku/AA_Strategija/wie-weit-stanje.md`)
– sadržaj je isti. Prethodna verzija (20. 11.): `A_Doku/AA_Strategija/arhive/wie-weit-stanje_2026-11-20.md`.
**Sprintovi: `A_Doku/AC_Sprint/`** – u korijenu sprintovi koji slijede (**43–51**, nova numeracija 28. 11.) i dokumenti zatvorenog testa (41 testni plan, 42 dnevnik), gotovi u `Done/` (od 28. 11. i 37 … 37-13, 38, 39, 39b, 40), neizvršeni nacrti u `Arhive-Not-Done/`,
zlatna pravila i prompti za duel-pitanja u `KORIJEN-Sprint-21/`; tablica stanja u `README.md`, završeni sprintovi i stari planovi u `Done/`
(u projektu `claude/wieweit-sljedeci-sprintovi.md`). Odluke se donose zajedno s Kresimirom („odluka Kresimira, datum“);
prijedlog Claude nije odluka.

## Ukratko – gdje smo
- **29. 11. 2026 – Sprint 44 (višejezičnost – temelj): kod gotov** (44-01 … 44-07, 44-08a, 44-09; Claude Code). SQL izveden do 44-06, **44-09 čeka SQL**
  (`20261129120000_sprint44_09_erfolg_texte.sql`, pa build + deploy). Igra na `/de/` (`/` → zapamćena igra / jezik preglednika), profil s jezikom sučelja i do 3 igre,
  admin s jezikom i igrom, skripte i sadržaj po igri (`spielPfade`, id nove igre `kat_<igra>_e01_…`), Erfolgi po jeziku u bazi. **Odluke Kresimira 29. 11.:**
  tekstovi editora → Sprint 46; **editor ide na web** (ne ovisi o PC-u) i **pitanja dobivaju poseban git** (Sprint 46). Testovi 44 idu s 41/42 na kraju izmjena.
  Sljedeće: **Sprint 45** (admin aplikacija). Detalji: `AC_Sprint/Done/44_Sprint_Visejezicnost_temelj.md` („Stanje provedbe“, „Sprint 44 – zaključak“).
- **28. 11. 2026 (večer) – Sprint 44 (višejezičnost – temelj) u tijeku, Claude Code; kraj dana – nastavak sljedeći put s 44-04.**
  Odluke Kresimira 28. 11.: O1–O5 „sve po prijedlogu“, Elo po igri (O6), **manji podsprintovi 44-01 … 44-09** (SQL nakon svakog), brojila igrača
  po zoni igrača, funkcije duela po igri u Sprintu 47 (stupci već sada); **41/42 (test, dnevnik) čekaju kraj svih izmjena; 43 (Apple) čeka Appleovo
  odobrenje (~48 h); admin ostaje lokalno do kraja Sprinta 45.**
  Gotovo: **44-01** naziv „WieWeit? – Quiz“, jezik sučelja ≠ jezik igre (paketi po odabiru, kolačić `wieweit_ui` za Worker, admin `?sprache=`),
  pseudo-jezik `xx` u Testmodusu – build + deploy, testirano (PWA na Androidu pita „Review app name update“ – potvrditi) · **44-02** poruke iz baze kao
  kodovi (`db.*`, migracija `20261128100000_…`) – SQL izveden · **44-03a/b** zona i igra iz tablice `spiele` (`standard_spiel()`, `spiel_zone()` …,
  nijedna funkcija više bez upisanog `Europe/Berlin`), stupac igre u duelima (migracije `20261128110000_…`, `…110100_…`) – SQL izveden, provjera OK.
  **Sljedeće: 44-04** adrese `/de/`, `/` po jeziku preglednika, poddomene u Workeru, manifest (Kresimir: `/de/` u Supabase Redirect URLs).
  Detalji i testne liste: `AC_Sprint/Done/44_Sprint_Visejezicnost_temelj.md`, „Stanje provedbe“. Testovi 44-02/44-03 – na kraju, uz 41/42.
- **28. 11. 2026 (19:30–19:57) – Supabase Pro i `auth.wieweit.com` – pomaknuto naprijed iz 50/51 (odluka Kresimira 19:25):**
  organizacija `dabrory.games` na **Pro** (25 $ + 19 % PDV = 29,75 $/mj, spend cap uključen; dnevne kopije 7 dana, bez pauziranja);
  dodatak **Custom Domain `auth.wieweit.com`** na `wieweit-dev` (10 $/mj) – Cloudflare: CNAME `auth` → `fjbgvvpywfjjprdkdnxv.supabase.co`
  (DNS only) + TXT `_acme-challenge.auth`; Google OAuth klijent ima obje povratne adrese (`…supabase.co/auth/v1/callback` i
  `https://auth.wieweit.com/auth/v1/callback`). **Test Kresimira 19:57–20:00: Google pokazuje „Sign in to wieweit.com“, prijava Googleom i kodom radi.**
  **Compute Nano → Micro napravljeno (20:00).** Igra, Worker, admin i skripte na `https://auth.wieweit.com` umjesto `…supabase.co` –
  podsprint **43-01 ✅ gotov 20:16** (`AC_Sprint/Done/43-01_Sprint_Supabase_adresa_auth.md`): igra, Worker, admin i skripte na
  `https://auth.wieweit.com`, build + deploy, prijava Googleom radi; pri prelasku na novi projekt mijenja se samo CNAME (+ pg_cron adresa
  i Paddle webhook – Sprint 51). Google verifikacija brenda (naziv/logo) i dalje Sprint 50 – treba početnu stranicu + Datenschutz na wieweit.com.
- **28. 11. 2026 (19:18) – Apple Developer Program plaćen** (pojedinac, račun `nova.rjesenja@gmail.com`, 98,99 €/god, obnova 28. 11. 2027);
  čeka aktivaciju članstva → Sprint 43 (`AC_Sprint/ZZ_kasnije/43_Sprint_Prijava_Apple.md`).
- **28. 11. 2026 (popodne) – odluke Kresimira i nova numeracija:** **svi nedovršeni sprintovi prenumerirani po novom redoslijedu**
  (podsprintovi s jedinstvenim brojem; **sve izvodi Claude Code u VS Codeu**): **43** Apple (prije 25-0 dio B; 25-0 → `Done/`) · **44** višejezičnost –
  temelj (jezik sučelja odvojen od igre od korijena – igra, admin, editor; `/de/`, poddomene kao preusmjeravanje, pseudo-jezik `xx`, poruke iz baze
  kao kodovi, zona iz igre, skripte po igri) · **45** admin aplikacija (**4 grupe Heute · Inhalte · Spieler · Betrieb**, iste na mobitelu i računalu,
  isti izgled kao igra, **uputa za korištenje**; 45-01 osnova · 45-02 Spieler/Bestand/System/dnevnik · 45-03 uloge; makete prije gradnje) ·
  **46** editor aplikacija (Katalog, Duell, Weiche; jezici; **poseban besplatni git za sadržaj** kad dođe na red) · **47** Weiche (prije 43) ·
  **48** test s ljudima (prije 33) · **49** završna UX (34) · **50** SEO/privatnost + Google verifikacija, `auth.wieweit.com` (35) ·
  **51** lansiranje + Supabase Pro (36). Admin: u prvoj fazi samo Kresimir, prvenstveno računalo, mobitel kao igra; mjerilo – usable bez objašnjavanja.
- **28. 11. 2026 (09:00–10:40) – odluke Kresimira (razgovor, ništa izvedeno):**
  **Sprint „Weiche“ (od popodneva 28. 11. = Sprint 47)** (duel točno/netočno, 90 s, −5 s za grešku; zajednički početak oba duela: protivnik → 3 od 9 područja → skretnica
  Klassisch ◀ ▶ Weiche; 9 područja i za klasični duel, 5 pitanja po području; uvijek asinkrono – po rundama ukinuto) – `AC_Sprint/Done/Sprint-85/47_Sprint_Weiche_Duell.md`.
  **Strateške odluke** – `AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md` (projekt `claude/wieweit-odluke-2026-11-28.md`):
  naziv **„WieWeit? – Quiz“** svugdje; **bez novih domena** – jezici na putanjama (`/de/`, `/hr/`, `/en/`), lokalizirane poddomene samo kao
  preusmjeravanje (wieweit.wieweit.com, kakodaleko.wieweit.com, howfar.wieweit.com …); **do 3 jezika besplatno**, Bahnpunkte/Stufe zbroj;
  **Abo 3,99 / 29,99 za sve jezike**; **obiteljski Abo 7,99 / 59,99 za do 4 računa** (i prijatelji, svatko svoje Fahrscheine, preuzimanje plaćanja);
  prijava **e-pošta + Google + Apple** (Apple Developer kao pojedinac – Kresimir upisuje uskoro, izvedba Sprint 43); Google verifikacija u Sprint 50
  (`auth.wieweit.com` i **Supabase Pro** – od 28. 11. navečer već aktivni, vidi gore); **samo PWA, bez iOS/Android aplikacija i bez ikakvih obavijesti na uređajima**.
  **Novi način rada:** Claude u projektu piše sprintove i vodi stanje, kod izvodi **Claude Code u VS Codeu (Opus 5.5, high)**.
- **28. 11. 2026 (jutro) – stanje (Kresimir):** igra je online na **`https://test.wieweit.com`** (zatvoreni test). **Problem dva CSS-a riješen
  27. 11.:** zaglavlje, navigacija, čipovi i vozila igre i Workera generiraju se iz jednog izvora `web/app/kopf.css` (37-11c/d; Worker ga
  kopira pri deployu). **Duel-pitanja:** generiranje teče – Kresimir je 27. 11. napravio 5 grupa, 28. 11. u radu je **grupa 09**; u dev bazi
  9.604 (grupe 01–05, stanje 27. 11.). **Pospremljena mapa sprintova:** 37, 37a, 37-01 … 37-13, 38, 39, 39b i 40 premješteni u
  `AC_Sprint/Done/` (izvedeni, svi SQL-ovi i deploy gotovi); preostale točke njihovih testnih lista provjeravaju se kroz
  `41_Testplan_Zatvoreni_test.md`, nalazi u `42_Dnevnik_testa.md` (ulaz za Sprint 34). U korijenu `AC_Sprint/` otvoreno: 25-0 dio B (Apple),
  33–36, 41, 42. Kopije prije izmjene: `AC_Sprint/_tmp/vor_2026-11-28/`. Otvoreni nalaz iz dnevnika: 🔴 2.2 dan 12 – provjeriti nakon
  ponovnog `supabase:tage`.
- **27. 11. 2026 (08:00) – stvarno stanje (potvrda Kresimira):** **sve migracije do `20261127150000_sprint37_09_partner.sql` izvršene**;
  deploy `fahrt` i `npm run supabase:duell` iz Sprintova 25–32 napravljeni. **Duel-pitanja:** od 27. 11. 16:24 u dev bazi **9.604** (grupe 01–05, Hydrogen → skripta 2 → `npm run duell`), ostale grupe slijede (cilj ≈ 65–80.000).
  **Otvoreni testovi Kresimira:** 37-05 (ostatak), 37-06 (ostatak), 37-07 katalog v2 i Andenken te red liga na Heute (odj. 7),
  37-08 proslava, 3D ikone vozila i `/de/erfolge/` (Worker), 37-09 PDF/CSV, Mediadaten, standardni TKP i vozila ispod karte.
  Liste su u dokumentima sprintova (odjeljci „Za Kresimira“ / „Što testirati“).
- **27. 11. 2026 (08:10): naslovnica** – vozila iznad karte, karta niža, uklonjen prazan prostor desno (red liga se rastezao) –
  `AC_Sprint/Done/37-09_…`, odj. 11. Daljnje uređenje naslovnice: 37-11 (niže).
- **27. 11. 2026 (08:40): proslava** – testni gumb „Feier testen“ (Fahrgast, Testmodus); „+ N weitere“ otvara **drugi dijalog** s popisom
  novih Erfolga (37-08b). **Za Kresimira:** SQL `20261127160000_sprint37_08b_proslava_liste.sql`, test (`AC_Sprint/Done/37-08_…`, odj. 8).
- **27. 11. 2026 (08:55) – odluka Kresimira o testu:** testne liste do kraja tek kad igra bude online, prije lansiranja, s ukućanima
  (puno toga moraju provjeriti drugi korisnici); do tada „vjerujemo da je u redu“.
- **27. 11. 2026 (09:00): 37-10 Statistik igrača** – jedna stranica s odjeljcima (pločice u Fahrgastu dodirljive), sve lige zajedno + čipovi;
  Gast ništa, Konto pločice + Wissen ukratko + gumb Abo / „7 Tage gratis“, Abo i proba sve. **Potvrđeno 09:06 i izvedeno** –
  **Za Kresimira:** SQL `20261127170000_sprint37_10_statistik.sql`, test (`AC_Sprint/Done/37-10_Sprint_Statistik_Spieler.md`, odj. 9).
- **Pojašnjenje Kresimira 27. 11. (09:06):** „Abo se ne reklamira“ (24. 11.) znači **bez iznenadnih skočnih prozora s Aboom** – Abo nudimo
  („mi živimo od Aboa“), npr. gumb na zaključanom sadržaju.
- **27. 11. 2026 (10:15): 37-10b** – statistika po **9 područja u dva stupnja** (Duell → Statistik i Statistik → Wissen; dodir otvara teme /
  grupe Kataloga). **Raspored Kataloga (odluka Kresimira 09:59): 24 grupe → 8 područja, 3 po području** (`content/katalog/e01/gruppen.yaml`,
  editor „Područja“); nazivi **„Essen & Zuhause“**, **„Sport & Freizeit“**. **Nalaz:** dosad su sva pitanja Kataloga bila bez područja, pa ih
  plan nije uzimao – u igri su bila samo testna pitanja. Pitanja u bazi su sva testna – kvaliteta se ne ocjenjuje dok ne budu gotova; sada
  se priprema okvir, i sve što se radi s pitanjima mora biti i u editoru (Kresimir 09:59). **Za Kresimira:** `npm run data`, SQL 37-10, test
  (`AC_Sprint/Done/37-10_…`, odj. 10).
- **27. 11. 2026 (11:05): 37-11 naslovnica** (odluke Kresimira 10:52, po uzoru na načelo Doklea, ne izgled): jedan stupac i na računalu
  („čisto i jednako svugdje“), **karta tek nakon izbora polazišta** (mala), **vozila 2 × 4 velika s nazivom i km**. Bez migracije –
  test (`AC_Sprint/Done/37-11_Sprint_Naslovnica.md`, odj. 4). **11:10 – 37-11b:** na mobitelu sve niže (zaglavlje kartice u jednom retku,
  gumbi kolodvora 44 px, manja karta i vozila) – test odj. 5. **37-11c:** isti kompaktni izgled i na računalu – test odj. 6.
  **11:25 – Fahrgast kompakt:** Erfolge vlastita kartica uz Bahnpunkte, „Fahrten +1“ u retku Fahrscheina, lige u jednom retku (računalo),
  niža statistika i kartice – test odj. 7.
- **27. 11. 2026 (12:05): 37-12 – dokument** (odluke Kresimira 11:57 nakon usporedbe sa statistikom Doklea – samo ideje): Statistik v2,
  „moje prijave odgovora“, kartica Aboa u Fahrgastu; bez vlastitih naziva vozila; avatari otvoreni. **Potvrđeno 12:03 i izvedeno** – **Za Kresimira:** SQL `20261127180000_sprint37_12_statistik_v2.sql`, test
  (`AC_Sprint/Done/37-12_…`, odj. 10). Napomena: ponovnu vožnju „nur zum Spaß“ igrač zasad ne može pokrenuti (samo Testmodus) – kasnije.
  Također 11:40: poveznica „Deine Statistik ›“ na kraju Tagesbilanza; Duell-statistika na stranici Statistik (37-10c).
  **12:40 – 37-12b** (odluka 12:23, „svih 8“): najbolja vožnja → Fahrtenbuch, zadnjih 14 dana vs. prosjek, 24 sata, Raketen, datum uz
  rekorde, „vom Max.“ / „richtig“ po području, falsch / ohne Eingabe / priznate prijave, „x % gleich“ u Fahrtenbuchu. **Za Kresimira:**
  SQL `20261127190000_sprint37_12b_statistik.sql` (12:40 dopunjena – stupci u %, još jednom Run), test (`AC_Sprint/Done/37-12_…`, odj. 11).
- **27. 11. 2026 (12:55): 37-13 ponovna vožnja i favoriti** (odluka 12:35): „Nochmal fahren – nur zum Spaß“ na kraju Tagesbilanza,
  „Diesen Tag fahren“ u Fahrtenbuchu (jučer za sve, stariji dani uz Abo; i propušteni dani), favoriti dana (★, na serveru). **Tjedni izazov ne**
  („mi imamo duele“); avatari kasnije. **Za Kresimira:** SQL `20261127200000_sprint37_13_favoriten.sql`, test (`AC_Sprint/Done/37-13_…`, odj. 4).
  Nalaz: `?tag=N` otvara i buduće dane – zatvoriti prije objave (Sprint 51, prije 36).
- **27. 11. 2026 (14:17) – potvrda Kresimira: SVI SQL-ovi do `20261127200000_sprint37_13_favoriten.sql` izvršeni** (ranije „Za Kresimira: SQL …“
  zastarjelo); osnovne funkcije provjerene, otvoreno još nekoliko duela. Pitanja: ~1400 za Wie weit? spremno, prolazi QA → ~1000+ (≈ 45 dana);
  duel-pitanja ~40.000 u izradi.
- **27. 11. 2026 (16:45) – PRVI PUT ONLINE: `https://test.wieweit.com`** (zatvoreni test, `INDEXIEREN=0`). Korak po korak s Kresimirom:
  Supabase Auth Site URL + Redirect `https://test.wieweit.com/**`; Google OAuth ostaje „Testing“ sa 6 test users; `npm run build` →
  `npm run deploy` (wrangler login: prvi pokušaj `request_forbidden` – riješeno s `npx wrangler login` u jednoj kartici) →
  Worker `wieweit` (`wieweit.nova-rjesenja.workers.dev`) → Domains → Custom domain `test.wieweit.com` (Production). Naslovnica radi,
  Tag 12 iz baze. **16:49 – na Androidu rade prijava Googleom (nalaz 25-0 zatvoren) i prijava kodom (e-pošta s prave domene); PWA se sama ponudila za instalaciju.** **17:28 – prvi online nalaz (Android, Freunde → odgovori člana): redak se širio preko kartice – `.lt-frage` kao grid-dijete bez `min-width: 0`; popravljeno, build + deploy, radi.** **39b – Testmodus na Androidu isključen (spremljena sesija): `bin_tester()` čitao zastarjele claimove JWT-a, igra pamtila prvi `false` po korisniku → `bin_tester` iz `auth.users` (migracija `…230000_sprint39b_bin_tester.sql`), provjera po access tokenu (`lib/server.ts`); SQL + deploy ✓, telefon prepoznaje testera (provjereno preko USB-a). Redak „Test: 15 … 175“ na mobitelu skrivao je CSS uz otvorenu tipkovnicu (`.seite.tippt .test-zeile`) – maknuto; build + deploy ✓, **potvrđeno na Androidu (Chrome, 18:2x): „Test: 15 … 175“ vidljiv uz otvorenu tipkovnicu.** **Sprint 40 – automatsko osvježavanje na novu verziju (`version.json`, tiho, samo kad ništa nije u tijeku; bez service workera): potvrđen i izveden, čeka build + deploy i test.** Stari dani 1–11 u Freunde/Fahrtenbuchu pokazuju kriva pitanja (lokalni plan ≠ baza) – Kresimir: „to je sve testing“, ne dira se. **17:50–18:37:** Testmodus na mobitelu – pravi uzrok CSS koji je skrivao testni redak + stari build (redoslijed build→deploy); riješeno u Claude Code, **Sprint 40: igra svakih 15 min tiho provjerava novu verziju i sama se osvježi.** Dan 12 u bazi bio stari plan (imao vožnje) → testne vožnje maknute, `supabase:tage` ponovljen. **18:38 – Worker navigacija (Reisen/Bahnhof/Erfolge) dobila iste SVG ikone i raspored kao igra** (`_tmp/duell_qa/patch_worker_navi.py`). Dokumenti: `41_Testplan_Zatvoreni_test.md` (≈120 koraka s očekivanim rezultatom, za ispis), `42_Dnevnik_testa.md`.
- **27. 11. 2026 (15:30): 39 – QA sadržaja Kataloga** (odluka 14:31: Gemini „Spremno“ = QA, Kresimir ne pregledava): Gemini-Excel
  (25. 11., 1440 pitanja, 86 tis. odgovora Aktivno/Neaktivno) **još nije uvezen** – YAML od 20. 11., svi `entwurf` → plan bi dao 0 pitanja.
  Claude: formalna provjera (0 grešaka u šiframa/duplikatima, 184 sudara aliasa), pročitao svih 1440 pitanja i 1644 `Neaktivno`
  (2 ispravke u Excelu: 18.02.01 preformulirano, 17.06.08 → Prüfen). Ugrađeno: `Neaktivno` ne ulazi u igru (`katalog.mjs`), uvoz
  `--freigabe` (Spremno → bereit + freigabe, kratki popisi kurzliste/komplett, sudari aliasa riješeni), `MAX_TAGE` 60. Suhi prolaz:
  1439 → bereit. **Za Kresimira: `npm run import -- --freigabe` → `pruefen` → `plan -- --ueberschreiben` → `data` → `supabase:tage`**
  (dokument `AC_Sprint/Done/39_…`, odj. 5). Blokada 1 iz dok. 38 time je pripremljena. **15:15–16:00 – Testmodus samo za testere (odluka 15:13):** popis do 5 e-mail adresa u Admin → Einstellungen, `bin_tester`/`ist_tester`, igra i Edge Function po računu, `?tag=N` u budućnost samo testeri. **Izvršeno (Kresimir 15:29): SQL 39 + deploy `fahrt`.** Test odj. 8 u dok. 39 otvoren. **16:00 – duel-pitanja (Hydrogen) grupe 01–06 pregledane:** ≈ 17.000 jedinstvenih, kvaliteta upotrebljiva; skripta `2_sastavi_i_provjeri_excel.py` sad trpi greške lijepljenja i sumnjive retke označava `unsicher` (dok. 39, odj. 6a). Projekcija 24 grupe ≈ 65–80.000. **16:24 – u dev bazi 9.604 duel-pitanja (grupe 01–05)**; popravci: paket = ime datoteke (`duell.mjs`), uvoz u obrocima (migracija `…220000_sprint39_duell_laden.sql`, SQL izvršen). Duell V2 sada nudi prave teme 01–05. **14:50 – prvi prolaz:** 2 „doppelt“ (Das Universum, Die drei !!!) → Neaktivno u Excelu; plan stao na danu 45 (središnje stanice bez partnera na 450 km) → ispravak izbora u `plan.mjs`; 54 dana zbog pravila kurzliste → **ublaženo (odluka 15:06: kratka lista ako je ima)** → 60 dana. **15:09 – gotovo: Katalog uvezen (1439 bereit), plan 60 dana, `supabase:tage` upisan – blokada 1 (dok. 38) riješena.**
- **27. 11. 2026 (14:30): 38 – procjena spremnosti za zatvoreni online test** (dev projekt, poddomena, 5–10 testera; odluka 14:07:
  dvije baze tek prije javne objave). **Žuto – ide uz 6 blokada:** plan Bundeslige samo do 5. 12. (`npm run plan` → ≥ 60 dana, `supabase:tage`),
  (SQL-ovi izvršeni 14:17, **plan dana riješen 15:09 – dok. 39**), poddomena + Worker + Auth Redirect URLs + Google testni računi, deploy `fahrt`,
  e-pošta s prave domene, ručni prolaz s mobilnih podataka. Migracije prolaze na praznoj bazi, RLS svugdje. Preporuka: Testmodus samo za
  admina. Dokument `AC_Sprint/Done/38_…`.
- **26. 11. 2026 (20:30): 37-09 Partner izveden** – vozila se prodaju po tjednima iz admina „Partner“ (raspored, zakup, logo u Supabase
  Storage, tjedna cijena / TKP / jamstvo), prodano vozilo u igri pokazuje logo partnera, 8 vozila ispod karte na početnoj, prikazi u vožnji
  i na naslovnici (mobil/desktop, sat), doseg, dan −2 zaključan, PDF/CSV za partnera, osnova za račun i Mediadaten. Također: vozila u
  odgovorima kao 3D ikone (veće). **SQL izvršen, admin i logo u igri rade (test 20:13).** Sutra: PDF/CSV, Mediadaten, proslava (37-08).
- **26. 11. 2026 (19:30): 37-08 izveden** – proslava novog Erfolga (najviše jedna dnevno: najviša nova razina + „weitere“, konfeti,
  fanfara, Teilen / Weiter) i javna stranica Erfolga `/de/erfolge/` (Worker, katalog + % igrača, bez podataka o igraču). Također:
  izbor lige s zaglavlja na Heute (red tipki današnjih liga), natpis lige na kartama Freundeslige; čipovi Regio u Freundeslizi rade
  (migracija 37-02 liga_regio bila je nepokrenuta). **Kresimir (SQL izvršen, test otvoren):** SQL `20261127140000_sprint37_08_proslava_erfolge_seite.sql`, test
  (`AC_Sprint/Done/37-08_…`, odj. 4).
- **26. 11. 2026 (18:40): 37-07b** – zbirka **Andenken** broji zbroj svih događaja svojih stavki (svaka ponoćna vožnja, svaki remi …;
  jednokratni koraci jednom), razine 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000 (simulacija: ~7 / 70 / 270 nakon 10 d / 3 mj / 1 g).
  **Kresimir (SQL izvršen, test otvoren):** SQL `20261127130000_sprint37_07b_andenken_zaehlen.sql` (nakon 37-07), admin → „Alle neu berechnen“, test (37-07, odj. 6).
- **26. 11. 2026 (18:20): 37-06 radi** (SQL + 37-06b preračun u obrocima; stranica Erfolge testirana). **37-07 katalog v2 izveden:** svaki
  Erfolg točno 8 razina, 15 Erfolga + zbirka **Andenken** (22 stavke: jednokratni koraci + 11 tajnih), pragovi iz simulacije prosječnog
  igrača (13 % nakon 10 dana, 41 % nakon 3 mjeseca, 67 % nakon godinu). **Kresimir (SQL izvršen, test otvoren):** SQL `20261127120000_sprint37_07_katalog.sql`,
  admin → „Alle neu berechnen“, test (`AC_Sprint/Done/37-07_…`, odj. 4). Slijedi: proslava (najviše 1 dnevno) i javna stranica `/erfolge/`.
- **26. 11. 2026 (večer): 37-06 izveden** (Claude, nakon dogovora): Erfolge kao obitelji s do 8 razina (Holz … Diamant), boja
  skupine + ikona + rub; zajedno za sve lige (Karte po ligi); razina igrača „Stufe“ + broj (vozila samo za odgovore); Guthaben i
  zamjena 200 → 1 Fahrschein / 500 → 1 Gruppenfahrschein; Bahnpunkte za grupni izazov; zarada Bahnpunkte prepolovljena; admin
  **Erfolge** (sve brojke i tekstovi u bazi, „Alle neu berechnen“); **vizualni identitet iz Blendera** (`A_Doku/AB_Art/blender/`:
  42 Erfolga, 8 rubova, 8 vozila, 12 ostalih, 3D logo, nova ikona aplikacije); navigacija ostaje SVG, logo u zaglavlju veći.
  **Kresimir (SQL izvršen, test otvoren):** SQL `20261127100000_sprint37_06_erfolge.sql`, zatim admin → Erfolge → „Alle neu berechnen“, test (lista u
  `AC_Sprint/Done/37-06_…`, odj. 5).
- **26. 11. 2026:** Sprint 37 (tekstovi iz koda), 37-01 (Duell-statistika), 37-02 (Freunde: karta, statistika) i 37-03 (kartica
  igrača) **testirani**; sve migracije do 37-04b izvršene. **37-04 / 37-04b Fahrscheine testirani (26. 11.).** **37-05 izveden** (Claude, isti
  dan, nakon dogovora): Gruppenfahrscheine i grupni izazov u Freundeslizi (kartica „Gruppe“, 1 karta = do 5 protivnika, bez povrata,
  bez Elo, 2 teme × 5 pitanja), prozori Frühzug 05:00–05:09 (×3) / Pendlerzug 07:01–07:13 (×2) / Mittagszug / Feierabendzug (+1 grupna),
  nova besplatna dodjela (osnova +1, zaliha 10 / 5), Abo 300 + 60 od dana pretplate, paket 2000 + 600, proba 7 dana (pregledi kao Abo,
  inače Konto), zona iz IP-a (Worker `/api/zone`), admin **Einstellungen** i pregled karata. **SQL 37-05 izvršen (26. 11.)**, test (lista u `AC_Sprint/Done/37-05_…`, odj. 9). Nakon toga Sprint 33.
- **24. 11. 2026: Sprintovi 25–32 ugrađeni** (Claude, u jednom danu, uz odluke Kresimira prije svakog sprinta – dokumenti
  `AC_Sprint/25…32_*.md`, odjeljci „Odluke Kresimira 24. 11.“, „Što je ugrađeno“ i testna lista; u projektu
  `claude/25…31_Sprint_odluke_Kresimira.md`). **Kresimir testira sve zajedno na kraju** (odluka 24. 11.). Igra nije pokretana;
  `tsc` (web, worker) prolazi; sve migracije izvedene redom na lokalnom Postgresu 16 u Claudeovu kontejneru.
- **(✅ sve izvršeno – potvrda Kresimira 27. 11.)** Za Kresimira prije testa – SQL Editor, redom: `20261124120000_sprint28_vergleich.sql` · `20261124130000_sprint28_duell_link.sql` ·
  `20261124140000_sprint29_gast_name.sql` · `20261124150000_sprint30_duell_v2.sql`; zatim **deploy `fahrt`** (iz `B_App`; prije toga
  `npm run supabase:sync` u `web/` – `erkennen.ts`, `fahrt.ts`, `_shared/fahrgast.ts`) i **`npm run supabase:duell`** (teme duela).
- **Najvažnije promjene:** pad pri promjeni lige (O1) i Bahnpunkte/usporedba odmah nakon vožnje (C1/C2) ispravljeni; tekst u igri
  skraćen po pravilu 1.7 (stroži prolaz); Regio „kostenlos mit Konto“, Abo samo za pretplatnike, bez „Zum Abo“; gumb za dalje fiksno
  na mobitelu, tipkanje od prve sekunde (5 s + 30 s); uvod u 3 koraka; **km² samo u detaljima**, zaglavlje tijekom vožnje bez
  rezultata, na karti km do cilja; rijetkost odgovora riječju; Tagesbilanz: Teilen + tri sljedeća koraka; usporedba od 10 vožnji +
  vlastiti prosjek; **izazov prijatelju poveznicom** (`?duell=KOD`); ikona i slika za dijeljenje, manifest; **Duell u navigaciji**
  (umjesto Karte), tipka „natrag“ radi, Fahrgast preslagan (Erfolge prvi, Konto na dnu); zadano ime **„Gast-123456“**; **Duell V2**
  (jedan gumb, po rundama kad su oba online, 24 teme Kataloga); temelj izgleda (5 veličina slova, uloge boja), vlastite dvobojne
  ikone, kontrast i 44 px; tražilica kolodvora, Paddle u novoj kartici, „Doch behalten“.
- **Sljedeće (28. 11., nova numeracija):** zatvoreni test (41/42) uz 43 → 44 → 45 → 46 → 47 → 48 … 51. (Stari tekst:) zatvoreni test na test.wieweit.com (41/42; 37 … 40 u `Done/`) → **Sprint 33** (test s ljudima i njemački tekstovi – vodi Kresimir; Claude priprema list) →
  34 (završna korekcija, „ide / ne ide“) → 35 / 36 (prvi put online). Prije 35 odluka o pretplati (F3).

- **Nova numeracija i mape (odluka Kresimira 23. 11., 17:52):** sprintovi koji slijede su **25–36** – 25 greške i tekstovi · 26 mobitel ·
  27 prvi dolazak · 28 Tagesbilanz · 29 navigacija i struktura · 30 Duell V2 · 31 pristupačnost i izgled · 32 Reisen / Bahnhöfe i ostatak ·
  33 test s ljudima i njemački tekstovi (prije „21b“) · 34 završna UX korekcija i odluka „ide / ne ide“ (novo) · 35 SEO, privatnost, operativa
  (prije 07) · 36 migracija, QA, lansiranje (prije 08). Novi dokumenti spajaju Claudeovu procjenu, **ChatGPT-ovu reviziju** (pročitana 23. 11.;
  njezine dopune su u dokumentima kao prijedlozi) i odluke Kresimira. **Sprintovi 20, 22, 23 i 24 uzeti su kao istestirani** – napomene
  „čeka test“ niže su time zastarjele. U starijim dijelovima ovog dokumenta brojevi 29–31, 21b, 07 i 08 su stari.
- **Odluke Kresimira 23. 11. (18:11) – načela projekta:** prvo mobitel · pravilo 1.7 (svaka riječ mora zaslužiti mjesto) · Duell kao drugi
  stup igre · „ako smo besplatni, onda smo besplatni“ (zarada od sponzora na vozilima) · put do objave 25 → 36 s testom s ljudima i odlukom
  „ide / ne ide“ · pristupačnost kao dio izrade. Sve je u novom sažetku, odjeljak 1.
- **Prijava (odluka Kresimira 23. 11., 18:11):** uz e-poštu s kodom dolazi i prijava **Googleom i Appleom** („to je danas standard“) – zamjenjuje
  „bez Googlea i Applea“ od 17. 11. **Dodatak 25-0** (`AC_Sprint/25-0_Sprint_Prijava_Google_Apple.md`, odluka 18:30): Google odmah, prije Sprinta 25 – **ugrađen 23. 11.** (Google Cloud projekt „Wie weit“ na računu dabrory.games@gmail.com, stanje „Testing“; Supabase: Google-davatelj, „Allow manual linking“, Redirect URLs), **na računalu radi (test Kresimira 23. 11.)**; na mobitelu u kućnoj mreži povratak s Googlea završi na `localhost` – odluka: provjeriti na pravoj domeni (Sprint 36; dokument, odj. 8.1); ostale točke testne liste otvorene; Apple kad bude plaćen račun, prije Sprinta 33; bez prenumeriranja. Apple traži plaćeni Apple Developer račun i tajni ključ koji se obnavlja
  svakih 6 mjeseci; Google ne radi u preglednicima unutar aplikacija (Instagram, TikTok), pa e-pošta ostaje; Facebook nije odlučen (traži provjeru tvrtke kod Mete).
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
- **Sprint 21 – procjena UI/UX gotova (23. 11., tri kruga)**: mapa `A_Doku/AC_Sprint/Arhive-Not-Done/Sprint21 - prva kontrola/`
  (README, izvještaj, odluke, pravilo za tekst, sprint-dokumenti 25–31, 37 snimaka). 87 nalaza; **jedan težine 4: igra se
  ruši pri povratku iz Regio lige u Bundesligu (O1, prvo u Sprintu 25)**; prema zlatnim pravilima 🟢 4 · 🟡 15 · 🔴 6.
  Sprint 25 čeka Kresimirov znak. Iz prvog kruga: Najvažnije: nema uvoda za novog igrača; nakon vožnje se ne vide Bahnpunkte, usporedba je pogrešna i
  **u bazi nema aktivnih Erfolga** (provjeriti, `npm run supabase:erfolge`); na mobitelu skrolanje do „Nächste Frage“;
  Teilen na dnu, duel skriven; tekstovi još kažu „Regio mit dem Abo“. **Nalazi i sprintovi 25–31 prihvaćeni (Kresimir
  23. 11.)**; dodan prolaz po tekstu (odj. 7: previše teksta, cilj oko trećine). Odluke 23. 11. nakon drugog i trećeg kruga:
  duel po rundama kad su oba igrača online; teme duela = 24 grupe Kataloga (jednom ponuđena se u duelu ne ponavlja);
  **zlatno pravilo 1.7 – tekst u igri** („može li se bez te riječi?“). **Sprint 25 još ne kreće – čeka Kresimirov znak.**
- **Redoslijed (odluka Kresimira 23. 11.):** sprintovi 25 → 36 redom (25–32 ispravci iz procjene, 33 test s ljudima, 34 završna korekcija, 35 i 36 objava). **Ne žurimo online** – sve lokalno, na internet tek u 35/36.
- **Duel-pitanja (još se izrađuju – veliki posao, možda i ~40.000; u bazi zasad 52 testna; 27. 11.):** dva prolaza (Gemini prvi popis, ChatGPT QA; prompti `19a_Prompt_V9_1_…` i `…_2_…` u `KORIJEN-Sprint-21/`); kad Kresimir javi
  da su pitanja u Excelu, ona su odobrena → `npm run duell -- --freigabe` (iz `B_App/editor`); u `eingang/` samo `_QA.xlsx`.
- Javno ne ide dok sve nije istestirano. Marketinga još nema.

## Način rada s Claudeom
- **Od 28. 11. 2026 (odluka Kresimira):** Claude u projektu piše sprint dokumente (odluke, datoteke, koraci, testna lista, prompt) i vodi stanje
  projekta (ovaj dokument, README, PLAN); **kod izvodi Claude Code u VS Codeu (Opus 5.5, high)** – Claude u projektu ne dira kod.
  Pravila niže vrijede i za Claude Code.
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
- **Testmodus samo za testere** (Sprint 39, 27. 11.): popis e-mail adresa u Admin → Einstellungen (`testmodus_emails`); secret `WIEWEIT_TESTMODUS=0` gasi sve; prije objave popis isprazniti.
- Tekstovi u igri njemački („du“); **zlatna pravila UI/UX** (`KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md`, odj. 1) vrijede za
  svaki sprint.

## Hosting, e-pošta, plaćanje
- **Cloudflare + Supabase (Frankfurt)** (wieweit-dev, ref `fjbgvvpywfjjprdkdnxv`; dev projekt se briše pri pravom
  startu). Pravila provodi baza; provjera odgovora na serveru (Edge Function `fahrt`). Worker „wieweit“
  (`B_App/worker/`) služi igru i slaže javne stranice (`/de/reisen/*`, `/de/bahnhof/*`, `/de/regio/…`, sitemap, robots).
- Računi na dabrory.games (Cloudflare račun još na Nova.rjesenja@gmail – kasnije premjestiti).
- **E-pošta:** Scaleway TEM (`noreply@mail.wieweit.com`, **API ključ istječe 18. 11. 2027.**), ljudska pošta Zoho Mail
  Free (`kontakt@wieweit.com`). **E-pošta samo kad mora** (kod za prijavu) – odluka 22. 11.; otvoreno: e-poruka o kraju
  probe (`probeErinnern`) – odlučuje se u fazi pretplate.
- DNS wieweit.com: Zoho MX/SPF/DKIM, `_dmarc p=none`; `mail.` Scaleway. Web (wieweit.com/www) još nije povezan; **testna poddomena `test.wieweit.com` → Worker `wieweit` od 27. 11.**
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
| **20** | **Bahnpunkte i Erfolge** | ✅ gotov, uzet kao istestiran (23. 11.) |
| **22** | **Statistika i Mediadaten** (admin) | ✅ gotov, uzet kao istestiran (23. 11.) |
| **23** | **Sponzori na vozilima** | ✅ gotov, uzet kao istestiran (23. 11.) |
| **24** | **Zvuk** | ✅ gotov, uzet kao istestiran (23. 11.) |
| 21 | **VAŽNO:** cjelovita procjena UI/UX | ✅ gotova 23. 11. (mapa `Arhive-Not-Done/Sprint21 - prva kontrola/`), nalazi prihvaćeni |
| 25–32 | Ispravci iz procjene (greške i tekstovi · mobitel · prvi dolazak · Tagesbilanz · navigacija · Duell V2 · pristupačnost · Reisen / Bahnhöfe i ostatak) – dokumenti u korijenu `AC_Sprint/` | ✅ testirano 25. 11.; migracije, deploy `fahrt` i `supabase:duell` gotovi |
| 37, 37-01 … 37-04 | Tekstovi iz koda (de-DE.json), Duell-statistika, Freunde (karta, statistika), kartica igrača, Fahrscheine | ✅ testirano 26. 11. |
| 37-05 … 37-13 | Gruppenfahrscheine i prozori, Erfolge i Bahnpunkte, katalog v2 i Andenken, proslava i javna stranica Erfolga, Partner, Statistik igrača v1/v2, naslovnica (jedan izvor CSS-a), ponovna vožnja i favoriti | ✅ izvedeno 26./27. 11., SQL i deploy gotovi; ostatak testa kroz 41/42 – `Done/` od 28. 11. |
| 38, 39, 39b, 40 | Procjena spremnosti, QA Kataloga (1439 pitanja, plan 60 dana), Testmodus Android, automatsko osvježavanje | ✅ 27. 11. – igra online |
| 41 / 42 | Zatvoreni test na test.wieweit.com: testni plan / dnevnik nalaza | 🟢 u tijeku od 27. 11. |
| 43 | Prijava s Appleom | Apple plaćen 28. 11., čeka aktivaciju |
| 43-01 | Igra, Worker, admin, skripte na `auth.wieweit.com` | ✅ 28. 11. (20:16) – `Done/` |
| 44 | Višejezičnost – temelj | 📄 dokument 28. 11. |
| 45 | Admin aplikacija (4 grupe, uputa; 45-01 … 45-03) | 📄 dokument 28. 11. |
| 46 | Editor aplikacija | 📄 nacrt 28. 11. |
| 47 | Weiche + zajednički početak oba duela | 📄 dokument 28. 11. |
| 48 / 49 | Test s pravim ljudima i njemački tekstovi / završna UX korekcija i odluka „ide / ne ide“ (prije 33 / 34) | nakon 47 |
| – | Pretplata, opseg besplatnog/plaćenog | odgođeno; odlučiti prije Sprinta 50 (prijedlog) |
| 50 / 51 | SEO, privatnost, operativa + Google verifikacija / migracija, QA, lansiranje + novi Supabase projekt (prije 35 / 36, još prije 07 / 08); Pro i `auth.wieweit.com` aktivni od 28. 11. | nakon 49 (javna objava) |

## Sprint 19 Duell – `A_Doku/AC_Sprint/Done/19_Sprint_Duell.md`
- **Tok (odluke 23. 11.):** izazivač odmah igra cijeli duel (5 rundi × 3 pitanja, sam bira područja), protivnik dobiva
  izazov tek tada i igra **ista pitanja** kad hoće; **20 s po pitanju**, bez odgovora = netočno; rezultat i tuđi odgovori
  tek kad su oba gotova; rok 24 h po igraču; Elo za sve duele; **i gosti** (prekidač `gaeste`); otvoreni duel odmah.
- **Nakon duela:** ⚔️ Revanche, 📤 Teilen, 👥 poziv protivnika u Freundesligu (u igri, `liga_direkt_einladungen`).
- **Pitanja:** 52 testna u bazi; Gemini (prompt `19a_Prompt_V9_1_…`) → ChatGPT QA (`19a_Prompt_V9_2_…`) →
  `_QA.xlsx` u `content/duell/eingang/` → `npm run duell -- --freigabe` (editor/) → `npm run supabase:duell` (web/).
- Migracije 19b + 19c (`…110000_gaeste`, `…120000_ganz`, `…130000_zeitlimit`, `…140000_danach`) izvršene.

## Sprint 20 Bahnpunkte i Erfolge – `A_Doku/AC_Sprint/Done/20_Sprint_Bodovi_Postignuca.md`
- **Odluke 23. 11.:** Bahnpunkte (vožnja km÷10, cilj +20, 7 dana zaredom +50, Raketa +10, priznat odgovor +15, duel
  30/15/5, Tagessieger u Freundeslizi +10); razine s nazivima vozila vide i drugi; svih ~30 postignuća + tajna (ukupno 50);
  značke uz ime (do 3); svaka Regio liga vlastiti popis + ukupan zbroj; mjesečna tablica u Freundeslizi; bez unazad.
- **Izvedeno:** `content/erfolge.yaml` → `npm run supabase:erfolge`; baza računa sve sama (`fortschritt_berechnen`,
  okidači + noćni cron); prikaz: Fahrgast „Erfolge & Bahnpunkte“, Tagesbilanz „+… Bahnpunkte“, razina/značke uz ime,
  Freundesliga „Monat“. Lokalno 38 provjera, 0 grešaka; `tsc` prolazi.

## Sadržaj (paralelno)
- Katalog Bundesliga: izdanje e01, 24 grupe / 1440 pitanja (Gemini QA 25. 11., Claude QA 27. 11. – dok. 39); Regio pitanja po regiji; rezerva ≈ 150 dana.
- Posao: ChatGPT grupe i Regio pitanja → čišćenje ovdje prije uvoza; Wikipedia-provjera (~7500 pitanja, ne čeka se);
  češljanje ponavljanja Regio ↔ Bundesliga; duel-pitanja (Sprint 19).

## Posao prije objave (popis u `51_Sprint_Migracija_QA_Lansiranje.md`, prije `36_…` / `08_…`)
Admin online, Worker deploy i domene, `INDEXIEREN="1"` (Google tek nakon prvog Tagesdreiecka), Fahrtenbuch-prava na
serveru, Turnstile, Supabase Pro, popis testera isprazniti, email rate limit, anonimni profili, testni podaci van, pravni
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

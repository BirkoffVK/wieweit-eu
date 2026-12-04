# 44 – Sprint: Višejezičnost – temelj s jednim jezikom (de-DE), odvojeno od korijena u igri, adminu i editoru

> **Stanje:** dogovoreno 28. 11. 2026 (Kresimir + Claude u projektu). **Samo dokument – ništa se ne izvodi dok Kresimir ne da znak.**
> **Način rada (odluka 28. 11.):** Claude u projektu piše sprintove i vodi stanje; kod izvodi **Claude Code u VS Codeu (Opus 5.5, high)**.
> Vrijede zlatna pravila UI/UX (`KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md`, odj. 1) i pravila iz `B_App/CLAUDE.md`
> (ne testirati bez zahtjeva, git/deploy/SQL radi Kresimir, ništa se ne briše – kopije u `_tmp`, sve s pitanjima i u editoru).
> Strateške odluke na kojima se gradi: `A_Doku/AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md`.
> **Redoslijed (28. 11., nova numeracija):** 43 Apple → **44 (ovaj)** → 45 admin → 46 editor → 47 Weiche – sve se gradi na višejezičnom temelju, ništa se ne prepravlja kasnije. Izvodi Claude Code u VS Codeu.

---

## 1. Cilj

Igra, admin i editor rade **točno kao danas na njemačkom**, ali je sve složeno tako da je **novi jezik posao sadržaja**
(datoteka s tekstovima, pitanja, mreža kolodvora), **a ne programiranja**. Nijedan novi jezik se u ovom sprintu ne prevodi.

## 2. Temeljno načelo – dvije odvojene stvari (odluka Kresimira 28. 11. 2026)

| Pojam | Što je | Primjer |
|---|---|---|
| **Jezik sučelja** (`ui_sprache`) | na kojem jeziku su gumbi, natpisi, poruke | hrvatski |
| **Jezik sadržaja / igra** (`spiel` → `sprache` iz `spiele.yaml`) | koja se igra igra ili administrira: karta, pitanja, odgovori, ljestvica | de-DE (njemačka igra) |

**To su dvije stvari i odvojene su od korijena – u igri, u adminu i u editoru.**
- **Igra:** igrač igra do 3 igre (jezika); jezik sučelja je posebna postavka (zadano = jezik igre – prijedlog, O2).
- **Admin:** admin bira **jezik svog sučelja** i, odvojeno, **koje igre (jezike) administrira**. Npr. admin s hrvatskim sučeljem moderira njemačku igru.
- **Editor:** ostaje Kresimirov alat (sučelje danas hrvatsko), ali isto načelo: jezik sučelja odvojen od igre čiji se sadržaj uređuje.

## 3. Što je danas (pregled 28. 11., bez izmjena)

- **Tekstovi sučelja:** jedna datoteka `B_App/web/texte/de-DE.json` – **1725 ključeva u 65 skupina** (najveće: admin 429, duell 155,
  stat2 91, ligen 75, worker 68, tipp 68, gruppe 56). Isti izvor za igru (`web/lib/texte.ts`) i Worker (`worker/src/texte.ts`);
  admin dobiva svoje (`admin.*`, `server.*`, `fahrzeug.*`) generirano u `admin/texte.js` (`npm run texte:admin`).
  de-AT i de-CH predviđeni kao datoteke samo s razlikama (`BASIS`). Provjera: `npm run texte:pruefen`.
- **Jezik je uvezen fiksno** (`import deDE from …`) – ne učitava se po odabiru; nema izbora jezika.
- **Adrese:** glavna igra na `/` (`spiele.yaml: pfad "/"`), Regio na `/de/regio/<ime>/`; javne stranice Workera `/de/reisen/…`, `/de/bahnhof/…`.
- **`spiele.yaml`** već ima po igri `sprache` (de-DE) i `zeitzone` (Europe/Berlin); Regio igre nasljeđuju – dobar temelj.
- **Iz baze dolazi njemački tekst:** **53 poruke koje igrač vidi** (`raise exception '…'` – popis u `Done/37a_…`, odj. 1) + 26 internih.
- **Zona `Europe/Berlin` upisana** na ~27 mjesta u migracijama + zadana u `web/lib/fahrt.ts` (popis u `Done/37a_…`, odj. 4).
- **Sadržaj po igri:** pitanja, dani, duel-pitanja nose `liga` / igru (npr. `duell_fragen.liga = 'de' | 'de-regio-…'`);
  od 42 tablice u migracijama 24 imaju stupac igre/lige – ostale treba pregledati (koje su po igri, koje zajedničke).
- **Erfolgi:** 25. 11. odlučeno „u bazi samo ID, tekst u datoteci jezika“; 37-06 je tekstove Erfolga stavio u bazu (uređuju se u adminu) – **neusklađeno** (O3).
- **Admin** (`B_App/admin`, statičan, `admin.wieweit.com`): dijelovi Moderation, Statistik, Einstellungen, Erfolge, Partner; zaštita Cloudflare Access +
  lozinka + TOTP + tablica `admins` (`user_id`, `note`) – **jedna uloga, bez jezika, bez podjele po igri**. `<html lang="de">`.
- **Editor** (`B_App/editor`, lokalno, port 8095): `<html lang="hr">`, tekstovi u kodu.

## 4. Što radimo

### A. Pojmovi i podaci
- Dosljedno kroz kod i bazu: **`ui_sprache`** (jezik sučelja) i **`spiel`** (igra; njezin `sprache` iz `spiele.yaml`). Nikad jedno za oboje.
- **Profil igrača:** `ui_sprache` (prazno = jezik igre) i popis igara igrača (**do 3**, „Sprache 01–03“) – zasad samo `de`.
- **Bahnpunkte i Stufe: zbroj preko svih igara** (odluka 28. 11.); ljestvice ostaju po igri.

### B. Adrese
- Glavna igra na **`/de/`**; `/` preusmjerava (O1). Regio ostaje `/de/regio/<ime>/`, Worker stranice ostaju `/de/…`.
- **Worker hvata `*.wieweit.com`** i preusmjerava po popisu (jedan popis, npr. u `spiele.yaml`):
  `wieweit.wieweit.com → /de/`, `kakodaleko.wieweit.com → /hr/`, `howfar.wieweit.com → /en/` … (popis smije sadržavati i jezike koji još ne postoje – tada
  vode na `/de/` s porukom ili na naslovnicu; prijedlog: ne objavljivati poddomenu dok igra ne postoji).
- **Iznimke koje se ne preusmjeravaju:** `test.`, `admin.`, `auth.` (kasnije Supabase), `mail.`, `www.` i sve što ima vlastiti DNS zapis.
- Instalirana aplikacija (PWA): jedan manifest za cijelu domenu, `scope` pokriva sve jezike – prebacivanje jezika ne izlazi iz aplikacije.

### C. Jezični paketi
- `web/texte/<ui-jezik>.json` – **učitava se po odabranom jeziku sučelja** (ne fiksni uvoz); de-DE ostaje osnova i rezerva za ključ koji nedostaje.
- Ista datoteka i dalje služi igri, Workeru i adminu (admin: generirani `texte.js` po jeziku ili učitavanje JSON-a – Claude Code predlaže jednostavnije).
- **Pseudo-jezik `xx`** (samo za testere, Testmodus): svaki tekst u uglatim zagradama, npr. „[Duell starten]“. Što na ekranu nije u zagradama – nije izvučeno.
  Generira se automatski iz de-DE (skripta), nikad se ne uređuje ručno.

### D. Izbor jezika u igri
- U zaglavlju do 3 zastavice (igre igrača); zasad jedna (de) – komponenta postoji, prikazuje se tek kad igrač ima više od jedne igre.
- Fahrgast: „+ Sprache“ (dodaj igru, najviše 3) i postavka **jezik sučelja** (zadano = jezik igre).
- Duel i Freundesliga **unutar jedne igre** (odluka 25. 11.: Freundesliga po jeziku; protivnik u duelu iste igre).

### E. Baza
- **53 poruke → kodovi** (prijedlog A iz `37a`): funkcije javljaju kod (npr. `liga_voll`), igra prevodi preko `server.<kod>` u jezičnom paketu (O4).
  26 internih poruka ostaje kako jesu.
- **Zona iz igre** umjesto `Europe/Berlin` (27 mjesta + `lib/fahrt.ts`): funkcije dobivaju zonu iz igre (tablica/postavka po igri).
- **Dimenzija igre:** pregledati svih 42 tablice – koje su po igri (pitanja, dani, vožnje, lige, duelli, partneri/vozila, statistika), koje zajedničke
  (profil, Bahnpunkte zbroj, Fahrscheini, Abo). Gdje nedostaje stupac igre – dodati (npr. **`duelle`** – protivnici iste igre; **duel-pitanja** već imaju `liga`).
  **Nove tablice (npr. Weiche, Sprint 47) od prvog dana s igrom.**

### F. Sadržaj i skripte
- Sve skripte za sadržaj rade **po igri** (`--spiel <id>`, zadano `de`): uvoz Kataloga, `pruefen`, `plan`, `data`, `supabase:tage` (već ima `--spiel`),
  `duell` / `supabase:duell`, `supabase:erfolge`, `supabase:sponsoren`, posjećenost.
- Mape sadržaja po igri gdje već nisu (npr. `content/katalog/<izdanje>/` → po igri) – Claude Code predlaže najmanju promjenu, bez lomljenja postojećeg.

### G. Erfolgi – uskladiti (O3)
- Brojke (pragovi, Bahnpunkte) ostaju u bazi (admin).
- Tekstovi (naziv, opis): po odluci O3 – ili u jezičnom paketu (ID u bazi), ili u bazi **po jeziku** (tablica s `sprache`), da se uređuju u adminu.

### H. Admin – temelj odvajanja (dio ovog sprinta)
- **Jezik sučelja admina** – izbor u zaglavlju admina, pamti se po admin računu.
- **Igra koja se administrira** – izbor u zaglavlju (jedna igra ili „sve moje“); svi dijelovi (Moderation, Statistik, Einstellungen, Erfolge, Partner) filtriraju po igri.
- Tablica `admins` dobiva **`ui_sprache`** i **`spiele`** (koje igre smije administrirati; Kresimir: sve). Funkcije `admin_*` provjeravaju i igru.
- Uloge, delegiranje i nova admin aplikacija – **Sprint 45**; ovdje samo temelj (stupci i provjera po igri).

### I. Editor – temelj odvajanja
- Tekstovi sučelja editora u jezičnu datoteku (zasad `hr`), **izbor igre čiji se sadržaj uređuje** (zasad `de` i Regio igre).
- Editor ostaje Kresimirov lokalni alat – bez prijave, bez uloga.

### J. Naziv
- **„WieWeit? – Quiz“** – naslov stranice, manifest (PWA `name`; `short_name` „WieWeit?“), logo-tekst, naslov admina, Worker stranice.

## 5. Izvan sprinta
- Nijedan prijevod, nijedna nova igra (hr, en …), nova karta ili pitanja.
- Obiteljski Abo, Google verifikacija, `auth.wieweit.com`, Supabase Pro.
- Nova admin aplikacija, uloge i delegiranje (45), Weiche (47).

## 6. Kada je gotovo
1. Igra, Worker i admin rade kao danas na njemačkom; glavna igra na `/de/`, stare adrese preusmjeravaju.
2. Pseudo-jezik `xx`: u igri, na Worker stranicama i u adminu **nema teksta bez zagrada** (osim sadržaja iz baze: pitanja, odgovori, imena kolodvora i igrača).
3. Novi jezik sučelja = **jedna nova datoteka** u `web/texte/` (+ editor datoteka), bez izmjene koda.
4. Nova igra = **redak u `spiele.yaml` + sadržaj** (mreža, Katalog, duel-pitanja) i skripte s `--spiel`, bez izmjene koda.
5. Admin: jezik sučelja i igra koja se administrira biraju se **odvojeno**; funkcije `admin_*` poštuju igru.
6. Poruke iz baze stižu kao kodovi; zona dolazi iz igre.
7. Poddomene preusmjeravaju po popisu; `test.` i `admin.` rade kao prije.

## 7. Otvoreno – ✅ odlučeno (Kresimir 28. 11. 2026: „sve po prijedlogu“)

| # | Pitanje | Odluka (prijedlog Claudea prihvaćen) |
|---|---|---|
| O1 | `/` → uvijek `/de/` ili po jeziku preglednika (ako ta igra postoji)? | po jeziku preglednika, inače `/de/`; zapamćena igra igrača ima prednost |
| O2 | Zadani jezik sučelja u igri | = jezik igre; igrač ga može promijeniti u Fahrgastu |
| O3 | Tekstovi Erfolga: jezični paket ili baza po jeziku? | baza po jeziku – admin ih ionako uređuje; jezični paket samo za fiksne tekstove |
| O4 | 53 poruke iz baze → kodovi (prijedlog A iz 37a) | da, u ovom sprintu |
| O5 | Poddomena za jezik koji još nema igru | ne objavljivati dok igra ne postoji |
| O6 | Elo u duelu | **posebno za svaku igru** (`duell_wertung` po `(user_id, spiel)`) |

**Način izvedbe (odluka Kresimira 28. 11. 2026):** manji podsprintovi 44-01 … 44-09 (tablica u „Stanju provedbe“) – sigurnije; Kresimir izvodi SQL
nakon svakog podsprinta kojemu treba.

## 8. Što Kresimir testira (kad sprint bude izveden)
1. `test.wieweit.com/` → preusmjeri na `/de/`; vožnja, Tagesbilanz, Duell, Freunde, Fahrgast rade kao prije.
2. Stare poveznice (Regio, `?duell=KOD`, pozivnice u ligu, `/de/reisen/…`) i dalje rade.
3. Testmodus → jezik `xx`: proći igru, Worker stranice i admin – sve u zagradama.
4. Fahrgast: postavka jezika sučelja i „+ Sprache“ (zasad samo de) postoje; zastavice se ne prikazuju dok je jedna igra.
5. Admin: izbor jezika sučelja i izbor igre u zaglavlju; Moderation/Statistik/Erfolge/Partner filtriraju po igri.
6. Greške iz baze (npr. puna liga, duel sa samim sobom) prikazuju se ispravno na njemačkom.
7. Instalirana PWA na mobitelu radi nakon promjene adrese (ili se jednom ponovno instalira – zapisati što se dogodilo).
8. Editor: sučelje i izbor igre rade.

## 9. Admin – uloge, delegiranje i nova admin aplikacija → Sprint 45

Kresimir 28. 11.: admin treba biti prava aplikacija, jednostavna i jasna, na nivou igre. To je **Sprint 45** (`45_Sprint_Admin_aplikacija.md`),
odmah nakon 44 (zamjenjuje raniji „44-01“). U 44 ostaje samo temelj: jezik sučelja admina i igra po adminu (odj. 4 H).

## 10. Prompt za Claude Code (kad Kresimir da znak)

```
Komunikacija na hrvatskom. Prije rada pročitaj B_App/CLAUDE.md, A_Doku/AC_Sprint/44_Sprint_Visejezicnost_temelj.md (cijeli),
A_Doku/AC_Sprint/Done/37_Sprint_Izvlacenje_teksta.md i Done/37a_Tekstovi_iz_baze_i_zona.md.
Pravila: ne testiraj bez mog zahtjeva (samo tsc / deno check / parser SQL-a / texte:pruefen), git, deploy i SQL radim ja,
ništa ne briši (kopije u _tmp), tekstovi u web/texte/, zlatna pravila UI/UX.
Korak 1 (pa stani): popis – koje tablice nemaju dimenziju igre a trebaju je, koje skripte nemaju --spiel, gdje je jezik/zona
još fiksno u kodu (igra, Worker, admin, editor), i prijedlog redoslijeda koraka A–J. Javi mi prije izmjena.
Otvorena pitanja iz odj. 7 ne odlučuj sam – pitaj me. Na kraju svakog koraka upiši „Stanje provedbe“ na dno dokumenta 44
i napiši mi što trebam pokrenuti (SQL, naredbe) i što testirati.
```

## Stanje provedbe

### Korak 1 – pregled (Claude Code, 28. 11. 2026, bez izmjena koda)

**Baza – dimenzija igre** (55 tablica; „žive“ = zadnja verzija funkcije u migracijama):
- **Već po igri:** `daily_offers` (`country` = id igre, ima i `time_zone`), `spiel_felder`, `duell_fragen` (`liga`), `ligen` (`basis_spiel`),
  `sponsor_buchungen`, `statistik_tag`, `statistik_fahrzeug_tag`, `statistik_start_tag`, `partner_start`, `fortschritt_stand`, `punkte_buchungen`,
  `erfolge_erreicht`, `erfolg_stufen_erreicht`, `fahrt_favoriten`.
- **Po igri preko roditelja (dovoljno):** `journeys`, `journey_answers`, `journey_events`, `answer_*`, `daily_summary`, `daily_offer_content`, `recalc_jobs`
  (→ `daily_offers`); `liga_mitglieder`, `einladungen`, `liga_direkt_einladungen`, `gruppen_*` (→ `ligen`); `duell_antworten`, `duell_runden` (→ `duelle`);
  `duell_gesehen` (→ `duell_fragen`); `sponsor_klicks` (→ zakup); `moderation_events` (→ `answer_reviews`).
- **Nedostaje igra:**
  - `duelle` – `liga_id` je samo kod duela iz Freundeslige; nasumični, otvoreni i duel poveznicom nemaju igru → **`spiel`**.
  - `duell_wertung` (Elo, ključ `user_id`) → **`(user_id, spiel)`**, jer ljestvice ostaju po igri.
  - `duell_suche` (nasumični protivnik, ključ `user_id`) → **`spiel`** (protivnik iste igre).
  - `spiele` – baza ne zna `sprache` ni `zeitzone` (postoje samo u `spiele.yaml`) → stupci, da funkcije uzimaju zonu iz igre.
  - `profiles` → `ui_sprache`, igre igrača (do 3). Stari stupci `language` / `time_zone` (Sprint 02) nigdje se ne koriste – ostaju.
  - `admins` → `ui_sprache`, `spiele`.
- **Zajedničko (namjerno):** `profiles`, `entitlements`, `fahrscheine`, `fahrschein_buchungen`, `bahnpunkte_tausch`, `blockiert`, `erfolg_familien`, `erfolge`,
  `fahrschein_einstellungen`, `fortschritt_konfig`, `sponsor_konfig`, `paddle_events`, `server_geheimnisse`, `cron_log`, `einladung_fehlversuche`, `bahnhof_land`.
- **Funkcije:** **17 živih funkcija s `Europe/Berlin` (43 mjesta)** – od 37a je broj narastao (najviše `admin_fahrscheine` 10, `fortschritt_berechnen` 8,
  `fahrscheine_stand` 6). Postoji `fs_zone(user)` (zona igrača za prozore). **16 živih funkcija s fiksnim `'de'`** (`complete_hin/rueck`, `upsert_day`, `recht`,
  `regio_offen`, `liga_tabelle`, `liga_statistik`, `liga_antworten`, `meine_ligen_heute`, `meine_statistik`, `mein_fortschritt`, `fortschritt_berechnen`,
  `fs_alle_fahrten`, `fs_fahrten_fenster`, `meine_fahrt_gleich`, `spieler_karte`).
- **Poruke:** u živim funkcijama oko **55 njemačkih poruka za igrača** (duell_* ~36, liga_* ~13, probe_starten 4, kandidat_waehlen 3, abzeichen_setzen,
  spieler_blockieren). Novije funkcije već javljaju kodove (72: `bp:…`, `fs:…`, `gruppe:…`, `partner:…`, `liga_antworten_…`) – isti obrazac za ostatak.
- Id igre u bazi: provjera `^[a-z]{2}(-regio-…)?$` – `hr`, `en`, `at`, `ch` prolaze. Id pitanja (`kat_e01_…`) mora ostati jedinstven među igrama
  (nova igra dobiva svoj prefiks).

**Kod – jezik i zona još fiksni:**
- Zona: `web/lib/fahrt.ts` `ZEITZONE` (dijeli se sa serverom), `components/Fahrscheine.tsx:64`, `supabase/functions/fahrt/index.ts` (552, 1060),
  admin 5× (`admin.js` 50/55/162, `partner.js`, `statistik.js`), `editor/lib/katalog.mjs:46`, skripte `supabase-tage.mjs`, `testdaten.mjs`.
- Jezik: `web/lib/texte.ts` i `worker/src/texte.ts` – fiksni `import deDE` (ne učitava se po odabiru); `lib/liga.ts:116` `"de-DE"`;
  Worker `seiten.ts:144` hreflang; admin `<html lang="de">`; editor `<html lang="hr">` + tekstovi u kodu (`editor.js`, `index.html`).
- `"de"` kao igra: 8 mjesta (`lib/server.ts` 2, `lib/liga.ts`, `Erfolge.tsx`, `app/de/regio/[regio]/page.tsx`, Worker `index.ts`, `klient.ts` 2).
  Putanje `/de/reisen|bahnhof|erfolge` upisane ~45× (Worker) i 3× u igri – za drugi jezik treba pomoćnik putanje po igri.
- Glavna igra je `app/page.tsx` na `/`; `manifest.webmanifest` `start_url` i `scope` = `/`, naziv „Wie weit? – das tägliche Bahn-Quiz“.
  Worker nema logiku po hostu (poddomene).
- Admin: od 23 funkcije `admin_*` samo `admin_statistik` prima igru.

**Skripte:** `--spiel` imaju `build-data`, `plan-regio`, `spiele`, `supabase-tage`; `--regio` imaju editor `import`, `schaetzung`, `server`.
Bez izbora igre: `plan` (samo glavna), `pruefen`, `supabase-duell` (liga iz mape `content/duell/<liga>/`), editor `duell`, `pageviews`, `testdaten`.
`supabase-erfolge` i `supabase-sponsoren` su zajedničke / igra u YAML-u. Sadržaj: `content/katalog/e01/` nema razinu igre (Regio: `katalog-regio/<regija>/e01/`);
`plan/<spiel>/` i `duell/<liga>/` već jesu po igri; `routen/netz_de*.yaml`, `texte_de.yaml` po nazivu.

**Na što paziti kod `/` → `/de/`:** Supabase → Authentication → Redirect URLs (Google, e-pošta) moraju dopustiti `/de/`; preusmjeravanje mora
zadržati `?duell=`, `?einladung=`, `?ansicht=` i OAuth povratak; PWA `start_url`; Paddle povratna adresa ako je upisana.

**Prijedlog redoslijeda (podsprintovi, svaki zasebno provjerljiv):**
| # | Što | Baza |
|---|---|---|
| 44-01 | J naziv „WieWeit? – Quiz“ + C jezični paketi po odabiru (igra, Worker, admin) + pseudo-jezik `xx` | ne |
| 44-02 | E poruke → kodovi (~55, obrazac `područje:kod`), `server.<kod>` u de-DE.json | migracija |
| 44-03 | E zona i igra u bazi: `spiele.sprache/zeitzone`, funkcije bez fiksne zone i `'de'`; dimenzija igre (`duelle`, `duell_wertung`, `duell_suche`) | migracija |
| 44-04 | B adrese `/de/`, preusmjeravanje `/`, poddomene u Workeru, manifest | ne (Supabase Redirect URLs – Kresimir) |
| 44-05 | A + D profil (`ui_sprache`, igre do 3), Fahrgast „+ Sprache“ i jezik sučelja, zastavice (skrivene dok je 1 igra) | migracija |
| 44-06 | H admin: jezik sučelja i igra u zaglavlju, `admins.ui_sprache/spiele`, `admin_*` po igri | migracija |
| 44-07 | F skripte `--spiel` (+ mapa Kataloga po igri, najmanja promjena) | ne |
| 44-08 | I editor: tekstovi u datoteku (`hr`), izbor igre | ne |
| 44-09 | G Erfolgi po odluci O3 | ovisno o O3 |

~~Čeka: odgovore na O1–O5~~ → odlučeno 28. 11. (odj. 7, „sve po prijedlogu“, Elo po igri, manji podsprintovi).

### 44-01 – naziv, jezični paketi po odabiru, pseudo-jezik `xx` (Claude Code, 28. 11. 2026) – ✅ kod gotov, bez SQL-a

**Što je napravljeno** (kopije prije izmjene: `B_App/_tmp/44-01_vorher/`):
- **Igra – `web/lib/texte.ts`:** jezik sučelja (`uiSprache`, `uiSpracheSetzen`) odvojen od jezika igre (`spracheSetzen` iz lige). de-DE ugrađen;
  ostali jezici se učitavaju po odabiru iz `/daten/texte/<jezik>.json` (`spracheLaden`, `spracheBereit` u `Spiel.tsx` prije prvog prikaza).
  Izbor se pamti u pregledniku (`wieweit:ui_sprache`) i u kolačiću `wieweit_ui` (za Worker); promjena iznova učita igru.
  Brojevi, datumi i množina idu po jeziku sučelja (`xx` → jezik igre). `lib/liga.ts`: fiksni `"de-DE"` zamijenjen.
- **`npm run data`** (`build-data.mjs`) kopira `web/texte/*.json` (osim de-DE) u `public/daten/texte/`. Datoteka „samo razlike“ može upisati `"_basis"`.
- **Pseudo-jezik `xx`:** slaže se u kodu iz jezika igre (nema datoteke koju bi itko uređivao). U igri: Testmodus (Mehr) → „Pseudo-Sprache [xx] an/aus“
  (`test.pseudo_an`, `test.pseudo_aus`). Admin: `?sprache=xx` u adresi (pamti se; `?sprache=` vraća). Worker: isti kolačić kao igra.
- **Worker – `src/texte.ts`:** ostali jezici iz `daten.json` (`vorbereiten.mjs` ih upisuje pri deployu), jezik sučelja iz kolačića `wieweit_ui` po zahtjevu
  (`AsyncLocalStorage` – istovremeni zahtjevi ne miješaju jezike; **nova zastavica `nodejs_als` u `wrangler.jsonc`**). Jezik sučelja je dio ključa cachea.
- **Admin – `texte-admin.mjs` → `admin/texte.js`:** svi jezici iz `web/texte/`, izbor `?sprache=…` (izbor u zaglavlju i po računu: 44-06).
- **Naziv „WieWeit? – Quiz“:** 45 tekstova u `de-DE.json` („Wie weit?“ → „WieWeit?“; naslov stranice, Reisen, Bahnhöfe i izvještaji Partnera → „WieWeit? – Quiz“),
  logo u igri, na stranicama zakona i na Workeru (`WieWeit?` + „– Quiz“; „– Quiz“ se ne prikazuje ispod 600 px ni na 900–1150 px, gdje je zaglavlje puno –
  `kopf.css` `.marke-quiz`), `manifest.webmanifest` (`name` „WieWeit? – Quiz“, `short_name` „WieWeit?“), naslov admina i editora, `content/spiele.yaml`
  (nazivi liga „WieWeit? Regio …“), oznaka u izvozu podataka.
- Upute: `web/texte/README.md`, `B_App/CLAUDE.md` (odjeljak Jezik).

**Provjera:** `tsc --noEmit` web ✅, worker ✅; `npm run texte:pruefen` ✅ „Sve u redu“; `npm run texte:admin` pokrenut (generator); `node --check admin/texte.js` ✅.

**Svjesno ostavljeno:**
- Stranice Impressum / Datenschutz su statične (server) – `xx` se ondje ne vidi; dobivaju jezik s putanjom (44-04).
- U bazi tablica `spiele` još ima nazive „Wie weit? …“ (vide se u adminu → Statistik) – mijenja ih migracija 44-03.
- Zona u adminu (`Europe/Berlin`) – 44-06 (zona iz igre koja se administrira). `hreflang` na Workeru – 44-04.
- Ako testera maknu s popisa, a imao je uključen `xx`, ostaje mu dok ga sam ne isključi (izbor je u pregledniku).
- Ekran Googleove prijave i Supabase „Site name“ – postavka izvan koda (Kresimir, ako želi „WieWeit? – Quiz“ i tamo).

**Kresimir pokreće:**
1. `web/`: `npm run build` (uključuje `npm run data` → `public/daten/texte/`).
2. `worker/`: `npm run deploy` (nova zastavica `nodejs_als` – ako deploy javi grešku zbog zastavice, javi mi ispis).
3. Admin: zasad samo lokalno – osvježiti stranicu (Ctrl+F5). Objava na `admin.wieweit.com` tek nakon Sprinta 45 (nova admin aplikacija;
   odluka Kresimira 28. 11. 2026).

**Kresimir testira:**
1. Igra izgleda i radi kao prije; naziv „WieWeit?“ u zaglavlju (na računalu ≥ 1151 px i 600–899 px s „– Quiz“), naslov kartice „WieWeit? – Quiz“.
2. Mehr → Testmodus → „Pseudo-Sprache [xx] an“ → igra se iznova učita: proći Heute, vožnju, Tagesbilanz, Duell, Freunde, Fahrgast, Statistik, Erfolge –
   **sav tekst u [zagradama]** (osim pitanja, odgovora, imena kolodvora i igrača). Zapisati sve što je bez zagrada.
3. S uključenim `xx` otvoriti Reisen i jedan Bahnhof (Worker) – tekst u zagradama. Isključiti → opet normalno.
4. Admin s `?sprache=xx` – tekst u zagradama; `?sprache=` – normalno.
5. Dijeljenje (Teilen) i poziv u ligu: tekst „WieWeit?“.
6. Instalirana PWA na mobitelu: naziv „WieWeit?“ (može trebati ponovna instalacija – zapisati).

**Rezultat testa (Kresimir, 28. 11.):** build + deploy ✅; Android PWA: Chrome pita „Review app name update“ – nakon potvrde naziv „WieWeit?“, bez ponovne
instalacije; `xx` radi (pune zagrade). Regio gumbi u Fahrgastu na mobitelu bez zagrada = kratki naziv lige iz `spiele.yaml` (sadržaj) – ispravno.

### 44-02 – poruke iz baze kao kodovi (Claude Code, 28. 11. 2026) – ✅ kod gotov, **čeka SQL**

**Što je napravljeno** (kopije prije izmjene: `B_App/_tmp/44-02_vorher/`):
- **Migracija `supabase/migrations/Done/20261128100000_sprint44_02_fehler_codes.sql`:** 28 funkcija (duell_* 17, liga_* 6, `einladung_info`, `probe_starten`,
  `kandidat_waehlen`, `abzeichen_setzen`, `spieler_blockieren`) prepisano iz zadnje migracije u kojoj su definirane – **mijenjaju se samo poruke**
  (65 zamjena, 56 kodova), sve ostalo je doslovna kopija (provjereno usporedbom redak po redak; `security definer` i ostala zaglavlja ostaju).
  Oblik: `'područje:kod'` (kao `fs:` / `gruppe:` / `bp:` od 37-04), broj u `detail` kao JSON (`{"n": …}`) – npr. `liga:voll`, `duell:zu_viele`.
  `einladung_info` grešku vraća kao podatak (`fehler: 'einladung:…'`). Interne poruke (admin, cron, „Fahrt nicht gefunden“ …) ostaju.
  Provjera: parser Postgresa (pglast) – 28 izjava i 28 PL/pgSQL tijela bez greške.
- **Igra – `lib/server.ts`:** `dbText()` prevodi kod u `db.<područje>_<kod>` (fs/gruppe/bp kao prije u svoje skupine) – u zajedničkom `rpc()`, `probe_starten`,
  `einladung_info` i porukama baze koje stižu kroz funkciju `fahrt` (`kandidat_waehlen`). Nepoznat kod ili stari tekst prikazuje se kako je stigao →
  **igra radi i prije i poslije migracije**; funkcija `fahrt` se ne mijenja (bez deploya).
- **`de-DE.json`:** 56 ključeva `db.*` – **doslovno stari tekstovi** (s `{n}` umjesto `%`), igrač ne vidi razliku. `texte-pruefen`: `db.` u dinamičkim prefiksima.
- `Duell.tsx`: gumb „Anmelden“ uz poruku o Kontu više ne traži riječ „Konto“ u tekstu, nego uspoređuje s `db.duell_konto` (radi na svakom jeziku).

**Provjera:** `tsc --noEmit` web ✅; `npm run texte:pruefen` ✅; SQL parser ✅. SQL nije izveden.

**Kresimir pokreće (ovim redom):**
1. `web/`: `npm run build` → `worker/`: `npm run deploy` (igra prvo, jer stara igra bi kodove prikazala kao „liga:voll“).
2. **SQL Editor:** `migrations/Done/20261128100000_sprint44_02_fehler_codes.sql` (cijela datoteka).

**Kresimir testira** (poruke moraju biti iste njemačke rečenice kao prije, nikad „duell:…“ / „liga:…“):
1. Duell: izazvati sebe preko poveznice (vlastiti `?duell=KOD`) → „Gegen dich selbst …“ ili „Mit diesem Fahrgast ist kein Duell möglich.“
2. Duell: drugi otvoreni duel dok jedan čeka → „Du hast schon ein offenes Duell – warte, bis jemand einsteigt.“
3. Freundesliga: ime od 2 slova → „Der Name der Liga braucht 3 bis 40 Zeichen.“; pogrešan kod pozivnice (`?einladung=XXXXXX`) → „Diesen Einladungscode gibt es nicht (mehr).“
4. Freundesliga: jučerašnja tablica bez Aboa / sutrašnji dan → „Ältere Tage … mit dem Abo.“ / „Dieser Tag kommt erst noch.“
5. Probe već iskorištena → „Die Probe hast du schon genutzt.“
6. S uključenim `xx`: iste poruke u [zagradama] (dokaz da dolaze iz datoteke jezika).

**Stanje:** SQL izveden (Kresimir, 28. 11.).

### 44-03 – zona i igra u bazi (Claude Code, 28. 11. 2026) – ✅ kod gotov, **čeka SQL**

**Odluke Kresimira (28. 11. 2026):**
- Brojila igrača preko svih igara (Fahrscheine u mjesecu, Bahnpunkte u mjesecu, „danas odigran duel“, Fahrtenbuch duela, grupni izazovi dnevno)
  idu po **zoni igrača** (`profiles.zeitzone` iz IP-a – ista kao prozori Frühzug/Pendlerzug, `fs_zone`).
- Duel po igri: **sada samo stupci (44-03b), funkcije duela u Sprintu 47** (bilješka u `47_Sprint_Weiche_Duell.md`).
- 44-03 podijeljen na **44-03a** (zona i igra) i **44-03b** (stupci igre u duelima).

**44-03a – `supabase/migrations/Done/20261128110000_sprint44_03a_spiel_zone.sql`:**
- Tablica `spiele`: `sprache`, `zeitzone`, `haupt` (Regio → `de`), nazivi „WieWeit? …“.
- Nove funkcije – **jedino mjesto sa zadanom igrom i zonom:** `standard_spiel()` (prva aktivna glavna igra = `de`), `standard_zone()`, `spiel_zone(igra)`
  (Regio → zona glavne igre), `spiel_haupt(igra)`, `liga_spiel(liga)`, te inačice `game_today(igra)` i `game_date_open(datum, igra)`.
- **28 funkcija** prepisano iz zadnje definicije – mijenjaju se samo izrazi zone i igre (42 zamjene, svaka provjerena; usporedba redak po redak):
  - zona igre: vožnje u Erfolgima (ponoć, ranoranilac, serija), dnevni pobjednik i Bahnpunkti u mjesecu Freundeslige, sat prikaza naslovnice, `regio_offen`;
  - zona igrača: `fahrscheine_stand`, `fs_duell_heute`, `mein_fortschritt` (mjesec, tijek), `duell_fahrtenbuch`, grupni izazovi dnevno;
  - zadana zona: `game_today()`, `game_date_open()`, `fs_zone` (rezerva), admin `admin_fahrscheine`, `statistik_*`, `test_heute_loeschen`;
  - „glavna igra i njezine Regio lige“ preko `spiele.haupt` umjesto `'de'` / `'de-regio-%'` (lige: tablica, statistika, odgovori, `meine_ligen_heute`, `regio_offen`);
  - zadana igra `standard_spiel()` umjesto `'de'` (`recht`, `complete_hin/rueck`, `upsert_day`, `meine_statistik`, `meine_fahrt_gleich`, `spieler_karte`, `fs_alle_fahrten`, `fs_fahrten_fenster`).
- **Nijedna živa funkcija više nema upisan `'Europe/Berlin'`** (provjereno skriptom); `'de'` ostaje samo kao zadana vrijednost parametra u potpisima
  (`reisen_*`, `bahnhof_*`) i kao zadnja rezerva u `standard_spiel()`.
- **Ponašanje se ne mijenja** – sve igre su danas `de` / Europe/Berlin.

**44-03b – `supabase/migrations/Done/20261128110100_sprint44_03b_duell_spiel.sql`:** stupac `spiel` u `duelle`, `duell_suche`, `duell_wertung`
(zadano `standard_spiel()`); svi upisi u te tablice imaju popis stupaca (provjereno) – postojeće funkcije rade kao prije.

**Provjera:** parser Postgresa (pglast): 44-03a 41 izjava + 35 PL/pgSQL tijela, 44-03b 7 izjava – bez greške. Kod igre se ne mijenja (bez builda i deploya).

**Svjesno ostavljeno (za kasnije):**
- 42 funkcije zovu `game_today()` bez igre (zadana zona) – prelaze na `game_today(igra)` najkasnije s prvom igrom izvan srednjoeuropske zone (npr. en-GB).
- „Sve vožnje dana“ za besplatni Fahrschein (`fs_alle_fahrten`, `fs_fahrten_fenster`) i redak glavne igre u Erfolgima: zadana igra – **44-05** (igre igrača, do 3).
- Zona u kodu (`web/lib/fahrt.ts` `ZEITZONE`, funkcija `fahrt`, `Fahrscheine.tsx`, skripte) – uz 44-07 (skripte po igri) ili posebno; danas čita zonu igre gdje je već bilo (Sprint 37).
- Nova Regio igra u bazi mora dobiti `haupt` (redak u `spiele`) – uz 44-07 (skripte, sinkronizacija `spiele.yaml` → baza).

**Kresimir pokreće (SQL Editor, ovim redom):**
1. `migrations/Done/20261128110000_sprint44_03a_spiel_zone.sql`
2. `migrations/Done/20261128110100_sprint44_03b_duell_spiel.sql`

Kod igre nije mijenjan – build i deploy nisu potrebni.

**Kresimir testira** (sve mora raditi **isto kao prije**):
1. Vožnja dana (Hinfahrt do kraja), Tagesbilanz; Fahrtenbuch – današnji i jučerašnji dan.
2. Regio liga: otvorena / zatvorena kao prije (danas otvorene lige u redu liga na Heute).
3. Freundesliga: tablica danas i jučer, Regio čipovi u tablici, statistika lige, mjesečna tablica Bahnpunkte.
4. Fahrscheine: stanje i „ovaj mjesec“ u Fahrgastu; Duell (izazov, odigrati) – Fahrschein se troši kao prije.
5. Erfolge / Bahnpunkte: stranica Erfolge, „+… Bahnpunkte“ u Tagesbilanzu; admin → Erfolge → „Alle neu berechnen“ bez greške.
6. Admin → Statistik i Statistik → Fahrscheine: brojke kao prije; nazivi liga „WieWeit? …“.
7. Provjera u SQL Editoru (po želji): `select public.standard_spiel(), public.standard_zone(), public.spiel_zone('de-regio-nord'), public.spiel_haupt('de-regio-nord'), public.regio_offen();`
   → `de`, `Europe/Berlin`, `Europe/Berlin`, `de`, popis današnjih Regio liga.

**Stanje:** SQL 44-03a i 44-03b izveden (Kresimir, 28. 11.). Provjera u SQL Editoru ✅: `de` · `Europe/Berlin` · `Europe/Berlin` · `de` ·
`["de-regio-bayern","de-regio-ost","de-regio-west"]` (Regio lige otvorene taj dan – nova `regio_offen` preko `spiele.haupt` radi).

### 44-04 – adrese: igra na `/de/`, ulaz preko `/` i poddomena (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

**Što je napravljeno** (kopije prije izmjene: `B_App/_tmp/44-04_vorher/`):
- **`content/spiele.yaml`:** glavna igra `pfad: "/de/"` (prije „/“), `einstieg: wieweit` (poddomena-ulaz), novo `domain: wieweit.com`.
  `spiele.mjs` / `build-data.mjs` prenose `einstieg` i `domain` u podatke igre (Worker ih čita pri deployu).
- **Igra:** nova stranica `app/de/page.tsx` (igra kao dosad, liga iz adrese – `?liga=` radi i dalje); `app/page.tsx` (`/`) je samo rezervno
  preusmjeravanje u pregledniku (lokalni razvoj bez Workera), uz zadržan upit i `#`. Adresa glavne igre u pregledniku je `/de/` (`adresseSetzen`).
  Igra pamti igru u kolačiću `wieweit_start` (`startMerken` u `lib/liga.ts`). Poveznice pozivnice u Freundesligu i duela vode u igru lige:
  `…/de/?einladung=KOD`, `…/de/?duell=KOD` (`startPfad()`).
- **Worker:** `run_worker_first: ["/"]` (samo „/“ ide Workeru prije statičnih datoteka – ostale datoteke kao dosad). `/` → **302** na:
  zapamćenu igru (kolačić) → igru po jeziku preglednika (`Accept-Language`, točan jezik pa osnovni: `de-AT` → de-AT igra, inače de) → prvu glavnu igru;
  **upit ostaje** – stare poveznice `/?duell=…`, `/?einladung=…`, `/?ansicht=…`, `/?tag=…` i dalje rade. Poddomena-ulaz `<einstieg>.wieweit.com/`
  → `https://wieweit.com/<igra>/` samo za igre koje postoje (O5); `test.`, `admin.`, `auth.`, `mail.`, `www.` i nepoznate poddomene se ne diraju.
  Zaglavlje stranica Workera (logo, Heute, Freunde, Duell, ?, Konto) i stranica „nije pronađeno“ vode izravno na `/de/…`; sitemap: `/de/` umjesto `/`.
- **PWA:** manifest ostaje `start_url: "/"`, `scope: "/"` – instalirana aplikacija kreće na `/`, Worker je šalje u zapamćenu igru; promjena jezika
  ostaje unutar aplikacije. Bez novog upita „Review app name update“.
- Impressum / Datenschutz ostaju na `/impressum/`, `/datenschutz/` (poveznica „natrag“ na `/` → zapamćena igra).

**Provjera:** `tsc --noEmit` web ✅, worker ✅; `npm run texte:pruefen` ✅. Ništa nije pokrenuto.

**Svjesno ostavljeno:**
- Poddomene-ulazi rade samo za „/“ (npr. `wieweit.wieweit.com/`); dublje putanje na poddomeni nisu preusmjerene (Worker dobiva samo „/“ – inače bi
  svaka datoteka igre prolazila kroz Worker).
- **Cloudflare za poddomene se sada ne postavlja:** `wieweit.com` još nije igra (zatvoreni test je na `test.wieweit.com`). Kod objave (Sprint 50/51):
  DNS `*` (proxied) + ruta Workera `*.wieweit.com/*` (ili svaka poddomena-ulaz kao Custom Domain).
- Stranice Workera su i dalje samo njemačke putanje (`/de/reisen/…`); `/hr/reisen/…` dolazi s prvom drugom igrom.

**Kresimir pokreće:**
1. **Supabase → Authentication → URL Configuration → Redirect URLs:** dodati `https://test.wieweit.com/**` (ako već nije – pokriva `/de/` i Regio
   `/de/regio/…`; prijava Googleom se vraća na adresu na kojoj je igrač). Za lokalni razvoj isto `http://localhost:3000/**` ako se koristi.
2. `web/`: `npm run build` (uključuje `npm run data`) → `worker/`: `npm run deploy`.

**Kresimir testira:**
1. `test.wieweit.com/` → odmah `test.wieweit.com/de/`; igra radi (vožnja, Tagesbilanz, Duell, Freunde, Fahrgast). Adresa ostaje `/de/`.
2. Stare poveznice: `test.wieweit.com/?ansicht=fahrgast` → `/de/?ansicht=fahrgast` (otvori Fahrgast); stara pozivnica `/?einladung=KOD` i
   duel `/?duell=KOD` rade.
3. Nova pozivnica / duel (Teilen): poveznica glasi `…/de/?einladung=…` / `…/de/?duell=…` i radi.
4. Regio liga: `/de/regio/nord/` kao prije; promjena lige u redu liga mijenja adresu `/de/` ↔ `/de/regio/<ime>/`.
5. Odjava → prijava Googleom → povratak na `/de/` prijavljen; prijava kodom e-poštom.
6. Reisen / Bahnhof (Worker): logo i navigacija vode na `/de/…`; „Jetzt spielen“ vodi na `/de/`.
7. Instalirana PWA na mobitelu: otvara se i radi (kreće s `/`, završi na `/de/`).
8. (po želji) `test.wieweit.com/sitemap.xml` – prvi redak `/de/` (samo ako je indeksiranje uključeno).

**Stanje:** build + deploy, Supabase Redirect URLs – Kresimir 29. 11.: „sve radi“.

### 44-05 – profil igrača: jezik sučelja i do 3 igre (Claude Code, 29. 11. 2026) – ✅ kod gotov, **čeka SQL**

**Što je napravljeno** (kopije prije izmjene: `B_App/_tmp/44-05_vorher/`):
- **Migracija `supabase/migrations/Done/20261129100000_sprint44_05_profil_sprachen.sql`:**
  - `profiles.ui_sprache` (null = jezik igre, O2; oblik `de-DE`) i `profiles.spiele` (glavne igre igrača redom, 1–3; null = zadana igra).
  - `meine_spiele(user)` – igre igrača (samo postojeće glavne igre), bez izbora zadana igra.
  - `sprachen_einstellen(ui, spiele)` – igrač sprema oboje; baza provjerava (najviše 3, samo postojeće aktivne glavne igre, bez ponavljanja);
    greške kao kodovi `sprache:…` (44-02).
  - „Sve vožnje dana“ za besplatni Fahrschein i prozore (`fs_alle_fahrten`, `fs_fahrten_fenster`) = **igre igrača + njihove danas otvorene Regio lige**
    (prije: zadana igra); Erfolgi po igri (`mein_fortschritt`) – redak za svaku igru igrača. Prepisano iz zadnje definicije, samo izraz igre.
  - Parser (pglast): 10 izjava, 5 PL/pgSQL tijela – bez greške.
- **Fahrgast → novi odjeljak (ispod Heimata, `#fg-sprache`):** „Sprache der Oberfläche“ (Wie das Spiel / jezici iz `web/texte/`, nazivi na
  samom tom jeziku – `Intl.DisplayNames`, bez prijevoda) i „Deine Sprachen“ (zastava + jezik igre; ✕ samo kad ih je više; „+ Sprache“ **samo kad
  postoji igra koju igrač još nema** – pravilo dodirljivosti, danas se zato ne prikazuje). Obje opcije s ⓘ (`tipp.ui_sprache`, `tipp.meine_spiele`).
  Promjena jezika sučelja sprema se u profil i iznova učita igru.
- **Usklađivanje među uređajima:** pri pokretanju igra pročita profil; ako je jezik sučelja izabran na drugom uređaju, preuzme ga (jedno ponovno
  učitavanje; `xx` ostaje samo u pregledniku). Popis jezika sučelja: `npm run data` piše `public/daten/texte/index.json`.
- **Zastavice u zaglavlju** (`Teile.tsx` `SpielFlaggen`, stil u `kopf.css`): do 3, **prikazuju se tek kad igrač ima više od jedne igre** (danas
  nikad); dodir = druga igra u istoj aplikaciji.
- Tekstovi: 12 novih ključeva (`fahrgast.*`, `tipp.*`, `kopf.*`, `db.sprache_*`).

**Provjera:** `tsc --noEmit` web ✅, worker ✅; `npm run texte:pruefen` ✅; SQL parser ✅. SQL nije izveden.

**Kresimir pokreće (ovim redom):**
1. `web/`: `npm run build` → `worker/`: `npm run deploy` (igra radi i prije migracije – odjeljak „Sprache“ tada javlja grešku pri spremanju).
2. **SQL Editor:** `migrations/Done/20261129100000_sprint44_05_profil_sprachen.sql`.

**Kresimir testira:**
1. Fahrgast → ispod Heimata: „Sprache der Oberfläche“ (Wie das Spiel · Deutsch (Deutschland)) i „Deine Sprachen“: 🇩🇪 Deutsch (Deutschland), bez ✕ i bez „+ Sprache“.
   ⓘ uz obje opcije otvara objašnjenje.
2. Izabrati „Deutsch (Deutschland)“ → igra se iznova učita, sve isto (njemački); drugi uređaj (isti račun) nakon otvaranja isto. Natrag na „Wie das Spiel“.
3. Zaglavlje: nema zastavica (jedna igra).
4. Fahrscheine: besplatni Fahrschein za „sve vožnje dana“ i prozori (Frühzug/Pendlerzug) kao prije; Erfolge stranica kao prije.
5. (po želji) SQL Editor: `select public.meine_spiele(id), ui_sprache, spiele from public.profiles limit 5;` → `{de}`, prazno, prazno.

**Stanje:** build + deploy i SQL 44-05 izvedeni (Kresimir, 29. 11.).

### 44-06 – admin: jezik sučelja i igra koja se administrira (Claude Code, 29. 11. 2026) – ✅ kod gotov, **čeka SQL**

Temelj prema odj. 4 H (uloge, delegiranje i nova admin aplikacija – Sprint 45). Kopije prije izmjene: `B_App/_tmp/44-06_vorher/`.
- **Migracija `supabase/migrations/Done/20261129110000_sprint44_06_admin_sprache_spiel.sql`:**
  - `admins.ui_sprache` (null = de-DE) i `admins.spiele` (glavne igre koje admin smije, s Regio ligama; null = sve – Kresimir).
  - `admin_spiel_erlaubt(igra)`, `admin_review_erlaubt(odgovor)`, `admin_ich()` (jezik + igre koje admin smije, s jezikom i zonom),
    `admin_ui_sprache_setzen(jezik)`.
  - **Red za pregled po igri:** `admin_queue` (+ stupac `spiel`, parametar `p_spiel`) i `admin_pending_count(p_spiel)` – samo igre koje admin smije;
    zbog novog potpisa drop + create, prava kao prije (03a/03g).
  - Radnje nad odgovorom (`admin_decide`, `admin_frage`, `admin_lustig`, `admin_vorschlaege` po stavci) provjeravaju igru; izbor igre u Statistiku
    (`admin_statistik_spiele`) samo igre koje admin smije. Prepisano iz zadnje definicije – dodane samo provjere/filtar.
  - Parser (pglast): 20 izjava, 11 PL/pgSQL tijela – bez greške.
- **Admin (lokalno):** u zaglavlju **izbor igre** („Alle Spiele“ / igra; pamti se u pregledniku) i **izbor jezika sučelja** (nazivi na samom jeziku;
  pamti se u admin računu – drugi uređaj ga preuzme; `?sprache=xx` i dalje radi). **Oba izbornika vidljiva tek kad postoji više od jedne mogućnosti**
  (danas jedna igra i jedan jezik → skriveni; isto načelo kao zastavice u igri). Moderacija i broj otvorenih po izabranoj igri; Statistik predizabere
  igru iz zaglavlja. **Zona u adminu = zona izabrane igre** (`adminZone()`; `Europe/Berlin` samo kao rezerva) – datumi, „Stand“, zadani „ab“.
- Tekstovi: `admin.spiel_alle`, `admin.spiel_aria`, `admin.sprache_aria`; `npm run texte:admin` pokrenut.

**Provjera:** `npm run texte:pruefen` ✅; `node --check` admin skripti ✅; SQL parser ✅. Igra nije mijenjana (bez builda i deploya).

**Svjesno ostavljeno (Sprint 45 / 45-03 uloge):** Partner, Sponsoren, Fahrscheine, Einstellungen i Erfolge se ne filtriraju po igri (Einstellungen,
Erfolge i Fahrscheine su zajednički za sve igre); ograničenje admina na igre u tim dijelovima i uloge dolaze s novom admin aplikacijom.

**Kresimir pokreće (ovim redom – admin s novim kodom treba novu funkciju):**
1. **SQL Editor:** `migrations/Done/20261129110000_sprint44_06_admin_sprache_spiel.sql`.
2. Admin lokalno: osvježiti stranicu (Ctrl+F5).

**Kresimir testira:**
1. Admin: prijava, Moderation (popis, broj otvorenih u zaglavlju, odluka, alias, zurück, LLM-Hilfe) radi kao prije.
2. Zaglavlje: nema izbornika igre i jezika (jedna igra, jedan jezik).
3. Statistik, Partner, Einstellungen, Erfolge – kao prije; datumi i „Stand“ isto vrijeme kao prije.
4. `?sprache=xx` → admin u zagradama; `?sprache=` → normalno.
5. (po želji) SQL Editor: `select public.admin_ich();` (kao admin u adminu nije moguće iz Editora – Editor nije admin; dovoljno je da admin radi).

**Stanje:** SQL 44-06 izveden (Kresimir, 29. 11.).

### 44-07 – skripte i sadržaj po igri (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

**Odluka Kresimira (29. 11. 2026):** pravilo imena po prijedlogu – glavna igra `de` zadržava sve putanje; nova glavna igra `<id>` ima svoje datoteke
po istom pravilu; **id pitanja nove igre `kat_<id>_e01_GG_PP_QQ`** (prefiks od 2 slova = glavna igra, dulji = regija).

**Što je napravljeno** (kopije prije izmjene: `B_App/_tmp/44-07_vorher/`):
- **`web/scripts/spiele.mjs` – `spielPfade(igra)`: jedino mjesto za putanje sadržaja** (točke, mreža, tekstovi kolodvora, karta, pravila, Katalog, plan,
  duel-pitanja), `hauptSpiele()`, `hauptVon()`; `spielKonfig` za bilo koju glavnu igru (trokut iz `spiele.yaml` → `dreieck`, zadano 700/1000/450).
- **`katalog.mjs`:** `katalog-<igra>/` i id `kat_<igra>_e01_…` za drugu glavnu igru (`katIdTeile`, `katPfad`, `katalogLaden(…, regio, igra)`).
- **`plan.mjs`:** `--spiel <glavna igra>` (zadano de; Regio i dalje `plan:regio`), putanje i trokut iz igre.
- **`build-data.mjs`:** ugrađena igra = prva glavna igra iz `spiele.yaml` (de); Katalog, tekstovi kolodvora i točke svih glavnih igara; pitanja s
  rute po igri. **`plan-regio`:** Katalog glavne igre regije. **`pruefen`:** Katalog svake glavne igre. **`supabase-duell`:** grupe Kataloga glavne igre
  pitanja i `--spiel <igra>` (samo pitanja te igre, glavna igra s Regio ligama). **Worker `vorbereiten.mjs`:** karta svake igre po pravilu imena.
- `content/spiele.yaml`: pravilo imena opisano u zaglavlju (za autora nove igre).

**Provjera:** `tsc --noEmit` web ✅; `node --check` svih izmijenjenih skripti ✅; **usporedba staro/novo bez pisanja datoteka:** `spielKonfig` svih 6 igara i
Katalog (de 1440, Regio 600 + 4 × 300 pitanja) – **identično**. `npm run data` / `plan` nisu pokretani.

**Svjesno ostavljeno:**
- `testdaten.mjs` (testni podaci za zatvoreni test) ostaje samo za de i njegove Regio lige – razvojni alat.
- Skripte editora (uvoz, procjena, duel, posjećenost s `<jezik>.wikipedia.org`) → **44-08** (editor).
- Python alati za mrežu i kartu nove igre (`tools/netz.py`, karta) – kad nastane prva nova igra; stranice Workera za drugu igru (`/hr/reisen/…`) isto.

**Kresimir pokreće:** ništa obavezno – sljedeći uobičajeni `npm run build` (uključuje `npm run data`) koristi nove skripte.
Po želji provjera: `web/`: `npm run pruefen` (0 grešaka kao prije) i `npm run supabase:duell -- --trocken --spiel de`.

**Kresimir testira:** pri sljedećem buildu igra izgleda i radi kao prije (dani, pitanja, Regio lige, Reisen/Bahnhöfe).

### 44-08a – editor: izbor igre i skripte editora po igri (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

Kopije prije izmjene: `B_App/_tmp/44-08_vorher/`.
- **`editor/lib/katalog.mjs`:** igra čiji se sadržaj uređuje – **`--spiel <igra>`** (de, de-regio-nord …, kasnije hr; ili `WIEWEIT_SPIEL`), zadano prva
  glavna igra; `--regio <ime>` ostaje kao kratica. Putanje iz `spielPfade` (44-07): Katalog, Katalog glavne igre (grupe), plan, prefiks id-a,
  izvorne liste (`source-liste/<JEZIK-ZEMLJA>` = DE-DE, Regio `<JEZIK>-<liga>` = DE-R1); dan po zoni igre; Tag 1 iz `spiele.yaml`.
- **Editor:** naslov pokazuje igru („Editor · WieWeit? Regio Nord · izdanje 01“); zalihe računaju Katalog glavne igre i dane od početka **te** igre
  (Regio: od 20. 11. – prije upisano 16. 11.); konzola pri pokretanju javlja mapu i igru.
- **Skripte editora:** `import`, `schaetzung` i `pageviews` slijede `--spiel`; **posjećenost s Wikipedije jezika igre** (`de` → de.wikipedia.org;
  predmemorija za drugi jezik zasebno `.cache/wiki_<jezik>.json`); `duell` – popis liga i izvori pojmova iz `spiele.yaml` (bez upisanih regija);
  moderacija → YAML traži pitanje preko zajedničkog `katPfad` (i `kat_<igra>_…`).
- `editor/README.md`: upute za `--spiel`.

**Provjera:** `node --check` svih izmijenjenih datoteka ✅; vrijednosti za `de`, `--regio nord`, `--spiel de-regio-bayern` (samo čitanje) iste kao prije
(`content/katalog/e01`, `kat_e01_`, `DE-DE`; `katalog-regio/nord/e01`, `kat_nord_e01_`, `DE-R1`); nepoznata igra → jasna greška. Editor nije pokretan.

**Kresimir pokreće:** ništa obavezno. Po želji: `editor/`: `npm run editor` (naslov „Editor · WieWeit? · izdanje 01“), `npm run editor -- --regio nord`.

**Editor na webu i poseban git za pitanja – odluka Kresimira 29. 11. 2026** (Sprint 46; zapisano u `46_Sprint_Editor_aplikacija.md`).

**Tekstovi sučelja editora u datoteku jezika (44-08b) – odluka Kresimira 29. 11. 2026: u Sprintu 46** (nova editor aplikacija od prvog dana s
tekstovima u datoteci jezika; sada se ne izvlači iz koda koji se ionako prepisuje). Bilješka u `46_Sprint_Editor_aplikacija.md`.

### 44-09 – tekstovi Erfolga po jeziku u bazi (Claude Code, 29. 11. 2026) – ✅ kod gotov, **čeka SQL**

Prema odluci O3 (baza po jeziku – admin ih ionako uređuje). Kopije prije izmjene: `B_App/_tmp/44-09_vorher/`.
- **Migracija `supabase/migrations/Done/20261129120000_sprint44_09_erfolg_texte.sql`:**
  - nova tablica **`erfolg_texte`** (familie, sprache, name, text, text_eins, hinweis; prazno = osnova); osnova ostaje u `erfolg_familien` (de-DE).
  - `erfolg_text(familie, jezik, polje)`, `ui_sprache_von(igrač)` (profil, inače jezik prve igre), `erfolg_basis_sprache()` = de-DE.
  - Igrač vidi tekst na **svom jeziku sučelja**: `mein_fortschritt`, `erfolge_neu` (proslava), `fahrt_punkte` (Tagesbilanz), `abzeichen_info` (značke –
    jezik onoga tko gleda). Javna stranica: **`erfolge_oeffentlich(p_sprache)`** (drop + create, prava anon/authenticated kao prije).
  - Admin: `admin_erfolge` uz osnovu vraća i prijevode (`texte`); `admin_erfolg_setzen` s `sprache` (≠ de-DE) sprema u `erfolg_texte`, osnova se tada ne dira.
  - Prepisano iz zadnje definicije (57 promijenjenih redaka, pregledani); parser: 19 izjava, 10 PL/pgSQL tijela – bez greške.
- **Worker:** stranice `/de/erfolge/…` šalju jezik stranice (`p_sprache` = jezik sučelja iz kolačića, inače jezik igre).
- **Admin → Erfolge:** izbor jezika teksta (vidljiv tek kad postoji više jezika); na drugom jeziku polja pokazuju prijevod, a osnova je u placeholderu.
  Tekst `admin.ef_sprache_aria`; `npm run texte:admin` pokrenut.

**Provjera:** `tsc --noEmit` web ✅, worker ✅; `npm run texte:pruefen` ✅; `node --check` admin ✅; SQL parser ✅.
(Usput: generator je jednom pročitao vlastiti već kopirani izlaz kao izvor – uhvaćeno, generator sada preskače svoju datoteku; spremljena je ispravna verzija.)

**Kresimir pokreće (ovim redom – Worker i admin trebaju novu funkciju):**
1. **SQL Editor:** `migrations/Done/20261129120000_sprint44_09_erfolg_texte.sql`.
2. `web/`: `npm run build` → `worker/`: `npm run deploy`.
3. Admin lokalno: osvježiti (Ctrl+F5).

**Kresimir testira** (sve isto kao prije – nema prijevoda):
1. Igra: Fahrgast → kartica Erfolge i stranica Erfolge (nazivi, opisi, tajne i Andenken), proslava nakon vožnje, „+… Bahnpunkte“ u Tagesbilanzu, značke uz ime.
2. Worker: `/de/erfolge/` i jedna stranica Erfolga.
3. Admin → Erfolge: popis i spremanje (npr. promijeniti i vratiti tekst jednog Erfolga); nema izbornika jezika.
4. (po želji) SQL Editor: `select public.erfolg_text('fahrten', 'hr-HR', 'name'), public.erfolg_text('fahrten', 'de-DE', 'name');` → isti njemački naziv
   (prijevoda nema → osnova).

---

## Sprint 44 – zaključak (29. 11. 2026)

Kod svih podsprintova je gotov: 44-01 … 44-07, 44-08a i 44-09. Tekstovi editora (44-08b) idu odlukom Kresimira u Sprint 46. **Svi SQL-ovi izvedeni**
(44-09: Kresimir 29. 11.); build + deploy za 44-07/44-09 kod sljedeće objave. Testovi 44-02 … 44-09 idu s ostalim testovima na kraju izmjena (41/42).

**Kada je gotovo (odj. 6) – stanje:**
1. ✅ Igra, Worker i admin rade na njemačkom; glavna igra na `/de/`, stare adrese preusmjeravaju (44-04).
2. ✅ Pseudo-jezik `xx` u igri, na Workeru i u adminu (44-01) – Impressum/Datenschutz su statični (jezik s putanjom kasnije).
3. ✅ Novi jezik sučelja = jedna datoteka u `web/texte/` (igra, Worker, admin); editor – Sprint 46.
4. ✅ Nova igra = redak u `spiele.yaml` + sadržaj po pravilu imena + skripte s `--spiel` (44-07, 44-08a); Python alati za mrežu/kartu i stranice Workera
   za drugu igru – kad nastane prva nova igra.
5. ✅ Admin: jezik sučelja i igra biraju se odvojeno; red za pregled po igri (44-06); ostali dijelovi admina po igri – Sprint 45.
6. ✅ Poruke iz baze su kodovi (44-02); zona iz igre (44-03a) – `game_today()` bez igre ostaje zona glavne igre dok ne dođe igra izvan srednjoeuropske zone.
7. ✅ Poddomene-ulazi u kodu (44-04); Cloudflare (DNS `*`, ruta) kod objave (50/51).

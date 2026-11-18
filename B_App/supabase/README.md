# Supabase – Wie weit?

Odluke o hostingu (17. 11. 2026): stranica ostaje statična (Cloudflare), pravila provodi baza (Supabase, Frankfurt),
odgovori se provjeravaju na serveru, računi glase na dabrory.games.

- Projekt: **wieweit-dev** (organizacija dabrory.games, Free, Central EU / Frankfurt)
- URL: `https://fjbgvvpywfjjprdkdnxv.supabase.co`
- Ključevi: **publishable** (`sb_publishable_…`) smije u preglednik; **secret** (`sb_secret_…`) samo u `web/.env.local`
  (ne ide u git, nikad s prefiksom `NEXT_PUBLIC_`), nikad u chat.

## Struktura

```
supabase/
  migrations/   SQL promjene baze, redom po imenu (datum_vrijeme_opis.sql) – pokreću se jednom, redom, u SQL Editoru
  templates/    njemački predlošci e-pošte za Supabase Auth (kod za prijavu)
  functions/    Edge Functions: fahrt/ (igra), _shared/ (kopija web/lib + podaci, npm run supabase:sync)
  config.toml   postavke CLI-ja (verify_jwt za fahrt)
```

## Sprint 02a – baza

Tablice (`migrations/20261117170000_sprint02_basis.sql`):

| tablica | sadržaj | tko čita |
|---|---|---|
| `profiles` | jedan redak po korisniku (i anonimnom), jezik, vremenska zona | samo vlasnik |
| `daily_offers` | dan: datum, Tag N, 3 stanice, javni dio (pitanja **bez** odgovora) | svi, samo objavljeni dani do danas |
| `daily_offer_content` | puni dan s odgovorima | samo server |
| `journeys` | službena vožnja: jedna po korisniku i danu (`unique (owner_id, daily_offer_id)`) | samo vlasnik |
| `journey_answers` | svi odgovori službene vožnje (sirovi upis, prepoznavanje, km) | samo vlasnik |
| `journey_events` | neizmjenjivi trag (Hin dovršen, Rück dovršen, preračun, promjena vlasnika) | samo vlasnik |

Upisuju samo serverske funkcije (`complete_hin`, `complete_rueck`, `upsert_day`), koje smije zvati samo `service_role`.
Službena je prva **dovršena** Hinfahrt: redak u `journeys` nastaje tek pri dovršetku; ako je drugi uređaj bio brži,
`complete_hin` vraća `other_device` i njegovu vožnju. Ponovljena predaja s istim `request_id` vraća `repeat`.

## Postavljanje (jednom)

1. Supabase → **SQL Editor** → New query → zalijepi cijeli `migrations/20261117170000_sprint02_basis.sql` → **Run**.
   Očekivano: „Success. No rows returned“.
2. Supabase → **Project Settings → API Keys** → secret key (`sb_secret_…`) → u `web/.env.local` upiši
   `SUPABASE_SECRET_KEY=sb_secret_…` (redak već postoji, samo ga dopuni).
3. U `B_App/web`: `npm run data`, zatim `npm run supabase:tage -- --trocken` (pregled), pa `npm run supabase:tage`.
   Šalje dane od danas nadalje; `--alle` i prošle, `--entwurf` kao skicu.
4. Provjera u Supabaseu: **Table Editor → daily_offers** ima retke, `public_day` nema `antworten`.

Nakon svake promjene plana ili kategorija: `npm run data` pa `npm run supabase:tage`. Dan koji već ima službene
vožnje baza ne mijenja (preračun bi se pokvario).

## Sprint 02b – Edge Function `fahrt`

`functions/fahrt/index.ts` – jedna funkcija, četiri akcije (POST, JWT igrača):

| akcija | što radi | sprema |
|---|---|---|
| `antwort` | prepoznaje upisani odgovor (isto kao igra) i vraća samo rezultat: pogodak + vozilo, „Meinst du?“, višeznačno, ništa | ništa |
| `hin` | iz sirovih upisa ponovno izračuna cijelu Hinfahrt (km, Endstation, polja, %) i atomski je sprema kao službenu | `journeys`, `journey_answers`, `journey_events` |
| `rueck` | isto za Rückfahrt, samo uz vlastitu službenu Hinfahrt i nakon čekanja (4 h / 1 h, start do 23:30, Europe/Berlin) | isto |
| `fahrt` | vraća vlastitu službenu vožnju dana s rješenjima (za drugi uređaj) | ništa |

Klijent nikad ne šalje rezultat, samo što je igrač upisao (`eingabe`, prihvaćen „Meinst du?“, krivi pokušaji).
Rješenja (puni popisi) vraćaju se tek uz dovršenu vožnju. Ponovljena predaja s istim `request_id` ne stvara duplikat.

Zajednička logika: `functions/_shared/lib/` je **kopija** `web/lib/` (`erkennen.ts`, `felder.ts`, `netz.ts`, `fahrt.ts`, `typen.ts`),
a `functions/_shared/spieldaten.ts` su pravila, mreža i površine polja iz `web/data/spiel.json`. Kopije se ne uređuju ručno.
**Nakon svake promjene u `web/lib/` ili `content/regeln.yaml`/mreži:** `npm run data`, `npm run supabase:sync`, pa ponovno deploy.

### Postavljanje funkcije (prvi put)

Iz `B_App\web`:
```
npm run data
npm run supabase:sync
```
Iz `B_App` (mapa u kojoj je `supabase\`):
```
npx supabase login
npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api
npx supabase secrets set WIEWEIT_TESTMODUS=1 --remote=fjbgvvpywfjjprdkdnxv
```
- `login` otvori preglednik (prijava na Supabase račun dabrory.games) – samo prvi put.
- `npx` preuzme Supabase CLI u privremenu mapu (ne dira `package.json`); `--use-api` = bez Dockera.
- `WIEWEIT_TESTMODUS=1` (samo razvoj): brojevi kao odgovori i Rückfahrt bez čekanja, kao Testmodus u igri.
  **Prije puštanja:** `npx supabase secrets unset WIEWEIT_TESTMODUS --remote=fjbgvvpywfjjprdkdnxv`.
- Provjera: Supabase → **Edge Functions** → `fahrt` je na popisu (status Active).

Sljedeći put dovoljno je `npm run supabase:sync` (iz `web`) i `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (iz `B_App`).

## Sprint 02c – igra ↔ Supabase

**Prekidač (`web/.env.local`):** igra radi u **Supabase načinu** kad postoje `NEXT_PUBLIC_SUPABASE_URL` i
`NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`. Za lokalni prototip (popisi u pregledniku, ništa se ne šalje, svi dani) dodaj
`NEXT_PUBLIC_WIEWEIT_LOKAL=1` i ponovno pokreni `npm run mobil`. Isto pravilo čitaju `lib/server.ts` i `scripts/build-data.mjs`.

U Supabase načinu:
- `npm run data` piše `data/spiel.json` **bez popisa odgovora** (samo `anzahl_antworten`); puni podaci idu u
  `data/spiel-voll.json` (ne ide u preglednik ni u git) – iz njega čitaju `supabase:tage` i `supabase:sync`.
- Pri prvom otvaranju igra napravi **anonimnu sesiju** (`lib/server.ts`, ključ `wieweit-auth` u localStorage).
- Svaki upis prepoznaje server (`antwort`); pogodak vrati ime i rijetkost odgovora, pa igra vozilo i km računa kao i prije.
- Kraj Hinfahrta / Rückfahrta → predaja (`hin` / `rueck`) s novim `request_id`; dok se ne potvrdi, paket čeka u
  localStorage i šalje se ponovno istim `request_id` (gumb „Erneut senden“ ili pri sljedećem otvaranju).
- Stanja: „Wird gespeichert …“, „✅ Offizielle Fahrt gespeichert“, „Deine offizielle Fahrt wurde bereits auf einem anderen
  Gerät abgeschlossen“, „🎈 Nur zum Spaß“ (svaka runda nakon službene i svaki dan osim današnjeg), „Nicht gespeichert“.
- Pri otvaranju dana igra pita server za službenu vožnju (`fahrt`) – drugi uređaj s istim računom vidi istu vožnju.
  (Anonimni igrač je vezan uz preglednik; dijeljenje između uređaja dolazi s prijavom e-poštom/Googleom.)
- Rückfahrt se može pokrenuti tek kad je Hinfahrt spremljena.
- Poznato ograničenje: pitanja (bez odgovora) svih dana su još u `spiel.json`; dohvaćanje dana iz `daily_offers` kasnije.

## Sprint 02 – račun (e-pošta s kodom)

Odluke Kresimira (17. 11. 2026):
- **Prijava samo e-poštom, 6-znamenkastim kodom** (bez lozinke). Google/Apple tek ako ih igrači budu tražili.
  Igra ostaje igriva bez računa (anonimno, na jednom uređaju).
- **Spajanje:** isti dan na dva identiteta → službena ostaje **ranije dovršena** vožnja; mlađa ostaje spremljena kao
  „nicht offiziell“ (`journeys.superseded_at`) i ne broji se nigdje.
- **E-pošta igre (odluka 17. 11.):** automatske poruke preko **Scaleway Transactional Email** (Francuska, EU) s poddomene
  `mail.wieweit.com` (`noreply@mail.wieweit.com`, odvojen ugled od glavne domene); ljudska pošta `kontakt@wieweit.com`
  preko **Google Workspace Business Starter** (glavna domena wieweit.com). Ne preko info@dabrory.games ni Apple pošte.

Tok (`web/lib/server.ts`, `web/components/Konto.tsx` – u „Mehr“ i kratko u Tagesbilanz):
1. Anonimni igrač upiše e-poštu → `updateUser({ email })` → kod (predložak „Change Email Address“) → **isti identitet**
   postaje račun, povijest ostaje.
2. Ako e-pošta već ima račun (drugi uređaj) → prijava kodom (`signInWithOtp`, predložak „Magic Link“) → stara anonimna
   sesija ovog uređaja dokazuje vlasništvo (`zusammenfuehren`) → `merge_accounts` prebaci vožnje na račun.
   Ako se prekine, spajanje se ponovi pri sljedećem otvaranju igre.
3. „Abmelden“ → uređaj dalje igra anonimno.

Migracija: `migrations/20261117200000_sprint02_konto.sql` (`superseded_at`, partial unique index, `merge_accounts`,
nove verzije `complete_hin` / `complete_rueck`). Edge Function: akcija `zusammenfuehren`.

### Postavljanje

1. **SQL Editor:** pokrenuti `migrations/20261117200000_sprint02_konto.sql`.
2. **Funkcija:** `npm run supabase:sync` (iz `web`), pa `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (iz `B_App`).
3. **Scaleway Transactional Email** (console.scaleway.com, račun dabrory.games):
   - Transactional Email → Add domain **`mail.wieweit.com`** (regija Paris) → DNS zapise (SPF, DKIM, DMARC, MX `10 blackhole.tem.scaleway.com`) koje pokaže
     upisati u Cloudflare (zona wieweit.com, imena relativno: npr. `mail`, `_dmarc.mail`) → pričekati potvrdu.
   - IAM → Application `wieweit-supabase-smtp` + policy `wieweit-smtp-senden` s **samo `TransactionalEmailEmailSmtpCreate`**
     na projektu `wieweit` (`…EmailApiCreate` vrijedi samo za REST API – sa SMTP-om daje `535 5.7.8 Permission denied`).
   - IAM → API key za tu aplikaciju (secret key nikad u chat). **Istječe 18. 11. 2027.** (najviše 1 godina u organizaciji) –
     prije toga novi ključ i nova lozinka u Supabase SMTP, inače prijava kodom prestaje raditi.
4. **Supabase → Authentication → Emails → SMTP Settings** → Enable custom SMTP:
   host `smtp.tem.scaleway.com`, port `587` (ili `465`), username = Scaleway **Project ID**, password = **secret key**,
   sender `noreply@mail.wieweit.com`, ime „Wie weit?“.
   Authentication → Sign In / Providers → Email: **Email OTP length 6**, expiration 3600 s (zadano je bilo 8).
5. **Supabase → Authentication → Emails → Templates** (vlastiti predlošci rade tek uz custom SMTP):
   - „Magic Link“ → sadržaj iz `templates/code_anmelden.html`, predmet `Dein Code für Wie weit?: {{ .Token }}`
   - „Change Email Address“ → `templates/code_verbinden.html`, isti predmet
6. Bez koraka 3–5 Supabaseov ugrađeni servis šalje samo članovima tima (Kresimir), 2 poruke na sat, i to s linkom umjesto
   koda (link radi samo ako se otvori u istom pregledniku).

## Sprint 02e – Fahrgast (podaci o putniku)

Odluke Kresimira (18. 11. 2026):
- **Skriveni ID** je UUID korisnika (`profiles.id` = `auth.users.id` = `journeys.owner_id`) – nikad se ne prikazuje.
- **Javno ime:** svaki putnik (i anonimni) automatski dobiva jedinstveni `Fahrgast-` + 8 znamenki (`profiles.fahrgast_nr`);
  može ga zamijeniti vlastitim **Spitznameom** (3–20 znakova, jedinstven bez obzira na velika/mala slova, filtar grubih
  i rezerviranih riječi u `functions/_shared/fahrgast.ts`). **Pravo ime ne pitamo nikad.**
- **Heimat:** zadano „Zuhause“ (sve prazno); po želji **Heimatbahnhof** (samo naše stanice) i/ili **Ort** iz GeoNames
  popisa (DE, AT, CH). PLZ služi samo za pretragu – sprema se mjesto i pokrajina (`heimat_region` = `DE|BW`, `AT|04`, `CH|ZH`).
- Profil igrač samo čita (RLS); mijenja ga Edge Function (akcija `profil`). Kod spajanja računa vrijedi profil računa,
  prazna polja dopune se s uređaja (`merge_accounts`).
- Stranica **Fahrgast** (ikona 👤 u zaglavlju): ime, Heimat, bilanca (iz službenih vožnji), prijava/odjava,
  izvoz podataka (JSON, klijent čita svoje retke) i brisanje računa (akcija `konto_loeschen` → `auth.admin.deleteUser`,
  kaskadno profil, vožnje, odgovori, događaji; uređaj briše i svoje `wieweit*` ključeve).

Popis mjesta: `python tools/orte_plz.py` (iz `B_App`) iz `tools/.cache/geonames/{DE,AT,CH}/*.txt`
(GeoNames Postal Codes, CC BY 4.0) → `web/public/orte/{de,at,ch}.json`, `functions/_shared/orte.ts`, `web/lib/regionen.ts`.
Tvrtke i uredi (Großkunden-PLZ, bez točnosti u GeoNamesu) se izbacuju.

### Postavljanje 02e

1. **SQL Editor:** pokrenuti `migrations/20261118130000_sprint02_fahrgast.sql` (dodaje stupce, broj putnika postojećim
   profilima, novi `handle_new_user`, `merge_accounts` s profilom).
2. **Funkcija:** `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (iz `B_App`; nove akcije
   `profil`, `konto_loeschen`; `web/lib` nije mijenjan, sync nije nužan).

## Sprint 03a – red za pregled odgovora (moderacija)

Migracija `migrations/20261118170000_sprint03a_moderation.sql` (odluke Kresimira 17.–18. 11. 2026, `A_Doku/AC_Sprint/03_…`):

| tablica | sadržaj |
|---|---|
| `answer_reviews` | red za pregled: jedan redak = dan + pitanje + normalizirani upis; status `pending` / `heute` / `dauerhaft` / `alias` / `falsch`, prekidač `lustig` |
| `answer_entries` | svaki pojedini neprepoznat upis (krivi pokušaj ili konačni upis polja) s vremenom upisa i oznakom je li polje ipak pogođeno |
| `answer_rules` | trajne odluke (dauerhaft, alias, falsch) – vrijede i kad se kategorija vrati |
| `moderation_events` | neizmjenjiv trag svake odluke (staro → novo) |
| `recalc_jobs` | red za preračun vožnji (obrađuje Edge Function, Sprint 03b) |
| `admins` | tko je admin (ručni upis) |

- Upisi u red nastaju **automatski** (okidač na `journey_answers`) – Edge Function se za to ne mijenja.
  Greška u okidaču ne ruši spremanje vožnje (samo upozorenje u logu).
- Admin funkcije `admin_queue`, `admin_frage`, `admin_decide`, `admin_lustig`, `admin_pending_count` smije zvati samo
  korisnik iz `admins` prijavljen s drugim faktorom (TOTP, `aal2`) – provjerava `is_admin()`.
- Preračun samo za vožnje danas i jučer, i samo polja koja nisu bila pogođena.
- Entdecker: `entdecker_anzahl(owner)` – broj novih priznatih odgovora (heute/dauerhaft) koje je igrač prvi upisao.
- Usput: funkcije iz Sprinta 02 (`complete_hin`, `complete_rueck`, `upsert_day`, `merge_accounts`) izričito su zatvorene
  za `anon`/`authenticated` (samo `service_role`).

**Postavljanje:** SQL Editor → zalijepiti cijelu migraciju → Run. Admin račun se dodaje kad bude gotova admin stranica (03c).

## Sprint 03b – preračun vožnji

Migracija `migrations/20261118190000_sprint03b_preracun.sql` + Edge Function `fahrt` (odluke Kresimira 18. 11. 2026):

- **Odluke dopunjuju popis dana** (`tagLadenVoll`): heute/dauerhaft = novi odgovor na kraju popisa (tijekom dana rijetkost
  kao Flugzeug), alias = dodatni zapis postojećeg odgovora. Vrijedi odmah i za igrače koji tek igraju (predmemorija ≤ 1 min).
- **Preračun** (`recalc_jobs` → `claim_recalc_jobs` → izračun u funkciji → `apply_recalc` u jednoj transakciji):
  pogođeno polje ostaje; prazno polje dobiva prvi priznati pokušaj po vremenu; cijela vožnja (km, polja, Endstation,
  Rückfahrt, radar) računa se iznova. Trag: `journey_events` (`recalculated`, staro → novo); `journeys.recalculated_at`.
- **Kad se preračunava:** igrač otvori igru (`aktion fahrt` → najprije njegova vožnja) ili admin pozove `aktion preracun`
  (admin stranica 03c); kasnije i automatski (03e). Samo danas i jučer.
- Sirovi upisi (`raw_answer`, `attempts`, vremena) se nikad ne mijenjaju. Igra od sada šalje vrijeme svakog pokušaja
  i „Meinst du – ja“ (`confirmed`).

**Postavljanje:** 1. SQL Editor → migracija → Run. 2. Deploy funkcije (iz `B_App`):
`npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (sync je već napravljen).

## Sprint 03e – rijetkost, sažetak, automatski posao, e-poruka

Migracije `20261118210000_sprint03e_seltenheit.sql` (tablice `answer_daily_stats`, `daily_summary`, `cron_log`;
funkcije `stats_berechnen`, `recalc_tag`) i `20261118210100_sprint03e_zeitplan.sql` (pg_cron) + Edge Function `fahrt`
(`aktion cron`). Odluke Kresimira 17.–18. 11. 2026:

- **Rijetkost konačna u ponoć:** za zatvoren dan (jučer) boduje se udjelom igrača:
  `seltenheit = 1 − ln(1 + k·udio) / ln(1 + k)`, k = 100 → 50 % Fahrrad, 10 % Auto, 5 % Zug, 1 % Schnellzug, 0,5 % Flugzeug.
  Tek od **50 službenih vožnji** po pitanju i smjeru (Hin/Rück); do tada `seltenheit_start`. Brojke: `content/regeln.yaml`.
- **Posao svaki sat u :05** (pg_cron → `fahrt` s tajnim ključem u zaglavlju `x-wieweit-cron`); sat se gleda po Europe/Berlin:
  „Stand“ statistike danas · konačna statistika jučer → ako se rijetkost promijenila (ponoć ili naknadno priznanje),
  preračun cijelog jučerašnjeg dana · red za preračun (do ~100 s, ostatak idući sat ili kad igrač otvori igru) ·
  u **9, 12, 15 i 18 h** e-poruka na `kontakt@wieweit.com` ako ima odgovora za pregled (jednom po satu, `cron_log`).
- `verify_jwt = false` u `config.toml`: funkcija sama provjerava JWT igrača (getClaims) ili ključ posla.

**Postavljanje (redom):**
1. SQL Editor → `20261118210000_sprint03e_seltenheit.sql` → Run.
2. Database → Extensions: uključiti **pg_cron** i **pg_net**.
3. SQL Editor → `20261118210100_sprint03e_zeitplan.sql` → Run (stvara ključ u Vaultu i raspored).
4. Ključ: `select decrypted_secret from vault.decrypted_secrets where name = 'wieweit_cron_secret';` (NE slati u chat) →
   iz `B_App`: `npx supabase secrets set WIEWEIT_CRON_SECRET=<ključ> --project-ref fjbgvvpywfjjprdkdnxv`.
5. E-pošta (Scaleway REST API): IAM → policy `wieweit-smtp-senden` → dodati **TransactionalEmailEmailApiCreate**
   (projekt wieweit); zatim `npx supabase secrets set SCW_SECRET_KEY=<secret aplikacije wieweit-supabase-smtp>
   SCW_PROJECT_ID=05456506-0b2a-4b08-9b64-b9c64b8554e1 --project-ref fjbgvvpywfjjprdkdnxv`.
6. Deploy: `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (ako CLI ne pročita
   `config.toml`, dodati `--no-verify-jwt`).

**Provjera:** `select jobname, schedule, active from cron.job;` ·
`select status, return_message, start_time from cron.job_run_details order by start_time desc limit 5;` ·
`select status_code, left(content, 300) from net._http_response order by id desc limit 3;` (izvještaj posla).

## Sprint 03g – LLM-pomoć u adminu

Migracija `migrations/20261118230000_sprint03g_llm.sql` (odluke Kresimira 18. 11. 2026, `A_Doku/AC_Sprint/03_…`):
- `answer_reviews`: stupci prijedloga (`vorschlag`, `vorschlag_antwort`, `vorschlag_sicher`, `vorschlag_grund`, …).
- `review_entscheiden(...)` – jedna funkcija za sve odluke (admin, LLM; `p_via`), `admin_decide` je samo poziva;
  `pending` = poništavanje („zurück“).
- `admin_queue`: status `erledigt` (sve osim pending), `richtung` i `position` pitanja (za 8 paketa), prijedlog.
- `admin_vorschlaege(jsonb)`: sprema prijedloge; siguran **alias** (samo na odgovor s popisa) i sigurno **falsch**
  provodi odmah (`decided_via = 'llm'`), `neu` i sve nesigurno ostaje u redu s prijedlogom.

### Postavljanje 03g

1. **SQL Editor:** pokrenuti `migrations/20261118230000_sprint03g_llm.sql`.
2. **Admin:** nove datoteke iz `admin/` (lokalno `python -m http.server 8090` u `B_App/admin`; objava vidi `admin/README.md`).
   Funkcija `fahrt` nije mijenjana.

## Otvoreno (kasnije u Sprintu 03)

- Objava admina na `admin.wieweit.com` (Cloudflare Access) · provjera ponoćnog preračuna · javni sažeci (Sprint 04).
- Prije puštanja: captcha (Cloudflare Turnstile) za anonimnu prijavu, Supabase Pro.

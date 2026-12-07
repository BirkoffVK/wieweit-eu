# Supabase – Wie weit?

> **Migracije (Kresimir 5. 12. 2026):** u `migrations/` stoje samo nove, još neizvedene migracije. Kad Kresimir izvede SQL u SQL Editoru, datoteka se premješta u `migrations/Done/` (ništa se ne briše).

Odluke o hostingu (17. 11. 2026): stranica ostaje statična (Cloudflare), pravila provodi baza (Supabase, Frankfurt),
odgovori se provjeravaju na serveru, računi glase na dabrory.games.

- Projekt: **wieweit-dev** (organizacija dabrory.games, Free, Central EU / Frankfurt)
- URL: **`https://auth.wieweit.com`** (javna adresa, Custom Domain od 28. 11. 2026 – CNAME u Cloudflareu na
  `fjbgvvpywfjjprdkdnxv.supabase.co`; Sprint 43-01). Koriste je igra, Worker, admin i skripte. Unutarnja adresa
  `https://fjbgvvpywfjjprdkdnxv.supabase.co` i dalje radi (Edge Functions je dobivaju same, pg_cron i Paddle webhook je
  još koriste). Pri prelasku na novi projekt (Sprint 51) mijenja se samo CNAME, a cron i webhook se postavljaju iznova.
  U CLI naredbama (`--remote=` / `--project-ref`) ostaje oznaka projekta `fjbgvvpywfjjprdkdnxv`.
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

Tablice (`migrations/Done/20261117170000_sprint02_basis.sql`):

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

1. Supabase → **SQL Editor** → New query → zalijepi cijeli `migrations/Done/20261117170000_sprint02_basis.sql` → **Run**.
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
- **Prijava e-poštom, 6-znamenkastim kodom** (bez lozinke). **Od 23. 11. 2026 (Sprint 25-0) i Googleom**; Apple slijedi.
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
4. **Google (Sprint 25-0):** isti tok bez koda – gost → `linkIdentity` (isti identitet postaje račun); ako taj Google-račun
   ili ista e-pošta već ima račun → `signInWithOAuth` i spajanje kao u točki 2. Postavke u Supabaseu: Authentication →
   Sign In / Providers → Google (Client ID i Secret iz Google Cloud projekta „Wie weit“), **„Allow manual linking“ uključeno**,
   URL Configuration → Redirect URLs (lokalno `http://localhost:3000/**`, `http://127.0.0.1:3000/**`, adresa računala u kućnoj mreži).
   Kod objave: novi projekt = nova Callback URL u Google klijentu i `https://wieweit.com/**`. Detalji: `A_Doku/AC_Sprint/25-0_Sprint_Prijava_Google_Apple.md`.

Migracija: `migrations/Done/20261117200000_sprint02_konto.sql` (`superseded_at`, partial unique index, `merge_accounts`,
nove verzije `complete_hin` / `complete_rueck`). Edge Function: akcija `zusammenfuehren`.

### Postavljanje

1. **SQL Editor:** pokrenuti `migrations/Done/20261117200000_sprint02_konto.sql`.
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
   - „Magic Link“ → sadržaj iz `templates/code_anmelden.html`
   - „Change Email Address“ → `templates/code_verbinden.html`
   - predmet za oba (65-07b, jezik po `user_metadata.sprache` – igra ga upisuje, `lib/server.ts` `mailSpracheMerken`; 31 jezik, ostali engleski; generirano 6. 12. 2026):
     `{{ $s := or .Data.sprache "de" }}{{ if eq $s "de" }}Dein Code für WieWeit?: {{ .Token }}{{ else if eq $s "hr" }}Tvoj kod za WieWeit?: {{ .Token }}{{ else if eq $s "bg" }}Твоят код за WieWeit?: {{ .Token }}{{ else if eq $s "cs" }}Tvůj kód pro WieWeit?: {{ .Token }}{{ else if eq $s "da" }}Din kode til WieWeit?: {{ .Token }}{{ else if eq $s "el" }}Ο κωδικός σου για το WieWeit?: {{ .Token }}{{ else if eq $s "es" }}Tu código para WieWeit?: {{ .Token }}{{ else if eq $s "et" }}Sinu WieWeit?-i kood: {{ .Token }}{{ else if eq $s "fi" }}Sinun koodisi WieWeit?: {{ .Token }}{{ else if eq $s "fr" }}Ton code pour WieWeit? : {{ .Token }}{{ else if eq $s "ga" }}Do chód do WieWeit?: {{ .Token }}{{ else if eq $s "hu" }}A WieWeit?-kódod: {{ .Token }}{{ else if eq $s "is" }}Kóðinn þinn fyrir WieWeit?: {{ .Token }}{{ else if eq $s "it" }}Il tuo codice per WieWeit?: {{ .Token }}{{ else if eq $s "la" }}Tuum signum pro WieWeit?: {{ .Token }}{{ else if eq $s "lt" }}Tavo WieWeit? kodas: {{ .Token }}{{ else if eq $s "lv" }}Tavs kods WieWeit?: {{ .Token }}{{ else if eq $s "mk" }}Твојот код за WieWeit?: {{ .Token }}{{ else if eq $s "mt" }}Il-kodiċi tiegħek għal WieWeit?: {{ .Token }}{{ else if eq $s "nb" }}Din kode for WieWeit?: {{ .Token }}{{ else if eq $s "nl" }}Jouw code voor WieWeit?: {{ .Token }}{{ else if eq $s "pl" }}Twój kod do WieWeit?: {{ .Token }}{{ else if eq $s "pt" }}O teu código para WieWeit?: {{ .Token }}{{ else if eq $s "ro" }}Codul tău pentru WieWeit?: {{ .Token }}{{ else if eq $s "sk" }}Tvoj kód pre WieWeit?: {{ .Token }}{{ else if eq $s "sl" }}Tvoja koda za WieWeit?: {{ .Token }}{{ else if eq $s "sq" }}Kodi yt për WieWeit?: {{ .Token }}{{ else if eq $s "sr" }}Tvoj kod za WieWeit?: {{ .Token }}{{ else if eq $s "sv" }}Din kod för WieWeit?: {{ .Token }}{{ else if eq $s "tr" }}WieWeit? için kodun: {{ .Token }}{{ else if eq $s "uk" }}Твій код для WieWeit?: {{ .Token }}{{ else }}Your WieWeit? code: {{ .Token }}{{ end }}`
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

1. **SQL Editor:** pokrenuti `migrations/Done/20261118130000_sprint02_fahrgast.sql` (dodaje stupce, broj putnika postojećim
   profilima, novi `handle_new_user`, `merge_accounts` s profilom).
2. **Funkcija:** `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (iz `B_App`; nove akcije
   `profil`, `konto_loeschen`; `web/lib` nije mijenjan, sync nije nužan).

## Sprint 03a – red za pregled odgovora (moderacija)

Migracija `migrations/Done/20261118170000_sprint03a_moderation.sql` (odluke Kresimira 17.–18. 11. 2026, `A_Doku/AC_Sprint/Done/03_…`):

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

Migracija `migrations/Done/20261118190000_sprint03b_preracun.sql` + Edge Function `fahrt` (odluke Kresimira 18. 11. 2026):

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

Migracija `migrations/Done/20261118230000_sprint03g_llm.sql` (odluke Kresimira 18. 11. 2026, `A_Doku/AC_Sprint/Done/03_…`):
- `answer_reviews`: stupci prijedloga (`vorschlag`, `vorschlag_antwort`, `vorschlag_sicher`, `vorschlag_grund`, …).
- `review_entscheiden(...)` – jedna funkcija za sve odluke (admin, LLM; `p_via`), `admin_decide` je samo poziva;
  `pending` = poništavanje („zurück“).
- `admin_queue`: status `erledigt` (sve osim pending), `richtung` i `position` pitanja (za 8 paketa), prijedlog.
- `admin_vorschlaege(jsonb)`: sprema prijedloge; siguran **alias** (samo na odgovor s popisa) i sigurno **falsch**
  provodi odmah (`decided_via = 'llm'`), `neu` i sve nesigurno ostaje u redu s prijedlogom.

### Postavljanje 03g

1. **SQL Editor:** pokrenuti `migrations/Done/20261118230000_sprint03g_llm.sql`.
2. **Admin:** nove datoteke iz `admin/` (lokalno `python -m http.server 8090` u `B_App/admin`; objava vidi `admin/README.md`).
   Funkcija `fahrt` nije mijenjana.

## Sprint 04a – jedan kandidat po pitanju

Migracija `migrations/Done/20261119100000_sprint04a_kandidat.sql` (odluke Kresimira 19. 11. 2026, `A_Doku/AC_Sprint/Done/04_…`, toč. 17):
- Po pitanju igrač kandidira **najviše jedan** nepriznati upis za ulazak na popis; bira ga **nakon vožnje**
  (akcija `kandidat` u funkciji `fahrt` → `kandidat_waehlen`). Rok: do kraja dana igre, samo službena vožnja.
- `journey_answers`: `kandidat_upisi` (zamrznuti popis nepriznatih upisa, računa okidač prije upisa; `null` = redak prije 04a),
  `candidate_no`, `candidate_auto`, `candidate_at`. **Jedini nepriznati upis → automatski kandidat.** Pogođeno polje → nema kandidata.
- U red za pregled (`answer_reviews`/`answer_entries`) ulazi **samo kandidat** (`kandidat_eintragen`); okidač iz 03a sada
  samo upisuje automatskog kandidata. Ako je isti upis već priznat (drugi igrač), vožnja odmah ide u preračun.
- Preračun (03b, `eingabeNeu`): polje dobiva samo kandidata; redci prije 04a i dalje „prvi priznati pokušaj“.
- `journey_events`: novi događaj `kandidat`.

### Postavljanje 04a

1. **SQL Editor:** pokrenuti `migrations/Done/20261119100000_sprint04a_kandidat.sql`.
2. **Deploy funkcije** (iz `B_App`): `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api --no-verify-jwt`
   (zajednička logika je već sinkronizirana: `web/lib/typen.ts` → `_shared/lib`).
3. Igra: nova verzija iz `web/` (`npm run mobil`).

**Provjera u bazi:** `select direction, position, kandidat_upisi, candidate_no, candidate_auto from journey_answers
where kandidat_upisi is not null order by candidate_at desc nulls last limit 20;`

## Sprint 04b – puni popis odgovora tek kad je dan zatvoren (UKINUTO u 67-01, 6. 12. 2026)

**67-01 / 67-03 (Kresimir 6. 12. 2026):** `fahrt` vraća puni popis priznatih odgovora odmah nakon vožnje, s udjelom igrača `p` po odgovoru
(od 20 vožnji pitanja, `anteilLaden`); `nurEigene` uklonjen, `endgueltig` ostaje oznaka zatvorenog dana. Admin Inhalte › Odgovori dana:
`admin_antworten_tag(p_datum, p_spiel)` (migracija `Done/20261207100000_sprint67_02_antworten_tag.sql`). Detalji: `A_Doku/AC_Sprint/Done/67_…`.

Staro – odluka Kresimira 19. 11. 2026 (toč. 10): `fahrt` (i odgovor na `hin`/`rueck`) za dan koji još nije zatvoren vraća pitanja samo s
igračevim odgovorom na istom mjestu u popisu (ostalo `null`) i `anzahl_antworten`, oznaka `nur_eigene`. Zatvoren = od 00:15
sljedećeg dana (Europe/Berlin; zadnja Rückfahrt: start do 23:30 + najviše 45 min). Baza nije mijenjana.
**Postavljanje:** samo deploy funkcije `fahrt` (naredba kao kod 04a).

## Sprint 04c – javni podaci (Reisen) i Tagesstand

Migracija `migrations/Done/20261119120000_sprint04c_reisen.sql` (odluke Kresimira 19. 11. 2026, `A_Doku/AC_Sprint/Done/04_…`):
- **Javno (anon ključ, Cloudflare Worker 04f):** `reisen_tag(datum)` (stranica dana), `reisen_uebersicht()` (`/de/reisen`),
  `reisen_archiv(monat?)` (arhiva, sitemap). Samo zbirni podaci **zatvorenih** dana (od 00:15 sljedećeg dana, `reisen_offen`);
  danas i budućnost → `null` (404).
- Pragovi u `reisen_konst()`: statistika dana od **20** vožnji · ćelije (smjerovi, radar, Streckenmeister) ispod **5** → `"<5"` ·
  igračev tekst javno od **3** igrača ili `dauerhaft` · postoci od **50** vožnji po pitanju · **5** najčešćih po pitanju.
- „Schwerste Frage“ (`reisen_schwerste`): najmanji udio priznatih odgovora, pitanja s barem 20 vožnji.
- Histogram (koraci po 5 %, Hin i Rück posebno, geblitzt odvojeno) računa se **uživo** iz vožnji (`reisen_histogramm`) –
  uvijek prati preračune; `daily_summary` se ne mijenja.
- **Tagesstand** (igra nakon vožnje, uživo): akcija `tagesstand` u `fahrt` → `tagesstand(...)`; broj vožnji uvijek,
  histogram i usporedba (hinter/vor) od 20 vožnji. Pomoćne funkcije koje čitaju vožnje smiju samo server.

### Postavljanje 04c

1. **SQL Editor:** pokrenuti `migrations/Done/20261119120000_sprint04c_reisen.sql`.
2. **Deploy funkcije** `fahrt` (naredba kao kod 04a).

**Provjera u SQL Editoru:** `select public.reisen_uebersicht();` · `select public.reisen_tag(current_date - 2);` ·
`select public.reisen_archiv();` (s manje od 20 vožnji po danu: bez statistike, `index: false`).

## Sprint 05b – stranice stanica

Migracija `migrations/Done/20261119140000_sprint05b_bahnhof.sql` (odluke Kresimira 19. 11. 2026, `A_Doku/AC_Sprint/Done/05_…`):
- `bahnhof_seite(id)` (anon): dani u trokutu (zatvoreni), `heute` (danas u trokutu, bez pitanja), statistika iz službenih vožnji
  zatvorenih dana – polazište, cilj, „durchfahren“ (polje stanice u `hin_result/rueck_result.ids`, a nije polazište ni cilj),
  Endstation Hinfahrta (bez geblitzt) – ispod 5 „<5“; broj fahrgasta s tim Heimatbahnhofom; lokalna pitanja stanice koja su
  se već pojavila (preko `routenfrage.je_ort`, s top 5 kao na stranici dana); `index` = barem jednom u trokutu.
- `bahnhof_liste()` (anon): po stanici koliko puta u trokutu i zadnji dan; današnje stanice.

### Postavljanje 05b

1. **SQL Editor:** pokrenuti `migrations/Done/20261119140000_sprint05b_bahnhof.sql`. Funkcija `fahrt` nije mijenjana.
2. Worker: `npm run dev` u `worker/` (nakon `npm run build` u `web/`, jer se promijenio Fahrgast).

**Provjera:** `select public.bahnhof_seite('goeppingen');` · `select public.bahnhof_liste();`

## Sprint 10a – Regio-spremno (izdanja igre)

Migracija `migrations/Done/20261120090000_sprint10a_regio.sql` (odluke Kresimira 19. 11. 2026, `A_Doku/AC_Sprint/Done/10_Regio.md`):
- **`public.spiele`:** popis izdanja igre (`id`, `name`, `art` haupt/regio, `premium`, `aktiv`, `reihenfolge`, `pfad`).
  - Zasad samo `de` („Wie weit?“, `/de/`). Javno čitljiva samo aktivna izdanja (RLS).
- **`daily_offers.country`** ostaje ime stupca, ali je sada strani ključ na `spiele.id` (izdanje igre: `de`, kasnije `de-regio-<ime>`).
- **Javne funkcije imaju parametar `p_spiel text default 'de'`:** `reisen_tag`, `reisen_archiv`, `reisen_uebersicht`, `bahnhof_seite`, `bahnhof_liste`.
  - Stari pozivi bez parametra rade kao prije.
  - Funkcije s novim potpisom zamjenjuju stare (drop + create, prava ponovno).
- **Funkcija `fahrt`:** prima `spiel` (zadano `de`). Prihvaća samo aktivna izdanja na serveru (`SPIELE_AKTIV`, zasad `de`), jer su mreža i polja na serveru samo za DE (Regio podaci: 10b).

### Postavljanje 10a

1. **SQL Editor:** pokrenuti `migrations/Done/20261120090000_sprint10a_regio.sql` (nakon 05b).
2. **Deploy funkcije `fahrt`** (zajedno s 09e).
3. **Worker:** šalje `p_spiel` samo za Regio igre, pa radi i prije i poslije migracije; `/de/regio/…` = stranica „uskoro“ (noindex).

**Provjera:**
- `select * from public.spiele;`
- `select public.reisen_uebersicht() = public.reisen_uebersicht('de');` → true
- `select public.reisen_archiv(null, 'de-regio-nord');` → `[]`

**Provjereno u Claudeovom okruženju (lokalni Postgres 16):**
- sve migracije redom na praznoj bazi (bez `03e_zeitplan`, koji traži pg_cron i Vault);
- 10a je ponovljiva;
- na kopiji baze s testnim podacima rezultati svih 5 funkcija prije i poslije migracije su identični;
- strani ključ odbija nepoznato izdanje; `anon` vidi funkcije i `spiele`, ali ne i `daily_offer_content`.

## Sprint 10b – Regio igre

- **Migracija** `20261120150000_sprint10b_regio_spiele.sql`: 5 Regio igara u `public.spiele` (premium, aktiv = false – uključuje se ručno kod objave: `update public.spiele set aktiv = true where id = 'de-regio-nord';`).
- **Funkcija `fahrt`:**
  - pravila, mreža i polja po igri (`_shared/spieldaten.ts` = `SPIELDATEN[spiel]`, piše `npm run supabase:sync` iz `web/data/spiele/*.json`);
  - Regio vožnja se sprema sa `country` = igra;
  - Rückfahrt u Regio igri server odbija (409);
  - cron po svakoj igri koja ima dan.
- **Dani:** `npm run supabase:tage -- --spiel nord` (Tag 1 = `start` igre iz `content/spiele.yaml`). Dane s posuđenim općim pitanjima (`plan:regio --opce`) šalje samo s `--test`.

### Postavljanje 10b

1. **SQL Editor:** `migrations/Done/20261120150000_sprint10b_regio_spiele.sql` (nakon 10a).
2. **Podaci i deploy:** u `web/` `npm run data` → `npm run supabase:sync`, zatim deploy `fahrt`.

**Provjereno u Claudeovom okruženju (lokalni Postgres 16, kopija baze s testnim podacima + 10a):**
- 10b je ponovljiva; `anon` vidi samo `de`;
- `upsert_day` za `de-regio-nord` i `complete_hin` sa `country` rade;
- vožnja u Regio igri ne dira glavnu igru istog dana.

## Testni podaci (dev projekt, 19. 11. 2026)

Odluka Kresimira: povijest ~10 dana s do 200 testnih igrača, da se vide statistike od 20 vožnji naviše i da admin ima
upise za test moderacije. **Samo dev projekt – kod pravog puštanja dev projekt se briše.** Skripta `web/scripts/testdaten.mjs`:
- testni igrači `testNNN@testdaten.wieweit.invalid` (30 % s Heimatbahnhofom); vožnje se računaju istom logikom kao server
  (`web/lib` se privremeno prevodi); česti odgovori češće, rijetki rjeđe; dio polja prazan ili s krivim upisom (kandidati, 04a)
- 10 zatvorenih dana do prekjučer (15–200 igrača po danu); postojeći dani dobivaju testne vožnje, za datume prije Tag 1
  nastaju testne kopije dana iz plana (`plan_version = 'testdaten'`, Tag 901 …) – igra ih ne vidi
- jučer se ne dira (satni posao bi preračunao prave vožnje); danas samo uz `--heute N`
- nakon svakog dana `stats_berechnen(final)` (konačna rijetkost i sažetak)

```
cd B_App/web
npm run data
npm run testdaten -- --trocken     # plan i probni izračun, ništa se ne šalje
npm run testdaten                  # upis (traje nekoliko minuta)
npm run testdaten -- --heute 40    # dodatno 40 vožnji danas (za „Im Vergleich“ u igri)
npm run testdaten -- --loeschen    # sve testno van; statistika pravih dana ponovno izračunata
```

## Otvoreno (kasnije u Sprintu 03)

- Provjera ponoćnog preračuna · javni sažeci (Sprint 04).
- Prije objave (objava admina, Turnstile, Supabase Pro, Testmodus …): popis u `A_Doku/AC_Sprint/36_…` → „Posao prije objave“.

## Sprint 06a – Fahrtenbuch (20. 11. 2026)

- **Migracija** `20261120200000_sprint06a_fahrtenbuch.sql` (idempotentna): `entitlements` (pravo `fahrtenbuch_archive`),
  `hat_recht`, `archiv_offen`, `mein_archiv`, `daten_export`, `entitlements_merge`; RLS na `journey_answers` i
  `journey_events`: detalji starijih vožnji (prije jučer) samo s pravom.
- **Funkcija `fahrt`:** akcija `fahrt` za stariji datum bez prava → 403; `zusammenfuehren` premješta prava.
- Pravo za test: naredba na kraju migracije (po `fahrgast_nr`).
- Glavna igra od 20. 11. bez Rückfahrta (`content/regeln.yaml`) → nakon `npm run data` i `supabase:sync` ponovno poslati dane
  (`npm run supabase:tage -- --alle`), jer se verzija pravila promijenila.

## Sprint 06b – Abo (Paddle) i proba (20. 11. 2026)

- **Migracija** `20261120220000_sprint06b_abo.sql` (idempotentna, nakon 06a i 10b; lokalno provjerena):
  - `spiele.laender` (domaća Regio liga iz Heimat), `entitlements`: ključevi `abo` / `probe` (+ `fahrtenbuch_archive`),
    stupci `regio`, `plan`, `cancel_at`, `erinnert_at`; jedna proba po računu (unique)
  - `recht(user, was, spiel)`, `rechte_aktiv`, `heimat_regio` (service_role); `mein_status()`, `probe_starten(regio)`
    (igrač); `archiv_offen`/`mein_archiv` sada preko `recht`
  - `paddle_events` (svaki događaj jednom) i `paddle_ereignis(događaj)`: active/trialing → active, past_due → grace,
    paused/canceled → expired; kraj = kraj razdoblja + 3 dana; otkaz za kraj razdoblja → `cancel_at`; kupnja usred probe
    završava probu; stariji događaj od primijenjenog → `veraltet`
- **Funkcija `paddle`** (nova, `verify_jwt = false`): provjera `Paddle-Signature` (HMAC-SHA256 `ts:tijelo`, 5 min) →
  `paddle_ereignis`. Tajne: `PADDLE_WEBHOOK_SECRET`.
- **Funkcija `fahrt`:** `hin` za Regio bez prava → 403 „Regio-Ligen gibt es mit dem Abo.“; `fahrt` (stariji datum) preko
  `recht`; nova akcija `abo_verwalten` (Paddle portal: otkaz, plaćanje, pregled; tajne `PADDLE_API_KEY`, `PADDLE_UMGEBUNG`);
  `konto_loeschen` s aktivnim neotkazanim Aboom → 409; cron: jedan e-mail 3 dana prije kraja probe (9–19 h).
- Deploy: `npx supabase functions deploy paddle` i `npx supabase functions deploy fahrt`.
- **Dopuna** `20261120230000_sprint06b_heimat_bahnhof.sql`: `bahnhof_land` (kolodvori glavne igre → savezna zemlja, iz
  `content/routen/orte.yaml`); domaća Regio liga iz mjesta, inače iz Heimatbahnhofa; proba prihvaća i samo kolodvor.

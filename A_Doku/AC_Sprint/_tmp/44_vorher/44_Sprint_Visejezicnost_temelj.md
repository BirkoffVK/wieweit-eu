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

## 7. Otvoreno – za razgovor prije početka

| # | Pitanje | Prijedlog Claudea |
|---|---|---|
| O1 | `/` → uvijek `/de/` ili po jeziku preglednika (ako ta igra postoji)? | po jeziku preglednika, inače `/de/`; zapamćena igra igrača ima prednost |
| O2 | Zadani jezik sučelja u igri | = jezik igre; igrač ga može promijeniti u Fahrgastu |
| O3 | Tekstovi Erfolga: jezični paket ili baza po jeziku? | baza po jeziku – admin ih ionako uređuje; jezični paket samo za fiksne tekstove |
| O4 | 53 poruke iz baze → kodovi (prijedlog A iz 37a) | da, u ovom sprintu |
| O5 | Poddomena za jezik koji još nema igru | ne objavljivati dok igra ne postoji |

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

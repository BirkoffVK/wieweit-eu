# 45 – Sprint: Admin aplikacija – jednostavna, jasna, vrhunska kao igra

> **Stanje:** dogovoreno 28. 11. 2026 (Kresimir + Claude u projektu). **29. 11.: znak dan, odluke O2–O6 donesene (odj. 7); makete radi Claude Code – gradnja tek nakon odobrenja.**
> **Način rada:** Claude u projektu piše sprintove i vodi stanje; kod izvodi **Claude Code u VS Codeu (Opus 5.5, high)**.
> **Redoslijed (28. 11., nova numeracija):** 43 Apple → 44 višejezičnost → **45 admin (ovaj; podsprintovi 45-01 … 45-03)** → 46 editor → 47 Weiche.
> Zamjenjuje mali „44-01“ iz dokumenta 44. Sve izvodi Claude Code u VS Codeu.
> Vrijede zlatna pravila UI/UX (`KORIJEN-Sprint-21/…`, odj. 1), pravilo 1.7 (tekst), 1.8 (prvo mobitel), pristupačnost i pravila iz `B_App/CLAUDE.md`.

---

## 1. Zašto (Kresimir 28. 11. 2026)

- Admin danas čita i piše u bazu, ali se nakupilo toliko toga da i Kresimir mora razmišljati gdje je što – a kamoli dati nekome drugome.
- Cilj: **prava admin aplikacija, jednostavna i jasna za upotrebu, na vrhunskom nivou kvalitete kao i osnovna igra** – za **administriranje cijelog sustava**.
- **Prva faza: koristi samo Kresimir**, prvenstveno **na računalu**; **mobitel mora raditi jednostavno, isto kao igra**.
- Kasnije možda djeca ili Marijeta. **Mjerilo:** netko tko nije „kompjuteraš“ mora je moći koristiti **bez objašnjavanja**.

## 2. Što admin radi danas (popis iz koda 28. 11., bez izmjena)

Statična stranica `B_App/admin` (`admin.wieweit.com`), ~2250 redaka JS/HTML/CSS, 429 tekstova (`admin.*`), 22 funkcije `admin_*` u bazi.
Zaštita: Cloudflare Access + e-pošta/lozinka + TOTP + tablica `admins` (jedna uloga, bez igre, bez jezika).

| Dio (navigacija) | Što radi | Funkcije u bazi |
|---|---|---|
| **Moderation** | red prijavljenih odgovora; filter po 7 statusa (offen, erledigt, heute, dauerhaft, alias, falsch, alle) i datumu; odluka po odgovoru (danas / trajno / alias / netočno); preračun; **LLM-pomoć** (kopiraj prompt → zalijepi odgovor → „Anwenden“); broj otvorenih u zaglavlju | `admin_queue`, `admin_decide`, `admin_frage`, `admin_pending_count`, `admin_vorschlaege` |
| **Statistik** | razdoblje (od–do, 7/30/90 dana, od starta), grupiranje dan/tjedan/mjesec, igra; pločice, dijagram, tablica tijeka, igre u razdoblju; **unutra još:** zakupi sponzora i ponuda mjesta, statistika Fahrscheina, poveznica na Cloudflare Analytics, „preračunaj razdoblje“; CSV i ispis | `admin_statistik`, `admin_statistik_spiele`, `admin_statistik_nachholen`, `admin_sponsoren`, `admin_fahrscheine` |
| **Einstellungen** | ~32 postavke karata (Fahrscheini, prozori Frühzug/Pendlerzug/Mittagszug/Feierabendzug, Abo, paket, grupni izazov, proba) + popis testera; opisi u bazi **na hrvatskom** | `admin_einstellungen`, `admin_einstellung_setzen` |
| **Erfolge** | svi Erfolgi s razinama, Bahnpunkte, Stufe, zamjena; „Alle neu berechnen“ | `admin_erfolge`, `admin_erfolg_setzen`, `admin_bp_setzen`, `admin_fortschritt_neu` |
| **Partner** | raspored vozila po tjednima, zakup, logo (Storage), tjedna cijena / TKP / jamstvo, storno, izvještaj za partnera (ispis/PDF), osnova za račun, Mediadaten | `admin_partner`, `admin_partner_konfig`, `admin_partner_speichern`, `admin_partner_storno`, `admin_partner_bericht` |

Ostatak: `admin_lustig` (od ukinute „Perle des Tages“ – više se ne koristi).

### Što se vidi iz strukture (procjena iz koda – nije testirano u pregledniku)
- **Nema početnog ekrana** – nakon prijave odmah red za moderaciju; nigdje „što danas traži pažnju“.
- **Miješanje tema:** Statistik sadrži i zakupe sponzora i Fahrscheine; sponzori su i u Statistiku i u Partneru.
- **Sirove postavke:** 32 brojke u jednom popisu, opisi pisani za programera (i na hrvatskom u njemačkom sučelju); nema skupina, zadanih vrijednosti ni upozorenja za rizične promjene.
- **Moderacija:** 7 filtera i LLM-blok otvoren po zadanome – previše odjednom za svakodnevni posao.
- **Nema alata za igrače** (traženje igrača, blokiranje, dodjela Fahrscheina, DSGVO izvoz/brisanje) ni za imena (neprimjereni Spitzname / naziv Freundeslige).
- **Nema pregleda sustava:** do kada je plan dana, koliko pitanja i duel-pitanja ima u rezervi, kad istječu ključevi (Scaleway 18. 11. 2027, Apple svakih 6 mj.), jesu li noćni poslovi prošli.
- **Nema dnevnika radnji** (tko je što odobrio / promijenio).
- Vlastiti izgled (`admin.css`), odvojen od igre – razilazi se od igre kao nekad CSS igre i Workera.

## 3. Cilj – 4 osnovne grupe (odluka Kresimira 28. 11. 2026)

**Sve u adminu smisleno je podijeljeno u 4 grupe – iste na mobitelu i na računalu.** Mobitel: 4 ikone dolje (kao navigacija igre);
računalo: iste 4 stavke (sa strane ili gore). Unutar grupe kartice.

| Grupa | Kartice | Što sadrži |
|---|---|---|
| **Heute** | – (jedan ekran) | zadaci koji traže pažnju, s brojem („12 odgovora čeka“, „plan dana do 5. 1.“, „vozilo X završava za 3 dana“, „ključ istječe za 30 dana“) – dodir vodi na zadatak; semafor sustava (zeleno / žuto / crveno) |
| **Inhalte** | Antworten · Bestand | **Antworten:** moderacija – jedan odgovor po kartici (pitanje, odgovor, sličnosti, prijedlog), velike tipke (Heute gültig · Dauerhaft · Alias · Falsch), na računalu tipkovnica; LLM-pomoć na zahtjev; filteri iza „Filter“. **Bestand:** stanje sadržaja po igri (plan dana do kojeg datuma, rezerva Kataloga, duel-pitanja po području, Weiche tvrdnje) – samo čitanje, uređivanje u editoru (46) |
| **Spieler** | Suche · Namen & Ligen | **Suche:** ime, Gast-broj, e-pošta → kartica igrača kao u igri + admin podaci (Abo, Fahrscheini, duelli, blokade); radnje: blokirati / odblokirati, dodijeliti Fahrscheine, DSGVO izvoz i brisanje. **Namen & Ligen:** neprimjereni Spitzname i nazivi Freundeslige – preimenovanje |
| **Betrieb** | Partner · Zahlen · Regeln · System | **Partner:** kalendar tjedana po igri i vozilu, zakup, logo, izvještaj / PDF / CSV, osnova za račun, Mediadaten (sve o partnerima samo ovdje). **Zahlen:** statistika po razdoblju i igri, Fahrscheini, Abo, CSV / ispis. **Regeln:** postavke u skupinama (Fahrscheine, Züge, Abo & Paket, Gruppe, Probe, Erfolge & Bahnpunkte) – uz svaku kratko objašnjenje, zadana vrijednost, „vrati zadano“, potvrda za rizične promjene. **System** (samo glavni admin): admini i uloge (45-03), testeri, rokovi ključeva (Scaleway, Apple), noćni poslovi, dnevnik radnji |

**Uputa za korištenje (Kresimir 28. 11.: „i ja to zaboravim“):** admin dobiva **uputu** – u samoj aplikaciji (ⓘ uz svaku karticu, 1–2 rečenice,
i stranica „Hilfe“ s kratkim opisom svake grupe i čestih zadataka) **i** kao dokument (`B_App/admin/ANLEITUNG.md`, jezik sučelja admina).
Uputa se dopunjuje u svakom podsprintu 45-01 … 45-03 – sprint nije gotov bez nje.

**Načela izgleda i rada:**
- **Isti izgled kao igra:** iste komponente, boje, ikone, `kopf.css` – admin izgleda kao dio iste obitelji.
- **Računalo prvo za rad, mobitel jednako jednostavan:** na računalu više stupaca i tipkovnica; na mobitelu jedan stupac, velike tipke (44 px+), isti zadaci.
- **Svaka radnja ili se može poništiti, ili traži potvrdu**; poslije radnje kratka poruka „Gespeichert · Rückgängig“.
- **Dnevnik radnji** za sve što mijenja podatke (tko, što, kada, staro → novo).
- **Jezik sučelja odvojen od igre** (Sprint 44); tekstovi u jezičnom paketu, **opisi postavki više ne u bazi na hrvatskom**.
- **Igra koja se administrira** bira se u zaglavlju (44).
- Pravilo 1.7: bez objašnjenja na ekranu gdje nije potrebno; ⓘ za 1–2 rečenice.

## 4. Tehnika (prijedlog – Claude Code razrađuje)

- **Admin na istoj osnovi kao igra** (isti okvir, komponente, jezični sustav), ali kao **zasebna aplikacija** na `admin.wieweit.com` –
  kod admina nikad u javnom paketu igre. Zajednički dijelovi (izgled, komponente, tekstovi) dijele se iz jednog izvora, kao `kopf.css`.
- **Sigurnost ostaje:** Cloudflare Access + lozinka + TOTP + provjera u bazi (`is_admin`, kasnije uloga i igra).
- Postojeće funkcije `admin_*` ostaju temelj; nove (Spieler, Inhalte, System, dnevnik) dodaju se kao funkcije s istom provjerom.
- **Stari admin radi usporedno** dok novi ne pokrije sve – zatim u `_tmp` (ništa se ne briše).

## 5. Podsprintovi (jedinstveni brojevi – odluka 28. 11.)

| Podsprint | Sadržaj |
|---|---|
| **45-01** | okvir aplikacije (isti izgled kao igra, 4 grupe), prijava, **Heute**, **Inhalte → Antworten**, **Betrieb → Regeln** (prijenos svih postojećih postavki i Erfolga u skupine), **Zahlen**, **Partner** – sve što danas postoji, u novoj strukturi; uputa za to |
| **45-02** | **Spieler** (Suche, kartica, radnje, DSGVO; Namen & Ligen), **Inhalte → Bestand**, **Betrieb → System** (testeri, ključevi, noćni poslovi), **dnevnik radnji**; uputa dopunjena |
| **45-03** | **uloge i delegiranje** (kad se netko pridruži): npr. glavni admin, moderator (odgovori svojih igara), partneri, samo čitanje; pozivnica, obavezni TOTP, Cloudflare Access po osobi, uklanjanje jednim klikom |

## 6. Prije gradnje – izgled na odobrenje

Prije nego Claude Code išta gradi: **makete ključnih ekrana** (Heute, Antworten, Spieler, Regeln – računalo i mobitel) na Kresimirovo odobrenje.
Makete radi Claude u projektu (ili Claude Code – odlučuje Kresimir); tek odobreni izgled ide u izvedbu.

## 7. Otvoreno – za razgovor

| # | Pitanje | Prijedlog Claudea |
|---|---|---|
| O1 | ~~Dijelovi i nazivi~~ | **odlučeno 28. 11.: 4 grupe Heute · Inhalte · Spieler · Betrieb, iste na mobitelu i računalu** (odj. 3) |
| O2 | Alati za igrače u 45-02: blokiranje, dodjela Fahrscheina, preimenovanje, DSGVO izvoz/brisanje | ✅ **da, svi** (odluka Kresimira 29. 11. 2026) |
| O3 | Sadržaj u adminu samo za čitanje, uređivanje ostaje u editoru | ✅ **da** (odluka 29. 11.; editor u Sprintu 46 ide na web, pitanja u posebnom gitu) |
| O4 | Zasebna aplikacija na istoj osnovi kao igra | ✅ **da** (odluka 29. 11.) |
| O5 | Tko radi makete (odj. 6) | ✅ **Claude Code, odmah** – klikabilni prikaz kao privatna web-stranica (odluka 29. 11.) |
| O6 | `admin_lustig` (ostatak Perle des Tages) | ✅ **ukloniti iz sučelja**; funkcija ostaje dok se ne pospremi baza (odluka 29. 11.) |

## 8. Što Kresimir testira (po fazama, kad bude izvedeno)
- **45-01:** prijava kao danas; Heute pokazuje stvarne brojke i vodi na zadatke; moderacija jednog odgovora s mobitela i s računala (tipkovnica);
  sve postavke i Erfolgi postoje u Regeln s objašnjenjem; promjena postavke + „Rückgängig“; Partner i Zahlen daju iste brojke kao stari admin.
- **45-02:** traženje igrača po imenu / Gast-broju / e-pošti; dodjela Fahrscheina i blokada vidljivi u igri; DSGVO izvoz; dnevnik bilježi svaku radnju.
- **45-03:** drugi admin s ulogom moderatora vidi samo Antworten svoje igre.

## 9. Prompt za Claude Code (kad Kresimir da znak – nakon odobrenih maketa)

```
Komunikacija na hrvatskom. Prije rada pročitaj B_App/CLAUDE.md, A_Doku/AC_Sprint/45_Sprint_Admin_aplikacija.md (cijeli),
44_Sprint_Visejezicnost_temelj.md i B_App/admin/README.md. Odobrene makete: (Kresimir dopisuje putanju).
Pravila: ne testiraj bez mog zahtjeva (samo tsc / deno check / parser SQL-a / texte:pruefen), git, deploy i SQL radim ja,
ništa ne briši (kopije u _tmp), tekstovi u jezičnom paketu, zlatna pravila UI/UX, stari admin radi usporedno.
Korak 1 (pa stani): tehnički prijedlog (struktura aplikacije, dijeljenje izgleda i komponenti s igrom, deploy na admin.wieweit.com,
sigurnost) i plan podsprinta 45-01 – javi mi prije izmjena. Otvorena pitanja iz odj. 7 ne odlučuj sam.
Na kraju svakog koraka upiši „Stanje provedbe“ na dno dokumenta 45 i napiši mi što pokrenuti i što testirati.
```

## Stanje provedbe

### Makete (Claude Code, 29. 11. 2026) – ✅ **odobrene** (Kresimir 29. 11.: „makete mi se jako sviđaju, to je prava aplikacija“)

Odluke O2–O6 donesene 29. 11. (odj. 7). Makete kao klikabilno platno (privatna stranica, vidi je samo Kresimir dok je ne podijeli):
**https://claude.ai/artifact/3mvPwRZFqvzvQvdpkR8cBq**

- **Računalo (4 ekrana):** Heute · Inhalte › Antworten · Spieler › Suche · Betrieb › Regeln – 4 grupe lijevo, kartice gore, zaglavlje s izborom igre/jezika
  (vidljivo tek kad ih ima više – 44-06), broj otvorenih uz grupu.
- **Mobitel (4 ekrana):** isti ekrani u jednom stupcu, 4 grupe dolje kao u igri, velike tipke (≥ 44 px).
- **Heute:** semafor sustava, „Wartet auf dich“ (odgovori, partner ističe, prijavljena imena, plan dana) – dodir vodi na zadatak; brojke dana.
- **Antworten:** jedan odgovor po kartici (pitanje, unos, koliko puta/igrača, slično na popisu, prijedlog KI), 4 velike tipke s tipkama 1–4,
  ← / → / Strg+Z na računalu; filter i KI-pomoć iza gumba; poruka „… · Rückgängig“.
- **Spieler:** traženje (ime, Gast-broj, e-pošta) → kartica (Konto maskiran, Abo, Fahrscheine, vožnje, duelli, blokada) + radnje (Fahrscheine schenken,
  Namen zurücksetzen, Sperren, DSGVO izvoz, Konto löschen uz dvostruku potvrdu) + zadnje radnje iz dnevnika.
- **Regeln:** skupine (Fahrscheine · Züge · Abo & Paket · Gruppe · Probe · Erfolge & Bahnpunkte), uz svaku postavku jedna rečenica i „Standard: …“,
  promijenjena vrijednost istaknuta, „zurücksetzen“, traka „Wirkt sofort für alle · Verwerfen / Speichern …“ (prije spremanja: staro → novo).
- Izmišljeni primjeri podataka; tekst sučelja na njemačkom (kao admin danas).

**Sljedeće:** Kresimir pregleda (komentari na platnu ili u razgovoru) → ispravci → odobrenje → korak 1 (tehnički prijedlog i plan 45-01, odj. 9).

### Korak 1 – tehnički prijedlog i plan 45-01 (Claude Code, 29. 11. 2026) – čeka potvrdu Kresimira

**Struktura:** nova aplikacija **`B_App/admin-app/`** – Next.js 16 + React 19 kao igra, statični export, vlastiti `package.json`.
Kod admina se gradi posebno i **nikad ne ulazi u paket igre**; stari `B_App/admin/` radi usporedno dok novi ne pokrije sve (zatim u `_tmp`).
- **Zajedničko s igrom iz jednog izvora** (bez kopiranja): `web/app/kopf.css` i varijable iz `globals.css` (boje, veličine, tamna tema),
  `web/lib/texte.ts` + `web/texte/<jezik>.json` (ključevi `admin.*`), `Tipp` (ⓘ), font Poppins. Admin ih uvozi izravno iz `web/`
  (Next/Turbopack `root` = `B_App`). Vlastiti stil admina samo za raspored (`admin-app/app/admin.css`).
- **Stranice (statične rute):** `/` Heute · `/inhalte/antworten/` · `/inhalte/bestand/` (45-02) · `/spieler/…` (45-02) · `/betrieb/partner/` ·
  `/betrieb/zahlen/` · `/betrieb/regeln/` · `/betrieb/system/` (45-02) · `/hilfe/`. Ljuska: zaglavlje + 4 grupe (lijevo na računalu, dolje na mobitelu).
- **Prijava i sigurnost kao danas:** Supabase e-pošta + lozinka + TOTP (aal2), `is_admin()` i 44-06 (`admin_ich`, igra po adminu); vlastiti ključ sesije;
  Cloudflare Access na `admin.wieweit.com`; CSP u `_headers` kao danas (samo `auth.wieweit.com`).
- **Baza:** postojeće funkcije `admin_*` ostaju temelj. Nove (45-01): `admin_heute()` (otvoreni odgovori, partner ističe ≤ 7 dana, plan dana do kada,
  noćni poslovi iz `cron_log`, brojke dana), `standard` vrijednost postavki (`fahrschein_einstellungen.standard`) za „Standard: …“ i „zurücksetzen“.
  Opisi postavki prelaze iz baze (hrvatski) u jezični paket (`admin.regel.<ključ>`).
- **Objava (kraj Sprinta 45, admin do tada lokalno):** `npm run build` → `npx wrangler deploy --assets out --name wieweit-admin` (isto ime kao danas).
- **Lokalno:** `admin-app/`: `npm install` (jednom), `npm run dev` → http://localhost:3001.

**Plan 45-01 – podsprintovi (manji, SQL nakon svakog kojem treba):**
| # | Sadržaj | SQL |
|---|---|---|
| 45-01a | okvir aplikacije (ljuska, 4 grupe, računalo/mobitel, tema), prijava + TOTP, izbor igre/jezika (44-06), **Heute** | da (`admin_heute`) |
| 45-01b | **Inhalte › Antworten** – kartica po odgovoru, tipke 1–4 / ← → / Strg+Z, filter i KI-pomoć iza gumba, „Rückgängig“ | ne (postojeće funkcije) |
| 45-01c | **Betrieb › Regeln** – skupine, „Standard“, „zurücksetzen“, potvrda staro → novo, „Rückgängig“; Erfolge & Bahnpunkte | da (`standard`) |
| 45-01d | **Betrieb › Zahlen** i **Partner** (prijenos postojećeg, iste brojke), **Hilfe** + `admin-app/ANLEITUNG.md` | ne |

**Kresimir 29. 11.: „idemo“** – prijedlog i plan potvrđeni.

### 45-01a – okvir, prijava, Heute (Claude Code, 29. 11. 2026) – ✅ kod gotov, SQL izveden (Kresimir 29. 11.)

- **Nova aplikacija `B_App/admin-app/`** (Next.js 16 / React 19, statični export): `package.json`, `next.config.mjs` (Turbopack root = `B_App`),
  `tsconfig.json` (`@web/*` → `../web/*`), `scripts/vorbereiten.mjs` (prije dev/build kopira iz `web/` font, logo i jezike sučelja – generirano, `.gitignore`).
  **Izgled iz jednog izvora:** `layout.tsx` uvozi `web/app/kopf.css` i `web/app/globals.css`; `app/admin.css` samo raspored. **Tekstovi:** `web/lib/texte.ts`,
  ključevi `admin.app_*` (46 novih) + postojeći ključevi prijave. React komponente igre se ne dijele (svaka aplikacija svoj React) – vlastiti mali `Tipp`.
- **Prijava kao u starom adminu:** e-pošta + lozinka → TOTP (prvi put postavljanje s QR-kodom), `is_admin()` (aal2), vlastiti ključ sesije; jezik sučelja iz
  admin računa (44-06, `?sprache=xx` radi), izabrana igra (pamti se), zona i formati po igri.
- **Ljuska po maketi:** zaglavlje (logo, izbor igre i jezika – vidljivi tek kad ih ima više, „?“ = Hilfe, Abmelden), **4 grupe** lijevo (računalo) / dolje
  (mobitel ≤ 899 px), broj otvorenih odgovora uz Inhalte (osvježava se svake minute), kartice grupa.
- **Heute:** semafor (pg_cron poslovi + plan dana), „Wartet auf dich“ (odgovori s najstarijim i „sigurnim“ prijedlozima, partner ističe ≤ 7 dana, plan < 30 dana –
  dodir vodi na zadatak), „Heute bisher“ (aktivni igrači, vožnje, duelli, odgovori) – sve iz **`admin_heute(p_spiel)`**
  (migracija `supabase/migrations/20261129130000_sprint45_01a_admin_heute.sql`; samo igre koje admin smije; bez pristupa pg_cronu semafor kaže „kein Zugriff“).
- Ostale kartice (Antworten, Regeln, Zahlen, Partner, Spieler, Bestand, System) pokazuju „Kommt mit 45-01b … 45-02 – bis dahin im bisherigen Admin“.
- **Hilfe** (kratko o svakoj grupi) i **`admin-app/ANLEITUNG.md`** (njemački) – dopunjuju se u svakom podsprintu. `texte-pruefen` pregledava i `admin-app`.
- `B_App/CLAUDE.md`: `admin-app/` u strukturi.

**Provjera:** `tsc --noEmit` admin-app ✅ i web ✅; `npm run texte:pruefen` ✅ (i nad admin-app); SQL parser ✅ (1 PL/pgSQL funkcija); `npm install` u admin-app napravljen
(za tsc; `package-lock.json` ide u git). Aplikacija nije pokretana.

**Kresimir pokreće:**
1. **SQL Editor:** `migrations/20261129130000_sprint45_01a_admin_heute.sql`.
2. `B_App/admin-app/`: `npm run dev` → http://localhost:3001 (`npm install` je već napravljen).

**Kresimir testira:**
1. Prijava (e-pošta, lozinka, kod iz aplikacije) – isti račun kao stari admin.
2. Heute: semafor (zelen ako noćni poslovi rade i plan je dovoljno dug), zadaci s pravim brojkama (otvoreni odgovori isti kao u starom adminu), klik vodi na karticu;
   „Heute bisher“ – brojke dana.
3. Računalo: 4 grupe lijevo; mobitel (ili uski prozor): 4 grupe dolje, „?“ otvara Hilfe; kartice grupa rade; Abmelden.
4. Izgled kao igra (font, boje, gumbi) i kao maketa.

**Kresimir 29. 11.: 45-01a radi na localhostu** (prijava, Heute, navigacija). Ispravak nakon prvog pogleda: kod partnera kojemu zakup ističe danas
piše „heute“ umjesto „0“, a umjesto oznake `de` naziv igre.

**Odluka Kresimira 29. 11. 2026 – jezik sučelja admina:** mogućnost postoji (44-06; izbornik se pojavi kad postoji više datoteka jezika). **Prijevod
tekstova admina (npr. hr-HR) na kraju Sprinta 45**, kad su svi ekrani gotovi – datoteka označena „samo admin“, da je igra igračima ne nudi dok cijela igra
nije prevedena (oznaka u datoteci, npr. `"_nur_admin": true`; popis jezika igre je preskače).

### 45-01b – Inhalte › Antworten (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- **`admin-app/components/Antworten.tsx`** (ruta `/inhalte/antworten/`), po maketi: **jedan odgovor po kartici** – oznake (igra, dan, Hin/Rück N, pitanje),
  pitanje i granice, velik upis igrača (koliko puta, igrača, prvi put, varijante), **„Ähnlich auf der Liste“** (normalizacija kao u igri + udaljenost),
  **prijedlog KI** (sigurno = zeleno), polje **„Gilt als“** (ime za Heute gültig / Dauerhaft, popis odgovora za izbor), koliko se vožnji preračunava.
- **Odluke kao u starom adminu** (`admin_decide`: heute / dauerhaft / alias / falsch / pending = zurück), poslije odluke **odmah preračun** (`fahrt` → `preracun`);
  predloženi gumb je žut; **tipke 1–4, ← / →, Strg+Z** (ne dok se piše u polje); „Alias von …“ – pretraga i popis, Enter = prvi; poruka **„… · Rückgängig“**
  vraća zadnju odluku (kartica se vrati na isto mjesto). U filtru „offen“ odlučena kartica nestaje i dolazi sljedeća.
- **Filter** (status kao stari admin, „ab Datum“ = jučer po zoni igre, Neu laden) i **KI-Hilfe** (8 grupa, kopiraj prompt, zalijepi odgovor, Anwenden –
  isti format i `admin_vorschlaege`) **iza gumba**. Broj otvorenih u navigaciji se osvježava nakon svake odluke.
- `admin_lustig` se ne prikazuje (O6). 16 novih tekstova `admin.app_*`; ostali ključevi preuzeti iz starog admina (isti tekstovi). Uputa: odjeljak „Antworten“.

**Provjera:** `tsc --noEmit` admin-app ✅; `npm run texte:pruefen` ✅. Nije pokretano.

**Kresimir pokreće:** ništa novo – `admin-app/`: `npm run dev` (ako već radi, stranica se sama osvježi).

**Kresimir testira:**
1. Inhalte › Antworten: kartica s pitanjem, upisom, „Ähnlich“ i prijedlogom; broj „3 von N“ i broj u navigaciji isti kao u starom adminu.
2. Odluka mišem i tipkama 1–4 (Dauerhaft, Heute gültig, Alias – pretraga i Enter, Falsch) → sljedeća kartica, poruka s preračunom; **Rückgängig** / Strg+Z vraća.
3. Filter (npr. „Erledigt“ – kartica s „zurück“), ← / →.
4. KI-Hilfe: „Prompt kopieren“ jedne grupe, zalijepiti odgovor modela, „Anwenden“ – isto kao u starom adminu.
5. Mobitel / uski prozor: 4 velike tipke u dva reda.

**Odluka Kresimira 29. 11. 2026 – KI je osnova moderacije:** „sada kada radimo na više jezika KI je jedini i osnovni suport, a ne ručno pregledavanje“.
Poluautomatski, **bez API-ja i bez automatike**: svaki paket pitanja ručno se kopira (prompt u međuspremnik) u KI, odgovor se zalijepi u **jedno polje** i primijeni –
**za svaki jezik (igru) posebno**. Kad je KI siguran, sam odlučuje **Alias, Falsch, Heute gültig i Dauerhaft**.

### 45-01b2 – KI-Prüfung kao osnova (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka SQL

- **Migracija `supabase/migrations/20261129140000_sprint45_01b2_ki_moderation.sql`:** `answer_reviews.vorschlag` dopušta i **`heute`**;
  `admin_vorschlaege` (prepisana iz 44-06, provjera `admin_review_erlaubt` ostaje) **sigurne** prijedloge primjenjuje odmah za sve četiri vrste:
  alias → alias, falsch → falsch, **heute → heute gültig**, **neu → dauerhaft** (ime = prijedlog KI-ja ili upis), `decided_via = 'llm'`, razlog „Vorschlag LLM: …“.
  Nesigurno ostaje otvoreno s prijedlogom. Povratni oblik isti (`angewendet`, `fuer_dich`, `fehler`, `preracun`).
- **Prompt** (`admin.llm_prompt`): jezik igre („Spiel: Deutsch“ …), nova vrsta `heute` (samo danas točno, npr. aktualni događaj), `neu` = trajno pripada popisu,
  „sichere Antworten werden sofort übernommen – im Zweifel: unsicher“. Format `ID|art|Antwort|sicher|Grund` nepromijenjen.
- **Admin-app, Inhalte › Antworten:** na vrhu uvijek **KI-Prüfung** (`components/KiPruefung.tsx`) – jezik igre u naslovu, 8 paketa (Hin 1–2 … Rück 7–8,
  broj otvorenih bez prijedloga; klik = prompt u međuspremnik, najviše 150, ako međuspremnik ne radi – tekst za kopiranje), **jedno polje** za odgovor, „Anwenden“.
  S više igara i „Alle Spiele“ traži izbor igre (jedan jezik po krugu). Ispod **„Für dich“** – ručni pregled kao u 45-01b (samo ono što KI nije sigurno odlučio);
  novi filter **„Von KI entschieden“** (riješeno putem KI-ja, „zurück“ vraća). Zajednički tipovi i KI-format: `lib/antworten.ts`.
- **Stari admin:** prompt s jezikom igre, prijedlog `heute` se prikazuje i puni ime. Tekstovi: 6 novih `admin.app_*`, `admin.app_ki` uklonjen (gumb više ne postoji).
  Uputa (`ANLEITUNG.md`): odjeljak „KI-Prüfung“.

**Provjera:** `tsc --noEmit` admin-app ✅ i web ✅; `npm run texte:pruefen` ✅; `texte:admin` ✅; `node --check admin.js` ✅; SQL parser ✅. Nije pokretano.

**Kresimir pokreće:**
1. **SQL Editor:** `migrations/20261129140000_sprint45_01b2_ki_moderation.sql`.
2. Admin-app samo osvježiti (dev server već radi).

**Kresimir testira:**
1. Antworten: gore „KI-Prüfung · Deutsch“ s 8 paketa i brojevima; klik → prompt u međuspremniku (na početku „Spiel: Deutsch“).
2. Zalijepiti u KI, cijeli odgovor u jedno polje → „Anwenden“: poruka „N übernommen, M für dich zum Prüfen“, brojevi paketa i navigacije padaju.
3. Filter „Von KI entschieden“: sigurne odluke (i Heute gültig / Dauerhaft) s „(Vorschlag LLM)“; „zurück“ vraća u otvorene.
4. „Für dich“: nesigurni s prijedlogom (žuti gumb), ručna odluka kao prije.

**Kresimir 29. 11.: SQL 45-01b2 izveden.** Ispravak: „Rück paketa nema više (od toga smo odustali), ali imamo Regio lige u kojima ljudi također mogu
predlagati odgovore i to moramo isto provjeriti.“

### 45-01b3 – paketi po ligi (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- Regio odgovori su već bili u redu za pregled (`admin_queue` filtrira po glavnoj igri – `spiel_haupt`), ali su se miješali s Bundesligom u paketima Hin/Rück.
- **Paketi po ligi** (`lib/antworten.ts` `paketeBauen`): red po ligi – **Bundesliga Fragen 1–2 · 3–4 · 5–6 · 7–8**, **svaka Regio liga jedan paket**
  („alle Fragen“, 6 pitanja). Rück paketi uklonjeni. Lige iz `public.spiele` (čitanje dopušteno, redom `reihenfolge`; naziv Regio lige bez „WieWeit?“).
- „Für dich“: na kartici naziv lige (npr. „Regio Nord“) i „Frage N“ umjesto „Hin N“; u filtru novi izbor **Liga** (sve / Bundesliga / Regio liga).
- 4 nova teksta (`admin.app_fragen`, `app_alle_fragen`, `app_frage_nr`, `app_liga`). Stari admin (`admin/`) zadržava svoje grupe Hin/Rück dok ga novi ne zamijeni.

**Provjera:** `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅; `texte:admin` ✅. Nije pokretano.

**Kresimir pokreće:** ništa – admin osvježiti.

**Kresimir testira:** KI-Prüfung – redovi Bundesliga (4 paketa) i Regio Nord / Ost / West / Südwest / Bayern (po 1 paket) s brojevima; prompt Regio paketa
sadrži regio pitanja; „Für dich“ → Filter → Liga.

**Odluka Kresimira 29. 11. 2026 – prompt na jeziku igre:** „upute za KI moraju biti na jeziku igre, ne na hrvatskom … prompt mora pratiti jezik igre
u potpunosti“ (admin s hrvatskim sučeljem i admin s njemačkim sučeljem za istu igru generiraju isti prompt).

### 45-01b4 – prompt u potpunosti na jeziku igre (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- `web/lib/texte.ts`: nova funkcija **`tIn(sprache, key, vars)`** – tekst iz datoteke zadanog jezika (s osnovom, rezerva de-DE), neovisno o jeziku sučelja.
- `KiPruefung.tsx`: prije slaganja prompta učita datoteku jezika igre (`spracheLaden`); upute (`admin.llm_prompt`), natpisi blokova (`p_frage`, `p_grenzen`,
  `p_liste`, `p_eingaben`, `p_spieler`, `auch`), datum (format jezika igre) i naziv jezika (`sprachName` – na samom tom jeziku) – sve na jeziku igre.
  Gumbi, poruke i ostatak ekrana ostaju na jeziku sučelja admina.
- `web/texte/README.md`: popis ključeva prompta – moraju biti prevedeni u datoteci svakog jezika igre; format i riječi `alias/neu/heute/falsch/sicher/unsicher`
  se ne prevode; u datoteci „samo admin“ (hr-HR) se za prompt ne koriste. `B_App/CLAUDE.md` (Jezik): pravilo upisano.
- Stari admin ima samo de-DE (`admin/texte.js`) – njegov prompt je ionako na njemačkom (jedina igra danas).

**Provjera:** `tsc --noEmit` web ✅ i admin-app ✅; `texte:pruefen` ✅. Nije pokretano.

**Kresimir pokreće:** ništa – admin osvježiti. **Testira:** prompt jednog paketa je isti kao prije (njemački); s `?sprache=xx` (pseudo) ekran je u
[zagradama], a prompt u međuspremniku **bez** zagrada, na njemačkom.

**Kresimir 29. 11. – prvi test KI-Prüfunga:** (1) „Anwenden“ s ~150 redaka → `canceling statement due to statement timeout` (cijeli poziv vraćen, ništa
primijenjeno); (2) kopiranje prompta nije uspjelo, tekst se pojavio u polju i otvorio se Copilot.

### 45-01b5 – ispravci KI-Prüfunga (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- **Anwenden u dijelovima po 20 redaka** (`KI_TEIL`): svaki dio je zaseban poziv `admin_vorschlaege` (zasebna transakcija) – ispod vremenskog ograničenja
  baze; napredak „Wird angewendet … 40 von 150“. Ako dio ne uspije: primijenjeno ostaje, poruka „Abgebrochen ab Zeile N“, odgovor ostaje u polju i
  ponovno „Anwenden“ nastavlja (već odlučeni se preskaču – „schon entschieden“).
- **Kopiranje:** preglednik dopušta upis u međuspremnik samo neposredno nakon klika, a prompt se slagao tek nakon učitavanja svih pitanja (jedno po jedno).
  Sada se upis pokreće odmah na klik (`ClipboardItem` s obećanjem teksta), pitanja se učitavaju usporedno. Rezervno polje s promptom više se **ne označava
  samo** – automatsko označavanje cijelog teksta otvaralo je Copilot u Edgeu.
- 2 nova teksta (`admin.app_ki_laeuft`, `admin.app_ki_abbruch`). Stari admin šalje sve odjednom – za KI-provjeru koristiti novi admin.

**Provjera:** `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano.

**Kresimir 29. 11.:** „dodaj polje u kojem će biti izgeneriran paket za LLM i ispod toga jednostavno Copy i tek to kopira u međuspremnik … klik na prvu
grupu generira prompt sa 50 pitanja … nakon što je vraćen odgovor ažurira se broj neodgovorenih pitanja i ponovni klik na grupu generira sljedeći prompt.“

### 45-01b6 – prompt u polju, „Prompt kopieren“ posebno, 50 po promptu (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- `KiPruefung.tsx`: **klik na paket samo složi prompt** u vidljivo polje (naslov „Prompt für die KI · Bundesliga · Fragen 1–2 · 50 Eingaben (noch N danach)“),
  izabrani paket istaknut; **gumb „Prompt kopieren“ ispod polja** kopira u međuspremnik (izravno na klik – pouzdano, bez `ClipboardItem` trika iz b5).
  Polje odgovora + „Anwenden“ (u dijelovima po 20) kao prije; nakon uspjeha oba polja se prazne, brojevi se osvježe, poruka „Für die nächsten Eingaben
  das Paket erneut wählen“ – ponovni klik složi sljedećih 50 (primijenjeni imaju prijedlog i više nisu „ohne Vorschlag“).
- **`LLM_MAX` 150 → 50.** 5 novih tekstova, `app_ki_schritte` i `app_tipp_ki` prilagođeni. Uputa: koraci 1–4.

**Provjera:** `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano.

**Kresimir 29. 11.:** kopiranje radi, „Anwenden“ i s 20 redaka → `statement timeout` (0 übernommen).

### 45-01b7 – Erfolgi nakon odluke u pozadini (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka SQL

- **Uzrok:** okidač `fs_review` (Sprint 20) na svaku odluku moderacije **odmah** računa `fortschritt_berechnen` za svakog igrača koji je upisao taj odgovor
  (≈ 0,2 s po igraču – isto mjerilo kao `fortschritt_teil`, 4 s ≈ 20 igrača). 20 odluka s više igrača > 8 s ograničenja za prijavljene.
- **Migracija `supabase/migrations/20261129150000_sprint45_01b7_fortschritt_warteschlange.sql`:** tablica `fortschritt_warteschlange` (samo funkcije);
  `fs_trg_review` igrače samo upiše u red; `fortschritt_warteschlange_abarbeiten(40)` – pg_cron **svake minute** (`wieweit-fortschritt-warteschlange`),
  najviše 40 s po krugu. Erfolgi igrača osvježe se najviše ~1 min kasnije. Vrijedi i za pojedinačne odluke u adminu.
- Kod admina bez izmjene (dijelovi po 20 ostaju).

**Provjera:** SQL parser ✅ (9 izjava, 2 PL/pgSQL funkcije). Nije pokretano.

**Kresimir pokreće:** SQL Editor → `migrations/20261129150000_sprint45_01b7_fortschritt_warteschlange.sql`.

**Kresimir testira:** isti odgovor KI-ja → „Anwenden“ (napredak po 20, bez greške); `select count(*) from public.fortschritt_warteschlange;` odmah > 0,
minutu kasnije 0; `select jobname, active from cron.job;` ima `wieweit-fortschritt-warteschlange`.

### Pregled opterećenja (Claude Code, 29. 11. 2026) – razgovor u tijeku, NIŠTA nije mijenjano

Povod: „Anwenden“ → statement timeout; Kresimiru se srušilo cijelo računalo (localhost ugašen). **SQL 45-01b7 NIJE izveden i ne izvoditi** – zamjenjuje ga
novi pristup (odluka Kresimira: Erfolgi samo za jednog igrača koji je nešto napravio, za sve jednom noću; „ne može ići svake minute“).

Nalazi (iz koda, nije mjereno):
- `fortschritt_berechnen` (~290 redaka) zovu okidači odmah: `fs_review` (svi igrači odgovora – uzrok pada), preračun vožnje (`apply_recalc` → 2× po vožnji;
  promjena rijetkosti = sve jučerašnje vožnje), `fs_liga` (svi članovi lige), kraj vožnje 2× (journeys + journey_answers), duel/grupa/prozor 1×.
- Admin: `admin_queue` (3 podupita po retku, `recalc_impact`) – KI-Prüfung s limitom 2000 pri otvaranju i nakon svakog „Anwenden“ + „Für dich“ 300;
  `admin_pending_count` svake minute.
- Igra: intervali u redu (3–4 s samo u duelu, ostalo uz vidljivu karticu); `fahrscheine_stand` svakih 60 s pokreće i `fahrscheine_auffuellen`; indeksi postoje.

Prijedlog (čeka odluku): (1) Erfolgi: kraj vožnje/duela 1 preračun; moderacija, preračun vožnji i liga bez izračuna odmah – noćni posao (proširen na sve);
b7 povući. Otvoreno pitanje Kresimiru: liga/moderacija tek noću ili igrač koji je sam nešto napravio odmah? (2) Admin: laka funkcija (brojevi po paketu) +
redci samo kliknutog paketa (50). (3) `fahrscheine_stand` bez intervala 60 s. Prije izmjena: upiti za mjerenje u SQL Editoru. Rušenje računala: uzrok još
nije potvrđen (vjerojatno teret localhost-a; provjeriti petlje u admin-appu).

**Odluka Kresimira 29. 11. 2026 – Erfolgi i Bahnpunkte bez preračunavanja:** „Bahnpunkte se računaju samo jednom kada su osvojeni i gotovo, nema
preračunavanja. Ako se netko pomakne malo ispod praga, sve je u redu, jer svakako mora dostići sljedeći prag. To ne smije biti nikakvo dodatno opterećenje
za bazu; Erfolgi su samo dekoracija, a zamjena Bahnpunkte neće puno donositi, ali ne smije trošiti ni procesore ni snagu nepotrebno.“
- Osvojeno ostaje (razine Erfolga i stavke Bahnpunkte se nikad ne ispravljaju unatrag – ni nakon preračuna vožnje, moderacije, spajanja računa).
- Novi događaj samo dodaje (kraj vožnje, duela, grupnog izazova) – bez čitanja povijesti igrača i tuđih vožnji.
- Moderacija, preračun vožnji i liga ne pokreću ništa. Brojke koje ovise o drugima (Rarität, Einsamer Wolf, Tagesbester, liga-Tagessieg): jedan noćni
  prolaz samo za jučerašnji dan.
- Predloženi koraci (čeka „idemo“): (1) maknuti okidače fs_review / fs_answers_upd / fs_liga (mali SQL; b7 se povlači); (2) brojanje „samo dodaj“;
  (3) admin laka funkcija + fahrscheine_stand bez intervala.

**Kresimir 29. 11.:** rijetkost – „preračunavanje samo kada su prihvaćeni novi odgovori od admina … brojač +1“; „idemo sada promijeniti sve ono što smo
dogovorili uz točnu specifikaciju što nam još ostaje u bazi“. Migracija 45-01b7 povučena (`B_App/_tmp/45-P_vorher/`).

### 45-P1 … P3 – baza i aplikacije bez nepotrebnog preračunavanja (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka SQL + deploy

| Korak | Datoteke | Što |
|---|---|---|
| **P1** | `migrations/20261129160000_sprint45_p1_okidaci_seltenheit.sql`, `functions/fahrt/index.ts` | okidači Erfolga nakon moderacije i preračuna vožnje maknuti; `apply_recalc` = brojač odgovora ±1 za konačan dan; satni posao: konačna rijetkost jučerašnjeg dana JEDNOM, nikad više preračun cijelog dana zbog moderacije |
| **P2** | `migrations/20261129170000_sprint45_p2_erfolge_nur_dazu.sql`, `functions/fahrt/index.ts` | Erfolgi i Bahnpunkte „samo dodaj“; noćni prolaz samo za zatvoren dan; spajanje računa: jedan puni izračun (Edge) |
| **P3** | `migrations/20261129180000_sprint45_p3_admin_ki_pakete.sql`, `admin-app` (KiPruefung, AdminApp), `web/components/Fahrscheine.tsx` | admin: brojevi paketa (`admin_ki_pakete`) + redci kliknutog paketa (`admin_ki_paket`), brojač otvorenih brži i svakih 5 min; igra: `fahrscheine_stand` bez intervala 60 s |

#### Specifikacija – što u bazi ostaje i kada se pali

**Erfolgi i Bahnpunkte (nakon P2)** – osvojeno ostaje, ništa se ne ispravlja unatrag:

| Događaj | Okidač → funkcija | Što radi | Što čita |
|---|---|---|---|
| kraj vožnje | `fs_answers_ins` → `fortschritt_fahrt(vožnja)` | + brojke te vožnje (Fahrten, Ziele, km, Raketen, perfekt, geblitzt, Mitternacht, Frühaufsteher, Punktlandung, knapp daneben, Doppelrakete, Heimspiel, Feiertag, großer Tag), niz dana, karta lige (nova polja + postoci), lige igrača, Bahnpunkte `fahrt` / `ziel` / `rakete` / `serie`, nove razine | tu vožnju i njezine odgovore, vožnje igrača TOG dana, njegove retke `fortschritt_stand` (najviše 7), njegove lige |
| kraj duela | `fs_duelle` → `fortschritt_duell(duel, igrač)` | + Duelle, Siege, Remis, perfekt, Aufholjagd, niz pobjeda, najviši Elo, Bahnpunkte `duell` | taj duel |
| grupni izazov – igrač gotov | `fs_gruppe_t` → `fortschritt_gruppe_spieler` | + gestartet, volle Zehn, Bahnpunkte `gruppe` (najviše `gruppe_max_tag` dnevno) | taj izazov, današnje stavke `gruppe` |
| grupni izazov – kraj | `fs_gruppe_d` → `fortschritt_gruppe_ende` | pobjedniku + Gruppensieg i Bahnpunkte `…:sieg` | sudionike tog izazova |
| karta iz prozora | `fs_fenster` | + Frühzug / Pendlerzug / Duell-Fenster | ništa |
| ulazak u ligu | `fs_liga` (samo insert) → `fs_liga_werte` | broj liga, osnovanih liga i suigrača – samo za tog igrača (suigrači ostalih članova osvježe se pri njihovoj sljedećoj vožnji) | lige tog igrača |
| noć, 23:20 UTC | pg_cron `wieweit-fortschritt-nacht` → `fortschritt_nacht()` | za svaki ZATVOREN dan koji još nije obrađen (`fortschritt_tag_fertig`): Einsamer Wolf, Rarität, Tagesbester (od `min_fahrten_tag` vožnji), pobjeda dana u Freundesligi (+ Bahnpunkte `liga`); priznati predloženi odgovori zadnja 2 dana (+ `antwort`, jednom – `fortschritt_gezaehlt`) | vožnje i odgovore tog jednog dana |

Ne pokreće više ništa: odluka moderacije, preračun vožnje, promjena rezultata vožnje, izlazak iz lige, promjena igrača u duelu.

**Puni izračun** `fortschritt_berechnen` (čita cijelu povijest) ostaje nepromijenjen, ali ga zovu samo: admin „Alle neu berechnen“ (`fortschritt_teil`),
spajanje gosta s računom (Edge `fahrt`, jednom) i `test_heute_loeschen` (tester). Nakon njega `fortschritt_zustand_neu` uskladi stanje brojanja.

Nove tablice i stupci: `fortschritt_stand.zustand` (niz dana, niz pobjeda), `fortschritt_stand.felder` (osvojena polja lige), `fortschritt_tag_fertig`,
`fortschritt_gezaehlt`. Greške brojanja idu u `fortschritt_fehler` i nikad ne zaustavljaju vožnju ni duel.

**Svjesna pojednostavljenja (odluka: sitna odstupanja su u redu):** naknadni preračun vožnje ne mijenja Erfolge ni Bahnpunkte; Tagesbester i Rarität
računaju se sa stanjem u 00:20 (kasnija moderacija ih ne mijenja); „gestartet“ se broji kad izazivač završi svoj dio; km se zbrajaju zaokruženi po vožnji.

**Rijetkost i preračun vožnji (nakon P1):**

| Kada | Što |
|---|---|
| svaki sat (:05) | „Stand“ statistike odgovora za DANAS (jedan upit po ligi; ne boduje se); e-poruka u 9 / 12 / 15 / 18 h; red za preračun (do 40 vožnji) |
| ponoć (prvi sat u kojem dan još nije konačan) | konačna rijetkost dana (`stats_berechnen … final`) + preračun vožnji tog dana – JEDNOM |
| odluka moderacije (danas / jučer) | `recalc_enqueue`: u red samo vožnje s tim odgovorom; pri preračunu `apply_recalc` pomakne brojač (`answer_daily_stats.n`, `share`) starog i novog odgovora; `seltenheit` ostalih se ne dira |
| stariji dani | ništa |

**Ostalo što radi samo:** `duell_ablauf` svakih 10 min (istek duela – nekoliko malih izmjena), `statistik_nacht` 23:35 UTC (snimak brojki 2 dana,
zaključivanje zakupa).

**Na zahtjev (po kliku, ne sprema se) – nije mijenjano:** `meine_statistik`, `liga_tabelle`, `meine_ligen_heute`, `spieler_info`, `admin_statistik`,
`admin_heute`, `admin_queue` („Für dich“, 300 redaka). Javne stranice Workera imaju predmemoriju.

**Provjera:** SQL parser ✅ (P1: 6 izjava / 2 funkcije; P2: 34 / 14; P3: 5 / 3) + svaki SQL izraz unutar PL/pgSQL funkcija kroz parser (194 izraza, 0 grešaka);
`tsc --noEmit` admin-app ✅ i web ✅; `texte:pruefen` ✅. **Nije izvedeno ni na jednoj bazi** (samo sintaksa); `deno check` nije dostupan na ovom računalu.

**Kresimir pokreće (redom):**
1. SQL Editor: P1, zatim P2 (jedan za drugim, prije daljnjeg testiranja KI-Prüfunga), zatim P3.
2. Deploy Edge funkcije `fahrt` (`supabase:sync` nije potreban – `lib/` nije mijenjan).
3. Igra: build + deploy (zbog `Fahrscheine.tsx`) – nije hitno. Admin: samo osvježiti.

**Kresimir testira:**
1. Provjera okidača (upit na dnu P2): nema `fs_review`, `fs_answers_upd`, `fs_journeys`.
2. KI-Prüfung: paketi pokazuju brojeve odmah; „Anwenden“ prolazi (po 20) bez timeouta.
3. Jedna vožnja i jedan duel testnim računom: Erfolge / Bahnpunkte rastu (Fahrgast → Erfolge);
   `select * from public.fortschritt_fehler order by id desc limit 5;` bez novih redaka.
4. Sutra ujutro: `select * from public.fortschritt_tag_fertig order by am desc limit 6;` – današnji dan obrađen.

**Odluke Kresimira 29. 11. 2026 (nakon specifikacije):**
- **Spajanje gosta s postojećim računom ostaje kako jest** (jedan puni izračun za taj jedan račun, Edge `fahrt`).
- **Gumb „Alle neu berechnen“ se ukida:** „Erfolge koje budemo imali na launch dan su tu i gotovo … bit ove aplikacije su odgovori i zabava kod rješavanja
  kviza.“ Uklonjen iz `admin/erfolge.js` (kopija u `_tmp/45-P_vorher/`), 4 teksta `admin.ef_neu*` uklonjena, novi `admin.ef_kuenftig`
  („Änderungen gelten für künftige Fahrten und Duelle – Erreichtes bleibt.“); P3 oduzima pravo na `admin_fortschritt_neu` (funkcija ostaje u bazi).
  Promjena pragova ili bodova u adminu vrijedi samo za buduće događaje; novi Erfolg kreće od trenutka uvođenja.
- Puni izračun zovu još samo: spajanje računa i `test_heute_loeschen` (tester).

**Kresimir 29. 11.: SQL P1, P2 i P3 izvedeni.** Nove odluke:
1. **Detaljna povijest 15 dana:** rezultat vožnje ostaje, detalji (odgovori) se nakon 15 dana brišu – „motivira na ponovno igranje starih dana, a ipak
   nudimo povijest; imat ćemo još i duele“.
2. **Konačna rijetkost ne mijenja rezultat:** „samo onome koji je prijavio nešto i priznato je se obračuna, ostalima ne – kako je bilo, bilo je“.

### 45-P4 – rezultat vožnje se više ne mijenja u ponoć (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka deploy `fahrt`

- `supabase/functions/fahrt/index.ts`: prekidač **`SELTENHEIT_AUS_SPIELERN = false`** – vožnja se uvijek boduje rijetkošću s popisa (`seltenheit_start`);
  zatvoren dan više ne uzima rijetkost iz odgovora igrača i u ponoć se **ne preračunavaju sve vožnje dana** (`recalc_tag` se ne zove).
  Statistika dana se i dalje jednom zaključi (`stats_berechnen … final`) – samo za prikaz („Im Vergleich“, udio, Reisen) i za brojač u `apply_recalc`.
- Preračun ostaje samo za vožnju igrača čiji je predloženi odgovor priznat (`recalc_enqueue` → `apply_recalc`), danas i jučer.
- Time nestaje ograničenje br. 1 iz `PLAN_Skaliranje.md` (ponoćni preračun). Već preračunate stare vožnje ostaju kakve jesu.
- **Otvoreno (igra, nije mijenjano):** tekstovi koji najavljuju promjenu u ponoć više ne vrijede – `fahrtenbuch.vorlaeufig` („Vorläufig – endgültig nach
  Mitternacht.“), `fahrtenbuch.bei_ankunft`, `bilanz.bei_ankunft`, `antwort.legende`, komentar u `Partie.tsx` (Sprint 27). Uskladiti u posebnom malom koraku.
- **15 dana – NIJE provedeno** (brisanje podataka, treba pripremu): o `journey_answers` starijih dana ovise Fahrtenbuch-arhiv (pravo `fahrtenbuch_archive` / Abo),
  `meine_statistik`, stranice kolodvora, puni izračun Erfolga (spajanje računa) i `answer_entries` (briše se kaskadno). Redoslijed u `PLAN_Skaliranje.md`.

**Provjera:** samo pregled izmjene (3 mjesta); `deno check` nije dostupan na ovom računalu.
**Kresimir pokreće:** iz `B_App`: `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api --no-verify-jwt` (`supabase:sync` nije potreban).

**Kresimir 29. 11.: deploy `fahrt` napravljen; vožnja ubrojena (Bahnpunkte `fahrt` 28 + `rakete` 5, `fortschritt_fehler` prazan); KI-Prüfung radi – paket ispražnjen.**
Dodano na zahtjev: polje **„Eingaben pro Prompt“** (10–200, zadano 50, pamti se u pregledniku) u KI-Prüfungu – `KiPruefung.tsx`, `lib/antworten.ts` (`LLM_MIN`, `LLM_GRENZE`), 2 teksta. `tsc` ✅, `texte:pruefen` ✅. Bez SQL-a.

### 45-P4b – igra: rezultat više nije „vorläufig“ (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka build + deploy igre

- `Tagesbilanz.tsx`: uklonjena oznaka „· vorläufig“ s objašnjenjem; `Fahrtenbuch.tsx`: uklonjen redak „Vorläufig – endgültig nach Mitternacht.“
- Ostaje „Bei Ankunft … → endgültig …“ – pokazuje se samo ako je rezultat stvarno promijenjen (priznat vlastiti odgovor).
- 4 teksta uklonjena (`fahrtenbuch.vorlaeufig`, `bilanz.vorlaeufig`, `tipp.vorlaeufig`, `tipp.vorlaeufig_label`). Pravila („je seltener, desto weiter“) nepromijenjena.
- Worker „Vorläufig bis Mitternacht.“ na stranici jučerašnjeg dana ostaje (brojke dana se do ponoći još mijenjaju moderacijom).
- Komentar u Edge `fahrt` usklađen (bez promjene ponašanja) – novi deploy funkcije nije nužan.

**Provjera:** `tsc --noEmit` web ✅; `texte:pruefen` ✅. Nije pokretano. **Kresimir:** build + deploy igre (zajedno s `Fahrscheine.tsx` iz P3).

**Dogovor 29. 11.:** dalje po planu – 45-01c Regeln, 45-01d, 45-02 (System s mjerenjem); prije lansiranja sprint „Skaliranje“ (statistike na brojače, „Im Vergleich“ na brojače, detalji 15 dana). Zasad jedini korisnik baze je Kresimir.

### 45-01c1 – Betrieb › Regeln: postavke (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka SQL

- **Migracija `supabase/migrations/20261129190000_sprint45_01c_regeln_standard.sql`:** stupac `fahrschein_einstellungen.standard` (početne vrijednosti
  iz 37-05; bez standarda: Paddle price ID i popis testera), `admin_einstellungen()` vraća `standard`, nova **`admin_einstellungen_setzen(p jsonb)`** –
  više postavki odjednom, sve ili ništa, prozor „od–do“ se provjerava nakon svih upisa. Stara `admin_einstellung_setzen` ostaje (stari admin).
- **`admin-app/components/Regeln.tsx`** (ruta `/betrieb/regeln/`), po maketi: skupine (kostenlose Fahrscheine · Züge · Abo · Paket · Gruppe · Probe ·
  Testmodus), uz postavku rečenica (postojeći tekstovi `admin.es_h_*`), „Standard: …“ i vrijeme zadnje promjene; promijenjen redak žut,
  „zurücksetzen“; traka na dnu „N Änderungen · Wirkt sofort für alle Spieler“ s popisom **staro → novo**, „Verwerfen / Speichern“;
  nakon spremanja „… · Rückgängig“ (vraća prethodne vrijednosti istom funkcijom).
- 12 novih tekstova (`admin.app_*`, `admin.es_h_testmodus_emails`). Uputa: odjeljak „Betrieb › Regeln“.
- **Erfolge & Bahnpunkte → 45-01c2** (kartica s obavijesti; do tada stari admin).

**Provjera:** SQL parser ✅ (7 izjava, 2 funkcije, 29 izraza); `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano.

**Kresimir pokreće:** SQL Editor → `migrations/20261129190000_sprint45_01c_regeln_standard.sql`; admin osvježiti.

**Kresimir testira:**
1. Betrieb › Regeln: sve postavke kao u starom adminu (Einstellungen), iste vrijednosti; uz njih „Standard: …“.
2. Promijeniti jednu vrijednost → redak žut, traka dolje „alt → neu“; „Verwerfen“ vraća; „Speichern“ → poruka + „Rückgängig“ vraća staru vrijednost.
3. „zurücksetzen“ kod promijenjene postavke; Frühzug „von“ poslije „bis“ → greška, ništa nije spremljeno.
4. Mobitel / uski prozor: traka stoji iznad donje navigacije.

**Kresimir 29. 11.: SQL 45-01c izveden, Regeln radi** (žuti redak, traka za spremanje).

### 45-01c2 – Regeln: Erfolge & Bahnpunkte (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- `Regeln.tsx`: ispod postavki naslov „Erfolge & Bahnpunkte“ – kartica **Bahnpunkte, Stufen und Tausch** (18 brojki iz `fortschritt_konfig`, opisi
  `admin.eb_h_*`) u istom načinu rada: žuti redak, traka staro → novo, „Speichern“ (`admin_bp_setzen`, jedna po jedna), „Rückgängig“.
  Ove brojke nemaju „Standard“ (nema stupca; po potrebi kasnije).
- `RegelnErfolge.tsx`: Erfolgi po skupinama (Fahren · Wissen · Karte · Duell · Gemeinsam · Züge · Sammlung) – naziv, tekst, pragovi, Bahnpunkte, koliko
  igrača je doseglo koju razinu; **Bearbeiten** → obrazac (naziv, tekst, „Text bei 1“, Hinweis za tajne, 8 pragova, bodovi, geheim, aktiv) →
  `admin_erfolg_setzen`; poruka „… · Rückgängig“ vraća prethodno stanje.
- Bez gumba „Alle neu berechnen“ (ukinut); tekst `admin.ef_hinweis` usklađen. 3 nova teksta.
- **Otvoreno do kraja Sprinta 45:** tekstovi Erfolga na drugim jezicima (`erfolg_texte`, 44-09) – zasad samo stari admin (danas postoji samo de-DE).

**Provjera:** `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano. **Kresimir:** admin osvježiti.

**Kresimir testira:** brojke i Erfolgi isti kao u starom adminu (Erfolge); promjena jedne brojke Bahnpunkte + „Rückgängig“; „Bearbeiten“ jednog Erfolga
(npr. tekst) + „Rückgängig“; pragovi s 7 brojeva → greška „genau 8 Zahlen“.

### 45-01d1 – Betrieb › Zahlen (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- **`admin-app/components/Zahlen.tsx`** (ruta `/betrieb/zahlen/`): prijenos kartice „Statistik“ iz starog admina – iste funkcije i iste brojke:
  `admin_statistik` (15 pločica, dijagram aktivnih, tablica tijeka, igre u razdoblju), `admin_fahrscheine` (zaliha i karte po danu),
  `admin_statistik_nachholen` („Zeitraum neu berechnen“), `admin_statistik_spiele` (izbor igre / lige; zadana igra iz zaglavlja).
  Filtar: od / do, 7 · 30 · 90 dana · seit Start, Tag / Woche / Monat; mijenja se odmah (bez gumba „Neu laden“). CSV i ispis (PDF).
- Dio o partnerima (zakupi, mjesta) iz stare Statistike ide u **Partner (45-01d2)** – kako je dogovoreno u maketama.
- 1 novi tekst (`admin.app_tipp_zahlen`); svi ostali tekstovi postojeći. CSS: tablice, dijagram, ispis.

**Provjera:** `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano. **Kresimir:** admin osvježiti.

**Kresimir testira:** Betrieb › Zahlen – pločice i tablice iste kao u starom adminu za isto razdoblje i igru; promjena razdoblja / grupiranja / igre;
CSV se otvara u Excelu; Drucken → pregled ispisa bez navigacije.

### 45-01d2a – Betrieb › Partner: raspored, zakupi, logo (Claude Code, 29. 11. 2026) – ✅ kod gotov, bez SQL-a

- **`admin-app/components/Partner.tsx`** + **`lib/partner.ts`** (ruta `/betrieb/partner/`): prijenos kartice „Partner“ (37-09), iste funkcije baze –
  `admin_partner` (raspored liga × vozilo × tjedan, zakupi, prognoza prikaza), `admin_partner_speichern`, `admin_partner_storno`, `admin_partner_konfig`
  (standardni TKP); logo u Supabase Storage (bucket `partner`, bez prepisivanja, PNG/SVG/WebP/JPEG ≤ 300 KB, pregled u krugu).
  Raspored: „+“ = novi zakup na tom mjestu, ime = otvori zakup; popis zakupa sa stanjem; obrazac (novi / izmjena / storno prije početka).
- Blok „Sponsoren“ iz stare Statistike (Sprint 23, `admin_sponsoren`) se ne prenosi – zamijenio ga je Partner (37-09); zauzetost se vidi u rasporedu.
- 3 nova teksta (`admin.app_tipp_partner`, `app_partner_plan`, `app_partner_liste`); ostalo postojeći `admin.pa_*`.
- **45-01d2b (sljedeće):** izvještaj za partnera, osnova za račun, CSV zakupa i svih zakupa, Mediadaten (ispis / PDF).

**Provjera:** `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano. **Kresimir:** admin osvježiti.

**Kresimir testira:** raspored isti kao u starom adminu; „+“ otvara obrazac s tom ligom, vozilom i tjednom; novi testni zakup s logom (pregled) → sprema se i
pojavi u rasporedu; izmjena imena; storno zakupa koji još nije počeo; preklapanje na istom vozilu → greška baze.


**Kresimir 29. 11.: Betrieb › Zahlen → „canceling statement due to statement timeout“.** Uzrok (dva dijela): (1) stranica je pri otvaranju slala isti teški upit `admin_statistik` više puta istodobno (prvo učitavanje, pa ponovno kad stigne popis igara; u razvoju React efekte pokreće dvaput) i uz to `admin_fahrscheine`; (2) `admin_statistik` za svaki prikazani dan posebno broji aktivne igrače iz vožnji i duela (30 upita za 30 dana), iako je taj broj već u snimku dana.

**Ispravak 45-01d1b (kod gotov):** `Zahlen.tsx` – statistika se traži tek kad je izbor igre poznat, 0,4 s nakon zadnje promjene filtra, nikad isti izbor dvaput i nikad dva upita istodobno; karte tek nakon statistike; zadano razdoblje ne počinje prije Tag 1. Migracija `20261129200000_sprint45_01d1_statistik_schneller.sql`: `admin_statistik` (kopija iz Sprinta 22, jedna izmjena) – po danu „aktive_gesamt“ iz snimka. Parser ✅, tsc ✅. Nije mjereno koliko upit sada traje – ako i dalje prelazi ograničenje, sljedeće su na redu „spieler_gesamt“ i povratak (oba čitaju cijelu povijest) → brojači u sprintu „Skaliranje“.

**Kresimir 29. 11.: SQL 45-01d1 (statistik_schneller) izveden.** Odluka: brojači sada, prije nastavka admina – plan i stanje koraka K1 … K7 u
`PLAN_Skaliranje.md`. **45-K1a** (kod gotov, čeka SQL `20261129210000_sprint45_k1a_statistik_zaehler.sql`): tablice aktivnosti i živi brojači dana;
čitanje se još ne mijenja. Provjera: SQL parser ✅ (27 izjava, 5 funkcija, 43 izraza). Nije izvedeno na bazi.

**Kresimir 29. 11.: K1a izveden – početno stanje brojača točno (1 vožnja, 1 aktivan).**
**45-K1b (kod gotov, čeka SQL `20261129220000_sprint45_k1b_statistik_lesen.sql`):** `admin_statistik` čita samo retke `statistik_tag` (danas uživo iz
brojača), noćni posao zaključuje dan iz tablice aktivnosti; „Zeitraum neu berechnen“ uklonjen iz oba admina (`admin_statistik_nachholen` bez prava);
tekstovi: `admin.nacht_hinweis` novi, `admin.app_spieler_tag` dodan, 2 uklonjena. Promjene značenja (WAU/MAU po tjednu/mjesecu, „Spieler pro Tag“) u
zaglavlju migracije i u uputi. Provjera: SQL parser ✅ (9 izjava, 4 funkcije, 33 izraza), `tsc` ✅, `texte:pruefen` ✅, `node --check` ✅. Nije izvedeno na bazi.

**Kresimir 29. 11.: K1b izveden – Zahlen se otvara na klik.**
**45-K2 (kod gotov, čeka SQL `20261129230000_sprint45_k2_histogramm.sql`):** tablica `fahrt_histogramm` (jedan redak po danu, ligi i smjeru),
`fahrt_hist_aendern` (+1 pri kraju vožnje, ±1 pri preračunu u `apply_recalc`), `reisen_fahrten` / `reisen_histogramm` / `reisen_vergleich` čitaju brojače –
`tagesstand` („Im Vergleich“), Reisen i stranice kolodvora bez izmjena. Usporedba je na cijeli postotak. Punjenje iz povijesti u migraciji.
Provjera: SQL parser ✅ (13 izjava, 3 PL/pgSQL funkcije, 41 izraz). Nije izvedeno na bazi. Bez deploya (samo baza).


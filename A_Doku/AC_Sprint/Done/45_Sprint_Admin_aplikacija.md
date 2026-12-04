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
  (migracija `supabase/migrations/Done/20261129130000_sprint45_01a_admin_heute.sql`; samo igre koje admin smije; bez pristupa pg_cronu semafor kaže „kein Zugriff“).
- Ostale kartice (Antworten, Regeln, Zahlen, Partner, Spieler, Bestand, System) pokazuju „Kommt mit 45-01b … 45-02 – bis dahin im bisherigen Admin“.
- **Hilfe** (kratko o svakoj grupi) i **`admin-app/ANLEITUNG.md`** (njemački) – dopunjuju se u svakom podsprintu. `texte-pruefen` pregledava i `admin-app`.
- `B_App/CLAUDE.md`: `admin-app/` u strukturi.

**Provjera:** `tsc --noEmit` admin-app ✅ i web ✅; `npm run texte:pruefen` ✅ (i nad admin-app); SQL parser ✅ (1 PL/pgSQL funkcija); `npm install` u admin-app napravljen
(za tsc; `package-lock.json` ide u git). Aplikacija nije pokretana.

**Kresimir pokreće:**
1. **SQL Editor:** `migrations/Done/20261129130000_sprint45_01a_admin_heute.sql`.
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

- **Migracija `supabase/migrations/Done/20261129140000_sprint45_01b2_ki_moderation.sql`:** `answer_reviews.vorschlag` dopušta i **`heute`**;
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
1. **SQL Editor:** `migrations/Done/20261129140000_sprint45_01b2_ki_moderation.sql`.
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
| **P1** | `migrations/Done/20261129160000_sprint45_p1_okidaci_seltenheit.sql`, `functions/fahrt/index.ts` | okidači Erfolga nakon moderacije i preračuna vožnje maknuti; `apply_recalc` = brojač odgovora ±1 za konačan dan; satni posao: konačna rijetkost jučerašnjeg dana JEDNOM, nikad više preračun cijelog dana zbog moderacije |
| **P2** | `migrations/Done/20261129170000_sprint45_p2_erfolge_nur_dazu.sql`, `functions/fahrt/index.ts` | Erfolgi i Bahnpunkte „samo dodaj“; noćni prolaz samo za zatvoren dan; spajanje računa: jedan puni izračun (Edge) |
| **P3** | `migrations/Done/20261129180000_sprint45_p3_admin_ki_pakete.sql`, `admin-app` (KiPruefung, AdminApp), `web/components/Fahrscheine.tsx` | admin: brojevi paketa (`admin_ki_pakete`) + redci kliknutog paketa (`admin_ki_paket`), brojač otvorenih brži i svakih 5 min; igra: `fahrscheine_stand` bez intervala 60 s |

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

- **Migracija `supabase/migrations/Done/20261129190000_sprint45_01c_regeln_standard.sql`:** stupac `fahrschein_einstellungen.standard` (početne vrijednosti
  iz 37-05; bez standarda: Paddle price ID i popis testera), `admin_einstellungen()` vraća `standard`, nova **`admin_einstellungen_setzen(p jsonb)`** –
  više postavki odjednom, sve ili ništa, prozor „od–do“ se provjerava nakon svih upisa. Stara `admin_einstellung_setzen` ostaje (stari admin).
- **`admin-app/components/Regeln.tsx`** (ruta `/betrieb/regeln/`), po maketi: skupine (kostenlose Fahrscheine · Züge · Abo · Paket · Gruppe · Probe ·
  Testmodus), uz postavku rečenica (postojeći tekstovi `admin.es_h_*`), „Standard: …“ i vrijeme zadnje promjene; promijenjen redak žut,
  „zurücksetzen“; traka na dnu „N Änderungen · Wirkt sofort für alle Spieler“ s popisom **staro → novo**, „Verwerfen / Speichern“;
  nakon spremanja „… · Rückgängig“ (vraća prethodne vrijednosti istom funkcijom).
- 12 novih tekstova (`admin.app_*`, `admin.es_h_testmodus_emails`). Uputa: odjeljak „Betrieb › Regeln“.
- **Erfolge & Bahnpunkte → 45-01c2** (kartica s obavijesti; do tada stari admin).

**Provjera:** SQL parser ✅ (7 izjava, 2 funkcije, 29 izraza); `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano.

**Kresimir pokreće:** SQL Editor → `migrations/Done/20261129190000_sprint45_01c_regeln_standard.sql`; admin osvježiti.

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

**Kresimir 29. 11. (kasno): K2 izveden.** Noćni prolazi (`fortschritt_nacht`, `statistik_nacht`) još nisu provjereni – isti dan; `fortschritt_tag_fertig`
ima samo retke iz migracije P2 (16:30 UTC), `statistik_tag` za 29. 11. još otvoren. Provjera 30. 11. ujutro: novi retci oko 23:20 UTC i 29. 11. `geschlossen`.

**45-K5a (kod gotov, čeka SQL `20261129235000_sprint45_k5a_antwort_zaehler.sql`):** udio odgovora dana kao brojači pri kraju vožnje.
- Nova tablica `frage_zaehler` (jedan redak po danu, smjeru i pitanju: `n_total`, `treffer`); funkcija `antwort_zaehler_fahrt(vožnja)` – pitanja vožnje +1,
  vlastiti priznati odgovori `answer_daily_stats.n` +1 (uz `n_total` i `share` samo tog retka; ostale retke pitanja usklađuje satni posao).
- `fs_trg_answers` (kopija iz K2) – četvrti blok s vlastitim `exception` → `fs_fehler` („antwort zaehler …“).
- `apply_recalc` (kopija iz K2): razlika u odgovorima za svaki dan (do sada samo konačan), brojač po pitanju, `n_total` novog retka iz brojača, `final` po danu.
- `stats_berechnen` se NE mijenja – i dalje svaki sat slaže dan iznova, što je provjera brojača. Čitanje i Edge `fahrt` bez izmjena. Punjenje `frage_zaehler` iz povijesti u migraciji.
- Svjesno: vožnje koje naknadno nestanu (spajanje računa, „Tag zurücksetzen“) ostaju u brojačima (kao K2); retci se uvijek zaključavaju istim redoslijedom.
- **K5b (sljedeće):** `stats_berechnen` (isti potpis, Edge se ne dira) = usklađivanje iz brojača bez čitanja vožnji; `daily_summary` iz `fahrt_histogramm` + `frage_zaehler`
  + brojač smjerova (`richtungen`). `reisen_fragen` (postotak pogodaka čita odgovore dana) → K6, brojevi su već u `frage_zaehler`.

Provjera: SQL parser ✅ (9 izjava, 3 PL/pgSQL funkcije, 37 izraza), LF ✅. Nije izvedeno na bazi. Bez deploya (samo baza).
**Kresimir pokreće:** SQL Editor → cijela datoteka. **Testira:** provjera 1 s dna migracije (0 redaka); jedna vožnja, pa PRIJE punog sata provjera 2 (0 redaka)
i `fortschritt_fehler` bez novih redaka; udio odgovora nakon vožnje i Reisen kao prije.

**Kresimir 29. 11.: K5a izveden; provjera 1 = 0 redaka (punjenje `frage_zaehler` iz povijesti točno).** Još otvoreno: provjera 2 nakon nove vožnje (živi brojač).

**45-K5b (kod gotov, čeka SQL `20261129235500_sprint45_k5b_stats_abgleich.sql` – IZVESTI TEK KAD PROVJERA 2 IZ K5a PROĐE):** satni „Stand“ bez čitanja vožnji.
- `stats_berechnen` (isti potpis i odgovor; Edge `fahrt` se ne dira, bez deploya): umjesto brisanja i slaganja iznova – zaključa retke dana istim redoslijedom
  kao kraj vožnje, obriše retke s `n = 0`, uskladi `n_total` / `share` / `seltenheit` / `final` iz `frage_zaehler`; `daily_summary` iz `fahrt_histogramm` (vožnje, geblitzt,
  prosjek) i `frage_zaehler` (erkannt, leer); offen / anerkannt / falsch i dalje iz `answer_reviews` tog dana.
- Nova `summary_fahrt(vožnja)`: brojač smjerova `daily_summary.richtungen` pri kraju vožnje – peti blok u `fs_trg_answers` (kopija iz K5a), vlastiti `exception` → `fs_fehler`.
  Prijelaz u migraciji: smjerovi dana koji još nisu konačni.
- Promjene značenja (svjesno): prosjek dana bez geblitzt (kao „Im Vergleich“); `meister` se više ne računa (Rückfahrt izbačen, stara vrijednost ostaje);
  nestale vožnje (spajanje računa, „Tag zurücksetzen“) satni posao više ne ispravlja.
- Nakon K5b satni posao više nije provjera brojača – zato redoslijed: prvo potvrda K5a na živoj vožnji.

Provjera: SQL parser ✅ (7 izjava, 3 PL/pgSQL funkcije, 23 izraza), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** SQL Editor → cijela datoteka. **Testira:** upiti s dna migracije (ručno usklađivanje današnjeg dana, zatim provjera 1 i 2 – 0 redaka);
nova vožnja → provjera 2 opet 0 redaka; sljedeći puni sat: `cron` bez greške (Edge log), udio odgovora i Reisen kao prije.

**45-K3 – nalaz pregleda (29. 11.):** `liga_tabelle` i dnevni dio `meine_ligen_heute` traže vožnju po igraču i danu preko jedinstvenog indeksa
`(owner_id, daily_offer_id)` – najviše broj članova × 2 dana, ne ovise o veličini baze → brojači im ne trebaju. Povijest čitaju Bahnpunkte: `fs_summe` (sve stavke
igrača; zovu je `spieler_info` 2× po igraču, `liga_monat` po članu, `mein_fortschritt`, javni profil) i mjesečni zbroj po članu (`liga_monat`, `meine_ligen_heute` –
uvjet po datumu ne koristi indeks). Uz to `regio` u `meine_ligen_heute` spaja vožnje članova po igraču (moguće čitanje povijesti – preurediti u K3b).

**45-K3a (kod gotov, čeka SQL `20261130090000_sprint45_k3a_punkte_zaehler.sql`):** tablice `punkte_stand` (ukupno po igraču) i `punkte_monat` (po igraču i mjesecu),
okidač `punkte_zaehler` na `punkte_buchungen` (upis / izmjena / brisanje → razlika; vlastiti `exception` → `fs_fehler` „punkte zaehler“), punjenje iz povijesti.
Čitanje se ne mijenja. Mjesec = mjesec stavke u zoni njezine igre (do sada zona lige; razlika tek s igrom izvan srednjoeuropske zone).
Neovisno o K5 – može se izvesti odmah. Provjera: SQL parser ✅ (14 izjava, 2 PL/pgSQL funkcije, 17 izraza), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** SQL Editor → cijela datoteka. **Testira:** dva upita s dna migracije (0 redaka) odmah i ponovno nakon vožnje ili duela; `fortschritt_fehler` bez „punkte zaehler“.
**K3b (sljedeće):** `fs_summe` čita `punkte_stand`; `liga_monat` i `meine_ligen_heute` čitaju `punkte_monat`; `regio` od današnjih ponuda prema vožnjama.

**Kresimir 29. 11. (kasno): K5b i K3a izvedeni.** Rezultati provjera s dna tih migracija još nisu javljeni; provjera 2 iz K5a (živa vožnja) nije napravljena prije K5b –
živi brojač odgovora provjerava se sada upitima s dna K5b nakon nove vožnje.

**45-K3b (kod gotov, čeka SQL `20261130100000_sprint45_k3b_punkte_lesen.sql`):** `fs_summe` (isti potpis) čita `punkte_stand` – time bez izmjena i `spieler_info`,
`mein_fortschritt`, `fahrt_punkte`, javni profil, Guthaben; `liga_monat` i `meine_ligen_heute` (kopije iz 44-03a) – bodovi mjeseca iz `punkte_monat`; `regio` u
`meine_ligen_heute` od današnjih ponuda prema vožnji člana (indeks igrač + dan). Oblik odgovora isti, igra bez izmjena, bez deploya.
Provjera: SQL parser ✅ (4 izjave, 1 PL/pgSQL + 2 SQL funkcije, 6 izraza), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** PRVO dva upita s dna K3a (0 redaka), zatim SQL Editor → cijela datoteka K3b. **Testira:** upit s dna (0 redaka); u igri Freunde (red lige,
„Monat“), tablica mjeseca u Freundesligi, kartica igrača (Stufe), Fahrgast → Erfolge (Bahnpunkte, Guthaben) – iste brojke kao prije.
**45-K4 – nalaz pregleda `meine_statistik` (29. 11.), tri razine tereta:**
1. `v_q` („besser als“, Top 10 %, zadnjih 14 dana): za svaku igračevu vožnju broji SVE ostale vožnje tog dana – raste s brojem igrača × poviješću igrača (najgore).
2. `v_a`: svi odgovori svih igračevih vožnji; po odgovoru čita `public_day` dana (pitanje, područje) i 2× `answer_daily_stats`. Nakon K7 (15 dana) tih podataka više nema → moraju biti brojači.
3. `v_j`: sve igračeve vožnje (ostaju trajno; raste samo s vlastitom poviješću) – uz čitanje `public_day` po vožnji zbog duljine trase.

**45-K4a (kod gotov, čeka SQL `20261130110000_sprint45_k4a_statistik_vergleich.sql`):** `meine_statistik` (kopija iz 44-03a, izmijenjen samo izraz `q`) – udio vožnji
iza igrača iz `fahrt_histogramm` (K2), jedan redak po danu. Svjesno: cijeli postotak, tuđe geblitzt vožnje su „iza“, vlastita geblitzt = 0. Oblik odgovora isti, bez deploya.
Provjera: SQL parser ✅ (1 funkcija, 22 izraza), LF ✅. Nije izvedeno na bazi. **Kresimir:** SQL Editor → cijela datoteka; Fahrgast → Statistik (Abo / proba) se otvara, brojke smislene.

**Kresimir 29. 11. (kasno): K3b i K4a izvedeni.** Rezultati provjera (upiti s dna K3a / K3b, izgled u igri) još nisu javljeni.

**K4b / K4c – prijedlog (čeka odluku Kresimira):**
- K4b: brojači odgovora po igraču i ligi (tablica npr. `spieler_wissen`: područja i grupe, vozila, vrijeme odgovora, pokušaji, po mjestu pitanja, slova, Raketen + kratke
  liste „zadnjih / najboljih N“), +1 pri kraju vožnje iz odgovora TE vožnje (šesti blok okidača); punjenje iz povijesti jednom.
- Brojke koje ovise o drugim igračima (udio istog odgovora: „seltenste“, „nur du“, prosječni udio) – noćni prolaz za zatvoren dan (kao Rarität u `fortschritt_nacht`), ne pri kraju vožnje.
- K4c: `meine_statistik` čita brojače za Wissen / Antworten; dio o vožnjama i dalje iz igračevih vožnji (trajne), bez čitanja `public_day` (duljina trase uz vožnju).
- Pitanje: smiju li liste biti „od uvođenja“ točne uz punjenje iz povijesti jednom, i smije li „nur du“ / „seltenste“ kasniti do ponoći.

**Kresimir 29. 11. (kasno): „idemo dalje, čistit ćemo ako bude problema“** – obje odluke uzete po preporuci: brojke ovisne o drugima noću (smiju kasniti do ponoći),
punjenje iz povijesti jednom u migraciji.

**45-K4b1 (kod gotov, čeka SQL `20261130120000_sprint45_k4b1_spieler_wissen.sql`):** tablica `spieler_wissen` (jedan redak po igraču i ligi: `werte` = zbrojevi,
`listen` = kratke liste), pomoćna `jsonb_plus` (zbroj dvaju stabala brojača), `wissen_fahrt(vožnja)` – pri kraju vožnje iz odgovora TE vožnje; šesti blok u
`fs_trg_answers` (kopija iz K5b), vlastiti `exception` → `fs_fehler` („wissen fahrt“). Punjenje iz povijesti u migraciji (petlja po svim vožnjama, `statement_timeout` 15 min;
greška jedne vožnje → `fortschritt_fehler` „wissen nachholen“). Čitanje (`meine_statistik`) se NE mijenja.
- `werte`: gesamt, richtig, leer, verziehen, erste, versuche, falsch, ohne, zeit_n / zeit_s, raketen, bereiche (s grupama), fahrzeuge, positionen, buchstaben – „anteil“ je zbroj.
- `listen`: raketen (30), fehler (5), meiste_km, laengste, schnellste.
- Svjesno: „samo dodaj“ – preračun vožnje i nestale vožnje ne ispravljaju brojače; vrijeme odgovora računa se od zadnjeg prethodnog odgovora s vremenom.
- Ponovno pokretanje migracije briše i iznova puni tablicu (nakon K4b2 ponoviti i njegovo punjenje).
Provjera: SQL parser ✅ (12 izjava, 3 PL/pgSQL funkcije, 34 izraza + blok punjenja), LF ✅. Nije izvedeno na bazi – logika (ne samo sintaksa) prvi put radi tek pri izvođenju.
**Kresimir pokreće:** SQL Editor → cijela datoteka (punjenje može trajati do oko minute). **Testira:** upit s dna (0 redaka); `fortschritt_fehler` bez „wissen nachholen“ / „wissen fahrt“;
pogled na vlastiti redak (`jsonb_pretty`); nakon nove vožnje `gesamt` raste za broj pitanja.
**Kresimir 29. 11. (kasno): K4b1 izveden** – punjenje prošlo, `fortschritt_fehler` prazan, redak `spieler_wissen` ima sadržaj. Upit s dna (0 redaka) još nije javljen.

**45-K4b2 (kod gotov, čeka SQL `20261130130000_sprint45_k4b2_wissen_nacht.sql`):** tablica `wissen_tag_fertig`, `wissen_nacht_fahrt(vožnja)` (udjeli priznatih odgovora
vožnje → `werte`: einzig, share_n, share_s; `listen`: einzig (30), seltenste (10)), `wissen_nacht()` – zatvoreni dani s `daily_summary.final`, zadnja 3 dana, svaki jednom;
greška jedne vožnje → `fs_fehler` („wissen nacht“). pg_cron `wieweit-wissen-nacht` 23:45 UTC. Punjenje svih zatvorenih dana u migraciji (ponovno pokretanje briše
samo noćne brojke i puni ih iznova). Čitanje se ne mijenja.
Provjera: SQL parser ✅ (14 izjava, 2 PL/pgSQL funkcije, 17 izraza + blok punjenja), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** SQL Editor → cijela datoteka. **Testira:** upit 1 s dna (0 redaka), raspored (upit 2: tri noćna posla + novi), `fortschritt_fehler`; sutra ujutro `wissen_tag_fertig`.

**Kresimir 29. 11. (kasno): provjera K4b1 = 0 redaka** (brojači odgovora i pogodaka po igraču jednaki izračunu iz odgovora), `fortschritt_fehler` prazan.

**45-K4c (kod gotov, čeka SQL `20261130140000_sprint45_k4c_statistik_zaehler.sql` – tek nakon K4b2):** `meine_statistik` (kopija iz K4a) – Wissen, Antworten, po mjestu pitanja,
Raketen i „nur du“ iz `spieler_wissen`; „sve lige“ = zbroj redaka (`jsonb_plus`), liste spojene po datumu. `journey_answers` se u funkciji više ne čita. Isti ključevi
odgovora (usporedba s tipom `Statistik` u `web/lib/server.ts`), igra bez izmjena, bez deploya.
- Svjesno: „nur du“ / „seltenste“ / prosječni udio = zatvoreni dani (današnja vožnja sutra); „samo dodaj“ (naknadno priznat odgovor ne mijenja Wissen).
- Ostaje izvan brojača: „anerkannt“ (čita `answer_entries` – riješiti prije K7); dio o vožnjama čita igračeve vožnje i `public_day` po vožnji (duljina trase).
- Vraćanje na staro: ponovno izvesti migraciju K4a.
Provjera: SQL parser ✅ (1 funkcija, 25 izraza), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** prvo K4b2, zatim (nakon snimke zaslona Statistike prije izmjene) K4c. **Testira:** Fahrgast → Statistik (Abo / proba): Wissen, Antworten, Raketen, „nur du“ –
iste brojke kao prije; čip „Alle“ i pojedina liga; račun bez Aboa: „Wissen ukratko“.

**Kresimir 29. 11. (kasno): K4b2 izveden** – migracija prošla do kraja (`cron.schedule` vratio broj posla 5 = `wieweit-wissen-nacht`). Upit 1 s dna (0 redaka) još nije javljen.

**Kresimir 29. 11. (kasno): K4c izveden** (funkcija zamijenjena bez greške). Usporedba Statistike u igri sa stanjem prije još nije javljena.

**Kresimir 29. 11. (kasno): K4c potvrđen u igri** – snimke Statistike prije i poslije iste (151 vožnja, područja 70 … 44 %), „radi sada na klik“.

**45-K6 – nalaz pregleda (29. 11.):**
- `reisen_tag`: čita sve vožnje dana (geblitzt, smjerovi); `reisen_fragen`: sve odgovore dana (pogoci po pitanju, lokalna pitanja) → K6a.
- `bahnhof_seite` (252 stranice): polasci / dolasci po danu trokuta (vožnje tih dana), statistika kolodvora = SVE vožnje lige svih zatvorenih dana,
  lokalna pitanja = spoj dana × vožnji × odgovora cijele povijesti → najteže; treba brojač po danu i kolodvoru → K6b (brojač) + K6c (čitanje).
- `admin_heute`: aktivni, vožnje i odgovori današnjeg dana čitaju se uživo → iz brojača (`statistik_tag`, `fahrt_histogramm`, `frage_zaehler`) → K6d.
- `admin_fahrscheine`: oko 15 podupita po danu s uvjetom po datumu koji ne koristi indeks → K6e (nakon mjerenja: indeks / raspon ili brojač).
- `statistik_fahrzeuge_berechnen`: noću, jedan dan iz odgovora tog dana – u skladu s načelom, ostaje.
- `reisen_archiv` / `reisen_uebersicht`: već čitaju brojač (`reisen_fahrten`).

**45-K6a (kod gotov, čeka SQL `20261130150000_sprint45_k6a_reisen_zaehler.sql`):** `frage_zaehler.pos` (mjesto pitanja; punjenje u migraciji; `antwort_zaehler_fahrt` ga održava –
kopija iz K5a), `reisen_fragen` (kopija iz 04c: „lokal“ i „quote“ iz `frage_zaehler`), `reisen_tag` (kopija iz 10a: statistika iz `fahrt_histogramm` + `daily_summary`).
Oblik odgovora isti, Worker bez izmjena, bez deploya. Provjera: SQL parser ✅ (5 izjava, 2 PL/pgSQL + 1 SQL funkcija, 14 izraza), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** SQL Editor → cijela datoteka. **Testira:** upit 1 s dna (0 redaka); `reisen_tag` jučerašnjeg dana (upit 2) i stranica /de/reisen/<jučer>/ – pitanja, Top 3, postoci, smjerovi, histogram.

**Kresimir 29. 11. (kasno): K6a izveden** – provjera 1 = 0 redaka, `reisen_tag` vraća sadržaj, stranica dana se otvara. Dio sa statistikom (dan s ≥ 20 vožnji) nije
provjeren – 28. 11. ih ima manje; Kresimir: „u redu, idemo dalje“.

**45-K6b (kod gotov, čeka SQL `20261130160000_sprint45_k6b_bahnhof_zaehler.sql`):** tablica `bahnhof_tag` (dan × kolodvor: start, ziel, durch, endstation; redak postoji = „befahren“),
`bahnhof_fahrt_werte(vožnja)` (mjerila doslovno iz `bahnhof_seite`, Sprint 16), `bahnhof_fahrt(vožnja)` – sedmi blok u `fs_trg_answers` (kopija iz K4b1), vlastiti `exception` →
`fs_fehler` („bahnhof fahrt“); punjenje iz povijesti (završene vožnje). Čitanje se ne mijenja.
Provjera: SQL parser ✅ (13 izjava, 2 PL/pgSQL + 1 SQL funkcija, 17 izraza, provjerni upit), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** SQL Editor → cijela datoteka. **Testira:** upit s dna (0 redaka; težak – samo sada), pogled na 10 najčešćih polazišta, `fortschritt_fehler`.
**K6c (sljedeće):** `bahnhof_seite` čita `bahnhof_tag` (zbroj zatvorenih dana, polasci / dolasci po danu trokuta) i `frage_zaehler` (lokalna pitanja) – bez vožnji i odgovora.

**Kresimir 29. 11. (kasno): K6b izveden** („no rows“).

**45-K6c (kod gotov, čeka SQL `20261130170000_sprint45_k6c_bahnhof_lesen.sql`):** `bahnhof_seite` (kopija iz Sprinta 16) – polasci / dolasci po danu trokuta i ukupna statistika
iz `bahnhof_tag`, „lokalno pitanje se pojavilo“ iz `frage_zaehler`; vožnje i odgovori se više ne čitaju. Oblik odgovora isti, Worker bez izmjena, bez deploya.
Svjesno: samo završene vožnje. Ostaje: za lokalna pitanja funkcija prolazi sve zatvorene dane lige i čita njihov `public_day` (kao i do sada; Worker ima predmemoriju).
Provjera: SQL parser ✅ (1 funkcija, 11 izraza), LF ✅. Nije izvedeno na bazi.
**Kresimir pokreće:** prije izvođenja `select jsonb_pretty(public.bahnhof_seite('berlin', 'de') - 'stand');` (spremiti), zatim cijela datoteka, pa isti upit – isti sadržaj.

**Kresimir 29. 11. (kasno): K6c izveden.** Usporedba `bahnhof_seite` prije / poslije nije javljena.

**45-K6d (kod gotov, čeka SQL `20261130180000_sprint45_k6d_admin_heute.sql`):** `admin_heute` (kopija iz 45-01a, zamijenjen samo blok `zahlen`) – aktive i duelle iz živog retka
dana (`statistik_tag` 'alle'), fahrten = zbroj živih redaka liga, antworten = zbroj `frage_zaehler`; aktivni za izabranu igru = različiti igrači iz `aktiv_tag` tog dana.
Oblik odgovora isti, admin-app bez izmjena. Provjera: SQL parser ✅ (1 funkcija, 5 izraza), LF ✅. Nije izvedeno na bazi.
**Kresimir:** zapamtiti brojke na Heute, izvesti datoteku, osvježiti admin – iste brojke (sve igre i izabrana igra).
**K6e (otvoreno):** `admin_fahrscheine` – prvo mjerenje (`explain analyze`), zatim indeks / raspon ili brojač.

**Kresimir 29. 11. (kasno): „idemo i K7 – u bazi su samo testni podaci, prije produkcije baza se puni ispočetka; možeš brisati što treba“.**
K6d i mjerenje za K6e (`explain` za `admin_fahrscheine`) još nisu javljeni.

**45-K7 – nalaz pregleda (tko čita detalje odgovora starijih dana):**
- Edge `fahrt` → `fahrtAntwort` (Fahrtenbuch, detalj vožnje): bez redaka bi pokazao pitanja bez odgovora → K7c.
- `fortschritt_berechnen` (spajanje gosta s računom, „Tag zurücksetzen“): Raketen i „perfekt“ po vožnji, priznate prijave, Einsamer Wolf / Rarität iz odgovora; korak 6
  BRIŠE stavke Bahnpunkte kojih nema u izračunu → nakon brisanja detalja smanjio bi brojke i obrisao „rakete“ / „antwort“ starijih vožnji → K7a.
- `meine_statistik` „anerkannt“ (čita `answer_entries`, briše se kaskadno) → K7b.
- U redu bez izmjena (čitaju najviše zadnja 2–3 dana ili samo novu vožnju): `fortschritt_nacht`, `fortschritt_zustand_neu`, `wissen_nacht`, `statistik_fahrzeuge_werte`
  (dan −2 `fest`), `apply_recalc` / preračun (danas, jučer), moderacija (`admin_ki_*`, `admin_queue` – prijave koje čekaju se ne brišu), okidač pri kraju vožnje.
- Prazno za starije dane (prihvaćeno): `meine_fahrt_gleich` (udio uz odgovor u Fahrtenbuchu), `liga_antworten` (tuđi odgovori starijeg dana), `daten_export` (izvozi što postoji),
  `partner_bericht` (čita odgovore razdoblja zakupa – provjeriti prije prvog pravog partnera: izvještaj mora biti zaključan prije 15 dana ili prijeći na `statistik_fahrzeug_tag`).

| Korak | Datoteka | Što |
|---|---|---|
| **K7a** | `20261130190000_sprint45_k7a_fahrt_merkmale.sql` | `fahrt_merkmale` (Raketen, perfekt po vožnji – trajno), `fahrt_merkmale_setzen`, osmi blok u `fs_trg_answers` (kopija iz K6b); `fortschritt_berechnen` (kopija iz 44-03a + 3 izmjene: obilježja iz tablice, veća od stare i nove vrijednosti za 4 brojke, stavke „antwort“ se ne brišu); punjenje iz povijesti |
| **K7b** | `20261130200000_sprint45_k7b_statistik_anerkannt.sql` | `meine_statistik` (kopija iz K4c): „anerkannt“ = stavke Bahnpunkte „antwort“; funkcija više ne čita ni odgovore ni prijave |
| **K7c** | `supabase/functions/fahrt/index.ts`, `web/texte/de-DE.json` | `fahrtAntwort`: završena starija vožnja bez redaka → greška `details_abgelaufen` (410); tekst `server.details_abgelaufen`. Kopije prije izmjene: `B_App/_tmp/45-K7_vorher/` |
| **K7d** | `20261130210000_sprint45_k7d_details_loeschen.sql` | `details_loeschen(p_max)` – obrok po pozivu, dani stariji od 15 (granica ugrađena), oznaka očišćenog dana `details_geloescht`, prijave koje čekaju se ne diraju; pg_cron `wieweit-details-loeschen` svakih 10 min 01–04 h UTC. Datoteka sama ne briše |

Provjera: SQL parser ✅ – K7a 9 izjava / 2 PL/pgSQL + 1 SQL funkcija / 69 izraza; K7b 1 funkcija / 25 izraza; K7d 7 izjava / 1 funkcija / 11 izraza; LF ✅; `texte:admin` ✅, `texte:pruefen` ✅ (1857 tekstova).
Edge `fahrt`: jedna dodana naredba (3 retka), `deno check` nije dostupan. Ništa nije izvedeno na bazi.
**Kresimir pokreće (redom):** K7a → K7b → deploy `fahrt` (`npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api --no-verify-jwt`) → K7d → prvo brisanje ručno
(`select public.details_loeschen();` dok ne vrati 0). Igra: build + deploy zbog novog teksta (zajedno s P3 / P4b; do tada umjesto teksta stoji kod greške).
**Kresimir testira:** upiti s dna K7a i K7d; Fahrtenbuch – dan stariji od 15 dana pokazuje poruku, km u kalendaru ostaju; dan unutar 15 dana ima detalje; Statistik, Reisen, stranica
kolodvora i Erfolge nakon brisanja iste kao prije.

**Kresimir 29. 11. (kasno): „sve sam napravio“** – K7a, K7b, deploy `fahrt`, K7d i prvo brisanje (po njegovoj izjavi; pojedinačni rezultati provjera nisu javljeni,
kao ni K6d / mjerenje K6e). Time su koraci K1 … K7 iz `PLAN_Skaliranje.md` napisani i izvedeni.
**Otvorene provjere (30. 11.):** noćni prolazi (`fortschritt_tag_fertig` ~23:20 UTC, `statistik_tag` 29. 11. `geschlossen`, `wissen_tag_fertig` ~23:45 UTC, `details_geloescht`);
prva živa vožnja kroz svih 8 blokova `fs_trg_answers` → `fortschritt_fehler` prazan + upiti s dna K5b, K3a, K4b1, K6b; duel / grupni izazov; Fahrtenbuch starijeg dana;
build + deploy igre (P3, P4b, tekst K7c). Zatim natrag na admin: 45-01d2b, 45-02 (System s mjerenjem), prijevod.

**Kresimir 29. 11. (kasno): build i deploy igre gotovi** (P3 `Fahrscheine.tsx`, P4b bez „vorläufig“, tekst K7c).

**45-K7e (dopuna K7; kod gotov, čeka SQL `20261130220000_sprint45_k7e_partner_reichweite.sql`):** `partner_bericht` je doseg (različiti igrači) brojao iz odgovora cijelog
razdoblja zakupa – nakon 15 dana ti retci ne postoje. Nova tablica `partner_spieler` (zakup × igrač), `partner_fahrt(vožnja)` – deveti blok u `fs_trg_answers` (kopija iz K7a),
vlastiti `exception` → `fs_fehler` („partner fahrt“); `partner_bericht` (kopija iz 37-09) čita taj popis; punjenje postojećih zakupa iz odgovora koji još postoje.
Provjera: SQL parser ✅ (9 izjava, 2 PL/pgSQL + 1 SQL funkcija, 30 izraza), LF ✅. Nije izvedeno na bazi.

### 45-01d2b – Betrieb › Partner: izvještaji, CSV, Mediadaten (Claude Code, 29. 11. 2026) – ✅ kod gotov (uz SQL K7e)

- **`admin-app/components/PartnerBericht.tsx`** (novo): izvještaj za partnera i osnova za račun (`admin_partner_bericht`), CSV jednog zakupa i svih zakupa, Mediadaten
  (iz podataka `admin_partner`) – prijenos iz `admin/partner.js`, isti tekstovi `admin.pa_*`, bez novih tekstova. Sati kao SVG (bez atributa `style`).
- **`Partner.tsx`:** u popisu zakupa uz „Bearbeiten“ gumbi Bericht (PDF) · Rechnungsgrundlage (PDF) · CSV; gore Mediadaten (PDF) · Alle Buchungen (CSV).
  Razlika prema starom adminu: izvještaj se prvo vidi na ekranu (kartica na vrhu), „Drucken / PDF“ ispisuje samo njega, „Schließen“ ga zatvara.
  Izvještaj se nikad ne traži dvaput istodobno (gumbi zaključani dok traje).
- `admin.css`: stilovi izvještaja i ispisa. Uputa: odjeljak „Betrieb › Partner“. Kopije prije izmjene: `B_App/_tmp/45-01d2b_vorher/`.

**Provjera:** `tsc --noEmit` admin-app ✅; `texte:pruefen` ✅. Nije pokretano.
**Kresimir pokreće:** SQL K7e; admin osvježiti.
**Kresimir testira:** Partner → zakup → Bericht: brojke kao u starom adminu, „Drucken / PDF“ daje samo izvještaj (bez navigacije i popisa); Rechnungsgrundlage; CSV se otvara u Excelu;
Mediadaten (tablica, tjedni, sati); Alle Buchungen (CSV); nakon nove vožnje s vozilom zakupa „Reichweite“ raste, `fortschritt_fehler` bez „partner fahrt“.

**Kresimir 29. 11. (kasno), test 45-01d2b: „PDF je srušio Chrome, a Excel je izašao bez brojeva o posjetima.“**
- Rušenje pri ispisu – pretpostavljeni uzrok (nije potvrđen, ispis se ne može pokrenuti iz ovog alata): moje pravilo `break-inside: avoid` na pločicama i redcima tablice
  unutar ugniježđenih grid / flex spremnika (`a-app`, `a-rumpf`, `a-seite`, `a-bericht`). Ispravak u `admin.css`: pravilo uklonjeno; za ispis su ti spremnici obični blokovi,
  pločice u jednom redu (flex), kartice (`a-reiter`) se ne ispisuju. Zahlen koristi isti ispis – provjeriti i njega.
- CSV bez brojki – otvoreno, treba odgovor Kresimira: koji gumb („CSV“ uz zakup ili „Alle Buchungen (CSV)“ – taj je i u starom adminu samo popis zakupa, bez kontakata)
  i stoje li u stupcima nule ili praznine. Nule su očekivane za testni zakup: admin i testne vožnje se ne broje (`partner_zaehlt`, `testdaten`).

### 45-02a – Betrieb › System s mjerenjem (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka SQL

45-02 podijeljen: **02a System** · 02b Spieler (Suche, kartica – samo čitanje) · 02c radnje nad igračem + dnevnik radnji · 02d Inhalte › Bestand.
- **Migracija `20261130230000_sprint45_02a_admin_system.sql`:** `admin_system()` – samo čitanje: veličina baze i 15 najvećih tablica (katalog baze, broj redaka je procjena),
  poslovi pg_cron (raspored, zadnje izvođenje, trajanje, status, poruka), noćni prolazi (`fortschritt_tag_fertig`, `wissen_tag_fertig`, zadnji zatvoreni dan `statistik_tag`,
  `details_geloescht` + broj dana koji još čekaju brisanje), red za preračun (`recalc_jobs` queued / failed), greške brojanja (`fortschritt_fehler`: 24 h, ukupno, zadnjih 10),
  poslužiteljski ključevi (naziv i od kada – vrijednost nikad).
- **`admin-app/components/System.tsx`** (ruta `/betrieb/system/`): tri pločice (veličina baze, red za preračun, greške brojanja), tablice, poslovi, noćni prolazi, greške, ključevi;
  učitava pri otvaranju i na „Neu laden“, bez intervala, nikad dva poziva istodobno.
- 39 novih tekstova `admin.app_sys_*` (+ `admin.app_tipp_sys`); uputa: odjeljak „Betrieb › System“. Kopije prije izmjene: `B_App/_tmp/45-02a_vorher/`.
- Time su pokrivena mjerila iz `PLAN_Skaliranje.md` („Prije lansiranja“): veličina baze i tablica, duljina reda, trajanje noćnih poslova, broj grešaka brojanja.

**Provjera:** SQL parser ✅ (3 izjave, 1 funkcija, 5 izraza); `tsc --noEmit` admin-app ✅; `texte:admin` ✅, `texte:pruefen` ✅ (1896 tekstova). Nije pokretano.
**Kresimir pokreće:** SQL Editor → cijela datoteka; admin osvježiti → Betrieb › System.
**Kresimir testira:** stranica se otvara odmah; veličina baze oko 160 MB; popis poslova ima svih šest `wieweit-…` (stuendlich, duell-ablauf, fortschritt-nacht, statistik-nacht,
wissen-nacht, details-loeschen) s vremenom zadnjeg izvođenja; „Zählfehler“ 0; nakon noći „Nachtläufe“ pokazuju noćašnja vremena.

**Kresimir 29. 11. (kasno): ispis izvještaja i CSV partnera „ćemo još peglati, ali kasnije“** – ostaje otvoreno (ispravak ispisa u `admin.css` nije potvrđen; CSV: koji gumb, nule ili praznine).

### 45-02b – Spieler › Suche: traženje i kartica (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka SQL

- **Migracija `20261130233000_sprint45_02b_admin_spieler.sql`** (samo čitanje): `admin_spieler_suche(tekst)` – Spitzname (početak imena, indeks `text_pattern_ops`),
  Gast-broj (cijeli ili zadnjih 6 znamenki; indeks), cijela e-pošta, ID; najviše 20. `admin_spieler(igrač)` – kartica: račun, tester, Heimat, jezik / igre / zona,
  Stufe i Bahnpunkte (`punkte_stand`), Guthaben, prava (`entitlements`, `recht premium`), valjani Fahrscheini, vožnje i odgovori iz brojača (`fortschritt_stand`, `spieler_wissen`),
  aktivni dani (`aktiv_tag`), duel (`duell_wertung`), lige, broj blokada među igračima, zadnjih 10 vožnji. Dva nova indeksa na `profiles`.
- **`admin-app/components/Spieler.tsx`** (ruta `/spieler/`): polje za traženje (tek na Enter / gumb, nikad dva poziva istodobno), popis pogodaka, kartica; jedan pogodak otvara karticu odmah.
- 57 novih tekstova `admin.app_sp_*` (+ `admin.app_tipp_spieler`); uputa: odjeljak „Spieler › Suche“. Kopije prije izmjene: `B_App/_tmp/45-02b_vorher/`.
- **45-02c (sljedeće):** radnje (blokada, dodjela Fahrscheina, preimenovanje, DSGVO izvoz / brisanje), dnevnik radnji, Namen & Ligen.

**Provjera:** SQL parser ✅ (6 izjava, 2 funkcije, 22 izraza); `tsc --noEmit` admin-app ✅; `texte:admin` ✅, `texte:pruefen` ✅ (1953 teksta). Nije pokretano.
**Kresimir pokreće:** SQL Editor → cijela datoteka; admin osvježiti → Spieler.
**Kresimir testira:** traženje po početku Spitznamea, po „Gast-123456“, po cijeloj e-pošti; kartica vlastitog računa – Stufe i Bahnpunkte kao u igri (Fahrgast → Erfolge),
broj vožnji kao u Statistici, Fahrscheine kao u igri, lige, zadnje vožnje; manje od 3 znaka → poruka.

**Kresimir 29. 11. (kasno): 45-02b radi** (Spieler › Suche i kartica).

### 45-02c1 – radnje nad igračem, dnevnik radnji, Namen & Ligen (Claude Code, 29. 11. 2026) – ✅ kod gotov, čeka SQL

- **Migracija `20261130234000_sprint45_02c1_admin_aktionen.sql`:** tablica `admin_protokoll` (samo dodavanje; tko, kada, što, nad kim, podaci), `admin_protokoll_schreiben` (interno),
  `admin_fahrscheine_geben(igrač, 1–50, gruppe, notiz)` – `fahrscheine` s `grund = 'admin'`, rok `frei_tage`; `admin_spitzname_entfernen(igrač, notiz)`;
  `admin_liga_umbenennen(liga, naziv 3–40, notiz)`; `admin_namen(limit)` – 100 najnovijih Spitznamea i Freundesliga (dva nova indeksa); `admin_protokoll_liste(igrač?, limit)`.
  Svaka radnja upisuje dnevnik u istoj transakciji. Greške kao kod `admin:<kod>` → tekst `admin.app_fehler_<kod>`.
- **admin-app:** `Protokoll.tsx` (dnevnik; na kartici igrača i u System), `Namen.tsx` (ruta `/spieler/namen/`), `Spieler.tsx` – odjeljak „Aktionen“ (dodjela Fahrscheina,
  uklanjanje Spitznamea s potvrdom) i adresa `/spieler/?id=<igrač>` (poveznice iz Namen & Ligen); `System.tsx` – dnevnik (zadnjih 50).
- 40 novih tekstova (`admin.app_ak_*`, `app_pk_*`, `app_nm_*`, `app_fehler_*`); `texte-pruefen.mjs`: predmetci `admin.app_fehler_`, `admin.app_pk_` su dinamički. Uputa dopunjena.
  Kopije prije izmjene: `B_App/_tmp/45-02c1_vorher/`.
- **45-02c2 (čeka odluke Kresimira):** blokada igrača (što točno znači u igri) i DSGVO izvoz / brisanje (brisanje je nepovratno).

**Provjera:** SQL parser ✅ (16 izjava, 5 PL/pgSQL + 1 SQL funkcija, 28 izraza); `tsc --noEmit` admin-app ✅; `texte:admin` ✅, `texte:pruefen` ✅ (1993 teksta). Nije pokretano.
**Kresimir pokreće:** SQL Editor → cijela datoteka; admin osvježiti.
**Kresimir testira:** Spieler → vlastiti račun → Aktionen: 3 Fahrscheine → kartica pokazuje više, u igri (Duell) vidljivo; zapis u „Admin-Aktionen zu diesem Spieler“ i u Betrieb › System;
testnom računu ukloniti Spitzname (potvrda) → ime „Gast-…“ u igri; Namen & Ligen: preimenovati testnu ligu; unos 0 ili 51 → poruka.

**Kresimir 29. 11. (kasno): SQL 45-02c1 izveden.** Odluke za 45-02c2: **i tiha i tvrda blokada**; brisanje računa da, ali „moramo imati i potrebne dokumente“ i
**tko je platio pretplatu, a mi ga obrišemo, dobiva natrag neiskorišteni dio**; pravna strana otvorena („nemamo nikakve kontakte ili poruke između korisnika“).

### 45-02c2 – pravila i 45-02c2a (temelj blokade, izvoz podataka) (Claude Code, 29. 11. 2026) – ✅ dokument + kod gotov, čeka SQL

- **Dokument `A_Doku/AC_Sprint/45-02c2_Blokada_Brisanje_Pravila.md`** (prijedlog pravila, čeka potvrdu; pravne točke za odvjetnika, Sprint 50): tri mjere (uklanjanje sadržaja,
  tiha, tvrda blokada), razlozi iz popisa, rokovi, prigovor; pravni okvir kao orijentacija (DSA čl. 14 / 16 / 17, DSGVO čl. 12 / 15 / 17, povrat razmjernog dijela preko Paddlea);
  postupak brisanja; izračun povrata; popis dokumenata prije lansiranja; nacrti odredbi i poruka na njemačkom.
  **Bitno:** tiha blokada bez obavijesti predložena je samo za goste – prijavljenom igraču (imamo e-poštu) razlog se po DSA čl. 17 vjerojatno mora javiti.
- **Migracija `20261130235000_sprint45_02c2a_sperre_export.sql`:** tablica `spieler_sperre` (stupanj `still` / `hart`, razlog, rok), `sperre_stufe(igrač)` (istekla blokada ne vrijedi),
  `admin_sperre`, `admin_sperre_setzen` (razlog obavezan; „sonstiges“ i trajno traže bilješku; vlastiti račun se ne može blokirati), `admin_sperre_aufheben`,
  `admin_spieler_export` (JSON kopija podataka igrača; dnevnik bilježi izvoz). **Igra se u ovom koraku ne mijenja** – blokada se upisuje i vidi u adminu.
- **`Spieler.tsx`:** na kartici stanje blokade, postavljanje (stupanj, razlog, 7 / 30 dana / trajno, potvrda) i ukidanje, „Daten exportieren (JSON)“; `Protokoll.tsx` prikazuje nove radnje.
  35 novih tekstova; uputa dopunjena. Kopije prije izmjene: `B_App/_tmp/45-02c2a_vorher/`.
- **Sljedeće:** c2b učinak blokade u igri (baza + Edge `fahrt` + igra), c2c obavijest igraču, c2d brisanje računa s prijedlogom povrata i potvrdom „Erstattung veranlasst“.

**Provjera:** SQL parser ✅ (12 izjava, 4 PL/pgSQL + 1 SQL funkcija, 23 izraza); `tsc --noEmit` admin-app ✅; `texte:admin` ✅, `texte:pruefen` ✅ (2028 tekstova). Nije pokretano.
**Kresimir pokreće:** SQL Editor → cijela datoteka; admin osvježiti.
**Kresimir testira:** testni račun → Sperre: „Still“, razlog, 7 dana → stanje na kartici i zapis u dnevniku; „Sonstiges“ bez bilješke → poruka; vlastiti račun → poruka;
„Sperre aufheben“; „Daten exportieren“ → JSON datoteka s profilom, vožnjama, Bahnpunkte. U igri se još ništa ne mijenja.

**Kresimir 29. 11. (kasno), odluke uz pravila:** adresa za sve **kontakt@wieweit.com** (jedina objavljena); povrat razmjernog dijela i kad igrač sam briše račun; rokovi 7 / 30 dana / trajno;
prijavljeni igrač uvijek dobiva obavijest, bez obavijesti samo gosti. Dokument s pravilima dopunjen odjeljcima „Zašto smijemo blokirati“ (1a) i „Što je uobičajeno u igrama“ (1b).

**45-02c2b1 (kod gotov, čeka SQL `20261130235500_sprint45_02c2b1_sperre_hart.sql`; preduvjet c2a `…235000`):** učinak blokade – prvi dio.
- Tvrda: okidači `sperre_fahrt` (before insert `journeys`), `sperre_duell` (before insert / update `spieler_b` na `duelle`), `sperre_gruppe` (before insert `gruppen_duelle`) →
  greška `sperre:hart` (igra: novi tekst `db.sperre_hart`, vidljiv nakon builda igre; do tada kod).
- Blokiranog (tiho ili tvrdo) se ne može izravno izazvati (`duell:nicht_moeglich`); nasumični par se ne dira dok baza ne isključi blokirane iz izbora (c2b2).
- `anzeige_name` (kopija iz Sprinta 29): blokiran igrač je drugima „Gast-…“.
- `meine_sperre()` za igru (tvrda uvijek; tiha samo prijavljenom) – igra je još ne čita (c2c).
- **Poznato ograničenje do c2c:** službena vožnja nastaje u bazi tek na kraju (`complete_hin`), pa tvrdo blokiran igrač odigra vožnju i tek tada dobije poruku.
- Sljedeće: **c2b2** tiha blokada u `liga_tabelle`, `meine_ligen_heute`, `liga_monat`, nasumičnom duelu, pozivnicama i prijedlozima odgovora; **c2c** poruka i zaključani gumbi u igri; **c2d** brisanje s povratom.
Provjera: SQL parser ✅ (16 izjava, 3 PL/pgSQL + 2 SQL funkcije, 12 izraza); `texte:admin` ✅, `texte:pruefen` ✅ (2029 tekstova). Nije izvedeno na bazi.

**Kresimir 29. 11. (kasno): c2a i c2b1 izvedeni.**

**45-02c2b2 (kod gotov, čeka SQL `20261130235700_sprint45_02c2b2_sperre_still.sql`):** tiha blokada – drugi dio učinka.
- `liga_tabelle` (kopija iz 44-03a), `meine_ligen_heute` i `liga_monat` (kopije iz K3b): vožnja i bodovi blokiranog člana broje se samo u njegovu prikazu; ostalima „nicht gefahren“ / 0.
- `duell_blockiert` (kopija iz 19b): vrijedi i kad je jedan od dvojice blokiran od admina → nasumični par, otvoreni dueli i izazovi ga preskaču.
- `kandidat_eintragen` (kopija iz 04a): prijedlog odgovora blokiranog igrača ne stvara prijavu za moderaciju.
- Pozivnice se ne diraju (poveznicu igrač dijeli sam, izvan igre) – dokument s pravilima usklađen.
- Oblik odgovora isti, igra bez izmjena. Provjera: SQL parser ✅ (6 izjava, 3 PL/pgSQL + 2 SQL funkcije, 41 izraz). Napomena: parser bez kataloga baze ne poznaje enum
  `public.review_status` i zato `kandidat_eintragen` javlja „v_status is not a scalar variable“ – ista greška i na izvornoj funkciji iz 04a; s tipom zamijenjenim tekstom prolazi.
  Nije izvedeno na bazi.
- **Kresimir testira:** testni račun u Freundesligi blokiran „Still“ → drugi član ga vidi kao „Gast-…“ bez vožnje i bodova, on sam vidi svoj rezultat; nasumični duel ga ne spaja;
  njegov prijedlog odgovora ne dolazi u Inhalte › Antworten; nakon „Sperre aufheben“ sve se vraća.
- Sljedeće: **c2c** (igra čita `meine_sperre`: poruka s razlogom i rokom, zaključani „Abfahrt“ i duel), **c2d** (brisanje s povratom).

**Kresimir 29. 11. (kraj dana): SQL c2b2 izveden. „Spremi stanje i dosta je za danas.“**

### Stanje na kraju 29. 11. 2026

- **Izvedeno na bazi (po izjavi Kresimira):** K1a, K1b, K2, K5a, K5b, K3a, K3b, K4a, K4b1, K4b2, K4c, K6a, K6b, K6c, K7a, K7b, K7d (+ deploy `fahrt` za K7c, build i deploy igre);
  45-02a, 45-02b, 45-02c1, 45-02c2a, c2b1, c2b2, K6d, K7e. **Kresimir 29. 11. (kraj dana): „sve migracije su izvršene“** – zadnja u mapi: `20261130235700_sprint45_02c2b2_sperre_still.sql`.
- **Potvrđeno provjerom:** punjenja K5a / K4b1 / K6a (0 redaka), K4c (Statistik ista, na klik), K1b (Zahlen na klik), 45-02b radi.
- **Neprovjereno – prvo sljedeće sesije:** jedna živa vožnja kroz sve blokove `fs_trg_answers` → `fortschritt_fehler` prazan; noćni prolazi (Erfolge, brojke dana, Statistik igrača,
  brisanje detalja) – najlakše na Betrieb › System; upiti s dna K5b, K3a, K6b; duel i grupni izazov; test blokade (tvrda, tiha).
- **Otvoreno iz testova:** ispis izvještaja partnera (Chrome pao; ispravak CSS-a nepotvrđen), CSV partnera bez brojki (nerazjašnjeno), K6e čeka mjerenje.
- **Sljedeće:** 45-02c2c (igra čita `meine_sperre`: poruka, zaključani „Abfahrt“ i duel; build igre) → 45-02c2d (brisanje računa s prijedlogom povrata) → 45-02d (Bestand) →
  prijevod i objava admina. Sprint 50: odvjetnik, uvjeti pokazani prije igranja, maloljetnici.

**Kresimir 30. 11.: „čisto je“** – živa vožnja kroz sve blokove okidača i Betrieb › System bez grešaka (provjere iz „Stanje na kraju 29. 11.“ prošle).

### 45-02c2c – igra pokazuje vlastitu blokadu (Claude Code, 30. 11. 2026) – ✅ kod gotov, čeka build + deploy igre (bez SQL-a)

- **`web/components/Sperre.tsx`** (novo): `useSperre()` (čita `meine_sperre()`, najviše jednom u 5 minuta, bez intervala) i `SperreHinweis` – što vrijedi, do kada, razlog, adresa za prigovor.
- **`Partie.tsx`:** poruka iznad „Abfahrt“; tvrda blokada zaključava službenu vožnju (današnji dan, još nije vožen) – runda „nur zum Spaß“ ostaje.
- **`Duell.tsx`:** poruka u odjeljku Duelle; tvrda blokada zaključava „Duell starten“ i izazov poveznicom, traženje protivnika se ne pokreće.
- **`lib/server.ts`:** tip `Sperre`, `meineSperre()`.
- 12 novih tekstova `sperre.*` (razlozi u obliku za igrača); `texte-pruefen.mjs`: predmetak `sperre.grund_` je dinamički. Kopije prije izmjene: `B_App/_tmp/45-02c2c_vorher/`.
- Tiha blokada: poruku vidi samo prijavljen igrač (baza je gostu ne vraća). Time je riješeno ograničenje iz c2b1 (vožnja pa tek onda greška).

**Provjera:** `tsc --noEmit` web ✅ i admin-app ✅; `texte:admin` ✅, `texte:pruefen` ✅ (2041 tekst). Nije pokretano.
**Kresimir pokreće:** build + deploy igre.
**Kresimir testira:** testni račun „Hart“ → na Heute poruka s rokom i razlogom, „Abfahrt“ zaključan; Duell: poruka, „Duell starten“ zaključan; „Still“ na prijavljenom računu → poruka,
igranje normalno; „Still“ na gostu → bez poruke; nakon „Sperre aufheben“ (najkasnije za 5 minuta ili nakon osvježavanja) sve otključano.

### 45-02c2d – brisanje računa i povrat pretplate (Claude Code, 30. 11. 2026) – ✅ kod gotov, čeka SQL

- **Migracija `20261201090000_sprint45_02c2d_konto_loeschen.sql`:**
  - postavke `abo_preis_monat_cent` (399) i `abo_preis_jahr_cent` (2999) – Betrieb › Regeln › Abo; osnova prijedloga povrata;
  - tablica `erstattungen` (bez imena i e-pošte; Paddle oznake kupca / pretplate), `erstattung_vorschlag(plan, kraj)` = cijena × neiskorišteni dani / dani razdoblja;
  - okidač `erstattung_abo` (before delete na `entitlements`): kad nestane redak aktivne plaćene pretplate (npr. igrač sam obriše račun), povrat dolazi na popis kao „offen“ –
    **bez izmjene Edge funkcije**; greška u evidenciji nikad ne sprječava brisanje (`fs_fehler` „erstattung“);
  - `admin_loeschen_info(igrač)`, `admin_spieler_loeschen(igrač, potvrda, razlog, otkazano, iznos, oznaka, bilješka)` – potvrda imenom, vlastiti račun i admin se ne mogu obrisati,
    kod aktivne pretplate obavezni otkaz u Paddleu + iznos (+ oznaka ako je iznos > 0); raniji zapisi dnevnika o igraču se anonimiziraju, novi zapis je bez osobnih podataka;
    zatim `delete from auth.users` (kaskadno, isti učinak kao brisanje iz igre);
  - `admin_erstattungen`, `admin_erstattung_erledigen`.
- **admin-app:** `Spieler.tsx` – odjeljak „Konto löschen“ (otvara se na zahtjev; prijedlog povrata, Paddle oznake, potvrda imenom); `Erstattungen.tsx` u Betrieb › System;
  `Protokoll.tsx` prikazuje nove radnje. 47 novih tekstova; uputa dopunjena. Kopije prije izmjene: `B_App/_tmp/45-02c2d_vorher/`.
- Igra pri samostalnom brisanju i dalje traži da igrač prvo otkaže pretplatu (Sprint 06b); nakon brisanja povrat se pojavi u „Erstattungen“ kao otvoren.
- **Neprovjereno (ne može se provjeriti parserom):** smije li funkcija baze brisati iz `auth.users` (ovisi o pravima vlasnika funkcije u Supabaseu) – prvi test na testnom računu.
- **Otvoreno:** otvoreni povrat kao zadatak na Heute; tekst u igri pri brisanju računa koji najavljuje povrat; automatizacija preko Paddle API-ja; paket Fahrscheina – ručna odluka.

**Provjera:** SQL parser ✅ (17 izjava, 5 PL/pgSQL + 1 SQL funkcija, 44 izraza); `tsc --noEmit` admin-app ✅; `texte:admin` ✅, `texte:pruefen` ✅ (2088 tekstova). Nije pokretano.
**Kresimir pokreće:** SQL Editor → cijela datoteka; admin osvježiti.
**Kresimir testira (samo testni račun!):** upiti `erstattung_vorschlag` s dna migracije (≈ 160 i ≈ 1643 centa); Regeln › Abo pokazuje dvije cijene; kartica testnog računa → „Konto löschen …“ →
bez pretplate: potvrda imenom → račun nestaje, u dnevniku „Konto gelöscht“ bez imena; s testnom plaćenom pretplatom: bez kvačice / iznosa → poruke, s njima → brisanje i zapis u „Erstattungen“;
vlastiti račun → „kann hier nicht gelöscht werden“.

**Kresimir 30. 11.: SQL c2d izveden; provjere s dna migracije točne** – cijene 399 / 2999 centi, prijedlog povrata 12 od 30 dana = 160 centi, 200 od 365 dana = 1643 centa.
Još otvoreno: prvo brisanje testnog računa iz admina (smije li funkcija brisati iz `auth.users`), zapis u „Erstattungen“ i u dnevniku.

**Kresimir 30. 11.: build i deploy igre gotovi** (c2c – poruka o blokadi, zaključani „Abfahrt“ i duel).

### 45-02d – Inhalte › Bestand (Claude Code, 30. 11. 2026) – ✅ kod gotov, čeka SQL

- **Migracija `20261201100000_sprint45_02d_admin_bestand.sql`:** `admin_bestand(igra)` – samo čitanje: po igri plan dana (objavljeno do, dana unaprijed, nacrti, sljedećih 10 dana),
  duel-pitanja po području (aktivna, nikad odigrana, testna), broj trajnih odluka o odgovorima (`answer_rules`).
- **Rezerva Kataloga nije u bazi** (pitanja su u `content/katalog`, YAML): `admin-app/scripts/vorbereiten.mjs` pri pokretanju i buildu admina slaže `public/daten/bestand.json`
  istim modulom kao plan i build igre (`web/scripts/katalog.mjs`): ukupno, po statusu, rezerva (`bereit` + `freigabe`), po području i težini, gruba procjena „dosta za N dana“.
  Greška pri slaganju ne zaustavlja admin (zapisuje se u datoteku i vidi na stranici).
- **`admin-app/components/Bestand.tsx`** (ruta `/inhalte/bestand/`): po igri tri pločice (plan, Katalog, duel), sljedeći dani, Katalog po području (najtanja prva), duel po području;
  izbor igre iz zaglavlja. 30 novih tekstova `admin.app_bs_*`; uputa: odjeljak „Inhalte › Bestand“. Kopije prije izmjene: `B_App/_tmp/45-02d_vorher/`.
- Weiche tvrdnje (Sprint 47) još ne postoje u bazi – dodaju se kad taj sprint dođe.
- **Time su sve kartice nove admin aplikacije popunjene** (Heute · Antworten · Bestand · Spieler · Namen & Ligen · Partner · Zahlen · Regeln · System). Ostaje: prijevod (hr-HR), objava na admin.wieweit.com.

**Provjera:** SQL parser ✅ (3 izjave, 1 funkcija); `node --check` `vorbereiten.mjs` ✅; `tsc --noEmit` admin-app ✅; `texte:admin` ✅, `texte:pruefen` ✅ (2118 tekstova).
Nije pokretano – i samo slaganje `bestand.json` prvi put radi tek pri sljedećem `npm run dev`.
**Kresimir pokreće:** SQL Editor → cijela datoteka; admin **zaustaviti i ponovno pokrenuti** (`npm run dev` – zbog `predev`, koji slaže `bestand.json`; u ispisu mora stajati redak „bestand.json (… igara, rezerva …)“).
**Kresimir testira:** Inhalte › Bestand – plan do datuma kao na Heute; rezerva Kataloga smislena (usporediti s `npm run plan` / editorom); duel-pitanja po području; izbor igre u zaglavlju.

**Kresimir 30. 11.: test c2d na testnom računu „Zugkatze“ – brisanje radi.** Potvrda imenom otključava gumb, račun obrisan (funkcija baze smije brisati iz `auth.users`),
dnevnik: `konto_geloescht`, cilj „gelöscht“, bez imena; `erstattungen` prazno (račun bez pretplate – očekivano). Put s plaćenom pretplatom još nije testiran.
Ispravci nakon snimki zaslona (bez SQL-a, admin osvježiti): „Stufe“ na kartici pokazivala „–“ (baza vraća broj razine `nr`, ne ime) → sada broj; „Konto gelöscht.“ je bila crvena poruka →
zelena obavijest; odjeljci „Aktionen“ i „Konto löschen“ dobili razmak, gumbi bez unosa u vlastitom redu; tekst o učinku blokade usklađen s c2b2 / c2c (i u uputi).
`tsc` ✅, `texte:pruefen` ✅. Kopije: `B_App/_tmp/45-02c2d_fix_vorher/`.

**Kresimir 30. 11.: 45-02d izveden, Bestand radi** (`bestand.json`: 6 igara, rezerva 1101 / 102 / 300 / 300 / 300 / 300; plan 45 dana, do 14. 1. 2027; Katalog 1440 pitanja).
Zapažanja: duel-pitanja aktivna samo u 3 područja (Geografie 6876, Bunt gemischt 2098, Natur & Tiere 630 – ostalih 5 područja 0 aktivnih, samo testna) – sadržaj, ne kod;
imena kolodvora u popisu dana su šifre. Na stranici Bestand vidi se samo glavna igra (Regio lige nisu ispisane) – vidi niže.

**Nalaz Kresimira: broj uz „Inhalte“ (2134) ne odgovara paketima KI-Prüfunga (1319).** Upit po ligi (30. 11.): Bundesliga 1319 bez prijedloga + 9 s prijedlogom KI-ja;
Regio lige 785 (bayern 80, nord 137, ost 318, suedwest 111, west 139); **21 prijava bez ijednog upisa igrača**. Tri uzroka:
1. **Prijave bez upisa (21)** – nerješive, a brojač ih broji; nastaju kad nestane vožnja iz koje je upis došao. → migracija `20261201110000_sprint45_review_ohne_eintrag.sql`
   (kod gotov): okidač `review_ohne_eintrag` (after delete na `answer_entries`) briše prijavu koja čeka kad ostane bez upisa + čišćenje postojećih. Parser ✅.
2. **Regio paketi se ne vide u KI-Prüfungu (785)**, a ni Regio lige na Bestandu – kod ih iscrtava za sve lige iz `public.spiele` koje admin smije čitati; čitanje tablice dopušta samo
   retke s `aktiv` (RLS `spiele_lesen`). Sumnja: Regio retci imaju `aktiv = false` ili drukčiji `haupt` – **čeka upit** `select id, art, haupt, aktiv, reihenfolge from public.spiele`.
3. **9 prijava s prijedlogom KI-ja ne vidi se u „Für dich“** – čeka drugi upit (imaju li upise iz službenih vožnji).

**Kresimir 30. 11.: `…110000_review_ohne_eintrag` izveden.** Upiti potvrdili druga dva uzroka:
- **Regio lige imaju `spiele.aktiv = false`** (sve pet; `haupt = de`). Admin je popis liga čitao izravno iz tablice (RLS daje samo aktivne) → bez Regio paketa i bez Regio liga na Bestandu.
- **9 prijava s prijedlogom KI-ja** ima po jedan upis iz službene vožnje, ali su starije od jučer – „Für dich“ po zadanom traži `ab` = jučer (filtar se nije vidio na gumbu).

**Ispravak (kod gotov, čeka SQL `20261201120000_sprint45_admin_ligen_queue.sql`):** `admin_ligen()` (sve lige koje admin smije, i neaktivne) – `Antworten.tsx` je koristi umjesto
izravnog čitanja; `admin_bestand` (kopija iz 02d) bez uvjeta `aktiv` + polje `aktiv` (Bestand: oznaka „im Spiel nicht aktiv“); `admin_queue` (kopija iz 44-06, isti potpis):
prijava koja čeka i ima prijedlog KI-ja uvijek je na popisu; gumb filtra pokazuje i datum („ab 29.11.2026“). 2 nova teksta. Stanje `aktiv` u igri se ne mijenja.
Provjera: SQL parser ✅ (5 izjava, 3 funkcije), `tsc` ✅, `texte:pruefen` ✅. Kopije: `B_App/_tmp/45-ligen_queue_vorher/`.
**Otvoreno pitanje Kresimiru:** je li `aktiv = false` za Regio lige namjerno (utječe na igru: pravilo pristupa tablici i broj liga za „großer Tag“)?

**Kresimir 30. 11.: `…120000_admin_ligen_queue` izveden – radi.** KI-Prüfung pokazuje red za svaku Regio ligu (Nord 37 nakon obrade jednog paketa, Ost 318, West 139, Südwest 111, Bayern 80);
broj uz „Inhalte“ 2005 = zbroj paketa (2004) + preostala prijava s prijedlogom KI-ja.
**Betrieb › System potvrđuje noćne prolaze (prva noć nakon brojača):** svih šest poslova `succeeded` – `fortschritt-nacht` 00:20, `statistik-nacht` 00:35 (zadnji zatvoreni dan 29. 11.),
`wissen-nacht` 00:45, `details-loeschen` zadnji put 05:50 (zadnje brisanje 02:10), `stuendlich`, `duell-ablauf`; trajanja 0 – 0,4 s; „Zählfehler“ 0; red za preračun prazan.
Baza 235 MB. Zapažanje: `spieler_wissen` 46 MB za 897 redaka – to je prostor zaostao od punjenja iz povijesti (svaka od 12.000 vožnji prepisala je redak); stvarni sadržaj je
reda veličine 10 KB po retku. Prostor se ponovno koristi sam; pratiti na System – ako u produkciji raste brže od broja igrača, razdvojiti `listen` od `werte` ili smanjiti liste.
Time su zatvorene točke „noćni prolazi“ i „živa vožnja“ iz stanja 29. 11.

**Odluka Kresimira 30. 11.: Regio lige ostaju `aktiv = false`** („dobro je to osmišljeno“). `aktiv` je zastavica objave iz Sprinta 10b – ne utječe na igranje; određuje javni popis
igara i prag Erfolga „großer Tag“ (broj aktivnih liga, najmanje 2). Prije uključivanja kod objave: „großer Tag“ prebaciti na lige otvorene taj dan (inače prag skače na 6).

**K6e – mjerenje `admin_fahrscheine` (Kresimir 30. 11.):** 30 dana = **108 ms**, 5.225 stranica iz predmemorije (oko 41 MB pročitano). Ispod praga od 0,5 s → ostaje kako jest.
Upit za svaki dan prolazi cijelu tablicu `fahrscheine` i `fahrschein_buchungen` petnaestak puta (uvjet po datumu ne koristi indeks), pa trošak raste s brojem igrača × brojem dana –
na popisu za sprint Skaliranje (dnevni brojač u `statistik_tag` ili indeks po datumu). Mjerenje se ponavlja istim upitom (u SQL Editoru treba `set_config('request.jwt.claims', …)` s adminom).

**K4b2 (opis):** noćni prolaz zatvorenog dana – „nur du“ (broj + lista 30), „seltenste“ (10), prosječni udio istog odgovora; vlastita oznaka obrađenog dana + pg_cron.
**K4c:** `meine_statistik` čita `spieler_wissen` (Wissen, Antworten, Raketen); „anerkannt“ (priznate prijave) i vožnje bez `public_day`.

**Ostaje za K4:** `mein_fortschritt` za samog igrača još čita njegove stavke (zbroj po igri, zadnjih 15, 30 dana) – mali upiti po indeksu (igrač, vrijeme), osim zbroja po igri.


## 45-03 Prijevod sučelja na hrvatski (hr-HR) – 1. 12. 2026

**Nalog Kresimira 1. 12.:** prijevod na hrvatski za sučelje igre i admina, uz prekidač za jezik; nakon hrvatskog dolazi engleski. Editor ima svoje tekstove u kodu (hrvatski); na jezične datoteke prelazi kasnije (Sprint 46).

- **Nova datoteka `B_App/web/texte/hr-HR.json`**: 2.113 ključeva, svi iz de-DE osim 7 ključeva KI-prompta (`admin.llm_prompt`, `admin.p_*`, `admin.auch`), koji se uvijek šalju na jeziku IGRE (README) – za njih vrijedi de-DE. Isti oblik i redoslijed kao de-DE. Množina s `one` / `few` / `other`.
- **Kod se ne mijenja:** igra, admin-app i Worker same nalaze svaku datoteku u `web/texte/`. Prekidač postoji već od 44-05 / 44-06: igra Fahrgast → „Jezik sučelja“ (vidi ga svaki igrač s profilom, i gost); admin-app izbor jezika u zaglavlju (pojavi se čim postoje dva jezika); za probu `?sprache=hr-HR`. Oznaka `_nur_admin` nije potrebna, jer je prevedena i igra.
- **Postupak:** 8 agenata (Opus) sa zajedničkim rječnikom pojmova (vožnja, putnik, vozna karta, pretplata, liga prijatelja, razina, željeznički bodovi, postignuća, dnevni trokut …); spajanje skriptom uz provjeru ključeva, zamjena `{…}`, množine i HTML-a; ručno ujednačeno: Feierabendzug = Večernji vlak, S/U/N = P · N · I, geblitzt = uhvaćen radarom, Tippfehler = pogreška u pisanju.
- **Za pregled (izbori agenata):** igrač u muškom rodu („Danas si već vozio“); KI = „AI“; TKP = „CPM“; Angstgegner = „Najteži protivnik“; vlakovi po dobu dana: Rani vlak / Vlak za posao / Podnevni vlak / Večernji vlak; Impressum = „Impresum“; partneri se oslovljavaju s „Vi“ (njem. „Ihr“), igrači s „ti“. 31 tekst ostaje isti kao u de-DE (simboli, Status, Admin, Partner, Bundesliga, Lorem ipsum).

**Kresimir pokreće:**
1. `B_App/web`: `npm run data` (kopira u `public/daten/texte/` i dopisuje hr-HR u `index.json`), `npm run texte:admin` (stari admin, `admin/texte.js`), `npm run texte:pruefen` (smije javiti samo poznate stvari).
2. Admin-app ponovno pokrenuti (`vorbereiten.mjs` kopira jezike) → u zaglavlju izabrati „hrvatski (Hrvatska)“.
3. Igra: build + deploy; Worker deploy (javne stranice čitaju kolačić `wieweit_ui`).
4. Proba: igra → Fahrgast → Jezik sučelja → hrvatski; proći Heute, vožnju, duel, Reisen, Fahrgast; admin – sve kartice. Što je preugo za gumb ili čudno zvuči → javi ključ / ekran.

### 45-03b Jezik u zaglavlju, jezik i tema na vrhu Fahrgasta – 1. 12. 2026

**Odluke Kresimira 1. 12.:** u zaglavlju igre zastava jezika umjesto gumba teme (tema se podesi jednom, jezik se mijenja češće); standardni pokazatelj sa zastavom; tema ide u Fahrgast uz jezik; zastava + kratica („🇭🇷 HR ▾“), da se razlikuje od zastavica IGARA; jezik i tema na pristupačnije mjesto u Fahrgastu.

- **Novo `web/components/SprachKnopf.tsx`:** pilula „zastava + kratica ▾“ s nevidljivim pravim `<select>` preko nje (izbornik i pristupačnost od preglednika); prikazuje se samo kad postoje barem dva jezika. `spracheWaehlen()` jezik prvo sprema u profil (`sprachen_einstellen`, igre se šalju nepromijenjene iz profila) – inače bi ga `useProfilSprachen` pri učitavanju vratio – pa `uiSpracheSetzen` (ponovno učitavanje). `useSprachListe()` čita `/daten/texte/index.json`.
- **Zaglavlja igre** (`components/Teile.tsx` › `Kopf`, `components/spiel/Teile.tsx` › `SpielKopf`): `ThemeSchalter` zamijenjen s `SprachKnopf`; 🔊 ostaje. Gumb jezika vidljiv je i na mobitelu.
- **Fahrgast:** novi red odmah ispod naslova (`EinstellungenZeile`, `#fg-einstellungen`) – „Jezik sučelja“ (s „kao igra“) + tekstni gumb teme („🌙 Tamno: uklj./isklj.“); vrijedi i u lokalnom prototipu. Izbornik jezika sučelja maknut iz donjeg odjeljka `#fg-sprache` (tamo ostaju „Moje igre“).
- **CSS:** `.sprach-knopf` u `app/kopf.css` (zajednički izvor s Workerom), `.fg-einstellungen` u `app/globals.css`. Bez novih tekstova (ključevi `fahrgast.ui_sprache`, `fahrgast.ui_wie_spiel`, `tipp.ui_sprache`, `schalter.dunkel_*` već postoje u de-DE i hr-HR).
- `tsc --noEmit` čist. Kopije prije: `B_App/_tmp/sprachknopf_vorher/`.
- **Nije dirano:** Worker (javne stranice) još ima 🌙 u zaglavlju – zaseban korak (stranice nemaju vezu s profilom, pa bi promjena jezika samo u kolačiću igra pri sljedećem učitavanju vratila na jezik iz profila); admin ima svoj izbornik jezika u zaglavlju.

**Kresimir pokreće:** build + deploy igre (zajedno s 45-03). Proba: zaglavlje „🇩🇪 DE ▾“ → hrvatski → igra se učita na hrvatskom i ostaje nakon osvježavanja; Fahrgast – red Jezik / Tema na vrhu; mobitel – gumb jezika vidljiv.

### 45-03c Promjena jezika u cijeloj aplikaciji (javne stranice Workera) – 1. 12. 2026

**Nalog Kresimira 1. 12.:** promjena jezika neka vrijedi u cijeloj aplikaciji.

- **Worker (`worker/src/seiten.ts`):** u zaglavlju 🌙 zamijenjen istim gumbom jezika („🇭🇷 HR ▾“, klasa `.sprach-knopf` iz `kopf.css`); popis jezika i trenutni jezik iz `worker/src/texte.ts` (`sprachenListe`, `uiJetzt`, `sprachName` – novo). Izbor: `localStorage wieweit:ui_sprache`, kolačić `wieweit_ui`, oznaka `wieweit:ui_neu = 1`, ponovno učitavanje. Skripta teme (`themaJs`) maknuta; spremljena tema se i dalje primjenjuje (skripta u `<head>`). Cache Workera već ima jezik u ključu (`&ui=`) – bez izmjene.
- **Igra:** `web/lib/texte.ts` – `uiNeu()` / `uiNeuMerken()`; `Spiel.tsx` › `useProfilSprachen`: ako je oznaka postavljena, izbor iz preglednika ide U profil (`sprachen_einstellen`, igre nepromijenjene) umjesto da ga profil pregazi; oznaka se briše nakon uspjeha. `SprachKnopf.tsx` › `spracheWaehlen`: ako spremanje u profil ne uspije (npr. bez mreže), postavi oznaku – isti put.
- **Admin:** zaseban račun i vlastiti izbor jezika u zaglavlju (`admin_ui_sprache_setzen`) – bez izmjene.
- `tsc --noEmit` čist u `web/` i `worker/`. Kopije prije: `B_App/_tmp/sprache_app_vorher/`.

**Kresimir pokreće:** build + deploy igre, deploy Workera (zajedno s 45-03 / 45-03b). Proba: javna stranica (npr. `/de/reisen/`) → „🇩🇪 DE ▾“ → hrvatski → stranica na hrvatskom → klik na Heute → igra na hrvatskom i ostaje nakon osvježavanja; drugi uređaj s istim računom → hrvatski.

### 45-03d Engleski: en-GB, en-US, en-CA, en-AU – 1. 12. 2026

**Nalog Kresimira 1. 12.:** tri engleska – britanski, američki i australski, kanadski ako se razlikuje od američkog, ali Kanada svakako kao zemlja u izborniku.

- **`web/texte/en-GB.json`** – potpuna osnova (2.113 ključeva, bez 7 ključeva KI-prompta), 8 agenata (Opus) s rječnikom (trip, passenger, ticket, subscription, friends league, level, rail points, achievements, daily triangle, square, streak, W · D · L, speed camera …); provjera skriptom (ključevi, zamjene, množina one/other); ručno: „Andenken“ = souvenir, postotak bez razmaka („{n}%“), `duell.dran_in` = „ – duels waiting: {n}“.
- **Varijante (samo razlike, `"_basis": "en-GB"`):** `en-US.json` 72 ključa (pravopis color / favorite / kilometers / traveled / canceled / -ize, rječnik schedule / ZIP code / one-time, teme duela Soccer / movies / vacations, datum {m}/{t}/{j}); `en-CA.json` 19 ključeva (-ize, schedule, postal code; colour / kilometres / travelled ostaju britanski, datum kao en-GB); `en-AU.json` bez razlika – samo osnova, ali je u izborniku sa svojom zastavom.
- Izbornik: 🇩🇪 Deutsch · 🇦🇺 Australian English · 🇨🇦 Canadian English · 🇬🇧 British English · 🇺🇸 American English · 🇭🇷 hrvatski (nazivi iz preglednika); u zaglavlju kratica „EN“ uz zastavu. Kod se ne mijenja (`_basis` podržavaju igra, admin-app, stari admin i Worker).
- Namjerno nije mijenjano za en-US: „table“, „draw“ (W · D · L), „queue“ (admin), „Mobile“. Mjera ostaje km.

**Kresimir pokreće:** isto kao 45-03 (`npm run data`, `texte:admin`, `texte:pruefen`, admin ponovno, build/deploy igre i Workera); proba: izbornik pokazuje 6 jezika; en-US datum u Fahrtenbuchu mjesec/dan.

### 45-03e Austrija, Švicarska, Srbija, Bosna i Hercegovina – 1. 12. 2026

**Nalog Kresimira 1. 12.:** Austrija, Švicarska, Srbija i BiH. **Odluke:** srpski latinicom (sr-RS); za BiH bosanski (bs-BA).

- **`de-AT.json`** – `"_basis": "de-DE"`, bez razlika (agent nije našao prirodnih razlika u tekstovima; „Jänner“ u datumima daje preglednik za de-AT). U izborniku 🇦🇹 Deutsch (Österreich).
- **`de-CH.json`** – 56 razlika prema de-DE: „ß“ → „ss“ posvuda, „…“ → «…» u tekstovima za igrače, „Velo“, „Reisen & Ferien“.
- **`sr-RS.json`** – potpun srpski (2.113 ključeva, latinica, ekavica), 8 agenata (Opus) iz njemačkog izvornika uz hrvatski prijevod kao pomoć; rečnik: voz, stanica, nedelja, hiljada, tačno, nivo, dostignuća, dnevni trougao, saigrači, Mapa, karta, nalog, podešavanja, sačuvaj. Provjera: ključevi, zamjene, množina one/few/other, bez ćirilice.
- **`bs-BA.json`** – 350 razlika prema hr-HR (`"_basis": "hr-HR"`): voz, stanica, sedmica, hiljada, tačno, nivo, trougao, saigrači, sačuvaj, greška, ko/šta, historija, muzika, fudbal, sistem, računar, tabela, spisak, link, period, nazad, u toku, poređenje …; 8 agenata + jedan prolaz ujednačavanja.
- **Kod (latinica za srpski):** preglednik za „sr-RS“ piše nazive mjeseci i dana te naziv jezika ćirilicom. Novo `intlCode()` / `intlSprache()` u `web/lib/texte.ts` i `worker/src/texte.ts` (sr-RS → sr-Latn-RS samo za Intl); koristi se u `fmtDatum`, `fmtZahl`, množini, `sprachName`, `web/lib/liga.ts` (dan u tjednu), `admin-app/components/Zahlen.tsx` (mjesec) i `worker/src/seiten.ts` (tri formata datuma). Oznaka jezika u profilu, datotekama i kolačiću ostaje „sr-RS“ (`sprachen_einstellen` prima samo `xx-YY`). `tsc --noEmit` čist u web, worker i admin-app. Kopije prije: `B_App/_tmp/sr_latn_vorher/`.
- Izbornik sada: Deutsch (DE, AT, CH), English (AU, CA, GB, US), bosanski, hrvatski, srpski – 11 jezika.

**Kresimir pokreće:** isto kao 45-03 (data, texte:admin, texte:pruefen, admin ponovno, build/deploy igre i Workera). Proba: srpski – datum u Fahrtenbuchu / na javnim stranicama latinicom („1. decembar 2026.“), naziv u izborniku „srpski (Srbija)“; de-CH – „Strasse“, «…».

### 45-03f Španjolski, portugalski, francuski + grupiran izbornik – 1. 12. 2026

**Nalog i odluke Kresimira 1. 12.:** španjolski (Španjolska, Meksiko, Argentina), portugalski (Portugal, Brazil), francuski (Francuska, Kanada, Belgija). Ostale latinoameričke zemlje: **glavne zemlje sa zastavom** (Kolumbija, Čile, Peru, Venezuela – bez razlika prema es-MX); Argentina **s „vos“**; izbornik **grupiran po jeziku**; sve tri skupine odjednom.

- **Potpune (2.113 ključeva, bez 7 ključeva KI-prompta):** `es-ES.json` („tú“), `fr-FR.json` („tu“, nerazdvojni razmak prije : ; ? ! i u « »), `pt-PT.json` („tu“, comboio, telemóvel, ecrã), `pt-BR.json` („você“, trem, celular, tela) – po 8 agenata (Opus) iz njemačkog uz en-GB kao pomoć, zajednički rječnik u četiri stupca; provjera skriptom (ključevi, zamjene, množina) i na miješanje pt-PT / pt-BR oblika (0).
- **Varijante:** `es-MX.json` ← es-ES, 209 razlika (boleto, celular, computadora, ustedes, captado por el radar, navodnici "…", preterit umjesto perfekta – „Ganaste“, „No se pudo“, en promedio, ingresar, centavos); `es-AR.json` ← es-MX, 173 razlike (voseo: vos, tenés, podés, jugá, elegí, para vos); `es-CO`, `es-CL`, `es-PE`, `es-VE` ← es-MX bez razlika; `fr-CA.json` ← fr-FR, 92 razlike (courriel, pourriel, cellulaire; bez razmaka prije ; ? !); `fr-BE.json` ← fr-FR bez razlika.
- **Izbornik grupiran po jeziku:** `sprachGruppen()` u `web/lib/texte.ts` i `worker/src/texte.ts` – naslov skupine je naziv jezika na samom jeziku (Deutsch, English, Español, Français, Português, Bosanski, Hrvatski, Srpski), `<optgroup>` u zaglavlju igre (`SprachKnopf.tsx`), Fahrgastu (`EinstellungenZeile`), adminu (`Shell.tsx`) i na javnim stranicama (`worker/src/seiten.ts`). Bez novih tekstova. `tsc --noEmit` čist u web, worker i admin-app. Kopije prije: `B_App/_tmp/sprachgruppen_vorher/`.
- **Ukupno 22 jezika** u `web/texte/`: de-DE/AT/CH, en-GB/US/CA/AU, es-ES/MX/AR/CO/CL/PE/VE, fr-FR/CA/BE, pt-PT/BR, bs-BA, hr-HR, sr-RS.

**Kresimir pokreće:** isto kao 45-03 (`npm run data`, `texte:admin`, `texte:pruefen`, admin ponovno, build/deploy igre i Workera). Proba: izbornik grupiran (Español sa 7 zemalja); es-AR „vos“; fr-FR razmaci prije „?“; pt-BR „você“.

### 45-03g Talijanski, poljski, turski – 1. 12. 2026

**Nalog Kresimira 1. 12.:** turski, talijanski i poljski („i onda razgovaramo“).

- **`it-IT.json`** („tu“, navodnici «…»), **`pl-PL.json`** („ty“, množina **one / few / many / other**, navodnici „…”), **`tr-TR.json`** („sen“, postotak „%{n}“, rečenice preslagane da turski nastavci ne padaju na zamjene {…}) – po 2.113 ključeva (bez 7 ključeva KI-prompta), po 8 agenata (Opus) iz njemačkog uz en-GB kao pomoć, zajednički rječnik u tri stupca; provjera skriptom (ključevi, zamjene, množina).
- Kod se ne mijenja (`tn()` bira oblik preko `Intl.PluralRules`, poljski `many` je u datoteci).
- **Ukupno 25 jezika** u `web/texte/`: de-DE/AT/CH, en-GB/US/CA/AU, es-ES/MX/AR/CO/CL/PE/VE, fr-FR/CA/BE, it-IT, pl-PL, pt-PT/BR, tr-TR, bs-BA, hr-HR, sr-RS.

**Kresimir pokreće:** isto kao 45-03. Proba: poljski broj uz 5 (npr. „5 przejazdów“), turski postotak „%…“.

### 45-03h Rumunjski, nizozemski, češki, švedski, grčki, mađarski, albanski – 1. 12. 2026

**Nalog Kresimira 1. 12.:** rumunjski, nizozemski, češki, švedski, grčki, mađarski; zatim albanski za Albaniju i Kosovo („pokrili smo skoro sve strance koji žive u Njemačkoj“). **Ukrajinski i ruski se ne dodaju** (ukrajinski zbog rata osjetljiva tema – zasad ne; Rusija – nema prodaje).

- **Potpune (2.113 ključeva, bez 7 ključeva KI-prompta), po 8 agenata (Opus) iz njemačkog uz en-GB, zajednički rječnik:** `ro-RO.json` („tu“, množina one / few / other), `nl-NL.json` („je“), `cs-CZ.json` („ty“, množina one / few / many / other), `sv-SE.json` („du“, datum {j}-{m}-{t}), `el-GR.json` (grčko pismo, „εσύ“, grčki upitnik „;“), `hu-HU.json` („te“, nastavci se ne lijepe na zamjene {…}), `sq-AL.json` (standardni albanski, „ti“).
- **`sq-XK.json`** (Kosovo, 🇽🇰) ← sq-AL bez razlika – isti standardni albanski, svoja zastava u izborniku.
- Provjera skriptom (ključevi, zamjene, množina po jeziku); kod se ne mijenja.
- **Ukupno 33 jezika** u `web/texte/`: bs-BA, cs-CZ, de-DE/AT/CH, el-GR, en-GB/US/CA/AU, es-ES/MX/AR/CO/CL/PE/VE, fr-FR/CA/BE, hr-HR, hu-HU, it-IT, nl-NL, pl-PL, pt-PT/BR, ro-RO, sq-AL/XK, sr-RS, sv-SE, tr-TR.

**Kresimir pokreće:** isto kao 45-03. Proba: grčki u izborniku „Ελληνικά“; češki „5 jízd“; mađarski i turski tekstovi s imenima bez krivih nastavaka.

### 45-03i Ostatak Europe: 14 jezika + crnogorski – 1. 12. 2026

**Nalog Kresimira 1. 12.:** slovenski, makedonski, Crna Gora, slovački, bugarski, danski, norveški, finski, tri baltičke zemlje, islandski; zatim **ukrajinski (da) – ruski ne**; zatim irski i malteški („cijela EU i Europa bez Rusije“). **Crna Gora:** odluka – crnogorski s tehničkom oznakom sr-ME (bez SQL-a).

- **Potpune (2.113 ključeva, bez 7 ključeva KI-prompta), po 8 agenata (Opus) iz njemačkog uz en-GB, zajednički rječnik (`UPUTE_11.md`):** `uk-UA` (ćirilica, one/few/many/other), `sl-SI` (one/two/few/other), `mk-MK` (ćirilica), `sk-SK` (one/few/many/other), `bg-BG` (ćirilica), `da-DK`, `nb-NO` (bokmål), `fi-FI`, `et-EE`, `lv-LV` (zero/one/other), `lt-LT` (one/few/many/other), `is-IS`, `ga-IE` (one/two/few/many/other, mutacije), `mt-MT` (one/two/few/many/other). U jezicima s padežima zamjene {…} nemaju nastavke (rečenice preslagane).
- **`sr-ME.json`** ← sr-RS, 374 razlike (ekavica → ijekavica: vrijeme, mjesto, nedjelja, poslije …), 4 agenta. **Kod:** u `web/lib/texte.ts` i `worker/src/texte.ts` `NAZIV` („crnogorski (Crna Gora)“), `SKUPINA` (vlastita skupina „Crnogorski“ u izborniku, ne pod „Srpski“), `KRATICA` („CNR“ u zaglavlju, nova `sprachKurz()` u `SprachKnopf.tsx` i `seiten.ts`), Intl `sr-Latn-ME`. `tsc --noEmit` čist (web, worker, admin-app). Kopije prije: `B_App/_tmp/sr_me_vorher/`.
- Skripta spajanja (`spoji_gen.py`) zna pravila množine po jeziku; za množinu uspoređuje skup zamjena svih oblika (oblik one smije imati {n} i kad njemački ima „1“, jer u tim jezicima one vrijedi i za 21 / 101).
- **Ukupno 48 jezika** u `web/texte/`: bg, bs, cs, da, de (DE/AT/CH), el, en (GB/US/CA/AU), es (ES/MX/AR/CO/CL/PE/VE), et, fi, fr (FR/CA/BE), ga, hr, hu, is, it, lt, lv, mk, mt, nb, nl, pl, pt (PT/BR), ro, sk, sl, sq (AL/XK), sr (RS/ME), sv, tr, uk. Ruski ne.

**Kresimir pokreće:** isto kao 45-03 (data, texte:admin, texte:pruefen, admin ponovno, build/deploy igre i Workera). Proba: izbornik – „Crnogorski“ zasebno, ukrajinski/makedonski/bugarski ćirilicom; slovenski „2 vožnji“ (dvojina).

### 45-03j Admin odvojen od igre: tekstovi admina samo de / en / hr – 1. 12. 2026

**Odluka Kresimira 1. 12.:** „admin za sada na ta tri jezika, tehničku osnovu imamo – novi jezik je sitnica za dodati“; jezici admina i igre odvojeni.

- **`web/texte-admin/`** (novo): `de-DE.json` (779 ključeva `admin.*`, uklj. 7 ključeva KI-prompta), `en-GB.json`, `hr-HR.json` (po 772).
  Iz svih 48 datoteka `web/texte/` uklonjeni ključevi `admin.*` (igra: 1.341 ključ u de-DE); provjereno skriptom – ostatak nepromijenjen.
  Razlike varijanti za admin (de-CH, en-US, es-MX …) otpale – admin je samo na tri jezika. Kopije prije: `B_App/_tmp/admin_texte_vorher/`.
- **`web/lib/texte.ts`:** `TextKey` = ključevi igre + admina (samo tip – igra ne ugrađuje tekstove admina); nova `adminTexte(de)` – registrira
  de-DE admina i uključuje dodatni paket: `spracheLaden()` uz `/daten/texte/<jezik>.json` učitava i `/daten/texte-admin/<jezik>.json`.
- **admin-app:** `AdminApp.tsx` uvozi `@web/texte-admin/de-DE.json` i zove `adminTexte()`; izbor jezika u zaglavlju (`Shell.tsx`) čita
  `/daten/texte-admin/index.json` (de-DE, en-GB, hr-HR); `scripts/vorbereiten.mjs` kopira `texte-admin` i piše njegov `index.json`.
- **Stari admin:** `texte-admin.mjs` spaja `texte/` + `texte-admin/`, samo jezici iz `texte-admin/` (de 850 / en 843 / hr 843 ključa, ~147 KB).
- **`texte-pruefen.mjs`:** de-DE = igra + admin; javlja `admin.*` u datoteci igre, ne-admin ključ u `texte-admin/` i višak ključeva u `texte-admin/<jezik>`.
- Worker: `daten.json` gubi tekstove admina svih jezika (~45 % manje) – bez izmjene koda.
- `tsc --noEmit` čist (web, worker, admin-app); `texte:pruefen` javlja samo zastarjeli `admin/texte.js` (→ `npm run texte:admin`).

**Kresimir pokreće:** u `web/`: `npm run data`, `npm run texte:admin`, `npm run texte:pruefen` (očekivano „Sve u redu.“); admin-app ponovno
(`npm run dev` – `vorbereiten.mjs` kopira `texte-admin`); build/deploy igre i Workera. Proba: admin – izbornik jezika samo Deutsch / English / Hrvatski,
sve kartice na hr i en; igra na npr. fr-FR radi kao prije; KI-prompt u adminu i dalje na jeziku igre.

### 45-03k Latinski (la-VA) – 1. 12. 2026

**Odluka Kresimira 1. 12.:** sučelje igre i na latinskom („više fora nego baskijski“; jezik koji se može učiti – veza sa Sprintom 52). Klasični latinski,
za suvremene pojmove vatikanske kovanice (Lexicon Recentis Latinitatis). Oznaka **la-VA** (Vatikan – jedina država s latinskim kao službenim; oblik jezik-ZEMLJA
bez SQL-a, kao sr-ME), u izborniku **„Latina“** s vlastitom skupinom, znak **🏛️** (antički hram) umjesto zastave.

- **`web/texte/la-VA.json`** – 1.341 ključ igre (bez admina – admin ostaje de/en/hr), 6 agenata (Opus) iz njemačkog uz en-GB, zajednički rječnik
  (iter, vector, hamaxostichus, statio ferriviaria, tessera, subnotatio, foedus, certamen singulare, res gestae; navigacija Hodie · Itinera · Tabula · Plura).
  Provjera skriptom: ključevi, zamjene, množina one/other – 0 grešaka.
- **Kod:** `NAZIV` / `SKUPINA` za la-VA u `web/lib/texte.ts` i `worker/src/texte.ts`; `ZNAK` (🏛️) u `flagge()` u `web/lib/liga.ts` i `worker/src/seiten.ts`.
  tsc čist (web, worker, admin-app). Kopije prije: `B_App/_tmp/latein_vorher/`.
- **Datumi:** preglednici nemaju latinske podatke – datumi i brojevi idu po jeziku preglednika (npr. njemački). Latinski nazivi mjeseci po potrebi kasnije.
- **Ukupno 49 jezika sučelja.**

**Kresimir pokreće:** isto kao 45-03 (data, texte:admin, texte:pruefen, build/deploy igre i Workera). Proba: izbornik – „🏛️ Latina“, zaglavlje „🏛️ LA“, navigacija Hodie / Itinera / Tabula / Plura.

### 45-04 Objava admina na admin.wieweit.com – 1. 12. 2026

**Kresimir 1. 12.:** build i deploy jezika (45-03 … 03k) prošao, radi u igri → „idemo podignuti admina na web“.

- **Pripremljeno (Claude):** `admin-app/public/_headers` – sigurnosna zaglavlja kao u starom adminu (CSP, `X-Frame-Options: DENY`, `noindex`); razlika:
  `script-src` / `style-src` s `'unsafe-inline'` (Next.js statični export ugrađuje skripte u HTML), `connect-src 'self'` (jezici i Bestand iz `/daten/`), `font-src 'self'`.
  `admin-app/public/robots.txt` (Disallow: /) – kopija iz starog admina.
- **Kresimir 1. 12.: admin još nikad nije bio na webu – ovo je prva objava** (stari admin radio samo lokalno). Zato Access PRIJE javne adrese, a adresa
  `*.workers.dev` (koju Access za admin.wieweit.com ne štiti) se isključuje.
- **IZVEDENO 1. 12. 2026 (Kresimir + Claude) – admin je na https://admin.wieweit.com:**
  1. Zero Trust (Cloudflare One) aktiviran: plan **Zero Trust Free** ($0, bez kartice), team `fancy-darkness-5cb1` (prijava `fancy-darkness-5cb1.cloudflareaccess.com`).
     Integrations → Identity providers: dodan **One-time PIN** (uz automatski „Cloudflare").
  2. Access → Applications → Self-hosted „admin": odredište `admin.wieweit.com`; policy **„Kresimir"** (Allow, Include Emails = Kresimirova adresa);
     samo One-time PIN, instant authentication uključen, sesija 24 h, bez MFA (iza PIN-a je još lozinka + TOTP + provjera admina u bazi).
  3. `npm run build` u `admin-app/` – `out/`: `_headers` i `robots.txt` identični izvoru, bez tajni (pogoci „PADDLE_API_KEY" / „sb_secret_" su tekst poruke i kod biblioteke).
  4. **Novo: `admin-app/wrangler.jsonc`** (`workers_dev: false`, `preview_urls: false`, `routes` → custom domain `admin.wieweit.com`, assets `./out`).
     Razlog: bez `workers_dev: false` svaki `wrangler deploy` ponovno uključi `*.workers.dev`, a Access ga ne štiti. Deploy: **`npx wrangler@4 deploy`**
     (wrangler 4.170.0) → „admin.wieweit.com (custom domain)", bez workers.dev; DNS zapis nastao sam.
  5. Ručni korak u dashboardu otpao. Provjera izvana: `admin.wieweit.com/*` bez prijave → 302 na Access; `wieweit-admin.nova-rjesenja.workers.dev`
     i preview `*-wieweit-admin…` → error 1042 (isključeno).
  6. Proba Kresimir: PIN → prijava → kartice, podaci uživo, jezik hr/en – **sve radi**.
- **Sljedeći deploy admina:** `npm run build` pa `npx wrangler@4 deploy` u `B_App/admin-app` (ništa u dashboardu).
- **Hitno gašenje:** Workers & Pages → `wieweit-admin` → Domains & Routes → ukloniti `admin.wieweit.com` (ili Access policy staviti na Block).
- **Za Sprint 51 (igra):** Worker `wieweit` ima `wieweit.nova-rjesenja.workers.dev` i Preview **uključene** – nije sigurnosni problem (igra je javna),
  ali prije lansiranja u `worker/wrangler.jsonc` dodati `"workers_dev": false` i `"preview_urls": false` (duplikat stranice za Google).
- **Stari admin premješten 1. 12. 2026 (Kresimirov znak):** `B_App/admin/` → `B_App/_tmp/admin_stari_45-04/` (ništa obrisano). `npm run texte:admin`
  sad samo javi da ga nema i preskoči (zaštita u `web/scripts/texte-admin.mjs`); `texte:pruefen` prolazi, ali javlja **62 nekorištena ključa `admin.*`**
  (koristio ih je samo stari admin) – kandidati za čišćenje kasnije, ništa obrisano. Kopije prije: `B_App/_tmp/45-04_vorher/`.


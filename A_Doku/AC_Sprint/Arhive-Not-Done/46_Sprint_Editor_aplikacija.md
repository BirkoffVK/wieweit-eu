# 46 – Sprint: Editor aplikacija – sva pitanja, svi jezici, tri vrste pitanja

> **7. 12. 2026: zamijenjeno** nacrtom `71_Sprint_Editor_u_adminu.md` (editor u adminu, Supabase, ciljne skupine).

> **Stanje:** **nacrt** (28. 11. 2026) – cilj i poznati zahtjevi; detalje razgovaramo prije izvedbe. Izvodi **Claude Code u VS Codeu**.
> **Redoslijed (28. 11.):** 43 Apple → 44 višejezičnost → 45 admin → **46 editor (ovaj)** → 47 Weiche (tvrdnje za Weiche generira editor).
> Vrijede zlatna pravila UI/UX, pravila iz `B_App/CLAUDE.md` i načelo iz Sprinta 44: **jezik sučelja odvojen od igre (jezika sadržaja)**.

## 1. Zašto (Kresimir 28. 11. 2026)
S više jezika i **tri vrste pitanja** editor postaje **aplikacija za sebe** koja mora ispravno voditi sva ta pitanja.
~~Za sada ostaje Kresimirov alat (lokalno, njegov git); kasnije – vidjet ćemo.~~ → **Odluka Kresimira 29. 11. 2026: editor ide na web** („ne želim
biti ovisan o PC-u“) – kao admin (prijava, zaštita), i **sadržaj (pitanja) dobiva poseban git repozitorij**. Sve se provjerava kad editor bude na webu.

**Tri vrste pitanja:**
| Vrsta | Što je | Danas |
|---|---|---|
| **Katalog (Wie weit?)** | dnevna pitanja s popisima odgovora, rijetkost iz posjećenosti; izdanja (e01 …) | editor: uvoz, uređivanje, posjećenost, područja, moderacija → YAML |
| **Duell** | 4 odgovora, jedan točan, objašnjenja; ≈ 50–60.000 | skripte `duell.mjs` (+ Python skripta za Excel), uvoz u bazu; u editoru nema pregleda |
| **Weiche** | tvrdnje izvedene iz duel-pitanja (Sprint 47) | ne postoji |

## 2. Što editor radi danas (README editora, Sprint 09)
Lokalni Node server (`npm run editor`, port 8095), YAML u `content/katalog/` (i `katalog-regio/`), uvoz Excela iz `content/source-liste/`,
posjećenost de.wikipedia, provjera duplikata i aliasa, skupna promjena statusa, izvoz zadatka za ChatGPT, područja (24 grupe → 8 područja),
moderacija iz admina → YAML. Sučelje na hrvatskom, tekstovi u kodu. Regio s `--regio <ime>`.

## 3. Poznati zahtjevi (iz odluka do 28. 11.)
- **Više jezika:** svaka igra (jezik) ima svoj Katalog, duel-pitanja i Weiche tvrdnje; izbor igre u editoru, jezik sučelja odvojen (44).
- **Sve tri vrste u jednoj aplikaciji:** pregled, traženje, uređivanje, status, izdanja, rezerva (koliko dana / duela još ima).
- **Uvoz iz Geminija / ChatGPT-a** (Excel) → provjera → čisti podaci u tekstualnom formatu (YAML/CSV); Excel je samo ulaz.
- **QA:** Gemini „Spremno“ = prvi QA, Claude drugi prolaz (odluka 27. 11.); oznake `unsicher`, `Neaktivno`.
- **Izdanja:** pitanja u izdanjima (e01, e02 …), „već objavljeno“ i „smije se objaviti“ (odluka 20. 11.).
- **Weiche:** generiranje tvrdnji iz duel-pitanja po pravilima W5–W9 (Sprint 47), izvještaj izostavljenih, pregled `unsicher`.
- **Područja:** 9 područja – zajednička za Katalog, klasični duel i Weiche.
- **Poseban besplatni git repozitorij za sadržaj** (pitanja) kao sigurnosna kopija i povijest – kad dođe na red (Kresimir 28. 11.);
  git radi Kresimir, Claude Code priprema strukturu tako da skripte i dalje rade.
- **Isti izgled kao igra i admin** (jedna obitelj), računalo prvo (editor je alat za rad na računalu).

## 4. Za razgovor prije izvedbe
- ~~Ostaje li editor lokalan (bez prijave) ili jednom online s ulogama (kao admin)?~~ ✅ **online** (odluka Kresimira 29. 11. 2026) – kako točno
  (zaštita kao admin: Cloudflare Access + prijava + TOTP; gdje se spremaju izmjene – izravno u poseban git sadržaja ili preko baze) – razgovor prije izvedbe.
- Kako podijeliti `content/` u vlastiti repozitorij (po igri / po vrsti pitanja)?
- Koje radnje su najčešće (popis želja Kresimira)?
- Uputa za korištenje (kao za admin – Kresimir 28. 11.: „i ja to zaboravim“).

## Ulaz iz Sprinta 44-08 (odluke Kresimira 29. 11. 2026)
- **Editor na webu** (ne ovisi o PC-u) i **poseban git repozitorij za pitanja** – vidi gore; danas je editor lokalni Node server koji
  piše YAML u `B_App/content/` (isti git kao kod) – to se u ovom sprintu mijenja.
- **Tekstovi sučelja editora** (danas ~200–250 u `editor.js`, `index.html` i porukama servera, hrvatski) idu u datoteku jezika (`editor/texte/hr.json`)
  **u ovom sprintu** – nova aplikacija od prvog dana bez teksta u kodu (načelo Sprinta 37/44); u 44 se nisu izvlačili.
- Od 44-08a: igra se bira s `--spiel <igra>` (`--regio` kratica), putanje iz `web/scripts/spiele.mjs → spielPfade`, posjećenost s Wikipedije jezika igre.
  U aplikaciji: izbor igre u sučelju umjesto parametra pri pokretanju.

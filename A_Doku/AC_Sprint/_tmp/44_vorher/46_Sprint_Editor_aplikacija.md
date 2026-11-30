# 46 – Sprint: Editor aplikacija – sva pitanja, svi jezici, tri vrste pitanja

> **Stanje:** **nacrt** (28. 11. 2026) – cilj i poznati zahtjevi; detalje razgovaramo prije izvedbe. Izvodi **Claude Code u VS Codeu**.
> **Redoslijed (28. 11.):** 43 Apple → 44 višejezičnost → 45 admin → **46 editor (ovaj)** → 47 Weiche (tvrdnje za Weiche generira editor).
> Vrijede zlatna pravila UI/UX, pravila iz `B_App/CLAUDE.md` i načelo iz Sprinta 44: **jezik sučelja odvojen od igre (jezika sadržaja)**.

## 1. Zašto (Kresimir 28. 11. 2026)
S više jezika i **tri vrste pitanja** editor postaje **aplikacija za sebe** koja mora ispravno voditi sva ta pitanja.
Za sada ostaje Kresimirov alat (lokalno, njegov git); kasnije – vidjet ćemo.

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
- Ostaje li editor lokalan (bez prijave) ili jednom online s ulogama (kao admin)?
- Kako podijeliti `content/` u vlastiti repozitorij (po igri / po vrsti pitanja)?
- Koje radnje su najčešće (popis želja Kresimira)?
- Uputa za korištenje (kao za admin – Kresimir 28. 11.: „i ja to zaboravim“).

# Tekstovi igre po jeziku (Sprint 37)

Odluka Kresimira 25. 11. 2026: **tekst sučelja nikad izravno u kodu.** Komponenta zna samo ključ, tekst je ovdje.

- `de-DE.json` – glavni izvor (svi ključevi). Igra (`web/lib/texte.ts`) i Worker (`worker/src/texte.ts`) čitaju istu datoteku.
- Kasnije `de-AT.json`, `de-CH.json` – **samo razlike** prema de-DE (ostalo se uzima iz de-DE). Ostali jezici (fr-FR, it-IT, tr-TR …) –
  potpune datoteke. Jezik igre: `content/spiele.yaml → sprache` (i `zeitzone`).
- **Jezik sučelja ≠ jezik igre (44-01, odluka Kresimira 28. 11. 2026).** Igrač bira jezik sučelja (`uiSpracheSetzen`, prazno = jezik
  igre); pamti se u pregledniku (`wieweit:ui_sprache`) i u kolačiću `wieweit_ui` (Worker po njemu slaže javne stranice). **Novi jezik
  sučelja = nova datoteka ovdje, bez izmjene koda:** igra je učitava po odabiru iz `/daten/texte/<jezik>.json` (`npm run data` kopira),
  Worker je dobiva pri deployu (`vorbereiten.mjs` → `daten.json`), admin preko `npm run texte:admin`. de-DE je ugrađen (osnova i rezerva).
  Datoteka „samo razlike“ za jezik izvan de-AT/de-CH upisuje osnovu u `"_basis": "<jezik>"`.
- **Pseudo-jezik `xx`** (samo Testmodus: Mehr → „Pseudo-Sprache [xx] an“; admin: `?sprache=xx`): svaki tekst u [zagradama], slaže se iz
  jezika igre – nema datoteke. Što je na ekranu bez zagrada, nije izvučeno (osim sadržaja iz baze: pitanja, odgovori, imena).
- Ključ: `područje.naziv` (`duell.starten`). Vrijednost je tekst ili množina `{ "one": "…", "other": "…" }` (pravila jezika zna preglednik).
- Zamjene: `{ime}` u tekstu ← `t("ključ", { ime })`; kod množine `{n}` ← `tn("ključ", broj)`.
- Tekst s elementom (podebljano, poveznica): `tx("ključ", { name: <b>…</b> })`.
- Posebne skupine: `server.<kod>` (kodovi grešaka servera `fahrt`), `fahrzeug.<id>`, `stufe.<id>`, `erfolg.<id>.name|text`,
  `erfolg_gruppe.<ključ>` (nazivi iz content/ po id-u), `worker.*` / `bahnhof.*` (javne stranice), `klient.*` (skripta u pregledniku na
  stranicama Workera), `admin.*` (admin stranica – nakon promjene `npm run texte:admin`, koji piše `admin/texte.js`).
- **Prompt za KI-moderaciju uvijek na jeziku IGRE, nikad na jeziku sučelja (odluka Kresimira 29. 11. 2026):** `admin.llm_prompt`, `admin.p_frage`,
  `admin.p_grenzen`, `admin.p_liste`, `admin.p_eingaben`, `admin.p_spieler`, `admin.auch` admin-app čita preko `tIn(jezikIgre, …)`. Zato ti ključevi
  moraju biti prevedeni u datoteci svakog jezika igre (fr-FR, it-IT …); u datoteci „samo admin“ (`_nur_admin`) se za prompt ne koriste.
  Format odgovora (`ID|art|Antwort|sicher|Grund`) i riječi `alias`, `neu`, `heute`, `falsch`, `sicher`, `unsicher` se **ne prevode**.
- Provjera: `npm run texte:pruefen` (u `web/`) – njemački tekst koji je ostao u kodu, nekorišteni ključevi, ključevi drugih jezika kojih nema
  u de-DE, vozila/Erfolgi iz content/ bez teksta.

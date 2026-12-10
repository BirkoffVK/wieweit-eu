# Tekstovi igre po jeziku (Sprint 37)

> **78-00l (Kresimir 10. 12. 2026: sadržaj bez builda): u repozitoriju je samo `de-DE.json`** (ovdje i u `web/texte-admin/`) – ugrađena
> rezerva igre, Workera i admina i mjesto za NOVE ključeve. Svi jezici (i njemački tekst) žive u bazi (`ui_texte`) i uređuju se u adminu
> (Übersetzung › Sučelje); igra i Worker ih čitaju preko `/daten/texte/<jezik>.json`, admin preko `admin_ui_texte`. Ostale datoteke jezika
> su u `B_App/_arhiva/kod_2026-12-10/web/texte*/` (stanje 10. 12.). Odlomci niže opisuju povijest.

> **65-00a (Kresimir 5. 12. 2026): izvor istine je baza (`ui_texte`), ove datoteke su ZRCALO** koje build piše iz baze (`scripts/texte-sync.mjs`,
> u prebuild / build:alle / admin vorbereiten). **Novi ključ** = upis u `de-DE.json` (build ga jednom prenese u bazu). **Postojeći tekst** – i
> njemački – mijenja se **samo u adminu** (Übersetzung › Sučelje); promjena u datoteci bi se pri buildu prepisala. Ključ uklonjen iz
> `de-DE.json` u bazi postaje neaktivan. Isto vrijedi za `web/texte-admin/`. Prvo punjenje: `npm run supabase:texte`.

Odluka Kresimira 25. 11. 2026: **tekst sučelja nikad izravno u kodu.** Komponenta zna samo ključ, tekst je ovdje.

- `de-DE.json` – glavni izvor (svi ključevi). Igra (`web/lib/texte.ts`) i Worker (`worker/src/texte.ts`) čitaju istu datoteku.
- **45-03k: `la-VA.json` latinski** (klasični + vatikanske kovanice; la-VA zbog oblika jezik-ZEMLJA, naziv „Latina“, znak 🏛️ – `ZNAK` u `flagge()`); datumi po jeziku preglednika.
- **45-03j (odluka Kresimira 1. 12. 2026): admin odvojen od igre.** Ključevi `admin.*` NISU u `web/texte/` nego u
  **`web/texte-admin/<jezik>.json`** – zasad samo `de-DE` (glavni izvor, s 7 ključeva KI-prompta), `en-GB`, `hr-HR`. Novi jezik admina = nova
  datoteka tamo. Igra i Worker ih ne učitavaju; admin-app registrira de-DE (`adminTexte()` u `AdminApp.tsx`) i uz jezik učitava
  `/daten/texte-admin/<jezik>.json`; admin-app ih pri buildu kopira u `/daten/texte-admin/` (stari admin je od 1. 12. 2026 u `_tmp`, pa `npm run texte:admin` više ne treba – preskače).
  `texte:pruefen` javlja ključ `admin.*` u datoteci igre i obrnuto. Ključevi KI-prompta za igru na drugom jeziku: u `texte-admin/<jezik igre>.json`.
- Kasnije `de-AT.json`, `de-CH.json` – **samo razlike** prema de-DE (ostalo se uzima iz de-DE). Ostali jezici (fr-FR, it-IT, tr-TR …) –
  potpune datoteke.
- **Stanje 1. 12. 2026 (45-03 / 45-03d):** `hr-HR.json` i `en-GB.json` potpune (bez 7 ključeva KI-prompta – za njih vrijedi de-DE);
  `en-US.json`, `en-CA.json`, `en-AU.json` samo razlike prema en-GB (`"_basis": "en-GB"`; en-AU zasad bez razlika, ali je u izborniku).
  45-03e: `sr-RS.json` potpuna (srpski LATINICOM – za Intl se koristi `sr-Latn-RS`, `intlCode()` / `intlSprache()` u lib/texte.ts i
  worker/src/texte.ts; oznaka jezika ostaje `sr-RS`); `bs-BA.json` samo razlike prema hr-HR; `de-CH.json` razlike prema de-DE (ß → ss, «…»);
  `de-AT.json` bez razlika (nazive mjeseci „Jänner“ daje preglednik).
  45-03f: `es-ES`, `fr-FR`, `pt-PT`, `pt-BR` potpune; `es-MX` ← es-ES (osnova za Latinsku Ameriku), `es-AR` ← es-MX (voseo),
  `es-CO` / `es-CL` / `es-PE` / `es-VE` ← es-MX bez razlika; `fr-CA` ← fr-FR, `fr-BE` ← fr-FR bez razlika. Lanac osnova (es-AR → es-MX → es-ES)
  podržavaju igra, Worker, admin-app i stari admin. Izbornik jezika grupiran po jeziku (`sprachGruppen()` u lib/texte.ts i worker/src/texte.ts).
  45-03g: `it-IT`, `pl-PL` (množina one / few / many / other), `tr-TR` potpune.
  45-03h: `ro-RO` (one / few / other), `nl-NL`, `cs-CZ` (one / few / many / other), `sv-SE`, `el-GR` (grčko pismo), `hu-HU`, `sq-AL` potpune;
  `sq-XK` (Kosovo) ← sq-AL bez razlika. Ukupno 33 jezika. Ruski namjerno nije dodan (odluka Kresimira 1. 12. 2026).
  45-03i: `uk-UA`, `sl-SI`, `mk-MK`, `sk-SK`, `bg-BG`, `da-DK`, `nb-NO`, `fi-FI`, `et-EE`, `lv-LV`, `lt-LT`, `is-IS`, `ga-IE`, `mt-MT` potpune;
  `sr-ME` (crnogorski, ijekavica latinicom) ← sr-RS – tehnička oznaka sr-ME (sustav prima samo xx-YY), naziv „crnogorski (Crna Gora)“, vlastita
  skupina „Crnogorski“ i kratica „CNR“ (`NAZIV` / `SKUPINA` / `KRATICA` u lib/texte.ts i worker/src/texte.ts). Ukupno 48 jezika. Jezik igre: `content/spiele.yaml → sprache` (i `zeitzone`).
- **Jezik sučelja ≠ jezik igre (44-01, odluka Kresimira 28. 11. 2026).** Igrač bira jezik sučelja (`uiSpracheSetzen`, prazno = jezik
  igre); pamti se u pregledniku (`wieweit:ui_sprache`) i u kolačiću `wieweit_ui` (Worker po njemu slaže javne stranice). **Novi jezik
  sučelja = nova datoteka ovdje, bez izmjene koda:** igra je učitava po odabiru iz `/daten/texte/<jezik>.json` (`npm run data` kopira),
  Worker je dobiva pri deployu (`vorbereiten.mjs` → `daten.json`), admin-app preko svog `vorbereiten.mjs` (`npm run build` u `admin-app/`). de-DE je ugrađen (osnova i rezerva).
  Datoteka „samo razlike“ za jezik izvan de-AT/de-CH upisuje osnovu u `"_basis": "<jezik>"`.
- **Pseudo-jezik `xx`** (samo Testmodus: Mehr → „Pseudo-Sprache [xx] an“; admin: `?sprache=xx`): svaki tekst u [zagradama], slaže se iz
  jezika igre – nema datoteke. Što je na ekranu bez zagrada, nije izvučeno (osim sadržaja iz baze: pitanja, odgovori, imena).
- Ključ: `područje.naziv` (`duell.starten`). Vrijednost je tekst ili množina `{ "one": "…", "other": "…" }` (pravila jezika zna preglednik).
- Zamjene: `{ime}` u tekstu ← `t("ključ", { ime })`; kod množine `{n}` ← `tn("ključ", broj)`.
- Tekst s elementom (podebljano, poveznica): `tx("ključ", { name: <b>…</b> })`.
- Posebne skupine: `server.<kod>` (kodovi grešaka servera `fahrt`), `fahrzeug.<id>`, `stufe.<id>`, `erfolg.<id>.name|text`,
  `erfolg_gruppe.<ključ>` (nazivi iz content/ po id-u), `worker.*` / `bahnhof.*` (javne stranice), `klient.*` (skripta u pregledniku na
  stranicama Workera), `admin.*` (admin – `web/texte-admin/<jezik>.json`, admin-app ih kopira pri buildu).
- **Prompt za KI-moderaciju uvijek na jeziku IGRE, nikad na jeziku sučelja (odluka Kresimira 29. 11. 2026):** `admin.llm_prompt_kod` (65-04a: razlog = kod s popisa), `admin.p_frage`,
  `admin.p_grenzen`, `admin.p_liste`, `admin.p_eingaben`, `admin.p_spieler`, `admin.auch` admin-app čita preko `tIn(jezikIgre, …)`. Zato ti ključevi
  moraju biti prevedeni u datoteci svakog jezika igre (fr-FR, it-IT …); u datoteci „samo admin“ (`_nur_admin`) se za prompt ne koriste.
  Format odgovora (`ID|art|Antwort|sicher|Grund`) i riječi `alias`, `neu`, `heute`, `falsch`, `sicher`, `unsicher` se **ne prevode**.
- Provjera: `npm run texte:pruefen` (u `web/`) – njemački tekst koji je ostao u kodu, nekorišteni ključevi, ključevi drugih jezika kojih nema
  u de-DE, vozila/Erfolgi iz content/ bez teksta.

# Tekstovi igre po jeziku (Sprint 37)

Odluka Kresimira 25. 11. 2026: **tekst sučelja nikad izravno u kodu.** Komponenta zna samo ključ, tekst je ovdje.

- `de-DE.json` – glavni izvor (svi ključevi). Igra (`web/lib/texte.ts`) i Worker (`worker/src/texte.ts`) čitaju istu datoteku.
- Kasnije `de-AT.json`, `de-CH.json` – **samo razlike** prema de-DE (ostalo se uzima iz de-DE). Ostali jezici (fr-FR, it-IT, tr-TR …) –
  potpune datoteke. Jezik igre: `content/spiele.yaml → sprache` (i `zeitzone`).
- Ključ: `područje.naziv` (`duell.starten`). Vrijednost je tekst ili množina `{ "one": "…", "other": "…" }` (pravila jezika zna preglednik).
- Zamjene: `{ime}` u tekstu ← `t("ključ", { ime })`; kod množine `{n}` ← `tn("ključ", broj)`.
- Tekst s elementom (podebljano, poveznica): `tx("ključ", { name: <b>…</b> })`.
- Posebne skupine: `server.<kod>` (kodovi grešaka servera `fahrt`), `fahrzeug.<id>`, `stufe.<id>`, `erfolg.<id>.name|text`,
  `erfolg_gruppe.<ključ>` (nazivi iz content/ po id-u), `worker.*` / `bahnhof.*` (javne stranice), `klient.*` (skripta u pregledniku na
  stranicama Workera), `admin.*` (admin stranica – nakon promjene `npm run texte:admin`, koji piše `admin/texte.js`).
- Provjera: `npm run texte:pruefen` (u `web/`) – njemački tekst koji je ostao u kodu, nekorišteni ključevi, ključevi drugih jezika kojih nema
  u de-DE, vozila/Erfolgi iz content/ bez teksta.

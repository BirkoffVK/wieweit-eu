# Sprint 84 – Izbor zemlje (jezik slijedi zemlju)

Složeno 12. 12. 2026 (razgovor s Kresimirom). Status: **izveden 12. 12. (i 84-04) – baza U BAZI, kod čeka build/deploy (igra → Worker → admin).** Preduvjet za onboarding (Sprint 88).

## Cilj

Igrač bira **zemlju**; igra je na **jeziku te zemlje i na njezinoj karti** – pitanja, odgovori, kolodvori i sučelje na istom jeziku.
Jezik se bira **samo u zemljama s više jezika** (Švicarska chd / chf / chi, Kanada cae / caf, kasnije Interrail linije).

## Zašto

- Od 10. 12. svaka skupina ima **samo svoj jezik** (Master 0 ukinut). Zaseban izbornik jezika sučelja (18 jezika) danas omogućuje
  mješavinu: npr. njemačka igra s hrvatskim gumbima, a pitanja, odgovori (i provjera upisa) na njemačkom.
- Dva izbora (igra + jezik sučelja) zamjenjuje jedan: zemlja (→ jezik). Onboarding (88) počinje upravo tim izborom.

## Zatečeno stanje

- Igra: `igra_fuer_geraet` (jezik uređaja → igra), `profiles.igra`, red gumba s danas otvorenim igrama na Heute (`LigaWahl.tsx`, `LigaLeiste`),
  zastavice igara u zaglavlju (`SpielFlaggen`).
- Jezik sučelja: `SprachKnopf.tsx` u zaglavlju („🇭🇷 HR ▾“) i `SprachOptionen` u Putniku; popis iz Workera `/daten/texte/index.json` (admin › Jezici u igri);
  kolačić `wieweit_ui` za Worker.
- Igra s više jezika: `igra_jezici(igra)`, `igra_jezik_za(igra, ui)` (81-01) – jezik sadržaja po sučelju igrača.
- `jezici.ui_sprache`: jezik sadržaja → jezik sučelja (de → de-DE, chf → fr-CH, cae → en-CA …).

## Koraci

### 84-01 Baza: jezik sučelja iz izbora
- Jezik sučelja = `jezici.ui_sprache` izabranog jezika sadržaja (igra s jednim jezikom: jezik igre; više jezika: izabrani).
- `profiles`: izabrana igra + izabrani jezik sadržaja (samo kod igre s više jezika); `ui_sprache` se izvodi, ne bira.
- Funkcija za prvi dolazak (`igra_fuer_geraet`) ostaje kao **prijedlog** zemlje (igrač potvrđuje).

### 84-02 Igra: izbor zemlje
- Jedan izbornik **Zemlja** (zastava + naziv zemlje na njezinu jeziku) umjesto izbornika jezika u zaglavlju.
- Zemlja s više jezika → drugi korak: jezik (npr. Deutsch / Français / Italiano). Zaglavlje: zastava; kratica jezika samo kod takve zemlje.
- `SprachKnopf` (18 jezika) i `SprachOptionen` u Putniku otpadaju. Pseudo-jezik `xx` (Testmodus) ostaje samo za testere.

### 84-03 Worker
- Kolačić `wieweit_ui` postavlja se iz izbora zemlje / jezika; stranice Workera na jeziku izabrane igre.

### 84-04 Admin
- Jezici u igri (Übersetzung): ostaju kao popis jezika sučelja koje igra smije koristiti (provjera da svaki jezik sadržaja aktivne igre ima
  sučelje s kvačicom – upozorenje ako nema). Bez novog izbornika za igrače.

### 84-05 Provjera i deploy
- Prvi dolazak (uređaj de-AT, hr-HR, en-US, fr-CH), promjena zemlje, Švicarska s tri jezika, Kanada (kad postoji karta). Build igre → Worker → Edge (ako 84-01 dira `fahrt`) → admin.

## Odluke (prije izvedbe)

| # | Pitanje | Prijedlog |
|---|---|---|
| O1 | Više zemalja isti dan (danas: red gumba s otvorenim igrama) | Ostaje; prelazak na drugu zemlju mijenja i jezik sučelja (igra je uvijek na jeziku zemlje). |
| O2 | Dijaspora (hr-, sr-, bs-DACH) | Zasad bez posebnog izbora – Hrvat u Njemačkoj bira Hrvatsku ili Njemačku. Skupine dijaspore kasnije. |
| O3 | Prvi dolazak | Prijedlog po jeziku uređaja + jedan dodir za potvrdu (bez preskakanja izbora). |
| O4 | Gdje se zemlja mijenja kasnije | Zastava u zaglavlju (kao danas jezik) i Putnik. |

## Napomena

Novi tekstovi najkraći mogući (pravilo druge sesije); postojeći tekstovi se ne mijenjaju u ovom sprintu.

## Izvedeno (12. 12. 2026, Claude Code) – odluke O1–O4 po prijedlogu

Zemlja se već bira zastavicama igara u zaglavlju (`SpielFlaggen`, igre iz „Meine Spiele“ u Putniku) i redom igara na Heute – to ostaje (O1, O4).
Promjena: **jezik sučelja više nije slobodan izbor – slijedi igru (zemlju)**.
- **84-01 baza** (`migrations/Done/20261212410000_sprint84_01_igre_sprachen.sql`, izvedeno): `igre_liste()` (igre.json i `worker_daten`)
  dobiva `sprachen` = jezici sučelja igre (`jezici.ui_sprache` redom `igra_jezici`). Stanje: CH `de-CH, fr-CH, it-CH`, ostale igre po jedan.
- **84-02 igra:** `lib/texte.ts` `spracheBereit(sprache, sprachen)` – spremljeni izbor sučelja vrijedi samo ako ga igra ima, inače jezik igre
  (izbor ostaje spremljen: povratak u Švicarsku vraća francuski); `spielSprachen()`. `Spiel.tsx` predaje `l.info.sprachen`.
  `SprachKnopf.tsx`: gumb u zaglavlju samo u zemlji s više jezika (stavke Deutsch / Français / Italiano); `<SprachKnopf feld />` u Putniku umjesto
  izbornika 18 jezika. Materinji jezik (Lernen) ostaje u Putniku pod „Weitere Spracheinstellungen“ – to je jezik s kojeg se uči, ne sučelje.
  Pseudo-jezik xx za testere ostaje (gumb u Testmodusu).
- **84-03 Worker:** `sprachpfad.ts` `kartaSprachen()`, `uiFuerKarta()`, `pfadHatKarta()`; `index.ts`: stranice s kartom u adresi (Reisen, kolodvori,
  ljuska igre) samo na jezicima te zemlje, ostale (impressum …) po kolačiću; `seiten.ts` `sprachKnopf()` samo za kartu s više jezika.
- **O2 dijaspora:** bez posebnog izbora (Hrvat u Njemačkoj bira Hrvatsku ili Njemačku). **O3 prvi dolazak:** ostaje `igra_fuer_geraet` (prijedlog po
  uređaju); potvrda jednim dodirom dolazi s onboardingom (88).
- **Provjera:** `tsc` igra i Worker bez grešaka.
- **84-04 admin (izvedeno 12. 12.):** nakon 84 kvačica „Jezici u igri“ više ne određuje jezik igre (sučelje slijedi zemlju), pa upozorenje gleda
  **prijevod**: Übersetzung › Jezici u igri pokazuje ⚠️ „Igra X: sučelje Y prevedeno samo n %“ kad je jezik sučelja aktivne igre ispod 90 %
  (jezik s osnovom vrijedi po osnovi: fr-CH → fr-FR, bs-BA → hr-HR, de-AT/de-CH → de-DE). Stanje 12. 12.: sve igre ≥ 99 % – bez upozorenja.
- **Čeka:** `web` `npm run build` → `worker` `npm run deploy`; provjera: DE igra s hr kolačićem → njemački; CH → izbor de/fr/it.

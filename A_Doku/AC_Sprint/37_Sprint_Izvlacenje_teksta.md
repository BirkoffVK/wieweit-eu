# 37 — Sprint: Izvlačenje teksta iz koda (temelj za više jezika)

> **Stanje:** izveden 25. 11. 2026 (Claude), čeka Kresimirov test i deploy – odjeljci 8 i 9.
> Napisano 25. 11. 2026 nakon odluke Kresimira: „izvlačenje je prvi sljedeći posao prije nego što radimo bilo što dalje“. Broj 37 je sljedeći po redu (odluka Kresimira 25. 11.: neizvršeni 33–36 ostaju kako jesu),
> ali se **izvršava prvi**, prije 33.
> **Izvori:** razgovor 25. 11. 2026; `IDEJA_Duell_drugi_kviz.md` odjeljak 7.5; strategija `AA_Strategija/wie-weit-projekt-sazetak.md`.
> Odjeljak 7 (otvorena pravila) prolazimo zajedno prije početka.

## 1. Cilj
Svi tekstovi koje igrač vidi izlaze iz komponenti u **datoteke s tekstovima po jeziku**. Na kraju sprinta igra izgleda i radi
**potpuno isto** kao prije – samo njemački (de-DE). Novi jezik poslije = nova datoteka s tekstovima + vlastiti popisi pitanja
i karta, bez diranja komponenti.

## 2. Odluke Kresimira (25. 11. 2026) koje ovaj sprint priprema
- Više jezika za više država i izvornih govornika: **ista mehanika, isto sučelje, drugi jezik sučelja i pitanja**.
- **Svaki jezik igra na karti svoje zemlje** (francuski – Francuska, talijanski – Italija, turski – Turska …).
- **Njemačka, Austrija i Švicarska su tri zasebna jezika** (de-DE, de-AT, de-CH): sve na njemačkom, ali svatko vidi „svoj“
  njemački i svoju kartu.
- **Igrači se grupiraju po jeziku, ne po državi** u kojoj žive; za svaki jezik posebni popisi pitanja (fer igra).
- **Freundesliga je unutar jednog jezika.** Jedan igrač smije igrati više jezika/država – ne ograničavamo.
- PWA: korisnik instalira igru s iste stranice, sa sučeljem na svom jeziku.

## 3. Što je danas u kodu (pregled 25. 11. 2026, bez izmjena)
| Gdje | Procjena | Napomena |
|---|---|---|
| `web/` komponente i `lib/` | ~600–800 tekstova | najviše `Duell.tsx`, `Ligen.tsx`, `Ansichten.tsx`, `spiel/Partie.tsx`, `lib/server.ts`, `Fahrgast.tsx` |
| `worker/` (Reisen, Bahnhof, sitemap) | ~150 | javne stranice – isti tekstovi kao igra gdje se preklapaju |
| `supabase/functions` (`fahrt`, `paddle`) | ~25 | poruke o greškama na njemačkom |
| `app/layout.tsx` | naslov, opis, Open Graph | `lang="de"`, `locale: "de_DE"` upisani ručno |
| formati | ~12 mjesta | `toLocaleString("de-DE")` i datumi upisani ručno |
| vremenska zona | 15 mjesta u kodu, 14 migracija | `Europe/Berlin` upisan ručno (promjena dana u ponoć) |
| sadržaj koji je tekst sučelja | `regeln.yaml` (vozila), `erfolge.yaml` (stupnjevi, Erfolge), `routen/texte_de.yaml` (pozdravi gradova) | |

Biblioteke za prijevode nema.

## 4. Što radimo
1. **Datoteke s tekstovima:** `B_App/web/texte/de-DE.json` (jedan zajednički izvor za igru i Worker), ključevi po području
   (`heute.*`, `fahrt.*`, `duell.*`, `ligen.*`, `fahrgast.*`, `abo.*`, `fehler.*` …). Kasnije `de-AT.json` i `de-CH.json` sadrže
   **samo razlike** prema de-DE (ostalo se uzima iz de-DE); ostali jezici su potpune datoteke.
2. **Mali modul `t()`** u `web/lib/texte.ts`: `t("duell.start")`, zamjene (`t("duell.gegen", { name })`) i množina preko
   `Intl.PluralRules` („1 Fahrschein“ / „3 Fahrscheine“). Ključevi su tipizirani – TypeScript javlja ključ koji ne postoji.
3. **Sve komponente i `lib/`** prelaze na `t()`. Tekst se ne mijenja – samo seli (prepisani tekstovi su posao Sprinta 33).
4. **Formati:** jezik i zemlja dolaze iz igre (`spiele.yaml` → npr. `sprache: de-DE`), ne upisuju se ručno; datumi i brojevi
   preko jednog pomoćnika.
5. **Server:** `fahrt` i `paddle` vraćaju **kodove** (`fehler: "nur_post"`), tekst prikazuje igra iz datoteke.
6. **Worker:** iste datoteke s tekstovima.
7. **`layout.tsx`:** naslov, opis, `lang`, `locale` iz datoteke/igre.
8. **Tekst u sadržaju:** nazivi vozila, stupnjeva i Erfolga dobivaju ključeve; tekst u datoteku jezika (vidi 7.4).
9. **Čuvar:** skripta (`npm run texte:pruefen`) traži njemački tekst koji je ostao u `.tsx`/`.ts` i ključeve iz datoteke koje
   nitko ne koristi.

## 5. Izvan sprinta
- Nijedan novi jezik, nijedan prijevod.
- Adrese (`/de/` …) se ne mijenjaju.
- Admin i editor (interni alati) ostaju kakvi jesu.
- Prelazak SQL-a (migracije, ponoćni preračun) na zonu igre – najkasnije s prvim jezikom izvan srednjoeuropske zone (vidi 7.3).
- Pitanja, odgovori i karte – već su po igri; ništa se ne dira.

## 6. Kada je gotovo
- Igra izgleda i radi isto kao prije sprinta (Kresimir testira po listi).
- `tsc` prolazi; `npm run texte:pruefen` ne nalazi njemački tekst u komponentama.
- Server šalje samo kodove grešaka.

## 7. Otvorena pravila – za razgovor prije početka
1. ✅ **Vlastiti mali modul** (odluka Kresimira 25. 11.) umjesto biblioteke (next-intl). Igra je statični export i
   uglavnom radi u pregledniku, Worker treba iste tekstove, a mali modul nema ovisnosti.
2. ✅ (25. 11.) **Oznake jezika:** de-DE, de-AT, de-CH, fr-FR, it-IT, tr-TR … (standardne oznake jezik-zemlja). Adrese (npr. `/de/`, `/at/`,
   `/ch/`, `/fr/` ili `/de-at/`) – odluka kasnije, ne u ovom sprintu.
3. ✅ **Vremenska zona prema domicilnoj državi igre** (odluka 25. 11.): polje `zeitzone` u `spiele.yaml` (de-DE, de-AT, de-CH:
   Europe/Berlin, Europe/Vienna, Europe/Zurich; tr-TR: Europe/Istanbul …), kod čita odande; popis mjesta gdje je zona upisana
   ručno (15 u kodu, 14 migracija). SQL prelazi na zonu igre najkasnije s prvim jezikom izvan srednjoeuropske zone.
4. ✅ (25. 11.) **Nazivi vozila, stupnjeva i Erfolga:** danas u `regeln.yaml` i `erfolge.yaml`, a Erfolge su i u bazi. Prijedlog: u YAML-u
   i bazi ostaje samo id, a tekst ide u datoteku jezika.
5. ✅ (25. 11.) **Regio lige** nasljeđuju jezik svoje glavne igre (de-regio-* → de-DE). Austrija i Švicarska poslije dobivaju svoje glavne
   igre, a mogu imati i svoje Regio.
6. ✅ (25. 11.) **Tekstovi u bazi:** ako neka SQL funkcija vraća njemački tekst igraču, prelazi na kod – provjeravam tijekom sprinta i
   javljam popis.

## 8. Izvedba (25. 11. 2026)

**Ukupno 1134 teksta u `web/texte/de-DE.json`** (igra ~690, Worker ~120, admin 193, sadržaj po id-u 123: vozila, stupnjevi, Erfolgi i skupine).

- `web/lib/texte.ts` – vlastiti modul: `t()`, `tn()` (množina, `Intl.PluralRules`), `tx()` (tekst s elementima), `tId()` (naziv iz sadržaja po
  id-u), `fmtZahl()`, `fmtDatum()`, `aktuelleSprache()`, `aktuelleZone()`. Jezik i zona dolaze iz aktivne igre (`liga.ts → spracheSetzen`).
- `content/spiele.yaml`: glavna igra ima `sprache: de-DE, zeitzone: Europe/Berlin`; Regio igre ih nasljeđuju (`scripts/spiele.mjs`).
  `build-data` ih upisuje u podatke igre (`npm run data` je pokrenut – podaci su osvježeni).
- Sve komponente (`app/`, `components/`, `lib/`) prešle su na ključeve; tekst je ostao isti. Formati datuma i brojeva idu preko jezika
  igre; Abo, Fahrtenbuch i Fahrgast računaju dan po zoni igre.
- **Server `fahrt`** šalje kod greške (`{ code, werte }`), igra prikazuje `server.<kod>` iz datoteke; Spitzname/Ort provjere
  (`_shared/fahrgast.ts`) i Paddle (`_shared/paddle.ts`) također. Poruke iz baze (`error.message`) i dalje stižu kao tekst.
- **Worker** (`worker/src/texte.ts`) čita isti `de-DE.json` (izravan import); `seiten.ts`, `bahnhof.ts`, `index.ts` i skripta u
  pregledniku (`klient.ts`, tekstovi preko `cfg.tx`) bez njemačkog teksta u kodu.
- `layout.tsx`: naslov, opis, `lang`, Open Graph `locale` iz datoteke/jezika.
- Čuvar `npm run texte:pruefen` (`web/scripts/texte-pruefen.mjs`): trenutno „Sve u redu“. Pravila u `web/texte/README.md` i `B_App/CLAUDE.md`.
- `tsc` prolazi za `web/` i `worker/`. Deno provjera funkcija nije pokrenuta (nema `deno` na računalu) – izmjene su pregledane ručno.
- Kopije prije izmjena: `B_App/_tmp/sprint37-vorher-2026-11-25/`.

**Svjesno ostavljeno (za odluku / kasnije):**
1. **Poruke iz SQL funkcija (53 za igrača)** – nisu dirane; popis i prijedlog u `37a_Tekstovi_iz_baze_i_zona.md`.
2. **Nazivi vozila, stupnjeva i Erfolga** – igra ih uzima iz datoteke jezika po id-u; u `regeln.yaml`, `erfolge.yaml` i bazi njemački
   nazivi zasad ostaju kao rezerva (brisanje traži migraciju – zajedno s točkom 1). Značke (Abzeichen) drugih igrača dolaze iz baze bez
   id-a, pa još pokazuju naziv iz baze.
3. **Promjena dana u bazi** i dalje po Europe/Berlin (14 migracija) – vidi 37a, odluka 7.3.
4. **Admin – preveden (dopuna 25. 11., „prevedi i admin“):** 193 teksta `admin.*` u istom `de-DE.json`; admin (statičan, bez builda) ih
   dobiva iz generiranog `admin/texte.js` (`npm run texte:admin`; `texte:pruefen` javlja ako je zastario). HTML: `data-t`, JS: `T()`.
   Upute za LLM (LLM-Hilfe) su tekst `admin.llm_prompt` – riječi formata (alias/neu/falsch/sicher, `ID|art|…`) ne prevoditi.
   **Editor** (lokalni alat, nikad online) nije preveden.
5. **Testmodus** (planovi dana, `lib/dreieck.ts`) i interne bilješke prepoznavanja (`lib/erkennen.ts`, dijeli se sa serverom) ostaju njemački.
6. Popis promjena `AENDERUNGEN` (ne prikazuje se do objave) označen `texte:ignore`.

## 9. Što testirati (Kresimir)

Igra mora izgledati i raditi **isto kao prije**. Posebno pogledati:
1. **Deploy:** funkcije `fahrt` i `paddle` (kodovi grešaka) – napravljeno 25. 11. Worker se **ne objavljuje** (objava Workera = igra online,
   posao prije objave); Reisen/Bahnhöfe se testiraju lokalno (`npm run dev` u `worker/`). U `web/` je već pokrenut `npm run data`.
2. **Heute/vožnja:** početni zaslon (Tagesdreieck, „Abfahrt in …“, Info ⓘ), pitanje, „Meinst du …?“, Signalstörung, „Ziel erreicht!“,
   štoperica „30 s“, legenda vozila (naziv vozila u oblačiću i za čitač zaslona).
3. **Tagesbilanz:** rezultat, „x Felder erobert“ (1 Feld / više Felder), dijeljenje (tekst u međuspremniku), Fahrtenbuch s odgovorima,
   „Deine Karte: … Deutschlands erobert (n Tage)“.
4. **Množina:** Navi (dran u 1 Duell / 2 Duellen – čitač zaslona), Freundesliga „1 Mitglied / 2 Mitglieder“, Konto „1 Fahrt gilt / 2 Fahrten
   gelten“, brisanje podataka „Deine Freundesliga geht / Deine 2 Freundesligen gehen“.
5. **Duell:** popis i statusi („noch 3 Std.“, „Runde 2 von 5“), traženje protivnika, pitanje, rezultat, Revanche, dijeljenje, teme rundi.
6. **Fahrgast:** Bahnpunkte i stupanj, Erfolge (nazivi, opisi, skupine), Fahrtenbuch kalendar (mjesec i kratice dana), statistika, Heimat,
   Konto & Abo dijalog, brisanje (samo do pitanja).
7. **Greške servera:** npr. Spitzname koji je zauzet ili prekratak – poruka mora biti njemačka rečenica, ne kod.
8. **Reisen i Bahnhöfe (Worker):** stranica dana, pregled, arhiv, popis kolodvora i jedan kolodvor; okvir „Deine Fahrt“ (ako si vozio).
9. `npm run texte:pruefen` u `web/` → „Sve u redu“.
10. **Admin** (lokalno `python -m http.server 8090` u `admin/`, zatim objava kao i prije – mapa sada ima i `texte.js`): prijava, red za
    pregled (paketi, gumbi, alias, zurück), LLM-Hilfe (kopirani prompt mora biti isti kao prije), Statistik i Sponsoren (tablice, CSV, Bericht/PDF).

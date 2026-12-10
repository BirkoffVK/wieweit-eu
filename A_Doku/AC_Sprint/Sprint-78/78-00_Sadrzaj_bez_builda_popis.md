# 78-00 – Sadržaj bez builda: popis svega što build danas pakira

Složeno 10. 12. 2026 (Claude, samo čitanje koda, datoteka i baze, ništa nije mijenjano). Status: **popis i prijedlog za pregled.**
Preduvjet: Sprint 77 deployan (stanje koda = 77-07/08/09, šifre igre `IG00x-K-XX-L-xx`).

**Odluka Kresimira (10. 12. 2026):** „Sav sadržaj mora biti u bazi. Build služi samo za promjene koda – nijedna promjena sadržaja bilo gdje
ne smije tražiti novi build. Idemo se riješiti datoteka.“ Veličina podataka nije problem. Slike sadržaja → Supabase Storage; izgled aplikacije
(ikone sučelja, font, CSS) je kod.

## Kako build danas radi (sažetak)

| Korak | Što radi | Sadržaj koji se pritom „zamrzne“ |
|---|---|---|
| `web` prebuild → `scripts/texte-sync.mjs` | novi ključevi iz `texte/de-DE.json` → baza; **cijela baza `ui_texte` → `web/texte/*.json`, `web/texte-admin/*.json`, `data/ui-sprachen-menue.json`** | tekstovi sučelja igre i admina, izbornik jezika |
| `web` prebuild → `scripts/build-data.mjs` | RPC `spiel_daten_lesen` (igre, mreža, tekstovi kolodvora, pravila, grupe) + `data/karte_<karta>.json` + `data/orte_klein.json` → računa polja (`felder.mjs`) → piše `data/spiel.json`, `data/karte.json` (**ugrađeno u JS igre**), `data/spiele/<igra>.json`, `public/daten/<igra>.json`, `public/daten/karte_<igra>.json`, `public/daten/orte/<igra>_<jezik>.json`, `public/daten/texte/*.json` | igre, pravila, mreža, polja, obris karte, manja mjesta, tekstovi i nazivi kolodvora, tekstovi sučelja |
| `next build` | `public/` → `out/` (assets Workera) | sve iz `public/` (i 51 MB nekorištenih slika kolodvora) |
| `web` `npm run supabase:sync` + `supabase functions deploy` | `data/spiele/*.json` → `supabase/functions/_shared/spieldaten.ts` (mreža + površine polja ugrađene u Edge) | mreža i polja u Edgeu |
| `worker` `scripts/vorbereiten.mjs` (dio `npm run deploy`) | `web/data/*` + `web/public/daten/orte` + `web/texte/*` → `worker/src/daten.json` (3,1 MB, ugrađeno u Worker) | igre, kolodvori, slike/činjenice, obrisi, tekstovi 48 jezika, izbornik |
| `admin-app` prebuild → `scripts/vorbereiten.mjs` | `texte-sync` + kopije `web/texte*` → `admin-app/public/daten/`; `RutenKarte.tsx` statično uvozi `@web/data/karte_{de,hr,gb}.json` | tekstovi, obrisi karata |

Već **bez builda** rade (čitaju bazu u radu): dani/raspored, pitanja vožnje i duela, Lernen (`lern_version` + predmemorija na uređaju – **uzor za sve ostalo**),
tekstovi Erfolga (`erfolge_oeffentlich`, `erfolg_text`), sponzori i logotipi (`sponsoren` RPC, Storage `partner`), slike kolodvora (Storage `bahnhof`),
moderacija odgovora, statistike, Reisen-stranice dana (Worker → `reisen_*`), u Edgeu igre/karte/zone (`igrenLaden`) i pravila (`regelnLaden`, 60 s).

---

## 1. Tablica sadržaja koji build pakira

Kratice: **B** = baza, **D** = datoteka u repozitoriju, **I** = izračun pri buildu. „Čitanje u radu“: **W** = Worker poslužuje `/daten/…` iz RPC-a
s Cache API-jem (ključ = verzija sadržaja, vidi 78-00b), **E** = Edge čita bazu s predmemorijom 60 s (kao `regelnLaden`), **S** = javni Storage URL.

| # | Stavka | Izvor danas | Gdje završi | Tko čita (kod) | Veličina | Prijedlog: kamo | Čitanje u radu | Posljedica danas (što traži build) |
|---|---|---|---|---|---|---|---|---|
| 1 | **Popis igara i postavke igre** (naziv, kurz, karta, jezik, prvi_dan_nr, zona, putanja, einstieg, domain) | B `igre`, `karte`, `jezici` (RPC `spiel_daten_lesen`) | igra: `data/spiel.json` (ugrađeno, `spiele`), `public/daten/<igra>.json`; Worker: `daten.spiele`, `daten.domain` | `web/lib/liga.ts` (`LIGEN`, `HAUPT`), `app/page.tsx`, `components/Fahrgast.tsx`; `worker/src/sprachpfad.ts`, `seiten.ts`, `bahnhof.ts`, `index.ts` | ~1 KB, 4 igre (3 aktivne) | ostaje u `igre`/`karte`/`jezici` | W `/daten/igre.json` ← novi RPC `igre_javno()` (samo aktivne; testeri i neaktivne) | nova / ugašena igra, naziv, redoslijed → build igre + deploy Workera |
| 2 | **Pravila igre** (sekunde po pitanju, čitanje, km za grešku, cilj km, vozila s pragovima i emojijem, raketa, radar, rijetkost, pitanja po danu) | B `spiel_regeln` | igra: `spiel.json.regeln`; Worker: `daten.fahrzeuge`, `daten.jackpot` | `components/spiel/Partie.tsx`, `Antworten.tsx`, `Tagesbilanz.tsx`, `Teile.tsx`, `Ansichten.tsx`, `LigaExtras.tsx`, `Statistik.tsx` (konstanta na razini modula!), `Fahrtenbuch.tsx`; `worker/src/seiten.ts` | ~1 KB × 4 igre | ostaje `spiel_regeln` | u `/daten/igra/<kod>.json` (W) | **nesklad:** Edge boduje po novim pravilima odmah (60 s), igra mjeri vrijeme / prikazuje radar i vozila po starima do builda |
| 3 | **Mreža karte** (kolodvori: id, naziv, tip, projicirani x/y; veze s km) | B `netz_orte`, `netz_kanten` + I (projekcija) | igra: `spiel.json.netz`, `public/daten/<igra>.json`; Edge: `_shared/spieldaten.ts`; Worker: `stationen`, `orte`, `kanten`, `kantenSpiel` | `web/lib/liga.ts` → cijela igra (`ST`, `D.netz`), `components/lernen/konstanten.ts` (`ORT_NAME` iz `HAUPT`); `supabase/functions/fahrt/index.ts` (`ALLE_SPIELDATEN`, `NETZ_ORTE`), `testdaten.ts`; Worker `bahnhof.ts`, `seiten.ts` | 255 kolodvora, 350 veza; ~10 KB/igra; Edge 28,5 KB | izvor ostaje `netz_*`; projekcija → nova tablica **`karta_geometrie`** (vidi 4) | igra W; Edge E; Worker iz RPC-a s cacheom | novi / preimenovan kolodvor, nova veza → build igre + `supabase:sync` + **deploy Edgea** + deploy Workera (tri deploya) |
| 4 | **Polja (Voronoi) i površine km²**, ukupna površina karte | I `web/scripts/felder.mjs` iz mreže (3) + obrisa (5) | igra: `spiel.json.felder`, `deutschland_km2`; Edge: `spieldaten.ts` (`felder.a`); Worker: površina u `orte.s` | `web/lib/felder.ts`, `liga.ts` (`FM`, `DE_KM2`); Edge `fahrt/index.ts` (`feldMap`, bodovanje) | ~15 KB/igra (DE 81 polje) | **`karta_geometrie`** (karta, verzija, `netz_xy`, `felder`, `flaeche_km2`, `klein`, izračunato) – računa **Edge radnja `karta_objavi`** (Voronoi iz `felder.mjs` premjestiti u `web/lib/` → kopija u Edge) na gumb „Objavi mrežu“ u adminu | igra W; Edge E | svaka promjena mreže → isto kao 3; bez builda polja ostaju stara (krivo bodovanje novog kolodvora) |
| 5 | **Obris karte** (zemlja, susjedi, jezera, projekcija `proj`) | D `web/data/karte_de.json` (145 KB), `karte_hr.json` (73 KB), `karte_gb.json` (94 KB) – Natural Earth, `web/scripts/karte_ne.py` | igra: `data/karte.json` (ugrađeno), `public/daten/karte_<igra>.json`; Worker: `laender`, `seen`, `box`, `karten` (146 KB); admin: statični uvoz | `web/lib/liga.ts`, `components/Karte.tsx`; Worker `seiten.ts` (SVG karte), `bahnhof.ts`; `admin-app/components/RutenKarte.tsx` (`KARTEN = {de, hr, gb}`) | 3 karte, 312 KB | **`karte.obris jsonb`** (upload JSON-a iz alata u adminu › Karte; alat `karte_ne.py` ostaje za izradu) | igra W (`/daten/karta/<KOD>.json`); Worker RPC; admin `admin_karta(kod)` | **nova karta = datoteka + izmjena koda** (admin `KARTEN`, Worker `BAHNHOF_BASIS`, `app/<karta>/page.tsx`) + build svega |
| 6 | **Manja mjesta (putokaz uz trasu)** | D `web/data/orte_klein.json` (GeoNames; 2.267: DE 1.959, AT 113, CH 195 – **HR i GB nemaju ništa**) + I (projekcija, prag 15.000 st.) | igra: `spiel.json.klein` (~40 KB DE) | `components/spiel/Partie.tsx` (`kleinAufPfad`) | 147 KB izvor | nova tablica **`mjesta_klein`** (land, naziv, lat, lon, stanovnici); projicirano u `karta_geometrie.klein` | u `/daten/igra/<kod>.json` (W) | dopuna (npr. HR/GB) = datoteka + build |
| 7 | **Tekstovi kolodvora na jeziku karte** (pozdrav + rečenica) | B `netz_texte` | igra: `spiel.json.texte`; Worker: `orte.tx/g`, `stationen.tx/g` | `components/spiel/Teile.tsx`, `lernen/LernAnkunft.tsx` (`HAUPT.D.texte`); Worker `bahnhof.ts`, `orteSprache.ts` | 765 redaka (sve), ~13 KB/igra | ostaje `netz_texte` | igra W; Worker RPC | ispravak rečenice u adminu Netz → build + deploy Workera |
| 8 | **Nazivi (egzonimi) i rečenice kolodvora po jeziku igrača** | B `netz_texte` (`texte_i18n`) | igra: `public/daten/orte/<igra>_<jezik>.json` (6 datoteka, 64 KB); Worker: `daten.orteSprachen` (51 KB) | `web/lib/liga.ts` (`ortsSpracheLaden`); `worker/src/orteSprache.ts` | 6 kombinacija igra×jezik | ostaje `netz_texte` | W `/daten/orte/<igra>_<jezik>.json` (ista adresa kao danas) ← RPC `orte_sprache(igra, jezik)` | novi prijevod naziva / rečenice (Übersetzung › Batch) vidljiv tek nakon builda; novi jezik igrača bez datoteke = izvorni nazivi |
| 9 | **Grupa Kataloga → područje** (statistika, duel-profil) | B `katalog_gruppen` (168) | igra: `spiel.json.katalog_gruppen` | `components/DuellProfil.tsx` (`HAUPT.D.katalog_gruppen`), statistika | <1 KB | ostaje | u `/daten/igra/<kod>.json` (W) | nova grupa / područje → build |
| 10 | **Podaci kolodvora za stranice Workera** (savezna zemlja, lat/lon, Wikipedia, Q-broj, stanovnici + datum, visina, odobrena slika s autorom i licencom) | B `netz_orte` (+ Storage `bahnhof`) | `data/spiele/<igra>.json.orte_info` → Worker `daten.orte`, `daten.medien` (35 KB, 81 slika) | `worker/src/bahnhof.ts`, `seiten.ts` | 255 kolodvora | ostaje `netz_orte` | Worker RPC `worker_orte(karta)` s cacheom | odobrena nova slika, ispravak stanovnika, Wikipedia → build igre + deploy Workera |
| 11 | **Tekstovi sučelja igre** (49 jezika) | B `ui_texte` (bereich `spiel`, 50.936) → `texte-sync` | igra: `web/texte/*.json` (3,0 MB, 50 datoteka, u gitu) → `public/daten/texte/*.json` (2,9 MB); **de-DE ugrađen u JS** (`lib/texte.ts`); Worker: `daten.texte` (**2,47 MB od 3,1 MB**) + de-DE uvoz (`worker/src/texte.ts`); admin: `admin-app/public/daten/texte/` | `web/lib/texte.ts`, `components/SprachKnopf.tsx`; `worker/src/texte.ts`; admin preko `@web/lib/texte` | 49 jezika, ~60 KB/jezik | ostaje `ui_texte`; novi javni RPC **`ui_texte_sprache(p_sprache)`** (samo `spiel`, aktivni, bez zastarjelih) – `ui_texte_export` danas nije za anon (ispravno) | igra W `/daten/texte/<jezik>.json` (ista adresa); **i de-DE se učitava iz baze** (ugrađeni de-DE ostaje samo rezerva za ključ) ; Worker RPC s cacheom po jeziku | svaka izmjena teksta / prijevoda u Übersetzungu → build igre + deploy Workera + build admina |
| 12 | **Izbornik jezika** (koji jezici se nude igraču) | B `ui_sprachen.im_menue` | `web/data/ui-sprachen-menue.json` → `public/daten/texte/index.json`, `alle.json`; Worker `daten.menue` | `components/SprachKnopf.tsx`; Worker `texte.ts`/`seiten.ts` | 49 jezika, 8 u izborniku | ostaje | W `/daten/texte/index.json` ← RPC `ui_sprachen_menue()` | kvačica „Jezici u igri“ → build + deploy Workera |
| 13 | **Tekstovi admina** (de, en, hr) | B `ui_texte` (bereich `admin`, 5.025) | `web/texte-admin/*.json` → `admin-app/public/daten/texte-admin/`; de-DE ugrađen u admin (`app/layout.tsx`, `AdminApp.tsx`) | `admin-app/components/Shell.tsx`, `AdminApp.tsx` | 3 jezika, 320 KB | ostaje | admin (prijavljen) RPC `admin_ui_texte(p_sprache)` pri otvaranju | izmjena teksta admina → build + deploy admina |
| 14 | **Mjesta za zavičaj (Heimat)** – pošt. brojevi i mjesta DE/AT/CH + pokrajine | D (generirano `tools/orte_plz.py`, GeoNames CC BY): `web/public/orte/{de,at,ch}.json` (944 KB), Edge `_shared/orte.ts` (678 KB), `web/lib/regionen.ts` (`REGIONEN`, `LAENDER`) | igra (`public/orte/`), Edge (ugrađeno), admin (`regionen.ts`) | `components/Fahrgast.tsx` (pretraga), `supabase/functions/_shared/fahrgast.ts` (`ortPruefen`), `admin-app/components/Spieler.tsx` | 32.726 mjesta (DE 14.576, AT 14.185, CH 3.965), 51 pokrajina | nove tablice **`heimat_orte`** (land, region, ort, plz[]) i **`heimat_regionen`** (nazivi i dalje kroz `ui_texte` `region.*`/`land.*`) | igra W `/daten/heimat/<LAND>.json` (ista logika pretrage); Edge upit `heimat_orte` (indeks) | **HR i GB igrači danas ne mogu izabrati zavičaj**; nova zemlja = python + build + deploy Edgea |
| 15 | **Rezervirani i zabranjeni nadimci** | D u kodu: `supabase/functions/_shared/fahrgast.ts` (`RESERVIERT`, `SPERRE_IRGENDWO`, `SPERRE_ANFANG`) | Edge | `fahrgast.ts` (`spitznamePruefen`) | ~40 riječi | nova tablica **`spitzname_sperre`** (riječ, vrsta) + admin › Igrači | E | dopuna popisa = deploy Edgea |
| 16 | **Ikone Erfolga** (43 + `geheim`) | D `web/public/erfolge/*.webp` (380 KB); naziv ikone u B `erfolg_familien.ikona` | igra i Worker (`out/erfolge/`) | `components/Erfolge.tsx` (`Abzeichen`); `worker/src/erfolge.ts` (slika i og:image) | 44 slike | **Storage, bucket `erfolge`** (upload u adminu › Erfolge); `erfolg_familien.ikona` = naziv u bucketu | S | novi Erfolg s novom ikonom = slika u repozitorij + build |
| 17 | **Slike vozila** (8) | D `web/public/fahrzeuge/*.webp` (64 KB); popis u kodu `components/FahrzeugBild.tsx` (`BILDER`); vozila sama su u `spiel_regeln` | igra, Worker (`klient.ts`: `/fahrzeuge/<id>.webp`) | `FahrzeugBild.tsx`, `worker/src/klient.ts` | 8 slika | **Storage, bucket `fahrzeuge`** (`<id>.webp`; upload u adminu › Pravila › vozila); bez slike → emoji iz pravila | S | novo / preimenovano vozilo u pravilima nema sliku bez builda (i bez izmjene `BILDER`) |
| 18 | **Logo sponzora – rezerva** | Storage `partner` ✅ (4 loga); rezerva D `web/public/sponsoren/test-musterfirma.svg` + `content/sponsoren.yaml` + `scripts/supabase-sponsoren.mjs` | igra | `web/lib/sponsoren.ts` (`logoUrl` → `/sponsoren/…` ako nema `logo_url`) | 1 slika | samo Storage; ukloniti rezervu | S | ništa (samo stari testni zakup) |
| 19 | **Slike kolodvora – stara kopija** | Storage `bahnhof` ✅ (81, DE); **D `web/public/bahnhof/` 252 slike, 51 MB, u gitu** | **`web/out/bahnhof/` – deploya se uz svaku objavu, nitko ga ne čita** | – (Worker uzima Storage URL) | 51 MB | samo Storage | S | nepotrebno 51 MB u svakom deployu i u gitu |
| 20 | **Verzija sadržaja / ključ cachea Workera** | I (`Date.now()` pri `vorbereiten.mjs`) | Worker `daten.version` | `worker/src/index.ts` (ključ cachea), `seiten.ts` (`?v=`) | – | nova tablica **`inhalt_verzija`** (područje, verzija) s okidačima na tablicama sadržaja; deploy-oznaka ostaje samo za `stil.css`/`fahrt.js` | Worker čita verziju (memorija 60 s) | stranice Workera osvježe se tek novim deployem (ili kad istekne sat cachea) |

**Kod koji nabraja sadržaj** (nije podatak, ali zbog njega nova karta traži izmjenu koda – treba ga pretvoriti u čitanje iz baze):
`worker/src/sprachpfad.ts` (`BAHNHOF_BASIS = {de: "/de/bahnhof/", hr: "/hr/kolodvor/", gb: "/gb/station/"}`, `BAHNHOF_PFAD` regex) → stupac **`karte.bahnhof_pfad`**;
`web/app/de|hr|gb/page.tsx` (po stranica za svaku kartu) → Worker poslužuje istu ljusku igre za svaku putanju karte iz baze;
`admin-app/components/RutenKarte.tsx` (`KARTEN`); `web/lib/regionen.ts` (`LAENDER` = DE/AT/CH); `components/FahrzeugBild.tsx` (`BILDER`).

---

## 2. Što je kod i ostaje u buildu (granica)

| Ostaje u buildu | Zašto |
|---|---|
| Sav TS/TSX/CSS: `web/`, `admin-app/`, `worker/src/*.ts`, `supabase/functions/` (uklj. kopije `_shared/lib/*` iz `web/lib/` – `supabase:sync` dio za lib ostaje) | kod |
| `web/app/globals.css`, `kopf.css`; Worker `cssVars`/`kopfCss` (iz `vorbereiten.mjs`), `stil.ts` | izgled |
| `web/public/fonts/` (Poppins), `icon-*.png`, `apple-touch-icon.png`, `app/icon.svg`, `og.png`, `manifest.webmanifest`, `wieweit-logo.svg`, `dabrory-*.svg`, `anmelden/google-g.png` | marka i ikone aplikacije |
| `web/public/ikonen/*.webp` (stufe, bahnpunkte, fahrschein, abo, fenster_* …), `web/public/erfolge/rand/1–8.webp`, `erfolge/geheim.webp` | ikone sučelja (okvir razine, zamjena za tajnu) |
| `web/public/klang/*.mp3` (18) | zvukovi sučelja; zvuk vozila po id-u – novo vozilo bez zvuka dobiva zadani (dovoljno) |
| `web/texte/de-DE.json`, `web/texte-admin/de-DE.json` | **popis ključeva** (novi ključ = kod) i rezerva; tekst sam po sebi čita se iz baze. `texte-sync` korak „novi ključevi → baza“ ostaje u buildu |
| Pravila prepoznavanja odgovora `web/lib/erkennen/*.ts` (završetci, jat, …) | algoritam po jeziku (kod); odluke o pojedinim odgovorima već su u `answer_rules` |
| `lib/fahrt.ts` (`RECHEN_VERSION`, bodovanje), `lib/felder.ts`, `lib/netz.ts`, `lib/trassen.ts` | logika |
| Lernen konstante (`lib/lernen.ts` intervali, `lib/zahlen.ts` linija „Brojevi“ i riječi brojeva) | Lernen se ne dira (Kresimir 9. 12.); kasnije može u bazu |
| `components/Erfolge.tsx` `GRUPPEN` (7 skupina) | struktura stranice; nova skupina = nova funkcionalnost |
| `web/scripts/karte_ne.py`, `karte_land.py`, `tools/orte_plz.py`, `tools/klang_erzeugen.py`, Blender-skripte | **alati za izradu** podataka (rezultat se uploada u admin), ne pokreću se pri buildu |

Siva zona – odluka (O-5 niže): `lib/abo.ts` `ABO_PREISE = {monat: "3,99 €", jahr: "29,99 €"}` – prikaz cijene je sadržaj (cijena živi u Paddleu).

---

## 3. Datoteke koje se mogu ukloniti iz repozitorija (u `_arhiva/`, ništa se ne briše)

**Odmah (već zastarjelo, nitko ne čita):**

| Datoteka / mapa | Veličina | Napomena |
|---|---|---|
| `web/public/bahnhof/` | 51 MB, 252 slike | slike su u Storageu `bahnhof` od 64-04a; danas se deploya u `out/` bez svrhe |
| `web/data/supabase-duell.json` | **98 MB, u gitu** | pregled `supabase:duell -- --trocken` |
| `web/data/supabase-erfolge.json`, `supabase-sponsoren.json` | 50 KB | pregledi `--trocken` |
| `content/spiele.yaml`, `content/sponsoren.yaml`, `content/erfolge.yaml` | – | igre, sponzori, Erfolgi u bazi i adminu; čitaju ih samo skripte prvog punjenja |
| `content/katalog/` (e01, e02) | 22 MB, 1.672 datoteke | izvor-istine: ⚠️ zastarjelo; build ne čita |
| `content/routen/` (`orte_/netz_ hr, gb`, `texte_neu`) | 200 KB | prvo punjenje HR/GB obavljeno; mreža se uređuje u adminu Netz |
| `B_App/editor/` | – | stari YAML editor (najavljeno za `_arhiva` u 71-05) |
| `web/scripts/katalog.mjs`, `pruefen.mjs`, `texte-admin.mjs`, `lernen.mjs`, `spiele.mjs` (osim `envLokal`) | – | YAML / stari statični admin / lokalna rezerva Lernena |
| `web/scripts/supabase-{duell,erfolge,sponsoren,netz,bahnhof,lernen}.mjs` | – | prvo punjenje; sve to sada radi admin (provjeriti za `supabase-netz` nakon 78-00e/f) |
| `web/public/sponsoren/` + rezerva u `lib/sponsoren.ts` | 12 KB | logotipi samo u Storageu `partner` |

**Nakon prelaska (78-00a…l):**

| Datoteka / mapa | Zamjena |
|---|---|
| `web/data/spiel.json`, `spiel-voll.json`, `karte.json`, `spiele/`, `baza-stand.json` (generirano) | `/daten/igra/<kod>.json` iz Workera |
| `web/data/karte_{de,hr,gb}.json` | `karte.obris` |
| `web/data/orte_klein.json` | `mjesta_klein` |
| `web/data/ui-sprachen-menue.json` | RPC `ui_sprachen_menue()` |
| `web/public/daten/` (generirano) | Worker `/daten/*` |
| `web/public/orte/{de,at,ch}.json` | `heimat_orte` |
| `web/public/erfolge/*.webp` (osim `rand/`, `geheim`), `web/public/fahrzeuge/` | Storage `erfolge`, `fahrzeuge` |
| `web/texte/*.json` i `web/texte-admin/*.json` **osim `de-DE.json`** (52 datoteke, 3,3 MB zrcala) | RPC iz baze |
| `web/scripts/build-data.mjs`, `felder.mjs` (Voronoi → `web/lib/`) | Edge `karta_objavi` |
| `worker/src/daten.json` (3,1 MB) | ostaje samo CSS (ili `stil` dobiva CSS izravno) |
| `supabase/functions/_shared/spieldaten.ts`, `_shared/orte.ts` (678 KB) | `karta_geometrie`, `heimat_orte` |
| `web/lib/regionen.ts` `REGIONEN` | `heimat_regionen` |
| `admin-app/public/daten/` (generirano) | RPC |

Izvan opsega builda (radne datoteke alata, ne pakiraju se): `content/duell-master/` (130 MB), `content/translate/` (201 MB), `content/klassifikation/`,
`content/source-liste/`, `content/lernen/` – posebna odluka (77-01 drži duel ed_01 izvan baze u datotekama).

---

## 4. Rizici i odluke

| # | Tema | Rizik | Prijedlog |
|---|---|---|---|
| R1 | **Brzina prvog učitavanja** | danas je glavna igra (spiel.json 82 KB + obris 145 KB) ugrađena u JS → karta se crta bez dodatnog zahtjeva. Nakon prelaska +1 zahtjev (~230 KB, ~60 KB gzip) prije prvog prikaza | Worker u HTML putanje karte (`/de/`, `/hr/` …) upisuje `<link rel="preload">` za `/daten/igra/<kod>.json?v=` (HTMLRewriter); podaci igre na uređaju (`localStorage`/IndexedDB po verziji – kao Lernen) → ponovni posjet bez čekanja; JS paket postaje manji za ~230 KB |
| R2 | **Učitavanje prije iscrtavanja** | kod čita `HAUPT` na razini modula (`Statistik.tsx` `FAHRZEUGE`, `lernen/konstanten.ts` `ORT_NAME`, `DuellProfil.tsx`, `app/page.tsx` `LIGEN`) – bez ugrađenih podataka to puca | jedan „ulaz“ (`Spiel.tsx`) čeka podatke igre, sve konstante → funkcije pri iscrtavanju (pravilo već stoji u `liga.ts`). Najveći dio posla; Lernen dira samo `ORT_NAME` |
| R3 | **Rad bez veze** | aplikacija nema service worker; bez veze ionako nema dana ni pitanja. Rizik je samo prazna karta pri prvom otvaranju bez mreže | kopija na uređaju (R1) pokriva ponovni posjet; prvi posjet bez veze ostaje nemoguć (kao danas za pitanja) |
| R4 | **SEO stranice Workera** | stranice kolodvora/Erfolga dosad iz memorije (daten.json); iz baze → sporiji odgovor kad cache promaši, tražilice mogu udarati bazu | Cache API s ključem `verzija sadržaja` + jezik + putanja, `s-maxage` dan; podaci po karti u memoriji izolata 60 s; sitemap iz baze, isto kešan. Rezultat za tražilicu isti HTML |
| R5 | **Predmemorija – kada se osvježava** | promjena u adminu mora biti vidljiva brzo, a baza ne smije dobivati zahtjev po igraču | `inhalt_verzija` (okidači na `netz_*`, `netz_texte`, `ui_texte`, `ui_sprachen`, `igre`, `karte`, `spiel_regeln`, `katalog_gruppen`, `karta_geometrie`, `heimat_*`) + gumb „Objavi odmah“; Worker provjerava verziju najviše jednom u 60 s; igra pri otvaranju i povratku u karticu (kao `lib/version.ts` za kod). **Kašnjenje ≤ 1 min.** Datoteke s `?v=` su nepromjenjive (dugi cache) |
| R6 | **Dosljednost usred dana** | promjena mreže / pravila dok traje dan: igra i Edge moraju računati istom mrežom i poljima | `karta_geometrie` ima verziju; ruta dana nosi popis kolodvora (Sprint 77) – brisanje kolodvora koji je u današnjoj ruti admin odbija; Edge i igra čitaju istu verziju; vožnja pamti rezultat (77-06) |
| R7 | **Sigurnost – što smije anonimni igrač** | javni RPC ne smije otkriti više nego danas | smije: aktivne igre i karte, mrežu, polja, obris, tekstove kolodvora, **odobrene** slike (`bild_freigabe`), tekstove sučelja bereich `spiel`, pravila, zavičaj-mjesta. **Ne smije:** popise točnih odgovora / `answer_rules`, neaktivne igre (samo testeri), tekstove admina, zakupe sponzora s cijenama/TKP, neodobrene slike, zastarjele ključeve. Sve kao `SECURITY DEFINER` s izričitim stupcima; Storage: javno čitanje, upis samo admin (kao `partner`) |
| R8 | **Edge bez ugrađene mreže** | hladni start Edgea + upit mreže/polja | isto kao `igrenLaden`/`regelnLaden` (60 s, stara vrijednost ako baza ne odgovara); ~25 KB po karti |
| R9 | **Licence** | GeoNames (CC BY 4.0), Natural Earth (javno), slike kolodvora (autor/licenca) | atribucija ostaje u stranici (Impressum / stranica kolodvora) – podatak licence u bazi uz izvor |

**Odluke za Kresimira:**
- **O-1:** Obris karte u stupac `karte.obris` (prijedlog) ili kao datoteka u Storage bucketu `karte`? (Prijedlog: baza – jedan izvor, admin već čita `karte`.)
- **O-2:** Polja računa Edge na gumb „Objavi mrežu“ (prijedlog) ili automatski pri svakoj promjeni mreže?
- **O-3:** Worker kao posrednik za `/daten/*` (prijedlog: iste adrese kao danas, cache, baza zaštićena) ili igra izravno zove RPC?
- **O-4:** Nazivi bucketa: `erfolge`, `fahrzeuge` (prijedlog, kao `bahnhof`/`partner`) ili jedan `inhalt` s mapama?
- **O-5:** Prikaz cijene Aboa (`ABO_PREISE`) u bazu (npr. `sponsor_konfig`-slično `app_konfig`) ili iz Paddlea?
- **O-6:** Zavičaj za HR i GB: puniti `heimat_orte` iz GeoNamesa uz prelazak (78-00k) ili kasnije?

---

## 5. Prijedlog podsprintova 78-00a …

Redoslijed: od najmanjeg rizika prema najvećem; svaki se može deployati zasebno (stari put radi dok novi ne preuzme). SQL izvodi Claude, build/deploy Kresimir.

| # | Što | Gotovo kad |
|---|---|---|
| **78-00a** | **Pospremanje** (odjeljak 3, „odmah“): `public/bahnhof/`, `supabase-*.json`, stari YAML, `editor/`, rezerva sponzora → `_arhiva/` | build igre je 51 MB manji; `rg "public/sponsoren\|sponsoren.yaml" web` prazno; igra i Worker rade isto |
| **78-00b** | **Temelj:** tablica `inhalt_verzija` + okidači; Worker ruta `/daten/verzija.json` i opći posrednik `/daten/*` (RPC → Cache API, ključ = verzija) | izmjena kolodvora u adminu → `/daten/verzija.json` pokazuje novu verziju za ≤ 1 min, bez builda |
| **78-00c** | **Tekstovi sučelja igre:** RPC `ui_texte_sprache`, `ui_sprachen_menue`; Worker `/daten/texte/<jezik>.json` i `index.json`/`alle.json` iz baze; `lib/texte.ts` učitava i de-DE iz baze (ugrađeni = rezerva); build više ne kopira tekstove | tekst promijenjen u Übersetzung › Sučelje (i njemački) i kvačica „Jezici u igri“ vidljivi u igri nakon osvježavanja, bez builda |
| **78-00d** | **Tekstovi u Workeru i adminu:** Worker čita tekst jezika iz baze (cache po jeziku), `daten.texte`/`menue` uklonjeni; admin čita `admin_ui_texte`; `admin-app/public/daten/` ukinut | izmjena teksta stranice kolodvora i teksta admina vidljiva bez deploya; `daten.json` < 700 KB |
| **78-00e** | **Obris karte u bazu:** `karte.obris` (upload u adminu › Karte, provjera oblika), `karte.bahnhof_pfad`; admin `RutenKarte` čita bazu | nova karta dobiva obris u adminu i prikazuje se u prozoru rute bez builda admina |
| **78-00f** | **Geometrija karte:** Voronoi iz `scripts/felder.mjs` → `web/lib/` (kopija u Edge); tablice `karta_geometrie`, `mjesta_klein` (punjenje iz `orte_klein.json`); Edge radnja `karta_objavi`; admin Netz: gumb „Objavi mrežu“ + oznaka „mreža promijenjena, nije objavljena“ | novi kolodvor → „Objavi mrežu“ → u `karta_geometrie` su nova polja i površine, bez builda |
| **78-00g** | **Edge čita mrežu i polja iz baze** (`SPIELDATEN` → upit + 60 s); `spieldaten.ts` i dio `supabase:sync` za podatke ukinuti | vožnja kroz novi kolodvor boduje se ispravno bez deploya Edgea |
| **78-00h1** | **Podaci igre iz Workera:** RPC `igra_daten(kod)` (spiel, pravila, mreža xy, polja, manja mjesta, tekstovi, grupe) i `igre_javno()`; Worker `/daten/igra/<kod>.json`, `/daten/karta/<KOD>.json`, `/daten/orte/<igra>_<jezik>.json`, `/daten/igre.json` | adrese vraćaju iste podatke kao današnje datoteke (usporedba s `public/daten/`) |
| **78-00h2** | **Igra bez ugrađenih podataka:** `liga.ts` bez `@/data/*`, ulaz čeka podatke, konstante na razini modula → funkcije (R2), kopija na uređaju + preload (R1) | promjena pravila (npr. sekunde po pitanju) ili naziva kolodvora u adminu vidljiva u igri bez builda; `rg "@/data/" web` prazno |
| **78-00h3** | **Build bez podataka:** `build-data.mjs` ukinut (prebuild = samo `texte-sync` novi ključevi); `public/daten/`, `data/*` → `_arhiva` | `npm run build` ne piše ništa u `data/` ni `public/daten/` i ne treba bazu osim registracije ključeva |
| **78-00i** | **Worker stranice iz baze:** `worker_orte(karta)`, obrisi, veze, mediji, igre; `BAHNHOF_BASIS` iz `karte.bahnhof_pfad`; ljuska igre za svaku aktivnu kartu (umjesto `app/de|hr|gb/page.tsx`); `vorbereiten.mjs` samo CSS | nova karta (aktivirana u adminu) ima `/<karta>/`, stranice kolodvora i sitemap bez builda i deploya; odobrena slika kolodvora vidljiva odmah |
| **78-00j** | **Slike sadržaja u Storage:** bucketi `erfolge`, `fahrzeuge` (upis samo admin); upload u adminu › Erfolge i › Pravila (vozila); igra i Worker koriste Storage URL; `BILDER` ukinut | novi Erfolg s novom ikonom i novo vozilo sa slikom vidljivi u igri i na stranici Erfolga bez builda |
| **78-00k** | **Zavičaj i nadimci:** `heimat_orte`, `heimat_regionen` (punjenje iz postojećih datoteka; HR/GB prema O-6), `spitzname_sperre` + admin; Fahrgast, Edge `fahrgast.ts`, admin `Spieler.tsx` čitaju bazu | dodana riječ u popis zabranjenih nadimaka i novo mjesto zavičaja djeluju bez deploya Edgea i builda |
| **78-00l** | **Završno pospremanje i dokumentacija:** odjeljak 3 „nakon prelaska“ → `_arhiva/`; `B_App/CLAUDE.md`, `wie-weit-izvor-istine.md` (odjeljci 2–3 prepisati: „u gitu samo kod i alati“) | `rg "daten.json\|SPIELDATEN\|@/data/\|@web/data/" B_App --glob '!_arhiva'` vraća samo komentare o povijesti; popis u odjeljku 1 ima u stupcu „Posljedica“ svugdje „ništa“ |

Procjena veličine: a, b, c, e, j, k mali; d, f, g, i srednji; **h1–h3 najveći** (dira jezgru igre – `liga.ts` i sve komponente koje čitaju `HAUPT`).

---

## Izvedeno

### 78-00a – pospremanje (10. 12. 2026) ✅
Kresimir 10. 12.: odluke O-1 … O-6 prihvaćene po prijedlogu (obris u bazi, polja automatski na „Objavi mrežu“, igra čita preko Workera,
bucketi `erfolge` i `fahrzeuge`, cijena Aboa iz baze, zavičaj za sve zemlje ciljanog tržišta).
- U `_arhiva/` u korijenu projekta (izvan gita): `web-public/bahnhof/` (51 MB, slike su u Storageu), `web-data/supabase-{duell,erfolge,sponsoren}.json` (95 MB pregleda).
- U `B_App/_arhiva/kod_2026-12-10/`: `content/spiele.yaml`, `sponsoren.yaml`, `erfolge.yaml`, `content/routen/`, `editor/`,
  `web/scripts/{katalog,pruefen,lernen,supabase-duell,supabase-erfolge,supabase-sponsoren,supabase-bahnhof,supabase-lernen}.mjs`, `web/public/sponsoren/`.
- `web/package.json`: naredbe `lernen`, `pruefen`, `supabase:duell|erfolge|sponsoren|lernen|bahnhof` uklonjene. `texte-admin.mjs` ostaje (koristi ga `texte-pruefen`).
- Logo sponzora samo iz Storagea (`logo_url`) – `web/lib/sponsoren.ts`, `worker/src/klient.ts`.
- `content/katalog/` (22 MB) **nije premješten** – s njim može raditi sesija za sadržaj; premješta se kad Kresimir potvrdi.
- `.gitignore`: `/_arhiva/` vrijedi samo za korijen (ispravak – `B_App/_arhiva/` ostaje u gitu).

### 78-00b – temelj (10. 12. 2026) ✅ (baza izvedena; Worker čeka deploy)
- `Done/20261210290000_sprint78_00b_inhalt_verzija.sql`: tablica `inhalt_verzija` (texte, karte, igre, regeln, sponzori, erfolge, lernen, postavke),
  okidači na 20 tablica sadržaja (na razini naredbe), `inhalt_verzija_lesen()` (javno). Provjera: izmjena karte → `karte` 1 → 2 (poništeno).
- Worker `src/daten.ts`: `/daten/verzija.json` (30 s) i opći posrednik `/daten/*` (adresa → RPC → Cache API pod ključem verzije područja);
  ruta u `src/index.ts` prije statičnih ruta.

### 78-00c – tekstovi sučelja igre (10. 12. 2026) ✅ (baza izvedena; igra i Worker čekaju build/deploy)
- `Done/20261210300000_sprint78_00c_ui_texte_lesen.sql`: `ui_texte_sprache(jezik)` (oblik kao datoteka: `_basis` + tekstovi, samo bereich 'spiel'),
  `ui_sprachen_menue()` (`index` = u izborniku, `alle` = svi jezici igre). Provjera: isti popis kao `public/daten/texte/index.json` (8 / 49), hr-HR 1.541 tekst.
- Worker: `/daten/texte/<jezik>.json`, `/daten/texte/index.json`, `/daten/texte/alle.json` iz baze (verzija „texte“).
- `web/scripts/build-data.mjs`: tekstovi se više ne kopiraju u `public/daten/texte` (stara mapa se briše).
- `web/lib/texte.ts`: i njemački se osvježava iz baze (`deFrisch`), ugrađeni de-DE ostaje rezerva.

### 78-00d – tekstovi u Workeru i adminu (10. 12. 2026) ✅ (baza izvedena; Worker i admin čekaju build/deploy)
- `Done/20261210310000_sprint78_00d_admin_texte.sql`: `admin_ui_texte(jezik)` (samo prijavljeni admin; bez prava → null), `admin_ui_sprachen()` (javno, samo kodovi).
- Worker `src/texte.ts`: popis jezika i tekstovi iz baze po verziji „texte“ (`texteVorbereiten` na početku zahtjeva; ugrađeni de-DE = rezerva);
  `daten.texte` i `daten.menue` uklonjeni iz `vorbereiten.mjs` → **`daten.json` 2.845 KB → 373 KB**.
- `web/lib/texte.ts`: `texteLader(igra, dodatak)` (učitavač iz baze umjesto adrese) i `texteNeuLaden()`.
- Admin: tekstovi igre (`ui_texte_sprache`) i admina (`admin_ui_texte`, tek nakon prijave – `texteNeuLaden`); jezici admina u zaglavlju iz `admin_ui_sprachen`;
  `scripts/vorbereiten.mjs` više ne kopira tekstove u `public/daten` (samo `texteSync` registrira nove ključeve iz koda).

### 78-00e – obris karte u bazi (10. 12. 2026) ✅ (baza izvedena; admin čeka build)
- `Done/20261210320000_sprint78_00e_karte_obris.sql`: `karte.obris` (jsonb, oblik kao `karte_<karta>.json`), `karte.bahnhof_pfad`; DE/HR/GB napunjeni iz datoteka
  (`/de/bahnhof/`, `/hr/kolodvor/`, `/gb/station/`).
- `…320100_…_karta_speichern_obris.sql`: `admin_karta_speichern` prima `obris` (provjera oblika: w, h, proj, laender) i `bahnhof_pfad`.
- Admin: `RutenKarte` čita obris iz baze (uvozi `@web/data/karte_*.json` uklonjeni); Igre i karte › karta: adresa stranica kolodvora i učitavanje
  datoteke obrisa (provjera oblika), oznaka „obris spremljen / još nema“. 7 novih tekstova (de/en/hr).
- Obrisi za ciljano tržište (~80 država, Natural Earth) dolaze s čarobnjakom Nova karta (Č2).

### 78-00f – geometrija karte (10. 12. 2026) ✅ (baza izvedena; Edge i admin čekaju deploy/build)
- `web/lib/karta.ts` (izvor istine, kopija u Edge): Voronoi polja + projekcija kolodvora + manja mjesta – isto kao dosadašnji `felder.mjs`/`build-data.mjs`
  (provjera DE/HR/GB: 0 razlika u površinama i koordinatama, ista ukupna površina i manja mjesta).
- `Done/20261210330000_sprint78_00f_karta_geometrie.sql`: `karta_geometrie` (objavljena mreža u koordinatama karte, polja, površina, manja mjesta, `netz_hash`),
  `mjesta_klein` (2.267 mjesta AT/CH/DE iz `orte_klein.json`), `karta_netz_hash`, `admin_karta_stand`; okidač verzije „karte“.
- `…330100_…_geometrie_prva_objava.sql`: prva objava DE (81 polje, 1.063 manja mjesta), HR (48), GB (62) – lokalno istim kodom; otisak = trenutna mreža (aktualno).
- Edge `karta_objavi { karta }`: izračun iz obrisa i mreže u bazi → `karta_geometrie` + `spiel_felder` (bodovi, Erfolgi); dnevnik admina.
- Admin › Mreža: stanje objave („aktualno / promijenjeno, nije objavljeno / nikad“) i gumb **„Objavi mrežu“**.

### 78-00g – Edge čita mrežu i polja iz baze (10. 12. 2026) ✅ (čeka deploy Edgea; `deno check` prolazi)
- `fahrt/index.ts`: `igrenLaden` uz igre učitava i `karta_geometrie` (60 s cache) → `spielDaten(igra)` = mreža i polja karte igre iz baze;
  zadana igra = prva aktivna (redoslijed u adminu); zavičaj: kolodvori svih objavljenih karata; noćni izvještaj po aktivnim igrama s objavljenom kartom.
- Ugrađeni podaci uklonjeni: `_shared/spieldaten.ts` → `_arhiva/kod_2026-12-10/`; `supabase:sync` kopira samo `web/lib/*` (kod).
- Posljedica: novi kolodvor → „Objavi mrežu“ → bodovanje u Edgeu vidi novu mrežu za ≤ 60 s, bez deploya.

### 78-00h1 – podaci igre iz Workera (10. 12. 2026) ✅ (baza izvedena; Worker čeka deploy)
- `Done/20261210340000_sprint78_00h1_igra_daten.sql`: `igre_liste()`, `igra_daten(igra)` (postavke, popis igara, grupe kataloga, pravila s rezervnim
  vrijednostima, objavljena mreža, polja, površina, manja mjesta, tekstovi kolodvora), `karta_obris(karta)`, `orte_sprache(igra, jezik)` – javno.
  Provjera za IG002: mreža, polja, površina, manja mjesta, tekstovi, grupe i pravila **isti** kao datoteka builda (osim reda ključeva; `spiel.land` dodatno).
- Worker: `/daten/igre.json`, `/daten/igra/<igra>.json`, `/daten/karta/<KARTA>.json`, `/daten/orte/<igra>_<jezik>.json`; ključ predmemorije
  = verzije svih područja o kojima adresa ovisi (npr. igre + karte + pravila).

### 78-00h2/h3 – igra i build bez ugrađenih podataka (10. 12. 2026) ✅ (čeka build/deploy)
- `web/lib/liga.ts`: `HAUPT`/`LIGEN` žive vrijednosti; `igrenLaden()` / `ligaLaden(id)` čitaju Worker `/daten/igre.json`, `/daten/igra/<igra>.json`,
  `/daten/karta/<KARTA>.json`, `/daten/orte/<igra>_<jezik>.json`; kopija na uređaju (localStorage po verziji, `?v=`) – prikaz odmah, osvježavanje u pozadini.
  `ligaAusUrl` radi za svaku kartu s popisa (npr. `/at/`). `Spiel.tsx` i `/` čekaju popis igara; konstante modula → funkcije (Statistik, Lernen).
- Build: `prebuild`/`predev` = samo `texte-sync` (novi ključevi); `build-data.mjs`, `felder.mjs`, `supabase-netz.mjs` i `web/data/*` →
  `B_App/_arhiva/kod_2026-12-10/web/`; `public/daten/orte` → `_arhiva/web-public-daten/`. Nitko više ne čita `web/data/` (provjereno).
- Worker `/daten/*`: odgovor iz Cloudflare cachea pregledniku opet `max-age=60` (tekstovi bez `?v=` ne stoje 24 h).
- Poznato: prvo otvaranje bez kopije ~60 KB gzip više zahtjeva (JS ~230 KB manji); promjenu iz admina igrač s kopijom vidi pri drugom otvaranju;
  `npm run dev` bez Workera nema podataka. Ostaje za 78-00l: `envLokal` iz `spiele.mjs` u vlastitu datoteku, `spiele.mjs` u arhivu; `B_App/CLAUDE.md`.

### 78-00i – Worker stranice iz baze (10. 12. 2026) ✅ (baza izvedena; Worker čeka deploy)
- `Done/20261210350000_sprint78_00i_worker_daten.sql`: `worker_daten()` (javno) – igre, domena, adrese kolodvora po karti (`karte.bahnhof_pfad`), mjesta
  objavljene mreže + činjenice iz `netz_orte`, odobrene slike, nazivi po jeziku, veze, obris po karti (okvir izračunat iz obrisa), vozila i raketa
  zadane igre. Usporedba sa starim `daten.json`: isto (191 mjesto, 187 medija, 3 karte); `orteSprachen` sad ima i bs/sr. Odgovor ~370 KB.
- Worker: novo `src/inhalt.ts` (učitavanje po verziji karte+igre+pravila, Cache API, zadnje stanje kad baza ne odgovara); `seiten`, `bahnhof`,
  `sprachpfad`, `orteSprache` bez ugrađenih podataka; ljuska igre za svaku aktivnu igru iz baze (`/<karta>/` → index `/de/`); `daten.json` 373 KB → 12 KB
  (samo CSS). `tsc` prolazi.
- Otvoreno za provjeru nakon deploya: ljuska `/de/` za druge karte (canonical/meta); slike vozila / Storage adrese u 78-00j.

### 78-00j – slike sadržaja u Storage (10. 12. 2026) ✅ (čeka build/deploy)
- `Done/20261210360000_sprint78_00j_storage_erfolge_fahrzeuge.sql`: bucketi `erfolge` i `fahrzeuge` (javno čitanje; upis, zamjena, brisanje samo admin).
- Učitano 50 slika (ikone Erfolga bez `rand/` i `geheim`, slike vozila) iz `web/public/erfolge|fahrzeuge`.
- Worker: `/erfolge/<ikona>.webp` i `/fahrzeuge/<id>.webp` posreduje iz Storagea (Cache API, `max-age=3600`) – iste adrese kao prije, igra i stranice
  bez izmjene; datoteke → `B_App/_arhiva/kod_2026-12-10/web/public/` (u igri ostaju samo dizajn: `erfolge/rand/`, `erfolge/geheim.webp`).
- Igra (`FahrzeugBild.tsx`) i klijent Workera (`klient.ts`): bez popisa `BILDER` – svako vozilo pokušava sliku, inače emoji.
- Admin: `BildHochladen` (WebP ≤ 512 KB, zamjena pod istim imenom) u › Pravila › vozila i › Erfolgi (ime = `ikona`, inače šifra obitelji);
  tekstovi `admin.bild_*` u bazi (`Done/…380200_sprint78_00j_texte_bild.sql`).

### 78-00k – zavičaj i nadimci (10. 12. 2026) ✅ (čeka build/deploy)
- `Done/20261210370000_sprint78_00k_heimat_spitzname.sql` + 8 dijelova `…370100_…_heimat_orte_<land>_<n>.sql`: `heimat_regionen` (51), `heimat_orte`
  (DE 14.576, AT 14.185, CH 3.965 – isto kao datoteke), `spitzname_sperre` (44 riječi), `heimat_land(land)`, `heimat_laender()`; okidač verzije „postavke“.
- Edge `_shared/fahrgast.ts`: zabranjene riječi i provjera mjesta iz baze (60 s cache) – `_shared/orte.ts` (678 KB) → `_arhiva/kod_2026-12-10/`.
- Worker: `/daten/heimat/index.json` (države) i `/daten/heimat/<LAND>.json` (pokrajine + mjesta). Igra: `lib/regionen.ts` bez ugrađenih popisa
  (`laenderLaden`, `heimatLaden`), Fahrgast bira državu s popisa iz baze; `web/public/orte/*.json` → `_arhiva/web-public-orte/`.
- Admin › Pravila: „Nadimci – zabranjene riječi“ (`SpitznameSperre`, `admin_spitzname_sperre(_setzen)`, tekstovi `admin.nk_*` u bazi).
- `tools/orte_plz.py <LAND …>`: GeoNames → SQL u `supabase/migrations/` (pokrajine iz GeoNamesa za zemlje izvan DE/AT/CH); provjereno na DE
  (14.576 mjesta, 16 pokrajina = baza). HR, GB i ostale zemlje: skinuti `tools/.cache/geonames/<LAND>/<LAND>.txt`, pokrenuti, izvesti (O-6).
- Napomena: naziv pokrajine u profilu igrača za nove zemlje dolazi iz tekstova `region.<LAND>_<kod>` (za DE/AT/CH postoje) – za nove zemlje
  dodati ključeve ili se prikazuje prazno dok se pokrajine ne učitaju.

### 78-00l – završno pospremanje (10. 12. 2026) ✅
- Tekstovi: `texte-sync.mjs` zrcali samo `de-DE` (igra i admin); 48 + 2 jezične kopije → `B_App/_arhiva/kod_2026-12-10/web/texte*/`; `web/texte/README.md`.
- Skripte: `envLokal` → `web/scripts/env.mjs`; `spiele.mjs`, `texte-admin.mjs`, `karte_land.py`, `karte_ne.py` → arhiva (Natural Earth za Č2 ondje kao
  predložak); `npm run texte:admin` i `supabase:netz` uklonjeni; `texte-pruefen` bez provjere starog statičnog admina.
- Dokumenti: `B_App/CLAUDE.md` (novi odjeljak „Sadržaj bez builda“ na vrhu), `wie-weit-izvor-istine.md` prepisan (odjeljci 1–4).
- Provjera: `tsc` igra, admin, Worker prolaze; `deno check` Edge prolazi; `daten.json` se spominje samo kao CSS datoteka Workera.
- **Kod je spreman za build** (Kresimir builda kad su gotovi čarobnjaci): igra `npm run build`, admin build + deploy, Worker deploy, Edge deploy.
  Nakon deploya Edgea: 78-01b – uključiti satne poslove.


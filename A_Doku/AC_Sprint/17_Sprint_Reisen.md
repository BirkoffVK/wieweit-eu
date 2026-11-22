# Sprint 17 – Reisen: dnevne stranice za sve lige

> `A_Doku/AC_Sprint/17_Sprint_Reisen.md` · nacrt Claude 22. 11. 2026 (nakon Sprinta 16) · **odluke R2–R7 donesene 22. 11. 2026**, R1 iz 10a. Izvedba: Claude, samo tsc (odluka Kresimira 22. 11.).
> Redoslijed (odluka Kresimira 21./22. 11. 2026): 16 Bahnhöfe → **17 Reisen** → 18 Freundesligen → 19 Duell →
> 20 Bodovi i postignuća → 21 procjena UI/UX → pretplata. Zlatna pravila UI/UX: `21_Sprint_VAZNO_UI_UX_procjena.md`, odjeljak 1.
> Pravila rada: git, deploy, SQL Editor i npm install radi Kresimir; testiranje (build, preglednik) samo uz dozvolu;
> ništa se ne briše (staro u `_tmp`); odluke zajedno – „prijedlog Claude“ nije odluka.

## 1. Cilj
Dnevne stranice („Reisen“) postoje od Sprinta 04, ali samo za Bundesligu i u starom izgledu. Nakon ovog sprinta:
- svaka liga (Bundesliga i 5 Regio liga) ima početnu stranicu Reisen, stranicu svakog zatvorenog dana i arhivu;
- dnevna stranica **gradi se od stranica kolodvora** (Sprint 16): tri kolodvora trokuta s pozdravom, tekstom, slikom i
  poveznicom na svoju stranicu;
- isti izgled kao igra i stranice kolodvora (zajednički okvir iz Sprinta 16 – već vrijedi i za Reisen);
- dani na stranicama kolodvora vode i na Regio dane (sada piše „Die Tagesseiten der Regio-Ligen folgen.“).

## 2. Polazno stanje (22. 11. 2026)
- **Worker:** `/de/reisen/` (Heute, Gestern/Zuletzt, Schwerste Frage, zadnjih 7 dana, mjeseci, Bahnhöfe),
  `/de/reisen/JJJJ-MM-TT/` (karta trokuta, 3 trase, statistika od 20 vožnji, histogrami, odabrani smjerovi, pitanja s
  najčešćim odgovorima – od migracije 16 **3**, okvir „Deine Fahrt“), `/de/reisen/archiv/`, sitemap. Samo liga `de`.
- **Baza:** `reisen_tag(p_datum, p_spiel)`, `reisen_archiv(p_spiel)`, `reisen_uebersicht(p_spiel)` već primaju ligu
  (Sprint 10a); pragovi u bazi (20 vožnji za statistiku, ćelija < 5, 3 igrača za priznati odgovor, 50 za postotke).
- **`fahrt`** (Edge Function) prima `spiel`; okvir „Deine Fahrt“ (`worker/src/klient.ts`) šalje samo datum → liga `de`.
- **Stranica dana** koristi imena i kartu Bundeslige (`ST`, `karte-de.svg`); za Regio treba `orte` i karta lige
  (`karteSvgLiga` iz Sprinta 16).
- **URL Regio** odlučen u Sprintu 10a: `/de/regio/<ime>/…`, npr. `/de/regio/nord/reisen/2026-12-01/`.

## 3. Odluke
- **R1 Adrese Regio dana:** `/de/regio/<ime>/reisen/` (početna lige), `/de/regio/<ime>/reisen/JJJJ-MM-TT/`,
  `/de/regio/<ime>/reisen/archiv/` – *prijedlog Claude: kako je odlučeno u 10a.* Pazi: `/de/regio/<ime>/` je ulaz u
  igru (statični build), `…/reisen/…` slaže Worker.
- **R2 Tko vidi Regio dnevne stranice – odluka Kresimira 22. 11. 2026: svi, bez Aboa** – to su javne zbirne stranice (kao Bundesliga),
  donose posjete i SEO, a igranje Regio lige ostaje po pravilima 06b. Okvir „Deine Fahrt“ vidi samo tko je taj dan vozio
  tu ligu (stariji dani – Fahrtenbuch/Abo kao do sada).
- **R3 Prag za statistiku u Regio ligama – odluka Kresimira 22. 11. 2026: isti pragovi kao Bundesliga**
  (20 vožnji za statistiku, < 5 u ćeliji) – zaštita igrača važnija je od brojki; ispod praga stranica i dalje ima trokut,
  kolodvore, karte i pitanja.
- **R4 Početna `/de/reisen/` – odluka Kresimira 22. 11. 2026:** gore Bundesliga kao sada, ispod blok **„Regio heute“** – 5 kartica
  (liga, današnji trokut, poveznica na igru i na Reisen te lige); pilule lige (kao na `/de/bahnhof/`) za prelazak na
  `/de/regio/<ime>/reisen/`. Svaka Regio liga ima vlastitu početnu i arhivu istog oblika.
- **R5 Kolodvori na stranici dana – odluka Kresimira 22. 11. 2026:** nakon zaglavlja tri kartice kolodvora (pozdrav, ime, prva rečenica
  teksta, mala slika ako je odobrena, „Zum Bahnhof“). Puni tekst i činjenice ostaju na stranici kolodvora (bez dupliciranja
  sadržaja – bolje za Google).
- **R6 Isti dan u drugim ligama – odluka Kresimira 22. 11. 2026:** na dnu stranice dana redak „Am selben Tag“ s poveznicama na dane
  ostalih liga (samo ako postoje i zatvoreni su).
- **R7 Indeksiranje – odluka Kresimira 22. 11. 2026:** kao sada – dan u Google tek s ≥ 20 vožnji (inače `noindex`); do objave sve
  `noindex` (`INDEXIEREN`, Sprint 08). JSON-LD: `BreadcrumbList` (Reisen › Liga › Datum); bez izmišljenih tipova.
- **R8 Brojanje „vožnja“ na stranici dana:** ostaje „offizielle Fahrten“ (službene vožnje). Bez promjena.

## 4. Zadaci
- **A. Worker – usmjeravanje:** rute za Regio (R1), validacija imena lige (samo poznate), ključ cachea uključuje ligu;
  `/de/regio/<ime>/reisen/…` ne smije progutati statičnu igru na `/de/regio/<ime>/`. Sitemap: dani svih liga.
- **B. Stranica dana po ligi:** imena iz `orte`, karta lige (`karte-<liga>.svg`), poveznice na kolodvore (sve lige),
  listanje (‹ dan · Archiv · dan ›) unutar lige, „Heute spielen“ vodi na igru te lige (`spiele.pfad`).
- **C. Kartice kolodvora (R5)** iz `daten.orte` (tekst, slika, odobreni mediji) – zajednička funkcija sa stranicom kolodvora.
- **D. Početna i arhiva (R4):** Bundesliga + „Regio heute“; početna i arhiva svake Regio lige.
- **E. „Deine Fahrt“ za Regio:** `klient.ts` šalje `spiel` (iz `data-spiel`), `fahrt` vraća vožnju te lige; poveznice
  „Zum Tag“ po ligi.
- **F. Stranice kolodvora:** Regio dani u „Im Tagesdreieck“ dobivaju poveznicu (makne se napomena „folgen“).
- **G. Iz igre:** „Reisen“ u navigaciji vodi na Reisen aktivne lige; Tagesbilanz „Alle Fahrten des Tages … unter Reisen“
  vodi na dan te lige.
- **H. SEO (R7):** title/description po ligi („Wie weit? Regio Nord am …“), canonical, hreflang, BreadcrumbList, sitemap.
- **I. Baza – samo ako zatreba:** provjeriti na lokalnom Postgresu `reisen_tag/archiv/uebersicht` s Regio podacima;
  za „Am selben Tag“ (R6) možda mala funkcija `reisen_ligen_am(datum)`.

## 5. Nije u sprintu
Otvaranje triju Regio liga dnevno preko trokuta (`IDEJA_besplatno_sponzori.md` – faza pretplate), Duell, Freundesligen,
bodovi, pretplata, AT/CH, objava Workera (Sprint 08).

## 6. Što se ne smije pokvariti
Postojeće Bundesliga adrese `/de/reisen/…` (iste URL-ove, bez preusmjeravanja); igra na `/` i `/de/regio/<ime>/`;
pragovi iz baze (nikad pojedinačni igrač); javno samo 3 najčešća odgovora; „Deine Fahrt“ nikad u keširanom HTML-u;
stranice kolodvora iz Sprinta 16.

## 7. Što je ugrađeno (Claude, 22. 11. 2026 – provjereno samo `tsc` za worker i web, po dogovoru)
Kopije izmijenjenih datoteka prije sprinta: `B_App/web/_tmp/sprint17-vorher-2026-11-22/` (s nastavkom `.txt`).
**Bez nove migracije** – `reisen_tag/archiv/uebersicht` već primaju ligu (10a); provjereno na lokalnom Postgresu s
Regio Nord danom (dan, arhiva po mjesecu, početna).

- **Worker `src/index.ts`:** rute `/de/regio/<ime>/reisen/`, `…/archiv/`, `…/JJJJ-MM-TT/` (R1; nepoznata liga → stara
  stranica „kommt bald“, bez kose crte → 301); igra na `/de/regio/<ime>/` ostaje statična. Početna Bundeslige dohvaća i
  današnje trokute 5 Regio liga (R4). Stranica dana dohvaća arhivu toga mjeseca ostalih liga za „Am selben Tag“ (R6).
  Sitemap: početna, arhiva i indeksirani dani svih liga. Ključ cachea = put (liga je u putu).
- **`src/seiten.ts`:** lige (`LIGEN`, `reisenBasis`, `ligaTitel`); karta trokuta po ligi (položaji i osnovna karta lige);
  **kartice kolodvora (R5)** – pozdrav, ime, prva rečenica teksta, odobrena slika, „Zum Bahnhof ›“; stranica dana po ligi
  (naslov „Wie weit? Regio Nord am …“, listanje i arhiva unutar lige, „Heute spielen“ vodi u igru te lige, BreadcrumbList,
  og:image s prve odobrene slike, indeks od 20 vožnji – R7); početna i arhiva po ligi s pilulama lige; „Regio heute“ (R4).
- **„Deine Fahrt“** (`src/klient.ts`): šalje ligu (`data-spiel`), imena svih 252 mjesta.
- **Stranice kolodvora:** dani Regio liga vode na Regio dan; napomena „folgen“ maknuta.
- **Igra:** „Reisen“ u navigaciji i poveznica u Tagesbilanzu vode na Reisen aktivne lige (`reisenUrl()` u `Navi.tsx`).
- **Nije provjereno u pregledniku** (dogovor: samo tsc).
- **Nakon prvog testa Kresimira (22. 11. 2026, snimke):** stranica dana bez praznog naslova „Rückfahrt – die Fragen“
  (od 06a samo Hinfahrt – tada naslov „Die Fragen“) i bez pločice „mit Rückfahrt“ kad je 0; stranica kolodvora: „Fahrten
  ab hier / hierher“ = 0 kad kolodvor nikad nije bio u trokutu (umjesto „<5“); datumi činjenica njemački (31.12.2025),
  visina bez „Stand“.
- **Kilometri (zahtjev Kresimira 22. 11. 2026):** napomena da su km naša zračna udaljenost od kolodvora do kolodvora,
  zbrojena duž trase, a ne stvarne duljine pruge – na stranici dana (ispod „Die drei Strecken“), na stranici kolodvora
  (ispod susjednih kolodvora) i u igri na „So funktioniert's“ (Felder und Wertung).

## 8. Testna lista za Kresimira – ✅ testirano 22. 11. 2026 (Kresimir: „sve je ok“)
1. Nema SQL-a. `npm run build` u `web/`, `npm run dev` u `worker/` → http://localhost:8787.
2. `/de/reisen/` – Bundesliga kao prije, pilule lige, ispod „Regio heute“ (kartice s današnjim trokutom, „Jetzt spielen“,
   „Reisen“); pilule vode na `/de/regio/<ime>/reisen/`.
3. Zatvoren Bundesliga dan: kartice tri kolodvora (pozdrav, ime, prva rečenica, „Zum Bahnhof“), karta, statistika, pitanja
   s 3 odgovora, „Am selben Tag“ (ako Regio lige imaju taj dan), listanje.
4. Zatvoren Regio dan (npr. `/de/regio/nord/reisen/<datum>/`): karta Regio Nord, kartice kolodvora, ispod 20 vožnji bez
   statistike; „Heute spielen“ otvara Regio Nord igru; Archiv vodi na arhivu Regio Nord.
5. `/de/regio/nord/` i dalje otvara igru; `/de/regio/nord/reisen` → preusmjerenje na `/de/regio/nord/reisen/`;
   `/de/regio/xyz/reisen/` → „kommt bald“ (404).
6. „Deine Fahrt“ na Regio danu kad si vozio tu ligu; stranica kolodvora (npr. Hamburg) – Regio Nord dani vode na Regio dan.
7. U igri u Regio ligi: „Reisen“ i poveznica u Tagesbilanzu vode na Reisen te lige; u Bundesligi na `/de/reisen/`.
8. Stari URL-ovi Bundeslige rade kao prije; `sitemap.xml` sadrži Regio Reisen.

# Sučelje i izgled

Preseljeno doslovno iz `B_App/CLAUDE.md` 22. 12. 2026. Noviji datum vrijedi ispred starijeg.

## Sučelje (Sprint 90, 12.–13. 12. 2026) – vrijedi ispred starijih odlomaka o Fahrgastu, Statistici i naslovnici

- **Putnik (Fahrgast)** u 6 blokova + „Moj napredak“ (Erfolgi, putni dnevnik, statistika); 🔊 samo u Putnik › Postavke, ne u zaglavlju.
- **Statistika** je zasebna stranica s karticama (pregled, dnevnik, karta, znanje, duel) i izborom igre; ulazi iz Tagesbilanza (postotak → Überblick).
- **Heute: tri kartice vožnji** (`LigaWahl.tsx` `LigaLeiste`) – moje igre, stanje dana „–“ / „83 % ✓“, „{n} / 3“; poslije razina (`info.razina`: zajedničko → IR → zemlja). Izbornik ▾ u zaglavlju: samo nacionalne igre (24. 12. 2026), KO i IR slijede iz zemlje.
  Tagesbilanz: glavni gumb **„Sljedeća vožnja“** (prva neodvožena od mojih), kad su sve odvožene glavni je „Pokreni duel“.
- **Znak igre** (`components/SpielZnak.tsx`): zastava iz jezika sučelja igre ili slika `/znakovi/<igre.znak>.webp` (IR, zajednička); bez slike ništa.
  Popisi igara po skupinama Moje - Zajedničke - Interrail - Zemlje (`SpielOptionen.tsx`) – nigdje sve igre u jednom redu.
- **Jezik duela** = jezik sučelja igrača → osnovni jezik izvora duela (`spieler_duell_jezik`; fr-CH → chd, caf → cae); u duelu redak „Duel: {zastava} {jezik}“.
- **Pozadina zemlje** na svim prikazima osim velike karte; mala karta s vožnjom dolje lijevo **samo na Heute dok vožnja traje**; IR karta: boje i krajolik prate
  zemlju i područje kolodvora vlaka. **Naglasak u boji zemlje** `--land-a/b/c` (`useLandFarben`) samo na tri mjesta (kartica vožnje, kartica dana, znak u zaglavlju).
- Stranice Workera: znakovi mojih igara i boje iz pohrane preglednika (`wieweit:meine_spiele`, `wieweit:land:<KARTA>`, `wieweit:pozadina:<KARTA>`).
- Plan i izvedba: `../A_Doku/AC_Sprint/Sprint-90/90_Sprint_Sucelje_prije_onboardinga.md`.

## Jezik

- **Tekst sučelja nikad izravno u kodu (Sprint 37, odluka Kresimira 25. 11. 2026):** svaki tekst koji igrač vidi ide u
  `web/texte/de-DE.json` i čita se preko `t()` / `tn()` / `tx()` (`web/lib/texte.ts`; Worker: `worker/src/texte.ts`, isti JSON).
  **65-00a: izvor je baza `ui_texte`** – `web/texte*/` su zrcalo (build: `scripts/texte-sync.mjs`). Novi ključ = upis u `de-DE.json`;
  postojeći tekst (i njemački) mijenja se samo u adminu – nikad ne uređivati postojeće tekstove u datotekama.
- **Sve što igra kaže, javi ili pokaže ide kroz izbor jezika (Kresimir 5. 12. 2026):** ništa upisano u kod; greške baze kao kod `podrucje:kod`
  (→ `db.*`), nikad tekst; sadržaj (pitanja, odgovori, duel, kolodvori) na jeziku sučelja igrača; odgovori se provjeravaju na jeziku igrača.
  Server (`fahrt`) šalje kod greške, ne tekst. Pravila i oblik: `web/texte/README.md`. Prije predaje sprinta: `npm run texte:pruefen`.
- **Jezik sučelja ≠ jezik igre (Sprint 44, odluka Kresimira 28. 11. 2026)** – u igri, adminu i editoru: `ui_sprache` (gumbi, natpisi) i
  `spiel` (karta, pitanja, ljestvica; njezin `sprache` iz `spiele.yaml`), nikad jedno za oboje. Novi jezik sučelja = nova datoteka u
  `web/texte/` bez izmjene koda (igra je učitava po odabiru, Worker po kolačiću `wieweit_ui`, admin `?sprache=`); pseudo-jezik `xx`
  (Testmodus) pokazuje tekst koji nije izvučen. Naziv svugdje **„WieWeit? – Quiz“** (kratko „WieWeit?“). Plan: `A_Doku/AC_Sprint/44_…`.
- **Prompt za KI (moderacija) u potpunosti na jeziku igre, nikad na jeziku sučelja admina** (odluka Kresimira 29. 11. 2026): `tIn(jezikIgre, ključ)`
  u `web/lib/texte.ts`; ključevi prompta popisani u `web/texte/README.md`.
- **Objašnjenja preko `Tipp` (odluka Kresimira 25. 11. 2026, zlatno pravilo 1.9):** pojam koji treba objašnjenje dobiva ⓘ
  (`web/components/Tipp.tsx`) – dodir otvara oblačić s jednom rečenicom; tekst i oznaka (`aria-label`) u `de-DE.json` (`tipp.*`).
  **Obavezno za svaku novu stranicu i opciju.** Nikad ⓘ unutar gumba/poveznice; objašnjenje ne stoji stalno na ekranu (pravilo 1.7).
- Više jezika (odluka 25. 11. 2026): igrači se grupiraju po jeziku (de-DE, de-AT, de-CH, fr-FR …), svaki jezik ima svoju kartu i svoje
  popise pitanja; jezik i zona igre su u `content/spiele.yaml` (`sprache`, `zeitzone`).
- Igra, sadržaj i ključevi u YAML-u: **njemački** (`frage`, `antworten`, `seltenheit_start`).
- Dokumentacija, komentari u kodu i komunikacija s Kresimirom: **hrvatski**.
- Nazivi u kodu (varijable, funkcije): engleski ili njemački, dosljedno unutar datoteke.

## Jedna aplikacija za sve lige (Sprint 12, odluke Kresimira 20. 11. 2026)

- Jedna aplikacija za sve glavne igre (Sprint 60: Regio lige ukinute; `/de/regio/…` → 301 na `/de/`); infrastruktura za više igara ostaje za HR / UK (Sprint 57).
- Aktivna liga: `web/lib/liga.ts` (žive vrijednosti, `ligaLaden`/`ligaSetzen`, `LIGA_EVENT`). Podatke lige čitati pri
  iscrtavanju ili u funkciji – **nikad u konstanti na razini modula**. Promjena lige iznova složi igru (`key = liga`).
- Igra dana je u `web/components/spiel/` (Partie, Tagesbilanz, Antworten, Teile, allgemein); `components/Spiel.tsx` je ljuska.
- Podaci liga za preglednik: Worker `/daten/igra/<igra>.json` iz baze (78-00h); u igru nije ugrađena nijedna igra.
- Jedan build (`npm run build` = `build:alle`). Detalji: `A_Doku/AC_Sprint/Done/12_Jedna_aplikacija_lige.md`.

## UX: račun i Fahrgast (Sprint 15, 20. 11. 2026)

- Fahrgast redom: Konto/Anmelden · Abo · Fahrtenbuch · Bilanz · Name · Heimat · Daten · Hilfe; odjeljci imaju id `fg-<bereich>`.
  Skok: `fahrgastOeffnen("abo")` / `bereichZeigen()` u `components/Konto.tsx`, adresa `?ansicht=fahrgast&bereich=abo`.
- Odjava briše spremljene dane računa u pregledniku (`wieweit:<liga>:v3:tag:*`, `…:ergebnisse`, `…:nachberechnet:*`; tema ostaje).
- Razvojni alati (`TestTag`, brisanje spremljenih vožnji) samo za testere (`useTestmodus()`, Sprint 39).
- Zaglavlje: natpis „Anmelden“ samo na 600–899 px (73-01: na ≥ 900 px zaglavlje je u stupcu `--stupac`, uvijek sažeto – bez „– Quiz“ i natpisa).
- Detalji: `A_Doku/AC_Sprint/Done/13_Pozivnice_i_lige.md`.

## Naslovnica (Sprint 37-11, odluke Kresimira 27. 11. 2026)
- „Čisto i jednako svugdje“: početna je `seite ohne-karte start-seite` – jedan stupac i na računalu, **bez stalne karte lijevo**
  (karta lijevo ostaje samo tijekom vožnje).
- **37-11b (27. 11.): jedna širina svugdje** – igra i Worker na računalu: zaglavlje i sadržaj u istom stupcu od **980 px** (`.seite.ohne-karte`,
  Worker `.kopf` / `.inhalt`), bez posebnih širina po stranici; isti favicon (SVG logo); **bez „Tag N“ u zaglavlju**; red liga tirkizan i na Workeru.
- **37-11c: zaglavlje, navigacija i čipovi (red liga) imaju JEDAN izvor – `web/app/kopf.css`.** Igra ga uvozi, Worker ga pri deployu kopira u svoj
  `stil.css` (`vorbereiten.mjs` → `daten.kopfCss`). Nikad ne pisati ta pravila u `globals.css` ni u `worker/src/stil.ts`. Širina stupca je
  `--stupac` u `globals.css` (`:root`). HTML zaglavlja u Workeru (`seiten.ts` `rahmen`) mora imati iste klase kao `Kopf` / `Navi` u igri.
- **37-11d:** vozila i na Workeru kao slike iz Blendera, prodano vozilo = logo partnera (`worker/src/klient.ts`, „Deine Fahrt“); stil vozila i
  oznake partnera (`.fz-bild`, `.fz-logo`, `.sponsor`, `.sp-anzeige`) također u `kopf.css`.
- Redoslijed (Sprint 60): kartica „Heute ab X“ → mala karta samo s polazištem → Abfahrt → **vozila 2 × 4**
  (`<Legende … gross />`: ikona 60 px, naziv, „+km“; prodano vozilo `SponsorMarke kurz`) → Duell → sljedeći prozor.
- Ne kopirati izgled Doklea – preuzeto je samo načelo (jedan stupac, vozila kao glavni lik).

## Kadar karte u vožnji (odluka Kresimira 25. 12. 2026)
- Mjerilo se računa iz **cijele rute dana** (`routenRahmen` u `web/components/Karte.tsx`), na svim kartama (KO, IR, nacionalne) – nikad stalan broj jedinica karte.
- Vožnja kreće s „Cijela ruta“; od 30. 12. 2026 cijela trasa, svi njezini kolodvori i cilj vide se od početka blijedo sivo, a u boji je samo dio do vlaka.
  Natpis cilja uvijek, natpisi prolaznih kolodvora samo kad ima mjesta.
- „Kamera prati“ = pola tog kadra oko vlaka. Izbor igrača ostaje i nakon odgovora.

## Automatsko osvježavanje na novu verziju (Sprint 40, odluka Kresimira 27. 11. 2026)
- Bez service workera: build upisuje oznaku u kod i u `out/version.json` (`web/next.config.mjs`); `web/lib/version.ts` provjerava pri povratku
  u prvi plan i svakih 15 min, a osvježava tiho pri povratku iz pozadine ili promjeni prikaza – **samo kad ništa nije u tijeku**.
- **Novo stanje koje se ne smije prekinuti** (igra u tijeku, nespremljen unos, plaćanje) dobiva `useVersionSperre(aktiv)` (u komponenti) ili
  `versionSperre(ime, an)` (izvan komponente). Polje s fokusom i vidljiv dijalog (`role="dialog"` / `aria-modal`) blokiraju sami.
- Detalji: `A_Doku/AC_Sprint/Done/40_Sprint_Automatsko_osvjezavanje.md`.

## Pravilo dodirljivosti (Kresimir 27. 11. 2026)
- „Ako je neka pločica klikabilna, mora nešto raditi – ili nije klikabilna. Jednostavno pravilo.“ Element koji izgleda dodirljivo (pokazivač,
  promjena ruba pri prelasku, ›) mora otvoriti popis, skočiti na odjeljak ili otvoriti stranicu; čisti prikaz nema efekt dodira.
  Primjer: Statistik → Antworten (`KachelKlick` u `components/Statistik.tsx`: s `onClick` gumb, bez njega samo prikaz; ⓘ izvan gumba).

## Zvuk (Sprint 24, odluke Kresimira 23. 11. 2026)
- Uključen od početka, tih i kratak; 🔊/🔇 u zaglavlju i u Mehr (izbor `wieweit:klang`); bez glazbe, vibracije i klizača.
- Zvukovi = datoteke `web/public/klang/<ime>.mp3` (generirane: `tools/klang_erzeugen.py`; popis u `LIESMICH.md`) –
  bolja datoteka pod istim imenom zamjenjuje zvuk bez promjene koda. Kod: `lib/klang.ts` (`klang`, `fahrzeugKlang`).
- Samo igra i duel (vozilo / Signalstörung, cilj, radar, Erfolg, duel); nikad Reisen, Bahnhöfe, admin, dijeljenje, gumbi.

## Stranice kolodvora (Sprint 16, odluke Kresimira 21. 11. 2026)
- **Jedna stranica po mjestu** `/de/bahnhof/<id s „-“>/` za sve lige (252 mjesta: 81 Bundesliga + 171 Regio); podaci po ligi.
  Izgled kao igra (isto zaglavlje, navigacija, tema, podnožje – `worker/src/seiten.ts` `rahmen`).
- Brojke samo za vožene kolodvore (`befahren`), inače „Noch nicht befahren“; dani u trokutu samo za kolodvore trokuta,
  uz dan polasci/dolasci (ispod 5 „<5“); javno **3 najčešća odgovora** (`reisen_konst.top = 3`, migracija 16).
- Slike i činjenice (64-04a): baza `netz_orte` (stanovnici, visina kao brojevi; slika s autorom, licencom i odobrenjem) + Storage `bahnhof`;
  uređivanje u adminu Inhalte › Netz. Objavljuje se samo odobrena slika s autorom i licencom (provjera u bazi). Bez slika ljudi.
- Tekstovi kolodvora (gruss + text): baza `netz_texte` po kolodvoru i jeziku (64-03a), uređivanje u adminu Inhalte › Netz.
- **Naziv i rečenica kolodvora na jeziku igrača (64-03b–d):** egzonimi iz Wikidate (admin Netz), rečenice kroz Übersetzung › Batch; build →
  `public/daten/orte/<igra>_<jezik>.json`; igra `ortsSpracheLaden` (lib/liga.ts), Worker `src/orteSprache.ts` (getteri po jeziku zahtjeva).
  Pozdrav ostaje izvoran. Novi prikaz naziva kolodvora uvijek preko `ST[id].name` (igra) / `O[id].n` (Worker) – nikad naziv kopiran u konstantu.
- Iz igre `components/BahnhofLink.tsx`: redak Von → Nach (prije Abfahrt), Tagesbilanz, Fahrtenbuch – **nikad usred vožnje**.
- Detalji: `A_Doku/AC_Sprint/Done/16_Sprint_Bahnhoefe.md`.

## Reisen za sve lige (Sprint 17, odluke Kresimira 22. 11. 2026)
- `/de/reisen/…` (Worker); Sprint 60: Regio Reisen ukinut (`/de/regio/<ime>/reisen/…` → 301 na `/de/reisen/…`).
- Stranica dana: kratke kartice tri kolodvora (pozdrav, prva rečenica, slika, poveznica) – puni tekst samo na stranici
  kolodvora; „Am selben Tag“ vodi na isti dan u ostalim ligama; `/de/reisen/` ima blok „Regio heute“.
- U igri: `reisenUrl()` (`components/Navi.tsx`) vodi na Reisen aktivne lige.
- Detalji: `A_Doku/AC_Sprint/Done/17_Sprint_Reisen.md`.

## Pravne stranice (Sprint 105-01, 24. 12. 2026)

- `/impressum/`, `/terms/`, `/privacy/`, `/refunds/`, `/pricing/` daje Worker (`worker/src/recht.ts`) iz `recht_texte`; tekst se mijenja u adminu (Rad › Pravne stranice), nikad u kodu.
- Objavljena verzija se ne mijenja: izmjena = nova verzija, naknadno se dodaje samo jezik koji nedostaje. Službeni je en-GB; bez prijevoda igrač vidi engleski uz napomenu.
- Cijene u cjeniku dolaze iz Paddlea (`[[PRICE]]` četiri puta, redom Solo i Family mjesečno, Solo i Family godišnje).

## Otkaz i odustanak bez prijave (Sprint 105-10, 24. 12. 2026)
- `/cancel/` i `/withdraw/` slaže Worker (`worker/src/vertrag.ts`), izjavu obrađuje Edge funkcija `vertrag`. Poveznice moraju ostati na dnu svake stranice.
- Nikad u cache i bez CAPTCHA-e. Stranica nikad ne govori ima li neka e-pošta pretplatu; to piše samo u e-pošti vlasniku.
- Natpisi `vertrag.*` vrijede i za e-poštu: Edge funkcija ih čita iz `ui_texte`.

- **Napredak u Učenju (24. 12. 2026.):** traka linije i traka svake stanice pokazuju postotak svih osvojenih stupnjeva (zbroj stupnjeva / (broj riječi × 5)), ne samo naučene riječi. Započeto je barem 1 %, 100 % tek kad je sve naučeno. Traka stanice u bojama semafora zamjenjuje oznaku „0/5“ (96-08). Računa `fortschritt()` u `web/lib/lernen.ts`.

# 37-11 — Sprint: naslovnica „čisto i jednako svugdje“ (i Fahrgast kompakt)

> **Stanje:** dogovoreno i izvedeno 27. 11. 2026 (Claude); 37-11b (niže na mobitelu) 11:10, 37-11c (isto na računalu) 11:08 – čeka test (odj. 4–6). Bez migracije.
> Prethodi: 37-09 odj. 11 (vozila iznad karte, bez km, ime partnera), Sprint 15 C1 (gumb Abfahrt odmah ispod Tagesdreiecka).

## 1. Odluke Kresimira 27. 11. 2026 (10:50–10:52)
- Usporedba s naslovnicom Doklea: nema karte, vozila puno veća – „to možda nije loše“. **Ne kopiramo izgled** (pravilo projekta) – samo
  načelo: jedan stupac, jedna poruka, jedan gumb, vozila kao glavni lik.
- **1. Karta tek nakon izbora polazišta** (mala) – pomaže izabrati odredište; prije izbora nema karte. — „da“
- **2. Vozila 2 × 4, velika, s nazivom i km.** — „da“ (km se vraća: u 2 retka ima mjesta)
- **3. Računalo isto:** „čisto i jednako svugdje“ – bez stalne karte lijevo.
- „Napravi, vidjet ćemo – ovo kako je sada moramo promijeniti.“

## 2. Raspored (mobitel i računalo isto, jedan stupac do 640 px)
1. Zaglavlje · red liga (samo kad je danas otvoreno više liga)
2. Tagesdreieck (Woher → Wohin, pravilo u jednoj rečenici)
3. **Karta** – tek kad je odabrano polazište; mala (3 : 2, najviše 30 % visine zaslona / 280 px), trokut i moguća odredišta
4. Gumb **Abfahrt** (ostaje odmah ispod izbora – odluka Sprint 15 C1)
5. **Vozila 2 × 4**: ikona 60 px, naziv vozila, „+km“; prodano vozilo: logo partnera, ime partnera + „Anzeige“, „+km“; ispod traka
   „häufige … seltene Antwort“ (ⓘ)
6. Duell (traka) · redak sljedećeg prozora · Testmodus · podnožje

## 3. Izvedba (Claude, 27. 11. 2026)
- `components/spiel/Partie.tsx`: početna `seite ohne-karte start-seite`; karta samo uz `gewaehlt.von` (bez legende u okviru karte);
  vozila kao vlastiti odjeljak `start-fahrzeuge` ispod gumba.
- `components/spiel/Teile.tsx`: `Legende` dobiva `gross` (60 px, naziv + km; partner: `SponsorMarke kurz`).
- `app/globals.css`: `.start-seite`, `.start-fahrzeuge`, `.legende.gross` (4 stupca; ≤ 360 px ikona 52 px).
- Brojanje prikaza naslovnice za partnere (37-09) ostaje isto. Stare datoteke: `B_App/_tmp/vor_37_11/`. `tsc`, `texte:pruefen` ✓.

## 4. Za Kresimira (test)
1. Mobitel i računalo (Ctrl+F5), gost i prijavljen: jedan stupac u sredini, bez karte; ispod Tagesdreiecka gumb, zatim 8 vozila u 2 reda
   (naziv, „+km“), Duell.
2. Dodir na polazište → mala karta ispod Tagesdreiecka (trokut, dva moguća odredišta); odredište → trasa na karti, gumb „Abfahrt in …“.
3. Prodano vozilo (Musterfirma, Meta): logo, ime partnera („…“ kad je dugo), „Anzeige“, „+km“; dugo ime ne pomiče stupce.
4. Računalo: nema karte lijevo; zaglavlje preko cijele širine; tijekom vožnje karta kao prije.
5. Svijetla i tamna tema; uski mobitel (360 px).

## 5. 37-11b – niže na mobitelu (Kresimir 27. 11. 2026, 11:01)
- Zahtjev (snimke mobitela i računala): „na mobitelu kompaktirati karticu, uzme nam jedan red; sve zajedno stisnuti po visini koliko je
  moguće, a da ne bude prenatrpano“.
- **Izvedba (samo CSS, `globals.css`, blok „37-11b“):**
  - zaglavlje kartice „Tagesdreieck · Tag N ⓘ / Eine Fahrt pro Tag ⓘ“ u **jednom retku** (ⓘ uz tekst; samo na vrlo uskom zaslonu prelazi u 2 retka);
  - do 600 px: gumbi kolodvora s točkom **lijevo od imena** (km ispod) – visina oko 64 → 44 px; manji razmaci u kartici;
  - gumb „Wähle deinen Startbahnhof / Abfahrt“ niži (11 px gore/dolje, slova M umjesto L);
  - karta najviše 24 % visine zaslona / 200 px;
  - vozila 48 px, manji razmaci, „Anzeige“ sitnije.
- Računalo ostaje kako je (osim zaglavlja kartice, koje je i prije bilo u jednom retku). Stara datoteka: `B_App/_tmp/vor_37_11/globals_vor_kompakt.css`.

**Test 37-11b (mobitel):**
1. Zaglavlje kartice u jednom retku, oba ⓘ dodirljiva (otvaraju objašnjenje).
2. Gumbi Trier / Sylt / Chemnitz niži, točka lijevo; dugo ime (npr. „Frankfurt am Main“) i dalje čitljivo; Wohin-gumbi s km ispod.
3. Bez izbora: na zaslonu se vide kartica, gumb i oba reda vozila (bez skrolanja) – barem na iPhoneu.
4. Nakon izbora: karta manja, gumb Abfahrt odmah vidljiv ispod nje.
5. Dojam: nije li sada natrpano?

## 6. 37-11c – isti izgled na računalu (Kresimir 27. 11. 2026, 11:05)
- Zahtjev: „promijeni i računalo da gumbi izgledaju isto, u jednom redu gdje je moguće; to s mobitela napravi i za naslovnicu na PC-u“.
- Izvedba: pravila iz 37-11b vrijede za **sve širine** (gumbi kolodvora s točkom lijevo, 44 px; niži gumb Abfahrt; karta do 24 % / 200 px;
  vozila 48 px). Samo sitnija slova zaglavlja kartice ostaju za mobitel (≤ 600 px). Stara datoteka: `B_App/_tmp/vor_37_11/globals_vor_kompakt_pc.css`.

**Test 37-11c (računalo):** gumbi Woher / Wohin kao na mobitelu (točka lijevo od imena, km ispod); karta nakon izbora ne prevelika i
ne rastegnuta; vozila 48 px s nazivom i km; cijela početna (do Duella) bez skrolanja na Full HD zaslonu.

## 7. Fahrgast kompakt (Kresimir 27. 11. 2026, 11:16)
- Zahtjev (snimka računala): cijelu stranicu Fahrgast složiti po visini i širini u što manje redova; Fahrscheine – uz dva broja s ikonama
  i Details u istom retku; sljedeći vlak OK; **Erfolge vlastita kartica** (ne otvaraju se preko Bahnpunkte); kalendar OK; statistiku što niže;
  ostale kartice niže.
- **Izvedba:**
  - `Erfolge.tsx`: kartica bodova i nova kartica **Erfolge** jedna uz drugu (na mobitelu jedna ispod druge); Erfolge pokazuju „erreicht / ukupno“
    i do 3 značke (izabrane, inače najviše razine). Bodovi → stranica Erfolge na kartici „Bahnpunkte“, Erfolge → kartica „Erfolge“
    (`erfolgeOeffnen(tab)`).
  - `Fahrscheine.tsx`: „Fahrten +1“ u istom retku kao brojevi i Details (vrijedi i u Duellu).
  - `globals.css` (blok „Fahrgast kompakt“, `.fahrgast-seite`): manji razmaci; lige na računalu u jednom retku (6), niži gumbi;
    statistika 5 stupaca na računalu (2 reda umjesto 3), na mobitelu 3 stupca, niže pločice; Spitzname: polje, prekidači i gumbi u jednom
    retku gdje stane; Heimat niže.
- Stare datoteke: `B_App/_tmp/vor_fahrgast_kompakt/`. `tsc`, `texte:pruefen` ✓.

**Test (računalo i mobitel):**
1. Gore: kartica Bahnpunkte i kartica Erfolge u jednom retku (mobitel: jedna ispod druge); dodir na Bahnpunkte → Erfolge, kartica
   „Bahnpunkte“; dodir na Erfolge → kartica „Erfolge“; „natrag“ vraća na Fahrgast.
2. Fahrscheine: 303 · 62 · Details · Fahrten +1 u jednom retku (mobitel: prelazi u drugi red samo ako ne stane); Duell isto.
3. Lige: računalo 6 u jednom retku, mobitel 3 × 2, niže.
4. Statistika: računalo 5 + 4 pločice, mobitel 3 × 3; brojke čitljive, dodir otvara Statistik.
5. Spitzname / prekidači / Speichern u jednom retku na računalu; Heimat niže; kalendar nepromijenjen.

**Dopuna 11:26 (Kresimir):** Fahrscheine – samo jedna riječ „Fahrscheine“, dva broja s ikonama, **jedan ⓘ** (oba objašnjenja zajedno) i
Details (+ „Fahrten +1“) – na mobitelu 2 retka manje (vrijedi i u Duellu). Stranica Erfolge, „Fast geschafft“: „noch N bis …“ **u retku
naziva** (redak manje); detaljne liste ostaju. Lige na računalu: imena bez prijeloma („Regio Südwest“). Kopije: `_tmp/vor_fahrgast_kompakt/*_v2.tsx`.
Test: Fahrgast i Duell – redak Fahrscheina (mobitel 1–2 retka), ⓘ pokazuje oba objašnjenja; Erfolge → „Fast geschafft“ u 2 retka po stavci.
**Ispravak 11:29:** na mobitelu su natpisi prekidača („Online zeigen“, „Detaillierte Statistik …“) izlazili iz kartice (nije bilo prijeloma
retka) – sada se lome unutar kartice; polje za ime na mobitelu preko cijele širine. Test: Fahrgast na iPhoneu, kartica imena.

## 37-11b — jedna širina i isto zaglavlje u igri i na Workeru (odluke Kresimira 27. 11. 2026, večer)

**Nalaz (mjereno u Chromeu na 1180 / 1440 / 390 px):** pri prelasku igra ↔ Reisen/Bahnhöfe vidjelo se „prebacivanje“:
- favicon: igra `/icon-192.png`, Worker `/wieweit-logo.svg`;
- desno u zaglavlju igre „Tag 12“ (samo na Heute) → navigacija se centrirala u drugom prostoru i skakala ~27 px (i unutar igre Heute ↔ Freunde);
- širina sadržaja na računalu: naslovnica 640 px, ostali prikazi igre 728 px, Worker 696 px;
- red liga: igra tirkizna aktivna liga (14 px), Worker žuta (13,6 px, podebljano).

**Odluke:** 1. favicon = SVG logo · 2. **jedna širina svugdje** – široko kao na snimci Workera (~980 px), bez posebnih širina
(„zašto je to bilo u 37-11 ne znam, ali sve mora imati samo jednu širinu“; mobitel ionako uzak) · 3. **„Tag 12“ makni** – „to nam ne treba
u igri, samo zbunjuje“ (ni na Workeru) · 4. red liga tirkizni.

**Izvedba (Claude):**
- `web/app/globals.css`: ≥900 px `.seite.ohne-karte` 980 px (zaglavlje i sadržaj isti stupac, 16 px ruba → 948 px), djeca bez vlastite širine;
  naslovnica bez 640 px. Vožnja s kartom lijevo ostaje 1180 px (dva stupca).
- `worker/src/stil.ts`: `.kopf` i `.inhalt` 980 px (isto poravnanje), `.pillen` kao `.dp-chips` u igri (tirkizna aktivna, 36 px, 14 px),
  Regio kartice 3 u redu od 980 px (vraćeno iz ranije verzije).
- Favicon: igra (`app/layout.tsx`) i Worker (`seiten.ts`) – SVG logo + PNG 192 za starije preglednike.
- `components/spiel/Teile.tsx`: bez „Tag N“ u zaglavlju (čitač zaslona i dalje dobiva naslov s danom – `h1.sr`).
- `tsc` (web, worker) ✓, `texte:pruefen` ✓. Igra nije pokretana. Sigurnosne kopije: `B_App/_tmp/vor_37_11b/`.

**Za Kresimira:** `npm run build` (web/) → `npm run deploy` (worker/). Test: na računalu Heute → Freunde → Reisen → Bahnhöfe → Heute –
logo, navigacija, gumbi desno i lijevi rub kartica na istom mjestu; ista ikona u kartici preglednika; red liga tirkizan i na Reisen.

## 37-11c — jedan izvor CSS-a za zaglavlje (odluka Kresimira 27. 11. 2026, večer)

**Nalaz:** igra (Next.js, `globals.css`) i stranice Workera (HTML sa servera radi SEO-a, `worker/src/stil.ts`) imale su zaglavlje napisano
dvaput i CSS ručno prepisan – pri svakoj izmjeni razilazili su se (npr. 🌙 skriven samo u igri na 900–1099 px, žuti čipovi na Workeru).
Odluka: „napravi tako da worker uzme uvijek taj isti css i prekopira ga sebi u svoj stil“.

**Izvedba (Claude):**
- **`web/app/kopf.css`** – jedini izvor za zaglavlje (`.kopf`, `.marke`, `.kopf-info`, `.thema`, `.konto-knopf` …), navigaciju (`.navi`,
  `.navi-icon`) i čipove (`.dp-chips` – red liga). Igra je uvozi u `app/layout.tsx` (prije `globals.css`); pravila su maknuta iz `globals.css`.
- **Worker** pri deployu (`scripts/vorbereiten.mjs`) kopira `kopf.css` u `daten.kopfCss`, a `src/stil.ts` ga ubacuje u `/de/reisen/stil.css`;
  vlastita pravila zaglavlja i `.pillen` uklonjena, HTML reda liga koristi `class="dp-chips"`. Worker preuzima i ljestvice (`:root` s `--fs-*`,
  `--r-*`, **`--stupac`**) uz boje.
- **Širina:** `--stupac: 980px` u `globals.css` (`:root`) – jedino mjesto; igra (`.seite.ohne-karte`) i Worker (`.kopf`, `.inhalt`) ga koriste.
  Mobitel: oboje 560 px.
- `html { scrollbar-gutter: stable }` – stranica s trakom za pomicanje i bez nje ima isti stupac (prije ~15 px pomaka).
- 🌙 na računalu uvijek vidljiv (pravilo „skrij na 900–1099 px“ uklonjeno – izbornik liga više nije u zaglavlju); na mobitelu kao prije.
- `tsc` (web, worker) ✓. Igra nije pokretana. Sigurnosne kopije: `B_App/_tmp/vor_37_11c/`.

**Pravilo odsad:** zaglavlje, navigacija i čipovi mijenjaju se **samo u `web/app/kopf.css`**; HTML zaglavlja u Workeru (`seiten.ts` `rahmen`)
mora imati iste klase kao komponente igre (`Kopf`, `SpielKopf`, `Navi`).

**Za Kresimira:** `npm run build` (web/) → `npm run deploy` (worker/ – sam preuzme `kopf.css`). Test kao 37-11b, uz: 🌙 vidljiv i u igri i na Workeru;
red liga tirkizan na Reisen i Bahnhöfe; dugačka i kratka stranica – stupac na istom mjestu.

## 37-11d — vozila na stranicama Workera kao u igri (odluka Kresimira 27. 11. 2026: „treba imati iste ikone i kasnije logo ako je prodano“)

**Gdje:** samo blok **„Deine Fahrt“** na stranici dana u Reisen (vidi ga igrač koji je taj dan vozio na tom uređaju; puni ga
`worker/src/klient.ts` u pregledniku). Prije: emoji vozila.

**Izvedba (Claude):**
- Uz vlastiti odgovor: slika vozila iz Blendera (`/fahrzeuge/<id>.webp`, 34 px kao odgovori u igri); **prodano vozilo toga dana = logo partnera
  u krugu** + ime i „Anzeige“ uz odgovor (poveznica `rel="sponsored"`, klik se broji kao u igri – `sponsor_klick`). Zakupi: `public.sponsoren`
  (anon), po datumu dana – isto pravilo kao `lib/sponsoren.ts`.
- „Alle Antworten“: slika vozila po rijetkosti, bez loga (kao `spiel/Antworten.tsx`).
- Slika ili logo koji se ne učita → slika vozila / emoji (kao `FahrzeugBild`). Kratki redak „Deine Fahrt gestern“ na `/de/reisen/` ostaje bez vozila.
- Stil `.fz-bild`, `.fz-logo`, `.sponsor`, `.sp-anzeige` premješten u zajednički `web/app/kopf.css` (jedan izvor); u `stil.ts` samo raspored retka.
- Tekstovi: postojeći `fahrzeug.*`, `sponsor.anzeige`, `sponsor.titel` (preko cfg) – bez novih ključeva.
- `tsc` (web, worker) ✓, sintaksa `KLIENT_JS` ✓, `texte:pruefen` ✓. Sigurnosne kopije: `B_App/_tmp/vor_37_11d/` (složene naknadno iz obrnutih
  izmjena – kopiranje prije izmjene nije uspjelo; `globals.css`: vidi `globals.css.NAPOMENA.txt`).

**Za Kresimira:** `npm run build` (web/) → `npm run deploy` (worker/). Test: odvozi današnji dan → u igri „Reisen“ → stranica dana (ili sutra
„Gestern“ → „ansehen“) → „Deine Fahrt“: slike vozila; vozilo s testnim zakupom (Partner) pokazuje logo + „Anzeige“; „Alle … Antworten“ sa slikama.


# 56 — Sprint: Sučelje glavne igre po zlatnim pravilima (temelj izgleda i zajedničke komponente)

> **Stanje:** nalaz i plan (2. 12. 2026, Claude iz koda – bez preglednika). Povod: Kresimir – „sve je ispalo nabacano bez uvažavanja zlatnih
> pravila UX-a; admin app je puno profesionalnija od glavne igre koju bi svi trebali igrati“.
> Pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1). Kasnije vizualni pregled svih ekrana (ChatGPT u work modu,
> kad budu pitanja i još tri zemlje) – ovaj sprint je temelj da taj pregled ima na čemu raditi.
> Već izvedeno: 56-01 (zajedničke komponente `ui/AbcdAntworten`, `ui/KartenFeld`, `ui/EnterTaste`; Lernen razdvojen u `components/lernen/`),
> 56-02 (karta gore, landscape – vidi Sprint 52 › 10.16–10.17).

## 1. Zašto admin djeluje profesionalnije (izmjereno u kodu)

| Mjera | Admin (`admin-app/app/admin.css`) | Glavna igra (`web/app/globals.css`) |
| --- | --- | --- |
| Redaka stila | 283 | **1.770** (+ `kopf.css` 104) |
| Različitih zaobljenja (`border-radius`) | **5**, sva iz varijabli (`--r-s/m/l/pill`) | **22** (12 px ×38, 999 px ×28, 10 px ×16, 8 px ×13, 14 px ×11 …) – varijable postoje, ali se rijetko koriste |
| Različitih razmaka (`gap`) | 17 | **29** (ljestvica `--sp-1…5` postoji, gotovo se ne koristi) |
| Tvrde boje izvan varijabli | 22 | **158** |
| `min-height` ispod 44 px | 3 | **20** (pravilo 1.2: dodirna površina ≥ 44 px) |
| Slova ispod 12 px | 1 | 4 (+1 u `kopf.css`) |
| Stil u kodu (`style={{…}}`) | **1** | **46** |
| Ljuska / raspored | jedna (`Shell`): zaglavlje, 4 grupe, kartice | svaki prikaz svoj raspored i svoja obitelj klasa (`duell-*`, `lernen-*`, `erf-*`, `aa-*`, `fg-*`, `bb-*` …) |
| Gumbi | 3 oblika (`a-knopf`, `.haupt`, `.klein`) | **13 kombinacija** (`knopf`, `haupt`, `gross`, `klein`, `gruen`, `fg-rot`, `knopf-pille`, `fb-fahren` …) |
| „Čipovi“ / filteri | jedan oblik | **4 zasebne izvedbe istog** (`erf-filter`, `aa-filter`, `lernen-sprachen`, `lernen-linien`) |

**Zaključak:** admin je složen odjednom na nekoliko pravila (varijable + 3 primitivna elementa + jedna ljuska); igra je rasla sprint po sprint i
svaki je ekran dobio vlastite mjere. To se vidi kao „nabacano“ – kršenje **dosljednosti** (Nielsen 4), **Gestalt** (razmaci/grupiranje) i
mjerila projekta (44 px, varijable).

## 2. Plan (mali podsprintovi; ponašanje igre se ne mijenja, samo izgled postaje dosljedan)

| Korak | Što | Rizik |
| --- | --- | --- |
| **56-03 Temelj** | Svaka boja, zaobljenje i razmak iz varijabli: zaobljenja na **4 vrijednosti** (`--r-s` 8 · `--r-m` 12 · `--r-l` 14–16 · `--r-pill`), razmaci na ljestvicu `--sp-*`, tvrde boje → varijable (i boje linija Lernena u varijable); dodirne površine ≥ 44 px; slova ≥ 12 px | mali – vrijednosti se zaokružuju na najbližu ljestvicu |
| **56-04 Primitivi** | Zajedničke komponente po uzoru na admin: `Karte` (kartica), `Abschnitt` (naslov odjeljka), `Chips` (filter/izbor – zamjenjuje 4 izvedbe), `Kacheln` (pločice s brojkama), `Zeile` (redak popisa), `Knopf` u **4 oblika** (glavni · obični · mali · opasni), stanja `Laedt` / `Leer` / `Fehler` | srednji – svaki ekran prelazi na primitive |
| **56-05 Ekrani** | Heute, vožnja i rezultat, Tagesbilanz, Duell, Lernen, Fahrgast, Freunde, Statistik – isti obrazac stranice: karta gore (gdje je), **jedan `h1`**, odjeljci kao kartice, glavna radnja uvijek vidljiva; najprije 360 px (pravilo 1.8), zatim računalo; ukloniti `style={{…}}` gdje nije dinamično | srednji |
| **56-06 Tekst** | Prolaz po pravilu 1.7 (svaka riječ mora zaslužiti mjesto), ⓘ gdje treba (1.9) | mali |
| **56-07 Vizualni pregled** | snimke s mobitela i računala (Kresimir / ChatGPT work mode) → nalazi s težinom 0–4 → ispravci | – |

### 56-03 izvedeno (2. 12. 2026, samo `web/app/globals.css`; kopija prije: `web/_tmp/sprint56-03-vorher-2026-12-02/`)

| Mjera | Prije | Poslije |
| --- | --- | --- |
| Zaobljenja | 22 vrijednosti | samo varijable: `--r-xs` 4 (novo, sitni detalji) · `--r-s` 8 · `--r-m` 12 (i bivših 10) · `--r-l` 14 (i 16/18/20) · `--r-pill`; krugovi 50 % |
| Razmaci (`gap`) | 29 vrijednosti | ljestvica `--sp-1…5` (4→sp-1 · 5/6/8→sp-2 · 10/12→sp-3 · 14/16→sp-4); 0–3 px ostaju za sitne rešetke |
| Tvrde boje | 158 (≈ 100 izvan tema) | 23 namjerne: sjene, Googleov gumb (pravila Googlea), boje medalja/stupnjeva Erfolga, legenda brzine; nove varijable `--auf-gelb`, `--auf-farbe`, `--overlay`, `--pink`, `--k-start`; zelena stanja → `--uspjeh` (#3FAD6A je na bijelom imao kontrast ≈ 2,7 : 1) |
| Dodirne površine < 44 px | 20 | gumbi i čipovi → `var(--tap)`; ⓘ i tekstualni gumbi ostaju sitni u retku, površina ≥ 44 px preko `::after`; ostalo nisu gumbi (stupci grafa, retci) |
| Slova < 12 px | 4 | 0 (`--fs-xs`); oznaka sponzora u legendi sada 12 px – provjeriti na 360 px |

Nije dirano: `kopf.css` (dijeli ga Worker, koji nema sve varijable), boje linija Lernena (kategorijske boje za SVG). Treba: `npm run build:alle` + deploy i pogled
na mobitelu (čipovi su malo viši, razmaci 6 → 8 px).

### 56-04 dio 1 izveden (2. 12. 2026 – gumbi i čipovi; kopija CSS-a prije: `web/_tmp/sprint56-03-vorher-2026-12-02/globals_vor_56-04.css`)

- **Čipovi:** 10 zasebnih izvedbi (`erf-filter`, `aa-filter`, `lernen-sprachen`, `liga-legende`, `gruppe-themen`, `st-mass`, `fb-favoriten`, `vergleich-tabs`,
  `liga-tage` …) s **5 različitih izgleda „odabrano“** (žuto, tamno, tirkizno, obrub, žućkasto) → jedna klasa **`.chips`**: 44 px, pill, odabrano = tamna
  ispuna (kao kartice admina); žuta ostaje samo za glavnu radnju. Stare klase ostaju samo za razmak/raspored. Nekorišteni `lernen-linien` uklonjen.
- **Gumbi:** `.knopf` svugdje ≥ 44 px; četiri oblika – obični · `.haupt` · `.klein` · **`.gefahr`** (novo, zamjenjuje `fg-rot`: brisanje računa, uklanjanje iz lige);
  `.gross` samo za glavnu radnju zaslona, `.gruen` = Abo.
- Sljedeće (dio 2): kartica, naslov odjeljka, pločice s brojkama kao komponente – uz pogled na snimke.

### 56-04 dio 2 izveden (3. 12. 2026 – kartica, odjeljak, pločice; kopija CSS-a prije: `web/_tmp/sprint56-03-vorher-2026-12-02/globals_vor_56-04b.css`)

Po uzoru na admin (`a-karte`, `a-block`) – primitivi kao klase u `globals.css`, stare klase ostaju uz njih samo za raspored:
- **`.kasten`** – jedna kartica: ploha, tanki obrub, `--r-l`, **bez sjene** (sjena ostaje karti i plutajućim elementima), unutarnji rub 12 px (mobitel 8/12).
  **`.kasten.betont`** – poziv na radnju (žuti obrub): So geht's, Heute-Duell, pozivnica u ligu. Prešli: Konto/Fahrgast kutije, Abo, Meldungen, Fahrscheine,
  Duell-profil, Bahnpunkte-saldo, „Im Vergleich“, kartica linije u Lernenu (11 zasebnih definicija kartice → 1).
- **`.abschnitt-titel`** (h2, `--fs-m`, podebljano) + komponenta **`ui/Abschnitt.tsx`** – naslovi odjeljaka umjesto `h3.abstand` i `h4` u Erfolgima
  (Deine Bilanz, Deine Fahrten, Mitspieler, Ligen, grupe Erfolga …). Stranica ima jedan `h1`, odjeljci su `h2`.
- **`.kacheln` / `.kachel`** + komponenta **`ui/Kachel.tsx`** – jedna pločica s brojkom (broj `--fs-l`, natpis 12 px, ≥ 44 px; s `onClick` gumb):
  zamjenjuje `stat-kacheln`, `st-kachel`, `stat-karte`, `dp-kacheln`, `lernen-zahlen` (5 izvedbi s različitim veličinama broja i sjenama → 1);
  `.kacheln.breit` = 5 u retku od 560 px. Lokalna `Kachel` iz Statistike uklonjena.
- Provjereno lokalno (Chrome, 390 px i 1280 px): Start, vožnja, Danas, Fahrgast, Erfolge, Lernen, Regeln – bez grešaka u konzoli. **Statistik, Freunde, Duell
  lokalno su prazni (trebaju server)** – pogledati nakon objave.

### 56-05 ostali ekrani – odluke Kresimira 3. 12. 2026 i izvedeno

- Mehanički dio već čist: svaki prikaz ima jedan `h1` (`Pfad` / `ansicht-titel`), preostali `style={{…}}` su dinamični (karta, boje igrača, boja linije).
- **Lernen (odobreno):** otvorena samo tarifna zona u kojoj se uči (`aktuelleStation`), ostale jedan redak „▸ Tarifzone A2 · 0 von 195 gelernt“ koji se otvara dodirom
  (`lernen/Uebersicht.tsx`, bez novih tekstova).
- **Erfolge (odobreno):** kod filtra „Alle“ po grupi osvojeni + jedan sljedeći, ostali iza „+ N weitere“ (novi ključ `erfolge.weitere` de/hr/en);
  „Erreicht“ / „Offen“ i dalje pokazuju sve. Na 390 px stranica 2.729 → 2.050 px.
- **Start – vozila u ⓘ:** ne sada (veže se uz ideju „bez izbora kolodvora na početku“ – razgovor).
- **Statistik / Freunde / Duell:** prijedlog nakon objave, po Kresimirovim snimkama (lokalno prazni).

### Pregled snimaka s mobitela (2. 12. 2026) – odluke Kresimira i izvedeno

- Ispravljeno: izbornici jezika u Fahrgastu širi od kartice (3) · prazan stupac ispred odgovora nakon uklanjanja slova – ✓/✗ sada desno (2) ·
  odabrana liga u Fahrtenbuchu žuta → tamna kao čip (2).
- **A (odluka):** na Danas jedan žuti gumb – „Pokreni duel“; „Podijeli rezultat“ običan gumb. Kresimir: ekran Danas je pretrpan opcijama – **mora se preraditi** (prijedlog niže, 56-05a).
- **B (odluka):** „svaka riječ u sučelju mora imati smisla“ – tekstovi Lernena očišćeni (de master → hr, en; 12 ključeva: uvod jedna rečenica, „Vozi do: …“,
  zona bez dvostrukog brojanja stanica, kraće poruke kontrole, „Na dva jezika“ …).
- **C, D (odluka):** gumb vožnje kraći; kartica pretplate – naslov i datum lijevo, „Upravljaj“ desno u istom redu.
- **Opći dojam (Kresimir):** na mobitelu se razbacujemo površinom → blok „kompaktniji mobitel“ (< 600 px): naslovi i tekst pitanja manji (`--fs-l` 1,05, `--fs-xl` 1,2 rem),
  gumbi odgovora 44 px umjesto 52, manji razmaci i unutarnji rubovi; sitna slova ostaju ≥ 12 px („ne trebaju bubice od slova“).

### 56-05a Ekran Danas nakon vožnje – **odobreno i izvedeno 2. 12. 2026** („složi po prijedlogu“; kopija prije: `web/_tmp/sprint56-03-vorher-2026-12-02/Tagesbilanz_vor_56-05a.tsx.txt`)

Izvedeno: Podijeli u kartici rezultata (vlastiti redak, desno) · jedini žuti gumb „Pokreni duel“ · red čipova „Regio danas: ✓ Nord · Ost · West · Pozovi prijatelje“ ·
gost: „Fahrten sichern“ · „natrag na danas“ (stari dan) · Putni dnevnik · **„Više o danu“** (zatvoreno: Bahnpunkte, usporedba, „Otkrij rutu“, karta zemlje,
vozi ponovno, statistika) · partneri **odmah ispod karte** (odluka Kresimira 2. 12.: „važni su“, doseg 37-09). Kompaktne mjere (gumbi odgovora 44 px, razmaci) vrijede i za tablet i računalo
(Kresimir: „i tamo odvlačimo pažnju igrača od najbitnijih radnji“); manja slova naslova/pitanja samo na mobitelu.

Prijedlog (zapis):

Danas je redom: karta · liga + odbrojavanje · kartica rezultata · Podijeli · Pokreni duel · 4 gumba (Pozovi, Regio ×3) · Bahnpunkte · usporedba · prijava ·
„Otkrij prugu“ · Fahrtenbuch · karta zemlje · sponzori · „Vozi ponovno“ – petnaestak blokova jednake težine.

Prijedlog (sve funkcije ostaju, mijenja se samo raspored i težina):
```
[ karta ]
Bundesliga                      nove karte za 3 h
┌ Sylt → Aachen · 914 km           87 % ┐
│ 781 km do Koblenz · 13 polja   [↗ Podijeli] │   ← Podijeli kao mali gumb u kartici rezultata
└──────────────────────────────────────┘
[        ⚔ Pokreni duel        ]                   ← jedina žuta radnja
Regio danas:  (✓ Nord)  (Ost)  (West)  (+ Pozovi)  ← jedan red čipova umjesto 4 velika gumba
▸ Putni dnevnik (otvoren nakon vožnje – Sprint 58)
▸ Više o danu: Bahnpunkte · usporedba · pruga · karta zemlje · vozi ponovno   ← zatvoreno
```

Nakon 56-03 … 56-05 trebaju **snimke** (mobitel 360–414 px i računalo) – Claude ovdje nema preglednik.

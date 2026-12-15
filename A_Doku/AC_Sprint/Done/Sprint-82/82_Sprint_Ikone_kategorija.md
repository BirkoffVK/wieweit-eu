# Sprint 82 – Vlastite ikone kategorija (umjesto emojija)

Složeno 12. 12. 2026 (Claude Code, razgovor s Kresimirom). Status: **dio B (ikone) izveden 12. 12.; dio A izveden 12. 12. – baza i 33 ikone u bucketu U BAZI, kod čeka build/deploy (igra → Worker → admin)**

## Cilj

24 kategorije pitanja (grupe 01–24) **i 9 starih područja** (geografie, natur …) – ukupno **33 kategorije** – dobivaju **vlastite ikone
iz Blendera**. Emoji kategorija nestaje u potpunosti (ni u kodu ni u bazi, ni kao rezerva).
- **Nema ikone → ne pokazuje se ništa** (samo naziv). Tako se odmah vidi da ikona nedostaje (odluka Kresimira 12. 12.).
- **Jedna ikona po kategoriji, ista za sve jezike i sve skupine** – ikona predstavlja našu kategoriju, ne naziv
  (naziv se razlikuje po skupini: „Deutsche Städte & Regionen“, „Hrvatski gradovi …“ – `gruppen_namen` / `gruppen_namen_text`).
- **Bez builda:** ikone u Storageu, upis i zamjena u adminu (kao slike vozila i ikone Erfolga, 78-00j).
- Dva dijela: **A – kod i baza (ova sesija)**, **B – izrada ikona u Blenderu (druga sesija)**. A i B ne ovise jedan o drugome:
  dok ikone nema, igra uz kategoriju pokazuje samo naziv.

## Zatečeno stanje

- Emoji 24 kategorija upisan je u kodu: `web/components/Duell.tsx:61-84` (`THEMEN`), uz 9 starih područja (`BEREICH`: geografie, natur …).
  Nije u bazi, ne uređuje se u adminu – protivno pravilu „sve iz admina“.
- Gdje igrač vidi emoji kategorije: `Duell.tsx` (izbor teme 619, runda 627, pitanje 904, rezultat 994 – `bereichText`),
  `Gruppe.tsx` (77, 195, 299, 451, 530), `Statistik.tsx` (38, 186 – pločica „Znanje“), `Konto.tsx` (koristi `BEREICH`).
- Uzor: vozila – `FahrzeugBild.tsx` (slika `/fahrzeuge/<id>.webp`, pri grešci emoji), Worker `index.ts:85` (`BILD` = erfolge | fahrzeuge
  iz Storagea), admin `BildHochladen.tsx` (WebP ≤ 512 KB, upsert), bucketi `Done/20261210360000_sprint78_00j_storage_erfolge_fahrzeuge.sql`.
- Blender: `A_Doku/AB_Art/blender/` – `ikone.blend`, `render_ikone.py` (scena, `erfolg()`, `fahrzeug()`, `frei()`; izlaz `render/<vrsta>/<id>.png`, 512 px, prozirno).
- 🇪🇺 za grupu 02 ne pristaje SAD-u, Srbiji, BiH, Švicarskoj – nova ikona mora biti neutralna.

---

## DIO A – kod i baza (Claude Code, ova sesija)

### 82-01 Baza: tablica kategorija + bucket

- Nova tablica `public.kategorien`: `kod text primary key check (kod ~ '^([0-9]{2}|[a-z]+)$')`, `art` ('gruppe' | 'bereich'),
  `ikona boolean not null default false` (ima li datoteku u bucketu), `reihenfolge int`, `geaendert timestamptz`. **Bez emojija.**
  Upis 33 retka: 01–24 (art gruppe) i 9 starih područja geografie, natur, essen, sport, kultur, wissenschaft, alltag, offen, regional (art bereich).
- Čitanje za sve (anon, authenticated); `ikona` postavlja admin pri upisu / brisanju slike (`admin_kategorie_ikona(p_kod, p_ima boolean)`, dnevnik `admin_protokoll`).
- Okidač `inhalt_verzija` na tablici (promjena = Worker i kopija igre osvježeni za ≤ 60 s).
- Storage bucket **`kategorien`** (javno čitanje, pisanje samo admin) – isto kao `fahrzeuge` / `erfolge` u 78-00j. Datoteke: `<kod>.webp`
  (01.webp … 24.webp, geografie.webp …).
- Popis kategorija (kod + ikona da/ne) ide igri uz ostale podatke igre (Worker `/daten/…` – bez dodatnog zahtjeva). Igra traži sliku samo
  za kategoriju s `ikona = true` (bez praznih zahtjeva i bez razbijene slike).

### 82-02 Worker: posluživanje ikona

- `BILD` u `worker/src/index.ts`: `erfolge|fahrzeuge|kategorien` → `/kategorien/<kod>.webp` iz Storagea (isti `bildAusStorage`, isti cache).
- Podaci igre (`worker_daten` / `/daten/…`): `kategorien` [{kod, ikona}].

### 82-03 Igra: komponenta `KategorieIkona`

- Nova komponenta (uzor `FahrzeugBild`): `<img src="/kategorien/<kod>.webp">`, veličina kao parametar. **Kategorija bez ikone
  (`ikona = false`) ili slika koja se ne učita → ništa** (bez emojija, bez praznog mjesta). Natpis (`alt`, `title`) = naziv kategorije skupine igrača (`bereichName`).
- `THEMEN` i `BEREICH` (emoji) iz `Duell.tsx` se uklanjaju; naziv kao i sada iz `gruppen_namen` / `duell.thema_*` / `duell.bereich_*`.
- `bereichText` (vraća tekst) se dijeli: **prikaz** = `<KategorieIkona/> naziv` (Duell, Gruppe, Statistik, Konto – sva mjesta iz popisa gore);
  **čisti tekst** (npr. `themenText` u `Gruppe.tsx:77`, dijeljenje, `aria-label`) = samo naziv.
- Statistik pločica „Znanje“ (`Statistik.tsx:186`): ikona najjače kategorije; najjača kategorija bez ikone → ništa. 🧠 ostaje samo kad
  najjače kategorije još nema (to je znak pločice, ne kategorije).
- CSS: jedna klasa za ikonu u retku teksta (poravnanje kao `.fz-bild`), bez novih boja.

### 82-04 Admin: ikone i emoji po kategoriji

- Editor › Grupe (`components/Gruppen.tsx`): uz svaku od 33 kategorije pregled ikone + `BildHochladen bucket="kategorien" ime="<kod>"`
  (proširiti tip bucketa; nakon upisa postavlja `ikona = true`). Ikona je ista za sve skupine – pokazuje se jednom po kategoriji,
  neovisno o izabranoj skupini. 9 starih područja kao zaseban odjeljak ispod 24 grupa.
- Na vrhu: „Ikone: n od 33“ i ⚠️ uz svaku kategoriju bez ikone.
- Tekstovi admina (`admin.kat_*`) u `texte-admin/de-DE.json` + `ui_texte` (de / en / hr).

### 82-05 Provjera i deploy

- `npm run texte:pruefen`; build igre → Worker → admin (Edge se ne mijenja).
- Provjera: bez ikona u bucketu uz kategorije stoji samo naziv (nijedan emoji kategorije nigdje); nakon upisa jedne probne ikone vidi se
  u duelu, grupnom duelu i statistici na hr i de sučelju (ista ikona); admin pokazuje „Ikone: 1 od 33“.

### Odluke (Kresimir 12. 12. 2026)

| # | Pitanje | Odluka |
|---|---|---|
| O1 | 9 starih područja (geografie, natur … iz ed_01) | **Dobivaju nove ikone** kao i 24 grupe (ukupno 33). |
| O2 | Emoji kao rezerva | **Ne.** Emoji kategorija se uklanja; bez ikone se ne pokazuje ništa – nedostatak se vidi odmah. |

---

## DIO B – ikone u Blenderu (druga sesija, Blender MCP)

### 82-B1 Zahtjevi za svaku ikonu ✅ 12. 12. 2026

- **33 ikone**: `01.webp` … `24.webp` (grupe) i `geografie.webp`, `natur.webp`, `essen.webp`, `sport.webp`, `kultur.webp`,
  `wissenschaft.webp`, `alltag.webp`, `offen.webp`, `regional.webp` (stara područja) – ime datoteke = šifra kategorije.
- **512 × 512 px, prozirna pozadina, WebP, ≤ 512 KB** (admin ne prima drugo).
- **Isti stil kao vozila i Erfolgi** – postojeća scena `A_Doku/AB_Art/blender/ikone.blend` i `render_ikone.py` (svjetlo, kamera, materijali);
  nova funkcija npr. `kategorie(kod)`, izlaz `render/kategorien/<kod>.png`, pa pretvorba u WebP.
- **Bez teksta, slova, brojeva i zastava** – ista ikona za sve jezike i zemlje (DE, AT, CH, HR, UK, RS, BA, US, FR, IT, CA …).
- **Čitljivo na 22–40 px** (duel i statistika prikazuju malu ikonu): jedan jasan predmet, jaka silueta, malo detalja.
- Svih 33 kao jedan komplet: ista veličina predmeta u kadru, isti kut kamere; boja po kategoriji dosljedna (paleta po izboru druge sesije, uz pregled Kresimira).

### 82-B2 Kategorije i prijedlog motiva ✅ 12. 12. 2026

Naziv je opći (njemački / hrvatski naziv u igri je samo orijentacija – sadržaj kategorije je isti u svim zemljama, samo za vlastitu zemlju).

| Kod | Kategorija (de / hr) | Prijedlog motiva (neutralno) | Danas |
|---|---|---|---|
| 01 | Städte & Regionen / Gradovi i regije (vlastite zemlje) | obris grada (nekoliko zgrada, toranj) | 🏙️ |
| 02 | Nachbarn & Europa / Susjedi i Europa | globus | 🇪🇺 |
| 03 | Verkehr, Bahn & Autobahn / Promet, željeznica i autocesta | lokomotiva ili prometni znak | 🚆 |
| 04 | Natur, Berge & Gewässer / Priroda, planine i vode | planina s jezerom | ⛰️ |
| 05 | Reisen & Urlaub / Putovanja i odmor | kofer | 🧳 |
| 06 | Handwerk, Werkzeuge & Baustelle / Zanat, alati i gradilište | čekić (ili čekić + ključ) | 🔨 |
| 07 | Berufe & Arbeitswelt / Zanimanja i svijet rada | aktovka | 💼 |
| 08 | Haushalt, Küche & Garten / Kućanstvo, kuhinja i vrt | kuća s vrtom | 🏡 |
| 09 | Essen, Trinken & Supermarkt / Hrana, piće i supermarket | košarica za kupnju | 🛒 |
| 10 | Auto, Technik & Garage / Auto, tehnika i garaža | automobil | 🚗 |
| 11 | Gesundheit, Körper & Apotheke / Zdravlje, tijelo i ljekarna | kapsula ili srce | 💊 |
| 12 | Kleidung, Mode & Accessoires / Odjeća, moda i dodaci | majica | 👕 |
| 13 | Fernsehen, Serien & Kino / Televizija, serije i kino | filmska klapa | 🎬 |
| 14 | Musik & Festivals / Glazba i festivali | nota ili slušalice | 🎵 |
| 15 | Kindheit, Schule & Spiele / Djetinjstvo, škola i igre | plišani medvjed | 🧸 |
| 16 | Digitales, Internet & Gaming / Digitalno, internet i gaming | igraći kontroler | 🎮 |
| 17 | Traditionen, Feste & Jahreszeiten / Tradicije, blagdani i godišnja doba | bor ili poklon | 🎄 |
| 18 | Fußball & Liga / Nogomet i liga | nogometna lopta | ⚽ |
| 19 | Sportarten & Olympia / Sportovi i Olimpijske igre | medalja (bez olimpijskih krugova – zaštićeni znak) | 🏅 |
| 20 | Tierwelt & Haustiere / Životinjski svijet i kućni ljubimci | šapa | 🐾 |
| 21 | Pflanzen, Bäume & Wald / Biljke, drveće i šuma | stablo | 🌳 |
| 22 | Wissenschaft, Chemie & Weltall / Znanost, kemija i svemir | teleskop ili tikvica | 🔭 |
| 23 | Geschichte & Politik / Povijest i politika | stup (antički) | 🏛️ |
| 24 | Sprache, Redewendungen & Bücher / Jezik, izreke i knjige | knjige | 📚 |

Stara područja (moraju se jasno razlikovati od grupa sa sličnom temom – npr. `sport` ≠ 18 / 19, `natur` ≠ 04 / 21):

| Kod | Područje (de / hr) | Prijedlog motiva (neutralno) | Danas |
|---|---|---|---|
| geografie | Geografie / Geografija | karta s iglom | 🗺️ |
| natur | Natur / Priroda | list | 🌿 |
| essen | Essen / Hrana | tanjur s priborom | 🍽️ |
| sport | Sport / Sport | zviždaljka ili štoperica | ⚽ |
| kultur | Kultur / Kultura | kazališne maske | 🎭 |
| wissenschaft | Wissenschaft / Znanost | mikroskop | 🔬 |
| alltag | Alltag / Svakodnevica | šalica | 🏠 |
| offen | Offen / Otvoreno | kocka | 🎲 |
| regional | Regional / Regionalno | oznaka mjesta (pin) | 📍 |

### 82-B3 Predaja ✅ 12. 12. 2026 (upis u bucket čeka pregled i 82-01 / 82-04)

- PNG (512) u `A_Doku/AB_Art/blender/render/kategorien/`, WebP za upis u istoj mapi (`webp/`), pregled kompleta na svijetloj i tamnoj
  pozadini (`render/_kategorien.png`, `_kategorien-tamno.png`) – kao `pregled-sve.png`.
- Kresimir pregleda komplet, zatim upis u adminu (Editor › Grupe, nakon 82-04) – ili ga druga sesija upiše u bucket `kategorien`
  kad je 82-01 izveden.
- Scena i skripta ostaju u `A_Doku/AB_Art/blender/` (nova kategorija = nova ikona istim putem).

### Izvedeno – dio B (12. 12. 2026, Claude Code, Blender 5.2 preko MCP-a)

- **Motivi** (`ikone_svg.py`, rječnik `KATEGORIEN`, izlaz `svg/kategorien/<kod>.svg`): kao u tablici 82-B2, uz ove izbore:
  03 prednji dio vlaka na tračnicama, 06 samo čekić, 11 kapsula, 14 dvije note, 15 glava plišanog medvjeda s leptir-mašnom,
  17 bor sa zvijezdom, 19 medalja s vrpcom (bez zvijezde i krugova), 22 tikvica sa zvjezdicama, 23 antički hram, 24 tri knjige i jedna nagnuta;
  geografie karta s iglom, natur list, essen tanjur s vilicom i nožem, sport zviždaljka, kultur dvije kazališne maske, wissenschaft mikroskop,
  alltag šalica s parom, offen kocka (5), regional igla s kućicom. Bez teksta, brojeva i zastava.
- **Stil** (`render_ikone.py`, `kategorie(kod)`; sve odjednom `kategorien()`): ista scena, kamera i svjetlo kao vozila – disk u boji
  kategorije + izdignut simbol (bijela / žuta / tamna). Boje: 24 grupe na krugu boja bez žute (01 plava, susjedne šifre udaljene),
  9 starih područja prigušeni tamniji tonovi – vidi se da su stari skup (`KATEGORIE_FARBE`).
- **Datoteke:** PNG 512 × 512, prozirno – `A_Doku/AB_Art/blender/render/kategorien/<kod>.png` (33); WebP 512 × 512 s prozirnošću,
  kvaliteta 90, ≈ 18 KB (najveća 18,5 KB, granica 512 KB) – `render/kategorien/webp/<kod>.webp` (33);
  pregled `render/_kategorien.png` i `render/_kategorien-tamno.png` (8 u retku, 24 grupe pa 9 područja).
- Ponovno: `py -3 ikone_svg.py`, zatim u Blenderu `exec(open(r"…\render_ikone.py").read())` i `kategorien()`.
- **Otvoreno:** pregled kompleta (Kresimir) → upis u bucket `kategorien` (admin Editor › Grupe nakon 82-04, ili druga sesija nakon 82-01).

---

## Redoslijed

82-01 → 82-02 → 82-03 → 82-04 → 82-05 (A, ova sesija); B paralelno u drugoj sesiji. Upis ikona moguć čim su 82-01 i 82-04 deployani.

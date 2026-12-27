# Nastavak – pregled ekrana igre i Sprint 106 (stanje 26. 12. 2026. navečer)

> **Stanje 27. 12. 2026. navečer: pregled je ZAVRŠEN.** Sve što je u ovom dokumentu bilo otvoreno (računi s probom, lige, dueli, osam jezika, Statistik i Lernen s probom, katalog na računu) pregledano je i upisano u izvještaj (odjeljci 5.1–5.6, 171 slika) i u Sprint 106 (106-01…106-17, pitanja P1–P13). Jedina blokada: klasični duel ne kreće (106-01). Ovaj dokument ostaje kao zapis stanja 26. 12.
> **Brojevi podsprintova u ovom dokumentu su novi** (27. 12. prenumerirano po redoslijedu izvedbe; stari → novi broj piše na početku Sprinta 106). Podsprintovi 106-01, 106-06 i 106-08 … 106-11 nastali su 27. 12. i ovdje nisu opisani; 106-05, 106-13 i 106-14 nastali su iz Krešimirovih odluka o pitanjima (sva pitanja P1–P13 odgovorena 27. 12.).

Jedan dokument za nastavak 27. 12. Sve što je do sada nađeno i sve što još treba napraviti.
Tablice po ekranima (41 mobilno, 14 široko, 52 igre s vremenima) ostaju u izvještaju, da ne postoje dva izvora:

- Izvještaj: [Pregled-ekrana-2026-12-26/IZVJESTAJ.md](Pregled-ekrana-2026-12-26/IZVJESTAJ.md)
- Sprint: [Sprint-106/106_Sprint_Popravci_nakon_pregleda_ekrana.md](Sprint-106/106_Sprint_Popravci_nakon_pregleda_ekrana.md)
- Slike: mapa `Pregled-ekrana-2026-12-26/` (66 PNG; broj slike = početak naziva datoteke)

## 1. Zadatak

Krešimir, 26. 12.: još jednom detaljno pregledati igru WieWeit? – sve ekrane: otvaraju li se ispravno, radi li sve dovoljno brzo i mogu li se otvarati lige. Spremiti slike ekrana. Ako treba popravaka, napisati sljedeći sprint (106). **Popravci se ne izvode, samo opisuju.**

Dvije dopune istog dana:

1. **Pet probnih računa** (ne jedan), svaki sa 7 dana probe. Lige posebno isprobati sa svih pet zajedno. Račune nakon pregleda **ne brisati**.
2. **Zastave:** zastava mora odgovarati zemlji, ne jeziku (Moldavija je dobila rumunjsku, Crna Gora srpsku). Izbornik jezika i jezične postavke ostaju kakvi jesu. Samo zapisati za sprint.

Gdje: `https://test.wieweit.com` (objavljena igra, prava baza), ugrađeni preglednik, mobilno 375 × 812 i široko 1440 × 900.

## 2. Stanje

| Dio | Stanje |
|---|---|
| Ekrani kao gost, mobilno (41 ekran) | ✅ gotovo |
| Ekrani kao gost, široko (14 ekrana) | ✅ gotovo |
| Katalog: otvara li se svaka igra (52 igre, gost) | ✅ gotovo – sve se otvaraju |
| Zastave po zemlji (dopuna 2) | ✅ provjereno i upisano u 106-04; fale još lige i ljestvice |
| Izvještaj i Sprint 106 (tada osam podsprintova: 106-02, 03, 04, 06, 11, 12, 13, 14) | ✅ napisano, prijedlog – ništa nije izvedeno |
| Pet probnih računa, proba 7 dana | ⏳ **čeka pet adresa e-pošte i kodove** |
| Pregled s računom (Konto, Abo, Statistik, Lernen s probom, Duell, vožnja široko) | ⏳ čeka račune |
| Lige s pet računa zajedno | ⏳ čeka račune |
| Katalog na računu s probom | ⏳ čeka račune |

U kodu i u gitu ništa nije mijenjano. Nastali su samo dokumenti i slike u `A_Doku/AC_Sprint/`.

## 3. Što je nađeno (gost)

### Radi

Sve se otvara. Nijedan ekran nije prazan ni srušen, nijedan zahtjev prema bazi nije odbijen. Vožnja dana prolazi do kraja (8 pitanja, karta, bilanca, Fahrtenbuch). Svih 52 igre iz kataloga (1 KO, 12 IR, 39 nacionalnih) pokazuju današnji polazak i gumb za polazak. Pravne stranice, `/cancel/`, `/withdraw/`, `/pricing/`, Reisen, kolodvor i javni Erfolgi otvaraju se za 0,1–1,4 s. U širokom prikazu nijedan ekran nema vodoravno pomicanje.

### Ne radi kako treba – Sprint 106

| # | Greška | Gdje u kodu | Slike |
|---|---|---|---|
| 106-02 | Izbor zemlje pri prvom dolasku i izbor jezika u Lernenu izlaze izvan zaslona na 375 px (prozor 399 px, desni stupac odrezan) | `web/app/globals.css:842–847` (`1fr 1fr` → `minmax(0, 1fr)`) | 01, 19 |
| 106-03 | Nazivi zemalja i jezika: kodovi umjesto naziva (AM, AZ, GE; `at, chd, chf, us, au, cae, caf` …), krivi nazivi („中文“ za švicarski talijanski, „Sanskrit“ za Čile, „Korsisch“ za Kolumbiju, „فارسی“ za Peru), miješano njemački i izvorni nazivi, na Workeru dijelom engleski | `web/lib/texte.ts:294–341`, `web/lib/liga.ts:303–311`, `web/components/lernen/LernenUvod.tsx`, `worker/src/texte.ts:130–151` | 01, 19, 41, 42 |
| 106-04 | Zastava se slaže iz jezika igre, ne iz zemlje (tablica dolje) | `web/components/SpielZnak.tsx:10`, `Willkommen.tsx:95`, `web/lib/liga.ts:427` (zemlja već postoji u `zemljaIgre()`, `:278`), `worker/src/seiten.ts:143` | 01, 42, 65, 66 |
| 106-16 | Tri ikone na javnoj stranici Erfolga ne postoje (404): `weichensteller.webp`, `schnellzug.webp`, `fehlerfrei.webp` | sadržaj Erfolga (admin) ili `web/public/erfolge/` | 28, 56 |
| 106-07 | Brzina – vidi „Sporo“ dolje | `web/components/Spiel.tsx`, `web/lib/server.ts:232–266, 324`, Edge `fahrt`, SQL `meine_favoriten` | 24, 36, 48, 49 |
| 106-12 | Natpisi kolodvora na karti vožnje se preklapaju; oblačić „Wie weit komme ich?“ pokriva km | `web/components/spiel/`, `web/components/Teile.tsx:138` | 05, 07, 08, 46 |
| 106-15 | Čarobnjak Fahrgasta piše 1 / 3, pokaže 2 koraka i pojavi se opet nakon novog otvaranja; ❓ → Weiche gostu otvori Duell bez vodiča | `web/components/Vodic.tsx:23–94, 107–123` | 43, 45, 50 |
| 106-17 | Sitnice: polje datuma na `/cancel/` preko natpisa; tablica `/pricing/` na mobitelu; prazan naslov „Fahrscheine“; četiri kartice igara na 375 px; `<html lang>` ne prati jezik sučelja; podnožje preko krajolika u širokom; čipovi na Reisen; Fahrtenbuch s naslovom „Statistik“ | `worker/src/stil.ts:126–132`, `worker/src/vertrag.ts:43`, `web/components/Fahrgast.tsx:129`, `web/lib/texte.ts:209`, `worker/src/seiten.ts` | 15, 33, 34, 40, 47, 54 |

Svaki podsprint u dokumentu sprinta ima opis greške, uzrok, datoteke, slike i što znači „gotovo“.
Redoslijed izvedbe = redoslijed brojeva (vidi Sprint 106).

### Zastave (106-04)

Pogođeno je svih pet zemalja u katalogu kojima se zemlja i jezik igre razlikuju:

| Zemlja | Jezik igre | Pokazuje | Treba |
|---|---|---|---|
| Moldavija | `ro-RO` | 🇷🇴 | 🇲🇩 |
| Crna Gora | `sr-RS` | 🇷🇸 | 🇲🇪 |
| Kosovo | `sq-AL` | 🇦🇱 | 🇽🇰 |
| Irska | `en-GB` | 🇬🇧 | 🇮🇪 |
| Belgija | `nl-NL` | 🇳🇱 | 🇧🇪 |

- U redu su Austrija, Švicarska i ostale 32 zemlje. Luksemburg, Cipar, Malta i Island nemaju nacionalnu igru u katalogu.
- Vidi se: izbor zemlje pri prvom dolasku, treća zastavica u zaglavlju, kartica „Land“ na naslovnici, izbornik „Alle Länder“. Fahrgast → Meine Spiele i zaglavlje stranica Workera koriste isti kod, ali nisu posebno snimljeni.
- Ne dirati: izbornik jezika sučelja (`SprachKnopf.tsx`), redak „Duell: 🇩🇪 Deutsch“, parove jezika u Lernenu.
- **Još treba:** pogledati zastave u ligama i na ljestvicama (u dijelu s računima) i dopisati u 106-04.

### Sporo (više od 2 s)

Uzrok je gotovo uvijek Edge funkcija `fahrt` (čitanje današnje vožnje), koja se zove pri svakom otvaranju igre i traje 0,1–2,6 s.

| Ekran | Vrijeme | Što traje |
|---|---|---|
| `/ko-eu/` | 3,5 s | `fahrt` 2163 ms |
| Duell, hladno, široko | 3,3 s | `fahrt` 2627 ms |
| `/de/` nakon izbora zemlje | 2,9 s | `verzija.json` 515 ms, `fahrt` 739 ms |
| Statistik, hladno | 2,7 s | `fahrt` 1977 ms, `meine_favoriten` 1713 ms |
| `/cz/` | 2,6 s | zbroj više zahtjeva, uzrok nije izdvojen |
| `/ir-jie/` | 2,5 s | isto |
| Lernen, hladno, široko | 2,4 s (jednom „Lädt …“ dulje od 3 s) | `fahrt` 1860 ms |
| `/ua/` | 2,3 s | zbroj više zahtjeva |
| `/be/` | 2,2 s | zbroj više zahtjeva |
| Prvi odgovor u vožnji | 2,0 s | `fahrt` 1468 + 1126 ms |

Daljnji odgovori u vožnji: 0,7–1,1 s. Ostale igre iz kataloga: 0,6–1,9 s.

### Pitanja za Krešimira (odluke, ne greške koda)

- **P1** Bilanca: na kartici „Paderborn · 416 km“, u zaglavlju vožnje i Fahrtenbuchu „Bad Pyrmont“. Što je točno mjesto za 416 km?
- **P2** `/de/reisen/` piše „Tag 2605“, igra „Tag 11“. Treba li isti broj?
- **P3** `/` vodi novog posjetitelja na `/ir-dach/`, prije izbora zemlje. Namjerno?
- **P4** Otvaranje adrese druge igre mijenja jezik sučelja i „moje igre“ gosta. Namjerno i za igrača koji samo slijedi tuđu poveznicu?
- **P5** Sadržaj: polasci 26. 12. bili su Луганськ (`/ua/`) i გალი (`/ge/`) – mjesta na okupiranom području; „Montabaur“ odbijen za „Stadt an Autobahn“. Samo napomena.
- **P6** Čarobnjaci: nakon prve vožnje dva zaredom; oblačić „Alle Anleitungen findest du hier“ vraća se pri svakom otvaranju dok se ne zatvori; ukrasni avion i leptir prelaze preko teksta.

## 4. Što ostaje – redom

### 4.1 Što treba od Krešimira

**Pet adresa e-pošte**, sve odjednom (može i Gmail s plusom: `ime+ww1@…`, `ime+ww2@…` …). Kodovi stižu jedan po jedan: za svaku adresu Claude u igri zatraži kod i javi „kod za račun N“, a Krešimir ga prepiše iz poruke. Claude ne čita poštanski sandučić.

### 4.2 Otvaranje pet računa

Za svaki račun: Fahrgast → Konto & Abo → kvačica 16+ → adresa → „Code senden“ → kod → Fahrgast → Abo → „7 Tage gratis testen“ (RPC `probe_starten`, gumb u `web/components/Abo.tsx:141`).
Zapisati u izvještaj (odjeljak 6, tablica „Pet probnih računa – OSTAJU“): adresa, Fahrgast-Nr., proba do. Bez napomene o uklanjanju.

### 4.3 Pregled s računom (mobilno i široko, slike od broja 67)

- prijava kodom i vrijeme prijave
- Fahrgast: profil i ime, zavičaj, Konto (prikaz „Weiteren Anmeldeweg hinzufügen“ – samo prikaz; spajanje dvaju računa isprobava Krešimir sam), Abo s probom, podaci, jezik sučelja
- Fahrtenbuch, Erfolge, Statistik s probom (sva tri taba)
- Lernen s probom: otvaraju li se sve linije i stanice (bez probe: „Zahlen“, 1 i 2)
- Duell i Skretnica između dva probna računa, koliko ide
- vožnja u širokom prikazu (npr. `/ko-eu/` na računu)

### 4.4 Lige s pet računa zajedno

- račun 1 osnuje Freundesligu; računi 2–5 uđu pozivnicom – dva kodom, dva poveznicom
- tablica lige nakon ulaska svih pet
- granice za račune na probi (`liga_grenzen`): koliko liga smije osnovati i u koliko ući; usporediti s onim što piše u Sprintu 105 (besplatno 3 / 10, Solo 20 / 50)
- izlazak iz lige (jedan član) i uklanjanje člana (osnivač)
- brzina: Freunde, otvaranje lige, tablica, ulazak pozivnicom
- zastave u ligi i na ljestvicama → dopisati u 106-04

### 4.5 Katalog na računu s probom

Otvara li se svih 52 igre i na računu s probom (kao gost: sve).

### 4.6 Dopuna dokumenata

- `IZVJESTAJ.md`: tablica stanja, sažetak, odjeljak 5 (umjesto „ČEKA“ tablica ekrana s računom), odjeljak 6 (pet računa), odjeljak 8
- Sprint 106: nalazi iz dijela s računima kao novi podsprintovi (danas 106-01 i 106-08 … 106-11); 106-04 dopuniti ligama

## 5. Podaci koje je pregled ostavio u bazi

| Što | Oznaka | Sudbina |
|---|---|---|
| Gost | `Gast-929103` (26. 12. 2026. 12:00 UTC, profil ugrađenog preglednika) | ukloniti prije otvaranja (plan izdanja G1) |
| Vožnja gosta | `/de/`, 26. 12., Bayreuth → Rostock, 416 km, 59 %, 26 bodova, Stufe 1, Andenken „Feiertagsfahrer“ | isto |
| Lernen gosta | de → en, linija „Zahlen“, 1 odgovor | isto |
| Pet probnih računa | još ne postoje | **ostaju**, ne ulaze u G1 dok Krešimir ne kaže drukčije |

Gostu se jezik sučelja i „moje igre“ mijenjaju kad otvori adresu druge igre (pitanje P4); zadnje posjećeno je `/xk/`, pa je sučelje tog gosta sada albansko.

## 6. Što nije i neće biti pregledano

- spajanje dvaju računa (Krešimir sam)
- vožnja do kraja u ostalih 51 igri (svaka proba ostaje u bazi; provjereno otvaranje i polazak)
- plaćanje (Paddle), stvarno slanje obrazaca `/cancel/` i `/withdraw/`
- drugi preglednici i pravi mobitel; sva mjerenja su s jedne brze veze

## 7. Tehničke bilješke za nastavak rada

- **Pravila:** popravke ne izvoditi; ništa ne brisati; git samo čitanje; bez pusha i objave; baza je prava (čitanje: iz `B_App/web` `npx supabase db query --remote --read-only -f <datoteka.sql>`; upis samo uz Krešimirovo odobrenje naredbe); pregled samo na objavljenoj igri, ne lokalno.
- **Krešimir u adminu ponovno slaže igre i lige (E4):** prazna liga ili liga u izradi je stanje, a ne greška koda.
- **Prikazi igre:** `?ansicht=heute | ligen | duell | regeln | fahrgast | erfolge | statistik (&tab=pregled|dnevnik|karta) | lernen`.
- **Veličina zaslona** u ugrađenom pregledniku vraća se na početnu na kraju svakog koraka razgovora – ponovno postaviti (mobilno 375 × 812 ili 1440 × 900), na kraju vratiti na „desktop“.
- **❓ upute** su izvorni `<select aria-label="Anleitungen">` – ne vidi se na slici, bira se kao polje obrasca.
- **Mjerenje:** Performance API u stranici (navigacija + zahtjevi), konzola i zahtjevi s HTTP ≥ 400 na svakom ekranu.
- **Pet računa u jednom pregledniku:** prijava živi u `localStorage`; prijelaz s računa na račun bez novog koda moguć je spremanjem zapisa prijave pod drugi ključ na istoj adresi (vrijednost se nikad ne ispisuje; prije prijelaza ponovno spremiti, jer se ključ obnavlja). Odjavljivati samo vlastite probne račune.
- **Slike:** alat preglednika sprema JPG; u PNG u mapu pregleda pretvara ova skripta (bila je u privremenoj mapi, koja se može isprazniti):

```powershell
# Upotreba: shot.ps1 "<src.jpg>" "<ime bez nastavka>"  (više parova: src1 ime1 src2 ime2 ...)
Add-Type -AssemblyName System.Drawing
$ziel = "C:\B_U_26\wieweit-eu\A_Doku\AC_Sprint\Pregled-ekrana-2026-12-26"
for ($i = 0; $i -lt $args.Count; $i += 2) {
  $src = $args[$i]; $ime = $args[$i + 1]
  $img = [System.Drawing.Image]::FromFile($src)
  $dst = Join-Path $ziel ($ime + ".png")
  $img.Save($dst, [System.Drawing.Imaging.ImageFormat]::Png)
  $img.Dispose()
  Write-Output "$ime.png"
}
```

- **Nazivi slika:** `NN_opis_mobilno.png` ili `NN_opis_siroko.png`; do sada 01–45, 65, 66 mobilno i 46–64 široko; sljedeći broj **67**.

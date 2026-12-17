# Sprint 94 – Lernen: vlastita karta linija po jeziku (shema gradskog prijevoza)

Stanje: **U RADU** – odluke O1–O6 (16. 12. 2026); **94-01 … 94-05 izvedeni 16. 12.** (baza izvedena – 532 naziva Brojeva, 38 jezika; deployano 16. 12.).
**94-06 i 94-07 izvedeni i deployani 17. 12.** – 94-06: LernKartaSvg `zug`, LernKartaFeld `akt`/`zug`, Lernen.tsx faza „fahrt“; na mobitelu (< 600 px)
karta se tijekom učenja i dalje skriva. 94-07: imena stanica s karte jezika (`stanicaIme` u konstanten.ts: „?“ dok nije osvojena ni na redu, bez karte
„Stanica N“) u popisu stanica i dolasku; uklonjeni gradovi (`ortName`, `LernStation.ort`, pozdrav grada, BahnhofLink u Lernenu); `LinienKarte.tsx` →
`B_App/_arhiva/kod_2026-12-17/`. Stupac `lern_stationen.orte` u bazi ostaje nekorišten (brisanje posebno). Jezik bez objavljene karte = Lernen bez karte.
Nijedna karta Lernena još nije objavljena (17. 12.: 8 jezika spremljeno, `objavljeno = false`). **Sprint 94 gotov u kodu** – ostaje objava karata u adminu.

Kresimir (16. 12. 2026): tarifne zone se nigdje ne vide i nisu jasne; napredak u Lernenu treba pokazivati na karti. Inspiracija: sheme
gradskog prijevoza (Berlin, ZET, Beograd) – ali **ne njihove karte**: „generiramo kartu skriptom za naših 10 linija, za svaki jezik nacrtamo
drugačije, stanice imenujemo riječima koje učimo i to je naša karta.“

## Polazište (16. 12., iz baze)

- 10 linija (teme) × 4 tarifne zone (A1 → A2 → B1 → B2), stanica = lekcija do 20 riječi (`lern_stationen.kods`); linija Brojevi 14 stanica (generator).
- **308 stanica**: A1 53 · A2 98 · B1 143 · B2 14; dionica (linija × zona) 1–24 stanice, cijela linija do 45 (linija 2).
- Gradovi stanica (`lern_stationen.orte`) **samo za `de`** (put kroz mrežu DE, Sprint 52-P2b) – ostali jezici bez karte.
- Zone vidljive samo kao naslovi u popisu stanica („Tarifna zona A1 · 3 od 10“).

## Odluke

- **O1** Ime stanice **skriveno („?“) dok nije osvojena**.
- **O2** Ime stanice = **riječ iz te lekcije** na jeziku koji se uči; **generator bira** (prednost imenice), u adminu se može promijeniti.
- **O3** Linija **Brojevi na istoj karti** kao 11. linija; stanice dobivaju **matematičke nazive** (Zbrajanje, Oduzimanje, Znak, Broj, Slovo …)
  na jeziku koji se uči.
- **O4** Nova karta **zamjenjuje sve dosadašnje stanice Lernena** (gradovi `orte`, njemačka karta u Lernenu) – za sve jezike.
- **O5** U adminu **novi izbornik lijevo „Lernen“**; tamo idu čarobnjaci za kartu.
- **O6** Karta se **crta lijevo dok se uči** (kao karta kod odgovaranja u Vožnji): vlak na stanici, osvojene stanice u boji.
- **O7** (16. 12., nakon pregleda): karta je **pravokutnik** (zone = pravokutni prstenovi), linije **vijugaju**, sve kreću **iz iste točke** u
  središtu; razmak stanica 41 (+20 %), tekst 12; **zona A1 30 % veća i stanice u njoj 30 % razmaknutije** (središte je najgušće).
- **O8** (16. 12.): stanice **B1 i B2 dijele se na karti na pola** (143 : 14 → ≈ 79 : 78 po redu učenja), prstenovi B1 i B2 jednake širine.
  Na karti prsten „B2“ zato ne znači točno razinu B2 iz popisa riječi (popis stanica i kontrolni kolodvor u igri i dalje po pravoj razini).
- Pravno (razgovor 16. 12.): samo opći stil sheme (crte 45° / 90°, krugovi, boja po liniji); nikakva tuđa karta, logo, oznaka linije ni boja prijevoznika.

## Karta (generator)

- **Shema**: 10 tematskih linija + Brojevi iz središta prema van, crte pod 45° / 90°, presjedališta gdje se linije križaju.
- **Tarifne zone = prstenovi** oko središta: A1 u središtu, zatim A2, B1, B2 na rubu – zona je vidljiva na karti („izlazim iz centra“).
- **Svaki jezik drugačiji raspored** (seed = jezik → isti rezultat svaki put; „Generiraj iznova“ = novi seed). Boje i teme linija iste za sve jezike.
- Spremanje: po jeziku – položaj stanica (x, y), putanje linija, prstenovi zona, ime stanice (šifra riječi; ručno promijenjeno se ne prepisuje).
- Iste šifre stanica i riječi za sve jezike – jezik mijenja samo raspored i imena.

## Podsprintovi

| # | Što | Gdje |
|---|---|---|
| 94-01 | Baza: `lern_karta` (jezik, seed, linije, zone, verzija) i `lern_karta_stanice` (jezik, stanica, x, y, ime_kod, ime_rucno); admin RPC čitanje / spremanje | migracija |
| 94-02 | Generator sheme (TS, bez DOM-a, `web/lib/lernKarta.ts` – isti kod u adminu i igri): prstenovi zona, linije 45° / 90°, presjedališta, izbor imena stanice (imenica lekcije) | web/lib |
| 94-03 | Admin: izbornik **Lernen** lijevo; čarobnjak „Karta jezika“: 1 jezik · 2 generiraj / pregled · 3 imena stanica (promjena) · 4 spremi i objavi | admin-app |
| 94-04 | Linija Brojevi na karti – 14 stanica s matematičkim nazivima (tekstovi po jeziku Lernena) | baza + tekstovi |
| 94-05 | Igra: karta u pregledu Lernena (umjesto njemačke karte i gradova) – zone vidljive, osvojene stanice u boji, neosvojene „?“ | web/components/lernen |
| 94-06 | Igra: karta lijevo tijekom učenja (kao u Vožnji), vlak se pomiče po stanicama | web/components/lernen |
| 94-07 | Uklanjanje starog: `orte` / gradovi Lernena, Regio karta učenja, poveznice na kolodvore iz Lernena (u `_arhiva/`) | web, baza |

## Procjena

- Bez Anthropic API-ja za kartu (generator je kod). Imena stanica su riječi koje već postoje u bazi (`lern_woerter`) – bez prijevoda.
- Jedino novo: 14 matematičkih naziva × jezici Lernena – ručno (Claude), bez Batcha.
- Redoslijed: 94-01 → 94-02 → 94-03 (pilot hr + de) → 94-04 → 94-05 → 94-06 → 94-07; svaki podsprint uz „da“.

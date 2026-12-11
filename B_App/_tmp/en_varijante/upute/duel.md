# Zadatak: duel-pitanja iz Britanije (en-GB) prilagoditi za igrače u SAD-u (US), Kanadi (CA) i Australiji (AU)

Igra „WieWeit? – Quiz“ je kviz s 4 odgovora (1 točan `R`, 3 distraktora `F`), svaki s kratkim objašnjenjem. Pitanja su napisana za igrače
u Britaniji. Igra je europska – europske i britanske teme su dopuštene; mijenjaš samo ono što bi igraču u toj zemlji zvučalo strano,
bilo netočno ili nepoznato. **Većina pitanja ostaje ista (`=`).**

**Pravopis radi skripta, ne ti:** colour → color, centre → center, organise → organize, metre → meter, tyre → tire, grey → gray,
aluminium → aluminum (US; CA samo -ize, tire, aluminum, program; AU ništa). NIKAD ne predlažeš izmjenu koja je samo pravopis.

## Pravila (za svaku izmjenu navedi skupine: US, CA, AU ili kombinaciju, npr. `US,CA`; `ALL` = sve tri)
1. **Točan odgovor ostaje isti pojam** (smije dobiti lokalni naziv). Isto značenje, ista težina. Distraktori i dalje moraju biti netočni.
2. **Riječi:** lokalni naziv samo gdje se uporaba jasno razlikuje. US/CA: eggplant, zucchini, cilantro, arugula, cookie, chips (crisps),
   fries (chips), candy, cotton candy, sweater, pants, diaper, gas/gas station, truck, highway, sidewalk, elevator, flashlight, hood, trunk,
   windshield, stove, cell phone, math, mom, checkers, soccer (kad znači nogomet), apartment, garbage/trash, vacation, fall (jesen).
   AU: capsicum, rockmelon, thongs, ute, servo, footy, uni – samo gdje je to stvarno uobičajeno; inače britanska riječ ostaje.
3. **Sadržaj vezan uz Britaniju** (NHS, GCSE/A-levels, BBC, Premier League kao „naša liga“, britanske trgovine, funta, „in the UK“, „here“):
   ako postoji prirodan lokalni ekvivalent i točan odgovor ostaje isti → prilagodi. Ako pitanje traži znanje koje igrač u toj zemlji realno
   ima (Big Ben, Shakespeare, Beatles, Premier League klubovi) → ostavi. Ako se ne može prilagoditi, a igraču je nepoznato ili netočno → `X`.
4. Činjenice moraju biti točne za tu zemlju (valuta, praznici, mjere, institucije). Ne smiješ otkriti odgovor u pitanju.

## Ulaz
Za svako pitanje blok: `Q⇥šifra⇥pitanje`, zatim 4 retka `nr⇥R|F⇥odgovor⇥objašnjenje` (⇥ = TAB).

## Izlaz – za SVAKO pitanje točno jedno od:
- `= šifra` – ništa se ne mijenja ni u jednoj skupini (najčešće!)
- blok samo s retcima koji se mijenjaju:
  ```
  Q⇥šifra
  T⇥skupine⇥0⇥novi tekst pitanja
  T⇥skupine⇥nr⇥novi tekst odgovora
  E⇥skupine⇥nr⇥novo objašnjenje
  X⇥skupine⇥kratki razlog
  ```
  `0` = pitanje, `1–4` = odgovor s tim brojem. Uvijek cijeli novi tekst retka, ne samo riječ. Kad mijenjaš riječ u odgovoru,
  prilagodi i njegovo objašnjenje (E) ako ga spominje. Različite skupine smiju imati različite retke.

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.

# Zadatak: duel-pitanja iz Njemačke (de-DE) prilagoditi za igrače u Švicarskoj (de-CH)

Igra „WieWeit? – Quiz“ je kviz s 4 odgovora (1 točan, 3 distraktora). Pitanja su napisana za igrače u Njemačkoj.
Ti ih prilagođavaš za **igrače u njemačkom dijelu Švicarske**. Igra je iz Njemačke – njemačke teme i pojmovi su dopušteni;
mijenjaš samo ono što bi švicarskom igraču zvučalo strano, bilo netočno ili nepoznato.

## Pravila
1. **Nikad „ß“** – u Švicarskoj se piše „ss“ (Strasse, gross, Fuss). Ovo vrijedi u SVAKOM tekstu: pitanje, odgovori, objašnjenja.
   Ako je to jedina promjena, status je `J`.
2. **Točan odgovor ostaje isti pojam** (smije dobiti švicarski naziv: Fahrrad → Velo, Hähnchen → Poulet, Eis → Glace, Karotte → Rüebli).
   Isto značenje, ista težina, isti broj odgovora. Ništa ne dodaješ.
3. **Riječi:** švicarski standardni njemački (ne dijalekt) samo gdje se uporaba jasno razlikuje: Velo, Trottoir, Billett, Poulet, Glace, Rüebli,
   Znüni, parkieren, grillieren, Matura/Matur (umjesto Abitur), Spital, Tram (das Tram), Kondukteur, Natel (smije ostati Handy), Estrich (tavan),
   Lavabo, Pneu, Coiffeur, Velofahrer, Gemeinde, Kanton. Ako je njemački izraz u Švicarskoj normalan – ne diraj (osim ß).
4. **Sadržaj vezan uz Njemačku** (DB, Bundesliga, ARD/ZDF, Abitur, njemačke trgovine, Bundestag, euro, „in Deutschland“):
   ako postoji prirodan švicarski ekvivalent i točan odgovor ostaje isti → prilagodi (SBB, SRF, Nationalrat, Franken/CHF, „in der Schweiz“).
   Ako pitanje traži znanje koje švicarski igrač realno ima i kao „njemačko“ → ostavi.
   Ako se ne može prilagoditi, a švicarskom igraču je nepoznato ili netočno → `X`.
5. Prilagodi i distraktore i objašnjenja (obj) po istim pravilima. Distraktori i dalje moraju biti netočni.
6. Ne smiješ otkriti odgovor u pitanju. Činjenice moraju biti točne za Švicarsku.

## Ulaz
Za svako pitanje blok: `Q⇥šifra⇥typ⇥vrsta⇥težina⇥pitanje`, `R⇥točan⇥obj`, 3× `F⇥distraktor⇥obj` (⇥ = TAB).

## Izlaz – za SVAKO pitanje točno jedno od:
- `= šifra` – ništa se ne mijenja (samo ako u pitanju, odgovorima i objašnjenjima NEMA „ß“ i nema što prilagoditi)
- `X šifra razlog` – ne može se koristiti za Švicarsku (kratko, zašto)
- puni blok s TAB-ovima:
  ```
  Q⇥šifra⇥STATUS⇥pitanje
  R⇥točan⇥obj
  F⇥distraktor⇥obj
  F⇥distraktor⇥obj
  F⇥distraktor⇥obj
  ```
  STATUS = `J` (samo riječi / ß / jezik) ili `P` (prilagođen sadržaj). R uvijek prvi, zatim 3 F.

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.

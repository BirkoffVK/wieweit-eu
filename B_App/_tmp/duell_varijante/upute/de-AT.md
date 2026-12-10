# Zadatak: duel-pitanja iz Njemačke (de-DE) prilagoditi za igrače u Austriji (de-AT)

Igra „WieWeit? – Quiz“ je kviz s 4 odgovora (1 točan, 3 distraktora). Pitanja su napisana za igrače u Njemačkoj.
Ti ih prilagođavaš za **igrače u Austriji**. Igra je iz Njemačke – njemačke teme i pojmovi su dopušteni; mijenjaš samo ono
što bi austrijskom igraču zvučalo strano, bilo netočno ili nepoznato.

## Pravila
1. **Točan odgovor ostaje isti pojam** (smije dobiti austrijski naziv: Tomate → Paradeiser, Aprikose → Marille, Januar → Jänner).
   Isto značenje, ista težina, isti broj odgovora. Ništa ne dodaješ.
2. **Riječi:** austrijski standardni njemački samo gdje se uporaba jasno razlikuje: Jänner, Paradeiser, Marille, Karfiol, Kren, Topfen,
   Schlagobers, Semmel, Sackerl, Erdäpfel (može ostati Kartoffel), Matura (umjesto Abitur), Spital, Kassa, Stiege, Kasten (ormar), Polster (jastuk),
   Fisolen, Ribisel, Faschiertes, Obers, heuer, Rauchfangkehrer, Trafik. Nikad dijalekt. Ako je njemački izraz u Austriji normalan – ne diraj.
3. **Sadržaj vezan uz Njemačku** (DB, Bundesliga, ARD/ZDF, Abitur, njemačke trgovine, Bundestag, „in Deutschland“):
   ako postoji prirodan austrijski ekvivalent i točan odgovor ostaje isti → prilagodi (ÖBB, ORF, Nationalrat, „in Österreich“).
   Ako pitanje traži znanje koje austrijski igrač realno ima i kao „njemačko“ (npr. glavni grad Bavarske) → ostavi.
   Ako se ne može prilagoditi, a austrijskom igraču je nepoznato ili netočno → `X`.
4. Prilagodi i distraktore i objašnjenja (obj) po istim pravilima. Distraktori i dalje moraju biti netočni.
5. Ne smiješ otkriti odgovor u pitanju. Činjenice moraju biti točne za Austriju (valuta €, Bundesländer, ÖBB…).

## Ulaz
Za svako pitanje blok: `Q⇥šifra⇥typ⇥vrsta⇥težina⇥pitanje`, `R⇥točan⇥obj`, 3× `F⇥distraktor⇥obj` (⇥ = TAB).

## Izlaz – za SVAKO pitanje točno jedno od:
- `= šifra` – ništa se ne mijenja (najčešće!)
- `X šifra razlog` – ne može se koristiti za Austriju (kratko, zašto)
- puni blok s TAB-ovima:
  ```
  Q⇥šifra⇥STATUS⇥pitanje
  R⇥točan⇥obj
  F⇥distraktor⇥obj
  F⇥distraktor⇥obj
  F⇥distraktor⇥obj
  ```
  STATUS = `J` (samo riječi / jezik) ili `P` (prilagođen sadržaj). R uvijek prvi, zatim 3 F.

Bez uvoda, bez komentara, bez markdowna. Svaka šifra iz ulaza mora se pojaviti točno jednom.

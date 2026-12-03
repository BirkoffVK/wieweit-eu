# Križna tablica hrvatski ↔ njemački (Sprint 52 – šifre pojmova)

Imamo dva neovisno složena popisa najčešćih riječi (hrvatski, njemački). Svaki redak = jedna riječ u JEDNOM značenju (`znacenje` = pojašnjenje
na hrvatskom kad je riječ višeznačna; `en` = engleski prijevod tog značenja). Cilj: **jedan zajednički popis POJMOVA (značenja)**; svaki pojam
kasnije dobiva šifru koja je ista u svim jezicima. Šifra = značenje, ne riječ.

## Ulaz
Dvije TSV datoteke iste skupine (`<skupina>_hr.tsv`, `<skupina>_de.tsv`), stupci: `nr`, `lema`, `vrsta`, `oblik`, `razina`, `cestoca`, `znacenje`, `en`, `vidski_par`.
`nr` je broj retka u cijelom popisu svog jezika. Pročitaj SVE retke obje datoteke.

## Zadatak
Upari retke koji znače **isto** (isti pojam, ista vrsta riječi po smislu). Za svaki pojam napiši jedan izlazni redak.
- Hrvatski i njemački redak istog značenja → jedan redak s oba `nr`.
- Redak koji na drugom jeziku nema para u ulazu → redak s jednim `nr`, a **riječ na drugom jeziku dopiši ti** (najobičnija riječ za to značenje):
  lema u osnovnom obliku (de imenica s velikim slovom bez člana; hr ijekavica, standardni hrvatski) i `oblik` (hr imenica m/z/s, hr glagol nesvrs/svrs/dvovidni;
  de imenica der/die/das/pl; ostalo prazno). Ako drugi jezik tu riječ stvarno nema (npr. njemačka modalna čestica, hrvatska čestica „li“), dopiši najbliži
  ekvivalent ili ostavi lemu praznu i u `napomena` napiši `nema`.
- **Hrvatski vidski par = dva pojma** (pisati i napisati su dvije različite radnje): oba hrvatska retka su zasebni izlazni redci; njemački redak
  (schreiben) smije se ponoviti uz oba – to je JEDINI slučaj kad se isti `de_nr` smije pojaviti više puta. Inače svaki `nr` točno jednom.
- Gotovo isti pojam u dva retka istog jezika (npr. „nalaziti se: biti smješten“ i „biti smješten negdje“) → jedan izlazni redak; drugi `nr` stavi u
  stupac `spoji_nr` (popis odvojen zarezom, prefiks `hr:` ili `de:`), npr. `hr:812`.
- Sinonimi koji nisu isti pojam (hr „kuća“ i „dom“) ostaju zasebni pojmovi.

## Izlaz
Write alatom, UTF-8, TSV, zaglavlje točno:
```
hr_nr	de_nr	hr_lema	hr_oblik	de_lema	de_oblik	vrsta	en	znacenje	spoji_nr	napomena
```
- `hr_nr` / `de_nr`: broj iz ulaza ili prazno (kad je riječ dopisana).
- `hr_lema`, `hr_oblik`, `de_lema`, `de_oblik`: za redak iz ulaza prepiši točno iz ulaza; za dopisanu stranu tvoja riječ.
- `vrsta`: iz ulaza (ako se razlikuju, hrvatska); `en`: kratak engleski za pojam (iz ulaza; uskladi ako se dva razlikuju); `znacenje`: kratko hrvatsko
  pojašnjenje kad je potrebno za razlikovanje (iz ulaza ili tvoje).
- Svaki `hr_nr` i svaki `de_nr` iz ulaza mora se pojaviti točno jednom (u `hr_nr`/`de_nr` ili u `spoji_nr`), osim de uz vidski par.
- Redoslijed: hrvatski redoslijed ulaza, njemački bez para na kraju.
Bez komentara, bez praznih redaka, bez navodnika. Na kraju javi: broj izlaznih redaka, koliko parova, koliko dopisano hr / de, putanju.

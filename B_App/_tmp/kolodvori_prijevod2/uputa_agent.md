# Prijevod opisa kolodvora (igra „Wie weit?“)

Mapa: `C:\B_U_26\wieweit-eu\B_App\_tmp\kolodvori_prijevod2`. Tvoj ciljni jezik je u zadatku (oznaka, npr. `hr`).
Ulaz: `ulaz/<jezik>/dio_NN.txt`, redak = `ID<TAB>izvorni jezik<TAB>naziv kolodvora<TAB>opis`.
Izlaz: `izlaz/<jezik>/dio_NN.txt` (isto ime), redak = `ID<TAB>prijevod opisa` – **svaki ID točno jednom**, istim redom, ništa drugo.

## Pravila
- Prevedi opis (1–3 kratke rečenice o mjestu) na ciljni jezik: prirodno, kratko, kao turistička rečenica; isti sadržaj, ništa ne dodaj i ne izostavi.
- Imena mjesta, ljudi, jela i manifestacija: uobičajeni oblik u ciljnom jeziku ako postoji (Beč, Vienna, Wien …), inače izvorni oblik
  (u ćirilici, grčkom, armenskom, gruzijskom pismu transliteriraj).
- Piši **samo pismom ciljnog jezika**: sr = latinica (ekavica), bs = latinica (ijekavica), mk/bg/ru/uk = ćirilica, el = grčki, hy = armensko, ka = gruzijsko.
  Nikad ne ostavljaj riječi izvornog jezika (osim imena) i ne miješaj pisma u riječi.
- Jedan redak po ID-u: bez prijeloma reda u prijevodu, bez tabulatora unutar prijevoda.

## Rad
- Datoteke radi redom (dio_01, dio_02 …). Svaku pročitaj alatom Read i napiši alatom **Write** – samo svoje datoteke u `izlaz/<jezik>/`.
- Bez skripti, bez privremenih datoteka, bez weba; prijevod pišeš sam.
- Na kraju javi samo: dio – broj redaka.

## Dodatno (16. 12.)
- Izvorni jezik je u 2. stupcu (npr. pl, cs, sv, uk, ka, hy, az, lb = luksemburški, au/cae = engleski, bef = francuski).
- Nikad ne „čisti“ izlaz skriptom, sed-om ili regexom – samo Write s tekstom koji si sam napisao.
- Prijevod ne smije biti prazan ni jednak izvorniku.

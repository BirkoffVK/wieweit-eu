# Pregled IR pitanja jedne regije (Interrail igra „WieWeit?“)

Haiku je napisao ≈ 180 pitanja s listama odgovora za jednu Interrail regiju (više zemalja zajedno). Ti radiš pregled kao urednik i rezultat
zapisuješ kao Python datoteku `<REG>/odabir.py`. Ne mijenjaš nijednu drugu datoteku.

## Ulaz
- `<REG>/pitanja.json` – lista pitanja; **indeks u listi** (0, 1, 2 …) je ključ. Polja: code, frage, grenzen, antworten [{name, aliase, b (poznatost 1–5), j (raketa)}].
- `<REG>/pregled.txt` – isti popis u jednom retku po pitanju (indeks, šifra, broj odgovora, pitanje | granice => prvih 6 odgovora, ⚠ oznake).

## Pravila (Kresimir; vrijede za sva IR pitanja)
1. **Cijela regija**: pitanje mora vrijediti za sve zemlje regije zajedno. Pitanje samo o jednoj zemlji (ili koje u praksi ima odgovore samo iz
   jedne zemlje, a mogao bi biti iz više) → VAN ili preformulirati (FRAGE) da obuhvati regiju.
2. **Otvorene kategorije**: bez malih zatvorenih skupova (npr. „glavni gradovi regije“, 5 odgovora) → VAN.
3. **Nije vezano uz jedan jezik** ako regija ima više jezika (riječi, slova, izreke, pravopis) → VAN.
4. **Bez ponavljanja**: dva pitanja koja traže isto → jedno VAN.
5. **Samo prave činjenice**: očito krivi ili izmišljeni odgovori → IZBACI (točan naziv kao u listi). Pogled igrača, ne pedantno: što bi igrač
   u regiji smatrao točnim, ostaje.
6. **Kratke liste** (manje od ≈ 15) kod pitanja koja bi u regiji trebala imati mnogo odgovora → DOPUNA poznatim, sigurnim odgovorima iz cijele
   regije (naziv na jeziku pitanja, aliasi, poznatost 1–5). **Nema granice broja**; dopiši sve što sigurno znaš.
7. Pitanja ostaju na jeziku na kojem su (jezik regije). FRAGE / GRENZEN samo kad stvarno treba ispraviti.
8. Cilj ≈ 165–180 dobrih pitanja. Ne izbacuj dobra pitanja samo zato da bi broj bio manji.

## Izlaz: `<REG>/odabir.py` (točno ovaj oblik)
```python
# <REG>: pregled 14. 12. 2026 – kratko zašto (1–3 retka)
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from odabir_osnova import primijeni

VAN = [ ... indeksi ... ]
FRAGE = {indeks: 'novi tekst pitanja', ...}
GRENZEN = {indeks: 'nove granice', ...}
IZBACI = {indeks: ['točan naziv odgovora', ...], ...}
DOPUNA = {indeks: [('naziv', ['alias'], poznatost), ...], ...}


def odabir(pit):
    return primijeni(pit, VAN, FRAGE, GRENZEN, IZBACI, DOPUNA)
```
Na kraju jednom rečenicom: koliko VAN, koliko IZBACI, koliko dopunjenih pitanja i koliko novih odgovora.

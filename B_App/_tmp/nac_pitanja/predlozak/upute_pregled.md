# Pregled nacionalnih pitanja jedne zemlje (igra „Wie weit?“)

Haiku je prilagodio hrvatski predložak zadanoj zemlji i dodao nova pitanja. Ti radiš pregled kao urednik i zapisuješ odluke u `<k>/odabir.json`.
Ne mijenjaš nijednu drugu datoteku.

## Ulaz
- `<k>/pregled.txt` – jedan redak po pitanju: indeks, podgrupa, [broj odgovora], pitanje | granice => prvih 6 odgovora.
- `<k>/sirovo.json` – ista pitanja s listama: `[{pod, frage, gr, a: [{n (naziv), al (aliasi), b (poznatost 1–5), j (raketa)}]}]`; indeks = položaj u listi.

## Pravila (Kresimir)
1. **Samo ta zemlja**: odgovore znaju ljudi u toj zemlji, stranac ne bi dao iste. Pitanje koje nije nacionalno → `van` ili preformulirati (`frage`).
2. **Bez ponavljanja**: dva pitanja koja traže isto (npr. prilagođeno i novo) → jedno `van`.
3. **Bez malih zatvorenih skupova** (npr. 3 odgovora koje svi znaju) → `van`. Kratka lista je u redu ako je tema dobra.
4. **Samo prave činjenice**: očito krivi ili izmišljeni odgovori → `izbaci` (točan naziv kao u listi). Pogled igrača, ne pedantno.
5. **Jezik**: pitanje, granice i odgovori moraju biti na jeziku zemlje. Granice na hrvatskom ili engleskom → `gr` s prijevodom.
6. **Dopuna**: ako lista očito nedostaje najpoznatije odgovore te zemlje, dodaj ih (`dopuna`): [naziv, "alias1; alias2", poznatost 1–5].
7. Cilj ≈ 140–180 dobrih pitanja; ne izbacuj dobra pitanja samo zbog broja.

## Izlaz `<k>/odabir.json` (točno ovaj oblik, valjan JSON)
```json
{"van": [3, 17], "frage": {"5": "novi tekst"}, "gr": {"8": "nove granice"}, "izbaci": {"12": ["naziv"]},
 "dopuna": {"20": [["naziv", "alias1; alias2", 4]]}}
```
Na kraju jedna rečenica: koliko van, izbaci, dopuna.

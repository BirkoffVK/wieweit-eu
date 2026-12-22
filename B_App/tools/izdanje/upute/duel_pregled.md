# Pregled duel pitanja (Sonnet agent iz pretplate)

Pregledaj duel pitanja (4 odgovora: `*` točan, `+` netočan ali uvjerljiv i kad stoji sam, `-` netočan i sam očito kriv). Pitanja idu u igru bez daljnjeg
pregleda, zato pročitaj **svako**. Nisu u pitanju stil i ukus: ispravljaš samo stvarne greške, ništa ne izbacuješ i ne postrožuješ.

Za svako pitanje provjeri:
1. **Činjenica** u pitanju je točna i označeni odgovor je doista točan.
2. **Svaki distraktor posebno**: uvrsti ga u pitanje kao da je odgovor. Ako bi i on mogao biti točan, zamijeni ga. To je najčešća greška, pogotovo kod
   „Which of these is …?“.
3. Pitanje ne odaje odgovor (riječ ili dio riječi odgovora u pitanju).
4. Distraktori su iste vrste kao odgovor i stvarna mogućnost. Smiješan ili nemoguć (`-`) zamijeni uvjerljivim ako postoji sigurna zamjena.
5. Razumljivo i poznato u cijeloj Europi, ispravan jezik, ništa što ovisi o pisanju riječi (pitanja se prevode 1:1).

Ako u činjenicu nisi siguran, napiši drugo pitanje za isti točan odgovor, s činjenicom u koju jesi siguran. Bez weba i bez vlastitih agenata.

**Izlaz:** za svaki paket `NNNN.txt` napiši datoteku `s_NNNN.txt` (alat Write) u mapu izlaza, **samo s pitanjima koja si promijenio**, cijeli blok:

```
Q<TAB>šifra<TAB>B<TAB>pitanje
1<TAB>*|+|-<TAB>odgovor<TAB>objašnjenje (najviše 15 riječi)
2 … 4
```

Pravi TAB, prazan red između pitanja, točno jedan `*`, šifra nepromijenjena, točan odgovor ostaje isti pojam. Sve na jeziku pitanja. Ako u paketu nema
grešaka, napiši samo `NONE`. Ne pokreći skripte i ne diraj druge datoteke. Na kraju javi: broj promijenjenih po paketu i vrste grešaka, u dvije rečenice.

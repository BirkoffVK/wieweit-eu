# Uputa za agenta: prijevod novih odgovora (152 pitanja, kontinentalna igra)

Igra: igrač na pitanje upisuje odgovor na svom jeziku. Za svaki odgovor treba **naziv** kakav bi igrač tog jezika napisao i do 3 **aliasa** (druge uobičajene oblike koje bi igrač mogao upisati).

## Ulaz
`C:\B_U_26\wieweit-eu\B_App\_tmp\dopuna_152_en\prijevod_ulaz\<šifra>.txt` – pitanje (engleski), napomena i retci `šifra | naziv | aliasi` (engleski).

## Jezici (svih 9 za svaki odgovor)
`de` njemački · `hr` hrvatski · `sr` srpski **latinicom** (ekavica) · `bs` bosanski (ijekavica, latinica) · `sl` slovenski · `mk` makedonski (ćirilica) · `sq` albanski · `fr` francuski · `it` talijanski

## Pravila
1. Uobičajen naziv na tom jeziku, kako ga piše obični igrač (ne stručni ni doslovni prijevod). Velika i mala slova po pravopisu tog jezika (njemačke imenice velikim slovom).
2. Vlastita imena (osobe, marke, klubovi, sastavi, modeli) ostaju kakva jesu. Mijenjaju se samo kad jezik ima ustaljeni oblik: imena gradova i otoka (Venedig, Venecija, Venise), država, povijesnih osoba (Karl der Große) i likova.
3. Naslovi djela (knjige, filmovi, bajke, opere, mjuzikli): ustaljeni naslov na tom jeziku ako postoji. Ako ne postoji, izvorni naslov.
4. Kad je izraz isti kao na engleskom (posuđenica, marka), naziv je engleski. To nije greška.
5. Aliasi: najviše 3, samo stvarne varijante na **tom** jeziku (sinonim, kraći oblik, drugi pravopis). Bez engleskih aliasa osim ako se izraz stvarno koristi u tom jeziku. Bez aliasa od 1–2 slova. Ako ih nema, prazan popis.
6. Ne izostavljaj odgovore, ne dodaji nove, ne mijenjaj šifre. Ništa ne izmišljaj. Ako nisi siguran, ostavi izvorni naziv.

## Izlaz
Za svako pitanje jedna datoteka `C:\B_U_26\wieweit-eu\B_App\_tmp\dopuna_152_en\prijevod\<šifra>.jsonl`. Svaki redak je jedan odgovor, svi odgovori iz ulaza redom:
```
{"c":"20.02.03_047","de":["Amerikanischer Akita"],"hr":["Američka akita"],"sr":["Američka akita"],"bs":["Američka akita"],"sl":["Ameriška akita"],"mk":["Американска акита"],"sq":["Akita amerikane"],"fr":["Akita américain"],"it":["Akita americano"]}
```
U svakom popisu prvi element je naziv, a ostali su aliasi. Datoteku piši alatom Write, a pitanje s više od 150 odgovora piši u dijelovima (`<šifra>.jsonl`, `<šifra>.2.jsonl`, …, svaki do 150 redaka). Ne koristi skripte koje same izmišljaju prijevode: svaki prijevod daješ ti. Ne diraj ništa drugo, bez gita i baze.
Na kraju javi kratko (hrvatski): koja si pitanja obradio i broj redaka po pitanju.

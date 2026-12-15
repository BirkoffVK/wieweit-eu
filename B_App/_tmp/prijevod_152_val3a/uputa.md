# Uputa za agenta: prijevod pitanja i odgovora (kontinentalna igra) na pl, cs, sk, hu, uk

Igra: igrač na pitanje upisuje odgovor na svom jeziku. Za svako pitanje treba prijevod pitanja, a za svaki odgovor **naziv** kakav bi igrač tog jezika napisao i do 3 **aliasa** (druge uobičajene oblike koje bi igrač mogao upisati).

## Ulaz
`C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val3a\ulaz\<paket>.txt` – za svako pitanje redak `Q <šifra> | <pitanje>` pa retci `<šifra odgovora> | <naziv> | <aliasi odvojeni s / >` (engleski).

## Jezici (svi 5 za svako pitanje i svaki odgovor)
- `pl` poljski (Poljska)
- `cs` češki (Češka)
- `sk` slovački (Slovačka)
- `hu` mađarski (Mađarska)
- `uk` ukrajinski (Ukrajina), ćirilica

Jezici s vlastitim pismom (ćirilica, armensko, gruzijsko) pišu naziv **svojim pismom**; latinicom samo marke i kratice koje se tamo stvarno tako pišu.

## Pravila
1. **Pitanje**: prirodan, kratak oblik na tom jeziku, kako ga igra postavlja igraču. Ne doslovno.
2. **Naziv**: uobičajen naziv na tom jeziku, kako ga piše obični igrač (ne stručni ni doslovni prijevod). Velika i mala slova po pravopisu tog jezika.
3. Vlastita imena (osobe, marke, klubovi, sastavi, modeli) ostaju kakva jesu. Mijenjaju se kad jezik ima ustaljeni oblik: gradovi, otoci, države, rijeke, povijesne osobe, likovi.
4. Naslovi djela (knjige, filmovi, bajke, opere): ustaljeni naslov na tom jeziku ako postoji, inače izvorni.
5. Kad je izraz isti kao na engleskom (posuđenica, marka), naziv je engleski. To nije greška.
6. Aliasi: najviše 3, samo stvarne varijante na **tom** jeziku (sinonim, kraći oblik, drugi pravopis, oblik bez naglaska ako ga ljudi stvarno pišu). Bez aliasa od 1–2 slova. Ako ih nema, ništa.
7. Ne izostavljaj odgovore, ne dodaji nove, ne mijenjaj šifre. Ništa ne izmišljaj. Ako nisi siguran, ostavi izvorni naziv.
8. Piši samo tim jezikom – nikad riječi iz drugog jezika (talijanskog, hrvatskog …) u retku.

## Izlaz
Datoteke `C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val3a\izlaz\<paket>_NN.jsonl` (NN = 01, 02, 03 …), **svaka najviše 150 redaka**, alatom Write. Redom kako je u ulazu; svako pitanje počinje svojim Q retkom:
```
{"c":"Q:02.03.01","pl":["<pitanje>"],"cs":["<pitanje>"],"sk":["<pitanje>"],"hu":["<pitanje>"],"uk":["<pitanje>"]}
{"c":"02.03.01_002","pl":["…"],"cs":["…"],"sk":["…"],"hu":["…"],"uk":["…"]}
```
U svakom popisu prvi element je naziv, ostali su aliasi. Svaki redak mora imati svih 5 jezika. Ne koristi skripte koje same izmišljaju prijevode: svaki prijevod daješ ti. Ne diraj ništa drugo, bez gita i baze.

Na kraju provjeri da je broj redaka u tvojim datotekama = broj Q redaka + broj odgovora iz ulaza, i javi kratko (hrvatski): paket, broj redaka, nesigurni slučajevi (najviše 5).

# Uputa za agenta: prijevod pitanja i odgovora (kontinentalna igra) na španjolski i portugalski

Igra: igrač na pitanje upisuje odgovor na svom jeziku. Za svako pitanje treba prijevod pitanja, a za svaki odgovor **naziv** kakav bi igrač tog jezika napisao i do 3 **aliasa** (druge uobičajene oblike koje bi igrač mogao upisati).

## Ulaz
`C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val2\ulaz\<paket>.txt` – za svako pitanje redak `Q <šifra> | <pitanje>` pa retci `<šifra odgovora> | <naziv> | <aliasi odvojeni s / >` (engleski).

## Jezici (sva 3 za svako pitanje i svaki odgovor)
- `es` španjolski kako se piše u **Španjolskoj** (á, é, í, ó, ú, ñ, ü)
- `pt` portugalski kako se piše u **Portugalu** (europski: comboio, autocarro, telemóvel, frigorífico, pequeno-almoço)
- `brp` portugalski kako se piše u **Brazilu** (trem, ônibus, celular, geladeira, café da manhã; brazilski pravopis: ônibus, econômico, fato → terno …)

Gdje su pt i brp isti, napiši isto u oba.

## Pravila
1. **Pitanje**: prirodan, kratak oblik na tom jeziku, kako ga igra postavlja igraču („Nombra …“, „Diz …“ / „Cite …“). Ne doslovno.
2. **Naziv**: uobičajen naziv na tom jeziku, kako ga piše obični igrač (ne stručni ni doslovni prijevod). Velika i mala slova po pravopisu tog jezika.
3. Vlastita imena (osobe, marke, klubovi, sastavi, modeli) ostaju kakva jesu. Mijenjaju se kad jezik ima ustaljeni oblik: gradovi, otoci, države, rijeke, povijesne osobe, likovi (Londres, Viena, Colonia / Colónia, Carlomagno / Carlos Magno).
4. Naslovi djela (knjige, filmovi, bajke, opere): ustaljeni naslov na tom jeziku ako postoji (u Brazilu i Portugalu često različit!), inače izvorni.
5. Kad je izraz isti kao na engleskom (posuđenica, marka), naziv je engleski. To nije greška.
6. Aliasi: najviše 3, samo stvarne varijante na **tom** jeziku (sinonim, kraći oblik, drugi pravopis, oblik bez naglaska ako ga ljudi stvarno pišu). Bez aliasa od 1–2 slova. Ako ih nema, ništa.
7. Ne izostavljaj odgovore, ne dodaji nove, ne mijenjaj šifre. Ništa ne izmišljaj. Ako nisi siguran, ostavi izvorni naziv.
8. Piši samo tim jezikom – nikad riječi iz drugog jezika (talijanskog, hrvatskog …) u retku.

## Izlaz
Datoteke `C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val2\izlaz\<paket>_NN.jsonl` (NN = 01, 02, 03 …), **svaka najviše 150 redaka**, alatom Write. Redom kako je u ulazu; svako pitanje počinje svojim Q retkom:
```
{"c":"Q:02.03.01","es":["Nombra una capital europea."],"pt":["Diz uma capital europeia."],"brp":["Cite uma capital europeia."]}
{"c":"02.03.01_002","es":["Viena"],"pt":["Viena"],"brp":["Viena"]}
{"c":"03.05.01_001","es":["Autobús","bus"],"pt":["Autocarro"],"brp":["Ônibus"]}
```
U svakom popisu prvi element je naziv, ostali su aliasi. Svaki redak mora imati sva 3 jezika. Ne koristi skripte koje same izmišljaju prijevode: svaki prijevod daješ ti. Ne diraj ništa drugo, bez gita i baze.

Na kraju provjeri da je broj redaka u tvojim datotekama = broj Q redaka + broj odgovora iz ulaza, i javi kratko (hrvatski): paket, broj redaka, nesigurni slučajevi (najviše 5).

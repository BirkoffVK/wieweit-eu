# Uputa za agenta: prijevod pitanja i odgovora (kontinentalna igra) na 5 jezika

Igra: igrač na pitanje upisuje odgovor na svom jeziku. Za svako pitanje treba prijevod pitanja, a za svaki odgovor **naziv** kakav bi igrač tog jezika napisao i do 3 **aliasa** (druge uobičajene oblike koje bi igrač mogao upisati).

## Ulaz
`C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val1\ulaz\<paket>.txt` – za svako pitanje redak `Q <šifra> | <pitanje>` pa retci `<šifra odgovora> | <naziv> | <aliasi odvojeni s / >` (engleski).

## Jezici (svih 5 za svako pitanje i svaki odgovor)
- `tr` turski (latinica: ç, ğ, ı, İ, ö, ş, ü)
- `nl` nizozemski (kako se piše u Nizozemskoj)
- `ro` rumunjski (latinica s ă, â, î, ș, ț)
- `bg` bugarski (**ćirilica**)
- `el` grčki (**grčko pismo**, moderni grčki s naglascima)

Marke, kratice i simboli ostaju izvorno latinicom i u bg/el (BMW, iPhone, UNESCO, km, Fe).

## Pravila
1. **Pitanje**: prirodan, kratak oblik na tom jeziku, kako ga igra postavlja igraču („Navedi …“ / „Nenne …“ smisao). Ne doslovno.
2. **Naziv**: uobičajen naziv na tom jeziku, kako ga piše obični igrač (ne stručni ni doslovni prijevod). Velika i mala slova po pravopisu tog jezika.
3. Vlastita imena (osobe, marke, klubovi, sastavi, modeli) ostaju kakva jesu (u bg/el ime osobe ide u uobičajenom zapisu tog pisma: Шекспир, Σαίξπηρ). Mijenjaju se kad jezik ima ustaljeni oblik: gradovi, otoci, države, rijeke, povijesne osobe, likovi.
4. Naslovi djela (knjige, filmovi, bajke, opere): ustaljeni naslov na tom jeziku ako postoji, inače izvorni.
5. Kad je izraz isti kao na engleskom (posuđenica, marka), naziv je engleski. To nije greška.
6. Aliasi: najviše 3, samo stvarne varijante na **tom** jeziku (sinonim, kraći oblik, drugi pravopis, oblik bez dijakritike ako ga ljudi stvarno pišu). Bez aliasa od 1–2 slova. Ako ih nema, ništa.
7. Ne izostavljaj odgovore, ne dodaji nove, ne mijenjaj šifre. Ništa ne izmišljaj. Ako nisi siguran, ostavi izvorni naziv.

## Izlaz
Datoteke `C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val1\izlaz\<paket>_NN.jsonl` (NN = 01, 02, 03 …), **svaka najviše 150 redaka**, alatom Write. Redom kako je u ulazu; svako pitanje počinje svojim Q retkom:
```
{"c":"Q:02.03.01","tr":["Bir Avrupa başkenti söyle."],"nl":["Noem een Europese hoofdstad."],"ro":["Numește o capitală europeană."],"bg":["Назови европейска столица."],"el":["Ονόμασε μια ευρωπαϊκή πρωτεύουσα."]}
{"c":"02.03.01_002","tr":["Viyana"],"nl":["Wenen"],"ro":["Viena"],"bg":["Виена"],"el":["Βιέννη"]}
```
U svakom popisu prvi element je naziv, ostali su aliasi. Svaki redak mora imati svih 5 jezika. Ne koristi skripte koje same izmišljaju prijevode: svaki prijevod daješ ti. Ne diraj ništa drugo, bez gita i baze.

Na kraju provjeri da je broj redaka u tvojim datotekama = broj Q redaka + broj odgovora iz ulaza, i javi kratko (hrvatski): paket, broj redaka, nesigurni slučajevi (najviše 10).

# Uputa za agenta: dorada bugarskih i grčkih naziva (kviz-igra)

U prvom prijevodu su neki bugarski (`bg`) i grčki (`el`) nazivi ostali **latinicom** (engleski ili izvorni zapis). Bugarski i grčki igrač upisuje odgovor na svojoj tipkovnici, pa naziv treba biti u **bugarskoj ćirilici** odnosno **grčkom pismu**, onako kako ga ljudi tamo uobičajeno pišu.

## Ulaz
`C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val1\dorada_ulaz\<paket>.txt` – za svako pitanje redak `Q <šifra> | <pitanje na engleskom>`, pa retci `<šifra> | <engleski naziv> | bg: <sadašnji naziv> | el: <sadašnji naziv>` (samo jezici koje treba doraditi).

## Pravila
1. Za svaki naveden jezik napiši **uobičajen naziv tim pismom**: ustaljeni prijevod (ptice, životinje, biljke, hrana, žanrovi, pojmovi, organizacije: НАТО, ООН, ΟΗΕ, Ερυθρός Σταυρός), ustaljeni zapis vlastitog imena (osobe, klubovi, muzeji, mjesta: Реал Мадрид, Ρεάλ Μαδρίτης, Лувър, Λούβρο) ili fonetski zapis kako bi ga napisao domaći čovjek.
2. Ako se nešto u tom jeziku **stvarno piše samo latinicom** (marka ili kratica koja se tako koristi: iPhone, BMW, DJ, USB), ostavi latinicu i napiši `=`.
3. Ne izmišljaj. Za vrstu ili pojam kojemu ne znaš domaći naziv napiši fonetski zapis tim pismom.
4. Bez objašnjenja, samo naziv.

## Izlaz
Datoteka `C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val1\dorada_izlaz\<paket>.jsonl` (ako je više od 150 redaka: `<paket>_01.jsonl`, `<paket>_02.jsonl` …, svaka najviše 150 redaka), alatom Write, jedan redak po šifri, samo jezici iz ulaza:
```
{"c":"20.03.10_122","bg":"Червеногуша овесарка","el":"Κοκκινολαίμης"}
{"c":"16.04.01_051","el":"="}
```
Svaki prijevod daješ ti (bez skripti koje izmišljaju prijevode). Ne diraj ništa drugo, bez gita i baze. Na kraju javi kratko (hrvatski) broj redaka.

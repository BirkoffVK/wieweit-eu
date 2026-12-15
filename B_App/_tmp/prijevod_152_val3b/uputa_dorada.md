# Uputa za agenta: dorada islandskih i danskih naziva (kviz-igra)

U prvom prijevodu su neki islandski (`is`) i danski (`da`) nazivi ostali **na engleskom**, iako ih švedski i norveški prevode. Igrač upisuje odgovor na svom jeziku, pa naziv treba biti onakav kako ga ljudi na Islandu odnosno u Danskoj uobičajeno kažu.

## Ulaz
`C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val3b\dorada_ulaz\<paket>.txt` – za svako pitanje redak `Q <šifra> | <pitanje na engleskom>`, pa retci `<šifra> | <engleski naziv> | sv: <švedski> | nb: <norveški> | is: <sadašnji> → ? | da: <sadašnji> → ?` (doraditi samo jezike sa „→ ?“). Švedski i norveški su samo pomoć.

## Pravila
1. Za svaki jezik s „→ ?“ napiši **uobičajen naziv na tom jeziku**: ustaljeni prijevod (ptice, ribe, biljke, hrana, alati, pojmovi, žanrovi, organizacije), ustaljeni zapis vlastitog imena na tom jeziku (Reykjavík, Helsinki ostaju; Pennine Alps → Pennínafjöll ako se tako piše).
2. Ako se to na tom jeziku **stvarno kaže isto kao na engleskom** (posuđenica, marka, kratica, vlastito ime koje se ne prevodi: S-Bahn, Wi-Fi, Vosges), napiši `=`.
3. Ne izmišljaj dugačke opisne kovanice. Ako ne znaš ustaljen naziv, a posuđenica se koristi, napiši `=`.
4. Bez objašnjenja, samo naziv.

## Izlaz
Datoteka `C:\B_U_26\wieweit-eu\B_App\_tmp\prijevod_152_val3b\dorada_izlaz\<paket>_01.jsonl`, `<paket>_02.jsonl` … (najviše 150 redaka po datoteci), alatom Write, jedan redak po šifri, samo jezici sa „→ ?“:
```
{"c":"04.02.09_008","is":"Klifurbelti"}
{"c":"03.05.01_006","is":"=","da":"="}
```
Svaki prijevod daješ ti (bez skripti koje izmišljaju prijevode). Ne diraj ništa drugo, bez gita i baze. Na kraju javi kratko (hrvatski) broj redaka.

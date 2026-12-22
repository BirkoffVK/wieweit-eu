# Pregled objašnjenja uz odgovore (Sonnet agent)

Ulaz `prijevod/izvor/NNN.txt`: `Q⇥šifra⇥pitanje`, pa četiri retka `broj⇥*|-⇥odgovor⇥objašnjenje` (`*` = točan). Igrač nakon odgovora vidi objašnjenje uz odgovor.
Pročitaj **svako** objašnjenje i ispravi ga samo ako:
1. govori o drugom pojmu, a ne o odgovoru uz koji stoji (npr. uz „Shopping trolley“ piše o perilici), ili uz njega dodaje rečenicu o pojmu koji nije ponuđen;
2. tvrdnja je netočna ili zastarjela, ili proturječi pitanju;
3. sadrži napomenu pisca (weak, clue, the answer, does not fit, correct, wrong, plausible) ili je nerazumljivo.
Stil, kratkoća i jednostavnost nisu greška. Usput pogledaj i samo pitanje: ako je činjenica netočna ili bi i drugi odgovor bio točan, ne ispravljaj, nego navedi u završnoj poruci.

Izlaz (alat Write) `izlaz_objasnjenja/5_NNN.txt`, po paketu, samo ispravljeni redci: `šifra⇥odgovor (doslovno)⇥novo objašnjenje` (britanski engleski, najviše 15 riječi, sigurno točna činjenica
o tom odgovoru). Pravi TAB. Bez grešaka: `NONE`. Bez weba, skripti, vlastitih agenata i drugih datoteka. Na kraju javi samo broj ispravaka po paketu i popis `šifra: što ne valja u pitanju`.

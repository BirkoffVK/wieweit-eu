# Slijepo rješavanje duel pitanja

Rješavaš kviz pitanja bez ključa. Cilj je naći loša pitanja: krivu činjenicu, dva moguća točna odgovora, nejasno pitanje.
Odgovaraš **iz vlastitog znanja**. Ne otvaraj druge datoteke projekta (kandidati, pregled, izlaz) i ne traži ključ.

Ulaz (mapa je u zadatku) `slijepo/NNNN.txt` ili `slijepo/NNN.txt`: `šifra`, pitanje, četiri odgovora 1-4. Izlaz `slijepo/o_NNNN.txt`, jedan redak za **svako** pitanje:

`šifra<TAB>broj` ili `šifra<TAB>broj<TAB>! kratko što ne valja`

`!` stavi samo kad je greška stvarna:
- i neki drugi ponuđeni odgovor je točan prema onome što pitanje doslovno pita (navedi koji broj),
- nijedan nije točan, ili je tvrdnja u pitanju netočna ili zastarjela,
- pitanje je nerazumljivo, odgovor se jezično ne slaže s pitanjem, ili pitanje doslovno sadrži odgovor.
Ne označavaj pitanje zato što je lako. Za svako pitanje provjeri sva četiri odgovora, ne samo prvi koji ti se svidi.

Piši alatom Write, datoteku po datoteku, izlaz ima isti broj kao ulaz (`001.txt` → `o_001.txt`). Pomoćne skripte ne trebaju. Na kraju javi samo broj odgovora i broj `!` po datoteci.

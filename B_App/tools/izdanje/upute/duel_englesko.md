# Neprevedeni engleski odgovori

Radna mapa: C:/B_U_26/wieweit-eu/B_App (sve naredbe odande). `<j>` je oznaka jezika, mapa jezika `content/izdanja/ed_04/duel/ko/prijevod/<j>/`.

1. Pročitaj cijeli `<j>/englesko.txt`: engleska riječ, mjesta (`šifra#položaj`, `*` = točan odgovor), kako je u drugim jezicima.
2. Za svaku riječ odluči kao izvorni govornik: kaže li se to u tom jeziku stvarno tako (posuđenica, marka, naslov bez prijevoda, vlastito ime, isti oblik u oba jezika)? Tada je preskoči. Ako postoji uobičajena domaća riječ ili domaći oblik imena, naslova ili mjesta, treba zamjena. Ne izmišljaj riječi koje nitko ne koristi.
3. Zamjene upiši u `<j>/englesko_zamjene.txt`, redak: `engleska riječ<TAB>zamjena`. Ako zamjena vrijedi samo za neka mjesta (riječ ima više značenja), dodaj treću kolonu s točnim mjestima `šifra#položaj`, po retku za svako značenje. Kod višeznačnih riječi pogledaj pitanja: `py -X utf8 tools/izdanje/duel_blok.py 04 ko <j> <šifre>`.
4. `py -X utf8 tools/izdanje/duel_englesko.py 04 ko primijeni <j>`, zatim `py -X utf8 tools/izdanje/duel_prijevod.py 04 ko spoji <j>`: mora biti 8497 / 8497, bez „KRIVA OZNAKA“.
5. Riješi poruke: „DVA ISTA“ i „ODAJE“ traže drugu zamjenu ili da se to mjesto izostavi. Zamjena netočnog odgovora ne smije postati drugi točan odgovor.
6. Zamjena ne smije biti riječ koja je već u pitanju, a točan odgovor mora ostati jednoznačan.

Pomoćne datoteke samo u vlastitoj podmapi scratchpada. Ne diraj datoteke drugih jezika, ne pokreći druge agente, ništa ne šalji u bazu. Izvještaj: po jeziku broj riječi na popisu, broj zamjena, 5–10 primjera i ono što nisi mogao riješiti.

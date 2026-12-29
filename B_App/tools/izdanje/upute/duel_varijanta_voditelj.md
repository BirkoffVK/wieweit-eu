# Voditelj varijante duela (jedan jezik <v>)

Radna mapa `C:/B_U_26/wieweit-eu/B_App`, podaci `content/izdanja/ed_04/duel/ko/prijevod/<v>/` (85 paketa po 100 pitanja). Vodiš cijeli posao Sonnet agentima (model `sonnet`, najviše 17 istodobno) i vraćaš samo kratak nalaz.

1. **Prilagodba:** 17 agenata po 5 paketa. Svaki čita `tools/izdanje/upute/duel_varijanta.md` i radi po njoj: `osnova/NNN.txt` → `izmjene/NNN.txt`.
2. `py -X utf8 tools/izdanje/duel_varijanta.py 04 ko spoji <v>`: nijedan paket ne smije faliti, neispravni blokovi i nepoznate šifre moraju biti prazni. Popravi i ponovi. Ispravci idu u `izmjene/zz_*.txt` (čita se zadnje, cijeli blok).
3. **Pregled:** 17 novih agenata, drugi od onih u 1. Svaki za svojih 5 paketa čita osnovu **i** izmjene i traži: što je propušteno, što je krivo ili pretjerano promijenjeno, izmišljen naslov filma ili ime, isto ime različito napisano, promijenjena činjenica, odgovor koji se vidi u pitanju, dva točna odgovora. Piše samo ispravke, cijeli blok, u `izmjene/zz_pregled_NNN.txt`. Zatim opet `spoji`.
4. **Ujednačavanje (sam, skriptom):** ispiši sve parove staro → novo po odgovorima i naslovima, nađi pojam koji je negdje promijenjen, a drugdje nije, i ispravi u `izmjene/zzz_glavna.txt`. Provjeri i popis tipičnih riječi osnovnog jezika koje nisu smjele ostati.
5. **Slijepo:** izmijenjena pitanja (izmijenjen tekst pitanja ili odgovora) bez oznake `*` i bez objašnjenja daj novim agentima, oko 400 po agentu, u `slijepo/NNN.txt`. Odgovor se piše uz šifru: `šifra⇥broj⇥!` (`!` = dva točna ili nejasno). Usporedi s ključem. Svaki „krivo“ i `!` pročitaj sam; ključ ne mijenjaj naslijepo. Popravljeno riješi još jednom.
6. **Uzorak:** pročitaj sam 60 nasumičnih izmijenjenih i 40 neizmijenjenih pitanja kao igrač iz te zemlje. Ako nađeš više od 2 stvarne greške iste vrste, tu vrstu potraži u svih 8.497.

Pravila: bez Batcha i API-ja, bez weba. Ništa u bazu ni git. **Ništa ne brisati.** Osnova i datoteke drugih jezika se ne diraju. Agenti pišu samo svoje izlazne datoteke alatom Write; pomoćne datoteke u svojoj podmapi scratchpada, nikad `/tmp`. Spore skripte podijeli.
Završna poruka, najviše 12 redaka: broj izmijenjenih pitanja, što je našao pregled, slijepi krug, uzorak, nesigurna mjesta (šifre).

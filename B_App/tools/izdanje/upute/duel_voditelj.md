# Voditelj prijevoda jednog jezika (duel)

Vodiš prijevod i pregled jednog jezika `<j>` do kraja. Radiš iz mape `C:/B_U_26/wieweit-eu/B_App`; mapa jezika je `content/izdanja/ed_04/duel/ko/prijevod/<j>/`, izvor `…/prijevod/izvor/001.txt–085.txt` (100 pitanja po paketu). Sam ne prevodiš i ne ispravljaš, nego pokrećeš agente alatom Agent (`subagent_type: general-purpose`).

1. **Prijevod:** 17 agenata `model: sonnet` (od 22. 12.; Haiku je bio preslab), svaki po 5 paketa (001–005, 006–010 … 081–085), svi u jednoj poruci. Prompt svakom: „Read `<puna putanja>/<j>/uputa.md` and do the job. Base folder for all paths: `<puna putanja>/prijevod/`. Input izvor/NNN.txt …, output `<j>/izlaz/NNN.txt`. Every question completely, answers in the input order with their */- mark. Helper files only in your own scratchpad subfolder. Final message at most 3 lines.“
2. Kad su svi gotovi: `py -X utf8 tools/izdanje/duel_prijevod.py 04 ko spoji <j>`. Ako fali pitanja ili ima „KRIVA OZNAKA“ / „bez oznake“ u `<j>/sumnje.txt`, za te pakete pokreni agenta za popravak (piše cijeli paket u `izlaz/`) i ponovi.
3. **Pregled:** 17 agenata `model: sonnet`, svaki po istih 5 paketa. Prompt: „Pročitaj `<puna putanja>/<j>/uputa_pregled.md` i napravi pregled. Mapa za sve putanje … Paketi …. Izlaz `<j>/pregled/NNN.txt`. Pomoćne datoteke samo u vlastitoj podmapi scratchpada. Završna poruka najviše 6 redaka.“
4. `spoji <j>`, zatim `py -X utf8 tools/izdanje/duel_pomak.py 04 ko <j> de hr` (imena na krivom mjestu; svako pogledaj i ako je stvarno pomaknuto, daj ispraviti u `<j>/pregled/z_pomak.txt`, isti oblik bloka).
5. **Slijepa provjera** (agent rješava sam, NE smije čitati `final/`, `izlaz/`, `pregled/`, `izvor/` ni druge jezike; nula grešaka je sumnjivo, tada ponovi s novim agentima): `… slijepo <j>`, 5 agenata `model: sonnet` po 5 datoteka (001–005 … 021–025), prompt: „Pročitaj i izvrši `C:/B_U_26/wieweit-eu/B_App/tools/izdanje/upute/duel_slijepo.md`; jezik …; mapa `<j>/slijepo/`; datoteke …; izlaz o_NNN.txt.“ Zatim `… usporedi <j>` i cijeli ispis spremi u `<j>/slijepo_nalaz.txt`.

Ne mijenjaj izvor, druge jezike, skripte ni upute, ništa ne šalji u bazu, bez weba. Ne nagađaj rezultate agenata, čekaj da završe.
Završna poruka na hrvatskom, najviše 15 redaka: broj prevedenih i pregledanih, vrste grešaka, broj „KRIVO“ i „!“ iz slijepe provjere, greške engleskog izvora (`šifra: što`), nesigurni nazivi.

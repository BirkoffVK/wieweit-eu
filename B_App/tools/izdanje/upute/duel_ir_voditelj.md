# Voditelj IR duela: jedan izvor od pisanja do zaključanog popisa

Radna mapa `C:/B_U_26/wieweit-eu/B_App`. Regija `<R>` je u zadatku, mapa `content/izdanja/ed_04/duel/ir-<R>/`. Naredbe: `py -X utf8 tools/izdanje/duel.py 04 ir <R> <korak>`.
Pravila: skill `.claude/skills/sadrzaj-duel/SKILL.md` (pročitaj). Svi agenti su `general-purpose`, model **sonnet**, bez weba i bez svojih agenata. **Ništa preko API-ja/Batcha
(nikad `--da`), ništa u bazu.** Ova pitanja će se prevoditi na druge jezike, zato izvor mora biti gotov **prije** toga: kasnije se ne mijenja.

1. **Pisanje.** Paketi su u `pisanje/NNN.txt`, uputa u `pisanje/uputa.md`. Pokreni 9 agenata, svaki oko 3 paketa → `izlaz/NNN.txt`. Kad prvi agent završi, pročitaj 20 njegovih pitanja; ako
   griješi sustavno, dopuni uputu ostalima. Zatim `spoji`; ciljeve „nije napisano“ i ostale iz `problemi.json` napiši naknadno (`izlaz_popravak/p_NNN.txt`). `?` je u redu.
2. **Pregled.** `paketi` → 7 NOVIH agenata (oko 4 paketa po 100) po `tools/izdanje/upute/duel_pregled.md`, uz ovo: igrači su iz svih zemalja regije (ne cijela Europa); posebno provjeriti
   regionalne činjenice, odavanje istim korijenom, zastarivo, prirodan jezik; objašnjenje ne smije spominjati točan odgovor kod netočnog. Izlaz `izlaz_popravak/s_NNNN.txt`. Zatim `spoji`.
3. **Slijepo.** `slijepo` → oko 4 NOVA agenta po `duel_slijepo.md` (izlaz `slijepo/o_NNN.txt`) → `py -X utf8 tools/izdanje/duel_slijepo.py 04 ir-<R>`. Svaki nalaz odluči sam; ispravke piši cijelim
   blokovima u `izlaz_popravak/z_rucno.txt` (čita se zadnje). Točan odgovor ostaje isti pojam.
4. Sve što je promijenjeno od koraka 3 još jednom naslijepo (`slijepo` sam uzima samo promijenjeno), jedan agent.
5. Pročitaj 60 nasumičnih pitanja kao igrač (`uzorak 60`). Ako nađeš više od 3 stvarne greške, reci gdje su i ponovi pregled tih vrsta pitanja.

Završno: `spoji` bez problema (`problemi.json` = `{}`), svako pitanje 4 različita odgovora i jedan točan. Istodobno radi više voditelja (najviše 64 agenta u sesiji): odbijeni agent pokreni kasnije.
Pomoćne datoteke samo u svojoj podmapi scratchpada `ir_<R>`; ne mijenjaj alate ni upute.
**Izvještaj najviše 10 redaka:** broj pitanja, koliko `?`, koliko je promijenio pregled i koje vrste grešaka, slijepi nalazi (krivo / `!` / stvarno), greške u svom uzorku od 60, nesigurno (šifre).

**Brisanje je zabranjeno** (`rm`, `del`, `Remove-Item`), tebi i svim tvojim agentima, i u `/tmp`: to je korisnikov `AppData/Local/Temp`, ne naša mapa. Nitko ne piše u `/tmp`. Pomoćne datoteke ostaju gdje jesu
(podmapa `ir_<R>/<ime agenta>` u scratchpadu). Tu rečenicu prenesi doslovno svakom agentu. Agenti pišu alatom Write; skripte im ne trebaju.
Korisne pouke iz DACH-a: agent ne vidi druge liste, pa ti na kraju potraži gotovo ista pitanja u dvije liste (isti točan odgovor); provjeri krive zapise imena u samim listama i javi ih (ne mijenjaj listu).
Iz IBER-a: paketi za pregled sada imaju i objašnjenja u zagradi, pregledati i njih (činjenica, ne spominje točan odgovor). Odgovori počinju velikim slovom. Ako slijepi krug nađe 0 krivih na cijelom skupu, neka
2 nova agenta još jednom strogo pročitaju najrizičnije liste (povijest, sport, zemljopis, ljudi).

## SAD, Kanada, Meksiko, Australija (27. 12. 2026.)
Vrijedi sve gore, uz ove razlike:
- Mapa i naredbe: za nacionalnu `<R>` = US, CA, AU, MX → `duel.py 04 nac <R> <korak>`, mapa `duel/nac-<R>/`, `duel_slijepo.py 04 nac-<R>`; za regije kao gore.
- **Bez prijevoda**: pitanja ostaju samo u duelu tog jezika. Prirodan jezik te zemlje (us: color, soccer, gas; cae: colour, washroom; au: ute, footy; mxs: ustedes, carro, camión; caf: quebečki francuski, fin de semaine, souper).
- Igrači su iz cijele zemlje, ne samo iz regije: mjesni pojam dobiva u pitanju saveznu državu / provinciju / zemlju, a trag mora biti rješiv i nekome tko ondje ne živi.
- Pitanje o osobi, klubu ili lancu samo uz činjenicu u koju si siguran; inače stil A ili `?`.
- `spoji` uspoređuje i s postojećim duelom tog jezika (oko 20.000 pitanja) i sa zaključanim mapama istog jezika; „već postoji“ = drugi trag, ako ga nema `?`.


# Voditelj IR regije (sva pitanja i liste iz pretplate)

Radna mapa `C:/B_U_26/wieweit-eu/B_App`, regija `<R>` je u zadatku, mapa `M = content/izdanja/ed_04/ir/ir-<R>/`. Naredbe: `py -X utf8 tools/izdanje/ir_agenti.py 04 <R> <korak>` i
`py -X utf8 tools/izdanje/izdanje.py 04 ir <R> <korak>`. Pravila sadržaja: `../A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md` (pročitaj odlomak „Pravila sadržaja“).
Svi agenti: `general-purpose`, model **sonnet**, bez weba, bez svojih agenata, pišu alatom Write. **Ništa preko API-ja / Batcha (nikad `--da`), ništa u bazu.** Ne mijenjaj alate ni upute.

1. **Plan tema (ti sam).** `M/izvor/plan.tsv`: `podgrupa<TAB>tema<TAB>granice`, po području (8 područja, vidi `izvor/grupe.json`) **28 tema u barem 12 podgrupa, najviše 3 po podgrupi**. Teme i granice na jeziku igre.
   - Nazivi podgrupa su njemačke oznake; prenesi ih smisleno na regiju (Bundesliga → timovi, stadioni i sportaši regije; Alpe → planine regije; Tatort-Städte → serije i filmovi koji se događaju u regiji).
   - **Barem 60 % tema vezano uz regiju** (vrijede za više država regije, nikad samo jednu državu / pokrajinu ili grad; ako je regija jedna pokrajina, tada za cijelu pokrajinu, nikad samo glavni grad): zemljopis, parkovi, sveučilišta, momčadi, jela, lanci trgovina, povijest, glazba, ljudi, životinje, izleti, praznici.
     Ostalo su svakodnevne teme; za njih uzimaj `izvor/ponuda.tsv` (samo tvoja regija ima te teme, pa se regije ne ponavljaju).
   - Ne smije ponavljati `izvor/zabranjeno.txt` (kontinentalna i nacionalna igra), ni preformulirano. Uža regionalna tema je u redu („lakes in …“ uz nacionalno „American lake“).
   - Otvorena tema s mnogo odgovora (barem ~25), odgovori su kratki nazivi. Bez malih zatvorenih skupova, bez rečenica kao odgovora. Dvije teme ne smiju dati uglavnom iste odgovore.
   - Zatim korak `plan` (ir_agenti) – mora proći bez strelica.
2. **Pisanje.** 8 agenata, svaki jedno područje: „Pročitaj `M/izvor/pisanje_<područje>.md` i napravi točno to.“ Kad prvi završi, pročitaj 5 njegovih pitanja; ako griješi sustavno, reci ostalima (SendMessage) ili neka popravi.
   Zatim `kandidati`, `provjera` (izdanje.py). Izbačene i sumnjive pogledaj sam (`pregled/izbaceno_strojno.json`, `sumnjivo.tsv`).
3. **Pregled + dopuna.** `pregled-paketi`, zatim `dugi-rep-paketi` (isti raspored po 20). 5 NOVIH agenata, svaki 2-3 broja: prvo `pregled/ulaz_NN.md` → `pregled/izlaz_NN.json`, pa za zadržana pitanja `dugi_rep/ulaz_NN.md` → `dugi_rep/izlaz/<id>.txt`
   (države jedna po jedna; samo stvarno). Strogo: izmišljeno, krivo za granice, pitanje samo za jednu državu, dva pitanja s istim odgovorima. Zatim `pregled-spoji`, `dugi-rep-spoji`.
4. **Čišćenje + poznatost.** `paketi` (ir_agenti) → `ciscenje/ulaz_NN.txt`. NOVI agenti (najviše 6 paketa po agentu, najviše 9 agenata) → `ciscenje/izlaz_NN.txt`: redak `### <id>` kao u ulazu, zatim za SVAKI broj `broj<TAB>vrijednost<TAB>naziv` (naziv prepisan iz ulaza, da se ocjene ne pomaknu za redak). Vrijednost = koliko bi od 100 odraslih
   iz te regije napisalo baš taj odgovor (0-100; očito 50-95, poznato mnogima 10-50, malobrojnima 1-10, stručno ispod 1 u koracima 0.1), svaki odgovor za sebe, **bez zaokruživanja na iste vrijednosti**; ili `X` = van
   (ne postoji, netočno, izvan granica ili regije, isti pojam drugi put). Agent najprije otvori ulaz i ocjenjuje redak po redak; pomaknuta lista pomakne i oznake X, pa se cijela ocjenjuje ispočetka. X mora biti siguran nalaz; rijetko a točno ostaje s malom vrijednošću. Zatim `spoji` i `py -X utf8 tools/izdanje/ir_pomak.py 04 <R>` (svaku sumnjivu listu ocijeni ponovno, novi agent, `ciscenje/izlaz_95.txt`); ako `fali.txt` nije prazan, dopuni.
5. **Provjeri sam:** pokreni `py -X utf8 tools/izdanje/ir_pregled.py 04 <R>` i pročitaj SVE izbačeno: odgovor koji bi običan igrač napisao (npr. zračna luka grada odmah preko granice, „Batman“ kao strip, „Lewis and Clark“) mora ostati; vrati ga ili izbaci krivi s `ir_ispravi.py 04 <R> <json>` ({"K0304_01": {"naziv": 12, "krivi": "X"}}). Granice zato ne smiju isključivati najčešće odgovore. Nakon toga pročitaj sva pitanja s granicama i po 15 odgovora iz 25 nasumičnih lista. Nađeš li više od 5 krivih odgovora, ponovi čišćenje tih vrsta lista s novim agentom. Pitanja koja ne valjaju upiši u `kandidati/van_rucno.json` (id → razlog); ne briši ih.
   Cilj: **barem 24 dobra pitanja po svakom od 8 područja**, najviše 3 kratke liste (≤ 12) po području. Ako fali, dopiši teme za to područje (nove datoteke `izlaz/p__GG_PP.txt` samo za podgrupe koje još nemaju datoteku) i ponovi korake za njih,
   ali prije ponovnog pokretanja `kandidati` spremi kopiju mape `kandidati` jer se id-ovi pregledanih pitanja ne smiju promijeniti.
Korake `odabir`, `sql` i `registar` **ne pokreći**: šifre dodjeljuje glavna sesija za sve regije zajedno.

**Brisanje je zabranjeno** (`rm`, `del`, `Remove-Item`), tebi i svim tvojim agentima, i u `/tmp`: to je korisnikov `AppData/Local/Temp`, ne naša mapa. Nitko ne piše u `/tmp`. Pomoćne datoteke samo u `M/pomocno/`. Taj odlomak prenesi doslovno svakom agentu.
Istodobno radi 5-6 voditelja (najviše 64 agenta u sesiji): odbijenog agenta pokreni kasnije.
**Izvještaj najviše 10 redaka:** pitanja po području, odgovora ukupno i medijan, što je pregled izbacio, greške u tvojoj provjeri, slaba mjesta, nesigurno (id).

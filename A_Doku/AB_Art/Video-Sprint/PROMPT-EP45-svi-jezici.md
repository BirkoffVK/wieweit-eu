# EP45 „Kratka pauza“ na svim jezicima sučelja

22. 12. 2026. Kresimir je odobrio hrvatski tekst. Isti postupak kao za EP44: jedan 3D render, mijenja se samo tekst.

- **3D render:** `Video-MPEG-proba/EP45-Ured_v1_0001-0408.mp4`. Skripta za slaganje mora provjeriti da je 1080 x 1920.
- **Natpisi:** `kompleti/build_ep45.py`, rječnik `TEKST` (sada samo `hr`). Dodaj istih 43 jezika kao u `build_ep44.py`.
- **Slaganje:** nova `kompleti/slozi_ep45_svi.py` po uzoru na `slozi_ep44_svi.py` (prepoznaje i zastarjele videe), izlaz `Video-MPEG-proba/E45-Oglas-45/`. Pokreće je Kresimir.

## Tekst

| Polje | Hrvatski | Napomena za prijevod |
|---|---|---|
| `recenice` 1 | Popodne u uredu ... | umorno, dosadno popodne; tri točke ostaju |
| `recenice` 2 | Kratka pauza za mozak! | veselo; ne prevoditi „mozak“ doslovno ako zvuči čudno (npr. „pauza za glavu“) |
| `recenice` 3 | Gotovo za danas! | sve tri vožnje su odigrane |
| `znacke` 1 | Zemlja | **vlastita država igrača** (Land, country), nikako planet Zemlja |
| `znacke` 2 | Interrail | ime, ostaje isto na svim jezicima |
| `znacke` 3 | Europa | kontinent |
| `naslov` | Kratka pauza bez skrolanja | prirodno ime za beskrajno listanje mobitela |
| `podnaslov` | 3 besplatne vožnje svaki dan | uzmi isti prijevod kao u `build_ep44.py` |

- Ispred značke skripta sama piše `1/3`, `2/3`, `3/3`; tekst značke neka bude što kraći.
- **Ne pisati „3 minute“** ni drugo trajanje. Ne spominjati cijenu.
- Sličice u značkama nemaju teksta ni zastava i vrijede za sve jezike.
- Pogledati natpise na najduljim jezicima (npr. fi, hu, ka, hy, ga, mt).

# EP47, EP48 i EP49 na svim jezicima sučelja

22. 12. 2026. Kresimir je odobrio hrvatske verzije sva tri oglasa. Isti postupak kao za EP45: jedan 3D render, mijenja se samo tekst.
Redom EP47, EP48, EP49; svaki posebno do kraja. Zadnja tri oglasa iz niza EP41-EP49.

| | EP47 Kočenje u busu | EP48 Pobjegao im bus | EP49 Brzina ili rijetkost |
|---|---|---|---|
| Render (`Video-MPEG-proba/`) | `EP47-Bus_v2_0001-0408.mp4` (**v2**, ne v1) | `EP48-Bus_v1_0001-0408.mp4` | `EP49-Kafic_v1_0001-0408.mp4` |
| Natpisi (`kompleti/`) | `build_ep47.py` | `build_ep48.py` | `build_ep49.py` |
| Slaganje (nova skripta) | `slozi_ep47_svi.py` | `slozi_ep48_svi.py` | `slozi_ep49_svi.py` |
| Izlaz (`Video-MPEG-proba/`) | `E47-Oglas-47/` | `E48-Oglas-48/` | `E49-Oglas-49/` |

- Tri `build` skripte od sada su tvoje. Rječnik `TEKST` ima samo `hr`; dodaj istih 43 jezika kao u `build_ep45.py`.
- Skripte za slaganje po uzoru na `slozi_ep45_svi.py`. Pokreće ih Kresimir.
- `3 besplatne vožnje svaki dan`: isti prijevod kao u `build_ep45.py`.
- Prijevodi pitanja 05.04.05 i 02.06.30 te nazivi odgovora već su u bazi: uzmi ih odande (samo SELECT), ne prevodi ponovno.
- **Odgovor mora imati smisla u kulturi zemlje** (Kresimir). Za EP48 i EP49 napravi tablicu odgovora po jeziku i pokaži je Kresimiru prije slaganja.

## EP47 (Učenje)

| Polje | Hrvatski | Napomena |
|---|---|---|
| `par` | HR → DE | jezik oglasa → jezik koji se uči |
| `linija` | Grad i priroda | naziv linije 7 u aplikaciji (`lernen.linie_07`), prijevod sučelja |
| `rijec`, `odgovor` | raskrižje, die Kreuzung | riječ `W-07-0152` iz baze, na jeziku oglasa |
| `prije` | Točan odgovor = stanicu dalje | kratko |
| `poslije` | Stanicu dalje! | kratko |
| `naslov` | Uči riječi usput - bez gramatike | „usput“ = u busu, na putu |
| `podnaslov` | Više od 5.000 riječi - prve lekcije besplatne | |

- Oglas na njemačkom (`de`, `de-CH`) ne može učiti njemački: tamo par DE → EN, ista riječ na engleskom.
- **Prvo provjeri koje parove jezika Učenje stvarno nudi.** Ako jezik oglasa nema par s njemačkim, ne odlučuj sam: popiši te jezike i pitaj Kresimira.
- Odgovor se tipka i zapne na zadnja tri slova; to skripta radi sama za svaku riječ. Oznake A1-B2 ostaju.

## EP48 (rijedak odgovor)

| Polje | Hrvatski | Napomena |
|---|---|---|
| `pitanje` | Navedi svjetski poznati muzej u Europi. | iz baze |
| `pravilo` | Što rjeđi odgovor, to dalje stigneš. | kao u ranijim oglasima |
| `oznaka` | Super rijetko! | |
| `odgovor` | Muzej Van Gogha | mora biti raketa i gledatelju poznat, ali ne prvi na pameti |
| `naziv`, `km` | Raketa!, +87 km | naziv vozila kao u ranijim oglasima; km isti |
| `otisao` | A bus? Otišao bez njih! | dosjetka, prevedi po smislu |
| `naslov` | Pazi da ne propustiš stanicu! | |

- U Nizozemskoj je Muzej Van Gogha među prvima na pameti, pa za `nl` (i gdje god je tako) uzmi drugi raketni odgovor iz baze, npr. Deutsches Museum. Isto tako ne muzej iz zemlje oglasa ako ga tamo svi navedu prvi.

## EP49 (Bus protiv rakete)

| Polje | Hrvatski | Napomena |
|---|---|---|
| `pitanje` | Navedi državu u Europi. | iz baze |
| `tko` | Tko će stići dalje? | |
| `ceka` | Ona još razmišlja ... | ona = djevojka na slici |
| `brzo` | Najbrži odgovor, Njemačka, Bus, +29 km | odgovor koji svima prvi padne na pamet |
| `rijetko` | Najrjeđi odgovor, San Marino, Raketa!, +87 km | zamjena: Lihtenštajn |
| `naslov` | Ne pobjeđuje najbrži, nego najrjeđi! | |

- Za talijanski je San Marino blizu i poznat: razmisli o Lihtenštajnu. Za `de`, `de-CH` i `lb` Lihtenštajn ne.
- Za `de` „Najbrži odgovor“ smije ostati Deutschland.

## Prije predaje

Pogledaj natpise na najduljim jezicima (npr. fi, hu, ka, hy, ga, mt) naredbom `--pregled`. Cijenu i pretplatu ne spominji.
Dok Kresimir slaže EP45, ne pokreći drugo slaganje.

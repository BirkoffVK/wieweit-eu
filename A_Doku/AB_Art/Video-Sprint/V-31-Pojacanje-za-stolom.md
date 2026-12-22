# V-31 Pojačanje za stolom (EP31)

**Stanje:** 22. 12. 2026., priča odobrena (Kresimir: „što se tiče priče ok“), krug 2 nije počeo - čeka Kresimirov „kreni“.
**Vrsta:** geg - **Trajanje:** 16,5 s (postojeća verzija)

## Priča

Weit i Little Q sjede na terasi, pred Weit je kroasan. Sleti golub i bulji u nju, a na zidiću sjede još tri. Weit ga otjera mahom, golub se vrati. Poklopi kroasan
staklenim zvonom i zadovoljna je. Golub se okrene zidiću i kimne: sva tri slete na stol. Weit digne zvono i preda kroasan.
Prva sekunda: kroasan i golub koji slijeće. Obrat: golub pozove pojačanje. Zadnja sekunda: Little Q se smije, Weit sporo trepne u kameru.

## Scena i kamera

`SC_03_Cafe_Terrace`; stol oko (1,1, −3,0), Weit na x 0,3, Little Q na x 1,9, okrenuti jedno drugome; zidić s golubovima na y −4.
Sadašnja kamera: smjer 15, nagib −0,1. Prije modela odlučiti stranu kamere: vide li se oba lica, golubovi na zidiću i kroasan odjednom.

## Predmeti (sve novo osim likova)

| Predmet | U sceni | Pomični dijelovi |
|---|---|---|
| Golub (jedan model, četiri primjerka) | `EP31_Golub_1..4` | glava s vratom, dva krila, možda rep |
| Kroasan | `EP31_Kroasan` | cijeli i pojedeni u nekoliko stupnjeva (sada se samo smanji) |
| Stakleno zvono s ručkicom | `EP31_Zvono` | cijelo se diže; rub mora odsjajiti da se vidi na bijelom |
| Četvrtasti stol s terase | `I_UL_StolCetvrtasti.001` | - |
| Stolice s terase | `I_UL_Stolica.004`, `.005` | - |
| Šalica s tanjurićem | `I_UL_Salica.003` | postoji finalni tanjurić, vidi katalog (UL_Tanjuric) |
| Zidić | dio `I_UL_Terasa` | samo komad na kojem stoje golubovi |

## Pokreti

- Likovi, postojeće: A04, A18 (tjera goluba), A213 (zvono), A12 (smijeh), A189 (treptaj), A174.
- Golub (nema šifru A, pokret je u skripti epizode): slijetanje s kočenjem krilima, polijetanje, hod s kimanjem glave, buljenje s nagibom glave, kimanje
  pojačanju, kljucanje. Kroasan nestaje zalogaj po zalogaj.

## Odluke i primjedbe

- 22. 12. Claude, dogovoreno s Kresimirom: novi kvalitetni modeli, doraditi animacije koje nedostaju, iskoristiti postojeće gdje se može.
- Namig je Wieov potpis; Weit umjesto namiga ima zadovoljan izraz (napomena u fondu).

## Datoteke

Sada: `kompleti/ep31_pojacanje_za_stolom.py` (ne mijenjati), `Video -2 krug/EP31_Terasa_Golubovi_clean.blend`. Nova skripta: `ep31_golubovi_krug2.py`.

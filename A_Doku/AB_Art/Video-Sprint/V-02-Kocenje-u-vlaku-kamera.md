# V-02 kamera – Kočenje u vlaku (EP02)

**Uz sprint:** `V-02-Kocenje-u-vlaku.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena po jezgri sprinta (sprint još nije izveden); točne sličice pokreta preuzeti iz izvještaja kad bude.

## Načelo

Polazna točka je postojeća kamera scene `CAM_9x16_SC04_Prozor` (svijet (-3,7; -0,3; 1,25), cilj (-3,7; 2,5; 1,1), 22 mm): stoji u hodniku i gleda poprijeko u odjeljak sa stolićem na x = -3,7. To je pogled sa strane koji sprint traži: ruka lika 903 i mobitel leže okomito na smjer gledanja, pa se razmak između šake i mobitela vidi u punoj duljini. Prijedlog: početi bliže na liku 903 i mobitelu, odmaknuti se dok gleda kroz prozor (otkriti putnika i krajolik prije kočenja), u kočenju kratki trzaj kamere, na kraju rez na krupni plan za uzimanje mobitela, čuđenje i uši.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–2 s | 001–048 | srednji plan: 903 od pasa gore, cijeli stolić, mobitel na daljem rubu; lice u gornjoj trećini | KAM_A: u hodniku, oko 1,3 m od lika 903 poprijeko, 1,05 m visoko (oči sjedećeg lika 903 + oko 0,1 m, izmjeriti u koraku 01); x pomaknut prema liku 903 tako da je mobitel u sredini | 30 mm | mirno; gesta (A178) i posezanje (A179) usred kadra | bez reza, prelazi u pokret |
| 1a | 2–4,6 s | 049–110 | od srednjeg do širokog: 903 gleda kroz prozor, otkriva se sporedni putnik nasuprot i krajolik u prozoru | KAM_A pomiče se prema sadašnjoj točki `CAM_9x16_SC04_Prozor` (x = -3,7) | 30 → 22 mm | zum unazad i bočni pomak, ease-in-out | bez reza |
| 1b | 4,6–5 s | 111–120 | široki: oba lika, stolić, prozor | sadašnja točka (-3,7; -0,3; 1,25) | 22 mm | mirno | bez reza |
| 2 | 5–8 s | 121–192 | široki: kočenje (krajolik uspori, putnik se nagne, 903 u naslon, mobitel klizi) | ista | 22 mm | trzaj kamere 121–132 (vidi ključne sličice), zatim mirno | rez na 193 |
| 3 | 8–10 s | 193–240 | krupni: glava lika 903 i šaka na stoliću; mobitel u šaci | KAM_B: u hodniku, oko 0,9 m od lika 903, malo ispred njega (u smjeru u kojem gleda), na visini očiju; lice u tričetvrt profilu | 40 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_A (izmjeriti u koraku 01) | 30 mm | između glave lika 903 i mobitela |
| 048 | KAM_A | 30 mm | isto |
| 110 | (-3,7; -0,3; 1,25) | 22 mm | sadašnji cilj (-3,7; 2,5; 1,1) |
| 120 | isto | 22 mm | isto |
| 121 | isto | 22 mm | isto |
| 124 | isto + 3 cm u smjeru vožnje, nagib 1° naprijed | 22 mm | isto |
| 132 | isto (natrag) | 22 mm | isto |
| 192 | isto | 22 mm | isto |
| 193 | KAM_B | 40 mm | između glave lika 903 i šake na stoliću |
| 240 | KAM_B | 40 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 049–110; trzaj 121–124 brzo (Bézier bez ravnog početka), 124–132 ease-out natrag; ostalo konstantno. Rez = marker s kamerom na 193, kao u EP13 i EP14. Smjer vožnje vlaka (+x ili -x) izmjeriti u koraku 01; o njemu ovisi i strana trzaja i na kojem sjedalu sjedi 903 (leđima u smjeru vožnje).

## Zašto ovako

- Razmak koji nedostaje (najmanje 8 cm po sprintu) je cijela procjena: u prvom kadru mora biti velik i vodoravan u slici.
- Odmak prije kočenja priprema sva tri znaka kočenja (krajolik, putnik, naslon). Da je kadar tijesan do 121, kočenje bi se vidjelo samo na mobitelu, a sprint upozorava da tada klizanje izgleda kao čarolija.
- Trzaj kamere od 3 cm pojačava trzaj vozila (dodatak `trzaj`); kamera je „u vagonu“ pa se trese s njim. Dulje tresenje bi smetalo praćenju mobitela.
- Rez na kraju: uzimanje ne gledajući, čuđenje (F06) i uši su potpis lika 903 i moraju biti u krupnom planu na mobitelu. Lice i šaka moraju biti u istom kadru, da se vidi da ruka radi sama.

## Provjera na slici

- Sličica 040: šaka ispružena, mobitel dalje od šake; razmak čitljiv na 540 piksela širine.
- Sličica 115: vide se 903, putnik nasuprot, stolić s mobitelom i krajolik u prozoru.
- Sličice 121–150: nagib putnika i trzaj vidljivi (sprint V-02-03).
- Sličica u kojoj se mrda ušima (oko 225): obje uši u kadru, lice izvan gornjih i donjih 15 %.

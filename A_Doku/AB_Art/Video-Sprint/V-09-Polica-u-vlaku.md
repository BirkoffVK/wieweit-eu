# Sprint V-09 – Polica u vlaku (EP09)

**Stanje:** nije započet
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_04 Unutrašnjost vlaka (`SC_04_Train_Interior.blend`, modul `vlak_unutra.py`)
**Likovi:** 104 i 903
**Pitanje:** Koliko je visoko?
**Cijena:** niska

## Priča

104 dolazi s kovčegom i odmjeri policu za prtljagu. Kamera se digne za njegovim pogledom: gore, među velikim koferima, već stoji sićušan kovčeg lika 903. Kamera se spusti na 903, koji sjedi ispod police, gleda kroz prozor i ništa ne primjećuje. Kako je kovčeg dospio gore, ostaje neriješeno.

Kriva procjena je gledateljeva: polica je previsoka i za najvećeg lika, a najmanji je svoj kovčeg već spremio.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | 104 dođe hodnikom s kovčegom (A31), stane (A37) i odmjeri policu (A178, cilj gore). |
| 3–6 s | 073–144 | Kamera se digne za njegovim pogledom: na polici, među velikim koferima, mali kovčeg. |
| 6–10 s | 145–240 | 104 pogleda dolje (A174, F06). Rez na 903: sjedi ispod police, gleda kroz prozor (A22), mrda ušima (A175). |

## Postojeće

A31 vuče kovčeg, A37, A174, A04, A22, A175, F06, F09. Police za prtljagu s koferima, sjedala, kovčeg na kotačićima.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a; cilj je iznad glave |
| Mali kovčeg u boji lika 903 | niska | umanjeni postojeći kovčeg, boja odjeće lika 903 |
| Okomiti pomak kamere | niska | ključne sličice kamere |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Polica za prtljagu je na oko 1,36 m. Lik 104 visok je 1,32 m.
- Na policama već stoje koferi.
- U hodniku su stupovi `VL_Stup` (na 5,0/−0,35 i 6,3/0,45 u jedinicama modela).
- A31 je dosad proban samo na aerodromu. Iz te probe: put s kovčegom ne voditi uz red sjedala, kotači su se penjali na sjedala.

## Koraci

### V-09-01: scena

- Izaberi odjeljak u kojem se iz hodnika vide i polica i sjedalo ispod nje.
- Mali kovčeg na policu između dva velika. Boja mora jasno pripadati liku 903: usporedi na slici kovčeg i lik jedan uz drugoga.
- 903 sjedi ispod te police, uz prozor.
- Kamera 9:16: okomit pomak od kovčega na podu, preko lica lika 104, do police pri vrhu kadra. Druga kamera za rez na 903.
- Izmjeri: visinu police, visinu očiju lika 104, doseg njegove ruke prema polici.

### V-09-02: radnja

- Hod s kovčegom po hodniku, 1–1,5 m, zaustavljanje. Kotačići na tlu u svakoj sličici.
- Gesta prema polici: ruka gore, jedno oko zatvoreno, kim. Ruka ne doseže policu; to se smije vidjeti.
- Kamera kreće gore tek kad 104 pogleda gore. Pomak traje oko 1,5 s, staje na malom kovčegu, kratka stanka.
- 104 spusti pogled prema 903: F06.
- Rez: 903 gleda van, uši.

### V-09-03: animatic

- Film 9:16.
- Posebno: prepoznaje li se mali kovčeg kao kovčeg lika 903 prije reza na njega. Ako ne, pojačaj boju ili dodaj isti detalj (npr. traku) na kovčeg i na lik.

## Na što paziti

- Priča nema rješenja i ne treba ga. Ne dodaji objašnjenje kako je kovčeg dospio gore.
- 104 ovdje ne griješi i ne pobjeđuje. Iznenađen je.
- Ruka koja drži ručku kovčega ostaje na ručki tijekom geste; gesta ide drugom rukom.

## Isporuka

`kompleti/ep09_polica_u_vlaku.py`, `kompleti/EP09_Vlak_Polica.blend`, slike `renderi/ep09_*.png`, `renderi/EP09_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Katalog, poglavlje 7: A31 proban u hodniku vlaka. Mali kovčeg u `POPIS_REKVIZITA.md` i popis asseta.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod vagona | `I_VL_Pod` | 104 hoda, kotačići kovčega na podu |
| Lijeva stjenka | `I_VL_Stjenka` (bez rotacije, strana y+) | polica za prtljagu i prozor su dio iste mreže; 903 gleda kroz prozor |
| Sjedalo malog lika | `I_VL_Sjedalo2.005` | 903 na njemu sjedi |
| Dva velika kofera na polici | `I_VL_KoferiPolica_1`, `EP09_KoferiPolica_desno` | mali kovčeg stoji među velikima |
| Mali kovčeg | `EP09_Kofer_107` (kolekcija `EP09_KoferMali_107`) | rekvizit priče |
| Kovčeg lika 104 | `EP09_Kofer_127` (`AE_KoferKotaci`) | 104 ga vuče |
| Nužno | `CAM_EP09_9x16_Polica`, `CAM_EP09_9x16_Mali`, svjetla `SC04_Svjetlo_*` i `Sunce_SC04_Kamere_Svjetlo`, `KT_*` | kamere, svjetlo, kontaktne točke |

**Van:** desna stjenka `I_VL_Stjenka.001` (s policom i prozorima), strop sa svjetiljkama `I_VL_StropSvjetla`, čela `I_VL_Celo` i `I_VL_Celo_Puno`, sva ostala sjedala `VL_Sjedalo2` (sve instance osim `.005`), stolići `VL_Stolic`, uređaji `EK_Telefon`, `EK_Tablet`, `EK_Laptop`, regal `I_VL_StalakPrtljaga`, stupovi `VL_Stup`, svi ostali koferi na policama (`VL_KoferiPolica_1…4` u `SC04_Putnici_Prtljaga` osim dvaju gore), cijela kolekcija `SC04_Krajolik` (tlo, drveće, kamenje, grmlje, trava, kuće, brijegovi, oblaci, `SC04_Krajolik_Pomak`).
**Iznimke boje:** nema. Mali kovčeg je bijel kao i ostali i prepoznaje se po veličini među velikima; lokalne zamjenske boje velikih kofera (`BOJE_VELIKI`) i boje malog kovčega (`EP09_KoferMali_*`) otpadaju.
**Za skriptu:** u `ep09_polica_u_vlaku.py` nakon uklanjanja lika za mjerilo, a prije `AN.tlo` (Z0), sakriti sve s popisa „Van" i materijale svih preostalih objekata i instanciranih kolekcija (uključujući lokalne kopije `EP09_VL_KoferiPolica_*` i mali kovčeg) zamijeniti s `EP_Bijelo`; ispisati popis vidljivih objekata. Epizoda je izvedena: animatic treba ponoviti s čistom scenom.

## Izvještaj

(piše se nakon izvedbe)

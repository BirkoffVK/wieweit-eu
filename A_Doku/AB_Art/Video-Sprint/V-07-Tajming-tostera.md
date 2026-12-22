# Sprint V-07 – Tajming tostera (EP07)

**Stanje:** V-07-01 i 02 izvedeni 20. 12. brzo (bez slika, mjerenja i animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A57)
**Scena:** SC_09 Kuhinja (`SC_09_Kitchen.blend`, modul `kuhinja.py`)
**Likovi:** 100 i 903
**Pitanje:** Koliko još?
**Cijena:** niska

## Priča

100 stoji pred tosterom i procjenjuje kad će tost iskočiti. Pogleda na sat i kimne „sad" – ništa. Još jednom – ništa. Okrene se prema liku 903 da pokaže da ima sve pod kontrolom, a tost mu iza leđa iskoči u visokom luku i padne na tanjur pred 903.

Kriva procjena: 100 dvaput pogodi krivi trenutak, a pravi propusti jer se hvali.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–4 s | 001–096 | 100 pred tosterom. Pogleda na sat (A03), kimne (A57) – ništa. Ponovi – ništa. |
| 4–6 s | 097–144 | Namigne (F12) i okrene se prema 903 (A20). |
| 6–10 s | 145–240 | Tost iskoči, preleti kuhinju i sleti na tanjur pred 903. 903 mrda ušima (A175). 100 se okrene natrag (A20), F06, A13. |

Gesta odmjeravanja se ovdje ne koristi. Procjena je pogled na sat i kimanje.

## Postojeće

A01 stoji i diše, A03 čeka, A174, A20 okrene se, A04 sjedi, A13, A175, F12, F03, F06. Toster na radnoj ploči, stol sa stolicama.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A57 potvrdno klimanje glavom | niska | iz V-00a |
| Kriška tosta | niska | zaseban predmet |
| Tanjur na stolu | niska | pred likom 903 |
| Let tosta po luku | niska | animacija predmeta, namjerno pretjeran |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Toster nije zaseban model: dio je modela `KH_Sitnice` (s kuhalom i staklenkama) na stražnjoj radnoj ploči.
- Stol je oko 2,5 m od tostera.
- Nije poznato ima li toster otvor za krišku.

## Koraci

### V-07-01: scena

- Pogledaj model tostera. Ako nema otvor, dodaj ga u `kuhinja.py` i izgradi samo taj kit (`bash gradi_kit.sh KH_Kit`). Kriška ne smije izlaziti kroz punu plohu.
- Kriška tosta u tosteru (viri vrh ili je skrivena), tanjur na stolu pred mjestom lika 903.
- 903 sjedi za stolom, licem prema kameri ili u poluprofilu. 100 stoji pred radnom pločom.
- Kamera 9:16: toster u sredini, luk leta u gornjoj trećini, stol s likom 903 u prednjem planu.
- Izmjeri: udaljenost toster-tanjur, visinu stropa, najvišu točku luka koja još stane u kadar.

### V-07-02: radnja

- Dva kruga „sat pa kim": svaki oko 2 s. `ceka` skrati na oko 1,2 s. Drugi krug malo brži od prvog.
- Nakon svakog kima kratka stanka u kojoj se ništa ne dogodi. Stanka je geg.
- Okret prema 903 uz namig. 100 je leđima okrenut tosteru kad tost iskoči.
- Let: oko 1,2 s, visok luk, kriška se vrti. Sleti na tanjur 2 mm iznad plohe, s malim odskokom.
- 903 prati let pogledom (A174 na krišku), zatim uši.
- 100 se okrene natrag, vidi prazan toster: F06, A13.

### V-07-03: animatic

- Film 9:16.
- Posebno: može li oko pratiti let na ekranu mobitela. Ako ne, uspori let ili povećaj krišku.

## Na što paziti

- Kriška je povećana kao i drugi mali predmeti; mora se vidjeti u letu.
- Ruka sa satom je slobodna ruka; druga ne radi ništa.
- 903 ne jede tost. Kraj je na ušima i na licu lika 100.

## Isporuka

`kompleti/ep07_tajming_tostera.py`, `kompleti/EP07_Kuhinja_Toster.blend`, slike `renderi/ep07_*.png`, `renderi/EP07_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Kriška i tanjur u `POPIS_REKVIZITA.md` i popis asseta. Ako je toster dobio otvor, upiši izmjenu modela.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | `I_KH_Pod` | 100 stoji, stol i stolica stoje |
| Radna ploča | `I_KH_PlocaStraga` | toster stoji na njoj |
| Donji ormarići ispod tostera | `KH_Donji` i `KH_Donji_Vrata` na x -1,6 i -1,0 (toster je na x oko -1,25) | bez njih ploča lebdi |
| Toster | samo toster iz `KH_Sitnice`, kao zaseban predmet | priča |
| Kriška tosta | novi rekvizit | leti na tanjur |
| Tanjur | novi rekvizit | kriška sleti na njega |
| Stol | `I_KH_Stol` | tanjur stoji na njemu |
| Stolica lika 903 | jedna `KH_Stolica` | 903 sjedi |
| Kamera | nova kamera epizode 9:16 | kadar epizode |
| Svjetla | `SC09_Svjetlo_*`, `Sunce_SC09_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

**Van:** zidovi (`KH_ZidStraga`, `KH_ZidLijevo`, `KH_ZidDesno`), hodnik (`KH_Hodnik`, `KH_ZidHodnik`, `KH_TepihHodnik`, `IN_DrvceTegla_Malo`, svjetlo `SC09_Hodnik`), hladnjak `KH_Hladnjak`, ostali donji ormarići, sudoper `KH_Sudoper`, štednjak `KH_Stednjak`, desni niz s `KH_PlocaDesno`, gornji ormarići `KH_Gornji`, otvorena polica `KH_PolicaOtvorena`, napa `KH_Napa`, `IN_Visece`, kuhalo i staklenke iz `KH_Sitnice`, kuhače `KH_Kuhace`, `IN_Lisnata`, žardinjera `KO_Zardinjera`, slika `IN_Slika`, `IN_DrvceTegla`, tepih `KH_Tepih`, ostale tri stolice, cijela kolekcija `SC09_Vani`.
**Iznimke boje:** nema.
**Za skriptu:** skripta `ep07_tajming_tostera.py` još ne postoji: odmah na početku sakriti sve što nije na popisu, preostalim objektima dati `EP_Bijelo` (u epizodi, ne u kitu) i ispisati vidljive objekte. Instanca `KH_Sitnice` ne smije ostati cijela: toster treba kao zaseban predmet (uz otvor za krišku iz V-07-01), kuhalo i staklenke ne učitati.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep07_tajming_tostera.py`, `Video-Out-blender/EP07_Kuhinja_Toster.blend`. Kriška i tanjur lokalno u skripti (toster u KH_Sitnice nije mijenjan; kriška kreće 3 cm ispod vrha tostera). 100 (pred tosterom, gleda +y): sat + kim 49, sat + kim 94, namig 104, okrenut prema 903 124. Tost iskoči 145, luk ~1,75 m, vrti se, tanjur 174 + odskok. 903 (107, na KH_Stolica.001) prati pogledom, veseo, uši 184. 100 natrag 192, F06, A13 202. Kamera CAM_EP07_9x16_Kuhinja. Bez slika i mjerenja (brzi prolaz).

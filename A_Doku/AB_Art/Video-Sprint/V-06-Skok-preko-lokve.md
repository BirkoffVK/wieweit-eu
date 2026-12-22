# Sprint V-06 – Skok preko lokve (EP06)

**Stanje:** V-06-01 i 02 izvedeni 19. 12. brzo (bez animatica), čeka pregled; prevara niskog kadra još nije uvjerljiva
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_07 Park (`SC_07_Park.blend`, modul `park.py`)
**Likovi:** 100
**Pitanje:** Koliko je daleko?
**Cijena:** niska (jeftina verzija; puni skok A45 se ne radi)

## Priča

100 stane pred lokvu. U niskom kadru lokva izgleda kratko. Odmjeri je, namigne i skoči. Visoki kadar otkriva da je lokva duga nekoliko metara, a 100 stoji u sredini.

Kriva procjena: iz niskog kuta perspektiva skrati lokvu. Gledatelj je prevaren zajedno s likom.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | Nizak kadar uz rub lokve. 100 dođe (A02, A37), odmjeri lokvu (A178), namigne (F12). |
| 3–6 s | 073–144 | Zamah za skok (A45, faza zamaha). Na vrhu zamaha rez. |
| 6–10 s | 145–240 | Visok kadar po dubini: pljusak, 100 stoji usred duge lokve (A45, faza doskoka). F06, slegne ramenima (A36), pogled u kameru (A174). |

Ovo je jedina priča koja smije završiti slijeganjem ramenima i pogledom u kameru.

## Postojeće

A02, A37, A174, A36 slegne ramenima, F12, F03, F06. Staza u parku.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a; cilj je dalji rub lokve, prema dolje |
| A45 skakanje – faze zamaha i doskoka | niska | čučne i zamahne rukama; doskok u raskorak. Let se ne animira, skriva ga rez |
| Lokva | niska | ravna ploha, 4–6 mm iznad tla, blago sjajna |
| Pljusak | niska | stilizirano: vijenac kapljica koji naraste i padne, bez fizike |

## Što znamo o sceni

- Ništa posebno izmjereno. Lokva je novi predmet; njezinu duljinu i položaj određuje ovaj sprint.
- Polazna mjera (prijedlog): lokva duga oko 4 m i široka oko 1,2 m, položena po dubini staze.

## Koraci

### V-06-01: scena i dva kadra

- Postavi lokvu na stazu ili uz nju. `provjeri_zfight_scena.py` = 0.
- Niska kamera uz rub lokve, tik iznad tla, gleda duž lokve prema liku: lokva mora izgledati kao da je duga jedan korak.
- Visoka kamera po dubini: vidi se cijela duljina.
- Slike: oba kadra s likom na rubu. Ovo je ključna proba priče: ako niski kadar ne vara, mijenjaj kut i žarišnu duljinu dok ne počne.

### V-06-02: radnja

- Dolazak, zaustavljanje, gesta prema daljem rubu, namig.
- Zamah: koljena se saviju, ruke idu natrag pa naprijed, tijelo se nagne. Rez na najvišoj točki zamaha.
- Nakon reza lik je već u lokvi, u doskoku, oko trećine duljine od početka. Pljusak počinje na prvoj sličici novog kadra.
- Iznenađenje, slijeganje ramenima, pogled u kameru.

### V-06-03: animatic

- Film 9:16, dva kadra.
- Posebno: radi li rez. Jeftina verzija ovisi o tajmingu reza i pljuska; probaj rez 2 sličice ranije i 2 kasnije i preporuči jednu.

## Na što paziti

- Stopala u lokvi stoje na tlu, ne na plohi vode.
- Pljusak ne smije prekriti lice.
- Proširenje (suhim rubom prođe 903 gledajući u mobitel) nije dio jezgre.

## Isporuka

`kompleti/ep06_skok_preko_lokve.py`, `kompleti/EP06_Park_Lokva.blend`, slike `renderi/ep06_*.png`, `renderi/EP06_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

A45 u katalogu: „djelomično – zamah i doskok, bez leta". Lokva i pljusak u `POPIS_REKVIZITA.md` i popis asseta.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Tlo | `SC07_Trava` (ploha tla, bez raspršene trave) | 100 hoda i stoji |
| Lokva | `EP06_Lokva` | predmet priče |
| Pljusak | kapljice `EP06_Kap_*` | doskok u lokvu |
| Kamere | `CAM_EP06_1_Nisko`, `CAM_EP06_2_Visoko` | dva kadra epizode |
| Svjetlo | `Sunce_SC07_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

**Van:** staza `SC07_Staza_Ulaz` i ostale staze, gredice uz lokvu i sve ostale (`PK_Gredica`, `PK_Gredica_Mala`), trg i fontana (`PK_Trg`, `PK_Fontana`), klupe `KO_Klupa`, svjetiljke `KO_Svjetiljka`, drveće `PR_Drvo_*`, grmovi `PR_Grm_*`, kamenje `PR_Kamen_*`, raspršena trava `PR_Trava_*`, ograda `PK_Ograda` i stupovi `PK_Stup`, cijela kolekcija `SC07_Ulice` (ceste, kuće, pločnici, brijegovi, oblaci).
**Iznimke boje:** lokva neutralno siva, tamnija od tla i blago sjajna, bez plave (umjesto `EP06_Voda`); kapljice svjetlo sive ili prozirne (umjesto `EP06_Kapljica`).
**Za skriptu:** u `ep06_skok_preko_lokve.py` sakriti sve u `SC07_Park` i `SC07_Ulice` što nije na popisu, tlu dati `EP_Bijelo`, lokvi i kapljicama sivo, i ispisati vidljive objekte. Pazi: `AN.tlo` sada mjeri visinu na stazi, koja je malo iznad trave; bez staze lokvu i lika spustiti na tlo. Izvedeno bez animatica: niski kadar ponovno procijeniti na čistoj sceni (bez staze i gredica lokva drukčije vara), pa animatic.

## Izvještaj

(piše se nakon izvedbe)

19. 12.: `kompleti/ep06_skok_preko_lokve.py`, `Video-Out-blender/EP06_Park_Lokva.blend`, slike `renderi/ep06_radnja_*.png`. Lokva lokalno u skripti (nepravilna elipsa 3,90 × 1,25 m, 5 mm iznad tla, tamna sjajna) na stazi između gredica, po dubini -y od y -3,95 do -7,85. 100 dođe (stao 57), odmjeri dalji rub (61), namigne (82), zamah A45 do vrha (141), rez u 142 na visok kadar: doskok u trećini lokve (166), pljusak 14 kapljica (vijenac naraste i padne, 16 sličica), iznenađen, slegne ramenima (174), pogled u kameru (200). Kamere CAM_EP06_1_Nisko (tik iznad tla na dalekom kraju lokve, 50 mm) i 2_Visoko. Nizak kadar još ne skraćuje lokvu dovoljno: lokva je velika ploha u prvom planu. Probano i 110 mm iza ograde - tada se lokva ne vidi (rub pločnika). Animatic nije renderiran.

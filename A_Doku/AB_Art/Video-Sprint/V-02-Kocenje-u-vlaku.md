# Sprint V-02 – Kočenje u vlaku (EP02)

**Stanje:** V-02-01 i 02 izvedeni 19. 12. brzo (bez animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_04 Unutrašnjost vlaka (`SC_04_Train_Interior.blend`, modul `vlak_unutra.py`)
**Likovi:** 903 i jedan sporedni putnik
**Pitanje:** Koliko je daleko?
**Cijena:** niska

## Priča

Mobitel lika 903 leži na daljem rubu stolića. 903 odmjeri udaljenost i pokuša ga dohvatiti, ali ruka je prekratka. Pažnju mu odvuče prozor. Vlak zakoči, mobitel sam dokliže pod njegovu ruku. 903 ga uzme ne gledajući i tek se onda začudi.

Kriva procjena: 903 misli da može dohvatiti mobitel. Nagrada dolazi sama, jer je on već zaboravio na njega.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–2 s | 001–048 | Mobitel svijetli na daljem rubu stolića. 903 ga odmjeri (A178) i posegne (A179) – prekratko. |
| 2–5 s | 049–120 | Odustane i zagleda se kroz prozor (A22). Ruka ostaje na stoliću. |
| 5–8 s | 121–192 | Vlak koči: krajolik uspori, sporedni putnik se nagne naprijed, mobitel dokliže pod ruku lika 903. |
| 8–10 s | 193–240 | 903 uzme mobitel ne gledajući (A27), pogleda ga (F06), mrda ušima (A175). |

## Postojeće

A04 sjedi, A22 gleda kroz prozor, A27 uzme mobitel sa stola, A174, A175, F06, F09. Odjeljci s dva para sjedala licem u lice i stolićem.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a |
| A179 poseže za predmetom izvan dosega | niska | nova funkcija: ruka do kraja ispružena, šaka stane prije predmeta |
| Klizanje mobitela po stoliću | niska | animacija predmeta, 2 mm iznad ploče |
| Usporavanje krajolika | niska | provjeri kako se krajolik iza prozora sada kreće |
| Trzaj pri kočenju | niska | parametar postojećeg njihanja vozila (A01) |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Ploča stolića je oko 0,48 × 0,49 m. Ruka lika 903 duga je 0,23 m.
- 903 mora sjediti **leđima u smjeru vožnje**, jer samo tada mobitel pri kočenju klizi prema njemu.
- Sporedni putnik sjedi nasuprot, gleda u smjeru vožnje i pri kočenju se nagne naprijed.
- Sporedni putnik je bilo koji izvezeni lik osim 100, 104 i 903 (`lik3_101`–`lik3_129`). Izaberi srednju građu i upiši broj u izvještaj.

## Koraci

### V-02-01: scena

- Smjesti 903 i sporednog putnika u isti odjeljak, nasuprot. Mobitel na dalji rub stolića, ekran upaljen.
- Izmjeri: udaljenost ramena lika 903 do mobitela, najveći doseg šake, koliko centimetara nedostaje. Ako nedostaje manje od 8 cm, pomakni mobitel dalje: razmak se mora vidjeti.
- Kamera 9:16 sa strane: lice 903 u gornjoj trećini, stolić i mobitel u sredini, prozor u pozadini.

### V-02-02: radnja

- A179: ruka se pruži do kraja, trup se nagne koliko kostur dopušta, šaka zastane i kratko zatreperi iznad stolića. Zatim ruka klone na ploču.
- Kočenje se mora vidjeti na tri mjesta istodobno: krajolik uspori, sporedni putnik se nagne naprijed, 903 se nasloni u naslon.
- Mobitel klizi ravno, usporava i staje pod šakom. Ne rotira se.
- A27 traži da je mobitel u dosegu: nakon klizanja provjeri doseg (`AN.provjera`).

### V-02-03: animatic

- Film 9:16.
- Posebno: ako se kočenje ne vidi, klizanje izgleda kao čarolija. Pokaži animatic nekome tko ne zna priču ili provjeri na slikama sličica 121–150 vidi li se nagib putnika.

## Na što paziti

- Mobitel na stolu je povećan kao i u ruci; neka ostane iste veličine kroz cijeli film.
- Šaka i mobitel ne smiju u ploču stola: `AN.popravi_sudare`.
- 903 na kraju ne slavi. Čudi se i mrda ušima.

## Isporuka

`kompleti/ep02_kocenje_u_vlaku.py`, `kompleti/EP02_Vlak_Kocenje.blend`, slike `renderi/ep02_*.png`, `renderi/EP02_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

A179 u katalog i popis asseta (gotovo). Trzaj pri kočenju kao parametar A01 u poglavlje 7 kataloga.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod vagona | `I_VL_Pod` | sjedala stoje na njemu |
| Sjedalo lika 903 | `I_VL_Sjedalo2.001` | 903 sjedi, leđima u smjeru vožnje |
| Sjedalo putnika | `I_VL_Sjedalo2` | sporedni putnik sjedi; na njemu se vidi kočenje |
| Stolić | `I_VL_Stolic` | mobitel leži i klizi po njemu |
| Mobitel | `EP02_Telefon` | rekvizit priče |
| Stjenka s prozorom uz 903 | `I_VL_Stjenka` (lijeva, strana +y) | 903 gleda kroz prozor (A22); polica za prtljagu dio je istog modela i ostaje prazna |
| Krajolik: pomak, tlo, stabla | `SC04_Krajolik_Pomak`, `SC04_Tlo`, instance `PR_Drvo_*` u `SC04_Krajolik` | kroz prozor se vidi kako vlak uspori |
| Kamera | `CAM_EP02_9x16_Odjeljak` | kadar epizode |
| Svjetla | `SC04_Svjetlo_*`, `Sunce_SC04_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

**Van:** desna stjenka (`I_VL_Stjenka.001`), čela `VL_Celo` i `VL_Celo_Puno`, strop `VL_StropSvjetla`, sva ostala sjedala `VL_Sjedalo2` i stolići `VL_Stolic`, stupovi `VL_Stup`, stalak za prtljagu `VL_StalakPrtljaga`, koferi `VL_KoferiPolica_*`, uređaji iz osnovne scene (`I_EK_Telefon`, `I_EK_Tablet`, `I_EK_Laptop`), u krajoliku kamenje, grmovi i trava (`PR_Kamen_*`, `PR_Grm_*`, `PR_Trava_*`), selo (`UL_Kuca_*`), brijegovi `SC04_Brijeg_*`, oblaci `PR_Oblak_*`.
**Iznimke boje:** ekran mobitela smije biti svjetlo siv (bez boje) da se mobitel odvoji od bijelog stolića; stabla svjetlo siva ako se bijela ne odvajaju od neba.
**Za skriptu:** u `ep02_kocenje_u_vlaku.py` umjesto sakrivanja samo tableta i laptopa sakriti sve što nije na popisu, preostalim objektima (i mobitelu iz `EK_Kit`) dati `EP_Bijelo` u epizodi, ne u kitu, i ispisati vidljive objekte. Izvedeno bez animatica: scenu i radnju (slike) ponoviti s čistom scenom, pa tek onda animatic.

## Izvještaj

(piše se nakon izvedbe)

19. 12.: `kompleti/ep02_kocenje_u_vlaku.py`, `Video-Out-blender/EP02_Vlak_Kocenje.blend`, slike `renderi/ep02_radnja_*.png`. Odjeljak sa stolićem I_VL_Stolic (x -4,05, strana +y); 903 (lik 107) na I_VL_Sjedalo2.001 uz prozor, leđima u smjeru vožnje; sporedni putnik **lik 112** (građa z) nasuprot. Stari tablet i laptop sa stolića sakriveni. Mobitel EK_Telefon ×1,6 na daljem rubu; nedostaje 19,7 cm. Odmjeri (5), posegne (do 58), kroz prozor (61), kočenje u 121: krajolik (SC04_Krajolik_Pomak, ključevi prepisani u epizodi) s 7 m/s na petinu do 7 s, trzaj putnik naprijed (1,2), 903 natrag; mobitel klizi ravno i staje pod šakom (162); uzme ga ne gledajući (198, A27 složen ključevima jer uzmi_mobitel traži stanje „na_stolu“), F06, uši (226). Kamera CAM_EP02_9x16_Odjeljak iz prolaza ukoso. Mobitel se na početku slabo vidi (uz šaku putnika). Animatic nije renderiran.

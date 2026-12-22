# Sprint V-17 – Ekspres bez napretka (EP17)

**Stanje:** v2 20. 12. (po V-00 5.8: bez reza, scenarij pogleda, lica obaju likova, emocije jak), čeka pregled
**Preduvjet:** `V-00-Pregled.md`
**Scena:** SC_08 Aerodrom (`SC_08_Airport.blend`, modul `aerodrom.py`)
**Likovi:** 100 i 104
**Pitanje:** Koliko brzo?
**Cijena:** srednja

## Priča

100 žustro hoda po pokretnoj stazi koja ide prema njemu i ostaje uz isti stup. U susjednom traku 104 mirno stoji i klizi pokraj njega. 100 zastane, a staza ga odveze unatrag.

Kriva procjena: 100 misli da će hodom biti brži. Izabrao je traku koja ide u suprotnom smjeru.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–1,5 s | 001–036 | Krupno: stopala gaze preko spojeva trake koji putuju prema kameri. |
| 1,5–3,5 s | 037–084 | 100 hoda (A183), a stoji uz isti stup. |
| 3,5–5,5 s | 085–132 | U susjednom traku 104 klizi pokraj njega bez koraka (A01). F13, F03. |
| 5,5–8 s | 133–192 | 100 pogleda za 104 (A174), namigne (F12) uvjeren da će ga sustići, pokuša ubrzati pa stane (A37). |
| 8–10 s | 193–240 | Traka ga odnese iza stupa. F06. |

Gesta odmjeravanja nije u jezgri. U verziji od 20 s 100 na početku odmjeri oba traka i izabere krivi; tada se namig seli u tu gestu.

## Postojeće

A01, A37, A174, F12, F03, F06, F13. Čekaonica aerodroma, stupovi.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| Pokretna staza s dva suprotna traka | srednja | novi model; spojevi segmenata se kreću |
| A183 hoda po pokretnoj traci | srednja | nova funkcija ili način rada `hoda` |
| Lik koji stoji na traci i vozi se | niska | A01 uz pomak korijena |

## Što znamo o sceni (iz skripti, nije izmjereno)

- U sceni postoji samo `AE_PlavaStaza`: ravna plava traka na podu, široka oko 1 m. To nije pokretna staza.
- `hoda` (A02) sada drži oslonjeno stopalo na mjestu **u svijetu**. Na traci se oslonjeno stopalo mora kretati zajedno s trakom. Zato A02 ovdje nije „postojeće".

## Koraci

### V-17-01: staza

- Model u `aerodrom.py`, izgradi samo `AE_Kit`: dva usporedna traka, niski rub ili rukohvat, nepomičan stup između traka. `provjeri_zfight.py` = 0.
- Spojevi: traka je niz segmenata s vidljivim spojevima. Segmenti se pomiču i na kraju vraćaju na početak, tako da traka izgleda beskonačno. Dva traka idu u suprotnim smjerovima.
- Postavi stazu u čekaonicu. `provjeri_zfight_scena.py` = 0.
- Dvije kamere 9:16: krupni plan stopala i spojeva; tričetvrtinski uz trake, u kojem stup između traka ostaje vidljiv cijelo vrijeme.
- Slike i kratka proba pomaka spojeva (tri sličice u razmaku od 12).

### V-17-02: hod na traci (A183)

Ovo je glavni tehnički dio sprinta.

- Brzina hoda jednaka je brzini trake i suprotnog smjera: lik u svijetu stoji na mjestu.
- Prijedlog izvedbe: hod se izračuna kao običan hod po ravnom putu, a zatim se cijeli lik (korijen i ciljevi stopala) pomiče zajedno s trakom. Prije toga provjeri u kodu jesu li ciljevi stopala u prostoru korijena ili svijeta.
- Mjerenje umjesto klizanja po tlu: izaberi jedan spoj trake i prati ga. Oslonjeno stopalo mora ići s tim spojem (razlika 0 mm po sličici).
- Kad 100 stane: oba stopala i korijen putuju zajedno s trakom, istom brzinom. A37 može poslužiti za pokret trupa pri zaustavljanju.
- 104 stoji na drugom traku: A01 i ravnomjeran pomak korijena brzinom trake.

### V-17-03: radnja i animatic

- Slijed po tablici jezgre. „Pokuša ubrzati" je kraći i brži korak tijekom pola sekunde, a položaj uz stup se gotovo ne mijenja.
- Film 9:16, dva kadra.
- Posebno: vidi li se da se traka kreće (spojevi) i da 100 stoji uz isti stup. Ako stup nije dovoljno uočljiv, pojačaj mu boju ili dodaj znak.

## Na što paziti

- Brzina trake mora biti ista u modelu, u hodu i u pomaku lika 104. Drži je kao jednu vrijednost u skripti.
- 104 ne gleda lik 100 s podsmijehom. Trepne sporo i ode dalje.
- Isti hod treba odloženoj priči 22 (klizanje niz nagib). Funkciju piši tako da smjer i brzina podloge budu parametri.

## Isporuka

`kompleti/ep17_ekspres_bez_napretka.py`, `kompleti/EP17_Aerodrom_Traka.blend`, slike `renderi/ep17_*.png`, `renderi/EP17_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

A183 u katalog i popis asseta (gotovo). Pokretna staza u `POPIS_REKVIZITA.md` i popis asseta.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | instanca `AE_Pod` (samo dio oko staze, ako se može) | podloga ispod staze |
| Pokretna staza | novi model iz `AE_Kit`: dva suprotna traka sa segmentima i spojevima, niski rub ili rukohvat | na njoj hodaju i voze se oba lika; spojevi pokazuju kretanje |
| Stup između traka | nepomični stup iz modela staze | referenca: 100 ostaje uz isti stup, na kraju nestaje iza njega |
| Kamere | `KAM_A`, `KAM_B` (iz -kamera.md, imena u skripti npr. `CAM_EP17_*`) i prazni ciljevi | dva kadra |
| Svjetla | sunce `Sunce_SC08_Kamere_Svjetlo`, `SC08_Strop_*` | rasvjeta |
| Pomoćni | `KT_*`, ciljevi stopala i pogleda | nisu vidljivi |

**Van:** cijela `SC08_Stajanka` (avion, `AE_Rukav`, `KO_Kolica`, `KO_Koferi`, `AE_Cunj`, kuće); iz `SC08_Dvorana` `AE_Strop`, sva tri zida, stupovi dvorane `AE_Stup` (osim ako se stup staze gradi kao `AE_Stup` - tada ostaje samo taj jedan), `AE_PlavaStaza`; cijela `SC08_Oprema`: sjedala `AE_Sjedala3`, `IN_GrmKocka`, `AE_Zaslon`, `AE_Salter`, `IN_Lisnata_2`, `IN_DrvceTegla_Malo`, `IN_DrvceTegla`, `AE_KolicaNiz`, `AE_Stupici`, `AE_KoferKotaci`.
**Iznimke boje:** nema. Spojevi segmenata trebaju se vidjeti i u bijelom: smiju biti svjetlo sivi ili kao uski prorez (sjena), bez boje. Pitanje za Kresimira: sprint (V-17-03) predlaže „pojačaj stupu boju ili dodaj znak" ako stup nije uočljiv; po pravilu 5.7 to ne ide, stup ostaje bijel i čitljiv samo oblikom i sjenom.
**Za skriptu:** epizoda nije izvedena. Skripta `ep17_ekspres_bez_napretka.py` nakon učitavanja `SC_08` sakriva sve objekte koji nisu na popisu, stazi i podu daje `EP_Bijelo` i ispisuje popis vidljivih objekata.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep17_ekspres_bez_napretka.py`, `Video-Out-blender/EP17_Aerodrom_Traka.blend`. Pokretna staza lokalno u skripti (nije u AE_Kit): dva traka 0,8 × 6 m sa segmentima 16 cm (prorez 12 mm), svijetlosiva podloga, rubovi, stup r 0,13 između traka; V = 0,55 m/s jedna vrijednost. 100: A183 hod 1-165, ubrza 0,5 s, stane 201, zatim ga traka nosi +y iza stupa; namig 157, F06 201. 104 (127) stoji i klizi -y cijelo vrijeme, uz 100 oko 100, spori treptaj 111, F03. Kamere po V-17 kamera: CAM_EP17_9x16_A_Stopala (rez 37) i B_Trake (28 → 45 → 32 mm). Čista bijela scena (5.7) maknuta 20. 12. (Kresimir: najprije sve u boji, čista scena kasnije); osnovni materijali. Bez slika i mjerenja (ne zna se zaklanja li stup lik tek na kraju).

## Izvještaj 20. 12. - v2 (pravila V-00 5.8)

- **Bez reza:** film je samo kamera B. Počinje zumom 90 mm na stopala i spojeve trake (1-29), pa zum van na 28 mm do 53; dalje kao u planu kamere (45 mm na namig, 32 mm na kraju). Kamera A ostaje u datoteci, ne koristi se. Čista scena čuva kameru B sa zumom (`ZADRZI_ANIM`).
- **Lica:** 100 6-45° od kamere cijeli film; 104 25-60° dok je u kadru (glava se okreće prema njemu samo malo, oči do kraja).
- **Scenarij pogleda:** 100 gleda kamo hoda → ugleda je kako klizi bez koraka (92) i prati je pogledom do 190 → stane, gleda pred sebe. 104 ga primijeti (58-130), pogledi se sretnu, spori treptaj (111), ode dalje gledajući naprijed.
- **Emocije (jak), 100:** fokus (žustro hoda) → iznenadjen (92) → ljut (ne da se) → namig u kameru (157, oko bliže kameri) → fokus (ubrza) → iznenadjen (traka ga nosi natrag, 202) → razocaran do kraja.
- **Emocije (jak), 104 (promatrač, bez podsmijeha):** zadovoljan → znatizeljan (on hoda, a ne miče se?) → iznenadjen (pogledi) → spori treptaj → veseo.
- Glave: disanje ne vodi glavu, `zagladi_kost` (100: 6°/sl., 104: 4°/sl.).

- Bijeli zid `EP17_Zid` na kraju staze (Kresimir 20. 12., slika kadra): iza staze više nema praznine; provjera zrakama kroz kadar (144 po sličici) na 8 sličica: sve pogađaju scenu.
- **v3 kamera (Kresimir 20. 12., slika kadra):** mirna kamera cijeli film, bez krupnog početka i bez zuma - 100 cijeli, stup uz njega, 104 dolazi trakom iza njih. Smjer kao prije (sprijeda-desno), 30 mm, udaljenost 3,55 m izračunata iz svih sličica (100 cijeli film, 104 do 127), rub 5 %. 100 u kadru x 0,03-0,62, 104 do 157 u kadru, zatim izađe lijevo; lica 100: 4-41°, 104: 23-60°.

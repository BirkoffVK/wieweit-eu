# Sprint V-14 – Gost za šankom (EP14)

**Stanje:** V-14-01 i 02 izvedeni 19. 12. (brzo, bez animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`
**Scena:** SC_06 Kafić iznutra (`SC_06_Cafe_Interior.blend`, modul `kafic_unutra.py`)
**Likovi:** 903 (gost) i 104 (barista)
**Pitanje:** Koliko visoko?
**Cijena:** niska
**Posebnost:** prva priča u SC_06.

## Priča

Na šanku je muffin na tanjuriću. Iznad ruba viri samo vrh kape. Barista pogleda dolje. Nakon reza vide se oči gosta, uprte u muffin. Nakon sljedećeg reza gost je visoko iznad bariste. Bočni kadar otkriva golemo postolje, a barista sada mora zabaciti glavu.

Kriva procjena: gost dvaput mjeri koliko mu treba do šanka, i drugi put jako pretjera. Motiv je znatiželja (muffin), ne upornost.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–1,5 s | 001–036 | Uzak kadar duž šanka. U istom kadru muffin i vrh kape iza ruba. |
| 1,5–3,5 s | 037–084 | Barista pogleda dolje (A174). Rez: provire oči gosta i pogledaju muffin (A174). |
| 3,5–5,5 s | 085–132 | Rez, isto mjesto: gost je visoko iznad bariste. |
| 5,5–8 s | 133–192 | Bočni kadar otkriva postolje. Baristin pogled putuje od dna do vrha. |
| 8–10 s | 193–240 | 903 odozgo proučava muffin i mrda ušima (A175). 104 gleda gore, sporo trepne (F13) i zadovoljno se nasmiješi (F03). |

Gesta odmjeravanja se ovdje ne koristi.

## Postojeće

A01, A174, A175, F01, F03, F06, F13. Šank, vitrina s kolačima, stolovi.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| Dva široka postolja različite visine | niska | visina se mijenja rezom, bez penjanja |
| Muffin na tanjuriću | niska | zaseban predmet na pultu |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Kafić je 10 × 8 jedinica modela. Šank je na x = 3,75. Ploča šanka je na oko 0,75 m.
- Lik 903 visok je 0,86 m, pa mu iznad ploče viri oko 11 cm vrha glave. Lik 100 bi se vidio cijelim licem; zato gost mora biti 903.
- Na pultu stoji vitrina `KU_Vitrina`. Muffini u njoj dio su njezina modela i ne mogu se izvaditi.
- `KU_Sank` nema točku kontakta u `kontakti.py`. Za ovu priču je ne treba (nitko ga ne dira).
- Nije poznato koliko je mjesta iza šanka za lik 104.

## Koraci

### V-14-01: mjerenje i scena

- Izmjeri: visinu ploče, visinu očiju i vrha kape lika 903, visinu očiju lika 104, prostor iza šanka.
- Muffin i tanjurić u `kafic_unutra.py`, izgradi samo `KU_Kit`. `provjeri_zfight.py` = 0.
- Visine postolja odredi prema očima, ne prema vrhu glave:
  - postolje 1: oči gosta tik iznad ruba ploče;
  - postolje 2: glava gosta jasno iznad glave bariste.
- Postolja su široka i jednostavna (npr. kutija, zatim toranj kutija ili barska stolica na kutiji). Gost na njima samo stoji.
- Tri kadra 9:16: (1) uzak duž šanka, (2) isti kadar za sva tri stanja gosta, (3) bočni koji otkriva postolje.
- Slike: tri stanja gosta iz kadra 2 (kapa, oči, visoko) i bočni kadar.

### V-14-02: radnja

- Isti rub šanka povezuje prva tri kadra; kamera se između rezova ne miče.
- Barista: pogled dolje, zatim ravno, zatim gore. Na bočnom kadru glava mu ide polako od dna postolja do vrha.
- Gost: pogled stalno na muffinu. Na kraju se malo nagne prema njemu i mrda ušima.
- U završnici su oba lica jedno iznad drugoga u kadru.

### V-14-03: animatic

- Film 9:16.
- Posebno: vidi li se vrh kape u prvom kadru na ekranu mobitela, i razumije li se da je to isti gost u sva tri stanja.

## Na što paziti

- Postolje se ne smije vidjeti prije bočnog kadra.
- Glave se ne smiju dotaknuti ni u jednom stanju.
- 903 ne uzima muffin. Samo ga gleda.

## Isporuka

`kompleti/ep14_gost_za_sankom.py`, `kompleti/EP14_Kafic_Sank.blend`, slike `renderi/ep14_*.png`, `renderi/EP14_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Postolja i muffin u `POPIS_REKVIZITA.md` i popis asseta. Redak u poglavlju 8 kataloga.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | instanca `KU_Pod` | na njemu stoje gost (postolja) i barista |
| Šank | `I_KU_Sank` (u epizodi podignut na 0,975) | rub ploče je glavni element kadrova 1–4 |
| Muffin na tanjuriću | `EP14_Tanjuric`, `EP14_Muffin_Kosarica`, `EP14_Muffin_Kapica` | predmet koji gost gleda cijelu priču |
| Postolja | `EP14_Postolje_1`, `EP14_Postolje_2` | otkriće u bočnom kadru |
| Desni zid iza bariste | instanca `KU_ZidDesno` (bez otvora) | pozadina iza lica bariste u kontraplanu i završnom kadru; bez njega iza je nebo |
| Kamere | `CAM_EP14_1_Sank`, `CAM_EP14_2_Bocno`, `CAM_EP14_3_Lica` (+ `KAM_R` iz -kamera.md) | kadrovi |
| Svjetla | sunce `Sunce_SC06_Kamere_Svjetlo`, `SC06_Strop_*` | rasvjeta |
| Pomoćni | `KT_*` iz `KT.dodaj_kontakte()`, ciljevi | nisu vidljivi |

**Van:** cijela `SC06_Ulica` (tlo, ceste, stupići, svjetiljke, drveće, kuće, brijeg); iz `SC06_Prostor` strop `KU_Strop`, lijevi i stražnji zid, `KU_Ostava`, tende `KU_Tenda`; cijeli `SC06_Namjestaj` osim šanka: `KU_Vitrina`, `KU_Aparat`, `UL_Salica` na šanku, `IN_Lisnata`, `KU_PoliceZid`, `IN_Visece_Dugo`, svi `KU_Stol` i `KU_Stolica`, vaze `IN_VazaTulipani*`, `EK_Telefon`, `EK_Tablet`, `KU_KlupaProzor`, `KO_Zardinjera`, `IN_Otirac`, `IN_GrmTegla`, `IN_DrvceTegla`, `IN_Slika`, viseće lampe `IN_Visilica*` i njihova svjetla `SC06_Visilica_*`, `SC06_Ostava`; lik 103 iz osnovne scene.
**Iznimke boje:** nema (kosarica i kapica muffina također bijele; ako se muffin na bijelom tanjuriću ne čita, kapica smije biti svjetlo siva).
**Za skriptu:** u `ep14_gost_za_sankom.py` nakon podizanja šanka sakriti sve objekte scene koji nisu na popisu (`hide_render`, `hide_viewport`), svim preostalima i muffinu/postoljima dati `EP_Bijelo` umjesto `EP14_Porculan`, `EP14_Kosarica`, `EP14_Tijesto`, `EP14_Postolje` i ispisati popis vidljivih objekata. Epizoda je izvedena: slike `ep14_radnja_*` i animatic treba ponoviti s čistom scenom.

## Izvještaj

(piše se nakon izvedbe)

19. 12.: `kompleti/ep14_gost_za_sankom.py`, `Video-Out-blender/EP14_Kafic_Gost.blend`, slike `renderi/ep14_radnja_*.png`. Gost je lik 107 (viši od starog 903, oči 0,82), pa je šank u ovoj epizodi podignut na 0,975 (I_KU_Sank z × 1,3, aparat i biljka na šanku podignuti). Postolja 0,19 (oči tik iznad ruba) i 0,75 (glava iznad bariste), kutije, vidljiva samo u svom stanju. Muffin s tanjurićem lokalno u skripti (nije u KU_Kit). Kamere CAM_EP14_1_Sank (s kraja šanka, isti za tri stanja; rez 063 i 085), 2_Bocno (133), 3_Lica (193) s markerima. Animatic nije renderiran.

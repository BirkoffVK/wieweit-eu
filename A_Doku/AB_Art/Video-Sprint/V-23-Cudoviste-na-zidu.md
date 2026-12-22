# Sprint V-23 – Čudovište na zidu (EP23)

**Stanje:** V-23-01…03 izvedeni 19. 12. brzo (bez probe tri sjene, bez animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178 s opcijom da ruka ostane ispružena)
**Scena:** SC_05 Dnevni boravak (`SC_05_Living_Room.blend`, modul `dnevni.py`)
**Likovi:** 100
**Pitanje:** Koliki je pauk?
**Cijena:** niska do srednja

## Priča

Na zidu se pojavi sjena pauka velika kao lik 100 i podigne prednju nogu. 100 odmjeri golemog pauka i samouvjereno namigne. Na ispruženu šaku spusti mu se sićušan pauk i podigne istu nogu. 100 mu slobodnom rukom oprezno uzvrati pozdrav.

Kriva procjena: 100 mjeri sjenu, a ne pauka.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–1,5 s | 001–036 | Golema sjena na zidu podigne jednu prednju nogu kao da maše. 100 pogleda gore (A174). |
| 1,5–2,25 s | 037–054 | 100 ispruži ruku prema sjeni, zatvori jedno oko i kratko kimne (A178). Ruka ostaje ispružena. |
| 2,25–4,5 s | 055–108 | Rez sa strane: tik ispred svjetla na niti visi sićušan pauk. Dok se spušta iz snopa, sjena sklizne sa zida. |
| 4,5–6,5 s | 109–156 | Pauk sleti na još ispruženu šaku. 100 i dalje gleda u zid; tek tada spusti pogled na šaku (A174, F06). |
| 6,5–8 s | 157–192 | Pauk na šaci ponovi isti pozdrav. Zatim 12 sličica mirovanja. |
| 8–10 s | 193–240 | 100 slobodnom rukom uzvrati jednim sićušnim mahom (A18) i osmjehne se (F03). Rez na pozdravu. |

## Postojeće

Podna lampa `DB_Lampa` i njezino svjetlo `SC05_Lampa`, A01, A174, A18 maše, F12, F06, F03.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a, s opcijom `drzi=True` |
| Stilizirani pauk na niti | niska | okruglo tijelo, osam nogu, jedna prednja noga kao zaseban dio koji se diže |
| Kontrolirana sjena na zidu | niska do srednja | prava sjena ili lažna silueta, vidi korak 01 |
| A18 skraćen na jedan mali mah | niska | parametar postojeće funkcije `mase` (sada maše tri puta) |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Lampa je u kutu sobe. Svjetlo `SC05_Lampa` je točkasto, energije 25, s mekom sjenom (`shadow_soft_size` 0,1).
- Uz meko svjetlo sjena sitnog pauka vjerojatno neće biti oštra ni tamna.
- Soba ima i dva plošna svjetla na stropu koja sjenu dodatno razvodnjavaju.

## Koraci

### V-23-01: sjena (ključna proba)

Prije lika i prije pauka u ruci napravi samo ovo: lampa, zid, jednostavna silueta pauka. Pokaži tri varijante slikom, u 9:16 i smanjeno na 360 × 640:

1. prava sjena postojećeg svjetla lampe;
2. prava sjena zasebnog malog svjetla uz lampu (mali polumjer, oštra sjena), s prigušenim stropnim svjetlima u tom kadru;
3. lažna sjena: tamna silueta na zidu, 4–6 mm ispred zida, koju pokreće ista animacija kao pauka.

Preporuči jednu. Mjerilo: silueta i pokret noge moraju biti čitljivi na mobitelu u prvih 1,5 s. Varijanta 3 je rezerva koja sigurno radi; ako se bira ona, mora nestati sa zida usklađeno sa spuštanjem pauka.

### V-23-02: pauk i scena

- Pauk u kitu dnevnog boravka ili u zasebnom modulu rekvizita. `provjeri_zfight.py` = 0. Lik je dobroćudan: velike oči, bez dlaka i čeljusti.
- Jedna animacija diže prednju nogu. Ista se koristi za pauka uz lampu, za sjenu i za pauka na šaci.
- Pauk na šaci je povećan da se vidi na mobitelu, kao mobitel i šalica. Točnu veličinu odredi na slici završnog kadra.
- Tri kadra 9:16: (1) sjena visoko na zidu, lice lika 100 ispod nje; (2) bočni, otkriva lampu i pauka na niti; (3) završni, šaka tik ispod očiju, jednobojna pozadina.

### V-23-03: radnja i animatic

- Šaka nakon geste čeka ispod snopa svjetla, tako da njezina sjena ne prekrije pauka.
- Šaka miruje dok pauk slijeće. Pauk je nakon slijetanja vezan za kraj podlaktice.
- 100 gleda u zid još pola sekunde nakon što je pauk sletio. Tek tada pogled na šaku.
- Mah slobodnom rukom: jedan, malen, ne prolazi kroz lice.
- Film 9:16, tri kadra.

Provjere za animatic:

- Bez zvuka se vidi da oba pozdrava dolaze od istog pauka.
- Gledatelj razumije što je 100 krivo procijenio prije nego što uzvrati pozdrav.
- U 10 s ostaje vremena za stanku od 12 sličica i završni mah.

## Na što paziti

- Dio publike pauke ne voli gledati. Pauk mora biti simpatičan na prvi pogled; pokaži krupni plan u koraku 02 prije nego što nastaviš.
- Ruka ispružena 5 sekundi: provjeri da ne drhti i da ne tone (poza se drži ključnim sličicama).
- H02, C02, zvuk i naslovnica opisani su u fondu priča i nisu dio ovog sprinta.

## Isporuka

`kompleti/ep23_cudoviste_na_zidu.py`, `kompleti/EP23_Dnevni_Pauk.blend`, slike `renderi/ep23_*.png`, `renderi/EP23_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Pauk u `POPIS_REKVIZITA.md` i popis asseta. Katalog, poglavlje 7: `mase` s jednim mahom; kako je riješena sjena.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | instanca `DB_Pod` | na njemu stoji 100 i lampa |
| Desni zid | instanca `DB_ZidDesno_Akcent` (x 2,04) | na njemu je sjena; pozadina kadra 1 |
| Lampa | `I_DB_Lampa` (u epizodi premještena na (0,55; 1,15)) | izvor svjetla, vidi se u bočnom kadru 2 |
| Pauk | `EP23_Pauk` i njegova noga `EP23_Pauk_Noga` | glavni predmet priče |
| Nit | `EP23_Nit` | pauk se po njoj spušta |
| Sjena | `EP23_Sjena` i `EP23_Sjena_Noga` (lažna silueta ispred zida) | „čudovište" |
| Kamere | `CAM_EP23_1_Zid`, `CAM_EP23_2_Lampa`, `CAM_EP23_3_Saka` | tri kadra |
| Svjetla | `SC05_Lampa`, `SC05_Svjetlo_*`, sunce `Sunce_SC05_Kamere_Svjetlo` | rasvjeta, lampa u priči |
| Pomoćni | `KT_*`, ciljevi pogleda | nisu vidljivi |

**Van:** cijeli `SC05_Vrt` (`SC05_Tlo`, drveće, grmovi, tulipani i cvjetići, `UL_Kuca_Zuta`, `SC05_Brijeg`, `PR_Oblak_1`); iz `SC05_Soba` `DB_Strop`, `DB_Zavjese`, `DB_ZidStraga`, `DB_ZidLijevo` (ako nisu u pozadini nekog kadra; kadar 2 gleda prema (0,8; 1,0), pa provjeriti treba li stražnji zid kao pozadina lampe); cijeli `SC05_Namjestaj` osim lampe: `DB_Tepih`, `DB_Kauc`, `DB_Stolic`, `DB_Fotelja` (već sakrivena), `DB_TVKomoda`, `DB_PolicaKnjige`, `DB_Biljka`, `DB_Biljka_Mala`, `DB_Slike`, `DB_Sat`, `UL_Salica`, `EK_Telefon`, `EK_Tablet_Lezi`; lik 106 iz osnovne scene.
**Iznimke boje:** sjena `EP23_Sjena` ostaje tamno siva i poluprozirna (alfa 0,55), bez boje - po pravilu 5.7. Pitanje za Kresimira: pauk nije lik, pa je po pravilu bijel (sada tamnoljubičast `EP23_Pauk`, `EP23_PaukNoge`), i oči mu se tada stapaju s tijelom (bijelo `EP23_OkoBijelo`, crne zjenice `EP23_OkoZjenica`). Smiju li zjenice ostati tamne da pauk ostane simpatičan i čitljiv na šaci?
**Za skriptu:** u `ep23_cudoviste_na_zidu.py` uz postojeće sakrivanje fotelje sakriti sve objekte koji nisu na popisu, podu, zidu, lampi, pauku i niti dati `EP_Bijelo` (sjena ostaje `EP23_Sjena`) i ispisati popis vidljivih objekata. Epizoda je izvedena: slike `ep23_radnja_*` i animatic treba ponoviti s čistom scenom.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 19. 12.

`kompleti/ep23_cudoviste_na_zidu.py`, `Video-Out-blender/EP23_Dnevni_Pauk.blend`, slike `renderi/ep23_radnja_*.png`. Sjena je odmah varijanta 3 (lažna silueta, isti model pauka ×22, plosnata, alfa 0,55, 5 mm ispred desnog zida), bez probe triju varijanti. Lampa (i SC05_Lampa) premještena iza lika na (0,55, 1,15), fotelja sakrivena. Pauk lokalno u skripti (tijelo, velike oči, osam nogu, prednja desna noga zaseban dio s pozdravom), nije u kitu. Kamere CAM_EP23_1_Zid, 2_Lampa (rez 055), 3_Saka (rez 157). 100: A174 na sjenu, A178 drzi (ruka ispružena do kraja), F12, pogled na šaku 0,5 s nakon slijetanja (136) + F06, mah lijevom (mase broj=1, mah=0,6) u 195, F03. Sjena je u prvom kadru djelomično odrezana rubom. Animatic nije renderiran.

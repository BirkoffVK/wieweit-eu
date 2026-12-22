# Sprint V-08 – Mlaz fontane (EP08)

**Stanje:** IZBAČENO 20. 12. 2026. (Kresimir: fontana ne mijenja mlaz, priča nije moguća). Ne izvoditi.
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_07 Park (`SC_07_Park.blend`, modul `park.py`)
**Likovi:** 104 i 903
**Pitanje:** Dokle dobacuje?
**Cijena:** niska do srednja
**Posebnost:** jedina priča s obrnutim ulogama. Ovdje griješi metodični 104.

## Priča

104 pažljivo odmjeri domet mlaza i sjedne na klupu tik izvan mokrog kruga. 903 se zagleda u tulipan uz sam rub fontane. Mlaz pulsira: malo, malo, pa jako. Preleti 903, koji ostane suh, i zalije 104 na klupi.

Kriva procjena: 104 mjeri prema mokrom krugu, a mlaz ima i jači puls.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | 104 stoji pred klupom, odmjeri mlaz (A178) i sjedne tik izvan mokrog kruga (A05a). F03. |
| 3–6 s | 073–144 | 903 uz fontanu gleda tulipan (A174). Mlaz pulsira: mali, mali. |
| 6–10 s | 145–240 | Jaki mlaz preleti 903 i zalije 104. 104: F06, A13. 903 mrda ušima (A175), suh. |

## Postojeće

A02, A05a sjeda, A04, A174, A13, A175, F03, F06, F02. Fontana, klupe, gredice s tulipanima.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a |
| Fontana bez ugrađenih mlazova | niska | inačica modela u kitu parka |
| Mlaz kao zaseban predmet s promjenom luka | niska do srednja | tri pulsa: mali, mali, veliki |
| Kapljice | niska | stilizirane, na mjestu pada |
| Mokri krug na popločenju | niska | tamnija ploha 4–6 mm iznad tla |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Fontana je u ishodištu (0, 0). Mlazovi su statična geometrija unutar modela i padaju u bazen. Ne mogu se animirati dok su dio modela.
- Najbliža klupa je oko 5,2 m od fontane, najbliža gredica oko 4,5 m. **Obje treba primaknuti** (u skripti epizode, ne u modulu scene).
- Instanca kolekcije prikazuje sve predmete u njoj, pa se mlazovi ne mogu sakriti samo u ovom filmu. Zato treba inačica fontane bez mlazova (npr. `PK_Fontana_Suha`) i zaseban mlaz (`PK_Mlaz`). Postojeća fontana u SC_07 ostaje kakva jest.

## Koraci

### V-08-01: scena

- Inačica fontane i mlaz u `park.py`, izgradi samo `PK_Kit`. `provjeri_zfight.py` = 0.
- U skripti epizode zamijeni fontanu inačicom, primakni klupu i jednu gredicu s tulipanom.
- Mokri krug: polumjer do kojeg dobacuju mali pulsevi. Klupa je 20–30 cm izvan njega.
- Kamera 9:16: fontana i 903 u donjoj sredini, luk mlaza prema vrhu kadra, 104 na klupi u drugom planu.
- Slike: kadar s tri položaja mlaza (mali, mali, veliki), bez likova i s njima.

### V-08-02: radnja

- Luk mlaza: jednostavna cijev po paraboli kojoj se mijenja domet. Veliki puls dolazi nakon dva mala, s kratkom stankom prije njega.
- 104: gesta prema rubu mokrog kruga, sjeda, zadovoljan.
- 903 stoji uz tulipan tik uz bazen i gleda dolje u njega (čučanje nije izrađeno). Mlaz prelazi iznad njega: razmak od glave najmanje 20 cm.
- Kapljice na klupi i na liku 104 u trenutku pada. 104: F06, zatim A13 sjedeći.

### V-08-03: animatic

- Film 9:16.
- Posebno: vidi li se mokri krug kao mjera prema kojoj je 104 sjeo, i vidi li se da je 903 ostao suh.

## Na što paziti

- 104 ne postaje nespretan. Griješi jednom, metodično, i reagira mirno.
- A13 je dosad korišten stojeći: provjeri kako izgleda sjedeći.
- Bez fizike tekućine. Sve je geometrija i ključne sličice.

## Isporuka

`kompleti/ep08_mlaz_fontane.py`, `kompleti/EP08_Park_Fontana.blend`, slike `renderi/ep08_*.png`, `renderi/EP08_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Inačica fontane, mlaz, kapljice i mokri krug u `POPIS_REKVIZITA.md` i popis asseta.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Popločenje trga | `I_PK_Trg` | tlo pod likovima i klupom; na njemu je mokri krug |
| Fontana bez mlazova | nova inačica `PK_Fontana_Suha` (umjesto `I_PK_Fontana`) | izvor mlaza; 903 stoji uz rub bazena |
| Mlaz | `PK_Mlaz` | glavni predmet priče (tri pulsa) |
| Kapljice | kapljice na mjestu pada (novo, ime iz skripte epizode) | pokazuju da je 104 pokisao |
| Mokri krug | ploha mokrog kruga na popločenju (novo) | mjera prema kojoj 104 sjeda |
| Jedna klupa | jedna `KO_Klupa` (ona koju skripta primakne, npr. `I_KO_Klupa`) | 104 na njoj sjedi |
| Jedna gredica | jedna `PK_Gredica` ili `PK_Gredica_Mala` (ona koju skripta primakne uz bazen) | 903 gleda tulipan; ostale cvjetne gredice van |
| Nužno | kamere epizode (KAM_1…4), sunce `Sunce_SC07_Kamere_Svjetlo`, `KT_*` | kamere, svjetlo, kontaktne točke |

**Van:** postojeća fontana s ugrađenim mlazovima (`I_PK_Fontana`), sve ostale gredice (6), ostale klupe `KO_Klupa` (4), svjetiljke `KO_Svjetiljka` (8), staze `SC07_Staza_*`, trava `SC07_Trava` i raspršene vlati `PR_Trava_*`, drveće `PR_Drvo_*`, grmlje `PR_Grm_*`, kamenje `PR_Kamen_*`, ograda `PK_Ograda` / `PK_Ograda_BezStupa` / `PK_Stup`, cijela kolekcija `SC07_Ulice` (ceste, prijelaz, pločnici, kuće, drveće iza, brijegovi `SC07_Brijeg_*`, oblaci `PR_Oblak_*`), lik za mjerilo 105 (`Lik3_*`), kamere scene `CAM_*_SC07_*` ne smetaju.
**Iznimke boje:** mlaz i kapljice prozirni ili svjetlo sivi; mokri krug svjetlo siv (tamnija ploha na bijelom popločenju), bez boje.
**Za skriptu:** skripta epizode (još je nema) odmah nakon uvoza scene sakrije sve s popisa „Van" (`hide_render`, `hide_viewport`) i lik za mjerilo ukloni kao u EP09/EP10, a svim objektima s popisa „Ostaje" (i inačici fontane, mlazu, kapljicama) dodijeli `EP_Bijelo` odnosno svjetlo sivi / prozirni materijal; na kraju ispiše popis vidljivih objekata koji nisu likovi, kamere ni svjetla.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep08_mlaz_fontane.py`, `Video-Out-blender/EP08_Park_Fontana.blend`. Brza verzija bez PK_Fontana_Suha: postojeća fontana ostaje (njezini mlazovi padaju u bazen), poseban mlaz prema klupi su dvije cijevi po paraboli lokalno u skripti (mali domet 2,5 m, veliki do klupe, visina luka 1,25 m), skala uzduž za rast i pad. Mokri krug r 2,85 m, 5 mm iznad tla. Klupa I_KO_Klupa primaknuta na y 3,25. Gredica s tulipanom nije primaknuta: 903 (107) stoji uz rub bazena i gleda u vodu. 104 (127): odmjeri (6), sjela (53), F03; pulsevi 83, 111, jaki 152; kapljice na klupi, F06, A13 (174); 903 pogleda gore, uši (185). Kamera CAM_EP08_9x16_Fontana. Bez slika i mjerenja.

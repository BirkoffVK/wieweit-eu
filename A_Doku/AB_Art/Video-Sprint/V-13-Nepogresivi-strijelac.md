# Sprint V-13 – Nepogrešivi strijelac (EP13)

**Stanje:** **IZABRANA ZA SLJEDEĆI KRUG** (Kresimir 20. 12.: ima priču) - V-13-01 i 02 izvedeni 19. 12. (brzo, bez animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_10 Ured (`SC_10_Office.blend`, modul `ured.py`)
**Likovi:** 100
**Pitanje:** Koliko daleko?
**Cijena:** niska do srednja

## Priča

100 nacilja koš za papir i baci kuglicu – padne prekratko. Priđe bliže, opet prekratko. Treći put stane tik uz koš, ispusti kuglicu ravno u njega i slavi kao da je pogodio s drugog kraja ureda.

Kriva procjena: dvaput precijeni svoj domet. Treći put je siguran, a ponos je isti.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–1,5 s | 001–036 | Šaka s kuglicom pred licem, koš u dubini. |
| 1,5–2,25 s | 037–054 | 100 ispruži ruku s kuglicom prema košu, zatvori jedno oko i kratko kimne (A178). |
| 2,25–3,5 s | 055–084 | Odmah izbaci kuglicu (A182). Padne daleko ispred koša. |
| 3,5–5,5 s | 085–132 | Rez: 100 je bliže. Drugi hitac, opet prekratak. |
| 5,5–8 s | 133–192 | Pogled odozgo: šaka nad samim rubom koša, stanka, ispusti kuglicu (A182). |
| 8–10 s | 193–240 | Lice i obje ruke u zraku (A14, F04). Obje promašene kuglice vide se na podu. |

## Postojeće

A01, A174, A14 pobjeda, F12, F03, F04. Uredski stolovi i stolice.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a; ovdje je to nišanjenje, s kuglicom u šaci |
| A182 baca ili ispušta mali predmet iz šake | niska do srednja | nova funkcija: zamah podlaktice, otpuštanje; parametar za ispuštanje bez zamaha |
| Koš za papir | niska | novi model u kitu ureda |
| Tri papirnate kuglice | niska | zgužvan oblik, povećane kao i drugi predmeti u ruci |
| Let kuglice | niska | animacija predmeta po paraboli, s odskokom i kotrljanjem |

## Što znamo o sceni

- Koša za papir u uredu nema; to je novi model.
- Slobodan pod za tri položaja lika i koš treba naći u sceni; ništa nije izmjereno.

## Koraci

### V-13-01: scena i kadrovi

- Koš i kuglice u `ured.py`, izgradi samo `UR_Kit`. `provjeri_zfight.py` = 0.
- Tri položaja lika: daleko (oko 3 m od koša), bliže (oko 1,5 m), tik uz koš. Lik se između njih premješta **rezom**, bez hoda.
- Četiri kadra 9:16: (1) šaka s kuglicom pred licem, koš u dubini; (2) bliže; (3) odozgo na koš i šaku; (4) lice i ruke.
- U svim kadrovima koš je u sredini po dubini, lice iznad njega.
- Slike: sva četiri kadra s likom u pozi.

### V-13-02: radnja

- Kuglica je vezana za kraj podlaktice dok je u šaci. U trenutku otpuštanja prelazi na vlastitu putanju; na toj sličici ne smije skočiti (položaj i brzina se nastavljaju).
- Prvi hitac: gesta traje 0,75 s i prelazi ravno u izbačaj. Kuglica padne na otprilike pola puta.
- Drugi hitac: isti pokret, bez geste. Kuglica opet padne ispred koša.
- Treći: šaka miruje nad košem najmanje pola sekunde, zatim se kuglica samo ispusti.
- Proslava A14: ruke iznad glave, šake malo u stranu da ne pokriju lice.
- Promašene kuglice ostaju na podu gdje su pale, u svim kasnijim kadrovima.

### V-13-03: animatic

- Film 9:16, četiri kadra.
- Posebno: vide li se promašene kuglice na ekranu mobitela, i čita li se treći hitac kao „varanje", a ne kao pogodak.

## Na što paziti

- Šaka je kuglica i papirnata kuglica je kuglica: razlikuju se bojom i veličinom. Provjeri na slici da se ne stapaju.
- Lik ne hoda između pokušaja. Rez je dio ritma.
- Proširenje (104 s nevjericom prati proslavu) nije dio jezgre.

## Isporuka

`kompleti/ep13_nepogresivi_strijelac.py`, `kompleti/EP13_Ured_Strijelac.blend`, slike `renderi/ep13_*.png`, `renderi/EP13_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

A182 u katalog i popis asseta (gotovo). Koš i kuglice u `POPIS_REKVIZITA.md` i popis asseta.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod ureda | `I_UR_Pod` | 100 stoji, kuglice padaju i ostaju na njemu |
| Koš za papir | `EP13_Kos` | cilj priče |
| Tri papirnate kuglice | `EP13_Kuglica_1`, `EP13_Kuglica_2`, `EP13_Kuglica_3` | rekviziti priče; promašene ostaju na podu |
| Nužno | `CAM_EP13_1…4`, svjetla `SC10_Svjetlo_*` i `Sunce_SC10_Kamere_Svjetlo`, `KT_*` | kamere, svjetlo, kontaktne točke |

**Van:** zidovi `I_UR_ZidStraga`, `I_UR_ZidLijevo`, `I_UR_ZidDesno`, hodnik `I_UR_PodHodnik`, `I_UR_ZidHodnik`, zavjese `UR_Zavjese` i žardinjere `KO_Zardinjera` na prozorima, tepih `I_UR_Tepih`, sva tri radna mjesta (`UR_RadniStol`, `UR_Racunalo`, `UR_Stolica`, `IN_Lisnata`, `UR_SitniceStol`), polica s knjigama `I_DB_PolicaKnjige`, viseće biljke `IN_Visece` (2), lampa `I_DB_Lampa`, drvce `I_IN_DrvceTegla`, slike `I_IN_Slika_Dvorac`, `I_IN_Slika_Mala`, komoda `I_UR_Komoda`, polica `I_UR_PolicaZid`, vješalica `I_UR_Vjesalica`, stol za sastanke `I_UR_StolSastanak` sa stolicama `UR_StolicaDrv` (4), vaza `I_IN_VazaTulipani_B`, `I_EK_Laptop`, `I_EK_Telefon`, `I_EK_Tablet`, cijela kolekcija `SC10_Vani` (ulica, `SC10_TloOkolo`).
**Iznimke boje:** kuglice svjetlo sive (oko 0,7), jer se bijele ne vide na bijelom podu, a sprint traži da se promašene vide na mobitelu; materijal `EP13_Kos` postaje `EP_Bijelo`.
**Za skriptu:** u `ep13_nepogresivi_strijelac.py` odmah nakon uklanjanja lika za mjerilo, a prije prvog `T()` / `AN.tlo` (tepih mijenja visinu tla), sakriti sve s popisa „Van", košu dodijeliti `EP_Bijelo`, a materijal `EP13_Papir` zamijeniti svjetlo sivim, i ispisati popis vidljivih objekata. Epizoda je izvedena: animatic treba ponoviti s čistom scenom.

## Izvještaj

19. 12.: `kompleti/ep13_nepogresivi_strijelac.py`, `Video-Out-blender/EP13_Ured_Strijelac.blend`, slike `renderi/ep13_radnja_*.png`. Koš i kuglice su zasad lokalni u skripti epizode (kao u proba_nove A182), nisu u UR_Kit. Položaji 100 na y -3,0 / -1,5 / -0,33 (rez u 085 i 133), koš ispod šake trećeg položaja. Četiri kamere CAM_EP13_1…4 s markerima. Proslava: obje ruke gore s poskokom (A14 bez mobitela, ključevi u skripti) + izraz veseo. Animatic nije renderiran.

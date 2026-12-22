# Sprint V-10 – Labirint stupića (EP10)

**Stanje:** V-10-01 i 02 izvedeni 19. 12. (brzo, bez animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_08 Aerodrom (`SC_08_Airport.blend`, modul `aerodrom.py`)
**Likovi:** 100 i 104
**Pitanje:** Koliko je daleko do šaltera?
**Cijena:** niska

## Priča

Pred šalterom je potpuno prazan cik-cak red stupića s trakom. 100 odmjeri put, namigne i žurno krene s kovčegom kroz cijeli prazni labirint. 104 pogleda prazan red, mirno ga zaobiđe i stane pred šalter. 100 izađe iz labirinta i nađe ga ispred sebe.

Kriva procjena: 100 mjeri put kroz red, a ne primijeti da u redu nema nikoga.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | Prazan labirint. 100 s kovčegom odmjeri put (A178), namigne (F12) i uđe (A31). |
| 3–7 s | 073–168 | 100 vuče kovčeg kroz zavoje. 104 hoda ravno uz rub (A02). |
| 7–10 s | 169–240 | 100 izlazi iz labirinta. 104 već stoji pred šalterom (A37, F13, F03). 100: F06, A13. |

## Postojeće

A31 vuče kovčeg, A37, A174, A02, A13, F12, F06, F13, F03. Stupići s trakom, šalter, kovčezi.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a |
| Cik-cak red pred šalterom | niska | složen iz postojećih stupića |

## Što znamo o sceni (iz skripti, nije izmjereno)

- U sceni su sada dva usporedna reda stupića (`AE_Stupici`, duljina 4,0, po četiri stupića) na x = 5,2 i 7,2. To je jedan ravan prolaz širok oko 1,37 m, ne labirint.
- Traka je na oko 0,62 m visine.
- Šalter je na lijevom zidu.
- A31 je proban samo na ravnom putu. U uskim zavojima nije.

## Koraci

### V-10-01: scena

- Složi labirint pred šalterom: najmanje dvije trake s jednim zavojem od 180°, ulaz na jednom kraju, izlaz pred šalterom. Uz rub ostaje slobodan ravan prolaz.
- Širina trake mora primiti lik 100 s kovčegom iza i sa strane bedra. Izmjeri širinu lika s kovčegom prije nego što odrediš razmak stupića.
- Izmjeri duljinu puta kroz labirint i ravnog puta. `provjeri_zfight_scena.py` = 0 (stupovi uz trake su već jednom treperili).
- Kamera 9:16: blago povišen kadar po dubini, labirint u sredini, slobodan prolaz uz rub, šalter u dubini.

### V-10-02: radnja

- 100 hoda žurno (do 1,2 m/s). Dvije trake pri toj brzini traju oko 6 s, a u jezgri ima 4 s. Skrati trake ili dodaj rez usred labirinta; ne ubrzavaj hod preko 1,2 m/s.
- U zavoju kovčeg ne smije proći kroz traku ni kroz stupić. Kotačići na tlu u svakoj sličici.
- 104 krene tek kad je 100 već u prvoj traci. Pogleda prazan red (A174), pa hoda ravno uz rub.
- 104 stane pred šalter najmanje 1 s prije nego što 100 izađe.

### V-10-03: animatic

- Film 9:16.
- Posebno: vidi li se na prvi pogled da je red prazan. Ako ne, digni kameru.

## Na što paziti

- 100 je žuran i uvjeren, ne zbunjen. Zbunjenost dolazi tek na kraju.
- 104 ne preskače traku i ne podiže je. Zaobilazi.
- Moguć dodatak za dužu verziju (iz odložene priče 15): 100 se u uskom zavoju okrene bočno, a ostane jednako širok. Nije dio jezgre.

## Isporuka

`kompleti/ep10_labirint_stupica.py`, `kompleti/EP10_Aerodrom_Labirint.blend`, slike `renderi/ep10_*.png`, `renderi/EP10_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Katalog, poglavlje 7: A31 u zavojima (što radi, što ne). Redak u poglavlju 8.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod dvorane | `I_AE_Pod` | likovi hodaju, kotačići kovčega na podu |
| Labirint | `EP10_Labirint` (kolekcija `EP10_Labirint`, stupići i trake) | glavni predmet priče |
| Šalter | `I_AE_Salter` (monitor i vaga su dio iste mreže) | cilj obaju likova, 104 stoji pred njim |
| Kovčeg lika 100 | `EP10_Kofer_100` (`AE_KoferKotaci`) | 100 ga vuče kroz labirint |
| Nužno | `CAM_EP10_9x16_Labirint` (i nove kamere iz -kamera.md), svjetla `SC08_Strop_*` i `Sunce_SC08_Kamere_Svjetlo`, `KT_*` | kamere, svjetlo, kontaktne točke |

**Van:** strop `I_AE_Strop`, zidovi `I_AE_ZidStraga`, `I_AE_ZidLijevo`, `I_AE_ZidDesno`, stupovi dvorane `AE_Stup` (3), plava staza `I_AE_PlavaStaza`, svih šest klupa `AE_Sjedala3` / `AE_Sjedala3_Teal` (skripta ih dosad skriva samo tri), grmovi `IN_GrmKocka` (4), zaslon `I_AE_Zaslon`, biljke `I_IN_Lisnata_2`, `I_IN_DrvceTegla_Malo`, `IN_DrvceTegla` (2), kolica `I_AE_KolicaNiz`, stari stupići `I_AE_Stupici*`, kovčeg scene `I_AE_KoferKotaci`, cijela kolekcija `SC08_Stajanka` (asfalt, trava, avion, rukav, kolica, koferi, čunjevi, kuće, drveće, brijeg, oblaci).
**Iznimke boje:** nema (materijali `EP10_Stupic` i `EP10_Traka` postaju `EP_Bijelo`).
**Za skriptu:** u `ep10_labirint_stupica.py` proširiti postojeći popis skrivanja na sve s popisa „Van" (prije `AN.tlo` za Z0), materijale labirinta, šaltera i kovčega zamijeniti s `EP_Bijelo` i ispisati popis vidljivih objekata. Epizoda je izvedena: animatic treba ponoviti s čistom scenom.

## Izvještaj

19. 12.: `kompleti/ep10_labirint_stupica.py`, `Video-Out-blender/EP10_Aerodrom_Labirint.blend`, slike `renderi/ep10_radnja_*.png`. Labirint je vlastiti (12 stupića, 3 trake uzduž x pred šalterom, put 100 = 5,8 m, put 104 uz rub = 3,6 m). Za mjesto su sakrivena sjedala, grmovi, kolica i stari stupići. 100 hoda 1,6 × brzine, 104 1,3 ×; 104 stane pred šalter u kadru 173, 100 izađe u 207. Kovčeg 0,8. Animatic nije renderiran. Na Kresimirov zahtjev rađeno brzo, bez dodatnih mjerenja.

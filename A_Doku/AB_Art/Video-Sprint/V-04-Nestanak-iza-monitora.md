# Sprint V-04 – Nestanak iza monitora (EP04)

**Stanje:** V-04-01 i 02 izvedeni 20. 12. brzo (bez slika, mjerenja i animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`
**Scena:** SC_10 Ured (`SC_10_Office.blend`, modul `ured.py`)
**Likovi:** 903
**Pitanje:** Koliko je visoko?
**Cijena:** srednja

## Priča

903 sjedi na uredskoj stolici, noge mu ne dosežu pod, i tipka. Na zidnoj polici iza monitora nešto se pomakne. 903 odgurne stolicu i ustane da bolje vidi, ali stojeći na podu je niži nego dok je sjedio i nestane iza monitora. Iza ruba ekrana mrdaju samo uši.

Kriva procjena: 903 misli da će stojeći vidjeti više.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | Kadar sa strane: 903 tipka (A17). Predmet na polici se pomakne. 903 digne pogled (A174, F15). |
| 3–6 s | 073–144 | Kadar sprijeda preko monitora: 903 odgurne stolicu, ustane (A05b) i potone iza ekrana. |
| 6–10 s | 145–240 | Stanka. Zatim iza ruba ekrana mrdaju uši (A175). |

## Postojeće

A04 sjedi, A17 tipka na računalu, A174, A05b ustaje, A175, F15, F06. Radno mjesto s monitorom, uredska stolica, zidna polica.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| Pomični predmet na polici | niska | prijedlog: mala igračka lokomotiva (umanjeni postojeći model), pomakne se desetak centimetara |
| Odmicanje stolice pri ustajanju | srednja | parametar `ustaje` (A05b): stolica na kotačićima klizne unatrag |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Sjedalo stolice je na oko 0,35 m. Noga lika 903 duga je 0,19 m, pa je stojeći oko 16 cm niži nego sjedeći.
- Vrh monitora je na oko 0,87 m. Lik 903 je visok 0,86 m.
- Dok sjedi, iznad monitora viri oko 15 cm glave. **Nije poznato vide li se oči.**
- Zidna polica `UR_PolicaZid` je na zidu ispred radnog mjesta, dakle iza monitora. U kadru sprijeda je iza kamere.
- Uši lika strše u stranu. Vide li se uz bočni rub monitora ili iznad njega, ovisi o širini monitora.

## Koraci

### V-04-01: mjerenje i scena

Ovo je priča koja stoji ili pada na mjerama. Prije bilo kakve animacije izmjeri i pokaži:

- visinu očiju lika 903 sjedeći i stojeći, vrh i širinu monitora, širinu glave s ušima;
- sliku iz kamere sprijeda: lik sjedi (vide li se oči?) i lik stoji (vidi li se išta?).

Ako se sjedeći ne vide oči ili se stojeći ne vide uši, predloži jedno od ovoga i pokaži slikom: niži monitor, viša ili niža kamera, lik pomaknut u stranu tako da uši vire uz bočni rub ekrana. Odluku donosi Kresimir.

Zatim: predmet na polici, dvije kamere 9:16 (sa strane i sprijeda preko monitora).

### V-04-02: radnja

- Predmet na polici se pomakne kratko i jasno (0,4 s), dovoljno da ga oko uhvati u kadru sa strane.
- Ustajanje: lik sklizne sa sjedala, stolica se odmakne unatrag 30–40 cm. Stopala prije nisu dosezala pod: provjeri da `ustaje` ne skoči na početku.
- Nakon ustajanja lik stoji mirno. Stanka od najmanje 1 s prije ušiju.

### V-04-03: animatic

- Film 9:16, dva kadra.
- Posebno: vidi li se u kadru sprijeda da je lik potonuo, a ne otišao.

## Na što paziti

- Stolica se ne smije zabiti u namještaj iza nje.
- Stanka prije ušiju je dio gega. Ne skraćuj je ispod 1 s.
- Ako je predmet na polici lokomotiva, to je mala veza s igrom; ne dodaji joj paru ni zvuk.

## Isporuka

`kompleti/ep04_nestanak_iza_monitora.py`, `kompleti/EP04_Ured_Monitor.blend`, slike `renderi/ep04_*.png`, `renderi/EP04_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Odmicanje stolice kao parametar A05b u poglavlje 7 kataloga. Novi predmet u `POPIS_REKVIZITA.md` i popis asseta.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | `I_UR_Pod` | 903 stoji nakon ustajanja, stolica klizi po njemu |
| Stražnji zid | `I_UR_ZidStraga` | nosi policu; bez njega polica lebdi |
| Zidna polica | `I_UR_PolicaZid` | na njoj se pomakne predmet |
| Pomični predmet | nova mala lokomotiva (ime iz skripte epizode) | pokretač priče |
| Radni stol | jedan `UR_RadniStol`: radno mjesto ispred police (po modulu stol na x 2,2, y 0,6) | monitor stoji na njemu |
| Računalo | `UR_Racunalo` istog radnog mjesta (monitor, tipkovnica, miš) | 903 tipka i nestane iza monitora |
| Uredska stolica | `UR_Stolica` istog radnog mjesta | 903 sjedi i odgurne je |
| Kamere | dvije nove 9:16 (sa strane, sprijeda preko monitora) | kadrovi epizode |
| Svjetla | `SC10_Svjetlo_*`, `Sunce_SC10_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

**Van:** ostali zidovi (`UR_ZidLijevo`, `UR_ZidDesno`), hodnik (`UR_PodHodnik`, `UR_ZidHodnik`), zavjese `UR_Zavjese`, žardinjere `KO_Zardinjera`, druga dva radna mjesta (stol, računalo, stolica), biljke `IN_Lisnata`, `IN_Visece`, `IN_DrvceTegla`, sitnice na stolovima `UR_SitniceStol` (i na odabranom stolu), polica s knjigama `DB_PolicaKnjige`, lampa `DB_Lampa`, slike `IN_Slika_Dvorac` i `IN_Slika_Mala`, komoda `UR_Komoda`, vješalica `UR_Vjesalica`, stol za sastanke `UR_StolSastanak` sa stolicama `UR_StolicaDrv`, vaza `IN_VazaTulipani_B`, uređaji `EK_Laptop`, `EK_Telefon`, `EK_Tablet`, tepih `UR_Tepih`, cijela kolekcija `SC10_Vani` (`SC10_TloOkolo` i ostalo).
**Iznimke boje:** nema.
**Za skriptu:** skripta `ep04_nestanak_iza_monitora.py` još ne postoji: odmah na početku sakriti sve što nije na popisu, preostalim objektima dati `EP_Bijelo` (u epizodi, ne u kitu) i ispisati vidljive objekte. Mjerenja iz V-04-01 (oči iznad monitora, uši uz rub) raditi već na čistoj sceni.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep04_nestanak_iza_monitora.py`, `Video-Out-blender/EP04_Ured_Monitor.blend`. Radno mjesto I_UR_Racunalo.001 + I_UR_Stolica.001 (lik gleda +y, polica I_UR_PolicaZid iza monitora). 903 (107) za računalom (za_racunalo), tipka do 43; igračka lokomotiva (lokalna, z 1,105, provjeriti leži li na ploči) pomakne se 11 cm u 39 (0,4 s); pogled gore + F15 45; rez na kadar sprijeda u 73; ustaje s odgurni 0,35 od 83, stoji 112; uši 146 i 170. Kamere CAM_EP04_1_Bocno i 2_Sprijeda (preko monitora, s police). Mjerenja iz V-04-01 (vide li se oči sjedeći, uši stojeći) NISU rađena - provjera u Blenderu.

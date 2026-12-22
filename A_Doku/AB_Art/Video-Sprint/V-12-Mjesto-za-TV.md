# Sprint V-12 – Mjesto za TV (EP12)

**Stanje:** V-12-01 i 02 izvedeni 20. 12. brzo (bez animatica), čeka pregled
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_05 Dnevni boravak (`SC_05_Living_Room.blend`, modul `dnevni.py`)
**Likovi:** 100 i 903
**Pitanje:** Koliko daleko od ekrana?
**Cijena:** niska
**Ocjena u fondu:** najslabija od prihvaćenih. Jedina priča u kojoj se vidi igra.

## Priča

Na televizoru je Wie weit?. 100 stoji nasred sobe, odmjeri udaljenost do ekrana, namigne i sjedne u fotelju. Tek tada vidi da mu podna lampa zaklanja ekran. Ne priznaje pogrešku: nagne se u stranu i ostane tako gledati. 903 bez razmišljanja sjedne na kauč, vidi sve i mrda ušima.

Kriva procjena: 100 mjeri udaljenost, a ne gleda što mu stoji na putu pogleda.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | Televizor s igrom. 100 nasred sobe odmjeri ekran (A178), namigne (F12) i sjedne u fotelju (A05a). |
| 3–6 s | 073–144 | Rez, kadar preko ramena iz fotelje: sjenilo lampe pokriva ekran. F06. 100 se nagne u stranu (A181) i ostane tako. |
| 6–10 s | 145–240 | 903 na kauču, noge ravno naprijed, vidi sve, mrda ušima (A175). 100 i dalje nakrivljen. |

## Postojeće

A01, A174, A02, A05a, A04, A175, F12, F06, F02. Kauč, fotelja, televizor na komodi, podna lampa, slike ekrana igre.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a |
| A181 naginje se u stranu sjedeći | niska | nova funkcija: trup i glava u stranu, poza se drži |
| Preslagivanje sobe | niska | fotelja prema televizoru, lampa između fotelje i ekrana |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Soba je 6 × 4,6 jedinica modela. Kauč je uz lijevi zid, komoda s televizorom na desnom zidu.
- Fotelja je na (0,7/1,05), zakrenuta tako da **ne gleda prema televizoru**.
- Lampa `DB_Lampa` je u kutu iza kauča. Sjenilo je na visini 1,45–1,75 u jedinicama modela (oko 1,0–1,2 m).
- Uz lampu je točkasto svjetlo `SC05_Lampa`; kad se lampa premjesti, svjetlo ide s njom.
- Visina očiju lika gotovo je ista sjedeći i stojeći. Geg zato radi na položaju lampe, ne na visini.

## Koraci

### V-12-01: scena

U skripti epizode:

- okreni fotelju prema televizoru;
- lampu postavi na liniju između očiju lika u fotelji i sredine ekrana, bliže fotelji;
- na televizor stavi sliku igre iz mape `ekrani`.

Zatim:

- izmjeri visinu očiju lika 100 u fotelji i provjeri pokriva li sjenilo ekran iz te točke;
- kamera 1 (9:16): soba s televizorom, foteljom i kaučem. Iz nje se ne smije vidjeti da lampa smeta;
- kamera 2 (9:16): preko ramena iz fotelje, sjenilo pred ekranom;
- slike iz obje kamere.

Ovo je ključna proba: prvi kadar mora skrivati problem, drugi ga mora pokazati odmah.

### V-12-02: radnja

- Gesta prema ekranu, namig, dva koraka do fotelje, sjedanje.
- Rez na kadar preko ramena. Stanka pola sekunde, F06.
- A181: nagib u stranu toliko da oči vide ekran pokraj sjenila. Izmjeri nagib i provjeri da tijelo ne prolazi kroz naslon za ruke.
- 903 već sjedi na kauču ili sjeda bez zadrške. Noge ravno naprijed. Gleda ekran, uši.
- 100 ostaje nakrivljen do kraja. Ne ustaje, ne miče lampu.

### V-12-03: animatic

- Film 9:16.
- Posebno: čita li se bez zvuka da 100 ne želi priznati pogrešku. Ako nagnuta poza izgleda samo kao neudobno sjedenje, dodaj kratak pogled prema liku 903 i natrag.

## Na što paziti

- Slika igre na televizoru mora biti zamjenjiva (lokalizacija). Ne ugrađuj tekst u model.
- Glavu i lampu drži razmaknute; sjenilo ne smije u lice.
- Ako proba pokaže da priča ne nosi 10 s, reci to u izvještaju. Fond je već bilježi kao prvu koja ispada.

## Isporuka

`kompleti/ep12_mjesto_za_tv.py`, `kompleti/EP12_Dnevni_TV.blend`, slike `renderi/ep12_*.png`, `renderi/EP12_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

A181 u katalog i popis asseta (gotovo). Redak u poglavlju 8 kataloga.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | `I_DB_Pod` | 100 stoji i hoda do fotelje |
| Komoda s televizorom | `I_DB_TVKomoda` (s ekranom `DB_TVKomoda_Ekran`) | ekran s igrom je ono što likovi gledaju |
| Fotelja | `I_DB_Fotelja` (okrenuta prema televizoru) | 100 sjedi i naginje se |
| Kauč | `I_DB_Kauc` | 903 sjedi |
| Podna lampa | `I_DB_Lampa` (na liniji fotelja - ekran) | zaklanja ekran, geg priče |
| Nužno | kamere epizode (KAM_1…4), svjetla `SC05_Svjetlo_*`, `SC05_Lampa` (ide s lampom), `Sunce_SC05_Kamere_Svjetlo`, `KT_*` | kamere, svjetlo, kontaktne točke |

**Van:** zidovi `I_DB_ZidStraga`, `I_DB_ZidLijevo`, `I_DB_ZidDesno_Akcent`, strop `I_DB_Strop`, zavjese `I_DB_Zavjese`, tepih `I_DB_Tepih`, stolić `I_DB_Stolic` sa šalicama `UL_Salica` (2), telefonom `I_EK_Telefon` i tabletom `I_EK_Tablet_Lezi`, polica s knjigama `I_DB_PolicaKnjige`, biljke `I_DB_Biljka`, `I_DB_Biljka_Mala`, slike `I_DB_Slike`, sat `I_DB_Sat`, cijela kolekcija `SC05_Vrt` (tlo, drveće, grmlje, cvijeće, kuća, brijeg, oblak), lik za mjerilo 106 (`Lik3_*`).
**Iznimke boje:** slika igre na ekranu (`DB_TVKomoda_Ekran`) ostaje kakva jest - to je jedina priča u kojoj se vidi igra, i bez nje se ne vidi što sjenilo zaklanja. Ostalo nema.
**Za skriptu:** skripta epizode (još je nema) sakrije sve s popisa „Van" i ukloni lik za mjerilo, komodi, fotelji, kauču i lampi dodijeli `EP_Bijelo` (osim ekrana), i ispiše popis vidljivih objekata. Tegla sa sukulentom na komodi dio je mreže `DB_TVKomoda`; postaje bijela i ostaje, jer se bez izmjene kita ne može odvojiti.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep12_mjesto_za_tv.py`, `Video-Out-blender/EP12_Dnevni_TV.blend`, slike `renderi/ep12_radnja_*.png`. Fotelja premještena na (-0,35, 0,62) i okrenuta prema ekranu; lampa (sa SC05_Lampa) na trećini linije oči-ekran, snižena ×0,84 da sjenilo bude u visini pogleda (oči u fotelji 1,07 m); stolić i sitnice sakriveni. 100: odmjeri, namig, dva koraka, sjeda (do ~109); rez na kadar preko ramena u 113, F06, nagib u stranu L 22° do kraja; 903 (107) sjedi na kauču s ispruženim nogama, gleda ekran, rez na 163, uši. Kamere CAM_EP12_1_Soba, 2_Rame, 3_Kauc. Bez mjerenja pokriva li sjenilo ekran i bez animatica (brzi prolaz).

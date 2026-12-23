# Katalog animacija - prvi set (18. 12. 2026)

**Sve animacije su naše, napravljene u Blenderu na našem kosturu. Bez Mixama i bez tuđih paketa animacija.**
Kretnje likova trebaju biti prepoznatljive kao naše, kao i likovi i rekviziti.

Prvi set ima 18 animacija za oglase Wie weit? i pokriva scene SC_01-SC_10. Ostalo (zagrljaji, kuhanje, stepenice …)
dolazi kad za to bude scene. Kostur i lice dijeli s Artisan Kingdomom, pa se ista animacija može koristiti i tamo.

## 1. Na čemu radimo

**Kostur Pawn3** (LKU, Sprint L3-03, `L3_<B>_RIG`): `korijen`, `tijelo`, `glava`, `nadlaktica_L/R`, `podlaktica_L/R`,
`natkoljenica_L/R`, `potkoljenica_L/R`, `stopalo_L/R` i IK ciljevi `IK_saka_L/R`, `IK_stopalo_L/R`.

**Lice** (L3-09 / L3-12, `lik3_lice.py`, tablica `izrazi3.json`):

- izrazi: veseo, smijeh, neutralan, iznenadjen, tuzan, ljut, pospan, zadovoljan;
- funkcije: `namigni(rig, kadar, strana)`, `pogled_u(rig, tocka, kadar)`;
- sedam oblika usta.

**Što iz toga slijedi:**

- **Odluka 18. 12. 2026: bez prstiju.** Šaka ostaje kuglica (dio podlaktice) kao dio izgleda Pawn3. Tipkanje se u oglasu
  pokazuje na ekranu (krug ili valić dodira u videu `telefon.mp4`) uz mali pokret šake. Rezerve, samo ako proba pokaže
  potrebu: kost zgloba `saka_L/R` ili jedan kruti "palac" na kuglici za krupni plan. Ako šake prekriju ekran mobitela,
  mobitel u ruci se stilizirano poveća (npr. ×1,3), ne dodaju se prsti.
- **Nema prstiju ni zgloba šake.** "Tipkanje" je mali pokret cijele šake iznad ekrana, a "drži mobitel" znači da je mobitel vezan za kraj podlaktice. To odgovara stilu likova.
- **Nema zasebne kosti za kukove.** Sjedanje znači: `korijen` ide dolje i natrag, `tijelo` ostaje uspravno, a stopala (IK) ostaju na podu.
- **Likovi su različitih mjera.** Ruka je duga 0,23-0,44, a visina lika je 0,86-1,33 (L3-03). Zato animacija **nije snimljena za jednog lika** nego je Python funkcija. Ona čita mjere lika (svojstva na korijenu) i točke kontakta na rekvizitu pa sama postavlja ključne kadrove. Ista funkcija tako radi za svih 30 likova i svaku stolicu.
- **Kratke ruke i velika glava:** šalica i ruka do usta mogu biti na granici dosega. To provjeriti prvo, na najmanjem liku (903).

## 2. Točke kontakta na rekvizitima

Točka kontakta je prazni objekt (`EMPTY`) unutar kolekcije rekvizita, u stvarnim metrima, s lokalnom osi −y prema naprijed.
Dodaje se jednom, u kit. Sve instance tog rekvizita u svim scenama onda je imaju.

| Ime                      | Značenje                                                                              | Rekviziti                                                                                                                                                                |
| ------------------------ | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `KT_Sjedalo`             | točka na kojoj sjedi zdjelica; os −y = kamo lik gleda                                 | stolice (UL_, IN_, KU_, UR_, KH_), DB_Kauc (3 mjesta: `_1…_3`), DB_Fotelja, klupe (park, stanica), BU_Sjedalo2 (`_1, _2`), VL_Sjedalo2 (`_1, _2`), AE_Sjedala3 (`_1…_3`) |
| `KT_Pod`                 | zajednička točka stopala kad lik sjedi (ako nije ravno ispod)                         | sva sjedala                                                                                                                                                              |
| `KT_Pod_L`, `KT_Pod_R`   | svako stopalo zasebno, kad nisu na istoj visini ili jedno stoji na prečki / stepenici | sjedala u busu i vlaku (podest), barske stolice, kasnije stepenice                                                                                                       |
| `KT_Hvat`                | gdje ga drži jedna ruka                                                               | EK_Telefon, šalice (UL_Salica, IN_), čaše, AE_KoferKotaci (ručka), BU_Stup, VL_/BU_ rukohvati                                                                            |
| `KT_Hvat_L`, `KT_Hvat_R` | hvat objema rukama                                                                    | EK_Telefon (vodoravno i uspravno), EK_Tablet_Lezi                                                                                                                        |
| `KT_Ekran`               | središte ekrana, kamo lik gleda                                                       | EK_Telefon, EK_Tablet, EK_Laptop, UR_Racunalo, DB_TVKomoda                                                                                                               |
| `KT_Tipke`               | sredina tipkovnice                                                                    | EK_Laptop, UR_Racunalo                                                                                                                                                   |
| `KT_Odlozi`              | gdje se predmet odloži na stol (tanjurić šalice, mjesto mobitela)                     | stolovi (za A15)                                                                                                                                                         |
| `KT_Stoji`               | gdje lik stoji i kamo gleda                                                           | AE_Salter, KU_Sank (gost i barista), stajalište autobusa                                                                                                                 |

**Predmet u ruci** = instanca rekvizita (npr. `EK_Telefon`) dobiva ograničenje `Child Of` na kost `podlaktica_R`.
Pomak se namjesti tako da se `KT_Hvat` poklopi s krajem podlaktice. Mobitel se ne modelira posebno za ruku.

Točke se zadaju u koordinatama rekvizita. Funkcija ih uvijek preračuna u svjetske koordinate preko matrice instance
(`instanca.matrix_world @ kt.matrix_world`), jer je rekvizit u sceni pomaknut, zakrenut i skaliran (MJ).

## 2a. Stanje lika

Svaka animacija zna iz kojeg stanja kreće i u kojem završava. Stanje ima dva dijela:

- **tijelo:** `stoji` | `sjedi` | `A02_hoda`;
- **ruke:** što drži svaka ruka: `prazno` | `mobitel` | `salica` | `rukohvat`; obje ruke na mobitelu = `mobitel_2`.

Stanje se zapisuje na korijen lika (svojstva `stanje_tijelo`, `ruka_L`, `ruka_R`) i mijenja ga samo animacija.
Ako animacija dobije lika u krivom stanju (npr. A05 "ustaje" dok lik stoji), javi grešku i ne radi ništa.
Tako niz animacija možemo provjeriti programski prije rendera.

**Ruke i mobitel:** tipkanje i reakcije moraju znati koja je ruka slobodna. A07 ima tri varijante:

- `drzi="L"`: lijeva drži, desna tipka;
- `drzi="R"`: desna drži, lijeva tipka;
- `drzi="2"`: obje drže, palci "tipkaju" malim pokretima šaka.

Reakcije A11–A14 koriste samo slobodnu ruku. Ako su obje zauzete, A12 i A14 podignu ruku zajedno s mobitelom (od 20. 12. rade i praznih ruku),
a A11 umjesto ruke prema bradi samo nagne glavu.

## 2b. Zajednički parametri

Svaka funkcija prima iste parametre. Svi imaju zadane vrijednosti, pa ih ne treba navoditi.

| Parametar         | Značenje                                               | Zadano     |
| ----------------- | ------------------------------------------------------ | ---------- |
| `kadar`           | početni kadar; funkcija vraća kadar na kojem je gotova | -          |
| `trajanje`        | u **sekundama**; broj kadrova računa se iz FPS-a scene | iz tablice |
| `brzina`          | množi trajanje (0,8 = brže)                            | 1,0        |
| `intenzitet`      | jačina pokreta i izraza lica                           | 1,0        |
| `amplituda`       | koliko daleko idu ruke / glava                         | 1,0        |
| `dominantna_ruka` | `R` ili `L`, za radnje jednom rukom                    | `R`        |

Parametri su predviđeni za "osobnost" lika (živahan lik = veći intenzitet i brzina, stariji mirniji). Za sada
se ne izrađuju posebne osobnosti, samo se poštuju parametri.

## 3. Prvi set - 18 animacija

**Vrste animacija:**

- **poza:** jedan položaj, uz lagano disanje;
- **petlja:** ponavlja se;
- **prijelaz:** iz stanja A u stanje B;
- **reakcija:** jednom, pa povratak u prethodno stanje.

Trajanje je okvirno, za kadrove od 1-3 s.

Stanje se piše kao *tijelo, ruke*; `=` znači da animacija ne mijenja to stanje (vraća se u ono iz kojeg je krenula).

| ID   | Animacija                                                        | Vrsta          | Trajanje             | Početno → završno stanje                                  | Točke kontakta                        | Lice                       | Scene                              |
| ---- | ---------------------------------------------------------------- | -------------- | -------------------- | --------------------------------------------------------- | ------------------------------------- | -------------------------- | ---------------------------------- |
| A01  | Stoji (disanje, prebacivanje težine)                             | petlja         | 4 s                  | stoji, = → stoji, =                                       | `KT_Stoji` po želji                   | neutralan, treptanje       | sve                                |
| A02  | Hoda                                                             | petlja         | 1 korak 0,5 s        | stoji/hoda, = → hoda, =                                   | -                                     | neutralan / veseo          | SC_01, SC_07, SC_08                |
| A03  | Čeka i pogleda na sat / mobitel                                  | reakcija       | 2 s                  | stoji, = → stoji, =                                       | -                                     | neutralan → pospan         | SC_01, SC_08                       |
| A04  | Sjedi (stolica, kauč, klupa, sjedalo)                            | poza           | -                    | sjedi, = → sjedi, =                                       | `KT_Sjedalo`, `KT_Pod` (`_L/_R`)      | neutralan                  | SC_01-SC_10                        |
| A05a | Sjeda                                                            | prijelaz       | 1,2 s                | stoji, = → sjedi, =                                       | `KT_Sjedalo`, `KT_Pod` (`_L/_R`)      | -                          | sve scene sa sjedalom              |
| A05b | Ustaje                                                           | prijelaz       | 1,2 s                | sjedi, = → stoji, =                                       | `KT_Sjedalo`, `KT_Pod` (`_L/_R`)      | -                          | sve scene sa sjedalom              |
| A06  | Drži mobitel objema rukama i gleda ga                            | poza + disanje | -                    | =, mobitel_2 → =, mobitel_2                               | `KT_Hvat_L/R`, `KT_Ekran`             | neutralan, zadovoljan      | sve                                |
| A07  | Tipka po mobitelu (sjedeći i stojeći; `drzi` = L, R ili 2)       | petlja         | 1 s                  | =, mobitel → =, mobitel                                   | `KT_Hvat` / `KT_Hvat_L/R`, `KT_Ekran` | neutralan, usta "mala"     | sve                                |
| A08a | Vadi mobitel                                                     | prijelaz       | 0,8 s                | =, prazno → =, mobitel                                    | `KT_Hvat`                             | -                          | SC_01, SC_02, SC_04                |
| A08b | Spremi mobitel                                                   | prijelaz       | 0,8 s                | =, mobitel → =, prazno                                    | `KT_Hvat`                             | -                          | SC_01, SC_02, SC_04                |
| A09  | Pokazuje mobitel drugome (okrene ekran prema njemu); `ruka` = pruža samo ta ruka, `otvori` = ekran vidi i kamera (EP41) | reakcija       | 1,5 s                | =, mobitel → =, mobitel                                   | `KT_Hvat`, `KT_Ekran`                 | veseo, pogled u drugoga    | SC_03, SC_05, SC_06                |
| A10  | Gleda u tuđi mobitel (nagne se i pogleda)                        | reakcija       | 1,5 s                | =, = → =, =                                               | `KT_Ekran` (tuđi)                     | iznenadjen → smijeh        | SC_03, SC_05, SC_06                |
| A11  | Razmišlja o odgovoru (glava nagnuta, slobodna ruka prema bradi)  | poza           | -                    | =, = → =, =                                               | -                                     | **novi izraz "razmislja"** | sve s mobitelom                    |
| A12  | Točan odgovor - kratko veselje (slobodna ruka gore, stisnuta)    | reakcija       | 1 s                  | =, = → =, =                                               | -                                     | veseo / zadovoljan, namig  | sve                                |
| A13  | Pogrešan odgovor - razočaranje (ramena dolje, glava odmahne)     | reakcija       | 1,2 s                | =, = → =, =                                               | -                                     | tuzan                      | sve                                |
| A14  | Pobjeda - obje ruke gore (mobitel ostaje u ruci)                 | reakcija       | 1,5 s                | =, = → =, =                                               | -                                     | smijeh                     | završni kadar                      |
| A15  | Pije kavu (podigne šalicu, otpije, vrati)                        | reakcija       | 2,5 s                | =, prazno (šalica na stolu) → =, prazno (šalica na stolu) | `KT_Hvat` šalice, `KT_Odlozi`         | zadovoljan                 | SC_03, SC_06, SC_09, SC_10         |
| A16  | Drži se za rukohvat u vožnji (lagano njihanje)                   | petlja         | 3 s                  | stoji, rukohvat → stoji, rukohvat                         | `KT_Hvat` rukohvata                   | neutralan                  | SC_02, SC_04                       |
| A17  | Tipka na računalu                                                | petlja         | 1 s                  | sjedi, prazno → sjedi, prazno                             | `KT_Tipke`, `KT_Ekran`                | neutralan                  | SC_10                              |
| A18  | Maše (pozdrav)                                                   | reakcija       | 1,2 s                | =, = → =, =                                               | -                                     | veseo                      | SC_01, SC_07                       |
| A19  | Pogleda okolo / kroz prozor (3 nasumična pokreta očima i glavom) | petlja         | 0,9-2,2 s po pogledu | =, = → =, =                                               | -                                     | trepne pri okretu          | SC_02, SC_04 (i svagdje gdje čeka) |

A05 i A08 imaju po dvije funkcije (a/b), jer ulaz i izlaz nisu isto stanje. Broj animacija u setu ostaje 18.

**Kombiniranje:** reakcije A12-A14 su gornji dio tijela (ruke, glava, `tijelo`). Zato rade i sjedeći (A04) i stojeći (A01).
Primjer: SC_05, lik sjedi na kauču (A04), tipka (A07), razmišlja (A11), pa se raduje (A12).

## 3b. Drugi set - A20-A37 (dogovor 19. 12.)

Proširuje likove u postojećim scenama SC_01-SC_10: svakodnevne radnje, putovanje, rekviziti. Sve proceduralno na kosturu Pawn3 (IK, točke kontakta, naši izrazi), bez prstiju.

**Šifra A19 je već zauzeta** (pogleda okolo, prvi set), pa je "zaustavlja se nakon hodanja" dobila **A37**. Ostale šifre su kao u prijedlogu.

| ID  | Animacija                                | Vrsta          | Trajanje | Točke kontakta               | Scene                             | Prioritet                               |
| --- | ---------------------------------------- | -------------- | -------- | ---------------------------- | --------------------------------- | --------------------------------------- |
| A20 | Okreće se prema drugom liku ili predmetu | prijelaz       | 0,6 s    | ciljna točka                 | sve                               | visoki                                  |
| A21 | Ubrzano hoda                             | petlja         | 0,8 s    | -                            | SC_01, SC_07, SC_08               | srednji                                 |
| A22 | Gleda kroz prozor                        | poza + disanje | -        | `KT_Pogled`                  | SC_02, SC_04, SC_05, SC_08        | visoki - **gotovo** `A22_gleda_kroz_prozor` |
| A23 | Ustaje i krene hodati                    | prijelaz       | 2 s      | `KT_Sjedalo`, `KT_Pod`       | sve sa sjedalom                   | srednji                                 |
| A24 | Penje se stepenicama                     | petlja         | 1 s      | `KT_Stepenica`               | SC_02, SC_04                      | niži                                    |
| A25 | Silazi stepenicama                       | petlja         | 1 s      | `KT_Stepenica`               | SC_02, SC_04                      | niži                                    |
| A26 | Odloži mobitel na stol                   | prijelaz       | 0,8 s    | `KT_Hvat`, `KT_Odlozi`       | SC_03, SC_05, SC_06, SC_09, SC_10 | visoki                                  |
| A27 | Uzme mobitel sa stola                    | prijelaz       | 0,8 s    | `KT_Hvat`, `KT_Odlozi`       | SC_03, SC_05, SC_06, SC_09, SC_10 | visoki                                  |
| A28 | Koristi tablet                           | petlja         | 1 s      | `KT_Hvat_L/R`, `KT_Ekran`    | SC_03, SC_04, SC_05, SC_08        | visoki                                  |
| A29 | Čita knjigu                              | poza + disanje | -        | `KT_Hvat_L/R`, `KT_Stranica` | SC_04-SC_08                       | srednji                                 |
| A30 | Okrene stranicu knjige                   | reakcija       | 1 s      | `KT_Stranica`                | SC_04-SC_08                       | niži                                    |
| A31 | Vuče kovčeg na kotačićima                | petlja         | 1 s      | `KT_Hvat`, `KT_Kotaci`       | SC_01, SC_08                      | visoki - **gotovo** `A31_vuci_kofer`        |
| A32 | Nosi torbu ili kovčeg                    | petlja         | 1 s      | `KT_Hvat`                    | SC_01, SC_04, SC_08               | srednji                                 |
| A33 | Otvara vrata                             | prijelaz       | 1 s      | `KT_Kvaka`, `KT_Okretanje`   | SC_05, SC_06, SC_09, SC_10        | niži                                    |
| A34 | Zatvara vrata                            | prijelaz       | 1 s      | `KT_Kvaka`, `KT_Okretanje`   | SC_05, SC_06, SC_09, SC_10        | niži                                    |
| A35 | Pokazuje rukom prema predmetu ili smjeru | reakcija       | 1,2 s    | ciljna točka                 | sve                               | srednji                                 |
| A36 | Sliježe ramenima                         | reakcija       | 1 s      | -                            | sve                               | visoki                                  |
| A37 | Zaustavi se nakon hodanja                | prijelaz       | 0,5 s    | -                            | sve                               | visoki                                  |

Nove točke kontakta: `KT_Pogled` (cilj pogleda: prozori, televizor, zasloni), `KT_Stepenica` (položaj i visina gazišta), `KT_Stranica` (knjige, časopisi), `KT_Kvaka` (hvat kvake), `KT_Okretanje` (os pokretnog dijela: vrata, knjiga), `KT_Kotaci` (kotačići kovčega na podlozi).

Temelj iz prvog seta: A21 = A02 s drugim parametrima; A23 = A05b + A02; A28 = A06 + A07 s tabletom; A31 = A02 + IK jedne ruke na ručki; A32 = A02 + rekvizit u ruci; A22 = A19 s ciljem `KT_Pogled`; A37 = završetak A02.

Pravila: zauzeta ruka (prtljaga) se ne njiše; kovčeg prati lika, kotačići na tlu; vrata i stranice imaju zasebno animirane pokretne dijelove; A24/A25 koriste stvarne visine gazišta; okretanje stranice i pokazivanje cijelom šakom (bez prstiju); doseg se provjerava na najmanjem (107) i najvećem (104) liku.

Redoslijed: visoki A37, A20, A22, A26, A27, A28, A31, A36 → srednji A21, A23, A29, A32, A35 → niži A24, A25, A30, A33, A34. Treći paket (kasnije): društvene interakcije, rad, izraženije komične reakcije.

## 3c. Naknadno dodane šifre (19. 12.)

Svaki pokret koji koristimo ima šifru. Ova dva su izrađena ranije, a šifru su dobila 19. 12. Cijeli popis šifri i pravilo: Master katalog niže, poglavlje 0.

| ID   | Animacija                                             | Funkcija                                  |
| ---- | ----------------------------------------------------- | ----------------------------------------- |
| A174 | Pogled u zadanu točku (drugi lik, predmet ili kamera) | `A174_gledaj(korijen, tocka)`                  |
| A175 | Mrdanje ušima                                         | `lik3_lice.mrdni_usima(rig, kadar)` (LKU) |

## 4. Što nedostaje na licu

- **"razmislja"**: novi redak u `izrazi3.json` (LKU) - obrve nagnute, jedna viša, usta "mala" ili ravna, pogled gore u stranu.
  Tablica je zajednička Unityju i Blenderu, pa se izraz dodaje u LKU sprintu, ne ovdje.
- **Treptanje u Blenderu** postoji: `lik3_lice.trepni(rig, kadar, trajanje=6)`.

## 5. Tehnička kontrola (za svaku funkciju)

Svaka funkcija se prije predaje provjeri na najmanjem (903) i najvećem liku (902), sjedeći i stojeći gdje ima smisla:

- dosežu li šake svoje točke kontakta (udaljenost kraja podlaktice od `KT_*` ispod 1 cm);
- prolaze li dijelovi tijela kroz namještaj (koljena kroz stol, leđa kroz naslon);
- klize li stopala tijekom hoda (stopalo na tlu ne smije se pomicati);
- ostaju li predmeti pričvršćeni (mobitel ne "pliva" u ruci);
- ima li naglih skokova na spoju dviju animacija (zadnji kadar jedne = prvi kadar druge);
- jesu li točke kontakta preračunate iz koordinata instance u svjetske (zakrenuta i pomaknuta stolica);
- poklapa li se stanje lika s početnim stanjem sljedeće animacije.

Provjere koje se mogu izmjeriti (doseg, klizanje, skok, stanje) radi skripta i ispisuje ih; prolaze kroz namještaj gledamo na renderu.

## 6. Redoslijed izrade (prijedlog)

1. Točke kontakta u kitovima: sjedala, telefon, šalica, rukohvati, računalo.
2. Modul `kompleti/animacije.py` s osnovnim pozama: `A04_sjedni(rig, sjedalo)`, `drzi(rig, predmet, ruke)`, `A174_gledaj(rig, tocka)` (A04, A06), uz probu na likovima 903 (najmanji) i 902 (najveći).
3. Petlje A01, A07, A16, A17.
4. Reakcije A11-A14 + izraz "razmislja".
5. Prijelazi A05a/b, A08a/b i ostatak (A02 hod, A09/A10 dva lika, A15 kava).

Svaka funkcija prima `rig`, rekvizit i zajedničke parametre (2b). Vraća kadar na kojem je gotova, pa se animacije mogu nizati jedna za drugom.

## 7. Stanje izrade

**18. 12. 2026 - korak 1 i 2 (A04, A06) izvedeni i probani**

- **Kod:**
  - `kompleti/kontakti.py`: `KONTAKTI`, `dodaj_kontakte()`, `kt()`, `kt_svojstvo()`. Točke na svim sjedalima (kauč, fotelja, stolice, klupa, sjedala na aerodromu, u busu i vlaku), na telefonu, tabletu, laptopu, monitoru i televizoru. Sjedala imaju i svojstvo `rub` (dubina do prednjeg ruba).
  - `kompleti/animacije.py`: stanje lika, `A04_sjedni()`, `A06_drzi_mobitel()`, `A174_gledaj()`, `provjera()`, `kljuc()`.
  - `kompleti/proba_animacije.py`: proba na kauču u SC_05.
- **Likovi:** postoje tri građe, iste mjere unutar građe. Probani su 107 (mala, visina 0,86), 100 (srednja, 1,17) i 104 (velika, 1,32).
- **Noge:** svi likovi imaju kratke noge u odnosu na namještaj stvarne veličine.
  - Na kauču koljena ne dosežu prednji rub, pa noge idu **ravno naprijed, prsti gore**, kao kod djeteta na kauču. Tako je za sve tri građe.
  - Na uredskoj stolici velika građa savije koljena preko ruba (stopala vise), a mala ima ispružene noge.
  - Za stolom, gdje ispružene noge ulaze u stol, koristi se `noge="na_rubu"`: lik sjedne naprijed i koljena su preko ruba.
- **Mobitel u ruci** stilizirano je povećan tako da je širok kao kuglica šake (≈ 2,0-2,4 x). Ako je manji, šake ga skriju. Povećanje se računa samo (`povecanje=None`).
- **Glava** se spusti otprilike 18-20° prema mobitelu, a oči gledaju u ekran (`pogled_u`).
- **Kadar ekrana preko ramena** radi samo sa strane ramena, s vanjske strane lika. Odozgo i straga velika glava pokrije mobitel.
- **Provjera dosega:** šake i stopala sva tri lika na ciljevima (0,0 cm).
- **Još nije:** ključni kadrovi i petlje (korak 3 dalje), druge kolizije osim stola (npr. laktovi kroz naslon za ruke).

**18. 12. 2026 - korak 3 (prve petlje): A01 disanje i A07 tipkanje**

- **`A01_disi(korijen, kadar, trajanje)` (A01)** radi preko trenutne poze (sjedi ili stoji) i postavlja ključeve samo na kosti `tijelo` i `glava`, pa se slaže s bilo kojom pozom ruku.
  - Udah i izdah traju 3,2 s.
  - Kad lik stoji, prebacuje težinu svake 4 s.
  - Glava se polako malo okreće, a oči trepću svakih 2,5-5 s.
  - Likovi ne dišu u taktu, jer svaki ima svoj pomak faze.
- **`A07_tipkaj(korijen, kadar, trajanje, drzi)` (A07)** ima tri varijante:
  - `"2"`: obje šake drže mobitel i naizmjence kucnu "palcem";
  - `"L"` ili `"R"`: ta ruka drži, a druga dođe nad ekran, kucka po njemu i na kraju se vrati.
  - Usta su "mala" dok lik tipka.
- **Kadrovi:**
  - U krupnom kadru preko ramena koristiti `drzi="2"`, jer šaka koja kucka (`L`/`R`) pokrije pola ekrana.
  - Tipkanje jednom rukom dobro se vidi u širokom kadru.
- Proba: `kompleti/proba_film.py -- slike|film [pct]`. Filmići su u `renderi/film_A07_16x9_kauc_*.mp4` i `renderi/film_A07_9x16_rame_*.mp4`.
- Sve se zadaje u sekundama i preračunava prema FPS-u scene (sada 24).

**18. 12. 2026 - korak 4: reakcije A11-A14**

- **Kod:** `A11_razmisli` (A11), `A12_veselje` (A12), `A13_razocaranje` (A13), `A14_pobjeda` (A14) u `animacije.py`.
  - Svaka kreće iz poze na svom početnom kadru i na kraju se vraća u nju.
  - Ključeve drugih animacija na istim kostima unutar svog trajanja briše, pa se niz tipkaj → razmisli → tipkaj → veselje slaže bez trzaja.
- **Izraz "razmislja"** zasad je složen u Blenderu: `animacije.RAZMISLJA`. Usta su "mala", obrve nejednake (lijeva gore), a pogled gore u stranu. Tablicu `izrazi3.json` u LKU-u nisam dirao. Kad izraz zatreba i u Unityju, taj redak treba prenijeti tamo.
- **Ruka i mobitel:**
  - A11 i A12 koriste slobodnu ruku (zadano desnu); druga ruka drži mobitel.
  - A13 spušta mobitel i obje ruke.
  - A14 diže obje ruke, a mobitel ide gore u ruci (zadano desnoj).
- **Doseg:** šaka u A12 i A14 ide iznad glave do najviše 0,95 duljine ruke. Velika glava mora ostati vidljiva, pa šaka ide malo u stranu.
- **Proba:** `kompleti/proba_reakcije.py -- slike|film [pct]`, niz od 8 s za tri lika. Filmići su u `renderi/film_reakcije_16x9_kauc_.mp4` i `renderi/film_reakcije_9x16_kauc_.mp4`.

**18. 12. 2026 - korak 5: petlje A17 (tipka na računalu) i A16 (rukohvat u vožnji)**

- **A17**: `A17b_za_racunalo(korijen, racunalo, stolica)` + `A17_tipkaj_racunalo(korijen, kadar, trajanje)`.
  - Stolica ide pred tipkovnicu i okrene se prema ekranu. Lik sjedne naprijed (`na_rubu`), a sjedalo smije pod stol dok trbuh ne dođe 1,5 cm do ruba stola.
  - Stol je predubok za kratke ruke, pa se računalo (tipkovnica s ekranom) primakne rubu stola, najviše do 5 cm od ruba. U probi je primaknuto 22 cm za sva tri lika.
  - Mjere (107 / 100 / 104): rame iznad tipki 8 / 33 / 45 cm, šaka od ramena 0,87 / 0,86 / 0,81 ruke, doseg šaka 0 cm. Mali lik sjedi nisko, tipkovnica mu je gotovo u visini ramena (naš stil).
  - Tipkanje: šake naizmjence kucaju (digne se 0,55 kuglice, malo u stranu), povremeno stanka kao da čita; usta ravna.
- **A16**: `A16_drzi_stup(korijen, stup, ruka, smjer)` + `A01_disi(..., njihanje=1.0)`.
  - Novi KT: `BU_Stup` → `KT_Stup` (os stupa na podu, `rub` = polumjer). Lik stane uz stup, šaka iznad ramena (0,64 ruke), malo van i naprijed.
  - Njihanje vozila je opcija petlje A01: trup se naginje naprijed-natrag (valovi 3 s i 1,3 s) i u stranu (2,2 s i 0,9 s), do oko 3°. Isto se može koristiti i za putnike koji sjede.
  - Mjere: šaka ostaje na stupu kroz cijelo njihanje (5 cm od osi = polumjer stupa 2 cm + kuglica), doseg 0 cm.
  - Bus (18. 12.): okomitih stupova sada 6 (bilo 20), viseće ručke zasebni objekti `BU_Rucka` (6 komada, ishodište u osi šipke). Njišu se same (`bus_unutra.njisi_rucke`, krivulja Noise, naprijed-natrag do ~4°, u stranu ~1,5°), u svakom kadru i svaka u svom ritmu.
  - SC_04 (vlak): od 19. 12. ima `VL_Stup` (korak 11).
- **A19** (dodano 18. 12. na Kresimirov zahtjev): `A19_pogledaj_okolo(korijen, kadar, trajanje)` - nasumično jedan od tri pokreta iz `POGLEDI`: "prozor" (okrene glavu ~32° i zagleda se, trepne), "brzi" (oči ustranu, glava 10°), "prati" (glava 38° pa prati nešto što prolazi). Nasumično lijevo/desno, razmak 1,2-3 s. Ide preko disanja (njegove ključeve glave unutar pogleda zamijeni). U `FILM_04_Bus_Stup.blend` (sada 8 s).
- **Datoteke:** `FILM_03_Ured_Racunalo.blend` (4 s, tri lika za tri stola, kamere sa strane) i `FILM_04_Bus_Stup.blend` (4 s, tri lika na stupovima, kamere 16:9 i 9:16).

**18. 12. 2026 - korak 6: prijelazi A05a/b (sjeda / ustaje) i A08a/b (vadi / sprema mobitel)**

- **A05a** `stani_pred(korijen, sjedalo, mjesto)` + `A05a_sjeda(korijen, sjedalo, mjesto, kadar)`: lik stoji leđima uz prednji rub sjedala. Korijen je već na točki sjedala, a cijela poza je pomaknuta naprijed u prostoru kostura, pa se korijen ne pomiče. Ključevi: stoji (0) → čučne, trup naprijed 24°, ruke naprijed (0,4) → sjedne na rub, stopala još na mjestu (0,72) → sjedi kao A04 (1,0).
- **A05b** `A05b_ustaje(korijen, kadar)`: obrnuto - stopala se prvo privuku (0,3), trup naprijed (0,62), uspravi se pred sjedalom (1,0).
- **A08a** `A08a_vadi_mobitel(korijen, kadar, ruka=R)`: ruka ode do džepa uz kuk (0,3), mobitel izraste iz šake (0,3-0,45), obje ruke ga dignu u A06 i glava se spusti (1,0). Prije vađenja mobitel ima mjerilo 0 (ne vidi se).
- **A08b** `A08b_spremi_mobitel(korijen, kadar, ruka=R)`: obrnuto - mobitel u ruku i do džepa (0,6), nestane (0,75), ruke uz tijelo, glava gore (1,0).
- Ruke za vrijeme sjedanja prate trup (`_ruke_uz_tijelo`), jer su IK ciljevi šaka na korijenu, a ne na trupu.
- **Proba** `proba_klupa.py` → `FILM_05_Park_Klupa.blend` (10 s, klupa u parku SC_07): stoje → sjednu → izvade mobitel → tipkaju → spreme → ustanu, likovi pomaknuti za 0,4 s. Doseg šaka i stopala na kadrovima stajanja, sjedenja i s mobitelom: najviše 0,5 cm.
- Klupa `KO_Klupa` ima samo **dva mjesta** (x ±0,4; odluka 18. 12.: likovi su široki). U `FILM_05_Park_Klupa.blend` sjede 107 i 104, a 100 stoji uz kraj klupe: gleda okolo (A19), stojeći izvadi mobitel, tipka jednom rukom i spremi ga.

### Korak 7 (19. 12.): A18 maše, A03 čeka

- `A18_mase(korijen, kadar, 1.2, ruka="R")` (A18): slobodna ruka se digne uz glavu, mahne tri puta, glava se nagne u stranu, izraz veseo. Ruka mora biti prazna.
- `A03_ceka(korijen, kadar, 3.0, ruka="L", ulica=točka)` (A03): zapešće ispred prsa i pogled na njega ("sat", bez sata - stilizirano), uzdah, pogled niz ulicu (okret glave do 40°, lice ostaje vidljivo). Izraz neutralan → pospan.
- Lik s mobitelom: `A01_disi` zvati po odsječcima (do `A08a_vadi_mobitel`, pa od njegova kraja) - disanje preko cijelog filmića nosi ključeve glave iz mirne poze i glava ne gleda u ekran (ispravak 19. 12., mali 107 u FILM_06).
- **Lik koji stoji uvijek na `AN.tlo(x, y)`** (zraka odozgo kroz sve mreže i instance, likovi se ne broje), nikad na ručno upisanu visinu: 19. 12. likovi u FILM_06 stajali su na kolniku 10 cm iznad tla. Provjera: `provjeri_glavu.py -- <lik> --tlo` (razmak stopala do tla u cm).
- `_Reakcija(..., mobitel=False)`: ista pomoćna klasa za reakcije praznih ruku.
- **Proba** `proba_stajaliste.py` → `FILM_06_Stajaliste_Ceka_Mase.blend` (10 s, SC_01): 100 dvaput čeka bus, 104 mahne pa čeka, 107 tipka, spremi mobitel i mahne. Doseg šaka i stopala najviše 0,1 cm. Lik za mjerilo iz SC_01 (104) proba zamijeni novim.

### Korak 8 (19. 12.): A09 pokazuje mobitel, A10 gleda u tuđi

- `A09_pokazi_mobitel(korijen, drugi, kadar, 1.5)` (A09): mobitel se okrene ekranom prema očima drugoga i pruži prema njemu (u dosegu), glava i oči prema drugome, izraz veseo. Vrati `(kraj, ekran u svijetu)` - ekran je točka za A10. Kratke ruke (107): okrenuti mobitel drži samo bliža ruka, druga ode u krilo.
- `A10_gledaj_tudji(korijen, tocka, kadar, 1.5, nagib=5, susjedi=[...])` (A10): nagne se prema tuđem ekranu i pogleda ga - iznenađen, pa smijeh. **Glave se ne smiju dotaknuti**: nagib trupa i okret glave biraju se tako da glava ostane izvan glava susjeda (kugla oko glave sa šeširom, provjereno kroz cijelu reakciju). Susjed na kauču odmah do pokazivača zato samo pogleda očima i malo glavom.
- **Proba** `proba_dva.py` → `FILM_07_Kauc_Pokazuje.blend` (8 s, SC_05): 104 pokaže mobitel 107, 107 i 100 pogledaju; zatim 107 pokaže svoj mobitel 104. Doseg šaka i stopala 0 cm.

### Korak 9 (19. 12.): A15 pije kavu

- `salica_pred(korijen, salica, ruka, stol=stol)`: šalica (instanca `UL_Salica`) na ploču stola ispred lika, drška prema ruci; visina ploče izmjerena s `tlo()`. Šalica je **1,8 x veća** od stvarne (kao mobitel: prava je uz velike glave likova nevidljiva).
- `A15_pije_kavu(korijen, salica, kadar, 2.5, ruka="R")` (A15): ruka uzme šalicu za dršku, digne je pod usta pa na usta nagnutu 38°, lik otpije (glava malo natrag, oči zatvorene), vrati šalicu na isto mjesto; izraz zadovoljan. Kratke ruke: šalica u pijenju ide bliže ramenu dok je ruka ne dosegne.
- Slobodne ruke za stolom: `_ruke_uz_tijelo(kor, naprijed=0.3)` (u krilu).
- Ispravak 19. 12. (Kresimir): **tanjurić ostaje na stolu** (kit: `UL_Salica` = `UL_SalicaBez` + `UL_Tanjuric`; `salica_pred` razdvoji instancu), **mali** sjedne naprijed s nogama spuštenim ispod stola (`noge="na_rubu"`), **debeli se odmakne zajedno sa stolicom** dok mu trbuh ne izađe iz ploče: `A04b_odmakni_od_stola(kor, stolica, stol, noge=...)` (provjera: nijedan vrh tijela bez ruku u ploči stola). Šalica stoji barem polumjer tanjurića + 1 cm od tijela; ako je predaleko za ruku, lik se pri uzimanju nagne naprijed (107: 25°, 100: 9°). Doseg šaka 0-1,3 cm.
- **Proba** `proba_kava.py` → `FILM_08_Terasa_Kava.blend` (7 s, SC_03, četvrtasti stol sprijeda): 107 i 100 sjede jedan nasuprot drugome i naizmjence piju. Doseg ruke sa šalicom 0-0,9 cm (100: 1,9 cm), slobodne ruke u krilu 1-2 cm.

### Korak 10 (19. 12.): A02 hoda

- `A02_hoda(korijen, put, kadar, korak=None, trajanje_koraka=0.32)` (A02): lik hoda po putu (točke u svijetu sa z = tlo). Tragovi stopala naizmjence D/L; stopalo na tlu stoji na svom tragu (**ne klizi: izmjereno 0 mm**) dok drugo zakorači po luku; korijen je između stopala i okreće se u smjer puta (i na zavoju); trup poskakuje i uvija se ±4°, ruke se njišu suprotno nogama; na kraju stopala jedno uz drugo. Korak 0,8 duljine noge (kratke noge -> brz ritam).
- **Ravnomjerno (ispravak 19. 12., Kresimir):** tijelo je prije bilo na sredini između stopala, pa je brzina u svakom koraku skakala od 0,2 do 0,95 m/s (107) i od 0,4 do 1,8 m/s (104) - hod u trzajima. Sada tijelo ide stalnom brzinom `brzina_hoda` (m/s, parametar pri pokretanju; zadano 0,8 za sve likove, npr. 1,2 za lika koji žuri), samo u prvom koraku ubrza i u zadnjem uspori. Stopalo na tlu i dalje ne klizi, drugo ga prestigne. Koraci su jednaki do kraja puta; mali lik radi više kraćih koraka. Izmjereno: 107 i 104 oba 0,80 m/s u svakom kadru.
- Put po tlu: `tlo(x, y, iznad=0.6)` - bez `iznad` tlo pod nadstrešnicom je njezin krov (104 je u prvoj probi hodao po krovu).
- **Proba** `proba_hod.py` → `FILM_09_Plocnik_Hod.blend` (11,5 s, SC_01): 107 prođe pločnikom slijeva nadesno, 104 dođe zdesna i skrene pod nadstrešnicu, 100 čeka bus (A03). Doseg šaka i stopala 0-0,4 cm.

### Korak 11 (19. 12.): A16, A19 i A08 u vlaku

- Kit VL dobio `VL_Stup` (okomiti sivi rukohvat od poda do stropa, prirubnice utonu u pod i strop; z-fight 0) s točkom `KT_Stup`. U SC_04 dva stupa u prostoru kod vrata (5,0 / -0,35 i 6,3 / 0,45), razmaknuti da se oba lika vide.
- **Proba** `proba_vlak.py` → `FILM_10_Vlak_Stup.blend` (8 s): 100 i 104 drže se za stup, njišu se u vožnji i pogledaju okolo (A16 + A19); 107 sjedi u prvom redu, izvadi mobitel, tipka, spremi ga i gleda kroz prozor (A08 + A07 + A19 sjedeći). Šaka ostaje na stupu (5-6 cm od osi = polumjer + kuglica), doseg 0-0,4 cm.

### Korak 12 (19. 12.): drugi set - A37 zaustavi se, A20 okreni se, A36 slegne ramenima

- `A37_zaustavi_se(korijen, kadar, 0.5)` (A37): poslije `A02_hoda` trup po inerciji ode naprijed 7° i malo dolje, ruke se zanjišu naprijed, trup se vrati 1,5° natrag i umiri.
- `A20_okreni_se(korijen, cilj, kadar, 0.6)` (A20): glava krene prva (do 40° ispred tijela), tijelo se okreće oko korijena, stopala se premjeste u dva koraka (prvo ono na strani okreta). Stopalo na tlu ne klizi (0 mm). Za kadar je zgodno okrenuti lika napola prema drugome i napola prema kameri (3/4).
- `A36_slegne_ramenima(korijen, kadar, 1.0)` (A36): trup gore, šake van, naprijed i gore ("ne znam"), glava nagnuta u stranu, izraz iznenađen. Ruke prazne.
- **Proba** `proba_drugi1.py` → `FILM_11_Plocnik_Okret.blend` (10 s, SC_01): 107 dođe, zaustavi se, okrene prema 100; 100 se okrene prema 107 i slegne ramenima, pa 107 slegne; 104 dođe zdesna, zaustavi se i okrene prema kameri. Doseg šaka i stopala najviše 2,5-3,1 cm (u slijeganju i koraku okreta).
- Ispravljen z-fighting u kitu vlaka (vrata u čelu: krilo, okvir, staklo i kvaka; klupčica i police uz stjenku): `provjeri_zfight.py` = 0 za sve VL_ modele.

### Korak 13 (19. 12.): drugi set - A26 odloži mobitel, A27 uzme mobitel, A28 tablet

- **Uređaj u ruci je općenit:** `A06_drzi_mobitel(..., uredjaj="EK_Tablet_Lezi")` = A28 tablet; `A07_tipkaj`, reakcije, A26/A27 rade s onim što lik drži (`korijen["uredjaj"]`, zadano mobitel). Stilizirana veličina u ruci: `UREDJAJI` (širina = 2,14 x polumjer kuglice šake za mobitel, 8 x za tablet).

- `A26_odlozi_mobitel(korijen, stol, kadar, 0.9, ruka)` (A26): druga ruka pusti, ruka spusti uređaj na ploču ispred ramena (u dosegu, ekranom gore, vrhom od lika, 2 mm iznad ploče - bez plohe u istoj ravnini), ruke u krilo, pogled na uređaj pa gore. Uređaj ostaje na stolu (lik se tada ne smije premjestiti).

- `A27_uzmi_mobitel(korijen, kadar, 0.9, ruka)` (A27): ruka do uređaja, digne ga, druga ga prihvati, završi u A06 (ili tabletu).

- Ispravak: vrh ploče stola (`_ploca_stola`) računa se iz samog stola, ne `tlo()` u sredini - hvatao je vazicu (tablet je lebdio 21 cm). FILM_08 provjeren nakon ispravka: iste brojke.

- **Proba** `proba_stol.py` → `FILM_12_Terasa_Stol.blend` (8 s, SC_03): 107 izvadi mobitel, tipka, odloži ga i opet uzme; 100 tipka po tabletu, odloži ga i opet uzme. Uređaji na ploči (2 mm iznad), doseg šaka 0,9 cm (107) i 2,8 cm (100 s tabletom).

- **Ispravak 19. 12. (Kresimir: tablet u trbuhu i u ploči stola, šake u stolu):** tablet 30 % manji (`UREDJAJI` 5,6). **Pravilo: uređaj u ruci i šake nikad u tijelu lika ni u ploči stola.** `A06_drzi_mobitel` pomiče uređaj naprijed i gore dok nije čist (tijelo bez ruku, ploča stola `korijen["stol"]` koji upiše `A04b_odmakni_od_stola`), a `popravi_sudare(korijen)` je **zadnji korak svake probe/filmića s uređajem za stolom**: kroz sve kadrove digne uređaj (šake koje ga drže idu s njim), šake izvuče iz tijela i iz ploče (iznad ili ispod nje; uređaj smije ležati na ploči). FILM_12: popravljeno 107 / 21 kadrova, ostao po 1 kadar s dodirom šake i tijela (bez razmaka).

- **Provjera sudara je opća (19. 12.):** `popravi_sudare(korijen, predmeti=[...])` radi s bilo kojim predmetom u ruci (mobitel, tablet, šalica; zadano uređaj lika), u svijetu. Glava se ne broji (šalica na usnama, šaka pod bradom), tijelo bez ruku da. Vraća `{kadrova, ostalo}` (ostalo = kadrovi u kojima šaka i dalje ulazi u tijelo). Treba nam za sve složenije interakcije - **svaka nova proba s predmetom ili stolom završava njome**. FILM_08 (kava): popravljeno 65 / 5 kadrova, ostalo 0, doseg šaka poslije popravka 1,4 / 2,7 cm. FILM_12: 107 / 17 kadrova, ostalo 0.

### 14. A22 gleda kroz prozor, A31 vuče kovčeg (19. 12.)

- **A22** `A22_gleda_kroz_prozor(korijen, kadar, trajanje, tocka=None)`: glava se okrene prema najbližem prozoru ispred lika (`KT_Pogled_*`, novo na `VL_Stjenka` - po jedan u sredini stakla) do 45°, oči gledaju 4 m iza stakla i svakih 0,7-1,6 s prate nešto vani, na kraju glava natrag. Bez `KT_Pogled` u sceni zadaj `tocka=` (aerodrom). Ispravak u `A174_gledaj`: cilj sa strane (90°) više ne baca glavu u krivi nagib.
- **A31** `A02_hoda(..., zauzeta="R")` (ta ruka se ne njiše) pa `A31_vuci_kofer(korijen, kofer, k0, k1, ruka)`: šaka drži ručku iza i sa strane bedra, kovčeg nagnut, kotačići u svakom kadru na tlu (zraka tla ne broji sam kovčeg - `tlo(..., bez=)`). Kovčeg se poveća/smanji da ga lik drži pod ~40° (104: 0,95, 107: 0,50 - stilizirano). Redoslijed: `A02_hoda` → `A31_vuci_kofer` → `popravi_sudare(predmeti=[])` → `A31_vuci_kofer(..., saka_postoji=True)` (kovčeg za popravljenom šakom). Novi kontakti `AE_KoferKotaci`: `KT_Hvat`, `KT_Kotaci`.
- `popravi_sudare`: šaka koju bi izvlačenje iz tijela odvelo izvan dosega ruke (npr. šaka u krilu na sjedalu) traži najbliži slobodan položaj unutar dosega (prema ramenu, gore, naprijed, u stranu).
- **Pazi:** `obj.copy()` dijeli animaciju s originalom - kopiji odmah `animation_data_clear()`. Put s kovčegom ne voditi uz red sjedala (kotači su se penjali na sjedala).
- **Proba** `proba_prozor.py` → `FILM_13_Vlak_Prozor.blend` (8 s, SC_04): 107 sjedi i gleda van, 100 tipka pa gleda van, 104 uz stup gleda van. Glava 40° / 28° / 45°, doseg 1,0 / 0,0 / 1,1 cm, sudari ostalo 0.
- **Proba** `proba_kofer.py` → `FILM_14_Aerodrom_Kofer.blend` (9 s, SC_08): 104 vuče kovčeg zdesna nalijevo, 107 slijeva nadesno i zastane (A37), 100 gleda kroz staklenu stijenu. Šaka-ručka najviše 0,9 / 3,0 cm, kotači-tlo 0,2 / 0,9 cm, doseg 3,3 / 1,9 cm, sudari ostalo 0.

### 15. A178 gesta odmjeravanja, EP01 Prečac kroz grmlje (19. 12., Video-Sprint V-01)

- **A178** `A178_odmjeri(korijen, cilj, kadar, trajanje=0.75, ruka=None, oko=None, drzi=False, brzina=1.0, kim=18.0, namig=False)`: ruka na strani cilja ide usporedno s linijom oči-cilj (šaka u visini pogleda) do 0,9 (najviše 0,95) duljine ruke, u stranu od linije pogleda (cilj gore: više u stranu, da šaka ne prekrije lice); glava 0,6 puta prema cilju (najviše 30°), oči u cilj; jedno oko zatvoreno od 32 do 70 % trajanja (obrva tog oka malo dolje); na kraju jedno kimanje (A57, 18°). `oko=None` bira oko bliže kameri **kad je glava već okrenuta prema cilju** (prije okreta biralo je oko koje se onda ne vidi). Ruka mora biti prazna, stanje se ne mijenja. `namig=True`: oko se otvara tek nakon geste uz osmijeh (ujedno F12). Provjereno na sva tri lika stojeći (V-00a, niže); sjedeći, s predmetom u ruci i `drzi=True` još nisu probani.
- **A13** `A13_razocaranje` radi i praznih ruku: tada šake idu malo naprijed s trupom (prije su padale 0,22 ruke ispod dosega - doseg 6,7 cm).
- `spremi_blend(ime, kamere, mapa=None)`: epizode Video-Sprinta spremaju u `A_Doku/AB_Art/Video-Out-blender/` (veze na kitove se preračunaju).
- **EP01** `ep01_precac_kroz_grmlje.py` (SC_07, 10 s): 104 hoda stazom oko zavoja (A02, A37, A20, F13 + F03), 100 odmjeri zavoj (A178), namigne (F12), okrene se (A20), uđe u grm (A02, skriven dok je u grmu), grm se trese (gromada po gromada), izađe, stane (A37), pogleda 104 (A174), F06, A13. Klizanje 0 / 0,22 mm po kadru, sudari ostalo 0, doseg do 3,7 cm samo na početku i kraju hoda (A02 - isto u FILM_11, nije od EP01).

### 16. A57 kimanje i A178 na tri građe, potpisi likova (19. 12., Video-Sprint V-00a)

- **A57** `A57_kimni(korijen, kadar, trajanje=0.4, puta=1, kut=22.0, brzina=1.0)`: glava brzo dolje (40 % kima), sporije natrag; `puta` kimova, `trajanje` po kimu. Ključevi samo na kosti glava, poza glave na početku i kraju ostaje (npr. pogled u drugog lika). Izmjereno 21,7-22,1° na 107, 100 i 104. **12° se sprijeda ne vidi** (glava je kugla): zadano 22°, u gesti A178 18°.
- **A178** na 107, 100 i 104, četiri cilja: ruka 0,86-0,92 duljine; glava naprijed 0°, gore 14-24°, dolje 20-29°, u stranu 30° (granica); zatvoreno oko uvijek ono prema kameri (0,69-1,0). Ispravci u V-00a: ruka usporedno s linijom oči-cilj (prije u visini prsa), cilj gore = šaka više u stranu (prije je kod 104 prekrila zatvoreno oko). **Cilj ravno prema kameri slabo se čita** (ruka se skrati u dubinu) - u epizodi cilj barem malo u stranu.
- **Namig lika 100:** (a) gesta pa zaseban namig - dvije radnje, oko se zatvori dvaput; (b) `A178_odmjeri(..., namig=True)` - oko se nakon geste otvara uz široki osmijeh, jedna radnja, 0,6 s kraće.
- **Potpisi na 360 × 640:** namig 100 vidi se krupno i u srednjem planu; spori treptaj 104 samo krupno (oči iza naočala) - pojačanje u probi: oko zatvoreno 8 sličica, obrve dolje, glava se nagne 6° i kimne 7°, pa zadovoljan izraz: čita se i u srednjem planu. **Lik 107 nema objekte ušiju** (`L3_107_uho_*`), pa `mrdni_usima` na njemu ne radi ništa.
- **Proba** `proba_geste.py` → `Video-Out-blender/PROBA_A57_A178_Geste.blend` (16 s, SC_05): doseg 0,4-0,5 cm, sudari ostalo 0, z-fight scene 0.

### 17. Treći set: A45, A179-A184 i potpis 104 (19. 12., Video-Sprint)

Probe: `proba_nove.py <šifra>` u SC_05 (sredina sobe prazna samo u probi), likovi 903 (mali, umjesto 107), 100 i 104. Rekviziti kojih još nema (pokretna traka, kovčeg s poklopcem, kuglica, koš) su u probi jednostavne zamjene - prave modele rade sprintovi epizoda. Svaka proba: `Video-Out-blender/PROBA_<šifra>_nove.blend`, slike `renderi/proba_<šifra>_*.png`, film `renderi/proba_<šifra>.mp4`. Za šake vrijedi novo pravilo: `_saka_na` IK cilj šake uvijek povuče na 0,97 duljine ruke od ramena (nema više „šaka ne doseže").

- **A45** `A45_skok_zamah(korijen, kadar, trajanje=0.9)` + `A45b_skok_doskok(korijen, kadar, trajanje=1.0, raskorak=1.0)`: zamah - koljena savijena (tijelo 16 % noge niže, nagib 20°), ruke natrag, pa naprijed i gore; kraj = vrh zamaha (rez). Doskok: korijen postavlja pozivatelj (rez, ključevi korijena konstantni), stopala u raskoraku (lijevo naprijed 0,26 noge), ruke raširene, amortizira i uspravi se koliko raskorak dopušta. Doseg do 2,4 cm (903, stopala u raskoraku pod A36).
- **A179** `A179_posegni(korijen, cilj, kadar, trajanje=1.6, ruka=None, ploca=None)` → (kraj, nedostaje cm): ruka 0,97 duljine, trup se nagne oko dna trupa (sjedi 22°, stoji 15°), šaka zatreperi (tri titraja), ruka klone na ploču (`ploca` = visina ploče) i ostane. Proba za stolom (`KU_Stol`, `KU_Stolica`): nedostaje 13-15 cm (V-02 traži barem 8), doseg 0, sudari ostalo 0. Lik mora sjediti s `_ruke_uz_tijelo` nakon `A04_sjedni`.
- **A180** `A180_pusti_stup(korijen, kadar, trajanje=1.5, smjer=None, kut=7.0, korak=0.35)`: nakon `A16_drzi_stup`; ruka pusti, tijelo se zaljulja (kut oko stopala, smjer = od stupa ili zadani), stopalo na toj strani pola koraka (dignuto, ne klizi), obje ruke ispružene u stranu za ravnotežu (od ramena, ne od stupa), ruka točno natrag na stup. Doseg do 1,4 cm.
- **A181** `A181_nagni_se_u_stranu(korijen, kadar, strana="L", kut=16.0, trajanje=0.7, do=None, glava=6.0, cilj=None)`: oko dna trupa, glava još 6°, ruke s trupom, poza do `do`. Oči se pomaknu 16-24 cm u stranu, crta očiju nagnuta 22°. Prodor trupa u fotelju 2,1-3,2 cm, a već sjedeći (prije nagiba) 2,1-2,5 cm - nagib dodaje najviše 1,1 cm.
- **A182** `A182_baci(korijen, predmet, cilj, kadar, trajanje=0.8, ruka="R", zamah=True, odskok=0.3, kotrljanje=0.35)` → (otpuštanje, pad, kraj): zamah podlaktice; predmet leti po paraboli s najmanjom brzinom koja pogađa cilj, šaka zadnja dva kadra prije otpuštanja ide brzinom predmeta (nema skoka), odskok i kotrljanje sa zakretom. `zamah=False`: šaka se digne 4 % ruke, predmet padne okomito. `A182b_u_saci(korijen, predmet, k0, k1, ruka)`: predmet u šaci po kadrovima. Gravitacija 9,81 × MJ.
- **A183** `A183_hoda_na_traci(korijen, kadar, trajanje, traka, smjer, brzina=1.0)` i `A183b_pomakni_s_trakom(korijen, k0, k1, brzina, smjer)`: hod A02 po ravnom putu, pa cijeli lik putuje s trakom. Oslonjeno stopalo prema traci: **0,0 mm po kadru** (sva tri lika). Lik se tijekom hoda pomakne 14-25 cm u svijetu (prvi i zadnji korak ubrzavaju i usporavaju) - za „stoji uz isti stup" dovoljno; „pokuša ubrzati" = drugi poziv s brzina=1,5. Stajanje na traci = `A183b_pomakni_s_trakom` preko A01.
- **A184** `A184_pritisni_poklopac(korijen, poklopac, kadar, trajanje=1.1)` + `A184b_odskoci_poklopac(korijen, poklopac, kadar, kut=None, trajanje=0.8)`: poklopac = objekt s ishodištem u šarki (zakret oko lokalne x, 0 = zatvoreno). Šake na 82 % dubine poklopca prema prednjem rubu, trup se nagne najmanje koliko treba (100: 22°, 104: 9°, 903: 26°), poklopac i podlaktice se spuštaju zajedno: kontakt šaka-poklopac **0,0 cm** kroz cijeli pritisak. Ruke → `poklopac`; odskok: podlaktice odlete s poklopcem 2 kadra, trup se trgne 7° unatrag, ruke prazne. **903 ne doseže prednji rub poklopca otvorenog 50°** (kratke ruke, okrugao trbuh) - za njega otvoren najviše 30°.

### 18. Kutije i penjanje (20. 12., EP14 Gost za šankom)

- **A147 / A146 / A148** sada i kao funkcije u `animacije.py`: `A147_podigni_predmet(korijen, predmet, kadar, trajanje=1.1)` (sagne se 35°, šake sa strana predmeta, digne pred trbuh), `A146_nosi_predmet(korijen, predmet, f0, f1)` (poziva se nakon hoda/okreta, hod s `njihanje_ruku=0`), `A148_spusti_predmet(korijen, predmet, cilj, kadar, trajanje=1.1)` (cilj = sredina dna: tlo ili vrh druge kutije; predmet po luku, ruke na njemu). Predmet ima ishodište u sredini dna.
- **20. 12. (EP14, Kresimir):** `A146_nosi_predmet` - predmet 4 cm ispred trbuha, okreće se s likom, šake 5 cm izvan bočnih ploha uz stražnji rub; dok hoda trup se lagano gega (nagib u stranu ±2,5°, uvijanje ±2°, val na dva koraka, jačina po brzini) i predmet s njim (±1 cm, ±2°). `A20_okreni_se(..., smjer=None)` - `smjer=+1` ulijevo / `-1` udesno: s predmetom u rukama okret od prepreke (pult), ne kroz nju. `A185`/`A186`: stopalo se prvo digne iznad ruba (5-6 cm), stopalo na plohi drži se na svakoj sličici (`_stopala_po_kadrima` u alati.py). `A187`: kut stopala iz visine (vrh prstiju ostaje na plohi).
- **20. 12.:** `A148_spusti_predmet(..., zakret=None)` - predmet se dok ga spušta zakrene u zadani položaj (najbliži za 180°): lik ga smije spustiti stojeći postrance.
- **A185** `A185_penji_se_na(korijen, vrh, kadar, trajanje=1.6)`: licem prema kutiji; desna noga na rub, ruke na vrh, trup 30° naprijed, odgurne se, lijeva dođe uz desnu, uspravi se. Stopala postavljena u svijetu (ne klize). Dvije složene kutije (EP14) = A185 dvaput: druga na prednju polovicu prve, stražnja polovica je stepenica.
- **A186** `A186_sidji_s(korijen, dolje, kadar, trajanje=1.3)`: unatrag, licem naprijed; desna natrag i dolje, korijen se spusti, lijeva uz nju.
- **A187** `A187_propni_se(korijen, kadar, trajanje=0.4, do=None, udio=0.17)`: korijen gore za udio duljine noge (903: 5 cm), stopala nagnuta 28°, drži do `do`, pa se spusti.
- Pregledi: `Video-Animacije-pregledi/A185_…`, `A186_…`, `A187_…` (lik 903).
- **20. 12. (EP14, Kresimir): lik uvijek ide najkraćim putem, a pokret se prilagodi mjestu i smjeru u kojem se zatekne.**
  - **A197** `A197_penji_se_s_okretom(korijen, vrh, kadar, gleda=None, trajanje=1.8, nagib=30)`: lik stoji uz kutiju licem ili bokom i popne se, a usput se okrene prema smjeru `gleda` (na vrhu nema zasebnog okreta). Prva ide noga čije je završno mjesto bliže i staje odmah na svoje mjesto; pomak u stranu ide prije pomaka naprijed (tijelo ne zahvati višu kutiju uz vrh); `nagib` manji kad je ispred viša prepreka. Bez `gleda` = A185 s bilo koje strane.
  - **A198** `A198_sidji_s_okretom(korijen, dolje, kadar, gleda=None, trajanje=1.4)`: silazak na bilo koju stranu (u stranu, naprijed, natrag), usput se okrene prema `gleda` - dolje već stoji licem kamo dalje ide. Prva ide noga na strani silaska.
  - **A199** `A199_stavi_na_glavu(korijen, predmet, kadar, trajanje=2.0, spust=None, nagib_glave=28)` (20. 12., EP20): lik uz stol nagne se, uhvati kapu objema šakama za rub, digne je pred lice i iznad glave, glavu nagne naprijed i navuče kapu odozgo (kratke ruke i velika glava: glava ide u kapu), pusti je i uspravi glavu. Od spuštanja kapa ide s glavom (Child Of na `glava`). `spust` = dno kape ispod tjemena (velika kapa preko očiju). Vrati (kraj, kadar kad je kapa na glavi).
  - **A200** `A200_baci_na_glavu(korijen, predmet, kadar, trajanje=1.7, spust=None, hvat=None, visina_leta=0.3)` (20. 12., EP20): za lika kratkih ruku i velike glave (107: ruka 0,23 m, tjeme 0,37 m iznad ramena) koji kapu ne može držati iznad glave. Uhvati je sa strana krune (`hvat`), digne pred prsa (ispred lica), zamahne rukama gore i pusti; kapa leti lukom iznad tjemena i padne okomito na glavu, glava prati let. Od pada kapa ide s glavom.
- **20. 12. (EP24 Karta na podu, Kresimir):**
  - **A173** `A173_trci(korijen, put, kadar, brzina=1.0, brzina_trka=2.0, korak=None, zauzeta=None, njihanje_ruku=1.0)`: trčanje - A02 s duljim korakom (1,3 noge), većom brzinom, trupom 12° naprijed, stopalom visoko u zamahu, većim poskokom i savijenim rukama koje jače mašu. Nosi li predmet: `njihanje_ruku=0` pa A146. A02 je za to dobio parametre `nagib, dizanje, poskok, mah, ruke_gore` (zadano = dosadašnji hod).
  - **A201** `A201_pritisni_dugme(korijen, tocka, kadar, trajanje=0.9, ruka="R", dubina=0.03, drzi=0.3)`: lik pritisne veliko dugme jednom rukom - šaka na vrh, trup se nagne koliko treba, šaka se spusti za `dubina`, drži, pusti, uspravi se. Dugme ključa skripta. Vrati (kadar pritiska, završni kadar).
  - A148 dobio `simetrican=True`: `False` = maketa vozila se zakrene točno u zadani smjer (ne najbliži za 180°).
- **20. 12. (priče 25-33, Gemini krug 2):**
  - **A176** `A176_padne(korijen, kadar, trajanje=0.5, lezi=0.7, ustaje=0.9, nagib=60)`: lik padne naprijed na koljena i ruke (trup se spusti i nagne, šake na tlo pred njim), ostane `lezi` s, pa se uspravi (`ustaje=0`: ostane dolje). Stopala ostaju na tlu.
  - **A177** `A177_gura_veliki_predmet(korijen, tocka, kadar, trajanje=1.5, pomak=None, napor=1.0, sirina=0.16)`: guranje objema rukama (vrata, kolica): šake na `tocka`, trup nagnut (25° + napor), šake i trup titraju od napora. `pomak` (vektor svijeta): lik se za toliko pomakne dok gura; predmet pomiče skripta.
  - **A202** `A202_gurne_rukom(korijen, tocka, kadar, trajanje=0.8, ruka="R", dubina=0.06, drzi=0.15)`: jednom rukom gurne ili pritisne predmet vodoravno (prekidač, vrata, kofer, vrata hladnjaka, zaslon mobitela granom); stoji ili sjedi. Negativna `dubina` = povuče. Vrati (kadar dodira, završni kadar).
  - **A203** `A203_ruke_na_usta`, **A204** `A204_ruke_na_glavu`, **A205** `A205_pokrije_oci` (sve `korijen, kadar, trajanje=1.4, drzi=None`): obje šake pred usta / na tjeme / pred oči, trup i glava prate, drži, ruke dolje (zajednički pomoćnik `_sake_kod_glave`).
  - **A206** `A206_trzne_se(korijen, kadar, trajanje=0.7, uzmak=0.25, smjer=None)`: trzaj šoka - korak unatrag (`uzmak` × noga, 0 = na mjestu, i sjedeći), trup se zabaci, šake pred prsa.
  - **A207** `A207_potapsa(korijen, tocka, kadar, puta=2, trajanje=1.0, ruka="R", visina=0.07)`: dlanom tapše ili lupka po predmetu (kofer, televizor). Vrati (kadar zadnjeg dodira, kraj).
  - **A208** `A208_popravi_kapu(korijen, kadar, trajanje=1.0, kapa=None)`: obje šake na obod kape, namjesti je; nakrivljenoj kapi vrati zakret `kapa["rot0"]` (ili nulu).
  - **A209** `A209_poskakuje(korijen, kadar, puta=3, visina=0.18, skok=0.45, ruke="gore", mlatara=True)`: uzaludni poskoci na mjestu, ruke iznad glave (mlatara lijevo-desno) ili uz tijelo (`ruke="prazno"`).
  - **A210** `A210_rasiri_se(korijen, kadar, trajanje=0.8)`: lik koji sjedi raširi ruke po naslonu i zavali se (kauč). Ostaje tako do sljedeće animacije.
  - **A211** `A211_klikne(korijen, predmet, cilj, kadar, trajanje=0.7, ruka="R")`: ispruži ruku s daljinskim prema `cilj` i klikne; predmet ide sa šakom (A182b). Vrati (kadar klika, kraj).
  - **A212** `A212_visi_na_rucki(korijen, rucka, k0, k1, ispod=0.08, iza=0.55, skok=0.3)`: visi na ručki koja se kreće (prazni cilj na ručki kolica): šake na ručki svaki kadar, tijelo iza i ispod, noge u zraku savijene unatrag. 21. 12.: prvih `skok` sekundi lik od svog mjesta doskoči na ručku (prije teleport do 0,6 m).
  - **A213** `A213_premjesti_rukom(korijen, predmet, cilj, kadar, trajanje=1.6, ruka="R", hvat=0.0, podigni=0.12, bok=(0,0,0))`: stoji ili sjedi (sjedeći ostaje na sjedalu, EP43; `bok` = pomak hvata u stranu), jednom rukom uhvati predmet na stolu za vrh (`hvat` iznad ishodišta), prenese ga lukom (`podigni`) i spusti ishodištem u `cilj` (stakleno zvono preko kroasana). Vrati (kadar hvata, kadar puštanja, kraj).
  - **A214** `A214_izvuci_stolicu(korijen, stolica, stol, kadar, trajanje=0.8, ruka=None, zazor=0.06, dodatno=0.0)` (21. 12., EP26): lik stoji iza stolice koja je pod stolom (malo sa strane) i jednom rukom je za vrh naslona izvuče od stola toliko da lik pred sjedalom trbuhom bude izvan ploče (isti račun kao A190). Ruka bliža naslonu, trup se nagne koliko treba. Zatim lik obiđe do sjedala, okrene se, `korijen_na_sjedalo`, A05a, A191 (`EA.sjedni(..., stol=STOL, preko=...)`). Vrati (kadar kad je stolica izvučena, kraj); `korijen["izvukao"]` = pomak.
  - **A215** `A215_mase_rukama(korijen, kadar, trajanje=2.4, mahova=2, visina=0.85, sirina=0.12, propni=False, udio=0.15)` (21. 12., EP25): obje ruke se zajedno njišu lijevo-desno; `visina` 0,85 = iznad glave (sretan, mali u EP25 uz `propni=True` - digne se na prste kao da gleda kraj), 0,35 = pred prsima (srednji nervozno mrda rukama dok padaju koferi). Vrati završni kadar.
  - **A12** i **A14** od 20. 12. rade i praznih ruku (prije su tražile mobitel).
- **Potpis 104** `A189_spori_treptaj(korijen, kadar)`: pojačani spori treptaj iz V-00a kao funkcija (30 sličica).
- **Uočeno usput (A02):** hod ima doseg stopala do 3,7 cm **u svakom koraku**, ne samo na početku i kraju (isto u EP01 i FILM_11) - stopalo u raskoraku ne dosegne tlo jer tijelo ostaje na punoj visini. Nije ispravljeno.
- **Uočeno na slikama (19. 12.):** uši lika 903 u srednjem planu 9:16 jedva se vide - skriva ih bob frizura ispod kape (kod ponovne izrade lika uši izvući van). Vrpca pregače 903 vidi se kroz rukave (model, ne animacija). Kamera SPRIJEDA u probi A183 je preniska i reže glave (samo proba).

### 18. Četiri dodatka postojećim animacijama (19. 12., Video-Sprint)

Proba `proba_dodaci.py <TRZAJ|STOLICA|RUBNIK|MAH>` u SC_05 na 903, 100 i 104; `Video-Out-blender/PROBA_<P>_dodaci.blend`, slike i film `renderi/proba_<p>*`. Rađeno na kopiji u radnoj mapi (zadnji argument probe = radna mapa s kopijom `animacije.py`), pa prebačeno.

- **Trzaj (A16/A01, V-02)** `A188_trzaj(korijen, kadar, smjer="naprijed", jacina=1.0, trajanje=0.9)`: preko postojećih ključeva (`A01_disi` s njihanjem ostaje prije i poslije): trup se trgne oko kukova (9° × jacina; „natrag" u naslon samo 45 %), prebaci se natrag i umiri, glava kasni 0,07 s i ode još 6° (bič). Šake ostaju (krilo, stup). Oči: naprijed 12 cm (100 sjedi) i 14 cm (104 uz stup), natrag u naslon 5 cm (903). Doseg do 0,8 cm. Jače njihanje vozila nije novo: `A01_disi(njihanje=2.0)`.
- **Stolica klizne (A05b, V-04)** `A05b_ustaje(..., odgurni=0.25)`: sjedalo (samostalna instanca) klizne unatrag od lika od 28 % ustajanja i dokliže 0,35 s nakon. **Ispravak za visoko sjedalo** (uredska stolica): stopala sada ne dosežu pod već u 30 % (bilo do 28 cm doseg) - noge još vise dok se trup pomiče na rub, a u čučnju se trup spusti dok stopala ne dohvate pod. Doseg 0,7 cm. Na niskim sjedalima ništa se ne mijenja.
- **Rubnik (A02, V-11)** `A02_hoda(..., po_tlu=True)`: visina svakog traga iz `tlo()`. Trag nikad ne stane na rub (cipela je kod svih likova 23 cm: 15 cm ispred gležnja, 8 iza; +1 cm zazora) - korak se bira što bliže normalnom, a preko ruba je dulji (mali lik iskorači i dvostrukim korakom). Gore: stopalo se prvo digne pa iskorači; dolje: iskorači pa se spusti. Korijen uz niže stopalo + 20 % razlike, a kukovi se spuste kad tijelo odmakne od zadnjeg stopala (60 %). Rubnik 0,15 jedinica modela (0,103 m): prodor cipele u rubnik najviše 0,5 cm, doseg 3,7-5,0 cm (obični hod 2,4-3,7).
- **Jedan mali mah (A18, V-23)** `A18_mase(..., broj=1, mah=0.6, intenzitet=0.75, trajanje=0.8)`: `broj` = koliko mahova, `mah` = širina; `broj=3` je isto kao dosad.

### 19. Prijelazi sjedalo - hod, A03 sjedeći, A05a s visokog sjedala (19. 12., Video-Sprint V-05)

- **A03 lakat (19. 12., nova trojka 127 - 100 - 107):** novi likovi imaju razmaknutija ramena, pa je podlaktica pri pogledu na sat ulazila u trup (107: 7,8 cm, 127: 5,5 cm). `A03_ceka` sada mjeri `_prodor_ruke` (podlaktica u mrežu trupa) od podizanja do spuštanja ruke i dok je veći od `LAKAT_PRODOR` (2,2 cm; u mirovanju uz bok ~1,6) pomiče zapešće malo van i naprijed. Sada 107: 1,0 cm, 127: 1,8 cm.
- **A03 `A03_ceka` sjedeći** radi bez izmjena (EP05: lik za stolom, lijevom rukom; šalica uz desnu).
- **`korijen_pod_noge(korijen, kadar)`**: nakon `A05b_ustaje` korijen je još na sjedalu, a poza pomaknuta naprijed (`stani_pred`). Na kadru korijen prijeđe pod stopala, poza se vrati - lik se ne pomakne; zatim `A20_okreni_se` i `A02_hoda`. Okret prije hoda raditi **točno u smjeru prvog koraka**, inače hod na prvoj sličici zakrene lika (EP05: 22° skok).
- **`tocka_pred(korijen, sjedalo)`** → (točka, kut): gdje lik mora dohodati i kamo gledati da bi sjeo. **`korijen_na_sjedalo(korijen, sjedalo, kadar)`**: korijen prijeđe na sjedalo, poza naprijed - pa `A05a_sjeda`.
- **`A05a_sjeda` s visokog sjedala**: ako na rubu stopala ne dosežu pod (mali lik na stolici kafića), noge već vise; u čučnju se trup spusti dok stopala ne dohvate pod (bilo 24,5 cm dosega, sada 2,5).
- **Za stolom (Kresimir 19. 12.): lik nikad ne ustaje ni ne sjeda u stol.** Prije `A05b_ustaje`: **`A190_odmakni_se_od_stola(korijen, stol, kadar, trajanje=0.6, dodatno=0)`** - sjedeći lik i stolica zajedno, u dva odguravanja nogama, toliko da trbuh lika koji stoji pred sjedalom bude izvan ploče (+ `dodatno`, mjesto za sljedećeg lika koji se pri sjedanju nagne). Poslije `A05a_sjeda`: **`A191_primakni_se_stolu(korijen, stol, kadar)`** - isti pokret prema stolu dok tijelo ne bi dirnulo ploču (noge pod pločom smiju). Provjera `_dira_stol` (tijelo bez ruku u ploči). `A05b_ustaje(odgurni=)` ostaje samo za stolicu bez stola.

- **Emocije s tijelom (20. 12., Kresimir: u starim filmićima za oglas emocije su imale i izraz lica i pokret tijela, to ostaje):** `A192_razmislja_tijelo`, `A193_veseo_tijelo`, `A194_razocaran_tijelo`, `A195_odusevljen_tijelo`, `A196_rezigniran_tijelo` (korijen, kadar, trajanje, stupanj="slab"|"srednji"|"jak", cilj=None). Pokret tijela je stara animacija (A11, A12, A13, A14, A36; intenzitet 0,6 / 1,0 / 1,3 po stupnju), lice je iz `kompleti/emocije.json`. Isto daje prekidač `emocije.emocija(..., tijelo=True)`; veza emocija → animacija je u `emocije.json` pod "tijelo". U tablicu su dodane emocije `razmislja` (nesimetrične obrve, novi parametar `obrve_asimetrija`) i `zadovoljan`; slab stupanj = točno stari izraz iz filmića.

## 8. Datoteke (svaka proba i filmić sprema svoj .blend)

**Modeli su povezani, ne kopirani** (19. 12.): svaki kit je u `kompleti/kitovi/<KIT>.blend` (PR, KO, UL, IN, AE, BU, DB, EK, KU, KH, PK, UR, VL; s točkama kontakta), a scene, filmići i probe ga povezuju (Link). **Ispravak modela = `bash gradi_kit.sh UL_Kit`** (oko 5 s po kitu) - svaka scena i filmić vidi ispravak čim se otvori (otvorenu: File > Revert); scene i filmove ne treba obnavljati. `kitovi.py` gradi kit (`-- gradi <KIT>`) i u otvorenoj datoteci zamijeni lokalne kopije kitova povezanima (`-- povezi`); `run_scena.py` to radi sam nakon gradnje scene. `obnovi_sve.sh` samo kad se mijenja raspored scene ili proba.

**Filmići za oglas u Video-Oglas (20. 12., Kresimir):** FILM_01-14 i PROBA_A04_* sada su samo čiste scene `A_Doku/AB_Art/Video-Oglas/<ime>_clean.blend` (16 datoteka). Složi ih `bash kompleti/oglas_clean.sh proba_x.py ...` (`kompleti/oglas_clean.py`): skripta filmića se pokrene s trojkom (104 → 127, 903 → 107, 100 ostaje), statist osnovne scene SC_xx ide van, pa isti postupak kao `clean_epizoda.py` (likovi + aktivni predmeti u svojim bojama, ostalo bijelo, bijela ploha pod najnižim predmetom, jedna kamera bez rezova, lica, obrve). Skripte `proba_*.py` zovu animacije imenima sa šifrom (stare kopije u `kompleti/Arhiva/skripte_prije_sifri/`); stari FILM/PROBA .blend u `kompleti/Arhiva/oglas_filmovi/`, međukorak u boji u `Video-Oglas/Arhiva/`.

Pravilo od 18. 12. 2026: svaka skripta probe ili filma prije rendera zove `animacije.spremi_blend(ime, kamere)`.
Način `spremi` napravi samo datoteku, bez rendera. Sve skripte su u `kompleti/`.

| Skripta (`kompleti/`) | Pokreće se na              | .blend (`kompleti/`)                 | Sadržaj                                                                 |
| --------------------- | -------------------------- | ------------------------------------ | ----------------------------------------------------------------------- |
| `proba_animacije.py`  | SC_05_Living_Room.blend    | `PROBA_A04_A06_Kauc.blend`           | tri građe sjede na kauču i drže mobitel (poza), 6 kamera                |
| `proba_stolica.py`    | SC_10_Office.blend         | `PROBA_A04_Stolica_Ured.blend`       | uredske stolice: 107 na rubu, 104 savijena koljena                      |
| `proba_film.py`       | SC_05_Living_Room.blend    | `FILM_01_Kauc_Tipkanje.blend`        | 5 s disanja i tipkanja (L, R, 2), kamere 16:9 i 9:16 preko ramena       |
| `proba_reakcije.py`   | SC_05_Living_Room.blend    | `FILM_02_Kauc_Reakcije.blend`        | 8 s: tipkanje, razmišljanje, veselje, razočaranje, pobjeda; 16:9 i 9:16 |
| `mjere_likova.py`     | -                          | -                                    | ispis mjera svih likova (građa, noga, ruka, visina)                     |
| `provjeri_video.py`   | -                          | -                                    | veličina i broj kadrova MP4 filmića u `renderi/`                        |
| `proba_racunalo.py`   | SC_10_Office.blend         | `FILM_03_Ured_Racunalo.blend`        | A17: 4 s tipkanja na računalu, tri lika za tri stola                    |
| `proba_stup.py`       | SC_02_Bus_Interior.blend   | `FILM_04_Bus_Stup.blend`             | A16: 4 s stajanja uz stup s njihanjem, 16:9 i 9:16                      |
| `proba_klupa.py`      | SC_07_Park.blend           | `FILM_05_Park_Klupa.blend`           | A05a/b + A08a/b: 10 s, sjednu, izvade mobitel, tipkaju, spreme, ustanu  |
| `proba_stajaliste.py` | SC_01_City_Bus_Stop.blend  | `FILM_06_Stajaliste_Ceka_Mase.blend` | A03 + A18: 10 s, čekaju bus, mašu                                       |
| `proba_dva.py`        | SC_05_Living_Room.blend    | `FILM_07_Kauc_Pokazuje.blend`        | A09 + A10: 8 s, pokazuju mobitel, gledaju u tuđi                        |
| `proba_kava.py`       | SC_03_Cafe_Terrace.blend   | `FILM_08_Terasa_Kava.blend`          | A15: 7 s, dva lika piju kavu                                            |
| `proba_hod.py`        | SC_01_City_Bus_Stop.blend  | `FILM_09_Plocnik_Hod.blend`          | A02: 11,5 s, dva lika hodaju pločnikom                                  |
| `proba_vlak.py`       | SC_04_Train_Interior.blend | `FILM_10_Vlak_Stup.blend`            | A16/A19/A08 u vlaku: 8 s                                                |
| `proba_drugi1.py`     | SC_01_City_Bus_Stop.blend  | `FILM_11_Plocnik_Okret.blend`        | A37/A20/A36: 10 s                                                       |
| `proba_stol.py`       | SC_03_Cafe_Terrace.blend   | `FILM_12_Terasa_Stol.blend`          | A26/A27/A28: 8 s                                                        |
| `proba_prozor.py`     | SC_04_Train_Interior.blend | `FILM_13_Vlak_Prozor.blend`          | A22: 8 s                                                                |
| `proba_kofer.py`      | SC_08_Airport.blend        | `FILM_14_Aerodrom_Kofer.blend`       | A31 + A22 + A37: 9 s                                                    |
| `proba_dodaci.py`     | SC_05_Living_Room.blend    | `Video-Out-blender/PROBA_<P>_dodaci.blend` | trzaj, stolica klizne, rubnik, jedan mah (903, 100, 104) |
| `proba_nove.py`       | SC_05_Living_Room.blend    | `Video-Out-blender/PROBA_<šifra>_nove.blend` | A45, A179-A184, potpisi (903, 100, 104); slike i film po šifri |
| `proba_doseg_detalji.py` | bilo koja .blend s likovima | - | najgori kadrovi dosega po kosti (šaka, stopalo) |
| `mjere_likova_usi.py` | - | - | svi likovi Pawn3: građa, visina, ruka, uši, kapa, naočale |
| `proba_geste.py`      | SC_05_Living_Room.blend    | `Video-Out-blender/PROBA_A57_A178_Geste.blend` | V-00a: A57, A178 (4 cilja, 3 lika), namig a/b, potpisi 1080 i 360 px |
| `proba_geste_traka.py` | PROBA_A57_A178_Geste.blend | - | vodoravna traka s likovima u punoj rezoluciji (šake, lica) |
| `ep05_petlja_na_terasi.py` | SC_03_Cafe_Terrace.blend | `Video-Out-blender/EP05_Terasa_Petlja.blend` | EP05 (V-05): A03 sjedeći, odmak od stola + A05b, A20, A02, A37, A174, A175, A05a + primak stolu; petlja 001 = 240; 10 s 9:16 |
| `ep01_precac_kroz_grmlje.py` | SC_07_Park.blend    | `Video-Out-blender/EP01_Park_Precac.blend` | EP01 (V-01): A178 + A02/A37/A20/A174/A13, grm se trese; 10 s 9:16 |
| `ep01_mjeri.py`, `ep01_grm_mjere.py` | SC_07_Park.blend / kitovi/PR_Kit.blend | - | mjere oko ulazne staze SC_07; mjere modela PR_Grm_Veliki |
| `ep01_provjera_dosega.py`, `ep01_doseg_saka.py` | bilo koji film / EP01 | -                                    | doseg šaka i stopala po kadrovima (kadrovi iznad 1 cm)                  |
| `ep01_lice_krupno.py` | EP01_Park_Precac.blend     | -                                    | krupni isječak lica u punoj rezoluciji (oko, izraz)                     |
| `ep01_pregled_slika.py` | -                        | -                                    | više probnih slika u jednu (pregled)                                    |
| `obnovi_sve.sh`       | -                          | sve SC_*.blend i probe               | obnova svih scena i filmova bez rendera (nakon izmjene kita)            |
| `provjeri_kuce.py`    | bilo koja scena            | -                                    | preklapaju li se susjedne kuće (z-fighting pročelja)                    |
| `proba_biljka.py`     | SC_05_Living_Room.blend    | -                                    | biljka DB_Biljka_Mala izbliza (tegla, grančice)                         |
| `provjeri_gpu.py`     | bilo koja scena            | -                                    | engine, uzorci i GPU na kojem EEVEE crta                                |

Pokretanje, npr.: `blender -b SC_05_Living_Room.blend --python proba_reakcije.py -- spremi` (ili `slike` / `film`).
Kamere spremljene datoteke zapisane su u svojstvu scene `kadrovi`. Slike ekrana su vezane relativno (`//../ekrani/`).

Render (18. 12. 2026): EEVEE na RTX 5070 (provjera: `kompleti/provjeri_gpu.py`). Probne skripte (`proba_*.py`) i njihove `.blend` datoteke imaju 16 uzoraka po slici. Scene SC_01-SC_10 i završni filmići ostaju na 64 - prije završnog rendera u spremljenoj probi vratiti Render › Sampling › Render na 64.

# Pawn3 – Master katalog animacija i interakcija

**Verzija:** 1.1 – 19.12.2026. (usklađene šifre)  
**Projekti:** Artisan Kingdom & Wie weit?  
**Produkcija:** Blender / Python / vlastiti Pawn3 kostur

## 0. Pravilo šifri (usklađeno 19. 12. 2026.)

- **Jedna šifra = jedna animacija, zauvijek.** Šifra se ne mijenja i ne dodjeljuje drugoj animaciji, ni kad se animacija odbaci.
- Mjerodavne su šifre iz koda i radnog kataloga (gornji dio ove datoteke). Ovaj popis je s njima usklađen.
- Par prijelaza koji ide zajedno dijeli broj i dobiva slovo: A05a sjeda / A05b ustaje, A08a vadi / A08b sprema mobitel.
- Nova animacija dobiva **prvu slobodnu šifru na kraju** (sljedeća je **A221**), bez obzira na paket. Paket je tema, ne raspon brojeva.
- **Svaki pokret koji koristimo mora imati šifru**, i pokreti lica koji se koriste kao radnja (npr. A174 pogled u točku, A175 mrdanje ušima). Pomoćne funkcije bez vlastitog pokreta nemaju šifru (alati.py).
- **ŠIFRA U IMENU FUNKCIJE (Kresimir, 20. 12. 2026.) - jedna šifra = jedna funkcija, 1:1 Blender i Unity.**
  - Svaka animacija je jedna funkcija u `kompleti/animacije.py`. Ime počinje šifrom, a iznad je dekorator: `@sifra("A185")` i `def A185_penji_se_na(...)`. Dekorator odbije ime bez šifre i šifru koja već postoji.
  - Ista šifra je ključ i u Unityju (LKU): `A185_PenjiSeNa` u C#. Što nema šifru, nema dvojnika.
  - Dijelovi iste animacije dobivaju slovo: A04 sjedi / A04b odmakni od stola (pri sjedanju), A17 tipka / A17b sjedne za računalo, A45 zamah / A45b doskok, A182 baci / A182b predmet u šaci, A183 hod po traci / A183b stoji na traci, A184 pritisne / A184b poklopac odskoči.
  - Pomoćno bez vlastitog pokreta (mjere, tlo, kosti, ključevi, spremanje, provjere, prijenos korijena kod sjedanja) je u `kompleti/alati.py`, bez šifre. Alati ne zovu animacije.
  - Nove skripte zovu samo imena sa šifrom (`AN.A02_hoda(...)`). Stara imena na dnu `animacije.py` su zamjenska samo za Arhivu.
  - Kombinacija (npr. dvije kutije = A185 dvaput) nije nova šifra. Nova šifra samo za novi pokret, i odmah s funkcijom.
  - Provjera: `blender -b --factory-startup --python kompleti/provjeri_katalog.py` - katalog i kod se ne smiju razilaziti (izrađena šifra bez funkcije, funkcija bez šifre u katalogu, dvostruka šifra).
  - Izvoz za Unity: `blender -b --factory-startup --python kompleti/izvoz_sifri.py` → `kompleti/animacije3.json` (LKU ga kopira 1:1 u `Resources/Likovi3/`, sprint L3-20). Pokrenuti nakon svake nove ili promijenjene animacije.
- Šifre dodjeljujemo samo mi, upisom u ovu datoteku. Tko predlaže novu animaciju (ChatGPT, Gemini), piše "NOVO" i opis, bez broja.
- Ispravak 19. 12.: A19 je "pogled okolo" (ne zaustavljanje), A37 je "zaustavljanje nakon hodanja" (ne trčanje), trčanje je A173.
- Dodano 19. 12.: A174 pogled u zadanu točku, A175 mrdanje ušima (obje izrađene), A176 pad, A177 guranje velikog predmeta (prijedlozi).
- Dodano 19. 12. (Video-Sprint): A178–A184 planirano za filmove iz fonda priča; A57 i A45 (samo zamah i doskok) prelaze iz prijedloga u planirano. Sprintovi: `A_Doku/AB_Art/Video-Sprint/` (pregled `V-00-Pregled.md`, poglavlje 7).

**Dokumentacija se ažurira odmah** (Kresimir, 19. 12. 2026.): čim se animacija, rekvizit, scena ili vozilo izradi ili doda, isti dan se upisuje na oba mjesta:

1. ovdje: šifra u popisu i stanje u poglavlju 7 gornjeg dijela (Stanje izrade);
2. u popis za AI: `A_Doku/AA_Strategija/wie-weit-filmovi-popis-asseta-i-animacija.md` (gotovo / planirano / prijedlog).

Oba popisa moraju imati iste šifre i ista stanja.

**Preklapanja u proširenom popisu** (ne izrađivati dvaput):

- A39 i A40 (okret za 90° i 180°): A20 se okreće prema zadanom cilju; prije izrade provjeriti pokriva li već te kutove.
- A88 i A89 (uzimanje i odlaganje šalice): dio su A15 (pije kavu); zasebno samo ako zatreba bez pijenja.
- A139 (spremanje mobitela u džep ili torbu): spremanje u džep je A08b; A139 ostaje samo za torbu.

## 1. Osnovna načela

- Sve animacije izrađujemo sami, bez Mixama i vanjskih animacijskih paketa.
- Animacije moraju biti prilagođene proporcijama i vizualnom karakteru Pawn3 likova.
- Koristimo proceduralne Python funkcije, IK, ključne kadrove i standardizirane točke kontakta.
- Animacije moraju biti ponovno upotrebljive na različitim likovima, rekvizitima i scenama.
- Facijalne animacije odvojene su od tjelesnih animacija.
- Nove animacije izrađujemo prema stvarnim potrebama igre i filmske produkcije.

---

# 2. Paket A – Osnovne animacije (A01–A19)

| ID   | Animacija                                           | Vrsta       | Trajanje             |
| ---- | --------------------------------------------------- | ----------- | -------------------- |
| A01  | Stajanje, disanje i prebacivanje težine             | Petlja      | 4 s                  |
| A02  | Normalno hodanje                                    | Petlja      | 1 s                  |
| A03  | Čekanje i pogled na sat ili mobitel                 | Reakcija    | 2 s                  |
| A04  | Sjedenje na stolici, klupi, kauču ili sjedalu       | Poza        | –                    |
| A05a | Sjedanje                                            | Prijelaz    | 1,2 s                |
| A05b | Ustajanje                                           | Prijelaz    | 1,2 s                |
| A06  | Držanje mobitela objema rukama i gledanje zaslona   | Poza        | –                    |
| A07  | Tipkanje po mobitelu sjedeći ili stojeći            | Petlja      | 1 s                  |
| A08a | Vađenje mobitela                                    | Prijelaz    | 0,8 s                |
| A08b | Spremanje mobitela                                  | Prijelaz    | 0,8 s                |
| A09  | Pokazivanje mobitela drugom liku                    | Reakcija    | 1,5 s                |
| A10  | Gledanje u mobitel drugog lika                      | Reakcija    | 1,5 s                |
| A11  | Razmišljanje o odgovoru                             | Poza        | –                    |
| A12  | Kratko veselje zbog točnog odgovora                 | Reakcija    | 1 s                  |
| A13  | Razočaranje zbog pogrešnog odgovora                 | Reakcija    | 1,2 s                |
| A14  | Slavljenje pobjede podizanjem obiju ruku            | Reakcija    | 1,5 s                |
| A15  | Pijenje kave, podizanje i vraćanje šalice           | Interakcija | 2,5 s                |
| A16  | Držanje za rukohvat tijekom vožnje                  | Petlja      | 3 s                  |
| A17  | Tipkanje na računalu                                | Petlja      | 1 s                  |
| A18  | Mahanje pri pozdravu                                | Reakcija    | 1,2 s                |
| A19  | Pogled okolo (zagleda se, brzi pogled, prati nešto) | Petlja      | 0,9–2,2 s po pogledu |

# 3. Paket B – Proširene animacije (A20–A37)

| ID  | Animacija                             | Vrsta       | Trajanje |
| --- | ------------------------------------- | ----------- | -------- |
| A20 | Okretanje prema liku ili predmetu     | Prijelaz    | 0,6 s    |
| A21 | Ubrzano hodanje                       | Petlja      | 0,8 s    |
| A22 | Gledanje kroz prozor                  | Poza        | –        |
| A23 | Ustajanje i započinjanje hodanja      | Prijelaz    | 2 s      |
| A24 | Penjanje stepenicama                  | Petlja      | 1 s      |
| A25 | Silazak stepenicama                   | Petlja      | 1 s      |
| A26 | Odlaganje mobitela na stol            | Prijelaz    | 0,8 s    |
| A27 | Uzimanje mobitela sa stola            | Prijelaz    | 0,8 s    |
| A28 | Korištenje tableta                    | Petlja      | 1 s      |
| A29 | Čitanje knjige                        | Poza        | –        |
| A30 | Okretanje stranice knjige             | Interakcija | 1 s      |
| A31 | Vučenje kovčega na kotačićima         | Petlja      | 1 s      |
| A32 | Nošenje torbe ili kovčega             | Petlja      | 1 s      |
| A33 | Otvaranje vrata                       | Interakcija | 1 s      |
| A34 | Zatvaranje vrata                      | Interakcija | 1 s      |
| A35 | Pokazivanje prema predmetu ili smjeru | Reakcija    | 1,2 s    |
| A36 | Slijeganje ramenima                   | Reakcija    | 1 s      |
| A37 | Zaustavljanje nakon hodanja           | Prijelaz    | 0,5 s    |

---

# 4. Prošireni katalog – budući paketi

Sljedeće animacije predstavljaju objedinjeni katalog budućih potreba. Dio njih realizirat ćemo kombiniranjem već postojećih animacijskih funkcija, a dio će zahtijevati nove funkcije.

## Paket C – Kretanje i položaji tijela

| ID   | Animacija                      |
| ---- | ------------------------------ |
| A38  | Zaustavljanje nakon trčanja    |
| A39  | Okretanje za 90°               |
| A40  | Okretanje za 180°              |
| A41  | Hodanje unatrag                |
| A42  | Hodanje bočno                  |
| A43  | Sagibanje prema predmetu       |
| A44  | Čučanje - izrađeno 23. 12. (EP51), `A44_cucni` (ruke na koljenima, na glavi ili prazne) |
| A45  | Skakanje (zamah i doskok izrađeni 19. 12., let ne) |
| A46  | Preskakanje prepreke           |
| A47  | Posrtanje i vraćanje ravnoteže |
| A48  | Naslanjanje na zid             |
| A49  | Stajanje prekriženih ruku      |
| A50  | Sjedenje s prekriženim nogama  |
| A51  | Protezanje tijela              |
| A52  | Ležanje (vidi A216, 21. 12.) |
| A53  | Ustajanje iz ležećeg položaja (vidi A217, 21. 12.) |
| A173 | Trčanje                        | izrađeno 20. 12. (EP24) - `A173_trci` |

## Paket D – Društvene interakcije

| ID  | Animacija                        |
| --- | -------------------------------- |
| A54 | Razgovor u stojećem položaju     |
| A55 | Razgovor u sjedećem položaju     |
| A56 | Slušanje sugovornika             |
| A57 | Potvrdno klimanje glavom         |
| A58 | Odmahivanje glavom (vidi A219)   |
| A59 | Rukovanje                        |
| A60 | Zagrljaj                         |
| A61 | High five                        |
| A62 | Predavanje predmeta drugom liku  |
| A63 | Primanje predmeta                |
| A64 | Zajedničko smijanje              |
| A65 | Prijateljsko zadirkivanje        |
| A66 | Pozivanje drugog lika rukom      |
| A67 | Pljeskanje                       |
| A68 | Pokazivanje odobravanja          |
| A69 | Dva lika istovremeno igraju duel |
| A70 | Skupina likova navija ili slavi  |

## Paket E – Emocije i komične reakcije

| ID  | Animacija                                 |
| --- | ----------------------------------------- |
| A71 | Iznenađenje                               |
| A72 | Dramatično iznenađenje                    |
| A73 | Zbunjenost                                |
| A74 | Češkanje po glavi prilagođeno dosegu ruke |
| A75 | Nestrpljivo čekanje                       |
| A76 | Smijanje cijelim tijelom                  |
| A77 | Ljutnja                                   |
| A78 | Tuga i spuštanje glave                    |
| A79 | Strah                                     |
| A80 | Poskakivanje od veselja                   |
| A81 | Umor                                      |
| A82 | Zijevanje                                 |
| A83 | Dosada                                    |
| A84 | Olakšanje                                 |
| A85 | Ponosan stav                              |
| A86 | Sram ili nelagoda                         |
| A87 | Pretjerana komična reakcija na poraz      |

## Paket F – Hrana, kafić i kuhinja

| ID   | Animacija                   |
| ---- | --------------------------- |
| A88  | Uzimanje šalice sa stola    |
| A89  | Odlaganje šalice na stol    |
| A90  | Miješanje kave žličicom     |
| A91  | Pijenje iz čaše             |
| A92  | Pijenje iz boce             |
| A93  | Jedenje sendviča            |
| A94  | Jedenje priborom za jelo    |
| A95  | Sipanje napitka u šalicu    |
| A96  | Nošenje pladnja             |
| A97  | Posluživanje hrane i pića   |
| A98  | Otvaranje hladnjaka         |
| A99  | Zatvaranje hladnjaka        |
| A100 | Uzimanje hrane iz hladnjaka |
| A101 | Rezanje hrane               |
| A102 | Miješanje hrane u posudi    |
| A103 | Kuhanje                     |
| A104 | Pranje posuđa               |
| A105 | Brisanje stola              |
| A106 | Postavljanje posuđa na stol |
| A107 | Uporaba aparata za kavu     |

## Paket G – Putovanja i promet

| ID   | Animacija                      |
| ---- | ------------------------------ |
| A108 | Ulazak u autobus               |
| A109 | Izlazak iz autobusa            |
| A110 | Ulazak u vlak                  |
| A111 | Izlazak iz vlaka               |
| A112 | Ulazak u automobil             |
| A113 | Izlazak iz automobila          |
| A114 | Vožnja automobila              |
| A115 | Vožnja autobusa                |
| A116 | Vožnja vlaka                   |
| A117 | Vožnja bicikla                 |
| A118 | Guranje bicikla                |
| A119 | Držanje za viseći rukohvat     |
| A120 | Podizanje kovčega              |
| A121 | Spuštanje kovčega              |
| A122 | Odlaganje prtljage na policu   |
| A123 | Uzimanje prtljage s police     |
| A124 | Predavanje putne karte         |
| A125 | Provjera putne karte           |
| A126 | Čekanje u redu                 |
| A127 | Guranje kolica s prtljagom     |
| A128 | Ukrcavanje u zrakoplov         |
| A129 | Sjedenje za upravljačem vozila |

## Paket H – Digitalni uređaji i uredski rad

| ID   | Animacija                                 |
| ---- | ----------------------------------------- |
| A130 | Korištenje računalnog miša                |
| A131 | Pisanje olovkom                           |
| A132 | Pregledavanje dokumenata                  |
| A133 | Listanje dokumenata                       |
| A134 | Telefoniranje                             |
| A135 | Fotografiranje mobitelom                  |
| A136 | Snimanje videa mobitelom                  |
| A137 | Pomicanje sadržaja na zaslonu             |
| A138 | Okretanje mobitela u horizontalni položaj |
| A139 | Spremanje mobitela u džep ili torbu       |
| A140 | Otvaranje prijenosnog računala            |
| A141 | Zatvaranje prijenosnog računala           |
| A142 | Pokazivanje zaslona računala drugom liku  |
| A143 | Prezentiranje pred grupom                 |
| A144 | Pisanje po ploči                          |
| A145 | Korištenje slušalica                      |

## Paket I – Radne aktivnosti za Artisan Kingdom

| ID   | Animacija                       |
| ---- | ------------------------------- |
| A146 | Nošenje kutije                  |
| A147 | Podizanje kutije s poda         |
| A148 | Odlaganje kutije                |
| A149 | Uzimanje predmeta s police      |
| A150 | Postavljanje predmeta na policu |
| A151 | Guranje kolica                  |
| A152 | Vučenje kolica                  |
| A153 | Metenje                         |
| A154 | Čišćenje površine               |
| A155 | Pranje prozora                  |
| A156 | Uporaba čekića                  |
| A157 | Uporaba pile                    |
| A158 | Uporaba odvijača                |
| A159 | Uporaba ključa                  |
| A160 | Bušenje                         |
| A161 | Bojanje kistom                  |
| A162 | Bojanje valjkom                 |
| A163 | Mjerenje metrom                 |
| A164 | Kopanje lopatom                 |
| A165 | Zalijevanje biljaka             |
| A166 | Sadnja biljaka                  |
| A167 | Branje plodova                  |
| A168 | Rad za radnim stolom            |
| A169 | Rad na blagajni                 |
| A170 | Pakiranje proizvoda             |
| A171 | Predavanje proizvoda kupcu      |
| A172 | Primanje novca ili kartice      |

---

## Naknadno dodane šifre (po redu dodjele)

Nove šifre idu ovdje, na kraj, bez obzira na temu.

| ID   | Animacija                                                    | Stanje                                    |
| ---- | ------------------------------------------------------------ | ----------------------------------------- |
| A174 | Pogled u zadanu točku (drugi lik, predmet ili kamera)        | izrađeno - `animacije.A174_gledaj`             |
| A175 | Mrdanje ušima                                                | izrađeno - `lik3_lice.mrdni_usima` (LKU)  |
| A176 | Pad (lik padne na tlo)                                       | izrađeno 20. 12. (EP33) - `A176_padne` |
| A177 | Guranje velikog predmeta (kofer, kutija)                     | izrađeno 20. 12. (EP26, EP32) - `A177_gura_veliki_predmet` |
| A178 | Gesta odmjeravanja (ruka prema cilju, jedno oko zatvoreno, kimanje) | izrađeno 19. 12. (V-01, V-00a: sve tri građe)     |
| A179 | Poseže za predmetom izvan dosega                             | izrađeno 19. 12. (proba, sprint V-02)       |
| A180 | Pusti rukohvat, zanjiše se i ponovno uhvati                  | izrađeno 19. 12. (proba, sprint V-03)       |
| A181 | Naginje se u stranu sjedeći da bolje vidi                    | izrađeno 19. 12. (proba, sprint V-12)       |
| A182 | Baca ili ispušta mali predmet iz šake                        | izrađeno 19. 12. (proba, sprint V-13)       |
| A183 | Hoda po pokretnoj traci                                      | izrađeno 19. 12. (proba, sprint V-17)       |
| A184 | Pritišće poklopac podlakticama                               | izrađeno 19. 12. (proba, sprint V-21)       |
| A185 | Penje se na kutiju                                           | izrađeno 20. 12. (EP14) - `A185_penji_se_na`   |
| A186 | Silazi s kutije                                              | izrađeno 20. 12. (EP14) - `A186_sidji_s`       |
| A187 | Propinje se na prste                                         | izrađeno 20. 12. (EP14) - `A187_propni_se`     |
| A04b | Odmakne se sa stolicom od stola pri sjedanju (dio A04)       | izrađeno 18. 12. - `A04b_odmakni_od_stola` |
| A17b | Sjedne za računalo (dio A17)                                 | izrađeno 18. 12. - `A17b_za_racunalo`     |
| A45b | Doskok (dio A45)                                             | izrađeno 19. 12. - `A45b_skok_doskok`     |
| A182b | Predmet u šaci (dio A182)                                   | izrađeno 19. 12. - `A182b_u_saci`         |
| A183b | Stoji na pokretnoj traci (dio A183)                         | izrađeno 19. 12. - `A183b_pomakni_s_trakom` |
| A184b | Poklopac odskoči (dio A184)                                 | izrađeno 19. 12. - `A184b_odskoci_poklopac` |
| A188 | Trzaj vozila pri kočenju ili kretanju                        | izrađeno 19. 12. - `A188_trzaj`           |
| A189 | Spori treptaj (potpis lika 104)                              | izrađeno 19. 12. - `A189_spori_treptaj`   |
| A190 | Sjedeći se sa stolicom odmakne od stola (prije ustajanja)    | izrađeno 20. 12. - `A190_odmakni_se_od_stola` |
| A191 | Sjedeći se sa stolicom primakne stolu (nakon sjedanja)       | izrađeno 20. 12. - `A191_primakni_se_stolu` |
| A192 | Razmišlja s tijelom (A11 pokret + lice iz tablice emocija)   | izrađeno 20. 12. - `A192_razmislja_tijelo` |
| A193 | Veseo s tijelom (A12 pokret + lice)                          | izrađeno 20. 12. - `A193_veseo_tijelo` |
| A194 | Razočaran s tijelom (A13 pokret + lice)                      | izrađeno 20. 12. - `A194_razocaran_tijelo` |
| A195 | Oduševljen s tijelom (A14 pokret + lice)                     | izrađeno 20. 12. - `A195_odusevljen_tijelo` |
| A196 | Rezigniran s tijelom (A36 slegne ramenima + lice)            | izrađeno 20. 12. - `A196_rezigniran_tijelo` |
| A197 | Penje se na kutiju s bilo koje strane i usput se okrene      | izrađeno 20. 12. (EP14) - `A197_penji_se_s_okretom` |
| A198 | Silazi s kutije na bilo koju stranu i usput se okrene        | izrađeno 20. 12. (EP14) - `A198_sidji_s_okretom` |
| A199 | Stavi kapu sa stola na glavu (obje ruke, glava u kapu)       | izrađeno 20. 12. (EP20) - `A199_stavi_na_glavu` |
| A200 | Baci kapu sa stola na glavu (kratke ruke, velika kapa)       | izrađeno 20. 12. (EP20) - `A200_baci_na_glavu` |
| A201 | Pritisne veliko dugme jednom rukom                           | izrađeno 20. 12. (EP24) - `A201_pritisni_dugme` |
| A202 | Gurne ili pritisne predmet jednom rukom (vodoravno)          | izrađeno 20. 12. (EP25, EP26, EP29, EP30, EP33) - `A202_gurne_rukom` |
| A203 | Šok - obje ruke na usta                                      | izrađeno 20. 12. (EP25) - `A203_ruke_na_usta` |
| A204 | Užas - obje ruke na glavu                                    | izrađeno 20. 12. (EP32) - `A204_ruke_na_glavu` |
| A205 | Pokrije oči objema rukama                                    | izrađeno 20. 12. (EP32) - `A205_pokrije_oci` |
| A206 | Trzaj šoka - odskoči korak unatrag                           | izrađeno 20. 12. (EP25, EP26, EP30, EP32) - `A206_trzne_se` |
| A207 | Tapše ili lupka po predmetu dlanom                           | izrađeno 20. 12. (EP25, EP28) - `A207_potapsa` |
| A208 | Popravi kapu (šešir) objema rukama                           | izrađeno 20. 12. (EP26) - `A208_popravi_kapu` |
| A209 | Uzaludni poskoci na mjestu (ruke gore, mlatara)              | izrađeno 20. 12. (EP27, EP30) - `A209_poskakuje` |
| A210 | Raširi se sjedeći (ruke na naslon, zavali se)                | izrađeno 20. 12. (EP28) - `A210_rasiri_se` |
| A211 | Klikne daljinskim prema cilju                                | izrađeno 20. 12. (EP28) - `A211_klikne` |
| A212 | Visi na ručki koja se kreće (noge u zraku)                   | izrađeno 20. 12. (EP32) - `A212_visi_na_rucki` |
| A213 | Premjesti predmet na stolu jednom rukom (lukom)              | izrađeno 20. 12. (EP31) - `A213_premjesti_rukom` |
| A214 | Izvuče stolicu ispod stola jednom rukom (za naslon)          | izrađeno 21. 12. (EP26) - `A214_izvuci_stolicu` |
| A215 | Ruke se njišu (iznad glave sretan / pred prsima nervozno), po želji na prstima | izrađeno 21. 12. (EP25) - `A215_mase_rukama` |
| A216 | Leži na kauču na leđima (savitljivi trup trup3: trbuh i prsa savijeni uz naslonjač; ruke na trbuhu) | izrađeno 21. 12. (EP28) - `A216_lezi` |
| A217 | Ustane iz ležanja (podigne se, sjedne licem od naslona, ustane)  | izrađeno 21. 12. (EP28) - `A217_ustane_iz_lezanja` |
| A218 | Skoči na kauč i legne (čučanj, odraz, okret u zraku, doskok u ležanje) | izrađeno 21. 12. (EP28) - `A218_skoci_i_legne` |
| A219 | Odmahne glavom "ne" (preko upisanog pogleda)                    | izrađeno 21. 12. (EP28) - `A219_odmahne_glavom` |
| A220 | Proklizi (ne uspije se zaustaviti iz trka, kliže i mlati rukama) | izrađeno 22. 12. (EP26) - `A220_proklizi` |
| A221 | Razbudi se sjedeći (pogrbljen trup se "električno" ispravi, ruke zadrhte, uši mrdnu; prazne ruke ili mobitel u desnoj) | izrađeno 22. 12. (EP46, EP41) - `A221_razbudi_se` |
| A222 | Odloži uređaj u krilo sjedeći (mobitel ili tablet legne na bedra i miruje, ruke su prazne) | izrađeno 22. 12. (EP42) - `A222_odlozi_u_krilo` |
| A223 | Zanjiše se s mobitelom u ruci (vozilo zakoči), promaši pa uhvati stup; kapa se nakrivi | izrađeno 22. 12. (EP47) - `A223_zanjise_se_i_uhvati_stup` |
| A224 | Popravi kapu jednom rukom (druga ostaje na stupu, mobitel smije ostati u ruci) | izrađeno 22. 12. (EP47) - `A224_popravi_kapu_jednom` |

---

# 5. Facijalne animacije i izrazi

Facijalne animacije koriste postojeće morfove, `lik3_lice.py` i zajedničku tablicu `izrazi3.json`.

| ID  | Izraz           | Status prema dosadašnjem opisu       |
| --- | --------------- | ------------------------------------ |
| F01 | Neutralan       | Postoji                              |
| F02 | Veseo           | Postoji                              |
| F03 | Zadovoljan      | Postoji                              |
| F04 | Smijeh          | Postoji                              |
| F05 | Tužan           | Postoji                              |
| F06 | Iznenađen       | Postoji                              |
| F07 | Ljut            | Postoji                              |
| F08 | Pospan          | Postoji                              |
| F09 | Razmišlja       | Dodati                               |
| F10 | Zbunjen         | Provjeriti ili dodati                |
| F11 | Razočaran       | Kombinirati ili dodati               |
| F12 | Namigivanje     | Postoji                              |
| F13 | Treptanje       | Provjeriti implementaciju u Blenderu |
| F14 | Zijevanje       | Kombinirati                          |
| F15 | Podizanje obrva | Kombinirati                          |
| F16 | Strah           | Predloženo                           |
| F17 | Ponos           | Predloženo                           |
| F18 | Dosada          | Predloženo                           |
| F19 | Koncentracija   | Predloženo                           |
| F20 | Olakšanje       | Predloženo                           |

## Oblici usta

Postojećih sedam oblika:

1. Osmijeh
2. Ravna usta
3. Tužna usta
4. Otvorena usta
5. Oblik O
6. Široka usta
7. Mala usta

## Pokreti očiju i glave

- Pogled ravno
- Pogled lijevo/desno
- Pogled gore/dolje
- Praćenje pokretnog predmeta
- Fokus na zaslon
- Fokus na drugog lika
- Treptanje
- Namigivanje
- Nagib glave
- Okretanje glave
- Klimanje glavom
- Odmahivanje glavom

---

# 6. Standardizirane točke kontakta

| ID                 | Namjena                                  |
| ------------------ | ---------------------------------------- |
| `KT_Sjedalo`       | Referentni položaj zdjelice pri sjedenju |
| `KT_Pod`           | Zajednička referentna točka za stopala   |
| `KT_Pod_L`         | Položaj lijevog stopala                  |
| `KT_Pod_R`         | Položaj desnog stopala                   |
| `KT_Hvat`          | Hvat predmeta jednom rukom               |
| `KT_Hvat_L`        | Hvat lijevom rukom                       |
| `KT_Hvat_R`        | Hvat desnom rukom                        |
| `KT_Ekran`         | Središte zaslona                         |
| `KT_Tipke`         | Referentna točka tipkovnice              |
| `KT_Odlozi`        | Položaj odlaganja predmeta               |
| `KT_Stoji`         | Referentni položaj i smjer stajanja      |
| `KT_Pogled`        | Cilj pogleda                             |
| `KT_Stepenica`     | Položaj gazišta                          |
| `KT_Stranica`      | Referentno mjesto na stranici knjige     |
| `KT_Kvaka`         | Položaj hvata kvake                      |
| `KT_Okretanje`     | Os rotacije pokretnog objekta            |
| `KT_Kotaci`        | Referentni kontakt kotačića s podlogom   |
| `KT_RadnaPovrsina` | Referentna točka radne aktivnosti        |
| `KT_Predaja`       | Točka predavanja predmeta između likova  |

---

# 7. Animacijski slojevi

| Sloj | Sadržaj                                 |
| ---- | --------------------------------------- |
| L01  | Kretanje korijena lika                  |
| L02  | Položaj tijela i nogu                   |
| L03  | Pokreti ruku                            |
| L04  | IK i interakcije s rekvizitima          |
| L05  | Pokreti glave                           |
| L06  | Pogled                                  |
| L07  | Facijalni izrazi                        |
| L08  | Sekundarni pokreti, disanje i treptanje |
| L09  | Animacija rekvizita                     |
| L10  | Sinkronizacija više likova              |

# 8. Parametri animacijskih funkcija

Svaka funkcija prema potrebi koristi:

- `rig`
- `kadar`
- `trajanje`
- `rekvizit`
- `cilj`
- `brzina`
- `intenzitet`
- `amplituda`
- `dominantna_ruka`
- `pocetno_stanje`
- `zavrsno_stanje`
- `izraz_lica`

Vrijeme animacije definira se u sekundama, a ključni kadrovi izračunavaju prema FPS-u scene.

# 9. Kontrola kvalitete

- Ispravan doseg IK ciljeva.
- Kontakt stopala s podom.
- Sprječavanje neželjenog klizanja stopala.
- Sprječavanje prolaska tijela kroz rekvizite.
- Ispravna orijentacija predmeta u rukama.
- Kontinuitet između animacija.
- Usklađenost tjelesne animacije i izraza lica.
- Testiranje na najmanjem i najvećem Pawn3 liku.
- Kompatibilnost s Blenderom i Unityjem.
- Ponovna upotrebljivost u oba projekta.

# 10. Ukupni pregled

| Kategorija                                   | Broj    |
| -------------------------------------------- | ------- |
| Paket A – osnovne animacije                  | 19      |
| Paket B – proširene animacije                | 18      |
| Paket C – kretanje                           | 17      |
| Paket D – društvene interakcije              | 17      |
| Paket E – emocije                            | 17      |
| Paket F – hrana i kuhinja                    | 20      |
| Paket G – putovanja                          | 22      |
| Paket H – digitalni uređaji i ured           | 16      |
| Paket I – Artisan Kingdom                    | 27      |
| Naknadno dodano (A174–A177)                  | 4       |
| **Ukupno tjelesnih animacija i interakcija** | **177** |
| Facijalne animacije i izrazi                 | **20**  |

---

**Napomena:** Šifre A01–A37 odgovaraju kodu i radnom katalogu u gornjem dijelu datoteke. A38–A173 su prijedlozi za buduće potrebe (raniji katalog od 100 animacija i dodatni prijedlozi za Artisan Kingdom). A174-A177 su izrađene (A176 i A177 20. 12.), kao i naknadne A178-A220. Ne treba nužno izraditi svih 177 kao zasebne animacije: mnoge su varijante ili kombinacije istih proceduralnih funkcija. Što je izrađeno, piše u poglavlju 7 gornjeg dijela (Stanje izrade).

## Pregledne scene (20. 12.)

Svaka šifra iz kataloga ima svoju kratku scenu u `A_Doku/AB_Art/Video-Animacije-pregledi/` – **206 datoteka**: A01–A184 (s A05a/b, A08a/b) i F01–F20. Ime datoteke počinje brojem animacije (`A038_Trcanje.blend`, `F12_Namigivanje.blend`).

- Glavni lik je 100. Animacije s dva lika imaju 100 i 127, a A70 i A126 imaju i 107. A175 (uši) je na 107.
- Scena sadrži samo nužne rekvizite: kitove gdje postoje, inače jednostavne kutije i valjke s imenom `PA_*`. Ima i kameru, sunce i pod.
- Sve animacije su u petlji: na kraju se poza, lice, predmeti i kamera vraćaju na prvu sličicu.
- Gotove funkcije iz `animacije.py` koriste se kakve jesu (A01–A20, A22, A26, A27, A31, A36, A37, A45, A57, A174, A175, A178–A184). Ostale su **grube prve verzije** složene u ključevima (klasa `Poza`). Pregled po pregled odlučuje koje idu u `animacije.py` kao prava funkcija.
- Skripte: `kompleti/pregled_animacija.py` (okvir) i `kompleti/pregled_animacija_set.py` (jedna funkcija po šifri). Ponovno slaganje: `blender -b --factory-startup --python pregled_animacija.py -- A38 A39` (ili `sve`, ili `od A100`).
- Ništa nije mjereno ni renderirano.

### Usklađeno s Primjedbama (20. 12., druga verzija svih 206)

Prema `Video-Sprint/Primjedbe-pregled-scena.md` (stanje 20. 12.) i pravilima 5.7 i kamere:

- **Pod je bijela ploha.** Rekviziti s kojima lik nešto radi imaju svoje boje.
- **Licem u lice.** Likovi u scenama s dvoje bili su okrenuti leđima (A54, A59–A65, A124, A125), sad gledaju jedan u drugoga i očima prate sugovornika. To vrijedi i za A55, A66, A142, A143 i A169–A172.
- **Pogled prati predmet** koji lik uzima, gleda ili na koji pokazuje: A35, A43, A88–A100, A107, A144, A147–A150, A169–A172 i alati.
- **Bez sukoba animacija.** U vremenu ključne poze briše se treptanje disanja (izraz lica ostaje čist), a A174 nema disanja glave preko praćenja pogledom.
- **Bez klizanja i teleporta likova.** Hodovi završavaju gdje su počeli i s postupnim okretom: A24/A25, A31, A45, A46, A112, A118, A127, A128, A151/A152 i A183 (traka). Skripta za svaki lik koji ne završi na početku ispisuje `PA pozor`; u zadnjem prolazu nije bilo nijednog.
- **Predmeti ne lebde.** Alat je u ruci cijelo vrijeme, a predmet sa stola ili police miruje dok ga lik ne uhvati. Tek na šavu petlje predmet bez klizanja skoči na početni položaj (A106, A166, A167, A170, A171, A182).
- **Scene koje počinju u drugoj fazi petlje:** A25 (silazi), A89 (šalica u ruci), A99 (otvorena vrata), A148 (kutija u rukama), A150 (predmet u ruci).
- **Kamera sa strane** gdje je zid ili prozor ispred lika: A155, A158–A162, A33/A34 i A98–A100 (hladnjak je sada šupalj, a vrata se otvaraju prema van).
- **A144:** lik je okrenut ploči. **A143:** ploča je iza govornika, a publika gleda prema njemu. **A178** i **A181:** cilj, odnosno ekran, vidi se u kadru.
- Laptop (A140–A142): ekran je okrenut korisniku i prati okret trupa.

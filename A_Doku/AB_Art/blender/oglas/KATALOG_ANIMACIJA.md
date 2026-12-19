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

| Ime | Značenje | Rekviziti |
|---|---|---|
| `KT_Sjedalo` | točka na kojoj sjedi zdjelica; os −y = kamo lik gleda | stolice (UL_, IN_, KU_, UR_, KH_), DB_Kauc (3 mjesta: `_1…_3`), DB_Fotelja, klupe (park, stanica), BU_Sjedalo2 (`_1, _2`), VL_Sjedalo2 (`_1, _2`), AE_Sjedala3 (`_1…_3`) |
| `KT_Pod` | zajednička točka stopala kad lik sjedi (ako nije ravno ispod) | sva sjedala |
| `KT_Pod_L`, `KT_Pod_R` | svako stopalo zasebno, kad nisu na istoj visini ili jedno stoji na prečki / stepenici | sjedala u busu i vlaku (podest), barske stolice, kasnije stepenice |
| `KT_Hvat` | gdje ga drži jedna ruka | EK_Telefon, šalice (UL_Salica, IN_), čaše, AE_KoferKotaci (ručka), BU_Stup, VL_/BU_ rukohvati |
| `KT_Hvat_L`, `KT_Hvat_R` | hvat objema rukama | EK_Telefon (vodoravno i uspravno), EK_Tablet_Lezi |
| `KT_Ekran` | središte ekrana, kamo lik gleda | EK_Telefon, EK_Tablet, EK_Laptop, UR_Racunalo, DB_TVKomoda |
| `KT_Tipke` | sredina tipkovnice | EK_Laptop, UR_Racunalo |
| `KT_Odlozi` | gdje se predmet odloži na stol (tanjurić šalice, mjesto mobitela) | stolovi (za A15) |
| `KT_Stoji` | gdje lik stoji i kamo gleda | AE_Salter, KU_Sank (gost i barista), stajalište autobusa |

**Predmet u ruci** = instanca rekvizita (npr. `EK_Telefon`) dobiva ograničenje `Child Of` na kost `podlaktica_R`.
Pomak se namjesti tako da se `KT_Hvat` poklopi s krajem podlaktice. Mobitel se ne modelira posebno za ruku.

Točke se zadaju u koordinatama rekvizita. Funkcija ih uvijek preračuna u svjetske koordinate preko matrice instance
(`instanca.matrix_world @ kt.matrix_world`), jer je rekvizit u sceni pomaknut, zakrenut i skaliran (MJ).

## 2a. Stanje lika

Svaka animacija zna iz kojeg stanja kreće i u kojem završava. Stanje ima dva dijela:

- **tijelo:** `stoji` | `sjedi` | `hoda`;
- **ruke:** što drži svaka ruka: `prazno` | `mobitel` | `salica` | `rukohvat`; obje ruke na mobitelu = `mobitel_2`.

Stanje se zapisuje na korijen lika (svojstva `stanje_tijelo`, `ruka_L`, `ruka_R`) i mijenja ga samo animacija.
Ako animacija dobije lika u krivom stanju (npr. A05 "ustaje" dok lik stoji), javi grešku i ne radi ništa.
Tako niz animacija možemo provjeriti programski prije rendera.

**Ruke i mobitel:** tipkanje i reakcije moraju znati koja je ruka slobodna. A07 ima tri varijante:
- `drzi="L"`: lijeva drži, desna tipka;
- `drzi="R"`: desna drži, lijeva tipka;
- `drzi="2"`: obje drže, palci "tipkaju" malim pokretima šaka.

Reakcije A11–A14 koriste samo slobodnu ruku. Ako su obje zauzete, A12 i A14 podignu ruku zajedno s mobitelom,
a A11 umjesto ruke prema bradi samo nagne glavu.

## 2b. Zajednički parametri

Svaka funkcija prima iste parametre. Svi imaju zadane vrijednosti, pa ih ne treba navoditi.

| Parametar | Značenje | Zadano |
|---|---|---|
| `kadar` | početni kadar; funkcija vraća kadar na kojem je gotova | - |
| `trajanje` | u **sekundama**; broj kadrova računa se iz FPS-a scene | iz tablice |
| `brzina` | množi trajanje (0,8 = brže) | 1,0 |
| `intenzitet` | jačina pokreta i izraza lica | 1,0 |
| `amplituda` | koliko daleko idu ruke / glava | 1,0 |
| `dominantna_ruka` | `R` ili `L`, za radnje jednom rukom | `R` |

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

| ID | Animacija | Vrsta | Trajanje | Početno → završno stanje | Točke kontakta | Lice | Scene |
|---|---|---|---|---|---|---|---|
| A01 | Stoji (disanje, prebacivanje težine) | petlja | 4 s | stoji, = → stoji, = | `KT_Stoji` po želji | neutralan, treptanje | sve |
| A02 | Hoda | petlja | 1 korak 0,5 s | stoji/hoda, = → hoda, = | - | neutralan / veseo | SC_01, SC_07, SC_08 |
| A03 | Čeka i pogleda na sat / mobitel | reakcija | 2 s | stoji, = → stoji, = | - | neutralan → pospan | SC_01, SC_08 |
| A04 | Sjedi (stolica, kauč, klupa, sjedalo) | poza | - | sjedi, = → sjedi, = | `KT_Sjedalo`, `KT_Pod` (`_L/_R`) | neutralan | SC_01-SC_10 |
| A05a | Sjeda | prijelaz | 1,2 s | stoji, = → sjedi, = | `KT_Sjedalo`, `KT_Pod` (`_L/_R`) | - | sve scene sa sjedalom |
| A05b | Ustaje | prijelaz | 1,2 s | sjedi, = → stoji, = | `KT_Sjedalo`, `KT_Pod` (`_L/_R`) | - | sve scene sa sjedalom |
| A06 | Drži mobitel objema rukama i gleda ga | poza + disanje | - | =, mobitel_2 → =, mobitel_2 | `KT_Hvat_L/R`, `KT_Ekran` | neutralan, zadovoljan | sve |
| A07 | Tipka po mobitelu (sjedeći i stojeći; `drzi` = L, R ili 2) | petlja | 1 s | =, mobitel → =, mobitel | `KT_Hvat` / `KT_Hvat_L/R`, `KT_Ekran` | neutralan, usta "mala" | sve |
| A08a | Vadi mobitel | prijelaz | 0,8 s | =, prazno → =, mobitel | `KT_Hvat` | - | SC_01, SC_02, SC_04 |
| A08b | Spremi mobitel | prijelaz | 0,8 s | =, mobitel → =, prazno | `KT_Hvat` | - | SC_01, SC_02, SC_04 |
| A09 | Pokazuje mobitel drugome (okrene ekran prema njemu) | reakcija | 1,5 s | =, mobitel → =, mobitel | `KT_Hvat`, `KT_Ekran` | veseo, pogled u drugoga | SC_03, SC_05, SC_06 |
| A10 | Gleda u tuđi mobitel (nagne se i pogleda) | reakcija | 1,5 s | =, = → =, = | `KT_Ekran` (tuđi) | iznenadjen → smijeh | SC_03, SC_05, SC_06 |
| A11 | Razmišlja o odgovoru (glava nagnuta, slobodna ruka prema bradi) | poza | - | =, = → =, = | - | **novi izraz "razmislja"** | sve s mobitelom |
| A12 | Točan odgovor - kratko veselje (slobodna ruka gore, stisnuta) | reakcija | 1 s | =, = → =, = | - | veseo / zadovoljan, namig | sve |
| A13 | Pogrešan odgovor - razočaranje (ramena dolje, glava odmahne) | reakcija | 1,2 s | =, = → =, = | - | tuzan | sve |
| A14 | Pobjeda - obje ruke gore (mobitel ostaje u ruci) | reakcija | 1,5 s | =, = → =, = | - | smijeh | završni kadar |
| A15 | Pije kavu (podigne šalicu, otpije, vrati) | reakcija | 2,5 s | =, prazno (šalica na stolu) → =, prazno (šalica na stolu) | `KT_Hvat` šalice, `KT_Odlozi` | zadovoljan | SC_03, SC_06, SC_09, SC_10 |
| A16 | Drži se za rukohvat u vožnji (lagano njihanje) | petlja | 3 s | stoji, rukohvat → stoji, rukohvat | `KT_Hvat` rukohvata | neutralan | SC_02, SC_04 |
| A17 | Tipka na računalu | petlja | 1 s | sjedi, prazno → sjedi, prazno | `KT_Tipke`, `KT_Ekran` | neutralan | SC_10 |
| A18 | Maše (pozdrav) | reakcija | 1,2 s | =, = → =, = | - | veseo | SC_01, SC_07 |
| A19 | Pogleda okolo / kroz prozor (3 nasumična pokreta očima i glavom) | petlja | 0,9-2,2 s po pogledu | =, = → =, = | - | trepne pri okretu | SC_02, SC_04 (i svagdje gdje čeka) |

A05 i A08 imaju po dvije funkcije (a/b), jer ulaz i izlaz nisu isto stanje. Broj animacija u setu ostaje 18.

**Kombiniranje:** reakcije A12-A14 su gornji dio tijela (ruke, glava, `tijelo`). Zato rade i sjedeći (A04) i stojeći (A01).
Primjer: SC_05, lik sjedi na kauču (A04), tipka (A07), razmišlja (A11), pa se raduje (A12).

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
2. Modul `kompleti/animacije.py` s osnovnim pozama: `sjedni(rig, sjedalo)`, `drzi(rig, predmet, ruke)`, `gledaj(rig, tocka)` (A04, A06), uz probu na likovima 903 (najmanji) i 902 (najveći).
3. Petlje A01, A07, A16, A17.
4. Reakcije A11-A14 + izraz "razmislja".
5. Prijelazi A05a/b, A08a/b i ostatak (A02 hod, A09/A10 dva lika, A15 kava).

Svaka funkcija prima `rig`, rekvizit i zajedničke parametre (2b). Vraća kadar na kojem je gotova, pa se animacije mogu nizati jedna za drugom.

## 7. Stanje izrade

**18. 12. 2026 - korak 1 i 2 (A04, A06) izvedeni i probani**

- **Kod:**
  - `kompleti/kontakti.py`: `KONTAKTI`, `dodaj_kontakte()`, `kt()`, `kt_svojstvo()`. Točke na svim sjedalima (kauč, fotelja, stolice, klupa, sjedala na aerodromu, u busu i vlaku), na telefonu, tabletu, laptopu, monitoru i televizoru. Sjedala imaju i svojstvo `rub` (dubina do prednjeg ruba).
  - `kompleti/animacije.py`: stanje lika, `sjedni()`, `drzi_mobitel()`, `gledaj()`, `provjera()`, `kljuc()`.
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

- **`disi(korijen, kadar, trajanje)` (A01)** radi preko trenutne poze (sjedi ili stoji) i postavlja ključeve samo na kosti `tijelo` i `glava`, pa se slaže s bilo kojom pozom ruku.
  - Udah i izdah traju 3,2 s.
  - Kad lik stoji, prebacuje težinu svake 4 s.
  - Glava se polako malo okreće, a oči trepću svakih 2,5-5 s.
  - Likovi ne dišu u taktu, jer svaki ima svoj pomak faze.
- **`tipkaj(korijen, kadar, trajanje, drzi)` (A07)** ima tri varijante:
  - `"2"`: obje šake drže mobitel i naizmjence kucnu "palcem";
  - `"L"` ili `"R"`: ta ruka drži, a druga dođe nad ekran, kucka po njemu i na kraju se vrati.
  - Usta su "mala" dok lik tipka.
- **Kadrovi:**
  - U krupnom kadru preko ramena koristiti `drzi="2"`, jer šaka koja kucka (`L`/`R`) pokrije pola ekrana.
  - Tipkanje jednom rukom dobro se vidi u širokom kadru.
- Proba: `kompleti/proba_film.py -- slike|film [pct]`. Filmići su u `renderi/film_A07_16x9_kauc_*.mp4` i `renderi/film_A07_9x16_rame_*.mp4`.
- Sve se zadaje u sekundama i preračunava prema FPS-u scene (sada 24).

**18. 12. 2026 - korak 4: reakcije A11-A14**

- **Kod:** `razmisli` (A11), `veselje` (A12), `razocaranje` (A13), `pobjeda` (A14) u `animacije.py`.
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

- **A17**: `za_racunalo(korijen, racunalo, stolica)` + `tipkaj_racunalo(korijen, kadar, trajanje)`.
  - Stolica ide pred tipkovnicu i okrene se prema ekranu. Lik sjedne naprijed (`na_rubu`), a sjedalo smije pod stol dok trbuh ne dođe 1,5 cm do ruba stola.
  - Stol je predubok za kratke ruke, pa se računalo (tipkovnica s ekranom) primakne rubu stola, najviše do 5 cm od ruba. U probi je primaknuto 22 cm za sva tri lika.
  - Mjere (107 / 100 / 104): rame iznad tipki 8 / 33 / 45 cm, šaka od ramena 0,87 / 0,86 / 0,81 ruke, doseg šaka 0 cm. Mali lik sjedi nisko, tipkovnica mu je gotovo u visini ramena (naš stil).
  - Tipkanje: šake naizmjence kucaju (digne se 0,55 kuglice, malo u stranu), povremeno stanka kao da čita; usta ravna.
- **A16**: `drzi_stup(korijen, stup, ruka, smjer)` + `disi(..., njihanje=1.0)`.
  - Novi KT: `BU_Stup` → `KT_Stup` (os stupa na podu, `rub` = polumjer). Lik stane uz stup, šaka iznad ramena (0,64 ruke), malo van i naprijed.
  - Njihanje vozila je opcija petlje A01: trup se naginje naprijed-natrag (valovi 3 s i 1,3 s) i u stranu (2,2 s i 0,9 s), do oko 3°. Isto se može koristiti i za putnike koji sjede.
  - Mjere: šaka ostaje na stupu kroz cijelo njihanje (5 cm od osi = polumjer stupa 2 cm + kuglica), doseg 0 cm.
  - Bus (18. 12.): okomitih stupova sada 6 (bilo 20), viseće ručke zasebni objekti `BU_Rucka` (6 komada, ishodište u osi šipke). Njišu se same (`bus_unutra.njisi_rucke`, krivulja Noise, naprijed-natrag do ~4°, u stranu ~1,5°), u svakom kadru i svaka u svom ritmu.
  - SC_04 (vlak) nema stupova; za stajanje u vlaku treba rukohvat (npr. na vrhu naslona) ili stup u kitu VL.
- **A19** (dodano 18. 12. na Kresimirov zahtjev): `pogledaj_okolo(korijen, kadar, trajanje)` - nasumično jedan od tri pokreta iz `POGLEDI`: "prozor" (okrene glavu ~32° i zagleda se, trepne), "brzi" (oči ustranu, glava 10°), "prati" (glava 38° pa prati nešto što prolazi). Nasumično lijevo/desno, razmak 1,2-3 s. Ide preko disanja (njegove ključeve glave unutar pogleda zamijeni). U `FILM_04_Bus_Stup.blend` (sada 8 s).
- **Datoteke:** `FILM_03_Ured_Racunalo.blend` (4 s, tri lika za tri stola, kamere sa strane) i `FILM_04_Bus_Stup.blend` (4 s, tri lika na stupovima, kamere 16:9 i 9:16).

**18. 12. 2026 - korak 6: prijelazi A05a/b (sjeda / ustaje) i A08a/b (vadi / sprema mobitel)**

- **A05a** `stani_pred(korijen, sjedalo, mjesto)` + `sjeda(korijen, sjedalo, mjesto, kadar)`: lik stoji leđima uz prednji rub sjedala. Korijen je već na točki sjedala, a cijela poza je pomaknuta naprijed u prostoru kostura, pa se korijen ne pomiče. Ključevi: stoji (0) → čučne, trup naprijed 24°, ruke naprijed (0,4) → sjedne na rub, stopala još na mjestu (0,72) → sjedi kao A04 (1,0).
- **A05b** `ustaje(korijen, kadar)`: obrnuto - stopala se prvo privuku (0,3), trup naprijed (0,62), uspravi se pred sjedalom (1,0).
- **A08a** `vadi_mobitel(korijen, kadar, ruka=R)`: ruka ode do džepa uz kuk (0,3), mobitel izraste iz šake (0,3-0,45), obje ruke ga dignu u A06 i glava se spusti (1,0). Prije vađenja mobitel ima mjerilo 0 (ne vidi se).
- **A08b** `spremi_mobitel(korijen, kadar, ruka=R)`: obrnuto - mobitel u ruku i do džepa (0,6), nestane (0,75), ruke uz tijelo, glava gore (1,0).
- Ruke za vrijeme sjedanja prate trup (`_ruke_uz_tijelo`), jer su IK ciljevi šaka na korijenu, a ne na trupu.
- **Proba** `proba_klupa.py` → `FILM_05_Park_Klupa.blend` (10 s, klupa u parku SC_07): stoje → sjednu → izvade mobitel → tipkaju → spreme → ustanu, likovi pomaknuti za 0,4 s. Doseg šaka i stopala na kadrovima stajanja, sjedenja i s mobitelom: najviše 0,5 cm.
- Klupa `KO_Klupa` ima samo **dva mjesta** (x ±0,4; odluka 18. 12.: likovi su široki). U `FILM_05_Park_Klupa.blend` sjede 107 i 104, a 100 stoji uz kraj klupe: gleda okolo (A19), stojeći izvadi mobitel, tipka jednom rukom i spremi ga.

### Korak 7 (19. 12.): A18 maše, A03 čeka

- `mase(korijen, kadar, 1.2, ruka="R")` (A18): slobodna ruka se digne uz glavu, mahne tri puta, glava se nagne u stranu, izraz veseo. Ruka mora biti prazna.
- `ceka(korijen, kadar, 3.0, ruka="L", ulica=točka)` (A03): zapešće ispred prsa i pogled na njega ("sat", bez sata - stilizirano), uzdah, pogled niz ulicu (okret glave do 40°, lice ostaje vidljivo). Izraz neutralan → pospan.
- Lik s mobitelom: `disi` zvati po odsječcima (do `vadi_mobitel`, pa od njegova kraja) - disanje preko cijelog filmića nosi ključeve glave iz mirne poze i glava ne gleda u ekran (ispravak 19. 12., mali 107 u FILM_06).
- **Lik koji stoji uvijek na `AN.tlo(x, y)`** (zraka odozgo kroz sve mreže i instance, likovi se ne broje), nikad na ručno upisanu visinu: 19. 12. likovi u FILM_06 stajali su na kolniku 10 cm iznad tla. Provjera: `provjeri_glavu.py -- <lik> --tlo` (razmak stopala do tla u cm).
- `_Reakcija(..., mobitel=False)`: ista pomoćna klasa za reakcije praznih ruku.
- **Proba** `proba_stajaliste.py` → `FILM_06_Stajaliste_Ceka_Mase.blend` (10 s, SC_01): 100 dvaput čeka bus, 104 mahne pa čeka, 107 tipka, spremi mobitel i mahne. Doseg šaka i stopala najviše 0,1 cm. Lik za mjerilo iz SC_01 (104) proba zamijeni novim.

### Korak 8 (19. 12.): A09 pokazuje mobitel, A10 gleda u tuđi

- `pokazi_mobitel(korijen, drugi, kadar, 1.5)` (A09): mobitel se okrene ekranom prema očima drugoga i pruži prema njemu (u dosegu), glava i oči prema drugome, izraz veseo. Vrati `(kraj, ekran u svijetu)` - ekran je točka za A10. Kratke ruke (107): okrenuti mobitel drži samo bliža ruka, druga ode u krilo.
- `gledaj_tudji(korijen, tocka, kadar, 1.5, nagib=5, susjedi=[...])` (A10): nagne se prema tuđem ekranu i pogleda ga - iznenađen, pa smijeh. **Glave se ne smiju dotaknuti**: nagib trupa i okret glave biraju se tako da glava ostane izvan glava susjeda (kugla oko glave sa šeširom, provjereno kroz cijelu reakciju). Susjed na kauču odmah do pokazivača zato samo pogleda očima i malo glavom.
- **Proba** `proba_dva.py` → `FILM_07_Kauc_Pokazuje.blend` (8 s, SC_05): 104 pokaže mobitel 107, 107 i 100 pogledaju; zatim 107 pokaže svoj mobitel 104. Doseg šaka i stopala 0 cm.

### Korak 9 (19. 12.): A15 pije kavu

- `salica_pred(korijen, salica, ruka, stol=stol)`: šalica (instanca `UL_Salica`) na ploču stola ispred lika, drška prema ruci; visina ploče izmjerena s `tlo()`. Šalica je **1,8 x veća** od stvarne (kao mobitel: prava je uz velike glave likova nevidljiva).
- `pije_kavu(korijen, salica, kadar, 2.5, ruka="R")` (A15): ruka uzme šalicu za dršku, digne je pod usta pa na usta nagnutu 38°, lik otpije (glava malo natrag, oči zatvorene), vrati šalicu na isto mjesto; izraz zadovoljan. Kratke ruke: šalica u pijenju ide bliže ramenu dok je ruka ne dosegne.
- Slobodne ruke za stolom: `_ruke_uz_tijelo(kor, naprijed=0.3)` (u krilu).
- Ispravak 19. 12. (Kresimir): **tanjurić ostaje na stolu** (kit: `UL_Salica` = `UL_SalicaBez` + `UL_Tanjuric`; `salica_pred` razdvoji instancu), **mali** sjedne naprijed s nogama spuštenim ispod stola (`noge="na_rubu"`), **debeli se odmakne zajedno sa stolicom** dok mu trbuh ne izađe iz ploče: `odmakni_od_stola(kor, stolica, stol, noge=...)` (provjera: nijedan vrh tijela bez ruku u ploči stola). Šalica stoji barem polumjer tanjurića + 1 cm od tijela; ako je predaleko za ruku, lik se pri uzimanju nagne naprijed (107: 25°, 100: 9°). Doseg šaka 0-1,3 cm.
- **Proba** `proba_kava.py` → `FILM_08_Terasa_Kava.blend` (7 s, SC_03, četvrtasti stol sprijeda): 107 i 100 sjede jedan nasuprot drugome i naizmjence piju. Doseg ruke sa šalicom 0-0,9 cm (100: 1,9 cm), slobodne ruke u krilu 1-2 cm.

### Korak 10 (19. 12.): A02 hoda

- `hoda(korijen, put, kadar, korak=None, trajanje_koraka=0.32)` (A02): lik hoda po putu (točke u svijetu sa z = tlo). Tragovi stopala naizmjence D/L; stopalo na tlu stoji na svom tragu (**ne klizi: izmjereno 0 mm**) dok drugo zakorači po luku; korijen je između stopala i okreće se u smjer puta (i na zavoju); trup poskakuje i uvija se ±4°, ruke se njišu suprotno nogama; na kraju stopala jedno uz drugo. Korak 0,8 duljine noge (kratke noge -> brz ritam).
- Put po tlu: `tlo(x, y, iznad=0.6)` - bez `iznad` tlo pod nadstrešnicom je njezin krov (104 je u prvoj probi hodao po krovu).
- **Proba** `proba_hod.py` → `FILM_09_Plocnik_Hod.blend` (11,5 s, SC_01): 107 prođe pločnikom slijeva nadesno, 104 dođe zdesna i skrene pod nadstrešnicu, 100 čeka bus (A03). Doseg šaka i stopala 0-0,4 cm.

## 8. Datoteke (svaka proba i filmić sprema svoj .blend)

**Modeli su povezani, ne kopirani** (19. 12.): svaki kit je u `kompleti/kitovi/<KIT>.blend` (PR, KO, UL, IN, AE, BU, DB, EK, KU, KH, PK, UR, VL; s točkama kontakta), a scene, filmići i probe ga povezuju (Link). **Ispravak modela = `bash gradi_kit.sh UL_Kit`** (oko 5 s po kitu) - svaka scena i filmić vidi ispravak čim se otvori (otvorenu: File > Revert); scene i filmove ne treba obnavljati. `kitovi.py` gradi kit (`-- gradi <KIT>`) i u otvorenoj datoteci zamijeni lokalne kopije kitova povezanima (`-- povezi`); `run_scena.py` to radi sam nakon gradnje scene. `obnovi_sve.sh` samo kad se mijenja raspored scene ili proba.

Pravilo od 18. 12. 2026: svaka skripta probe ili filma prije rendera zove `animacije.spremi_blend(ime, kamere)`.
Način `spremi` napravi samo datoteku, bez rendera. Sve skripte su u `kompleti/`.

| Skripta (`kompleti/`) | Pokreće se na | .blend (`kompleti/`) | Sadržaj |
|---|---|---|---|
| `proba_animacije.py` | SC_05_Living_Room.blend | `PROBA_A04_A06_Kauc.blend` | tri građe sjede na kauču i drže mobitel (poza), 6 kamera |
| `proba_stolica.py` | SC_10_Office.blend | `PROBA_A04_Stolica_Ured.blend` | uredske stolice: 107 na rubu, 104 savijena koljena |
| `proba_film.py` | SC_05_Living_Room.blend | `FILM_01_Kauc_Tipkanje.blend` | 5 s disanja i tipkanja (L, R, 2), kamere 16:9 i 9:16 preko ramena |
| `proba_reakcije.py` | SC_05_Living_Room.blend | `FILM_02_Kauc_Reakcije.blend` | 8 s: tipkanje, razmišljanje, veselje, razočaranje, pobjeda; 16:9 i 9:16 |
| `mjere_likova.py` | - | - | ispis mjera svih likova (građa, noga, ruka, visina) |
| `provjeri_video.py` | - | - | veličina i broj kadrova MP4 filmića u `renderi/` |
| `proba_racunalo.py` | SC_10_Office.blend | `FILM_03_Ured_Racunalo.blend` | A17: 4 s tipkanja na računalu, tri lika za tri stola |
| `proba_stup.py` | SC_02_Bus_Interior.blend | `FILM_04_Bus_Stup.blend` | A16: 4 s stajanja uz stup s njihanjem, 16:9 i 9:16 |
| `proba_klupa.py` | SC_07_Park.blend | `FILM_05_Park_Klupa.blend` | A05a/b + A08a/b: 10 s, sjednu, izvade mobitel, tipkaju, spreme, ustanu |
| `proba_stajaliste.py` | SC_01_City_Bus_Stop.blend | `FILM_06_Stajaliste_Ceka_Mase.blend` | A03 + A18: 10 s, čekaju bus, mašu |
| `proba_dva.py` | SC_05_Living_Room.blend | `FILM_07_Kauc_Pokazuje.blend` | A09 + A10: 8 s, pokazuju mobitel, gledaju u tuđi |
| `proba_kava.py` | SC_03_Cafe_Terrace.blend | `FILM_08_Terasa_Kava.blend` | A15: 7 s, dva lika piju kavu |
| `proba_hod.py` | SC_01_City_Bus_Stop.blend | `FILM_09_Plocnik_Hod.blend` | A02: 11,5 s, dva lika hodaju pločnikom |
| `obnovi_sve.sh` | - | sve SC_*.blend i probe | obnova svih scena i filmova bez rendera (nakon izmjene kita) |
| `provjeri_kuce.py` | bilo koja scena | - | preklapaju li se susjedne kuće (z-fighting pročelja) |
| `proba_biljka.py` | SC_05_Living_Room.blend | - | biljka DB_Biljka_Mala izbliza (tegla, grančice) |
| `provjeri_gpu.py` | bilo koja scena | - | engine, uzorci i GPU na kojem EEVEE crta |

Pokretanje, npr.: `blender -b SC_05_Living_Room.blend --python proba_reakcije.py -- spremi` (ili `slike` / `film`).
Kamere spremljene datoteke zapisane su u svojstvu scene `kadrovi`. Slike ekrana su vezane relativno (`//../ekrani/`).

Render (18. 12. 2026): EEVEE na RTX 5070 (provjera: `kompleti/provjeri_gpu.py`). Probne skripte (`proba_*.py`) i njihove `.blend` datoteke imaju 16 uzoraka po slici. Scene SC_01-SC_10 i završni filmići ostaju na 64 - prije završnog rendera u spremljenoj probi vratiti Render › Sampling › Render na 64.

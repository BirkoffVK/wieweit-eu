# Video-Sprint – Pregled i pravila (V-00)

> **Podjela uloga od 19. 12. (večer, Kresimir):** brojevi 100, 104 i 903 u sprintovima ostaju **imena uloga** (srednji, cura, mali). Glume ih novi likovi iz LKU-a (duže noge, razmaknutije ruke): uloga 104 = **lik 127** (1,41, bez jakne), uloga 100 = **lik 100** (novi izvoz, 1,27), uloga 903 = **lik 107** (0,97, uši tuljci). Skripte epizoda: `LIK = {uloga: broj}` pri uvozu. Boje i materijali mijenjaju se po liku u skripti epizode (materijali `L3_<broj>_Majica/_Hlace/...`).

**Napisano:** 19. 12. 2026.
**Što je ovo:** sprintovi za izradu kratkih filmova „Wie weit?" (vrsta B, zabavne mikropriče) iz Blendera. Jedan sprint = jedna priča iz fonda.
**Tko izvodi:** Claude (Opus) u zasebnoj sesiji. Kresimir pregledava slike i filmiće i odlučuje.
**Pročitaj prije svakog sprinta:** ovaj dokument od početka do kraja, zatim sprint priče.

Sprint priče je dovoljan da se krene, ali ne zamjenjuje kod: prije prve skripte pročitaj `kompleti/animacije.py` (popis funkcija) i jednu postojeću probu, npr. `kompleti/proba_drugi1.py`.

---

## 1. Izvori

| Što | Gdje |
|---|---|
| Fond priča (ideja, jezgra, napomene) | `A_Doku/AA_Strategija/wie-weit-filmovi-fond-prica.md` |
| Strategija (postupak u poglavlju 6, format u poglavlju 7) | `A_Doku/AA_Strategija/wie-weit-strategija-kratkih-filmova.md` |
| Popis asseta za AI-jeve | `A_Doku/AA_Strategija/wie-weit-filmovi-popis-asseta-i-animacija.md` |
| Katalog animacija (šifre, stanje izrade, datoteke) | `A_Doku/AB_Art/blender/oglas/KATALOG_ANIMACIJA.md` |
| Popis rekvizita i pravila izrade modela | `A_Doku/AB_Art/blender/oglas/POPIS_REKVIZITA.md` |
| Skripte, scene, kitovi | `A_Doku/AB_Art/blender/oglas/kompleti/` |
| Likovi (izvoz iz LKU-a) | `C:\B_U_26\LKU\A_Art\Likovi3\blend\lik3_<broj>.blend`, uvoz `lik3_uvezi.uvezi_lika(broj)` |
| Lice (izrazi, namig, treptaj, uši) | `C:\B_U_26\LKU\A_Tools\blender\AK\gradnja\lik3_lice.py` |

Ako se sprint i fond razlikuju, vrijedi sprint (noviji je). Ako se sprint i kod razlikuju, vrijedi kod: javi razliku u izvještaju.

## 2. Sprintovi

Broj sprinta = stalni broj priče = oznaka epizode (`V-07` = priča 7 = `EP07`). Brojevi se ne mijenjaju. Odložene priče (15, 18, 19, 22) nemaju sprint.

| Sprint | Priča | Scena | Likovi | Cijena | Ovisi o |
|---|---|---|---|---|---|
| V-00a | Zajedničke geste (A57, A178, potpisi likova) | SC_05 | 100, 104, 903 | niska | – |
| V-01 | Prečac kroz grmlje | SC_07 | 100, 104 | niska | V-00a |
| V-02 | Kočenje u vlaku | SC_04 | 903 + sporedni | niska | V-00a |
| V-03 | Koraci u autobusu | SC_02 | 100, 104 | niska | V-00a |
| V-04 | Nestanak iza monitora | SC_10 | 903 | srednja | – |
| V-05 | Petlja na terasi | SC_03 | 104, 903 | bez novoga | – |
| V-06 | Skok preko lokve | SC_07 | 100 | niska | V-00a |
| V-07 | Tajming tostera | SC_09 | 100, 903 | niska | V-00a (samo A57) |
| ~~V-08~~ | ~~Mlaz fontane~~ - izbačeno 20. 12. (nije moguće u stvarnom svijetu) | - | - | - | - |
| V-09 | Polica u vlaku | SC_04 | 104, 903 | niska | V-00a |
| V-10 | Labirint stupića | SC_08 | 100, 104 | niska | V-00a |
| V-11 | Pješački prijelaz | SC_01 | 100, 104 | srednja | V-00a |
| V-12 | Mjesto za TV | SC_05 | 100, 903 | niska | V-00a |
| V-13 | Nepogrešivi strijelac | SC_10 | 100 | niska do srednja | V-00a |
| V-14 | Gost za šankom | SC_06 | 903, 104 | niska | – |
| V-16 | Samo još jedan vagon | nova kulisa | 100 | srednja | – |
| V-17 | Ekspres bez napretka | SC_08 | 100, 104 | srednja | – |
| V-20 | Savršena kapa | SC_05 | 903, 104 | niska do srednja | – |
| V-21 | Posljednja kapa | SC_05 | 100 | srednja | V-00a, V-20 |
| V-23 | Čudovište na zidu | SC_05 | 100 | niska do srednja | V-00a |

### Predloženi redoslijed (prijedlog, odlučuje Kresimir)

1. **V-05** – sve postoji, pa se na njoj provjeri cijeli postupak do animatica.
2. **V-00a** – geste koje treba 13 priča.
3. Niska cijena: V-09, V-10, V-01, V-13, V-14, V-23, V-06, V-02, V-12, V-07, V-03.
4. Srednja cijena: V-04, V-20, V-11, V-16, V-17.
5. V-21 (nakon V-20).

Sprintovi se rade jedan po jedan. Dvije sesije smiju raditi usporedno samo na različitim scenama i bez zajedničkih izmjena u `animacije.py`.

## 3. Što sprint isporučuje

Sprint završava **animaticom jezgre od 10 s** i čeka odobrenje (strategija, poglavlje 6, koraci 2–4). Završni render i duže verzije nisu dio sprinta.

| Isporuka | Naziv |
|---|---|
| Skripta epizode | `kompleti/epNN_<kratko>.py` (npr. `ep05_petlja_na_terasi.py`) |
| Spremljena scena s animacijom | `kompleti/EPNN_<Mjesto>_<Sadrzaj>.blend` |
| Probne slike | `kompleti/renderi/epNN_<kadar>_<sličica>.png` |
| Animatic | `kompleti/renderi/EPNN_10s_H01_C01_9x16_INT_animatic.mp4` |
| Izvještaj | odjeljak „Izvještaj" na dnu sprinta |

Postojeće datoteke `FILM_01`–`FILM_14` i `PROBA_*` su probe animacija; ne diraju se i ne nastavlja se njihov niz brojeva.

**Nakon odobrenja (novi zadatak, ne ovaj sprint):** završni render sa 64 uzorka, kadar 16:9, verzije 20 s i 30 s, druga udica i završetak (H02, C02), zvuk, naslovnica.

## 4. Postupak u svakom sprintu

Svaki sprint ima tri koraka. Nakon svakog koraka: brojke iz skripte, nekoliko slika, dvije rečenice o tome što je proba pokazala. Zatim sljedeći korak.

1. **Scena i rekviziti** – preslagivanje scene, novi modeli, kamera 9:16. Slike praznog kadra s likovima u početnoj pozi.
2. **Radnja** – animacija likova i predmeta po tablici jezgre. Slike ključnih sličica.
3. **Animatic** – filmić 9:16, 16 uzoraka, 50 % rezolucije. Provjera čitljivosti bez zvuka.

Ako korak pokaže da priča u tom obliku ne radi (npr. oči se ne vide iznad monitora), ne nastavljaj po svaku cijenu. Predloži stilizirano rješenje i pokaži ga slikom. Neobičan izgled likova je naš stil, ne mana koju treba ispraviti prema stvarnosti.

## 5. Tehnička pravila

### 5.1. Pokretanje

- Blender: `"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"`, uvijek u pozadini (`-b`). Kresimirov otvoreni Blender se ne dira.
- Obrazac: `blender -b SC_xx_<ime>.blend --python epNN_<kratko>.py -- slike|film|spremi [pct]`
  - `spremi` = samo `.blend`, bez rendera; `slike` = nekoliko PNG-ova; `film` = MP4.
  - Način `film` imaju `proba_film.py` i `proba_reakcije.py` (FFMPEG); odatle ga preuzmi.
- Skripta epizode učita osnovnu scenu i sprema **svoju** datoteku `EPNN_*.blend` pozivom `AN.spremi_blend(ime, KAM)` prije rendera. Osnovne scene `SC_01`–`SC_10` se ne prepisuju.
- Svaka skripta, i pomoćna (mjerenje, provjera), sprema se u `kompleti/`. Ništa ne ostaje samo u privremenoj mapi.
- Slike ekrana su vezane relativno (`//../ekrani/`).

### 5.2. Mjere i vrijeme

- Svijet likova: `MJ = KT.MJ = 0,686`. Koordinate u skriptama scena su u jedinicama modela, u svijetu se množe s `MJ`. Vozila trebaju × 1,82.
- 24 sličice u sekundi (provjeri `AN._fps()`): 10 s = sličice 001–240. Sekunde u sličice: `1 + AN._kadrovi(sek)`.
- Likovi: 903 mali (0,86 m, ruka 0,23 m, noga 0,19 m), 100 srednji (1,17 m), 104 veliki (1,32 m, ruka 0,44 m). Točne mjere: `kompleti/mjere_likova.py`.
- 19. 12. (Kresimir): mali lik je **903** umjesto 107, jer 107 nema ušiju (potpis A175). 903 je jedini mali lik s ušima (`kompleti/mjere_likova_usi.py`); iste je visine i duljine ruke kao 107. Sva tri lika Kresimir će kasnije ponovno raditi.
- **Sve mjere scena u sprintovima izračunate su iz skripti i nisu izmjerene u sceni.** Prvi korak svakog sprinta ih mjeri.

### 5.3. Likovi i animacije

- Šaka je kuglica, bez prstiju. Predmet u ruci je vezan za kraj podlaktice i namjerno povećan (mobitel oko 2 puta, šalica 1,8 puta).
- Animacije su naše Python funkcije na kosturu Pawn3. Nikad Mixamo ni tuđe animacije.
- Funkcija vraća sličicu na kojoj je gotova, pa se animacije nižu. Stanje lika (`AN.stanje`) mora odgovarati početku sljedeće.
- Glave dvaju likova ne smiju se dotaknuti. Šaka i predmet u ruci nikad u tijelu lika ni u ploči stola: zadnji korak je `AN.popravi_sudare(korijen)`.

Funkcije po šifri (provjeri potpis u kodu prije korištenja):

| Šifra | Funkcija |
|---|---|
| A01 stoji i diše (opcija: njihanje vozila) | `AN.disi` |
| A02 hoda | `AN.hoda(korijen, put, kadar)` |
| A03 čeka, gleda na sat | `AN.ceka` |
| A04 sjedi | `AN.sjedni` |
| A05a sjeda / A05b ustaje | `AN.stani_pred` + `AN.sjeda` / `AN.ustaje` |
| A06 drži mobitel, A07 tipka | `AN.drzi_mobitel`, `AN.tipkaj` |
| A08a vadi / A08b sprema mobitel | `AN.vadi_mobitel`, `AN.spremi_mobitel` |
| A13 razočaranje, A14 pobjeda | `AN.razocaranje`, `AN.pobjeda` |
| A15 pije kavu | `AN.salica_pred` + `AN.pije_kavu` |
| A16 drži se za stup | `AN.drzi_stup` |
| A17 tipka na računalu | `AN.za_racunalo` + `AN.tipkaj_racunalo` |
| A18 maše | `AN.mase` |
| A20 okrene se prema cilju | `AN.okreni_se` |
| A22 gleda kroz prozor | `AN.gleda_kroz_prozor` |
| A26 odloži / A27 uzme mobitel sa stola | `AN.odlozi_mobitel`, `AN.uzmi_mobitel` |
| A31 vuče kovčeg | `AN.hoda(..., zauzeta="R")` + `AN.vuci_kofer` |
| A36 slegne ramenima, A37 zaustavi se | `AN.slegne_ramenima`, `AN.zaustavi_se` |
| A174 pogled u zadanu točku | `AN.gledaj(korijen, tocka)` |
| A175 mrda ušima | `lik3_lice.mrdni_usima(rig, kadar)` |

Lice (`lik3_lice`):

| Šifra | Poziv |
|---|---|
| F01 neutralan, F02 veseo, F03 zadovoljan, F04 smijeh, F05 tužan, F06 iznenađen | `izraz(rig, ime, kadar)` s imenima `neutralan`, `veseo`, `zadovoljan`, `smijeh`, `tuzan`, `iznenadjen` |
| F12 namig | `namigni(rig, kadar, strana="L")` – namiguje oko **bliže kameri** |
| F13 treptaj | `trepni(rig, kadar, trajanje=6)` – spori treptaj lika 104 je duže trajanje |
| F09 razmišlja, F15 podignute obrve | nisu u `izrazi3.json`; pogledaj kako ih slaže `AN.razmisli` i `lik3_lice.obrve` |

### 5.4. Novi modeli

- Model ide u modul svog kita (`park.py` → `PK_Kit`, `kuhinja.py` → `KH_Kit` …; popis u `kitovi.py`). Gradi se samo taj kit: `bash gradi_kit.sh PK_Kit`.
- **`obnovi_sve.sh` se nikad ne pokreće bez pitanja.** Ako misliš da treba, reci zašto i čekaj „da".
- Prije gradnje pročitaj „Pravila izrade modela" u `POPIS_REKVIZITA.md`. Nikad dvije plohe u istoj ravnini, ni skrivene.
- Nakon gradnje `provjeri_zfight.py` mora javiti 0. Nakon postavljanja scene `provjeri_zfight_scena.py` mora javiti 0. Kod skaliranog korijena provjera ide na kopiji s primijenjenim mjerilom (`primijeni_mjerilo.py`).
- Predmet koji lik dira treba točku kontakta `KT_*` u `kontakti.py`.
- Preslagivanje scene samo za jednu priču radi se u skripti epizode, ne u modulu scene.

### 5.5. Provjere koje skripta ispisuje

- Doseg šaka i stopala (`AN.provjera(korijen)`): ispod 1 cm.
- Klizanje stopala na tlu pri hodu: 0 mm po sličici (obrazac mjerenja je u `proba_drugi1.py`).
- Sudari šake i predmeta s tijelom i stolom kroz cijeli film: 0.
- Skok na spoju dviju animacija: nema.

Prolaske kroz namještaj i čitljivost gledamo na slikama.

### 5.6. Provjera priče (prije predaje animatica)

- Bez zvuka i teksta razumije se što je lik procijenio i što se dogodilo.
- U prvih 1–1,5 s kadar pokazuje nešto neobično.
- Lice glavnog lika je vidljivo u okomitom kadru; ništa važno nije u gornjih ni donjih 15 % kadra.
- Potpis lika se vidi na veličini mobitela (namig lika 100, spori treptaj lika 104, uši lika 903).
- Kraj je obrat ili nagrada, ne slijeganje ramenima (osim u priči 6).

### 5.7. Čista bijela scena (verzija 2, 19. 12. 2026., Kresimir)

Vrijedi za sve scene i sve epizode, i za već izvedene (EP01, 05, 06, 09, 10, 13, 14, 23).

- **U sceni ostaju samo objekti koji se u priči stvarno koriste:** ono na čemu likovi stoje, sjede ili hodaju, predmeti koje diraju ili gledaju, i ono bez čega se priča ne razumije (grm, lokva, toster, polica, monitor …). Popis za svaku priču je u odjeljku „Čista scena" njezina sprinta.
- **Smiju ostati nužni pomoćni objekti:** tlo ili pod ispod likova, zid ili ploha iza lica kad je potrebna (npr. za sjenu u EP23), kamere, svjetla, prazni ciljevi i kontaktne točke `KT_*`.
- **Sve ostalo ide van:** dekoracija, cvijeće i biljke, slike, natpisi i reklame, oprema vozila i prostorija koju nitko ne koristi (ostala sjedala, rukohvati, prtljažnici, stolovi, lampe, police). Primjer: u vlaku ostaje samo sjedalo na kojem je mali lik i ono što njegova priča traži.
- **Boja:** svi objekti scene, i predmeti u rukama likova, dobivaju jedan bijeli neutralni materijal `EP_Bijelo` (Base Color oko 0,9 / 0,9 / 0,9, Roughness 0,6, bez teksture i sjaja). **U boji su samo naši likovi.** Ako se bijeli predmet ne razlikuje od podloge (lokva na tlu, mlaz vode, sjena na zidu), smije biti svjetlo siv ili proziran, ali bez boje.
- **Kako:** u skripti epizode. Sve što nije na popisu sakriti za render i prikaz (`hide_render`, `hide_viewport`) ili ga ne učitati iz kita; materijale objekata koji ostaju zamijeniti materijalom `EP_Bijelo`. Osnovne scene `SC_01`–`SC_10` i kitovi se ne mijenjaju.
- **Provjera:** skripta ispisuje popis vidljivih objekata koji nisu likovi, kamere ni svjetla; on mora odgovarati popisu „Čista scena" iz sprinta. Slika praznog kadra pokazuje samo bijele objekte s tog popisa.

## 6. Likovi

| Lik | Građa | Osobnost | Stalni potpis |
|---|---|---|---|
| 100 | srednja | samouvjeren: siguran je u svoju procjenu, a rezultat ga iznenadi | namigne (F12) neposredno prije pogreške |
| 104 | velika | smiren i metodičan: uspije ondje gdje drugi kompliciraju | sporo treptanje (F13) i zadovoljan izraz (F03) |
| 903 | mala | rastresen i znatiželjan: pažnju mu odvuče detalj | mrda ušima (A175) kad ga nešto zaokupi ili obraduje |

Jedan lik ima jednu osobnost u svim filmovima. (Priča 8, jedina s obrnutim ulogama, izbačena je 20. 12.)

## 7. Šifre novih pokreta

Šifre su dodijeljene 19. 12. 2026. i upisane u katalog i u popis asseta kao „planirano". Jedna šifra = jedan pokret, zauvijek.

| Šifra | Pokret | Izrađuje | Koriste |
|---|---|---|---|
| A57 | Potvrdno klimanje glavom (postojeća šifra iz kataloga) | V-00a | sve priče s gestom, samostalno V-07 |
| A178 | Gesta odmjeravanja: ruka prema cilju, jedno oko zatvoreno, kratko kimanje | V-00a | V-01, 02, 03, 06, 08, 09, 10, 11, 12, 13, 21, 23 |
| A179 | Poseže za predmetom izvan dosega | V-02 | V-02 |
| A180 | Pusti rukohvat, zanjiše se i ponovno uhvati | V-03 | V-03 |
| A181 | Naginje se u stranu sjedeći da bolje vidi | V-12 | V-12 |
| A182 | Baca ili ispušta mali predmet iz šake | V-13 | V-13 |
| A183 | Hoda po pokretnoj traci | V-17 | V-17 |
| A184 | Pritišće poklopac podlakticama | V-21 | V-21 |
| A45 | Skakanje (postojeća šifra) – samo faze zamaha i doskoka, bez leta | V-06 | V-06 |

Bez nove šifre (proširenje postojeće funkcije parametrom): jače njihanje i trzaj vozila (A01), čekanje sjedeći (A03), ustajanje uz odmicanje stolice (A05b), hod preko rubnika (A02), jedan kratki mah (A18), vožnja na traci stojeći (A01 + pomak korijena).

Predmeti koji se sami kreću (tost, kuglica, mobitel, pauk, mlaz, kapa) nisu animacije lika i nemaju šifru A.

Zatreba li pokret kojeg ovdje nema: uzmi prvu slobodnu šifru iz kataloga (sada **A185**) i isti dan je upiši u katalog, u popis asseta i u ovu tablicu.

## 8. Dokumentacija isti dan

Čim se nešto izradi, isti dan se upisuje:

1. `KATALOG_ANIMACIJA.md`: stanje šifre, opis u poglavlju 7 (Stanje izrade), redak u poglavlju 8 (Datoteke).
2. `wie-weit-filmovi-popis-asseta-i-animacija.md`: animacija, rekvizit ili scena prelazi u „gotovo".
3. `POPIS_REKVIZITA.md`: novi model.
4. Sprint: odjeljak „Izvještaj" i redak „Stanje" na vrhu.
5. Fond priča: samo ako se priča promijenila (npr. druga uloga, drugi kraj).

## 9. Ostala pravila

- Komunikacija na hrvatskom.
- Git samo za čitanje. Ništa se ne commita ni ne pusha; to radi Kresimir.
- Radi samo ono što sprint traži. Kad sprint završi, javi stanje i čekaj.
- Ispravke koje Kresimir sam gleda u Blenderu ne renderiraj: spremi `.blend` i reci koju datoteku otvoriti (Numpad 0, Space).
- Ne pokreći prettier na postojećim datotekama.
- U nazivima i tekstovima razdjelnik je „-", ne „·".

## 10. Oblik izvještaja

Na dnu svakog sprinta, nakon izvedbe:

```
## Izvještaj

- Napravljeno:
- Datoteke:
- Izmjereno (doseg, klizanje, sudari, z-fight):
- Odstupanja od sprinta i zašto:
- Što proba pokazuje o priči:
- Pitanja za Kresimira:
```

# Video-Sprint – Pregled i pravila (V-00)

> **Od 22. 12. 2026.** opća pravila i postupak su u skillovima `.claude/skills/video-*` (glavni: `video-produkcija`). Ovaj dokument ostaje kao povijest i
> detaljna podloga; gdje se razlikuju, vrijede skillovi.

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

Funkcije po šifri (20. 12. 2026.: **šifra je u imenu funkcije**, `AN.<šifra>_<ime>`; puni popis s parametrima: `kompleti/animacije3.json` ili `AN.ANIMACIJE`; provjeri potpis u kodu prije korištenja):

| Šifra | Funkcija |
|---|---|
| A01 stoji i diše (opcija: njihanje vozila) | `AN.A01_disi` |
| A02 hoda | `AN.A02_hoda(korijen, put, kadar)` |
| A03 čeka, gleda na sat | `AN.A03_ceka` |
| A04 sjedi / A04b odmakne stolicu pri sjedanju za stolom | `AN.A04_sjedni` / `AN.A04b_odmakni_od_stola` |
| A05a sjeda / A05b ustaje | `AN.stani_pred` + `AN.A05a_sjeda` / `AN.A05b_ustaje` |
| A06 drži mobitel, A07 tipka | `AN.A06_drzi_mobitel`, `AN.A07_tipkaj` |
| A08a vadi / A08b sprema mobitel | `AN.A08a_vadi_mobitel`, `AN.A08b_spremi_mobitel` |
| A09 pokazuje mobitel, A10 gleda u tuđi | `AN.A09_pokazi_mobitel`, `AN.A10_gledaj_tudji` |
| A11 razmišlja, A12 veselje, A13 razočaranje, A14 pobjeda | `AN.A11_razmisli`, `AN.A12_veselje`, `AN.A13_razocaranje`, `AN.A14_pobjeda` |
| A15 pije kavu | `AN.salica_pred` + `AN.A15_pije_kavu` |
| A16 drži se za stup | `AN.A16_drzi_stup` |
| A17b sjedne za računalo + A17 tipka | `AN.A17b_za_racunalo` + `AN.A17_tipkaj_racunalo` |
| A18 maše, A19 pogleda okolo | `AN.A18_mase`, `AN.A19_pogledaj_okolo` |
| A20 okrene se prema cilju | `AN.A20_okreni_se` |
| A22 gleda kroz prozor | `AN.A22_gleda_kroz_prozor` |
| A26 odloži / A27 uzme mobitel sa stola | `AN.A26_odlozi_mobitel`, `AN.A27_uzmi_mobitel` |
| A31 vuče kovčeg | `AN.A02_hoda(..., zauzeta="R")` + `AN.A31_vuci_kofer` |
| A36 slegne ramenima, A37 zaustavi se | `AN.A36_slegne_ramenima`, `AN.A37_zaustavi_se` |
| A45 skok: zamah / A45b doskok | `AN.A45_skok_zamah` / `AN.A45b_skok_doskok` |
| A57 kimne | `AN.A57_kimni` |
| A146 nosi, A147 podigne, A148 spusti kutiju (predmet) | `AN.A146_nosi_predmet`, `AN.A147_podigni_predmet`, `AN.A148_spusti_predmet` |
| A174 pogled u zadanu točku | `AN.A174_gledaj(korijen, tocka)` |
| A175 mrda ušima | `lik3_lice.mrdni_usima(rig, kadar)` (LKU) |
| A178 gesta odmjeravanja | `AN.A178_odmjeri` |
| A179 poseže, A180 pusti stup, A181 nagne se u stranu | `AN.A179_posegni`, `AN.A180_pusti_stup`, `AN.A181_nagni_se_u_stranu` |
| A182 baci / A182b predmet u šaci | `AN.A182_baci` / `AN.A182b_u_saci` |
| A183 hoda po traci / A183b stoji na traci | `AN.A183_hoda_na_traci` / `AN.A183b_pomakni_s_trakom` |
| A184 pritisne poklopac / A184b poklopac odskoči | `AN.A184_pritisni_poklopac` / `AN.A184b_odskoci_poklopac` |
| A185 popne se na kutiju, A186 siđe, A187 propne se na prste | `AN.A185_penji_se_na`, `AN.A186_sidji_s`, `AN.A187_propni_se` |
| A188 trzaj vozila, A189 spori treptaj (104) | `AN.A188_trzaj`, `AN.A189_spori_treptaj` |
| A190 odmakne se / A191 primakne se sa stolicom | `AN.A190_odmakni_se_od_stola`, `AN.A191_primakni_se_stolu` |

Pomoćno bez šifre (`alati.py`, dostupno i kao `AN.`): `tlo`, `rig_od`, `stani_pred`, `tocka_pred`, `salica_pred`, `popravi_sudare`, `spremi_blend`, `provjera`. Stara imena (`AN.hoda`) rade samo za Arhivu - nove skripte ih ne koriste.

Lice (`lik3_lice`):

| Šifra | Poziv |
|---|---|
| F01 neutralan, F02 veseo, F03 zadovoljan, F04 smijeh, F05 tužan, F06 iznenađen | `izraz(rig, ime, kadar)` s imenima `neutralan`, `veseo`, `zadovoljan`, `smijeh`, `tuzan`, `iznenadjen` |
| F12 namig | `namigni(rig, kadar, strana="L")` – namiguje oko **bliže kameri** |
| F13 treptaj | `trepni(rig, kadar, trajanje=6)`; spori treptaj lika 104 je A189 `AN.A189_spori_treptaj` |
| F09 razmišlja, F15 podignute obrve | nisu u `izrazi3.json`; pogledaj kako ih slaže `AN.razmisli` i `lik3_lice.obrve` |


### 5.3a. Emocije (20. 12. 2026., Kresimir - EP13)

Svaka emocija koju priča pokazuje mora imati izraz lica (bez izraza emocija ne postoji). Emocija se ne slaže ručno iz
`lik3_lice.izraz`, nego iz tablice:

- Tablica: `kompleti/emocije.json` - 11 emocija (20. 12. dodani `razmislja`, `zadovoljan`, `znatizeljan`) × 3 stupnja (`slab`, `srednji`, `jak`), parametri analogni (realni broj min…max):
  `obrve_visina`/`obrve_nagib` (-1,5…1), `kapci` (-1 širom … 1 zatvoreno), oblici usta `usta_*` (0…1, miješaju se, zbroj ≤ 1),
  `pogled_x/y`, `pogled_kolutanje`, `glava_nagib` (±25°), `glava_odmahivanje` (0…30°), `glava_trzaj` (0…20°), `usi` (0…1).
  Ista tablica je u igri (LKU `emocije3.json`, sprint L3-19) - mijenja se u oba.
- Poziv (`import emocije as EM`):
  `EM.emocija(korijen, ime, stupanj, od=kadar, do=kadar, cilj=točka, prijelaz=5, glava=True)` - `glava=False` dok lik hoda, nosi ili se penje (samo lice, ne smeta pokretu); izraz dosegne puni oblik za `prijelaz`
  sličica i drži se do `do`; `cilj` = kamo gleda (oči, glava). Kolutanje očima počinje na `od + 2`, odmahivanje glavom
  svakih 0,4 s, uši preko `mrdni_usima`.

| Emocija | Kad | Što ga čini (stupanj jak) |
|---|---|---|
| `neutralan` | mirno | ravna usta |
| `razocaran` | promašaj, ne uspije | tužna usta, unutarnje obrve gore, pogled dolje, glava dolje i lijevo-desno, kolutanje |
| `fokus` | cilja, koncentrira se | obrve dolje, kapci pritvoreni, mala usta, kratki trzaj glave |
| `ljut` | drugi neuspjeh | obrve skroz dolje (-1,4/-1,5), namrštena (tužna) usta, trzaj i odmahivanje, uši |
| `rezigniran` | odustao, "eto ti" | tužna + ravna usta, pogled gore, glava gore, kolutanje |
| `veseo` | uspjeh | otvorena + široka usta, obrve gore, glava gore, uši |
| `odusevljen` | veliki uspjeh | otvorena usta, oči širom, obrve skroz gore |
| `iznenadjen` | neočekivano | usta "o", oči širom, obrve gore, trzaj glave |

Pravila:
- **U filmovima uvijek `jak`** (Kresimir 20. 12.: „slabe nam ne pokazuju ništa"). `slab` i `srednji` samo ako se izričito traži (npr. lice preko cijelog kadra).
- **Ljutnja nikad s `usta_otvorena`/`usta_siroki`** - to su osmijesi i izraz postaje veseo (EP13, 192. sličica).
- Emocija ima tijek: jedna se pretapa u drugu i ide uz pokret tijela (EP13: razočaran → fokus → ljut → rezigniran,
  počeci na 79 / 121 / 172 / 271).
- Lice mora biti vidljivo dok traje emocija (kamera, okret lika).
- **Obrve:** likovi Lik3 zasad nemaju mrežu obrva (samo kost); `clean_epizoda.py` ih privremeno dodaje u čistoj sceni.
  Kad LKU L3-19 da obrve svim likovima, privremene se miču, a filmovi prelaze na `lik3_lice.emocija`.
### 5.4. Novi modeli

- Model ide u modul svog kita (`park.py` → `PK_Kit`, `kuhinja.py` → `KH_Kit` …; popis u `kitovi.py`). Gradi se samo taj kit: `bash gradi_kit.sh PK_Kit`.
- **`obnovi_sve.sh` se nikad ne pokreće bez pitanja.** Ako misliš da treba, reci zašto i čekaj „da".
- Prije gradnje pročitaj „Pravila izrade modela" u `POPIS_REKVIZITA.md`. Nikad dvije plohe u istoj ravnini, ni skrivene.
- Nakon gradnje `provjeri_zfight.py` mora javiti 0. Nakon postavljanja scene `provjeri_zfight_scena.py` mora javiti 0. Kod skaliranog korijena provjera ide na kopiji s primijenjenim mjerilom (`primijeni_mjerilo.py`).
- Predmet koji lik dira treba točku kontakta `KT_*` u `kontakti.py`.
- Preslagivanje scene samo za jednu priču radi se u skripti epizode, ne u modulu scene.
- Model koji ima finalnu verziju (`KATALOG_FINALNIH.md`) dorađuje se samo u `blender/oglas/finalni/`, ne u modulu kita (5.9).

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

### 5.8. Režija, kretanje, glava i kadar (20. 12. 2026., Kresimir - EP14)

Vrijedi za sve scene. Nastalo na EP14 (`V-14-Gost-za-sankom.md`), primjeri i povijest u `Primjedbe-pregled-scena.md`.

**Režija i trajanje**

1. **Scena traje 20-30 s: najjače oružje, najjača reakcija u najmanje vremena.** Nema šetnji bez smisla; svaka sekunda nosi radnju ili reakciju.
2. **Emocije uvijek `jak`** (vidi 5.3a). `slab` i `srednji` se na udaljenosti kamere ne vide.
3. **Svaki korak glavnog lika ima svoju emociju** (dođe, ne uspije, sjeti se, napor, veselje, razočaranje, oduševljenje). Dok lik hoda, nosi ili se penje: samo lice (`glava=False`).
4. **Lik koji promatra nikad ne stoji u jednoj emociji.** Na njegovu licu čita se svaki pogled i postupak glavnog lika. Luk (EP14): ne uspije - razočaran, smisli nešto - zamišljen, uspije korak - veseo, opet ne uspije - razočaran, novi pokušaj - znatiželjan, uspjeh - oduševljen. Između toga kratki odgovori na poglede.
5. **Komunikacija očima ima svoj scenarij**, napisan prije skripte: tko koga gleda i kada, i što drugi odgovori (namig, osmijeh, iznenađenje). Kad lik shvati rješenje, prvo pogleda u njega, pa u drugog lika, pa krene; dok ide, gleda cilj. Promatrač glavom i očima prati glavnog lika cijelo vrijeme.
6. **Pokušaj se vidi, ne reže**: bez rezova i bez teleporta; pomagala (kutije, stolice) su u sceni od početka i lik ih donese.

**Kretanje**

7. **Lik uvijek ide najkraćim putem.** Ostatak pokreta (dizanje i spuštanje predmeta, penjanje, silazak) prilagodi se mjestu i smjeru u kojem se lik zatekne: predmet se diže i spušta i postrance; na kutiju se penje sa strane i usput okrene (A197), silazi u stranu licem kamo dalje ide (A198). Kad pokret ne odgovara mjestu, radi se nova animacija s novom šifrom (poglavlje 7), ne dulji put.
8. **Raspored predmeta služi najkraćem putu** (EP14: druga kutija zakrenuta 90°, pa je lik nosi natrag istim putem i spusti točno na mjesto).
9. **Okret nikad u jednoj ili dvije sličice**; okret na mjestu najviše oko 8°/sličici (180° oko 1,75 s). Strožu granicu (2°/sl.) ne zadavati: daje petlje (EP14: 26 m hoda umjesto 8 m).
10. **Predmet u rukama** je ispred lika (stražnja ploha 3-4 cm ispred trbuha), ne ulazi u lika, okreće se s njim; s predmetom se lik okreće od prepreke, ne kroz nju; dok nosi, trup se lagano gega (A146).
11. **Lik ne prolazi kroz predmete** (pult, kutije); pri penjanju stopalo se prvo digne iznad ruba, stopalo na plohi ne klizi i ne tone (A185-A187, A197, A198).

**Glava i kadar**

12. **Glava bez trzaja:** više izvora ključeva na istoj kosti (pogled, emocije, disanje, dizanje predmeta) daje skokove. Na kraju skripte svakom liku `zagladi_kost(lik, "glava", 1, KRAJ, najvise=...)` (alati.py; glavni lik ~6°/sl., promatrač ~3°/sl.).
13. **Pogled u lika sa strane:** glava se okrene do 70° (`A174_gledaj(..., najvise=70)`), ostatak oči.
14. **Kadar se računa, ne pogađa:** iz cijelog filma (svaka 3. sličica) sve bitno mora biti u kadru (oba lica, glavni lik cijeli, predmeti radnje) uz rub 5 %, i kamera što bliže; u okomitom kadru granica je obično širina.

### 5.9. Finalni modeli (21. 12. 2026., Kresimir)

Filmovi izabrani za finale (`Video -2 krug/`: EP13, EP14, EP20, EP25 i `Video-Karte/EP24_Karta_Pod.blend`) ne vuku
modele iz kitova i skripti epizoda nego iz **`blender/oglas/finalni/`**. Katalog sa šiframa, imenima i putanjama:
**`blender/oglas/KATALOG_FINALNIH.md`**.

- **Što ulazi u finalni film:** samo likovi i objekti s kojima lik nešto radi, bijela podna ploha (sjene, dodir s tlom)
  i jedan visoki bijeli zid istih karakteristika, odmaknut od scene, da je pozadina u kadru uvijek ista. Mjesta radnje
  nema.
- **Šifre:** `FL<broj lika>` (likovi 100, 107, 127), `FP001…` (predmeti), `FK01…` (karte). Jedan model = jedna datoteka
  `<ŠIFRA>_<Naziv>.blend`; dijelovi se zovu `<ŠIFRA>_<Dio>`. Sljedeće slobodne: vidi katalog, poglavlje 1.
- **Jedan model = jedna skripta:** `<ŠIFRA>_<Naziv>.py` pored modela ga gradi (modeliranje kodom); samo ona piše
  model, svi ostali ga povezuju. Gradnja: `kompleti/finalni.py -- gradi <ŠIFRA>`; stara verzija ide u `finalni/Arhiva/`.
- **Dorada:** modeliranje i materijali rade se samo u skripti finalnog modela. Ishodište, os naprijed, glavne mjere i imena
  dijelova se ne mijenjaju (animacije ovise o njima). Jezik materijala (likovi mat vinil, dugme i vozila sjajna
  plastika) ide u finalni model, ne više u `kvaliteta.py`.
- **Povlačenje:** objekt u epizodi ostaje svoj (položaj, animacija), a geometrija i materijali su povezani iz finalne
  datoteke - ispravak se vidi u svakoj epizodi čim se otvori. Iznimka su dijelovi s oblicima (usta likova): kopiraju se
  iz finalnog pri svakom povezivanju, a animacija usta ostaje epizodi. Makete vozila u EP24 povlače cijelu kolekciju
  vozila (dijete `<maketa>_Model`).
- **Kitovi:** `kitovi.py gradi` nakon gradnje uzima finalni model za objekte iz tablice Veze (stupac Kit, Aktivno = da).
  Danas: `KU_Sank` (FP006), `EK_Tablet` i `EK_Tablet_Ekran` (FP011). Tanjurić, kofer i stolić ulaze u kit tek nakon
  dorade (sad se kit verzije razlikuju od filmskih).
- **Automatski:** `clean_epizoda.py`, `kvaliteta.py` i skripte epizoda EP13/14/20/24/25 pozivaju `finalni.povezi()`. Ručno:
  `blender -b <epizoda>.blend --python kompleti/finalni.py -- povezi spremi`.
- **Provjera:** `blender -b --factory-startup --python kompleti/finalni.py -- provjeri` mora javiti „U REDU“.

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
| A199 | Stavi kapu sa stola na glavu (obje ruke) | V-20 | V-20 (cura, mala kapa) |
| A200 | Baci kapu na glavu (kratke ruke, velika kapa) | V-20 | V-20 (mali, velika kapa) |
| A173 | Trči (i s maketom u rukama) | V-24 | V-24 (sva tri lika) |
| A201 | Pritisne veliko dugme | V-24 | V-24 (sva tri zajedno) |
| A176 | Padne naprijed na koljena i ruke | V-33 | V-33 |
| A177 | Gura velik predmet objema rukama | V-26 | V-26, V-32 |
| A202 | Gurne ili pritisne jednom rukom | V-25 | V-25, V-26, V-29, V-30, V-33 |
| A203 | Ruke na usta | V-25 | V-25 |
| A204 | Ruke na glavu | V-32 | V-32 |
| A205 | Pokrije oči | V-32 | V-32 |
| A206 | Trzne se | V-25 | V-25, V-26, V-30, V-32 |
| A207 | Potapše predmet | V-25 | V-25, V-28 |
| A208 | Popravi kapu | V-26 | V-26 |
| A209 | Poskakuje na mjestu | V-27 | V-27, V-30 |
| A210 | Raširi se sjedeći | V-28 | V-28 |
| A211 | Klikne daljinskim | V-28 | V-28 |
| A212 | Visi na ručki | V-32 | V-32 |
| A213 | Premjesti predmet rukom | V-31 | V-31 |
| A45 | Skakanje (postojeća šifra) – samo faze zamaha i doskoka, bez leta | V-06 | V-06 |

Bez nove šifre (proširenje postojeće funkcije parametrom): jače njihanje vozila (A01), čekanje sjedeći (A03), hod preko rubnika (A02), jedan kratki mah (A18). Šifru su 20. 12. dobili: trzaj vozila A188, odmicanje i primicanje stolice A190 i A191, stajanje na traci A183b, kutije i penjanje A146-A148 i A185-A187.

Predmeti koji se sami kreću (tost, kuglica, mobitel, pauk, mlaz, kapa) nisu animacije lika i nemaju šifru A.

Zatreba li pokret kojeg ovdje nema: uzmi prvu slobodnu šifru iz kataloga (vidi katalog, pravilo šifri) i isti dan je upiši u katalog, u popis asseta i u ovu tablicu.

**Šifra u imenu funkcije (20. 12. 2026., Kresimir - "posebno važno, pravilo projekta"):** nova animacija je funkcija `@sifra("A192")` + `def A192_<ime>(...)` u `kompleti/animacije.py`; jedna šifra = jedna funkcija; dijelovi iste animacije dobivaju slovo (A45/A45b); kombinacija postojećih (npr. dvije kutije = A185 dvaput) nije nova šifra. Pomoćno bez pokreta ide u `kompleti/alati.py`. Isti ključ vrijedi u Unityju (LKU `Animacije3.A192_<Ime>`, sprint L3-20) - 1:1. Pravila u cijelosti: `KATALOG_ANIMACIJA.md`, poglavlje 0.

## 8. Dokumentacija isti dan

Čim se nešto izradi, isti dan se upisuje:

1. `KATALOG_ANIMACIJA.md`: stanje šifre, opis u poglavlju 7 (Stanje izrade), redak u poglavlju 8 (Datoteke).
2. `wie-weit-filmovi-popis-asseta-i-animacija.md`: animacija, rekvizit ili scena prelazi u „gotovo".
3. `POPIS_REKVIZITA.md`: novi model.
4. Sprint: odjeljak „Izvještaj" i redak „Stanje" na vrhu.
5. Fond priča: samo ako se priča promijenila (npr. druga uloga, drugi kraj).
6. Nova ili promijenjena animacija: `blender -b --factory-startup --python kompleti/provjeri_katalog.py` mora javiti „U REDU“, zatim `izvoz_sifri.py` (`animacije3.json` za Unity) i pregled u `Video-Animacije-pregledi/` (`pregled_animacija.py -- <šifra>`).
7. Novi ili dorađeni finalni model: izmjena njegove skripte i `finalni.py -- gradi <ŠIFRA>`, redak u `KATALOG_FINALNIH.md` (Modeli i Veze, Stanje), zatim `kompleti/finalni.py -- provjeri` mora javiti „U REDU“.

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

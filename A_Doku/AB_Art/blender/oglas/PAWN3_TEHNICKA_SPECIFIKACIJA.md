# Pawn3 – tehnička specifikacija lika, kostura i IK-a (stanje 19. 12. 2026.)

Namjena: podloga za razgovor o promjeni mreže Pawn3 prema „Mixamo-ready“ građi. Opisuje **stvarno stanje** koda i
izmjerenih datoteka, ne plan. Animacije ostaju naše (`kompleti/animacije.py`), Mixamo služi samo kao mjerilo
konstrukcijske ispravnosti.

Izvori:

- gradnja lika i kostura: `C:\B_U_26\LKU\A_Tools\blender\AK\gradnja\lik3_iz_profila.py` (Sprint L3-03, lice L3-09/L3-11)
- T-poza i izvoz FBX: `...\gradnja\lik3_poze.py` (L3-10)
- izrazi lica: `...\gradnja\lik3_lice.py` (L3-09…L3-13, tablica `Assets/_Project/Resources/Likovi3/izrazi3.json`)
- uvoz u scenu: `...\gradnja\lik3_uvezi.py`
- animacije: `wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/animacije.py`, točke kontakta `kontakti.py`, katalog `KATALOG_ANIMACIJA.md`
- izmjereno u Blenderu 5.2 na `A_Art/Likovi3/blend/lik3_100.blend` (z), `lik3_104.blend` (v), `lik3_107.blend` (s)

---

## 1. Tijek nastanka

1. Unity (LKU): lik se oblači, izvozi se profil `A_Art/Likovi3/profili/lik3_<B>.json` (građa, kosa, oprema na sidrima, boje, lice).
2. Blender: `lik3_iz_profila.py` gradi lik receptom `recepti/Z05/gradje3.py` (isti low-poly dijelovi kao u igri),
   slaže opremu i lice na sidra, dodaje kostur, sprema `A_Art/Likovi3/blend/lik3_<B>.blend` i
   `A_Art/Likovi3/tpoza/lik3_<B>_tpoza.fbx`.
3. Scena oglasa: `lik3_uvezi.uvezi_lika(B)` (append kolekcije `Lik3_<B>`) → `(korijen, rig)`; animacije su Python funkcije
   koje pišu ključne kadrove na kontrolne kosti.

## 2. Građe i mjere

Tri građe (`gradja`): **z**, **v**, **s**. Jedinice = Blender jedinice „svijeta likova“ (rekviziti se množe s `KT.MJ = 0,686`).
Lik gleda **−Y**, lijeva strana (`_L`) je **+X**, Z gore. Skala korijena i rigova = 1.

| | s (107) | z (100) | v (104) |
|---|---|---|---|
| visina (najviši vrh mreže) | 0,855 | 1,189 | 1,332 |
| `noga` (kuk→koljeno→gležanj) | 0,185 | 0,275 | 0,355 |
| `ruka` (rame→lakat→šaka) | 0,232 | 0,362 | 0,439 |
| kuk (glava `natkoljenica`) z | 0,240 | 0,335 | 0,415 |
| rame (glava `nadlaktica`) z | 0,470 | 0,730 | 0,890 |
| vrat (glava `glava`) z | 0,540 | 0,800 | 0,960 |
| duljina kosti `glava` (= promjer glave) | 0,310 | 0,350 | 0,340 |
| glava / visina | **36 %** | **29 %** | **26 %** |
| kuk / visina | **28 %** | **28 %** | **31 %** |
| mreža: dijelova / vrhova (s opremom) | 19 / ≈5.700 | 21 / 5.890 | 24 / 7.149 |

Za usporedbu: odrasli čovjek (i tipični Mixamo lik) ima glavu ≈ 13 % visine i kuk ≈ 50 % visine. Pawn3 je „chibi“:
velika glava, kratke noge (0,19–0,36), kratke ruke.

## 3. Mreža (geometrija)

- **Segmentirani kruti dijelovi, bez skinninga.** Svaki dio je zaseban objekt vezan na kost
  (`parent_type = 'BONE'`): `body`, `head`, `arm_L/R`, `forearm_L/R`, `leg_L/R`, `shin_L/R`, `shoe_L/R`.
- **0 vertex grupa, 0 modifikatora** na svim dijelovima. Ništa se ne savija – dijelovi se samo zakreću s kostima.
- Zglobovi (rame, lakat, kuk, koljeno, gležanj) su **preklopi zasebnih ljuski**, nema kontinuirane mreže ni petlji bridova na zglobu.
- **Šaka** je kuglica unutar mreže `forearm_*` (dio podlaktice), bez prstiju i bez kosti zgloba (odluka 18. 12.).
- **Stopalo** = mreža `shoe_*` na kosti `stopalo_*`; nema kosti prstiju.
- Nema vrata kao geometrije: glava sjedi na trupu.
- Oprema (ruksak, bolero, suknja, kape…) i kosa: zasebne mreže na **sidrima** (`L3_<B>_ANCHOR_<ime>`, prazni objekti
  vezani na dijelove tijela) ili na glavi – kruto, bez savijanja (suknja se ne savija s nogama).
- Lice: zasebni dijelovi na kostima lica (oči, zjenice, kapci, obrve, nos, uši, usta). **Usta** imaju 7 shape keyeva
  (`osmijeh` je osnovni, + ravna, tuzna, otvorena, o, siroki, mala); tri vrste usta (`crta`, `usne`, `zubi`).
- Materijali: majica / rukavi / hlače / kosa / oči / obrve dobivaju boju iz profila (`L3_<B>_Majica` …).

## 4. Kostur `L3_<B>_RIG`

Armatura je dijete korijena `L3_<B>` (prazni objekt s mjerama), ishodište = tlo između stopala.
Sve kosti su ravne linije između točaka izmjerenih na dijelovima tijela u stojećem stavu.

### 4.1 Kosti tijela (deform = True, ali bez vertex grupa – vežu mreže kao roditelj)

| kost | roditelj | spojena | od → do | napomena |
|---|---|---|---|---|
| `korijen` | – | | (0,0,0) → +Y 0,20 | „root“ na tlu; animacije ga gotovo ne diraju (pomiče se objekt korijena) |
| `tijelo` | korijen | ne | ishodište mreže `body` (≈ kuk) → vrat | **jedina kost trupa**: zdjelica + kralježnica + prsa u jednom |
| `glava` | tijelo | da | vrat → +Z 2×polumjer glave | nema kosti vrata |
| `nadlaktica_L/R` | tijelo | ne | rame → lakat | nema ključne kosti (clavicle) |
| `podlaktica_L/R` | nadlaktica | da | lakat → sidro `hand_*` | kraj kosti = središte šake; nema kosti `saka` |
| `natkoljenica_L/R` | tijelo | ne | kuk → koljeno | nogama je roditelj trup (nagib trupa nosi i bokove) |
| `potkoljenica_L/R` | natkoljenica | da | koljeno → gležanj | |
| `stopalo_L/R` | potkoljenica | ne | gležanj → 0,10 naprijed, do 0,012 iznad tla | nema kosti prstiju |

**Stav mirovanja (rest pose):** noge ravne i okomite; **ruke vise koso prema van** (nije T ni klasična A-poza):
nadlaktica i podlaktica u istom pravcu, ≈ 30° od okomice (s), 24° (z), 17° (v). Lakat i koljeno u mirovanju su ispruženi.

### 4.2 IK ciljevi (deform = False, roditelj `korijen`)

| kost | položaj u mirovanju | upravlja |
|---|---|---|
| `IK_saka_L/R` | središte šake, rep 0,08 prema −Y | lancem nadlaktica + podlaktica |
| `IK_stopalo_L/R` | isto kao `stopalo_*` | lancem natkoljenica + potkoljenica; rotacija stopala |

### 4.3 Ograničenja (constraints)

- `podlaktica_L/R`: **IK** → `IK_saka_*`, `chain_count = 2`, **bez pole targeta**.
- `potkoljenica_L/R`: **IK** → `IK_stopalo_*`, `chain_count = 2`, **bez pole targeta**.
- `stopalo_L/R`: **Copy Rotation** ← `IK_stopalo_*`.
- Donja kost lanca je **šarka**: `lock_ik_y = lock_ik_z = True`, samo X uz granice
  lakat 0°…+160° (+ = šaka naprijed), koljeno −160°…0° (− = koljeno naprijed).
- Gornja kost lanca (nadlaktica, natkoljenica) je slobodna u sve tri osi – smjer lakta/koljena određuje rješavač
  (umjesto pole targeta).
- **Početni zakret** u stojećem stavu: lakat +30°, koljeno −30° (`rotation_euler.x`). Bez njega ispružen ud na IK cilj
  se ne savije (rješavač nema smjer). `lik3_poze.stav()` ga vraća.
- `rotation_mode` kostiju: XYZ (Euler); `lik3_poze.t_poza()` za nadlaktice koristi kvaternion.

### 4.4 Kosti lica (djeca `glava`, isti kostur na svakom liku, duljina 0,03)

`oko_L/R` > `zjenica_L/R`, `kapak_L/R`; `obrva_L/R`, `nos`, `usta`.
Lokalno: X = bočno, Y = gore (duž kosti), Z = van iz lica.

- pogled: `zjenica_*.location` (x, y) u granicama `rig["pogled"]`; oči bez zjenice (tockice, ovali) vise na `zjenica_*` pa se cijelo oko pomiče
- treptaj/namig: `kapak_*.scale.y` (otvoreno `0,18` = `rig["kapak_otvoren"]`, zatvoreno ≈ 0,001)
- obrve: pomak i nagib kosti `obrva_*` (`OBRVA_HOD 0,012·S`, `OBRVA_KUT 0,35 rad`)
- usta: shape keyevi mreže `rig["usta"]`
- uši: vezane na `glava`, „mrdanje“ zakretom
- mjerilo lica `rig["S"]` = polumjer glave / 0,18

### 4.5 Podaci na objektima

- korijen `L3_<B>`: `profil` (JSON), `broj`, `gradja`, `noga`, `ruka`, `visina`; animacije dodaju `stanje_tijelo`
  (`stoji`/`sjedi`/`hoda`), `ruka_L`, `ruka_R` i mjere `m_dno`, `m_straga`, `m_sprijeda`, `m_saka` (čitaju se iz mreže trupa i podlaktice).
- rig: `oci`, `kapci`, `pogled`, `S`, `usta`, `usta_vrsta`, `kapak_otvoren`.

## 5. Kako animacije upravljaju likom

Animacije **ne čitaju ni ne pišu rotacije udova**; poza se radi gotovo samo ovim kanalima:

| kanal | što | tipična upotreba |
|---|---|---|
| objekt `L3_<B>` | location, rotation_euler | položaj u sceni, smjer hoda, okret |
| `tijelo` | location + rotation | sjedanje (spušta se i ide natrag), nagib, poskakivanje u hodu, uvijanje |
| `glava` | rotation | gledanje, kimanje (ograničeno, npr. najviše 28°) |
| `IK_saka_L/R` | location (+ rotation) | doseg do točaka kontakta `KT_*`, mobitel, šalica, stup, mahanje |
| `IK_stopalo_L/R` | location + rotation | hod (trag stopala ne klizi), sjedenje, skok |
| kosti lica + shape keyevi usta | | izrazi (`lik3_lice.py`) |
| `nadlaktica_*` | samo **čitanje** glave kosti (rame) | izračun dosega: cilj šake se skrati na ≤ 0,93–0,97 × `ruka` |

Pomoćne funkcije: `_kost_na(rig, kost, točka, rot)` postavlja `pose_bone.matrix` u prostoru armature;
`kljuc()` piše ključeve; `_mjere()` mjeri lika iz mreže; sve mjere skaliraju se mjerama lika, pa ista funkcija radi za
sve građe (provjera na najmanjem 903 i najvećem 902). Predmeti u ruci vežu se za kraj podlaktice (nema kosti šake).

## 6. T-poza i izvoz (L3-10)

`lik3_poze.izvezi_tpozu(rig)`: IK utjecaj 0, kosti tijela na nulu (noge ravne, okomite), nadlaktice zakrenute
najkraćim putem do vodoravno (L = +X, R = −X), sve mreže (s licem, kapci otvoreni) → **jedna mreža bez kostura i bez
težina** → FBX (`axis_forward='-Z'`, `axis_up='Y'`, `FBX_SCALE_ALL`, bez animacije). Nakon izvoza lik se vraća u stav.
Taj FBX je danas jedini „vanjski“ oblik lika (npr. ulaz za Mixamo auto-rigger).

## 7. Razlike prema „Mixamo-ready“ liku (za raspravu)

Činjenice koje iz gornjeg slijede; nisu odluke.

| tema | Pawn3 danas | tipičan Mixamo-ready lik |
|---|---|---|
| mreža | ≈ 20 zasebnih krutih ljuski, preklopi na zglobovima | jedna kontinuirana mreža (ili malo dijelova), zatvorena na zglobovima |
| deformacija | kruto vezanje dijelova na kosti, 0 vertex grupa | skin: vertex grupe s glatkim težinama |
| petlje na zglobovima | nema (zglob = preklop) | 2–3 petlje bridova na ramenu, laktu, zapešću, kuku, koljenu |
| stav mirovanja | ruke koso prema van (17–30° od okomice), lakat ispružen | T-poza (ruke vodoravno) ili A-poza ≈ 45°, noge malo razmaknute |
| proporcije | glava 26–36 % visine, kuk 28–31 % | glava ≈ 13 %, kuk ≈ 50 %; auto-rigger kod chibi građe često krivo postavi markere (brada, prepone) |
| trup | jedna kost `tijelo` | Hips → Spine → Spine1 → Spine2 → Neck → Head |
| rame | nema clavicle | LeftShoulder (clavicle) |
| šaka | kuglica u podlaktici, nema kosti | LeftHand (+ prsti ili „no fingers“ razina) |
| stopalo | `stopalo` bez prstiju | LeftFoot + LeftToeBase |
| imena | hrvatska (`nadlaktica_L`) | `mixamorig:LeftArm` itd. |
| IK | ugrađen u rig (šarka + granice, bez pole) | Mixamo daje samo FK kostur; IK se dodaje sam |
| lice | 10 kosti + shape keyevi usta, dijelovi odvojeni | nije dio Mixamo standarda (oči/usta obično ostaju zasebne mreže) |
| odjeća | krute mreže na sidrima | skinirana s tijelom |

Posljedice za naše animacije ako se prijeđe na skinirani lik s „ljudskim“ kosturom:

- **Kontrolni kanali (odjeljak 5) mogu ostati isti** ako novi kostur zadrži `korijen`, kost trupa koja nosi noge
  (ili Hips kao njezin ekvivalent), `glava`, dvokoštane lance ruku i nogu te ciljeve `IK_saka_*` / `IK_stopalo_*`.
  Funkcije koje čitaju `nadlaktica_*.head` (rame) i duljine `natkoljenica` + `potkoljenica` trebale bi samo
  preslikavanje imena.
- Ako se trup razdijeli (Hips/Spine/Chest), `_kost_na(rig, "tijelo", …)` treba odlučiti koja kost preuzima pomak
  (Hips), a koja nagib (raspodjela po Spine kostima).
- Dodatna kost šake (`saka_*`) promijenila bi što je „kraj lanca“: IK cilj bi išao na zapešće, predmeti na kost šake;
  `m_saka` i dosezi (`0,93–0,97 × ruka`) računaju se danas od kraja podlaktice.
- Kod skinirane mreže `_mjere()` (leđa, trbuh, dno trupa iz vrhova mreže vezane na `tijelo`) i `popravi_sudare()`
  trebaju čitati deformiranu mrežu (evaluated) ili vertex grupe umjesto „djece kosti“.
- Lice (kosti + `lik3_lice.py` + `izrazi3.json`, zajedničko s Unityjem) neovisno je o tijelu i može ostati kakvo jest.
- Stav mirovanja u T- ili A-pozi promijenio bi početne zakrete IK-a (danas lakat +30°, koljeno −30°) i
  `lik3_poze.t_poza()`; IK cilj šake u mirovanju više ne bi bio uz tijelo nego na kraju vodoravne ruke.

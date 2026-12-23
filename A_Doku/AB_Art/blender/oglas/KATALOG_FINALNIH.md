# Katalog finalnih modela (21. 12. 2026.)

**Pravilo (Kresimir 21. 12. 2026.):** u finalnom videu nema mjesta radnje. Ostaju samo likovi i objekti s kojima lik
nešto radi, uz bijelu podnu plohu (sjene, dodir s tlom) i jedan visoki bijeli zid istih karakteristika, odmaknut od
scene, da kamera uvijek vidi istu bijelu pozadinu. Samo ono što ostaje u finalnom filmu dorađuje se modeliranjem i
materijalima. Dorađeni model vodi se ovdje, u `finalni/`, i **zamjenjuje** model u kitu i u epizodama: jednom dorađen,
svaka sljedeća upotreba uzima isti model. Tako gradimo svoj vizualni jezik i ne radimo isti posao dvaput.

Ovaj katalog je izvor istine za `kompleti/finalni.py`: skripta čita tablice 2 i 3. Nakon izmjene kataloga ili skripte modela:
`blender -b --factory-startup --python kompleti/finalni.py -- provjeri` mora javiti „U REDU“.

## 1. Kako radi

- **JEDAN MODEL = JEDNA SKRIPTA (Kresimir 21. 12. 2026.):** pored svake `<ŠIFRA>_<Naziv>.blend` stoji
  `<ŠIFRA>_<Naziv>.py` i **samo ona** gradi i piše taj model (modeliranje kodom, kao vozila). Dorada modela = izmjena
  te skripte pa ponovna gradnja: `blender -b --factory-startup --python kompleti/finalni.py -- gradi <ŠIFRA>`
  (ili `-- gradi sve`). Nitko drugi (skripte epizoda, kitova, vozila, `kvaliteta.py`) ne piše u `finalni/` niti
  mijenja finalni model u filmu - svi ga samo povezuju. Stara verzija pri svakoj gradnji ide u
  `finalni/Arhiva/<skupina>/<ime>_v<N>.blend`; u datoteci je tekst `FIN_META` (verzija, datum, sha skripte).
- **Alati:** `finalni/finalni_lib.py` - zamrznuta kopija `vozila_lib.py` (Gradnja: box, cyl, lathe …) + `zapisi()`,
  `uvezi_lik()`. Izmjene alata za kitove ne diraju finalne modele.
- **Gotova geometrija:** `zapisi()` zapeče modifikatore (rub, debljina, boolean) u mrežu, a povezivanje skida
  modifikatore geometrije s objekta u filmu i kitu - u filmu je točno ono što je u finalnoj datoteci.
- **Izvori v1:** predmeti i vozila - kod prenesen 1:1 iz skripti epizoda, kitova i `vozila/`; likovi - LKU
  (`lik3_<broj>.blend` iz profila) + obrve; karta FK01 - zamrznuta osnova `karte/izvor/FK01_osnova.blend` (lanac
  `s1_*.py` + `karta_dopune.py` ovisi o starim privremenim podacima; obris sačuvan u `karte/izvor/FK01_de_obris.json`).
- **Skripte epizoda** (EP13, EP14, EP20, EP24, EP25) prije spremanja zovu `finalni.povezi()`, pa i ponovno
  pokretanje daje zadnji finalni model. Maketa vozila sama dobije dijete `<maketa>_Model`.
- **Provjera:** `finalni.py -- provjeri` (katalog, skripta uz svaki model, „ZASTARIO“ ako je skripta mijenjana nakon
  gradnje); `finalni.py -- provjeri sve` uz to otvori filmove iz poglavlja 4 i kitove i javi lokalne kopije.

- **Mapa:** `blender/oglas/finalni/` sa skupinama `likovi/`, `predmeti/`, `karte/`. Jedan model = jedna `.blend`
  datoteka `<ŠIFRA>_<Naziv>.blend`, u njoj scena `<ŠIFRA>` i kolekcija `<ŠIFRA>_<Naziv>`.
- **Šifre:** `FL<broj lika>` (likovi, broj iz LKU-a), `FP001…` (predmeti), `FK01…` (karte). Šifra se ne mijenja i ne
  koristi ponovno. Sljedeće slobodne: **FP059**, **FK03**.
- **Imena u datoteci:** mreža (ili krivulja) svakog dijela zove se `<ŠIFRA>_<Dio>` (npr. `FP009_Kofer`, `FL100_head`).
  Po tom imenu epizode i kitovi povlače model.
- **Kako epizoda povlači model:** objekt u epizodi ostaje svoj (položaj, animacija, roditelj, vidljivost), a njegova
  geometrija i materijali se **povezuju** (Link) iz finalne datoteke. Ispravak u finalnoj datoteci vidi se u svakoj
  epizodi čim se otvori. Vozila na karti (makete) povlače cijelu kolekciju vozila kroz prazni objekt s instancom.
- **Kako kit povlači model:** `kitovi.py gradi <KIT>` nakon gradnje iz Pythona zamijeni geometriju objekata iz tablice 3
  (stupac Kit, Aktivno = da) finalnom (`finalni.povezi(kit=...)`), pa tek onda dodaje točke kontakta. Python model tog
  objekta tada služi samo kao rezerva. Zamjena u kitu uključuje se tek kad je finalni model dorađen (Aktivno = da);
  dok nije, kit zadržava svoj model.
- **Pri doradi modela (u njegovoj skripti) ne mijenjati:** ishodište, os naprijed i glavne mjere dijela (animacije u epizodama ovise o njima),
  imena dijelova `<ŠIFRA>_<Dio>`. Smije se: više ploha, zaobljeni rubovi, detalji, bolji materijali. Novi dio = novi
  red u tablici 3. Bez z-fightinga (`provjeri_zfight.py`), kao i za kitove.
- **Gdje se poziva automatski:** `clean_epizoda.py` (čista scena) i `kvaliteta.py` (render kopija) pozivaju
  `finalni.povezi()`; ručno: `blender -b <epizoda>.blend --python kompleti/finalni.py -- povezi spremi`.
- **Jezik materijala:** `kvaliteta.py` više ne mijenja povezane materijale; ono što je radila (likovi mat vinil,
  sjajna plastika dugmeta i vozila) prelazi u dorađene finalne materijale.

## 2. Modeli

| Šifra | Naziv | Skupina | Datoteka | Dijelovi | Izvor v1 (21. 12.) | Koristi | Stanje |
|---|---|---|---|---|---|---|---|
| FL100 | Srednji (100, panama) | likovi | `likovi/FL100_Srednji.blend` | `FL100_*` (25 dijelova, kostur L3_100_RIG) | EP13 clean | EP13, EP24, EP25, EP28, EP47, EP48, EP49 | dorađen 21. 12. (materijali, glatka glava); savitljivi trup (recept kompleti/trup3.py: kosti trbuh i prsa, 8 rezova, Armature) |
| FL107 | Mali (107, kosa i pletena kapa) | likovi | `likovi/FL107_Mali.blend` | `FL107_*` (26 dijelova) | EP14 clean | EP14, EP20, EP24, EP25, EP47, EP48 | dorađen 21. 12. (materijali, glatka glava) |
| FL127 | Cura (127, kosa) | likovi | `likovi/FL127_Cura.blend` | `FL127_*` (25 dijelova) | EP14 clean | EP14, EP20, EP24, EP49 | dorađen 21. 12. (materijali, glatka glava) |
| FL106 | Gost (106, duga sijeda kosa, naočale) | likovi | `likovi/FL106_Gost.blend` | `FL106_*` (kostur L3_106_RIG) | LKU lik 106 | EP42 | v1 (22. 12.), četvrti lik, savitljivi trup |
| FP001 | Koš za papir | predmeti | `predmeti/FP001_Kos.blend` | `FP001_Kos` | EP13 `EP13_Kos` | EP13 | dorađen 21. 12. (skripta v2) |
| FP002 | Papirnata kuglica | predmeti | `predmeti/FP002_Kuglica.blend` | `FP002_Kuglica_1`, `_2`, `_3` | EP13 `EP13_Kuglica_1…3` | EP13 | dorađen 21. 12. (skripta v3, žuti post-it) |
| FP003 | Kartonska kutija | predmeti | `predmeti/FP003_Kutija.blend` | `FP003_Kutija_1` (velika), `FP003_Kutija_2` (manja) | EP14 `EP14_Kutija_1, 2` | EP14 | dorađen 21. 12. (skripta v2) |
| FP004 | Muffin | predmeti | `predmeti/FP004_Muffin.blend` | `FP004_Kapica`, `FP004_Kosarica` | EP14 `EP14_Muffin_*` | EP14 | dorađen 21. 12. (skripta v2) |
| FP005 | Tanjurić | predmeti | `predmeti/FP005_Tanjuric.blend` | `FP005_Tanjuric` | EP14 `EP14_Tanjuric` | EP14, EP49 | dorađen 21. 12. (skripta v2) |
| FP006 | Šank | predmeti | `predmeti/FP006_Sank.blend` | `FP006_Sank` | KU_Kit `KU_Sank` | EP14 (kroz KU_Kit), SC_06 | v1 kopija, u kitu |
| FP007 | Kapa | predmeti | `predmeti/FP007_Kapa.blend` | `FP007_Kapa_Velika`, `FP007_Kapa_Mala` | EP20 `EP20_Kapa_*` | EP20 | v3 mala kapa jače plava (Gemini, 21. 12.) |
| FP008 | Stolić s knjigama | predmeti | `predmeti/FP008_Stolic.blend` | `FP008_Stolic` | EP20 `EP20_Stolic` (lokalna kopija DB_Stolic bez zdjele, niži) | EP20 | dorađen 21. 12. (skripta v2) |
| FP009 | Kofer | predmeti | `predmeti/FP009_Kofer.blend` | `FP009_Kofer`, `FP009_Rucka` | EP25 `EP25_Kofer_1`, `EP25_Rucka_1` | EP25 (4 kofera, boja = boja objekta) | dorađen 21. 12. (skripta v2) |
| FP010 | Veliko dugme | predmeti | `predmeti/FP010_Dugme.blend` | `FP010_Stalak`, `FP010_Rub`, `FP010_Dugme`, `FP010_Play` | EP24 `EP24_Dugme*`, `EP24_PlayZnak` | EP24 | dorađen 21. 12. (skripta v2) |
| FP011 | Tablet | predmeti | `predmeti/FP011_Tablet.blend` | `FP011_Tablet`, `FP011_Ekran` | EK_Kit `EK_Tablet`, `EK_Tablet_Ekran` | EP24, sve scene s EK_Tablet | v1 kopija, u kitu |
| FP012 | Stalak tableta | predmeti | `predmeti/FP012_StalakTableta.blend` | `FP012_Stalak` | EP24 `EP24_TabletStalak` | EP24 | dorađen 21. 12. (skripta v2) |
| FP013 | Moderni vlak | predmeti | `predmeti/FP013_ModerniVlak.blend` | kolekcija `FP013_ModerniVlak` (MV_*) | `scena_oglas_sve.blend` kolekcija ModerniVlak (gradi `vozila/moderni_vlak.py`) | EP24 (maketa 0,07) | v2 iz skripte |
| FP014 | Autobus | predmeti | `predmeti/FP014_Autobus.blend` | kolekcija `FP014_Autobus` (AB_*) | `scena_oglas_sve.blend` kolekcija Autobus (`vozila/autobus.py`) | EP24 (maketa 0,14), EP48 | v2 iz skripte |
| FP015 | Auto | predmeti | `predmeti/FP015_Auto.blend` | kolekcija `FP015_Auto` (AU_*) | `scena_oglas_sve.blend` kolekcija Auto (`vozila/auto.py`) | EP24 (maketa 0,2) | v2 iz skripte |
| FP016 | Staklena ulazna vrata | predmeti | `predmeti/FP016_Vrata.blend` | `FP016_Vrata` (staklo), `FP016_Okvir_0…3`, `FP016_Rucka` | EP26 `EP26_Vrata*` | EP26 | v1 iz skripte (dorađen 21. 12.) |
| FP017 | Stol u kafiću | predmeti | `predmeti/FP017_Stol.blend` | `FP017_Stol` | KU_Kit `KU_Stol` | EP26, EP49 | v1 iz skripte (dorađen 21. 12.) |
| FP018 | Stolica u kafiću | predmeti | `predmeti/FP018_Stolica.blend` | `FP018_Stolica` | KU_Kit `KU_Stolica` | EP26, EP49 | v1 iz skripte (dorađen 21. 12.) |
| FP019 | Drvo s granom nad cestom | predmeti | `predmeti/FP019_Drvo.blend` | `FP019_Deblo`, `FP019_Krosnja`, `FP019_Grana`, `FP019_Lisce_0…2` | EP27 `EP27_Deblo`, `_Krosnja`, `_Grana`, `_Lisce_*` | EP27 | v1 iz skripte (dorađen 21. 12.) |
| FP020 | Velika dječja lopta | predmeti | `predmeti/FP020_Lopta.blend` | `FP020_Lopta` | EP27 `EP27_Lopta` (r 0,18) | EP27 | v1 iz skripte (21. 12.) |
| FP021 | Kauč u dnevnom boravku | predmeti | `predmeti/FP021_Kauc.blend` | `FP021_Kauc` | DB_Kit `DB_Kauc` (lokalno u EP28) | EP28 | v1 iz skripte (21. 12.) |
| FP022 | TV komoda s televizorom | predmeti | `predmeti/FP022_TVKomoda.blend` | `FP022_TVKomoda` (zaslon = materijal FP022_Ekran) | DB_Kit `DB_TVKomoda` (lokalno u EP28) | EP28 | v1 iz skripte (21. 12.) |
| FP023 | Stolić u dnevnom boravku | predmeti | `predmeti/FP023_StolicDnevni.blend` | `FP023_Stolic` | DB_Kit `DB_Stolic` (lokalno u EP28) | EP28 | v1 iz skripte (21. 12.) |
| FP024 | Daljinski upravljač | predmeti | `predmeti/FP024_Daljinski.blend` | `FP024_Daljinski` | EP28 `EP28_Daljinski` | EP28 | v1 iz skripte (21. 12.) |
| FP025 | Jastuk za leđa | predmeti | `predmeti/FP025_Jastuk.blend` | `FP025_Jastuk` | EP28 `EP28_Jastuk` | EP28 | v1 iz skripte (21. 12.) |
| FP026 | Hladnjak | predmeti | `predmeti/FP026_Hladnjak.blend` | `FP026_Hladnjak`, `FP026_Vrata` | EP29 `EP29_Hladnjak`, `EP29_Vrata` | EP29 | v4 police poluprozirne (bez Transmission), stvarna veličina, u EP29 scale 0,686 |
| FP027 | Torta | predmeti | `predmeti/FP027_Torta.blend` | `FP027_Torta` | EP29 `EP29_Torta` | EP29 | v2 stvarna veličina, u EP29 scale 0,686 |
| FP028 | Kuhinjska stolica | predmeti | `predmeti/FP028_KuhinjskaStolica.blend` | `FP028_KuhinjskaStolica` | KH_Kit `KH_Stolica`, EP29 `EP29_Stolica` | EP29 | v2 stvarna veličina (kit i EP29: scale 0,686) |
| FP029 | Kuhinjski stol | predmeti | `predmeti/FP029_KuhinjskiStol.blend` | `FP029_KuhinjskiStol` | KH_Kit `KH_Stol` | EP29 | v2 stvarna veličina (kit i EP29: scale 0,686) |
| FP030 | Mlijeko (tetrapak) | predmeti | `predmeti/FP030_Mlijeko.blend` | `FP030_Mlijeko` | EP29 `EP29_Mlijeko*` | EP29 | v1 iz skripte (21. 12.) |
| FP031 | Jaja u kutiji | predmeti | `predmeti/FP031_Jaja.blend` | `FP031_Jaja` | EP29 `EP29_Jaja*` | EP29 | v1 iz skripte (21. 12.) |
| FP032 | Sir na dasčici | predmeti | `predmeti/FP032_Sir.blend` | `FP032_Sir` | EP29 `EP29_Sir*` | EP29 | v1 iz skripte (21. 12.) |
| FP033 | Jogurt | predmeti | `predmeti/FP033_Jogurt.blend` | `FP033_Jogurt` | EP29 `EP29_Jogurt*` | EP29 | v1 iz skripte (21. 12.) |
| FP034 | Džem u staklenki | predmeti | `predmeti/FP034_Dzem.blend` | `FP034_Dzem` | EP29 `EP29_Dzem*` | EP29 | v1 iz skripte (21. 12.) |
| FP035 | Sok od naranče | predmeti | `predmeti/FP035_Sok.blend` | `FP035_Sok` | EP29 `EP29_Sok*` | EP29 | v1 iz skripte (21. 12.) |
| FP036 | Rajčica | predmeti | `predmeti/FP036_Rajcica.blend` | `FP036_Rajcica` | EP29 `EP29_Rajcica*` | EP29 | v1 iz skripte (21. 12.) |
| FP037 | Paprika | predmeti | `predmeti/FP037_Paprika.blend` | `FP037_Paprika` | EP29 `EP29_Paprika*` | EP29 | v1 iz skripte (21. 12.) |
| FP038 | Kečap | predmeti | `predmeti/FP038_Kecap.blend` | `FP038_Kecap` | EP29 `EP29_Kecap*` | EP29 | v1 iz skripte (21. 12.) |
| FP039 | Salata | predmeti | `predmeti/FP039_Salata.blend` | `FP039_Salata` | EP29 `EP29_Salata*` | EP29 | v1 iz skripte (21. 12.) |
| FP040 | Uredski stol | predmeti | `predmeti/FP040_UredskiStol.blend` | `FP040_UredskiStol` | UR_Kit `UR_RadniStol` | EP30, EP45 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP041 | Uredska stolica | predmeti | `predmeti/FP041_UredskaStolica.blend` | `FP041_UredskaStolica` | UR_Kit `UR_Stolica` | EP30, EP45 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP042 | Računalo | predmeti | `predmeti/FP042_Racunalo.blend` | `FP042_Racunalo` (zaslon stalno svijetli) | UR_Kit `UR_Racunalo` | EP30, EP45 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP043 | Knjige i čaša s olovkama | predmeti | `predmeti/FP043_SitniceStol.blend` | `FP043_SitniceStol` | UR_Kit `UR_SitniceStol` | EP30, EP45 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP044 | Stropna lampa sa senzorom | predmeti | `predmeti/FP044_LampaSenzor.blend` | `FP044_Sjenilo`, `_Kabel`, `_Svjetli` (alfa boje objekta = jačina), `_Senzor`, `_Tocka` | EP30 `EP30_Lampa*`, `EP30_Senzor*` | EP30 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP045 | Zidni prekidač | predmeti | `predmeti/FP045_Prekidac.blend` | `FP045_Ploca`, `FP045_Tipka`, `FP045_Tocka` | EP30 `EP30_Prekidac*` | EP30 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP046 | Komad uredskog zida | predmeti | `predmeti/FP046_ZidUreda.blend` | `FP046_ZidUreda` | EP30 (umjesto UR_Kit `UR_ZidLijevo`) | EP30 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP047 | Mobitel | predmeti | `predmeti/FP047_Telefon.blend` | `FP047_Telefon`, `FP047_Ekran` | EK_Kit `EK_Telefon`, `EK_Telefon_Ekran` | EP46, EP45, EP47, EP48, EP49 | v1 iz skripte (22. 12.), stvarna veličina; u ruci ga poveća A06 |
| FP048 | Šalica s kavom | predmeti | `predmeti/FP048_Salica.blend` | `FP048_Salica` | UL_Kit `UL_SalicaBez` (iste glavne mjere) | EP46, EP49 | v1 iz skripte (22. 12.), stvarna veličina, u sceni 1,8 x 0,686 |
| FP049 | Tri sjedala u čekaonici | predmeti | `predmeti/FP049_SjedalaAerodrom.blend` | `FP049_SjedalaAerodrom` | AE_Kit `AE_Sjedala3` (iste glavne mjere) | EP41 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686 |
| FP050 | Raketa | predmeti | `predmeti/FP050_Raketa.blend` | `FP050_Raketa`, `FP050_Plamen` | `vozila/raketa.py` (iste mjere, bez rampe) | EP44 | v1 iz skripte (22. 12.); ishodište dno mlaznice, os +z |
| FP051 | Pult za kartu i tri dugmeta | predmeti | `predmeti/FP051_Pult.blend` | `FP051_Pult`, `FP051_Stepenica` | novo | EP44 | v1 iz skripte (22. 12.); gornja ploha nagnuta 20°, na nju ide FK02, na policu iza 3 × FP010 |
| FP052 | Stup u autobusu | predmeti | `predmeti/FP052_Stup.blend` | `FP052_Stup` | BU_Kit `BU_Stup` | EP47 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686; žuti, metalne prirubnice |
| FP053 | Dvostruko sjedalo u autobusu | predmeti | `predmeti/FP053_SjedaloBus.blend` | `FP053_SjedaloBus` | BU_Kit `BU_Sjedalo2_BezStupa` | EP47 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686; lice prema +x |
| FP054 | Komad busa s prozorima | predmeti | `predmeti/FP054_KomadBusa.blend` | `FP054_KomadBusa` | novo (umjesto `BU_Stjenka`) | EP47 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686; 5,2 m, iznad prozora tamna ploha za natpise |
| FP055 | Ulica iza prozora | predmeti | `predmeti/FP055_Ulica.blend` | `FP055_Ulica`, `FP055_Nebo` | novo | EP47 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686; niz kuća 36 m, nastavlja se sam na sebe; u sceni umanjeno |
| FP056 | Cesta s pločnikom | predmeti | `predmeti/FP056_Cesta.blend` | `FP056_Cesta` | novo (umjesto `UL_Cesta`, `UL_Plocnik`) | EP48 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686; 60 m duž x, vrh pločnika 0,12 |
| FP057 | Znak autobusnog stajališta | predmeti | `predmeti/FP057_ZnakStajalista.blend` | `FP057_ZnakStajalista` | novo | EP48 | v1 iz skripte (22. 12.), stvarna veličina, u sceni scale 0,686; crtež autobusa, bez teksta |
| FP058 | Papirnati avion | predmeti | `predmeti/FP058_PapirnatiAvion.blend` | `FP058_Avion` | novo | EP51 | v2 (23. 12.): žut, širih krila, natpis wieweit.com, dug 0,30 m (stiliziran), nos prema -y, ishodište u težištu |
| FK01 | Karta DACH | karte | `karte/FK01_Karta_DACH.blend` | `FK01_*` (zemlje, susjedi, gradovi, ceste, pruge, Alpe, pribadača, list karte) | EP24 (karta iz `scena_oglas_sve.blend` + `karta_dopune.py`) | EP24 | v2 iz skripte |
| FK02 | Karta Europe | karte | `karte/FK02_Karta_Europe.blend` | `FK02_Ploca`, `FK02_Zemlje`, `FK02_Gore` | novo, obrisi iz baze (KO-EU), `karte/izvor/FK02_eu_obris.json` | EP44 | v2 iz skripte (22. 12.); ploča 1,76 × 1,75 m |

Stanje: **v1 kopija** = 1:1 kopija modela iz filma (21. 12.), čeka doradu; **dorada** = u izradi; **odobren** = Kresimir
odobrio, tada se uključuje zamjena u kitu (tablica 3, Aktivno = da). „u kitu“ = kit već povlači ovaj model.

## 3. Veze

Koji objekt (u epizodi ili kitu) povlači koji finalni dio. Uzorak: `*` bilo što; `Kolekcija/uzorak` samo objekti
izravno u toj kolekciji. `*` u finalnom dijelu zamjenjuje se onim što je `*` pokrio u imenu objekta. Prvi red koji
odgovara vrijedi. `kolekcija:<ime>` = objekt povlači cijelu kolekciju kroz dijete `<objekt>_Model` (instanca).

| Objekt (uzorak) | Finalni dio | Kit | Aktivno | Napomena |
|---|---|---|---|---|
| `L3_100_*` | `FL100_*` | - | da | svi dijelovi lika 100 u svakoj epizodi |
| `L3_107_*` | `FL107_*` | - | da | |
| `L3_127_*` | `FL127_*` | - | da | |
| `L3_106_*` | `FL106_*` | - | da | gost |
| `EP13_Kos` | `FP001_Kos` | - | da | |
| `EP13_Kuglica_*` | `FP002_Kuglica_*` | - | da | tri različito zgužvane |
| `EP14_Kutija_*` | `FP003_Kutija_*` | - | da | |
| `EP14_Muffin_*` | `FP004_*` | - | da | Kapica, Kosarica |
| `EP14_Tanjuric` | `FP005_Tanjuric` | - | da | |
| `UL_Tanjuric` | `FP005_Tanjuric` | UL_Kit | ne | nakon dorade (sad je kitov tanjurić malo drukčiji) |
| `KU_Sank` | `FP006_Sank` | KU_Kit | da | |
| `EP20_Kapa_*` | `FP007_Kapa_*` | - | da | Velika, Mala |
| `EP20_Stolic` | `FP008_Stolic` | - | da | |
| `DB_Stolic` | `FP008_Stolic` | DB_Kit | ne | nakon dorade (DB_Stolic je veći i ima zdjelu) |
| `EP25_Kofer_*` | `FP009_Kofer` | - | da | boja kofera = boja objekta (Object Info) |
| `EP25_Rucka_*` | `FP009_Rucka` | - | da | |
| `EP26_Vrata` | `FP016_Vrata` | - | da | staklo; okvir i ručka su djeca |
| `EP26_Vrata_Okvir_*` | `FP016_Okvir_*` | - | da | |
| `EP26_Vrata_Rucka` | `FP016_Rucka` | - | da | |
| `I_KU_Stol*_KU_Stol` | `FP017_Stol` | - | da | lokalne instance u _clean |
| `I_KU_Stolica*_KU_Stolica` | `FP018_Stolica` | - | da | |
| `KU_Stol` | `FP017_Stol` | KU_Kit | ne | nakon pregleda (mijenja sve kafiće) |
| `KU_Stolica` | `FP018_Stolica` | KU_Kit | ne | nakon pregleda |
| `EP27_Deblo` | `FP019_Deblo` | - | da | |
| `EP27_Krosnja` | `FP019_Krosnja` | - | da | |
| `EP27_Grana` | `FP019_Grana` | - | da | grana se strese (animacija u epizodi) |
| `EP27_Lisce_*` | `FP019_Lisce_*` | - | da | djeca grane |
| `EP27_Lopta` | `FP020_Lopta` | - | da | |
| `I_DB_Kauc*_DB_Kauc` | `FP021_Kauc` | - | da | lokalne instance u _clean (EP28) |
| `I_DB_TVKomoda*_DB_TVKomoda` | `FP022_TVKomoda` | - | da | |
| `I_DB_Stolic*_DB_Stolic` | `FP023_Stolic` | - | da | |
| `EP28_Daljinski` | `FP024_Daljinski` | - | da | |
| `EP28_Jastuk` | `FP025_Jastuk` | - | da | iza leđa srednjeg (poslije malog) |
| `EP29_Hladnjak` | `FP026_Hladnjak` | - | da | |
| `EP29_Vrata` | `FP026_Vrata` | - | da | ishodište u šarki |
| `EP29_Torta` | `FP027_Torta` | - | da | |
| `EP29_Stolica` | `FP028_KuhinjskaStolica` | - | da | naslon na +x (objekt zakrenut) |
| `I_KH_Stolica*_KH_Stolica` | `FP028_KuhinjskaStolica` | - | da | lokalne instance u _clean |
| `I_KH_Stol*_KH_Stol` | `FP029_KuhinjskiStol` | - | da | bez ukrasa (trkač, tulipani) |
| `KH_Stolica` | `FP028_KuhinjskaStolica` | KH_Kit | ne | nakon pregleda |
| `KH_Stol` | `FP029_KuhinjskiStol` | KH_Kit | ne | nakon pregleda (gube se ukrasi stola) |
| `EP29_Mlijeko*` | `FP030_Mlijeko` | - | da | |
| `EP29_Jaja*` | `FP031_Jaja` | - | da | |
| `EP29_Sir*` | `FP032_Sir` | - | da | |
| `EP29_Jogurt*` | `FP033_Jogurt` | - | da | |
| `EP29_Dzem*` | `FP034_Dzem` | - | da | |
| `EP29_Sok*` | `FP035_Sok` | - | da | |
| `EP29_Rajcica*` | `FP036_Rajcica` | - | da | |
| `EP29_Paprika*` | `FP037_Paprika` | - | da | |
| `EP29_Kecap*` | `FP038_Kecap` | - | da | |
| `EP29_Salata*` | `FP039_Salata` | - | da | |
| `I_UR_RadniStol*_UR_RadniStol` | `FP040_UredskiStol` | - | da | lokalne instance u _clean |
| `I_UR_Stolica*_UR_Stolica` | `FP041_UredskaStolica` | - | da | lokalne instance u _clean |
| `I_UR_Racunalo*_UR_Racunalo` | `FP042_Racunalo` | - | da | lokalne instance u _clean |
| `I_UR_SitniceStol*_UR_SitniceStol` | `FP043_SitniceStol` | - | da | lokalne instance u _clean |
| `UR_RadniStol` | `FP040_UredskiStol` | UR_Kit | ne | nakon pregleda |
| `UR_Stolica` | `FP041_UredskaStolica` | UR_Kit | ne | nakon pregleda |
| `UR_Racunalo` | `FP042_Racunalo` | UR_Kit | ne | nakon pregleda |
| `UR_SitniceStol` | `FP043_SitniceStol` | UR_Kit | ne | nakon pregleda |
| `EP30_Lampa_*` | `FP044_*` | - | da |  |
| `EP30_Prekidac_*` | `FP045_*` | - | da | tipka se nagne oko X |
| `EP30_Zid` | `FP046_ZidUreda` | - | da |  |
| `EK_Telefon_L3_*_EK_Telefon` | `FP047_Telefon` | - | da | lokalna instanca u _clean (mobitel u ruci lika) |
| `EK_Telefon_L3_*_EK_Telefon_Ekran` | `FP047_Ekran` | - | da | |
| `EK_Telefon` | `FP047_Telefon` | EK_Kit | ne | nakon pregleda |
| `EK_Telefon_Ekran` | `FP047_Ekran` | EK_Kit | ne | nakon pregleda |
| `EP46_Salica` | `FP048_Salica` | - | da | |
| `EP46_Tanjuric` | `FP005_Tanjuric` | - | da | |
| `I_AE_Sjedala3*_AE_Sjedala3` | `FP049_SjedalaAerodrom` | - | da | lokalna instanca u _clean |
| `AE_Sjedala3` | `FP049_SjedalaAerodrom` | AE_Kit | ne | nakon pregleda |
| `I_BU_Stup*_BU_Stup` | `FP052_Stup` | - | da | lokalna instanca u _clean |
| `BU_Stup` | `FP052_Stup` | BU_Kit | ne | nakon pregleda |
| `I_BU_Sjedalo2_BezStupa*_BU_Sjedalo2_BezStupa` | `FP053_SjedaloBus` | - | da | lokalna instanca u _clean |
| `BU_Sjedalo2_BezStupa` | `FP053_SjedaloBus` | BU_Kit | ne | nakon pregleda |
| `EP41_Kofer_*` | `FP009_Kofer` | - | da | boja kofera = boja objekta |
| `EP41_Rucka_*` | `FP009_Rucka` | - | da | |
| `EP51_Avion` | `FP058_Avion` | - | da | papirnati avion; let je u skripti epizode |
| `AE_KoferKotaci` | `FP009_Kofer` | AE_Kit | ne | nakon dorade (kitov kofer ima kotače) |
| `EP24_Dugme` | `FP010_Dugme` | - | da | |
| `EP24_DugmeRub` | `FP010_Rub` | - | da | |
| `EP24_DugmeStalak` | `FP010_Stalak` | - | da | |
| `EP24_PlayZnak` | `FP010_Play` | - | da | |
| `EK_Tablet` | `FP011_Tablet` | EK_Kit | da | i lokalna kopija u EP24 |
| `EK_Tablet_Ekran` | `FP011_Ekran` | EK_Kit | da | |
| `EP24_TabletStalak` | `FP012_Stalak` | - | da | |
| `EP24_Vlak` | `kolekcija:FP013_ModerniVlak` | - | da | maketa 0,07; stara spojena mreža skrivena |
| `EP24_Bus` | `kolekcija:FP014_Autobus` | - | da | maketa 0,14 |
| `EP24_Auto` | `kolekcija:FP015_Auto` | - | da | maketa 0,2 |
| `EP24_ListKarte` | `FK01_ListKarte` | - | da | |
| `Karta/*` | `FK01_*` | - | da | zemlje, savezne države, susjedi, more |
| `Gradovi/*` | `FK01_*` | - | da | stanice, krovovi, kuće |
| `Karta_Dopune/KD_*` | `FK01_*` | - | da | ceste, putovi, zračna luka, Alpe, brežuljci, pruga |
| `KD_Pribadaca/*` | `FK01_*` | - | da | |

Nije u finalnom: drvca na karti (instance kita PR_Kit), skriveni stari vlakovi i pruge u EP24, pod i zid (zajednička
bijela pozadina), svjetla i kamere.

## 4. Filmovi koji povlače finalne modele

| Film | Datoteka |
|---|---|
| EP13 Nepogrešivi strijelac | `Video -2 krug/EP13_Ured_Strijelac_clean.blend` |
| EP14 Gost za šankom | `Video -2 krug/EP14_Kafic_Gost_clean.blend` |
| EP20 Savršena kapa | `Video -2 krug/EP20_Dnevni_Kapa_clean.blend` |
| EP25 Zadnji dodir | `Video -2 krug/EP25_Aerodrom_Kofer_clean.blend` |
| EP26 Vuci, ne guraj! | `Video -2 krug/EP26_Kafic_Vrata_clean.blend` |
| EP27 Autobus pomaže | `Video -2 krug/EP27_Ulica_Lopta_clean.blend` |
| EP28 Cijeli kauč je moj | `Video -2 krug/EP28_Dnevni_Kauc_clean.blend` |
| EP29 Borba s hladnjakom | `Video -2 krug/EP29_Kuhinja_Hladnjak_clean.blend` |
| EP30 Senzor u mraku | `Video -2 krug/EP30_Ured_Senzor_clean.blend` |
| EP41 Dijaspora | `Video -2 krug/EP41_Aerodrom_Dijaspora_clean.blend` |
| EP42 Obiteljska piramida | `Video -2 krug/EP42_Dnevni_Obitelj_clean.blend` |
| EP43 Dvoboj za zadnji muffin | `Video -2 krug/EP43_Kafic_Dvoboj_clean.blend` |
| EP46 Prije i poslije kave | `Video -2 krug/EP46_Kuhinja_Kava_clean.blend` |
| EP51 Nizak let u parku | `Video -2 krug/EP51_Park_NizakLet_clean.blend` |
| EP24 Karta na podu | `Video-Karte/EP24_Karta_Pod.blend` (HQ kopija se ponovno radi s `kvaliteta.py`) |

Stanje prije povezivanja: `Arhiva/<ime>_prije_finalnih.blend` pored svake datoteke (i kitovi KU_Kit, EK_Kit).

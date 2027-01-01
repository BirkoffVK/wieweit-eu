---
name: video-modeli-animacije
description: Kako u projektu Wie weit? nastaju finalni 3D modeli (FP/FL/FK), animacije likova (šifre A…) i datoteke epizoda u Blenderu - katalozi, predložak skripte modela, šifre, redoslijed gradnje, naredbe. Koristi prije izrade ili dorade modela, rekvizita, animacije ili slaganja .blend epizode (EPNN).
---

# Modeli, animacije i proces

Sve je Python kod koji Blender 5.2 izvodi u pozadini. Ništa se ne modelira ručno i ništa se ne uzima gotovo (nikad Mixamo).
**Katalozi su izvor istine, ovaj skill ih ne prepisuje.** Prvo pogledaj što već postoji, tek onda radi novo.

| Što | Gdje (od korijena repozitorija) |
|---|---|
| Skripte, scene `SC_01`-`SC_10`, kitovi (`$K`) | `A_Doku/AB_Art/blender/oglas/kompleti/` |
| **Animacije, alati, kontakti, emocije, trup - izvor od 1.1.2027** (`$L`) | `C:/B_U_26/LKU/A_Tools/blender/AK/gradnja/` (drugi repozitorij); u `$K` su samo preusmjerenja |
| Finalni modeli i njihove skripte | `A_Doku/AB_Art/blender/oglas/finalni/{likovi,predmeti,karte}/` |
| Katalog modela: šifre, dijelovi, veze, filmovi | `A_Doku/AB_Art/blender/oglas/KATALOG_FINALNIH.md` |
| Katalog animacija: šifre, parametri, opisi | `A_Doku/AB_Art/blender/oglas/KATALOG_ANIMACIJA.md` |
| Kratki popis svega (što lik može, scene, rekviziti) | `A_Doku/AA_Strategija/wie-weit-filmovi-popis-asseta-i-animacija.md` |
| Pravila izrade modela (z-fighting) | `A_Doku/AB_Art/blender/oglas/POPIS_REKVIZITA.md`, prvo poglavlje |
| Epizode u izradi (`$V`) | `A_Doku/AB_Art/Video -2 krug/` |

## Redoslijed za jednu epizodu

1. Pročitaj postojeću skriptu epizode (`$K/epNN_*.py`) i popiši predmete koje lik dira, gleda ili na njima sjedi. Samo to ostaje u filmu.
2. Za svaki predmet: postoji li već finalni model? Ako da, koristi njega (i u drugoj boji). Ako ne, novi `FPnnn`. Pročitaj [modeli.md](modeli.md).
3. Za svaki pokret: postoji li šifra? `grep -n "^def A" $L/animacije.py`. Ako pokret ne odgovara, nova šifra. Pročitaj [animacije.md](animacije.md).
4. Redak u katalog, zatim skripta modela, zatim gradnja (modeli se grade usporedno).
5. Nova skripta epizode `epNN_<kratko>_krug2.py`. Izvorna `epNN_*.py` se ne mijenja, nego kopira i dorađuje.
6. Slaganje jednom naredbom (gradnja, čista scena, arhiva stare, veze na modele, MP4 postavke, sličice):

   ```bash
   cd A_Doku/AB_Art/blender/oglas/kompleti
   bash krug2.sh EP31 SC_03_Cafe_Terrace ep31_golubovi_krug2.py v2 "20 60 120 180 240 300"
   ```

   Gotova datoteka je `Video -2 krug/<ime>_clean.blend`. Zadnji redak ispisa kaže gdje su sličice.
   Oglasi EP41+: `clean_epizoda.py` im sam mijenja kameru i zid, zato skripta zove `oglas_kamera.slozi()` i `upisi()` (uzor `ep46_kava.py`).
7. Isti dan upiši novo u kataloge i popise (vidi modeli.md i animacije.md).

## Tvrda pravila

- **Stvarna veličina:** model ima scale 1 i mjere iz stvarnosti (stolica: sjedalo oko 0,5 m). Smanjuje se samo u sceni: `scale = KT.MJ = 0,686`.
- **Jedan model = jedna skripta.** U `finalni/` piše samo skripta tog modela. Epizode i kitovi ga povezuju, nikad ne kopiraju.
- **Jedan izvor: LKU.** `animacije.py`, `alati.py`, `kontakti.py`, `emocije.py` i `trup3.py` mijenjaju se samo u `$L`. Datoteke istog imena u `$K` su preusmjerenja i ne diraju se. Iste animacije koriste igra (Unity i Roblox) i video.
- **Jedna šifra = jedna animacija, zauvijek.** Šifra je u imenu funkcije (`@sifra("A185")` + `def A185_penji_se_na`).
- **Ne briši.** Staro ide u `Arhiva/` u istoj mapi. Prije većeg zahvata u postojeću skriptu spremi kopiju `Arhiva/<ime>_prije_<razlog>.py`.
- **Ne diraj tuđe ni odobreno:** `ep_alati.py`, `clean_epizoda.py`, izvorne `epNN_*.py` i odobrene epizode samo na izričit zahtjev.
- **Bez masovnih akcija:** `obnovi_sve.sh` i `finalni.py -- provjeri sve` nikad bez izričitog dogovora. Radi samo na epizodi o kojoj je riječ.
- Git samo za čitanje. Bez prettiera. U nazivima „-“, ne „·“.

## Provjere koje su dopuštene

Samo ove; ostalo mjerenje i testiranje samo kad Kresimir to izričito traži.

| Kad | Naredba | Mora javiti |
|---|---|---|
| nakon promjene modela ili kataloga modela | `blender -b --factory-startup --python finalni.py -- provjeri` | `PROVJERA FINALNIH: U REDU` |
| nakon promjene `animacije.py` ili kataloga | `blender -b --factory-startup --python provjeri_katalog.py` | `PROVJERA KATALOGA: U REDU` |
| pri svakoj gradnji | traži `Traceback` / `Error` u ispisu | ništa |
| prije predaje | jedan pogled na sličice, vidi skill `video-kvaliteta` | |

Blender: `"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"`. Kresimirov otvoreni Blender se smije koristiti uvijek, osim ako Kresimir kaže drukčije (od 1.1.2027); renderiranje ide u njemu.

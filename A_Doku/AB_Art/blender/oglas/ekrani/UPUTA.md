# Ekrani iz igre u Blender scenama

Svi ekrani (telefon, tablet, laptop, monitor u uredu, televizor u dnevnom boravku) prikazuju datoteku iz ove mape.
Sada su tu probne slike (naslovnica igre); zamijeni ih pravim snimkama iz igre.

| Datoteka | Uređaj | Veličina (omjer) |
|---|---|---|
| `telefon.png` / `telefon.mp4` | telefon (`EK_Telefon`, `EK_Telefon_Stoji`) | 1080 x 2340 (9 : 19,5, uspravno) |
| `tablet.png` / `tablet.mp4` | tablet (`EK_Tablet`, `EK_Tablet_Lezi`) | 1536 x 2048 (3 : 4, uspravno) |
| `laptop.png` / `laptop.mp4` | laptop (`EK_Laptop`) | 1920 x 1080 (16 : 9) |
| `monitor.png` / `monitor.mp4` | monitori u uredu (`UR_Racunalo`) | 1920 x 1080 (16 : 9) |
| `tv.png` / `tv.mp4` | televizor u dnevnom boravku (`DB_TVKomoda`) | 1920 x 1080 (16 : 9) |

- Može i `.jpg`, `.mov`, `.webm`. Ako u mapi postoje i video i slika istog imena, koristi se video.
- Video se vrti ukrug i kreće od 1. kadra scene; snimka igranja s mobitela je dobra kao `telefon.mp4`.

## Zamjena

1. Spremi snimku ovdje pod imenom iz tablice (staru prepiši).
2. Otvori scenu u Blenderu i u Scripting prozoru pokreni:

```python
import sys; sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti")
import uredjaji; uredjaji.osvjezi_ekrane()
```

   (Ili ponovno izgradi scenu: `run_scena.py -- sc05`, `sc10` …)

Ako je zamijenjena samo PNG slika pod istim imenom, dovoljno je i Image › Reload ili ponovno otvaranje datoteke.
Ekran svijetli sam (materijal `EK_Ekran_<vrsta>`, čvor Emission): jačina se mijenja u čvoru `EK_Svjetlo`.

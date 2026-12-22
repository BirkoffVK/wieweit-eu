# FK01 Karta DACH (EP24). JEDINA skripta koja gradi FK01_Karta_DACH.blend - doradu raditi samo ovdje.
#   blender -b --factory-startup --python finalni/karte/FK01_Karta_DACH.py   (ili finalni.py -- gradi FK01)
# v1 (21. 12. 2026.): OSNOVA je zamrznuta karta iz EP24 (izvor/FK01_osnova.blend). Prvotno je nastala lancem
# s1_karta.py -> s1_karta2.py -> s1_gradovi.py -> s1_zfight_popravak.py -> kompleti/karta_dopune.py (+ list karte iz
# ep24_karta_na_podu.py); podaci obrisa su sačuvani u izvor/FK01_de_obris.json. Dorade (materijali, oblici, novi
# dijelovi) pišu se OVDJE, ispod učitavanja osnove. Imena objekata ostaju (EP24 ih povezuje po imenu).
import bpy, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
L.pocni()
OSNOVA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "izvor", "FK01_osnova.blend")
with bpy.data.libraries.load(OSNOVA, link=False) as (src, dst):
    dst.collections = ["FK01_Karta_DACH"]
kol = dst.collections[0]; kol.name = "FK01_osnova"
dijelovi = list(kol.objects)

# ---------------- dorade (prazno u v1) ----------------

L.zapisi("FK01", dijelovi, opis="karta DACH: zemlje, susjedi, gradovi, ceste, pruge, Alpe, pribadača, list karte")

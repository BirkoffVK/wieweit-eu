# FL100 Srednji - srednji lik: samouvjeren, namig prije pogreške. JEDINA skripta koja gradi FL100_Srednji.blend.
#   blender -b --factory-startup --python finalni/likovi/FL100_Srednji.py   (ili finalni.py -- gradi FL100)
# Izvor oblika lika je profil u LKU-u (lik3_iz_profila.py -> LKU/A_Art/Likovi3/blend/lik3_100.blend); ovdje se dodaju
# obrve i dorade za filmove. Imena objekata L3_100_* i kosti se NE mijenjaju (animacije ovise o njima).
# v1 (21. 12. 2026.): lik iz LKU-a + obrve (kao clean_epizoda.py).
import bpy, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
L.pocni()
svi = L.uvezi_lik(100)
# v3 (21. 12.): poza iz LKU-a (otvoreni kapci). v2: glatka glava, nos, uši i dodaci; materijali (koža vinil, odjeća tkanina, oči staklo, cipele koža)
L.doradi_lik(svi, 100)
# v4 (21. 12.): savitljivi trup po receptu kompleti/trup3.py (kosti trbuh i prsa, 8 rezova, tezine, Armature)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kompleti"))
import trup3; trup3.primijeni(svi[0])
L.zapisi("FL100", svi, opis="lik 100 iz LKU-a, v2: glatka glava i dodaci, materijali po vrsti; v4: savitljivi trup (trup3)")

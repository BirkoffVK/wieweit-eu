# FL106 Gost - visok, duga sijeda kosa, okrugle naočale (četvrti lik, EP42; izabrao Claude 22. 12. 2026.). JEDINA skripta koja gradi FL106_Gost.blend.
#   blender -b --factory-startup --python finalni/likovi/FL106_Gost.py   (ili finalni.py -- gradi FL106)
# Izvor oblika lika je profil u LKU-u (lik3_iz_profila.py -> LKU/A_Art/Likovi3/blend/lik3_106.blend); ovdje se dodaju
# obrve i dorade za filmove. Imena objekata L3_106_* i kosti se NE mijenjaju (animacije ovise o njima).
# v1 (22. 12. 2026.): isti postupak kao FL127 v4 (doradi_lik, zatim trup3).
import bpy, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
L.pocni()
svi = L.uvezi_lik(106)
L.doradi_lik(svi, 106)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kompleti"))
import trup3; trup3.primijeni(svi[0])
L.zapisi("FL106", svi, opis="v1: lik 106 iz LKU-a, glatka glava i dodaci, materijali po vrsti, savitljivi trup (trup3)")

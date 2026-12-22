# EP01: doseg šaka i stopala po kadrovima (ispis kadrova iznad 1 cm) - na spremljenoj EP01_Park_Precac.blend
# blender -b <film>.blend --python ep01_provjera_dosega.py   (svi likovi L3_<broj> u datoteci)
import bpy, sys
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import animacije as AN
scn = bpy.context.scene
LIKOVI = [int(o.name[3:]) for o in bpy.data.objects if o.name.startswith("L3_") and o.name[3:].isdigit()]
for b in LIKOVI:
    k = bpy.data.objects["L3_%d" % b]; los = []
    for f in range(1, scn.frame_end + 1):
        scn.frame_set(f); p = AN.provjera(k)
        z = [(kk, v) for kk, v in p.items() if kk != "stanje" and v > 1.0]
        if z: los.append((f, z))
    print("DOS", b, len(los), los[:6], los[-4:])

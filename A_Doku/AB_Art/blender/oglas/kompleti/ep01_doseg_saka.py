# EP01: najveći doseg šaka po liku kroz cijeli film (cm) i kadar u kojem je
# blender -b ../../../Video-Out-blender/EP01_Park_Precac.blend --python ep01_doseg_saka.py
import bpy, sys
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import animacije as AN
scn = bpy.context.scene
for b in (100, 104):
    k = bpy.data.objects["L3_%d" % b]; m = 0; fm = 0
    for f in range(1, scn.frame_end + 1):
        scn.frame_set(f); p = AN.provjera(k); v = max(p["saka_L"], p["saka_R"])
        if v > m: m, fm = v, f
    print("SAKA", b, m, fm)

# Doseg po kadru i kosti: gdje IK cilj šake/stopala nije dosegnut (cm). Za svaki lik L3_<n> u datoteci: najgorih 6 kadrova.
#   blender -b <datoteka.blend> --python proba_doseg_detalji.py [-- k0 k1]
import bpy, sys
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti")
import animacije as AN
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
scn = bpy.context.scene; k0 = int(a[0]) if a else scn.frame_start; k1 = int(a[1]) if len(a) > 1 else scn.frame_end
for k in [o for o in bpy.data.objects if o.name.startswith("L3_") and o.name[3:].isdigit()]:
    red = []
    for f in range(k0, k1 + 1):
        scn.frame_set(f); p = AN.provjera(k)
        for kk, v in p.items():
            if kk != "stanje" and v > 0.5: red.append((v, f, kk))
    red.sort(reverse=True)
    print("DOSEG", k.name, red[:6], "kadrova >0,5 cm:", len({f for _, f, _ in red}))

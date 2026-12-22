# Svi likovi Pawn3: građa, visina, ruka, ima li uši / kapu / naočale (traži se mali lik s ušima).
# blender -b --factory-startup --python mjere_likova_usi.py
import bpy, os
M = r"C:/B_U_26/LKU/A_Art/Likovi3/blend/"
for f in sorted(os.listdir(M)):
    if not (f.startswith("lik3_") and f.endswith(".blend")): continue
    b = f[5:-6]
    with bpy.data.libraries.load(M + f, link=True) as (src, dst):
        imena = list(src.objects)
        dst.objects = [n for n in ("L3_%s" % b,) if n in imena]
    o = dst.objects[0] if dst.objects else None
    ima = lambda s: any(n == "L3_%s_%s" % (b, s) for n in imena)
    print("LIK", b, o.get("gradja") if o else "-", round(o.get("visina", 0), 2) if o else "-", round(o.get("ruka", 0), 3) if o else "-",
          "usi" if ima("uho_L") else "bez_usiju", "kapa" if ima("kapa") else "", "naocale" if ima("naocale") else "", "kosa" if ima("kosa") else "")

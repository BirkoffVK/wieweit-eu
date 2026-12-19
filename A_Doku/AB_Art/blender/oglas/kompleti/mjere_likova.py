# Mjere svih likova Pawn3 (građa, noga, ruka, visina, visine kostiju) - iz A_Art/Likovi3/blend/lik3_<broj>.blend.
# blender -b --factory-startup --python mjere_likova.py
import bpy, os
M = r"C:/B_U_26/LKU/A_Art/Likovi3/blend/"
for b in list(range(100,130)) + [901,902,903]:
    with bpy.data.libraries.load(M + "lik3_%d.blend" % b, link=True) as (f, t):
        t.objects = ["L3_%d" % b, "L3_%d_RIG" % b]
    o = t.objects[0]; r = t.objects[1]
    bl = r.data.bones
    print("MJ", b, o["gradja"], o["noga"], o["ruka"], o["visina"], "tijelo_z %.3f vrat %.3f kuk %.3f rame %.3f" % (bl["tijelo"].head_local.z, bl["tijelo"].tail_local.z, bl["natkoljenica_L"].head_local.z, bl["nadlaktica_L"].head_local.z))

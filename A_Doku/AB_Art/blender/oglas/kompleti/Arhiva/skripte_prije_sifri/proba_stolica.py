# Proba A04 + A06 na uredskim stolicama u SC_10: mali lik (107) sjedi na rubu (noge="na_rubu"), veliki (104) savije koljena.
# blender -b SC_10_Office.blend --python proba_stolica.py -- [slike|spremi]
# Uvijek sprema kompleti/PROBA_A04_Stolica_Ured.blend; renderi: renderi/proba_A04_stolica_<broj>.png
import bpy, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
nacin = (sys.argv[sys.argv.index("--") + 1:] or ["slike"])[0] if "--" in sys.argv else "slike"
scn = bpy.context.scene; KT.dodaj_kontakte()
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KAM = []
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True
st = [o for o in scn.objects if o.instance_collection and o.instance_collection.name == "UR_Stolica"]
st.sort(key=lambda o: o.location.x)
for broj, s in ((107, st[0]), (104, st[-1])):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    AN.A04_sjedni(kor, s, noge="na_rubu" if broj == 107 else "auto"); AN.A06_drzi_mobitel(kor)
    print("PROBA", broj, s.name, tuple(round(v, 2) for v in s.location), kor["noge"], AN.provjera(kor))
    cd = bpy.data.cameras.new("CAM_proba_stolica_%d" % broj); cd.lens = 28
    c = bpy.data.objects.new("CAM_proba_stolica_%d" % broj, cd); scn.collection.objects.link(c)
    c.location = s.matrix_world @ (Vector((1.7, 0.6, 0.85)) * KT.MJ)
    c.rotation_euler = ((s.matrix_world @ (Vector((0, -0.2, 0.5)) * KT.MJ)) - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((str(broj), c, (1920, 1080)))
scn.render.resolution_percentage = 40
AN.spremi_blend("PROBA_A04_Stolica_Ured", KAM)
for ime, c, wh in (KAM if nacin != "spremi" else []):
    scn.camera = c
    scn.render.filepath = D + "renderi/proba_A04_stolica_%s.png" % ime
    bpy.ops.render.render(write_still=True)

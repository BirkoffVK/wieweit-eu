# A02 hoda: dva lika prolaze pločnikom ispred stajališta (SC_01) - 107 slijeva nadesno, 104 zdesna nalijevo i skrene
# prema stajalištu; 100 stoji i čeka (A03). Sprema FILM_09_Plocnik_Hod.blend.
# blender -b SC_01_City_Bus_Stop.blend --python proba_hod.py -- slike|spremi [pct]
import bpy, sys
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 11.5
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
put = lambda tocke: [(x * MJ, y * MJ, AN.tlo(x * MJ, y * MJ, iznad=0.6)) for x, y in tocke]   # tlo ispod krova nadstrešnice


def uvezi(broj):
    st = bpy.data.collections.get("Lik3_%d" % broj)                    # lik za mjerilo u sceni -> makni, uvezi novog
    if st:
        for o in list(st.all_objects): bpy.data.objects.remove(o)
        bpy.data.collections.remove(st)
    return lik3_uvezi.uvezi_lika(broj, scena=scn)[0]


L = {}
L[107] = uvezi(107); k107 = AN.A02_hoda(L[107], put([(-2.8, -5.15), (3.8, -5.15)]), s(0.2))
L[104] = uvezi(104); k104 = AN.A02_hoda(L[104], put([(5.6, -4.95), (2.6, -4.95), (1.6, -4.5)]), s(1.0))
L[100] = uvezi(100)
L[100].matrix_world = Matrix.Translation((-0.6 * MJ, -4.9 * MJ, AN.tlo(-0.6 * MJ, -4.9 * MJ))) @ Matrix.Rotation(-0.3, 4, "Z")
AN.A01_disi(L[100], 1, TRAJANJE, seed=100); AN.A03_ceka(L[100], s(2.0), 3.0, ulica=Vector((-7.0, -7.25, 1.5)) * MJ)
print("HOD kraj hoda 107/104", k107, k104)
for b in (107, 104):                                                    # stopalo na tlu ne smije kliziti
    k = L[b]; rig = AN.rig_od(k); naj = 0.0
    for x in ("L", "R"):
        prije = None
        for f in range(1, scn.frame_end + 1):
            scn.frame_set(f); p = rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].head
            if prije is not None and abs(p.z - prije.z) < 1e-4:
                naj = max(naj, (p - prije).xy.length if (p - prije).xy.length < 0.05 else 0.0)
            prije = p
    scn.frame_set(k104 - 20 if b == 104 else k107 - 20)
    print("HOD", b, "klizanje stopala na tlu najviše mm/kadar", round(naj * 1000, 2), AN.provjera(k))
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_hod", (0.9, -10.6, 1.4), (0.9, -5.1, 1.1), 28, (1920, 1080)),
                                 ("9x16_hod", (1.0, -12.4, 1.55), (0.9, -4.9, 1.4), 24, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_hod_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_09_Plocnik_Hod", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (1.0, 1.15, 1.3, 1.45, 3.0, 4.5, 7.0, 10.5):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A02_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)

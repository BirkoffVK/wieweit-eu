# A17: tri lika za radnim stolovima u uredu (SC_10) tipkaju na računalu (+ A01 disanje). Sprema FILM_03_Ured_Racunalo.blend.
# blender -b SC_10_Office.blend --python proba_racunalo.py -- slike|spremi [pct]
import bpy, sys, math
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 4.0
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
inst = lambda ime: [o for o in scn.objects if o.instance_collection and o.instance_collection.name == ime]
racunala = sorted(inst("UR_Racunalo"), key=lambda o: o.location.x)
stolice = inst("UR_Stolica")
scn.frame_start, scn.frame_end = 1, 1 + AN._kadrovi(TRAJANJE)
KAM = []
for broj, rac in zip((107, 100, 104), racunala):
    st = min(stolice, key=lambda o: (o.location - rac.location).length)
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    dos = AN.A17b_za_racunalo(kor, rac, st)
    AN.A01_disi(kor, 1, TRAJANJE); AN.A17_tipkaj_racunalo(kor, 1, TRAJANJE)
    T = KT.kt(rac, "Tipke").translation
    rub = T + Vector((math.cos(rac.matrix_world.to_euler().z - math.pi / 2), math.sin(rac.matrix_world.to_euler().z - math.pi / 2), 0)) * 0.275 * MJ
    tr = kor.matrix_world @ (rig.pose.bones["tijelo"].head + Vector((0, kor["m_sprijeda"], 0)))
    print("RAC", broj, "računalo primaknuto %.0f cm" % (kor["racunalo_pomak"] * 100), "rame iznad tipki %.0f cm" % (kor["rame_iznad_tipki"] * 100), "doseg %.2f ruke" % dos, "stolica od tipkovnice %.2f m" % ((st.location - T).to_2d().length / MJ), "trbuh iza ruba stola %.1f cm" % ((tr - rub).to_2d().length / MJ * 100),
          AN.provjera(kor), kor["noge"])
    rz = rac.matrix_world.to_euler().z
    R = lambda v: Vector((math.cos(rz) * v[0] - math.sin(rz) * v[1], math.sin(rz) * v[0] + math.cos(rz) * v[1], v[2]))
    cd = bpy.data.cameras.new("c"); cd.lens = 30
    c = bpy.data.objects.new("CAM_rac_%d" % broj, cd); scn.collection.objects.link(c)
    c.location = T + R((-1.45, -0.2, 0.35)) * MJ                      # sa strane, malo sprijeda
    c.rotation_euler = (T + R((0.0, -0.3, 0.12)) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((str(broj), c, (1920, 1080)))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_03_Ured_Racunalo", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    scn.frame_set(30)
    scn.render.filepath = D + "renderi/proba_A17_%s.png" % ime
    bpy.ops.render.render(write_still=True)

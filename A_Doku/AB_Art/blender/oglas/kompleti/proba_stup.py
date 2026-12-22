# A16 + A19: tri lika stoje u busu (SC_02), drže se za stup, njišu u vožnji (A01 s njihanjem) i povremeno pogledaju kroz prozor. Sprema FILM_04_Bus_Stup.blend.
# blender -b SC_02_Bus_Interior.blend --python proba_stup.py -- slike|spremi [pct]
import bpy, sys, math
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 8.0
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
sve = [o for o in scn.objects if o.instance_collection and o.instance_collection.name == "BU_Stup"]
stupovi = sorted([o for o in sve if o.location.y > 0.3 * MJ], key=lambda o: o.location.x)          # dva na lijevoj strani hodnika
stupovi += sorted([o for o in sve if -0.7 * MJ < o.location.y < -0.5 * MJ], key=lambda o: -o.location.x)[:1]   # i jedan uz vrata
scn.frame_start, scn.frame_end = 1, 1 + AN._kadrovi(TRAJANJE)
for broj, stup in zip((107, 100, 104), stupovi):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    ruka = "L" if stup.location.y > 0 else "R"                         # stup s lijeve (+y) ili desne strane
    v = AN.A16_drzi_stup(kor, stup, ruka=ruka, smjer=math.pi / 2)           # gleda naprijed (+x)
    AN.A01_disi(kor, 1, TRAJANJE, njihanje=1.0)
    print("STUP pogledi", broj, AN.A19_pogledaj_okolo(kor, 1, TRAJANJE))      # A19: povremeno pogleda kroz prozor
    print("STUP", broj, stup.name, "šaka od ramena %.2f ruke" % v, AN.provjera(kor), AN.stanje(kor))
    for f in (1, 30, 60, 90):                                             # šaka ostaje na stupu kroz njihanje?
        scn.frame_set(f)
        p = kor.matrix_world @ rig.pose.bones["podlaktica_" + ruka].tail
        os_ = KT.kt(stup, "Stup").translation
        print("STUP  kadar", f, "šaka-os %.3f" % (Vector((p.x - os_.x, p.y - os_.y)).length / MJ), "m")
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_hodnik", (5.2, -0.15, 1.55), (-1.0, 0.3, 1.0), 22, (1920, 1080)),
                                 ("9x16_stup", (3.3, -0.9, 1.3), (1.0, 0.5, 1.05), 22, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new("CAM_stup_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_04_Bus_Stup", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    scn.frame_set(40)
    scn.render.filepath = D + "renderi/proba_A16_%s.png" % ime
    bpy.ops.render.render(write_still=True)

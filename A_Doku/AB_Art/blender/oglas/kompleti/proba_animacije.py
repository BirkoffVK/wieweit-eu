# Proba A04 + A06: tri lika (mala, srednja, velika građa) sjednu na kauč u SC_05 i drže mobitel.
# blender -b SC_05_Living_Room.blend --python proba_animacije.py -- [slike|spremi] [pct]
# Uvijek sprema kompleti/PROBA_A04_A06_Kauc.blend; renderi: renderi/proba_A04_A06_*.png (spremi = bez rendera)
import bpy, sys, math
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg and not arg[0].isdigit() else "slike"
pct = int(arg[-1]) if arg and arg[-1].isdigit() else 60

scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
print("PROBA KT", KT.dodaj_kontakte())
for k in bpy.data.collections:                       # postojeći lik scene ne smeta u kadru
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
kauc = next(o for o in scn.objects if o.instance_collection and o.instance_collection.name == "DB_Kauc")
likovi = [(107, 1, None), (100, 2, None), (104, 3, None)]       # broj, mjesto, povećanje mobitela (None = prema šaci)
for broj, mjesto, pov in likovi:
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    AN.A04_sjedni(kor, kauc, mjesto)
    AN.A06_drzi_mobitel(kor, povecanje=pov)
    print("PROBA", broj, AN.provjera(kor), "mobitel x%.2f" % bpy.data.objects["EK_Telefon_" + kor.name].scale.x, kor["noge"])
    g = rig.pose.bones["glava"]; print("PROBA glava", broj, [round(math.degrees(a), 1) for a in g.rotation_euler], "smjer", tuple(round(v, 2) for v in (g.tail - g.head).normalized()))

def kamera(ime, lok, cilj, lens):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new(ime, cd); scn.collection.objects.link(c)
    c.location = kauc.matrix_world @ (Vector(lok) * MJ)
    c.rotation_euler = ((kauc.matrix_world @ (Vector(cilj) * MJ)) - c.location).to_track_quat("-Z", "Y").to_euler()
    return c

KADROVI = (("siroko", (0.0, -2.9, 1.15), (0.0, 0.0, 0.6), 30),
           ("mali", (-0.75, -0.95, 0.95), (-0.6, 0.0, 0.62), 30),
           ("veliki", (0.75, -1.05, 1.15), (0.6, 0.0, 0.75), 30),
           ("bok", (-2.4, -1.2, 0.75), (0.0, 0.0, 0.55), 30),
           ("rame_veliki", (1.35, -0.02, 1.6), (0.6, -0.48, 0.95), 40),
           ("profil_srednji", (-0.9, -0.9, 1.25), (0.0, -0.1, 1.1), 40))
KAM = [(ime, kamera("CAM_proba_" + ime, lok, cilj, lens), (1920, 1080)) for ime, lok, cilj, lens in KADROVI]
scn.render.resolution_percentage = pct
AN.spremi_blend("PROBA_A04_A06_Kauc", KAM)                          # uvijek: likovi, kamere i poze u .blend
if nacin == "spremi": KAM = []
for ime, kam, (w, h) in KAM:
    scn.camera = kam
    scn.render.resolution_x, scn.render.resolution_y = w, h
    scn.render.filepath = D + "renderi/proba_A04_A06_%s.png" % ime
    bpy.ops.render.render(write_still=True)
    print("PROBA render", ime)

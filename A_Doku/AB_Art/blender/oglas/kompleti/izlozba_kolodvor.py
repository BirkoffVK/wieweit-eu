# Izložba kompleta B: katalog (x oko 0) i složeni kolodvor (x oko 200).
import bpy, math, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D)
import importlib, priroda as P, kolodvor as K
importlib.reload(P); importlib.reload(K)
MJ = K.MJ
scn = bpy.context.scene
scn.render.engine = "BLENDER_EEVEE"; scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"
K.izgradi_kit()
if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()

def kolek(ime):
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime); scn.collection.children.link(k)
    return k
S = kolek("IZ_Svjetlo")
sd = bpy.data.lights.get("IZ_Sunce") or bpy.data.lights.new("IZ_Sunce", "SUN")
sd.energy = 4.0; sd.angle = math.radians(3); sd.color = (1.0, 0.96, 0.88)
so = bpy.data.objects.new("IZ_Sunce", sd); S.objects.link(so); so.rotation_euler = (math.radians(50), 0, math.radians(-30))
P.nebo(scn)
cd = bpy.data.cameras.get("IZ_Kamera") or bpy.data.cameras.new("IZ_Kamera")
cam = bpy.data.objects.new("IZ_Kamera", cd); S.objects.link(cam); scn.camera = cam
I = lambda ime, kol, x, y, z=0.0, r=0.0: P.instanca(ime, kol, (x, y, z), r)

# ---------- katalog ----------
C = kolek("IZ_Katalog")
P.tlo(C, 120, ime="IZ_Tlo_Kat", loc=(0, 10, -0.003))           # ispod tla kolodvora (z-fight)
for ime, x, y in (("KO_Sat", -7, 0), ("KO_Svjetiljka", -5, 0), ("KO_Klupa", -3, 0), ("KO_Kolica", -0.5, 0), ("KO_Koferi", 1.5, 0),
                  ("KO_VozniRed", 3.2, 0), ("KO_Zardinjera", 5, 0), ("KO_Ograda", 7, 0), ("KO_TelegrafskiStup", 9, 0),
                  ("KO_StupMreze", 11, 1.5), ("KO_Kiosk", -10, 0)):
    I(ime, C, x, y)
I("KO_Zgrada", C, -4, 9); I("KO_Tunel", C, 9, 10)
I("KO_Peron", C, -12, -6); I("KO_Kolosijek", C, -12, -6 - 1.65 * MJ); I("KO_Nadstresnica", C, -12, -6, 1.3 * MJ)

def snimi(ime, kam, cilj, lens, w, h, pct=100):
    cam.location = Vector(kam); cam.rotation_euler = (Vector(cilj) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.lens = lens; cd.clip_end = 1000
    r = scn.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
    if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "IMAGE"
    r.image_settings.file_format = "PNG"
    r.filepath = D + "renderi/" + ime + ".png"
    bpy.ops.render.render(write_still=True)

# ---------- složeni kolodvor (x oko 200) ----------
X = 200.0
KS = K.kolodvor_scena if hasattr(K, "kolodvor_scena") else None
L_ = kolek("IZ_Kolodvor")
P.tlo(L_, 400, ime="IZ_Tlo_Kol", loc=(X, 40, 0))
SEG = 10 * MJ
for i in range(-6, 6):
    I("KO_Kolosijek", L_, X + (i + 0.5) * SEG, 0)
YP = 1.65 * MJ; ZP = 1.3 * MJ; WP = 3.6 * MJ
for i in range(-2, 2):
    for j in range(3):
        I("KO_Peron" if j == 0 else "KO_Peron_Sredina", L_, X + (i + 0.5) * SEG, YP + j * WP)
for i in (-1, 0):
    I("KO_Nadstresnica", L_, X + (i + 0.5) * SEG, YP, ZP)
I("KO_Zgrada", L_, X - 1.0, YP + 3 * WP - 0.6, ZP)
I("KO_Kiosk", L_, X + 9.5, YP + 2 * WP + 0.5, ZP)
I("KO_Sat", L_, X - 8.5, YP + 0.9, ZP, 0)
for x in (-11.5, -4.0, 4.0, 11.0):
    I("KO_Svjetiljka", L_, X + x, YP + 0.9, ZP)
for x in (-6.5, 6.5):
    I("KO_Klupa", L_, X + x, YP + 2.2, ZP, 0)
I("KO_Kolica", L_, X - 11.0, YP + 3.0, ZP, 0.3)
I("KO_Koferi", L_, X - 2.0, YP + 1.6, ZP, 0.2)
I("KO_VozniRed", L_, X + 8.5, YP + 4.6, ZP)
for x in (-9.5, 4.5, 12.0):
    I("KO_Zardinjera", L_, X + x, YP + 5.0, ZP)
# druga strana pruge: telegrafski stupovi, ograda, drveće, brežuljci, tunel
YT = -3.2
xs_t = [X - 25 + k * 9 for k in range(7)]
for x in xs_t:
    I("KO_TelegrafskiStup", L_, x, YT, 0, 0)
for yo in (-0.6, -0.2, 0.2, 0.6):
    K.zice(L_, [(x, YT + yo * MJ, (6.5 - 0.3 + 0.16) * MJ) for x in xs_t], provjes=0.3, ime="IZ_Zica_%d" % int(yo * 10 + 10))
for k in range(24):
    I("KO_Ograda", L_, X - 28 + k * 2.5 * MJ, YT - 1.0, 0)
P.rasprsi(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Okruglo_3", "PR_Drvo_Cunj_1"], L_, (X - 40, X + 40, YT - 18, YT - 3),
          22, 21, (0.85, 1.2), razmak=3.5)
P.rasprsi(["PR_Grm_1", "PR_Grm_2", "PR_Grm_Cvjetni_1"], L_, (X - 30, X + 30, YT - 4, YT - 1.6), 18, 22, razmak=1.4)
P.rasprsi(["PR_Trava_1", "PR_Trava_2", "PR_Trava_3", "PR_Cvjetici_Bijeli", "PR_Cvjetici_Zuti"], L_, (X - 30, X + 30, YT - 3, -1.5),
          220, 23, (0.8, 1.3))
P.rasprsi(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Cunj_2"], L_, (X - 40, X + 40, YP + 3 * WP + 4, YP + 3 * WP + 16),
          18, 24, (0.9, 1.25), razmak=4.0)
P.brijeg("IZ_Brijeg_K1", L_, 160, 30, 6.0, "#8CC45A", 31, loc=(X, 22, -0.2))
P.brijeg("IZ_Brijeg_K2", L_, 220, 40, 11.0, "#A9D282", 32, loc=(X - 20, 40, -0.2))
bpy.data.objects["IZ_Brijeg_K1"].rotation_euler.z = 0
I("KO_Tunel", L_, X - 6 * SEG - 0.0, 0, 0, math.pi / 2)
for ime, x, y, z in (("PR_Oblak_1", -20, 70, 22), ("PR_Oblak_3", 10, 80, 26), ("PR_Oblak_2", 35, 65, 20)):
    P.instanca(ime, L_, (X + x, y, z), 0.0, 1.6)

# parni vlak iz vozila/parna_lokomotiva.blend (mjerilo vozila x 1.82 = mjerilo likova)
VS = 1.82
if "ParnaLokomotiva" not in bpy.data.collections:
    with bpy.data.libraries.load(r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila/parna_lokomotiva.blend", link=False) as (a, b):
        b.collections = ["ParnaLokomotiva", "PutnickiVagoni"]
    for c in b.collections: scn.collection.children.link(c)
vl = bpy.data.objects.get("IZ_Vlak") or bpy.data.objects.new("IZ_Vlak", None)
if vl.name not in L_.objects: L_.objects.link(vl)
vl.location = (X + 8.0, 0, 0.75 * MJ); vl.scale = (VS, VS, VS)
for ime in ("ParnaLok", "ParnaTender", "Vagon_1", "Vagon_2", "Vagon_3"):
    o = bpy.data.objects[ime]; o.parent = vl

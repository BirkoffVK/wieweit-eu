# Izložba kompleta A: katalog predmeta (x oko 0) i krajolik složen raspršivanjem (x oko 300).
import bpy, math, sys
from mathutils import Vector
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti")
import importlib, priroda as P; importlib.reload(P)

scn = bpy.context.scene
scn.render.engine = "BLENDER_EEVEE"
scn.view_settings.view_transform = "Standard"
scn.view_settings.look = "None"
if hasattr(scn.eevee, "use_shadows"): scn.eevee.use_shadows = True

P.izgradi_kit()

def kolek(ime):
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime); scn.collection.children.link(k)
    return k

# ---------- svjetlo, nebo, kamera ----------
S = kolek("IZ_Svjetlo")
sd = bpy.data.lights.get("IZ_Sunce") or bpy.data.lights.new("IZ_Sunce", "SUN")
sd.energy = 4.0; sd.angle = math.radians(3); sd.color = (1.0, 0.96, 0.88)
so = bpy.data.objects.new("IZ_Sunce", sd); S.objects.link(so)
so.rotation_euler = (math.radians(48), 0, math.radians(-35))
P.nebo(scn)
cd = bpy.data.cameras.get("IZ_Kamera") or bpy.data.cameras.new("IZ_Kamera")
cam = bpy.data.objects.new("IZ_Kamera", cd); S.objects.link(cam); scn.camera = cam

# ---------- katalog ----------
K = kolek("IZ_Katalog")
P.tlo(K, 80, ime="IZ_Tlo_Katalog", loc=(8, 4, 0))
redovi = [
    ["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Okruglo_3", "PR_Drvo_Cunj_1", "PR_Drvo_Cunj_2", "PR_Maslina_1", "PR_Maslina_2"],
    ["PR_Grm_1", "PR_Grm_2", "PR_Grm_Cvjetni_1", "PR_Grm_Cvjetni_2", "PR_Kamen_3", "PR_Kamen_1", "PR_Kamen_2"],
    ["PR_Trava_1", "PR_Trava_2", "PR_Trava_3", "PR_Tulipani_Crveni", "PR_Tulipani_Zuti", "PR_Tulipani_Rozi",
     "PR_Cvjetici_Bijeli", "PR_Cvjetici_Zuti", "PR_Cvjetici_Ljubicasti", "PR_Kamencic"],
]
razmak = [2.6, 1.3, 0.45]
y = [4.0, 0.6, -1.0]
for r, red in enumerate(redovi):
    w = razmak[r] * (len(red) - 1)
    for i, ime in enumerate(red):
        P.instanca(ime, K, (-w / 2 + i * razmak[r] + 8, y[r], 0))
for i, ime in enumerate(["PR_Oblak_1", "PR_Oblak_2", "PR_Oblak_3"]):
    P.instanca(ime, K, (-2 + i * 10, 30, 9 + i))

# ---------- krajolik ----------
L = kolek("IZ_Krajolik")
X0 = 300.0
P.tlo(L, 300, ime="IZ_Tlo_Krajolik", loc=(X0, 40, 0))
P.brijeg("IZ_Brijeg_1", L, 140, 30, 5.0, "#8CC45A", 3, loc=(X0, 28, -0.2))
P.brijeg("IZ_Brijeg_2", L, 150, 40, 9.0, "#A3CF79", 8, loc=(X0 - 12, 48, -0.2))
P.brijeg("IZ_Brijeg_3", L, 220, 50, 14.0, "#BCDB9C", 13, loc=(X0 - 30, 75, -0.2))
put = lambda p: abs((p.x - X0) - 1.5 * math.sin(p.y * 0.25)) < 1.6           # zemljani put kroz sredinu
pm = bpy.data.materials.get("IZ_Put") or P.mat("IZ_Put", "#D9B98A", 0.95)
import bmesh
bm = bmesh.new(); vs = []
for j in range(80):
    yy = -22 + j * 0.8; xx = X0 + 1.5 * math.sin(yy * 0.25)
    vs.append((bm.verts.new((xx - 1.1, yy, 0.01)), bm.verts.new((xx + 1.1, yy, 0.01))))
for a, b in zip(vs, vs[1:]): bm.faces.new((a[0], a[1], b[1], b[0]))
P.novi_obj("IZ_Put", bm, [pm], L)
drvo = ["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Okruglo_3", "PR_Drvo_Okruglo_1", "PR_Drvo_Cunj_1", "PR_Drvo_Cunj_2"]
P.rasprsi(drvo, L, (X0 - 30, X0 + 30, 6, 30), 26, 1, (0.8, 1.25), izbjegni=put, razmak=3.0)
P.rasprsi(["PR_Grm_1", "PR_Grm_2", "PR_Grm_Cvjetni_1", "PR_Grm_Cvjetni_2"], L, (X0 - 16, X0 + 16, -2, 20), 30, 2, izbjegni=put, razmak=1.2)
P.rasprsi(["PR_Trava_1", "PR_Trava_2", "PR_Trava_3"], L, (X0 - 12, X0 + 12, -6, 12), 260, 3, (0.8, 1.4), izbjegni=put)
P.rasprsi(["PR_Tulipani_Crveni", "PR_Tulipani_Zuti", "PR_Tulipani_Rozi", "PR_Cvjetici_Bijeli", "PR_Cvjetici_Zuti",
           "PR_Cvjetici_Ljubicasti"], L, (X0 - 10, X0 + 10, -5, 8), 60, 4, izbjegni=put)
P.rasprsi(["PR_Kamen_1", "PR_Kamen_2", "PR_Kamencic", "PR_Kamencic"], L, (X0 - 3.5, X0 + 3.5, -6, 30), 40, 5, (0.6, 1.3),
          izbjegni=lambda p: not (1.2 < abs((p.x - X0) - 1.5 * math.sin(p.y * 0.25)) < 2.4))
P.rasprsi(["PR_Drvo_Okruglo_2", "PR_Drvo_Cunj_1"], L, (X0 - 70, X0 + 70, 45, 70), 40, 6, (0.9, 1.3), razmak=4.0)
for i, (ime, x, z) in enumerate([("PR_Oblak_3", -25, 22), ("PR_Oblak_1", 8, 26), ("PR_Oblak_2", 30, 20), ("PR_Oblak_1", -50, 28),
                                 ("PR_Oblak_2", 55, 25)]):
    P.instanca(ime, L, (X0 + x, 90 + i * 6, z), 0.0, 1.6)
# more na desnoj strani krajolika (za rivu se koristi isto)
P.more(L, 120, 200, loc=(X0 + 120, 60, 0.02), ime="IZ_More")
obm = bmesh.new(); bmesh.ops.create_grid(obm, x_segments=1, y_segments=1, size=0.5)
for v in obm.verts: v.co.x *= 3.0; v.co.y *= 200
ob_ = P.novi_obj("IZ_Obala", obm, [P.M("Obala", "#D8CBB0", 0.9)], L); ob_.location = (X0 + 59.5, 60, 0.012)

def snimi(ime, kam, cilj, lens, w, h, pct=100):
    cam.location = Vector(kam); cam.rotation_euler = (Vector(cilj) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.lens = lens; cd.clip_end = 1000
    r = scn.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
    if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "IMAGE"
    r.image_settings.file_format = "PNG"
    r.filepath = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/renderi/" + ime + ".png"
    bpy.ops.render.render(write_still=True)

# obala: masline i kamenje uz more (more počinje na x = X0 + 60)
P.rasprsi(["PR_Maslina_1", "PR_Maslina_2"], L, (X0 + 48, X0 + 57, 0, 30), 8, 11, (0.9, 1.2), razmak=3.5)
P.rasprsi(["PR_Kamen_1", "PR_Kamen_2", "PR_Kamen_3"], L, (X0 + 57.5, X0 + 60.5, -5, 35), 25, 12, (0.8, 1.6))

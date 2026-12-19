# Scene SC_01_City_Bus_Stop i SC_03_Cafe_Terrace u ulica.blend (svaka je zasebna Blender scena).
# Raspored se piše u stvarnim metrima (R), u svijet ide x MJ. Kamere: CAM_16x9_* i CAM_9x16_*.
import bpy, math, sys, importlib
from mathutils import Vector
OG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/"
D = OG + "kompleti/"
for p in (D, OG + "vozila", r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja"):
    if p not in sys.path: sys.path.insert(0, p)
import priroda as P, kolodvor as K, ulica as UL
for m in (P, K, UL): importlib.reload(m)
MJ = UL.MJ
VS = 1.82                                        # vozila (autobus) -> svijet likova

def kitovi():
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "KO_Kit" not in bpy.data.collections: K.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()

def nova_scena(ime):
    if bpy.context.window is None:                                               # pozadinski Blender: jedna scena po datoteci
        scn = bpy.context.scene; scn.name = ime
        scn.render.engine = "BLENDER_EEVEE"; scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"
        P.nebo(scn)
        return scn
    scn = bpy.data.scenes.get(ime)
    if scn:
        for o in list(scn.objects):
            if not o.name.startswith(("L3_", "Lik3")): bpy.data.objects.remove(o, do_unlink=True)
        for c in list(scn.collection.children):
            if not c.name.startswith("Lik3"): scn.collection.children.unlink(c)
    else:
        scn = bpy.data.scenes.new(ime)
    bpy.context.window.scene = scn
    scn.render.engine = "BLENDER_EEVEE"; scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"
    if hasattr(scn.eevee, "use_shadows"): scn.eevee.use_shadows = True
    P.nebo(scn)
    return scn

def kol(scn, ime):
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime)
    if k.name not in scn.collection.children: scn.collection.children.link(k)
    return k

def I(k, ime, x, y, z=0.0, rot=0.0, sk=1.0):
    return P.instanca(ime, k, (x * MJ, y * MJ, z * MJ), rot, sk)

def sunce(k, rz=-35, rx=50, e=4.0):
    sd = bpy.data.lights.new("Sunce_" + k.name, "SUN"); sd.energy = e; sd.angle = math.radians(3); sd.color = (1.0, 0.96, 0.88)
    so = bpy.data.objects.new("Sunce_" + k.name, sd); k.objects.link(so); so.rotation_euler = (math.radians(rx), 0, math.radians(rz))

def kamera(k, ime, kam, cilj, lens, format_):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_end = 2000
    c = bpy.data.objects.new(ime, cd); k.objects.link(c)
    c.location = Vector(kam) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    c["format"] = format_
    return c

def dodaj_vozilo(k, datoteka, kolekcija, korijen, loc, rot, sk):
    with bpy.data.libraries.load(OG + "vozila/" + datoteka, link=False) as (a, b):
        b.collections = [kolekcija]
    c = b.collections[0]; k.children.link(c)
    r = [o for o in c.objects if o.parent is None and o.name.startswith(korijen)][0]
    r.location = Vector(loc) * MJ; r.rotation_euler = (0, 0, rot); r.scale = (sk, sk, sk)
    return r

def lik(k, broj, loc, rot):
    try:
        import lik3_uvezi; importlib.reload(lik3_uvezi)
        if bpy.data.collections.get("Lik3_%d" % broj): return None
        root, rig = lik3_uvezi.uvezi_lika(broj, scena=bpy.context.scene)
        root.location = Vector(loc) * MJ; root.rotation_euler = (0, 0, rot)
        return root
    except Exception as e:
        return str(e)

def pozadina(k, x0, x1, y0, seed):
    P.brijeg("Brijeg_A_" + k.name, k, (x1 - x0) * MJ * 2.0, 30, 7.0, "#8CC45A", seed, loc=((x0 + x1) / 2 * MJ, y0 * MJ, -0.1))
    P.brijeg("Brijeg_B_" + k.name, k, (x1 - x0) * MJ * 2.6, 40, 12.0, "#A9D282", seed + 1, loc=((x0 + x1) / 2 * MJ - 10, y0 * MJ + 18, -0.1))
    for i, (ime, x, z) in enumerate((("PR_Oblak_1", -0.3, 20), ("PR_Oblak_3", 0.15, 24), ("PR_Oblak_2", 0.5, 19))):
        P.instanca(ime, k, (((x0 + x1) / 2 + x * (x1 - x0)) * MJ, y0 * MJ + 45 + i * 5, z), 0.0, 1.5)

# ===================================================== SC_01 =====================================================
def sc01():
    scn = nova_scena("SC_01_City_Bus_Stop")
    k = kol(scn, "SC01_Scena"); kv = kol(scn, "SC01_Vozila"); kk = kol(scn, "SC01_Kamere_Svjetlo")
    sunce(kk, rz=-40)
    P.tlo(k, 600, "#7DB84A", ime="SC01_Trava", loc=(0, 0, -0.005))
    YA = -9.0                                                                     # os ceste
    for i in range(-4, 5): I(k, "UL_Cesta", i * 10.0, YA)
    I(k, "UL_Prijelaz", 24.0, YA, 0.01)
    for i in range(-1, 4): I(k, "UL_Plocnik", i * 10.0 + 5, 3.7)                 # pločnik ispod kuća i iza njih
    # kuće
    I(k, "UL_Kuca_Krem", 0.0, 0.0, 0.15); I(k, "UL_Kuca_Roza", 8.95, 0.0, 0.15); I(k, "UL_Kuca_Zuta", 17.9, 0.0, 0.15)   # razmak 0.45 (vijenci)
    I(k, "UL_Kuca_Plava", 26.6, 0.0, 0.15)
    # stanica, rasvjeta, oprema
    I(k, "UL_Stanica", 1.0, -4.65, 0.15)
    for x in (-8.5, 6.0, 14.5, 30.0): I(k, "KO_Svjetiljka", x, -4.9, 0.15)
    I(k, "UL_StalakBicikl", 11.0, -3.3, 0.15, math.pi / 2)
    I(k, "KO_Zardinjera", 6.8, -2.4, 0.15); I(k, "KO_Zardinjera", 20.0, -2.4, 0.15); I(k, "KO_Klupa", 21.5, -4.3, 0.15)
    for x in (-13.0, 26.5):
        I(k, "UL_OkvirStabla", x, -3.6, 0.15); I(k, "PR_Drvo_Okruglo_1" if x < 0 else "PR_Drvo_Okruglo_2", x, -3.6, 0.3)
    # suprotna strana ceste
    for x in (-12.0, 12.0, 28.0):
        I(k, "UL_OkvirStabla", x, -14.4, 0.15); I(k, "PR_Drvo_Okruglo_3", x, -14.4, 0.3, 1.0)
    I(k, "KO_Zardinjera", -6.0, -14.8, 0.15); I(k, "KO_Svjetiljka", 14.0, -13.2, 0.15, math.pi)
    # park lijevo od kuća
    P.rasprsi(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Cunj_1", "PR_Drvo_Cunj_2"], k,
              (-45 * MJ, -6 * MJ, 1 * MJ, 40 * MJ), 22, 3, (0.85, 1.2), razmak=3.0)
    P.rasprsi(["PR_Trava_1", "PR_Trava_2", "PR_Cvjetici_Bijeli", "PR_Tulipani_Crveni"], k, (-40 * MJ, -6 * MJ, -1 * MJ, 15 * MJ), 120, 4)
    P.rasprsi(["PR_Drvo_Cunj_1", "PR_Drvo_Okruglo_2"], k, (-40 * MJ, 50 * MJ, 12 * MJ, 45 * MJ), 30, 5, (0.9, 1.3), razmak=3.5)
    P.rasprsi(["PR_Trava_1", "PR_Trava_3"], k, (-45 * MJ, 50 * MJ, -25 * MJ, -17 * MJ), 140, 6)
    pozadina(k, -40, 40, 45, 41)
    # vozila
    bus = dodaj_vozilo(kv, "autobus.blend", "Autobus", "Autobus", (-7.0, YA + 1.75, 0), 0.0, VS)
    bic = dodaj_vozilo(kv, "bicikl.blend", "Bicikl", "Bicikl", (11.0, -3.3, 0.15), math.pi / 2 + 0.05, MJ)
    # lik za mjerilo
    lk = lik(kk, 104, (3.6, -5.0, 0.15), -0.4)
    # kamere
    kamera(kk, "CAM_16x9_SC01_Pregled", (30, -38, 15), (8, -4, 1.5), 30, "16x9")
    kamera(kk, "CAM_16x9_SC01_Stanica", (6, -16, 2.2), (0, -3, 1.6), 30, "16x9")
    kamera(kk, "CAM_9x16_SC01_Stanica", (6.5, -11.5, 1.9), (1.2, -3.6, 1.7), 24, "9x16")
    kamera(kk, "CAM_9x16_SC01_Autobus", (2, -18, 1.4), (-7, -7.5, 1.6), 24, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC01_Pregled"]
    return {"lik": str(lk)}

# ===================================================== SC_03 =====================================================
def stol_sa_stolicama(k, tip, x, y, z, n, rnd_rot=0.0, salice=2, vaza=False):
    I(k, tip, x, y, z)
    d = 0.62
    for i in range(n):
        a = rnd_rot + 2 * math.pi * i / n
        cx, cy = x + math.cos(a) * d, y + math.sin(a) * d
        th = math.atan2(x - cx, -(y - cy))
        I(k, "UL_Stolica", cx, cy, z, th)
    for i in range(salice):
        a = rnd_rot + 2 * math.pi * i / n
        I(k, "UL_Salica", x + math.cos(a) * 0.2, y + math.sin(a) * 0.2, z + 0.76, a)
    if vaza: I(k, "UL_Vazica", x, y, z + 0.76)

def sc03():
    import uredjaji as UJ
    if "EK_Kit" not in bpy.data.collections: UJ.izgradi_kit()
    scn = nova_scena("SC_03_Cafe_Terrace")
    k = kol(scn, "SC03_Scena"); kk = kol(scn, "SC03_Kamere_Svjetlo")
    sunce(kk, rz=-30)
    P.tlo(k, 600, "#7DB84A", ime="SC03_Trava", loc=(0, 0, -0.005))
    for i in range(-3, 4):
        for j in range(-2, 1): I(k, "UL_Plocnik", i * 10.0, j * 10.0 + 2)
    XC, ZP, ZT = 3.0, 0.15, 0.6                                                    # kafić, razina trga, razina terase
    I(k, "UL_Kuca_Kafic", XC, 0.0, ZP)
    I(k, "UL_Kuca_Roza", -12.5, -2.5, ZP, -0.25)
    I(k, "UL_Kuca_Plava", 18.5, -1.0, ZP, 0.12)
    I(k, "UL_Terasa", XC, 0.0, ZP)
    # stolovi (terasa: x od XC-6.5 do XC+6.5, y od -6 do 0; vrata na x = XC)
    stol_sa_stolicama(k, "UL_StolOkrugliMramor", XC - 4.6, -3.9, ZT, 2, 0.0, 2, True)
    stol_sa_stolicama(k, "UL_StolCetvrtasti", XC - 2.2, -2.3, ZT, 2, math.pi / 2, 1)
    stol_sa_stolicama(k, "UL_StolCetvrtasti", XC - 1.4, -4.4, ZT, 2, 0.0, 1)
    stol_sa_stolicama(k, "UL_StolOkrugli", XC + 3.0, -2.0, ZT, 3, 0.4, 2, True)
    stol_sa_stolicama(k, "UL_StolOkrugliMramor", XC + 4.6, -4.3, ZT, 2, 0.0, 1, True)
    I(k, "EK_Telefon", XC + 4.35, -4.5, ZT + 0.775, 0.9)
    for x in (XC - 5.5, XC - 1.2, XC + 1.2, XC + 5.5): I(k, "UL_TeglaGrm", x, -0.55, ZT)
    I(k, "KO_Zardinjera", XC - 4.3, -5.55, ZT + 0.0); I(k, "KO_Zardinjera", XC + 3.6, -5.55, ZT)
    for x in (XC - 7.6, XC + 7.8): I(k, "KO_Svjetiljka", x, -6.6, ZP)
    # stupići s lancem
    xs = [-11.0, -8.6, -6.2]
    for x in xs: I(k, "UL_Stupic", x, -10.0, ZP)
    UL.lanac(k, [((x + (0.08 if i == 0 else -0.08 if i == len(xs) - 1 else 0)) * MJ, -10.0 * MJ, (ZP + 0.64) * MJ) for i, x in enumerate(xs)])
    # stabla i pozadina
    for x, y, ime in ((-20.0, -6.0, "PR_Drvo_Okruglo_1"), (-6.5, 4.0, "PR_Drvo_Okruglo_2"), (12.0, 5.0, "PR_Drvo_Cunj_1"),
                      (24.0, -6.0, "PR_Drvo_Okruglo_3"), (-3.0, 10.0, "PR_Drvo_Cunj_2"), (16.0, 12.0, "PR_Drvo_Cunj_1")):
        I(k, ime, x, y, ZP)
    P.rasprsi(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Cunj_1"], k, (-45 * MJ, 45 * MJ, 14 * MJ, 45 * MJ), 30, 7, (0.9, 1.3), razmak=3.5)
    pozadina(k, -40, 40, 40, 51)
    lk = lik(kk, 110, (XC - 9.0, -8.0, ZP), 0.3)
    kamera(kk, "CAM_16x9_SC03_Terasa", (XC + 3, -17.5, 6.0), (XC, -2.5, 2.0), 30, "16x9")
    kamera(kk, "CAM_16x9_SC03_Stol", (XC - 0.3, -5.5, 2.0), (XC - 4.2, -2.6, 1.1), 24, "16x9")
    kamera(kk, "CAM_9x16_SC03_Terasa", (XC + 1, -13.5, 3.4), (XC, -2.5, 3.0), 24, "9x16")
    kamera(kk, "CAM_9x16_SC03_Stol", (XC + 5.8, -5.4, 2.0), (XC + 3.0, -1.8, 1.1), 24, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC03_Terasa"]
    return {"lik": str(lk)}

def snimi_sve(scn, pct=100, samo=None):
    out = []
    for c in [o for o in scn.objects if o.type == "CAMERA" and "format" in o.keys()]:
        if samo and samo not in c.name: continue
        scn.camera = c
        w, h = (1920, 1080) if c["format"] == "16x9" else (1080, 1920)
        r = scn.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
        if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "IMAGE"
        r.image_settings.file_format = "PNG"
        r.filepath = D + "renderi/" + c.name.replace("CAM_", "").lower() + ".png"
        bpy.ops.render.render(write_still=True, scene=scn.name)
        out.append(c.name)
    return out

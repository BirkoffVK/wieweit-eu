# Drugi set: A31 vuče kovčeg na kotačićima - aerodrom (SC_08). 104 vuče kovčeg zdesna nalijevo, 107 vuče svoj
# slijeva nadesno i zaustavi se (A37); 100 stoji i gleda kroz prozor (A22). Sprema FILM_14_Aerodrom_Kofer.blend.
# blender -b SC_08_Airport.blend --python proba_kofer.py -- slike|spremi [pct]
import bpy, sys, math
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 9.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
KT.dodaj_kontakte()
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
T = lambda x, y: Vector((x * MJ, y * MJ, AN.tlo(x * MJ, y * MJ, iznad=0.6)))
put = lambda tocke: [T(x, y) for x, y in tocke]
kof = [o for o in scn.objects if o.instance_collection and o.instance_collection.name == "AE_KoferKotaci"][0]
kof2 = kof.copy(); scn.collection.objects.link(kof2); kof2.animation_data_clear()   # copy() dijeli akciju
L = {b: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for b in (104, 107, 100)}
k1 = AN.A02_hoda(L[104], put([(5.0, -1.05), (-3.5, -1.05)]), s(0.3), zauzeta="R")
pov104 = AN.A31_vuci_kofer(L[104], kof, 1, k1, ruka="R")
k = AN.A37_zaustavi_se(L[104], k1); scn.frame_set(k); AN.A01_disi(L[104], k, max(0.3, (scn.frame_end - k) / AN._fps()))
k2 = AN.A02_hoda(L[107], put([(-5.0, -1.75), (1.2, -1.75)]), s(1.0), zauzeta="L")
k = AN.A37_zaustavi_se(L[107], k2)
pov107 = AN.A31_vuci_kofer(L[107], kof2, 1, scn.frame_end, ruka="L")
scn.frame_set(k); AN.A01_disi(L[107], k, max(0.3, (scn.frame_end - k) / AN._fps()))
L[100].matrix_world = Matrix.Translation(T(-0.6, 0.4)) @ Matrix.Rotation(math.pi, 4, "Z")      # gleda prema prozoru (+y)
AN.A01_disi(L[100], 1, TRAJANJE, seed=100); AN.A22_gleda_kroz_prozor(L[100], s(0.5), 7.5, tocka=Vector((-0.6, 10.0, 1.3)) * MJ, seed=4)   # prozori dvorane na +y (bez KT_Pogled)
for b, kf, pv, x, kr in ((104, kof, pov104, "R", k1), (107, kof2, pov107, "L", scn.frame_end)):   # ZADNJI korak: šake, pa kovčeg za šakom
    print("KOFER sudari", b, AN.popravi_sudare(L[b], predmeti=[])); AN.A31_vuci_kofer(L[b], kf, 1, kr, ruka=x, povecanje=pv, saka_postoji=True)
for b, kf, pv, kr in ((104, kof, pov104, k1), (107, kof2, pov107, k2)):
    rig = AN.rig_od(L[b]); x = "R" if b == 104 else "L"; naj = 0.0; kot = 0.0; dos = 0.0
    for fr in range(2, kr + 1, 2):
        scn.frame_set(fr)
        h = rig.matrix_world @ rig.pose.bones["IK_saka_" + x].head
        hv = KT.kt(kf, "Hvat").translation; naj = max(naj, (h - hv).length / MJ * 100)
        w = KT.kt(kf, "Kotaci").translation; tl = AN.tlo(w.x, w.y, iznad=0.3, bez=(kf.name,))
        kot = max(kot, abs((w.z - KT.kt_svojstvo(kf, "Kotaci", "rub", 0.035 * MJ) * kf.scale.x) - tl) / MJ * 100)
        dos = max(dos, max(v for kk, v in AN.provjera(L[b]).items() if kk != "stanje"))
    scn.frame_set(kr // 2)
    nag = math.degrees((kf.matrix_world.to_3x3() @ Vector((0, 0, 1))).angle(Vector((0, 0, 1))))
    print("KOFER", b, "povećanje %.2f" % pv, "nagib %.0f°" % nag, "šaka-ručka najviše %.1f cm" % naj,
          "kotači-tlo najviše %.1f cm" % kot, "doseg najviše cm", dos)
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_kofer", (0.3, -6.0, 1.7), (0.3, -0.6, 0.7), 26, (1920, 1080)),
                                 ("9x16_kofer", (-1.5, -5.0, 1.5), (0.0, -0.8, 0.7), 24, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new("CAM_kofer_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_14_Aerodrom_Kofer", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (1.0, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.8):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A31_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)

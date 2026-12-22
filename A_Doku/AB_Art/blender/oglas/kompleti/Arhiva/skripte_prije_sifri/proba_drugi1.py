# Drugi set, prvi dio: A37 zaustavi se, A20 okreni se, A36 slegne ramenima - na pločniku SC_01.
# 107 dođe slijeva, zaustavi se, okrene prema 100 i slegne ramenima; 100 se okrene prema 107 pa slegne;
# 104 dođe zdesna, zaustavi se i okrene prema kameri. Sprema FILM_11_Plocnik_Okret.blend.
# blender -b SC_01_City_Bus_Stop.blend --python proba_drugi1.py -- slike|spremi [pct]
import bpy, sys, math
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 10.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:   # lik za mjerilo iz scene van
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
T = lambda x, y: Vector((x * MJ, y * MJ, AN.tlo(x * MJ, y * MJ, iznad=0.6)))
put = lambda tocke: [T(x, y) for x, y in tocke]
L = {b: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for b in (100, 107, 104)}
# 100 stoji kod stupa, gleda prema cesti
L[100].matrix_world = Matrix.Translation(T(1.35, -5.0)) @ Matrix.Rotation(0.0, 4, "Z")
# 107 dođe slijeva i stane 1,1 m lijevo od 100
k = AN.A02_hoda(L[107], put([(-3.0, -5.1), (0.15, -5.1)]), s(0.2))
k = AN.A37_zaustavi_se(L[107], k); k107_stao = k
KAM_T = Vector((0.9, -10.6, 1.4)) * MJ
k = AN.A20_okreni_se(L[107], (L[100].matrix_world.translation * 0.55 + KAM_T * 0.45), k + AN._kadrovi(0.2))
scn.frame_set(k); AN.A01_disi(L[107], k, 0.4)
k = AN.A20_okreni_se(L[100], L[107].matrix_world.translation * 0.55 + KAM_T * 0.45, k107_stao + AN._kadrovi(0.5))
scn.frame_set(k); k100 = AN.A36_slegne_ramenima(L[100], k + AN._kadrovi(0.3)); KAD = [k + AN._kadrovi(0.3 + 0.5)]
k = AN.A36_slegne_ramenima(L[107], k100 + AN._kadrovi(0.2)); KAD.append(k - AN._kadrovi(0.5))
scn.frame_set(k); AN.A01_disi(L[107], k, max(0.3, (scn.frame_end - k) / AN._fps()))
AN.A01_disi(L[100], 1, (k107_stao - 1) / AN._fps(), seed=100)
# 104 dođe zdesna, stane i okrene se prema kameri
k = AN.A02_hoda(L[104], put([(5.8, -4.95), (2.3, -4.95)]), s(1.2))
k = AN.A37_zaustavi_se(L[104], k)
k = AN.A20_okreni_se(L[104], Vector((0.9, -10.6, 1.4)) * MJ, k + AN._kadrovi(0.3), trajanje=0.7)
scn.frame_set(k); AN.A01_disi(L[104], k, max(0.3, (scn.frame_end - k) / AN._fps()), seed=104)
for b in (107, 100, 104):                                               # klizanje stopala na tlu + doseg
    rig = AN.rig_od(L[b]); naj = 0.0; dos = 0.0
    for x in ("L", "R"):
        prije = None
        for f in range(1, scn.frame_end + 1):
            scn.frame_set(f); p = rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].head
            if prije is not None and abs(p.z - prije.z) < 1e-4 and p.z < (rig.matrix_world @ rig.pose.bones["IK_stopalo_" + x].bone.head_local).z + 1e-3:   # samo stopalo na tlu
                naj = max(naj, (p - prije).xy.length if (p - prije).xy.length < 0.05 else 0.0)
            prije = p
            if f % 4 == 0: dos = max(dos, max(v for kk, v in AN.provjera(L[b]).items() if kk != "stanje"))
    scn.frame_set(scn.frame_end)
    print("OKRET", b, "klizanje mm/kadar", round(naj * 1000, 2), "doseg najviše cm", dos,
          "smjer na kraju °", round(math.degrees(AN._kut_korijena(L[b]))))
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_okret", (0.9, -10.6, 1.4), (0.9, -5.1, 1.1), 30, (1920, 1080)),
                                 ("9x16_okret", (0.2, -9.8, 1.4), (-0.1, -5.0, 1.05), 26, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_okret_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_11_Plocnik_Okret", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    print("OKRET kadrovi slijeganja", KAD)
    for f_ in [s(x) for x in (2.2, 2.7, 3.2, 3.8, 5.2, 7.5)] + KAD:
        sek = (f_ - 1) / AN._fps(); scn.frame_set(f_); scn.render.filepath = D + "renderi/proba_A20_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)

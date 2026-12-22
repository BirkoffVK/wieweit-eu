# A18 maše i A03 čeka: tri lika na autobusnom stajalištu (SC_01). 100 čeka bus (pogleda na ruku, uzdahne, pogleda niz
# ulicu prema busu), 104 mahne i kasnije i on čeka, 107 tipka po mobitelu, spremi ga i mahne.
# Sprema FILM_06_Stajaliste_Ceka_Mase.blend.
# blender -b SC_01_City_Bus_Stop.blend --python proba_stajaliste.py -- slike|spremi [pct]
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
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
BUS = Vector((-7.0, -7.25, 1.5)) * MJ                                  # autobus lijevo niz ulicu
MJESTA = {100: (2.7, -5.0, 0.25), 104: (-0.35, -4.95, -0.2), 107: (1.1, -5.15, 0.0)}   # na pločniku (rub je na y -5,45)
Z = {b: AN.tlo(x * MJ, y * MJ) for b, (x, y, r) in MJESTA.items()}
print("STAJ tlo", {b: round(z, 4) for b, z in Z.items()})


def postavi(broj, x, y, rot, disanje=TRAJANJE):
    st = bpy.data.collections.get("Lik3_%d" % broj)                     # lik za mjerilo u sceni -> makni, uvezi novog
    if st:
        for o in list(st.all_objects): bpy.data.objects.remove(o)
        bpy.data.collections.remove(st)
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    kor.matrix_world = Matrix.Translation((x * MJ, y * MJ, Z[broj])) @ Matrix.Rotation(rot, 4, "Z")
    AN.A01_disi(kor, 1, disanje, seed=broj)
    return kor


m = {}
kor = postavi(100, *MJESTA[100])                                     # čeka, gleda prema busu (lijevo)
AN.A03_ceka(kor, s(0.8), 3.0, ulica=BUS); AN.A03_ceka(kor, s(6.2), 3.0, ulica=BUS)
scn.frame_set(s(0.8) + AN._kadrovi(0.8)); m[100] = AN.provjera(kor)
kor = postavi(104, *MJESTA[104])
AN.A18_mase(kor, s(1.6), 1.2, ruka="L"); AN.A03_ceka(kor, s(4.6), 3.0, ruka="R", ulica=BUS)
scn.frame_set(s(1.6) + AN._kadrovi(0.6)); m[104] = AN.provjera(kor)
kor = postavi(107, *MJESTA[107], disanje=0.4)                       # disanje po odsječcima: glava s mobitelom gleda ekran
k = AN.A08a_vadi_mobitel(kor, s(0.4))
scn.frame_set(k); AN.A01_disi(kor, k, 3.4, seed=107); AN.A07_tipkaj(kor, k, 3.4, drzi="2")
k = AN.A08b_spremi_mobitel(kor, k + AN._kadrovi(3.4))
scn.frame_set(k); AN.A01_disi(kor, k, (scn.frame_end - k) / AN._fps(), seed=108)
AN.A18_mase(kor, k + AN._kadrovi(0.6), 1.2, ruka="R")
scn.frame_set(k + AN._kadrovi(1.2)); m[107] = AN.provjera(kor)
for b, p in m.items(): print("STAJ", b, {x: p[x] for x in p if x != "stanje"})
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_stajaliste", (0.9, -10.6, 1.4), (0.9, -5.1, 1.1), 32, (1920, 1080)),
                                 ("9x16_stajaliste", (1.0, -12.4, 1.55), (0.9, -4.9, 1.4), 24, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_end = 2000
    c = bpy.data.objects.new("CAM_staj_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok) * MJ
    c.rotation_euler = (Vector(cilj) * MJ - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_06_Stajaliste_Ceka_Mase", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (1.5, 2.0, 2.3, 3.2, 5.9, 6.6, 7.7, 8.6):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A03_A18_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)

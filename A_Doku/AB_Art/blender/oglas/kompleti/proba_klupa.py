# Prijelazi A05a/b i A08a/b: dva lika na klupi u parku (SC_07) - stoje, sjednu, izvade mobitel, tipkaju,
# spreme mobitel i ustanu (uz A01 disanje); treći stoji uz klupu, gleda okolo (A19) i stojeći izvadi mobitel.
# Sprema FILM_05_Park_Klupa.blend.
# blender -b SC_07_Park.blend --python proba_klupa.py -- slike|spremi [pct]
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
klupa = min((o for o in scn.objects if o.instance_collection and o.instance_collection.name == "KO_Klupa"),
            key=lambda o: (o.location - Vector((0.0, 7.6, 0)) * MJ).length)
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
# (broj, mjesto, pomak početka u s)
for broj, mjesto, d in ((107, 1, 0.0), (104, 2, 0.4)):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    AN.stani_pred(kor, klupa, mjesto, kadar=1)
    scn.frame_set(1); AN.A01_disi(kor, 1, 1.0 + d)
    k = AN.A05a_sjeda(kor, klupa, mjesto, s(1.0 + d))
    scn.frame_set(k); AN.A01_disi(kor, k, 0.5)
    k2 = AN.A08a_vadi_mobitel(kor, k + AN._kadrovi(0.5))
    scn.frame_set(k2); AN.A01_disi(kor, k2, 2.2); AN.A07_tipkaj(kor, k2, 2.2, drzi="2")
    k3 = AN.A08b_spremi_mobitel(kor, k2 + AN._kadrovi(2.2))
    scn.frame_set(k3); AN.A01_disi(kor, k3, 0.6)
    k4 = AN.A05b_ustaje(kor, k3 + AN._kadrovi(0.6))
    scn.frame_set(k4); AN.A01_disi(kor, k4, max(0.2, (scn.frame_end - k4) / AN._fps()))
    rez = []
    for f in (1, k - 1, k2 + 5, k4 + 2):
        scn.frame_set(f); rez.append((f, AN.provjera(kor)))
    print("KLUPA", broj, "noge", kor["noge"], "kadrovi sjeda/vadi/sprema/ustaje", k, k2, k3, k4)
    for f, p in rez: print("KLUPA   kadar", f, {x: p[x] for x in p if x != "stanje"})
# treći lik stoji uz kraj klupe, okrenut malo prema njima
kor, rig = lik3_uvezi.uvezi_lika(100, scena=scn)
kor.matrix_world = klupa.matrix_world.normalized() @ Matrix.Translation(Vector((1.25, -0.45, 0)) * MJ) @ Matrix.Rotation(0.5, 4, "Z")
AN.A01_disi(kor, 1, TRAJANJE)
AN.A19_pogledaj_okolo(kor, 1, 3.0, seed=2)
k = AN.A08a_vadi_mobitel(kor, s(3.4)); AN.A07_tipkaj(kor, k, 2.6, drzi="R")
k = AN.A08b_spremi_mobitel(kor, k + AN._kadrovi(2.6))
AN.A19_pogledaj_okolo(kor, k, (scn.frame_end - k) / AN._fps(), seed=3)
scn.frame_set(k - 3); print("KLUPA 100 stoji, s mobitelom", AN.provjera(kor))
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_klupa", (0.0, -4.4, 1.45), (0.0, 0.0, 0.8), 28, (1920, 1080)),
                                 ("9x16_klupa", (0.0, -4.8, 1.5), (0.0, 0.0, 0.85), 22, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new("CAM_klupa_" + ime, cd); scn.collection.objects.link(c)
    c.location = klupa.matrix_world @ (Vector(lok) * MJ)
    c.rotation_euler = ((klupa.matrix_world @ (Vector(cilj) * MJ)) - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_05_Park_Klupa", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (0.5, 1.6, 2.4, 3.4, 5.0, 7.4, 8.4, 9.6):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A05_A08_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)

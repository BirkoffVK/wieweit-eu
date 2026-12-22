# A15 pije kavu: dva lika jedan nasuprot drugome za četvrtastim stolom na terasi kafića (SC_03) piju kavu naizmjence;
# kamera sprijeda vidi oba lika iz profila.
# Sprema FILM_08_Terasa_Kava.blend.
# blender -b SC_03_Cafe_Terrace.blend --python proba_kava.py -- slike|spremi [pct]
import bpy, sys, math
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 7.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
inst = lambda ime: [o for o in scn.objects if o.instance_collection and o.instance_collection.name == ime]
stol = min(inst("UL_StolCetvrtasti"), key=lambda o: o.location.y)      # četvrtasti stol sprijeda, stolice lijevo i desno
stolice = sorted(inst("UL_Stolica"), key=lambda o: (o.location - stol.location).length)[:2]
salice = sorted(inst("UL_Salica"), key=lambda o: (o.location - stol.location).length)
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
NIZ = {107: (0.6, "R", "na_rubu"), 100: (3.4, "L", "auto")}         # kad pije, kojom rukom (prema kameri), noge
# mali: sjedne naprijed, noge spuštene ispod stola; debeli: stolica se odmakne dok trbuh ne izađe iz ploče
m = {}
for i, (broj, (poc, ruka, noge)) in enumerate(NIZ.items()):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn)
    AN.A04b_odmakni_od_stola(kor, stolice[i], stol, noge=noge); AN._ruke_uz_tijelo(kor, naprijed=0.3)         # slobodne ruke u krilu
    sal = salice[i] if i < len(salice) else None
    if sal is None:                                                     # treća šalica: kopija instance
        sal = salice[0].copy(); scn.collection.objects.link(sal)
    AN.salica_pred(kor, sal, ruka, stol=stol)
    print("KAVA", broj, "stolica odmaknuta", kor["odmak_stolice"], "šalica od sredine stola", round((sal.location - stol.location).xy.length, 3))
    print("KAVA", broj, "šalica na z", round(sal.location.z, 3), "tlo stola", round(AN.tlo(stol.location.x, stol.location.y), 3))
    AN.A01_disi(kor, 1, TRAJANJE, seed=broj)
    k = AN.A15_pije_kavu(kor, sal, s(poc), 2.5, ruka=ruka)
    for t in (0.2, 0.6, 0.8):
        scn.frame_set(s(poc) + round(t * (k - s(poc)))); p = AN.provjera(kor)
        m["%d t%.1f" % (broj, t)] = {x: p[x] for x in p if x != "stanje"}
    print("KAVA", broj, "nagib pri uzimanju", kor.get("nagib_kava", 0))
for x, p in m.items(): print("KAVA", x, p)
for i, broj in enumerate(NIZ):                                           # ZADNJI korak: šalica i šake ne u tijelu / stolu
    kor = bpy.data.objects["L3_%d" % broj]; kor["stol"] = stol.name
    sal = [o for o in scn.objects if o.instance_collection and o.instance_collection.name == "UL_SalicaBez" and o.animation_data and (o.location - kor.location).length < 1.2 * MJ]
    print("KAVA sudari", broj, AN.popravi_sudare(kor, predmeti=sal))
    naj = 0.0
    for fr in range(1, scn.frame_end + 1, 2):
        scn.frame_set(fr); naj = max(naj, max(v for x, v in AN.provjera(kor).items() if x != "stanje"))
    print("KAVA doseg poslije popravka najviše cm", broj, naj)
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_kava", (0.0, -3.4, 2.1), (0.0, 0.0, 1.0), 30, (1920, 1080)),
                                 ("9x16_kava", (0.0, -3.9, 2.2), (0.0, 0.0, 1.05), 24, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new("CAM_kava_" + ime, cd); scn.collection.objects.link(c)
    c.location = stol.location + Vector(lok) * MJ
    c.rotation_euler = ((stol.location + Vector(cilj) * MJ) - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_08_Terasa_Kava", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (0.9, 1.3, 1.8, 2.5, 3.7, 4.2, 4.7, 5.6):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A15_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)

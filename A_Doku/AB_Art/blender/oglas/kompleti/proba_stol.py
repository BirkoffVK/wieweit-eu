# Drugi set: A26 odloži mobitel na stol, A27 uzme ga sa stola, A28 tablet - terasa kafića (SC_03), četvrtasti stol.
# 107 izvadi mobitel, tipka, odloži ga na stol, pa ga opet uzme i tipka; 100 drži tablet i tipka po njemu, odloži ga
# na stol i opet uzme. Sprema FILM_12_Terasa_Stol.blend.
# blender -b SC_03_Cafe_Terrace.blend --python proba_stol.py -- slike|spremi [pct]
import bpy, sys, math
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 40
TRAJANJE = 8.0
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16                                      # probe: 16 uzoraka (brže); završni filmići 64
KT.dodaj_kontakte()
for k in bpy.data.collections:
    if k.name.startswith("Lik3_"): k.hide_render = True; k.hide_viewport = True
inst = lambda ime: [o for o in scn.objects if o.instance_collection and o.instance_collection.name == ime]
stol = min(inst("UL_StolCetvrtasti"), key=lambda o: o.location.y)
stolice = sorted(inst("UL_Stolica"), key=lambda o: (o.location - stol.location).length)[:2]
for o in inst("UL_Salica") + inst("UL_Vazica"):                       # stol prazan za uređaje
    if (o.location - stol.location).xy.length < 0.8 * MJ: o.hide_render = True; o.hide_viewport = True
scn.frame_start, scn.frame_end = 1, s(TRAJANJE)
x0, x1, y0, y1, vrh = AN._ploca_stola(stol)
L = {}
for i, (broj, noge) in enumerate(((107, "na_rubu"), (100, "auto"))):
    kor, rig = lik3_uvezi.uvezi_lika(broj, scena=scn); L[broj] = kor
    AN.A04b_odmakni_od_stola(kor, stolice[i], stol, noge=noge); AN._ruke_uz_tijelo(kor, naprijed=0.3); AN.kljuc(kor, 1)
    AN.A01_disi(kor, 1, TRAJANJE, seed=broj)
mj = {}
# 107: mobitel
k = L[107]; f = AN.A08a_vadi_mobitel(k, s(0.3)); f = AN.A07_tipkaj(k, f, 1.4, drzi="2")
f_od = AN.A26_odlozi_mobitel(k, stol, f, ruka="R"); f = AN.A27_uzmi_mobitel(k, f_od + AN._kadrovi(1.6), ruka="R")
AN.A07_tipkaj(k, f, (scn.frame_end - f) / AN._fps() - 0.1, drzi="2")
mj[107] = (f_od, f)
# 100: tablet
k = L[100]; AN.A06_drzi_mobitel(k, uredjaj="EK_Tablet_Lezi", kadar=1)
f = AN.A07_tipkaj(k, s(0.2), 2.2, drzi="L")
f_od = AN.A26_odlozi_mobitel(k, stol, f + AN._kadrovi(0.2), ruka="L"); f = AN.A27_uzmi_mobitel(k, f_od + AN._kadrovi(1.4), ruka="L")
AN.A07_tipkaj(k, f, (scn.frame_end - f) / AN._fps() - 0.1, drzi="2")
mj[100] = (f_od, f)
for b, (f_od, f_uz) in mj.items():
    kor = L[b]; mob = AN._mob_obj(kor); naj = 0.0
    for fr in range(1, scn.frame_end + 1, 2):
        scn.frame_set(fr); naj = max(naj, max(v for kk, v in AN.provjera(kor).items() if kk != "stanje"))
    scn.frame_set(f_od + 3); p = mob.matrix_world.translation
    print("STOL", b, "sudar", kor.get("sudar_uredjaja"), mob.name, "povećanje %.2f" % mob.scale.x, "odložen kadar", f_od, "uzet", f_uz,
          "na stolu: iznad ploče %.1f mm" % ((p.z - vrh) / MJ * 1000), "unutar ploče", x0 < p.x < x1 and y0 < p.y < y1,
          "doseg najviše cm", naj)
for b in (107, 100): print("SUDAR popravljeno kadrova", b, AN.popravi_sudare(L[b]))   # ZADNJI korak
for b in (107, 100):                                                    # sudari kroz cijeli film (uređaj u ruci + šake)
    kor = L[b]; rig = AN.rig_od(kor); r = kor["m_saka"]; los = {}
    for fr in range(1, scn.frame_end + 1, 2):
        scn.frame_set(fr); mob = AN._mob_obj(kor)
        f_ = AN._sudari_uredjaja(kor, r, razmak=0.0)
        ruke = {x: rig.pose.bones["IK_saka_" + x].head.copy() for x in ("L", "R")}
        M = mob.matrix_basis.copy()
        if mob.scale.x < 1e-3: M = Matrix.Translation((0, 0, 99))      # uređaj još u džepu
        for k_ in f_(M, ruke): los.setdefault(k_, []).append(fr)
    print("SUDAR", b, {k_: (len(v), v[:6]) for k_, v in los.items()} or "nema")
KAM = []
for ime, lok, cilj, lens, wh in (("16x9_stol", (0.0, -3.4, 2.1), (0.0, 0.0, 0.95), 30, (1920, 1080)),
                                 ("9x16_stol", (0.0, -3.9, 2.2), (0.0, 0.0, 1.0), 24, (1080, 1920))):
    cd = bpy.data.cameras.new(ime); cd.lens = lens
    c = bpy.data.objects.new("CAM_stol_" + ime, cd); scn.collection.objects.link(c)
    c.location = stol.location + Vector(lok) * MJ
    c.rotation_euler = ((stol.location + Vector(cilj) * MJ) - c.location).to_track_quat("-Z", "Y").to_euler()
    KAM.append((ime, c, wh))
scn.render.resolution_percentage = pct
AN.spremi_blend("FILM_12_Terasa_Stol", KAM)
if nacin == "spremi": KAM = []
im = scn.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "PNG"
for ime, c, (w, h) in KAM[:1]:
    scn.camera = c; scn.render.resolution_x, scn.render.resolution_y = w, h
    for sek in (1.0, 2.0, 2.9, 3.3, 4.0, 4.8, 5.4, 6.6):
        scn.frame_set(s(sek)); scn.render.filepath = D + "renderi/proba_A26_%03d.png" % s(sek)
        bpy.ops.render.render(write_still=True)

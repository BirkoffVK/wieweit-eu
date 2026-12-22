# Video-Sprint V-00a: zajedničke geste na sva tri lika (107, 100, 104) u SC_05.
#   0,5 s A57 jedan kim, 1,6 s A57 dva kima; 3,0 / 4,4 / 5,8 / 7,2 s A178 prema četiri cilja (naprijed u visini očiju,
#   gore 2 m, dolje na pod 1,5 m ispred, u stranu 60°); 100: 9,0 s varijanta (a) gesta pa namig, 11,0 s varijanta (b)
#   oko se nakon geste otvara uz osmijeh; 13,0 s potpisi (100 namig, 104 spori treptaj + zadovoljan, 107 uši).
# Sprema Video-Out-blender/PROBA_A57_A178_Geste.blend.
#   blender -b SC_05_Living_Room.blend --python proba_geste.py -- slike|spremi [pct]
import bpy, sys, math
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice
MJ = KT.MJ
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "slike"; pct = int(arg[1]) if len(arg) > 1 else 50
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
scn.frame_start, scn.frame_end = 1, s(16.0)
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
T = lambda x, y: Vector((x * MJ, y * MJ, AN.tlo(x * MJ, y * MJ, iznad=1.2)))
MJESTA = {107: (-0.2, -1.0), 100: (1.0, -1.0), 104: (2.2, -1.0)}             # jedinice modela, svi gledaju -y (kamera)
L = {b: lik3_uvezi.uvezi_lika(b, scena=scn)[0] for b in MJESTA}
for b, (x, y) in MJESTA.items(): L[b].matrix_world = Matrix.Translation(T(x, y)); AN._mjere(L[b])

def kamera(ime, lok, cilj, lens):
    cd = bpy.data.cameras.new(ime); cd.lens = lens; cd.clip_end = 200
    c = bpy.data.objects.new("CAM_geste_" + ime, cd); scn.collection.objects.link(c)
    c.location = Vector(lok); c.rotation_euler = (Vector(cilj) - c.location).to_track_quat("-Z", "Y").to_euler()
    return c
KAM = kamera("9x16_sva_tri", Vector((1.0, -5.2, 1.35)) * MJ, Vector((1.0, -1.0, 0.85)) * MJ, 30)
scn.camera = KAM
oci = {b: bpy.data.objects["L3_%d_ANCHOR_eyes" % b].matrix_world.translation.copy() for b in MJESTA}
KRUPNO = {b: kamera("krupno_%d" % b, oci[b] + Vector((0, -0.75, 0.02)), oci[b] + Vector((0, 0, -0.02)), 50) for b in MJESTA}
SREDNJE = {b: kamera("srednje_%d" % b, oci[b] + Vector((0, -2.1, -0.1)), oci[b] + Vector((0, 0, -0.32)), 35) for b in MJESTA}

# ---------------- radnja ----------------
for b in MJESTA: AN.A01_disi(L[b], 1, 16.0, seed=b, treptanje=False)
mjere = {}
def glava_kut(b, f0, f1):
    rig = AN.rig_od(L[b]); g = rig.pose.bones["glava"]
    scn.frame_set(f0); a = (rig.matrix_world @ g.matrix).to_3x3() @ Vector((0, 0, 1))      # lokalno z = naprijed (lice)
    scn.frame_set(f1); c = (rig.matrix_world @ g.matrix).to_3x3() @ Vector((0, 0, 1))
    return round(math.degrees(a.angle(c)), 1)

# V-00a-01: A57
K_KIM1, K_KIM2 = s(0.5), s(1.6)
for b in MJESTA:
    k1 = AN.A57_kimni(L[b], K_KIM1); k2 = AN.A57_kimni(L[b], K_KIM2, puta=2)
    d1 = round(K_KIM1 + 0.4 * (k1 - K_KIM1)); d2 = round(K_KIM2 + 0.2 * (k2 - K_KIM2))
    mjere[("kim", b)] = (glava_kut(b, K_KIM1, d1), glava_kut(b, K_KIM2, d2))
DUBOKO = [round(K_KIM1 + 0.4 * AN._kadrovi(0.4)), round(K_KIM2 + 0.2 * AN._kadrovi(0.8))]

# V-00a-02: A178, četiri cilja
def ciljevi(b):
    x, y = MJESTA[b]; z_oci = oci[b].z
    return {"naprijed": Vector((x * MJ, (y - 3.0) * MJ, z_oci)), "gore": Vector((x * MJ, (y - 1.2) * MJ, 2.0 * MJ)),
            "dolje": Vector((x * MJ, (y - 1.5) * MJ, T(x, y).z)),
            "strana": Vector(((x + 2.5 * math.sin(math.radians(60))) * MJ, (y - 2.5 * math.cos(math.radians(60))) * MJ, z_oci))}
ODM = {"naprijed": s(3.0), "gore": s(4.4), "dolje": s(5.8), "strana": s(7.2)}
SREDINA = {}
for b in MJESTA:
    for ime, k0 in ODM.items():
        k1 = AN.A178_odmjeri(L[b], ciljevi(b)[ime], k0); fm = round(k0 + 0.5 * (k1 - k0)); SREDINA[ime] = fm
        rig = AN.rig_od(L[b]); pbs = rig.pose.bones; r = L[b]["odmjeri_ruka"]; oko = L[b]["odmjeri_oko"]
        scn.frame_set(fm)
        ruka = (pbs["podlaktica_" + r].tail - pbs["nadlaktica_" + r].head).length
        duljina = pbs["nadlaktica_" + r].bone.length + pbs["podlaktica_" + r].bone.length
        P = "L3_%d_ANCHOR_oko_" % b
        prema = (KAM.matrix_world.translation - bpy.data.objects[P + oko].matrix_world.translation).normalized()
        naprijed = ((rig.matrix_world @ pbs["glava"].matrix).to_3x3() @ Vector((0, 0, 1))).normalized()
        mjere[("odmjeri", b, ime)] = dict(ruka=r, udio=round(ruka / duljina, 2), glava=glava_kut(b, k0, fm), oko=oko,
                                         oko_prema_kameri=round(prema.dot(naprijed), 2))

# varijante namiga (samo 100): (a) gesta pa zaseban namig, (b) otvaranje oka uz osmijeh
r100 = AN.rig_od(L[100])
KA = s(9.0); ka = AN.A178_odmjeri(L[100], ciljevi(100)["strana"], KA); lik3_lice.namigni(r100, ka + 4, strana=L[100]["odmjeri_oko"], osmijeh=0.7)
KB = s(11.0); kb = AN.A178_odmjeri(L[100], ciljevi(100)["strana"], KB, namig=True)
VAR = {"a": [KA + 9, ka - 2, ka + 8, ka + 16], "b": [KB + 9, kb - 2, kb + 4, kb + 12]}

# V-00a-03: potpisi
KP = s(13.0)
lik3_lice.namigni(r100, KP, strana="L", osmijeh=0.7)
r104 = AN.rig_od(L[104]); lik3_lice.trepni(r104, KP, trajanje=16); lik3_lice.izraz(r104, "zadovoljan", kadar=KP + 18)
lik3_lice.izraz(r104, "neutralan", kadar=KP)
lik3_lice.mrdni_usima(AN.rig_od(L[107]), KP)
POTPIS = {100: KP + 6, 104: KP + 8, 107: KP + 6}
# 104 pojačano (prijedlog): oko dulje zatvoreno, obrve opuštene dolje, glava se malo nagne i kimne, pa zadovoljan
KP2 = s(14.2); g104 = r104.pose.bones["glava"]; g104.rotation_mode = "XYZ"
lik3_lice.izraz(r104, "neutralan", kadar=KP2)
for f_, t_ in ((KP2, 0.0), (KP2 + 7, 1.0), (KP2 + 15, 1.0), (KP2 + 22, 0.0)): lik3_lice.treptaj(r104, t_, kadar=f_)
for f_, v_ in ((KP2, 0.0), (KP2 + 7, -0.45), (KP2 + 15, -0.45), (KP2 + 22, 0.1)): lik3_lice.obrve(r104, v_, 0.0, kadar=f_)
scn.frame_set(KP2); gr0 = g104.rotation_euler.copy(); AN._ocisti(r104, ("glava",), KP2, KP2 + 30)
for f_, kim_, nag_ in ((KP2, 0, 0), (KP2 + 9, 7, 6), (KP2 + 15, 7, 6), (KP2 + 30, 0, 0)):
    g104.rotation_euler = (gr0.x + math.radians(kim_), gr0.y, gr0.z + math.radians(nag_)); g104.keyframe_insert("rotation_euler", frame=f_)
lik3_lice.izraz(r104, "zadovoljan", kadar=KP2 + 22); lik3_lice.usta(r104, "osmijeh", 1.0, kadar=KP2 + 7)
POTPIS["104_pojacano"] = KP2 + 11

for b in MJESTA: print("GESTE sudari", b, AN.popravi_sudare(L[b], predmeti=[]))
dos = {b: 0.0 for b in MJESTA}
for f in range(1, scn.frame_end + 1, 2):
    scn.frame_set(f)
    for b in MJESTA: dos[b] = max(dos[b], max(v for kk, v in AN.provjera(L[b]).items() if kk != "stanje"))
print("GESTE doseg najviše cm", dos)
for k_, v in mjere.items(): print("GESTE", k_, v)
print("GESTE kadrovi kim", DUBOKO, "odmjeri", SREDINA, "varijante", VAR, "potpisi", POTPIS)

AN.spremi_blend("PROBA_A57_A178_Geste", [("9x16", KAM, (1080, 1920))], mapa=OUT)

# ---------------- slike ----------------
if nacin == "slike":
    im = scn.render.image_settings
    if hasattr(im, "media_type"): im.media_type = "IMAGE"
    im.file_format = "PNG"
    def slika(kam, f, ime, postotak):
        scn.camera = kam; scn.frame_set(f); scn.render.resolution_percentage = postotak
        scn.render.filepath = D + "renderi/proba_geste_%s.png" % ime; bpy.ops.render.render(write_still=True)
        return scn.render.filepath
    for i, f in enumerate(DUBOKO): slika(KAM, f, "A57_kim%d_%03d" % (i + 1, f), pct)
    for ime, f in SREDINA.items(): slika(KAM, f, "A178_%s_%03d" % (ime, f), pct)
    for v, fs in VAR.items():
        for f in fs: slika(KRUPNO[100], f, "namig_%s_%03d" % (v, f), 35)
    for b, f in POTPIS.items():
        lik = int(str(b).split("_")[0])
        for vrsta, kam in (("krupno", KRUPNO[lik]), ("srednje", SREDNJE[lik])):
            put = slika(kam, f, "potpis_%s_%s_1080" % (b, vrsta), 100)
            img = bpy.data.images.load(put); img.scale(360, 640)
            img.filepath_raw = put.replace("_1080", "_360"); img.file_format = "PNG"; img.save()

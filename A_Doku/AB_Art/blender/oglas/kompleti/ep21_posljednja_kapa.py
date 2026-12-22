# EP21 Posljednja kapa (Video-Sprint V-21). 100 u prepun kovčeg gura još jednu kapu (tri stanja kovčega, rezovi na 037
# i 052), odmjeri procjep (A178), namigne i pritisne poklopac podlakticama (A184). Pola sekunde mira, poklopac odskoči,
# posljednja kapa poleti i sjedne mu na glavu (F06). 100 pogleda kovčeg i nasmije se (F03).
# Kovčeg (tijelo, poklopac na šarki, postolje) i kape lokalno u skripti, kao u probi A184; posljednja kapa ima obod
# (izdvaja je oblik, jer je sve bijelo). Čista bijela scena po V-00-Pregled 5.7. Kamera po V-21 kamera.
#   blender -b SC_05_Living_Room.blend --python ep21_posljednja_kapa.py -- scena|radnja|film|spremi [pct] [radna_mapa]
import bpy, sys, math, os, bmesh
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
nacin = arg[0] if arg else "scena"; pct = int(arg[1]) if len(arg) > 1 else 50
RAD = arg[2] if len(arg) > 2 else None
OUT = (RAD + "/out/") if RAD else r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Out-blender/"
REN = (RAD + "/renderi/") if RAD else D + "renderi/"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
if RAD: sys.path.insert(0, RAD)
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice, cista_scena as CS
s = lambda sek: 1 + AN._kadrovi(sek)
scn = bpy.context.scene
scn.eevee.taa_render_samples = 16
scn.frame_start, scn.frame_end = 1, s(10.0) - 1
KRAJ = scn.frame_end
KT.dodaj_kontakte()
for k in [k for k in bpy.data.collections if k.name.startswith("Lik3_")]:
    for o in list(k.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(k)
O = bpy.data.objects
INFO = lambda *a: print("EP21", *a)
T = lambda x, y: Vector((x, y, AN.tlo(x, y, iznad=0.6)))

def kutija(ime, dim, loc, ishodiste=(0, 0, 0)):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector(((v.co.x - ishodiste[0]) * dim[0], (v.co.y - ishodiste[1]) * dim[1], (v.co.z - ishodiste[2]) * dim[2]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); o.location = Vector(loc); scn.collection.objects.link(o); return o
def kapa_obod(ime, r):                                                   # kruna + obod (kao EP20), ishodište na dnu
    me = bpy.data.meshes.new(ime); bm = bmesh.new()
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r * 0.88, depth=r * 1.1)
    for v in g["verts"]: v.co.z += r * 0.55 + r * 0.06
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r * 1.45, radius2=r * 1.45, depth=r * 0.06)
    for v in g["verts"]: v.co.z += r * 0.03
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); scn.collection.objects.link(o); return o
def vidljiv(o, raspon):
    o.hide_render = o.hide_viewport = True; o.keyframe_insert("hide_render", frame=1); o.keyframe_insert("hide_viewport", frame=1)
    for a, b in raspon:
        for f, v in ((a, False), (b + 1, True)):
            o.hide_render = o.hide_viewport = v; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

# ---------------- lik ----------------
L = lik3_uvezi.uvezi_lika(100, scena=scn)[0]; AN._mjere(L); rig = AN.rig_od(L)
for o in [o for o in O if o.name.startswith("L3_100_") and o.name.rsplit("_", 1)[-1] in ("kapa", "pletena", "sesir", "hat", "cap")]:
    o.hide_render = o.hide_viewport = True; INFO("sakrivena vlastita kapa", o.name)
P = T(0.6, -0.35)
L.matrix_world = Matrix.Translation(P)                                   # gleda -y
AN._osvjezi()
oci = lambda: O["L3_100_ANCHOR_eyes"].matrix_world.translation.copy()
H = oci().z - P.z

# ---------------- kovčeg (kao proba A184) ----------------
kuk = (rig.matrix_world @ rig.pose.bones["natkoljenica_L"].head).z
rame = (rig.matrix_world @ rig.pose.bones["nadlaktica_L"].head).z
trbuh = rig.matrix_world @ Vector((0, L["m_sprijeda"] + rig.pose.bones["tijelo"].head.y, 0))
sir, dub, vis, deb = 0.62 * H, 0.38 * H, 0.13 * H, 0.03 * H
y_pred = trbuh.y - 0.03
vrh_post = kuk + 0.4 * (rame - kuk) - vis - deb
X = P.x
kutija("EP21_Postolje", (sir * 0.9, dub * 0.9, vrh_post - P.z - 0.002), (X, y_pred - dub / 2, P.z + 0.002), (0, 0, -0.5))
kutija("EP21_Kofer", (sir, dub, vis), (X, y_pred - dub / 2, vrh_post + 0.004), (0, 0, -0.5))
POK = kutija("EP21_Poklopac", (sir, dub, deb), (X, y_pred - dub, vrh_post + 0.004 + vis + 0.003), (0, -0.5, -0.5))
POK.rotation_euler.x = math.radians(50); POK.keyframe_insert("rotation_euler", frame=1)
Z_RUB = vrh_post + 0.004 + vis
PROCJEP = Vector((X, y_pred - dub * 0.45, Z_RUB + 0.03))
# kape u kovčegu: 1 (od 001), još 2 (od 037), posljednja s obodom (od 052, leti na glavu)
KV = [kutija("EP21_KapaViri_%d" % i, (0.2 * H, 0.08 * H, 0.05 * H), (X + dx * H, y_pred - dy * H, Z_RUB + 0.002), (0, 0, -0.5))
      for i, (dx, dy) in enumerate(((0.05, 0.03), (-0.17, 0.09), (0.16, 0.2)))]
ZADNJA = kapa_obod("EP21_KapaZadnja", 0.085)
Z_P = Vector((X - 0.02, y_pred - dub * 0.35, Z_RUB - 0.04)); ZADNJA.location = Z_P; ZADNJA.rotation_euler = (math.radians(-35), 0, 0)
K = {}

# v2 (20. 12., V-00 5.8): bez rezova - kovčeg je pun od početka, posljednju kapu 100 drži u rukama i sam je ugura (A146, A148);
# scenarij pogleda, emocije jak, glava bez trzaja, mirna kamera iz cijelog filma, bijeli zid iza.
ZID = kutija("EP21_Zid", (6.0, 0.1, 4.0), (P.x, P.y + 1.0, 2.0 - 0.002))
import emocije as EM
def E(ime, od, do): EM.emocija(L, ime, "jak", od=od, do=max(od + 3, do), prijelaz=4, glava=False)
Z_CILJ = Vector((X - 0.02, y_pred - dub * 0.35, Z_RUB - 0.065))           # dno posljednje kape u procjepu (kruna viri)
if nacin != "scena":
    ZADNJA.rotation_euler = (0, 0, 0)
    AN.A01_disi(L, 1, 3.4, seed=100, treptanje=False)
    L["drzi"] = ZADNJA.name; L["drzi_rel"] = 0.0; AN._postavi_stanje(L, L="predmet", R="predmet")
    scn.frame_set(1); AN._osvjezi(); _c, _s, _d, _h = AN._drzanje(L, ZADNJA)
    _gore = max(0.0, Z_RUB + 0.05 * H + 0.03 - (_c.z - _h / 2))         # dno kape iznad kapa koje vire iz kovčega
    AN.A146_nosi_predmet(L, ZADNJA, 1, s(1.5), gore=_gore); K["drzi"] = 1; INFO("drži više za", round(_gore, 3))           # posljednja kapa u rukama od prve sličice
    Z_NAD = Z_CILJ + Vector((0, 0.03, 0.065 + 0.05 * H + 0.02))         # spusti je nad procjep (u dosegu), pa upadne
    kg = AN.A148_spusti_predmet(L, ZADNJA, Z_NAD, s(1.5), trajanje=1.1); K["ugurao"] = kg
    k_pusti = s(1.5) + int(AN._kadrovi(1.1) * 0.55); K["pusti"] = k_pusti   # A148 pusti kapu, ona odmah upadne
    ZADNJA.location = Z_NAD; ZADNJA.keyframe_insert("location", frame=k_pusti)
    for f_ in (k_pusti + 5, kg): ZADNJA.location = Z_CILJ; ZADNJA.keyframe_insert("location", frame=f_)
    ko = AN.A178_odmjeri(L, PROCJEP, max(kg + 1, s(2.75)), trajanje=0.6, ruka="R"); K["odmjeri"] = max(kg + 1, s(2.75))
    k_n = ko + 1; lik3_lice.namigni(rig, k_n, strana="L", trajanje=12, osmijeh=0.9); K["namig"] = k_n      # u kameru
    k_p0 = max(k_n + 12, s(3.5)); k1 = AN.A184_pritisni_poklopac(L, POK, k_p0, trajanje=1.1); K["pritisnut"] = k1
    for kp in KV:                                                       # kape u kovčegu se stisnu pod poklopcem
        kp.scale.z = 1.0; kp.keyframe_insert("scale", index=2, frame=k1 - 8); kp.scale.z = 0.15; kp.keyframe_insert("scale", index=2, frame=k1)
    ZADNJA.location = Z_CILJ; ZADNJA.keyframe_insert("location", frame=k1 - 14)   # poklopac je potisne prije nego dođe do nje
    P0 = Z_CILJ - Vector((0, 0, 0.045)); ZADNJA.location = P0; ZADNJA.keyframe_insert("location", frame=k1 - 6)
    k_od = s(5.5); k2 = AN.A184b_odskoci_poklopac(L, POK, k_od); K["odskok"] = k_od
    for kp in KV:
        kp.keyframe_insert("scale", index=2, frame=k_od); kp.scale.z = 1.0; kp.keyframe_insert("scale", index=2, frame=k_od + 4)
    scn.frame_set(k2); AN.A01_disi(L, k2, (KRAJ - k2) / AN._fps(), seed=101, treptanje=False)
    AN._ocisti(rig, ("glava",), 0, k_od - 1)                             # disanje ne vodi glavu (A178/A184 ključevi ostaju)
    AN._ocisti(rig, ("glava",), k2 + 1, KRAJ + 1)
    # let kape: luk iz procjepa (malo prema kameri, ne preko lica) na tjeme; na slijetanju Child Of na kost glave
    k_l = k_od + AN._kadrovi(1.0); K["sletjela"] = k_l
    scn.frame_set(k_l); AN._osvjezi(); gl = rig.pose.bones["glava"]; vrh = rig.matrix_world @ gl.tail
    P1 = vrh - Vector((0, 0, 0.03)); n = k_l - k_od
    ZADNJA.location = P0; ZADNJA.rotation_euler = (0, 0, 0); ZADNJA.keyframe_insert("location", frame=k_od); ZADNJA.keyframe_insert("rotation_euler", frame=k_od)
    for i in range(1, n + 1):
        t = i / n; p = P0.lerp(P1, t); p.z += 0.75 * 4 * t * (1 - t)
        if i < n: p.y -= 0.18 * math.sin(math.pi * t)
        ZADNJA.location = p; ZADNJA.rotation_euler = (math.radians(360 * t), 0, math.radians(40 * t))
        ZADNJA.keyframe_insert("location", frame=k_od + i); ZADNJA.keyframe_insert("rotation_euler", frame=k_od + i)
    scn.frame_set(k_l); bpy.context.view_layer.update()
    c = ZADNJA.constraints.new("CHILD_OF"); c.target = rig; c.subtarget = "glava"
    c.inverse_matrix = (rig.matrix_world @ gl.matrix).inverted()
    c.influence = 0.0; c.keyframe_insert("influence", frame=k_l - 1); c.influence = 1.0; c.keyframe_insert("influence", frame=k_l)
    # scenarij pogleda (A174 do 70°; A178/A184/A184b imaju svoju glavu)
    kam_t = lambda: P + Vector((0.55, -1.2, H + 0.1))                     # približno mjesto kamere
    kapa_t = lambda: ZADNJA.matrix_world.translation.copy()
    POG = [(kapa_t, 1, s(0.6), 0.8), (lambda: PROCJEP, s(0.65), kg - 2, 0.85), (kam_t, k1 + 1, k_od - 1, 0.6),
           (kapa_t, k2 + 1, k_l - 3, 0.9), (kam_t, k_l + 2, s(8.0), 0.6), (lambda: PROCJEP, s(8.1), s(9.0), 0.8), (kam_t, s(9.05), KRAJ, 0.6)]
    for cilj, od, do, udio in POG:
        if do <= od: continue
        AN._ocisti(rig, ("glava",), od - 1, do + 1)
        for f_ in list(range(od, do, 3)) + [do]:
            scn.frame_set(f_); cc = cilj(); AN.A174_gledaj(L, cc, glava=udio, najvise=70.0, kadar=f_); rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f_)
            if f_ % 6 == 0: lik3_lice.pogled_u(rig, cc, kadar=f_)
    # emocije (jak): svaki korak svoja
    E("zadovoljan", 1, s(0.6)); E("fokus", s(0.65), ko - 2)                # još jedna stane
    E("veseo", k_n, k_p0 - 1)                                             # namig - sigurno stane
    E("ljut", k_p0, k1)                                                   # pritisne svom snagom
    E("zadovoljan", k1 + 1, k_od - 1)                                     # zatvoreno!
    E("iznenadjen", k_od, k_l + s(0.8))                                   # odskoči, kapa leti, sleti na glavu
    E("razmislja", k_l + s(0.85), s(8.05))                                # hm...
    E("odusevljen", s(8.1), KRAJ)                                         # sad sve stane - smije se
    K["F06"] = k_l + 3; K["F03"] = s(8.1)
    INFO("glava trzaji prije", AN.zagladi_kost(L, "glava", 1, KRAJ, najvise=6.0))
    INFO("kadrovi", K)

# ---------------- kamera: mirna, iz cijelog filma (V-00 5.8 pravilo 14) ----------------
cd = bpy.data.cameras.new("EP21"); cd.lens = 35; cd.clip_start = 0.02; cd.clip_end = 2000
KAM = bpy.data.objects.new("CAM_EP21_9x16", cd); scn.collection.objects.link(KAM)
PTS = []
for f_ in list(range(1, KRAJ, 6)) + [KRAJ]:
    scn.frame_set(f_)
    for o in [o for o in L.children_recursive if o.type == "MESH" and o.visible_get()] + [POK, ZADNJA, O["EP21_Kofer"]]:
        PTS += [o.matrix_world @ Vector(c) for c in o.bound_box]
lo = Vector([min(p[i] for p in PTS) for i in range(3)]); hi = Vector([max(p[i] for p in PTS) for i in range(3)])
Tc = (lo + hi) / 2; d = Vector((-math.sin(math.radians(25)), math.cos(math.radians(25)), -0.18)).normalized()
r_ = d.cross(Vector((0, 0, 1))).normalized(); u_ = r_.cross(d); tv = 0.95 * 18.0 / cd.lens; th = tv * 1080 / 1920
for _ in range(3):
    dist = max(max(abs((p - Tc).dot(r_)) / th, abs((p - Tc).dot(u_)) / tv) - (p - Tc).dot(d) for p in PTS)
    C = Tc - d * dist
    xs = [(p - C).dot(r_) / (p - C).dot(d) for p in PTS]; ys = [(p - C).dot(u_) / (p - C).dot(d) for p in PTS]
    d = (d + r_ * (max(xs) + min(xs)) / 2 + u_ * (max(ys) + min(ys)) / 2).normalized(); r_ = d.cross(Vector((0, 0, 1))).normalized(); u_ = r_.cross(d)
    Tc = C + d * dist
dist = max(max(abs((p - Tc).dot(r_)) / th, abs((p - Tc).dot(u_)) / tv) - (p - Tc).dot(d) for p in PTS)
KAM.location = Tc - d * dist; KAM.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
INFO("kamera", tuple(round(x, 2) for x in KAM.location), "udaljenost", round(dist, 2))

def _mat(ime, boja, hrap=0.6):
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (1.0,)
    pb = m.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    return m
def _oboji(uzorak, m):
    import fnmatch
    for o in scn.objects:
        if o.type == "MESH" and fnmatch.fnmatchcase(o.name, uzorak) and not o.data.materials: o.data.materials.append(m)
_oboji("EP21_Kofer", _mat("EP21_Kofer", (0.62, 0.18, 0.16), 0.45))
_oboji("EP21_Poklopac", _mat("EP21_Poklopac", (0.62, 0.18, 0.16), 0.45))
_oboji("EP21_Postolje", _mat("EP21_Postolje", (0.55, 0.45, 0.35), 0.7))
_oboji("EP21_KapaViri_*", _mat("EP21_KapaViri", (0.2, 0.45, 0.75), 0.8))
_oboji("EP21_KapaZadnja", _mat("EP21_KapaZadnja", (0.95, 0.75, 0.1), 0.7))
_oboji("EP21_Zid", _mat("EP21_Zid", (0.9, 0.9, 0.9), 0.8))
# CS.ocisti(...) - čista bijela scena kasnije, kad su sve epizode u boji gotove (Kresimir 20. 12.)
scn.camera = KAM; scn.render.resolution_x, scn.render.resolution_y = 1080, 1920; scn.render.resolution_percentage = pct
AN.spremi_blend("EP21_Dnevni_Kovceg", [("9x16", KAM, (1080, 1920))], mapa=OUT)

im = scn.render.image_settings
if nacin == "film":
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"
    scn.render.ffmpeg.format = "MPEG4"; scn.render.ffmpeg.codec = "H264"; scn.render.ffmpeg.constant_rate_factor = "HIGH"
    scn.render.filepath = REN + "EP21_10s_H01_C01_9x16_INT_animatic.mp4"
    bpy.ops.render.render(animation=True)

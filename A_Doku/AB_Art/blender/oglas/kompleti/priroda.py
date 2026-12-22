# KOMPLET A - priroda i nebo (oglasi Wie weit?), proceduralno, low-poly.
# Svaki predmet je zasebna kolekcija u "PR_Kit" (izvan prikaza); scene ga koriste kao instancu kolekcije:
#     instanca("PR_Drvo_Okruglo_1", kolekcija, (x, y, z), rot_z, skala)
#     rasprsi(["PR_Grm_1", "PR_Grm_2"], kolekcija, (xmin, xmax, ymin, ymax), broj, seed)
# Mjere su u stvarnim metrima pomnožene s MJ (svijet likova: lik 1,2 m ~ čovjek 1,75 m).
# Nebo: nebo(scena); more: more(kolekcija, ...); tlo: tlo(kolekcija, ...).
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix, noise
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, lin

MJ = 0.686

def M(name, hexcol, rough=0.8, **kw):
    return mat("PR_" + name, hexcol, rough, **kw)

MAT = dict(
    list1=[M("List1", "#6FAF3E"), M("List2", "#5E9E35"), M("List3", "#83BE4B")],
    list2=[M("ListTam1", "#4F8B34"), M("ListTam2", "#3F7A2E"), M("ListTam3", "#5C9A3C")],
    jela=[M("Jela1", "#2F6B3A"), M("Jela2", "#3A7A42"), M("Jela3", "#2A5F35")],
    maslina=[M("Maslina1", "#8FA36A"), M("Maslina2", "#7C9160"), M("Maslina3", "#A0B27A")],
    deblo=M("Deblo", "#7A5236"), deblo_m=M("DebloMaslina", "#8A7A68"),
    trava=[M("Trava1", "#6DB040"), M("Trava2", "#5A9E36"), M("Trava3", "#86C255")],
    kamen=[M("Kamen1", "#A8A49B"), M("Kamen2", "#94918A"), M("Kamen3", "#B9B5AC")],
    oblak=[M("Oblak1", "#FFFFFF", 1.0), M("Oblak2", "#F1F4F8", 1.0)],
    stabljika=M("Stabljika", "#4E9233"),
    cvijet=dict(crvena=M("CvCrvena", "#E0403A", 0.6), zuta=M("CvZuta", "#F4C534", 0.6), roza=M("CvRoza", "#EE8FB5", 0.6),
                bijela=M("CvBijela", "#FAF7EE", 0.6), ljub=M("CvLjubicasta", "#9C6FD0", 0.6), srediste=M("CvSrediste", "#F2B92C", 0.6)),
)

# ---------- osnovne gradnje (bmesh) ----------
def novi_obj(ime, bm, mats, kol, glatko=False):
    for f in bm.faces: f.smooth = glatko
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(ime, me); kol.objects.link(o)
    return o

def mi_od(mats, m):
    if m not in mats: mats.append(m)
    return mats.index(m)

def ico(bm, mats, c, r, boje, rnd, sub=1, sc=(1, 1, 1), trz=0.14, z_min=None):
    res = bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    vs = res["verts"]
    for v in vs:
        p = Vector((v.co.x * sc[0], v.co.y * sc[1], v.co.z * sc[2]))
        p += Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * trz * r
        if z_min is not None: p.z = max(p.z, z_min)
        v.co = p + Vector(c)
    lica = {f for v in vs for f in v.link_faces}
    for f in lica: f.material_index = mi_od(mats, rnd.choice(boje))
    if z_min is not None:                                                  # 19. 12.: spljošteno dno jedne boje (z-fight)
        for f in lica:
            if all(abs(v.co.z - (z_min + c[2])) < 1e-6 for v in f.verts): f.material_index = mi_od(mats, boje[0])
    return vs

def cijev(bm, mats, p0, p1, r0, r1, m, seg=6):
    d = Vector(p1) - Vector(p0)
    R = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    T = Matrix.Translation((Vector(p0) + Vector(p1)) / 2) @ R
    res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r0, radius2=r1, depth=d.length, matrix=T)
    for f in {f for v in res["verts"] for f in v.link_faces}: f.material_index = mi_od(mats, m)

def stozac(bm, mats, c, r, h, boje, rnd, seg=7, trz=0.06):
    T = Matrix.Translation(Vector(c) + Vector((0, 0, h / 2)))
    res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=True, segments=seg, radius1=r, radius2=0.0, depth=h, matrix=T)
    for v in res["verts"]:
        if v.co.z < c[2] + h * 0.9:
            v.co += Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.5, 0.5))) * trz * r
    for f in {f for v in res["verts"] for f in v.link_faces}: f.material_index = mi_od(mats, rnd.choice(boje))

# ---------- kit ----------
def kit_kolekcija():
    kit = bpy.data.collections.get("PR_Kit")
    if kit is None:
        kit = bpy.data.collections.new("PR_Kit"); bpy.context.scene.collection.children.link(kit)
    return kit
def predmet(ime):
    kit = kit_kolekcija()
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime); kit.children.link(k)
    return k

# ---------- drveće ----------
def drvo_okruglo(ime, seed, visina=5.0, boje=None):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    h = visina * MJ; boje = boje or MAT["list1"]
    vrh = Vector((rnd.uniform(-0.1, 0.1), rnd.uniform(-0.1, 0.1), h * 0.5))
    cijev(bm, mats, (0, 0, -0.05), vrh, 0.17 * h / 3.4, 0.10 * h / 3.4, MAT["deblo"], seg=7)
    for i in range(2):                                         # grane
        a = rnd.uniform(0, 6.28)
        cijev(bm, mats, vrh * 0.85, vrh + Vector((math.cos(a) * 0.45, math.sin(a) * 0.45, 0.35)) * h / 3.4,
              0.07 * h / 3.4, 0.04 * h / 3.4, MAT["deblo"], seg=5)
    kc = vrh + Vector((0, 0, h * 0.22))
    R = 0.36 * h
    ico(bm, mats, kc, R * 0.9, boje, rnd, sub=1, trz=0.12)
    for i in range(rnd.randint(4, 6)):
        a = rnd.uniform(0, 6.28); e = rnd.uniform(-0.2, 0.7)
        p = kc + Vector((math.cos(a) * R * 0.6, math.sin(a) * R * 0.6, e * R * 0.6))
        ico(bm, mats, p, R * rnd.uniform(0.5, 0.7), boje, rnd, sub=1, trz=0.14)
    return novi_obj(ime, bm, mats, k)

def drvo_cunj(ime, seed, visina=6.0):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    h = visina * MJ
    cijev(bm, mats, (0, 0, -0.05), (0, 0, h * 0.25), 0.10 * h / 4, 0.07 * h / 4, MAT["deblo"], seg=6)
    n = 4
    for i in range(n):
        t = i / n
        z = h * (0.15 + 0.62 * t)
        r = h * (0.30 - 0.19 * t)
        stozac(bm, mats, (0, 0, z), r, h * (0.38 - 0.08 * t), MAT["jela"], rnd, seg=7)
    return novi_obj(ime, bm, mats, k)

def maslina(ime, seed, visina=3.5):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    h = visina * MJ; s = h / 2.4
    pts = [Vector((0, 0, -0.05))]
    for i in range(1, 5):                                      # uvijeno deblo
        pts.append(Vector((rnd.uniform(-0.12, 0.12) * s, rnd.uniform(-0.12, 0.12) * s, h * 0.38 * i / 4)))
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        cijev(bm, mats, a, b, (0.17 - 0.02 * i) * s, (0.15 - 0.02 * i) * s, MAT["deblo_m"], seg=7)
    top = pts[-1]
    for j in range(3):                                         # tri grane s krošnjama
        a = j * 2.1 + rnd.uniform(-0.3, 0.3)
        kraj = top + Vector((math.cos(a) * 0.55 * s, math.sin(a) * 0.55 * s, 0.45 * s))
        cijev(bm, mats, top, kraj, 0.09 * s, 0.05 * s, MAT["deblo_m"], seg=6)
        for q in range(3):
            b = rnd.uniform(0, 6.28)
            p = kraj + Vector((math.cos(b) * 0.3 * s, math.sin(b) * 0.3 * s, rnd.uniform(0.1, 0.35) * s))
            ico(bm, mats, p, rnd.uniform(0.42, 0.55) * s, MAT["maslina"], rnd, sub=1, sc=(1.2, 1.2, 0.8), trz=0.12)
    return novi_obj(ime, bm, mats, k)

# ---------- grmlje, trava, cvijeće, kamenje ----------
def grm(ime, seed, sirina=1.2, cvjetovi=None):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    w = sirina * MJ
    vrhovi = []
    for i in range(rnd.randint(3, 5)):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(0, 0.25) * w
        r = rnd.uniform(0.28, 0.4) * w
        c = (math.cos(a) * d, math.sin(a) * d, r * 0.75)
        ico(bm, mats, c, r, MAT["list2"], rnd, sub=1, sc=(1, 1, 0.85), trz=0.15, z_min=0.0)
        vrhovi.append((Vector(c), r))
    if cvjetovi:
        for i in range(14):
            c, r = rnd.choice(vrhovi)
            a = rnd.uniform(0, 6.28); e = rnd.uniform(0.0, 1.2)
            n = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
            ico(bm, mats, c + n * r * 0.93, 0.045 * w, [MAT["cvijet"][cvjetovi]], rnd, sub=1, trz=0.1)
    return novi_obj(ime, bm, mats, k)

def grm_veliki(ime, seed, sirina=1.5, visina=2.2):
    """visoki gusti grm (19. 12., EP01 Prečac kroz grmlje): viši od lika, da lik u njemu potpuno nestane.
    Tri reda gromada lišća (dno, sredina, vrh); scena ga slaže od više instanci (tresenje putuje kroz grm)."""
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    w = sirina * MJ; h = visina * MJ
    for (n, zr, rr, dd) in ((4, 0.22, 0.36, 0.22), (3, 0.52, 0.33, 0.16), (2, 0.78, 0.26, 0.10)):
        for i in range(n):
            a = i * 2 * math.pi / n + rnd.uniform(-0.4, 0.4); d = dd * w
            r = rr * w * rnd.uniform(0.92, 1.08)
            c = (math.cos(a) * d, math.sin(a) * d, zr * h)
            ico(bm, mats, c, r, MAT["list2"] if zr < 0.5 else MAT["list1"][:1] + MAT["list2"], rnd, sub=2,
                sc=(1, 1, 0.42 * h / w / rr if zr < 0.3 else 1.0), trz=0.12, z_min=-c[2] if zr < 0.3 else None)   # dno na z = 0
    ico(bm, mats, (0, 0, h - 0.2 * w), 0.21 * w, MAT["list1"], rnd, sub=2, sc=(1, 1, 0.95), trz=0.12)
    return novi_obj(ime, bm, mats, k)

def busen(ime, seed, visina=0.35, n=14):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    h = visina * MJ
    for i in range(n):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(0, 0.06)
        b = Vector((math.cos(a) * d, math.sin(a) * d, 0))
        nag = Vector((math.cos(a), math.sin(a), 0)) * rnd.uniform(0.25, 0.6)
        hh = h * rnd.uniform(0.6, 1.0); w = 0.035 * MJ
        t = Vector((-math.sin(a), math.cos(a), 0)) * w
        v0 = bm.verts.new(b - t); v1 = bm.verts.new(b + t)
        v2 = bm.verts.new(b + nag * hh * 0.55 + Vector((0, 0, hh * 0.55)) + t * 0.6)
        v3 = bm.verts.new(b + nag * hh * 0.55 + Vector((0, 0, hh * 0.55)) - t * 0.6)
        v4 = bm.verts.new(b + nag * hh + Vector((0, 0, hh)))
        mi = mi_od(mats, rnd.choice(MAT["trava"]))
        for f in (bm.faces.new((v0, v1, v2, v3)), bm.faces.new((v3, v2, v4))): f.material_index = mi
    return novi_obj(ime, bm, mats, k)

def tulipani(ime, seed, boja="crvena", n=5):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    for i in range(n):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(0, 0.12) * MJ
        b = Vector((math.cos(a) * d, math.sin(a) * d, 0))
        h = rnd.uniform(0.3, 0.42) * MJ
        vrh = b + Vector((rnd.uniform(-0.02, 0.02), rnd.uniform(-0.02, 0.02), h))
        cijev(bm, mats, b, vrh, 0.008, 0.007, MAT["stabljika"], seg=5)
        c = rnd.choice([boja, boja, "zuta" if boja != "zuta" else "crvena"])
        res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=True, segments=6, radius1=0.022 * MJ * 1.3,
                                    radius2=0.035 * MJ * 1.3, depth=0.07 * MJ * 1.3, matrix=Matrix.Translation(vrh + Vector((0, 0, 0.03 * MJ))))
        for f in {f for v in res["verts"] for f in v.link_faces}: f.material_index = mi_od(mats, MAT["cvijet"][c])
        for v in res["verts"]:                                  # latice: šiljci na gornjem rubu
            if v.co.z > vrh.z + 0.05 * MJ: v.co.z += 0.02 * MJ * (1 if (round(math.atan2(v.co.y - vrh.y, v.co.x - vrh.x) / 1.047) % 2) else -0.3)
        lf = vrh * 0.35 + b * 0.65
        n_ = Vector((math.cos(a + 1), math.sin(a + 1), 0))
        v0 = bm.verts.new(b); v1 = bm.verts.new(lf + n_ * 0.05 * MJ + Vector((0, 0, 0.02))); v2 = bm.verts.new(vrh * 0.55 + b * 0.45 + n_ * 0.02 * MJ)
        f = bm.faces.new((v0, v1, v2)); f.material_index = mi_od(mats, MAT["stabljika"])
    return novi_obj(ime, bm, mats, k)

def cvjetici(ime, seed, boja="bijela", n=9):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    for i in range(n):
        a = rnd.uniform(0, 6.28); d = rnd.uniform(0, 0.18) * MJ
        b = Vector((math.cos(a) * d, math.sin(a) * d, 0))
        h = rnd.uniform(0.12, 0.22) * MJ
        vrh = b + Vector((0, 0, h))
        cijev(bm, mats, b, vrh, 0.005, 0.004, MAT["stabljika"], seg=4)
        ico(bm, mats, vrh, 0.012 * MJ, [MAT["cvijet"]["srediste"]], rnd, sub=1, sc=(1, 1, 0.5), trz=0.05)
        for p in range(5):
            q = 2 * math.pi * p / 5 + a
            ico(bm, mats, vrh + Vector((math.cos(q), math.sin(q), 0)) * 0.022 * MJ, 0.014 * MJ,
                [MAT["cvijet"][boja]], rnd, sub=1, sc=(1.4, 0.8, 0.35), trz=0.05)
    return novi_obj(ime, bm, mats, k)

def kamen(ime, seed, velicina=0.5):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    r = velicina * MJ / 2
    ico(bm, mats, (0, 0, r * 0.35), r, MAT["kamen"], rnd, sub=1, sc=(1.2, 1.0, 0.65), trz=0.25, z_min=0.0)
    return novi_obj(ime, bm, mats, k)

def oblak(ime, seed, sirina=7.0):
    rnd = random.Random(seed); k = predmet(ime); bm = bmesh.new(); mats = []
    w = sirina
    ico(bm, mats, (0, 0, w * 0.16), w * 0.26, MAT["oblak"], rnd, sub=2, sc=(1.1, 0.9, 0.95), trz=0.06, z_min=0.0)
    for i in range(rnd.randint(6, 8)):
        x = rnd.uniform(-0.42, 0.42) * w
        r = w * rnd.uniform(0.13, 0.2) * (1.25 - abs(x) / w)
        ico(bm, mats, (x, rnd.uniform(-0.15, 0.15) * w, r * 0.75), r, MAT["oblak"], rnd, sub=1, sc=(1.1, 1, 1.0), trz=0.08, z_min=0.0)
    o = novi_obj(ime, bm, mats, k)
    o.visible_shadow = False
    return o

# ---------- teren, nebo, more, tlo ----------
def brijeg(ime, kol, sirina, dubina, visina, boja, seed, loc=(0, 0, 0), n=(60, 14)):
    """valovit brijeg: prednji rub na y = 0 (z = 0), raste prema +y"""
    rnd = random.Random(seed); bm = bmesh.new(); mats = [M(ime, boja, 0.9)]
    off = Vector((rnd.uniform(0, 100), rnd.uniform(0, 100), 0))
    vs = []
    for j in range(n[1] + 1):
        red = []
        for i in range(n[0] + 1):
            x = -sirina / 2 + sirina * i / n[0]; y = dubina * j / n[1]
            t = j / n[1]
            prof = math.sin(min(1.0, t * 1.6) * math.pi / 2)
            h = visina * prof * (0.55 + 0.45 * noise.noise(Vector((x / (sirina * 0.18), y / dubina, 0)) + off))
            h += visina * 0.25 * prof * math.sin(x / sirina * 6.28 * 2 + seed)
            red.append(bm.verts.new((x, y, max(0.0, h))))
        vs.append(red)
    for j in range(n[1]):
        for i in range(n[0]):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    o = novi_obj(ime, bm, mats, kol, glatko=True)
    o.location = loc
    return o

def tlo(kol, velicina=200, boja="#6FA845", ime="PR_Tlo", loc=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=velicina / 2)
    o = novi_obj(ime, bm, [M("Tlo_" + ime, boja, 0.95)], kol)
    o.location = loc
    return o

def more(kol, sirina=200, dubina=200, loc=(0, 0, -0.02), ime="PR_More"):
    m = bpy.data.materials.get("PR_More")
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new("PR_More"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin("#1E7DAA"), 1); b.inputs["Roughness"].default_value = 0.14
    b.inputs["Coat Weight"].default_value = 0.15
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 3
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 3, 1)
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = 0.25
    nt.links.new(nz.outputs["Fac"], bu.inputs["Height"]); nt.links.new(bu.outputs["Normal"], b.inputs["Normal"])
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    for v in bm.verts: v.co.x *= sirina; v.co.y *= dubina
    o = novi_obj(ime, bm, [m], kol); o.location = loc
    return o

def nebo(scena, vrh="#4E9FDD", horizont="#CFE9F7", svjetlo=0.9):
    """kamera vidi plavi gradijent, rasvjeta je meka svijetloplava"""
    w = bpy.data.worlds.get("PR_Nebo") or bpy.data.worlds.new("PR_Nebo")
    w.use_nodes = True; nt = w.node_tree; Nn, Ln = nt.nodes, nt.links
    for n in list(Nn): Nn.remove(n)
    out = Nn.new("ShaderNodeOutputWorld")
    tc = Nn.new("ShaderNodeTexCoord"); sp = Nn.new("ShaderNodeSeparateXYZ"); Ln.new(tc.outputs["Generated"], sp.inputs[0])
    rp = Nn.new("ShaderNodeValToRGB"); Ln.new(sp.outputs[2], rp.inputs[0])
    rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (*lin(horizont), 1)
    rp.color_ramp.elements[1].position = 0.45; rp.color_ramp.elements[1].color = (*lin(vrh), 1)
    bk = Nn.new("ShaderNodeBackground"); Ln.new(rp.outputs[0], bk.inputs["Color"]); bk.inputs["Strength"].default_value = 1.0
    bl = Nn.new("ShaderNodeBackground"); bl.inputs["Color"].default_value = (*lin("#BFDDF2"), 1); bl.inputs["Strength"].default_value = svjetlo
    lp = Nn.new("ShaderNodeLightPath"); ms = Nn.new("ShaderNodeMixShader")
    Ln.new(lp.outputs["Is Camera Ray"], ms.inputs[0]); Ln.new(bl.outputs[0], ms.inputs[1]); Ln.new(bk.outputs[0], ms.inputs[2])
    Ln.new(ms.outputs[0], out.inputs["Surface"])
    scena.world = w
    return w

# ---------- instance i raspršivanje ----------
def instanca(ime_kita, kol, loc, rot=0.0, skala=1.0, ime=None):
    e = bpy.data.objects.new(ime or ("I_" + ime_kita), None)
    e.instance_type = "COLLECTION"; e.instance_collection = bpy.data.collections[ime_kita]
    e.location = loc; e.rotation_euler = (0, 0, rot); e.scale = (skala, skala, skala)
    e.empty_display_size = 0.3
    kol.objects.link(e)
    return e

def rasprsi(imena, kol, podrucje, broj, seed, skala=(0.8, 1.2), z=0.0, izbjegni=None, razmak=0.0):
    rnd = random.Random(seed); mjesta = []; n = 0; pokusaj = 0
    while n < broj and pokusaj < broj * 30:
        pokusaj += 1
        p = Vector((rnd.uniform(podrucje[0], podrucje[1]), rnd.uniform(podrucje[2], podrucje[3]), z))
        if izbjegni and izbjegni(p): continue
        if razmak and any((p - q).length < razmak for q in mjesta): continue
        mjesta.append(p)
        instanca(rnd.choice(imena), kol, p, rnd.uniform(0, 6.28), rnd.uniform(*skala))
        n += 1
    return n

# ---------- izgradi cijeli kit ----------
def izgradi_kit():
    drvo_okruglo("PR_Drvo_Okruglo_1", 1, 5.0)
    drvo_okruglo("PR_Drvo_Okruglo_2", 7, 4.2, MAT["list2"])
    drvo_okruglo("PR_Drvo_Okruglo_3", 12, 6.0)
    drvo_cunj("PR_Drvo_Cunj_1", 3, 6.5)
    drvo_cunj("PR_Drvo_Cunj_2", 9, 5.0)
    maslina("PR_Maslina_1", 4, 3.6)
    maslina("PR_Maslina_2", 15, 3.0)
    grm("PR_Grm_1", 2, 1.3)
    grm("PR_Grm_2", 5, 1.0)
    grm("PR_Grm_Cvjetni_1", 8, 1.2, cvjetovi="roza")
    grm("PR_Grm_Cvjetni_2", 11, 1.1, cvjetovi="bijela")
    grm_veliki("PR_Grm_Veliki", 21, 1.5, 2.2)
    busen("PR_Trava_1", 1); busen("PR_Trava_2", 2, 0.28, 10); busen("PR_Trava_3", 3, 0.45, 18)
    tulipani("PR_Tulipani_Crveni", 1, "crvena"); tulipani("PR_Tulipani_Zuti", 2, "zuta"); tulipani("PR_Tulipani_Rozi", 3, "roza")
    cvjetici("PR_Cvjetici_Bijeli", 1, "bijela"); cvjetici("PR_Cvjetici_Zuti", 2, "zuta"); cvjetici("PR_Cvjetici_Ljubicasti", 3, "ljub")
    kamen("PR_Kamen_1", 1, 0.5); kamen("PR_Kamen_2", 2, 0.3); kamen("PR_Kamen_3", 3, 0.9); kamen("PR_Kamencic", 4, 0.12)
    oblak("PR_Oblak_1", 1, 7.0); oblak("PR_Oblak_2", 2, 5.0); oblak("PR_Oblak_3", 3, 9.0)
    # kit se ne prikazuje izravno - samo kroz instance
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "PR_Kit": lc.exclude = True

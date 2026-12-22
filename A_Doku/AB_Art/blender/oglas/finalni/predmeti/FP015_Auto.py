# FP015 Auto - JEDINA skripta koja gradi finalni/predmeti/FP015_Auto.blend; doradu raditi samo ovdje.
#   blender -b --factory-startup --python finalni/predmeti/FP015_Auto.py   (ili finalni.py -- gradi FP015)
# v1 (21. 12. 2026.): kod 1:1 iz vozila/auto.py (Claudeovo modeliranje kodom, dio po dio); kolekcija FP015_Auto.
# Kompaktni auto (hatchback), proceduralno. Korijen "Auto" sa svojstvom "pomak" (m) za kotače.
# BOJA LAKA: postavi_boju(korijen, "#RRGGBB") ili u Blenderu svojstvo "boja" na AU_Karoserija i AU_Retrovizori
# (shader čita Attribute "boja" tipa Object, pa svaka kopija auta može imati svoju boju).
import bpy, bmesh, math, sys
from mathutils import Matrix, Vector
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import mat, Gradnja, empty, drv, kolekcija, lin
L.pocni()

BOJA = "#A9AEB4"          # zadana boja (srebrna kao na referenci)

MT = dict(
    crn=mat("AU_Crna", "#1C1D20", 0.55), plast=mat("AU_Plastika", "#2A2C30", 0.6),
    krom=mat("AU_Krom", "#D7DBDF", 0.15, 1.0), felga=mat("AU_Felga", "#C3C8CE", 0.25, 1.0),
    guma=mat("AU_Guma", "#1F2023", 0.85), disk=mat("AU_Disk", "#6E7277", 0.4, 0.8),
    svj=mat("AU_Svjetlo", "#FFF6DA", 0.15, emit=5.0), crsvj=mat("AU_CrvenoSvjetlo", "#D8262C", 0.25, emit=2.0),
    bij=mat("AU_Tablica", "#F3F3F0", 0.5), st=mat("AU_Staklo", "#1C2530", 0.05, coat=1.0),
    nar=mat("AU_Narancasto", "#FF9A2E", 0.3, emit=1.0),
)
C = kolekcija("FP015_Auto")
N = 96
XF, XR = 0.96, -0.96
AXF, AXR, RW, YWH = 0.60, -0.60, 0.15, 0.345

def linearno(pts, x):
    for (xa, za), (xb, zb) in zip(pts, pts[1:]):
        if xb <= x <= xa:
            return zb + (za - zb) * (x - xb) / (xa - xb)
    return pts[-1][1] if x < pts[-1][0] else pts[0][1]
def glatko(pts, x, d=0.035, k=7):
    return sum(linearno(pts, x + d * (i / (k - 1) * 2 - 1)) for i in range(k)) / k

ZT_P = [(0.99, 0.37), (0.95, 0.42), (0.88, 0.44), (0.55, 0.47), (0.50, 0.48), (0.14, 0.68), (0.02, 0.70),
        (-0.55, 0.69), (-0.72, 0.67), (-0.86, 0.52), (-0.93, 0.48), (-0.99, 0.42)]
BELT = 0.50
def zt_of(x): return glatko(ZT_P, x)
def zb_of(x):
    return 0.125 + max(0, x - 0.86) * 0.6 + max(0, -0.88 - x) * 0.6
def w_of(x):
    return 0.42 - max(0, x - 0.84) ** 2 * 2.5 - max(0, -0.86 - x) ** 2 * 2.5
def chaikin(p, it=3):
    for _ in range(it):
        q = []
        for i in range(len(p)):
            a, b = p[i], p[(i + 1) % len(p)]
            q.append((0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]))
            q.append((0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1]))
        p = q
    return p
def presjek(x, k=N, a=0.0):
    """puni donji dio (vrata) do ramena BELT, iznad uža kabina; a = uvlačenje za zaobljene krajeve"""
    zb, zt, w = zb_of(x), zt_of(x), w_of(x)
    belt = min(BELT, zt - 0.001)
    gh = zt - belt
    f = min(1.0, gh / 0.06)
    wr = w - 0.03 * f - 0.085 * min(1.0, gh / 0.15)
    half = [(0.0, zb), (w - 0.07, zb), (w, zb + 0.07), (w, belt - 0.03), (w, belt),
            (w - 0.03 * f, belt + 0.012 * f), (wr, zt), (0.0, zt)]
    poly = half + [(-y, z) for y, z in reversed(half[1:-1])]
    p = chaikin(poly)
    i0 = min(range(len(p)), key=lambda i: abs(p[i][0]) + (5 if p[i][1] > (zb + zt) / 2 else 0))
    p = p[i0:] + p[:i0]
    L = [0.0]
    for i in range(len(p)):
        a_, b_ = p[i], p[(i + 1) % len(p)]
        L.append(L[-1] + math.hypot(b_[0] - a_[0], b_[1] - a_[1]))
    tot, out, j = L[-1], [], 0
    zc = (zb + zt) / 2
    for i in range(k):
        t = tot * i / k
        while L[j + 1] < t: j += 1
        a_, b_ = p[j], p[(j + 1) % len(p)]
        u = (t - L[j]) / max(1e-9, L[j + 1] - L[j])
        y, z = a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u
        if a > 0:
            y *= max(0.0, (w - a)) / w
            z = zc + (z - zc) * max(0.0, ((zt - zb) / 2 - a)) / ((zt - zb) / 2)
        out.append((y, z))
    return out

def lak_mat():
    """lak (Attribute 'boja'), stakla s crnim okvirima, fuge vrata, crna plastika dolje"""
    name = "AU_Karoserija"
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; Nn, Ln = nt.nodes, nt.links
    for n in list(Nn): Nn.remove(n)
    out = Nn.new("ShaderNodeOutputMaterial")
    tc = Nn.new("ShaderNodeTexCoord"); sp = Nn.new("ShaderNodeSeparateXYZ"); Ln.new(tc.outputs["Object"], sp.inputs[0])
    geo = Nn.new("ShaderNodeNewGeometry"); vt = Nn.new("ShaderNodeVectorTransform")
    vt.vector_type = "NORMAL"; vt.convert_from = "WORLD"; vt.convert_to = "OBJECT"
    Ln.new(geo.outputs["Normal"], vt.inputs[0])
    sn = Nn.new("ShaderNodeSeparateXYZ"); Ln.new(vt.outputs[0], sn.inputs[0])
    X, Y, Z = sp.outputs[0], sp.outputs[1], sp.outputs[2]
    NX, NY = sn.outputs[0], sn.outputs[1]
    def op(o, a, b=None):
        n = Nn.new("ShaderNodeMath"); n.operation = o
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: Ln.new(v, n.inputs[i])
        return n.outputs[0]
    def AND(*ms):
        r = ms[0]
        for x in ms[1:]: r = op("MULTIPLY", r, x)
        return r
    def OR(a, b): return op("MAXIMUM", a, b)
    GT = lambda a, b: op("GREATER_THAN", a, b); LT = lambda a, b: op("LESS_THAN", a, b)
    aY, aNY = op("ABSOLUTE", Y), op("ABSOLUTE", NY)
    def bocno(e):
        """bočni prozori; e = proširenje za okvir"""
        a_stup = op("SUBTRACT", 0.45 + e, op("MULTIPLY", op("SUBTRACT", Z, 0.50), 1.8))     # kosi A-stup
        c_stup = op("ADD", -0.74 - e, op("MULTIPLY", op("SUBTRACT", Z, 0.50), 0.75))        # kosi C-stup
        m_ = AND(GT(aNY, 0.45), GT(Z, 0.522 - e), LT(Z, 0.665 + e), LT(X, a_stup), GT(X, c_stup))
        b_stup = AND(GT(X, -0.235 + e), LT(X, -0.175 - e))
        return op("MULTIPLY", m_, op("SUBTRACT", 1.0, b_stup))
    def prednje(e): return AND(GT(NX, 0.10), GT(Z, 0.492 - e), LT(Z, 0.684 + e), GT(X, 0.10 - e), GT(op("ADD", X, op("MULTIPLY", op("SUBTRACT", Z, 0.49), 1.6)), 0.38 - e), LT(aY, op("SUBTRACT", 0.315 + e, op("MULTIPLY", op("SUBTRACT", Z, 0.49), 0.35))))
    def straznje(e): return AND(LT(NX, -0.30), GT(Z, 0.535 - e), LT(aY, 0.27 + e), LT(Z, 0.645 + e))
    staklo = OR(OR(bocno(0.0), prednje(0.0)), straznje(0.0))
    okvir = OR(OR(bocno(0.018), prednje(0.016)), straznje(0.016))
    fuga = 0.0
    for xg in (0.40, -0.205, -0.69):
        fuga = OR(fuga, AND(LT(op("ABSOLUTE", op("SUBTRACT", X, xg)), 0.0035), GT(aNY, 0.45), GT(Z, 0.20), LT(Z, 0.52)))
    for zg in (0.44,):                                                                       # rub haube
        fuga = OR(fuga, AND(LT(op("ABSOLUTE", op("SUBTRACT", Z, zg)), 0.003), GT(X, 0.88)))
    crno = OR(OR(okvir, fuga), LT(Z, 0.19))
    att = Nn.new("ShaderNodeAttribute"); att.attribute_type = "OBJECT"; att.attribute_name = "boja"
    mx = Nn.new("ShaderNodeMix"); mx.data_type = "RGBA"
    I = {i.identifier: i for i in mx.inputs}; O = {o.identifier: o for o in mx.outputs}
    Ln.new(crno, I["Factor_Float"]); Ln.new(att.outputs["Color"], I["A_Color"])
    I["B_Color"].default_value = (*lin("#1C1D20"), 1)
    b1 = Nn.new("ShaderNodeBsdfPrincipled"); Ln.new(O["Result_Color"], b1.inputs["Base Color"])
    b1.inputs["Metallic"].default_value = 0.55; b1.inputs["Roughness"].default_value = 0.3
    b1.inputs["Coat Weight"].default_value = 1.0; b1.inputs["Coat Roughness"].default_value = 0.06
    b2 = Nn.new("ShaderNodeBsdfPrincipled"); b2.inputs["Base Color"].default_value = (*lin("#1C2530"), 1)
    b2.inputs["Roughness"].default_value = 0.12; b2.inputs["Coat Weight"].default_value = 0.3
    ms = Nn.new("ShaderNodeMixShader"); Ln.new(staklo, ms.inputs[0]); Ln.new(b1.outputs[0], ms.inputs[1]); Ln.new(b2.outputs[0], ms.inputs[2])
    Ln.new(ms.outputs[0], out.inputs["Surface"])
    return m

def lak_dijelovi_mat():
    name = "AU_Lak"
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    att = nt.nodes.new("ShaderNodeAttribute"); att.attribute_type = "OBJECT"; att.attribute_name = "boja"
    nt.links.new(att.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Metallic"].default_value = 0.55; b.inputs["Roughness"].default_value = 0.3
    b.inputs["Coat Weight"].default_value = 1.0; b.inputs["Coat Roughness"].default_value = 0.06
    return m

def postavi_boju(root, hexcol):
    c = lin(hexcol)
    for o in [root] + list(root.children_recursive):
        if "boja" in o.keys():
            o["boja"] = c
            o.update_tag()
    root["boja_hex"] = hexcol

root = empty("Auto", C, size=0.6)
root["pomak"] = 0.0
root.id_properties_ui("pomak").update(min=-1e6, max=1e6)

# ---------- karoserija ----------
bm = bmesh.new()
RK = 0.06                                                         # polumjer zaobljenja krajeva
xs = []
for i in range(8, 0, -1):
    th = math.pi / 2 * i / 8
    xs.append((XF - RK + RK * math.sin(th), RK * (1 - math.cos(th))))
for i in range(121):
    xs.append((XF - RK - i * (XF - XR - 2 * RK) / 120, 0.0))
for i in range(1, 9):
    th = math.pi / 2 * i / 8
    xs.append((XR + RK - RK * math.sin(th), RK * (1 - math.cos(th))))
rings = []
for x, a in xs:
    rings.append([bm.verts.new((x, y, z)) for y, z in presjek(x, a=a)])
for a, b in zip(rings, rings[1:]):
    for i in range(N):
        j = (i + 1) % N
        bm.faces.new((a[i], b[i], b[j], a[j]))
for r, x in ((rings[0], XF), (rings[-1], XR)):
    c = bm.verts.new((x, 0, (zb_of(x) + zt_of(x)) / 2))
    for i in range(N):
        bm.faces.new((r[i], r[(i + 1) % N], c))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
for f in bm.faces: f.smooth = True
me = bpy.data.meshes.new("AU_Karoserija"); bm.to_mesh(me); bm.free()
me.materials.append(lak_mat())
kar = bpy.data.objects.new("AU_Karoserija", me); C.objects.link(kar); kar.parent = root
kar["boja"] = lin(BOJA)
rez = Gradnja("AU_Rezac", [MT["plast"]])
for ax in (AXF, AXR):
    for s in (1, -1):
        rez.cyl((ax, s * 0.40, RW), RW + 0.035, 0.24, MT["plast"], axis="y", seg=48)
rezac = rez.obj(root, C, bevel=0); rezac.hide_render = True; rezac.hide_viewport = True
bo = kar.modifiers.new("Lukovi", "BOOLEAN"); bo.operation = "DIFFERENCE"; bo.object = rezac
bo.solver = "EXACT"; bo.material_mode = "TRANSFER"
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()

def na_povrsinu(origin, smjer):
    ok, loc, nrm, idx = kar.ray_cast(Vector(origin), Vector(smjer), depsgraph=dg)
    if not ok: return None, None
    if nrm.dot(Vector(smjer)) > 0: nrm = -nrm
    t = Vector((0, 0, 1)).cross(nrm)
    if t.length < 1e-4: t = Vector((1, 0, 0))
    t.normalize(); b = t.cross(nrm) * -1
    return loc, Matrix((t, nrm, b.normalized())).transposed().to_4x4()

g = Gradnja("AU_Oprema", [MT["crn"]])
def ploca_na(origin, smjer, w, h, r, m, d=0.0, t=0.006):
    loc, R = na_povrsinu(origin, smjer)
    if loc is None: return
    n = R.col[1].to_3d()
    g.ploca(loc + n * (0.002 + d), w, h, r, t, m, rot=R)

def traka_svjetla(kraj, s, z, y0, h, hl, m):
    """svjetlo kao jedna traka: ravno po licu od y0, pa oko kuta na bok (kraj +1 = naprijed, -1 = straga)"""
    xc, yc = kraj * 0.84, s * 0.30
    hits = []
    for k in range(6):
        y = y0 + (0.30 - y0) * k / 6
        loc, R = na_povrsinu((kraj * 2, s * y, z), (-kraj, 0, 0))
        if loc is not None: hits.append((loc, R))
    for k in range(9):
        ph = math.radians(5 + 70 * k / 8)
        d = Vector((kraj * math.cos(ph), s * math.sin(ph), 0))
        loc, R = na_povrsinu(Vector((xc, yc, z)) + d * 2, -d)
        if loc is not None: hits.append((loc, R))
    for (a, Ra), (b, Rb) in zip(hits, hits[1:]):
        mid = (a + b) / 2; w = (b - a).length + 0.004
        t = (b - a).normalized(); n = (Ra.col[1].to_3d() + Rb.col[1].to_3d()).normalized()
        if t.cross(n).z < 0: t = -t
        up = t.cross(n)
        R = Matrix((t, n, up.normalized())).transposed().to_4x4()
        g.ploca(mid + n * 0.003, w, h, 0.002, 0.008, MT["crn"], rot=R)
        g.ploca(mid + n * 0.008, w - 0.002, hl, 0.002, 0.006, m, rot=R)          # 19. 12.: kraće od crne podloge (z-fight)

# prednja strana: maska, donji otvor, tablica, svjetla
ploca_na((2, 0, 0.335), (-1, 0, 0), 0.36, 0.075, 0.03, MT["plast"])
ploca_na((2, 0, 0.235), (-1, 0, 0), 0.40, 0.06, 0.025, MT["plast"])
for k in range(2):
    ploca_na((2, 0, 0.322 + k * 0.026), (-1, 0, 0), 0.32, 0.006, 0.002, MT["krom"], d=0.004)
ploca_na((2, 0, 0.268), (-1, 0, 0), 0.19, 0.045, 0.006, MT["bij"], d=0.006)
for s in (1, -1):
    traka_svjetla(+1, s, 0.395, 0.17, 0.048, 0.034, MT["svj"])
    ploca_na((2, s * 0.29, 0.235), (-1, 0, 0), 0.07, 0.035, 0.012, MT["plast"])
# stražnja strana: svjetla na kutovima (niže), treće stop svjetlo, tablica
for s in (1, -1):
    traka_svjetla(-1, s, 0.445, 0.22, 0.06, 0.046, MT["crsvj"])
ploca_na((-2, 0, 0.665), (1, 0, 0), 0.16, 0.022, 0.008, MT["crn"])
ploca_na((-2, 0, 0.665), (1, 0, 0), 0.14, 0.012, 0.005, MT["crsvj"], d=0.005)
ploca_na((-2, 0, 0.36), (1, 0, 0), 0.20, 0.05, 0.006, MT["bij"])
ploca_na((-2, 0, 0.24), (1, 0, 0), 0.62, 0.07, 0.025, MT["plast"])
# kvake
for s in (1, -1):
    for x in (0.20, -0.40):
        ploca_na((x, s * 2, 0.475), (0, -s, 0), 0.07, 0.016, 0.007, MT["krom"], t=0.008)
    ploca_na((0.62, s * 2, 0.40), (0, -s, 0), 0.04, 0.012, 0.005, MT["nar"])                   # bočni žmigavac
# brisači
for dy in (-0.14, 0.10):
    g.rod((0.47, dy, 0.515), (0.40, dy + 0.13, 0.55), 0.005, MT["crn"])
# antena
g.rod((-0.55, 0, 0.685), (-0.66, 0, 0.765), 0.004, MT["crn"])
oprema = g.obj(root, C, bevel=0)

# retrovizori (u boji laka)
r = Gradnja("AU_Retrovizori", [lak_dijelovi_mat()])
for s in (1, -1):
    r.box((0.40, s * 0.40, 0.52), (0.06, 0.05, 0.02), MT["crn"])
    r.sphere((0.39, s * 0.47, 0.545), 0.05, r.mats[0], seg=16, scale=(0.75, 1.05, 0.62))
    r.box((0.355, s * 0.47, 0.545), (0.006, 0.075, 0.045), MT["krom"])
retro = r.obj(root, C, bevel=0.003)
retro["boja"] = lin(BOJA)

# ---------- kotači ----------
def kotac(name, loc, side):
    k = Gradnja(name, [MT["guma"]])
    prof = [(0.095, -0.05), (0.13, -0.052), (RW, -0.038), (RW + 0.002, 0.0), (RW, 0.038), (0.13, 0.052), (0.095, 0.05)]
    k.lathe((0, 0, 0), prof, MT["guma"], axis="y", seg=48)
    k.cyl((0, side * 0.02, 0), 0.097, 0.05, MT["plast"], axis="y", seg=40)
    k.cyl((0, side * 0.006, 0), 0.07, 0.02, MT["disk"], axis="y", seg=32)
    k.torus((0, side * 0.044, 0), 0.093, 0.006, MT["felga"], axis="y", seg=48, rseg=8)
    for i in range(5):
        a = 2 * math.pi * i / 5
        for da in (-0.13, 0.13):
            p = Vector((math.cos(a) * 0.022, side * 0.046, math.sin(a) * 0.022))
            q = Vector((math.cos(a + da) * 0.09, side * 0.042, math.sin(a + da) * 0.09))
            k.rod(p, q, 0.0085, MT["felga"], seg=8)
    k.cyl((0, side * 0.048, 0), 0.026, 0.012, MT["felga"], axis="y", seg=24)
    k.cyl((0, side * 0.055, 0), 0.014, 0.004, MT["crn"], axis="y", seg=16)
    o = k.obj(root, C, bevel=0.0015, loc=loc)
    drv(o, "rotation_euler", 1, "p/%f" % RW, root)
for ax in (AXF, AXR):
    for s in (1, -1):
        kotac("AU_Kotac_%s_%s" % ("P" if ax > 0 else "S", "L" if s > 0 else "D"), (ax, s * YWH, RW), s)

postavi_boju(root, BOJA)
result = {"objekti": len(C.objects)}

L.zapisi("FP015", kolekcije=[C], opis="kompaktni auto, korijen Auto")

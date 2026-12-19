# Maketa putničkog mlažnjaka (bijeli trup, livreja u boji), proceduralno.
# Korijen "Avion": "pomak" okreće ventilatore motora, "podvozje" (0/1) skriva kotače za let.
# BOJA LIVREJE: postavi_boju(korijen, "#RRGGBB") (svojstvo "boja" na trupu, repu, wingletima i motorima).
# x = naprijed, y = lijevo, z = gore; središte trupa z = 0, kotači na z = -ZG.
import bpy, bmesh, math, sys
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, empty, drv, kolekcija, lin

BOJA = "#2F68B0"
ZG = 0.41
V = lambda x, y, z: Vector((x, y, z))
MT = dict(
    bij=mat("AV_Bijela", "#F4F4F1", 0.3, coat=0.7), siv=mat("AV_Siva", "#C9CDD2", 0.35, 0.3),
    tsiv=mat("AV_TamnoSiva", "#5C6168", 0.4, 0.6), krom=mat("AV_Krom", "#D5D9DD", 0.18, 1.0),
    crn=mat("AV_Crna", "#1D1E21", 0.5), guma=mat("AV_Guma", "#232427", 0.85),
    st=mat("AV_Staklo", "#1C2530", 0.05, coat=1.0),
    crv=mat("AV_CrvenoSvj", "#E3262C", 0.3, emit=4.0), zel=mat("AV_ZelenoSvj", "#2BD96B", 0.3, emit=4.0),
    bsvj=mat("AV_BijeloSvj", "#FFF6DA", 0.2, emit=4.0),
)

def lak_mat(name, metal=0.2):
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    att = nt.nodes.new("ShaderNodeAttribute"); att.attribute_type = "OBJECT"; att.attribute_name = "boja"
    nt.links.new(att.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = 0.3
    b.inputs["Coat Weight"].default_value = 0.8; b.inputs["Coat Roughness"].default_value = 0.08
    return m
LAK = lak_mat("AV_Lak")

def trup_mat():
    """bijeli trup, trbuh i tanka crta u boji livreje, prozori, vrata, kabina pilota"""
    name = "AV_Trup"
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
    OR = lambda a, b: op("MAXIMUM", a, b)
    GT = lambda a, b: op("GREATER_THAN", a, b); LT = lambda a, b: op("LESS_THAN", a, b)
    aNY = op("ABSOLUTE", NY)
    # prozori: niz zaobljenih točaka
    fx = op("SUBTRACT", op("FRACT", op("DIVIDE", X, 0.072)), 0.5)
    dx = op("MULTIPLY", fx, 0.072)
    dz = op("SUBTRACT", Z, 0.062)
    elip = op("ADD", op("POWER", op("DIVIDE", dx, 0.014), 2.0), op("POWER", op("DIVIDE", dz, 0.02), 2.0))
    prozori = AND(LT(elip, 1.0), GT(aNY, 0.5), GT(X, -0.95), LT(X, 1.05))
    # vrata (obrub)
    vrata = 0.0
    for xv in (1.12, -1.02):
        ax_ = op("ABSOLUTE", op("SUBTRACT", X, xv))
        okv = AND(LT(ax_, 0.042), LT(op("ABSOLUTE", op("SUBTRACT", Z, 0.02)), 0.10), GT(aNY, 0.5))
        unut = AND(LT(ax_, 0.036), LT(op("ABSOLUTE", op("SUBTRACT", Z, 0.02)), 0.094))
        vrata = OR(vrata, op("SUBTRACT", okv, unut))
    # kabina pilota
    kx = op("SUBTRACT", X, 1.27)
    kab = AND(GT(X, 1.27), LT(X, 1.415), GT(Z, op("ADD", 0.040, op("MULTIPLY", kx, 0.10))),
              LT(Z, op("SUBTRACT", 0.112, op("MULTIPLY", kx, 0.30))))
    for yp in (0.0, 0.045, -0.045, 0.09, -0.09):                   # okviri stakala
        kab = op("MULTIPLY", kab, GT(op("ABSOLUTE", op("SUBTRACT", Y, yp)), 0.004))
    tamno = OR(OR(prozori, kab), vrata)
    livreja = OR(LT(Z, -0.075), AND(GT(Z, -0.035), LT(Z, -0.02)))
    att = Nn.new("ShaderNodeAttribute"); att.attribute_type = "OBJECT"; att.attribute_name = "boja"
    m1 = Nn.new("ShaderNodeMix"); m1.data_type = "RGBA"
    I = {i.identifier: i for i in m1.inputs}; O = {o.identifier: o for o in m1.outputs}
    Ln.new(livreja, I["Factor_Float"]); I["A_Color"].default_value = (*lin("#F4F4F1"), 1); Ln.new(att.outputs["Color"], I["B_Color"])
    m2 = Nn.new("ShaderNodeMix"); m2.data_type = "RGBA"
    I2 = {i.identifier: i for i in m2.inputs}; O2 = {o.identifier: o for o in m2.outputs}
    Ln.new(tamno, I2["Factor_Float"]); Ln.new(O["Result_Color"], I2["A_Color"]); I2["B_Color"].default_value = (*lin("#1C2530"), 1)
    b = Nn.new("ShaderNodeBsdfPrincipled"); Ln.new(O2["Result_Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.28; b.inputs["Coat Weight"].default_value = 0.8; b.inputs["Coat Roughness"].default_value = 0.08
    Ln.new(b.outputs[0], out.inputs["Surface"])
    return m

def postavi_boju(root, hexcol):
    c = lin(hexcol)
    for o in [root] + list(root.children_recursive):
        if "boja" in o.keys():
            o["boja"] = c; o.update_tag()
    root["boja_hex"] = hexcol

def postavi_podvozje(root, ima):
    root["podvozje"] = 1 if ima else 0
    for o in root.children_recursive:
        if o.name.startswith("AV_Podvozje"):
            o.hide_render = not ima; o.hide_viewport = not ima

C = kolekcija("Avion")
root = empty("Avion", C, size=0.8, loc=(0, 0, ZG))
root["pomak"] = 0.0
root.id_properties_ui("pomak").update(min=-1e6, max=1e6)
root["podvozje"] = 1

# ---------- trup ----------
RF, XN, XT = 0.18, 1.52, -1.52
def r_of(x):
    if x > 1.02: return RF * max(0.0, 1 - ((x - 1.02) / (XN - 1.02)) ** 2) ** 0.5
    if x < -0.55: return max(0.012, RF * (1 - ((-0.55 - x) / (-0.55 - XT + 0.04)) ** 1.7))
    return RF
def zc_of(x):
    if x > 1.02: return -0.035 * ((x - 1.02) / (XN - 1.02)) ** 2
    if x < -0.55: return 0.125 * ((-0.55 - x) / (-0.55 - XT)) ** 1.5
    return 0.0
N = 48
bm = bmesh.new()
xs = [XN - 0.0005] + [XN - (XN - 1.02) * (i / 14) ** 1.8 for i in range(1, 14)]
xs += [1.02 - (1.02 - XT) * i / 80 for i in range(81)]
rings = []
for x in xs:
    r, zc = r_of(x), zc_of(x)
    rings.append([bm.verts.new((x, r * math.cos(2 * math.pi * j / N), zc + 1.04 * r * math.sin(2 * math.pi * j / N))) for j in range(N)])
for a, b_ in zip(rings, rings[1:]):
    for j in range(N):
        f = bm.faces.new((a[j], b_[j], b_[(j + 1) % N], a[(j + 1) % N])); f.smooth = True
for rr, x in ((rings[0], XN), (rings[-1], XT)):
    c = bm.verts.new((x + (0.0005 if x > 0 else -0.004), 0, zc_of(x)))
    for j in range(N):
        f = bm.faces.new((rr[j], rr[(j + 1) % N], c)); f.smooth = True
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
me = bpy.data.meshes.new("AV_Trup"); bm.to_mesh(me); bm.free()
me.materials.append(trup_mat())
trup = bpy.data.objects.new("AV_Trup", me); C.objects.link(trup); trup.parent = root
trup["boja"] = lin(BOJA)

# ---------- aeroprofili (krila, rep) ----------
def naca(u, t):
    return 5 * t * (0.2969 * math.sqrt(u) - 0.126 * u - 0.3516 * u * u + 0.2843 * u ** 3 - 0.1036 * u ** 4)
def povrsina(ime, presjeci, m, normala="z", boja=False, nn=14):
    """presjeci: [(prednji_rub Vector, tetiva, debljina)], tetiva ide prema -x"""
    bm = bmesh.new(); rings = []
    us = [((1 - math.cos(math.pi * i / nn)) / 2) for i in range(nn + 1)]
    for le, ch, th in presjeci:
        nv = V(0, 0, 1) if normala == "z" else V(0, 1, 0)
        gor = [le + V(-u * ch, 0, 0) + nv * naca(u, th) * ch for u in us]
        dol = [le + V(-u * ch, 0, 0) - nv * naca(u, th) * ch for u in reversed(us[1:-1])]
        rings.append([bm.verts.new(p) for p in gor + dol])
    k = len(rings[0])
    for a, b_ in zip(rings, rings[1:]):
        for j in range(k):
            f = bm.faces.new((a[j], b_[j], b_[(j + 1) % k], a[(j + 1) % k])); f.smooth = True
    for rr in (rings[0], rings[-1]):
        f = bm.faces.new(rr); f.smooth = True
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    me.materials.append(m)
    ob = bpy.data.objects.new(ime, me); C.objects.link(ob); ob.parent = root
    if boja: ob["boja"] = lin(BOJA)
    return ob

DIH = math.tan(math.radians(5))
for s in (1, -1):
    S = "L" if s > 0 else "D"
    pres = []
    for i in range(9):
        t = i / 8
        y = 0.10 + (1.55 - 0.10) * t
        pres.append((V(0.36 - 0.63 * t, s * y, -0.10 + (y - 0.10) * DIH), 0.76 - 0.54 * t, 0.13 - 0.03 * t))
    povrsina("AV_Krilo_" + S, pres, MT["bij"])
    tip = pres[-1][0]
    povrsina("AV_Winglet_" + S, [(tip + V(0, 0, 0.0), 0.22, 0.10),
                                  (tip + V(-0.07, s * 0.025, 0.08), 0.16, 0.10),
                                  (tip + V(-0.15, s * 0.04, 0.20), 0.09, 0.10)], LAK, normala="y", boja=True)
    povrsina("AV_Visinsko_" + S, [(V(-1.02, s * 0.04, 0.10), 0.36, 0.10),
                                   (V(-1.31, s * 0.62, 0.15), 0.13, 0.09)], MT["bij"])
povrsina("AV_Smjerno", [(V(-0.84, 0, 0.12), 0.58, 0.11), (V(-1.10, 0, 0.40), 0.38, 0.10),
                        (V(-1.33, 0, 0.64), 0.22, 0.09)], LAK, normala="y", boja=True)
# korijen krila (glatki prijelaz) - kapljica ispod trupa
g = Gradnja("AV_Oprema", [MT["bij"]])
g.sphere(V(0.0, 0, -0.12), 0.1, MT["bij"], seg=24, scale=(4.2, 1.55, 0.75))

# ---------- motori ----------
for s in (1, -1):
    ec = V(0.40, s * 0.55, -0.225)
    prof = [(0.070, 0.24), (0.088, 0.235), (0.100, 0.20), (0.104, 0.12), (0.098, 0.0), (0.080, -0.14), (0.062, -0.20)]
    g.lathe(ec, prof, LAK, axis="x", seg=40)
    g.lathe(ec, [(0.072, 0.236), (0.066, 0.20), (0.064, 0.14)], MT["krom"], axis="x", seg=40)
    g.lathe(ec, [(0.055, -0.19), (0.045, -0.26), (0.0, -0.31)], MT["tsiv"], axis="x", seg=24)
    g.cyl(ec + V(0.14, 0, 0), 0.065, 0.01, MT["crn"], axis="x", seg=32)
    # pilon
    g.box(ec + V(-0.10, 0, 0.10), (0.36, 0.03, 0.09), MT["bij"])
    # svjetla na vrhovima krila
    tipp = V(0.36 - 0.63, s * 1.55, -0.10 + 1.45 * DIH)
    g.sphere(tipp + V(0.01, s * 0.01, 0), 0.014, MT["crv"] if s > 0 else MT["zel"], seg=12)
g.sphere(V(-1.53, 0, 0.13), 0.012, MT["bsvj"], seg=12)
g.sphere(V(0.0, 0, 0.19), 0.012, MT["crv"], seg=12, scale=(1.4, 1, 0.8))
g.sphere(V(0.0, 0, -0.205), 0.012, MT["crv"], seg=12, scale=(1.4, 1, 0.8))
# antene
g.box(V(0.6, 0, 0.19), (0.05, 0.004, 0.03), MT["tsiv"])
oprema = g.obj(root, C, bevel=0.002)
oprema["boja"] = lin(BOJA)

# ventilatori (okreću se)
for s in (1, -1):
    f = Gradnja("AV_Ventilator_" + ("L" if s > 0 else "D"), [MT["tsiv"]])
    for i in range(18):
        a = 2 * math.pi * i / 18
        f.box(V(0, 0.034 * math.cos(a), 0.034 * math.sin(a)), (0.006, 0.05, 0.016), MT["tsiv"],
              rot=Matrix.Rotation(a, 4, "X") @ Matrix.Rotation(0.6, 4, "Y"))
    f.sphere(V(0.012, 0, 0), 0.022, MT["krom"], seg=16, scale=(1.5, 1, 1))
    fo = f.obj(root, C, bevel=0, loc=(0.40 + 0.155, s * 0.55, -0.225))
    drv(fo, "rotation_euler", 0, "p*40", root)

# ---------- podvozje ----------
p = Gradnja("AV_Podvozje", [MT["siv"]])
def kotac(c, r, w):
    p.cyl(c, r, w, MT["guma"], axis="y", seg=28)
    p.cyl(c, r * 0.55, w + 0.004, MT["krom"], axis="y", seg=20)
p.rod(V(1.12, 0, -0.15), V(1.12, 0, -ZG + 0.04), 0.012, MT["krom"])
for s in (1, -1):
    kotac(V(1.12, s * 0.022, -ZG + 0.04), 0.04, 0.025)
for s in (1, -1):
    top = V(-0.02, s * 0.30, -0.12)
    p.rod(top, V(-0.02, s * 0.30, -ZG + 0.055), 0.016, MT["krom"])
    p.rod(top + V(0.0, -s * 0.12, 0.02), V(-0.02, s * 0.30, -0.27), 0.008, MT["siv"])
    for dy in (0.03, -0.03):
        kotac(V(-0.02, s * 0.30 + dy, -ZG + 0.055), 0.055, 0.04)
    p.box(V(-0.02, s * 0.30, -0.20), (0.10, 0.006, 0.09), MT["bij"])            # poklopac
p.box(V(1.12, 0.025, -0.19), (0.12, 0.004, 0.06), MT["bij"])
p.obj(root, C, bevel=0.002)

postavi_boju(root, BOJA)
result = {"objekti": len(C.objects)}

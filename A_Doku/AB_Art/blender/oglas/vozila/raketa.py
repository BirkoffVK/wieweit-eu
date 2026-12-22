# Raketa (jackpot u igri), proceduralno. Korijen "Raketa", os rakete = +z (vrh gore), dno mlaznice z = 0.
# BOJA LIVREJE: postavi_boju(korijen, "#RRGGBB") (nos, krilca, pojasevi, šahovnica).
# PLAMEN: postavi_plamen(korijen, True/False); plamen treperi sam (driver na frame).
# RAMPA: objekti "RK_Rampa*" su u zasebnoj kolekciji "Raketa_Rampa" (za kartu je ne treba).
import bpy, bmesh, math, sys
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, empty, drv, kolekcija, lin

BOJA = "#D7372F"
V = lambda x, y, z: Vector((x, y, z))
MT = dict(
    bij=mat("RK_Bijela", "#F4F4F1", 0.3, coat=0.7), krom=mat("RK_Krom", "#D5D9DD", 0.15, 1.0),
    tsiv=mat("RK_TamnoSiva", "#4A4E55", 0.35, 0.8), crn=mat("RK_Crna", "#1D1E21", 0.5),
    st=mat("RK_Staklo", "#3B6E9E", 0.05, coat=1.0), siv=mat("RK_Siva", "#9AA0A6", 0.5, 0.3),
    beton=mat("RK_Beton", "#BDB6A8", 0.85), zuta=mat("RK_Zuta", "#F2C230", 0.5),
    cel=mat("RK_Celik", "#C24A2C", 0.45, 0.4),
)

def lak_mat(name):
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    att = nt.nodes.new("ShaderNodeAttribute"); att.attribute_type = "OBJECT"; att.attribute_name = "boja"
    nt.links.new(att.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Metallic"].default_value = 0.2; b.inputs["Roughness"].default_value = 0.3
    b.inputs["Coat Weight"].default_value = 0.8; b.inputs["Coat Roughness"].default_value = 0.08
    return m
LAK = lak_mat("RK_Lak")

def tijelo_mat():
    """bijelo tijelo; nos, pojasevi i šahovnica pri dnu u boji livreje; tanke spojnice panela"""
    name = "RK_Tijelo"
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; Nn, Ln = nt.nodes, nt.links
    for n in list(Nn): Nn.remove(n)
    out = Nn.new("ShaderNodeOutputMaterial")
    tc = Nn.new("ShaderNodeTexCoord"); sp = Nn.new("ShaderNodeSeparateXYZ"); Ln.new(tc.outputs["Object"], sp.inputs[0])
    X, Y, Z = sp.outputs[0], sp.outputs[1], sp.outputs[2]
    def op(o, a, b=None):
        n = Nn.new("ShaderNodeMath"); n.operation = o
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: Ln.new(v, n.inputs[i])
        return n.outputs[0]
    GT = lambda a, b: op("GREATER_THAN", a, b); LT = lambda a, b: op("LESS_THAN", a, b)
    AND = lambda a, b: op("MULTIPLY", a, b); OR = lambda a, b: op("MAXIMUM", a, b)
    ang = op("ARCTAN2", Y, X)
    kv = op("FLOOR", op("DIVIDE", op("ADD", ang, math.pi), math.pi / 2))            # 4 kvadranta
    red = op("FLOOR", op("DIVIDE", op("SUBTRACT", Z, 0.36), 0.14))
    sah = op("MODULO", op("ADD", op("ADD", kv, red), 8.0), 2.0)
    sah = AND(sah, AND(GT(Z, 0.36), LT(Z, 0.64)))
    nos = GT(Z, 1.86)
    poj = OR(AND(GT(Z, 1.80), LT(Z, 1.83)), AND(GT(Z, 0.66), LT(Z, 0.70)))
    poj = OR(poj, AND(GT(Z, 1.12), LT(Z, 1.15)))
    boja_f = OR(OR(sah, nos), poj)
    spoj = OR(LT(op("ABSOLUTE", op("SUBTRACT", Z, 1.42)), 0.003), LT(op("ABSOLUTE", op("SUBTRACT", Z, 0.92)), 0.003))
    att = Nn.new("ShaderNodeAttribute"); att.attribute_type = "OBJECT"; att.attribute_name = "boja"
    m1 = Nn.new("ShaderNodeMix"); m1.data_type = "RGBA"
    I = {i.identifier: i for i in m1.inputs}; O = {o.identifier: o for o in m1.outputs}
    Ln.new(boja_f, I["Factor_Float"]); I["A_Color"].default_value = (*lin("#F4F4F1"), 1); Ln.new(att.outputs["Color"], I["B_Color"])
    m2 = Nn.new("ShaderNodeMix"); m2.data_type = "RGBA"
    I2 = {i.identifier: i for i in m2.inputs}; O2 = {o.identifier: o for o in m2.outputs}
    Ln.new(spoj, I2["Factor_Float"]); Ln.new(O["Result_Color"], I2["A_Color"]); I2["B_Color"].default_value = (*lin("#9AA0A6"), 1)
    b = Nn.new("ShaderNodeBsdfPrincipled"); Ln.new(O2["Result_Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.28; b.inputs["Coat Weight"].default_value = 0.8; b.inputs["Coat Roughness"].default_value = 0.08
    Ln.new(b.outputs[0], out.inputs["Surface"])
    return m

def plamen_mat(name, jak, alfa):
    """emisija: bijelo-žuto pri mlaznici -> narančasto -> prozirno na kraju (Z objekta 0 .. -1)"""
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    if hasattr(m, "surface_render_method"): m.surface_render_method = "BLENDED"
    nt = m.node_tree; Nn, Ln = nt.nodes, nt.links
    for n in list(Nn): Nn.remove(n)
    out = Nn.new("ShaderNodeOutputMaterial")
    tc = Nn.new("ShaderNodeTexCoord"); sp = Nn.new("ShaderNodeSeparateXYZ"); Ln.new(tc.outputs["Generated"], sp.inputs[0])
    ramp = Nn.new("ShaderNodeValToRGB"); Ln.new(sp.outputs[2], ramp.inputs[0])
    el = ramp.color_ramp.elements
    el[0].position = 0.0; el[0].color = (*lin("#E0301E"), 0.0)
    el[1].position = 1.0; el[1].color = (*lin("#FFFBE8"), 1.0)
    e = el.new(0.45); e.color = (*lin("#FF7A1A"), 0.7)
    e = el.new(0.8); e.color = (*lin("#FFD34A"), 1.0)
    em = Nn.new("ShaderNodeEmission"); Ln.new(ramp.outputs["Color"], em.inputs["Color"]); em.inputs["Strength"].default_value = jak
    tr = Nn.new("ShaderNodeBsdfTransparent")
    mul = Nn.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; Ln.new(ramp.outputs["Alpha"], mul.inputs[0]); mul.inputs[1].default_value = alfa
    ms = Nn.new("ShaderNodeMixShader"); Ln.new(mul.outputs[0], ms.inputs[0]); Ln.new(tr.outputs[0], ms.inputs[1]); Ln.new(em.outputs[0], ms.inputs[2])
    Ln.new(ms.outputs[0], out.inputs["Surface"])
    return m

def postavi_boju(root, hexcol):
    c = lin(hexcol)
    for o in [root] + list(root.children_recursive):
        if "boja" in o.keys():
            o["boja"] = c; o.update_tag()
    root["boja_hex"] = hexcol

def postavi_plamen(root, ima):
    root["plamen"] = 1 if ima else 0
    for o in root.children_recursive:
        if o.name.startswith("RK_Plamen"):
            o.hide_render = not ima; o.hide_viewport = not ima

C = kolekcija("Raketa")
root = empty("Raketa", C, size=0.6)
root["pomak"] = 0.0
root["plamen"] = 1

# ---------- tijelo (rotacijsko) ----------
RB, ZB0, ZB1, ZT = 0.22, 0.26, 1.50, 2.45
prof = [(0.001, 0.20), (0.15, 0.20), (0.19, 0.22), (0.205, 0.26), (RB, 0.32)]
for i in range(1, 11):
    prof.append((RB, ZB0 + 0.06 + (ZB1 - ZB0 - 0.06) * i / 10))
for i in range(1, 25):                                          # ogiva
    t = i / 24
    z = ZB1 + (ZT - ZB1) * t
    r = RB * math.sqrt(max(0.0, 1 - t ** 1.9)) * (1 - 0.15 * t)
    prof.append((max(r, 0.004), z))
prof.append((0.001, ZT + 0.01))
g = Gradnja("RK_Tijelo", [tijelo_mat()])
g.lathe((0, 0, 0), prof, g.mats[0], axis="z", seg=64)
tij = g.obj(root, C, bevel=0)
tij["boja"] = lin(BOJA)
def r_na(z):
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        if z0 <= z <= z1 and z1 > z0: return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return RB

# ---------- krilca (u boji) ----------
k = Gradnja("RK_Krilca", [LAK])
fin = [(0.0, 0.92), (0.0, 0.10), (0.30, -0.08), (0.36, -0.08), (0.36, 0.10), (0.10, 0.62)]
def ploha(poly2d, kut, t, r0):
    bm = k.bm
    R = Matrix.Rotation(kut, 4, "Z")
    vs_g, vs_d = [], []
    for (u, z) in poly2d:
        vs_g.append(bm.verts.new(R @ V(r0 + u, t / 2, z)))
        vs_d.append(bm.verts.new(R @ V(r0 + u, -t / 2, z)))
    n = len(poly2d)
    mi = k._mi(LAK)
    for f in (bm.faces.new(vs_g), bm.faces.new(list(reversed(vs_d)))): f.material_index = mi
    for i in range(n):
        j = (i + 1) % n
        f = bm.faces.new((vs_g[i], vs_d[i], vs_d[j], vs_g[j])); f.material_index = mi
for i in range(4):
    ploha(fin, math.pi / 4 + i * math.pi / 2, 0.035, RB - 0.02)
krilca = k.obj(root, C, bevel=0.008, segs=3)
krilca["boja"] = lin(BOJA)

# ---------- oprema: prozorčići, mlaznica, antene ----------
for pi_, (z, rr, ang) in enumerate(((1.30, 0.075, -math.pi / 2), (1.62, 0.05, -math.pi / 2), (1.30, 0.075, math.pi / 2))):
    rad = r_na(z)
    n = V(math.cos(ang), math.sin(ang), 0)
    w = Gradnja("RK_Prozor_%d" % pi_, [MT["krom"]])
    w.torus(V(0, 0, 0), rr, 0.014, MT["krom"], axis="z", seg=40, rseg=10)
    w.cyl(V(0, 0, 0), rr, 0.01, MT["st"], axis="z", seg=40)
    for i in range(6):
        a_ = 2 * math.pi * i / 6
        w.sphere(V(math.cos(a_) * (rr + 0.006), math.sin(a_) * (rr + 0.006), 0.012), 0.006, MT["krom"], seg=8)
    wo = w.obj(root, C, bevel=0, loc=tuple(n * (rad + 0.004) + V(0, 0, z)))
    wo.rotation_euler = n.to_track_quat("Z", "X").to_euler()
o = Gradnja("RK_Oprema", [MT["krom"]])
# mlaznica (zvono) i prsten
o.lathe((0, 0, 0), [(0.10, 0.20), (0.085, 0.16), (0.10, 0.10), (0.135, 0.03), (0.15, 0.0)], MT["tsiv"], axis="z", seg=48)
o.lathe((0, 0, 0), [(0.142, 0.004), (0.128, 0.03), (0.09, 0.10), (0.075, 0.16)], MT["crn"], axis="z", seg=48)
o.torus(V(0, 0, 0.205), 0.17, 0.012, MT["krom"], axis="z", seg=48, rseg=8)
# male mlaznice upravljanja i antena
for i in range(4):
    a = i * math.pi / 2
    o.cyl(V(math.cos(a) * 0.205, math.sin(a) * 0.205, 1.70), 0.018, 0.04, MT["tsiv"], axis="x" if i % 2 == 0 else "y")
o.rod(V(0, 0, ZT), V(0, 0, ZT + 0.16), 0.006, MT["krom"])
o.sphere(V(0, 0, ZT + 0.165), 0.014, MT["krom"], seg=12)
opr = o.obj(root, C, bevel=0.002)

# ---------- plamen ----------
def plamen(ime, duz, sir, jak, alfa, z0=0.04):
    p = Gradnja(ime, [plamen_mat(ime + "_mat", jak, alfa)])
    pr = [(0.001, -duz)]
    for i in range(1, 20):
        t = i / 20                                           # 0 = kraj, 1 = mlaznica
        r = sir * math.sin(math.pi * 0.5 * t) ** 0.7 * (1 - 0.25 * t)
        pr.append((r, -duz * (1 - t)))
    pr.append((sir * 0.72, 0.0)); pr.append((0.001, 0.0))
    p.lathe((0, 0, 0), pr, p.mats[0], axis="z", seg=40)
    ob = p.obj(root, C, bevel=0, loc=(0, 0, z0))
    ob.visible_shadow = False
    drv(ob, "scale", 2, "1 + 0.09*sin(frame*1.9)*sin(frame*0.71+1.3)", root, prop="plamen")
    drv(ob, "scale", 0, "1 + 0.05*sin(frame*2.3+0.4)", root, prop="plamen")
    drv(ob, "scale", 1, "1 + 0.05*sin(frame*2.3+0.4)", root, prop="plamen")
    return ob
plamen("RK_Plamen_Jezgra", 0.70, 0.125, 14.0, 1.0)
plamen("RK_Plamen_Vanjski", 1.45, 0.21, 7.0, 0.7, z0=0.03)
svj = bpy.data.lights.new("RK_Plamen_Svjetlo", "POINT"); svj.energy = 60; svj.color = (1.0, 0.6, 0.25); svj.shadow_soft_size = 0.2
so = bpy.data.objects.new("RK_Plamen_Svjetlo", svj); C.objects.link(so); so.parent = root; so.location = (0, 0, -0.35)

# ---------- lansirna rampa (zasebno) ----------
CR = kolekcija("Raketa_Rampa")
r_ = Gradnja("RK_Rampa", [MT["beton"]])
r_.cyl(V(0, 0, -0.30), 0.95, 0.20, MT["beton"], seg=64)
r_.torus(V(0, 0, -0.195), 0.86, 0.02, MT["zuta"], axis="z", seg=64, rseg=6)
r_.cyl(V(0, 0, -0.19), 0.30, 0.02, MT["tsiv"], seg=48)
for i in range(4):                                           # nosači (između krilaca)
    a = i * math.pi / 2
    p0 = V(math.cos(a) * 0.50, math.sin(a) * 0.50, -0.2); p1 = V(math.cos(a) * 0.215, math.sin(a) * 0.215, 0.30)
    r_.rod(p0, p1, 0.022, MT["cel"])
# toranj (rešetka) iza rakete
TX, TY = -0.0, 0.62
for (dx, dy) in ((-0.1, -0.1), (0.1, -0.1), (0.1, 0.1), (-0.1, 0.1)):
    r_.rod(V(TX + dx, TY + dy, -0.2), V(TX + dx, TY + dy, 2.3), 0.012, MT["cel"])
for j in range(12):
    z0, z1 = -0.2 + j * 0.2, -0.2 + (j + 1) * 0.2
    pts = [(-0.1, -0.1), (0.1, -0.1), (0.1, 0.1), (-0.1, 0.1)]
    for (a0, b0), (a1, b1) in zip(pts, pts[1:] + pts[:1]):
        r_.rod(V(TX + a0, TY + b0, z1), V(TX + a1, TY + b1, z1), 0.007, MT["cel"])
        r_.rod(V(TX + a0, TY + b0, z0), V(TX + a1, TY + b1, z1), 0.005, MT["cel"])
for z in (0.9, 1.75):                                        # krakovi prema raketi
    r_.rod(V(TX, TY - 0.1, z), V(0, RB + 0.016, z), 0.012, MT["cel"])          # kraj u pločici (z-fight)
    r_.box(V(0, RB + 0.02, z), (0.08, 0.02, 0.04), MT["tsiv"])
r_.sphere(V(TX, TY, 2.32), 0.025, mat("RK_Svjetionik", "#E3262C", 0.3, emit=4.0), seg=12)
rampa = r_.obj(None, CR, bevel=0.002)

postavi_boju(root, BOJA)
result = {"objekti": len(C.objects)}

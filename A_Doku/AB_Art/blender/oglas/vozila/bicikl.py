# Gradski bicikl (niski okvir, pletena košarica, prtljažnik), proceduralno.
# Model je u stvarnim metrima, korijen "Bicikl" je umanjen na mjerilo ostalih vozila (MJ).
# BOJA OKVIRA: postavi_boju(korijen, "#RRGGBB") ili svojstvo "boja" na BI_Okvir (+ BI_Blatobrani).
# "pomak" (m) okreće kotače i pedale.
import bpy, math, sys
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, empty, drv, kolekcija, lin

BOJA = "#B5895A"
MJ = 0.47
MT = dict(
    crn=mat("BI_Crna", "#1D1E21", 0.5), guma=mat("BI_Guma", "#232427", 0.85),
    krom=mat("BI_Krom", "#D5D9DD", 0.18, 1.0), siv=mat("BI_Siva", "#7E848A", 0.35, 0.8),
    smed=mat("BI_Sjedalo", "#5A3A24", 0.55), drska=mat("BI_Drske", "#6B4529", 0.6),
    pruc=mat("BI_Pruce", "#B98A4C", 0.75), pruc2=mat("BI_PruceTamno", "#9A6F3A", 0.75),
    boca=mat("BI_Boca", "#4E9FD6", 0.2, coat=0.6), bij=mat("BI_Bijela", "#F2F2EE", 0.4),
    svj=mat("BI_Svjetlo", "#FFF6DA", 0.2, emit=3.0), crsvj=mat("BI_CrvenoSvjetlo", "#D8262C", 0.3, emit=1.5),
)

def lak_mat(name):
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    att = nt.nodes.new("ShaderNodeAttribute"); att.attribute_type = "OBJECT"; att.attribute_name = "boja"
    nt.links.new(att.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Metallic"].default_value = 0.35; b.inputs["Roughness"].default_value = 0.32
    b.inputs["Coat Weight"].default_value = 1.0; b.inputs["Coat Roughness"].default_value = 0.08
    return m
LAK = lak_mat("BI_Lak")

def postavi_boju(root, hexcol):
    c = lin(hexcol)
    for o in [root] + list(root.children_recursive):
        if "boja" in o.keys():
            o["boja"] = c; o.update_tag()
    root["boja_hex"] = hexcol

C = kolekcija("Bicikl")
root = empty("Bicikl", C, size=0.5)
root["pomak"] = 0.0
root.id_properties_ui("pomak").update(min=-1e6, max=1e6)
root.scale = (MJ, MJ, MJ)

R_KOT = 0.35
XS, XP, ZA = -0.52, 0.56, R_KOT            # stražnja / prednja os
BB = Vector((0.0, 0.0, 0.29))
V = lambda x, y, z: Vector((x, y, z))

def bez(p0, p1, p2, n=12):
    return [(1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2 for t in (i / n for i in range(n + 1))]
CIJEVI = []
def cijev(g, pts, r, m, seg=16):
    """glatka cijev (sweep) - skuplja se i gradi kao jedan objekt po materijalu"""
    CIJEVI.append((g.name if hasattr(g, 'name') else str(id(g)), pts, r, m, seg))
def sagradi_cijevi(ime, parent, mats_obj, kljuc):
    import bmesh
    bm = bmesh.new(); mats = []
    for k_, pts, r, m, seg in CIJEVI:
        if k_ != kljuc: continue
        if m not in mats: mats.append(m)
        mi = mats.index(m)
        rings = []
        for i, p in enumerate(pts):
            t = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            a = Vector((0, 1, 0)) if abs(t.y) < 0.9 else Vector((1, 0, 0))
            u = t.cross(a).normalized(); v = t.cross(u)
            rings.append([bm.verts.new(p + (u * math.cos(2 * math.pi * j / seg) + v * math.sin(2 * math.pi * j / seg)) * r) for j in range(seg)])
        for ra, rb in zip(rings, rings[1:]):
            for j in range(seg):
                f = bm.faces.new((ra[j], ra[(j + 1) % seg], rb[(j + 1) % seg], rb[j])); f.smooth = True; f.material_index = mi
        for rr in (rings[0], rings[-1]):
            f = bm.faces.new(rr); f.material_index = mi
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    ob = bpy.data.objects.new(ime, me); C.objects.link(ob); ob.parent = parent
    return ob

# ---------- okvir (u boji) ----------
o = Gradnja("BI_Okvir", [LAK])
L = o.mats[0]
HT_T, HT_B = V(0.39, 0, 0.86), V(0.45, 0, 0.66)            # upravljačka cijev
o.cyl((HT_T + HT_B) / 2, 0.026, (HT_T - HT_B).length + 0.04, L,
      rot=Matrix.Rotation(math.atan2(HT_T.x - HT_B.x, HT_T.z - HT_B.z), 4, "Y"))
ST_T = V(-0.17, 0, 0.80)
cijev(o, [BB, ST_T], 0.019, L)                                # sjedeća cijev
cijev(o, bez(V(0.43, 0, 0.74), V(0.16, 0, 0.36), BB + V(0.02, 0, 0.0)), 0.022, L)    # niska kosa cijev
cijev(o, bez(V(0.42, 0, 0.80), V(0.10, 0, 0.50), V(-0.15, 0, 0.62)), 0.015, L)      # gornja (mješovita)
for s in (1, -1):
    cijev(o, [BB + V(0, s * 0.025, 0), V(XS, s * 0.06, ZA)], 0.012, L)             # stražnje vilice dolje
    cijev(o, [ST_T + V(0.01, s * 0.015, -0.04), V(XS, s * 0.06, ZA)], 0.011, L)    # stražnje vilice gore
o.cyl(BB, 0.03, 0.08, L, axis="y")
# prednja vilica
cr = HT_B + V(0.01, 0, -0.03)
o.box(cr, (0.06, 0.12, 0.035), L)
for s in (1, -1):
    cijev(o, bez(cr + V(0, s * 0.055, 0), V(0.53, s * 0.06, 0.45), V(XP, s * 0.06, ZA)), 0.012, L)
okvir = o.obj(root, C, bevel=0)
okvir["boja"] = lin(BOJA)
okc = sagradi_cijevi("BI_Okvir_Cijevi", root, None, "BI_Okvir"); okc["boja"] = lin(BOJA)

# ---------- blatobrani (u boji) ----------
b = Gradnja("BI_Blatobrani", [LAK])
for xc, a0, a1 in ((XS, 15, 165), (XP, 20, 150)):
    for k in range(28):
        t0 = math.radians(a0 + (a1 - a0) * k / 28); t1 = math.radians(a0 + (a1 - a0) * (k + 1) / 28)
        tm = (t0 + t1) / 2; Rf = R_KOT + 0.035
        c = V(xc + Rf * math.cos(tm), 0, ZA + Rf * math.sin(tm))
        w = Rf * (t1 - t0) + 0.003
        b.box(c, (w, 0.055, 0.006), b.mats[0], rot=Matrix.Rotation(-(tm - math.pi / 2), 4, "Y"))
for s in (1, -1):
    b.rod(V(XS, s * 0.06, ZA), V(XS - 0.30, s * 0.03, ZA + 0.13), 0.004, MT["krom"])
    b.rod(V(XP, s * 0.06, ZA), V(XP + 0.28, s * 0.03, ZA + 0.14), 0.004, MT["krom"])
blat = b.obj(root, C, bevel=0.002)
blat["boja"] = lin(BOJA)

# ---------- upravljač, sjedalo, ostalo ----------
g = Gradnja("BI_Oprema", [MT["krom"]])
K = MT["krom"]
lula = HT_T + V(-0.015, 0, 0.10)
g.rod(HT_T, lula, 0.014, K)
g.rod(lula, lula + V(0.05, 0, 0.0), 0.013, K)
bar_c = lula + V(0.05, 0, 0)
for s in (1, -1):
    pts = bez(bar_c, bar_c + V(0.0, s * 0.18, 0.03), bar_c + V(-0.17, s * 0.27, 0.05), 10)
    cijev(g, pts, 0.011, K, seg=10)
    gp = pts[-1]
    g.cyl(gp + V(-0.05, 0, 0), 0.017, 0.11, MT["drska"], axis="x")                  # drške
    g.rod(gp + V(0.05, s * -0.06, 0.0), gp + V(0.03, s * -0.02, -0.06), 0.006, MT["crn"])   # kočnica
g.cyl(bar_c + V(0.0, 0, -0.04), 0.03, 0.04, MT["crn"], axis="x")                    # prednje svjetlo
g.cyl(bar_c + V(0.022, 0, -0.04), 0.024, 0.004, MT["svj"], axis="x")
# zvonce
g.cyl(bar_c + V(-0.03, 0.12, 0.035), 0.022, 0.018, K)
# sjedalo
SP = V(-0.21, 0, 0.98)
g.rod(ST_T, SP + V(0.0, 0, -0.03), 0.013, K)
g.sphere(SP + V(0.01, 0, 0.01), 0.1, MT["smed"], seg=24, scale=(1.35, 1.05, 0.38))
g.sphere(SP + V(0.13, 0, 0.012), 0.05, MT["smed"], seg=16, scale=(1.5, 0.8, 0.5))
for s in (1, -1):
    g.cyl(SP + V(-0.08, s * 0.06, -0.05), 0.016, 0.05, K, seg=12)                  # opruge
# pogon: zupčanici, lanac, štitnik
YD = -0.07
g.torus(BB + V(0, YD, 0), 0.095, 0.006, MT["siv"], axis="y", seg=48, rseg=6)
g.cyl(BB + V(0, YD, 0), 0.085, 0.002, MT["siv"], axis="y", seg=40)                 # tanji od lanca (z-fight)
g.torus(V(XS, YD, ZA), 0.04, 0.005, MT["siv"], axis="y", seg=32, rseg=6)
for dz in (1, -1):
    g.rod(BB + V(0, YD, dz * 0.095), V(XS, YD, ZA + dz * 0.04), 0.003, MT["crn"])   # 19. 12.: tanje od zupčanika (z-fight)
gc = [BB + V(0.08, YD - 0.012, 0.06), V(XS + 0.03, YD - 0.012, ZA + 0.06)]
g.box((gc[0] + gc[1]) / 2, ((gc[0] - gc[1]).length, 0.004, 0.035), LAK,
      rot=Matrix.Rotation(-math.atan2(gc[0].z - gc[1].z, gc[0].x - gc[1].x), 4, "Y"))
# prtljažnik straga
for s in (1, -1):
    g.rod(V(XS, s * 0.065, ZA), V(XS + 0.02, s * 0.075, 0.74), 0.007, K)
    g.rod(V(-0.20, s * 0.02, 0.72), V(XS - 0.12, s * 0.075, 0.74), 0.006, K)
    g.rod(V(XS + 0.25, s * 0.075, 0.74), V(XS - 0.20, s * 0.075, 0.74), 0.007, K)
for x in (XS + 0.22, XS + 0.10, XS - 0.02, XS - 0.14):
    g.rod(V(x, 0.075, 0.74), V(x, -0.075, 0.74), 0.005, K)
g.box(V(XS - 0.21, 0, 0.72), (0.02, 0.06, 0.03), MT["crsvj"])
# nosač košarice
for s in (1, -1):
    g.rod(V(XP, s * 0.065, ZA), V(XP + 0.04, s * 0.09, 0.765), 0.006, K)
g.rod(HT_B + V(0.02, 0, 0.05), V(XP - 0.08, 0, 0.765), 0.006, K)
# boca na sjedećoj cijevi
bc = BB + (ST_T - BB) * 0.45 + V(0.045, 0, 0)
ang = math.atan2(ST_T.x - BB.x, ST_T.z - BB.z)
g.cyl(bc, 0.032, 0.20, MT["boca"], rot=Matrix.Rotation(ang, 4, "Y"), seg=20)
g.cyl(bc + V(math.sin(ang), 0, math.cos(ang)) * 0.115, 0.018, 0.03, MT["bij"], rot=Matrix.Rotation(ang, 4, "Y"), seg=16)
# nožica
g.rod(BB + V(-0.08, 0.05, 0), BB + V(-0.20, 0.17, -0.27), 0.008, MT["crn"])
oprema = g.obj(root, C, bevel=0.0015)
sagradi_cijevi("BI_Oprema_Cijevi", root, None, "BI_Oprema")

# ---------- pletena košarica ----------
k = Gradnja("BI_Kosarica", [MT["pruc"]])
KC, KW, KD, KH = V(XP + 0.04, 0, 0.765), 0.30, 0.34, 0.23
k.box(KC + V(0, 0, 0.005), (KW, KD, 0.012), MT["pruc2"])
def zid(p0, p1, n):
    for i in range(n + 1):
        p = p0 + (p1 - p0) * i / n
        k.box(p + V(0, 0, KH / 2), (0.009, 0.009, KH), MT["pruc2"])
    for j in range(7):
        z = 0.02 + j * (KH - 0.03) / 6
        m_ = MT["pruc"] if j % 2 == 0 else MT["pruc2"]
        d = p1 - p0
        k.box((p0 + p1) / 2 + V(0, 0, z), (abs(d.x) + 0.012, abs(d.y) + 0.012, 0.024), m_)
c = [KC + V(-KW / 2, -KD / 2, 0), KC + V(KW / 2, -KD / 2, 0), KC + V(KW / 2, KD / 2, 0), KC + V(-KW / 2, KD / 2, 0)]
for a_, b_ in zip(c, c[1:] + c[:1]):
    zid(a_, b_, 10)
for a_, b_ in zip(c, c[1:] + c[:1]):
    d = b_ - a_
    k.box((a_ + b_) / 2 + V(0, 0, KH), (abs(d.x) + 0.03, abs(d.y) + 0.03, 0.03), MT["pruc"])
# ručka košarice
hp = [KC + V(0, -KD / 2, KH)] + [KC + V(0, -KD / 2 + KD * t, KH + 0.12 * math.sin(math.pi * t)) for t in (i / 12 for i in range(1, 13))]
cijev(k, hp, 0.01, MT["pruc"], seg=8)
kos = k.obj(root, C, bevel=0.002)
sagradi_cijevi("BI_Kosarica_Ruc", root, None, "BI_Kosarica")

# ---------- kotači ----------
def kotac(name, x, prednji):
    w = Gradnja(name, [MT["guma"]])
    w.torus(V(0, 0, 0), R_KOT - 0.022, 0.022, MT["guma"], axis="y", seg=64, rseg=12)
    w.torus(V(0, 0, 0), R_KOT - 0.048, 0.01, MT["krom"], axis="y", seg=64, rseg=8)
    w.cyl(V(0, 0, 0), 0.022, 0.11 if not prednji else 0.10, MT["siv"], axis="y", seg=20)
    for s in (1, -1):
        w.cyl(V(0, s * 0.03, 0), 0.03, 0.006, MT["krom"], axis="y", seg=20)
    n = 32
    for i in range(n):
        s = 1 if i % 2 else -1
        a = 2 * math.pi * i / n
        a2 = a + s * 0.35
        p = V(0.03 * math.cos(a2), s * 0.03, 0.03 * math.sin(a2))
        q = V((R_KOT - 0.055) * math.cos(a), 0, (R_KOT - 0.055) * math.sin(a))
        w.rod(p, q, 0.0022, MT["krom"], seg=5)
    if not prednji:
        w.cyl(V(0, YD, 0), 0.045, 0.012, MT["siv"], axis="y", seg=24)
    ob = w.obj(root, C, bevel=0, loc=(x, 0, ZA))
    drv(ob, "rotation_euler", 1, "p/%f" % (R_KOT * MJ), root)
kotac("BI_Kotac_S", XS, False)
kotac("BI_Kotac_P", XP, True)

# pedale s ručicama (okreću se sporije od kotača)
pd = Gradnja("BI_Pedale", [MT["siv"]])
for s, sgn in ((-1, 1), (1, -1)):
    yy = s * 0.09
    end = V(0, yy, -0.17 * sgn)
    pd.rod(V(0, yy * 0.8, 0), end, 0.011, MT["siv"])
    pd.box(end + V(0, s * 0.05, 0), (0.10, 0.08, 0.022), MT["crn"])
ped = pd.obj(root, C, bevel=0.002, loc=tuple(BB))
ped.rotation_euler[1] = 0.6
drv(ped, "rotation_euler", 1, "0.6 + p/%f*0.4" % (R_KOT * MJ), root)

postavi_boju(root, BOJA)
result = {"objekti": len(C.objects)}

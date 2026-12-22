# FP014 Autobus - JEDINA skripta koja gradi finalni/predmeti/FP014_Autobus.blend; doradu raditi samo ovdje.
#   blender -b --factory-startup --python finalni/predmeti/FP014_Autobus.py   (ili finalni.py -- gradi FP014)
# v1 (21. 12. 2026.): kod 1:1 iz vozila/autobus.py (Claudeovo modeliranje kodom, dio po dio); kolekcija FP014_Autobus.
# Gradski autobus (bijelo-plavi), proceduralno. Korijen "Autobus" sa svojstvom "pomak" (m) za kotače.
# x = naprijed, y = lijevo (vrata na desnoj strani, -y), z = gore; cesta z = 0.
import bpy, math, sys
from mathutils import Matrix, Vector
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import mat, Gradnja, empty, drv, kolekcija, lin
L.pocni()

MT = dict(
    st=mat("AB_Staklo", "#1C2733", 0.05, coat=1.0), crn=mat("AB_Crna", "#1E1F22", 0.5),
    siv=mat("AB_Siva", "#8D939A", 0.4, 0.6), svsiv=mat("AB_SvijetloSiva", "#D8DADC", 0.4),
    guma=mat("AB_Guma", "#202124", 0.8), felga=mat("AB_Felga", "#B7BCC2", 0.3, 1.0),
    svj=mat("AB_Svjetlo", "#FFF7E0", 0.2, emit=5.0), nar=mat("AB_Narancasto", "#FF9A2E", 0.3, emit=1.5),
    crsvj=mat("AB_CrvenoSvjetlo", "#E2372B", 0.3, emit=2.0), bij=mat("AB_Bijela", "#F4F4F1", 0.35, coat=0.6),
    luk=mat("AB_Luk", "#26282C", 0.7),
)
C = kolekcija("FP014_Autobus")
X0, X1, YW, Z0, Z1 = -1.95, 1.95, 0.48, 0.10, 1.22
AXF, AXR, RW, YWH = 1.30, -1.15, 0.17, 0.40

def karoserija_mat():
    name = "AB_Karoserija"
    m = bpy.data.materials.get(name)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; Nn, Ln = nt.nodes, nt.links
    for n in list(Nn): Nn.remove(n)
    out = Nn.new("ShaderNodeOutputMaterial")
    tc = Nn.new("ShaderNodeTexCoord"); sep = Nn.new("ShaderNodeSeparateXYZ"); Ln.new(tc.outputs["Object"], sep.inputs[0])
    Z = sep.outputs[2]
    def op(o, a, b):
        n = Nn.new("ShaderNodeMath"); n.operation = o
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: Ln.new(v, n.inputs[i])
        return n.outputs[0]
    m_pla = op("ADD", op("LESS_THAN", Z, 0.42), op("MULTIPLY", op("GREATER_THAN", Z, 1.065), op("LESS_THAN", Z, 1.105)))
    def rgb(h):
        n = Nn.new("ShaderNodeRGB"); n.outputs[0].default_value = (*lin(h), 1); return n.outputs[0]
    mx = Nn.new("ShaderNodeMix"); mx.data_type = "RGBA"
    I = {i.identifier: i for i in mx.inputs}; O = {o.identifier: o for o in mx.outputs}
    Ln.new(m_pla, I["Factor_Float"]); Ln.new(rgb("#F4F4F1"), I["A_Color"]); Ln.new(rgb("#2F68B0"), I["B_Color"])
    b = Nn.new("ShaderNodeBsdfPrincipled"); Ln.new(O["Result_Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.28; b.inputs["Coat Weight"].default_value = 0.7; b.inputs["Coat Roughness"].default_value = 0.12
    Ln.new(b.outputs[0], out.inputs["Surface"])
    return m

root = empty("Autobus", C, size=0.8)
root["pomak"] = 0.0
root.id_properties_ui("pomak").update(min=-1e6, max=1e6)

# ---------- karoserija s lukovima kotača ----------
g = Gradnja("AB_Karoserija", [karoserija_mat()])
g.box(((X0 + X1) / 2, 0, (Z0 + Z1) / 2), (X1 - X0, 2 * YW, Z1 - Z0), g.mats[0])
kar = g.obj(root, C, bevel=0.075, segs=5)
kar.modifiers["Bevel"].limit_method = "NONE"
rez = Gradnja("AB_Rezac", [MT["luk"]])
for ax in (AXF, AXR):
    for s in (1, -1):
        rez.cyl((ax, s * 0.45, RW), RW + 0.04, 0.32, MT["luk"], axis="y", seg=48)
rezac = rez.obj(root, C, bevel=0)
rezac.hide_render = True; rezac.hide_viewport = True
bo = kar.modifiers.new("Lukovi", "BOOLEAN"); bo.operation = "DIFFERENCE"; bo.object = rezac
bo.solver = "EXACT"; bo.material_mode = "TRANSFER"

g = Gradnja("AB_Oprema", [MT["crn"]])
Rx = Matrix.Rotation(math.pi / 2, 4, "Z")          # ploča okrenuta prema +x
def bok(x, z, w, h, r, m, s, d=0.0, t=0.006):
    g.ploca((x, s * (YW + 0.003 + d), z), w, h, r, t, m)
def lice(y, z, w, h, r, m, d=0.0, t=0.006, xs=X1):
    g.ploca((xs + math.copysign(0.003 + d, xs), y, z), w, h, r, t, m, rot=Rx)

# lukovi: crni rub oko izreza
for ax in (AXF, AXR):
    for s in (1, -1):
        for k in range(24):
            a0, a1 = math.pi * k / 24, math.pi * (k + 1) / 24
            R = RW + 0.05
            p = Vector((ax + R * math.cos(a0), s * (YW + 0.004), RW + R * math.sin(a0)))
            q = Vector((ax + R * math.cos(a1), s * (YW + 0.004), RW + R * math.sin(a1)))
            g.rod(p, q, 0.016, MT["crn"], seg=8)

# ---------- bočna stakla, stupovi, vrata ----------
ZW0, ZW1 = 0.50, 1.01
def staklo_traka(s, xa, xb):
    xc, w = (xa + xb) / 2, xb - xa
    bok(xc, (ZW0 + ZW1) / 2, w + 0.03, ZW1 - ZW0 + 0.03, 0.05, MT["crn"], s)
    bok(xc, (ZW0 + ZW1) / 2, w, ZW1 - ZW0, 0.04, MT["st"], s, d=0.004)
    n = max(1, round(w / 0.42))
    for i in range(1, n):
        x = xa + w * i / n
        g.box((x, s * (YW + 0.012), (ZW0 + ZW1) / 2), (0.035, 0.006, ZW1 - ZW0), MT["crn"])
    g.box((xc, s * (YW + 0.011), ZW1 - 0.16), (w, 0.004, 0.012), MT["crn"])      # gornja (kip) prozorska letvica
staklo_traka(1, X0 + 0.12, X1 - 0.20)                                           # lijeva strana: samo prozori
DF, DM = (X1 - 0.42, X1 - 0.08), (-0.10, 0.26)                                            # vrata desno: prednja, srednja
staklo_traka(-1, X0 + 0.12, DM[0] - 0.05)
staklo_traka(-1, DM[1] + 0.05, DF[0] - 0.05)
for xa, xb in (DF, DM):
    xc, w = (xa + xb) / 2, xb - xa
    bok(xc, 0.58, w, 0.92, 0.03, MT["crn"], -1)
    for dx in (-w / 4, w / 4):
        bok(xc + dx, 0.62, w / 2 - 0.035, 0.78, 0.025, MT["st"], -1, d=0.004)
        bok(xc + dx, 0.47, w / 2 - 0.035, 0.018, 0.005, MT["crn"], -1, d=0.008)
    g.box((xc, -(YW + 0.012), 0.58), (0.006, 0.004, 0.9), MT["svsiv"])

# ---------- prednja strana ----------
lice(0, 0.745, 0.90, 0.62, 0.06, MT["crn"])
lice(0, 0.745, 0.86, 0.58, 0.05, MT["st"], d=0.004)
lice(0, 1.135, 0.74, 0.11, 0.02, MT["crn"])
lice(0, 1.135, 0.70, 0.075, 0.015, MT["st"], d=0.004)
for s in (1, -1):
    g.cyl((X1 + 0.006, s * 0.33, 0.27), 0.05, 0.012, MT["felga"], axis="x")
    g.cyl((X1 + 0.012, s * 0.33, 0.27), 0.04, 0.008, MT["svj"], axis="x")
    lice(s * 0.415, 0.27, 0.05, 0.07, 0.015, MT["nar"])
    g.rod((X1 + 0.012, s * 0.30, 0.50), (X1 + 0.012, s * 0.04, 0.88), 0.006, MT["crn"])  # brisači
g.box((X1 + 0.01, 0, 0.36), (0.008, 0.50, 0.025), MT["crn"])                        # rešetka
g.box((X1 + 0.01, 0, 0.32), (0.008, 0.50, 0.025), MT["crn"])
lice(0, 0.20, 0.24, 0.065, 0.01, MT["crn"])
lice(0, 0.20, 0.22, 0.05, 0.008, MT["bij"], d=0.004)
g.box((X1 + 0.02, 0, 0.13), (0.06, 0.98, 0.07), MT["crn"])                          # odbojnik
# retrovizori
for s in (1, -1):
    pts = [Vector((X1 - 0.04, s * (YW - 0.06), 1.12)), Vector((X1 + 0.10, s * (YW + 0.02), 1.10)),
           Vector((X1 + 0.16, s * (YW + 0.10), 1.02)), Vector((X1 + 0.16, s * (YW + 0.11), 0.92))]
    for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.012, MT["crn"])
    g.box((X1 + 0.16, s * (YW + 0.11), 0.84), (0.04, 0.09, 0.18), MT["crn"])
    g.box((X1 + 0.137, s * (YW + 0.11), 0.84), (0.006, 0.075, 0.16), MT["felga"])

# ---------- stražnja strana ----------
lice(0, 0.86, 0.74, 0.30, 0.04, MT["crn"], xs=X0)
lice(0, 0.86, 0.70, 0.26, 0.035, MT["st"], d=0.004, xs=X0)
for s in (1, -1):
    lice(s * 0.40, 0.40, 0.08, 0.30, 0.02, MT["crsvj"], xs=X0)
    lice(s * 0.40, 0.21, 0.08, 0.06, 0.015, MT["nar"], xs=X0)
for k in range(6):
    g.box((X0 - 0.008, 0, 0.34 + k * 0.035), (0.008, 0.46, 0.014), MT["crn"])
g.box((X0 - 0.02, 0, 0.13), (0.06, 0.98, 0.07), MT["crn"])

# ---------- krov ----------
g.box((-0.15, 0, Z1 + 0.06), (0.95, 0.72, 0.12), MT["svsiv"])
g.box((-0.15, 0, Z1 + 0.125), (0.80, 0.60, 0.012), MT["siv"])
for xh in (0.85, -1.05):
    g.box((xh, 0, Z1 + 0.015), (0.28, 0.32, 0.03), MT["svsiv"])
# bočna žmigavaca i oznake
for s in (1, -1):
    for x in (-1.2, -0.4, 0.5):
        g.box((x, s * (YW + 0.004), 0.30), (0.05, 0.006, 0.022), MT["nar"])
oprema = g.obj(root, C, bevel=0.003)

# ---------- kotači ----------
def kotac(name, loc, side):
    k = Gradnja(name, [MT["guma"]])
    prof = [(0.105, -0.06), (0.150, -0.062), (RW, -0.045), (RW + 0.002, 0.0), (RW, 0.045), (0.150, 0.062), (0.105, 0.06)]
    k.lathe((0, 0, 0), prof, MT["guma"], axis="y", seg=48)
    k.cyl((0, side * 0.035, 0), 0.108, 0.03, MT["felga"], axis="y", seg=40)
    k.cyl((0, side * 0.052, 0), 0.05, 0.012, MT["siv"], axis="y", seg=24)
    for i in range(8):
        a = 2 * math.pi * i / 8
        k.cyl((math.cos(a) * 0.075, side * 0.052, math.sin(a) * 0.075), 0.009, 0.014, MT["crn"], axis="y", seg=8)
    k.cyl((0, 0, 0), 0.105, 0.11, MT["crn"], axis="y", seg=32)
    o = k.obj(root, C, bevel=0.002, loc=loc)
    drv(o, "rotation_euler", 1, "p/%f" % RW, root)
for ax in (AXF, AXR):
    for s in (1, -1):
        kotac("AB_Kotac_%s_%s" % ("P" if ax > 0 else "S", "L" if s > 0 else "D"), (ax, s * YWH, RW), s)

result = {"objekti": len(C.objects)}

L.zapisi("FP014", kolekcije=[C], opis="gradski autobus, korijen Autobus")

# FP013 ModerniVlak - JEDINA skripta koja gradi finalni/predmeti/FP013_ModerniVlak.blend; doradu raditi samo ovdje.
#   blender -b --factory-startup --python finalni/predmeti/FP013_ModerniVlak.py   (ili finalni.py -- gradi FP013)
# v1 (21. 12. 2026.): kod 1:1 iz vozila/moderni_vlak.py (Claudeovo modeliranje kodom, dio po dio); kolekcija FP013_ModerniVlak.
# Moderni brzi vlak (bijelo, plavi pojas, crvena pruga), proceduralno.
# Korijeni: "MV_Celni" (naprijed), "MV_Vagon1", "MV_Vagon2", "MV_Zadnji"; svaki ima svojstvo "pomak" (m) za kotače.
# v2 (18. 12.): suknja do tračnica (kotači skriveni), dulji nos, vjetrobran s okvirom, izdužena svjetla,
#               zaobljeni prozori i vrata s okvirima.
import bpy, bmesh, math, sys
from mathutils import Matrix, Vector
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import mat, Gradnja, empty, drv, kolekcija, lin
L.pocni()

MT = dict(
    bij=mat("MV_Bijela", "#F3F3F0", 0.25, coat=0.8), pla=mat("MV_Plava", "#2B5AA6", 0.25, coat=0.8),
    crv=mat("MV_Crvena", "#D7392B", 0.25, coat=0.8), st=mat("MV_Staklo", "#1C2733", 0.06, coat=1.0),
    siv=mat("MV_Siva", "#5C6168", 0.5), tsiv=mat("MV_TamnoSiva", "#2E3136", 0.55),
    cel=mat("MV_Celik", "#B9BEC4", 0.25, 1.0), svj=mat("MV_Svjetlo", "#FFF7E0", 0.2, emit=6.0),
    crsvj=mat("MV_CrvenoSvjetlo", "#FF3B2E", 0.3, emit=3.0), guma=mat("MV_Guma", "#1D1D20", 0.7),
    izo=mat("MV_Izolator", "#E8E4DA", 0.4),
)
C = kolekcija("FP013_ModerniVlak")
for _m in [m for m in bpy.data.materials if m.name.startswith("MV_Tijelo_")]:
    bpy.data.materials.remove(_m)

ZB, ZT, W, N, NB = 0.03, 1.15, 0.42, 80, 5.0   # dno (suknja), krov, pola širine, točaka po presjeku, eksponent presjeka
NOS = 1.2                                       # duljina nosa
# nos: zt = ZT - (ZT - NZT)*u^NP_T ; zb = ZB + NZB*u^NP_B ; w = W*(1 - NW*u^NP_W)
NZT, NP_T, NZB, NP_B, NW, NP_W = 0.46, 1.6, 0.30, 2.2, 0.80, 2.4
PL0, PL1 = 0.40, 0.26                           # vrh plavog pojasa: PL0 + PL1*u^1.4

def presjek(zb, zt, w, n, k=N):
    zc, hh = (zb + zt) / 2, (zt - zb) / 2
    pts = []
    for i in range(k):
        t = 2 * math.pi * i / k
        c, s = math.cos(t), math.sin(t)
        pts.append((w * math.copysign(abs(c) ** (2 / n), c), zc + hh * math.copysign(abs(s) ** (2 / n), s)))
    return pts

def y_bok(z):
    """vanjski y tijela (bez nosa) na visini z"""
    zc, hh = (ZB + ZT) / 2, (ZT - ZB) / 2
    s = min(1.0, abs(z - zc) / hh) ** (NB / 2)
    return W * max(0.0, 1 - s * s) ** (1 / NB)

def nos(u):
    zt = ZT - (ZT - NZT) * u ** NP_T
    zb = ZB + NZB * u ** NP_B
    w = W * (1 - NW * u ** NP_W)
    n = NB - 2.6 * u
    return zb, zt, w, n

def tijelo_mat(xn, ln):
    """Bijelo tijelo, plavi pojas, crvena pruga, vjetrobran s tamnim okvirom; xn = početak nosa (lokalni x)."""
    name = "MV_Tijelo_%.2f" % xn
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; Nn = nt.nodes; Ln = nt.links
    for n in list(Nn): Nn.remove(n)
    out = Nn.new("ShaderNodeOutputMaterial")
    tc = Nn.new("ShaderNodeTexCoord"); sep = Nn.new("ShaderNodeSeparateXYZ")
    Ln.new(tc.outputs["Object"], sep.inputs[0])
    X, Z = sep.outputs[0], sep.outputs[2]
    def op(o, a, b=None, clamp=False):
        n = Nn.new("ShaderNodeMath"); n.operation = o; n.use_clamp = clamp
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: Ln.new(v, n.inputs[i])
        return n.outputs[0]
    def AND(*ms):
        r = ms[0]
        for x in ms[1:]: r = op("MULTIPLY", r, x)
        return r
    u = op("MULTIPLY", op("SUBTRACT", X, xn), 1.0 / ln, clamp=True)
    plava = op("ADD", op("MULTIPLY", op("POWER", u, 1.4), PL1), PL0)
    zt = op("SUBTRACT", ZT, op("MULTIPLY", op("POWER", u, NP_T), ZT - NZT))
    zb = op("ADD", ZB, op("MULTIPLY", op("POWER", u, NP_B), NZB))
    h = op("DIVIDE", op("SUBTRACT", Z, zb), op("MAXIMUM", op("SUBTRACT", zt, zb), 0.0001))
    m_pla = op("LESS_THAN", Z, plava)
    m_crv = AND(op("GREATER_THAN", Z, op("ADD", plava, 0.045)), op("LESS_THAN", Z, op("ADD", plava, 0.09)))
    # vjetrobran (veći, koso odrezan straga) i tamni okvir oko njega
    granica = op("ADD", 0.14, op("MULTIPLY", op("SUBTRACT", h, 0.5), 0.40))
    m_st = AND(op("GREATER_THAN", u, granica), op("LESS_THAN", u, 0.84), op("GREATER_THAN", h, 0.44),
               op("GREATER_THAN", Z, op("ADD", plava, 0.115)))
    m_ok = AND(op("GREATER_THAN", u, op("SUBTRACT", granica, 0.035)), op("LESS_THAN", u, 0.875), op("GREATER_THAN", h, 0.41),
               op("GREATER_THAN", Z, op("ADD", plava, 0.095)))
    def rgb(hexcol):
        n = Nn.new("ShaderNodeRGB"); n.outputs[0].default_value = (*lin(hexcol), 1); return n.outputs[0]
    def mix(fac, a, b):
        n = Nn.new("ShaderNodeMix"); n.data_type = "RGBA"
        I = {i.identifier: i for i in n.inputs}; O = {o.identifier: o for o in n.outputs}
        Ln.new(fac, I["Factor_Float"]); Ln.new(a, I["A_Color"]); Ln.new(b, I["B_Color"]); return O["Result_Color"]
    col = mix(m_pla, rgb("#F3F3F0"), rgb("#2B5AA6"))
    col = mix(m_crv, col, rgb("#D7392B"))
    col = mix(m_ok, col, rgb("#24272C"))
    b1 = Nn.new("ShaderNodeBsdfPrincipled"); Ln.new(col, b1.inputs["Base Color"])
    b1.inputs["Roughness"].default_value = 0.25; b1.inputs["Coat Weight"].default_value = 0.8; b1.inputs["Coat Roughness"].default_value = 0.1
    b2 = Nn.new("ShaderNodeBsdfPrincipled"); b2.inputs["Base Color"].default_value = (*lin("#1C2733"), 1)
    b2.inputs["Roughness"].default_value = 0.04; b2.inputs["Coat Weight"].default_value = 1.0
    ms = Nn.new("ShaderNodeMixShader"); Ln.new(m_st, ms.inputs[0]); Ln.new(b1.outputs[0], ms.inputs[1]); Ln.new(b2.outputs[0], ms.inputs[2])
    Ln.new(ms.outputs[0], out.inputs["Surface"])
    return m

def tijelo(name, x0, x1, nos_naprijed=False):
    st = []
    xb1 = x1 - NOS if nos_naprijed else x1
    n_b = max(2, int((xb1 - x0) / 0.05))
    for i in range(n_b + 1):
        st.append((x0 + (xb1 - x0) * i / n_b, ZB, ZT, W, NB))
    if nos_naprijed:
        for i in range(1, 61):
            u = i / 60
            zb, zt, w, n = nos(u)
            st.append((xb1 + NOS * u, zb, zt, w, n))
        zb, zt, w, n = nos(1.0)
        st.append((x1 + 0.025, zb + 0.02, zt - 0.03, w * 0.55, 2.4))
        st.append((x1 + 0.04, zb + 0.045, zt - 0.055, w * 0.18, 2.0))
    bm = bmesh.new()
    rings = [[bm.verts.new((x, y, z)) for y, z in presjek(zb, zt, w, n)] for (x, zb, zt, w, n) in st]
    for a, b in zip(rings, rings[1:]):
        for i in range(N):
            j = (i + 1) % N
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces: f.smooth = True
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(tijelo_mat(xb1 if nos_naprijed else 99.0, NOS))
    return me, xb1

def prozor(g, x, z, w=0.19, h=0.17):
    for s in (1, -1):
        y = y_bok(z) + 0.002
        g.ploca((x, s * (y + 0.002), z), w + 0.03, h + 0.03, 0.055, 0.006, MT["cel"], seg=6)
        g.ploca((x, s * (y + 0.005), z), w, h, 0.045, 0.006, MT["st"], seg=6, smooth=True)

def vrata(g, x, w=0.17):
    z0, z1 = 0.28, 0.99
    zc, h = (z0 + z1) / 2, z1 - z0
    for s in (1, -1):
        y = y_bok(zc) + 0.003
        g.ploca((x, s * y, zc), w + 0.03, h + 0.025, 0.04, 0.006, MT["cel"], seg=5)
        g.ploca((x, s * (y + 0.004), zc), w, h, 0.03, 0.006, MT["crv"], seg=5)
        g.box((x, s * (y + 0.0075), zc), (0.006, 0.002, h - 0.02), MT["tsiv"])             # sredina dvokrilnih vrata
        for dx in (-w / 4, w / 4):
            g.ploca((x + dx, s * (y + 0.0075), 0.83), w / 2 - 0.035, 0.18, 0.025, 0.003, MT["st"], seg=5, smooth=True)
        g.box((x, s * (y + 0.004), z0 - 0.04), (w + 0.04, 0.05, 0.012), MT["cel"])          # stuba

def kotacni_slog(g, xc, R=0.115):
    for s in (1, -1):
        g.box((xc, s * 0.32, R + 0.02), (0.58, 0.04, 0.09), MT["tsiv"])
        g.box((xc, s * 0.32, R + 0.08), (0.20, 0.05, 0.05), MT["siv"])
        for dx in (-0.16, 0.16):
            g.cyl((xc + dx, s * 0.32, R + 0.10), 0.03, 0.08, MT["crv"], seg=16)
            g.cyl((xc + dx, s * 0.31, R), 0.04, 0.03, MT["siv"], axis="y", seg=20)
    g.box((xc, 0, R + 0.03), (0.10, 0.60, 0.06), MT["tsiv"])

def kotac(name, root, loc, side, R=0.115, smjer=1):
    g = Gradnja(name, [MT["cel"]])
    prof = [(R - 0.02, -0.025), (R, -0.022), (R, 0.022), (R + 0.014, 0.024), (R + 0.014, 0.032), (R - 0.02, 0.032)]
    if side > 0: prof = [(r, -h) for r, h in prof]
    g.lathe((0, 0, 0), prof, MT["cel"], axis="y", seg=40)
    g.cyl((0, side * 0.004, 0), R - 0.018, 0.03, MT["siv"], axis="y")
    g.cyl((0, side * 0.022, 0), 0.035, 0.012, MT["tsiv"], axis="y")
    o = g.obj(root, C, bevel=0.002, loc=loc)
    drv(o, "rotation_euler", 1, "%d*p/%f" % (smjer, R), root)
    return o

def vozilo(ime, x_root, celno=False, okrenuto=False):
    root = empty(ime, C, size=0.6, loc=(x_root, 0, 0))
    root["pomak"] = 0.0
    root.id_properties_ui("pomak").update(min=-1e6, max=1e6)
    if okrenuto: root.rotation_euler.z = math.pi
    L = 2.7 if celno else 2.4
    x0, x1 = -L / 2, L / 2
    me, xb1 = tijelo(ime + "_Tijelo", x0, x1, nos_naprijed=celno)
    tb = bpy.data.objects.new(ime + "_Tijelo", me); C.objects.link(tb); tb.parent = root
    g = Gradnja(ime + "_Oprema", [MT["tsiv"]])
    if celno:
        xv = xb1 - 0.20
        vrata(g, xv)
        x = x0 + 0.22
        while x + 0.12 < xv - 0.12:
            prozor(g, x, 0.89); x += 0.27
        bog = [x0 + 0.45, xb1 + 0.15]
    else:
        vrata(g, x0 + 0.17); vrata(g, x1 - 0.17)
        for i in range(6):
            prozor(g, x0 + 0.46 + i * 0.296, 0.89)
        bog = [x0 + 0.45, x1 - 0.45]
    # podvozje (unutar suknje) i okretna postolja
    g.box(((bog[0] + bog[1]) / 2, 0, 0.24), (bog[1] - bog[0] - 0.7, 0.66, 0.12), MT["tsiv"])
    for xc in bog: kotacni_slog(g, xc)
    # harmonika na krajevima bez nosa
    for xe, dirx in ((x0, -1), (x1, 1)):
        if celno and dirx > 0: continue
        g.box((xe + dirx * 0.03, 0, 0.62), (0.06, 0.66, 0.98), MT["guma"])
    # krovna oprema
    if celno:
        px = x0 + 0.55
        for dy in (-0.12, 0.12):
            g.cyl((px - 0.15, dy, ZT + 0.03), 0.03, 0.08, MT["izo"], seg=16)
            for k in range(3):
                g.cyl((px - 0.15, dy, ZT + 0.01 + k * 0.025), 0.042, 0.008, MT["izo"], seg=16)
        g.box((px, 0, ZT + 0.015), (0.55, 0.40, 0.03), MT["siv"])
        base = Vector((px - 0.15, 0, ZT + 0.08)); knee = Vector((px + 0.12, 0, ZT + 0.22)); head = Vector((px - 0.08, 0, ZT + 0.40))
        for dy in (-0.10, 0.10):
            g.rod(base + Vector((0, dy, 0)), knee + Vector((0, dy * 0.6, 0)), 0.012, MT["cel"])
            g.rod(knee + Vector((0, dy * 0.6, 0)), head + Vector((0, dy * 0.3, 0)), 0.009, MT["cel"])
        g.rod(head + Vector((0, -0.28, 0)), head + Vector((0, 0.28, 0)), 0.012, MT["tsiv"])
        for dy in (-0.28, 0.28):
            g.rod(head + Vector((0, dy, 0)), head + Vector((0, dy * 1.12, -0.04)), 0.010, MT["tsiv"])
        g.box(((x0 + x1) / 2 - 0.35, 0, ZT + 0.02), (0.5, 0.34, 0.05), MT["siv"])
        g.box((x1 - 0.02, 0, 0.36), (0.10, 0.22, 0.05), MT["tsiv"])                        # poklopac kvačila
    else:
        for xc in ((x0 + x1) / 2 - 0.5, (x0 + x1) / 2 + 0.5):
            g.box((xc, 0, ZT + 0.025), (0.45, 0.36, 0.05), MT["siv"])
            g.cyl((xc + 0.1, 0, ZT + 0.05), 0.07, 0.012, MT["tsiv"], seg=24)
    g.obj(root, C, bevel=0.003)
    for xc in bog:
        for dx in (-0.16, 0.16):
            for s in (1, -1):
                kotac("%s_Kotac_%.2f_%s" % (ime, xc + dx, "L" if s > 0 else "D"), root, (xc + dx, s * 0.27, 0.115), s,
                      smjer=(-1 if okrenuto else 1))
    return root, L

def svjetla(root, tijelo_ob):
    """izdužena svjetla uz donji dio nosa (kao na referenci); zraka nađe površinu"""
    g = Gradnja(root.name + "_Svjetla", [MT["svj"]])
    dg = bpy.context.evaluated_depsgraph_get()
    for s in (1, -1):
        for (y, z, r, m, sc) in ((0.215, 0.50, 0.03, MT["svj"], (0.35, 2.6, 0.55)), (0.30, 0.49, 0.016, MT["crsvj"], (0.35, 1.6, 0.7))):
            ok, loc, nrm, idx = tijelo_ob.ray_cast(Vector((4.0, s * y, z)), Vector((-1, 0, 0)), depsgraph=dg)
            if not ok: continue
            t = Vector((0, 0, 1)).cross(nrm).normalized()          # vodoravna tangenta po površini
            b = nrm.cross(t)
            rot = Matrix((nrm, t, b)).transposed().to_4x4()
            g.sphere(loc - nrm * 0.002, r * 1.35, MT["tsiv"], seg=16, scale=(0.3, sc[1] * 1.08, sc[2] * 1.25), rot=rot)
            g.sphere(loc + nrm * 0.004, r, m, seg=16, scale=sc, rot=rot)
    g.obj(root, C, bevel=0)

r1, L1 = vozilo("MV_Celni", 0.0, celno=True)
gap = 0.08
xv1 = -(L1 / 2 + gap + 1.2)
r2, _ = vozilo("MV_Vagon1", xv1)
r3, _ = vozilo("MV_Vagon2", xv1 - 2.4 - gap)
r4, _ = vozilo("MV_Zadnji", xv1 - 2.4 - gap - 1.2 - gap - L1 / 2, celno=True, okrenuto=True)
bpy.context.view_layer.update()
for rt in (r1, r4):
    svjetla(rt, bpy.data.objects[rt.name + "_Tijelo"])
result = {"objekti": len(C.objects)}

L.zapisi("FP013", kolekcije=[C], opis="moderni brzi vlak, 4 kola (MV_Celni, MV_Vagon1, MV_Vagon2, MV_Zadnji)")

# KOMPLET B - kolodvor (oglasi Wie weit?), proceduralno.
# Predmeti se grade u stvarnim metrima; objekt u kitu dobije skalu MJ (svijet likova), pa instance imaju pravu veličinu.
# Svaki predmet je kolekcija u "KO_Kit"; u scenu ide kao instanca: priroda.instanca("KO_Klupa", kol, loc, rot).
# Orijentacija: lice predmeta gleda prema -y (prema pruzi); peron: rub uz prugu na y = 0, peron prema +y.
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, lin, Gradnja

MJ = 0.686
V = lambda x, y, z: Vector((x, y, z))
RZ = lambda a: Matrix.Rotation(a, 4, "Z")
RX = lambda a: Matrix.Rotation(a, 4, "X")
RY = lambda a: Matrix.Rotation(a, 4, "Y")

def M(name, hexcol, rough=0.7, **kw):
    return mat("KO_" + name, hexcol, rough, **kw)

def mat_cigle(name, c1, c2, fuga, sx=1.0, w=0.5, h=0.25, fw=0.01, rough=0.85, os_="xy"):
    """uzorak opeke/ploča/crijepa (Brick Texture) po koordinatama objekta"""
    ime = "KO_" + name
    m = bpy.data.materials.get(ime)
    if m: bpy.data.materials.remove(m)
    m = bpy.data.materials.new(ime); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    if os_ == "xz": mp.inputs["Rotation"].default_value = (math.pi / 2, 0, 0)
    if os_ == "yz": mp.inputs["Rotation"].default_value = (math.pi / 2, 0, math.pi / 2)
    nt.links.new(tc.outputs["Object"], mp.inputs[0])
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Color1"].default_value = (*lin(c1), 1); br.inputs["Color2"].default_value = (*lin(c2), 1)
    br.inputs["Mortar"].default_value = (*lin(fuga), 1); br.inputs["Scale"].default_value = sx
    br.inputs["Mortar Size"].default_value = fw; br.inputs["Brick Width"].default_value = w; br.inputs["Row Height"].default_value = h
    br.inputs["Bias"].default_value = 0.0
    nt.links.new(mp.outputs[0], br.inputs["Vector"]); nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = 0.25; bu.invert = True
    nt.links.new(br.outputs["Fac"], bu.inputs["Height"]); nt.links.new(bu.outputs["Normal"], b.inputs["Normal"])
    return m

MT = dict(
    beton=M("Beton", "#C9C2B4", 0.9), rub=M("RubPerona", "#E4DED2", 0.8), bijela=M("Bijela", "#F2EFE6", 0.6),
    zuta=M("ZutaCrta", "#F0C330", 0.6),
    zeljezo=M("Zeljezo", "#2E4A3B", 0.45, metal=0.5), crno=M("Crno", "#1F2124", 0.5, metal=0.3),
    drvo=M("Drvo", "#9A6A43", 0.75), drvo_t=M("DrvoTamno", "#6E4A2E", 0.75), drvo_s=M("DrvoSvijetlo", "#C49A6A", 0.75),
    krov_d=M("KrovDaske", "#7B5236", 0.8),
    zbuka=M("Zbuka", "#E9A385", 0.85), zbuka2=M("ZbukaSvijetla", "#F3E6CC", 0.85),
    okvir=M("Okvir", "#F4F1E8", 0.6), staklo=M("Staklo", "#2B3E4F", 0.08, coat=1.0),
    vrata=M("Vrata", "#3E6B4E", 0.6), mesing=M("Mesing", "#C9A24A", 0.3, metal=1.0),
    svjetlo=M("SvjetloToplo", "#FFE2A8", 0.3, emit=3.0), ploca_t=M("PlocaZelena", "#24443A", 0.6),
    karton=M("Karton", "#B88C5A", 0.9), traka=M("Traka", "#D9C9A6", 0.8),
    kofer1=M("Kofer1", "#8C3B2E", 0.6), kofer2=M("Kofer2", "#3F5E8C", 0.6), kofer3=M("Kofer3", "#5E7A3A", 0.6),
    koza=M("Koza", "#5A3A24", 0.7), guma=M("Guma", "#26272A", 0.85), krom=M("Krom", "#D3D7DB", 0.2, metal=1.0),
    papir=M("Papir", "#F6F3EA", 0.9), sat_lice=M("SatLice", "#FBFAF5", 0.5),
    stup_d=M("StupDrvo", "#6B5038", 0.85), izolator=M("Izolator", "#E8EEF0", 0.2, coat=0.8),
    celik=M("Celik", "#8E959C", 0.45, metal=0.8), zica=M("Zica", "#2C2E31", 0.5, metal=0.6),
    zemlja=M("Zemlja", "#7A5638", 0.95), tunel_unutra=M("TunelUnutra", "#121315", 1.0),
)
MT["poplocenje"] = mat_cigle("Poplocenje", "#E2D3B4", "#D4C3A0", "#B7A888", sx=1.0, w=0.6, h=0.4, fw=0.012)
MT["crijep"] = mat_cigle("Crijep", "#C0553A", "#AE4A31", "#7A3424", sx=1.0, w=0.3, h=0.32, fw=0.03, os_="xy")
MT["kamen"] = mat_cigle("KamenZid", "#B3AA98", "#9E9584", "#7C7466", sx=1.0, w=0.7, h=0.38, fw=0.025, os_="xz")
MT["cigla"] = mat_cigle("Cigla", "#B4583D", "#A24C34", "#D8CDB8", sx=1.0, w=0.25, h=0.075, fw=0.012, os_="xz")

# ---------- kit ----------
def kit():
    k = bpy.data.collections.get("KO_Kit")
    if k is None:
        k = bpy.data.collections.new("KO_Kit"); bpy.context.scene.collection.children.link(k)
    return k
def predmet(ime):
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime); kit().children.link(k)
    return k
def zavrsi(g, ime, bevel=0.01, segs=2):
    k = predmet(ime)
    o = g.obj(None, k, bevel=bevel, segs=segs)
    o.name = ime
    o.scale = (MJ, MJ, MJ)
    return o
def tekst_obj(ime, k, body, vel, loc, rot, m, ext=0.01):
    cu = bpy.data.curves.get(ime) or bpy.data.curves.new(ime, "FONT")
    cu.body = body; cu.size = vel; cu.extrude = ext; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    cu.materials.clear(); cu.materials.append(m)
    o = bpy.data.objects.new(ime, cu); k.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    return o

def luk(g, c, R, a0, a1, r, m, n=12, os_="y"):
    """luk od štapova u ravnini XZ (os_ y) oko točke c"""
    pts = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        pts.append(Vector(c) + V(math.cos(a) * R, 0, math.sin(a) * R))
    for p, q in zip(pts, pts[1:]): g.rod(p, q, r, m, seg=8)
    return pts

def lucni_prozor(g, c, w, h, m_okvir, m_st, dubina=0.0, okvir=0.08, precke=True):
    """prozor s polukružnim vrhom na zidu koji gleda prema -y; c = središte donjeg pravokutnika"""
    x, y, z = c
    g.ploca(V(x, y - 0.01, z), w + 2 * okvir, h + 2 * okvir, 0.01, 0.06, m_okvir)
    g.cyl(V(x, y - 0.01, z + h / 2), w / 2 + okvir, 0.06, m_okvir, axis="y", seg=32)
    g.ploca(V(x, y - 0.03, z), w, h, 0.005, 0.04, m_st)
    g.cyl(V(x, y - 0.03, z + h / 2), w / 2, 0.04, m_st, axis="y", seg=32)
    if precke:
        g.box(V(x, y - 0.055, z + 0.05), (0.04, 0.02, h + w / 2), m_okvir)
        g.box(V(x, y - 0.055, z + h * 0.1), (w - 0.006, 0.02, 0.04), m_okvir)                # uža od stakla (z-fighting)
    g.box(V(x, y - 0.1, z - h / 2 - okvir - 0.03), (w + 2 * okvir + 0.1, 0.2, 0.06), m_okvir)   # klupčica

# =============== 1. PERON ===============
def peron(ime="KO_Peron", duz=10.0, sir=3.6, vis=1.3, rub=True):
    """rub=False: srednji/stražnji dio perona (bez kamenog ruba i crte)"""
    g = Gradnja(ime, [MT["beton"]])
    g.box(V(0, sir / 2, vis / 2 - 0.02), (duz, sir, vis - 0.04), MT["beton"])
    if rub: g.box(V(0, -0.005, vis / 2 - 0.06), (duz, 0.01, vis - 0.12), MT["kamen"])   # srednji dio: lice je iza prvog perona (z-fight)
    if not rub:
        g.box(V(0, sir / 2, vis - 0.01), (duz, sir, 0.03), MT["poplocenje"])
        return zavrsi(g, ime, bevel=0.01)
    g.box(V(0, sir / 2 + 0.17, vis - 0.01), (duz, sir - 0.34, 0.03), MT["poplocenje"])
    g.box(V(0, 0.169, vis - 0.02), (duz - 0.004, 0.342, 0.06), MT["rub"])        # kameni rub (sprijeda 2 mm ispred betona, kraći - z-fight)
    g.box(V(0, 0.362, vis + 0.002), (duz - 0.008, 0.04, 0.012), MT["bijela"])     # zaštitna crta
    for k in range(int(duz / 1.0)):                                               # fuge ruba
        g.box(V(-duz / 2 + 0.5 + k, 0.17, vis + 0.011), (0.012, 0.34, 0.002), MT["beton"])
    return zavrsi(g, ime, bevel=0.01)

# =============== 2. NADSTREŠNICA ===============
def stup_lijevani(g, x, y, h, m):
    prof = [(0.001, 0), (0.17, 0), (0.17, 0.08), (0.13, 0.12), (0.12, 0.28), (0.09, 0.36), (0.085, h - 0.45),
            (0.11, h - 0.38), (0.09, h - 0.32), (0.13, h - 0.16), (0.16, h - 0.08), (0.16, h), (0.001, h)]
    g.lathe(V(x, y, 0), prof, m, axis="z", seg=16)
    for k in range(8):                                                            # kanelure
        a = 2 * math.pi * k / 8
        g.box(V(x + math.cos(a) * 0.085, y + math.sin(a) * 0.085, h / 2), (0.018, 0.018, h - 0.9), m, rot=RZ(a))

def nadstresnica(ime="KO_Nadstresnica", duz=10.0, yc=1.8, h=3.6, sir=4.6):
    g = Gradnja(ime, [MT["zeljezo"]])
    Z = MT["zeljezo"]
    xs = [-duz / 4, duz / 4]
    for x in xs:
        stup_lijevani(g, x, yc, h, Z)
        for s in (1, -1):                                                         # ukrasne konzole
            luk(g, V(x + 0.0, yc, h - 1.0), 1.0, math.pi if s < 0 else 0.0, math.pi / 2, 0.035, Z, n=10)
            g.box(V(x, yc + s * 0.0, h - 0.02), (0.06, 0.06, 0.06), Z)
        # konzole poprijeko (prema pruzi i natrag)
        for s in (1, -1):
            pts = [V(x, yc, h - 1.1)]
            for i in range(1, 11):
                a = math.pi / 2 * i / 10
                pts.append(V(x, yc + s * (1.1 - 1.1 * math.cos(a)) * 1.6, h - 1.1 + 1.1 * math.sin(a) - 0.0))
            for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.04, Z, seg=8)
            g.cyl(V(x, yc + s * 0.9, h - 0.55), 0.16, 0.03, Z, axis="x", seg=20)
            g.cyl(V(x, yc + s * 0.9, h - 0.55), 0.11, 0.035, MT["krov_d"], axis="x", seg=20)
    for s in (1, -1):                                                             # nosači uzduž
        g.box(V(0, yc + s * 1.75, h + 0.05), (duz, 0.12, 0.18), Z)
    g.box(V(0, yc, h + 0.05), (duz, 0.16, 0.22), Z)
    # krov: daske u blagom dvostrešnom nagibu
    nag = math.radians(8)
    for s in (1, -1):
        w = sir / 2 + 0.1
        c = V(0, yc + s * w / 2 * math.cos(nag), h + 0.2 + w / 2 * math.sin(nag) * -1 + w * math.sin(nag))
        g.box(c, (duz + 0.4, w, 0.06), MT["krov_d"], rot=RX(-s * nag))
        for k in range(int(duz / 0.6) + 1):                                       # rebra (rogovi) ispod
            g.box(V(-duz / 2 + k * 0.6, yc + s * w / 2 * math.cos(nag), h + 0.13 + w / 2 * math.sin(nag)),
                  (0.06, w, 0.08), MT["drvo_t"], rot=RX(-s * nag))
        # čipkasti drveni rub (zupci)
        ye = yc + s * (w * math.cos(nag) + 0.02)
        ze = h + 0.2 + 0.0
        g.box(V(0, ye, ze), (duz + 0.396, 0.04, 0.22), MT["drvo_s"]) # z-fight
        for k in range(int((duz + 0.4) / 0.2)):
            g.box(V(-duz / 2 - 0.2 + 0.1 + k * 0.2, ye, ze - 0.16), (0.1, 0.035, 0.12), MT["drvo_s"], rot=RY(math.radians(45)))
        # oluk
        g.cyl(V(0, ye + s * 0.06, ze + 0.06), 0.05, duz + 0.392, Z, axis="x", seg=12) # z-fight
    # viseća svjetiljka ispod krova
    for x in (0.0,):
        g.rod(V(x, yc, h - 0.1), V(x, yc, h - 0.6), 0.01, MT["crno"])
        g.cyl(V(x, yc, h - 0.65), 0.18, 0.08, Z, r2=0.05, seg=20)
        g.sphere(V(x, yc, h - 0.72), 0.08, MT["svjetlo"], seg=12)
    return zavrsi(g, ime, bevel=0.008)

# =============== 3. ZGRADA KOLODVORA ===============
def zgrada(ime="KO_Zgrada", sir=12.0, dub=6.0, vis=6.8, boja=None, natpis="KOLODVOR"):
    zb = M("Zbuka_" + ime, boja) if boja else MT["zbuka"]
    g = Gradnja(ime, [zb])
    y0 = 0.0                                                                      # pročelje na y = 0, zgrada prema +y
    g.box(V(0, dub / 2, vis / 2 + 0.001), (sir, dub, vis - 0.002), zb)            # dno 2 mm iznad sokla (z-fight)
    g.box(V(0, dub / 2 - 0.03, 0.4), (sir + 0.08, dub + 0.08, 0.8), MT["kamen"])  # sokl
    for zz, hh in ((3.3, 0.18), (vis - 0.1, 0.3)):                                # vijenci
        g.box(V(0, dub / 2, zz), (sir + 0.3, dub + 0.3, hh), MT["zbuka2"])
    for x in (-sir / 2 + 0.25, sir / 2 - 0.25):                                   # ugaoni pilastri
        g.box(V(x + (0.002 if x > 0 else -0.002), -0.03, vis / 2), (0.5, 0.12, vis - 0.008), MT["zbuka2"]) # z-fight
    # prizemlje: vrata u sredini, lučni prozori
    xs = [-4.5, -2.6, 2.6, 4.5]
    for x in xs:
        lucni_prozor(g, (x, y0, 1.75), 1.0, 1.5, MT["okvir"], MT["staklo"])
        g.box(V(x, y0 - 0.2, 0.95), (1.25, 0.25, 0.22), MT["drvo_t"])            # žardinjera
        for k in range(6):
            g.sphere(V(x - 0.5 + k * 0.2, y0 - 0.2, 1.1), 0.09, [MT["zbuka"], MT["svjetlo"]][0] if False else
                     M("CvijetCrveni", "#D8403A", 0.6) if k % 2 else M("ListZgrada", "#4F8B34", 0.8), seg=8)
    # dvokrilna vrata s lukom
    g.ploca(V(0, y0 - 0.01, 1.352), 2.0, 2.696, 0.01, 0.06, MT["okvir"]) # z-fight
    g.cyl(V(0, y0 - 0.01, 2.7), 1.0, 0.06, MT["okvir"], axis="y", seg=32)
    g.ploca(V(0, y0 - 0.03, 1.303), 1.7, 2.594, 0.005, 0.04, MT["vrata"]) # z-fight
    g.cyl(V(0, y0 - 0.03, 2.6), 0.85, 0.036, MT["staklo"], axis="y", seg=32) # z-fight
    g.box(V(0, y0 - 0.05, 1.302), (0.03, 0.02, 2.588), MT["drvo_t"]) # z-fight
    for s in (1, -1):
        g.ploca(V(s * 0.42, y0 - 0.05, 1.8), 0.5, 0.9, 0.02, 0.02, MT["staklo"])
        g.cyl(V(s * 0.1, y0 - 0.08, 1.25), 0.025, 0.05, MT["mesing"], axis="y", seg=10)
    g.box(V(0, y0 - 0.5, 0.06), (2.6, 1.0, 0.12), MT["kamen"])                   # stuba
    # kat: pravokutni prozori sa škurama
    for x in (-4.5, -2.2, 0.0, 2.2, 4.5):
        g.ploca(V(x, y0 - 0.01, 4.9), 1.1, 1.5, 0.01, 0.06, MT["okvir"])
        g.ploca(V(x, y0 - 0.03, 4.9), 0.9, 1.3, 0.005, 0.04, MT["staklo"])
        g.box(V(x, y0 - 0.055, 4.9), (0.04, 0.02, 1.294), MT["okvir"])            # prečke kraće od stakla (z-fight)
        g.box(V(x, y0 - 0.055, 5.1), (0.894, 0.02, 0.04), MT["okvir"])
        for s in (1, -1):                                                         # škure
            g.box(V(x + s * 0.8, y0 - 0.04, 4.9), (0.45, 0.04, 1.4), MT["vrata"])
            for k in range(7):
                g.box(V(x + s * 0.8, y0 - 0.065, 4.35 + k * 0.18), (0.4, 0.015, 0.05), MT["vrata"])
        g.box(V(x, y0 - 0.08, 4.1), (1.3, 0.16, 0.06), MT["okvir"])
    # ploča s natpisom iznad vrata
    g.box(V(0, y0 - 0.06, 3.0 + 0.0), (3.4, 0.06, 0.0001), MT["ploca_t"]) if False else None
    g.ploca(V(0, y0 - 0.04, 3.75), 3.6, 0.6, 0.06, 0.06, MT["ploca_t"])
    g.ploca(V(0, y0 - 0.021, 3.75), 3.75, 0.72, 0.08, 0.034, MT["mesing"]) # z-fight
    # krov (četverostrešni) od crijepa
    bm = g.bm
    rh, pr = 2.4, 0.45
    xa, xb, ya, yb = -sir / 2 - pr, sir / 2 + pr, -pr, dub + pr
    zk = vis
    v = [bm.verts.new(p) for p in [(xa, ya, zk), (xb, ya, zk), (xb, yb, zk), (xa, yb, zk),
                                   (xa + dub / 2 + pr, dub / 2, zk + rh), (xb - dub / 2 - pr, dub / 2, zk + rh)]]
    mi = g._mi(MT["crijep"])
    for f in ((v[0], v[1], v[5], v[4]), (v[2], v[3], v[4], v[5]), (v[1], v[2], v[5]), (v[3], v[0], v[4]), (v[3], v[2], v[1], v[0])):
        bm.faces.new(f).material_index = mi
    for x in (-3.0, 3.5):                                                         # dimnjaci
        g.box(V(x, dub / 2 + 0.8, vis + 2.2), (0.6, 0.6, 1.6), MT["cigla"])
        g.box(V(x, dub / 2 + 0.8, vis + 3.05), (0.75, 0.75, 0.12), MT["zbuka2"])
    # zidne svjetiljke uz vrata
    for s in (1, -1):
        x = s * 1.5
        g.box(V(x, y0 - 0.05, 2.7), (0.12, 0.1, 0.2), MT["crno"])
        g.rod(V(x, y0 - 0.05, 2.75), V(x, y0 - 0.35, 2.85), 0.015, MT["crno"])
        g.cyl(V(x, y0 - 0.35, 2.7), 0.1, 0.25, MT["svjetlo"], seg=8)
        g.cyl(V(x, y0 - 0.35, 2.86), 0.14, 0.08, MT["crno"], r2=0.03, seg=8)
    o = zavrsi(g, ime, bevel=0.015)
    t = tekst_obj(ime + "_Natpis", bpy.data.collections[ime], natpis, 0.42, (0, -0.1 * MJ, 3.75 * MJ),
                  (math.pi / 2, 0, 0), MT["mesing"], ext=0.008)
    t.scale = (MJ, MJ, MJ)
    return o

# =============== 4. SAT NA STUPU ===============
def sat(ime="KO_Sat", h=3.4, sati=10, minute=10):
    g = Gradnja(ime, [MT["crno"]]); C_ = MT["crno"]
    prof = [(0.001, 0), (0.16, 0), (0.16, 0.1), (0.1, 0.18), (0.075, 0.4), (0.06, h - 0.2), (0.08, h - 0.1), (0.05, h), (0.001, h + 0.02)]
    g.lathe(V(0, 0, 0), prof, C_, axis="z", seg=16)
    # konzola s ukrasom
    g.rod(V(0, 0, h - 0.2), V(0.55, 0, h - 0.2), 0.03, C_)
    luk(g, V(0.2, 0, h - 0.45), 0.25, 0, math.pi, 0.018, C_, n=10)
    luk(g, V(0.42, 0, h - 0.38), 0.12, math.pi, 2 * math.pi + 0.5, 0.015, C_, n=10)
    zc = V(0.7, 0, h - 0.55)
    g.rod(V(0.55, 0, h - 0.2), zc + V(0, 0, 0.38), 0.025, C_)
    g.cyl(zc, 0.38, 0.16, C_, axis="y", seg=40)
    for s in (1, -1):
        g.cyl(zc + V(0, s * 0.082, 0), 0.32, 0.01, MT["sat_lice"], axis="y", seg=40)
        g.torus(zc + V(0, s * 0.085, 0), 0.335, 0.018, MT["mesing"], axis="y", seg=40, rseg=8)
        for k in range(12):
            a = 2 * math.pi * k / 12
            d = 0.26
            g.box(zc + V(math.sin(a) * d, s * 0.09, math.cos(a) * d), (0.018, 0.006, 0.05 if k % 3 else 0.075), C_, rot=RY(-a * s) if s > 0 else RY(a))
        for ang, L_, w in ((2 * math.pi * ((sati % 12) + minute / 60) / 12, 0.16, 0.02), (2 * math.pi * minute / 60, 0.25, 0.014)):
            a = ang if s < 0 else -ang
            p = zc + V(math.sin(a) * L_ / 2 * (-1 if s > 0 else 1) * -1, s * 0.095, math.cos(a) * L_ / 2)
            g.box(p, (w, 0.006, L_), C_, rot=RY(a))
        g.cyl(zc + V(0, s * 0.1, 0), 0.02, 0.01, C_, axis="y", seg=12)
    g.sphere(zc + V(0, 0, 0.42), 0.05, MT["mesing"], seg=12)
    return zavrsi(g, ime, bevel=0.005)

# =============== 5. ULIČNA SVJETILJKA (FENJER) ===============
def svjetiljka(ime="KO_Svjetiljka", h=3.6):
    g = Gradnja(ime, [MT["crno"]]); C_ = MT["crno"]
    prof = [(0.001, 0), (0.17, 0), (0.17, 0.12), (0.12, 0.2), (0.1, 0.5), (0.07, 0.6), (0.05, h - 0.35), (0.07, h - 0.3),
            (0.05, h - 0.25), (0.001, h - 0.25)]
    g.lathe(V(0, 0, 0), prof, C_, axis="z", seg=16)
    zl = h - 0.25
    g.box(V(0, 0, zl + 0.02), (0.26, 0.26, 0.04), C_)
    for sx in (1, -1):
        for sy in (1, -1):
            g.box(V(sx * 0.13, sy * 0.13, zl + 0.25), (0.025, 0.025, 0.46), C_)
    g.box(V(0, 0, zl + 0.25), (0.24, 0.24, 0.44), MT["svjetlo"])
    T = Matrix.Translation(V(0, 0, zl + 0.6))
    bmesh.ops.create_cone(g.bm, cap_ends=True, cap_tris=True, segments=4, radius1=0.27, radius2=0.03, depth=0.22,
                          matrix=T @ RZ(math.pi / 4))
    for f in g.bm.faces:
        if f.material_index == 0 and not f.is_valid: pass
    g.sphere(V(0, 0, zl + 0.75), 0.04, C_, seg=10)
    g.box(V(0, 0, zl + 0.47), (0.3, 0.3, 0.04), C_)
    return zavrsi(g, ime, bevel=0.004)

# =============== 6. KLUPA ===============
def klupa(ime="KO_Klupa", duz=1.8):
    g = Gradnja(ime, [MT["drvo"]]); C_ = MT["zeljezo"]
    for x in (-duz / 2 + 0.15, duz / 2 - 0.15):
        pts = [V(x, -0.25, 0), V(x, -0.22, 0.42), V(x, 0.2, 0.42), V(x, 0.25, 0.0)]
        for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.03, C_)
        g.rod(V(x, 0.18, 0.42), V(x, 0.27, 0.9), 0.03, C_)
        luk(g, V(x, -0.0, 0.42), 0.18, math.pi, 2 * math.pi, 0.02, C_, n=8) if False else None
        g.rod(V(x, -0.24, 0.42), V(x, -0.24, 0.62), 0.025, C_)                    # naslon za ruke
        g.rod(V(x, -0.24, 0.62), V(x, 0.2, 0.66), 0.025, C_)
    for k in range(4):                                                            # sjedalo
        g.box(V(0, -0.2 + k * 0.12, 0.45), (duz, 0.1, 0.04), MT["drvo"])
    for k in range(3):                                                            # naslon
        z = 0.55 + k * 0.13
        g.box(V(0, 0.22 + (z - 0.42) * 0.1, z), (duz, 0.03, 0.1), MT["drvo"], rot=RX(math.radians(-12)))
    return zavrsi(g, ime, bevel=0.008)

# =============== 7. KOLICA ZA PRTLJAGU ===============
def kofer(g, c, w, d, h, m, rot=0.0):
    R = RZ(rot)
    g.box(V(*c) + V(0, 0, h / 2), (w, d, h), m, rot=R)
    for s in (1, -1):
        g.box(V(*c) + R.to_3x3() @ V(s * w * 0.3, 0, h / 2), (0.04, d + 0.01, h + 0.01), MT["koza"], rot=R)
    g.rod(V(*c) + R.to_3x3() @ V(-0.08, 0, h + 0.005), V(*c) + R.to_3x3() @ V(0.08, 0, h + 0.005), 0.012, MT["koza"])
    for s in (1, -1):
        g.box(V(*c) + R.to_3x3() @ V(s * w / 2, d / 2, h), (0.04, 0.04, 0.04), MT["mesing"], rot=R)

def kolica(ime="KO_Kolica"):
    g = Gradnja(ime, [MT["drvo_s"]])
    g.box(V(0, 0, 0.32), (1.6, 0.8, 0.05), MT["drvo_s"])
    for k in range(5):
        g.box(V(-0.64 + k * 0.32, 0, 0.35), (0.02, 0.8, 0.012), MT["drvo_t"])
    for x in (-0.55, 0.55):
        for s in (1, -1):
            g.cyl(V(x, s * 0.42, 0.16), 0.16, 0.06, MT["guma"], axis="y", seg=24)
            g.cyl(V(x, s * 0.452, 0.16), 0.08, 0.02, MT["zeljezo"], axis="y", seg=16)
        g.cyl(V(x, 0, 0.16), 0.02, 0.88, MT["zeljezo"], axis="y", seg=8) # z-fight
    g.box(V(0, 0, 0.26), (1.5, 0.08, 0.06), MT["zeljezo"])
    g.rod(V(-0.8, 0.3, 0.34), V(-1.25, 0.3, 0.95), 0.025, MT["zeljezo"])        # ruda
    g.rod(V(-0.8, -0.3, 0.34), V(-1.25, -0.3, 0.95), 0.025, MT["zeljezo"])
    g.rod(V(-1.25, 0.32, 0.95), V(-1.25, -0.32, 0.95), 0.03, MT["drvo_t"])
    for (x, y, w, d, h, m, r) in ((0.35, 0.0, 0.6, 0.45, 0.4, MT["karton"], 0.1), (0.35, 0.05, 0.45, 0.35, 0.3, MT["karton"], -0.15),
                                  (-0.3, 0.0, 0.5, 0.7, 0.45, MT["karton"], 0.0)):
        z0 = 0.345 if not (x == 0.35 and h == 0.3) else 0.745
        g.box(V(x, y, z0 + h / 2), (w, d, h), m, rot=RZ(r))
        g.box(V(x, y, z0 + h + 0.001), (w * 0.15, d, 0.004), MT["traka"], rot=RZ(r))
    kofer(g, (-0.3, 0.0, 0.795), 0.6, 0.22, 0.42, MT["kofer1"], 0.05)
    return zavrsi(g, ime, bevel=0.01)

def koferi(ime="KO_Koferi"):
    g = Gradnja(ime, [MT["kofer1"]])
    kofer(g, (0, 0, 0), 0.62, 0.22, 0.45, MT["kofer1"])
    kofer(g, (0.55, 0.05, 0.002), 0.5, 0.2, 0.38, MT["kofer2"], 0.3) # z-fight
    kofer(g, (0.05, 0.0, 0.45), 0.45, 0.18, 0.3, MT["kofer3"], -0.1)
    return zavrsi(g, ime, bevel=0.012)

# =============== 8. PLOČA VOZNOG REDA ===============
def vozni_red(ime="KO_VozniRed", natpis="VOZNI RED"):
    g = Gradnja(ime, [MT["ploca_t"]])
    for x in (-0.65, 0.65):
        g.box(V(x, 0, 0.9), (0.08, 0.08, 1.8), MT["ploca_t"])
    g.ploca(V(0, 0, 1.25), 1.5, 1.0, 0.04, 0.06, MT["ploca_t"])
    g.ploca(V(0, -0.036, 1.2), 1.36, 0.78, 0.01, 0.01, MT["papir"]) # z-fight
    for k in range(9):
        g.box(V(-0.1, -0.042, 1.5 - k * 0.075 - 0.08), (1.0, 0.002, 0.012), MT["crno"])
        g.box(V(0.55, -0.042, 1.5 - k * 0.075 - 0.08), (0.12, 0.002, 0.012), M("Crveno", "#C8402F", 0.6))
    g.box(V(0, 0, 1.8), (1.6, 0.14, 0.06), MT["ploca_t"])
    o = zavrsi(g, ime, bevel=0.006)
    t = tekst_obj(ime + "_Natpis", bpy.data.collections[ime], natpis, 0.08, (0, -0.045 * MJ, 1.665 * MJ),
                  (math.pi / 2, 0, 0), MT["crno"], ext=0.002)
    t.scale = (MJ, MJ, MJ)
    return o

# =============== 9. KIOSK / BLAGAJNA ===============
def kiosk(ime="KO_Kiosk", boja="#D9B98A", natpis="KARTE"):
    zb = M("Zbuka_" + ime, boja)
    g = Gradnja(ime, [zb])
    g.box(V(0, 0, 1.252), (2.2, 2.0, 2.496), zb) # z-fight
    g.box(V(0, 0, 0.15), (2.3, 2.1, 0.3), MT["kamen"])
    g.box(V(0, -1.01, 1.55), (1.3, 0.02, 0.9), MT["staklo"])                      # prozor
    g.box(V(0, -1.0, 1.55), (1.45, 0.06, 1.05), MT["okvir"]) if False else None
    for dx in (-0.7, 0.7):
        g.box(V(dx, -1.03, 1.55), (0.08, 0.06, 1.05), MT["okvir"])
    g.box(V(0, -1.03, 2.04), (1.48, 0.06, 0.08), MT["okvir"])
    g.box(V(0, -1.15, 1.08), (1.6, 0.35, 0.06), MT["drvo_t"])                    # pult
    g.box(V(0, -1.03, 1.55), (0.04, 0.03, 0.894), MT["okvir"]) # z-fight
    # krov s nadstrešnicom
    g.box(V(0, -0.1, 2.6), (2.7, 2.6, 0.14), MT["drvo_t"])
    T = Matrix.Translation(V(0, -0.1, 2.85))
    res = bmesh.ops.create_cone(g.bm, cap_ends=True, cap_tris=True, segments=4, radius1=1.9, radius2=0.05, depth=0.5, matrix=T @ RZ(math.pi / 4))
    mi = g._mi(MT["crijep"])
    for f in {f for v in res["verts"] for f in v.link_faces}: f.material_index = mi
    g.ploca(V(0, -1.02, 2.3), 1.4, 0.3, 0.04, 0.04, MT["ploca_t"])
    o = zavrsi(g, ime, bevel=0.01)
    t = tekst_obj(ime + "_Natpis", bpy.data.collections[ime], natpis, 0.18, (0, -1.05 * MJ, 2.3 * MJ), (math.pi / 2, 0, 0), MT["mesing"], ext=0.004)
    t.scale = (MJ, MJ, MJ)
    return o

# =============== 10. TUNEL ===============
def tunel(ime="KO_Tunel", sir=9.0, vis=6.5, ot=4.6, oh=5.0, dub=0.8):
    """portal na y = 0; otvor širine ot, visine oh (luk), pruga prolazi kroz x = 0"""
    g = Gradnja(ime, [MT["kamen"]])
    r = ot / 2; zs = oh - r
    bm = g.bm; mi = g._mi(MT["kamen"])
    for s in (-1, 1):                                                             # zid s otvorom: dvije polovice
        poly = [V(s * sir / 2, 0, 0), V(s * r, 0, 0), V(s * r, 0, zs)]
        for i in range(1, 12):
            a = math.pi / 2 * i / 12
            poly.append(V(s * r * math.cos(a), 0, zs + r * math.sin(a)))
        poly += [V(0, 0, zs + r), V(0, 0, vis), V(s * sir / 2, 0, vis)]
        if s > 0: poly.reverse()
        vf = [bm.verts.new(p) for p in poly]; vb = [bm.verts.new(p + V(0, dub, 0)) for p in poly]
        bm.faces.new(vf).material_index = mi
        bm.faces.new(list(reversed(vb))).material_index = mi
        for i in range(len(poly)):
            j = (i + 1) % len(poly)
            bm.faces.new((vf[i], vb[i], vb[j], vf[j])).material_index = mi
    ml = M("KamenLuk", "#C9C1AE", 0.85)
    n = 13                                                                        # klinasti kamenovi luka
    for i in range(n):
        am = math.pi * (i + 0.5) / n
        c = V(math.cos(am) * (r + 0.3), -0.06, zs + math.sin(am) * (r + 0.3))
        g.box(c, (0.62, 0.2, 2 * math.pi * (r + 0.3) / 2 / n - 0.05), ml, rot=RY(-am) @ RY(math.pi / 2) if False else RY(-am))
    for s in (1, -1):                                                             # kameni okvir ispod luka
        g.box(V(s * (r + 0.3), -0.06, zs / 2 + 0.0015), (0.62, 0.2, zs - 0.003), ml) # z-fight
        g.box(V(s * (sir / 2 - 0.3), -0.05, vis / 2), (0.62, 0.18, vis - 0.006), ml)  # ugaoni kamen
    g.box(V(0, 0.3, vis + 0.15), (sir + 0.3, 1.1, 0.3), ml)                       # vijenac
    g.box(V(0, 0.4, vis + 0.45), (sir, 0.8, 0.3), MT["kamen"])
    g.box(V(0, 0.601, zs / 2), (ot - 0.02, 1.198, zs), MT["tunel_unutra"]) # z-fight          # tama u otvoru
    g.cyl(V(0, 0.601, zs), r - 0.01, 1.198, MT["tunel_unutra"], axis="y", seg=32)
    g.sphere(V(0, 9.0, 0), 1.0, M("TravaBrijeg", "#6FA845", 0.95), seg=20, scale=(sir * 1.3, 8.3, vis + 2.5))
    return zavrsi(g, ime, bevel=0.015)

# =============== 11. ŽARDINJERA ===============
def zardinjera(ime="KO_Zardinjera", duz=1.0, boje=("#E0403A", "#F4C534", "#EE8FB5")):
    g = Gradnja(ime, [MT["drvo_t"]]); rnd = random.Random(3)
    g.box(V(0, 0, 0.201), (duz, 0.38, 0.398), MT["drvo_t"])                    # dno 2 mm iznad podloge (z-fight)
    for k in range(int(duz / 0.12)):
        g.box(V(-duz / 2 + 0.06 + k * 0.12, -0.195, 0.2), (0.02, 0.01, 0.38), MT["drvo"])
    g.box(V(0, 0, 0.395), (duz - 0.06, 0.32, 0.02), MT["zemlja"])
    for k in range(int(duz * 10)):
        x = rnd.uniform(-duz / 2 + 0.08, duz / 2 - 0.08); y = rnd.uniform(-0.1, 0.1)
        g.sphere(V(x, y, 0.47), 0.08, M("ListZard", "#4F8B34", 0.8), seg=8)
        c = rnd.choice(boje)
        g.sphere(V(x + rnd.uniform(-0.04, 0.04), y - 0.05, 0.55), 0.04, M("Cv" + c[1:], c, 0.6), seg=8)
    return zavrsi(g, ime, bevel=0.01)

# =============== 12. STUPOVI I ŽICE ===============
def stup_mreze(ime="KO_StupMreze", h=7.0, krak=3.0):
    """stup kontaktne mreže uz prugu (stup na y = 0, krak prema -y, iznad pruge)"""
    g = Gradnja(ime, [MT["celik"]]); S_ = MT["celik"]
    for s in (1, -1):
        g.box(V(s * 0.12, 0, h / 2 + 0.001), (0.03, 0.2, h - 0.002), S_) # z-fight
    for k in range(int(h / 0.45)):
        z = 0.3 + k * 0.45
        g.rod(V(-0.12, 0, z), V(0.12, 0, z + 0.4), 0.012, S_)
    g.box(V(0, 0, 0.15), (0.5, 0.5, 0.3), MT["beton"])
    g.rod(V(0, 0, h - 0.6), V(0, -krak, h - 0.6), 0.035, S_)                     # vodoravni krak
    g.rod(V(0, 0, h - 0.1), V(0, -krak * 0.85, h - 0.6), 0.025, S_)              # kosnik
    g.rod(V(0, -krak + 0.3, h - 0.6), V(0, -krak + 0.3, h - 1.3), 0.015, S_)     # vješaljka
    for z in (h - 0.6, h - 0.1):
        g.cyl(V(0, -0.3, z), 0.05, 0.18, MT["izolator"], axis="y", seg=12)
    return zavrsi(g, ime, bevel=0.004)

def telegrafski_stup(ime="KO_TelegrafskiStup", h=6.5):
    g = Gradnja(ime, [MT["stup_d"]])
    g.cyl(V(0, 0, h / 2), 0.13, h, MT["stup_d"], r2=0.1, seg=10)
    for z, w in ((h - 0.3, 1.4), (h - 0.8, 1.0)):
        g.box(V(0, 0, z), (0.1, w, 0.1), MT["drvo_t"])
        for y in (-w / 2 + 0.1, -w / 6, w / 6, w / 2 - 0.1):
            g.cyl(V(0, y, z + 0.1), 0.035, 0.12, MT["izolator"], seg=10)
    return zavrsi(g, ime, bevel=0.005)

def zice(kol, tocke, provjes=0.35, r=0.008, ime="KO_Zica", n=10):
    """žice između uzastopnih točaka (svjetske koordinate) s provjesom; vraća objekt"""
    g = Gradnja(ime, [MT["zica"]])
    for a, b in zip(tocke, tocke[1:]):
        a, b = Vector(a), Vector(b)
        pts = [a + (b - a) * (i / n) - V(0, 0, provjes * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
        for p, q in zip(pts, pts[1:]): g.rod(p, q, r, MT["zica"], seg=5)
    return g.obj(None, kol, bevel=0)

# =============== 13. DRVENA OGRADA ===============
def ograda(ime="KO_Ograda", duz=2.5, h=1.0):
    g = Gradnja(ime, [MT["drvo"]])
    for x in (-duz / 2, duz / 2):
        g.box(V(x, 0, h / 2 + 0.05), (0.12, 0.12, h + 0.1), MT["drvo_t"])
        g.box(V(x, 0, h + 0.12), (0.14, 0.14, 0.04), MT["drvo_t"])
    for z in (h * 0.4, h * 0.85):
        g.box(V(0, -0.07, z), (duz + 0.116, 0.04, 0.12), MT["drvo"]) # z-fight
    g.rod(V(-duz / 2, -0.09, h * 0.4), V(duz / 2, -0.09, h * 0.85), 0.03, MT["drvo"])   # kosnik
    return zavrsi(g, ime, bevel=0.012)

# =============== 14. KOLOSIJEK ===============
def kolosijek(ime="KO_Kolosijek", duz=10.0):
    """pravi kolosijek (1435 mm) uzduž x, os pruge na y = 0, vrh tračnice na z = 0.75; peron (1.3) je 0.55 iznad tračnice, rub perona 1.65 od osi pruge"""
    g = Gradnja(ime, [MT["beton"]]); rnd = random.Random(5)
    tuc = M("Tucanik", "#A39A90", 0.95); tuc2 = M("Tucanik2", "#8C8379", 0.95)
    bm = g.bm; mi = g._mi(tuc)
    prof = [(-2.0, 0.0), (-1.45, 0.42), (1.45, 0.42), (2.0, 0.0)]
    v0 = [bm.verts.new((-duz / 2, y, z)) for y, z in prof]; v1 = [bm.verts.new((duz / 2, y, z)) for y, z in prof]
    for i in range(3): bm.faces.new((v0[i], v1[i], v1[i + 1], v0[i + 1])).material_index = mi
    for k in range(int(duz * 25)):
        x = rnd.uniform(-duz / 2, duz / 2); y = rnd.uniform(-1.4, 1.4)
        g.sphere(V(x, y, 0.42), rnd.uniform(0.04, 0.07), rnd.choice([tuc, tuc2]), seg=5, scale=(1, 1, 0.5))
    n = int(duz / 0.6)
    for k in range(n):
        g.box(V(-duz / 2 + 0.3 + k * 0.6, 0, 0.48), (0.26, 2.5, 0.16), MT["drvo_t"])
    for s in (1, -1):
        y = s * 0.7175
        g.box(V(0, y, 0.6), (duz, 0.15, 0.02), MT["celik"])
        g.box(V(0, y, 0.66), (duz, 0.02, 0.12), MT["celik"])
        g.box(V(0, y, 0.735), (duz, 0.07, 0.035), MT["krom"])
    return zavrsi(g, ime, bevel=0.004)

# =============== sve ===============
def izgradi_kit():
    peron(); peron("KO_Peron_Sredina", rub=False); nadstresnica(); zgrada(); sat(); svjetiljka(); klupa(); kolica(); koferi(); vozni_red(); kiosk()
    tunel(); zardinjera(); stup_mreze(); telegrafski_stup(); ograda(); kolosijek()
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "KO_Kit": lc.exclude = True

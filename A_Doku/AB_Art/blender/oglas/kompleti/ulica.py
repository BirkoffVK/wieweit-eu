# KOMPLET D - ulica, stanica autobusa i kafić (scene SC_01 i SC_03), proceduralno.
# Predmeti u stvarnim metrima; objekt u kitu ima skalu MJ (svijet likova). Kolekcije u "UL_Kit", koriste se kao instance.
# Orijentacija: lice predmeta gleda prema -y. Pročelje kuće na y = 0, kuća prema +y.
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti")
import importlib, vozila_lib, kolodvor as K
importlib.reload(vozila_lib); importlib.reload(K)
from vozila_lib import mat, lin, Gradnja

MJ = K.MJ
V = lambda x, y, z: Vector((x, y, z))
RX, RY, RZ = K.RX, K.RY, K.RZ
MT = K.MT
M = lambda name, hexcol, rough=0.7, **kw: mat("UL_" + name, hexcol, rough, **kw)

def staklo_prozirno():
    m = bpy.data.materials.get("UL_StakloProzirno")
    if m: return m
    m = bpy.data.materials.new("UL_StakloProzirno"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin("#BFE3EE"), 1); b.inputs["Roughness"].default_value = 0.05
    b.inputs["Alpha"].default_value = 0.28; b.inputs["Coat Weight"].default_value = 1.0
    if hasattr(m, "surface_render_method"): m.surface_render_method = "BLENDED"
    m.use_backface_culling = False
    return m

U = dict(
    asfalt=M("Asfalt", "#5E6168", 0.85), crta=M("Crta", "#F4F2EC", 0.6), rubnik=M("Rubnik", "#CFC8BC", 0.85),
    zelena_t=M("ZelenaTamna", "#2F5E45", 0.45, metal=0.4), plava=M("Plava", "#2F68B0", 0.5),
    terakota=M("Terakota", "#C8683F", 0.8), zemlja=MT["zemlja"], grm=[M("Grm1", "#5E9E35", 0.8), M("Grm2", "#4F8B34", 0.8), M("Grm3", "#6FAF3E", 0.8)],
    stol=M("StolPloca", "#E8D8B8", 0.6), mramor=M("Mramor", "#F1ECE2", 0.35), drvo=MT["drvo"], drvo_s=MT["drvo_s"],
    crno=MT["crno"], porculan=M("Porculan", "#FBFAF6", 0.25), kava=M("Kava", "#4A2C1A", 0.3),
    kamen_s=M("KamenSvijetli", "#D9D2C4", 0.85), krem=MT["okvir"],
)
U["zid_terasa"] = K.mat_cigle("ZidTerasa", "#D7CFC0", "#CBC2B1", "#B4AA97", w=0.6, h=0.3, fw=0.012, os_="xz")
U["staklo_p"] = staklo_prozirno()

# ---------- kit ----------
def kit():
    k = bpy.data.collections.get("UL_Kit")
    if k is None:
        k = bpy.data.collections.new("UL_Kit"); bpy.context.scene.collection.children.link(k)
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
    o = g.obj(None, k, bevel=bevel, segs=segs); o.name = ime; o.scale = (MJ, MJ, MJ)
    return o
def tekst(ime, body, vel, loc, rot, m, ext=0.01):
    t = K.tekst_obj(ime + "_Natpis", bpy.data.collections[ime], body, vel, tuple(c * MJ for c in loc), rot, m, ext=ext)
    t.scale = (MJ, MJ, MJ)
    return t

def ico(g, c, r, boje, rnd, sc=(1, 1, 1), trz=0.12, sub=1):
    res = bmesh.ops.create_icosphere(g.bm, subdivisions=sub, radius=r)
    for v in res["verts"]:
        p = Vector((v.co.x * sc[0], v.co.y * sc[1], v.co.z * sc[2]))
        p += Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * trz * r
        v.co = p + Vector(c)
    for f in {f for v in res["verts"] for f in v.link_faces}:
        f.material_index = g._mi(rnd.choice(boje)); f.smooth = False

# širine kuća (zid); krovni vijenac strši još 0.175 sa svake strane - susjedne kuće u nizu moraju biti
# razmaknute najmanje RAZMAK_KUCA, inače se vijenci i pročelja preklapaju u istoj ravnini (z-fighting, 18. 12. 2026)
SIRINE = {"UL_Kuca_Kafic": 11.0, "UL_Kuca_Roza": 9.0, "UL_Kuca_Krem": 8.0, "UL_Kuca_Zuta": 8.0, "UL_Kuca_Plava": 8.5}
RAZMAK_KUCA = 0.45

# =============== TENDA ===============
def tenda_dio(g, x0, x1, z, dub, c1, c2, traka=0.5, nag=math.radians(12)):   # 19. 12.: blaža i viša - rub iznad najvišeg lika (127)
    """prugasta tenda uz zid (y = 0) od x0 do x1, gornji rub na visini z, izlazi dub prema -y"""
    n = max(2, round((x1 - x0) / traka)); w = (x1 - x0) / n
    L = dub / math.cos(nag); zc = z - dub * math.tan(nag) / 2
    for i in range(n):
        m = c1 if i % 2 == 0 else c2
        xc = x0 + w * (i + 0.5)
        g.box(V(xc, -dub / 2, zc), (w, L, 0.04 + 0.004 * (i % 2)), m, rot=RX(nag))                  # pruge naizmjence 4 mm deblje (bez preklapanja)
        g.box(V(xc, -dub - 0.01 - 0.002 * (i % 2), z - dub * math.tan(nag) - 0.14), (w, 0.03, 0.26), m)        # volan
        g.cyl(V(xc, -dub - 0.01, z - dub * math.tan(nag) - 0.27), w / 2, 0.03, m, axis="y", seg=16)
    for s in (x0 + 0.05, x1 - 0.05):                                                                   # nosači
        g.rod(V(s, 0, z - 0.7), V(s, -dub + 0.05, z - dub * math.tan(nag) - 0.02), 0.02, MT["crno"], seg=6)

# =============== KUĆA (modularno pročelje s krovom) ===============
def kuca(ime, sir=9.0, dub=8.0, boja="#F3E3B5", prizemlje="izlog", tenda=None, n_kat=4, skure=True, cvijece=True,
         vrata_boja="#3E6B4E", rnd_seed=1, natpis=None):
    """prizemlje: 'izlog' (izlog + vrata), 'lucno' (lučni prozori + lučna vrata), 'kafic' (veliki prozori, vrata u sredini)"""
    rnd = random.Random(rnd_seed)
    zb = M("Zbuka_" + ime, boja, 0.85); vr = M("Vrata_" + ime, vrata_boja, 0.55)
    g = Gradnja(ime, [zb])
    H = 7.4
    g.box(V(0, dub / 2, H / 2 + 0.005), (sir, dub, H - 0.01), zb)                                   # dno 1,5 cm iznad dna sokla (zid i vrata su na 1 cm)
    g.box(V(0, dub / 2 - 0.02, 0.3), (sir + 0.06, dub + 0.06, 0.6), MT["kamen"])                      # sokl
    g.box(V(0, dub / 2, 3.55), (sir + 0.16, dub + 0.16, 0.18), MT["zbuka2"])                         # vijenac kata
    g.box(V(0, dub / 2, H - 0.1), (sir + 0.35, dub + 0.35, 0.28), MT["zbuka2"])                       # krovni vijenac
    for x in (-sir / 2 + 0.2, sir / 2 - 0.2):
        for k in range(9):                                                                             # kameni uglovi
            g.box(V(x + (0.06 if (k % 2) else 0) * (1 if x < 0 else -1), -0.03, 0.8 + k * 0.72),
                  (0.42 if k % 2 else 0.3, 0.08, 0.32), MT["zbuka2"])
    # --- prizemlje ---
    if prizemlje == "lucno":
        for x in (-sir / 2 + 1.9, sir / 2 - 1.9):
            K.lucni_prozor(g, (x, 0, 1.75), 1.0, 1.4, MT["okvir"], MT["staklo"])
            g.box(V(x, -0.2, 0.95), (1.2, 0.24, 0.2), MT["drvo_t"])
            for k in range(6):
                g.sphere(V(x - 0.5 + k * 0.2, -0.2, 1.1), 0.09, rnd.choice([M("Cv1", "#E0403A", 0.6), M("Cv2", "#F4C534", 0.6), U["grm"][0]]), seg=8)
        g.ploca(V(0, -0.01, 1.3075), 1.9, 2.585, 0.01, 0.06, MT["okvir"]); g.cyl(V(0, -0.01, 2.6), 0.95, 0.06, MT["okvir"], axis="y", seg=32)   # dno 1,5 cm iznad dna sokla (zid i vrata su na 1 cm)
        # vrata 4 mm ispred sokla, staklo i letvica još 6 mm ispred vrata - nijedno lice u istoj ravnini (z-fighting)
        g.ploca(V(0, -0.034, 1.255), 1.6, 2.49, 0.005, 0.04, vr); g.cyl(V(0, -0.04, 2.5), 0.8, 0.04, MT["staklo"], axis="y", seg=32)
        g.box(V(0, -0.056, 1.255), (0.03, 0.02, 2.486), MT["drvo_t"])
    else:
        dw = 1.5 if prizemlje == "kafic" else 1.1
        xd = 0.0 if prizemlje == "kafic" else sir / 2 - 1.5
        # vrata
        g.ploca(V(xd, -0.01, 1.3), dw + 0.2, 2.7, 0.01, 0.06, MT["okvir"])
        g.ploca(V(xd, -0.034, 1.255), dw, 2.49, 0.005, 0.04, vr)                                     # 4 mm ispred sokla (z-fighting)
        for s in ((-1, 1) if prizemlje == "kafic" else (0,)):
            xs = xd + s * dw / 4
            g.ploca(V(xs, -0.056, 1.55), dw / 2 - 0.2 if s else dw - 0.3, 1.3, 0.02, 0.02, MT["staklo"])
            g.cyl(V(xs - s * 0.25 if s else xd + 0.35, -0.086, 1.2), 0.025, 0.05, MT["mesing"], axis="y", seg=10)
        if prizemlje == "kafic":
            g.box(V(xd, -0.056, 1.255), (0.03, 0.02, 2.486), MT["drvo_t"])
            for s in (1, -1):                                                                          # zidne svjetiljke
                x = xd + s * 1.35
                g.box(V(x, -0.05, 2.55), (0.12, 0.1, 0.2), MT["crno"])
                g.cyl(V(x, -0.28, 2.45), 0.11, 0.28, MT["svjetlo"], seg=6)
                g.cyl(V(x, -0.28, 2.63), 0.15, 0.1, MT["crno"], r2=0.03, seg=6)
                g.rod(V(x, -0.05, 2.6), V(x, -0.28, 2.66), 0.015, MT["crno"])
        # izlozi
        if prizemlje == "kafic":
            izl = [(-sir / 2 + 1.4 + (sir / 2 - 2.6) / 2 * 0.0, sir / 2 - 2.0)]
            prozori = [(-(xd + 1.3 + (sir / 2 - 0.5)) / 2 - 0.0, sir / 2 - 0.5 - 1.3 - 0.4), ((xd + 1.3 + sir / 2 - 0.5) / 2, sir / 2 - 0.5 - 1.3 - 0.4)]
        else:
            prozori = [((-sir / 2 + 0.6 + xd - 0.9) / 2, (xd - 0.9) - (-sir / 2 + 0.6))]
        for xc, w in prozori:
            h = 2.0
            g.ploca(V(xc, -0.01, 1.85), w + 0.2, h + 0.2, 0.01, 0.06, MT["okvir"])
            g.ploca(V(xc, -0.03, 1.85), w, h, 0.005, 0.04, MT["staklo"])
            n = max(2, round(w / 0.9))
            for k in range(1, n):
                g.box(V(xc - w / 2 + k * w / n, -0.05, 1.85), (0.05, 0.02, h - 0.006), MT["okvir"])        # malo kraće od stakla (z-fighting)
            g.box(V(xc, -0.05, 2.45), (w - 0.006, 0.02, 0.05), MT["okvir"])
            g.box(V(xc, -0.12, 0.8), (w + 0.3, 0.2, 0.08), MT["okvir"])
            if prizemlje == "kafic":                                                                   # unutra: viseće svjetiljke
                for k in range(n):
                    x = xc - w / 2 + (k + 0.5) * w / n
                    g.sphere(V(x, 0.35, 2.35), 0.12, MT["svjetlo"], seg=10, scale=(1, 1, 0.6))
                    g.rod(V(x, 0.35, 2.4), V(x, 0.35, 2.9), 0.006, MT["crno"])
    # --- kat ---
    ws = [-sir / 2 + (sir / n_kat) * (i + 0.5) for i in range(n_kat)]
    for x in ws:
        g.ploca(V(x, -0.01, 5.3), 1.0, 1.45, 0.01, 0.06, MT["okvir"])
        g.ploca(V(x, -0.03, 5.3), 0.8, 1.25, 0.005, 0.04, MT["staklo"])
        g.box(V(x, -0.055, 5.3), (0.04, 0.02, 1.244), MT["okvir"]); g.box(V(x, -0.055, 5.5), (0.794, 0.02, 0.04), MT["okvir"])
        g.box(V(x, -0.08, 4.55), (1.15, 0.16, 0.06), MT["okvir"])
        if skure:
            for s in (1, -1):
                g.box(V(x + s * 0.72, -0.04, 5.295), (0.42, 0.04, 1.39), vr)                     # vrh 5 mm ispod kamenog ugla (z-fighting)
                for k in range(7):
                    g.box(V(x + s * 0.72, -0.065, 4.75 + k * 0.18), (0.38, 0.015, 0.05), vr)
        if cvijece:
            g.box(V(x, -0.2, 4.68), (0.95, 0.26, 0.22), MT["drvo_t"])
            for k in range(5):
                g.sphere(V(x - 0.36 + k * 0.18, -0.2, 4.85), 0.09, U["grm"][k % 3], seg=8)
                g.sphere(V(x - 0.36 + k * 0.18 + 0.03, -0.27, 4.93), 0.05, rnd.choice([M("Cv1", "#E0403A", 0.6), M("Cv2", "#F4C534", 0.6), M("Cv3", "#EE8FB5", 0.6)]), seg=8)
    # --- krov (četverostrešni, crijep) i dimnjaci ---
    bm = g.bm; pr = 0.35; rh = 2.4
    xa, xb, ya, yb = -sir / 2 - pr, sir / 2 + pr, -pr, dub + pr
    v = [bm.verts.new(p) for p in [(xa, ya, H), (xb, ya, H), (xb, yb, H), (xa, yb, H),
                                   (xa + dub / 2 + pr, dub / 2, H + rh), (xb - dub / 2 - pr, dub / 2, H + rh)]]
    mi = g._mi(MT["crijep"])
    for f in ((v[0], v[1], v[5], v[4]), (v[2], v[3], v[4], v[5]), (v[1], v[2], v[5]), (v[3], v[0], v[4]), (v[3], v[2], v[1], v[0])):
        bm.faces.new(f).material_index = mi
    for x in (-sir / 2 + 2.0, sir / 2 - 2.2):
        g.box(V(x, dub / 2 + 0.6, H + 2.0), (0.7, 0.7, 1.6), M("Dimnjak_" + ime, boja, 0.85))
        g.box(V(x, dub / 2 + 0.6, H + 2.85), (0.85, 0.85, 0.12), MT["zbuka2"])
    if tenda:
        if prizemlje == "kafic": tenda_dio(g, -sir / 2 + 0.3, sir / 2 - 0.3, 3.40, 1.7, M("TendaA", tenda[0], 0.75), M("TendaB", tenda[1], 0.75))
        else:
            for xc, w in prozori:
                tenda_dio(g, xc - w / 2 - 0.15, xc + w / 2 + 0.15, 3.40, 1.1, M("TendaA_" + ime, tenda[0], 0.75), M("TendaB_" + ime, tenda[1], 0.75))
    o = zavrsi(g, ime, bevel=0.012)
    if natpis:
        tekst(ime, natpis, 0.35, (0, -0.12, 3.05) if not tenda else (0, -0.06, 3.7), (math.pi / 2, 0, 0), MT["mesing"], ext=0.01)
    return o

# =============== CESTA ===============
def cesta(ime="UL_Cesta", duz=10.0, pol=3.5, plocnik=4.0):
    """odsječak ceste uzduž x: os ceste y = 0, kolnik ±pol, rubnici, pločnici do ±(pol + plocnik); vrh pločnika z = 0.15"""
    g = Gradnja(ime, [U["asfalt"]])
    g.box(V(0, 0, -0.05), (duz, 2 * pol, 0.1), U["asfalt"])
    for k in range(int(duz / 3)):                                                                     # isprekidana crta
        g.box(V(-duz / 2 + 1.0 + k * 3, 0, 0.002), (1.6, 0.14, 0.004), U["crta"])
    for s in (1, -1):
        g.box(V(0, s * (pol + 0.1), 0.0005), (duz, 0.2, 0.297), U["rubnik"])                      # dno 2 mm više, vrh 1 mm niže (križanja cesta)
        g.box(V(0, s * (pol + 0.2 + plocnik / 2), 0.0), (duz, plocnik, 0.3), MT["beton"])
        g.box(V(0, s * (pol + 0.2 + plocnik / 2), 0.15), (duz - 0.004, plocnik - 0.004, 0.01), MT["poplocenje"]) # z-fight
    return zavrsi(g, ime, bevel=0.01)

def prijelaz(ime="UL_Prijelaz", pol=3.5):
    g = Gradnja(ime, [U["crta"]])
    for k in range(7):
        g.box(V(0, -pol + 0.5 + k * (2 * pol - 1) / 6, 0.003), (3.0, 0.5, 0.006), U["crta"])
    return zavrsi(g, ime, bevel=0.0)

def plocnik(ime="UL_Plocnik", duz=10.0, sir=10.0):
    """ravna popločena ploha (trg) visine pločnika"""
    g = Gradnja(ime, [MT["beton"]])
    g.box(V(0, 0, 0.0), (duz, sir, 0.3), MT["beton"])
    g.box(V(0, 0, 0.15), (duz - 0.004, sir - 0.004, 0.01), MT["poplocenje"]) # z-fight
    return zavrsi(g, ime, bevel=0.0)

# =============== STANICA AUTOBUSA ===============
def stanica(ime="UL_Stanica", sir=3.6, dub=1.5, h=2.6):
    g = Gradnja(ime, [U["zelena_t"]]); Z = U["zelena_t"]; S = U["staklo_p"]
    for x in (-sir / 2, sir / 2):
        for y in (0.0, dub):
            g.box(V(x, y, h / 2), (0.08, 0.08, h), Z)
    for i in range(12):                                                                                # zaobljeni krov
        a0 = -0.35 + 0.7 * i / 12; a1 = a0 + 0.7 / 12; am = (a0 + a1) / 2; R = 2.2
        yc = dub / 2 + R * math.sin(am); zc = h - R + R * math.cos(am) + 0.1
        g.box(V(0, yc, zc), (sir + 0.2, R * 0.7 / 12 + 0.01, 0.03), S, rot=RX(am))
    for s in (1, -1):
        g.box(V(0, dub / 2 + s * 0.8, h + 0.05), (sir + 0.196, 0.06, 0.06), Z)
    g.box(V(0, dub / 2, h + 0.12), (sir + 0.196, 0.06, 0.06), Z) # z-fight
    g.box(V(0, dub, h / 2 + 0.15), (sir - 0.004, 0.02, h - 0.4), S)                                           # stražnje staklo
    g.box(V(0, dub, 0.25), (sir, 0.06, 0.06), Z); g.box(V(0, dub, h - 0.05), (sir, 0.06, 0.06), Z)
    g.box(V(sir / 2, dub / 2, h / 2 + 0.15), (0.02, dub, h - 0.4), S)                                  # bočno staklo
    g.box(V(sir / 2 - 0.02, dub / 2 + 0.1, 1.4), (0.04, 0.9, 1.3), M("Plakat", "#F3E6C8", 0.7))        # vozni red / plakat
    for k in range(8):
        g.box(V(sir / 2 - 0.045, dub / 2 - 0.2 + k * 0.08, 1.75 - k * 0.11), (0.005, 0.6, 0.02), MT["crno"]) if False else None
    for k in range(8):
        g.box(V(sir / 2 - 0.045, dub / 2 + 0.1, 1.85 - k * 0.12), (0.005, 0.7, 0.025), MT["crno"])
    for x in (-1.0, 1.0):                                                                              # klupa
        g.box(V(x * 0.9, dub - 0.3, 0.22), (0.06, 0.06, 0.44), Z)
    for k in range(3):
        g.box(V(0, dub - 0.45 + k * 0.13, 0.47), (2.2, 0.11, 0.04), MT["drvo"])
    for k in range(2):
        g.box(V(0, dub - 0.08, 0.65 + k * 0.15), (2.2, 0.04, 0.1), MT["drvo"])
    # znak stanice na stupu
    xs = -sir / 2 - 0.6
    g.cyl(V(xs, 0.2, 1.4), 0.04, 2.8, MT["celik"], seg=10)
    g.box(V(xs, 0.2, 2.65), (0.55, 0.05, 0.55), U["plava"])
    g.box(V(xs, 0.17, 2.65), (0.45, 0.01, 0.45), U["crta"])
    o = zavrsi(g, ime, bevel=0.008)
    t = tekst(ime, "BUS", 0.2, (xs, 0.155, 2.62), (math.pi / 2, 0, 0), U["plava"], ext=0.005)
    return o

def stalak_bicikl(ime="UL_StalakBicikl", n=3):
    g = Gradnja(ime, [MT["celik"]])
    for i in range(n):
        x = (i - (n - 1) / 2) * 0.8
        pts = [V(x, -0.3, 0)] + [V(x, -0.3 + 0.3 - 0.3 * math.cos(math.pi * k / 10), 0.6 + 0.3 * math.sin(math.pi * k / 10)) for k in range(11)] + [V(x, 0.3, 0)]
        pts = [V(x, -0.3, 0), V(x, -0.3, 0.6)] + [V(x, -0.3 * math.cos(math.pi * k / 10), 0.6 + 0.3 * math.sin(math.pi * k / 10)) for k in range(11)] + [V(x, 0.3, 0)]
        for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.03, MT["celik"], seg=8)
    return zavrsi(g, ime, bevel=0.0)

def okvir_stabla(ime="UL_OkvirStabla", a=1.3):
    g = Gradnja(ime, [U["kamen_s"]])
    for s in (1, -1):
        g.box(V(0, s * a / 2, 0.1), (a + 0.2, 0.2, 0.2), U["kamen_s"])
        g.box(V(s * a / 2, 0, 0.1), (0.2, a + 0.2, 0.2), U["kamen_s"])
    g.box(V(0, 0, 0.06), (a, a, 0.1), U["zemlja"])
    return zavrsi(g, ime, bevel=0.015)

# =============== KAFIĆ ===============
def stolica(ime="UL_Stolica"):
    g = Gradnja(ime, [MT["crno"]]); C_ = MT["crno"]
    for x in (-0.19, 0.19):
        for y in (-0.19, 0.19):
            top = 0.45 if y < 0 else 0.92
            g.rod(V(x, y, 0), V(x, y, top), 0.017, C_, seg=8)
    for y in (-0.19, 0.19):
        g.rod(V(-0.19, y, 0.43), V(0.19, y, 0.43), 0.012, C_, seg=6)
    for x in (-0.19, 0.19):
        g.rod(V(x, -0.19, 0.43), V(x, 0.19, 0.43), 0.012, C_, seg=6)
        g.rod(V(x, -0.19, 0.15), V(x, 0.19, 0.15), 0.01, C_, seg=6)
    for k in range(4):
        g.box(V(0, -0.17 + k * 0.11, 0.465), (0.44, 0.095, 0.025), MT["drvo"])
    for k in range(2):
        g.box(V(0, 0.2, 0.68 + k * 0.14), (0.42, 0.025, 0.1), MT["drvo"])
    return zavrsi(g, ime, bevel=0.005)

def stol_okrugli(ime="UL_StolOkrugli", r=0.38, ploca=None):
    g = Gradnja(ime, [MT["crno"]])
    g.cyl(V(0, 0, 0.74), r, 0.04, ploca or U["stol"], seg=32)
    g.cyl(V(0, 0, 0.37), 0.03, 0.72, MT["crno"], seg=12)
    g.cyl(V(0, 0, 0.02), 0.22, 0.04, MT["crno"], seg=24, r2=0.18)
    return zavrsi(g, ime, bevel=0.006)

def stol_cetvrtasti(ime="UL_StolCetvrtasti", a=0.7):
    g = Gradnja(ime, [MT["crno"]])
    g.box(V(0, 0, 0.74), (a, a, 0.04), U["stol"])
    g.cyl(V(0, 0, 0.37), 0.03, 0.72, MT["crno"], seg=12)
    for k in range(2):
        g.box(V(0, 0, 0.02), (0.5, 0.06, 0.03), MT["crno"], rot=RZ(math.pi / 2 * k))
    return zavrsi(g, ime, bevel=0.006)

def salica(ime="UL_Salica"):
    """šalica na tanjuriću; UL_Salica = oba dijela, UL_SalicaBez = samo šalica (ruka je diže), UL_Tanjuric = tanjurić"""
    gt = Gradnja("UL_Tanjuric", [U["porculan"]])
    gt.cyl(V(0, 0, 0.006), 0.075, 0.012, U["porculan"], seg=24, r2=0.06)
    t = zavrsi(gt, "UL_Tanjuric", bevel=0.0)
    g = Gradnja("UL_SalicaBez", [U["porculan"]])
    g.lathe(V(0, 0, 0.0135), [(0.03, 0.0), (0.045, 0.01), (0.05, 0.06), (0.046, 0.06), (0.042, 0.015), (0.0, 0.015)], U["porculan"], seg=24)   # 1,5 mm iznad tanjurića (z-fighting)
    g.cyl(V(0, 0, 0.0665), 0.044, 0.004, U["kava"], seg=24)
    g.torus(V(0.055, 0, 0.0435), 0.016, 0.005, U["porculan"], axis="y", seg=16, rseg=6)
    c = zavrsi(g, "UL_SalicaBez", bevel=0.0)
    k = predmet(ime)
    for src in (t, c):
        o = bpy.data.objects.new(ime + src.name[2:], src.data); o.scale = src.scale; k.objects.link(o)
    return c

def vazica(ime="UL_Vazica"):
    g = Gradnja(ime, [U["porculan"]]); rnd = random.Random(4)
    g.lathe(V(0, 0, 0), [(0.03, 0), (0.045, 0.05), (0.03, 0.12), (0.022, 0.14), (0.0, 0.14)], U["porculan"], seg=16)
    for k in range(5):
        a = k * 1.256
        p = V(math.cos(a) * 0.04, math.sin(a) * 0.04, 0.2 + rnd.uniform(0, 0.04))
        g.rod(V(0, 0, 0.12), p, 0.003, MT["stup_d"] if False else M("Stabljika", "#4E9233", 0.7), seg=4)
        g.sphere(p, 0.025, rnd.choice([M("Cv1", "#E0403A", 0.6), M("Cv3", "#EE8FB5", 0.6), M("CvB", "#FAF7EE", 0.6)]), seg=8)
    return zavrsi(g, ime, bevel=0.0)

def tegla_grm(ime="UL_TeglaGrm", h=0.55, r=0.38, seed=2):
    g = Gradnja(ime, [U["terakota"]]); rnd = random.Random(seed)
    g.lathe(V(0, 0, 0), [(0.2, 0.0), (0.27, h * 0.9), (0.29, h * 0.92), (0.29, h), (0.25, h), (0.0, h * 0.95)], U["terakota"], seg=12, smooth=False)
    ico(g, V(0, 0, h + r * 0.85), r, U["grm"], rnd, trz=0.08)
    return zavrsi(g, ime, bevel=0.004)

def terasa(ime="UL_Terasa", sir=13.0, dub=6.0, vis=0.45, zid=0.55, stube=2.4):
    """podignuta terasa ispred kafića: stražnji rub na y = 0, prednji na y = -dub; stube u sredini sprijeda"""
    g = Gradnja(ime, [U["zid_terasa"]])
    g.box(V(0, -dub / 2, vis / 2 + 0.001), (sir, dub, vis - 0.002), U["zid_terasa"])                 # dno 2 mm iznad tla (z-fight s kućom)
    g.box(V(0, -dub / 2, vis + 0.003), (sir - 0.1, dub - 0.1, 0.014), MT["poplocenje"])            # dno 4 mm u zidu - namještaj na vis ne u ravnini
    zt = U["kamen_s"]
    for s in (1, -1):                                                                                  # bočni zidići
        g.box(V(s * (sir / 2 - 0.15), -dub / 2 - 0.1, vis + zid / 2 - 0.0015), (0.3, dub - 0.2, zid + 0.003), U["zid_terasa"])   # dno utonulo 3 mm (z-fight)
        g.box(V(s * (sir / 2 - 0.15), -dub / 2 - 0.1, vis + zid + 0.04), (0.4, dub - 0.1, 0.08), zt)
        w = (sir - stube) / 2                                                                          # prednji zidić lijevo/desno
        xc = s * (stube / 2 + w / 2)
        g.box(V(xc, -dub + 0.15, vis + zid / 2 - 0.0015), (w, 0.3, zid + 0.003), U["zid_terasa"])
        g.box(V(xc, -dub + 0.15, vis + zid + 0.04), (w + 0.1, 0.4, 0.08), zt)
        g.box(V(s * (stube / 2 + 0.2), -dub + 0.15, vis + zid / 2 + 0.1 - 0.0025), (0.404, 0.45, zid + 0.205), zt)  # stupići uz stube (z-fight)
    # stube
    g.box(V(0, -dub - 0.16, vis * 2 / 3 / 2), (stube, 0.32, vis * 2 / 3), zt)
    g.box(V(0, -dub - 0.48, vis / 3 / 2), (stube, 0.32, vis / 3), zt)
    return zavrsi(g, ime, bevel=0.012)

def stupic(ime="UL_Stupic"):
    g = Gradnja(ime, [MT["crno"]])
    g.lathe(V(0, 0, 0), [(0.11, 0), (0.11, 0.06), (0.075, 0.1), (0.065, 0.7), (0.08, 0.74), (0.0, 0.74)], MT["crno"], seg=16)
    g.sphere(V(0, 0, 0.8), 0.085, MT["crno"], seg=16)
    for s in (1, -1):
        g.torus(V(s * 0.08, 0, 0.64), 0.025, 0.008, MT["crno"], axis="y", seg=12, rseg=6)
    return zavrsi(g, ime, bevel=0.0)

def lanac(kol, tocke, provjes=0.18, ime="UL_Lanac"):
    """lanac između stupića (točke u svjetskim koordinatama, na visini kuke)"""
    g = Gradnja(ime, [MT["crno"]])
    for a, b in zip(tocke, tocke[1:]):
        a, b = Vector(a), Vector(b); n = 12
        pts = [a + (b - a) * (i / n) - V(0, 0, provjes * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
        for p, q in zip(pts, pts[1:]): g.rod(p, q, 0.012 * MJ, MT["crno"], seg=6)
    return g.obj(None, kol, bevel=0)

# =============== sve ===============
def izgradi_kit():
    kuca("UL_Kuca_Kafic", sir=11.0, boja="#F3E3B5", prizemlje="kafic", tenda=("#E0533F", "#F6EBD2"), n_kat=4, rnd_seed=1)
    kuca("UL_Kuca_Roza", sir=9.0, boja="#EFA898", prizemlje="lucno", n_kat=4, skure=False, cvijece=False, rnd_seed=2)
    kuca("UL_Kuca_Krem", sir=8.0, boja="#F2EEDF", prizemlje="izlog", tenda=("#3E8A5A", "#F2EEDF"), n_kat=3, rnd_seed=3)
    kuca("UL_Kuca_Zuta", sir=8.0, boja="#F4D46A", prizemlje="izlog", tenda=("#3F7FC8", "#F7F3EA"), n_kat=3, skure=False,
         cvijece=False, vrata_boja="#3F6FA8", rnd_seed=4)
    kuca("UL_Kuca_Plava", sir=8.5, boja="#B9D3E6", prizemlje="lucno", n_kat=3, rnd_seed=5)
    cesta(); prijelaz(); plocnik(); stanica(); stalak_bicikl(); okvir_stabla()
    stolica(); stol_okrugli(); stol_okrugli("UL_StolOkrugliMramor", 0.4, U["mramor"]); stol_cetvrtasti(); salica(); vazica()
    tegla_grm(); terasa(); stupic()
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "UL_Kit": lc.exclude = True

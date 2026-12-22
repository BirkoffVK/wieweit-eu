# FP022 TV komoda s televizorom (DB_Kit DB_TVKomoda, EP28). JEDINA skripta koja gradi FP022_TVKomoda.blend.
# v1 (21. 12. 2026.): iz dnevni.tv_komoda(), dorađeno: bijelo tijelo sa zaobljenim bridovima, hrastova ploča,
# vrata od okomitih letvica (rebrasta), mjedene ručke, kose noge s kapicama; tanki TV s rubom, stražnjim kućištem,
# postoljem i zaslonom (zaseban materijal FP022_Ekran, crno staklo); keramička tegla sa sukulentom, knjige i svijeća.
# Mjere iste kao kit: leđa y 0,2, lice -y, vrh komode 0,55, zaslon 1,19 x 0,66 središte (0, ~0, 0,93) - kontakt Ekran.
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
RX = lambda a: Matrix.Rotation(a, 4, "X")
RY = lambda a: Matrix.Rotation(a, 4, "Y")
RZ = lambda a: Matrix.Rotation(a, 4, "Z")
def zaobljeno(g, c, size, m, r, seg=5, rot=None):
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    if rot is None: g.box(c, size, m)
    else: g.box(c, size, m, rot=rot)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = True

MB = L.postavi(L.mat("FP022_Bijela", "#F3EFE6", 0.45), Coat_Weight=0.2)
MH = L.drvo(L.postavi(L.mat("FP022_Hrast", "#C99A66", 0.5), Coat_Weight=0.1), os="X")
MHZ = L.drvo(L.postavi(L.mat("FP022_HrastLetve", "#C99A66", 0.5), Coat_Weight=0.1), os="Z")
MDN = L.drvo(L.mat("FP022_Noge", "#7A4F2E", 0.5), os="Z")
MM = L.mat("FP022_Mesing", "#C9A24A", 0.3, metal=0.9)
MC = L.postavi(L.mat("FP022_Crna", "#1E2024", 0.35, metal=0.3), Coat_Weight=0.4)
MS = L.mat("FP022_Srebro", "#8C9096", 0.3, metal=0.9)
ME = L.postavi(L.mat_rgb("FP022_Ekran", (0.008, 0.01, 0.014), 0.08), Coat_Weight=1.0, Coat_Roughness=0.03)
MT = L.postavi(L.mat("FP022_Tegla", "#E8DCCB", 0.35), Coat_Weight=0.6)
MZ = L.mat("FP022_Zemlja", "#4A3424", 0.95)
ML1 = L.postavi(L.mat("FP022_List", "#6E9F7A", 0.5), Subsurface_Weight=0.1)
ML2 = L.mat("FP022_ListVrh", "#A9C7A0", 0.5)
MK = [L.mat("FP022_Knjiga%d" % i, c, 0.7) for i, c in enumerate(("#2E5E8C", "#C0392B", "#E8B04A"))]
MP = L.mat("FP022_Stranice", "#F2EBDD", 0.8)
MSV = L.mat("FP022_Svijeca", "#F7F1E6", 0.6)

g = Gradnja("FP022_TVKomoda", [MB])
# tijelo komode, ploča, noge
zaobljeno(g, V(0, 0, 0.3), (1.6, 0.42, 0.44), MB, 0.012, seg=3)
zaobljeno(g, V(0, -0.005, 0.535), (1.64, 0.44, 0.03), MH, 0.008, seg=3)
for sx in (1, -1):
    for sy in (1, -1):
        bot = V(sx * 0.74, sy * 0.17, 0.0); top = V(sx * 0.70, sy * 0.15, 0.085); d = top - bot
        rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        g.lathe(bot, [(0, 0), (0.014, 0), (0.014, 0.018), (0.02, d.length), (0, d.length)], MDN, seg=16, rot=rot)
        g.lathe(bot, [(0, -0.001), (0.0155, -0.001), (0.0155, 0.017), (0, 0.017)], MM, seg=16, rot=rot)
# dvoja vrata od okomitih letvica (polucilindri) s mjedenom ručkom
for s in (1, -1):
    g.box(V(s * 0.4, -0.2105, 0.3), (0.76, 0.003, 0.38), MHZ)
    n = 30
    for k in range(n):
        x = s * 0.4 - 0.37 + (k + 0.5) * 0.74 / n
        g.cyl(V(x, -0.212, 0.3), 0.0115, 0.37, MHZ, seg=10)
    g.cyl(V(s * 0.06, -0.232, 0.3), 0.007, 0.14, MM, seg=12)
    for dz in (0.06, -0.06): g.rod(V(s * 0.06, -0.232, 0.3 + dz), V(s * 0.06, -0.222, 0.3 + dz), 0.005, MM, seg=8)
# televizor: postolje, kućište, rub, zaslon
zaobljeno(g, V(0, 0.0, 0.557), (0.36, 0.2, 0.014), MS, 0.006, seg=3)
g.box(V(0, 0.03, 0.62), (0.05, 0.03, 0.13), MS)
zaobljeno(g, V(0, 0.07, 0.93), (1.0, 0.05, 0.5), MC, 0.02, seg=3)                 # stražnje kućište (deblje)
zaobljeno(g, V(0, 0.03, 0.93), (1.25, 0.05, 0.72), MC, 0.008, seg=3)              # okvir
g.box(V(0, 0.002, 0.93), (1.19, 0.008, 0.66), ME)                                 # zaslon (prednja ploha y -0.002)
g.box(V(0, 0.0045, 0.585), (0.06, 0.002, 0.012), MS)                              # natpis/traka dolje na okviru
# tegla sa sukulentom (desno), knjige i svijeća (lijevo)
px = 0.71
g.lathe(V(px, -0.08, 0.55), [(0, 0), (0.045, 0), (0.06, 0.02), (0.066, 0.08), (0.07, 0.11), (0.062, 0.112), (0.058, 0.1), (0, 0.1)], MT, seg=28)
g.cyl(V(px, -0.08, 0.645), 0.057, 0.01, MZ, seg=24)
for k in range(14):
    a = k * 2.4; rr = 0.012 + 0.0035 * k; t = 1.0 - k / 14
    tilt = math.radians(25 + 45 * (k / 14))
    R = RZ(a) @ RX(-tilt)
    c = V(px, -0.08, 0.655) + RZ(a).to_3x3() @ V(0, -rr, 0.01 + 0.02 * t)
    g.sphere(c, 0.03 - 0.008 * t, ML1 if k > 3 else ML2, seg=10, scale=(0.55, 1.6, 0.35), rot=R)
for i, (dz, w, d, rz) in enumerate(((0.0, 0.26, 0.19, 0.05), (0.032, 0.24, 0.17, -0.08), (0.062, 0.21, 0.15, 0.12))):
    c = V(-0.66, -0.06, 0.55 + dz + 0.015)
    g.box(c, (w, d, 0.03), MK[i], rot=RZ(rz))
    g.box(c + RZ(rz).to_3x3() @ V(0.004, -0.004, 0), (w - 0.006, d - 0.004, 0.024), MP, rot=RZ(rz))
g.cyl(V(-0.66, -0.06, 0.677 + 0.04), 0.035, 0.08, MSV, seg=20)
g.cyl(V(-0.66, -0.06, 0.765), 0.0015, 0.012, MC, seg=6)
o = g.obj(None, None, bevel=0.003, segs=2)
L.zapisi("FP022", [o], opis="v1: komoda s rebrastim vratima, tanki TV sa zaslonom FP022_Ekran, sukulent, knjige, svijeća")

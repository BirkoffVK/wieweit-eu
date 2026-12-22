# FP023 Stolić u dnevnom boravku (DB_Kit DB_Stolic u EP28; FP008 je manji stolić za EP20). JEDINA skripta za FP023.
# v1 (21. 12. 2026.): iz dnevni.stolic(), dorađeno: orahova ploča zaobljenih kutova s kosim rubom, okvir ispod ploče,
# kose tokarene noge, donja polica od letvica s knjigama (korice + stranice), drvena zdjela s jabukom, narančom i
# limunom, časopis i šalica na podmetaču. Mjere iste: ploča 1,1 x 0,6, vrh na 0,445; mjesto za daljinski
# (x 0,0, y -0,12) ostaje prazno. Ishodište na podu u sredini, mjere u metrima kita.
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

MO = L.drvo(L.postavi(L.mat("FP023_Orah", "#8A5A35", 0.45), Coat_Weight=0.25), os="X")
MOZ = L.drvo(L.mat("FP023_OrahNoge", "#7A4E2D", 0.5), os="Z")
MS = L.drvo(L.mat("FP023_Letve", "#B98A5A", 0.55), os="X")
MZ = L.drvo(L.postavi(L.mat("FP023_Zdjela", "#9C6B3F", 0.4), Coat_Weight=0.4), os="Z")
MJA = L.postavi(L.mat("FP023_Jabuka", "#C8312B", 0.35), Coat_Weight=0.5)
MNA = L.mat("FP023_Naranca", "#F08A24", 0.55)
MLI = L.mat("FP023_Limun", "#F2D43D", 0.5)
MPE = L.mat("FP023_Peteljka", "#5A4028", 0.7)
MLS = L.mat("FP023_List", "#4E9A45", 0.5)
MK = [L.mat("FP023_Knjiga%d" % i, c, 0.7) for i, c in enumerate(("#2E86C1", "#ECE3D0", "#C0392B", "#27AE60"))]
MP = L.mat("FP023_Stranice", "#F2EBDD", 0.8)
MC1 = L.mat("FP023_Casopis", "#E58F6E", 0.4); MC2 = L.mat("FP023_Casopis2", "#7FB3D5", 0.4)
MSA = L.postavi(L.mat("FP023_Salica", "#F5F2EA", 0.25), Coat_Weight=0.8)
MKV = L.mat("FP023_Kava", "#3B2416", 0.2)
MPO = L.mat("FP023_Pluto", "#C49A6C", 0.85)

g = Gradnja("FP023_Stolic", [MO])
# ploča: zaobljeni kutovi, debljina 0,045, vrh 0,445; okvir ispod
g.ploca(V(0, 0, 0.4225), 1.1, 0.6, 0.09, 0.045, MO, rot=RX(math.radians(90)), seg=10)
for s in (1, -1):
    g.box(V(0, s * 0.235, 0.375), (0.86, 0.025, 0.05), MO)
    g.box(V(s * 0.455, 0, 0.375), (0.025, 0.445, 0.05), MO)
# kose tokarene noge
for sx in (1, -1):
    for sy in (1, -1):
        top = V(sx * 0.44, sy * 0.22, 0.4); bot = V(sx * 0.48, sy * 0.255, 0.0); d = top - bot
        rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        g.lathe(bot, [(0, 0), (0.014, 0), (0.016, 0.02), (0.026, d.length - 0.02), (0.03, d.length), (0, d.length)], MOZ, seg=18, rot=rot)
# donja polica od letvica (21. 12.: produljena x 1,04 i proširena y 1,10 - letvice i nosači dosežu kose noge)
for k in range(7):
    y = (-0.195 + k * 0.065) * 1.1
    zaobljeno(g, V(0, y, 0.14), (0.93, 0.055, 0.02), MS, 0.006, seg=2)
for s in (1, -1): g.box(V(s * 0.445, 0, 0.12), (0.03, 0.51, 0.02), MOZ)
# knjige na polici (korice + stranice)
for i, (dz, w, d, rz, m) in enumerate(((0.0, 0.3, 0.22, 0.04, MK[0]), (0.032, 0.27, 0.2, -0.07, MK[1]), (0.062, 0.25, 0.18, 0.1, MK[2]))):
    c = V(-0.24, 0.0, 0.15 + 0.015 + dz)
    g.box(c, (w, d, 0.03), m, rot=RZ(rz))
    g.box(c + RZ(rz).to_3x3() @ V(0.004, -0.004, 0), (w - 0.006, d - 0.004, 0.024), MP, rot=RZ(rz))
g.box(V(0.25, 0.02, 0.15 + 0.02), (0.28, 0.2, 0.04), MK[3], rot=RZ(-0.05))
g.box(V(0.254, 0.016, 0.17), (0.274, 0.196, 0.034), MP, rot=RZ(-0.05))
# drvena zdjela s voćem
zx, zy = 0.3, 0.06
g.lathe(V(zx, zy, 0.445), [(0, 0.0), (0.06, 0.0), (0.06, 0.012), (0.11, 0.045), (0.13, 0.075), (0.122, 0.078), (0.1, 0.05), (0.05, 0.02), (0, 0.02)], MZ, seg=36)
g.sphere(V(zx - 0.035, zy + 0.02, 0.505), 0.045, MJA, seg=16, scale=(1, 1, 0.9))
g.cyl(V(zx - 0.035, zy + 0.02, 0.555), 0.004, 0.025, MPE, seg=6)
g.sphere(V(zx - 0.02, zy + 0.03, 0.566), 0.013, MLS, seg=8, scale=(1.6, 0.6, 0.25), rot=RY(0.4))
g.sphere(V(zx + 0.045, zy - 0.015, 0.5), 0.046, MNA, seg=16)
g.sphere(V(zx + 0.01, zy - 0.05, 0.49), 0.032, MLI, seg=14, scale=(1.35, 1, 1), rot=RZ(0.5))
# časopis i šalica na podmetaču (lijevo), mjesto za daljinski u sredini sprijeda ostaje prazno
g.box(V(-0.3, 0.07, 0.4485), (0.26, 0.2, 0.007), MC1, rot=RZ(0.12))
g.box(V(-0.29, 0.065, 0.4545), (0.24, 0.18, 0.005), MC2, rot=RZ(-0.05))
g.cyl(V(-0.36, -0.16, 0.449), 0.05, 0.008, MPO, seg=24)
g.lathe(V(-0.36, -0.16, 0.453), [(0, 0), (0.032, 0), (0.038, 0.02), (0.04, 0.085), (0.036, 0.086), (0.034, 0.07), (0, 0.07)], MSA, seg=28)
g.cyl(V(-0.36, -0.16, 0.53), 0.034, 0.004, MKV, seg=24)
g.torus(V(-0.36 + 0.05, -0.16, 0.5), 0.022, 0.006, MSA, axis="y", seg=16, rseg=8)
o = g.obj(None, None, bevel=0.004, segs=2)
L.zapisi("FP023", [o], opis="v1: orahov stolić s policom od letvica, knjigama, zdjelom s voćem, časopisom i šalicom")

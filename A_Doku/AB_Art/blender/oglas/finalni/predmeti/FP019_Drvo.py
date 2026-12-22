# FP019 Drvo s granom nad cestom (EP27). JEDINA skripta koja gradi FP019_Drvo.blend.
# v1 (21. 12. 2026.): iz ep27 (EP27_Deblo, _Krosnja, _Grana, _Lisce_0..2), dorađeno: deblo blago zakrivljeno, s
# korijenjem i korom, rašlje u krošnju; krošnja od 8 glatkih nakupina u dvije zelene; grana izrasta iz debla (dio
# unutar krošnje), sužava se, dvije grančice sa svojim lišćem; nakupine lišća na grani (Lisce_0..2) od više oblina.
# Svaki dio u svom koordinatnom sustavu kao u filmu: deblo ishodište dolje u sredini; krošnja ishodište u sredini
# (1,4 m iznad vrha debla 3,0); grana ishodište na korijenu, os +y prema vrhu (duljina 4,198), lišće na (0, t·L, 0,12).
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))

def kora(ime, os_):
    return L.drvo(L.mat(ime, "#7A5236", 0.8), os=os_, tamnije=0.62, gustoca=22.0, bump=0.05)
MK, MKG = kora("FP019_Kora", "Z"), kora("FP019_KoraGrana", "Y")
ML = L.tkanina(L.postavi(L.mat_rgb("FP019_Lisce", (0.32, 0.62, 0.25), 0.7), Sheen_Weight=0.3), jakost=0.25, mjerilo=25.0)
MT = L.tkanina(L.postavi(L.mat_rgb("FP019_LisceTamno", (0.2, 0.47, 0.17), 0.7), Sheen_Weight=0.3), jakost=0.25, mjerilo=25.0)

def cijev(bm, P, R, mi, seg=16, kvrge=None):
    """cijev po točkama P s polumjerima R (zatvorena na krajevima); kvrge(i, a) -> faktor polumjera"""
    prsten = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        u = t.cross(Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))).normalized(); w = t.cross(u)
        prsten.append([bm.verts.new(p + (u * math.cos(2 * math.pi * k / seg) + w * math.sin(2 * math.pi * k / seg))
                                    * R[i] * (kvrge(i, 2 * math.pi * k / seg) if kvrge else 1.0)) for k in range(seg)])
    for i in range(len(P) - 1):
        for k in range(seg):
            f = bm.faces.new((prsten[i][k], prsten[i][(k + 1) % seg], prsten[i + 1][(k + 1) % seg], prsten[i + 1][k])); f.material_index = mi; f.smooth = True
    for r_, obr in ((prsten[0], True), (prsten[-1], False)):
        f = bm.faces.new(list(reversed(r_)) if obr else r_); f.material_index = mi
def nakupine(bm, lista, rnd, sub=3):
    """glatke obline lišća: (središte, polumjer, mjerilo, materijal)"""
    for c, r, sk, mi in lista:
        vs = bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)["verts"]; fa, fb = rnd.uniform(0, 6), rnd.uniform(0, 6)
        for v in vs:
            n = v.co.normalized(); f = 1 + 0.06 * math.sin(5 * n.x + fa) * math.sin(4 * n.y + fb) + 0.04 * math.sin(7 * n.z + fa)
            v.co = Vector((v.co.x * f * sk[0], v.co.y * f * sk[1], v.co.z * f * sk[2])) + c
        for f in {f for v in vs for f in v.link_faces}: f.material_index = mi; f.smooth = True
def mreza(ime, mats, gradi):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); gradi(bm); bm.normal_update(); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    return L.objekt(ime, me)

def deblo(bm):                                                            # deblo, korijenje, rašlje (u krošnju)
    P, R = [], []
    for i in range(25):
        z = 3.4 * i / 24; P.append(V(0.05 * math.sin(z * 1.2), 0.035 * math.sin(z * 0.8 + 1.0), z))
        R.append(0.135 - 0.04 * z / 3.4 + 0.13 * math.exp(-z / 0.18))
    cijev(bm, P, R, 0, seg=20, kvrge=lambda i, a: 1 + 0.35 * math.exp(-P[i].z / 0.22) * max(0.0, math.cos(5 * a)) + 0.03 * math.sin(3 * a + i))
    for kraj, r0 in ((V(0.55, 0.15, 3.7), 0.08), (V(-0.45, -0.1, 3.8), 0.075), (V(0.05, 0.5, 3.75), 0.06)):
        p0 = V(0.04, 0.02, 2.65); cijev(bm, [p0.lerp(kraj, j / 6) for j in range(7)], [r0 * (1 - 0.5 * j / 6) for j in range(7)], 0, seg=12)
DEBLO = mreza("FP019_Deblo", [MK], deblo)
rnd = random.Random(19)
KR = [(V(0, 0, 0.15), 1.0, (1, 1, 0.85), 0), (V(0.75, 0.2, -0.1), 0.75, (1, 1, 0.85), 1), (V(-0.7, 0.3, 0.0), 0.8, (1, 1, 0.85), 0),
      (V(0.1, -0.75, -0.1), 0.75, (1, 1, 0.85), 1), (V(0.2, 0.7, 0.2), 0.8, (1, 1, 0.85), 1), (V(-0.3, -0.4, 0.55), 0.7, (1, 1, 0.85), 0),
      (V(0.4, 0.1, 0.65), 0.65, (1, 1, 0.85), 1), (V(-0.2, 0.0, -0.5), 0.7, (1, 1, 0.8), 0)]
KROSNJA = mreza("FP019_Krosnja", [ML, MT], lambda bm: nakupine(bm, KR, rnd))
KROSNJA.location = (0, 0, 4.1)

d = V(-0.3, -4.1, -0.85); LG = d.length; qi = Vector((0, 1, 0)).rotation_difference(d.normalized()).inverted()
def grana(bm):
    B = qi @ V(0, 0.4, -0.2)                                              # os debla na 3,0 m (grana izrasta iz debla)
    P = [B.lerp(V(0, 0, 0), j / 5) for j in range(5)] + [V(0, LG * j / 20, 0) for j in range(21)]
    R = [0.11 - 0.035 * j / 5 for j in range(5)] + [0.075 - 0.045 * j / 20 for j in range(21)]
    cijev(bm, P, R, 0, seg=14, kvrge=lambda i, a: 1 + 0.04 * math.sin(3 * a + i * 0.7))
    for t, vrh, r in ((0.47, V(0.25, 0.5 * LG, 0.2), 0.02), (0.7, V(-0.22, 0.68 * LG, 0.1), 0.018)):   # grančice
        p0 = V(0, t * LG, 0); cijev(bm, [p0.lerp(vrh, j / 4) for j in range(5)], [r * (1 - 0.4 * j / 4) for j in range(5)], 0, seg=8)
    nakupine(bm, [(V(0.25, 0.5 * LG, 0.24), 0.13, (1, 1.2, 0.7), 1), (V(0.33, 0.5 * LG + 0.08, 0.2), 0.1, (1, 1.2, 0.7), 2),
                  (V(-0.22, 0.68 * LG, 0.14), 0.12, (1, 1.2, 0.7), 2), (V(-0.3, 0.68 * LG - 0.07, 0.11), 0.09, (1, 1.2, 0.7), 1)], rnd, sub=2)
GRANA = mreza("FP019_Grana", [MKG, ML, MT], grana)
LISCE = []
for i, (t, pom) in enumerate(((0.35, 0.0), (0.6, 0.0), (0.85, 0.12))):
    def l_(bm, pom=pom):
        nakupine(bm, [(V(0, pom, 0), 0.22, (1, 1.15, 0.7), 0), (V(0.13, pom + 0.15, 0.03), 0.16, (1, 1.15, 0.7), 1),
                      (V(-0.12, pom - 0.12, 0.02), 0.15, (1, 1.15, 0.7), 1), (V(0.04, pom - 0.02, 0.11), 0.15, (1, 1.15, 0.7), 0),
                      (V(-0.08, pom + 0.2, -0.02), 0.12, (1, 1.15, 0.7), 0)], rnd, sub=2)
    o = mreza("FP019_Lisce_%d" % i, [ML, MT], l_); o.parent = GRANA; o.location = (0, t * LG, 0.12); LISCE.append(o)
GRANA.location = (0, -0.4, 3.2); GRANA.rotation_mode = "QUATERNION"; GRANA.rotation_quaternion = qi.inverted()
L.zapisi("FP019", [DEBLO, KROSNJA, GRANA] + LISCE, opis="v1: drvo s korijenjem, krošnjom od nakupina i granom nad cestom")

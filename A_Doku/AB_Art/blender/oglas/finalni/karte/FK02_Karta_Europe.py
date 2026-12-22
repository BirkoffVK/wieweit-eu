# FK02 Karta Europe. JEDINA skripta koja gradi FK02_Karta_Europe.blend.
# v2 (22. 12. 2026.): pune plohe i za razvedene obale (v1 je kod Italije, Francuske, Grčke ... imala samo rub).
# v1 (22. 12. 2026., EP44): obrisi iz baze (karte.obris KO-EU, izvor/FK02_eu_obris.json). Isječak: Portugal-32° istočno, Oslo/Helsinki-Kreta.
# Tri mreže s istim ishodištem (sredina ploče, dno, z gore, sjever +y): FK02_Ploca (okvir i more), FK02_Zemlje, FK02_Gore.
# Točka karte iz px obrisa: x = (px - 326) * SK, y = -(py - 610) * SK; px iz lat/lon: ((lon + 11.701) * cos(52.99°) * 24.746, (72.387 - lat) * 24.746).
# Vrh zemlje z = 0,052. Stvarna veličina, u sceni scale 0,686.
import bpy, bmesh, math, os, sys, json
from mathutils import Vector
from mathutils.kdtree import KDTree
from mathutils.geometry import delaunay_2d_cdt
OVDJE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(OVDJE, ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
SK = 0.00259; X0, X1, Y0, Y1 = 4.0, 648.0, 290.0, 930.0; ZMORE, ZVRH = 0.030, 0.052
D = json.load(open(os.path.join(OVDJE, "izvor", "FK02_eu_obris.json"), encoding="utf-8"))
m_ = lambda x, y: ((x - 326) * SK, -(y - 610) * SK)
def rezi(r):
    """Sutherland-Hodgman: prsten na isječak karte"""
    for k, g, s in ((0, X0, 1), (0, X1, -1), (1, Y0, 1), (1, Y1, -1)):
        out = []
        for i in range(len(r)):
            a, b = r[i - 1], r[i]; ua, ub = (a[k] - g) * s >= 0, (b[k] - g) * s >= 0
            if ua != ub:
                u = (g - a[k]) / (b[k] - a[k]); out.append([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u])
            if ub: out.append(b)
        r = out
        if len(r) < 3: return []
    return r
pov = lambda r: abs(sum(r[i - 1][0] * r[i][1] - r[i][0] * r[i - 1][1] for i in range(len(r)))) / 2
def prstenovi(R):
    out = []
    for r in R:
        r = rezi(r)
        if len(r) < 3 or pov(r) < 9: continue
        c = [r[0]]
        for p in r[1:]:
            if math.dist(p, c[-1]) > 0.8: c.append(p)
        if len(c) > 3 and math.dist(c[0], c[-1]) < 0.8: c.pop()
        if len(c) > 2: out.append(c)
    return out
Z = {k: prstenovi(r) for k, r in D["zemlje"].items()}; Z = {k: r for k, r in Z.items() if r}
N = {k: prstenovi(r) for k, r in D["susjedi"].items()}; N = {k: r for k, r in N.items() if r}
# boje: susjedne zemlje nikad iste (pohlepno, od zemlje s najviše susjeda)
BOJE = ["#F4C350", "#7CBF72", "#F09352", "#AE95D6", "#5CBBA9", "#F0A6B4"]
tocke = [(k, p) for k, R in Z.items() for r in R for p in r]; kd = KDTree(len(tocke))
for i, (k, p) in enumerate(tocke): kd.insert((p[0], p[1], 0), i)
kd.balance(); SUS = {k: set() for k in Z}
for k, p in tocke:
    for _, i, _ in kd.find_range((p[0], p[1], 0), 2.0):
        if tocke[i][0] != k: SUS[k].add(tocke[i][0]); SUS[tocke[i][0]].add(k)
bo = {}
for k in sorted(Z, key=lambda k: -len(SUS[k])):
    zauzeto = {bo.get(s) for s in SUS[k]}; broj = lambda b: sum(1 for x in bo.values() if x == b)
    bo[k] = min([b for b in range(len(BOJE)) if b not in zauzeto], key=broj)
MATZ = [L.mat("FK02_Zemlja%d" % (i + 1), h, 0.55, coat=0.15) for i, h in enumerate(BOJE)]; MSUS = L.mat("FK02_Susjedi", "#E9DFC8", 0.65)
bm = bmesh.new(); mats = MATZ + [MSUS]
def kopno(R, mi):
    """svaki prsten = puna pločica: gornja ploha (Delaunay, podnosi i razveden obris) i bočne stijenke; 1,2 mm uvučeno da se vidi granica"""
    for r in R:
        P = [Vector(m_(*p)) for p in r]
        if sum(P[i - 1].x * P[i].y - P[i].x * P[i - 1].y for i in range(len(P))) < 0: P.reverse()
        n = len(P); U = []
        for i in range(n):
            d = P[(i + 1) % n] - P[i - 1]; U.append(P[i] + (Vector((-d.y, d.x)).normalized() * 0.0012 if d.length > 1e-9 else Vector((0, 0))))
        vs, _, fs, _, _, _ = delaunay_2d_cdt(U, [], [list(range(n))], 1, 1e-6)
        g = [bm.verts.new((v.x, v.y, ZVRH)) for v in vs]
        for f in fs:
            q = bm.faces.new([g[i] for i in f]); q.normal_update(); q.material_index = mi
            if q.normal.z < 0: q.normal_flip()
        go = [bm.verts.new((v.x, v.y, ZVRH)) for v in U]; do = [bm.verts.new((v.x, v.y, ZMORE - 0.004)) for v in U]
        for i in range(n): j = (i + 1) % n; bm.faces.new((go[i], do[i], do[j], go[j])).material_index = mi
for k, R in Z.items(): kopno(R, bo[k])
for k, R in N.items(): kopno(R, len(MATZ))
me = bpy.data.meshes.new("FK02_Zemlje"); bm.to_mesh(me); bm.free()
for m in mats: me.materials.append(m)
zem = L.objekt("FK02_Zemlje", me)
# okvir i more
MD = L.drvo(L.mat("FK02_Okvir", "#8A5A34", 0.5), "X"); MM = L.mat("FK02_More", "#2C86A8", 0.35, coat=0.3)
g = Gradnja("FK02_Ploca", [MD]); W, H, R = 1.76, 1.75, 0.045
g.box((0, 0, ZMORE / 2), (W - 0.05, H - 0.05, ZMORE), MM)
for s in (1, -1):
    L.zaobljeno(g, (0, s * (H / 2 - R / 2), 0.029), (W, R, 0.058), MD, 0.01); L.zaobljeno(g, (s * (W / 2 - R / 2), 0, 0.029), (R, H - 2 * R + 0.02, 0.0575), MD, 0.01)
plo = g.obj(None, None, bevel=0)
# gore: Alpe, Pireneji, Karpati, Skandinavija, Balkan
geo = lambda lat, lon: m_((lon + 11.701) * math.cos(math.radians(52.99)) * 24.746, (72.387 - lat) * 24.746)
MG, MSN = L.mat("FK02_Gora", "#8E8A86", 0.8), L.mat("FK02_Snijeg", "#FBFBFA", 0.6)
h = Gradnja("FK02_Gore", [MG])
for i, (la, lo, v) in enumerate(((44.6, 6.7, .8), (45.6, 6.9, 1.1), (46.2, 8.0, 1.2), (46.6, 9.6, 1.1), (46.8, 11.0, 1.15), (47.1, 12.6, 1.1), (47.3, 14.2, .8),
        (42.75, -0.6, .8), (42.65, 0.7, .9), (49.2, 20.0, .9), (47.6, 24.8, .7), (45.6, 25.0, .9), (45.4, 23.5, .75), (43.2, 18.9, .7), (42.1, 23.5, .8),
        (60.6, 8.2, .8), (59.7, 7.4, .7), (37.1, -3.3, .7), (42.4, 13.5, .7))):
    x, y = geo(la, lo); hh = 0.062 * v; rr = 0.040 * v
    h.cyl((x, y, ZVRH - 0.002 + hh * 0.325), rr, hh * 0.65, MG, seg=7, r2=rr * 0.35, smooth=False)
    h.cyl((x, y, ZVRH - 0.002 + hh * 0.825), rr * 0.351, hh * 0.35, MSN, seg=7, r2=0.0005, smooth=False)
gor = h.obj(None, None, bevel=0)
print("FK02 zemlje", len(Z), "susjedi", list(N), "boje", bo)
L.zapisi("FK02", [plo, zem, gor], opis="v2 (EP44): karta Europe, 6 boja, susjedne zemlje različite")

# KARTA - dopune za sva vozila (oglasi Wie weit?). Radi u sceni s kartom (scena "Karta" u scena_oglas_sve.blend).
# Kolekcija "Karta_Dopune": ceste, biciklistički put, zračna luka + putanja leta, lansirna rampa + putanja rakete,
# Alpe i brežuljci, šume, pribadače odredišta. Putanje (krivulje) služe za Follow Path vozila:
#   KD_Put_Bicikl, KD_Put_Auto, KD_Put_Autobus, KD_Let_Avion, KD_Let_Raketa
# Mjerilo: dopune se grade u jedinicama karte (DACH ~7,5 m, kopno z = 0.10), a sve se veže na prazni objekt
# "Karta_Mjerilo" (skala KM = 100) - tako karta i dopune postaju 100 puta veće, a predmeti stvarne veličine (stabla,
# ceste, pista, rampa) grade se u jedinicama karte podijeljenim sa 100 (npr. cesta 0.05 = 5 m, stablo skala 0.01 = 1).
# 19. 12.: scena_oglas_sve.blend je prebačena na mjerilo 1 (kompleti/primijeni_mjerilo.py - Karta_Mjerilo je sada 1,
# karta je u metrima u samim mrežama). Ova skripta na toj datoteci više ne radi bez prilagodbe (gradila bi 100x manje).
KM = 100.0
import bpy, bmesh, json, math, random, sys
from mathutils import Vector, Matrix
OG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/"
sys.path.insert(0, OG + "vozila"); sys.path.insert(0, OG + "kompleti")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, lin

O = json.load(open(OG + "de_obris.json", encoding="utf-8"))
PJ = O["proj"]; CL = math.cos(math.radians(PJ["lat0"])); KK = PJ["k"]; S = 0.01
ZL = 0.10
def geo(lat, lon, z=ZL):
    return Vector(((lon - PJ["lon0"]) * CL * KK * S, -(PJ["top"] - lat) * KK * S, z))

G = {"Hamburg": (53.55, 9.99), "Bremen": (53.08, 8.80), "Berlin": (52.52, 13.40), "Hannover": (52.37, 9.73),
     "Koeln": (50.94, 6.96), "Kassel": (51.32, 9.50), "Frankfurt": (50.11, 8.68), "Leipzig": (51.34, 12.37),
     "Dresden": (51.05, 13.74), "Nuernberg": (49.45, 11.08), "Wuerzburg": (49.79, 9.95), "Stuttgart": (48.78, 9.18),
     "Muenchen": (48.14, 11.58), "Salzburg": (47.81, 13.04), "Linz": (48.31, 14.29), "Wien": (48.21, 16.37),
     "Innsbruck": (47.27, 11.39), "Zuerich": (47.38, 8.54), "Basel": (47.56, 7.59), "Bern": (46.95, 7.45),
     "Karlsruhe": (49.01, 8.40)}
E_PRUGE = [("Hamburg", "Bremen"), ("Hamburg", "Hannover"), ("Hamburg", "Berlin"), ("Bremen", "Hannover"),
           ("Hannover", "Berlin"), ("Hannover", "Kassel"), ("Hannover", "Koeln"), ("Kassel", "Frankfurt"),
           ("Koeln", "Frankfurt"), ("Frankfurt", "Wuerzburg"), ("Wuerzburg", "Nuernberg"), ("Frankfurt", "Karlsruhe"),
           ("Karlsruhe", "Stuttgart"), ("Karlsruhe", "Basel"), ("Stuttgart", "Muenchen"), ("Berlin", "Leipzig"),
           ("Leipzig", "Dresden"), ("Leipzig", "Nuernberg"), ("Nuernberg", "Muenchen"), ("Muenchen", "Salzburg"),
           ("Salzburg", "Linz"), ("Linz", "Wien"), ("Muenchen", "Innsbruck"), ("Stuttgart", "Zuerich"),
           ("Basel", "Zuerich"), ("Zuerich", "Bern"), ("Basel", "Bern"), ("Wuerzburg", "Stuttgart")]
# ceste: (od, do, luk) - luk = bočni otklon sredine (m), da se ne poklapaju s prugom
E_CESTE = [("Hamburg", "Hannover", 0.25), ("Hannover", "Kassel", -0.2), ("Kassel", "Frankfurt", 0.22), ("Frankfurt", "Stuttgart", -0.18),
           ("Stuttgart", "Muenchen", 0.25), ("Muenchen", "Salzburg", -0.2), ("Berlin", "Leipzig", -0.2), ("Leipzig", "Nuernberg", 0.3),
           ("Nuernberg", "Muenchen", -0.22), ("Koeln", "Frankfurt", -0.22), ("Hamburg", "Berlin", -0.3), ("Zuerich", "Bern", 0.18),
           ("Linz", "Wien", -0.2), ("Frankfurt", "Wuerzburg", 0.18), ("Basel", "Zuerich", -0.15), ("Dresden", "Leipzig", 0.18)]
START = "Frankfurt"                                       # odakle kreću vozila u oglasu

MT = dict(
    asfalt=mat("KD_Asfalt", "#5B5F66", 0.8), crta=mat("KD_Crta", "#F5F2E8", 0.6),
    bicikl=mat("KD_BiciklPut", "#E98A3B", 0.6), pista=mat("KD_Pista", "#6A6E75", 0.8),
    terminal=mat("KD_Terminal", "#E9EEF2", 0.5), staklo=mat("KD_Staklo", "#3E6A8C", 0.1, coat=1.0),
    krov=mat("KD_Krov", "#8C939B", 0.5, 0.5), let=mat("KD_Let", "#FFFFFF", 0.5, emit=0.6),
    let_r=mat("KD_LetRaketa", "#FFB23E", 0.5, emit=1.5), beton=mat("KD_Beton", "#C9C4BA", 0.9),
    crvena=mat("KD_Crvena", "#D7372F", 0.4), zuta=mat("KD_Zuta", "#F2C230", 0.5),
    stijena=[mat("KD_Stijena1", "#8E8A84", 0.9), mat("KD_Stijena2", "#7C7872", 0.9), mat("KD_Stijena3", "#A29D95", 0.9)],
    snijeg=mat("KD_Snijeg", "#F7F9FB", 0.7), brijeg=[mat("KD_Brijeg1", "#86BF55", 0.9), mat("KD_Brijeg2", "#79B24C", 0.9)],
    igla=mat("KD_Igla", "#C9CED3", 0.25, 1.0), sjena=mat("KD_Sjena", "#000000", 1.0),
)
sj = MT["sjena"]; sj.blend_method = "BLEND" if hasattr(sj, "blend_method") else None
b = sj.node_tree.nodes["Principled BSDF"]; b.inputs["Alpha"].default_value = 0.35
if hasattr(sj, "surface_render_method"): sj.surface_render_method = "BLENDED"

def kolekcija(ime, roditelj=None):
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime); (roditelj or bpy.context.scene.collection).children.link(k)
    return k

# ---------- pomoćno: udaljenosti i kopno ----------
SEG_PRUGE = [(geo(*G[a]), geo(*G[b])) for a, b in E_PRUGE]
def d_seg(p, a, b):
    ab = (b - a).to_2d(); ap = (p - a).to_2d()
    t = max(0.0, min(1.0, ap.dot(ab) / max(ab.length_squared, 1e-9)))
    return (ap - ab * t).length
def d_pruga(p): return min(d_seg(p, a, b) for a, b in SEG_PRUGE)
def d_grad(p): return min((p - geo(*G[n])).to_2d().length for n in G)

def kopno(p):
    """True ako je točka na kopnu DACH (ne more, ne susjed, ne jezero)"""
    dg = bpy.context.evaluated_depsgraph_get()
    e = bpy.data.objects.get("Karta_Mjerilo"); km = e.scale.x if e else 1.0     # karta je možda već povećana
    hit, loc, n, i, ob, mx = bpy.context.scene.ray_cast(dg, Vector((p.x * km, p.y * km, 3.0 * km)), Vector((0, 0, -1)))
    return bool(hit and ob and ob.name.startswith(("DE_", "Zemlja_")) and loc.z > 0.09 * km)

def luk_tocke(a, b, otklon, n=40, z=ZL):
    a, b = Vector(a), Vector(b); d = (b - a); nrm = Vector((-d.y, d.x, 0)).normalized()
    return [a.lerp(b, i / n) + nrm * otklon * math.sin(math.pi * i / n) + Vector((0, 0, z - a.z)) for i in range(n + 1)]

def traka(bm, pts, w, z, mi, faces=None):
    """ravna traka širine w uzduž točaka"""
    L_, R_ = [], []
    for i, p in enumerate(pts):
        q0 = pts[max(0, i - 1)]; q1 = pts[min(len(pts) - 1, i + 1)]
        t = (q1 - q0).to_2d().normalized(); nrm = Vector((-t.y, t.x, 0))
        L_.append(bm.verts.new(Vector((p.x, p.y, z)) + nrm * w / 2)); R_.append(bm.verts.new(Vector((p.x, p.y, z)) - nrm * w / 2))
    for i in range(len(pts) - 1):
        f = bm.faces.new((L_[i], R_[i], R_[i + 1], L_[i + 1])); f.material_index = mi

def isprekidano(bm, pts, w, crtica, razmak, z, mi):
    """isprekidana crta uzduž točaka (po duljini luka)"""
    gust = []
    for a, b in zip(pts, pts[1:]):
        n = max(1, int((b - a).length / 0.01))
        gust += [a.lerp(b, k / n) for k in range(n)]
    gust.append(pts[-1])
    s = 0.0; cur = []; acc = [0.0]
    for a, b in zip(gust, gust[1:]): acc.append(acc[-1] + (b - a).length)
    for p, sd in zip(gust, acc):
        if (sd % (crtica + razmak)) < crtica: cur.append(p)
        else:
            if len(cur) > 1: traka(bm, cur, w, z, mi)
            cur = []
    if len(cur) > 1: traka(bm, cur, w, z, mi)

def krivulja(ime, kol, pts, debljina=0.0, m=None):
    cu = bpy.data.curves.get(ime)
    if cu: bpy.data.curves.remove(cu)
    cu = bpy.data.curves.new(ime, "CURVE"); cu.dimensions = "3D"
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (p.x, p.y, p.z, 1)
    cu.use_path = True; cu.path_duration = 100
    if debljina:
        cu.bevel_depth = debljina; cu.bevel_resolution = 2
        if m: cu.materials.append(m)
    o = bpy.data.objects.new(ime, cu); kol.objects.link(o)
    return o

def mesh_obj(ime, kol, bm, mats, glatko=False):
    for f in bm.faces: f.smooth = glatko
    me = bpy.data.meshes.get(ime)
    if me: bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(ime, me); kol.objects.link(o)
    return o

# ================= 1. CESTE =================
def ceste(kol):
    bm = bmesh.new(); bc = bmesh.new()
    putevi = {}
    for a, b_, otk in E_CESTE:
        pts = luk_tocke(geo(*G[a]), geo(*G[b_]), otk, n=48)
        traka(bm, pts, 0.05, ZL + 0.004, 0)
        isprekidano(bc, pts, 0.008, 0.035, 0.03, ZL + 0.0055, 0)
        putevi[(a, b_)] = pts
    for n in G:                                                    # okretišta u gradovima
        c = geo(*G[n])
        bmesh.ops.create_circle(bm, cap_ends=True, segments=24, radius=0.07, matrix=Matrix.Translation(c + Vector((0, 0, 0.0035))))
    mesh_obj("KD_Ceste", kol, bm, [MT["asfalt"]]); mesh_obj("KD_Ceste_Crte", kol, bc, [MT["crta"]])
    # putanje za auto (Frankfurt → Stuttgart → München) i autobus (Frankfurt → Würzburg)
    auto = putevi[("Frankfurt", "Stuttgart")] + putevi[("Stuttgart", "Muenchen")][1:]
    bus = putevi[("Frankfurt", "Wuerzburg")]
    pomak = lambda pts, s: [p + Vector((0, 0, 0.006)) for p in pts]
    krivulja("KD_Put_Auto", kol, pomak(auto, 0)); krivulja("KD_Put_Autobus", kol, pomak(bus, 0))

# ================= 2. BICIKLISTIČKI PUT =================
def biciklisticki(kol):
    tocke = [(50.11, 8.68), (50.00, 8.66), (49.87, 8.65), (49.72, 8.62), (49.55, 8.67), (49.40, 8.69)]   # Frankfurt → Darmstadt → Heidelberg
    pts = []
    for (la, lo), (lb, lob) in zip(tocke, tocke[1:]):
        seg = luk_tocke(geo(la, lo), geo(lb, lob), 0.04 * (1 if len(pts) % 2 else -1), n=10)
        pts += seg if not pts else seg[1:]
    pts = [p + Vector((0.07, 0, 0)) for p in pts]                   # malo uz cestu
    bm = bmesh.new()
    isprekidano(bm, pts, 0.016, 0.012, 0.014, ZL + 0.006, 0)
    mesh_obj("KD_BiciklistickiPut", kol, bm, [MT["bicikl"]])
    krivulja("KD_Put_Bicikl", kol, [p + Vector((0, 0, 0.007)) for p in pts])

# ================= 3. ZRAČNA LUKA + LET =================
def zracna_luka(kol, lat=49.80, lon=7.95, rot=math.radians(-18)):
    c = geo(lat, lon)
    g = Gradnja("KD_ZracnaLuka", [MT["pista"]])
    R = Matrix.Rotation(rot, 4, "Z")
    P = lambda x, y, z=0: c + R.to_3x3() @ Vector((x, y, z))
    g.box(P(0, 0, 0.004), (0.62, 0.07, 0.008), MT["pista"], rot=R)              # pista
    for k in range(9):
        g.box(P(-0.26 + k * 0.065, 0, 0.0085), (0.03, 0.005, 0.001), MT["crta"], rot=R)
    for s in (1, -1):
        for k in range(4):
            g.box(P(s * 0.28, -0.022 + k * 0.0145, 0.0085), (0.03, 0.007, 0.001), MT["crta"], rot=R)
    g.box(P(0.0, 0.085, 0.004), (0.4, 0.018, 0.008), MT["pista"], rot=R)        # rulna staza
    g.box(P(0.0, 0.14, 0.00402), (0.3, 0.07, 0.008), MT["beton"], rot=R)        # stajanka 2 mm u svijetu više (z-fight s pistom)
    g.box(P(0.0, 0.2, 0.02502), (0.26, 0.05, 0.04996), MT["terminal"], rot=R)   # terminal
    g.box(P(0.0, 0.174, 0.03), (0.25, 0.003, 0.03), MT["staklo"], rot=R)
    g.box(P(0.0, 0.2, 0.053), (0.27, 0.055, 0.006), MT["krov"], rot=R)
    g.cyl(P(0.17, 0.19, 0.05), 0.008, 0.1, MT["terminal"], seg=12)              # toranj
    g.cyl(P(0.17, 0.19, 0.105), 0.02, 0.02, MT["staklo"], seg=12)
    g.cyl(P(0.17, 0.19, 0.12), 0.022, 0.01, MT["krov"], seg=12)
    g.box(P(-0.2, 0.17, 0.006), (0.004, 0.004, 0.012), MT["crvena"], rot=R)
    o = g.obj(None, kol, bevel=0.001)
    return P

def let_aviona(kol, od=(49.80, 7.95), do=(48.11, 16.57), visina=1.6, rot=math.radians(-18)):
    a = geo(*od); b_ = geo(*do)
    R = Matrix.Rotation(rot, 4, "Z").to_3x3()
    pts = []
    pr = 0.25                                                                     # zalet po pisti
    a0 = a + R @ Vector((-0.28, 0, 0.012)); a1 = a + R @ Vector((0.28, 0, 0.012))
    pts += [a0.lerp(a1, i / 6) for i in range(7)]
    smjer = (b_ - a1).to_2d().normalized()
    n = 60
    for i in range(1, n + 1):
        t = i / n
        p = a1.lerp(b_ + Vector((0, 0, 0.012)), t)
        h = visina * math.sin(math.pi * min(1.0, t * 1.0)) ** 0.8
        pts.append(Vector((p.x, p.y, a1.z + h)))
    krivulja("KD_Let_Avion", kol, pts)
    # vidljiv trag leta: isprekidane točkice iznad karte
    bm = bmesh.new()
    for i in range(7, len(pts) - 1, 2):
        bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.012, matrix=Matrix.Translation(pts[i]))
    mesh_obj("KD_Let_Avion_Trag", kol, bm, [MT["let"]], glatko=True)
    # sjena aviona (prati avion u x,y; ovdje na sredini leta)
    bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=24, radius=0.08)
    for v in bm.verts: v.co.y *= 0.55
    s = mesh_obj("KD_Sjena_Aviona", kol, bm, [MT["sjena"]])
    s.location = (pts[len(pts) // 2].x, pts[len(pts) // 2].y, ZL + 0.012)
    s.visible_shadow = False

# ================= 4. LANSIRNA RAMPA + LET RAKETE =================
def rampa(kol, lat=53.86, lon=8.72, f=0.16):
    """f smanjuje rampu na stvarnu veličinu rakete (raketa x 1,82 ~ 4,5 m)"""
    c = geo(lat, lon)
    g = Gradnja("KD_Rampa", [MT["beton"]])
    c0 = c
    class _G:
        def __getattr__(self_, n):
            fn = getattr(gg, n)
            def w(cc, *a, **k):
                cc = c0 + (Vector(cc) - c0) * f
                a = list(a)
                if n == "box": a[0] = tuple(x * f for x in a[0])
                elif n in ("cyl",): a[0] *= f; a[1] *= f
                elif n == "torus": a[0] *= f; a[1] *= f
                elif n == "sphere": a[0] *= f
                return fn(cc, *a, **k)
            return w
    gg = g; g = _G()
    g.cyl(c + Vector((0, 0, 0.008)), 0.14, 0.016, MT["beton"], seg=32)
    g.torus(c + Vector((0, 0, 0.017)), 0.11, 0.006, MT["zuta"], seg=32, rseg=6)
    tx = c + Vector((0.07, 0.05, 0))
    for k in range(10):                                                           # rešetkasti toranj
        z = 0.02 + k * 0.03
        g.box(tx + Vector((0, 0, z + 0.015)), (0.03, 0.03, 0.003), MT["crvena"])
        for dx, dy in ((0.013, 0.013), (-0.013, 0.013), (0.013, -0.013), (-0.013, -0.013)):
            g.box(tx + Vector((dx, dy, z + 0.015)), (0.004, 0.004, 0.031), MT["crvena"])
    g.box(tx + Vector((-0.03, -0.02, 0.22)), (0.06, 0.006, 0.006), MT["crvena"])
    g.sphere(tx + Vector((0, 0, 0.34)), 0.008, mat("KD_Svjetionik", "#FF5A3C", 0.3, emit=4.0), seg=8)
    gg.obj(None, kol, bevel=0.0001)
    return c

def let_rakete(kol, c, visina=14.0):
    """ravno gore pa luk prema sjeveru i izvan karte"""
    pts = []
    for i in range(41):
        t = i / 40
        z = ZL + 0.02 + visina * t ** 1.6
        y = c.y + 14.0 * t ** 2.6
        x = c.x - 2.0 * t ** 2.2
        pts.append(Vector((x, y, z)))
    krivulja("KD_Let_Raketa", kol, pts)
    bm = bmesh.new()
    for i in range(3, len(pts), 2):
        bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.02 + 0.03 * i / len(pts), matrix=Matrix.Translation(pts[i]))
    mesh_obj("KD_Let_Raketa_Trag", kol, bm, [MT["let_r"]], glatko=True)

# ================= 5. ALPE I BREŽULJCI =================
def planina(bm, mats_idx, c, r, h, rnd, snijeg=True):
    """stožasta planina: podnožje, prsten na ~55 % visine, vrh; iznad prstena snijeg"""
    seg = rnd.randint(6, 8); a0 = rnd.uniform(0, 6.28)
    zm = rnd.uniform(0.5, 0.6); rm = rnd.uniform(0.4, 0.5)
    dno, sred = [], []
    for i in range(seg):
        a = a0 + 2 * math.pi * i / seg + rnd.uniform(-0.15, 0.15)
        rr = r * rnd.uniform(0.85, 1.1)
        dno.append(bm.verts.new(c + Vector((math.cos(a) * rr, math.sin(a) * rr, 0))))
        a2 = a + rnd.uniform(-0.2, 0.2); r2 = r * rm * rnd.uniform(0.8, 1.15)
        sred.append(bm.verts.new(c + Vector((math.cos(a2) * r2, math.sin(a2) * r2, h * zm * rnd.uniform(0.9, 1.1)))))
    vrh = bm.verts.new(c + Vector((rnd.uniform(-0.1, 0.1) * r, rnd.uniform(-0.1, 0.1) * r, h)))
    for i in range(seg):
        j = (i + 1) % seg
        f = bm.faces.new((dno[i], dno[j], sred[j], sred[i])); f.material_index = rnd.choice(mats_idx["stijena"])
        f = bm.faces.new((sred[i], sred[j], vrh)); f.material_index = mats_idx["snijeg"] if snijeg else rnd.choice(mats_idx["stijena"])

def planine(kol, seed=4):
    rnd = random.Random(seed)
    bm = bmesh.new(); mats = MT["stijena"] + [MT["snijeg"]]
    idx = {"stijena": [0, 1, 2], "snijeg": 3}
    n = 0; pok = 0
    while n < 95 and pok < 6000:
        pok += 1
        lat = rnd.uniform(46.4, 47.75); lon = rnd.uniform(6.9, 15.6)
        p = geo(lat, lon)
        if lat > 47.55 and lon < 9.6: continue                                   # švicarska visoravan
        if d_pruga(p) < 0.18 or d_grad(p) < 0.3 or not kopno(p): continue
        jug = max(0.0, min(1.0, (47.75 - lat) / 1.2))
        h = rnd.uniform(0.18, 0.32) * (0.6 + 0.6 * jug)
        planina(bm, idx, p - Vector((0, 0, 0.005)), h * rnd.uniform(0.8, 1.0), h, rnd, snijeg=h > 0.16)
        n += 1
    mesh_obj("KD_Alpe", kol, bm, mats)
    # zeleni brežuljci (Schwarzwald, Harz, Mittelgebirge)
    bm = bmesh.new(); m = 0
    podrucja = [(47.9, 48.6, 7.9, 8.5, 10), (51.6, 51.9, 10.3, 11.0, 7), (50.3, 50.9, 9.3, 10.2, 8), (50.4, 50.8, 12.2, 13.5, 8),
                (49.2, 49.9, 11.8, 12.7, 7), (48.4, 48.9, 13.0, 13.8, 6), (50.6, 51.1, 7.5, 8.3, 6)]
    for la0, la1, lo0, lo1, k in podrucja:
        for _ in range(k * 4):
            if k <= 0: break
            p = geo(rnd.uniform(la0, la1), rnd.uniform(lo0, lo1))
            if d_pruga(p) < 0.15 or d_grad(p) < 0.28 or not kopno(p): continue
            r = rnd.uniform(0.14, 0.22)
            res = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
            for v in res["verts"]:
                v.co.z = max(0.0, v.co.z) * 0.45; v.co += p - Vector((0, 0, 0.004))
            for f in {f for v in res["verts"] for f in v.link_faces}:
                f.material_index = 0 if all(abs(v.co.z - (p.z - 0.004)) < 1e-6 for v in f.verts) else rnd.randint(0, 1)   # dno jedne boje (z-fight)
            k -= 1; m += 1
    mesh_obj("KD_Brezuljci", kol, bm, MT["brijeg"])

# ================= 6. ŠUME (mala stabla iz kompleta A) =================
def sume(kol, seed=9, skala=1.0 / KM):
    import priroda as PR; importlib.reload(PR)
    if "PR_Drvo_Okruglo_1" not in bpy.data.collections: PR.izgradi_kit()
    rnd = random.Random(seed)
    sredista = [(48.3, 8.2), (51.75, 10.6), (50.6, 9.8), (49.6, 12.2), (52.9, 9.9), (50.6, 12.9), (48.8, 13.4), (51.9, 13.9),
                (53.3, 12.5), (49.3, 9.2), (47.9, 11.0), (52.4, 7.6), (50.2, 7.3), (53.0, 10.9)]
    vrste = ["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Cunj_1", "PR_Drvo_Cunj_2", "PR_Drvo_Cunj_1"]
    n = 0
    for la, lo in sredista:
        c = geo(la, lo)
        for _ in range(26):
            p = c + Vector((rnd.gauss(0, 0.22), rnd.gauss(0, 0.22), 0))
            if d_pruga(p) < 0.1 or d_grad(p) < 0.26 or not kopno(p): continue
            PR.instanca(rnd.choice(vrste), kol, (p.x, p.y, ZL), rnd.uniform(0, 6.28), skala * rnd.uniform(0.8, 1.25))
            n += 1
    return n

# ================= 7. PRIBADAČE ODREDIŠTA =================
def pribadaca_kit():
    k = bpy.data.collections.get("KD_Pribadaca")
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new("KD_Pribadaca"); bpy.context.scene.collection.children.link(k)
    g = Gradnja("KD_Pribadaca", [MT["crvena"]])
    g.cyl((0, 0, 0.11001), 0.006, 0.21998, MT["igla"], seg=10)                  # dno iznad sjene (z-fight)
    g.sphere((0, 0, 0.24), 0.045, MT["crvena"], seg=20)
    g.sphere((-0.014, -0.016, 0.255), 0.012, mat("KD_Odsjaj", "#FFFFFF", 0.2), seg=10)
    g.cyl((0, 0, 0.002), 0.03, 0.004, MT["sjena"], seg=16)
    g.obj(None, k, bevel=0)
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "KD_Pribadaca": lc.exclude = True
    return k

def pribadace(kol, gradovi=("Wien", "Bern", "Hamburg", "Berlin", "Muenchen")):
    import priroda as PR
    pribadaca_kit()
    out = []
    for n in gradovi:
        c = geo(*G[n])
        out.append(PR.instanca("KD_Pribadaca", kol, (c.x + 0.05, c.y + 0.05, ZL + 0.02), 0.0, 1.0, ime="KD_Odrediste_" + n))
    return out

def mjerilo_karte(km=KM):
    """veže sve objekte scene karte (osim kitova) na Karta_Mjerilo sa skalom km; ponovljivo"""
    scn = bpy.context.scene
    e = bpy.data.objects.get("Karta_Mjerilo")
    if e is None:
        e = bpy.data.objects.new("Karta_Mjerilo", None); scn.collection.objects.link(e)
    e.scale = (km, km, km); e.empty_display_size = 0.5
    kitovi = set()
    for ime in ("PR_Kit", "KD_Pribadaca"):
        k = bpy.data.collections.get(ime)
        if k: kitovi |= {k} | set(k.children_recursive)
    n = 0
    for o in scn.objects:
        if o is e or o.parent is not None or o.type == "LIGHT" or o.name.startswith("KD_Pregled"): continue
        if any(c.type == "FOLLOW_PATH" for c in o.constraints): continue           # vozila na putanji ostaju u svom mjerilu
        if any(c in kitovi for c in o.users_collection): continue
        o.parent = e; o.matrix_parent_inverse.identity(); n += 1
        if o.type == "CAMERA":
            o.data.clip_end = max(o.data.clip_end, 20000.0); o.data.clip_start = max(o.data.clip_start, 0.1)
    return n

def izgradi():
    K = kolekcija("Karta_Dopune")
    ceste(K); biciklisticki(K)
    zracna_luka(K); let_aviona(K)
    c = rampa(K); let_rakete(K, c)
    planine(K); n = sume(K); pribadace(K)
    vezano = mjerilo_karte()
    return {"stabla": n, "objekti": len(K.objects), "vezano_na_mjerilo": vezano}

# ================= 8. NAŠ KOLOSIJEK I NAŠ VLAK NA KARTI (zamjena starih pruga i vlakića) =================
MJ = 0.686
VS = 1.82                                                   # vozila x 1,82 = svijet likova
def pruge_stvarne(kol):
    """kolosijek 1435 mm (x MJ) uzduž svih pruga karte; gradi se u jedinicama karte (stvarne mjere / KM)"""
    u = MJ / KM
    m_tuc = mat("KD_Tucanik", "#A39A90", 0.95); m_prag = mat("KD_Prag", "#6E4A2E", 0.75)
    m_tr = mat("KD_Tracnica", "#8E959C", 0.45, 0.8); m_gl = mat("KD_TracnicaGlava", "#D3D7DB", 0.2, 1.0)
    bt, bp, br = bmesh.new(), bmesh.new(), bmesh.new()
    def kutija(bm, c, size, ang):
        M_ = Matrix.Translation(c) @ Matrix.Rotation(ang, 4, "Z") @ Matrix.Diagonal((*size, 1))
        bmesh.ops.create_cube(bm, size=1.0, matrix=M_)
    for a, b in SEG_PRUGE:
        d = (b - a); d.z = 0; L = d.length; t = d / L; ang = math.atan2(t.y, t.x); n_ = Vector((-t.y, t.x, 0))
        prof = [(-2.0, 0.0), (-1.45, 0.42), (1.45, 0.42), (2.0, 0.0)]          # nasip od tucanika
        v0 = [bt.verts.new(a + n_ * y * u + Vector((0, 0, z * u))) for y, z in prof]
        v1 = [bt.verts.new(b + n_ * y * u + Vector((0, 0, z * u))) for y, z in prof]
        for i in range(3): bt.faces.new((v0[i], v1[i], v1[i + 1], v0[i + 1]))
        k = int(L / (0.6 * u))
        for i in range(k):                                                        # pragovi
            kutija(bp, a + t * (i + 0.5) * L / k + Vector((0, 0, 0.48 * u)), (0.26 * u, 2.5 * u, 0.16 * u), ang)
        for s in (1, -1):                                                         # tračnice
            c = (a + b) / 2 + n_ * s * 0.7175 * u
            kutija(br, c + Vector((0, 0, 0.63 * u)), (L, 0.07 * u, 0.18 * u), ang)
            kutija(br, c + Vector((0, 0, 0.7375 * u)), (L, 0.075 * u, 0.025 * u), ang)
    mesh_obj("KD_Nasip", kol, bt, [m_tuc]); mesh_obj("KD_Pragovi", kol, bp, [m_prag])
    o = mesh_obj("KD_Tracnice", kol, br, [m_tr])
    # okrugli kolodvori karte: vrh spušten na razinu nasipa (prije su bili 2 m visoki)
    st = bpy.data.objects.get("Stanice")
    if st:
        for v in st.data.vertices:
            if v.co.z > 0.105: v.co.z = ZL + 0.42 * u
        st.data.update()
    return o

def vlak_na_karti(kol):
    """naš parni vlak + 3 vagona iz vozila/parna_lokomotiva.blend vozi po staroj ruti (Ruta) s animacijom starog vlakića"""
    stari = bpy.data.objects.get("Lok"); ruta = bpy.data.objects.get("Ruta")
    u = MJ / KM
    # ruta na visini naših tračnica
    rv = bpy.data.objects.get("KD_Ruta_Vlak")
    if rv: bpy.data.objects.remove(rv, do_unlink=True)
    pts = [Vector((p.co.x, p.co.y, ZL + 0.75 * u)) for p in ruta.data.splines[0].points]
    rv = krivulja("KD_Ruta_Vlak", kol, pts)
    Ltot = sum((pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)) * KM
    # vlak (stari primjerak iz ove kolekcije se briše)
    kv = bpy.data.collections.get("KD_Vlak")
    if kv:
        for c in list(kv.children):
            for o in list(c.objects): bpy.data.objects.remove(o, do_unlink=True)
            kv.children.unlink(c); bpy.data.collections.remove(c)
    else:
        kv = bpy.data.collections.new("KD_Vlak"); kol.children.link(kv)
    with bpy.data.libraries.load(OG + "vozila/parna_lokomotiva.blend", link=False) as (src, dst):
        dst.collections = ["ParnaLokomotiva", "PutnickiVagoni"]
    korijeni = []
    for c in dst.collections:
        kv.children.link(c)
        korijeni += [o for o in c.objects if o.parent is None]
    stara_fc = None
    ad = stari.animation_data
    for l in ad.action.layers:
        for st_ in l.strips:
            for cb in st_.channelbags:
                for fc in cb.fcurves:
                    if "offset_factor" in fc.data_path: stara_fc = fc
    lok = [o for o in korijeni if o.name.startswith("ParnaLok")][0]
    out = []
    for o in korijeni:
        x_i = o.location.x
        o.location = (0, 0, 0); o.scale = (VS, VS, VS); o.rotation_euler = (0, 0, 0)
        con = o.constraints.new("FOLLOW_PATH"); con.target = rv
        con.use_curve_follow = True; con.use_fixed_location = True; con.forward_axis = "FORWARD_X"; con.up_axis = "UP_Z"
        if o is lok:
            for kp in stara_fc.keyframe_points:
                con.offset_factor = kp.co[1]; o.keyframe_insert('constraints["Follow Path"].offset_factor', frame=kp.co[0])
        else:
            fcd = con.driver_add("offset_factor"); dr = fcd.driver; dr.type = "SCRIPTED"
            v = dr.variables.new(); v.name = "f"; v.type = "SINGLE_PROP"
            v.targets[0].id = lok; v.targets[0].data_path = 'constraints["Follow Path"].offset_factor'
            dr.expression = "max(0.0, f + %f)" % (x_i * VS / Ltot)
        if "pomak" in o.keys():                                                  # kotači se okreću s prijeđenim putem
            fd = o.driver_add('["pomak"]'); dr = fd.driver; dr.type = "SCRIPTED"
            v = dr.variables.new(); v.name = "f"; v.type = "SINGLE_PROP"
            v.targets[0].id = lok; v.targets[0].data_path = 'constraints["Follow Path"].offset_factor'
            dr.expression = "(f + %f) * %f" % (x_i * VS / Ltot, Ltot / VS)
        out.append(o.name)
    # kopiraj interpolaciju ključeva starog vlakića
    ad2 = lok.animation_data
    for l in ad2.action.layers:
        for st_ in l.strips:
            for cb in st_.channelbags:
                for fc in cb.fcurves:
                    for kn, ks in zip(fc.keyframe_points, stara_fc.keyframe_points):
                        kn.interpolation = ks.interpolation; kn.easing = ks.easing
                        kn.handle_left_type = ks.handle_left_type; kn.handle_right_type = ks.handle_right_type
    # stari vlakić i stare pruge van prikaza (ostaju u datoteci; Ruta i Trag ostaju)
    sakrij = [bpy.data.objects.get("Pragovi"), bpy.data.objects.get("Tracnice")]
    for o in bpy.data.collections["Vlak"].all_objects:
        if o.name not in ("Ruta", "Trag"): sakrij.append(o)
    for o in sakrij:
        if o: o.hide_render = True; o.hide_viewport = True
    return {"korijeni": out, "Ltot_m": round(Ltot, 1)}

def zamijeni_pruge_i_vlak():
    K = bpy.data.collections["Karta_Dopune"]
    pruge_stvarne(K)
    r = vlak_na_karti(K)
    r["vezano"] = mjerilo_karte()
    return r

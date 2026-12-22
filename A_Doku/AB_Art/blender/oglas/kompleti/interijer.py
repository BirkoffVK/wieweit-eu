# Zajednički dijelovi za unutarnje scene (kafić iznutra, kuhinja, ured, zračna luka): ljuska sobe sa zidovima,
# prozorima, lukovima i letvama, podovi (pločice, daske) te namještaj koji se ponavlja.
# Sve u stvarnim metrima, objekti skale MJ. Dogovor za namještaj: lice prema -y, leđa prema +y.
# Uz stražnji zid rot = 0, uz lijevi zid rot = +pi/2, uz desni zid rot = -pi/2.
# Zid se gradi u lokalnom okviru: duž x (u), unutarnja strana prema -y, debljina prema +y.
import bpy, bmesh, math, random, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import ulica as UL, kolodvor as K, priroda as P
from vozila_lib import mat, Gradnja
MJ = UL.MJ
V = lambda x, y, z: Vector((x, y, z))
RX, RY, RZ = K.RX, K.RY, K.RZ
ico = UL.ico

def M(name, hexcol, rough=0.7, **kw):
    return mat("IN_" + name, hexcol, rough, **kw)

T = dict(
    zid=M("ZidKrem", "#F2CFA2", 0.9), zelena=M("LetvaZelena", "#4F7D52", 0.6), teal=M("LetvaTeal", "#3E7C7A", 0.6),
    smeda=M("LetvaSmeda", "#B9875A", 0.6), bijela=M("Bijela", "#F7F2E8", 0.5), plocica=M("Plocica", "#EDD2B4", 0.5),
    plocica2=M("Plocica2", "#E6C8A6", 0.5), fuga=M("Fuga", "#CDB79B", 0.9), daska1=M("Daska1", "#D8A06C", 0.55),
    daska2=M("Daska2", "#CD945F", 0.55), daska3=M("Daska3", "#E0AC79", 0.55), drvo=M("DrvoMed", "#C98E52", 0.55),
    drvo_t=M("DrvoTamno", "#8A5A35", 0.55), crna=M("Crna", "#2C2F33", 0.45), siva=M("Siva", "#9CA3AA", 0.4, metal=0.6),
    mesing=M("Mesing", "#C9A24A", 0.35, metal=0.8), sjenilo=M("Sjenilo", "#FFF0CF", 0.6, emit=2.5),
    svjetlo=M("SvjetloStrop", "#FFF8EA", 0.4, emit=4.0), porculan=M("Porculan", "#FBF8F2", 0.3),
    list=M("List", "#5BA845", 0.7), list2=M("List2", "#7CC45A", 0.7), list3=M("List3", "#4A9140", 0.7),
    deblo=M("Deblo", "#7A5233", 0.8), zemlja=M("Zemlja", "#5A3E2B", 0.9), staklo_okvir=M("OkvirTamni", "#33393F", 0.5),
    tulipan_z=M("TulipanZuti", "#F3BE2E", 0.6), tulipan_c=M("TulipanCrveni", "#E2493A", 0.6), tulipan_b=M("TulipanBijeli", "#F7F1E3", 0.6),
    pejzaz_n=M("SlikaNebo", "#9CCBEA", 0.7), pejzaz_b=M("SlikaBrijeg", "#7DBB5A", 0.7), pejzaz_b2=M("SlikaBrijeg2", "#5E9E48", 0.7),
)
T["staklo"] = UL.staklo_prozirno()

# ---------------- kit ----------------
class Kit:
    def __init__(self, ime): self.ime = ime
    def kol(self):
        k = bpy.data.collections.get(self.ime)
        if k is None:
            k = bpy.data.collections.new(self.ime); bpy.context.scene.collection.children.link(k)
        return k
    def predmet(self, ime):
        k = bpy.data.collections.get(ime)
        if k:
            for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
        else:
            k = bpy.data.collections.new(ime); self.kol().children.link(k)
        return k
    def zavrsi(self, g, ime, bevel=0.01, segs=2):
        k = self.predmet(ime); o = g.obj(None, k, bevel=bevel, segs=segs); o.name = ime; o.scale = (MJ, MJ, MJ)
        return o
    def iskljuci(self):
        for lc in bpy.context.view_layer.layer_collection.children:
            if lc.name == self.ime: lc.exclude = True

KIT = Kit("IN_Kit")

# ---------------- zid s otvorima ----------------
def _okvir_luk(g, uc, zs, R, d, m, debl=0.08, n=12, y=0.0):
    for k in range(n):
        a0 = math.pi * k / n; a1 = math.pi * (k + 1) / n
        p0 = V(uc + R * math.cos(a0), y, zs + R * math.sin(a0)); p1 = V(uc + R * math.cos(a1), y, zs + R * math.sin(a1))
        c = (p0 + p1) / 2; dd = p1 - p0
        g.box(c, (dd.length + 0.01, d, debl), m, rot=RY(-math.atan2(dd.z, dd.x)))

def zid(ime, L, H, otvori=(), mz=None, letva=None, t=0.15, kit=KIT, gornja_letva=True, donja_letva=True, letva_kraj=0.002):
    """letva_kraj: letve kraće na oba kraja (0,036 kad se u kutu sastaju s letvama bočnih zidova).
    otvori: dict(u, w, z0, z1, luk=False, tip='prozor'|'vrata'|'prolaz', nx=2, nz=1, okvir=mat)
    z1 je tjeme (kod luka vrh luka). Vraća objekt kita."""
    mz = mz or T["zid"]; letva = letva or T["zelena"]
    g = Gradnja(ime, [mz]); yc = t / 2
    otv = sorted(otvori, key=lambda o: o["u"])
    cur = -L / 2
    for o in otv:
        u, w = o["u"], o["w"]; a = u - w / 2
        if a > cur: g.box(V((cur + a) / 2, yc, H / 2), (a - cur, t, H), mz)
        n = 14 if o.get("luk") else 1
        for i in range(n):
            u0 = a + w * i / n; u1 = a + w * (i + 1) / n; du = (u0 + u1) / 2 - u
            if o.get("luk"):
                R = w / 2; zt = o["z1"] - R + math.sqrt(max(R * R - du * du, 0.0))
            else:
                zt = o["z1"]
            if o["z0"] > 0: g.box(V((u0 + u1) / 2, yc, o["z0"] / 2), (u1 - u0 + 0.002, t, o["z0"]), mz)
            g.box(V((u0 + u1) / 2, yc, (zt + H) / 2), (u1 - u0 + 0.002, t, H - zt), mz)
        cur = u + w / 2
        # okvir
        mo = o.get("okvir", letva); d = t + 0.05; f = 0.09
        zs = o["z1"] - (w / 2 if o.get("luk") else 0)
        zd = o["z0"] - (0.003 if o["z0"] < 0.01 else 0.0)                                   # 19. 12.: ne u ravnini s dnom zida
        for s in (1, -1): g.box(V(u + s * (w / 2 - f / 2 + 0.02), yc, (zd + zs) / 2), (f, d, zs - zd), mo)
        if o.get("luk"): _okvir_luk(g, u, zs, w / 2 - f / 2 + 0.02, d, mo, f, 14, yc)
        else: g.box(V(u, yc, o["z1"] - f / 2 + 0.02), (w + 0.04, d, f), mo)
        tip = o.get("tip", "prozor")
        if tip == "prozor":
            g.box(V(u, yc, o["z0"] + f / 2 - 0.02), (w + 0.04, d, f), mo)
            g.box(V(u, yc - t / 2 - 0.08, o["z0"] - 0.01), (w + 0.16, 0.18, 0.04), T["bijela"])        # klupčica
            # staklo
            if o.get("luk"):
                for i in range(n):
                    u0 = a + w * i / n; u1 = a + w * (i + 1) / n; du = (u0 + u1) / 2 - u
                    zt = zs + math.sqrt(max((w / 2) ** 2 - du * du, 0.0))
                    g.box(V((u0 + u1) / 2, yc, (o["z0"] + 0.003 + zt) / 2), (u1 - u0 + 0.002, 0.01, zt - o["z0"] - 0.003), o.get("staklo", T["staklo"]))
                g.box(V(u, yc, zs), (w, 0.07, 0.06), mo)                                                    # prečka na početku luka
                if o.get("zvijezda"):
                    for ang in (45, 90, 135):
                        ar = math.radians(ang); R = w / 2
                        g.rod(V(u, yc, zs), V(u + R * math.cos(ar) * 0.97, yc, zs + R * math.sin(ar) * 0.97), 0.025, mo, seg=6)
            else:
                g.box(V(u, yc, (o["z0"] + o["z1"]) / 2), (w - 0.006, 0.01, o["z1"] - o["z0"] - 0.006), o.get("staklo", T["staklo"]))   # uvučeno u okvir
            nx = o.get("nx", 2); nz = o.get("nz", 1)
            for i in range(1, nx):
                g.box(V(a + w * i / nx, yc, (zd + zs) / 2), (0.05, 0.06, zs - zd), mo)
            if not o.get("luk"):
                for j in range(1, nz + 1):
                    zz = o["z0"] + (o["z1"] - o["z0"]) * (0.62 if nz == 1 else j / (nz + 1))
                    g.box(V(u, yc, zz), (w - 0.002, 0.06, 0.05), mo)
        elif tip == "vrata":
            g.box(V(u, yc - 0.02, (o["z0"] + 0.002 + zs) / 2), (w - 0.1, 0.05, zs - o["z0"] - 0.002), mo)
            g.box(V(u, yc - 0.05, o["z0"] + (zs - o["z0"]) * 0.68), (w * 0.55, 0.01, (zs - o["z0"]) * 0.42), T["staklo"])
            g.box(V(u + w * 0.33, yc - 0.08, 1.0), (0.04, 0.05, 0.25), T["mesing"])
    if L / 2 > cur: g.box(V((cur + L / 2) / 2, yc, H / 2), (L / 2 - cur, t, H), mz)
    if gornja_letva: g.box(V(0, -0.015, H - 0.16), (L - 2 * letva_kraj, 0.04, 0.1), letva)
    if donja_letva:
        cur = -L / 2 + letva_kraj
        for o in otv + [dict(u=L / 2 + 1, w=0, z0=1)]:
            if o["z0"] > 0.01: continue
            a = o["u"] - o["w"] / 2
            a -= 0.002
            if a > cur: g.box(V((cur + a) / 2, -0.012, 0.062), (a - cur, 0.035, 0.12), letva)
            cur = o["u"] + o["w"] / 2 + 0.002
        if L / 2 - letva_kraj > cur: g.box(V((cur + L / 2 - letva_kraj) / 2, -0.012, 0.062), (L / 2 - letva_kraj - cur, 0.035, 0.12), letva)
    return kit.zavrsi(g, ime, bevel=0.004)

# ---------------- podovi, strop ----------------
def pod_plocice(ime, SX, SY, a=0.5, kit=KIT, m1=None, m2=None):
    g = Gradnja(ime, [T["fuga"]]); rnd = random.Random(1)
    m1 = m1 or T["plocica"]; m2 = m2 or T["plocica2"]
    g.box(V(0, 0, -0.04), (SX, SY, 0.06), T["fuga"])
    nx, ny = int(round(SX / a)), int(round(SY / a))
    for i in range(nx):
        for j in range(ny):
            g.box(V(-SX / 2 + (i + 0.5) * SX / nx, -SY / 2 + (j + 0.5) * SY / ny, -0.005), (SX / nx - 0.012, SY / ny - 0.012, 0.012),
                  m1 if rnd.random() < 0.75 else m2)
    return kit.zavrsi(g, ime, bevel=0.0)

def pod_daske(ime, SX, SY, w=0.22, kit=KIT, seed=2, os_="x"):
    g = Gradnja(ime, [T["daska1"]]); rnd = random.Random(seed)
    g.box(V(0, 0, -0.05), (SX, SY, 0.06), T["daska2"])
    A, B = (SX, SY) if os_ == "x" else (SY, SX)
    n = int(B / w)
    for i in range(n):
        b = -B / 2 + (i + 0.5) * B / n; a = -A / 2 - rnd.uniform(0, 1.5)
        while a < A / 2:
            L = rnd.uniform(1.4, 2.6); a0, a1 = max(a, -A / 2), min(a + L, A / 2)
            c = ((a0 + a1) / 2, b) if os_ == "x" else (b, (a0 + a1) / 2)
            s = (a1 - a0 - 0.006, B / n - 0.006) if os_ == "x" else (B / n - 0.006, a1 - a0 - 0.006)
            g.box(V(c[0], c[1], -0.01), (s[0], s[1], 0.02), rnd.choice((T["daska1"], T["daska2"], T["daska3"])))
            a += L
    return kit.zavrsi(g, ime, bevel=0.002)

def strop(ime, SX, SY, H, svjetla=(), kit=KIT, panel=(0.9, 0.9)):
    ms = M("Strop", "#F7E6CC", 0.9, emit=0.45)
    g = Gradnja(ime, [ms])
    g.box(V(0, 0, H + 0.06), (SX + 0.3, SY, 0.12), ms)
    for (x, y) in svjetla:
        g.box(V(x, y, H - 0.02), (panel[0] + 0.08, panel[1] + 0.08, 0.04), T["siva"])
        g.box(V(x, y, H - 0.045), (panel[0], panel[1], 0.02), T["svjetlo"])
    return kit.zavrsi(g, ime, bevel=0.0)

# ---------------- zajednički namještaj ----------------
def drvce_tegla(ime="IN_DrvceTegla", h=1.5, seed=3, kit=KIT):
    """drvce u bijeloj tegli (topijar)"""
    g = Gradnja(ime, [T["porculan"]]); rnd = random.Random(seed)
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.19, 0.0), (0.23, 0.42), (0.25, 0.44), (0.25, 0.46), (0.0, 0.46)], T["porculan"], seg=16, smooth=False)
    g.cyl(V(0, 0, 0.453), 0.22, 0.02, T["zemlja"], seg=16)                                  # 3 mm iznad ruba tegle
    g.cyl(V(0, 0, 0.46 + (h - 0.46) * 0.35), 0.035, (h - 0.46) * 0.7, T["deblo"], seg=8)
    r = (h - 0.46) * 0.32
    ico(g, V(0, 0, h - r), r, [T["list"], T["list2"]], rnd, trz=0.1)
    ico(g, V(r * 0.45, 0.05, h - r * 1.55), r * 0.62, [T["list"], T["list2"]], rnd, trz=0.1)
    ico(g, V(-r * 0.5, -0.05, h - r * 1.45), r * 0.6, [T["list"], T["list3"]], rnd, trz=0.1)
    return kit.zavrsi(g, ime, bevel=0.0)

def grm_tegla(ime="IN_GrmTegla", r=0.32, seed=5, kit=KIT, kocka=False, boja_tegle=None):
    g = Gradnja(ime, [T["porculan"]]); rnd = random.Random(seed); mt = boja_tegle or T["porculan"]
    if kocka: g.box(V(0, 0, 0.3), (0.62, 0.62, 0.6), mt)
    else: g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.2, 0.0), (0.24, 0.45), (0.0, 0.45)], mt, seg=14, smooth=False)
    z = 0.6 if kocka else 0.45
    if kocka:
        for i in range(7):
            a = i * 0.9; rr = 0.15 if i else 0.0
            ico(g, V(rr * math.cos(a), rr * math.sin(a), z + 0.12 + (0.08 if not i else 0)), 0.16, [T["list"], T["list2"]], rnd, trz=0.1)
    else:
        ico(g, V(0, 0, z + r * 0.8), r, [T["list"], T["list2"]], rnd, trz=0.1)
    return kit.zavrsi(g, ime, bevel=0.0)

def lisnata(ime="IN_Lisnata", seed=7, vis=0.35, kit=KIT, tegla=None):
    """mala lisnata biljka u tegli (za police, stolove)"""
    g = Gradnja(ime, [T["porculan"]]); rnd = random.Random(seed)
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.07, 0.0), (0.09, 0.13), (0.0, 0.13)], tegla or T["porculan"], seg=12, smooth=False)
    for k in range(7):
        a = k * 2.3; r = rnd.uniform(0.05, 0.13); h = rnd.uniform(vis * 0.5, vis)
        g.rod(V(0, 0, 0.12), V(math.cos(a) * r * 0.6, math.sin(a) * r * 0.6, 0.12 + h * 0.8), 0.006, T["list3"], seg=4)
        g.sphere(V(math.cos(a) * r, math.sin(a) * r, 0.12 + h), rnd.uniform(0.05, 0.075), rnd.choice((T["list"], T["list2"])), seg=6, scale=(1.5, 0.5, 0.9), rot=RZ(a))
    return kit.zavrsi(g, ime, bevel=0.0)

def visece(ime="IN_Visece", seed=9, kit=KIT, duz=0.7):
    """viseća biljka (puzavac) u tegli; tegla na z = 0, lišće visi preko ruba prema -y"""
    g = Gradnja(ime, [T["porculan"]]); rnd = random.Random(seed)
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.1, 0.0), (0.13, 0.17), (0.0, 0.17)], T["porculan"], seg=12, smooth=False)
    ico(g, V(0, 0, 0.24), 0.14, [T["list"], T["list2"]], rnd, trz=0.15)
    for k in range(5):
        a = rnd.uniform(-2.6, -0.5) if k < 4 else rnd.uniform(0, 3)
        x, y, z = math.cos(a) * 0.12, math.sin(a) * 0.12, 0.17
        L = rnd.uniform(0.3, duz)
        for s in range(int(L / 0.07)):
            x += math.cos(a) * 0.012; y += math.sin(a) * 0.012; z -= 0.07
            g.sphere(V(x + rnd.uniform(-0.02, 0.02), y, z), 0.04, rnd.choice((T["list"], T["list2"], T["list3"])), seg=5, scale=(1.2, 0.6, 1.0))
    return kit.zavrsi(g, ime, bevel=0.0)

def visilica(ime="IN_Visilica", kabel=0.9, r=0.22, kit=KIT):
    """viseća lampa: vrh kabela na z = 0, sjenilo ispod"""
    g = Gradnja(ime, [T["sjenilo"]])
    g.cyl(V(0, 0, -0.02), 0.06, 0.04, T["drvo_t"], seg=12)
    g.cyl(V(0, 0, -kabel / 2 - 0.001), 0.006, kabel - 0.002, T["crna"], seg=6)          # vrh kabela u kapici
    g.cyl(V(0, 0, -kabel - 0.02), 0.03, 0.06, T["drvo_t"], seg=10)
    g.lathe(V(0, 0, -kabel - 0.05), [(0.0, 0.0), (0.04, 0.0), (r * 0.6, -0.06), (r, -0.16), (r, -0.18), (0.0, -0.18)], T["sjenilo"], seg=20, smooth=False)
    return kit.zavrsi(g, ime, bevel=0.0)

def slika(ime="IN_Slika", w=0.7, h=0.55, kit=KIT, motiv="brijeg"):
    """uokvirena slika; zid na y = 0, lice prema -y; središte na z = 0"""
    g = Gradnja(ime, [T["drvo"]])
    g.box(V(0, -0.02, 0), (w, 0.035, h), T["drvo"]); g.box(V(0, -0.038, 0), (w - 0.07, 0.005, h - 0.07), T["pejzaz_n"])
    iw, ih = w - 0.07, h - 0.07
    for k in range(6):
        x0 = -iw / 2 + iw * k / 6
        z = -ih / 2 + ih * (0.32 + 0.18 * math.sin(k / 5 * math.pi))
        g.box(V(x0 + iw / 12, -0.041, (-ih / 2 + z) / 2), (iw / 6 + 0.002, 0.004, z + ih / 2), T["pejzaz_b"])
    g.box(V(-iw * 0.15, -0.043, -ih * 0.32), (iw * 0.7, 0.004, ih * 0.3), T["pejzaz_b2"])
    if motiv == "dvorac":
        g.box(V(-iw * 0.1, -0.045, 0.02), (0.12, 0.004, 0.12), T["bijela"]); g.box(V(-iw * 0.1, -0.046, 0.1), (0.13, 0.004, 0.05), T["tulipan_c"])
    g.box(V(iw * 0.25, -0.042, ih * 0.3), (0.14, 0.004, 0.05), T["bijela"])                     # oblak
    return kit.zavrsi(g, ime, bevel=0.003)

def vaza_tulipani(ime="IN_VazaTulipani", boja="z", kit=KIT, n=5):
    g = Gradnja(ime, [T["porculan"]]); rnd = random.Random(len(ime))
    m = {"z": T["tulipan_z"], "c": T["tulipan_c"], "b": T["tulipan_b"]}[boja]
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.04, 0.0), (0.06, 0.06), (0.05, 0.12), (0.035, 0.15), (0.04, 0.17), (0.0, 0.17)], T["porculan"], seg=16)
    for k in range(n):
        a = k * 2 * math.pi / n + rnd.uniform(-0.3, 0.3); r = 0.05 if k else 0.0
        top = V(math.cos(a) * r, math.sin(a) * r, 0.3 + rnd.uniform(-0.03, 0.03))
        g.rod(V(0, 0, 0.14), top, 0.005, T["list3"], seg=4)
        g.lathe(top + V(0, 0, -0.01), [(0.0, 0.0), (0.025, 0.01), (0.03, 0.04), (0.02, 0.065), (0.0, 0.05)], m, seg=8, smooth=False)
        g.sphere(top + V(0.02 * math.cos(a), 0.02 * math.sin(a), -0.08), 0.025, T["list2"], seg=5, scale=(1, 0.4, 2.2), rot=RZ(a))
    return kit.zavrsi(g, ime, bevel=0.0)

def salica(g, c, rot=0.0, tanjuric=True, kava=True):
    c = V(*c)
    if tanjuric: g.cyl(c + V(0, 0, 0.005), 0.065, 0.01, T["porculan"], seg=16)
    g.lathe(c + V(0, 0, 0.01), [(0.0, 0.0), (0.03, 0.0), (0.042, 0.06), (0.044, 0.075), (0.0, 0.075)], T["porculan"], seg=14)
    if kava: g.cyl(c + V(0, 0, 0.078), 0.038, 0.004, M("Kava", "#5A341E", 0.3), seg=14)
    r3 = RZ(rot).to_3x3()
    g.torus(c + r3 @ V(0.05, 0, 0.045), 0.017, 0.005, T["porculan"], axis="y", seg=10, rseg=5)

def otiraC(ime="IN_Otirac", kit=KIT):
    g = Gradnja(ime, [T["drvo"]])
    g.box(V(0, 0, 0.008), (1.0, 0.6, 0.016), M("Otirac", "#B87842", 0.95))
    for i in range(-6, 7): g.box(V(i * 0.07, 0, 0.017), (0.025, 0.5, 0.004), M("OtiracTamni", "#9A6233", 0.95))
    return kit.zavrsi(g, ime, bevel=0.0)

def tepih(ime, w, d, m1, m2, kit=KIT, rub=0.12):
    g = Gradnja(ime, [m1])
    g.box(V(0, 0, 0.007), (w, d, 0.012), m2); g.box(V(0, 0, 0.0095), (w - 2 * rub, d - 2 * rub, 0.012), m1)   # dno 1 mm iznad poda (noge namještaja)
    return kit.zavrsi(g, ime, bevel=0.0)

def stol_blagovaonski(ime="IN_StolBlag", L=1.5, W=0.85, kit=KIT, trkac=None, voce=True):
    g = Gradnja(ime, [T["drvo"]])
    g.box(V(0, 0, 0.75), (L, W, 0.05), T["drvo"])
    g.box(V(0, 0, 0.68), (L - 0.12, W - 0.12, 0.1), T["drvo"])
    for sx in (1, -1):
        for sy in (1, -1): g.box(V(sx * (L / 2 - 0.08), sy * (W / 2 - 0.08), 0.36), (0.07, 0.07, 0.72), T["drvo"])
    if trkac:
        m1, m2 = trkac
        g.box(V(0, 0, 0.778), (0.38, W + 0.16, 0.006), m1)
        for s in (1, -1): g.box(V(s * 0.12, 0, 0.782), (0.04, W + 0.16, 0.004), m2)
        for s in (1, -1): g.box(V(0, s * (W / 2 + 0.08), 0.7), (0.38, 0.006, 0.16), m1)
    if voce:
        g.lathe(V(0, 0, 0.78), [(0.0, 0.0), (0.08, 0.0), (0.16, 0.08), (0.15, 0.085), (0.0, 0.02)], T["porculan"], seg=20)
        rnd = random.Random(2)
        for k, m in enumerate((T["tulipan_c"], T["list2"], T["tulipan_z"], M("Narancasta", "#F08A2C", 0.5), T["tulipan_c"])):
            a = k * 1.3
            g.sphere(V(0.07 * math.cos(a), 0.07 * math.sin(a), 0.87 + (0.03 if k == 4 else 0)), 0.045, m, seg=8)
        g.sphere(V(-0.06, 0.04, 0.9), 0.03, T["tulipan_z"], seg=6, scale=(2.4, 0.8, 0.8), rot=RZ(0.6))
    return kit.zavrsi(g, ime, bevel=0.01)

def stolica_drvena(ime="IN_StolicaDrv", sjedalo=None, kit=KIT, noge=None):
    """stolica s drvenim okvirom i obloženim sjedalom/naslonom; lice prema -y, naslon na +y"""
    ms = sjedalo or T["drvo"]; mn = noge or T["drvo"]
    g = Gradnja(ime, [T["drvo"]])
    for sx in (1, -1):
        for sy in (1, -1): g.box(V(sx * 0.19, sy * 0.19, 0.22), (0.045, 0.045, 0.44), mn)
        g.box(V(sx * 0.19, 0.2, 0.7), (0.045, 0.045, 0.52), mn, rot=RX(math.radians(-5)))
    g.box(V(0, 0, 0.46), (0.46, 0.46, 0.05), T["drvo"]); g.box(V(0, -0.01, 0.495), (0.42, 0.4, 0.03), ms)
    g.box(V(0, 0.22, 0.82), (0.42, 0.05, 0.26), ms, rot=RX(math.radians(-5)))
    if sjedalo is None: g.box(V(0, 0.215, 0.6), (0.4, 0.035, 0.08), T["drvo"])
    return kit.zavrsi(g, ime, bevel=0.012)

def izgradi_kit():
    drvce_tegla(); drvce_tegla("IN_DrvceTegla_Malo", 1.1, 4); grm_tegla(); grm_tegla("IN_GrmKocka", kocka=True, seed=6)
    lisnata(); lisnata("IN_Lisnata_2", 8, 0.45); visece(); visece("IN_Visece_Dugo", 10, duz=1.1)
    visilica(); visilica("IN_Visilica_Kratka", 0.5); slika(); slika("IN_Slika_Mala", 0.45, 0.4); slika("IN_Slika_Dvorac", 0.5, 0.6, motiv="dvorac")
    vaza_tulipani(); vaza_tulipani("IN_VazaTulipani_B", "b"); vaza_tulipani("IN_VazaTulipani_C", "c")
    otiraC(); stol_blagovaonski(); stolica_drvena()
    KIT.iskljuci()

# ---------------- pomoć za scene ----------------
def svjetlo_area(k, ime, loc, e=40, s=1.2, boja=(1.0, 0.95, 0.86)):
    ld = bpy.data.lights.new(ime, "AREA"); ld.energy = e; ld.size = s * MJ; ld.color = boja
    lo = bpy.data.objects.new(ime, ld); k.objects.link(lo); lo.location = V(*loc) * MJ
    return lo

def vani_ulica(SU, k, y0, x0=-25, x1=25, seed=1, kuce=True, z=0.0):
    """jednostavan pogled kroz prozor: travnjak, pločnik, cesta, kuće i drveće počevši od y0 (stvarni metri)"""
    I = SU.I
    P.tlo(k, 300, "#86C255", ime="Vani_Tlo_" + k.name, loc=(0, y0 * MJ + 150, z - 0.02))
    rnd = random.Random(seed)
    if kuce:
        x = x0
        while x < x1:
            ime = rnd.choice(["UL_Kuca_Krem", "UL_Kuca_Roza", "UL_Kuca_Zuta", "UL_Kuca_Plava"]); w = UL.SIRINE[ime]
            I(k, ime, x + w / 2, y0 + 16, z + 0.15, math.pi); x += w + UL.RAZMAK_KUCA + rnd.choice((0.0, 2.7))
    for xx in range(int(x0), int(x1), 9):
        I(k, rnd.choice(["PR_Drvo_Okruglo_1", "PR_Drvo_Okruglo_2", "PR_Drvo_Okruglo_3"]), xx + 4, y0 + 4.5, z)
    P.rasprsi(["PR_Trava_1", "PR_Cvjetici_Bijeli", "PR_Tulipani_Crveni", "PR_Tulipani_Zuti"], k, (x0 * MJ, x1 * MJ, (y0 + 1) * MJ, (y0 + 8) * MJ), 80, seed + 3)
    P.rasprsi(["PR_Drvo_Cunj_1", "PR_Drvo_Okruglo_2"], k, (x0 * 2 * MJ, x1 * 2 * MJ, (y0 + 26) * MJ, (y0 + 60) * MJ), 30, seed + 4, (0.9, 1.3), razmak=3.5)
    P.brijeg("Vani_Brijeg_" + k.name, k, 140, 30, 10, "#A9D282", seed + 80, loc=(0, (y0 + 70) * MJ, z - 0.1))

def prigusi_nebo(scn, f=0.35):
    """u unutarnjim scenama nebo slabije osvjetljava prostor (inače zidovi postanu sivoplavi); kamera i dalje vidi isto nebo"""
    w = scn.world
    if not (w and w.use_nodes): return
    nt = w.node_tree
    if "IN_Mix" in nt.nodes: return
    out = [n for n in nt.nodes if n.type == "OUTPUT_WORLD"][0]
    src = out.inputs["Surface"].links[0].from_socket
    lp = nt.nodes.new("ShaderNodeLightPath")
    crno = nt.nodes.new("ShaderNodeBackground"); crno.inputs["Color"].default_value = (0, 0, 0, 1)
    slab = nt.nodes.new("ShaderNodeMixShader"); slab.inputs[0].default_value = 1 - f
    nt.links.new(src, slab.inputs[1]); nt.links.new(crno.outputs[0], slab.inputs[2])
    mx = nt.nodes.new("ShaderNodeMixShader"); mx.name = "IN_Mix"
    nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    nt.links.new(slab.outputs[0], mx.inputs[1]); nt.links.new(src, mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])

def staklo_cisto():
    """prozirnije staklo za velike staklene stijene (manje izmaglice)"""
    m = bpy.data.materials.get("IN_StakloCisto")
    if m: return m
    m = UL.staklo_prozirno().copy(); m.name = "IN_StakloCisto"
    m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.08
    m.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0.3
    return m

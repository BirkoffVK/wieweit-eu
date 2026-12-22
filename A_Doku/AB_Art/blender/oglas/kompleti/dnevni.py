# KOMPLET - dnevni boravak (scena SC_05_Living_Room), proceduralno.
# Kolekcije u "DB_Kit" (stvarni metri, objekt skale MJ). Soba: x od -SX/2 do SX/2, y od -SY/2 (otvorena strana, kamera)
# do SY/2 (stražnji zid s prozorom), pod na z = 0. Zidovi su zasebni dijelovi (stražnji, lijevi, desni) pa se mogu sakriti.
import bpy, math, random, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import ulica as UL, kolodvor as K, priroda as P
from vozila_lib import mat, Gradnja
MJ = UL.MJ
V = lambda x, y, z: Vector((x, y, z))
RX, RY, RZ = K.RX, K.RY, K.RZ
M = lambda name, hexcol, rough=0.7, **kw: mat("DB_" + name, hexcol, rough, **kw)

SX, SY, H = 6.0, 4.6, 2.75
PX, PW, PZ0, PZ1 = 0.6, 2.2, 0.85, 2.25           # prozor u stražnjem zidu: središte x, širina, donji/gornji rub

T = dict(
    zid=M("Zid", "#F1E4CC", 0.9), zid2=M("ZidAkcent", "#B9D3C2", 0.9), letva=M("Letva", "#FAF4EA", 0.6),
    pod1=M("Pod1", "#C9955E", 0.55), pod2=M("Pod2", "#BB8752", 0.55), pod3=M("Pod3", "#D4A26C", 0.55),
    okvir=M("OkvirProzora", "#FAF7F0", 0.5), zav=M("Zavjesa", "#E9B98F", 0.85), sipka=M("Sipka", "#6B4A2E", 0.5),
    kauc=M("Kauc", "#5B7FA8", 0.85), kauc_t=M("KaucTamni", "#4C6C92", 0.85), jas1=M("Jastuk1", "#F2C14E", 0.8),
    jas2=M("Jastuk2", "#E07A5F", 0.8), jas3=M("Jastuk3", "#F4EBDD", 0.8), deka=M("Deka", "#C8553D", 0.85),
    fotelja=M("Fotelja", "#D9895B", 0.85), drvo=M("Drvo", "#8A5A35", 0.55), drvo_s=M("DrvoSvijetlo", "#D7B07E", 0.55),
    bijela=M("Bijela", "#F5F2EA", 0.5), crna=M("Crna", "#24272B", 0.4), ekran=M("Ekran", "#1C2633", 0.25),
    tepih=M("Tepih", "#E8D5B5", 0.95), tepih2=M("TepihRub", "#B0533C", 0.95), mesing=M("Mesing", "#C9A24A", 0.35, metal=0.8),
    sjenilo=M("Sjenilo", "#FFF1D6", 0.8, emit=1.5), zemlja=M("Zemlja", "#5A3E2B", 0.9), list=M("List", "#4E9A45", 0.7),
    list2=M("List2", "#69B35A", 0.7), tegla=M("Tegla", "#D06E4A", 0.6), slika1=M("Slika1", "#7FB3D5", 0.7),
    slika2=M("Slika2", "#F0C86A", 0.7), slika3=M("Slika3", "#8CC084", 0.7), slika4=M("Slika4", "#E58F6E", 0.7),
)
KNJIGE = [M("Knjiga%d" % i, c, 0.7) for i, c in enumerate(("#C0392B", "#2E86C1", "#F1C40F", "#27AE60", "#8E44AD", "#E67E22", "#ECE3D0", "#34495E"))]
T["staklo"] = UL.staklo_prozirno()

def kit():
    k = bpy.data.collections.get("DB_Kit")
    if k is None:
        k = bpy.data.collections.new("DB_Kit"); bpy.context.scene.collection.children.link(k)
    return k
def predmet(ime):
    k = bpy.data.collections.get(ime)
    if k:
        for o in list(k.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        k = bpy.data.collections.new(ime); kit().children.link(k)
    return k
def zavrsi(g, ime, bevel=0.01, segs=2):
    k = predmet(ime); o = g.obj(None, k, bevel=bevel, segs=segs); o.name = ime; o.scale = (MJ, MJ, MJ)
    return o

# =============== SOBA ===============
def pod(ime="DB_Pod"):
    g = Gradnja(ime, [T["pod1"]]); rnd = random.Random(2); w = 0.2
    n = int(SX / w)
    for i in range(n):
        x = -SX / 2 + (i + 0.5) * w; y = -SY / 2
        while y < SY / 2:
            L = min(rnd.uniform(1.2, 2.4), SY / 2 - y)
            g.box(V(x, y + L / 2, -0.02), (w - 0.006, L - 0.006, 0.04), rnd.choice((T["pod1"], T["pod2"], T["pod3"])))
            y += L
    g.box(V(0, 0, -0.06), (SX, SY, 0.04), T["pod2"])
    return zavrsi(g, ime, bevel=0.003)

def zid_straga(ime="DB_ZidStraga"):
    g = Gradnja(ime, [T["zid"]]); y = SY / 2 + 0.06; t = 0.12
    x0, x1 = PX - PW / 2, PX + PW / 2
    g.box(V((-SX / 2 + x0) / 2, y, H / 2), (x0 + SX / 2, t, H), T["zid"])
    g.box(V((x1 + SX / 2) / 2, y, H / 2), (SX / 2 - x1, t, H), T["zid"])
    g.box(V(PX, y, PZ0 / 2), (PW, t, PZ0), T["zid"]); g.box(V(PX, y, (PZ1 + H) / 2), (PW, t, H - PZ1), T["zid"])
    # prozor: okvir, križ, staklo, klupčica
    for (cx, cz, sx, sz) in ((PX, PZ0 + 0.04, PW, 0.08), (PX, PZ1 - 0.04, PW, 0.08), (x0 + 0.04, (PZ0 + PZ1) / 2, 0.08, PZ1 - PZ0),
                             (x1 - 0.04, (PZ0 + PZ1) / 2, 0.08, PZ1 - PZ0), (PX, (PZ0 + PZ1) / 2, 0.07, PZ1 - PZ0), (PX, PZ0 + (PZ1 - PZ0) * 0.68, PW, 0.06)):
        g.box(V(cx, y - 0.02, cz), (sx, 0.08, sz), T["okvir"])
    g.box(V(PX, y, (PZ0 + PZ1) / 2), (PW - 0.006, 0.01, PZ1 - PZ0 - 0.006), T["staklo"])                # 19. 12.: uvučeno u okvir
    g.box(V(PX, y - 0.12, PZ0 - 0.018), (PW + 0.2, 0.2, 0.04), T["okvir"])                              # klupčica 2 mm iznad zida
    g.box(V(0, y - t / 2 - 0.01, 0.06), (SX, 0.02, 0.12), T["letva"])                       # lajsna
    return zavrsi(g, ime, bevel=0.004)

def zid_bocni(ime="DB_ZidLijevo", boja="zid"):
    """lijevi zid (x = -SX/2), lice prema +x"""
    g = Gradnja(ime, [T[boja]]); x = -SX / 2 - 0.06
    g.box(V(x, 0, H / 2), (0.12, SY + 0.24, H), T[boja])
    g.box(V(x + 0.07, 0, 0.06), (0.02, SY, 0.12), T["letva"])
    return zavrsi(g, ime, bevel=0.0)

def strop(ime="DB_Strop"):
    g = Gradnja(ime, [T["zid"]])
    g.box(V(0, 0.06, H + 0.05), (SX + 0.24, SY + 0.12, 0.1), T["letva"])
    return zavrsi(g, ime, bevel=0.0)

def zavjese(ime="DB_Zavjese", sir=PW):
    """dvije zavjese s naborima i šipka; lokalno x = 0 je središte prozora, zid na y = 0, lice prema -y"""
    g = Gradnja(ime, [T["zav"]])
    g.cyl(V(0, -0.12, PZ1 + 0.18), 0.018, sir + 0.9, T["sipka"], axis="x", seg=10)
    for s in (1, -1): g.sphere(V(s * (sir / 2 + 0.45), -0.12, PZ1 + 0.18), 0.04, T["sipka"], seg=10)
    for s in (1, -1):
        xc = s * (sir / 2 + 0.12)
        for k in range(6):
            g.cyl(V(xc + (k - 2.5) * 0.085, -0.12 + (0.025 if k % 2 else -0.0), (PZ1 + 0.16) / 2 + 0.05), 0.05, PZ1 + 0.06, T["zav"], seg=10)
    return zavrsi(g, ime, bevel=0.0)

# =============== NAMJEŠTAJ ===============
def kauc(ime="DB_Kauc"):
    """trosjed, lice prema -y, sjedi na y od -0.45 do 0.45"""
    g = Gradnja(ime, [T["kauc"]])
    L = 2.2
    g.box(V(0, 0.05, 0.22), (L, 0.85, 0.24), T["kauc_t"])
    for i in range(3):
        g.box(V(-L / 2 + 0.2 + (L - 0.4) / 6 * (2 * i + 1), -0.04, 0.42), ((L - 0.4) / 3 - 0.02, 0.68, 0.16), T["kauc"])
        g.box(V(-L / 2 + 0.2 + (L - 0.4) / 6 * (2 * i + 1), 0.33, 0.72), ((L - 0.4) / 3 - 0.02, 0.2, 0.5), T["kauc"], rot=RX(math.radians(-10)))
    g.box(V(0, 0.42, 0.55), (L, 0.14, 0.7), T["kauc_t"])
    for s in (1, -1): g.box(V(s * (L / 2 - 0.1), 0.02, 0.45), (0.2, 0.9, 0.42), T["kauc_t"])
    for s in (1, -1):
        for yy in (-0.32, 0.38): g.cyl(V(s * (L / 2 - 0.12), yy, 0.05), 0.025, 0.1, T["drvo"], seg=8, r2=0.018)
    g.box(V(-0.62, 0.22, 0.72), (0.4, 0.14, 0.38), T["jas1"], rot=RX(math.radians(-14)) @ RY(math.radians(6)))
    g.box(V(0.66, 0.22, 0.72), (0.38, 0.14, 0.36), T["jas2"], rot=RX(math.radians(-14)) @ RY(math.radians(-8)))
    g.box(V(0.15, 0.24, 0.7), (0.34, 0.13, 0.32), T["jas3"], rot=RX(math.radians(-16)))
    g.box(V(L / 2 - 0.35, -0.052, 0.52), (0.5, 0.694, 0.025), T["deka"], rot=RY(math.radians(4)))      # deka preko ruba
    return zavrsi(g, ime, bevel=0.05, segs=3)

def fotelja(ime="DB_Fotelja"):
    g = Gradnja(ime, [T["fotelja"]])
    g.box(V(0, 0.03, 0.3), (0.72, 0.72, 0.18), T["fotelja"])
    g.box(V(0, -0.05, 0.43), (0.56, 0.58, 0.12), T["fotelja"])
    g.box(V(0, 0.33, 0.68), (0.72, 0.14, 0.66), T["fotelja"], rot=RX(math.radians(-8)))
    for s in (1, -1): g.box(V(s * 0.32, 0.03, 0.52), (0.1, 0.68, 0.24), T["fotelja"])
    for sx in (1, -1):
        for sy in (1, -1): g.cyl(V(sx * 0.28, sy * 0.28, 0.1), 0.022, 0.2, T["drvo"], seg=8, r2=0.015)
    g.box(V(0.02, 0.22, 0.7), (0.34, 0.12, 0.3), T["jas3"], rot=RX(math.radians(-14)))
    return zavrsi(g, ime, bevel=0.05, segs=3)

def stolic(ime="DB_Stolic"):
    # 21. 12. 2026.: FINALNI model je FP008 (bez zdjele, za EP20) (finalni/predmeti/FP008_Stolic.py) - kit ga povezuje; dorada samo tamo, ne ovdje.
    g = Gradnja(ime, [T["drvo_s"]])
    g.box(V(0, 0, 0.42), (1.1, 0.6, 0.05), T["drvo_s"])
    g.box(V(0, 0, 0.14), (1.0, 0.5, 0.025), T["drvo_s"])
    for sx in (1, -1):
        for sy in (1, -1): g.cyl(V(sx * 0.47, sy * 0.24, 0.2), 0.025, 0.4, T["drvo"], seg=8)
    # sitnice: knjige na donjoj polici, zdjela
    for i, (dz, m) in enumerate(((0.0, KNJIGE[1]), (0.03, KNJIGE[6]), (0.06, KNJIGE[0]))):
        g.box(V(-0.25, 0.0, 0.17 + dz), (0.3 - 0.03 * i, 0.22, 0.028), m, rot=RZ(0.1 * i))
    g.lathe(V(0.3, 0.05, 0.445), [(0.0, 0.0), (0.09, 0.0), (0.12, 0.05), (0.11, 0.055), (0.07, 0.01), (0.0, 0.01)], T["tegla"], seg=20)
    for k, m in enumerate((T["jas1"], T["jas2"], T["list2"])):
        g.sphere(V(0.3 + 0.04 * math.cos(k * 2.1), 0.05 + 0.04 * math.sin(k * 2.1), 0.49), 0.035, m, seg=10)
    return zavrsi(g, ime, bevel=0.008)

def polica_knjige(ime="DB_PolicaKnjige", seed=4):
    """regal 1.2 x 0.35 x 2.0, leđa na y = 0.17, lice prema -y"""
    g = Gradnja(ime, [T["drvo_s"]]); rnd = random.Random(seed); W, Dd, Hh = 1.2, 0.35, 2.0
    g.box(V(0, Dd / 2 - 0.01, Hh / 2), (W, 0.02, Hh), T["drvo_s"])
    for s in (1, -1): g.box(V(s * (W / 2 - 0.015), 0, Hh / 2), (0.03, Dd, Hh), T["drvo_s"])
    for z in (0.0, 0.42, 0.82, 1.22, 1.62, 1.97): g.box(V(0, 0, z + 0.015), (W, Dd, 0.03), T["drvo_s"])
    for z in (0.03, 0.45, 0.85, 1.25, 1.65):
        x = -W / 2 + 0.05
        while x < W / 2 - 0.12:
            if rnd.random() < 0.12:                                                             # vaza / predmet
                g.lathe(V(x + 0.07, 0, z), [(0.0, 0.0), (0.05, 0.0), (0.06, 0.1), (0.03, 0.18), (0.035, 0.22), (0.0, 0.22)], rnd.choice((T["tegla"], T["bijela"], T["zid2"])), seg=14)
                x += 0.18; continue
            if rnd.random() < 0.1:                                                              # položeni snop
                for k in range(3): g.box(V(x + 0.11, 0, z + 0.016 + k * 0.032), (0.22, 0.24, 0.03), rnd.choice(KNJIGE))
                x += 0.26; continue
            n = rnd.randint(3, 8)
            for k in range(n):
                t = rnd.uniform(0.025, 0.05); h = rnd.uniform(0.24, 0.34)
                if x + t > W / 2 - 0.05: break
                nag = math.radians(8) if (k == n - 1 and rnd.random() < 0.3) else 0.0
                g.box(V(x + t / 2, 0.0, z + h / 2), (t, rnd.uniform(0.2, 0.26), h), rnd.choice(KNJIGE), rot=RY(nag))
                x += t + 0.003
            x += rnd.uniform(0.02, 0.08)
    return zavrsi(g, ime, bevel=0.004)

def tv_komoda(ime="DB_TVKomoda"):
    """niska komoda s TV-om; leđa na y = 0.2, lice prema -y"""
    g = Gradnja(ime, [T["bijela"]])
    g.box(V(0, 0, 0.3), (1.6, 0.42, 0.44), T["bijela"])
    for s in (1, -1):
        g.box(V(s * 0.4, -0.212, 0.3), (0.76, 0.01, 0.38), T["drvo_s"])
        g.box(V(s * 0.08, -0.225, 0.36), (0.02, 0.02, 0.12), T["mesing"])
    for sx in (1, -1):
        for sy in (1, -1): g.cyl(V(sx * 0.72, sy * 0.15, 0.04), 0.02, 0.08, T["drvo"], seg=8)
    g.box(V(0, 0.0, 0.535), (0.3, 0.18, 0.03), T["crna"]); g.box(V(0, 0.02, 0.6), (0.05, 0.04, 0.12), T["crna"])
    g.box(V(0, 0.03, 0.93), (1.25, 0.05, 0.72), T["crna"]); g.box(V(0, 0.003, 0.93), (1.19, 0.01, 0.66), T["ekran"])
    g.lathe(V(0.66, 0, 0.52), [(0.0, 0.0), (0.07, 0.0), (0.08, 0.12), (0.06, 0.16), (0.0, 0.16)], T["tegla"], seg=14)   # tegla sa sukulentom
    for k in range(5): g.sphere(V(0.66 + 0.035 * math.cos(k * 1.26), 0.035 * math.sin(k * 1.26), 0.7), 0.045, T["list2"], seg=8, scale=(1, 1, 1.5))
    return zavrsi(g, ime, bevel=0.01)

def lampa(ime="DB_Lampa"):
    g = Gradnja(ime, [T["mesing"]])
    g.cyl(V(0, 0, 0.015), 0.16, 0.03, T["crna"], seg=20)
    g.cyl(V(0, 0, 0.8), 0.014, 1.55, T["mesing"], seg=10)
    g.cyl(V(0, 0, 1.6), 0.24, 0.3, T["sjenilo"], seg=24, r2=0.16)
    return zavrsi(g, ime, bevel=0.004)

def tepih(ime="DB_Tepih"):
    g = Gradnja(ime, [T["tepih"]])
    g.box(V(0, 0, 0.007), (2.6, 1.8, 0.012), T["tepih2"])                                # dno 1 mm iznad poda
    g.box(V(0, 0, 0.011), (2.4, 1.6, 0.012), T["tepih"])
    for i in range(-5, 6):
        g.box(V(i * 0.2, 0, 0.0135), (0.05, 1.3, 0.012), T["tepih2"] if i % 2 else T["jas1"])
    return zavrsi(g, ime, bevel=0.0)

def biljka(ime="DB_Biljka", seed=1, vis=1.1):
    g = Gradnja(ime, [T["list"]]); rnd = random.Random(seed)
    # tegla je šuplja (rub 2 cm), zemlja 2 cm ispod ruba - nijedna ploha ne leži u istoj ravnini (bez z-fightinga)
    g.lathe(V(0, 0, 0), [(0.0, 0.0), (0.13, 0.0), (0.17, 0.32), (0.19, 0.34), (0.19, 0.36), (0.165, 0.36), (0.155, 0.30), (0.0, 0.30)], T["tegla"], seg=18)
    g.cyl(V(0, 0, 0.33), 0.158, 0.02, T["zemlja"], seg=18)
    for k in range(9):
        a = k * 2.4 + rnd.uniform(-0.3, 0.3); r = rnd.uniform(0.1, 0.35); h = rnd.uniform(0.5, vis)
        lr = rnd.uniform(0.11, 0.17); c = V(math.cos(a) * r, math.sin(a) * r, 0.36 + h)
        # grančica iz zemlje do sredine lista (kraj skriven u listu), blago savijena prema van
        p0 = V(0, 0, 0.33); pm = V(math.cos(a) * r * 0.35, math.sin(a) * r * 0.35, 0.36 + h * 0.6)
        g.rod(p0, pm, 0.012, T["list"], seg=5); g.sphere(pm, 0.012, T["list"], seg=6)
        g.rod(pm, c, 0.011, T["list"], seg=5)
        g.sphere(c, lr, rnd.choice((T["list"], T["list2"])), seg=8, scale=(1.4, 0.5, 0.9), rot=RZ(a))
    return zavrsi(g, ime, bevel=0.0)

def slike(ime="DB_Slike"):
    """galerija slika na zidu; zid na y = 0, lice prema -y; središte na z = 1.6"""
    g = Gradnja(ime, [T["drvo"]])
    for (x, z, w, h, m) in ((-0.55, 1.65, 0.6, 0.45, T["slika1"]), (0.15, 1.75, 0.45, 0.6, T["slika2"]), (0.15, 1.3, 0.45, 0.22, T["slika3"]), (-0.55, 1.25, 0.3, 0.25, T["slika4"])):
        g.box(V(x, -0.02, z), (w, 0.03, h), T["drvo"]); g.box(V(x, -0.037, z), (w - 0.06, 0.005, h - 0.06), T["bijela"])
        g.box(V(x, -0.04, z), (w - 0.14, 0.005, h - 0.14), m)
        g.box(V(x - (w - 0.14) * 0.1, -0.043, z - (h - 0.14) * 0.15), ((w - 0.14) * 0.5, 0.003, (h - 0.14) * 0.35), T["list"] if m is not T["slika3"] else T["jas1"])
    return zavrsi(g, ime, bevel=0.004)

def sat_zid(ime="DB_Sat"):
    g = Gradnja(ime, [T["bijela"]])
    g.cyl(V(0, -0.02, 0), 0.17, 0.04, T["drvo"], axis="y", seg=28); g.cyl(V(0, -0.042, 0), 0.15, 0.005, T["bijela"], axis="y", seg=28)
    g.box(V(0.03, -0.047, 0.05), (0.012, 0.004, 0.11), T["crna"], rot=RY(math.radians(-30)))
    g.box(V(0.05, -0.048, -0.02), (0.01, 0.004, 0.13), T["crna"], rot=RY(math.radians(-110)))
    return zavrsi(g, ime, bevel=0.002)

def izgradi_kit():
    pod(); zid_straga(); zid_bocni(); zid_bocni("DB_ZidDesno_Akcent", "zid2"); strop(); zavjese()
    kauc(); fotelja(); stolic(); polica_knjige(); tv_komoda(); lampa(); tepih(); biljka(); biljka("DB_Biljka_Mala", 3, 0.6); slike(); sat_zid()
    for lc in bpy.context.view_layer.layer_collection.children:
        if lc.name == "DB_Kit": lc.exclude = True

# =============== SCENA SC_05 ===============
def sc05():
    import scene_ulica as SU
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "DB_Kit" not in bpy.data.collections: izgradi_kit()
    import uredjaji as UJ
    if "EK_Kit" not in bpy.data.collections: UJ.izgradi_kit()
    UJ.ekran_tv()
    scn = SU.nova_scena("SC_05_Living_Room")
    k = SU.kol(scn, "SC05_Soba"); kp = SU.kol(scn, "SC05_Namjestaj"); kk = SU.kol(scn, "SC05_Kamere_Svjetlo"); kv = SU.kol(scn, "SC05_Vrt")
    I = SU.I
    SU.sunce(kk, rz=200, rx=58, e=4.0)                                                         # sunce kroz prozor (sa stražnje strane)
    I(k, "DB_Pod", 0, 0); I(k, "DB_ZidStraga", 0, 0); I(k, "DB_ZidLijevo", 0, 0); I(k, "DB_ZidDesno_Akcent", 0, 0, 0, math.pi)
    I(k, "DB_Strop", 0, 0); I(k, "DB_Zavjese", PX, SY / 2)
    I(kp, "DB_Tepih", -0.3, -0.2)
    # raspored: kauč uz lijevi zid licem prema desno (+x), TV uz desni zid, fotelja uz prozor, polica straga lijevo
    I(kp, "DB_Kauc", -SX / 2 + 0.55, -0.2, 0, math.pi / 2)
    I(kp, "DB_Stolic", -0.6, -0.2, 0, math.pi / 2)
    I(kp, "DB_Fotelja", 0.7, 1.05, 0, math.pi + 0.5)
    I(kp, "DB_TVKomoda", SX / 2 - 0.25, -0.2, 0, -math.pi / 2)
    I(kp, "DB_PolicaKnjige", -1.7, SY / 2 - 0.2, 0)
    I(kp, "DB_Lampa", -SX / 2 + 0.4, 1.25, 0)
    I(kp, "DB_Biljka", 2.3, SY / 2 - 0.4, 0); I(kp, "DB_Biljka_Mala", -SX / 2 + 0.35, -1.6, 0, 1.0)
    I(kp, "DB_Slike", -SX / 2, -0.2, 0, math.pi / 2)
    I(kp, "DB_Sat", SX / 2, -0.2, 2.05, -math.pi / 2)
    I(kp, "UL_Salica", -0.45, -0.05, 0.445); I(kp, "UL_Salica", -0.75, -0.4, 0.445, 2.0)
    I(kp, "EK_Telefon", -0.5, -0.52, 0.445, 0.4); I(kp, "EK_Tablet_Lezi", -SX / 2 + 0.65, -0.75, 0.5, math.pi / 2 + 0.25)
    for x in (-1.0, 1.5):
        ld = bpy.data.lights.new("SC05_Svjetlo_%d" % int(x * 10), "AREA"); ld.energy = 45; ld.size = 1.5 * MJ; ld.color = (1.0, 0.93, 0.82)
        lo = bpy.data.objects.new(ld.name, ld); kk.objects.link(lo); lo.location = (x * MJ, 0, (H - 0.1) * MJ)
    lp = bpy.data.lights.new("SC05_Lampa", "POINT"); lp.energy = 25; lp.color = (1.0, 0.85, 0.6); lp.shadow_soft_size = 0.1
    lo = bpy.data.objects.new("SC05_Lampa", lp); kk.objects.link(lo); lo.location = ((-SX / 2 + 0.4) * MJ, 1.25 * MJ, 1.55 * MJ)
    # vrt iza prozora
    P.tlo(kv, 400, "#86C255", ime="SC05_Tlo", loc=(0, SY / 2 * MJ + 200, -0.03))
    I(kv, "PR_Drvo_Okruglo_1", PX + 2.5, SY / 2 + 6, 0); I(kv, "PR_Drvo_Okruglo_2", PX - 4, SY / 2 + 9, 0)
    I(kv, "PR_Grm_Cvjetni_1", PX - 0.5, SY / 2 + 2.5, 0); I(kv, "PR_Grm_1", PX + 1.6, SY / 2 + 3, 0)
    P.rasprsi(["PR_Tulipani_Crveni", "PR_Tulipani_Zuti", "PR_Cvjetici_Bijeli", "PR_Trava_1"], kv, (-6 * MJ, 7 * MJ, (SY / 2 + 1.5) * MJ, (SY / 2 + 5) * MJ), 90, 8)
    P.rasprsi(["PR_Drvo_Cunj_1", "PR_Drvo_Okruglo_3", "PR_Drvo_Okruglo_1"], kv, (-25 * MJ, 25 * MJ, (SY / 2 + 12) * MJ, 40 * MJ), 25, 9, (0.9, 1.3), razmak=3.5)
    P.instanca("UL_Kuca_Zuta", kv, ((PX + 9) * MJ, (SY / 2 + 16) * MJ, 0), math.pi + 0.3, 1.0)
    P.brijeg("SC05_Brijeg", kv, 120, 30, 8, "#A9D282", 81, loc=(0, 45, -0.1))
    P.instanca("PR_Oblak_1", kv, (5, 60, 18), 0.0, 1.5)
    lk = SU.lik(kk, 106, (1.3, 0.3, 0.0), -0.7)
    SU.kamera(kk, "CAM_16x9_SC05_Soba", (0.3, -SY / 2 - 2.4, 1.7), (0.0, 0.6, 0.9), 20, "16x9")
    SU.kamera(kk, "CAM_16x9_SC05_Kauc", (1.9, -1.5, 1.3), (-SX / 2 + 0.6, -0.1, 0.8), 24, "16x9")
    SU.kamera(kk, "CAM_9x16_SC05_Soba", (0.2, -SY / 2 - 0.9, 1.45), (-0.2, 0.8, 0.8), 18, "9x16")
    SU.kamera(kk, "CAM_9x16_SC05_Prozor", (-0.8, -1.2, 1.35), (PX, SY / 2, 1.2), 22, "9x16")
    SU.kamera(kk, "CAM_16x9_SC05_TV", (-1.6, -0.55, 1.2), (SX / 2, -0.2, 0.92), 30, "16x9")
    SU.kamera(kk, "CAM_9x16_SC05_Telefon", (-0.5, -1.05, 0.95), (-0.5, -0.45, 0.45), 30, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC05_Soba"]
    return {"lik": str(lk)}

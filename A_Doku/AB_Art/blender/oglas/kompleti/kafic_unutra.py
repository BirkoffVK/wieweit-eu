# SC_06_Cafe_Interior - kafić iznutra. Kit KU_Kit (šank, aparat za kavu, vitrina, police, klupa uz prozor,
# stol, stolica, ostava iza luka, tenda izvana). Soba: x od -5 do 5, y od -4 (otvorena strana, kamera) do 4, H 3.2.
# Lijevi zid (x = -5): ulazna vrata i tri lučna prozora prema ulici; stražnji zid: lučni prolaz u ostavu; desno šank.
import bpy, math, random, sys
from mathutils import Vector
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
if D not in sys.path: sys.path.insert(0, D)
import interijer as IN
from interijer import T, V, RX, RY, RZ, MJ, M, ico
from vozila_lib import Gradnja
KIT = IN.Kit("KU_Kit")
SX, SY, H = 10.0, 8.0, 3.2
PROZORI = (-0.9, 1.0, 2.9)                       # središta prozora na lijevom zidu (svijet y)
VRATA_Y = -2.8
PROLAZ_X = 0.4

U = dict(
    zelena_t=M("KU_KlupaZelena", "#5E9A58", 0.8), krem=M("KU_JastukKrem", "#F6EBD3", 0.8), zuti=M("KU_JastukZuti", "#F3C84E", 0.8),
    aparat=M("KU_Aparat", "#7FA968", 0.4), krom=M("KU_Krom", "#D4D8DC", 0.2, metal=0.9), karton=M("KU_Karton", "#D7B07A", 0.85),
    kroasan=M("KU_Kroasan", "#D99543", 0.6), muffin=M("KU_Muffin", "#C98A4B", 0.7), muffin_t=M("KU_MuffinVrh", "#8B5A32", 0.7),
    pult=M("KU_Pult", "#C48A55", 0.5), pult_t=M("KU_PultTamni", "#B07946", 0.5), metal=M("KU_Regal", "#6E747B", 0.5, metal=0.5),
    tenda1=M("KU_Tenda1", "#E2654F", 0.7), tenda2=M("KU_Tenda2", "#F7EBD2", 0.7), staklenka=M("KU_Staklenka", "#E9E4DA", 0.4),
)

def sank(ime="KU_Sank", L=4.6):
    """pult s pločama na licu; lice prema -y, dužina po x; radna ploča na 1.05"""
    # 21. 12. 2026.: FINALNI model je FP006 (finalni/predmeti/FP006_Sank.py) - kit ga povezuje; dorada samo tamo, ne ovdje.
    g = Gradnja(ime, [U["pult"]])
    g.box(V(0, 0, 0.52), (L, 0.62, 1.04), U["pult"])
    g.box(V(0, -0.03, 1.07), (L + 0.12, 0.8, 0.06), U["pult_t"])
    n = int(L / 0.75)
    for i in range(n):
        x = -L / 2 + (i + 0.5) * L / n
        g.box(V(x, -0.315, 0.55), (L / n - 0.12, 0.02, 0.72), U["pult_t"])
        g.box(V(x, -0.328, 0.55), (L / n - 0.24, 0.02, 0.6), U["pult"])
    g.box(V(0, -0.32, 0.052), (L - 0.004, 0.04, 0.1), U["pult_t"])          # 19. 12.: ne u ravnini s tijelom (z-fight)
    return KIT.zavrsi(g, ime, bevel=0.008)

def aparat(ime="KU_Aparat"):
    """aparat za espresso (stoji na z = 0), lice prema -y"""
    g = Gradnja(ime, [U["aparat"]])
    g.box(V(0, 0, 0.22), (0.62, 0.48, 0.44), U["aparat"])
    g.box(V(0, 0, 0.46), (0.64, 0.5, 0.04), U["krom"])
    for s in (1, -1):
        g.cyl(V(s * 0.15, -0.26, 0.3), 0.05, 0.06, U["krom"], axis="y", seg=14)
        g.cyl(V(s * 0.15, -0.3, 0.24), 0.04, 0.05, U["krom"], seg=12)
        g.rod(V(s * 0.15, -0.3, 0.24), V(s * 0.15, -0.46, 0.22), 0.012, T["crna"], seg=6)
    g.box(V(0, -0.3, 0.05), (0.5, 0.16, 0.03), U["krom"])
    g.box(V(0, -0.245, 0.38), (0.12, 0.01, 0.06), T["crna"])
    for s in (1, -1): IN.salica(g, (s * 0.15, -0.3, 0.065), kava=False, tanjuric=False)
    return KIT.zavrsi(g, ime, bevel=0.012)

def vitrina(ime="KU_Vitrina"):
    """vitrina za kolače na pultu (z = 0), lice prema -y"""
    g = Gradnja(ime, [U["pult_t"]]); rnd = random.Random(3)
    g.box(V(0, 0, 0.04), (0.9, 0.5, 0.08), U["pult_t"])
    for s in (1, -1): g.box(V(s * 0.43, 0, 0.3), (0.04, 0.5, 0.44), T["staklo_okvir"])
    g.box(V(0, 0.23, 0.3), (0.86, 0.02, 0.434), T["staklo"])                         # niže od okvira (z-fight)
    # prednje koso staklo + ravni vrh
    g.box(V(0, -0.16, 0.26), (0.86, 0.01, 0.38), T["staklo"], rot=RX(math.radians(-12)))
    g.box(V(0, 0.05, 0.52), (0.86, 0.38, 0.01), T["staklo"])
    g.box(V(0, -0.2, 0.52), (0.88, 0.14, 0.012), T["staklo"], rot=RX(math.radians(35)))
    g.box(V(0, 0.03, 0.3), (0.82, 0.4, 0.012), T["porculan"])
    for i in range(3):                                                                      # kroasani gore
        c = V(-0.25 + i * 0.25, 0.04, 0.34)
        for k in range(5):
            a = math.pi * (k / 4) - math.pi / 2
            g.sphere(c + V(0.07 * math.sin(a), 0.03 * math.cos(a), 0), 0.032 + 0.012 * math.cos(a), U["kroasan"], seg=6, scale=(1.0, 1.3, 0.8))
    for i in range(4):                                                                      # muffini dolje
        c = V(-0.3 + i * 0.2, 0.02, 0.09)
        g.lathe(c, [(0.0, 0.0), (0.04, 0.0), (0.05, 0.06), (0.0, 0.06)], U["muffin"], seg=10, smooth=False)
        g.sphere(c + V(0, 0, 0.075), 0.055, U["muffin_t"], seg=8, scale=(1, 1, 0.7))
    return KIT.zavrsi(g, ime, bevel=0.004)

def police_zid(ime="KU_PoliceZid", L=2.6):
    """dvije drvene zidne police sa šalicama, tanjurima, kutijama i staklenkama; zid na y = 0, lice prema -y; z apsolutno"""
    g = Gradnja(ime, [U["pult"]])
    for z in (1.55, 2.05):
        g.box(V(0, -0.16, z), (L, 0.32, 0.04), U["pult"])
        for x in (-L / 2 + 0.2, L / 2 - 0.2): g.box(V(x, -0.031, z - 0.1), (0.04, 0.058, 0.2), U["pult_t"])   # leđa 2 mm od zida
    g.box(V(-L / 2 + 0.02, -0.16, 1.8), (0.04, 0.32, 0.5), U["pult"]); g.box(V(L / 2 - 0.02, -0.16, 1.8), (0.04, 0.32, 0.5), U["pult"])
    for i in range(6): IN.salica(g, (-0.95 + i * 0.22, -0.16, 1.57), rot=-math.pi / 2, tanjuric=False, kava=False)
    for k in range(6): g.cyl(V(0.75, -0.16, 1.585 + k * 0.012), 0.11, 0.01, T["porculan"], seg=18)
    for i, x in enumerate((-1.0, -0.6)): g.box(V(x, -0.16, 2.07 + 0.13), (0.36, 0.26, 0.26), U["karton"])
    for i in range(4):
        x = 0.0 + i * 0.2
        g.cyl(V(x, -0.16, 2.07 + 0.11), 0.07, 0.22, U["staklenka"], seg=14); g.cyl(V(x, -0.16, 2.07 + 0.235), 0.072, 0.03, T["drvo_t"], seg=14)
    return KIT.zavrsi(g, ime, bevel=0.004)

def klupa_prozor(ime="KU_KlupaProzor", L=6.0):
    """tapecirana klupa (banquette) uz zid; lice prema -y, dužina po x"""
    g = Gradnja(ime, [U["zelena_t"]]); rnd = random.Random(5)
    g.box(V(0, 0.0, 0.18), (L, 0.6, 0.36), U["pult"])
    g.box(V(0, -0.02, 0.42), (L, 0.58, 0.12), U["zelena_t"])
    g.box(V(0, 0.24, 0.66), (L, 0.14, 0.46), U["zelena_t"], rot=RX(math.radians(-6)))
    for i in range(1, int(L / 0.9)): g.box(V(-L / 2 + i * L / int(L / 0.9), -0.31, 0.42), (0.02, 0.01, 0.1), U["pult_t"])
    x = -L / 2 + 0.6
    while x < L / 2 - 0.4:
        m = rnd.choice((U["krem"], U["krem"], U["zuti"]))
        g.box(V(x, 0.1, 0.68), (0.4, 0.13, 0.36), m, rot=RX(math.radians(-14)) @ RY(math.radians(rnd.uniform(-8, 8))))
        x += rnd.uniform(1.1, 1.8)
    return KIT.zavrsi(g, ime, bevel=0.04, segs=3)

def stol(ime="KU_Stol", a=0.75):
    g = Gradnja(ime, [U["pult"]])
    g.box(V(0, 0, 0.75), (a, a, 0.05), U["pult"])
    g.cyl(V(0, 0, 0.38), 0.04, 0.72, T["crna"], seg=10)
    g.cyl(V(0, 0, 0.02), 0.25, 0.04, T["crna"], seg=20)
    return KIT.zavrsi(g, ime, bevel=0.01)

def regal_metal(g, c, w=1.0, d=0.45, h=1.9, rnd=None):
    rnd = rnd or random.Random(1); c = V(*c)
    for sx in (1, -1):
        for sy in (1, -1): g.box(c + V(sx * (w / 2 - 0.02), sy * (d / 2 - 0.02), h / 2), (0.035, 0.035, h), U["metal"])
    for z in (0.08, 0.55, 1.02, 1.49, 1.88):
        g.box(c + V(0, 0, z), (w, d, 0.025), U["metal"])
        if z > 1.8: continue
        x = -w / 2 + 0.08
        while x < w / 2 - 0.2:
            if rnd.random() < 0.6:
                bw = rnd.uniform(0.25, 0.35); g.box(c + V(x + bw / 2, 0, z + 0.13), (bw, d - 0.08, 0.24), U["karton"]); x += bw + 0.04
            else:
                for k in range(2): g.cyl(c + V(x + 0.07 + k * 0.14, 0, z + 0.1), 0.06, 0.18, U["staklenka"], seg=12)
                x += 0.3

def ostava(ime="KU_Ostava", W=3.0, Dd=2.6):
    """mala prostorija iza lučnog prolaza: lokalno y od 0 (stražnji zid kafića, vanjska strana) do Dd"""
    g = Gradnja(ime, [T["zid"]])
    g.box(V(0, Dd / 2, -0.03), (W, Dd, 0.06), T["plocica2"])
    g.box(V(0, Dd + 0.06, H / 2), (W + 0.24, 0.12, H), T["zid"])
    for s in (1, -1): g.box(V(s * (W / 2 + 0.06), Dd / 2, H / 2), (0.12, Dd, H), T["zid"])
    g.box(V(0, Dd / 2, H + 0.05), (W + 0.24, Dd + 0.12, 0.1), T["zid"])
    regal_metal(g, (0.2, Dd - 0.3, 0), 1.2, 0.45, 1.95, random.Random(2))
    g.box(V(-0.95, Dd - 0.6, 0.72), (0.7, 0.5, 0.04), U["pult"])
    for sx in (1, -1):
        for sy in (1, -1): g.box(V(-0.95 + sx * 0.3, Dd - 0.6 + sy * 0.2, 0.36), (0.04, 0.04, 0.72), T["crna"])
    return KIT.zavrsi(g, ime, bevel=0.004)

def tenda(ime="KU_Tenda", w=1.6, dub=0.7):
    """kosa prugasta tenda izvana iznad prozora; zid na y = 0, tenda strši prema -y (na vanjskoj strani se zakrene)"""
    g = Gradnja(ime, [U["tenda1"]]); n = 8; pad = 0.15; nag = math.atan2(pad, dub)   # 19. 12.: blaža (pad 0,45 -> 0,15), rub viši
    for i in range(n):
        x = -w / 2 + (i + 0.5) * w / n; m = U["tenda1"] if i % 2 == 0 else U["tenda2"]
        g.box(V(x, -dub / 2, -pad / 2), (w / n + 0.002, math.hypot(dub, pad), 0.02), m, rot=RX(nag))
        g.box(V(x, -dub, -pad - 0.05), (w / n + 0.002, 0.02, 0.12), m)
        g.cyl(V(x, -dub, -pad - 0.11), w / n / 2, 0.02, m, axis="y", seg=10)
    return KIT.zavrsi(g, ime, bevel=0.0)

def izgradi_kit():
    otv_l = [dict(u=VRATA_Y, w=1.05, z0=0.0, z1=2.55, tip="vrata", okvir=T["zelena"])]
    for i, y in enumerate(PROZORI):
        otv_l.append(dict(u=y, w=1.5, z0=0.9, z1=2.85, luk=True, tip="prozor", nx=2, zvijezda=(i == 0), okvir=T["zelena"]))
    IN.zid("KU_ZidLijevo", SY, H, otv_l)
    IN.zid("KU_ZidStraga", SX, H, [dict(u=PROLAZ_X, w=1.3, z0=0.0, z1=2.6, luk=True, tip="prolaz", okvir=T["zelena"])])
    IN.zid("KU_ZidDesno", SY, H, [])
    IN.pod_plocice("KU_Pod", SX, SY, 0.5)
    IN.strop("KU_Strop", SX, SY, H, [(0.2, -1.2), (0.2, 0.7), (0.2, 2.6)], panel=(0.7, 0.7))
    sank(); aparat(); vitrina(); police_zid(); klupa_prozor(); stol(); ostava(); tenda()
    IN.stolica_drvena("KU_Stolica", kit=KIT, noge=T["crna"])
    KIT.iskljuci(); IN.KIT.iskljuci()

def stol_sa_stolicama(k, I, x, y, smjerovi, vaza="IN_VazaTulipani", salice=1):
    I(k, "KU_Stol", x, y)
    for (dx, dy) in smjerovi:
        I(k, "KU_Stolica", x + dx * 0.62, y + dy * 0.62, 0, math.atan2(-dx, dy))
    if vaza: I(k, vaza, x - 0.08, y + 0.1, 0.775)
    if salice: I(k, "UL_Salica", x + 0.15, y - 0.12, 0.775, 0.5)

def sc06():
    import scene_ulica as SU, priroda as P, ulica as UL, kolodvor as K
    if "PR_Kit" not in bpy.data.collections: P.izgradi_kit()
    if "KO_Kit" not in bpy.data.collections: K.izgradi_kit()
    if "UL_Kit" not in bpy.data.collections: UL.izgradi_kit()
    if "IN_Kit" not in bpy.data.collections: IN.izgradi_kit()
    if "KU_Kit" not in bpy.data.collections: izgradi_kit()
    import uredjaji as UJ
    if "EK_Kit" not in bpy.data.collections: UJ.izgradi_kit()
    scn = SU.nova_scena("SC_06_Cafe_Interior")
    k = SU.kol(scn, "SC06_Prostor"); kp = SU.kol(scn, "SC06_Namjestaj"); kk = SU.kol(scn, "SC06_Kamere_Svjetlo"); kv = SU.kol(scn, "SC06_Ulica")
    I = SU.I
    IN.prigusi_nebo(scn)
    SU.sunce(kk, rz=-68, rx=52, e=5.0)
    I(k, "KU_Pod", 0, 0); I(k, "KU_Strop", 0, 0)
    I(k, "KU_ZidLijevo", -SX / 2, 0, 0, math.pi / 2); I(k, "KU_ZidStraga", 0, SY / 2); I(k, "KU_ZidDesno", SX / 2, 0, 0, -math.pi / 2)
    I(k, "KU_Ostava", PROLAZ_X, SY / 2 + 0.15)
    # klupa, prozorske žardinjere, tende izvana
    I(kp, "KU_KlupaProzor", -SX / 2 + 0.32, 0.95, 0, math.pi / 2)
    for y in PROZORI:
        I(kp, "KO_Zardinjera", -SX / 2 + 0.06, y, 0.9, math.pi / 2)
        I(k, "KU_Tenda", -SX / 2 - 0.16, y, 3.15, -math.pi / 2)
    I(k, "KU_Tenda", -SX / 2 - 0.16, VRATA_Y, 3.15, -math.pi / 2)
    I(kp, "IN_Otirac", -SX / 2 + 0.6, VRATA_Y, 0, math.pi / 2)
    # stolovi
    stol_sa_stolicama(kp, I, -3.75, -1.0, [(1, 0)], "IN_VazaTulipani")                    # uz klupu
    stol_sa_stolicama(kp, I, -3.75, 1.9, [(1, 0)], "IN_VazaTulipani_B")
    stol_sa_stolicama(kp, I, -0.9, 1.9, [(-1, 0), (1, 0)], "IN_VazaTulipani_B", 0)
    stol_sa_stolicama(kp, I, -1.6, -1.9, [(-1, 0), (1, 0)], "IN_VazaTulipani")
    stol_sa_stolicama(kp, I, 1.3, -1.9, [(-1, 0), (1, 0)], "IN_VazaTulipani")
    I(kp, "EK_Telefon", -3.95, -1.22, 0.775, 0.3); I(kp, "EK_Tablet", -0.82, 1.72, 0.775)
    # šank (lice prema -x), aparat, vitrina, police
    XS = 3.75
    I(kp, "KU_Sank", XS, 0.9, 0, -math.pi / 2)
    I(kp, "KU_Aparat", XS + 0.05, 2.4, 1.1, -math.pi / 2)
    I(kp, "KU_Vitrina", XS - 0.05, -0.6, 1.1, -math.pi / 2)
    I(kp, "UL_Salica", XS - 0.2, 1.4, 1.1, 1.0); I(kp, "UL_Salica", XS - 0.25, 1.05, 1.1, 2.0)
    I(kp, "IN_Lisnata", XS, -1.6, 1.1)
    I(kp, "KU_PoliceZid", SX / 2, 1.4, 0, -math.pi / 2)
    I(kp, "IN_Visece_Dugo", SX / 2 - 0.2, -0.05, 2.09)
    I(kp, "IN_GrmTegla", SX / 2 - 0.45, -2.7, 0)
    # biljke, slika
    I(kp, "IN_DrvceTegla", PROLAZ_X + 1.25, SY / 2 - 0.4, 0)
    I(kp, "IN_GrmTegla", -SX / 2 + 0.45, -3.6, 0)
    I(kp, "IN_Slika", -2.0, SY / 2, 1.85)
    # viseće lampe
    for y in (-1.0, 0.95, 2.9): I(kp, "IN_Visilica", -3.7, y, H)
    for y in (-0.2, 1.2, 2.6): I(kp, "IN_Visilica_Kratka", XS - 0.3, y, H)
    for x, y in ((0.2, -1.2), (0.2, 0.7), (0.2, 2.6)): IN.svjetlo_area(kk, "SC06_Strop_%d" % int(y * 10), (x, y, H - 0.08), 70, 0.8)
    for y in (-1.0, 0.95, 2.9): IN.svjetlo_area(kk, "SC06_Visilica_%d" % int(y * 10), (-3.7, y, H - 1.2), 20, 0.4, (1.0, 0.85, 0.65))
    IN.svjetlo_area(kk, "SC06_Ostava", (PROLAZ_X, SY / 2 + 1.5, H - 0.1), 12, 1.0)
    # ulica izvana (lijevo, prema -x)
    P.tlo(kv, 300, "#86C255", ime="SC06_Tlo", loc=(-SX / 2 * MJ - 150, 0, -0.02))
    for i in range(-3, 4): I(kv, "UL_Cesta", -SX / 2 - 9.5, i * 10.0, -0.15, math.pi / 2)
    for y in range(-14, 18, 5): I(kv, "UL_Stupic", -SX / 2 - 3.6, y + 0.5, 0)
    for y in (-8.0, 4.0, 16.0): I(kv, "KO_Svjetiljka", -SX / 2 - 3.9, y, 0, math.pi / 2)
    for y in (-14.0, -2.0, 10.0): I(kv, "PR_Drvo_Okruglo_2" if y < 0 else "PR_Drvo_Okruglo_1", -SX / 2 - 15.5, y, 0)
    rnd = random.Random(4); y = -24.0
    while y < 26:
        ime = rnd.choice(["UL_Kuca_Krem", "UL_Kuca_Roza", "UL_Kuca_Zuta"]); w = IN.UL.SIRINE[ime]
        I(kv, ime, -SX / 2 - 20.5, y + w / 2, 0.0, -math.pi / 2); y += w + IN.UL.RAZMAK_KUCA + rnd.choice((0.0, 2.7))
    P.brijeg("SC06_Brijeg", kv, 30, 120, 9, "#A9D282", 61, loc=((-SX / 2 - 60) * MJ, 0, -0.1))
    lk = SU.lik(kk, 103, (XS + 0.75, 1.6, 0.0), math.pi / 2)
    SU.kamera(kk, "CAM_16x9_SC06_Kafic", (0.6, -SY / 2 - 0.6, 2.1), (-0.2, 1.5, 1.05), 15, "16x9")
    SU.kamera(kk, "CAM_16x9_SC06_Sank", (-0.8, -2.6, 1.6), (XS, 1.0, 1.25), 24, "16x9")
    SU.kamera(kk, "CAM_9x16_SC06_Kafic", (0.2, -SY / 2 - 1.2, 1.6), (-0.6, 1.5, 1.2), 18, "9x16")
    SU.kamera(kk, "CAM_9x16_SC06_Prozor", (-1.4, -2.2, 1.45), (-SX / 2, 0.5, 1.25), 22, "9x16")
    scn.camera = bpy.data.objects["CAM_16x9_SC06_Kafic"]
    return {"lik": str(lk)}

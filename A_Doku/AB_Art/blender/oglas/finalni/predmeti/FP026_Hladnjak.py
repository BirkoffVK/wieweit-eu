# FP026 Hladnjak (EP29 EP29_Hladnjak + EP29_Vrata). JEDINA skripta koja gradi FP026_Hladnjak.blend.
# v4 (21. 12.): staklo polica, ladica i polica u vratima bez Transmission (poluprozirno) - u prikazu nisu nestajale /
#   tamnjele; deblji kromirani rub i sivi okvir polica.
# v3 (21. 12.): STVARNA VELIČINA, mjerilo 1 (pravilo: osnovni model stvarne veličine, skaliranje samo u sceni).
# Mjere niže su u mjerilu scene kuhinje (MJ = 0,686); na kraju se geometrija poveća za S = 1/MJ -> visina ~1,84 m.
# U epizodi objekt dobije scale MJ. Sve brojke u opisu ispod su u mjerilu scene (u modelu x S).
# v1 (21. 12. 2026.): retro hladnjak u krem laku. Dvije mreže:
#   FP026_Hladnjak - tijelo: zaobljeni vanjski bridovi, šupljina (bijela plastika iznutra), tamno podnožje s nožicama,
#     staklene police s kromiranim rubom (gornja površina 0,456 i 0,926), ladica za povrće (mutna prednja ploča),
#     LED ploča i termostat gore, rebra na stražnjoj stijenci.
#   FP026_Vrata - vrata na desnoj šarki: ishodište u šarki (x = 0, y = 0, z = 0), vrata idu prema -x (širina 0,51),
#     vanjska strana -y; brtva i unutarnja obloga s tri police za boce (+y), kromirana ručka (sredina -0,46, -0,065, 0,62),
#     šarke i okrugli značak.
# Tijelo: x od -0,255 do 0,255, prednja ravnina y = 0 (otvor prema -y), stražnja y = 0,53, visina 1,26; ishodište na
# podu u sredini prednje ravnine. Unutra: x ±0,225, y 0,005-0,50, z 0,09-1,23; police i ladica od y = 0,09 (vrata se
# zatvaraju preko polica u vratima). Mjere u metrima svijeta (objekt mjerila 1).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import finalni_lib as L
from finalni_lib import Gradnja
L.pocni()
V = lambda x, y, z: Vector((x, y, z))
W, D, H, T = 0.51, 0.53, 1.26, 0.03
S = 1 / 0.686                                                                      # v3: stvarna veličina

ML = L.postavi(L.mat("FP026_Lak", "#F1E9DA", 0.22), Coat_Weight=0.7, Coat_Roughness=0.08)
MU = L.mat("FP026_Unutra", "#F6F6F3", 0.32)
MS = L.postavi(L.mat("FP026_Staklo", "#BFE0DC", 0.06), Alpha=0.42, Coat_Weight=0.8, Specular_IOR_Level=0.8)   # v4: poluprozirno bez Transmission (vidi se u svakom prikazu)
MR = L.mat("FP026_Okvir", "#B9C3C8", 0.3)                                        # v4: sivi okvir polica (vidi se na bijelom)
MM = L.postavi(L.mat("FP026_Mutno", "#E4EEF0", 0.35), Alpha=0.6, Coat_Weight=0.4)                 # v4: mutna plastika bez Transmission
MK = L.mat("FP026_Krom", "#DADDE1", 0.12, metal=1.0)
MB = L.mat("FP026_Brtva", "#A4A7AB", 0.75)
MP = L.mat("FP026_Podnozje", "#3B3936", 0.6)
MLED = L.mat("FP026_LED", "#FFF6E6", 0.3, emit=3.0)
MZ = L.mat("FP026_Znak", "#B5333A", 0.35)

# ---------------- tijelo ----------------
g = Gradnja("FP026_Hladnjak", [ML])
L.zaobljeno(g, V(0, D / 2, 0.06 + (H - 0.06) / 2), (W, D, H - 0.06), ML, 0.035, seg=6)       # vanjski oklop
L.zaobljeno(g, V(0, D / 2 + 0.02, 0.032), (W - 0.04, D - 0.06, 0.06), MP, 0.006, seg=2)       # uvučeno podnožje
for sx in (-1, 1):
    for y in (0.06, D - 0.06):
        g.cyl(V(sx * (W / 2 - 0.05), y, 0.006), 0.018, 0.012, MK, seg=20)                     # nožice
g.box(V(0, 0.049, 0.032), (W - 0.12, 0.004, 0.026), MK)                                        # rešetka podnožja
for i in range(5):
    g.box(V(0, 0.046, 0.022 + i * 0.005), (W - 0.13, 0.004, 0.0018), MP)
# police (staklo + krom sprijeda + bijele vodilice uz bokove)
for zp in (0.45, 0.92):
    g.box(V(0, 0.29, zp), (2 * (W / 2 - T) - 0.006, 0.40, 0.008), MS)
    L.zaobljeno(g, V(0, 0.094, zp + 0.001), (2 * (W / 2 - T) - 0.004, 0.012, 0.016), MK, 0.004, seg=2)   # v4: kromirani rub sprijeda (vidljiv)
    g.box(V(0, 0.4865, zp), (2 * (W / 2 - T) - 0.008, 0.009, 0.018), MR)                 # v2: bijeli okvir straga i sa strana
    for sx in (-1, 1):
        g.box(V(sx * (W / 2 - T - 0.0075), 0.29, zp + 0.0005), (0.009, 0.392, 0.013), MR)
    for sx in (-1, 1):
        g.box(V(sx * (W / 2 - T - 0.007), 0.29, zp - 0.008), (0.016, 0.40, 0.01), MU)
# ladica za povrće (dno, bokovi, stražnja stijenka, mutna prednja ploča s rukohvatom)
LX, LY0, LY1, LZ0, LZ1 = 2 * (W / 2 - T) - 0.012, 0.095, 0.48, 0.095, 0.37
g.box(V(0, (LY0 + LY1) / 2, LZ0 + 0.004), (LX, LY1 - LY0, 0.008), MU)
for sx in (-1, 1):
    g.box(V(sx * (LX / 2 - 0.004), (LY0 + LY1) / 2, (LZ0 + 0.002 + LZ1) / 2), (0.008, LY1 - LY0, LZ1 - LZ0 - 0.002), MU)
g.box(V(0, LY1 - 0.004, (LZ0 + 0.002 + LZ1) / 2), (LX - 0.012, 0.008, LZ1 - LZ0 - 0.002), MU)
L.zaobljeno(g, V(0, LY0 + 0.003, (LZ0 + LZ1) / 2 - 0.012), (LX, 0.01, LZ1 - LZ0 - 0.02), MM, 0.004, seg=2)
L.zaobljeno(g, V(0, LY0 + 0.002, LZ1 - 0.018), (LX * 0.5, 0.018, 0.022), MU, 0.006, seg=3)
g.box(V(0, (LY0 + LY1) / 2 + 0.02, LZ1 + 0.035), (LX + 0.008, LY1 - LY0 - 0.04, 0.008), MS)  # staklo iznad ladice
# LED ploča i termostat gore, rebra straga
L.zaobljeno(g, V(0, 0.2, H - T - 0.005), (0.16, 0.05, 0.012), MLED, 0.004, seg=2)
L.zaobljeno(g, V(0.14, 0.17, H - T - 0.019), (0.07, 0.06, 0.04), MU, 0.008, seg=3)
g.cyl(V(0.14, 0.138, H - T - 0.02), 0.012, 0.012, MK, axis="y", seg=20)
for i in range(6):
    g.box(V(0, D - T - 0.002, 0.55 + i * 0.1), (2 * (W / 2 - T) - 0.03, 0.008, 0.012), MU)
bmesh.ops.scale(g.bm, vec=(S, S, S), verts=g.bm.verts[:])
tijelo = g.obj(None, None, bevel=0.0015 * S, segs=2)
rez = L.rezac("FP026_Rez", [("box", tuple(S * c for c in (0, (D - T - 0.05) / 2, (H - T + 0.09) / 2)),
                                   tuple(S * c for c in (2 * (W / 2 - T), D - T + 0.05, H - T - 0.09)))])
L.oduzmi(tijelo, rez, MU)

# ---------------- vrata (ishodište u šarki, desni prednji kut) ----------------
g = Gradnja("FP026_Vrata", [ML])
DZ0, DZ1 = 0.065, H - 0.004
L.zaobljeno(g, V(-W / 2, -0.024, (DZ0 + DZ1) / 2), (W - 0.004, 0.046, DZ1 - DZ0), ML, 0.03, seg=6)
gx0, gx1, gz0, gz1 = -W + 0.022, -0.022, DZ0 + 0.02, DZ1 - 0.02                                   # brtva
for p, q in (((gx0, gz0), (gx1, gz0)), ((gx1, gz0), (gx1, gz1)), ((gx1, gz1), (gx0, gz1)), ((gx0, gz1), (gx0, gz0))):
    g.rod(V(p[0], 0.004, p[1]), V(q[0], 0.004, q[1]), 0.007, MB, seg=10)
for x, z in ((gx0, gz0), (gx1, gz0), (gx1, gz1), (gx0, gz1)):
    g.sphere(V(x, 0.004, z), 0.007, MB, seg=10)
L.zaobljeno(g, V(-W / 2, 0.012, (DZ0 + DZ1) / 2), (W - 0.08, 0.024, DZ1 - DZ0 - 0.1), MU, 0.008, seg=3)   # obloga
for zb in (0.21, 0.57, 0.94):                                                                    # police za boce
    g.box(V(-W / 2, 0.056, zb), (W - 0.11, 0.064, 0.008), MU)
    for sx in (-1, 1):
        g.box(V(-W / 2 + sx * (W - 0.11) / 2, 0.056, zb + 0.035), (0.008, 0.062, 0.07), MU)
    L.zaobljeno(g, V(-W / 2, 0.088, zb + 0.03), (W - 0.11, 0.006, 0.06), MM, 0.003, seg=2)
HX = -W + 0.05                                                                                   # ručka
for z in (0.47, 0.77):
    g.cyl(V(HX, -0.056, z), 0.008, 0.022, MK, axis="y", seg=16)
g.rod(V(HX, -0.068, 0.455), V(HX, -0.068, 0.785), 0.009, MK, seg=16)
for z in (0.455, 0.785):
    g.sphere(V(HX, -0.068, z), 0.009, MK, seg=12)
for z in (DZ0 + 0.01, DZ1 - 0.012):                                                              # šarke
    L.zaobljeno(g, V(-0.012, -0.03, z), (0.026, 0.03, 0.02), MK, 0.004, seg=2)
g.cyl(V(-W / 2, -0.048, DZ1 - 0.12), 0.026, 0.004, MK, axis="y", seg=28)                         # značak
g.cyl(V(-W / 2, -0.0505, DZ1 - 0.12), 0.019, 0.003, MZ, axis="y", seg=28)
bmesh.ops.scale(g.bm, vec=(S, S, S), verts=g.bm.verts[:])
vrata = g.obj(None, None, bevel=0.0012 * S, segs=2)
L.zapisi("FP026", [tijelo, vrata], opis="v4: vidljive police (poluprozirno, okvir); v3: stvarna veličina (1,84 m); vidljive staklene police s okvirom; retro hladnjak (tijelo s policama i ladicom, vrata s policama za boce i ručkom)")

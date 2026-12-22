# FP044 Stropna lampa sa senzorom pokreta (EP30). JEDINA skripta koja gradi FP044_LampaSenzor.blend.
# v1 (22. 12. 2026.): stvarna veličina (u sceni scale 0,686): sjenilo promjera 0,72, ishodište = donji rub sjenila u osi.
# Dijelovi: FP044_Sjenilo (emajl, petrolej, iznutra bijelo, mjedeni vrh), FP044_Kabel (1,2 m gore), FP044_Svjetli
# v2 (22. 12.): mliječna kugla viri 8,5 cm ispod sjenila, da se i s visine očiju vidi kad se lampa ugasi.
# (mliječna kugla; jačina svjetla = ALFA boje objekta 0..1, pa je svaki film pali i gasi sam), FP044_Senzor (bijela kupola),
# FP044_Tocka (crvena lampica).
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

MP = L.postavi(L.mat("FP044_Emajl", "#2F747D", 0.3), Coat_Weight=0.7)
MB = L.postavi(L.mat("FP044_Bijela", "#F6F3EC", 0.35), Coat_Weight=0.4)
MM = L.mat("FP044_Mjed", "#C9A05A", 0.28, metal=0.95)
MC = L.mat("FP044_Kabel", "#22252A", 0.7)
MT = L.mat_rgb("FP044_Tocka", (1.0, 0.03, 0.03), 0.3, emit=6.0)
MS = L.mat_rgb("FP044_Svjetli", (1.0, 0.96, 0.86), 0.4, emit=1.0)
nt = MS.node_tree; oi = nt.nodes.new("ShaderNodeObjectInfo"); mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"
mu.inputs[1].default_value = 4.0; oi.location, mu.location = (-500, -300), (-250, -300)
nt.links.new(oi.outputs["Alpha"], mu.inputs[0]); nt.links.new(mu.outputs[0], nt.nodes["Principled BSDF"].inputs["Emission Strength"])
def dio(ime, mats, bevel=0.0):
    return Gradnja("FP044_" + ime, mats)
g = dio("Sjenilo", [MP]); K = []
van = [(0.360, 0.0), (0.363, 0.006), (0.352, 0.03), (0.30, 0.085), (0.21, 0.135), (0.12, 0.165), (0.07, 0.178), (0.055, 0.20), (0.0, 0.205)]
g.lathe(V(0, 0, 0), van, MP, seg=64)
g.lathe(V(0, 0, 0), [(0.360, 0.0), (0.354, 0.003), (0.345, 0.028), (0.294, 0.08), (0.205, 0.128), (0.0, 0.15)], MB, seg=64)
g.torus(V(0, 0, 0.002), 0.361, 0.0045, MM, seg=64, rseg=10)
g.lathe(V(0, 0, 0.203), [(0, 0), (0.05, 0), (0.05, 0.012), (0.03, 0.03), (0.018, 0.06), (0, 0.06)], MM, seg=36); K.append(g.obj(None, None, bevel=0.0))
g = dio("Kabel", [MC]); g.cyl(V(0, 0, 0.26 + 0.6), 0.006, 1.2, MC, seg=14); K.append(g.obj(None, None, bevel=0.0))
g = dio("Svjetli", [MS]); g.lathe(V(0, 0, 0), [(0, -0.085), (0.05, -0.080), (0.092, -0.060), (0.120, -0.030), (0.130, 0.004), (0.126, 0.05), (0, 0.05)], MS, seg=56); K.append(g.obj(None, None, bevel=0.0))
g = dio("Senzor", [MB])
g.cyl(V(0, -0.2, 0.006), 0.052, 0.016, MB, seg=36); g.sphere(V(0, -0.2, -0.002), 0.042, MB, seg=32, scale=(1, 1, 0.75)); g.torus(V(0, -0.2, -0.002), 0.045, 0.004, MM, seg=36, rseg=8)
K.append(g.obj(None, None, bevel=0.0))
g = dio("Tocka", [MT]); g.sphere(V(0, -0.236, -0.024), 0.011, MT, seg=18); K.append(g.obj(None, None, bevel=0.0))
L.zapisi("FP044", K, opis="v1: emajlirana stropna lampa s mliječnom kuglom (alfa objekta = jačina) i senzorom pokreta")

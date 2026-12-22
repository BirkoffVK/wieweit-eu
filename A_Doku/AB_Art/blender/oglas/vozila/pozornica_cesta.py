# Pozornica za cestovna vozila: asfalt s isprekidanom crtom, rubnik, pločnik u bojama trga, svjetlo, kamera.
import bpy, math, random, sys
from mathutils import Vector, Matrix
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/vozila")
import importlib, vozila_lib; importlib.reload(vozila_lib)
from vozila_lib import mat, Gradnja, kolekcija

random.seed(5)
C = kolekcija("Pozornica")
M = dict(asf=mat("C_Asfalt", "#77787C", 0.85), crta=mat("C_Crta", "#F2F0EA", 0.6),
         rub=mat("C_Rubnik", "#BDB7AE", 0.8), pl1=mat("C_Plocnik1", "#E8D6B4", 0.85), pl2=mat("C_Plocnik2", "#DCC59C", 0.85),
         tlo=mat("P_Tlo", "#E9D3AE", 0.9))
L = 40.0
g = Gradnja("C_Cesta", [M["asf"]])
g.box((0, 1.3, -0.05), (L, 4.4, 0.1), M["asf"])
for i in range(int(L / 1.2)):
    g.box((-L / 2 + i * 1.2 + 0.3, 1.35, 0.001), (0.6, 0.06, 0.004), M["crta"])
g.box((0, -0.95, 0.06), (L - 0.004, 0.12, 0.14), M["rub"])                      # 19. 12.: kraći od asfalta (z-fight)
for i in range(int(L / 0.5)):
    for j in range(5):
        x = -L / 2 + i * 0.5 + (0.25 if j % 2 else 0)
        g.box((x + 0.25, -1.01 - 0.25 - j * 0.5, 0.06), (0.48, 0.48, 0.12), random.choice([M["pl1"], M["pl2"]]))
g.obj(None, C, bevel=0.01, segs=2)
gt = Gradnja("P_Tlo", [M["tlo"]]); gt.box((0, 0, -0.105), (400, 400, 0.01), M["tlo"]); gt.obj(None, C, bevel=0)

sd = bpy.data.lights.new("P_Sunce", "SUN"); sd.energy = 3.5; sd.angle = math.radians(6); sd.color = (1, 0.95, 0.86)
s = bpy.data.objects.new("P_Sunce", sd); C.objects.link(s); s.rotation_euler = (math.radians(50), 0, math.radians(-40))
ad = bpy.data.lights.new("P_Kontra", "AREA"); ad.energy = 150; ad.size = 3; ad.color = (0.85, 0.92, 1)
a = bpy.data.objects.new("P_Kontra", ad); C.objects.link(a); a.location = (-3, 3, 3)
a.rotation_euler = (Vector((0, 0, 0.7)) - a.location).to_track_quat("-Z", "Y").to_euler()

scn = bpy.context.scene
w = scn.world or bpy.data.worlds.new("World"); scn.world = w; w.use_nodes = True
N = w.node_tree.nodes; bg = N["Background"]
bg.inputs[0].default_value = (0.92, 0.86, 0.76, 1); bg.inputs[1].default_value = 0.7
if "NeboKamera" not in N:
    sky = N.new("ShaderNodeBackground"); sky.name = "NeboKamera"
    sky.inputs[0].default_value = (0.98, 0.91, 0.76, 1); sky.inputs[1].default_value = 1.0
    lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader")
    w.node_tree.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    w.node_tree.links.new(bg.outputs[0], mx.inputs[1]); w.node_tree.links.new(sky.outputs[0], mx.inputs[2])
    w.node_tree.links.new(mx.outputs[0], N["World Output"].inputs["Surface"])
cd = bpy.data.cameras.get("P_Kamera") or bpy.data.cameras.new("P_Kamera")
cam = bpy.data.objects.get("P_Kamera") or bpy.data.objects.new("P_Kamera", cd)
if cam.name not in C.objects: C.objects.link(cam)
scn.camera = cam
r = scn.render; r.engine = "BLENDER_EEVEE"; r.resolution_x = r.resolution_y = 1080
scn.view_settings.view_transform = "Standard"
result = {"ok": 1}

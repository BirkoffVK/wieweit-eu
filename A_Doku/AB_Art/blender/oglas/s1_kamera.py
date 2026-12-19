import bpy, json, math
from mathutils import Vector

SP = r"C:/Users/novar/AppData/Local/Temp/claude/s/458172485323/scratchpad/"
O = json.load(open(SP + "de_obris.json", encoding="utf-8"))
P = O["proj"]; C = math.cos(math.radians(P["lat0"])); K = P["k"]; S = 0.01
def geo(lat, lon, z=0.1):
    return Vector(((lon - P["lon0"]) * C * K * S, -(P["top"] - lat) * K * S, z))

c = bpy.data.collections.get("Kamera_Svjetlo")
if c:
    for ob in list(c.objects): bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.collections.remove(c)
c = bpy.data.collections.new("Kamera_Svjetlo"); bpy.context.scene.collection.children.link(c)

scn = bpy.context.scene
cil = bpy.data.objects.new("Kamera_Cilj", None); c.objects.link(cil)
cd = bpy.data.cameras.new("Kamera"); cd.lens = 40
cam = bpy.data.objects.new("Kamera", cd); c.objects.link(cam); scn.camera = cam
cam.parent = cil
tt = cam.constraints.new("TRACK_TO"); tt.target = cil; tt.track_axis = "TRACK_NEGATIVE_Z"; tt.up_axis = "UP_Y"

HAM, HAN = geo(53.55, 9.99), geo(52.37, 9.73)
KAS, NUE, MUE, WIEN = geo(51.32, 9.50), geo(49.45, 11.08), geo(48.14, 11.58), geo(48.21, 16.37)
CENTER = geo(50.4, 11.9)

def key(f, target, d, tilt_deg, side=0.0):
    t = math.radians(tilt_deg)
    cil.location = target; cil.keyframe_insert("location", frame=f)
    cam.location = (side, -d * math.sin(t), d * math.cos(t)); cam.keyframe_insert("location", frame=f)

mid = HAM.lerp(HAN, 0.55)
key(1,   mid + Vector((0, 0.15, 0)), 2.6, 52, 0.25)
key(40,  mid, 2.4, 50, 0.1)
key(72,  HAN + Vector((0, -0.4, 0)), 2.9, 50, 0.0)
key(140, KAS.lerp(NUE, 0.6), 5.5, 45, -0.3)
key(205, MUE + Vector((0.6, 0.3, 0)), 7.5, 40, -0.4)
key(255, MUE.lerp(WIEN, 0.6), 7.0, 38, -0.2)
key(330, CENTER, 15.0, 16, 0.0)
key(360, CENTER, 15.4, 16, 0.0)

# light
sd = bpy.data.lights.new("Sunce", "SUN"); sd.energy = 3.6; sd.angle = math.radians(8)
sd.color = (1.0, 0.96, 0.88)
sun = bpy.data.objects.new("Sunce", sd); c.objects.link(sun)
sun.rotation_euler = (math.radians(42), math.radians(-8), math.radians(-35))

w = scn.world or bpy.data.worlds.new("World"); scn.world = w; w.use_nodes = True
bg = w.node_tree.nodes.get("Background")
bg.inputs[0].default_value = (0.93, 0.86, 0.74, 1); bg.inputs[1].default_value = 0.55

r = scn.render
r.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE_NEXT"
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
scn.view_settings.view_transform = "Standard"
result = {"engine": r.engine, "view": scn.view_settings.view_transform}

# skec_svjetlo.py (23. 12. 2026.) - ista rasvjeta za sve skečeve u čistoj sceni (Kresimir: svjetlo neujednačeno ili prejako).
# Uzor je EP30 (odobren, ne dira se). Umjesto naslijeđenih svjetala kita: okolno svjetlo + JEDNO sunce, u smjeru koji ovisi o kameri.
# Mnogo stropnih svjetala uz to prepuni memoriju za sjene (EEVEE "Shadow buffer full") pa sjene trepere kao z-fighting (EP25).
# Svjetla koja nose priču (PRICA) ostaju. Zove ga krug2.sh nakon čiste scene; za epizode izvan popisa ne radi ništa.
#   blender -b <EP>_clean.blend --python skec_svjetlo.py -- spremi
import bpy, sys, os, math
from mathutils import Vector

SKECEVI = ("EP13", "EP14", "EP20", "EP25", "EP26", "EP27", "EP28", "EP29")
PRICA = {"EP28_TVSvjetlo": 0.08, "EP29_Svjetlo": 0.5}                       # ime: udio prvotne jačine
SVIJET, SUNCE, VISINA, STRANA = 0.60, 1.6, 52.0, 35.0                    # jačine; visina sunca °, koliko lijevo od kamere °
DESNO = ("EP28",)                                                         # sunce zdesna: lik izvan kadra lijevo inače baca sjenu u kadar


def postavi(scn, ep):
    for o in [o for o in scn.objects if o.type == "LIGHT" and o.name not in PRICA]: bpy.data.objects.remove(o, do_unlink=True)
    for ime, u in PRICA.items():
        o = scn.objects.get(ime)
        if o:
            u, o["udio"] = u / o.get("udio", 1.0), u; o.data.energy *= u; ad = o.data.animation_data
            if ad and ad.action:
                for fc in [fc for l in ad.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves if fc.data_path == "energy"]:
                    for k in fc.keyframe_points: k.co.y *= u; k.handle_left.y *= u; k.handle_right.y *= u
    w = bpy.data.worlds.new(ep + "_SkecSvijet"); w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); scn.world = w
    bg = nt.nodes.new("ShaderNodeBackground"); iz = nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(bg.outputs[0], iz.inputs[0])
    bg.inputs["Color"].default_value = (0.9, 0.9, 0.9, 1); bg.inputs["Strength"].default_value = SVIJET
    n = scn.camera.matrix_world.to_3x3() @ Vector((0, 0, 1)); a = math.atan2(n.y, n.x) - math.radians(-STRANA if ep in DESNO else STRANA); v = math.radians(VISINA)   # od scene prema kameri
    d = Vector((math.cos(a) * math.cos(v), math.sin(a) * math.cos(v), math.sin(v)))
    ld = bpy.data.lights.new(ep + "_SkecSunce", "SUN"); ld.energy = SUNCE; ld.angle = 0.05; ld.color = (1.0, 0.97, 0.92)
    o = bpy.data.objects.new(ld.name, ld); scn.collection.objects.link(o); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    print("SKEC SVJETLO", ep, "ostaju", [x.name for x in scn.objects if x.type == "LIGHT"])


if __name__ == "__main__" and "--" in sys.argv:
    ep = os.path.basename(bpy.data.filepath)[:4]
    if ep in SKECEVI:
        postavi(bpy.context.scene, ep)
        if "spremi" in sys.argv: bpy.ops.wm.save_mainfile()

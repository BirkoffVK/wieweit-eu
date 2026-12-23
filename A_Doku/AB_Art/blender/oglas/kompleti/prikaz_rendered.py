# prikaz_rendered.py (23. 12. 2026.) - scena se u Blenderu otvara kroz kameru, u Material Previewu sa svjetlima i svijetom SCENE.
# Obični Material Preview koristi Blenderovo ugrađeno svjetlo: sjene i rasvjeta scene se ne vide (EP51: "gdje je sjena?").
# Način RENDERED se ne može spremiti: Blender ga pri otvaranju datoteke uvijek vrati na SOLID (provjereno 23. 12.).
#   blender -b <EP>_clean.blend --python prikaz_rendered.py -- spremi
import bpy, sys
n = 0
for ekran in bpy.data.screens:
    for a in ekran.areas:
        for sp in a.spaces:
            if sp.type != "VIEW_3D": continue
            sp.shading.type = "MATERIAL"; sp.shading.use_scene_lights = True; sp.shading.use_scene_world = True
            if sp.region_3d: sp.region_3d.view_perspective = "CAMERA"
            n += 1
print("PRIKAZ prozora:", n)
if "spremi" in sys.argv: bpy.ops.wm.save_mainfile()

# slika_profila.py -- slika profila za TikTok i Instagram: Wie, Weit i Little Q (29. 12. 2026.)
# Polazi od gotove scene EP42 (samo čita, ništa ne sprema u nju): sakrije baku i namještaj, namjesti lica i kvadratnu kameru.
#   blender -b "<Video -2 krug>/EP42_Dnevni_Obitelj_clean.blend" --python slika_profila.py -- <izlaz.png> [veličina]
import bpy, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import emocije as EM, lik3_lice, animacije as AN

arg = sys.argv[sys.argv.index("--") + 1:]
IZLAZ, VEL = arg[0], int(arg[1]) if len(arg) > 1 else 1080
KADAR = 29
POMAK = {"100": (0.13, 0.0, 0.0), "127": (-0.13, 0.0, -0.04), "107": (0.0, 0.0, 0.0)}   # glave bliže jedna drugoj
sc = bpy.context.scene; sc.frame_set(KADAR)
L = {k: bpy.data.objects["L3_" + k] for k in ("100", "107", "127")}

def predak(o):
    while o.parent: o = o.parent
    return o
for o in bpy.data.objects:                                             # ostaju samo tri lika i svjetla
    if o.type not in ("LIGHT", "CAMERA") and predak(o) not in L.values():
        o.hide_render = True
    elif predak(o) in L.values() and o.type == "MESH" and not o.name.startswith(("L3_", "FL1")):
        print("DIO", o.name); o.hide_render = True                     # mobiteli i tablet u rukama
for k, p in POMAK.items():
    L[k].animation_data_clear(); L[k].location = L[k].location + Vector(p)
bpy.context.view_layer.update()

glava = {k: bpy.data.objects["L3_%s_ANCHOR_eyes" % k].matrix_world.translation.copy() for k in L}
ref = sc.camera.matrix_world.translation.copy()
sred = sum(glava.values(), Vector()) / 3
kd = bpy.data.cameras.new("CAM_profil"); kam = bpy.data.objects.new("CAM_profil", kd); sc.collection.objects.link(kam)
KUT = 26.0
kd.angle = __import__("math").radians(KUT)
cilj = Vector((0.0, -0.35, 0.955)); smjer = (Vector((0.0, ref.y, 1.25)) - cilj).normalized()
kam.location = cilj + smjer * 2.45
kam.rotation_euler = (cilj - kam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = kam; bpy.context.view_layer.update()

for k, ime in (("100", "samouvjeren"), ("127", "zadovoljan"), ("107", "odusevljen")):
    t = EM.tablica()["emocije"]; ime = ime if ime in t else "veseo"
    rig = AN.rig_od(L[k]); L[k]["_oci_ime"] = "L3_%s_ANCHOR_eyes" % k
    v = EM.vrijednosti(ime, "jak"); print("LICE", k, ime, sorted(t))
    v["kapci"] = {"100": 0.0, "127": 0.25, "107": -0.3}[k]              # u malom krugu oči moraju biti otvorene
    EM._glava(L[k], rig, kam.location, 0.0, 0.0, KADAR)
    EM._lice(rig, v, KADAR); lik3_lice.pogled_u(rig, kam.location, kadar=KADAR)
sc.frame_set(KADAR)

r = sc.render; r.resolution_x = r.resolution_y = VEL; r.resolution_percentage = 100
sc.view_settings.exposure += 0.35
r.film_transparent = True; r.use_sequencer = False; r.use_compositing = False
r.image_settings.media_type = "IMAGE"; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
r.filepath = IZLAZ; bpy.ops.render.render(write_still=True)

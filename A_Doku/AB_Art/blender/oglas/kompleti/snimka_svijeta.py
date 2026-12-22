# Snimka svijeta za usporedbu prije/poslije (npr. primjena mjerila): za svaku scenu i nekoliko kadrova granice
# (AABB) svih vidljivih objekata i instanci u svijetu + položaj/smjer kamera i praznih. Ispis JSON.
# blender -b X.blend --python snimka_svijeta.py -- izlaz.json [usporedi_s.json]
import bpy, sys, json
from mathutils import Vector
arg = sys.argv[sys.argv.index("--") + 1:]
out = {}
for s in bpy.data.scenes:
    if bpy.context.window: bpy.context.window.scene = s
    f0, f1 = s.frame_start, s.frame_end
    for f in sorted({f0, (f0 + f1) // 2, f1, f0 + 7}):
        s.frame_set(f)
        dg = s.view_layers[0].depsgraph; dg.update()
        brojac = {}
        for inst in dg.object_instances:
            ob = inst.object
            kljuc = (inst.parent.original.name + ">" if inst.is_instance and inst.parent else "") + ob.original.name
            brojac[kljuc] = brojac.get(kljuc, 0) + 1
            kljuc = f"{s.name}|{f}|{kljuc}#{brojac[kljuc]}"
            M = inst.matrix_world
            if ob.type in ("MESH", "CURVE", "SURFACE", "FONT", "META", "VOLUME", "POINTCLOUD", "CURVES"):
                pts = [M @ Vector(c) for c in ob.bound_box]
                out[kljuc] = [min(p[i] for p in pts) for i in range(3)] + [max(p[i] for p in pts) for i in range(3)]
            else:
                l, r, sc = M.decompose()
                out[kljuc] = list(l) + list(r.to_euler())
json.dump(out, open(arg[0], "w"))
print("SNIMKA", len(out))
if len(arg) > 1:
    st = json.load(open(arg[1])); najg = []
    for k, v in st.items():
        if k not in out: najg.append((1e9, k, "nema")); continue
        d = max(abs(a - b) for a, b in zip(v, out[k]))
        if d > 5e-4: najg.append((d, k, ""))
    for k in out:
        if k not in st: najg.append((1e9, k, "novo"))
    najg.sort(reverse=True)
    print("RAZLIKA ukupno", len(najg), "od", len(st))
    for r in najg[:40]: print("RAZLIKA", r)

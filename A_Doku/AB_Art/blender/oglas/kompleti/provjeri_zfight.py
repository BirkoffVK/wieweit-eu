# Traži z-fighting u mrežama: plohe istog smjera u istoj ravnini (razmak < 0,5 mm) koje se preklapaju.
# blender -b <scena>.blend --python provjeri_zfight.py -- UL_Kuca_   (početak imena objekata)
import bpy, sys, bmesh
from collections import defaultdict
pre = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "UL_Kuca_"
for o in bpy.data.objects:
    if o.type != "MESH" or not o.name.startswith(pre): continue
    bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
    grupe = defaultdict(list)
    for f in bm.faces:
        if f.calc_area() < 1e-6: continue
        n = f.normal.normalized()
        if max(abs(n.x), abs(n.y), abs(n.z)) < 0.999: continue          # samo plohe poravnate s osima
        os_ = max(range(3), key=lambda i: abs(n[i])); znak = 1 if n[os_] > 0 else -1
        d = f.calc_center_median()[os_]
        grupe[(os_, znak, round(d * 2000))].append(f)
    nadeno = []
    for (os_, znak, _), fs in grupe.items():
        if len(fs) < 2: continue
        ost = [i for i in range(3) if i != os_]
        bb = [(f, [(min(v.co[i] for v in f.verts), max(v.co[i] for v in f.verts)) for i in ost]) for f in fs]
        for i in range(len(bb)):
            for j in range(i + 1, len(bb)):
                (a, A), (b, Bx) = bb[i], bb[j]
                if set(a.verts) & set(b.verts): continue
                pre_ = [min(A[k][1], Bx[k][1]) - max(A[k][0], Bx[k][0]) for k in range(2)]
                if a.material_index == b.material_index: continue               # ista boja: preklapanje se ne vidi
                if pre_[0] > 0.003 and pre_[1] > 0.003:
                    c = a.calc_center_median()
                    nadeno.append(("xyz"[os_], round(c.x, 2), round(c.y, 2), round(c.z, 2), o.data.materials[a.material_index].name, o.data.materials[b.material_index].name))
    print("ZF", o.name, len(nadeno))
    for t in sorted(set(nadeno))[:40]: print("ZF   ", t)
    bm.free()

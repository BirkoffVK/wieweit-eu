# Z-fighting IZMEĐU objekata u sceni (u svijetu, i instance kolekcija): plohe istog smjera u istoj ravnini
# (razmak < 0,5 mm), različitih objekata ili materijala, koje se preklapaju > 3 mm. Dopuna provjeri_zfight.py.
# blender -b <scena>.blend --python provjeri_zfight_scena.py -- [prefiks,prefiks...]   (zadano: sve osim PR_/Lik3_)
import bpy, sys
from collections import defaultdict
pre = tuple(sys.argv[sys.argv.index("--") + 1].split(",")) if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 1 else None
dg = bpy.context.evaluated_depsgraph_get()
grupe = defaultdict(list)
for inst in dg.object_instances:
    o = inst.object
    if o.type != "MESH": continue
    ime = o.original.name
    if ime.startswith(("PR_", "Lik3_", "L3_")) or (pre and not ime.startswith(pre)): continue
    M = inst.matrix_world.copy(); me = o.data; R = M.to_3x3()
    vlasnik = (inst.parent.original.name if inst.parent else "") + "/" + ime
    for p in me.polygons:
        if p.area < 1e-6: continue
        n = (R @ p.normal).normalized()
        if max(abs(n.x), abs(n.y), abs(n.z)) < 0.999: continue
        os_ = max(range(3), key=lambda i: abs(n[i])); znak = 1 if n[os_] > 0 else -1
        vs = [M @ me.vertices[i].co for i in p.vertices]
        d = sum(v[os_] for v in vs) / len(vs)
        ost = [i for i in range(3) if i != os_]
        bb = [(min(v[i] for v in vs), max(v[i] for v in vs)) for i in ost]
        mat = me.materials[p.material_index].name if me.materials else ""
        grupe[(os_, znak, round(d * 2000))].append((vlasnik, mat, bb, d))
nadeno = set()
for (os_, znak, _), fs in grupe.items():
    if len(fs) < 2: continue
    for i in range(len(fs)):
        for j in range(i + 1, len(fs)):
            a, b = fs[i], fs[j]
            if a[0] == b[0]: continue                                     # unutar objekta: provjeri_zfight.py
            if a[1] == b[1]: continue                                     # ista boja
            pr = [min(a[2][k][1], b[2][k][1]) - max(a[2][k][0], b[2][k][0]) for k in range(2)]
            if pr[0] > 0.003 and pr[1] > 0.003:
                nadeno.add(("xyz"[os_], round(a[3], 3), a[0], a[1], b[0], b[1]))
print("ZFS ukupno", len(nadeno))
for t in sorted(nadeno)[:60]: print("ZFS  ", t)

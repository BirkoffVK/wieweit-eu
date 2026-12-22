import bpy, json, re
SP = r"C:/Users/novar/AppData/Local/Temp/claude/s/458172485323/scratchpad/"
O = json.load(open(SP + "de_obris.json", encoding="utf-8"))
S = 0.01
cK = bpy.data.collections["Karta"]
for o in list(cK.objects):
    if o.name.startswith(("DE_", "Susjed_", "Zemlja_", "Jezero_")):
        d = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if d.users == 0:
            (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.curves).remove(d)

def rings(d):
    out, cur = [], []
    for cmd, xs, ys in re.findall(r"([MLZ])\s*(?:(-?[\d.]+),(-?[\d.]+))?", d):
        if cmd == "M":
            if cur: out.append(cur)
            cur = [(float(xs) * S, -float(ys) * S)]
        elif cmd == "L":
            cur.append((float(xs) * S, -float(ys) * S))
        elif cmd == "Z" and cur:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def area(r):
    return 0.5 * sum(r[i][0] * r[i-1][1] - r[i-1][0] * r[i][1] for i in range(len(r)))

def plate(name, d, h, m, min_area=0.012, z0=0.0):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"
    cu.extrude = h / 2 - 0.006; cu.bevel_depth = 0.006; cu.bevel_resolution = 2
    n = 0
    for r in rings(d):
        if r[0] == r[-1]: r = r[:-1]
        if len(r) < 3 or abs(area(r)) < min_area: continue
        sp = cu.splines.new("POLY"); sp.points.add(len(r) - 1); sp.use_cyclic_u = True
        for i, (x, y) in enumerate(r): sp.points[i].co = (x, y, 0, 1)
        n += 1
    o = bpy.data.objects.new(name, cu); cK.objects.link(o); cu.materials.append(m)
    o.location.z = z0 + h / 2
    return n

M = bpy.data.materials
for nb in O["nachbarn"]:
    nm = nb.get("name", "")
    if nm == "Austria": plate("Zemlja_AT", nb["d"], 0.10, M["Zemlja_AT"], z0=0.002)   # 19. 12.: z-fight (vidi s1_zfight_popravak.py)
    elif nm == "Switzerland": plate("Zemlja_CH", nb["d"], 0.10, M["Zemlja_CH"], z0=0.004)
    else: plate("Susjed_" + nm.replace(" ", "_"), nb["d"], 0.04, M["Susjedi"], z0=-0.002)
for l in O["laender"]:
    plate("DE_" + re.sub(r"\W", "_", l.get("name", "x")), l["d"], 0.10, M["Zemlja_DE"])
for s in O.get("seen", []):
    plate("Jezero_" + re.sub(r"\W", "_", s.get("name", "x")), s["d"], 0.042, M["Jezero"], z0=0.003)
result = "ok"

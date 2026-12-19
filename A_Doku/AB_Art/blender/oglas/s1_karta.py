import bpy, bmesh, json, math, re
from mathutils import Vector

SP = r"C:/Users/novar/AppData/Local/Temp/claude/s/458172485323/scratchpad/"
O = json.load(open(SP + "de_obris.json", encoding="utf-8"))
P = O["proj"]; C = math.cos(math.radians(P["lat0"])); K = P["k"]
S = 0.01  # px -> m

def geo(lat, lon):
    return Vector(((lon - P["lon0"]) * C * K * S, -(P["top"] - lat) * K * S, 0))

# ---------- scene reset ----------
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    for b in list(coll):
        coll.remove(b)
for c in list(bpy.data.collections):
    bpy.data.collections.remove(c)

def coll(name):
    c = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(c)
    return c

def mat(name, hexcol, rough=0.6):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    h = hexcol.lstrip("#")
    srgb = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    b.inputs["Base Color"].default_value = (*lin, 1)
    b.inputs["Roughness"].default_value = rough
    return m

M = {
    "board": mat("Ploca", "#E9D3AE"), "boardedge": mat("PlocaRub", "#C9A77A"),
    "sea": mat("More", "#BFDCE0"),
    "DE": mat("Zemlja_DE", "#F2B84B"), "AT": mat("Zemlja_AT", "#E8775A"), "CH": mat("Zemlja_CH", "#3FA58F"),
    "nb": mat("Susjedi", "#EFE4CC"), "lake": mat("Jezero", "#9FCFD6"),
}

# ---------- path parsing ----------
def rings(d):
    out, cur = [], []
    for cmd, xs, ys in re.findall(r"([MLZ])\s*(?:(-?[\d.]+),(-?[\d.]+))?", d):
        if cmd == "M":
            if cur: out.append(cur)
            cur = [(float(xs) * S, -float(ys) * S)]
        elif cmd == "L":
            cur.append((float(xs) * S, -float(ys) * S))
        elif cmd == "Z":
            if cur: out.append(cur); cur = []
    if cur: out.append(cur)
    return [r for r in out if len(r) >= 3]

def area(r):
    return 0.5 * sum(r[i][0] * r[i-1][1] - r[i-1][0] * r[i][1] for i in range(len(r)))

def prism(name, d, z0, h, material, col, min_area=0.002):
    bm = bmesh.new()
    for r in rings(d):
        if abs(area(r)) < min_area: continue
        if r[0] == r[-1]: r = r[:-1]
        vs = [bm.verts.new((x, y, z0 + h)) for x, y in r]
        try:
            f = bm.faces.new(vs)
        except ValueError:
            continue
    bm.normal_update()
    for f in bm.faces:
        if f.normal.z < 0: f.normal_flip()
    ext = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces))
    down = [e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=down, vec=(0, 0, -h))
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); col.objects.link(ob)
    me.materials.append(material)
    bev = ob.modifiers.new("Bevel", "BEVEL"); bev.width = 0.012; bev.segments = 2; bev.limit_method = "ANGLE"
    return ob

cK = coll("Karta")

# board: rounded slab around DACH
xs = [geo(55.4, 5.2).x, geo(45.6, 17.6).x]; ys = [geo(55.6, 5.2).y, geo(45.4, 5.2).y]
cx, cy = sum(xs) / 2, sum(ys) / 2; w, hgt = xs[1] - xs[0], ys[0] - ys[1]
bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, -0.15))
b = bpy.context.object; b.name = "Ploca"; b.scale = (w, hgt, 0.3)
for c in b.users_collection: c.objects.unlink(b)
cK.objects.link(b); b.data.materials.append(M["board"])
bv = b.modifiers.new("Bevel", "BEVEL"); bv.width = 0.25; bv.segments = 6
bpy.ops.object.transform_apply(scale=True) if False else None

# sea plane slightly above board (north)
bpy.ops.mesh.primitive_plane_add(size=1, location=(cx, cy, 0.001))
sea = bpy.context.object; sea.name = "More"; sea.scale = (w - 0.3, hgt - 0.3, 1)
for c in sea.users_collection: c.objects.unlink(sea)
cK.objects.link(sea); sea.data.materials.append(M["sea"])

for n in O["nachbarn"]:
    iso = n.get("iso") or ""
    nm = n.get("name", "")
    if nm in ("Austria",) or iso in ("AT",):
        prism("Zemlja_AT", n["d"], 0.0, 0.10, M["AT"], cK)
    elif nm in ("Switzerland",) or iso in ("CH",):
        prism("Zemlja_CH", n["d"], 0.0, 0.10, M["CH"], cK)
    else:
        prism("Susjed_" + nm.replace(" ", "_"), n["d"], 0.0, 0.04, M["nb"], cK)

for l in O["laender"]:
    prism("DE_" + re.sub(r"\W", "_", l.get("name", "x")), l["d"], 0.0, 0.10, M["DE"], cK)

for s in O.get("seen", []):
    prism("Jezero_" + re.sub(r"\W", "_", s.get("name", "x")), s["d"], 0.0, 0.105, M["lake"], cK)

result = {"nachbarn": [n.get("name") for n in O["nachbarn"]], "laender": len(O["laender"]),
          "board": [cx, cy, w, hgt]}

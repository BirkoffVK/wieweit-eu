# Kućice oko stanica, uvijek izvan smjerova pruga (zamjenjuje dio "towns" iz s1_vlak.py).
import bpy, bmesh, math, random
from mathutils import Vector, Matrix

SP = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/"
src = open(SP + "s1_vlak.py", encoding="utf-8").read()
ns = {}
exec(src.split("# ---------- rails + sleepers ----------")[0].split("for n in (\"Gradovi\"")[0], ns)
exec("G = " + src.split("G = ")[1].split("E = ")[0], ns)
exec("E = " + src.split("E = ")[1].split("# ----------")[0], ns)
geo, G, E = ns["geo"], ns["G"], ns["E"]

c = bpy.data.collections.get("Gradovi")
for o in list(c.objects):
    me = o.data; bpy.data.objects.remove(o, do_unlink=True)
    if me.users == 0: bpy.data.meshes.remove(me)

M = bpy.data.materials
walls = [M["Kuca_naranca"], M["Kuca_tirkiz"], M["Kuca_ljub"], M["Kuca_plava"]]
random.seed(7)

def box(bm, center, size, rotz):
    m = Matrix.Translation(center) @ Matrix.Rotation(rotz, 4, "Z") @ Matrix.Diagonal((*size, 1))
    bmesh.ops.create_cube(bm, size=1.0, matrix=m)

def angdiff(a, b):
    return abs((a - b + math.pi) % (2 * math.pi) - math.pi)

bm_st, bm_r = bmesh.new(), bmesh.new()
bm_h = {i: bmesh.new() for i in range(4)}
BIG = ("Hamburg", "Berlin", "Muenchen", "Wien", "Zuerich", "Frankfurt", "Koeln", "Hannover")
# grad na ruti vlaka: kućice dalje od kolosijeka da ne ulaze u kadar s vlakom
for name, (lat, lon) in G.items():
    cpos = geo(lat, lon)
    dirs = []
    for a, b in E:
        if name in (a, b):
            o = b if a == name else a
            d = geo(*G[o]) - cpos
            dirs.append(math.atan2(d.y, d.x))
    bmesh.ops.create_cone(bm_st, cap_ends=True, segments=32, radius1=0.12, radius2=0.12, depth=0.02,
                          matrix=Matrix.Translation(cpos + Vector((0, 0, 0.01))))
    n = 3 if name in BIG else 2
    placed = []
    tries = 0
    while len(placed) < n and tries < 400:
        tries += 1
        ang = random.uniform(0, 2 * math.pi)
        if any(angdiff(ang, d) < math.radians(38) for d in dirs):
            continue
        if any(angdiff(ang, p) < math.radians(40) for p in placed):
            continue
        placed.append(ang)
    for k, ang in enumerate(placed):
        r = random.uniform(0.19, 0.25)
        pos = cpos + Vector((math.cos(ang) * r, math.sin(ang) * r, 0))
        hgt = random.uniform(0.06, 0.11) * (1.3 if name in BIG else 1)
        rot = ang + random.uniform(-0.2, 0.2)
        box(bm_h[(k + len(name)) % 4], pos + Vector((0, 0, hgt / 2)), (0.07, 0.06, hgt), rot)
        m = Matrix.Translation(pos + Vector((0, 0, hgt + 0.025))) @ Matrix.Rotation(rot + math.pi / 4, 4, "Z")
        bmesh.ops.create_cone(bm_r, cap_ends=True, segments=4, radius1=0.058, radius2=0.0, depth=0.05, matrix=m)

def put(bmx, name, m):
    me = bpy.data.meshes.new(name); bmx.to_mesh(me); bmx.free()
    o = bpy.data.objects.new(name, me); c.objects.link(o); me.materials.append(m)
    bv = o.modifiers.new("Bevel", "BEVEL"); bv.width = 0.004; bv.segments = 2

put(bm_st, "Stanice", M["Stanica"]); put(bm_r, "Krovovi", M["Krov"])
for i in range(4): put(bm_h[i], "Kuce_%d" % i, walls[i])
result = {"ok": 1}

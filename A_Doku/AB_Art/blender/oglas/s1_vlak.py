import bpy, bmesh, json, math
from mathutils import Vector, Matrix

SP = r"C:/Users/novar/AppData/Local/Temp/claude/s/458172485323/scratchpad/"
O = json.load(open(SP + "de_obris.json", encoding="utf-8"))
P = O["proj"]; C = math.cos(math.radians(P["lat0"])); K = P["k"]; S = 0.01
Z = 0.10  # top of DACH land

def geo(lat, lon, z=Z):
    return Vector(((lon - P["lon0"]) * C * K * S, -(P["top"] - lat) * K * S, z))

for n in ("Gradovi", "Pruge", "Vlak", "Kamera_Svjetlo"):
    c = bpy.data.collections.get(n)
    if c:
        for ob in list(c.objects): bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.collections.remove(c)

def coll(name):
    c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); return c

def mat(name, hexcol, rough=0.55, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    h = hexcol.lstrip("#")
    lin = [((int(h[i:i+2], 16) / 255 + 0.055) / 1.055) ** 2.4 for i in (0, 2, 4)]
    b.inputs["Base Color"].default_value = (*lin, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*lin, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m

M = dict(
    rail=mat("Tracnica", "#5A4A42", 0.4), sleeper=mat("Prag", "#8B5E3C"),
    stop=mat("Stanica", "#FFF6E6"), roof=mat("Krov", "#D9472B"),
    w1=mat("Kuca_naranca", "#F5A623"), w2=mat("Kuca_tirkiz", "#1E9A8A"),
    w3=mat("Kuca_ljub", "#6B3E75"), w4=mat("Kuca_plava", "#3A6EA5"),
    trail=mat("Trag", "#FFD34D", 0.4, 0.6),
    loco=mat("Lok_crvena", "#D9472B", 0.35), cab=mat("Lok_zelena", "#2F7D4A", 0.45),
    cream=mat("Krem", "#FFF1D6", 0.5), dark=mat("Tamna", "#2B2B30", 0.5),
    wag1=mat("Vagon_tirkiz", "#1E9A8A", 0.4), wag2=mat("Vagon_naranca", "#F5A623", 0.4),
    glass=mat("Staklo", "#BFE3EA", 0.15), gold=mat("Mjed", "#E2B13C", 0.3),
)

G = {  # lat, lon
    "Hamburg": (53.55, 9.99), "Bremen": (53.08, 8.80), "Berlin": (52.52, 13.40), "Hannover": (52.37, 9.73),
    "Koeln": (50.94, 6.96), "Kassel": (51.32, 9.50), "Frankfurt": (50.11, 8.68), "Leipzig": (51.34, 12.37),
    "Dresden": (51.05, 13.74), "Nuernberg": (49.45, 11.08), "Wuerzburg": (49.79, 9.95), "Stuttgart": (48.78, 9.18),
    "Muenchen": (48.14, 11.58), "Salzburg": (47.81, 13.04), "Linz": (48.31, 14.29), "Wien": (48.21, 16.37),
    "Innsbruck": (47.27, 11.39), "Zuerich": (47.38, 8.54), "Basel": (47.56, 7.59), "Bern": (46.95, 7.45),
    "Karlsruhe": (49.01, 8.40),
}
E = [("Hamburg", "Bremen"), ("Hamburg", "Hannover"), ("Hamburg", "Berlin"), ("Bremen", "Hannover"),
     ("Hannover", "Berlin"), ("Hannover", "Kassel"), ("Hannover", "Koeln"), ("Kassel", "Frankfurt"),
     ("Koeln", "Frankfurt"), ("Frankfurt", "Wuerzburg"), ("Wuerzburg", "Nuernberg"), ("Frankfurt", "Karlsruhe"),
     ("Karlsruhe", "Stuttgart"), ("Karlsruhe", "Basel"), ("Stuttgart", "Muenchen"), ("Berlin", "Leipzig"),
     ("Leipzig", "Dresden"), ("Leipzig", "Nuernberg"), ("Nuernberg", "Muenchen"), ("Muenchen", "Salzburg"),
     ("Salzburg", "Linz"), ("Linz", "Wien"), ("Muenchen", "Innsbruck"), ("Stuttgart", "Zuerich"),
     ("Basel", "Zuerich"), ("Zuerich", "Bern"), ("Basel", "Bern"), ("Wuerzburg", "Stuttgart")]

# ---------- rails + sleepers ----------
cP = coll("Pruge")
GAUGE, STEP = 0.028, 0.045
bm = bmesh.new()
def box(bm, center, size, rotz):
    m = Matrix.Translation(center) @ Matrix.Rotation(rotz, 4, "Z") @ Matrix.Diagonal((*size, 1))
    bmesh.ops.create_cube(bm, size=1.0, matrix=m)
for a, b in E:
    p, q = geo(*G[a]), geo(*G[b])
    d = q - p; L = d.length; ang = math.atan2(d.y, d.x)
    n = int(L / STEP)
    for i in range(1, n):
        box(bm, p + d * (i / n) + Vector((0, 0, 0.004)), (0.012, 0.085, 0.008), ang)
me = bpy.data.meshes.new("Pragovi"); bm.to_mesh(me); bm.free()
ob = bpy.data.objects.new("Pragovi", me); cP.objects.link(ob); me.materials.append(M["sleeper"])

cu = bpy.data.curves.new("Tracnice", "CURVE"); cu.dimensions = "3D"
cu.bevel_depth = 0.006; cu.bevel_resolution = 2
for a, b in E:
    p, q = geo(*G[a]), geo(*G[b]); d = (q - p).normalized()
    side = Vector((-d.y, d.x, 0)) * GAUGE
    for s in (side, -side):
        sp = cu.splines.new("POLY"); sp.points.add(1)
        for i, v in enumerate((p + s, q + s)):
            sp.points[i].co = (v.x, v.y, v.z + 0.014, 1)
ob = bpy.data.objects.new("Tracnice", cu); cP.objects.link(ob); cu.materials.append(M["rail"])

# ---------- towns ----------
cG = coll("Gradovi")
import random; random.seed(7)
walls = [M["w1"], M["w2"], M["w3"], M["w4"]]
bm_st, bm_h = bmesh.new(), {i: bmesh.new() for i in range(4)}
bm_r = bmesh.new()
for name, (lat, lon) in G.items():
    c = geo(lat, lon)
    bmesh.ops.create_cone(bm_st, cap_ends=True, segments=32, radius1=0.12, radius2=0.12, depth=0.02,
                          matrix=Matrix.Translation(c + Vector((0, 0, 0.01))))
    big = name in ("Hamburg", "Berlin", "Muenchen", "Wien", "Zuerich", "Frankfurt", "Koeln", "Hannover")
    for k in range(3 if big else 2):
        ang = random.uniform(0, 6.28); r = random.uniform(0.17, 0.24)
        pos = c + Vector((math.cos(ang) * r, math.sin(ang) * r, 0))
        hgt = random.uniform(0.06, 0.11) * (1.3 if big else 1)
        rot = random.uniform(-0.4, 0.4)
        box(bm_h[k % 4 if not big else (k + len(name)) % 4], pos + Vector((0, 0, hgt / 2)), (0.07, 0.06, hgt), rot)
        m = Matrix.Translation(pos + Vector((0, 0, hgt + 0.025))) @ Matrix.Rotation(rot + math.pi / 4, 4, "Z")
        bmesh.ops.create_cone(bm_r, cap_ends=True, segments=4, radius1=0.058, radius2=0.0, depth=0.05, matrix=m)
def put(bmx, name, m):
    me = bpy.data.meshes.new(name); bmx.to_mesh(me); bmx.free()
    o = bpy.data.objects.new(name, me); cG.objects.link(o); me.materials.append(m)
    bv = o.modifiers.new("Bevel", "BEVEL"); bv.width = 0.004; bv.segments = 2
put(bm_st, "Stanice", M["stop"]); put(bm_r, "Krovovi", M["roof"])
for i in range(4): put(bm_h[i], "Kuce_%d" % i, walls[i])

# ---------- route (resampled) ----------
ROUTE = ["Hamburg", "Hannover", "Kassel", "Frankfurt", "Wuerzburg", "Nuernberg", "Muenchen", "Salzburg", "Linz", "Wien"]
pts, marks = [], {}
DS = 0.02
for i in range(len(ROUTE) - 1):
    p, q = geo(*G[ROUTE[i]]), geo(*G[ROUTE[i + 1]])
    if i == 0: marks[ROUTE[0]] = 0
    n = max(1, int((q - p).length / DS))
    for j in range(n):
        pts.append(p.lerp(q, j / n))
    marks[ROUTE[i + 1]] = len(pts)
pts.append(geo(*G[ROUTE[-1]]))
NSEG = len(pts) - 1
FR = {k: v / NSEG for k, v in marks.items()}
LEN = sum((pts[i + 1] - pts[i]).length for i in range(NSEG))

cV = coll("Vlak")
rc = bpy.data.curves.new("Ruta", "CURVE"); rc.dimensions = "3D"; rc.resolution_u = 1
sp = rc.splines.new("POLY"); sp.points.add(len(pts) - 1)
for i, v in enumerate(pts): sp.points[i].co = (v.x, v.y, v.z + 0.022, 1)
rc.path_duration = 1000
ruta = bpy.data.objects.new("Ruta", rc); cV.objects.link(ruta)
ruta.hide_render = True

tc = rc.copy(); tc.name = "TragKrivulja"
tc.bevel_depth = 0.07; tc.bevel_resolution = 3
tc.use_fill_caps = True
trag = bpy.data.objects.new("Trag", tc); cV.objects.link(trag); tc.materials.append(M["trail"])
trag.scale.z = 0.12; trag.location.z = Z * (1 - 0.12) - 0.002  # flatten onto land

# ---------- train ----------
def part(name, kind, loc, size, m, parent, rot=(0, 0, 0), bevel=0.01):
    if kind == "box":
        bpy.ops.mesh.primitive_cube_add(size=1)
    else:
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.5, depth=1)
    o = bpy.context.object; o.name = name
    for c in o.users_collection: c.objects.unlink(o)
    cV.objects.link(o)
    o.location = loc; o.scale = size; o.rotation_euler = rot
    o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new("Bevel", "BEVEL"); bv.width = bevel; bv.segments = 3
    o.parent = parent
    bpy.ops.object.shade_smooth() if kind == "cyl" else None
    return o

def rig(name):
    e = bpy.data.objects.new(name, None); cV.objects.link(e); e.empty_display_size = 0.1
    fp = e.constraints.new("FOLLOW_PATH"); fp.target = ruta; fp.use_fixed_location = True
    fp.use_curve_follow = True; fp.forward_axis = "FORWARD_X"; fp.up_axis = "UP_Z"
    b = bpy.data.objects.new(name + "_Tijelo", None); cV.objects.link(b); b.parent = e; b.empty_display_size = 0.05
    return e, b

H = 0.012  # wheel axle height above rail top
lok, lokT = rig("Lok")
part("Lok_Sasija", "box", (0, 0, 0.03), (0.30, 0.11, 0.03), M["dark"], lokT, bevel=0.006)
part("Lok_Kotao", "cyl", (0.045, 0, 0.085), (0.11, 0.11, 0.19), M["loco"], lokT, rot=(0, math.pi / 2, 0), bevel=0)
part("Lok_Nos", "cyl", (0.142, 0, 0.085), (0.105, 0.105, 0.012), M["gold"], lokT, rot=(0, math.pi / 2, 0), bevel=0)
part("Lok_Kabina", "box", (-0.10, 0, 0.11), (0.11, 0.13, 0.13), M["cab"], lokT, bevel=0.012)
part("Lok_Krov", "box", (-0.10, 0, 0.183), (0.135, 0.155, 0.02), M["cream"], lokT, bevel=0.008)
part("Lok_Prozor_L", "box", (-0.10, 0.066, 0.13), (0.06, 0.004, 0.045), M["glass"], lokT, bevel=0.002)
part("Lok_Prozor_D", "box", (-0.10, -0.066, 0.13), (0.06, 0.004, 0.045), M["glass"], lokT, bevel=0.002)
part("Lok_Dimnjak", "cyl", (0.10, 0, 0.16), (0.035, 0.035, 0.06), M["dark"], lokT, bevel=0)
part("Lok_DimnjakVrh", "cyl", (0.10, 0, 0.192), (0.05, 0.05, 0.014), M["dark"], lokT, bevel=0)
part("Lok_Kupola", "cyl", (0.02, 0, 0.145), (0.04, 0.04, 0.03), M["gold"], lokT, bevel=0)
for i, x in enumerate((0.09, 0.0, -0.09)):
    for side in (1, -1):
        part("Lok_Kotac_%d_%d" % (i, side), "cyl", (x, side * 0.058, 0.035), (0.06, 0.06, 0.018), M["dark"], lokT,
             rot=(math.pi / 2, 0, 0), bevel=0)

wagons = []
for wi, wm in enumerate((M["wag1"], M["wag2"])):
    w, wt = rig("Vagon%d" % (wi + 1))
    part("V%d_Sasija" % wi, "box", (0, 0, 0.03), (0.22, 0.11, 0.03), M["dark"], wt, bevel=0.006)
    part("V%d_Tijelo" % wi, "box", (0, 0, 0.1), (0.22, 0.125, 0.11), wm, wt, bevel=0.015)
    part("V%d_Krov" % wi, "box", (0, 0, 0.165), (0.235, 0.14, 0.022), M["cream"], wt, bevel=0.009)
    for side in (1, -1):
        for j, x in enumerate((-0.06, 0.06)):
            part("V%d_Prozor_%d_%d" % (wi, j, side), "box", (x, side * 0.063, 0.11), (0.05, 0.004, 0.04), M["glass"], wt, bevel=0.002)
            part("V%d_Kotac_%d_%d" % (wi, j, side), "cyl", (x, side * 0.058, 0.035), (0.055, 0.055, 0.018), M["dark"], wt,
                 rot=(math.pi / 2, 0, 0), bevel=0)
    wagons.append((w, wt))

# ---------- animation ----------
scn = bpy.context.scene
scn.render.fps = 30; scn.frame_start = 1; scn.frame_end = 360
GAP = 0.27 / LEN

def ease_keys(obj, path, keys, interp="BEZIER"):
    for f, v in keys:
        setattr(obj, path, v) if "." not in path else None
    return

def set_factor_keys(e, keys):
    fp = e.constraints["Follow Path"]
    for f, v in keys:
        fp.offset_factor = max(0.0, min(1.0, v)); fp.keyframe_insert("offset_factor", frame=f)

lead = 0.30 / LEN  # loco front slightly past station center
f_ham, f_han, f_wien = FR["Hamburg"], FR["Hannover"], FR["Wien"]
start = f_ham + 2 * GAP + 0.02 / LEN
KEYS = [(1, start), (8, start), (34, f_han), (72, f_han), (250, f_wien)]
set_factor_keys(lok, KEYS)
for i, (w, wt) in enumerate(wagons):
    set_factor_keys(w, [(f, v - (i + 1) * GAP) for f, v in KEYS])

# trail grows behind the loco
tc.bevel_factor_start = 0.0
for f, v in [(1, f_ham), (8, f_ham), (34, f_han), (72, f_han), (250, f_wien)]:
    tc.bevel_factor_end = max(0.001, v); tc.keyframe_insert("bevel_factor_end", frame=f)

# hop + squash on body empties (arrivals at 34 and 250, start at 8 and 72)
def bounce(body, f0, amp):
    for df, z, sx, sz in [(0, 0, 1, 1), (3, 0, 1.08, 0.88), (7, amp, 0.95, 1.08), (12, 0, 1.06, 0.92), (17, 0, 1, 1)]:
        body.location.z = z; body.scale = (sx, 1, sz)
        body.keyframe_insert("location", index=2, frame=f0 + df); body.keyframe_insert("scale", frame=f0 + df)
for e, b in [(lok, lokT)] + wagons:
    b.location.z = H * 0
    bounce(b, 34, 0.05); bounce(b, 250, 0.08)
    # small anticipation before long ride
    for df, sx, sz in [(60, 1, 1), (66, 0.92, 1.08), (72, 1.04, 0.96), (76, 1, 1)]:
        b.scale = (sx, 1, sz); b.keyframe_insert("scale", frame=df)

for a in list(bpy.data.actions):
    for fc in getattr(a, "fcurves", []):
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"; kp.easing = "AUTO"

result = {"LEN": LEN, "FR": FR, "nseg": NSEG}

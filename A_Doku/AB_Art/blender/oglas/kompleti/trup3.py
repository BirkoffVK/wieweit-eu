# RECEPT: savitljivi trup za likove L3 (21. 12. 2026.). Isti na svakom liku (srednji 100, mali 107, cura 127, ...),
# pa se animacije prenose s lika na lik. Prvo izveden na srednjem (FL100); poslije isto u LKU-u i Unityju.
#
# Kostur:
#   tijelo  - ostaje kakva jest (kukovi -> vrat; sve postojeće animacije je pomiču kao cijeli trup)
#   trbuh   - nova, od 1/3 do 2/3 visine trupa (tijelo.head -> tijelo.tail), roditelj tijelo
#   prsa    - nova, od 2/3 visine do vrata, roditelj trbuh
#   glava, nadlaktica_L, nadlaktica_R prelaze s tijelo na prsa; noge ostaju na tijelo.
#   Savijanje = rotacija kosti trbuh i prsa (euler XYZ, lokalno; os Y kosti = uz trup, Z = naprijed):
#   X + naprijed / - natrag, Y okret trupa oko osi (radijalno, + = lice ulijevo), Z nagib u stranu.
#   U mirovanju (0, 0, 0) lik je isti kao prije.
# Mreža trupa (L3_<n>_body, jedina mreža na kosti tijelo):
#   8 vodoravnih rezova jednako razmaknutih od kukova do vrata (visina trupa / 9), težine tijelo / trbuh / prsa s
#   pretapanjem širine 1/6 visine trupa oko obje granice; umjesto krute veze na kost - modifikator Armature (prvi).
# Sidra (L3_<n>_ANCHOR_*) na kosti tijelo ili na mreži trupa (LKU: djeca mreže body) prelaze na kost u čijoj su
# visini: ispod 1/3 tijelo, do 2/3 trbuh, iznad prsa (vrat i gumbi idu s prsima). Oprema na sidrima ide s njima.
#
# Upotreba:  import trup3; trup3.primijeni(korijen)      (korijen = objekt L3_<n>)
#   - u skripti finalnog lika (finalni/likovi/FL<n>_*.py) poslije doradi_lik: mreža FL<n>_body dobije rezove i težine
#   - u skripti epizode odmah nakon uvoza lika (prije animacija): kostur + Armature; u _clean finalni.povezi() stavi
#     mrežu FL<n>_body (s istim grupama), modifikator ostaje. Bez primijeni() lik je krut kao prije (grupe se ne koriste).
# Ponovni poziv ne radi ništa (sve provjerava).
import bpy, bmesh
from mathutils import Vector, Matrix

KOSTI = ("tijelo", "trbuh", "prsa")
REZOVA = 8
NA_PRSA = ("glava", "nadlaktica_L", "nadlaktica_R")


def rig_od(korijen):
    return bpy.data.objects[korijen.name + "_RIG"]


def visine(rig):
    """(z0, z1, z2, z3) u prostoru kostura: kukovi, granica tijelo/trbuh, trbuh/prsa, vrat"""
    t = rig.data.bones["tijelo"]; z0, z3 = t.head_local.z, t.tail_local.z
    return z0, z0 + (z3 - z0) / 3, z0 + 2 * (z3 - z0) / 3, z3


def kosti(rig):
    if "trbuh" in rig.data.bones: return False
    z0, z1, z2, z3 = visine(rig)
    vl = bpy.context.view_layer; stari = vl.objects.active; skriven = rig.hide_viewport
    rig.hide_viewport = False; rig.hide_set(False); vl.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    eb = rig.data.edit_bones; t = eb["tijelo"]; x, y = t.head.x, t.head.y
    tr = eb.new("trbuh"); tr.head = (x, y, z1); tr.tail = (x, y, z2); tr.roll = t.roll; tr.parent = t; tr.use_deform = True
    pr = eb.new("prsa"); pr.head = (x, y, z2); pr.tail = (x, y, z3); pr.roll = t.roll; pr.parent = tr; pr.use_deform = True
    for n in NA_PRSA:
        if n in eb: eb[n].use_connect = False; eb[n].parent = pr
    bpy.ops.object.mode_set(mode="OBJECT")
    for n in ("trbuh", "prsa"): rig.pose.bones[n].rotation_mode = "XYZ"
    vl.objects.active = stari; rig.hide_viewport = skriven
    return True


def _mirovanje(rig, da):
    rig.data.pose_position = "REST" if da else "POSE"; bpy.context.view_layer.update()


def _glatko(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)


def mreza(o, rig):
    """8 rezova i težine tijelo/trbuh/prsa na mreži o (u mirovanju kostura). Povezana mreža se ne dira."""
    if o.data.library or "trbuh" in o.vertex_groups: return False
    z0, z1, z2, z3 = visine(rig); h = z3 - z0; b = h / 6
    _mirovanje(rig, True)
    Mo = rig.matrix_world.inverted() @ o.matrix_world; Mi = Mo.inverted()
    bm = bmesh.new(); bm.from_mesh(o.data)
    no = (Mo.to_3x3().transposed() @ Vector((0, 0, 1))).normalized()
    for i in range(REZOVA):
        z = z0 + h * (i + 1) / (REZOVA + 1)
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-5, plane_co=Mi @ Vector((0, 0, z)), plane_no=no)
    bm.to_mesh(o.data); bm.free(); o.data.update()
    g = {n: o.vertex_groups.new(name=n) for n in KOSTI}
    for v in o.data.vertices:
        z = (Mo @ v.co).z
        t1 = _glatko((z - (z1 - b / 2)) / b); t2 = _glatko((z - (z2 - b / 2)) / b)
        for n, w in (("tijelo", 1 - t1), ("trbuh", t1 - t2), ("prsa", t2)):
            if w > 1e-4: g[n].add([v.index], w, "REPLACE")
    _mirovanje(rig, False)
    return True


def pretvori(o, rig):
    """kruta veza na kost -> roditelj kostur + Armature (u mirovanju, mreža ostaje na mjestu)"""
    if any(m.type == "ARMATURE" for m in o.modifiers): return False
    _mirovanje(rig, True)
    M = o.matrix_world.copy()
    o.parent = rig; o.parent_type = "OBJECT"; o.parent_bone = ""; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_world = M
    md = o.modifiers.new("Trup", "ARMATURE"); md.object = rig; md.use_vertex_groups = True; md.use_bone_envelopes = False
    o.modifiers.move(o.modifiers.find(md.name), 0)
    _mirovanje(rig, False)
    return True


def sidra(rig, trup=()):
    z0, z1, z2, z3 = visine(rig)
    _mirovanje(rig, True)
    na_kosti = [o for o in rig.children if o.type == "EMPTY" and o.parent_type == "BONE" and o.parent_bone == "tijelo"]
    na_mrezi = [c for m in trup for c in m.children if c.type == "EMPTY"]          # LKU: sidra su djeca mreže trupa
    for o in na_kosti + na_mrezi:
        M = o.matrix_world.copy(); z = (rig.matrix_world.inverted() @ M.translation).z
        n = "prsa" if z >= z2 else ("trbuh" if z >= z1 else "tijelo")
        if o in na_kosti and n == "tijelo": continue
        o.parent = rig; o.parent_type = "BONE"; o.parent_bone = n; o.matrix_parent_inverse = Matrix.Identity(4)
        bpy.context.view_layer.update(); o.matrix_world = M
    _mirovanje(rig, False)


def primijeni(korijen):
    """savitljivi trup na liku (kostur, rezovi i težine, Armature, sidra). Vrati popis promijenjenih mreža."""
    rig = rig_od(korijen)
    kosti(rig)
    trup = [o for o in rig.children if o.type == "MESH" and o.parent_type == "BONE" and o.parent_bone == "tijelo"]
    for o in trup:
        mreza(o, rig); pretvori(o, rig)
    sidra(rig, trup)
    bpy.context.view_layer.update()
    print("TRUP3", korijen.name, "mreže", [o.name for o in trup])
    return trup

# Zajednički alati za proceduralna vozila (parna lokomotiva, moderni vlak, autobus, auto).
# Mjere u metrima "igračke"; x = naprijed, y = lijevo, z = gore; vrh tračnice z = 0.
# 21. 12. 2026.: moderni vlak, autobus i auto imaju FINALNE modele FP013-FP015 - njihove skripte su
# finalni/predmeti/FP013_ModerniVlak.py, FP014_Autobus.py, FP015_Auto.py (kod prenesen odavde, alati zamrznuti u
# finalni/finalni_lib.py). Dorada vozila za filmove ide SAMO tamo; ovdje izmjene ne mijenjaju finalne modele.
import bpy, bmesh, math
from mathutils import Matrix, Vector

def lin(hexcol):
    h = hexcol.lstrip("#")
    return [((int(h[i:i+2], 16) / 255 + 0.055) / 1.055) ** 2.4 if int(h[i:i+2], 16) / 255 > 0.04045
            else int(h[i:i+2], 16) / 255 / 12.92 for i in (0, 2, 4)]

def mat(name, hexcol, rough=0.5, metal=0.0, emit=0.0, coat=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    c = lin(hexcol)
    b.inputs["Base Color"].default_value = (*c, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*c, 1)
        b.inputs["Emission Strength"].default_value = emit
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.15
    return m

AX = {"x": Matrix.Rotation(math.pi / 2, 4, "Y"), "y": Matrix.Rotation(-math.pi / 2, 4, "X"), "z": Matrix.Identity(4)}

class Gradnja:
    """Skuplja geometriju u jedan bmesh s indeksima materijala."""
    def __init__(self, name, mats):
        self.name, self.mats = name, list(mats)
        self.bm = bmesh.new()
    def _mi(self, m):
        if m not in self.mats: self.mats.append(m)
        return self.mats.index(m)
    def _tag(self, before, m, smooth):
        i = self._mi(m)
        for f in self.bm.faces:
            if f not in before:
                f.material_index = i; f.smooth = smooth
    def box(self, c, size, m, rot=None, smooth=False):
        before = set(self.bm.faces)
        R = rot if rot is not None else Matrix.Identity(4)
        M = Matrix.Translation(Vector(c)) @ R @ Matrix.Diagonal((*size, 1))
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=M)
        self._tag(before, m, smooth)
    def cyl(self, c, r, depth, m, axis="z", seg=32, r2=None, rot=None, smooth=True):
        before = set(self.bm.faces)
        R = (rot if rot is not None else Matrix.Identity(4)) @ AX[axis]
        M = Matrix.Translation(Vector(c)) @ R
        bmesh.ops.create_cone(self.bm, cap_ends=True, segments=seg, radius1=r, radius2=(r if r2 is None else r2),
                              depth=depth, matrix=M)
        self._tag(before, m, smooth)
    def ploca(self, c, w, h, r, t, m, rot=None, seg=6, smooth=False):
        """Zaobljeni pravokutnik w x h (lokalno x, z), debljina t po y, polumjer kuta r."""
        before = set(self.bm.faces)
        r = min(r, w / 2 - 1e-4, h / 2 - 1e-4)
        pts = []
        for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
            for k in range(seg + 1):
                a = math.radians(a0 + 90 * k / seg)
                pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
        R = rot if rot is not None else Matrix.Identity(4)
        M = Matrix.Translation(Vector(c)) @ R
        f = [self.bm.verts.new(M @ Vector((x, t / 2, z))) for x, z in pts]
        b = [self.bm.verts.new(M @ Vector((x, -t / 2, z))) for x, z in pts]
        self.bm.faces.new(f); self.bm.faces.new(list(reversed(b)))
        n = len(pts)
        for i in range(n):
            j = (i + 1) % n
            self.bm.faces.new((f[j], f[i], b[i], b[j]))
        self._tag(before, m, smooth)
    def sphere(self, c, r, m, seg=16, scale=(1, 1, 1), rot=None):
        before = set(self.bm.faces)
        R = rot if rot is not None else Matrix.Identity(4)
        M = Matrix.Translation(Vector(c)) @ R @ Matrix.Diagonal((*scale, 1))
        bmesh.ops.create_uvsphere(self.bm, u_segments=seg, v_segments=max(6, seg // 2), radius=r, matrix=M)
        self._tag(before, m, True)
    def lathe(self, c, profile, m, axis="z", seg=40, rot=None, smooth=True):
        """profile: [(r, h), ...] od dna prema vrhu; zatvara se automatski na osi ako r=0."""
        before = set(self.bm.faces)
        tmp = bmesh.new()
        vs = [tmp.verts.new((r, 0, h)) for r, h in profile]
        es = [tmp.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
        bmesh.ops.spin(tmp, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=seg, use_merge=True)
        bmesh.ops.remove_doubles(tmp, verts=tmp.verts, dist=1e-5)
        R = (rot if rot is not None else Matrix.Identity(4)) @ AX[axis]
        bmesh.ops.transform(tmp, matrix=Matrix.Translation(Vector(c)) @ R, verts=tmp.verts)
        me = bpy.data.meshes.new("_tmp"); tmp.to_mesh(me); tmp.free()
        self.bm.from_mesh(me); bpy.data.meshes.remove(me)
        self._tag(before, m, smooth)
    def torus(self, c, R, r, m, axis="z", seg=40, rseg=10):
        prof = [(R + r * math.cos(a), r * math.sin(a)) for a in [2 * math.pi * i / rseg for i in range(rseg + 1)]]
        self.lathe(c, prof, m, axis=axis, seg=seg)
    def rod(self, p, q, r, m, seg=10):
        p, q = Vector(p), Vector(q); d = q - p
        rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        self.cyl((p + q) / 2, r, d.length, m, axis="z", seg=seg, rot=rot)
    def obj(self, parent=None, coll=None, bevel=0.006, segs=2, loc=(0, 0, 0)):
        me = bpy.data.meshes.new(self.name)
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces)
        self.bm.to_mesh(me); self.bm.free()
        for mm in self.mats: me.materials.append(mm)
        o = bpy.data.objects.new(self.name, me)
        (coll or bpy.context.scene.collection).objects.link(o)
        o.location = loc
        if parent: o.parent = parent
        if bevel:
            b = o.modifiers.new("Bevel", "BEVEL"); b.width = bevel; b.segments = segs
            b.limit_method = "ANGLE"; b.angle_limit = math.radians(35); b.harden_normals = True
        return o

def empty(name, coll, parent=None, loc=(0, 0, 0), size=0.2):
    e = bpy.data.objects.new(name, None); coll.objects.link(e)
    e.empty_display_size = size; e.location = loc
    if parent: e.parent = parent
    return e

def drv(obj, path, index, expr, root, prop="pomak"):
    fc = obj.driver_add(path, index) if index is not None else obj.driver_add(path)
    d = fc.driver; d.type = "SCRIPTED"
    v = d.variables.new(); v.name = "p"; v.type = "SINGLE_PROP"
    v.targets[0].id_type = "OBJECT"; v.targets[0].id = root; v.targets[0].data_path = '["%s"]' % prop
    d.expression = expr
    return fc

def kolekcija(name, parent=None):
    c = bpy.data.collections.get(name)
    if c:
        for o in list(c.objects): bpy.data.objects.remove(o, do_unlink=True)
    else:
        c = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(c)
    return c

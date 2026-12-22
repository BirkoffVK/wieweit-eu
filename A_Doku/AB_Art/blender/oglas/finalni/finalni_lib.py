# finalni_lib.py - zajednički alati skripti finalnih modela (21. 12. 2026., KATALOG_FINALNIH.md).
# PRAVILO: jedan model = jedna skripta (<ŠIFRA>_<Naziv>.py pored <ŠIFRA>_<Naziv>.blend). Samo ta skripta piše svoj
# model; svi ostali (filmovi, kitovi, epizode) ga POVEZUJU (kompleti/finalni.py povezi). Pokretanje:
#   blender -b --factory-startup --python finalni/predmeti/FP001_Kos.py
#   ili: blender -b --factory-startup --python kompleti/finalni.py -- gradi FP001 [FP002 ... | sve]
# Gradnja (box, cyl, lathe ...) je ZAMRZNUTA kopija vozila/vozila_lib.py od 21. 12. - izmjene za kitove ne diraju
# finalne modele; dorada alata za finale ide ovdje.
# zapisi(): modifikatori se ZAPEKU u mrežu (u filmu je točno ono što je u datoteci), stara verzija ide u
# finalni/Arhiva/, u datoteku se upiše tekst FIN_META (verzija, datum, sha skripte) - provjera javlja ZASTARIO.
import bpy, bmesh, math, os, sys, json, hashlib, datetime, subprocess, shutil
from mathutils import Matrix, Vector

FIN = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/") + "/"
KOMPLETI = FIN + "../kompleti/"
if KOMPLETI not in sys.path: sys.path.insert(0, KOMPLETI)
import finalni as F
GEOM = F.GEOM
INFO = lambda *a: print("FINALNI", *a)


# ---------------- materijali ----------------
def lin(hexcol):
    h = hexcol.lstrip("#")
    return [((int(h[i:i+2], 16) / 255 + 0.055) / 1.055) ** 2.4 if int(h[i:i+2], 16) / 255 > 0.04045
            else int(h[i:i+2], 16) / 255 / 12.92 for i in (0, 2, 4)]


def mat(name, hexcol, rough=0.5, metal=0.0, emit=0.0, coat=0.0):
    """materijal iz hex boje (kao vozila_lib.mat)"""
    return mat_rgb(name, tuple(lin(hexcol)), rough, metal=metal, emit=emit, coat=coat, diffuse=False)


def mat_rgb(name, boja, rough=0.6, metal=0.0, emit=0.0, coat=0.0, diffuse=True):
    """materijal iz linearne RGB boje (kao mat() u skriptama epizoda)"""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    if diffuse: m.diffuse_color = tuple(boja) + (1.0,)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*boja, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*boja, 1)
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


# ---------------- početak i zapis ----------------
def pocni():
    """prazna scena (factory startup ima kocku, svjetlo, kameru)"""
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    for k in list(bpy.data.collections): bpy.data.collections.remove(k)
    for me in list(bpy.data.meshes):
        if me.users == 0: bpy.data.meshes.remove(me)
    bpy.context.scene.frame_set(1)


def objekt(ime, me, kol=None):
    o = bpy.data.objects.new(ime, me); (kol or bpy.context.scene.collection).objects.link(o); return o


def zapeci(o):
    """modifikatori geometrije -> mreža (ARMATURE i sl. ostaju). Objekt s oblicima (shape keys) se ne dira."""
    mods = [m for m in o.modifiers if m.type in GEOM]
    if o.type != "MESH" or not mods: return []
    if o.data.shape_keys: INFO("NALAZ ne pečem (oblici)", o.name); return []
    ime = o.data.name; ops = [m.object for m in mods if m.type == "BOOLEAN" and m.object]
    for m in o.modifiers:
        if m.type not in GEOM: m.show_viewport = False
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    for m in o.modifiers: m.show_viewport = True
    stari = o.data; o.data = me
    for m in mods: o.modifiers.remove(m)
    if stari.users == 0: bpy.data.meshes.remove(stari)
    me.name = ime
    return ops


def _sha(put):
    return hashlib.sha1(open(put, "rb").read().replace(b"\r\n", b"\n")).hexdigest()[:12]


def _arhiviraj(put):
    """stara verzija -> finalni/Arhiva/<skupina>/<ime>_v<N>.blend (kroz Blender, putanje ostaju ispravne); vrati N"""
    if not os.path.exists(put): return 0
    sk = ("import bpy, json, os\nt = bpy.data.texts.get('FIN_META')\nv = json.loads(t.as_string()).get('verzija', 1) if t else 1\n"
          "print('FINVER', v)\n")
    r = subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", put, "--python-expr", sk], capture_output=True, text=True)
    v = next((int(l.split()[1]) for l in r.stdout.splitlines() if l.startswith("FINVER")), 1)
    rel = os.path.relpath(put, FIN)
    cilj = os.path.join(FIN, "Arhiva", os.path.dirname(rel), os.path.basename(put)[:-6] + "_v%d.blend" % v)
    os.makedirs(os.path.dirname(cilj), exist_ok=True)
    sk2 = "import bpy\nbpy.ops.wm.save_as_mainfile(filepath=%r, copy=True, relative_remap=True, compress=True)\n" % cilj
    subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", put, "--python-expr", sk2], capture_output=True, text=True)
    INFO("arhiva", cilj)
    return v


def zapisi(sifra, objekti=(), kolekcije=(), opis=""):
    """zapeče modifikatore, arhivira staru verziju i zapiše <ŠIFRA>_<Naziv>.blend (kolekcija <ŠIFRA>_<Naziv>)"""
    put = F.put_modela(sifra); skripta = put[:-6] + ".py"
    svi = list(objekti) + [o for k in kolekcije for o in k.all_objects]
    rezaci = set()
    for o in svi: rezaci |= set(zapeci(o))
    for r in rezaci:                                                       # rezači booleana više ne trebaju
        if r and r.name in bpy.data.objects: bpy.data.objects.remove(r, do_unlink=True)
    objekti = [o for o in objekti if o.name in bpy.data.objects]
    v = _arhiviraj(put) + 1
    meta = dict(sifra=sifra, verzija=v, datum=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                skripta=os.path.basename(skripta), sha=_sha(skripta), opis=opis)
    F.zapisi(put, sifra, objekti, os.path.basename(put)[:-6], kolekcije=kolekcije, meta=meta)
    INFO(sifra, "verzija", v, "sha", meta["sha"])


# ---------------- likovi ----------------
LKU_BLEND = r"C:\B_U_26\LKU\A_Art\Likovi3\blend"


def _obrva_mesh(ime, w, h, dub):
    """tanka zakrivljena obrva (kao clean_epizoda.py)"""
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); n = 6; red = []
    for i in range(n + 1):
        x = -w / 2 + w * i / n; y = 0.25 * h * (1 - (2 * i / n - 1) ** 2)
        red.append([bm.verts.new((x, y + dy, dz)) for dy, dz in ((-h / 2, 0), (h / 2, 0), (h / 2, dub), (-h / 2, dub))])
    for i in range(n):
        a, b = red[i], red[i + 1]
        for j in range(4): bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]))
    bm.faces.new(red[0][::-1]); bm.faces.new(red[-1])
    bm.normal_update(); bm.to_mesh(me); bm.free(); return me


def uvezi_lik(broj):
    """lik iz LKU-a (lik3_<broj>.blend, izvor oblika lika je profil u LKU-u) u pozi iz LKU-a, korijen u ishodištu,
    s obrvama na kostima obrva_L/R; mreže -> FL<broj>_<dio>. Vrati sve objekte lika."""
    ime = "Lik3_%d" % broj
    with bpy.data.libraries.load(os.path.join(LKU_BLEND, "lik3_%d.blend" % broj), link=False) as (src, dst):
        dst.collections = [ime]
    kol = dst.collections[0]; bpy.context.scene.collection.children.link(kol)
    kor = bpy.data.objects["L3_%d" % broj]; rig = bpy.data.objects["L3_%d_RIG" % broj]
    kor.matrix_world = Matrix.Identity(4)                                 # poza ostaje iz LKU-a (otvoreni kapci)
    bpy.context.view_layer.update()
    m = mat_rgb("FL%d_Obrva" % broj, (0.12, 0.08, 0.05), 0.7)
    for s in "LR":
        if ("obrva_" + s) not in rig.pose.bones or ("L3_%d_obrva_%s" % (broj, s)) in bpy.data.objects: continue
        oko = bpy.data.objects.get("L3_%d_oko_%s" % (broj, s))
        w = (oko.dimensions.x * 1.15) if oko else 0.07
        me = _obrva_mesh("L3_%d_obrva_%s" % (broj, s), w, w * 0.2, w * 0.17); me.materials.append(m)
        ob = bpy.data.objects.new(me.name, me); kol.objects.link(ob)
        ob.parent = rig; ob.parent_type = "BONE"; ob.parent_bone = "obrva_" + s
        ob.matrix_world = rig.matrix_world @ rig.pose.bones["obrva_" + s].matrix @ Matrix.Translation((0, 0, -w * 0.06))
    svi = [kor] + [o for o in kor.children_recursive if o.name.startswith("L3_%d_" % broj)]
    for o in svi:
        if o.type == "MESH":
            o.data.name = "FL%d_%s" % (broj, o.name[len("L3_%d_" % broj):])
            o.hide_render = o.hide_viewport = False
            if o.data.shape_keys:
                for kb in o.data.shape_keys.key_blocks: kb.value = 0.0
    return svi


# ---------------- dorada likova (v2, 21. 12.) ----------------
TIJELO = {"arm_L", "arm_R", "forearm_L", "forearm_R", "body", "leg_L", "leg_R", "shin_L", "shin_R", "shoe_L", "shoe_R",
          "usta", "oko_L", "oko_R", "zjenica_L", "zjenica_R", "kapak_L", "kapak_R", "obrva_L", "obrva_R"}
VRSTE_MAT = (("oko", ("plastic_white",)), ("zjenica", ("plastic_black",)), ("sarenica", ("oci",)),
             ("usne", ("usne",)), ("usta", ("usta",)), ("kosa", ("obrv", "kosa", "hair", "brada")),
             ("cipele", ("shoe", "cipel", "cizm", "tenisk")),
             ("tkanina", ("hlace", "majica", "rukavi", "dzemper", "jakna", "haljina", "suknja", "kapa", "pletena", "sal",
                          "kosulja", "trenirk", "prsluk", "carap")),
             ("koza", ("box_cream", "nos", "koza", "skin", "lice")))


def _vrsta(m):
    n = m.name.lower()
    return next((v for v, kl in VRSTE_MAT if any(k in n for k in kl)), "vinil")


def _tkanina_bump(m, jakost=0.06, mjerilo=900.0):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); bp = nt.nodes.new("ShaderNodeBump")
    nz.inputs["Scale"].default_value = mjerilo; nz.inputs["Detail"].default_value = 4.0
    bp.inputs["Strength"].default_value = jakost; bp.inputs["Distance"].default_value = 0.002
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    tc.location, nz.location, bp.location = (-700, -300), (-500, -300), (-250, -300)


def materijal_lika(m):
    """jezik materijala likova: koža mekani vinil, odjeća tkanina, oči staklo, cipele koža, kosa mat"""
    if not m or not m.node_tree or "Principled BSDF" not in m.node_tree.nodes or m.get("fin_v2"): return
    b = m.node_tree.nodes["Principled BSDF"]; i = b.inputs; v = _vrsta(m)
    def p(k, x):
        if k in i: i[k].default_value = x
    if v == "koza":
        p("Roughness", 0.42); p("Coat Weight", 0.12); p("Coat Roughness", 0.25)
        p("Subsurface Weight", 0.18); p("Subsurface Scale", 0.01); p("Subsurface Radius", (1.0, 0.35, 0.2))
    elif v == "tkanina":
        p("Roughness", 0.78); p("Sheen Weight", 0.45); p("Sheen Roughness", 0.4); _tkanina_bump(m)
    elif v in ("oko", "zjenica", "sarenica"):
        p("Roughness", 0.12 if v == "oko" else 0.08); p("Coat Weight", 1.0); p("Coat Roughness", 0.02)
    elif v == "cipele":
        p("Roughness", 0.35); p("Coat Weight", 0.35); p("Coat Roughness", 0.2)
    elif v == "usne":
        p("Roughness", 0.32); p("Coat Weight", 0.25); p("Coat Roughness", 0.15)
    elif v == "usta":
        p("Roughness", 0.6)
    elif v == "kosa":
        p("Roughness", 0.75); p("Sheen Weight", 0.3); p("Sheen Roughness", 0.5)
    else:
        p("Roughness", 0.55); p("Coat Weight", 0.08); p("Coat Roughness", 0.15)
    m["fin_v2"] = v


def doradi_lik(svi, broj, glatko=(), bez_glatko=()):
    """v2: glatka geometrija glave, nosa, ušiju i dodataka (subsurf 1, zapeče se u zapisi), trup i udovi ostaju
    (bez rupa u zglobovima); materijali po vrsti. glatko / bez_glatko: dodatni / izuzeti dijelovi (sufiks imena)."""
    pref = "L3_%d_" % broj
    for o in svi:
        if o.type != "MESH": continue
        dio = o.name[len(pref):]
        if ((dio not in TIJELO or dio in glatko) and dio not in bez_glatko and not o.data.shape_keys
                and not any(md.type == "SUBSURF" for md in o.modifiers)):
            s = o.modifiers.new("Glatko", "SUBSURF"); s.levels = s.render_levels = 1
        for m in o.data.materials: materijal_lika(m)


# ---------------- materijali predmeta (v2, 21. 12.) ----------------
def postavi(m, **ul):
    """ulazi Principled BSDF po imenu s _ umjesto razmaka: postavi(m, Coat_Weight=1.0)"""
    b = m.node_tree.nodes["Principled BSDF"]
    for k, x in ul.items():
        k = k.replace("_", " ")
        if k in b.inputs: b.inputs[k].default_value = x
    return m


def tkanina(m, jakost=0.06, mjerilo=900.0):
    _tkanina_bump(m, jakost, mjerilo); return m


def drvo(m, os="X", tamnije=0.8, gustoca=60.0, bump=0.008):
    """drvo: fina izdužena vlakna duž osi os (X/Y/Z) - šum rastegnut po vlaknu, blagi kontrast, slab reljef"""
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; c = list(b.inputs["Base Color"].default_value)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = tuple(1.5 if a == os else gustoca for a in "XYZ")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4.0
    nz.inputs["Detail"].default_value = 6.0; nz.inputs["Roughness"].default_value = 0.55
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.35; mr.inputs["From Max"].default_value = 0.65
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
    ca = [i for i in mx.inputs if i.type == "RGBA"]
    ca[0].default_value = (c[0] * tamnije, c[1] * tamnije, c[2] * tamnije, 1.0); ca[1].default_value = c
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], mx.inputs[0])
    nt.links.new([o for o in mx.outputs if o.type == "RGBA"][0], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    tc.location, mp.location, nz.location, mr.location, mx.location, bp.location = (-1100, 0), (-900, 0), (-700, 0), (-500, 100), (-300, 150), (-300, -250)
    return m


# ---------------- dodaci 21. 12. (EP29: hladnjak, namirnice) ----------------
def zaobljeno(g, c, size, m, r, seg=4, rot=None, smooth=True):
    """kvadar size u c sa zaobljenim svim bridovima (polumjer r) u Gradnja g"""
    pe, pf = set(g.bm.edges), set(g.bm.faces)
    g.box(c, size, m, rot=rot)
    bmesh.ops.bevel(g.bm, geom=[e for e in g.bm.edges if e not in pe], offset=r, segments=seg, profile=0.5,
                    affect="EDGES", clamp_overlap=True)
    i = g._mi(m)
    for f in g.bm.faces:
        if f not in pf: f.material_index = i; f.smooth = smooth


def staklo(name, hexcol="#EEF5F6", rough=0.03, ior=1.45, mutno=0.0):
    """prozirno staklo / plastika (Transmission); mutno = hrapavost prijenosa (mutna plastika)"""
    return postavi(mat(name, hexcol, rough + mutno), Transmission_Weight=1.0, IOR=ior)


def rezac(ime, oblici):
    """objekt-rezač za BOOLEAN (DIFFERENCE): oblici = [("box", c, size) | ("sphere", c, r, scale)]; zapisi ga obriše"""
    bm = bmesh.new()
    for o in oblici:
        if o[0] == "box":
            bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation(Vector(o[1])) @ Matrix.Diagonal((*o[2], 1)))
        else:
            sc = o[3] if len(o) > 3 else (1, 1, 1)
            bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=o[2],
                                      matrix=Matrix.Translation(Vector(o[1])) @ Matrix.Diagonal((*sc, 1)))
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free()
    r = objekt(ime, me); r.display_type = "WIRE"; r.hide_render = True
    return r


def oduzmi(o, rez, m=None):
    """BOOLEAN DIFFERENCE (EXACT) rezačem rez; nove plohe dobiju materijal m (TRANSFER) ako je zadan"""
    if m is not None:
        rez.data.materials.clear(); rez.data.materials.append(m)
        if m.name not in [x.name for x in o.data.materials if x]: o.data.materials.append(m)
    b = o.modifiers.new("Rez_" + rez.name, "BOOLEAN"); b.operation = "DIFFERENCE"; b.object = rez; b.solver = "EXACT"
    if m is not None: b.material_mode = "TRANSFER"
    o.modifiers.move(o.modifiers.find(b.name), 0)
    return b

# Pregledne scene animacija (20. 12. 2026., Kresimir): za svaku šifru iz KATALOG_ANIMACIJA.md (A01-A184, F01-F20)
# jedna kratka scena s likom 100 (i drugim likom gdje animacija traži dva) i samo nužnim rekvizitima. Animacija je u
# petlji: na kraju se likovi i predmeti vrate u početni položaj. Bez mjerenja, slika i mp4 - samo .blend za pregled.
# Sprema A_Doku/AB_Art/Video-Animacije-pregledi/<ŠIFRA>_<naziv>.blend (npr. A038_Zaustavljanje_nakon_trcanja.blend).
#   blender -b --factory-startup --python pregled_animacija.py -- A01 A38 F02 ...   (ili: sve | A | C | D ... | F)
# Animacije kojih još nema u animacije.py ovdje su prve grube verzije (Poza: ključne poze trupa, glave, šaka,
# stopala i korijena; svaka se vraća u početnu pozu). Postojeće funkcije iz animacije.py koriste se kakve jesu.
import bpy, bmesh, sys, os, math, re, random, unicodedata, traceback
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
OUT = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Animacije-pregledi/"
KATALOG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/KATALOG_ANIMACIJA.md"
sys.path.insert(0, D); sys.path.append(r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja")
import kontakti as KT, animacije as AN, lik3_uvezi, lik3_lice
MJ = KT.MJ
rad = math.radians
V = lambda *a: Vector(a)


# ---------------- nazivi iz kataloga ----------------
def nazivi():
    n = {}
    for red in open(KATALOG, encoding="utf-8"):
        m = re.match(r"\|\s*([AF]\d+[ab]?)\s*\|\s*([^|]+?)\s*\|", red)
        if m and m.group(1) not in n:
            t = re.sub(r"\(.*?\)", "", m.group(2)).replace("`", "").strip()
            n[m.group(1)] = t
    return n


def ascii_ime(t):
    t = t.replace("đ", "dj").replace("Đ", "Dj")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    t = re.sub(r"[^A-Za-z0-9]+", "_", t).strip("_")
    return t[:60]


def datoteka(sifra, naziv):
    m = re.match(r"([AF])(\d+)([ab]?)", sifra)
    return "%s%03d%s_%s" % (m.group(1), int(m.group(2)), m.group(3), ascii_ime(naziv))


# ---------------- scena ----------------
class C:
    """kontekst jedne pregledne scene"""

    def __init__(self, sifra):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.scn = scn = bpy.context.scene; self.sifra = sifra
        scn.render.fps = 24; scn.frame_start = 1
        scn.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
        try: scn.eevee.taa_render_samples = 16
        except Exception: pass
        w = bpy.data.worlds.new("PA_Svijet"); w.use_nodes = True; scn.world = w
        w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.78, 0.82, 0.88, 1)
        w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.8
        sd = bpy.data.lights.new("PA_Sunce", "SUN"); sd.energy = 3.0
        su = bpy.data.objects.new("PA_Sunce", sd); scn.collection.objects.link(su); su.rotation_euler = (rad(40), rad(10), rad(30))
        self.pod = self.kutija("PA_Pod", (8, 8, 0.1), (0, 0, -0.05), (0.92, 0.92, 0.92))     # pod: bijela ploha (Primjedbe 6)
        self.L = None; self.likovi = []; self.gleda = {}; self.pomak = None

    def s(self, sek): return 1 + AN._kadrovi(sek)

    def mat(self, ime, boja, hrap=0.6):
        m = bpy.data.materials.get(ime) or bpy.data.materials.new(ime); m.use_nodes = True
        p = m.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = (*boja, 1); p.inputs["Roughness"].default_value = hrap
        m.diffuse_color = (*boja, 1); return m

    def kutija(self, ime, dim, loc, boja=(0.8, 0.8, 0.8), ishodiste=(0, 0, 0)):
        me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts: v.co = Vector(((v.co.x - ishodiste[0]) * dim[0], (v.co.y - ishodiste[1]) * dim[1], (v.co.z - ishodiste[2]) * dim[2]))
        bm.to_mesh(me); bm.free(); me.materials.append(self.mat(ime + "_M", boja))
        o = bpy.data.objects.new(ime, me); o.location = Vector(loc); self.scn.collection.objects.link(o); return o

    def valjak(self, ime, r, h, loc, boja=(0.8, 0.8, 0.8), r2=None, os_="Z"):
        me = bpy.data.meshes.new(ime); bm = bmesh.new()
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=r, radius2=r if r2 is None else r2, depth=h)
        if os_ != "Z":
            R = Matrix.Rotation(math.pi / 2, 3, "Y" if os_ == "X" else "X")
            for v in bm.verts: v.co = R @ v.co
        bm.to_mesh(me); bm.free(); me.materials.append(self.mat(ime + "_M", boja))
        o = bpy.data.objects.new(ime, me); o.location = Vector(loc); self.scn.collection.objects.link(o); return o

    def kugla(self, ime, r, loc, boja=(0.8, 0.8, 0.8)):
        me = bpy.data.meshes.new(ime); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=r)
        bm.to_mesh(me); bm.free(); me.materials.append(self.mat(ime + "_M", boja))
        o = bpy.data.objects.new(ime, me); o.location = Vector(loc); self.scn.collection.objects.link(o); return o

    def kit(self, kit, ime, loc=(0, 0, 0), rz=0.0, naziv=None):
        if ime not in bpy.data.collections:
            with bpy.data.libraries.load(D + "kitovi/%s_Kit.blend" % kit, link=True, relative=True) as (a, b): b.collections = [ime]
        o = bpy.data.objects.new(naziv or "PA_" + ime, None); o.instance_type = "COLLECTION"
        o.instance_collection = bpy.data.collections[ime]; o.location = Vector(loc); o.rotation_euler = (0, 0, rad(rz))
        self.scn.collection.objects.link(o); KT.dodaj_kontakte(); AN._osvjezi(); return o

    def uredjaj(self, ime="EK_Telefon"):
        if ime not in bpy.data.collections:
            with bpy.data.libraries.load(D + "kitovi/EK_Kit.blend", link=True, relative=True) as (a, b): b.collections = [ime]
        KT.dodaj_kontakte()

    def lik(self, broj=100, loc=(0, 0), kut=0.0):
        """kut 0: lik gleda -y (prema kameri)"""
        k = lik3_uvezi.uvezi_lika(broj, scena=self.scn)[0]
        k.matrix_world = Matrix.Translation(Vector((loc[0], loc[1], 0.0))) @ Matrix.Rotation(rad(kut), 4, "Z")
        AN._osvjezi(); AN._mjere(k); self.likovi.append(k)
        if self.L is None: self.L = k
        return k

    def rig(self, k=None): return AN.rig_od(k or self.L)

    def oci(self, k=None):
        k = k or self.L; return bpy.data.objects[k.name + "_ANCHOR_eyes"].matrix_world.translation.copy()

    def P(self, k, k0, trajanje, lice=True): return Poza(self, k, k0, trajanje, lice)

    def kamera(self, cilj=None, dist=3.4, vis=1.15, kut=28.0, lens=35, kz=None):
        cilj = Vector(cilj) if cilj is not None else (sum((k.matrix_world.translation for k in self.likovi), Vector()) / max(1, len(self.likovi)) + V(0, 0, 0.55))
        cd = bpy.data.cameras.new("PA_Kamera"); cd.lens = lens; cd.clip_start = 0.02
        c = bpy.data.objects.new("PA_Kamera", cd); self.scn.collection.objects.link(c)
        c.location = cilj + V(dist * math.sin(rad(kut)), -dist * math.cos(rad(kut)), 0); c.location.z = vis if kz is None else kz
        c.rotation_euler = (cilj - c.location).to_track_quat("-Z", "Y").to_euler()
        self.scn.camera = c; self.kam = c; return c

    def kanali(self):
        """[(objekt, fcurve, je_lik)] svih animiranih kanala scene"""
        likovi = set()
        for k in self.likovi: likovi.add(k); likovi.update(k.children_recursive)
        kan = []
        for o in self.scn.objects:
            kan += [(o, fc, o in likovi) for fc in AN._fcurves(o)]
            if o.type == "MESH" and o.data.shape_keys: kan += [(o, fc, o in likovi) for fc in AN._fcurves(o.data.shape_keys)]
            if o.type == "CAMERA": kan += [(o, fc, False) for fc in AN._fcurves(o.data)]
        return kan

    def petlja(self, mirno=0.6):
        """svi animirani kanali na kraju se vrate na vrijednost s prve sličice (likovi i predmeti u početni položaj).
        Predmet koji ne završi gdje je počeo ne klizi natrag: drži položaj do zadnje sličice (šav petlje).
        Lik koji ne završi gdje je počeo = teleport: ispiše se PA POZOR."""
        kan = self.kanali()
        zadnji = max([kp.co.x for o, fc, l in kan for kp in fc.keyframe_points] + [self.s(2.0)])
        kraj = int(zadnji + AN._kadrovi(mirno))
        for o, fc, lik in kan:
            if not len(fc.keyframe_points): continue
            v0 = fc.evaluate(1); razlika = abs(fc.evaluate(kraj) - v0)
            if lik and o in self.likovi and fc.data_path in ("location", "rotation_euler") and razlika > 0.05:
                POZOR.append((self.sifra, o.name, fc.data_path, fc.array_index, round(razlika, 2)))
            if razlika > 1e-5 or fc.keyframe_points[-1].co.x < kraj:
                if not lik and razlika > 1e-4: fc.keyframe_points[-1].interpolation = "CONSTANT"
                kp = fc.keyframe_points.insert(kraj, v0)
                if fc.data_path.startswith("hide"): kp.interpolation = "CONSTANT"
        self.scn.frame_end = kraj
        return kraj

    def pomakni_petlju(self, off, kraj):
        """petlja počinje na sličici off (npr. A148 počinje s kutijom u rukama): ključevi se zavrte ukrug"""
        L = kraj - 1; d = off - 1
        for o, fc, lik in self.kanali():
            if len(fc.keyframe_points) < 2: continue
            v = fc.evaluate(off)
            for kp in [kp for kp in fc.keyframe_points if abs(kp.co.x - kraj) < 0.5][::-1]: fc.keyframe_points.remove(kp)
            if not any(abs(kp.co.x - off) < 0.5 for kp in fc.keyframe_points): fc.keyframe_points.insert(off, v)
            for kp in fc.keyframe_points:
                nx = kp.co.x - d
                if nx < 0.5: nx += L
                dd = nx - kp.co.x; kp.co.x += dd; kp.handle_left.x += dd; kp.handle_right.x += dd
            fc.update()
            fc.keyframe_points.insert(kraj, v)

    def spremi(self, naziv):
        if not getattr(self, "kam", None): self.kamera()
        kraj = self.petlja()
        if self.pomak: self.pomakni_petlju(self.pomak, kraj)
        self.scn.render.resolution_x, self.scn.render.resolution_y = 1920, 1080; self.scn.render.resolution_percentage = 50
        self.scn.frame_set(1)
        return AN.spremi_blend(datoteka(self.sifra, naziv), [("16x9", self.kam, (1920, 1080))], mapa=OUT)


# ---------------- Poza: ključne poze, povratak u početnu ----------------
KOSTI = ("tijelo", "glava", "IK_saka_L", "IK_saka_R", "IK_stopalo_L", "IK_stopalo_R")
LICE_KOSTI = ("kapak_L", "kapak_R", "obrva_L", "obrva_R", "zjenica_L", "zjenica_R")
POZOR = []


class Poza:
    """Prostor armature: +x = lijeva strana lika, -y = naprijed, +z = gore. a = duljina ruke, n = duljina noge.
    Na k0 i k1 je početna poza (petlja). tijelo(): trup (pomak u udjelima noge, nagibi u °), šake ga prate;
    saka(): šaka = položaj uz trup + pomak (udio ruke, prostor armature) ili točka u svijetu; stopalo(); glava();
    korijen() (pomak u metrima svijeta, okret °); lice()."""

    def __init__(self, c, k, k0, trajanje, lice=True):
        self.c, self.k = c, k; self.rig = AN.rig_od(k); self.pbs = self.rig.pose.bones; self.scn = c.scn
        self.a = k["ruka"]; self.n = AN._duljina_noge(k)
        self.k0 = k0; self.k1 = k0 + AN._kadrovi(trajanje)
        self.scn.frame_set(k0); AN._osvjezi()
        self.poc = AN._snimak(self.rig, KOSTI)
        self.Mt0 = self.pbs["tijelo"].matrix.copy()
        self.rel = {x: self.Mt0.inverted() @ self.pbs["IK_saka_" + x].head.copy() for x in "LR"}
        self.st0 = {x: self.pbs["IK_stopalo_" + x].head.copy() for x in "LR"}
        self.g0 = self.pbs["glava"].rotation_euler.copy()
        AN._ocisti(self.rig, KOSTI, k0, self.k1)
        AN._postavi(self.rig, self.poc, k0); AN._postavi(self.rig, self.poc, self.k1)
        self.loc0 = k.location.copy(); self.rot0 = k.rotation_euler.copy()
        for f in (k0, self.k1): k.keyframe_insert("location", frame=f); k.keyframe_insert("rotation_euler", frame=f)
        if lice:                                  # lice: samo ova poza (bez treptaja disanja preko izraza)
            AN._ocisti(self.rig, [b for b in LICE_KOSTI if b in self.pbs], k0, self.k1)
            us = bpy.data.objects.get(self.rig.get("usta", ""))
            if us and us.data.shape_keys: AN._ocisti(us.data.shape_keys, None, k0, self.k1)
            cilj = c.gleda.get(k.name)                # sugovornik: oči na njegove oči (Primjedbe 2)
            for f in (k0, self.k1):
                AN._lice_osnovno(self.rig, f)
                if cilj is None: lik3_lice.pogled(self.rig, 0, 0, kadar=f)
                else: self.scn.frame_set(f); lik3_lice.pogled_u(self.rig, c.oci(cilj) if hasattr(cilj, "name") else Vector(cilj), kadar=f)

    def f(self, t): return round(self.k0 + t * (self.k1 - self.k0))

    def tijelo(self, t, dz=0.0, naprijed=0.0, strana=0.0, okret=0.0, dy=0.0, dx=0.0, ruke=True):
        f = self.f(t)
        R = Matrix.Rotation(rad(okret), 3, "Z") @ Matrix.Rotation(rad(naprijed), 3, "X") @ Matrix.Rotation(rad(strana), 3, "Y")
        M = (R @ self.Mt0.to_3x3()).to_4x4(); M.translation = self.Mt0.translation + V(dx * self.n, dy * self.n, dz * self.n)
        self.pbs["tijelo"].matrix = M; AN._osvjezi(); AN._kljucaj(self.pbs["tijelo"], f)
        if ruke:
            for x in "LR": AN._saka_na(self.rig, x, M @ self.rel[x], f)
        return f

    def _Mt(self, f):
        self.scn.frame_set(f); AN._osvjezi(); return self.pbs["tijelo"].matrix.copy()

    def saka(self, t, x, pomak=(0, 0, 0), svijet=None, najvise=0.97):
        f = self.f(t)
        if svijet is not None: p = self.rig.matrix_world.inverted() @ Vector(svijet)
        else: p = self._Mt(f) @ self.rel[x] + Vector(pomak) * self.a
        AN._saka_na(self.rig, x, p, f, najvise=najvise); return f

    def sake(self, t, pomak_L, pomak_R): self.saka(t, "L", pomak_L); self.saka(t, "R", pomak_R)

    def stopalo(self, t, x, pomak=(0, 0, 0)):
        f = self.f(t); AN._kost_na(self.rig, "IK_stopalo_" + x, self.st0[x] + Vector(pomak) * self.n)
        AN._kljucaj(self.pbs["IK_stopalo_" + x], f); return f

    def glava(self, t, kim=0.0, okret=0.0, nagni=0.0):
        f = self.f(t); g = self.pbs["glava"]; g.rotation_mode = "XYZ"
        g.rotation_euler = (self.g0.x + rad(kim), self.g0.y + rad(okret), self.g0.z + rad(nagni)); g.keyframe_insert("rotation_euler", frame=f)
        return f

    def stopalo_svijet(self, t, x, w):
        """stopalo u točki svijeta w (korijen već ima ključeve)"""
        f = self.f(t); self.scn.frame_set(f); AN._osvjezi()
        AN._kost_na(self.rig, "IK_stopalo_" + x, self.rig.matrix_world.inverted() @ Vector(w))
        AN._kljucaj(self.pbs["IK_stopalo_" + x], f); return f

    def stopalo_svijet0(self, x):
        self.scn.frame_set(self.k0); AN._osvjezi(); return self.rig.matrix_world @ self.st0[x]

    def korijen(self, t, pomak=(0, 0, 0), kut=0.0, kut_x=0.0, kut_y=0.0):
        f = self.f(t); self.k.location = self.loc0 + Vector(pomak)
        self.k.rotation_euler = (self.rot0.x + rad(kut_x), self.rot0.y + rad(kut_y), self.rot0.z + rad(kut))
        self.k.keyframe_insert("location", frame=f); self.k.keyframe_insert("rotation_euler", frame=f); return f

    def lice(self, t, izraz): lik3_lice.izraz(self.rig, izraz, kadar=self.f(t))

    def pogled(self, t, x=0.0, y=0.0): lik3_lice.pogled(self.rig, x, y, kadar=self.f(t))

    def pogled_u(self, t, tocka):
        f = self.f(t); self.scn.frame_set(f); AN._osvjezi(); lik3_lice.pogled_u(self.rig, Vector(tocka), kadar=f)

    def kraj(self): self.scn.frame_set(self.k0); return self.k1


def predmet_kljucevi(o, kljucevi):
    """[(kadar, loc, rot_deg)] - jednostavna animacija predmeta"""
    for f, l, r in kljucevi:
        if l is not None: o.location = Vector(l); o.keyframe_insert("location", frame=f)
        if r is not None: o.rotation_euler = tuple(rad(v) for v in r); o.keyframe_insert("rotation_euler", frame=f)


REG = {}


def anim(*sifre):
    def d(fn):
        for x in sifre: REG[x] = fn
        return fn
    return d


exec(open(D + "pregled_animacija_set.py", encoding="utf-8").read())


# ---------------- pokretanje ----------------
def main():
    arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    N = nazivi()
    red = lambda x: (x[0] == "F", int(re.match(r"[AF](\d+)", x).group(1)), x)
    sve = sorted(REG, key=red)
    if not arg or arg == ["sve"]: tko = sve
    elif len(arg) == 2 and arg[0] == "od": tko = [x for x in sve if red(x) >= red(arg[1])]
    else: tko = [x for x in arg if x in REG]
    os.makedirs(OUT, exist_ok=True)
    gotovo, greske = [], []
    for x in tko:
        try:
            c = C(x); REG[x](c); put = c.spremi(N.get(x, x)); gotovo.append(x)
        except Exception as e:
            greske.append((x, repr(e))); traceback.print_exc()
    print("PA gotovo", len(gotovo), gotovo)
    print("PA greske", len(greske), greske)
    print("PA pozor", len(POZOR), POZOR)


main()

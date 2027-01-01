# alati.py - sve što nije animacija sa šifrom: mjere lika, tlo, ključevi, kosti, spremanje, provjere,
# pomoćni koraci (stani_pred, korijen_na_sjedalo ...). Izdvojeno iz animacije.py 20. 12. 2026. (pravilo: šifra u imenu).
# Ovdje NEMA animacija sa šifrom; alati ne zovu animacije.
import bpy, math, sys
from mathutils import Vector, Matrix, Quaternion
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
LKU = r"C:/B_U_26/LKU/A_Tools/blender/AK/gradnja"
for p in (D, LKU):
    if p not in sys.path: sys.path.insert(0, p)
import kontakti as KT
import lik3_lice



STANJA_TIJELA = ("stoji", "sjedi", "hoda")


class GreskaStanja(Exception):
    pass


# ---------------- lik i stanje ----------------
def rig_od(korijen):
    return bpy.data.objects[korijen.name + "_RIG"]


def stanje(korijen):
    """(tijelo, ruka_L, ruka_R)"""
    return (korijen.get("stanje_tijelo", "stoji"), korijen.get("ruka_L", "prazno"), korijen.get("ruka_R", "prazno"))


def _postavi_stanje(korijen, tijelo=None, L=None, R=None):
    if tijelo: korijen["stanje_tijelo"] = tijelo
    if L: korijen["ruka_L"] = L
    if R: korijen["ruka_R"] = R


def _trazi(korijen, tijelo=None, L=None, R=None, ime=""):
    t, l, r = stanje(korijen)
    for zeli, ima, sto in ((tijelo, t, "tijelo"), (L, l, "ruka_L"), (R, r, "ruka_R")):
        if zeli and ima not in (zeli if isinstance(zeli, tuple) else (zeli,)):
            raise GreskaStanja("%s: %s je '%s', treba %s" % (ime, sto, ima, zeli))


def _osvjezi():
    bpy.context.view_layer.update()


def _mjere(korijen):
    """mjere lika iz kostura i tijela u mirovanju (jednom, spremaju se na korijen)"""
    if "m_straga" in korijen:
        return
    rig = rig_od(korijen)                                       # zove se prije poziranja (lik kako je uvezen)
    _osvjezi()
    b = rig.data.bones
    th = b["tijelo"].head_local; vrat = b["tijelo"].tail_local
    tijelo = [o for o in rig.children if o.type == "MESH" and ((o.parent_type == "BONE" and o.parent_bone == "tijelo")
              or "trbuh" in o.vertex_groups)]                   # 21. 12.: i savitljivi trup (trup3)
    inv = rig.matrix_world.inverted()
    pts = [inv @ o.matrix_world @ v.co for o in tijelo for v in o.data.vertices]
    donji = [p for p in pts if p.z < th.z + 0.5 * (vrat.z - th.z)]    # donja polovica trupa (bez ruksaka gore)
    korijen["m_dno"] = min(p.z for p in pts) - th.z                     # dno trupa ispod glave kosti tijelo
    korijen["m_straga"] = max(p.y for p in donji) - th.y                # leđa (iza)
    korijen["m_sprijeda"] = min(p.y for p in donji) - th.y              # trbuh (naprijed, negativno)
    # polumjer šake: najdalji vrh podlaktice iza kraja kosti
    pod = [o for o in rig.children if o.parent_type == "BONE" and o.parent_bone == "podlaktica_R" and o.type == "MESH"]
    kraj = b["podlaktica_R"].tail_local
    korijen["m_saka"] = max(((inv @ o.matrix_world @ v.co) - kraj).length for o in pod for v in o.data.vertices
                            if ((inv @ o.matrix_world @ v.co) - kraj).length < 0.12) if pod else 0.05


def _kost_na(rig, ime, glava, rot=None):
    """postavi kost (bez ograničenja) tako da joj je početak u točki glava (prostor armature), uz zakret rot (3x3)"""
    pb = rig.pose.bones[ime]
    pb.rotation_mode = "XYZ"                                    # petlje dodaju male zakrete na euler
    r = pb.bone.matrix_local.to_3x3()
    if rot is not None: r = rot @ r
    m = r.to_4x4(); m.translation = Vector(glava)
    pb.matrix = m


def kljuc(korijen, kadar, kosti=None):
    """ključni kadar za kosti tijela (i korijen) na kadru"""
    rig = rig_od(korijen)
    for pb in rig.pose.bones:
        if kosti and pb.name not in kosti: continue
        pb.keyframe_insert("location", frame=kadar)
        pb.keyframe_insert("rotation_quaternion" if pb.rotation_mode == "QUATERNION" else "rotation_euler", frame=kadar)
    korijen.keyframe_insert("location", frame=kadar); korijen.keyframe_insert("rotation_euler", frame=kadar)


# ---------------- A06 drži mobitel objema rukama ----------------
UREDJAJI = {"EK_Telefon": 2.14, "EK_Tablet_Lezi": 5.6}   # 19. 12.: tablet 30 % manji (bio 8,0)   # širina uređaja u ruci = n x polumjer kuglice šake (stilizirano)


def _ur(korijen):
    """kolekcija uređaja koji lik drži (mobitel ili tablet; A28)"""
    return korijen.get("uredjaj", "EK_Telefon")


def _mob_obj(korijen):
    return bpy.data.objects[_ur(korijen) + "_" + korijen.name]


def _dim(kol):
    """(širina x, visina y) uređaja u prostoru kolekcije (svijet, bez povećanja)"""
    xs, ys = [], []
    for o in bpy.data.collections[kol].all_objects:
        if o.type == "MESH":
            for c in o.bound_box:
                p = o.matrix_world @ Vector(c); xs.append(p.x); ys.append(p.y)
    return max(xs) - min(xs), max(ys) - min(ys)


def _mobitel(korijen, povecanje):
    kol = _ur(korijen); ime = kol + "_" + korijen.name
    o = bpy.data.objects.get(ime)
    if o is None:
        if kol not in bpy.data.collections:
            import uredjaji; uredjaji.izgradi_kit()
            KT.dodaj_kontakte()
        o = bpy.data.objects.new(ime, None)
        o.instance_type = "COLLECTION"; o.instance_collection = bpy.data.collections[kol]
        korijen.users_collection[0].objects.link(o)
        o.parent = korijen; o.matrix_parent_inverse = Matrix.Identity(4)
    o.scale = (povecanje,) * 3
    return o


def _kt_lokalno(kol, ime):
    for o in bpy.data.collections[kol].all_objects:
        if o.get("kt") == ime: return o.matrix_world.translation.copy()
    raise KeyError(ime)


DEB_PLOCE = 0.045 * KT.MJ                                               # ploča stola (s rubom) - ispod nje šaka smije biti


def _sudari_uredjaja(korijen, r_saka, razmak=0.012):
    """funkcija (M, ruke) -> skup {"stol", "tijelo"}: dira li uređaj (kutija, prostor korijena) ili kuglica šake
    ploču stola (korijen["stol"]) ili tijelo lika bez ruku; razmak u svijetu (udio MJ)"""
    Mw = korijen.matrix_world; inv = Mw.inverted(); skw = Mw.to_scale().x; m = razmak * KT.MJ
    xs, ys, zs = [], [], []
    for o in bpy.data.collections[_ur(korijen)].all_objects:
        if o.type == "MESH":
            for c in o.bound_box:
                p = o.matrix_world @ Vector(c); xs.append(p.x); ys.append(p.y); zs.append(p.z)
    kut = [Vector((x, y, z)) for x in (min(xs), max(xs)) for y in (min(ys), max(ys)) for z in (min(zs), max(zs))]
    lo, hi = Vector((min(xs), min(ys), min(zs))), Vector((max(xs), max(ys), max(zs)))
    tijelo = [inv @ p for p in _tocke_lika(korijen, bez_ruku=True)]
    stol = bpy.data.objects.get(korijen.get("stol", "")); ploca = _ploca_stola(stol) if stol else None

    def f(M, ruke):
        out = set(); sk = M.to_scale().x; ml = m / skw / sk
        Mi = M.inverted()
        for p in tijelo:                                                  # tijelo u kutiji uređaja (s razmakom)?
            q = Mi @ p
            if all(lo[i] - ml <= q[i] <= hi[i] + ml for i in range(3)): out.add("tijelo"); break
        for h in ruke.values():
            if any((p - h).length < r_saka + m / skw for p in tijelo): out.add("tijelo"); break
        if ploca:
            x0, x1, y0, y1, vrh = ploca
            for c in kut:
                w = Mw @ (M @ c)
                if x0 - m < w.x < x1 + m and y0 - m < w.y < y1 + m and vrh - DEB_PLOCE - m < w.z < vrh + 0.001 * KT.MJ: out.add("stol")   # uređaj smije ležati na ploči
            for h in ruke.values():
                w = Mw @ h; rw = r_saka * skw
                if x0 - rw < w.x < x1 + rw and y0 - rw < w.y < y1 + rw and vrh - DEB_PLOCE - rw - m < w.z < vrh + rw + m: out.add("stol")
        return out
    return f


# ---------------- petlje: A01 disanje, A07 tipkanje ----------------
def _fps():
    r = bpy.context.scene.render
    return r.fps / r.fps_base


def _kadrovi(sek, brzina=1.0):
    """sekunde -> kadrovi prema FPS-u scene (brzina > 1 = brže)"""
    return max(1, round(sek / brzina * _fps()))


# ---------------- prijelazi A05a/b (sjeda / ustaje), A08a/b (vadi / sprema mobitel) ----------------
KOSTI_TIJELA = ("tijelo", "IK_stopalo_L", "IK_stopalo_R", "IK_saka_L", "IK_saka_R")


def _snimak(rig, kosti=KOSTI_TIJELA):
    pbs = rig.pose.bones
    for k in kosti: pbs[k].rotation_mode = "XYZ"
    return {k: (pbs[k].location.copy(), pbs[k].rotation_euler.copy()) for k in kosti}


def _postavi(rig, snimak, f=None):
    pbs = rig.pose.bones
    for k, (l, r) in snimak.items():
        pbs[k].location = l; pbs[k].rotation_euler = r
        if f is not None: pbs[k].keyframe_insert("location", frame=f); pbs[k].keyframe_insert("rotation_euler", frame=f)
    _osvjezi()


def _ruke_uz_tijelo(korijen, naprijed=0.0, ruke=("L", "R")):
    """IK šaka prati trup: mirna ruka (kao u mirovanju) uz trenutni položaj trupa, + naprijed (udio ruke)"""
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones
    _osvjezi()
    M = pbs["tijelo"].matrix @ b["tijelo"].matrix_local.inverted()
    for s in ruke:
        _kost_na(rig, "IK_saka_" + s, M @ b["IK_saka_" + s].head_local + Vector((0, -naprijed * korijen["ruka"], 0)))
    _osvjezi()


def _tijelo_na(korijen, glava, nagib):
    rig = rig_od(korijen)
    _kost_na(rig, "tijelo", glava, Matrix.Rotation(math.radians(nagib), 3, "X")); _osvjezi()


def stani_pred(korijen, sjedalo, mjesto=1, kadar=None):
    """lik stoji leđima uz prednji rub sjedala (mjesto), spreman sjesti (A05a). Korijen ide na KT_Sjedalo (kao kod
    sjedni), poza je pomaknuta naprijed u prostoru kostura - tako sjeda i ustaje bez pomicanja korijena."""
    _trazi(korijen, tijelo="stoji", ime="stani_pred")
    _mjere(korijen)
    rig = rig_od(korijen); b = rig.data.bones
    W = KT.kt(sjedalo, "Sjedalo_%d" % mjesto)
    loc = W.translation.copy(); loc.z = sjedalo.matrix_world.translation.z
    korijen.matrix_world = Matrix.Translation(loc) @ W.to_3x3().normalized().to_4x4()
    _osvjezi()
    rub = KT.kt_svojstvo(sjedalo, "Sjedalo_%d" % mjesto, "rub", 0.29)
    y = -(rub + korijen["m_straga"] + 0.02)                               # leđa malo ispred prednjeg ruba
    _tijelo_na(korijen, b["tijelo"].head_local + Vector((0, y, 0)), 0.0)
    for s in ("L", "R"): _kost_na(rig, "IK_stopalo_" + s, b["IK_stopalo_" + s].head_local + Vector((0, y, 0)))
    _ruke_uz_tijelo(korijen)
    korijen["pred"] = "%s:%d" % (sjedalo.name, mjesto); korijen["pred_y"] = y
    if kadar is not None: _postavi(rig, _snimak(rig), kadar)


def _dzep(korijen, ruka):
    """džep: uz kuk na strani ruke, malo naprijed (prostor kostura, trenutna poza)"""
    rig = rig_od(korijen); pbs = rig.pose.bones; r = korijen["m_saka"]
    sx = 1 if ruka == "L" else -1
    return pbs["natkoljenica_" + ruka].head + Vector((sx * 1.1 * r, -0.6 * r, 0.25 * r))


def _kljuc_mobitel(mob, M, sk, f):
    mob.matrix_basis = M @ Matrix.Scale(max(sk, 1e-4) / max(M.to_scale().x, 1e-6), 4)
    # 22. 12. (EP46): kut nastavlja na zadnji upisani - bez toga skoči s -180 na +180 pa se mobitel na stolu okrene cijeli krug
    pr = [None] * 3
    for fc in _fcurves(mob):
        if fc.data_path == "rotation_euler":
            k = [kp.co for kp in fc.keyframe_points if kp.co.x < f]
            if k: pr[fc.array_index] = max(k, key=lambda c: c.x).y
    if None not in pr:
        from mathutils import Euler
        mob.rotation_euler = M.to_3x3().normalized().to_euler(mob.rotation_euler.order, Euler(pr, mob.rotation_euler.order))
    mob.keyframe_insert("location", frame=f); mob.keyframe_insert("rotation_euler", frame=f); mob.keyframe_insert("scale", frame=f)


# ---------------- A19 pogleda okolo (kroz prozor) ----------------
# tri pokreta očima i glavom: (trajanje s, [(udio, oči x, oči y, glava okret °, glava kim °)], trepne na početku)
# oči x / okret su za stranu +1 (lik gleda u svoju lijevu stranu); za desnu se predznak okreće
POGLEDI = {
    "prozor": (1.8, [(0.14, 0.9, 0.1, 0, 0), (0.25, 0.9, 0.1, 32, -4), (0.78, 0.8, 0.05, 30, -3), (0.9, 0.0, 0.0, 30, -3)], True),   # okrene se i zagleda
    "brzi":   (1.0, [(0.12, 1.0, 0.2, 0, 0), (0.3, 1.0, 0.2, 20, -3), (0.68, 0.0, 0.0, 18, -2)], False),                              # kratki pogled ustranu
    "prati":  (2.2, [(0.07, 0.9, 0.0, 0, 0), (0.2, 0.9, 0.0, 38, -2), (0.7, 0.35, 0.0, 10, 0), (0.85, 0.0, 0.0, 6, 0)], False),     # prati nešto što prolazi
}


# ---------------- reakcije A11-A14 (gornji dio tijela, mobitel u rukama) ----------------
# Reakcija kreće iz poze na kadru 'kadar' i vraća se u nju na kraju; ključeve drugih animacija (disi, tipkaj)
# na istim kostima unutar svog trajanja briše, pa se nizovi slažu bez trzaja.
RAZMISLJA = dict(usta="mala", jacina=0.7, obrve_L=0.6, obrve_R=0.05, nagib=0.15, kapci=0.1, pogled=(0.55, 0.7))


def _fcurves(obj):
    ad = obj.animation_data
    if not ad or not ad.action: return []
    a = ad.action
    if hasattr(a, "layers") and len(a.layers):                         # Blender 4.4+ / 5: slojevi i utori
        out = []
        for ly in a.layers:
            for st in ly.strips:
                cb = st.channelbag(ad.action_slot) if ad.action_slot else None
                if cb: out.extend(cb.fcurves)
        return out
    return list(getattr(a, "fcurves", []))


def _ocisti(obj, kosti, k0, k1):
    """obriši ključeve kostiju (i objekta: kosti=None) strogo između k0 i k1"""
    for fc in _fcurves(obj):
        if kosti is not None and not any(fc.data_path.startswith('pose.bones["%s"]' % k) for k in kosti): continue
        for kp in sorted((k for k in fc.keyframe_points if k0 < k.co.x < k1), key=lambda k: -k.co.x):
            fc.keyframe_points.remove(kp)


def _lice_osnovno(rig, f):
    lik3_lice.usta(rig, "osmijeh", 1.0, kadar=f); lik3_lice.obrve(rig, 0, 0, kadar=f); lik3_lice.treptaj(rig, 0.0, kadar=f)


def _lice(rig, f, ime):
    if ime == "razmislja":
        r = RAZMISLJA
        lik3_lice.usta(rig, r["usta"], r["jacina"], kadar=f)
        lik3_lice.obrve(rig, r["obrve_L"], r["nagib"], strana="L", kadar=f)
        lik3_lice.obrve(rig, r["obrve_R"], r["nagib"], strana="R", kadar=f)
        lik3_lice.treptaj(rig, r["kapci"], kadar=f)
    else:
        lik3_lice.izraz(rig, ime, kadar=f)


class _Reakcija:
    """zajednička priprema: poza na početku i kraju, mobitel, ruke, kosti s ključevima"""
    KOSTI = ("tijelo", "glava", "IK_saka_L", "IK_saka_R")

    def __init__(self, korijen, kadar, trajanje, brzina, ime, mobitel=True):
        if mobitel: _trazi(korijen, L="mobitel", R="mobitel", ime=ime)
        self.k, self.rig = korijen, rig_od(korijen)
        self.pbs = self.rig.pose.bones; self.scn = bpy.context.scene
        self.k0 = kadar; self.k1 = kadar + _kadrovi(trajanje, brzina)
        self.mob = _mob_obj(korijen) if mobitel else None
        self.scn.frame_set(self.k1); self.kraj = self._snimi()
        self.scn.frame_set(self.k0); self.poc = self._snimi()
        self.s0 = {s: self.pbs["IK_saka_" + s].head.copy() for s in ("L", "R")}   # šake na početku
        self.rame = {s: self.pbs["nadlaktica_" + s].head.copy() for s in ("L", "R")}
        self.a = korijen["ruka"]
        _ocisti(self.rig, self.KOSTI, self.k0, self.k1)
        self._kljuc_pozu(self.poc, self.k0); self._kljuc_pozu(self.kraj, self.k1)
        if self.mob:
            self.mob0 = self.mob.location.copy(); self.r = self.mob.get("r_saka", 0.05)
            _ocisti(self.mob, None, self.k0, self.k1)
            self.mob.keyframe_insert("location", frame=self.k0); self.mob.keyframe_insert("location", frame=self.k1)

    def _snimi(self):
        return {k: (self.pbs[k].location.copy(), self.pbs[k].rotation_euler.copy()) for k in self.KOSTI}

    def _kljuc_pozu(self, poza, f):
        for k, (l, r) in poza.items():
            pb = self.pbs[k]; pb.rotation_mode = "XYZ"; pb.location = l; pb.rotation_euler = r
            pb.keyframe_insert("location", frame=f); pb.keyframe_insert("rotation_euler", frame=f)

    def f(self, t):
        """udio trajanja 0..1 -> kadar"""
        return round(self.k0 + t * (self.k1 - self.k0))

    def saka(self, s, p, t):
        _kost_na(self.rig, "IK_saka_" + s, p); self.pbs["IK_saka_" + s].keyframe_insert("location", frame=self.f(t))

    def tijelo(self, t, gore=0.0, naprijed_kut=0.0, dz_mob=None):
        pb = self.pbs["tijelo"]; l, r = self.poc["tijelo"]
        pb.location = l + Vector((0, gore, 0)); pb.rotation_euler = (r.x + math.radians(naprijed_kut), r.y, r.z)
        pb.keyframe_insert("location", frame=self.f(t)); pb.keyframe_insert("rotation_euler", frame=self.f(t))

    def glava(self, t, kim=0.0, okret=0.0, nagni=0.0):
        pb = self.pbs["glava"]; l, r = self.poc["glava"]
        pb.rotation_euler = (r.x + math.radians(kim), r.y + math.radians(okret), r.z + math.radians(nagni))
        pb.keyframe_insert("rotation_euler", frame=self.f(t))

    def mobitel(self, t, pomak):
        self.mob.location = self.mob0 + pomak; self.mob.keyframe_insert("location", frame=self.f(t))

    def ekran_svijet(self):
        return self.k.matrix_world @ (self.mob.matrix_basis @ _kt_lokalno(_ur(self.k), "Ekran"))

    def zavrsi(self):
        self.scn.frame_set(self.k0)
        return self.k1


LAKAT_PRODOR = 0.022                                                    # m: podlaktica uz bok u mirovanju ~1,6 cm (oblina trupa)


def _prodor_ruke(korijen, ruka, kadar, dijelovi=("podlaktica",)):
    """najveći prodor (m, svijet) mreža podlaktice (i/ili nadlaktice) lika u mrežu trupa na kadru"""
    from mathutils.bvhtree import BVHTree
    bpy.context.scene.frame_set(kadar); rig = rig_od(korijen); dg = bpy.context.evaluated_depsgraph_get()
    def mreza(o):
        e = o.evaluated_get(dg); me = e.to_mesh(); M = o.matrix_world
        vs = [M @ v.co for v in me.vertices]; ps = [pp.vertices[:] for pp in me.polygons]; e.to_mesh_clear(); return vs, ps
    obj = [o for o in rig.users_collection[0].all_objects if o.type == "MESH" and o.parent_type == "BONE"]
    trup = [o for o in obj if o.parent_bone == "tijelo"]
    if not trup: return 0.0
    vs, ps = mreza(trup[0]); st = BVHTree.FromPolygons(vs, ps); m = 0.0
    for o in obj:
        if o.parent_bone not in [d + "_" + ruka for d in dijelovi]: continue
        for v in mreza(o)[0]:
            loc, nor, i, d = st.find_nearest(v)
            if loc is not None and (v - loc).dot(nor) < 0: m = max(m, d)
    return m


# ---------------- A09 pokazuje mobitel, A10 gleda u tuđi (dva lika) ----------------
def _oci_svijet(korijen):
    pbs = rig_od(korijen).pose.bones; _osvjezi()
    return rig_od(korijen).matrix_world @ ((pbs["oko_L"].head + pbs["oko_R"].head) / 2)


def ekran_mobitela(korijen):
    """središte ekrana mobitela lika u svijetu (trenutni kadar)"""
    mob = _mob_obj(korijen); _osvjezi()
    return korijen.matrix_world @ (mob.matrix_basis @ _kt_lokalno(_ur(korijen), "Ekran"))


def _glava_r(korijen):
    """polumjer glave (sa šeširom) iz mreža na kosti glava, prostor armature"""
    if "m_glava" not in korijen:
        rig = rig_od(korijen); inv = rig.matrix_world.inverted(); h = rig.data.bones["glava"].head_local
        pts = [inv @ o.matrix_world @ v.co for o in rig.children if o.parent_type == "BONE" and o.parent_bone == "glava"
               and o.type == "MESH" for v in o.data.vertices]
        c = sum(pts, Vector()) / len(pts) if pts else h
        korijen["m_glava"] = max((p - c).length for p in pts) if pts else 0.15
        korijen["m_glava_c"] = (c - h)
    return korijen["m_glava"]


def _sredina_glave(korijen):
    rig = rig_od(korijen); _glava_r(korijen); pb = rig.pose.bones["glava"]
    return rig.matrix_world @ (pb.matrix @ (pb.bone.matrix_local.inverted() @ (pb.bone.head_local + Vector(korijen["m_glava_c"]))))


# ---------------- A15 pije kavu ----------------
SALICA_DRSKA = Vector((0.071, 0.0, 0.042))                             # sredina drške u šalici (m, prije mjerila)


def _usta_svijet(korijen):
    rig = rig_od(korijen); u = bpy.data.objects[rig["usta"]]; _osvjezi()
    bb = [u.matrix_world @ Vector(c) for c in u.bound_box]
    return sum(bb, Vector()) / 8


GLAVA_KOSTI = ("glava", "usta", "zjenica_L", "zjenica_R")


def _tocke_lika(korijen, bez_ruku=False, bez_glave=False):
    """vrhovi svih mreža lika u svijetu (s pozom); bez_ruku: bez mreža na kostima ruku"""
    rig = rig_od(korijen); _osvjezi(); dg = bpy.context.evaluated_depsgraph_get(); pts = []
    for o in rig.users_collection[0].all_objects:
        if o.type != "MESH": continue
        if bez_ruku and o.parent_type == "BONE" and o.parent_bone.split("_")[0] in ("nadlaktica", "podlaktica", "saka"): continue
        if bez_glave and o.parent_type == "BONE" and o.parent_bone in GLAVA_KOSTI: continue
        e = o.evaluated_get(dg); M = o.matrix_world
        pts += [M @ v.co for v in e.data.vertices]
    return pts


def _ploca_stola(stol):
    """(xmin, xmax, ymin, ymax, vrh) ploče stola (instanca) u svijetu"""
    dg = bpy.context.evaluated_depsgraph_get(); xs, ys, zs = [], [], []
    for inst in dg.object_instances:
        if inst.is_instance and inst.parent and inst.parent.original == stol and inst.object.type == "MESH":
            for c in inst.object.bound_box:
                p = inst.matrix_world @ Vector(c); xs.append(p.x); ys.append(p.y); zs.append(p.z)
    return min(xs), max(xs), min(ys), max(ys), max(zs)                    # vrh ploče iz samog stola (19. 12.: tlo() je hvatao vazicu na stolu)


def salica_pred(korijen, salica, ruka="R", daljina=0.62, strana=0.18, povecanje=1.8, stol=None):
    """postavi šalicu (instanca UL_Salica) na stol ispred lika u dosegu: na istoj visini, ispred ramena ruke 'ruka'
    (daljina / strana = udio duljine ruke naprijed / u stranu), drška prema ruci. Za lika koji sjedi za stolom (A04).
    povecanje: šalica veća od stvarne (stilizirano kao mobitel; prava je uz velike glave likova jedva vidljiva)."""
    rig = rig_od(korijen); b = rig.data.bones; a = korijen["ruka"]
    sx = 1 if ruka == "L" else -1
    rame = b["nadlaktica_" + ruka].head_local
    T = rig.matrix_world @ Vector((rame.x * 0.5 + sx * strana * a, rame.y - daljina * a, 0))
    Rk = korijen.matrix_world.to_quaternion()
    salica.rotation_mode = "QUATERNION"
    salica.rotation_quaternion = Rk @ Quaternion((0, 0, 1), 0.0 if ruka == "L" else math.pi)   # drška (+x šalice) prema ruci
    z = salica.location.z
    if stol is not None:                                                   # na ploču stola: od točke prema sredini stola dok ne dođe nad ploču
        vrh = tlo(stol.location.x, stol.location.y); C = Vector((stol.location.x, stol.location.y, 0)); T.z = 0
        for _ in range(200):
            if tlo(T.x, T.y) >= vrh - 0.005: break
            T = T + (C - T).normalized() * 0.005
        T = T + (C - T).normalized() * min(0.05, (C - T).length); z = vrh
    if not salica.get("povecana"): salica.scale = salica.scale * povecanje; salica["povecana"] = povecanje
    if stol is not None:                                                   # šalica (s tanjurićem) dalje od trbuha
        rs = 0.075 * salica.scale.x + 0.01
        tijelo = [p for p in _tocke_lika(korijen, bez_ruku=True) if z - 0.02 <= p.z <= z + 0.3]
        for _ in range(100):
            if min(((p.x - T.x) ** 2 + (p.y - T.y) ** 2) ** 0.5 for p in tijelo) >= rs: break
            if (C - T).length < 0.01: break
            T = T + (C - T).normalized() * 0.005
    salica.location = Vector((T.x, T.y, z))
    if salica.instance_collection and salica.instance_collection.name == "UL_Salica":   # tanjurić ostaje na stolu
        tan = bpy.data.objects.new(salica.name + "_Tanjuric", None)
        tan.instance_type = "COLLECTION"; tan.instance_collection = bpy.data.collections["UL_Tanjuric"]
        salica.users_collection[0].objects.link(tan)
        tan.location = salica.location.copy(); tan.rotation_mode = "QUATERNION"
        tan.rotation_quaternion = salica.rotation_quaternion.copy(); tan.scale = salica.scale.copy()
        salica.instance_collection = bpy.data.collections["UL_SalicaBez"]
    _osvjezi()
    return salica


# ---------------- A02 hoda ----------------
class _Put:
    """izlomljena crta u svijetu (točke s visinom tla): točka i smjer na udaljenosti d"""
    def __init__(self, tocke):
        self.p = [Vector(t) for t in tocke]; self.d = [0.0]
        for i in range(1, len(self.p)): self.d.append(self.d[-1] + (self.p[i] - self.p[i - 1]).xy.length)
        self.duz = self.d[-1]

    def _seg(self, d):
        d = max(0.0, min(self.duz, d))
        for i in range(1, len(self.p)):
            if d <= self.d[i] or i == len(self.p) - 1: break
        u = (d - self.d[i - 1]) / max(1e-9, self.d[i] - self.d[i - 1])
        return i, u

    def tocka(self, d):
        i, u = self._seg(d); return self.p[i - 1].lerp(self.p[i], u)

    def smjer(self, d):
        i, u = self._seg(d); v = (self.p[i] - self.p[i - 1]); v.z = 0
        return v.normalized()

# ---------------- tlo ispod lika ----------------
def tlo(x, y, iznad=3.0, bez=()):
    """visina najviše plohe ispod točke (x, y) u svijetu (i u instancama kolekcija); likovi (Lik3_*) se ne broje.
    Svaki lik koji stoji postavlja se na tlo(x, y), nikad na ručno upisanu visinu (19. 12.: likovi na kolniku lebdjeli).
    iznad: visina s koje zraka kreće - ispod nadstrešnica i krovova zadati nisko (npr. 0,6), inače je tlo krov."""
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get(); P = Vector((x, y, iznad)); naj = None
    likovi = {o.name for k in bpy.data.collections if k.name.startswith("Lik3_") for o in k.all_objects}
    for inst in dg.object_instances:
        o = inst.object
        if o.type != "MESH" or o.name in likovi or o.original.name in likovi: continue
        if inst.parent and inst.parent.original.name in bez: continue          # npr. kovčeg koji se vuče
        M = inst.matrix_world
        bb = [M @ Vector(c) for c in o.bound_box]
        if not (min(v.x for v in bb) <= x <= max(v.x for v in bb) and min(v.y for v in bb) <= y <= max(v.y for v in bb)): continue
        if min(v.z for v in bb) > iznad: continue
        me = o.data
        t = BVHTree.FromPolygons([M @ v.co for v in me.vertices], [p.vertices[:] for p in me.polygons])
        h = t.ray_cast(P, Vector((0, 0, -1)))
        if h[0] is not None and (naj is None or h[0].z > naj): naj = h[0].z
    return naj if naj is not None else 0.0


# ---------------- provjere (KATALOG 5) ----------------
def provjera(korijen):
    """izmjerive provjere poze: doseg šaka i stopala do IK ciljeva (cm u svijetu likova)"""
    rig = rig_od(korijen); pbs = rig.pose.bones; _osvjezi()
    out = {}
    for s in ("L", "R"):
        out["saka_" + s] = round((pbs["podlaktica_" + s].tail - pbs["IK_saka_" + s].head).length * 100, 1)
        out["stopalo_" + s] = round((pbs["potkoljenica_" + s].tail - pbs["IK_stopalo_" + s].head).length * 100, 1)
    out["stanje"] = stanje(korijen)
    return out


# ---------------- spremanje ----------------
def spremi_blend(ime, kamere=None, mapa=None):
    """spremi trenutnu scenu (likovi, rekviziti, kamere, sve animacije) u kompleti/<ime>.blend.
    Sve probe i filmići spremaju svoju .blend datoteku, da se mogu otvoriti, pustiti i ručno mijenjati.
    kamere: lista (ime, objekt kamere, (w, h)) - pamti se na sceni (svojstvo 'kadrovi') za kasnije renderiranje."""
    scn = bpy.context.scene
    if kamere:
        scn["kadrovi"] = ";".join("%s=%s=%dx%d" % (i, c.name, w, h) for i, c, (w, h) in kamere)
        scn.camera = kamere[0][1]
        scn.render.resolution_x, scn.render.resolution_y = kamere[0][2]
    put = (mapa or D) + ime + ".blend"                                   # mapa: npr. Video-Out-blender (19. 12.); relativne veze se preračunaju
    bpy.ops.wm.save_as_mainfile(filepath=put, check_existing=False, relative_remap=True)
    print("SPREMLJENO", put)
    return put


# ---------------- drugi set (KATALOG 3b): A37 zaustavi se, A20 okreni se, A36 slegne ramenima ----------------
def _kut_korijena(korijen):
    return korijen.matrix_world.to_euler("XYZ").z


# ---------------- drugi set: A26 odloži mobitel na stol, A27 uzme ga sa stola (i tablet) ----------------
def _mjesto_na_stolu(korijen, stol, ruka, daljina=0.55, strana=0.1):
    """matrica (prostor korijena) za uređaj koji leži na stolu ispred ramena 'ruka', u dosegu, ekranom gore,
    vrhom od lika; malo iznad ploče (bez plohe u istoj ravnini s pločom)"""
    rig = rig_od(korijen); pbs = rig.pose.bones; a = korijen["ruka"]; _osvjezi()
    Mw = korijen.matrix_world; inv = Mw.inverted(); sx = 1 if ruka == "L" else -1
    x0, x1, y0, y1, vrh = _ploca_stola(stol)
    rame = Mw @ pbs["nadlaktica_" + ruka].head
    naprijed = (Mw.to_3x3() @ Vector((0, -1, 0))); naprijed.z = 0; naprijed.normalize()
    bok = (Mw.to_3x3() @ Vector((sx, 0, 0))); bok.z = 0; bok.normalize()
    aw = a * Mw.to_scale().x; rub = 0.07 * KT.MJ
    for d in [daljina - 0.05 * i for i in range(12)]:
        P = rame + naprijed * d * aw + bok * strana * aw
        P.x = min(max(P.x, x0 + rub), x1 - rub); P.y = min(max(P.y, y0 + rub), y1 - rub); P.z = vrh + 0.002 * KT.MJ
        if (P - rame).length <= 0.95 * aw: break
    os_y = naprijed; os_x = os_y.cross(Vector((0, 0, 1)))                  # vrh slike od lika, ekran gore
    R3 = Matrix((os_x, os_y, Vector((0, 0, 1)))).transposed()
    return inv @ Matrix.Translation(P) @ R3.to_4x4()


def _saka_na_uredjaju(korijen, M, sk, ruka):
    """šaka koja drži uređaj jednom rukom: kuglica na donjem rubu, odozgo (prostor korijena)"""
    r = korijen["m_saka"]; kol = _ur(korijen)
    try: h = _kt_lokalno(kol, "Hvat")
    except KeyError: h = (_kt_lokalno(kol, "Hvat_L") + _kt_lokalno(kol, "Hvat_R")) / 2
    Ms = M.normalized() @ Matrix.Scale(sk, 4)
    gore = (M.to_3x3().normalized() @ Vector((0, 0, 1))).normalized()
    return Ms @ h + gore * r * 0.85



def _kutija(obj):
    """(lo, hi) kutija instance kolekcije u prostoru kolekcije"""
    k = obj.instance_collection; xs, ys, zs = [], [], []
    for o in k.all_objects:
        if o.type == "MESH":
            for c in o.bound_box:
                p = o.matrix_world @ Vector(c) - k.instance_offset; xs.append(p.x); ys.append(p.y); zs.append(p.z)
    return Vector((min(xs), min(ys), min(zs))), Vector((max(xs), max(ys), max(zs)))


def popravi_sudare(korijen, k0=None, k1=None, razmak=0.008, predmeti=None):
    """ZADNJI korak svake probe/filmića s predmetom u ruci (19. 12.): kroz sve kadrove predmet u ruci (mobitel,
    tablet, šalica...; zadano uređaj lika) i šake nikad u tijelu lika ni u ploči stola (korijen["stol"]).
    Predmet koji dira: digne se (i od tijela van), šake koje ga drže idu s njim. Šaka koja dira: iz tijela van (od
    najbliže točke), iz ploče gore (ili dolje ako je ispod ploče). Predmet smije ležati na ploči. Glava se ne broji
    (šalica na usnama, šaka pod bradom). Ključevi samo na kadrovima sa sudarom. Vrati {"kadrova": n, "ostalo": m}."""
    scn = bpy.context.scene; rig = rig_od(korijen); pbs = rig.pose.bones
    k0 = scn.frame_start if k0 is None else k0; k1 = scn.frame_end if k1 is None else k1
    r = korijen["m_saka"]; m = razmak * KT.MJ
    stol = bpy.data.objects.get(korijen.get("stol", "")); ploca = _ploca_stola(stol) if stol else None
    if predmeti is None:
        mob = bpy.data.objects.get(_ur(korijen) + "_" + korijen.name); predmeti = [mob] if mob else []
    kut = {p.name: _kutija(p) for p in predmeti}
    n = 0; ostalo = 0

    def u_ploci(w, rw, gore):
        if not ploca: return False
        x0, x1, y0, y1, vrh = ploca
        return x0 - rw < w.x < x1 + rw and y0 - rw < w.y < y1 + rw and vrh - DEB_PLOCE - rw - m < w.z < vrh + gore

    def sudar_predmeta(Mo, lo, hi, tijelo):
        sk = Mo.to_scale().x; ml = m / sk; Mi = Mo.inverted(); out = set()
        for c in [Vector((x, y, z)) for x in (lo.x, hi.x) for y in (lo.y, hi.y) for z in (lo.z, hi.z)]:
            if u_ploci(Mo @ c, 0.0, 0.001 * KT.MJ): out.add("stol")
        for p in tijelo:
            q = Mi @ p
            if all(lo[i] - ml <= q[i] <= hi[i] + ml for i in range(3)): out.add("tijelo"); break
        return out

    for f in range(k0, k1 + 1):
        scn.frame_set(f); _osvjezi()
        Mw = korijen.matrix_world; inv = Mw.inverted(); rw = r * Mw.to_scale().x
        tijelo = _tocke_lika(korijen, bez_ruku=True, bez_glave=True)
        sredina = sum(tijelo, Vector()) / len(tijelo)
        ruke = {x: Mw @ pbs["IK_saka_" + x].head for x in ("L", "R")}
        ima = False
        for P in predmeti:
            if P.matrix_world.to_scale().x < 1e-3: continue                 # još u džepu
            lo, hi = kut[P.name]; Mo = P.matrix_world.copy() @ Matrix.Translation(-P.instance_collection.instance_offset)
            sud = sudar_predmeta(Mo, lo, hi, tijelo)
            if not sud: continue
            van = P.matrix_world.translation - sredina; van.z = 0
            van = van.normalized() if van.length > 1e-6 else Vector((0, 0, 0))
            hvat = [x for x in ruke if (Mo.inverted() @ ruke[x] - Vector([min(max((Mo.inverted() @ ruke[x])[i], lo[i]), hi[i]) for i in range(3)])).length * Mo.to_scale().x < 1.7 * rw]
            for i in range(1, 120):
                d = Vector((0, 0, 0.004 * KT.MJ * i)) + (van * 0.003 * KT.MJ * i if "tijelo" in sud else Vector())
                if not sudar_predmeta(Matrix.Translation(d) @ Mo, lo, hi, tijelo): break
            P.matrix_world = Matrix.Translation(d) @ P.matrix_world; P.keyframe_insert("location", frame=f)
            for x in hvat: ruke[x] = ruke[x] + d
            ima = True
        for x in ("L", "R"):
            h = ruke[x].copy()
            for _ in range(4):
                p = min(tijelo, key=lambda q: (q - h).length)
                if (h - p).length < rw + m: h = p + (h - p).normalized() * (rw + m)
                if u_ploci(h, rw, rw + m):
                    x0, x1, y0, y1, vrh = ploca
                    h.z = (vrh + rw + m) if h.z > vrh - DEB_PLOCE / 2 else (vrh - DEB_PLOCE - rw - m)
            rame_w = Mw @ pbs["nadlaktica_" + x].head; aw = korijen["ruka"] * Mw.to_scale().x
            if (h - rame_w).length > 0.99 * aw and (h - ruke[x]).length > 1e-5:   # van tijela izvan dosega: probaj prema ramenu / gore
                h = ruke[x]
                R3 = Mw.to_3x3().normalized(); sx_ = 1 if x == "L" else -1
                smjerovi = [(rame_w - ruke[x]).normalized()] + [(R3 @ Vector(v)).normalized() for v in
                            ((0, 0, 1), (0, -1, 1), (sx_, 0, 1), (sx_, -1, 0.5), (0, -1, 0), (sx_, 0, 0))]
                nadjeno = False
                for i in range(1, 40):
                    for sm in smjerovi:
                        h2 = ruke[x] + sm * 0.003 * KT.MJ * i
                        if min((q - h2).length for q in tijelo) >= rw + 0.5 * m and (h2 - rame_w).length <= 0.99 * aw: h = h2; nadjeno = True; break
                    if nadjeno: break
            if (h - Mw @ pbs["IK_saka_" + x].head).length > 1e-5:
                _kost_na(rig, "IK_saka_" + x, inv @ h); pbs["IK_saka_" + x].keyframe_insert("location", frame=f); ima = True
        n += ima
    for f in range(k0, k1 + 1):                                           # provjera bez razmaka
        scn.frame_set(f); _osvjezi(); Mw = korijen.matrix_world; rw = r * Mw.to_scale().x
        tijelo = _tocke_lika(korijen, bez_ruku=True, bez_glave=True); los = False
        for x in ("L", "R"):
            h = Mw @ pbs["IK_saka_" + x].head
            if min((q - h).length for q in tijelo) < rw - 0.002 * KT.MJ: los = True
        ostalo += los
    scn.frame_set(k0)
    return {"kadrova": n, "ostalo": ostalo}


def _udalj_kutije(korijen, M, h):
    """udaljenost točke h (prostor korijena) od kutije uređaja s matricom M"""
    xs, ys, zs = [], [], []
    for o in bpy.data.collections[_ur(korijen)].all_objects:
        if o.type == "MESH":
            for c in o.bound_box:
                p = o.matrix_world @ Vector(c); xs.append(p.x); ys.append(p.y); zs.append(p.z)
    q = M.inverted() @ h; sk = M.to_scale().x
    d = Vector((max(min(xs) - q.x, 0, q.x - max(xs)), max(min(ys) - q.y, 0, q.y - max(ys)), max(min(zs) - q.z, 0, q.z - max(zs))))
    return d.length * sk



# ---------------- drugi set: A22 gleda kroz prozor ----------------
def najblizi_pogled(korijen, ime_kolekcije=None):
    """najbliža točka KT_Pogled_* (prozori) u sceni u svijetu, i smjer van (vodoravno, od lika prema prozoru)"""
    p0 = korijen.matrix_world.translation; naj = None
    naprijed = korijen.matrix_world.to_3x3() @ Vector((0, -1, 0)); naprijed.z = 0; naprijed.normalize()
    for o in bpy.context.scene.objects:
        k = o.instance_collection
        if not k or (ime_kolekcije and k.name != ime_kolekcije): continue
        for t in k.all_objects:
            if str(t.get("kt", "")).startswith("Pogled"):
                w = (o.matrix_world @ Matrix.Translation(-k.instance_offset) @ t.matrix_world).translation
                sm = w - p0; sm.z = 0
                if sm.length > 1e-6 and sm.normalized().dot(naprijed) < -0.2: continue   # ne prozor iza leđa
                if naj is None or (w - p0).length < (naj - p0).length: naj = w
    if naj is None: raise KeyError("najblizi_pogled: u sceni nema KT_Pogled ispred lika - zadaj tocka=")
    van = naj - p0; van.z = 0
    return naj, van.normalized()


def AN_tlo(p, kofer=None):
    return tlo(p.x, p.y, iznad=min(p.z, 0.6), bez=(kofer.name,) if kofer else ())


# ---------------- treći set (19. 12., Video-Sprint): A45, A179-A184 ----------------
GRAVITACIJA = 9.81 * KT.MJ                                                # svijet likova (m/s²)


def _kljucaj(pb, f, rot=True):
    pb.keyframe_insert("location", frame=f)
    if rot: pb.keyframe_insert("rotation_euler", frame=f)


def _duljina_noge(korijen):
    b = rig_od(korijen).data.bones
    return b["natkoljenica_L"].length + b["potkoljenica_L"].length


def _okret(kut_x=0.0, kut_y=0.0, kut_z=0.0):
    """zakret u prostoru armature (4x4): kut_x naprijed (+), kut_y u stranu (+ = vrh prema +x, lijevo lika), kut_z oko okomice"""
    return (Matrix.Rotation(math.radians(kut_z), 4, "Z") @ Matrix.Rotation(math.radians(kut_y), 4, "Y")
            @ Matrix.Rotation(math.radians(kut_x), 4, "X"))


def _oko_tocke(pivot, R4, pomak=None):
    """zakret R4 oko točke pivot, pa pomak (prostor armature)"""
    return Matrix.Translation(pivot + (pomak if pomak is not None else Vector())) @ R4 @ Matrix.Translation(-pivot)


def _dno_trupa(korijen):
    """točka na dnu trupa (os nagiba sjedećeg lika: dno ne klizi po sjedalu), prostor armature, trenutna poza"""
    rig = rig_od(korijen); b = rig.data.bones; _osvjezi()
    M = rig.pose.bones["tijelo"].matrix @ b["tijelo"].matrix_local.inverted()
    return M @ (b["tijelo"].head_local + Vector((0, 0, korijen["m_dno"])))


def _kukovi(korijen):
    rig = rig_od(korijen); _osvjezi()
    return (rig.pose.bones["natkoljenica_L"].head + rig.pose.bones["natkoljenica_R"].head) / 2


def _tijelo_mat(rig, M, f=None):
    pb = rig.pose.bones["tijelo"]; pb.rotation_mode = "XYZ"; pb.matrix = M; _osvjezi()
    if f is not None: _kljucaj(pb, f)


def _saka_na(rig, s, p, f=None, najvise=0.97):
    """IK cilj šake u p (prostor armature), povučen prema ramenu (trenutna poza) ako je dalje od najvise × ruka"""
    a = bpy.data.objects[rig.name[:-len("_RIG")]]["ruka"]; _osvjezi()
    if najvise: p = _do_dosega(rig.pose.bones["nadlaktica_" + s].head, Vector(p), najvise * a)
    _kost_na(rig, "IK_saka_" + s, p)
    if f is not None: rig.pose.bones["IK_saka_" + s].keyframe_insert("location", frame=f)


def _do_dosega(rame, p, najvise):
    """p povučen prema ramenu ako je dalje od najvise"""
    return rame + (p - rame).normalized() * najvise if (p - rame).length > najvise else p


# ---------- A182 baca ili ispušta mali predmet iz šake (V-13) ----------
def _saka_tocka(korijen, ruka):
    """središte kuglice šake u svijetu (kraj podlaktice), trenutni kadar"""
    rig = rig_od(korijen); _osvjezi()
    return rig.matrix_world @ rig.pose.bones["podlaktica_" + ruka].tail


# ---------- A184 pritišće poklopac podlakticama (V-21) ----------
def _tocke_poklopca(poklopac):
    """dvije točke (lokalno) na gornjoj plohi poklopca, blizu prednjeg ruba (ruba dalje od šarke)"""
    bb = [Vector(c) for c in poklopac.bound_box]
    x0, x1 = min(v.x for v in bb), max(v.x for v in bb)
    y0, y1 = min(v.y for v in bb), max(v.y for v in bb)
    yf = y1 if abs(y1) > abs(y0) else y0
    zt = max(v.z for v in bb); w = x1 - x0
    return [Vector((x0 + 0.24 * w, 0.82 * yf, zt)), Vector((x1 - 0.24 * w, 0.82 * yf, zt))]


def _sake_na_poklopcu(korijen, poklopac, kut):
    """{L, R}: središta kuglica šaka na poklopcu zakrenutom na kut (prostor armature)"""
    rig = rig_od(korijen); poklopac.rotation_euler.x = kut; _osvjezi()
    inv = rig.matrix_world.inverted(); r_w = korijen["m_saka"] * rig.matrix_world.to_scale().x
    nrm = (poklopac.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()
    p = [inv @ (poklopac.matrix_world @ t + nrm * r_w * 0.95) for t in _tocke_poklopca(poklopac)]
    return {"L": p[0], "R": p[1]} if p[0].x > p[1].x else {"L": p[1], "R": p[0]}


# ---------------- četvrti set (19. 12., Video-Sprint): trzaj pri kočenju (V-02) ----------------
def _profil(t, tocke):
    """glatka krivulja kroz (vrijeme, vrijednost) točke - smoothstep među susjednima"""
    if t <= tocke[0][0]: return tocke[0][1]
    for (t0, v0), (t1, v1) in zip(tocke, tocke[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0); u = u * u * (3 - 2 * u)
            return v0 + (v1 - v0) * u
    return tocke[-1][1]


# ---------------- prijelazi sjedalo <-> hod (19. 12., Video-Sprint V-05) ----------------
_KOSTI_PREMJESTI = ("tijelo", "IK_stopalo_L", "IK_stopalo_R", "IK_saka_L", "IK_saka_R")


def korijen_pod_noge(korijen, kadar):
    """nakon ustaje (A05b): korijen je još na sjedalu, a poza pomaknuta naprijed (stani_pred). Na kadru 'kadar' korijen
    prijeđe pod stopala, poza se vrati na mjesto - lik se ne pomakne, a hoda / okreni_se kreću od stopala. Vrati kadar."""
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    y = korijen.get("pred_y", 0.0)
    scn.frame_set(kadar - 1)
    korijen.keyframe_insert("location", frame=kadar - 1); korijen.keyframe_insert("rotation_euler", frame=kadar - 1)
    scn.frame_set(kadar); _osvjezi()
    stare = {n: pbs[n].matrix.copy() for n in _KOSTI_PREMJESTI}
    sk = rig.matrix_world.to_scale().x
    M = korijen.matrix_world.copy()
    R3 = M.to_3x3().normalized()
    korijen.matrix_world = Matrix.Translation(M.translation + R3 @ Vector((0, y * sk, 0))) @ R3.to_4x4()
    korijen.keyframe_insert("location", frame=kadar); korijen.keyframe_insert("rotation_euler", frame=kadar)
    _osvjezi()
    for n in _KOSTI_PREMJESTI:
        m = stare[n].copy(); m.translation.y -= y; pbs[n].matrix = m; _osvjezi()
        pbs[n].keyframe_insert("location", frame=kadar); pbs[n].keyframe_insert("rotation_euler", frame=kadar)
    korijen["pred_y"] = 0.0
    return kadar


def tocka_pred(korijen, sjedalo, mjesto=1):
    """gdje lik stoji (korijen, svijet) i kamo gleda (kut z) kad stoji pred sjedalom spreman sjesti (stani_pred)"""
    W = KT.kt(sjedalo, "Sjedalo_%d" % mjesto)
    rub = KT.kt_svojstvo(sjedalo, "Sjedalo_%d" % mjesto, "rub", 0.29)
    sk = rig_od(korijen).matrix_world.to_scale().x
    y = -(rub + korijen["m_straga"] + 0.02)
    R = W.to_3x3().normalized()
    loc = W.translation.copy(); loc.z = sjedalo.matrix_world.translation.z
    return loc + R @ Vector((0, y * sk, 0)), R.to_euler().z


def korijen_na_sjedalo(korijen, sjedalo, kadar, mjesto=1):
    """prije sjeda (A05a): lik je dohodao i okrenuo se leđima sjedalu (korijen pod stopalima). Na kadru 'kadar'
    korijen prijeđe na sjedalo, poza se pomakne naprijed (stani_pred) - lik se ne pomakne. Vrati kadar."""
    scn = bpy.context.scene
    scn.frame_set(kadar - 1)
    korijen.keyframe_insert("location", frame=kadar - 1); korijen.keyframe_insert("rotation_euler", frame=kadar - 1)
    rig = rig_od(korijen)
    for n in _KOSTI_PREMJESTI:
        rig.pose.bones[n].keyframe_insert("location", frame=kadar - 1); rig.pose.bones[n].keyframe_insert("rotation_euler", frame=kadar - 1)
    scn.frame_set(kadar)
    stani_pred(korijen, sjedalo, mjesto, kadar=kadar)
    korijen.keyframe_insert("location", frame=kadar); korijen.keyframe_insert("rotation_euler", frame=kadar)
    return kadar


# ---------------- lik se sa stolicom odmakne od stola / primakne stolu (19. 12., Video-Sprint V-05) ----------------
# Za stolom lik ne ustaje ni ne sjeda: stolica je pod stolom. Prije ustajanja (A05b) sjedeći lik se zajedno sa stolicom
# odmakne toliko da ima mjesta za stojeći položaj; nakon sjedanja (A05a) na odmaknutu stolicu primakne se stolu.
_NOGE_KOSTI = ("natkoljenica", "potkoljenica", "stopalo")
_RUKE_KOSTI = ("nadlaktica", "podlaktica", "saka")


def _smjer_od_stola(stolica, stol):
    return Vector((stolica.location.x - stol.location.x, stolica.location.y - stol.location.y, 0)).normalized()


def _dira_stol(korijen, stol, zazor=0.02, debljina=0.06):
    """lik dira ploču stola (bez ruku): neka točka tijela u ploči (od vrha do debljina ispod). Noge pod pločom ne diraju."""
    x0, x1, y0, y1, vrh = _ploca_stola(stol)
    rig = rig_od(korijen); _osvjezi(); dg = bpy.context.evaluated_depsgraph_get()
    for o in rig.users_collection[0].all_objects:
        if o.type != "MESH": continue
        kost = o.parent_bone.split("_")[0] if o.parent_type == "BONE" else ""
        if kost in _RUKE_KOSTI: continue
        noga = kost in _NOGE_KOSTI                                          # koljeno: 1 cm više zazora odozdo
        e = o.evaluated_get(dg); M = o.matrix_world
        for v in e.data.vertices:
            p = M @ v.co
            if x0 - zazor <= p.x <= x1 + zazor and y0 - zazor <= p.y <= y1 + zazor and \
               vrh - debljina - (0.01 if noga else 0.0) <= p.z <= vrh + 0.03:
                return True
    return False


def _pomakni_sa_stolicom(korijen, stolica, kadar, trajanje, pomak, nagib=5.0):
    """sjedeći lik i stolica zajedno za vektor 'pomak' (svijet), u dva odguravanja nogama; trup se pri svakom malo
    nagne naprijed. Vrati završni kadar."""
    scn = bpy.context.scene; rig = rig_od(korijen); t = rig.pose.bones["tijelo"]; t.rotation_mode = "XYZ"
    k1 = kadar + _kadrovi(trajanje)
    f = lambda u: round(kadar + u * (k1 - kadar))
    scn.frame_set(kadar)
    k0, s0 = korijen.location.copy(), stolica.location.copy(); M0 = t.matrix.copy()
    for u, d in ((0.0, 0.0), (0.42, 0.58), (0.56, 0.6), (1.0, 1.0)):
        korijen.location = k0 + pomak * d; stolica.location = s0 + pomak * d
        korijen.keyframe_insert("location", frame=f(u)); stolica.keyframe_insert("location", frame=f(u))
    for u, kut in ((0.0, 0.0), (0.25, nagib), (0.5, 0.0), (0.78, nagib), (1.0, 0.0)):
        m = (Matrix.Rotation(math.radians(kut), 3, "X") @ M0.to_3x3()).to_4x4(); m.translation = M0.translation
        t.matrix = m; t.keyframe_insert("location", frame=f(u)); t.keyframe_insert("rotation_euler", frame=f(u))
    t.matrix = M0
    return k1


# =====================================================================================================================
# 20. 12. 2026. (Kresimir, EP14): kutije - podigni (A147), nosi (A146), spusti (A148) kao prave funkcije; penjanje na
# kutiju (A185), silazak s kutije (A186), propinjanje na prste (A187). Smjer lika: lokalno -y = naprijed, +x = lijevo.
# Predmet (kutija) ima ishodište u sredini dna. Stopala se postavljaju u svijetu (ne klize dok se korijen diže).
# =====================================================================================================================
def _naprijed_lika(korijen):
    n = korijen.matrix_world.to_3x3() @ Vector((0, -1, 0)); n.z = 0
    return n.normalized() if n.length > 1e-6 else Vector((0, -1, 0))


def _lijevo_lika(korijen):
    n = _naprijed_lika(korijen); return Vector((-n.y, n.x, 0))


def _tijelo_poza(korijen, f, naprijed=0.0, dz=0.0):
    """kost tijelo iz mirovanja: nagib naprijed (°) i spust (udio noge)"""
    rig = rig_od(korijen); pb = rig.pose.bones["tijelo"]; M0 = pb.bone.matrix_local
    M = (Matrix.Rotation(math.radians(naprijed), 3, "X") @ M0.to_3x3()).to_4x4()
    M.translation = M0.translation + Vector((0, 0, dz * _duljina_noge(korijen)))
    pb.matrix = M; _osvjezi(); _kljucaj(pb, f)


def _saka_svijet(korijen, s, p, f, najvise=0.97):
    rig = rig_od(korijen); bpy.context.scene.frame_set(f); _osvjezi()
    _saka_na(rig, s, rig.matrix_world.inverted() @ Vector(p), f, najvise=najvise)


def _sake_mirno(korijen, f):
    rig = rig_od(korijen)
    for s in "LR":
        pb = rig.pose.bones["IK_saka_" + s]; _kost_na(rig, pb.name, pb.bone.head_local); _kljucaj(pb, f)


def _stopalo_svijet(korijen, s, p, f):
    rig = rig_od(korijen); bpy.context.scene.frame_set(f); _osvjezi()
    pb = rig.pose.bones["IK_stopalo_" + s]
    _kost_na(rig, pb.name, rig.matrix_world.inverted() @ Vector(p)); _kljucaj(pb, f)


def _stopala_po_kadrima(korijen, kp):
    """kp = {"L": [(kadar, točka svijeta)...], "R": [...]}: stopalo na svakom kadru između kontrolnih točaka (linearno,
    glatko) - korijen se miče drukčije od stopala, pa ključevi samo na kontrolnim točkama daju klizanje i tonjenje"""
    for s, tocke in kp.items():
        tocke = sorted(tocke, key=lambda x: x[0])
        for (fa, pa), (fb, pb) in zip(tocke, tocke[1:]):
            for f in range(fa, fb + 1):
                u = (f - fa) / max(1, fb - fa); u = u * u * (3 - 2 * u)
                _stopalo_svijet(korijen, s, Vector(pa).lerp(Vector(pb), u), f)


def zagladi_kost(korijen, kost, f0, f1, najvise=3.0, sigma=1.5):
    """20. 12. (EP14, Kresimir: glava trza): kost bez trzaja - rotacija (i pomak) uzorkuje se na svakom kadru od f0 do
    f1, izgladi (Gauss, sigma u kadrovima) i ograniči na najviše `najvise` ° po kadru, pa ključ na svakom kadru. Zove se
    na kraju, kad su svi pokreti, pogledi i emocije upisani (više izvora ključeva na istoj kosti = trzaj). Vrati koliko
    je kadrova prije bilo brže od granice."""
    rig = rig_od(korijen); pb = rig.pose.bones[kost]; scn = bpy.context.scene; q, lo = [], []
    for f in range(f0, f1 + 1):
        scn.frame_set(f); m = pb.matrix_basis; qq = m.to_quaternion()
        if q and q[-1].dot(qq) < 0: qq.negate()
        q.append(qq); lo.append(m.translation.copy())
    r = max(1, int(3 * sigma)); w = [math.exp(-(i * i) / (2 * sigma * sigma)) for i in range(-r, r + 1)]
    qs, ls = [], []
    for i in range(len(q)):
        aq, al, sw = Vector((0, 0, 0, 0)), Vector((0, 0, 0)), 0.0
        for j, wj in zip(range(i - r, i + r + 1), w):
            j = min(max(j, 0), len(q) - 1); aq += Vector(q[j][:]) * wj; al += lo[j] * wj; sw += wj
        qs.append(Quaternion(aq / sw).normalized()); ls.append(al / sw)
    lim = math.radians(najvise); izl = [qs[0]]; brzo = 0
    for i in range(1, len(qs)):
        if q[i - 1].rotation_difference(q[i]).angle > lim: brzo += 1
        d = izl[-1].rotation_difference(qs[i]).angle
        izl.append(izl[-1].slerp(qs[i], lim / d) if d > lim else qs[i])
    _ocisti(rig, (kost,), f0 - 1, f1 + 1); prev = None
    for i, f in enumerate(range(f0, f1 + 1)):
        pb.location = ls[i]; pb.keyframe_insert("location", frame=f)
        if pb.rotation_mode == "QUATERNION":
            pb.rotation_quaternion = izl[i]; pb.keyframe_insert("rotation_quaternion", frame=f)
        else:
            e = izl[i].to_euler(pb.rotation_mode, prev) if prev is not None else izl[i].to_euler(pb.rotation_mode)
            prev = e; pb.rotation_euler = e; pb.keyframe_insert("rotation_euler", frame=f)
    return brzo


def _stopala_sad(korijen, f):
    """položaj gležnjeva (glava IK_stopalo) u svijetu na kadru f i njihova visina iznad korijena"""
    rig = rig_od(korijen); bpy.context.scene.frame_set(f); _osvjezi()
    p = {s: rig.matrix_world @ rig.pose.bones["IK_stopalo_" + s].head for s in "LR"}
    return p, {s: p[s].z - korijen.matrix_world.translation.z for s in "LR"}


def _korijen_na(korijen, loc, f):
    korijen.location = Vector(loc); korijen.keyframe_insert("location", frame=f); korijen.keyframe_insert("rotation_euler", frame=f)


def _drzanje(korijen, predmet):
    """predmet ispred trupa (trenutna poza i zakret predmeta): središte (svijet), pola širine po osi lijevo, pola dubine
    po osi naprijed, visina. Stražnja ploha predmeta je 3 cm ispred trbuha (20. 12.: kutija ne ulazi u lika)."""
    rig = rig_od(korijen); _osvjezi()
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen); o = predmet.matrix_world.translation
    bb = [predmet.matrix_world @ Vector(c) for c in predmet.bound_box]
    sir = max(abs((p - o).dot(l)) for p in bb); dub = max(abs((p - o).dot(n)) for p in bb)
    h = max(p.z for p in bb) - min(p.z for p in bb)
    pb = rig.pose.bones["tijelo"]; K = korijen.matrix_world.translation
    trbuh = rig.matrix_world @ (pb.head + Vector((0, korijen.get("m_sprijeda", -0.12), 0)))
    c = K + n * ((trbuh - K).dot(n) + dub + 0.04)
    c.z = (rig.matrix_world @ pb.head).z + 0.02
    return c, sir, dub, h


def _yaw(o):
    return o.matrix_world.to_euler().z


def _u_rukama(korijen, predmet, f, rel, od=None, udio=1.0, bocno=0.0, gore=0.0):
    """kadar f: predmet zakrenut s likom (yaw lika + rel) i ispred trbuha (od -> tamo za udio); šake na bočnim
    plohama, malo prema liku. Ključevi položaja i zakreta predmeta i obje šake."""
    scn = bpy.context.scene; scn.frame_set(f); _osvjezi()
    predmet.rotation_euler.z = _yaw(korijen) + rel; _osvjezi()
    c, sir, dub, h = _drzanje(korijen, predmet)
    cilj = c - Vector((0, 0, h / 2)) + Vector((0, 0, gore))               # gore: drži više (pred prsima, iznad prepreke)
    p = Vector(od).lerp(cilj, udio) if od is not None else cilj
    p = p + _lijevo_lika(korijen) * bocno
    predmet.location = p; predmet.keyframe_insert("location", frame=f); predmet.keyframe_insert("rotation_euler", frame=f)
    _sake_na_predmetu(korijen, predmet, f, p, sir, dub, h)


def _sake_na_predmetu(korijen, predmet, f, p, sir, dub, h):
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen)
    hv = Vector(p) + Vector((0, 0, h / 2)) - n * (dub * 0.75)                   # bliže stražnjem rubu - podlaktica ne siječe kut
    _saka_svijet(korijen, "L", hv + l * (sir + 0.05), f, najvise=1.0); _saka_svijet(korijen, "R", hv - l * (sir + 0.05), f, najvise=1.0)   # podlaktica izvan plohe

# ---------------- registar animacija (šifra iz KATALOG_ANIMACIJA.md -> funkcija) ----------------
ANIMACIJE = {}


def sifra(s):
    """dekorator: animacija nosi šifru iz kataloga; ime funkcije počinje tom šifrom (A185_penji_se_na)"""
    def d(fn):
        if s in ANIMACIJE: raise ValueError("šifra %s već postoji: %s" % (s, ANIMACIJE[s].__name__))
        if not fn.__name__.startswith(s + "_"): raise ValueError("ime %s ne počinje šifrom %s" % (fn.__name__, s))
        fn.sifra = s; ANIMACIJE[s] = fn; return fn
    return d


# ---------------- laktovi izvan tijela (22. 12. 2026., EP46) ----------------
def popravi_laktove(korijen, k0=None, k1=None, razmak=0.006, korak=2, drzi=(), pomak=0.6):
    """ZADNJI korak epizode (nakon svih pokreta i pogleda): laktovi i podlaktice ne ulaze u trup, glavu ni ploču stola.
    Ruka je IK lanac bez smjera lakta, pa lakat padne u tijelo. Ovdje se za svaki kadar nađe zakret lakta oko crte
    rame - šaka koji je slobodan i najbliži prirodnom (dolje i van), glatko kroz film, i upiše u nadlakticu i podlakticu.
    Ako je ruka gotovo ravna uz trup, prazna šaka se malo odmakne u stranu; šaka uz predmet (drzi + uređaj lika) ostaje (pomak = najviše, udio nadlaktice).
    Vrati {"L"/"R": (najmanji razmak prije, poslije)} u svijetu (m)."""
    from mathutils.bvhtree import BVHTree
    scn = bpy.context.scene; rig = rig_od(korijen); pbs = rig.pose.bones; pre = rig.name[:-3]
    k0 = scn.frame_start if k0 is None else k0; k1 = scn.frame_end if k1 is None else k1
    KAD = sorted(set(list(range(k0, k1 + 1, korak)) + [k1])); sk = rig.matrix_world.to_scale().x; raz = razmak / sk
    pred = [bpy.data.objects.get(_ur(korijen) + "_" + korijen.name)] + list(drzi); pred = [p for p in pred if p]
    tijela = [o for o in bpy.data.objects if o.name in (pre + "body", pre + "head")]
    stol = bpy.data.objects.get(korijen.get("stol", "")); ploca = _ploca_stola(stol) if stol else None
    def polumjer(kost):
        naj = 0.0
        for o in bpy.data.objects:
            if o.type == "MESH" and o.parent == rig and o.parent_type == "BONE" and o.parent_bone == kost and not o.hide_render:
                b = rig.data.bones[kost]; M = b.matrix_local.inverted() @ rig.matrix_world.inverted() @ o.matrix_world
                P = pbs[kost].matrix; M = P.inverted() @ rig.matrix_world.inverted() @ o.matrix_world
                r = sorted((M @ v.co).xz.length for v in o.data.vertices if 0.3 * b.length < (M @ v.co).y < 0.8 * b.length)
                if r: naj = max(naj, r[int(len(r) * 0.9)])
        return naj or 0.03 / sk
    KUT = [math.radians(a) for a in range(-180, 180, 10)]; izv = {}
    def snimi():
        """po kadru: BVH tijela (prostor armature), rame, šaka, lakat i drži li šaka predmet"""
        out = []
        for f in KAD:
            scn.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); inv = rig.matrix_world.inverted(); V, F = [], []
            for o in tijela:
                e = o.evaluated_get(dg); me = e.to_mesh(); n = len(V); Mo = inv @ e.matrix_world
                V += [Mo @ v.co for v in me.vertices]; F += [[i + n for i in p.vertices] for p in me.polygons]; e.to_mesh_clear()
            z = dict(f=f, bvh=BVHTree.FromPolygons(V, F), inv=inv)
            for s in "LR":
                H = pbs["podlaktica_" + s].tail.copy(); Hw = rig.matrix_world @ H
                blizu = min([(p.matrix_world.translation - Hw).length for p in pred] or [9.0])
                z[s] = (pbs["nadlaktica_" + s].head.copy(), H, pbs["podlaktica_" + s].head.copy(), blizu < 0.2)
            out.append(z)
        return out
    def razmak_tocke(z, p):
        co, no, _i, d = z["bvh"].find_nearest(p)
        return d if (p - co).dot(no) > 0 else -d
    def iznad_stola(p):
        w = rig.matrix_world @ p
        if not ploca: return 9.0
        x0, x1, y0, y1, vrh = ploca
        return (w.z - vrh) / sk if x0 < w.x < x1 and y0 < w.y < y1 and w.z > vrh - 0.15 else 9.0
    def krug(S, H, a, b, sx):
        os_ = H - S; D = min(os_.length, 0.9995 * (a + b)); os_.normalize(); x = (a * a - b * b + D * D) / (2 * D)
        r = math.sqrt(max(0.0, a * a - x * x)); e1 = Vector((sx * 1.0, 0.25, -0.55)); e1 = (e1 - os_ * e1.dot(os_)).normalized()
        return S + os_ * x, r, e1, os_.cross(e1)
    def slobodno(z, S, E, H, ra, st=False):
        """razmak ruke od tijela; st: i lakat i pola podlaktice iznad ploče (šaka smije ležati na stolu)"""
        T = [S.lerp(E, u) for u in (0.55, 0.75, 1.0)] + [E.lerp(H, u) for u in (0.25, 0.5, 0.75)]
        d = min(razmak_tocke(z, p) for p in T) - ra
        return min(d, min(iznad_stola(p) for p in T[1:5]) - ra) if st else d
    P = snimi()
    for s, sx in (("L", 1), ("R", -1)):
        nad, pod = pbs["nadlaktica_" + s], pbs["podlaktica_" + s]; a, b = nad.bone.length, pod.bone.length
        ra = max(polumjer(nad.name), polumjer(pod.name)); prije = min(slobodno(z, z[s][0], z[s][2], z[s][1], ra) for z in P)
        # 1. prazna šaka se odmakne u stranu dok barem jedan položaj lakta nije slobodan
        dx = []
        for z in P:
            S, H, E, dr = z[s]; u = 0.0
            while not dr and u < pomak * a:
                H1 = H + Vector((sx * u, 0, 0)); C, r, e1, e2 = krug(S, H1, a, b, sx)
                if max(slobodno(z, S, C + (e1 * math.cos(k) + e2 * math.sin(k)) * r, H1, ra) for k in KUT if abs(k) <= 1.4) >= raz: break
                u += 0.03 * a
            dx.append(u)
        n = len(P); glat = [max(dx[max(0, i - 2):i + 3]) for i in range(n)]; glat = [sum(glat[max(0, i - 2):i + 3]) / len(glat[max(0, i - 2):i + 3]) for i in range(n)]
        # 2. zakret lakta: slobodan, blizu prirodnog i gladak (dinamičko programiranje kroz kadrove)
        cij, veza, H_ = [], [], []
        for i, z in enumerate(P):
            S, H, E, dr = z[s]; H1 = H + Vector((sx * (0 if dr else glat[i]), 0, 0)); H_.append(H1); C, r, e1, e2 = krug(S, H1, a, b, sx); red = []
            for k in KUT:
                fali = max(0.0, raz - slobodno(z, S, C + (e1 * math.cos(k) + e2 * math.sin(k)) * r, H1, ra, True)); red.append((fali / a) * 400.0 + (k / 1.0) ** 2 * 0.25)
            if i == 0: cij.append(red); veza.append([0] * len(KUT)); continue
            st, nc, nv = cij[-1], [], []
            for j, k in enumerate(KUT):
                q = min(range(len(KUT)), key=lambda m: st[m] + 3.0 * (k - KUT[m]) ** 2); nc.append(red[j] + st[q] + 3.0 * (k - KUT[q]) ** 2); nv.append(q)
            cij.append(nc); veza.append(nv)
        j = min(range(len(KUT)), key=lambda m: cij[-1][m]); put = [0.0] * n
        for i in range(n - 1, -1, -1): put[i] = KUT[j]; j = veza[i][j]
        put = [sum(put[max(0, i - 2):i + 3]) / len(put[max(0, i - 2):i + 3]) for i in range(n)]
        izv[s] = [prije, ra, H_, put]
    # 3. upis: IK privremeno isključen, poza ruke točno rame - lakat - šaka; IK je tada već zadovoljen i lakat ostaje
    CON = {s: [c for c in pbs["podlaktica_" + s].constraints if c.type == "IK"] for s in "LR"}
    for s, sx in (("L", 1), ("R", -1)):                                   # os zgloba lakta u kostima (iz riješene savijene poze)
        naj = max(P, key=lambda z: -abs((z[s][1] - z[s][0]).length - 0.75 * (pbs["nadlaktica_" + s].bone.length + pbs["podlaktica_" + s].bone.length)))
        scn.frame_set(naj["f"]); A, B = pbs["nadlaktica_" + s].matrix.to_3x3().normalized(), pbs["podlaktica_" + s].matrix.to_3x3().normalized()
        nn = A.col[1].cross(B.col[1]).normalized(); izv[s] += [A.inverted() @ nn, B.inverted() @ nn]
    for i, z in enumerate(P):
        f = z["f"]; scn.frame_set(f)
        for s, sx in (("L", 1), ("R", -1)):
            nad, pod = pbs["nadlaktica_" + s], pbs["podlaktica_" + s]; _p, ra, H_, put, hn, hp = izv[s]; S, H1 = z[s][0], H_[i]
            if (H1 - z[s][1]).length > 1e-4:
                pb = pbs["IK_saka_" + s]; _kost_na(rig, pb.name, pb.head + H1 - z[s][1]); pb.keyframe_insert("location", frame=f)
            C, r, e1, e2 = krug(S, H1, nad.bone.length, pod.bone.length, sx); E = C + (e1 * math.cos(put[i]) + e2 * math.sin(put[i])) * r
            nn = (E - S).cross(H1 - E).normalized()
            for c in CON[s]: c.mute = True
            for pb, p, q, h in ((nad, S, E, hn), (pod, E, H1, hp)):
                y = (q - p).normalized(); h = (h - Vector((0, h.y, 0))).normalized(); l3 = Vector((0, 1, 0)).cross(h); x3 = y.cross(nn)
                R3 = Matrix((nn, y, x3)).transposed() @ Matrix((h, Vector((0, 1, 0)), l3))
                pb.rotation_mode = "QUATERNION"; pb.matrix = Matrix.Translation(p) @ R3.to_4x4(); _osvjezi()
                pr = pb.get("_q"); qn = pb.rotation_quaternion.copy()
                if pr is not None and qn.dot(Quaternion(pr)) < 0: qn.negate(); pb.rotation_quaternion = qn
                pb["_q"] = tuple(qn); pb.keyframe_insert("rotation_quaternion", frame=f)
            for c in CON[s]: c.mute = False
    for s in "LR":
        for x in ("nadlaktica_", "podlaktica_"):
            if "_q" in pbs[x + s]: del pbs[x + s]["_q"]
    P = snimi()
    return {s: (round(izv[s][0] * sk, 3), round(min(slobodno(z, z[s][0], z[s][2], z[s][1], izv[s][1]) for z in P) * sk, 3)) for s in "LR"}


__all__ = [n for n in list(globals()) if not n.startswith("__")]   # i _privatne: animacije.py ih koristi

# Animacije likova Pawn3 - KATALOG_ANIMACIJA.md. Sve su naše: Python funkcije na kosturu L3_<B>_RIG.
# Svaka funkcija čita mjere lika (kostur, tijelo) i točke kontakta rekvizita (kontakti.py), pa radi za svakog lika.
#
# Prostor lika: korijen L3_<B> (objekt) + armatura L3_<B>_RIG (dijete korijena, ishodište), lik gleda -y, _L = +x.
# Koordinate niže su u prostoru armature (jedinice svijeta likova) ako nije rečeno drukčije.
#
# Prvi dio (18. 12. 2026): stanje lika, A04 sjedi, A06 drži mobitel objema rukama, gledaj.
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
    tijelo = [o for o in rig.children if o.parent_type == "BONE" and o.parent_bone == "tijelo" and o.type == "MESH"]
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


# ---------------- A04 sjedi ----------------
def sjedni(korijen, sjedalo, mjesto=1, nagib=-4.0, razmak=0.004, noge="auto", kadar=None):
    """A04: lik sjedne na KT_Sjedalo_<mjesto> instance sjedalo, naslonjen na naslon. nagib: trup unatrag (°).
    noge: "auto" (koljeno ne doseže prednji rub -> ispružene naprijed, inače savijene preko ruba),
    "ispruzene", "savijene" ili "na_rubu" (sjedne naprijed bez naslona, koljena preko ruba - npr. za stolom)."""
    _trazi(korijen, tijelo=("stoji", "sjedi"), ime="sjedni")
    _mjere(korijen)
    rig = rig_od(korijen); b = rig.data.bones
    W = KT.kt(sjedalo, "Sjedalo_%d" % mjesto)
    pod_z = sjedalo.matrix_world.translation.z
    loc = W.translation.copy(); loc.z = pod_z
    rot = W.to_3x3().normalized()
    korijen.matrix_world = Matrix.Translation(loc) @ rot.to_4x4()
    _osvjezi()
    visina = W.translation.z - pod_z                                     # sjedalo iznad poda (svijet = prostor lika)

    th = b["tijelo"].head_local
    nova = Vector((th.x, -razmak - korijen["m_straga"], visina - korijen["m_dno"]))
    _kost_na(rig, "tijelo", nova, Matrix.Rotation(math.radians(nagib), 3, "X"))
    _osvjezi()
    rub = KT.kt_svojstvo(sjedalo, "Sjedalo_%d" % mjesto, "rub", 0.29)   # dubina sjedala od naslona
    if noge == "na_rubu":        # sjedne naprijed (bez naslona) tako da koljena dođu preko prednjeg ruba
        kuk = rig.pose.bones["natkoljenica_L"].head
        nova.y += min(0.0, (-rub - 0.01 + b["natkoljenica_L"].length) - kuk.y)
        _kost_na(rig, "tijelo", nova, Matrix.Rotation(math.radians(max(nagib, 3.0)), 3, "X"))
        _osvjezi()
        noge = "savijene"
    ispruzene = None
    for s in ("L", "R"):
        kuk = rig.pose.bones["natkoljenica_" + s].head
        Lt = b["natkoljenica_" + s].length; Ls = b["potkoljenica_" + s].length
        gz = b["IK_stopalo_" + s].head_local.z                           # visina gležnja nad podom
        if ispruzene is None:                                             # isto za obje noge
            ispruzene = (noge == "ispruzene") or (noge == "auto" and kuk.y - 0.85 * Lt > -rub)
        if ispruzene:            # kratke noge: koljeno ne doseže prednji rub -> noge ravno naprijed, prsti gore
            stopalo = Vector((kuk.x * 1.1, kuk.y - 0.97 * (Lt + Ls), kuk.z + 0.015))
            _kost_na(rig, "IK_stopalo_" + s, stopalo, Matrix.Rotation(math.radians(-70), 3, "X"))
        else:                    # koljeno preko ruba: potkoljenica visi, stopala na podu ako ga dosegnu
            stopalo = Vector((kuk.x, min(kuk.y - Lt - 0.01, -rub - 0.02), max(gz, kuk.z - Ls)))
            d = stopalo - kuk; dmax = 0.985 * (Lt + Ls)                     # 19. 12.: kratka noga na visokom sjedalu - stopalo
            if d.length > dmax: stopalo = kuk + d * (dmax / d.length)        # visi (doseg), ne cilja pod koji ne dosegne
            _kost_na(rig, "IK_stopalo_" + s, stopalo)
    _osvjezi()
    _postavi_stanje(korijen, tijelo="sjedi")
    korijen["noge"] = "ispruzene" if ispruzene else "savijene"
    korijen["sjedalo"] = "%s:%d" % (sjedalo.name, mjesto)
    if kadar is not None: kljuc(korijen, kadar)
    return kadar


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


def drzi_mobitel(korijen, povecanje=None, visina=0.45, daljina=0.30, glava=0.55, kadar=None, uredjaj=None):
    """A06: mobitel ispred prsa objema rukama, ekran prema očima; glava se spusti, oči gledaju ekran.
    visina / daljina: udio duljine ruke ispod ramena / ispred trbuha. Vrati objekt mobitela.
    povecanje: None = mobitel u ruci širok kao kuglica šake (stilizirano; probe 18. 12.: 2,0-2,4 x)."""
    _trazi(korijen, L=("prazno", "mobitel"), R=("prazno", "mobitel"), ime="drzi_mobitel")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones
    a = korijen["ruka"]; r_saka = korijen["m_saka"]
    if uredjaj: korijen["uredjaj"] = uredjaj                            # A28: "EK_Tablet_Lezi"
    if povecanje is None: povecanje = round(UREDJAJI.get(_ur(korijen), 2.14) * r_saka / _dim(_ur(korijen))[0], 2)
    _osvjezi()
    rame = {s: pbs["nadlaktica_" + s].head.copy() for s in ("L", "R")}
    sred = (rame["L"] + rame["R"]) / 2
    trbuh_y = pbs["tijelo"].head.y + korijen["m_sprijeda"]
    oci = (pbs["oko_L"].head + pbs["oko_R"].head) / 2

    P = Vector((sred.x, trbuh_y - daljina * a, sred.z - visina * a))
    mob = _mobitel(korijen, povecanje)
    hv = {s: _kt_lokalno(_ur(korijen), "Hvat_" + s) for s in ("L", "R")}
    def poza(P):
        n = (oci - P).normalized()
        R3 = n.to_track_quat("Z", "Y").to_matrix()                       # ekran (+z) prema očima, vrh slike gore-naprijed
        M = Matrix.Translation(P) @ R3.to_4x4() @ Matrix.Scale(povecanje, 4)
        ruke = {}
        for s, smjer in (("L", -1.0), ("R", 1.0)):
            van = (R3 @ Vector((smjer, 0, 0))).normalized()
            ruke[s] = M @ hv[s] + van * r_saka * 0.55
        return M, ruke
    for _ in range(12):                                                   # približi mobitel dok ga ruke ne dosegnu
        M, ruke = poza(P)
        dalje = max((ruke[s] - rame[s]).length for s in ruke)
        if dalje <= 0.96 * a: break
        P = sred + (P - sred) * 0.93
    sudar = _sudari_uredjaja(korijen, r_saka)                            # 19. 12.: uređaj i šake nikad u tijelu ni u ploči stola
    for _ in range(80):
        M, ruke = poza(P); koji = sudar(M, ruke)
        if not koji: break
        if "stol" in koji: P.z += 0.01 * a
        if "tijelo" in koji: P.y -= 0.01 * a; P.z += 0.004 * a
    korijen["sudar_uredjaja"] = ",".join(sorted(sudar(M, ruke))) or "-"
    mob.matrix_basis = M                                                  # korijen = prostor armature
    mob["r_saka"] = r_saka
    for s in ("L", "R"):
        _kost_na(rig, "IK_saka_" + s, ruke[s])
    gledaj(korijen, korijen.matrix_world @ (M @ _kt_lokalno(_ur(korijen), "Ekran")), glava=glava)
    _postavi_stanje(korijen, L="mobitel", R="mobitel")
    if kadar is not None: kljuc(korijen, kadar)
    return mob


# ---------------- gledaj ----------------
def gledaj(korijen, tocka, glava=0.5, najvise=28.0, kadar=None):
    """glava se okrene / nagne prema točki (svijet) za udio glava, oči gledaju točno u nju"""
    rig = rig_od(korijen); pb = rig.pose.bones["glava"]
    pb.rotation_mode = "XYZ"; pb.rotation_euler = (0, 0, 0)
    _osvjezi()
    t = rig.matrix_world.inverted() @ Vector(tocka)
    d = t - pb.head
    nagib = math.degrees(math.atan2(-d.z, max(1e-6, Vector((d.x, d.y)).length)))   # + = pogled dolje (19. 12.: i za cilj sa strane)
    okret = math.degrees(math.atan2(d.x, -d.y))                          # + = prema +x (lijevo lika)
    lim = lambda v: max(-najvise, min(najvise, v))
    pb.rotation_euler = (math.radians(lim(nagib * glava)), math.radians(lim(okret * glava)), 0)   # x = kimanje, y = okret
    _osvjezi()
    lik3_lice.pogled_u(rig, Vector(tocka), kadar)
    return pb.rotation_euler


# ---------------- petlje: A01 disanje, A07 tipkanje ----------------
def _fps():
    r = bpy.context.scene.render
    return r.fps / r.fps_base


def _kadrovi(sek, brzina=1.0):
    """sekunde -> kadrovi prema FPS-u scene (brzina > 1 = brže)"""
    return max(1, round(sek / brzina * _fps()))


def disi(korijen, kadar, trajanje=4.0, brzina=1.0, intenzitet=1.0, amplituda=1.0, treptanje=True, seed=0, njihanje=0.0):
    """A01: disanje preko trenutne poze (sjedeći i stojeći); stojeći i lagano prebacivanje težine.
    Glava se polako malo okreće, oči trepću. Ključevi samo na kostima tijelo i glava. Vrati završni kadar.
    njihanje > 0: vozilo se njiše (A16 u busu i vlaku) - trup se naginje naprijed-natrag i u stranu (dva vala), glava malo
    ispravlja; 1.0 = najviše oko 3°."""
    import random
    rig = rig_od(korijen); pbs = rig.pose.bones
    rnd = random.Random(seed * 1000 + int(korijen.get("broj", 0)))
    t, g = pbs["tijelo"], pbs["glava"]
    for pb in (t, g): pb.rotation_mode = "XYZ"
    tl, tr, gr = t.location.copy(), t.rotation_euler.copy(), g.rotation_euler.copy()
    stoji = stanje(korijen)[0] == "stoji"
    kraj = kadar + _kadrovi(trajanje, 1.0)
    dah = _kadrovi(3.2, brzina)                                           # jedan udah i izdah
    tez = _kadrovi(4.0, brzina)                                           # prebacivanje težine (stojeći)
    faza = rnd.random() * 2 * math.pi                                     # likovi ne dišu u taktu
    korak = max(1, dah // 8) if not njihanje else 3                     # njihanje ima brže valove
    I, A = intenzitet, amplituda
    for f in range(kadar, kraj + 1, korak):
        d = math.sin(2 * math.pi * (f - kadar) / dah + faza)
        t.location = tl + Vector((0, 0.003 * I * A * d, 0))              # lokalno: y = gore
        t.rotation_euler = (tr.x - math.radians(0.7 * I * A * d), tr.y, tr.z)
        if stoji:
            w = math.sin(2 * math.pi * (f - kadar) / tez + faza)
            t.location.x += 0.008 * I * A * w
            t.rotation_euler.z = tr.z + math.radians(1.2 * I * A * w)
        if njihanje:
            x = (f - kadar) / _fps()
            nap = math.sin(2 * math.pi * x / 3.0 * brzina + faza) + 0.4 * math.sin(2 * math.pi * x / 1.3 * brzina)
            bok = math.sin(2 * math.pi * x / 2.2 * brzina + 2 * faza) + 0.3 * math.sin(2 * math.pi * x / 0.9 * brzina + 1.0)
            t.rotation_euler.x += math.radians(2.2 * njihanje * nap)
            t.rotation_euler.z += math.radians(2.0 * njihanje * bok)
        t.keyframe_insert("location", frame=f); t.keyframe_insert("rotation_euler", frame=f)
    f = kadar                                                             # glava: polagani mali okreti
    while f <= kraj:
        g.rotation_euler = (gr.x + math.radians(rnd.uniform(-2, 2) * A), gr.y + math.radians(rnd.uniform(-4, 4) * A), gr.z)
        g.keyframe_insert("rotation_euler", frame=f)
        f += _kadrovi(rnd.uniform(1.2, 2.2), brzina)
    g.rotation_euler = gr; g.keyframe_insert("rotation_euler", frame=kraj)
    if treptanje:
        f = kadar + _kadrovi(rnd.uniform(0.3, 1.5))
        while f + 6 <= kraj:
            lik3_lice.trepni(rig, f)
            f += _kadrovi(rnd.uniform(2.5, 5.0))
    t.location, t.rotation_euler = tl, tr
    return kraj


def tipkaj(korijen, kadar, trajanje=2.0, drzi="2", brzina=1.0, intenzitet=1.0, amplituda=1.0, seed=0):
    """A07: tipkanje po mobitelu iz A06. drzi="2": obje šake drže i naizmjence "palcem" kucnu prema ekranu;
    drzi="L"/"R": ta ruka drži, druga dođe nad ekran i kucka po njemu, na kraju se vrati. Vrati završni kadar."""
    import random
    _trazi(korijen, L="mobitel", R="mobitel", ime="tipkaj")
    bpy.context.scene.frame_set(kadar)                                    # poza i mobitel na početnom kadru (19. 12.: šake ostale ispružene)
    rig = rig_od(korijen); pbs = rig.pose.bones
    rnd = random.Random(seed * 1000 + int(korijen.get("broj", 0)) + 7)
    mob = _mob_obj(korijen)
    M = mob.matrix_basis.copy(); R3 = M.to_3x3().normalized(); sk = mob.scale.x
    n = R3 @ Vector((0, 0, 1)); ox = R3 @ Vector((1, 0, 0)); oy = R3 @ Vector((0, 1, 0))
    E = M @ _kt_lokalno(_ur(korijen), "Ekran")
    r = mob.get("r_saka", 0.05)
    w_, h_ = _dim(_ur(korijen)); sw = (w_ - 0.006 * KT.MJ) * sk / 2; sh = (h_ - 0.012 * KT.MJ) * sk / 2   # pola ekrana
    baza = {s: pbs["IK_saka_" + s].head.copy() for s in ("L", "R")}
    kraj = kadar + _kadrovi(trajanje, 1.0)
    I, A = intenzitet, amplituda

    def stavi(s, p, f):
        _kost_na(rig, "IK_saka_" + s, p)
        pbs["IK_saka_" + s].keyframe_insert("location", frame=f)

    for s in ("L", "R"): stavi(s, baza[s], kadar)
    lik3_lice.usta(rig, "mala", 0.6 * I, kadar=kadar)
    if drzi == "2":
        h = _kadrovi(0.13, brzina); f = kadar + h; s = "R"
        while f + 2 * h <= kraj:
            prema = (E - baza[s]); prema.z = 0
            stavi(s, baza[s] + (prema.normalized() * 0.35 * r + n * 0.12 * r) * A, f + h)
            stavi(s, baza[s], f + 2 * h)
            f += 2 * h + _kadrovi(rnd.uniform(0.0, 0.12), brzina); s = "L" if s == "R" else "R"
    else:
        s = "R" if drzi == "L" else "L"                                   # slobodna ruka
        dolazak = _kadrovi(0.35, brzina)
        iznad = lambda p: p + n * (r + 0.02 * A)
        tocka = lambda: E + ox * rnd.uniform(-0.55, 0.55) * sw + oy * rnd.uniform(-0.5, 0.65) * sh
        p = tocka(); stavi(s, iznad(p), kadar + dolazak)
        f = kadar + dolazak; h = _kadrovi(0.11, brzina)
        while f + 3 * h + dolazak <= kraj:
            stavi(s, p + n * r * 0.9, f + h)                              # kucne: kuglica dotakne ekran
            stavi(s, iznad(p), f + 2 * h)
            p = tocka() if rnd.random() < 0.7 else p
            f += 2 * h + _kadrovi(rnd.uniform(0.05, 0.3), brzina)
            stavi(s, iznad(p), f)
        stavi(s, baza[s], kraj)
    for s in ("L", "R"): stavi(s, baza[s], kraj) if drzi == "2" else None
    lik3_lice.usta(rig, "mala", 0.6 * I, kadar=kraj - 1)
    lik3_lice.usta(rig, "osmijeh", 1.0, kadar=kraj)
    return kraj


# ---------------- A17 tipka na računalu ----------------
def za_racunalo(korijen, racunalo, stolica, doseg=0.8, rub_stola=0.275, kadar=None):
    """A17 poza: stolicu (instancu) pomakne pred tipkovnicu i okrene prema ekranu, lik sjedne naprijed (koljena preko
    ruba), šake na tipkovnici, pogled na ekran. Stolica ide toliko blizu da su šake na udio 'doseg' duljine ruke
    od ramena, a sjedalo smije pod stol dok trbuh lika ne dođe do ruba stola (rub_stola: od tipkovnice do ruba, m).
    Vrati izmjereni doseg (udio ruke)."""
    _trazi(korijen, tijelo=("stoji", "sjedi"), L="prazno", R="prazno", ime="za_racunalo")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones
    a = korijen["ruka"]; r = korijen["m_saka"]
    _osvjezi()
    T = KT.kt(racunalo, "Tipke").translation.copy(); E = KT.kt(racunalo, "Ekran").translation.copy()
    rz = racunalo.matrix_world.to_euler().z
    nazad = Matrix.Rotation(rz, 3, "Z") @ Vector((0, -1, 0))             # od tipkovnice prema sjedećem
    bok = Matrix.Rotation(rz, 3, "Z") @ Vector((1, 0, 0))
    rub = (rub_stola + 0.015) * KT.MJ                                     # trbuh ostaje iza ruba stola
    d_min = 0.0
    d = 0.75 * KT.MJ; z0 = stolica.location.z
    for _ in range(6):
        stolica.location = (T.x + nazad.x * d, T.y + nazad.y * d, z0); stolica.rotation_euler = (0, 0, rz + math.pi)
        _osvjezi()
        sjedni(korijen, stolica, 1, noge="na_rubu")
        _osvjezi()
        Mw = korijen.matrix_world
        rame = Mw @ ((pbs["nadlaktica_L"].head + pbs["nadlaktica_R"].head) / 2)
        cilj = T + Vector((0, 0, r))
        dz = rame.z - cilj.z
        treba = math.sqrt(max(0.0, (doseg * a) ** 2 - dz * dz))          # vodoravno od ramena do tipkovnice
        ima = (rame - cilj).dot(nazad)
        trbuh = Mw @ (pbs["tijelo"].head + Vector((0, korijen["m_sprijeda"], 0)))
        d_min = d + (rub - (trbuh - T).dot(nazad))                     # najbliže: trbuh točno iza ruba
        nov = max(d_min, d + (treba - ima))
        if abs(nov - d) < 0.002: break
        d = nov
    # kratke ruke: računalo (tipkovnica s ekranom) se primakne rubu stola, najviše do 5 cm od ruba
    pomak = min(max(0.0, ima - treba), max(0.0, rub_stola - 0.05) * KT.MJ)
    if pomak > 0:
        racunalo.location += nazad * pomak
        _osvjezi()
        T = KT.kt(racunalo, "Tipke").translation.copy(); E = KT.kt(racunalo, "Ekran").translation.copy()
    korijen["racunalo_pomak"] = round(pomak / KT.MJ, 3); korijen["rame_iznad_tipki"] = round(dz / KT.MJ, 3)
    inv = korijen.matrix_world.inverted()
    for s, sx in (("L", -1), ("R", 1)):                                   # lijeva šaka lijevo na tipkovnici
        p = T + bok * (sx * 0.11 * KT.MJ) + Vector((0, 0, r + 0.004))
        _kost_na(rig, "IK_saka_" + s, inv @ p)
    _osvjezi()
    gledaj(korijen, E, glava=0.45)
    korijen["racunalo"] = racunalo.name
    if kadar is not None: kljuc(korijen, kadar)
    rame = {s: korijen.matrix_world @ pbs["nadlaktica_" + s].head for s in ("L", "R")}
    return round(max((korijen.matrix_world @ pbs["IK_saka_" + s].head - rame[s]).length for s in rame) / a, 2)


def tipkaj_racunalo(korijen, kadar, trajanje=2.0, brzina=1.0, intenzitet=1.0, amplituda=1.0, seed=0):
    """A17 petlja: šake naizmjence kucaju po tipkovnici (mali skokovi gore-dolje i malo u stranu), povremeno kratka
    stanka. Ključevi samo na IK šaka i ustima. Vrati završni kadar."""
    import random
    _trazi(korijen, tijelo="sjedi", ime="tipkaj_racunalo")
    if "racunalo" not in korijen: raise GreskaStanja("tipkaj_racunalo: lik nije za računalom (za_racunalo)")
    rig = rig_od(korijen); pbs = rig.pose.bones
    rnd = random.Random(seed * 1000 + int(korijen.get("broj", 0)) + 17)
    r = korijen["m_saka"]; A = amplituda
    rac = bpy.data.objects[korijen["racunalo"]]
    inv3 = korijen.matrix_world.to_3x3().inverted()
    bok = inv3 @ (rac.matrix_world.to_3x3().normalized() @ Vector((1, 0, 0)))
    gore = inv3 @ Vector((0, 0, 1))
    baza = {s: pbs["IK_saka_" + s].head.copy() for s in ("L", "R")}
    kraj = kadar + _kadrovi(trajanje, 1.0)

    def stavi(s, p, f):
        _kost_na(rig, "IK_saka_" + s, p); pbs["IK_saka_" + s].keyframe_insert("location", frame=f)

    for s in ("L", "R"): stavi(s, baza[s], kadar)
    lik3_lice.usta(rig, "ravna", 0.5 * intenzitet, kadar=kadar)
    h = _kadrovi(0.09, brzina); f = kadar + 1; s = "L"
    pom = {"L": Vector(), "R": Vector()}
    while f + 2 * h < kraj - 2:
        pom[s] = bok * rnd.uniform(-0.035, 0.035) * KT.MJ * A
        stavi(s, baza[s] + pom[s] + gore * 0.55 * r * A, f + h)            # digne se
        stavi(s, baza[s] + pom[s], f + 2 * h)                             # kucne
        f += h + _kadrovi(rnd.uniform(0.02, 0.1), brzina)
        if rnd.random() < 0.12: f += _kadrovi(rnd.uniform(0.3, 0.6), brzina)   # stanka (čita)
        s = "R" if s == "L" else "L"
    for s in ("L", "R"): stavi(s, baza[s], kraj)
    lik3_lice.usta(rig, "ravna", 0.5 * intenzitet, kadar=kraj - 1)
    lik3_lice.usta(rig, "osmijeh", 1.0, kadar=kraj)
    return kraj


# ---------------- A16 drži se za rukohvat (okomiti stup) ----------------
def drzi_stup(korijen, stup, ruka="R", smjer=0.0, visina=0.55, kadar=None):
    """A16 poza: lik stoji uz okomiti stup (KT_Stup) i drži ga rukom 'ruka' iznad ramena. smjer: kut (rad) u svijetu
    kamo lik gleda (0 = -y, pi/2 = +x). visina: šaka iznad ramena, udio duljine ruke. Druga ruka ostaje kakva jest.
    U vožnji: disi(..., njihanje=1.0)."""
    _trazi(korijen, tijelo="stoji", ime="drzi_stup", **{ruka: "prazno"})
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones
    a = korijen["ruka"]; r = korijen["m_saka"]
    W = KT.kt(stup, "Stup"); polumjer = KT.kt_svojstvo(stup, "Stup", "rub", 0.02 * KT.MJ)
    sx = 1 if ruka == "L" else -1
    rame = b["nadlaktica_" + ruka].head_local.copy()                      # u mirovanju (stoji)
    saka = rame + Vector((sx * 0.22 * a, -0.25 * a, visina * a))         # malo van, naprijed i gore
    van = Vector((saka.x - rame.x, saka.y - rame.y, 0)).normalized()
    os_ = saka + van * (polumjer + 0.45 * r)                              # os stupa iza kuglice šake
    rot = Matrix.Rotation(smjer, 3, "Z")
    loc = W.translation - rot @ Vector((os_.x, os_.y, 0)); loc.z = W.translation.z
    korijen.matrix_world = Matrix.Translation(loc) @ rot.to_4x4()
    _osvjezi()
    _kost_na(rig, "IK_saka_" + ruka, saka)
    _osvjezi()
    _postavi_stanje(korijen, **{ruka: "rukohvat"})
    korijen["stup"] = stup.name
    if kadar is not None: kljuc(korijen, kadar)
    return round((saka - rame).length / a, 2)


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


def _sjedanje(korijen, sjedalo, mjesto, noge):
    """poze za sjedanje: stoji, čučne (trup naprijed, kukovi natrag), sjedne na rub (stopala još na podu), sjedi"""
    rig = rig_od(korijen); pbs = rig.pose.bones
    _postavi_stanje(korijen, tijelo="stoji"); stani_pred(korijen, sjedalo, mjesto)   # poze se uvijek računaju iznova
    stoji = _snimak(rig); h0 = pbs["tijelo"].head.copy()
    sjedni(korijen, sjedalo, mjesto, noge=noge); _ruke_uz_tijelo(korijen)
    sjedi = _snimak(rig); h1 = pbs["tijelo"].head.copy()
    nagib1 = math.degrees(pbs["tijelo"].rotation_euler.x)                # nagib trupa u sjedenju (lokalno ~ x)
    _postavi(rig, stoji)
    cucanj = h0 + Vector((0, 0.45 * (h1.y - h0.y), 0.5 * (h1.z - h0.z)))
    _tijelo_na(korijen, cucanj, 24.0); _ruke_uz_tijelo(korijen, naprijed=0.3)
    cucne = _snimak(rig)
    _tijelo_na(korijen, h1 + Vector((0, -0.01, 0.01)), 10.0); _ruke_uz_tijelo(korijen, naprijed=0.12)
    na_rubu = _snimak(rig)
    _postavi(rig, sjedi)
    return stoji, cucne, na_rubu, sjedi


def sjeda(korijen, sjedalo, mjesto=1, kadar=1, trajanje=1.2, brzina=1.0, noge="auto"):
    """A05a: lik stoji pred sjedalom (stani_pred), čučne s trupom naprijed i rukama naprijed, sjedne na rub,
    pa se nasloni i namjesti noge (A04). Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", L=("prazno",), R=("prazno",), ime="sjeda")
    rig = rig_od(korijen)
    k1 = kadar + _kadrovi(trajanje, brzina)
    stoji, cucne, na_rubu, sjedi = _sjedanje(korijen, sjedalo, mjesto, noge)
    na_rubu_noge = dict(na_rubu); na_rubu_noge.update({k: stoji[k] for k in ("IK_stopalo_L", "IK_stopalo_R")})
    cucne_noge = dict(cucne); cucne_noge.update({k: stoji[k] for k in ("IK_stopalo_L", "IK_stopalo_R")})
    _ocisti(rig, KOSTI_TIJELA, kadar, k1)
    f = lambda t: round(kadar + t * (k1 - kadar))
    for t, p in ((0.0, stoji), (0.4, cucne_noge), (0.72, na_rubu_noge), (1.0, sjedi)):
        _postavi(rig, p, f(t))
    bpy.context.scene.frame_set(f(0.72)); pr = provjera(korijen)           # visoko sjedalo (19. 12., V-05: mali lik na stolici kafića)
    if max(pr["stopalo_L"], pr["stopalo_R"]) > 1.5:                       # -> na rubu noge već vise
        visi = dict(na_rubu); visi.update({k: sjedi[k] for k in ("IK_stopalo_L", "IK_stopalo_R")}); _postavi(rig, visi, f(0.72))
        tb = rig.pose.bones["tijelo"]                                       # čučanj pred sjedalom: trup niže dok stopala dohvate pod
        for _ in range(3):
            bpy.context.scene.frame_set(f(0.4)); pr = provjera(korijen); nema = max(pr["stopalo_L"], pr["stopalo_R"])
            if nema <= 0.8: break
            M = tb.matrix.copy(); M.translation.z -= nema / 100 + 0.004; tb.matrix = M
            tb.keyframe_insert("location", frame=f(0.4)); tb.keyframe_insert("rotation_euler", frame=f(0.4))
    _postavi_stanje(korijen, tijelo="sjedi")
    return k1


def ustaje(korijen, kadar, trajanje=1.2, brzina=1.0, odgurni=0.0):
    """A05b: obrnuto od A05a - stopala se privuku, trup naprijed, digne se i uspravi pred sjedalom. Vrati završni kadar.
    odgurni (m, svijet; 19. 12., V-04): sjedalo (stolica na kotačićima) klizne toliko unatrag od lika dok se lik diže
    i još malo dokliže nakon ustajanja. Sjedalo mora biti samostalan objekt (instanca), ne dio scene."""
    _trazi(korijen, tijelo="sjedi", L=("prazno",), R=("prazno",), ime="ustaje")
    rig = rig_od(korijen)
    ime, mjesto = korijen["sjedalo"].rsplit(":", 1); sjedalo = bpy.data.objects[ime]
    k1 = kadar + _kadrovi(trajanje, brzina)
    bpy.context.scene.frame_set(kadar)
    stoji, cucne, na_rubu, sjedi = _sjedanje(korijen, sjedalo, int(mjesto), korijen.get("noge", "auto"))
    na_rubu_noge = dict(na_rubu); na_rubu_noge.update({k: stoji[k] for k in ("IK_stopalo_L", "IK_stopalo_R")})
    _ocisti(rig, KOSTI_TIJELA, kadar, k1)
    f = lambda t: round(kadar + t * (k1 - kadar))
    for t, p in ((0.0, sjedi), (0.3, na_rubu_noge), (0.62, cucne), (1.0, stoji)):
        _postavi(rig, p, f(t))
    bpy.context.scene.frame_set(f(0.3)); pr = provjera(korijen)            # visoko sjedalo (uredska stolica): stopala ne dosežu pod
    if max(pr["stopalo_L"], pr["stopalo_R"]) > 1.5:                       # -> na rubu noge još vise, pod dohvate tek u čučnju
        visi = dict(na_rubu); visi.update({k: sjedi[k] for k in ("IK_stopalo_L", "IK_stopalo_R")}); _postavi(rig, visi, f(0.3))
        tb = rig.pose.bones["tijelo"]                                       # čučanj: trup se spusti s ruba dok stopala ne dohvate pod
        for _ in range(3):
            bpy.context.scene.frame_set(f(0.62)); pr = provjera(korijen); nema = max(pr["stopalo_L"], pr["stopalo_R"])
            if nema <= 0.8: break
            M = tb.matrix.copy(); M.translation.z -= nema / 100 + 0.004; tb.matrix = M
            tb.keyframe_insert("location", frame=f(0.62)); tb.keyframe_insert("rotation_euler", frame=f(0.62))
    if odgurni:
        natrag = (korijen.matrix_world.to_3x3() @ Vector((0, 1, 0))); natrag.z = 0; natrag.normalize()   # lik gleda -y
        p0 = sjedalo.location.copy()
        for t, d in ((0.0, 0.0), (0.28, 0.0), (0.7, 0.82), (1.0, 0.97)):
            sjedalo.location = p0 + natrag * odgurni * d; sjedalo.keyframe_insert("location", frame=f(t))
        sjedalo.location = p0 + natrag * odgurni; sjedalo.keyframe_insert("location", frame=k1 + _kadrovi(0.35))
    _postavi_stanje(korijen, tijelo="stoji")
    return k1


def _dzep(korijen, ruka):
    """džep: uz kuk na strani ruke, malo naprijed (prostor kostura, trenutna poza)"""
    rig = rig_od(korijen); pbs = rig.pose.bones; r = korijen["m_saka"]
    sx = 1 if ruka == "L" else -1
    return pbs["natkoljenica_" + ruka].head + Vector((sx * 1.1 * r, -0.6 * r, 0.25 * r))


def _kljuc_mobitel(mob, M, sk, f):
    mob.matrix_basis = M @ Matrix.Scale(max(sk, 1e-4) / max(M.to_scale().x, 1e-6), 4)
    mob.keyframe_insert("location", frame=f); mob.keyframe_insert("rotation_euler", frame=f); mob.keyframe_insert("scale", frame=f)


def vadi_mobitel(korijen, kadar, trajanje=0.8, brzina=1.0, ruka="R"):
    """A08a: ruka ode do džepa, izvuče mobitel (mobitel izraste iz šake), obje ruke ga dignu u A06, glava se spusti.
    Vrati završni kadar."""
    _trazi(korijen, L="prazno", R="prazno", ime="vadi_mobitel")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    scn.frame_set(kadar)
    ruke0 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava")); dzep = _dzep(korijen, ruka)
    mob = drzi_mobitel(korijen)                                            # krajnja poza (A06)
    ruke1 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava")); M1 = mob.matrix_basis.copy(); sk = mob.scale.x
    ekran = korijen.matrix_world @ (M1 @ _kt_lokalno(_ur(korijen), "Ekran"))
    _ocisti(rig, ("IK_saka_L", "IK_saka_R", "glava"), kadar, k1); _ocisti(mob, None, kadar - 1, k1)
    _postavi(rig, ruke0, f(0.0)); lik3_lice.pogled(rig, 0, 0, kadar=f(0.0))
    druga = "L" if ruka == "R" else "R"
    p = dict(ruke0); _kost_na(rig, "IK_saka_" + ruka, dzep); p["IK_saka_" + ruka] = _snimak(rig, ("IK_saka_" + ruka,))["IK_saka_" + ruka]
    _postavi(rig, p, f(0.3))
    M_dzep = Matrix.Translation(dzep) @ M1.to_3x3().normalized().to_4x4()
    _kljuc_mobitel(mob, M_dzep, 0.0, f(0.0)); _kljuc_mobitel(mob, M_dzep, 0.0, f(0.3))
    _kljuc_mobitel(mob, M_dzep, sk, f(0.45))
    _postavi(rig, {k: ruke0[k] if k == "glava" else p[k] for k in p}, f(0.45))
    _postavi(rig, ruke1, f(1.0)); _kljuc_mobitel(mob, M1, sk, f(1.0))
    lik3_lice.pogled_u(rig, ekran, kadar=f(0.8)); lik3_lice.pogled_u(rig, ekran, kadar=f(1.0))
    return k1


def spremi_mobitel(korijen, kadar, trajanje=0.8, brzina=1.0, ruka="R"):
    """A08b: obrnuto od A08a - mobitel se spusti u ruku 'ruka', ode u džep (nestane), ruke uz tijelo, glava gore."""
    _trazi(korijen, L="mobitel", R="mobitel", ime="spremi_mobitel")
    rig = rig_od(korijen); scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    mob = _mob_obj(korijen)
    scn.frame_set(kadar)
    ruke0 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava")); M0 = mob.matrix_basis.copy(); sk = mob.scale.x
    dzep = _dzep(korijen, ruka)
    _ruke_uz_tijelo(korijen)
    g = rig.pose.bones["glava"]; g.rotation_euler = (0, 0, 0)
    ruke1 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava"))
    _ocisti(rig, ("IK_saka_L", "IK_saka_R", "glava"), kadar, k1); _ocisti(mob, None, kadar, k1 + 2)
    _postavi(rig, ruke0, f(0.0)); _kljuc_mobitel(mob, M0, sk, f(0.0))
    p = dict(ruke1); _kost_na(rig, "IK_saka_" + ruka, dzep); p["IK_saka_" + ruka] = _snimak(rig, ("IK_saka_" + ruka,))["IK_saka_" + ruka]
    _postavi(rig, p, f(0.6))
    M_dzep = Matrix.Translation(dzep) @ M0.to_3x3().normalized().to_4x4()
    _kljuc_mobitel(mob, M_dzep, sk, f(0.6)); _kljuc_mobitel(mob, M_dzep, 0.0, f(0.75))
    _postavi(rig, ruke1, f(1.0)); _kljuc_mobitel(mob, M_dzep, 0.0, f(1.0))
    lik3_lice.pogled(rig, 0, 0, kadar=f(0.7))
    _postavi_stanje(korijen, L="prazno", R="prazno")
    return k1


# ---------------- A19 pogleda okolo (kroz prozor) ----------------
# tri pokreta očima i glavom: (trajanje s, [(udio, oči x, oči y, glava okret °, glava kim °)], trepne na početku)
# oči x / okret su za stranu +1 (lik gleda u svoju lijevu stranu); za desnu se predznak okreće
POGLEDI = {
    "prozor": (1.8, [(0.14, 0.9, 0.1, 0, 0), (0.25, 0.9, 0.1, 32, -4), (0.78, 0.8, 0.05, 30, -3), (0.9, 0.0, 0.0, 30, -3)], True),   # okrene se i zagleda
    "brzi":   (1.0, [(0.12, 1.0, 0.2, 0, 0), (0.3, 1.0, 0.2, 20, -3), (0.68, 0.0, 0.0, 18, -2)], False),                              # kratki pogled ustranu
    "prati":  (2.2, [(0.07, 0.9, 0.0, 0, 0), (0.2, 0.9, 0.0, 38, -2), (0.7, 0.35, 0.0, 10, 0), (0.85, 0.0, 0.0, 6, 0)], False),     # prati nešto što prolazi
}


def pogledaj_okolo(korijen, kadar, trajanje=8.0, brzina=1.0, amplituda=1.0, razmak=(1.2, 3.0), strana=None, vrste=None, seed=0):
    """A19: lik povremeno pogleda kroz prozor / ustranu - nasumično jedan od tri pokreta (POGLEDI) očima i glavom,
    nasumično lijevo ili desno (strana +1 / -1 / None = nasumično), s razmakom 'razmak' sekundi između pogleda.
    Ide preko drugih animacija (npr. disi): ključeve glave unutar pogleda zamijeni, na kraju se vrati. Vrati popis pogleda."""
    import random
    rig = rig_od(korijen); g = rig.pose.bones["glava"]; g.rotation_mode = "XYZ"
    scn = bpy.context.scene
    rnd = random.Random(seed * 1000 + int(korijen.get("broj", 0)) + 31)
    kraj = kadar + _kadrovi(trajanje, 1.0)
    f = kadar + _kadrovi(rnd.uniform(0.4, 1.5))
    bilo = []
    while True:
        izbor = [v for v in (vrste or list(POGLEDI)) if not bilo or v != bilo[-1][1]] or list(vrste or POGLEDI)
        ime = rnd.choice(izbor); dur, tocke, trepne = POGLEDI[ime]          # isti pokret nikad dvaput zaredom
        n = _kadrovi(dur, brzina)
        if f + n > kraj: break
        s = strana or rnd.choice((1, -1))
        scn.frame_set(f); r0 = g.rotation_euler.copy()
        scn.frame_set(f + n); r1 = g.rotation_euler.copy()
        _ocisti(rig, ("glava",), f, f + n)
        g.rotation_euler = r0; g.keyframe_insert("rotation_euler", frame=f)
        lik3_lice.pogled(rig, 0, 0, kadar=f)
        if trepne: lik3_lice.trepni(rig, f + 1)
        for u, ox, oy, ok, kim in tocke:
            k = f + max(1, round(u * n))
            lik3_lice.pogled(rig, s * ox, oy, kadar=k)
            if ok or kim:
                g.rotation_euler = (r0.x + math.radians(kim * amplituda), r0.y + math.radians(s * ok * amplituda), r0.z)
                g.keyframe_insert("rotation_euler", frame=k)
        g.rotation_euler = r1; g.keyframe_insert("rotation_euler", frame=f + n)
        lik3_lice.pogled(rig, 0, 0, kadar=f + n)
        bilo.append((f, ime, "lijevo" if s > 0 else "desno"))
        f += n + _kadrovi(rnd.uniform(*razmak))
    scn.frame_set(kadar)
    return bilo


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


def razmisli(korijen, kadar, trajanje=2.0, brzina=1.0, ruka="R"):
    """A11: lik zastane i razmisli - slobodna ruka (ruka) ide pod bradu, druga drži mobitel; glava nagnuta,
    pogled gore u stranu, izraz 'razmislja'. Na kraju natrag na mobitel."""
    R = _Reakcija(korijen, kadar, trajanje, brzina, "razmisli")
    g = R.pbs["glava"]
    brada_lok = Vector((0.0, 0.32, 0.0)) * g.bone.length + Vector((0, 0, 0.42 * g.bone.length + R.r * 0.95))
    brada = g.matrix @ brada_lok                                          # kost glava: lokalno y = gore, z = naprijed
    smjer = 1 if ruka == "L" else -1
    R.saka(ruka, brada + Vector((smjer * 0.2 * R.r, 0, -0.3 * R.r)), 0.25)
    R.saka(ruka, brada + Vector((smjer * 0.2 * R.r, 0, -0.3 * R.r)), 0.8)
    R.glava(0.25, kim=-12, nagni=8 * smjer); R.glava(0.8, kim=-14, nagni=9 * smjer)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.2), "razmislja"); _lice(R.rig, R.f(0.8), "razmislja")
    _lice_osnovno(R.rig, R.f(1.0))
    lik3_lice.pogled_u(R.rig, R.ekran_svijet(), kadar=R.f(0.0))
    lik3_lice.pogled(R.rig, -RAZMISLJA["pogled"][0] * smjer, RAZMISLJA["pogled"][1], kadar=R.f(0.25))
    lik3_lice.pogled(R.rig, -RAZMISLJA["pogled"][0] * smjer * 0.8, RAZMISLJA["pogled"][1], kadar=R.f(0.8))
    lik3_lice.pogled_u(R.rig, R.ekran_svijet(), kadar=R.f(1.0))
    return R.zavrsi()


def veselje(korijen, kadar, trajanje=1.1, brzina=1.0, ruka="R", intenzitet=1.0):
    """A12: točan odgovor - slobodna ruka stisnuta skoči gore dvaput ("jes!"), trup poskoči, izraz veseo."""
    R = _Reakcija(korijen, kadar, trajanje, brzina, "veselje")
    s = 1 if ruka == "L" else -1; a = R.a
    gore = R.rame[ruka] + Vector((s * 0.28 * a, -0.08 * a, 0.9 * a * intenzitet))     # iznad glave, u granici dosega
    R.saka(ruka, gore, 0.22); R.saka(ruka, gore - Vector((0, 0, 0.16 * a)), 0.38); R.saka(ruka, gore, 0.52)
    R.saka(ruka, gore - Vector((0, 0, 0.05 * a)), 0.7)
    R.tijelo(0.22, gore=0.012 * intenzitet, naprijed_kut=-3); R.tijelo(0.38, gore=0.0); R.tijelo(0.52, gore=0.01, naprijed_kut=-3)
    R.glava(0.22, kim=-8); R.glava(0.6, kim=-6)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.12), "smijeh"); _lice(R.rig, R.f(0.75), "veseo")
    _lice_osnovno(R.rig, R.f(1.0))
    return R.zavrsi()


def razocaranje(korijen, kadar, trajanje=1.5, brzina=1.0, intenzitet=1.0):
    """A13: pogrešan odgovor - ramena i mobitel padnu, glava odmahne dva puta, izraz tužan."""
    mob = stanje(korijen)[1] == "mobitel" or stanje(korijen)[2] == "mobitel"   # 19. 12. (EP01): i praznih ruku
    R = _Reakcija(korijen, kadar, trajanje, brzina, "razocaranje", mobitel=mob)
    a = R.a; dolje = Vector((0, 0.05 * a, -0.22 * a * intenzitet)) if mob else Vector((0, -0.07 * a, -0.05 * a * intenzitet))   # prazne ruke vise uz tijelo: malo naprijed s trupom
    for s in ("L", "R"):
        R.saka(s, R.s0[s] + dolje, 0.3); R.saka(s, R.s0[s] + dolje, 0.8)
    if mob: R.mobitel(0.3, dolje); R.mobitel(0.8, dolje)
    R.tijelo(0.3, gore=-0.012, naprijed_kut=7); R.tijelo(0.8, gore=-0.012, naprijed_kut=7)
    for t, ok in ((0.3, 0), (0.42, 14), (0.54, -14), (0.66, 12), (0.78, -8), (0.88, 0)):
        R.glava(t, kim=10, okret=ok * intenzitet)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.2), "tuzan"); _lice(R.rig, R.f(0.85), "tuzan")
    _lice_osnovno(R.rig, R.f(1.0))
    return R.zavrsi()


def pobjeda(korijen, kadar, trajanje=1.6, brzina=1.0, ruka_mobitel="R", intenzitet=1.0):
    """A14: pobjeda - obje ruke gore (mobitel ostaje u ruci ruka_mobitel i ide gore s njom), trup poskakuje, smijeh."""
    R = _Reakcija(korijen, kadar, trajanje, brzina, "pobjeda")
    a = R.a; gore = {}
    for s, sx in (("L", 1), ("R", -1)):
        gore[s] = R.rame[s] + Vector((sx * 0.25 * a, -0.12 * a, 0.78 * a * intenzitet))
    pom = gore[ruka_mobitel] - R.s0[ruka_mobitel]                       # mobitel ide s rukom
    for t, dz in ((0.2, 0.0), (0.35, -0.06), (0.5, 0.0), (0.65, -0.06), (0.8, 0.0)):
        d = Vector((0, 0, dz * a))
        for s in ("L", "R"): R.saka(s, gore[s] + d, t)
        R.mobitel(t, pom + d)
        R.tijelo(t, gore=0.012 if dz == 0 else 0.0, naprijed_kut=-5)
    R.glava(0.2, kim=-14); R.glava(0.8, kim=-12)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.12), "smijeh"); _lice(R.rig, R.f(0.85), "smijeh")
    _lice_osnovno(R.rig, R.f(1.0))
    lik3_lice.pogled(R.rig, 0, 0.3, kadar=R.f(0.2)); lik3_lice.pogled(R.rig, 0, 0.3, kadar=R.f(0.85))
    lik3_lice.pogled_u(R.rig, R.ekran_svijet(), kadar=R.f(1.0))
    return R.zavrsi()


# ---------------- A18 maše, A03 čeka (stoji, prazne ruke) ----------------
def mase(korijen, kadar, trajanje=1.2, brzina=1.0, ruka="R", intenzitet=1.0, broj=3, mah=1.0):
    """A18: pozdrav - slobodna ruka se digne uz glavu i tri puta mahne lijevo-desno, glava se malo nagne, izraz veseo.
    Ruka mora biti prazna (drugom može držati mobitel ili rukohvat).
    broj (19. 12., V-23): koliko puta mahne (1 = jedan mali mah); mah: širina mahanja (1 = kao dosad)."""
    _trazi(korijen, ime="mase", **{ruka: "prazno"})
    R = _Reakcija(korijen, kadar, trajanje, brzina, "mase", mobitel=False)
    s = 1 if ruka == "L" else -1; a = R.a
    gore = R.rame[ruka] + Vector((s * 0.32 * a, -0.18 * a, 0.72 * a * intenzitet))     # uz glavu, malo naprijed
    van = Vector((s * 0.13 * a, 0, -0.03 * a)) * mah
    R.saka(ruka, gore, 0.22)
    n = 2 * max(1, int(broj)) - 1
    tt = (0.33, 0.44, 0.55, 0.66, 0.76) if n == 5 else ((0.5,) if n == 1 else tuple(0.33 + i * 0.43 / (n - 1) for i in range(n)))
    for i, t in enumerate(tt):
        R.saka(ruka, gore + (van if i % 2 == 0 else -van * 0.7), t)
    R.saka(ruka, gore, 0.84)
    R.tijelo(0.22, naprijed_kut=-2); R.tijelo(0.84, naprijed_kut=-2)
    R.glava(0.22, kim=-4, nagni=s * 6); R.glava(0.84, kim=-4, nagni=s * 6)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.15), "veseo"); _lice(R.rig, R.f(0.85), "veseo")
    _lice_osnovno(R.rig, R.f(1.0))
    return R.zavrsi()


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


def ceka(korijen, kadar, trajanje=3.0, brzina=1.0, ruka="L", ulica=None):
    """A03: lik čeka (stajalište, aerodrom) - digne zapešće ispred prsa i pogleda ga ("sat", stilizirano bez sata),
    spusti ruku, uzdahne (ramena gore-dolje) i pogleda niz ulicu (ulica = točka u svijetu ili None = 40° u stranu
    slobodne ruke). Izraz neutralan -> pospan. Ruka mora biti prazna."""
    _trazi(korijen, ime="ceka", **{ruka: "prazno"})
    R = _Reakcija(korijen, kadar, trajanje, brzina, "ceka", mobitel=False)
    s = 1 if ruka == "L" else -1; a = R.a
    sred = (R.rame["L"] + R.rame["R"]) / 2
    zap = Vector((sred.x + s * 0.08 * a, sred.y - 0.6 * a, sred.z - 0.12 * a))          # zapešće ispred prsa, visoko
    R.saka(ruka, zap, 0.18); R.saka(ruka, zap + Vector((0, 0, 0.02 * a)), 0.36)
    for _ in range(12):                                                  # lakat ne smije u trup (19. 12.: šira ramena novih likova)
        if max(_prodor_ruke(korijen, ruka, R.f(t)) for t in (0.1, 0.18, 0.27, 0.36, 0.4, 0.44, 0.48)) <= LAKAT_PRODOR: break
        zap += Vector((s * 0.03 * a, -0.02 * a, 0))
        R.saka(ruka, zap, 0.18); R.saka(ruka, zap + Vector((0, 0, 0.02 * a)), 0.36)
    R.saka(ruka, R.s0[ruka], 0.5)
    R.glava(0.18, kim=26, okret=s * 6); R.glava(0.36, kim=26, okret=s * 6)
    oci = R.rig.matrix_world @ zap                                       # oči na zapešće
    lik3_lice.pogled_u(R.rig, oci, kadar=R.f(0.2)); lik3_lice.pogled_u(R.rig, oci, kadar=R.f(0.36))
    lik3_lice.pogled(R.rig, 0, 0, kadar=R.f(0.5))
    # uzdah: trup se digne i spusti malo niže, ramena (šake) prate
    R.tijelo(0.5); R.tijelo(0.6, gore=0.012, naprijed_kut=-3); R.tijelo(0.72, gore=-0.006, naprijed_kut=4)
    R.tijelo(0.9, gore=-0.003, naprijed_kut=2)
    druga = "R" if ruka == "L" else "L"
    for t, dz in ((0.6, 0.012), (0.72, -0.006)):
        for x in (ruka, druga): R.saka(x, R.s0[x] + Vector((0, 0, dz)), t)
    # pogled niz ulicu
    if ulica is None: okret = s * 40
    else:
        d = R.rig.matrix_world.inverted() @ Vector(ulica) - R.pbs["glava"].head
        okret = max(-40, min(40, math.degrees(math.atan2(d.x, max(1e-6, -d.y))) * 0.7))
    R.glava(0.5, kim=0); R.glava(0.7, kim=-3, okret=okret); R.glava(0.88, kim=-3, okret=okret)
    lik3_lice.pogled(R.rig, 0.6 if okret > 0 else -0.6, 0.1, kadar=R.f(0.72)); lik3_lice.pogled(R.rig, 0.6 if okret > 0 else -0.6, 0.1, kadar=R.f(0.88))
    lik3_lice.pogled(R.rig, 0, 0, kadar=R.f(1.0))
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.3), "neutralan"); _lice(R.rig, R.f(0.65), "pospan")
    _lice(R.rig, R.f(0.9), "pospan"); _lice_osnovno(R.rig, R.f(1.0))
    return R.zavrsi()


# ---------------- A09 pokazuje mobitel, A10 gleda u tuđi (dva lika) ----------------
def _oci_svijet(korijen):
    pbs = rig_od(korijen).pose.bones; _osvjezi()
    return rig_od(korijen).matrix_world @ ((pbs["oko_L"].head + pbs["oko_R"].head) / 2)


def ekran_mobitela(korijen):
    """središte ekrana mobitela lika u svijetu (trenutni kadar)"""
    mob = _mob_obj(korijen); _osvjezi()
    return korijen.matrix_world @ (mob.matrix_basis @ _kt_lokalno(_ur(korijen), "Ekran"))


def pokazi_mobitel(korijen, drugi, kadar, trajanje=1.5, brzina=1.0, udio=0.45):
    """A09: lik okrene mobitel ekranom prema drugome i pruži ga prema njemu (udio = koliko puta prema drugome,
    u granici dosega), glava i oči prema drugome, izraz veseo; drži pa vrati mobitel k sebi. Obje ruke ostaju na mobitelu."""
    R = _Reakcija(korijen, kadar, trajanje, brzina, "pokazi_mobitel")
    rig, mob, a = R.rig, R.mob, R.a
    M0 = mob.matrix_basis.copy(); sk = mob.scale.x
    _kljuc_mobitel(mob, M0, sk, R.k0); _kljuc_mobitel(mob, M0, sk, R.k1)
    inv = rig.matrix_world.inverted()
    oci_d = inv @ _oci_svijet(drugi)
    hv = {x: _kt_lokalno(_ur(korijen), "Hvat_" + x) for x in ("L", "R")}
    P0 = M0.translation.copy(); P = P0 + (oci_d - P0) * udio; P.z = max(P0.z, P.z)
    for _ in range(14):
        n = (oci_d - P).normalized()
        R3 = n.to_track_quat("Z", "Y").to_matrix()                  # ekran prema očima drugoga
        M = Matrix.Translation(P) @ R3.to_4x4() @ Matrix.Scale(sk, 4)
        ruke = {x: M @ hv[x] + (R3 @ Vector((sm, 0, 0))).normalized() * R.r * 0.55 for x, sm in (("L", -1.0), ("R", 1.0))}
        if max((ruke[x] - R.rame[x]).length for x in ruke) <= 0.95 * a: break
        P = P0 + (P - P0) * 0.85
    jedna = None
    if max((ruke[x] - R.rame[x]).length for x in ruke) > 0.95 * a:              # kratke ruke: drži samo bliža ruka
        jedna = min(ruke, key=lambda x: (ruke[x] - R.rame[x]).length)
        druga = "R" if jedna == "L" else "L"
        sx = 1 if druga == "L" else -1                                     # u krilo: dolje-naprijed od ramena, u dosegu
        ruke[druga] = R.rame[druga] + Vector((sx * 0.1, -0.45, -0.8)).normalized() * 0.9 * a
        if (ruke[jedna] - R.rame[jedna]).length > 0.95 * a:                     # i ta ruka: mobitel bliže ramenu
            sm = ruke[jedna] - R.rame[jedna]; pom = sm.normalized() * (0.95 * a) - sm
            M = Matrix.Translation(pom) @ M; ruke[jedna] += pom
    for t in (0.3, 0.75):
        _kljuc_mobitel(mob, M, sk, R.f(t))
        for x in ("L", "R"): R.saka(x, ruke[x], t)
    for x in ("L", "R"): R.saka(x, R.s0[x], 1.0)
    # međukadrovi: mobitel ide po luku (zakret), šaka koja ga drži mora ostati na njemu
    q0, q1 = M0.to_quaternion(), M.to_quaternion()
    for t, w in ((0.1, 0.33), (0.2, 0.7), (0.85, 0.6), (0.93, 0.25)):
        Mm = Matrix.Translation(M0.translation.lerp(M.translation, w)) @ q0.slerp(q1, w).to_matrix().to_4x4() @ Matrix.Scale(sk, 4)
        _kljuc_mobitel(mob, Mm, sk, R.f(t)); R3m = Mm.to_3x3().normalized()
        for x, sm in (("L", -1.0), ("R", 1.0)):
            na_mob = Mm @ hv[x] + (R3m @ Vector((sm, 0, 0))).normalized() * R.r * 0.55
            if jedna and x != jedna: na_mob = R.s0[x].lerp(ruke[x], w)              # slobodna ruka: krilo
            R.saka(x, na_mob, t)
    # glava prema drugome
    d = oci_d - R.pbs["glava"].head
    okret = max(-45, min(45, math.degrees(math.atan2(d.x, max(1e-6, -d.y))) * 0.75))
    R.glava(0.25, kim=-4, okret=okret); R.glava(0.8, kim=-4, okret=okret)
    lik3_lice.pogled_u(rig, _oci_svijet(drugi), kadar=R.f(0.3)); lik3_lice.pogled_u(rig, _oci_svijet(drugi), kadar=R.f(0.78))
    lik3_lice.pogled_u(rig, R.ekran_svijet(), kadar=R.f(1.0))
    _lice_osnovno(rig, R.f(0.0)); _lice(rig, R.f(0.25), "veseo"); _lice(rig, R.f(0.8), "veseo"); _lice_osnovno(rig, R.f(1.0))
    if jedna: _postavi_stanje(korijen)                                    # stanje se ne mijenja: na kraju opet obje ruke
    R.zavrsi()
    return R.k1, korijen.matrix_world @ (M @ _kt_lokalno(_ur(korijen), "Ekran"))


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


def gledaj_tudji(korijen, tocka, kadar, trajanje=1.5, brzina=1.0, nagib=5.0, susjedi=()):
    """A10: lik se nagne prema tuđem mobitelu (tocka = njegov ekran u svijetu, npr. drugi rezultat pokazi_mobitel),
    pogleda ga - iznenađen, pa smijeh - i vrati se. Ruke ostaju gdje jesu (prazne ili s vlastitim mobitelom)."""
    t_, l_, r_ = stanje(korijen)
    R = _Reakcija(korijen, kadar, trajanje, brzina, "gledaj_tudji", mobitel=(l_ == "mobitel"))
    rig, pb = R.rig, R.pbs["tijelo"]
    T = rig.matrix_world.inverted() @ Vector(tocka)
    l0, r0 = R.poc["tijelo"]
    # na koju stranu z-zakret trupa nagne glavu prema točki: izmjeri
    pb.rotation_euler = (r0.x, r0.y, r0.z + math.radians(nagib)); _osvjezi()
    plus = (R.pbs["glava"].head - T).length
    pb.rotation_euler = (r0.x, r0.y, r0.z - math.radians(nagib)); _osvjezi()
    znak = 1 if plus < (R.pbs["glava"].head - T).length else -1
    # glave se ne smiju dotaknuti: smanjuj nagib dok je glava daleko od glava susjeda (susjedi u istom kadru)
    tudje = []                                                            # glave susjeda kroz cijelu reakciju
    for t in (0.3, 0.45, 0.6, 0.8):
        R.scn.frame_set(R.f(t)); _osvjezi()
        tudje += [(_sredina_glave(x), _glava_r(x) * rig_od(x).matrix_world.to_scale().x) for x in susjedi]
    R.scn.frame_set(R.f(0.5)); _osvjezi()
    moja = _glava_r(korijen) * rig.matrix_world.to_scale().x
    gb = R.pbs["glava"]; izbor = None
    for n_ in (nagib, nagib * 0.7, nagib * 0.45, nagib * 0.2, 0.0):          # nagib trupa i udio okreta glave
        for gu in (0.8, 0.6, 0.4, 0.25, 0.1):
            pb.rotation_euler = (r0.x + math.radians(4 if n_ else 0), r0.y, r0.z + znak * math.radians(n_)); _osvjezi()
            gledaj(korijen, tocka, glava=gu, najvise=40); _osvjezi()
            c = _sredina_glave(korijen)
            if all((c - p).length > 1.05 * (moja + r) for p, r in tudje): izbor = (n_, gu); break
        if izbor: break
    nagib, gu = izbor or (0.0, 0.1)
    korijen["nagib_zadnji"] = "%.1f° / glava %.2f" % (nagib, gu)
    for t in (0.3, 0.8):
        pb.location = l0; pb.rotation_euler = (r0.x + math.radians(4 if nagib else 0), r0.y, r0.z + znak * math.radians(nagib))
        pb.keyframe_insert("location", frame=R.f(t)); pb.keyframe_insert("rotation_euler", frame=R.f(t))
    pb.location, pb.rotation_euler = l0, r0
    # glava: izračun pri nagnutom trupu
    pb.rotation_euler = (r0.x + math.radians(4 if nagib else 0), r0.y, r0.z + znak * math.radians(nagib))
    g = gledaj(korijen, tocka, glava=gu, najvise=40)
    g = g.copy()
    for t in (0.3, 0.8):
        R.pbs["glava"].rotation_euler = g; R.pbs["glava"].keyframe_insert("rotation_euler", frame=R.f(t))
    pb.rotation_euler = r0; R.pbs["glava"].rotation_euler = R.poc["glava"][1]; _osvjezi()
    lik3_lice.pogled_u(rig, Vector(tocka), kadar=R.f(0.3)); lik3_lice.pogled_u(rig, Vector(tocka), kadar=R.f(0.8))
    if R.mob: lik3_lice.pogled_u(rig, R.ekran_svijet(), kadar=R.f(1.0))
    else: lik3_lice.pogled(rig, 0, 0, kadar=R.f(1.0))
    _lice_osnovno(rig, R.f(0.0)); _lice(rig, R.f(0.22), "iznenadjen"); _lice(rig, R.f(0.45), "smijeh")
    _lice(rig, R.f(0.85), "smijeh"); _lice_osnovno(rig, R.f(1.0))
    return R.zavrsi()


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


def odmakni_od_stola(korijen, stolica, stol, mjesto=1, korak=0.01, najvise=0.5, **kw):
    """A04 za stolom: lik sjedne na stolicu; dok mu neki dio (koljena, stopala, trbuh) ulazi u ploču stola,
    stolica se odmiče od stola po korak (svijet), lik ide sa stolicom. Ruke se ne broje (idu u krilo ili na stol). Vrati pomak."""
    x0, x1, y0, y1, vrh = _ploca_stola(stol)
    smjer = Vector((stolica.location.x - stol.location.x, stolica.location.y - stol.location.y, 0)).normalized()
    pomak = 0.0
    while True:
        sjedni(korijen, stolica, mjesto, **kw)
        u = [p for p in _tocke_lika(korijen, bez_ruku=True) if x0 - 0.01 <= p.x <= x1 + 0.01 and y0 - 0.01 <= p.y <= y1 + 0.01
             and vrh - 0.07 <= p.z <= vrh + 0.03]
        if not u or pomak >= najvise: break
        stolica.location += smjer * korak; pomak += korak; _osvjezi()
    korijen["odmak_stolice"] = round(pomak, 3); korijen["stol"] = stol.name      # drzi_mobitel pazi na ploču
    return pomak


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


def pije_kavu(korijen, salica, kadar, trajanje=2.5, brzina=1.0, ruka="R", nagib=38.0):
    """A15: ruka uzme šalicu za dršku, digne je do usta i nagne (nagib °), lik otpije (glava malo natrag, oči zatvorene),
    vrati šalicu na isto mjesto i ruku k sebi; izraz zadovoljan. salica = instanca UL_Salica (salica_pred)."""
    _trazi(korijen, ime="pije_kavu", **{ruka: "prazno"})
    _mjere(korijen)
    R = _Reakcija(korijen, kadar, trajanje, brzina, "pije_kavu", mobitel=False)
    rig = R.rig; inv = rig.matrix_world.inverted(); a = R.a
    sx = 1 if ruka == "L" else -1
    salica.rotation_mode = "QUATERNION"
    q0 = salica.rotation_quaternion.copy(); L0 = salica.location.copy(); sk = salica.scale.x
    Rk = korijen.matrix_world.to_quaternion()
    usta = _usta_svijet(korijen)
    # poza pijenja: drška prema ruci, šalica nagnuta vrhom prema ustima, rub na ustima
    q1 = Rk @ Quaternion((1, 0, 0), -math.radians(nagib)) @ Quaternion((0, 0, 1), 0.0 if ruka == "L" else math.pi)
    L1 = usta - (q1 @ (Vector((0, 0.048 if ruka == "L" else -0.048, 0.06)) * sk)) + Rk @ Vector((0, -0.01 * a, -0.005 * a))
    q_pod = Rk @ Quaternion((1, 0, 0), -math.radians(nagib * 0.3)) @ Quaternion((0, 0, 1), 0.0 if ruka == "L" else math.pi)
    L_pod = L1 + Rk @ Vector((0, -0.12 * a, -0.18 * a))                  # na putu: ispod i ispred usta

    def saka_na(L, q):
        drska = L + q @ (SALICA_DRSKA * sk)
        van = (q @ Vector((1, 0, 0))).normalized()
        return inv @ (drska + van * korijen["m_saka"] * rig.matrix_world.to_scale().x * 0.5)

    def u_doseg(L, q):                                                    # kratke ruke: šalica bliže ramenu
        for _ in range(3):
            h = saka_na(L, q); sm = h - R.rame[ruka]
            if sm.length <= 0.95 * a: break
            L = L - rig.matrix_world.to_3x3() @ (sm.normalized() * (sm.length - 0.95 * a))
        return L

    L1 = u_doseg(L1, q1); L_pod = u_doseg(L_pod, q_pod)

    def kljuc(t, L, q):
        salica.location, salica.rotation_quaternion = L, q
        salica.keyframe_insert("location", frame=R.f(t)); salica.keyframe_insert("rotation_quaternion", frame=R.f(t))

    stol = saka_na(L0, q0)
    fali = (stol - R.rame[ruka]).length - 0.95 * a                       # šalica predaleko: nagne se naprijed dok je uzima
    if fali > 0:
        visina = (R.rame[ruka] - R.pbs["tijelo"].head).length
        kut = min(30.0, math.degrees(math.asin(min(0.9, fali / max(visina, 1e-6)))) * 1.3)
        R.tijelo(0.12, naprijed_kut=kut * 0.6); R.tijelo(0.22, naprijed_kut=kut); R.tijelo(0.34, naprijed_kut=kut * 0.3)
        R.tijelo(0.82, naprijed_kut=kut * 0.3); R.tijelo(0.9, naprijed_kut=kut); R.tijelo(0.98, naprijed_kut=0)
        korijen["nagib_kava"] = round(kut, 1)
    R.saka(ruka, R.s0[ruka].lerp(stol, 0.5) + Vector((0, 0, 0.06 * a)), 0.1)
    R.saka(ruka, stol, 0.2)
    kljuc(0.0, L0, q0); kljuc(0.22, L0, q0)
    put = ((0.32, 0.5, None), (0.42, 1.0, "pod"), (0.52, 1.0, "usta"), (0.72, 1.0, "usta"), (0.8, 1.0, "pod"), (0.9, 0.0, None))
    for t, w, gdje in put:
        if gdje == "usta": L, q = L1, q1
        elif gdje == "pod": L, q = L_pod, q_pod
        else: L, q = L0.lerp(L_pod, w), q0.slerp(q_pod, w)
        kljuc(t, L, q); R.saka(ruka, saka_na(L, q), t)
    kljuc(1.0, L0, q0)
    R.saka(ruka, R.s0[ruka].lerp(stol, 0.5) + Vector((0, 0, 0.06 * a)), 0.97)
    # glava i lice
    R.glava(0.42, kim=4); R.glava(0.52, kim=-8); R.glava(0.72, kim=-10); R.glava(0.85, kim=0)
    lik3_lice.pogled_u(rig, L0, kadar=R.f(0.12)); lik3_lice.pogled_u(rig, L0, kadar=R.f(0.22))
    lik3_lice.pogled(rig, 0, 0, kadar=R.f(0.4))
    lik3_lice.treptaj(rig, 0.0, kadar=R.f(0.48)); lik3_lice.treptaj(rig, 0.85, kadar=R.f(0.54))
    lik3_lice.treptaj(rig, 0.85, kadar=R.f(0.7)); lik3_lice.treptaj(rig, 0.0, kadar=R.f(0.78))
    lik3_lice.usta(rig, "mala", 0.8, kadar=R.f(0.48)); lik3_lice.usta(rig, "mala", 0.8, kadar=R.f(0.72))
    _lice_osnovno(rig, R.f(0.0)); _lice(rig, R.f(0.85), "zadovoljan"); _lice(rig, R.f(0.97), "zadovoljan")
    salica.location, salica.rotation_quaternion = L0, q0
    return R.zavrsi()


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


def hoda(korijen, put, kadar, brzina=1.0, korak=None, brzina_hoda=0.8, njihanje_ruku=1.0, seed=0, zauzeta=None, po_tlu=False):
    """A02: lik hoda po putu (lista točaka u svijetu, z = tlo; npr. (x, y, tlo(x, y))). Tijelo ide RAVNOMJERNO
    (brzina_hoda m/s, ista za sve likove - 19. 12.), samo u prvom koraku ubrza i u zadnjem uspori. Stopalo na tlu stoji
    na svom tragu (ne klizi), drugo ga prestigne po luku; trup lagano poskakuje i uvija se, ruke se njišu suprotno
    nogama, na kraju stopala jedno uz drugo (pa A37 zaustavi_se). korak = razmak tragova (svijet; None = 0,8 duljine
    noge - mali lik radi više kraćih     noga), brzina = množitelj vremena. Vrati završni kadar.
    po_tlu (19. 12., V-11): visina svakog traga iz tlo() (rubnik, stuba): stopalo u zamahu digne se preko ruba
    (gore: digne se rano, dolje: spusti se kasno), korijen ide uz niže stopalo + 20 % razlike (više koljeno se savije)."""
    _trazi(korijen, tijelo="stoji", ime="hoda")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones
    P = _Put(put)
    sk = rig.matrix_world.to_scale().x
    noga = (b["natkoljenica_L"].length + b["potkoljenica_L"].length)
    if korak is None: korak = 0.8 * noga * sk
    n = max(1, round(P.duz / korak)); korak = P.duz / n                 # jednaki koraci do kraja puta
    fps = _fps(); Ts = korak / (brzina_hoda * KT.MJ) / brzina            # sekundi po koraku (tijelo prijeđe korak)
    tragovi = [("R" if i % 2 == 0 else "L", min(P.duz, (i + 1) * korak)) for i in range(n)]
    tragovi.append(("L" if tragovi[-1][0] == "R" else "R", P.duz))      # stopala jedno uz drugo
    poz = {"L": 0.0, "R": 0.0}; prije = []; sred = [0.0]
    for x, c in tragovi:
        prije.append(dict(poz)); poz[x] = c; sred.append((poz["L"] + poz["R"]) / 2)
    stopala = {x: b["IK_stopalo_" + x].head_local.copy() for x in ("L", "R")}
    sake = {x: b["IK_saka_" + x].head_local.copy() for x in ("L", "R")}
    t_rest = b["tijelo"].head_local.copy()
    a = korijen["ruka"]
    kraj = kadar + math.ceil(len(tragovi) * Ts * fps)

    def svijet_stopala(x, dd):
        n_ = P.smjer(dd); bok = Vector((-n_.y, n_.x, 0))                  # lijevo od smjera hoda
        return P.tocka(dd) + bok * (stopala[x].x * sk)                    # lokalni +x lika = lijevo od smjera hoda

    if po_tlu:                                                            # trag ne smije stati na rub (prsti u rubniku, peta u zraku)
        nsk = noga * sk
        inv0 = rig.matrix_world.inverted(); prsti, peta = 0.3 * nsk, 0.15 * nsk
        for o in rig.children:                                            # duljina stopala iz modela (lik gleda -y)
            if o.type == "MESH" and o.parent_type == "BONE" and "stopal" in o.parent_bone:
                ys = [(inv0 @ (o.matrix_world @ Vector(c))).y for c in o.bound_box]
                y0 = pbs[o.parent_bone].head.y if o.parent_bone in pbs else 0.0
                x_ = "L" if o.parent_bone.endswith("L") else "R"; y0 = pbs["IK_stopalo_" + x_].head.y
                prsti = max(prsti, (y0 - min(ys)) * sk); peta = max(peta, (max(ys) - y0) * sk)
        prsti += 0.01; peta += 0.01                                       # 1 cm zazora od ruba
        najdulji = max(1.35 * korak, prsti + peta + 0.45 * korak + 0.01)                # preko ruba: korak barem duljina cipele (mali lik iskorači)
        def _gz(x, c):
            w = svijet_stopala(x, max(0.0, min(P.duz, c))); return tlo(w.x, w.y, iznad=w.z + 0.6 * nsk + 0.3)
        def _ok(x, c):
            z = [_gz(x, c + d) for d in (prsti, 0.0, -peta)]; return max(z) - min(z) < 0.01
        tragovi = []; c = 0.0; x = "R"
        while P.duz - c > 1.25 * korak:
            izbor = None
            for d in [0.0] + [k_ * 0.01 for k_ in range(1, 60)]:
                for cc in (c + korak - d, c + korak + d):
                    if 0.45 * korak <= cc - c <= najdulji and _ok(x, cc): izbor = cc; break
                if izbor is not None: break
            c = izbor if izbor is not None else c + korak
            tragovi.append((x, c)); x = "L" if x == "R" else "R"
        tragovi.append((x, P.duz)); tragovi.append(("L" if x == "R" else "R", P.duz))
        poz = {"L": 0.0, "R": 0.0}; prije = []; sred = [0.0]
        for x, c in tragovi:
            prije.append(dict(poz)); poz[x] = c; sred.append((poz["L"] + poz["R"]) / 2)
        kraj = kadar + math.ceil(len(tragovi) * Ts * fps)
        print("HODA po_tlu", korijen.name, "prsti/peta cm", round(prsti * 100, 1), round(peta * 100, 1), "tragovi", [round(c, 2) for _, c in tragovi])

    for pb in pbs: pb.rotation_mode = "XYZ"
    zadnji = len(tragovi) - 1
    if po_tlu:                                                            # visina tla pod svakim tragom (svijet)
        def _z(x, dd):
            w = svijet_stopala(x, dd); return tlo(w.x, w.y, iznad=w.z + 0.6 * noga * sk + 0.3)
        vis = {("L", 0.0): _z("L", 0.0), ("R", 0.0): _z("R", 0.0)}
        for x, c in tragovi: vis[(x, c)] = _z(x, c)
    for f in range(kadar, kraj + 1):
        t = (f - kadar) / (Ts * fps)
        j = min(zadnji, int(t)); u = min(1.0, t - j) if f < kraj else 1.0
        x, cilj = tragovi[j]; od = prije[j][x]
        us = u * u * (3 - 2 * u)                                          # stopalo: glatko
        if po_tlu and abs(vis[(x, cilj)] - vis[(x, od)]) > 0.01:         # gore: prvo digne pa iskorači; dolje: iskorači pa spusti
            q = max(0.0, (u - 0.25) / 0.75) if vis[(x, cilj)] > vis[(x, od)] else min(1.0, u / 0.7)
            us = q * q * (3 - 2 * q)
        dd = dict(prije[j]); dd[x] = od + (cilj - od) * us
        e = u * u if j == 0 else (1 - (1 - u) ** 2 if j == zadnji else u)  # tijelo: ravnomjerno, ubrza / uspori
        if j == 0 and zadnji == 0: e = us
        dr = sred[j] + (sred[j + 1] - sred[j]) * e
        n_ = P.smjer(dr); kut = math.atan2(n_.x, -n_.y)
        if po_tlu:
            zg = {}; dig = {}
            for s_ in ("L", "R"):
                if s_ == x and cilj > od + 1e-6:
                    z0, z1 = vis[(s_, od)], vis[(s_, cilj)]
                    r_ = (u / 0.3) if z1 >= z0 else ((u - 0.7) / 0.3)                  # gore prvo, dolje zadnje
                    r_ = max(0.0, min(1.0, r_)); r_ = r_ * r_ * (3 - 2 * r_)
                    zg[s_] = z0 + (z1 - z0) * r_; dig[s_] = 0.3 * abs(z1 - z0) * math.sin(math.pi * u)
                else:
                    zg[s_] = vis[(s_, dd[s_])] if (s_, dd[s_]) in vis else vis[(s_, prije[j][s_])]; dig[s_] = 0.0
            nize, vise = min(zg.values()), max(zg.values())
            T0 = P.tocka(dr); T0.z = nize + 0.2 * (vise - nize)
            Lg = noga * sk; raz = min(2 * max(abs(dr - dd["L"]), abs(dr - dd["R"])), 1.9 * Lg)   # dugi korak / zaostalo stopalo: kukovi se spuste
            T0.z -= 0.6 * max(0.0, math.sqrt(Lg * Lg - (korak / 2) ** 2) - math.sqrt(max(1e-6, Lg * Lg - (raz / 2) ** 2)))   # 60 %: noga u zamahu mora još dosegnuti rub
        else:
            T0 = P.tocka(dr)
        korijen.matrix_world = Matrix.Translation(T0) @ Matrix.Rotation(kut, 4, "Z")
        korijen.keyframe_insert("location", frame=f); korijen.keyframe_insert("rotation_euler", frame=f)
        _osvjezi(); inv = rig.matrix_world.inverted()
        dizanje = 0.05 * noga * math.sin(math.pi * u) * (1.0 if cilj > od + 1e-6 else 0.0)
        for s_ in ("L", "R"):
            w = inv @ svijet_stopala(s_, dd[s_])
            p = Vector((w.x, w.y, stopala[s_].z + (dizanje if s_ == x else 0.0)))
            if po_tlu: p.z += (zg[s_] - T0.z + dig[s_]) / sk
            _kost_na(rig, "IK_stopalo_" + s_, p); pbs["IK_stopalo_" + s_].keyframe_insert("location", frame=f)
            pbs["IK_stopalo_" + s_].keyframe_insert("rotation_euler", frame=f)
        razlika = max(-1.0, min(1.0, (dd["R"] - dd["L"]) / korak))       # + = desna noga naprijed
        tb = pbs["tijelo"]
        _kost_na(rig, "tijelo", t_rest + Vector((0, 0, 0.012 * noga * abs(math.sin(math.pi * u)))),
                 Matrix.Rotation(math.radians(-4.0 * razlika), 3, "Z") @ Matrix.Rotation(math.radians(3.0), 3, "X"))
        tb.keyframe_insert("location", frame=f); tb.keyframe_insert("rotation_euler", frame=f)
        if njihanje_ruku:
            for s_, zn in (("L", 1.0), ("R", -1.0)):                    # lijeva ruka naprijed kad je desna noga naprijed
                if s_ == zauzeta: continue                                # zauzeta ruka (prtljaga) se ne njiše
                sw = 0.16 * a * njihanje_ruku * razlika * zn
                _kost_na(rig, "IK_saka_" + s_, sake[s_] + Vector((0, -sw, 0.03 * a * abs(sw) / max(1e-6, 0.16 * a))))
                pbs["IK_saka_" + s_].keyframe_insert("location", frame=f)
    _postavi_stanje(korijen, tijelo="stoji")
    return kraj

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


def zaustavi_se(korijen, kadar, trajanje=0.5, brzina=1.0, intenzitet=1.0):
    """A37: nakon hoda (kadar = kraj hoda) lik se zaustavi - trup po inerciji ode naprijed i malo dolje, ruke se
    zanjišu naprijed, pa se trup vrati malo natrag i umiri u stajanju. Stopala stoje. Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", ime="zaustavi_se")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones
    k1 = kadar + _kadrovi(trajanje, brzina)
    _ocisti(rig, ("tijelo", "IK_saka_L", "IK_saka_R"), kadar + 1, k1)
    noga = b["natkoljenica_L"].length + b["potkoljenica_L"].length; a = korijen["ruka"]
    t_rest = b["tijelo"].head_local.copy(); sake = {x: b["IK_saka_" + x].head_local.copy() for x in ("L", "R")}
    X = lambda kut: Matrix.Rotation(math.radians(kut), 3, "X")
    for t, kut, dz, ruke in ((0.35, 7.0 * intenzitet, -0.015, 0.09), (0.7, -1.5 * intenzitet, 0.0, -0.02), (1.0, 0.0, 0.0, 0.0)):
        f = round(kadar + t * (k1 - kadar))
        _kost_na(rig, "tijelo", t_rest + Vector((0, 0, dz * noga)), X(kut))
        pbs["tijelo"].keyframe_insert("location", frame=f); pbs["tijelo"].keyframe_insert("rotation_euler", frame=f)
        for x in ("L", "R"):
            _kost_na(rig, "IK_saka_" + x, sake[x] + Vector((0, -ruke * a, 0.02 * a * (ruke > 0))))
            pbs["IK_saka_" + x].keyframe_insert("location", frame=f)
    bpy.context.scene.frame_set(kadar)
    return k1


def okreni_se(korijen, cilj, kadar, trajanje=0.6, brzina=1.0, glava_vodi=True):
    """A20: lik koji stoji okrene se prema točki cilj (svijet; drugi lik, predmet). Glava krene prva, tijelo se
    okreće oko korijena, a stopala se premjeste u dva koraka (bliža strani okreta prvo) - stopalo na tlu ne klizi.
    Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", ime="okreni_se")
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    M0 = korijen.matrix_world.copy(); loc = M0.translation.copy()
    kut0 = _kut_korijena(korijen)
    sm = Vector(cilj) - loc
    kut1 = math.atan2(sm.x, -sm.y)                                       # lik gleda -y lokalno
    d = (kut1 - kut0 + math.pi) % (2 * math.pi) - math.pi
    k1 = kadar + _kadrovi(trajanje, brzina)
    noga = b["natkoljenica_L"].length + b["potkoljenica_L"].length
    sk = rig.matrix_world.to_scale().x
    stopala = {x: pbs["IK_stopalo_" + x].head.copy() for x in ("L", "R")}      # prostor armature
    rot0 = {x: pbs["IK_stopalo_" + x].rotation_euler.copy() for x in ("L", "R")}
    S = Matrix.Diagonal(M0.to_scale()).to_4x4(); rel = M0.inverted() @ rig.matrix_world   # korijen -> rig
    R = lambda k: Matrix.Translation(loc) @ Matrix.Rotation(k, 4, "Z") @ S
    w0 = {x: R(kut0) @ rel @ stopala[x] for x in ("L", "R")}               # stopala u svijetu prije
    w1 = {x: R(kut0 + d) @ rel @ stopala[x] for x in ("L", "R")}
    prvo = "L" if d > 0 else "R"; drugo = "R" if prvo == "L" else "L"          # + = okret ulijevo
    koraci = {prvo: (0.1, 0.55), drugo: (0.45, 0.92)} if abs(d) > math.radians(25) else {prvo: (0.15, 0.6), drugo: (0.4, 0.85)}
    _ocisti(rig, ("glava", "IK_stopalo_L", "IK_stopalo_R"), kadar + 1, k1)
    g = pbs["glava"]; g.rotation_mode = "XYZ"; gr0 = g.rotation_euler.copy()
    for f in range(kadar, k1 + 1):
        u = (f - kadar) / max(1, k1 - kadar)
        ut = max(0.0, min(1.0, (u - 0.12) / 0.8)); ut = ut * ut * (3 - 2 * ut)   # tijelo kasni za glavom
        kut = kut0 + d * ut
        korijen.matrix_world = R(kut)
        korijen.keyframe_insert("location", frame=f); korijen.keyframe_insert("rotation_euler", frame=f)
        _osvjezi(); inv = (R(kut) @ rel).inverted()
        for x in ("L", "R"):
            a0, a1 = koraci[x]; v = max(0.0, min(1.0, (u - a0) / (a1 - a0))); vs = v * v * (3 - 2 * v)
            w = w0[x].lerp(w1[x], vs)
            p = inv @ w; p.z = stopala[x].z + 0.04 * noga * math.sin(math.pi * v)
            _kost_na(rig, "IK_stopalo_" + x, p); pbs["IK_stopalo_" + x].rotation_euler = rot0[x]
            pbs["IK_stopalo_" + x].keyframe_insert("location", frame=f); pbs["IK_stopalo_" + x].keyframe_insert("rotation_euler", frame=f)
        if glava_vodi:
            ug = min(1.0, u / 0.45); ug = ug * ug * (3 - 2 * ug)
            ost = d * ug - d * ut                                         # koliko je glava ispred tijela
            g.rotation_euler = (gr0.x, gr0.y + max(-math.radians(40), min(math.radians(40), ost)), gr0.z)
            g.keyframe_insert("rotation_euler", frame=f)
    scn.frame_set(kadar)
    return k1


def slegne_ramenima(korijen, kadar, trajanje=1.0, brzina=1.0, intenzitet=1.0):
    """A36: slegne ramenima - trup se digne (ramena gore), obje šake idu van i malo naprijed (dlanovi 'ne znam'),
    glava se nagne u stranu, obrve gore. Ruke moraju biti prazne. Vrati završni kadar."""
    _trazi(korijen, L="prazno", R="prazno", ime="slegne_ramenima")
    R = _Reakcija(korijen, kadar, trajanje, brzina, "slegne", mobitel=False)
    a = R.a
    for t in (0.3, 0.65):
        for s, sx in (("L", 1), ("R", -1)):
            R.saka(s, R.s0[s] + Vector((sx * 0.32 * a, -0.22 * a, 0.28 * a * intenzitet)), t)
        R.tijelo(t, gore=0.028 * intenzitet, naprijed_kut=-3)
    R.glava(0.3, kim=-4, nagni=10 * intenzitet); R.glava(0.65, kim=-4, nagni=12 * intenzitet)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.25), "iznenadjen"); _lice(R.rig, R.f(0.7), "iznenadjen")
    _lice_osnovno(R.rig, R.f(1.0))
    return R.zavrsi()


# ---------------- A178 gesta odmjeravanja (19. 12., EP01; zasad provjereno na liku 100) ----------------
def kimni(korijen, kadar, trajanje=0.4, puta=1, kut=22.0, brzina=1.0):
    """A57: potvrdno kimanje glavom - glava brzo dolje (kut °), sporije natrag; puta = broj kimova, trajanje = jedan kim.
    Radi preko bilo koje poze (stoji, sjedi, predmet u ruci): ključevi samo na kosti glava, poza glave na početku i
    kraju ostaje kakva je bila (npr. pogled u drugog lika). Ne mijenja stanje lika. Vrati završni kadar."""
    rig = rig_od(korijen); pb = rig.pose.bones["glava"]; scn = bpy.context.scene
    pb.rotation_mode = "XYZ"
    k1 = kadar + _kadrovi(trajanje * puta, brzina)
    scn.frame_set(k1); r1 = pb.rotation_euler.copy(); scn.frame_set(kadar); r0 = pb.rotation_euler.copy()
    _ocisti(rig, ("glava",), kadar, k1)
    def kljuc_g(f, dodaj=0.0):
        u = (f - kadar) / max(1, k1 - kadar)
        pb.rotation_euler = (r0.x + (r1.x - r0.x) * u + math.radians(dodaj), r0.y + (r1.y - r0.y) * u, r0.z + (r1.z - r0.z) * u)
        pb.keyframe_insert("rotation_euler", frame=f)
    kljuc_g(kadar); kljuc_g(k1)
    for i in range(puta):
        a = kadar + (k1 - kadar) * i / puta; b = kadar + (k1 - kadar) * (i + 1) / puta
        kljuc_g(round(a + 0.4 * (b - a)), kut)                           # dolje (brže)
        if i < puta - 1: kljuc_g(round(b))                               # gore između kimova
    scn.frame_set(kadar)
    return k1


def odmjeri(korijen, cilj, kadar, trajanje=0.75, ruka=None, oko=None, drzi=False, brzina=1.0, kim=18.0, namig=False):
    """A178: lik odmjeri cilj (točka u svijetu) - ispruži ruku prema cilju (najviše 0,95 duljine ruke, malo u stranu
    od linije oči-cilj, da šaka ne prekrije lice), glava i oči prema cilju, jedno oko zatvoreno dok ruka cilja, na kraju
    kratko kimne (A57). ruka=None: ruka na strani cilja. oko=None: oko bliže kameri scene. drzi=True: ruka ostaje
    ispružena. namig=True: zatvoreno oko se otvara tek nakon geste uz osmijeh (ujedno namig F12, lik 100).
    Stojeći ili sjedeći; ruka mora biti prazna. Ne mijenja stanje lika. Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    tc = rig.matrix_world.inverted() @ Vector(cilj)                      # cilj u prostoru armature
    if ruka is None: ruka = "L" if tc.x > 0 else "R"                     # +x = lijevo lika
    _trazi(korijen, **{ruka: "prazno"}, ime="odmjeri")
    R = _Reakcija(korijen, kadar, trajanje, brzina, "odmjeri", mobitel=False)
    a = R.a; sx = 1 if ruka == "L" else -1
    rame = R.rame[ruka]
    oci = rig.matrix_world.inverted() @ bpy.data.objects[rig.name[:-len("RIG")] + "ANCHOR_eyes"].matrix_world.translation
    d = (tc - oci); d.normalize()                                         # V-00a: ruka usporedno s linijom oči-cilj (šaka u visini pogleda)
    bok = Vector((sx, 0, 0)) - d * d.x * sx                              # u stranu od linije pogleda, okomito na smjer
    if bok.length > 1e-4: bok.normalize()
    p = rame + d * 0.9 * a + bok * (0.12 + 0.3 * max(0.0, d.z)) * a      # cilj gore: šaka više u stranu (ne preko lica)
    if (p - rame).length > 0.95 * a: p = rame + (p - rame).normalized() * 0.95 * a
    R.saka(ruka, p, 0.32); R.saka(ruka, p + d * 0.02 * a, 0.72)
    if drzi: R.saka(ruka, p, 1.0)
    R.tijelo(0.32, naprijed_kut=3.0); R.tijelo(0.72, naprijed_kut=3.0)
    g = R.pbs["glava"]; dg = tc - g.head
    nagib = math.degrees(math.atan2(-dg.z, max(1e-6, dg.xy.length))); okret = math.degrees(math.atan2(dg.x, -dg.y))
    lim = lambda v: max(-30.0, min(30.0, v))
    n, o = lim(0.6 * nagib), lim(0.6 * okret)
    R.glava(0.25, kim=n, okret=o); R.glava(0.72, kim=n, okret=o)
    R.glava(0.82, kim=n + kim, okret=o); R.glava(0.92, kim=n, okret=o)  # A57: jedno kratko kimanje
    if not drzi: R.glava(1.0, kim=0.0, okret=0.0)
    f = R.f
    if oko is None:                                                       # oko bliže kameri KAD je glava okrenuta prema cilju
        scn.frame_set(f(0.5)); _osvjezi()
        kam = scn.camera.matrix_world.translation if scn.camera else Vector(cilj)
        P = rig.name[:-len("RIG")]
        oko = min(("L", "R"), key=lambda s: (bpy.data.objects[P + "ANCHOR_oko_" + s].matrix_world.translation - kam).length)
    lik3_lice.pogled_u(rig, Vector(cilj), kadar=f(0.15)); lik3_lice.pogled_u(rig, Vector(cilj), kadar=f(0.95))
    lik3_lice.treptaj(rig, 0.0, kadar=f(0.2), strana=oko); lik3_lice.treptaj(rig, 1.0, kadar=f(0.32), strana=oko)
    if namig:                                                             # V-00a varijanta (b): oko se otvara uz osmijeh = namig (F12)
        k_o = R.k1 + _kadrovi(0.15)
        lik3_lice.usta(rig, "siroki", 0.0, kadar=f(0.72)); lik3_lice.usta(rig, "siroki", 0.7, kadar=f(0.9))
        lik3_lice.treptaj(rig, 1.0, kadar=k_o - 2, strana=oko); lik3_lice.treptaj(rig, 0.0, kadar=k_o + 3, strana=oko)
        lik3_lice.usta(rig, "siroki", 0.0, kadar=k_o + 12)
        lik3_lice.obrve(rig, -0.3, 0.0, strana=oko, kadar=k_o - 2); lik3_lice.obrve(rig, 0.0, 0.0, strana=oko, kadar=k_o + 3)
    else:
        lik3_lice.treptaj(rig, 1.0, kadar=f(0.7), strana=oko); lik3_lice.treptaj(rig, 0.0, kadar=f(0.8), strana=oko)
        lik3_lice.obrve(rig, -0.3, 0.0, strana=oko, kadar=f(0.7)); lik3_lice.obrve(rig, 0.0, 0.0, strana=oko, kadar=f(0.8))
    lik3_lice.obrve(rig, -0.3, 0.0, strana=oko, kadar=f(0.32)); lik3_lice.obrve(rig, 0.0, 0.0, strana=oko, kadar=f(0.2))
    korijen["odmjeri_oko"] = oko; korijen["odmjeri_ruka"] = ruka
    return R.zavrsi()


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


def odlozi_mobitel(korijen, stol, kadar, trajanje=0.9, brzina=1.0, ruka="R", glava=0.5):
    """A26: lik drži mobitel (A06, ili tablet A28) i odloži ga na stol pred sobom: druga ruka pusti, ruka 'ruka'
    spusti uređaj na ploču (u dosegu, ekranom gore), pa se obje ruke vrate uz tijelo. Uređaj ostaje na stolu
    (dijete korijena - lik se dok je uređaj na stolu ne smije premjestiti). Vrati završni kadar."""
    _trazi(korijen, L="mobitel", R="mobitel", ime="odlozi_mobitel")
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    scn.frame_set(kadar); _osvjezi()
    mob = _mob_obj(korijen); M0 = mob.matrix_basis.copy(); sk = mob.scale.x
    ruke0 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava"))
    M1 = _mjesto_na_stolu(korijen, stol, ruka)
    M_iznad = Matrix.Translation(Vector((0, 0, 0.05 * KT.MJ)) / korijen.matrix_world.to_scale().x) @ M1
    sjedi = stanje(korijen)[0] == "sjedi"
    _ruke_uz_tijelo(korijen, naprijed=0.3 if sjedi else 0.0)
    mir = _snimak(rig, ("IK_saka_L", "IK_saka_R"))
    druga = "L" if ruka == "R" else "R"
    _ocisti(rig, ("IK_saka_L", "IK_saka_R", "glava"), kadar, k1); _ocisti(mob, None, kadar, k1)
    _postavi(rig, ruke0, f(0.0)); _kljuc_mobitel(mob, M0, sk, f(0.0))
    # druga ruka pusti (0,25), uređaj u jednoj ruci krene dolje
    _postavi(rig, {"IK_saka_" + druga: mir["IK_saka_" + druga]}, f(0.3))
    q0 = M0.to_quaternion(); M_put = Matrix.Translation(M0.translation.lerp(M_iznad.translation, 0.35)) @ q0.slerp(M_iznad.to_quaternion(), 0.35).to_matrix().to_4x4()
    for t, M in ((0.3, M_put), (0.62, M_iznad), (0.78, M1)):
        _kljuc_mobitel(mob, M, sk, f(t))
        _kost_na(rig, "IK_saka_" + ruka, _saka_na_uredjaju(korijen, M, sk, ruka))
        pbs["IK_saka_" + ruka].keyframe_insert("location", frame=f(t))
    _kljuc_mobitel(mob, M1, sk, f(1.0))
    _postavi(rig, mir, f(1.0))
    ekran = korijen.matrix_world @ (Matrix(M1).normalized() @ Matrix.Scale(sk, 4) @ _kt_lokalno(_ur(korijen), "Ekran"))
    g = pbs["glava"]; g0 = ruke0["glava"][1].copy()
    gledaj(korijen, ekran, glava=glava); g.keyframe_insert("rotation_euler", frame=f(0.7))
    g.rotation_euler = (0, 0, 0); g.keyframe_insert("rotation_euler", frame=f(1.0))
    lik3_lice.pogled_u(rig, ekran, kadar=f(0.7)); lik3_lice.pogled(rig, 0, 0, kadar=f(1.0))
    _postavi_stanje(korijen, L="prazno", R="prazno")
    korijen["na_stolu"] = mob.name
    scn.frame_set(kadar)
    return k1


def uzmi_mobitel(korijen, kadar, trajanje=0.9, brzina=1.0, ruka="R", glava=0.55):
    """A27: obrnuto od A26 - ruka 'ruka' ode do uređaja na stolu, digne ga, druga ruka ga prihvati i lik ga drži
    pred sobom (A06 / A28), glava se spusti prema ekranu. Vrati završni kadar."""
    _trazi(korijen, L="prazno", R="prazno", ime="uzmi_mobitel")
    if not korijen.get("na_stolu"): raise GreskaStanja("uzmi_mobitel: lik nema uređaj na stolu (najprije odlozi_mobitel)")
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    scn.frame_set(kadar); _osvjezi()
    mob = _mob_obj(korijen); M0 = mob.matrix_basis.copy(); sk = mob.scale.x
    ruke0 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava"))
    drzi_mobitel(korijen, povecanje=sk, glava=glava)                       # krajnja poza
    ruke1 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava")); M1 = mob.matrix_basis.copy()
    ekran = korijen.matrix_world @ (M1 @ _kt_lokalno(_ur(korijen), "Ekran"))
    _ocisti(rig, ("IK_saka_L", "IK_saka_R", "glava"), kadar, k1); _ocisti(mob, None, kadar, k1)
    _postavi(rig, ruke0, f(0.0)); _kljuc_mobitel(mob, M0, sk, f(0.0))
    M_iznad = Matrix.Translation(Vector((0, 0, 0.06 * KT.MJ)) / korijen.matrix_world.to_scale().x) @ M0.normalized()
    druga = "L" if ruka == "R" else "R"
    for t, M in ((0.3, M0.normalized()), (0.42, M0.normalized()), (0.62, M_iznad)):
        _kost_na(rig, "IK_saka_" + ruka, _saka_na_uredjaju(korijen, M, sk, ruka))
        pbs["IK_saka_" + ruka].keyframe_insert("location", frame=f(t))
        if t > 0.3: _kljuc_mobitel(mob, M, sk, f(t))
    _postavi(rig, {"IK_saka_" + druga: ruke0["IK_saka_" + druga]}, f(0.62))
    _postavi(rig, ruke1, f(1.0)); _kljuc_mobitel(mob, M1, sk, f(1.0))
    g = pbs["glava"]; _postavi(rig, {"glava": ruke0["glava"]}, f(0.0))
    M0w = korijen.matrix_world @ (M0.normalized() @ Matrix.Scale(sk, 4) @ _kt_lokalno(_ur(korijen), "Ekran"))
    gledaj(korijen, M0w, glava=0.45); g.keyframe_insert("rotation_euler", frame=f(0.3))
    lik3_lice.pogled_u(rig, M0w, kadar=f(0.3)); lik3_lice.pogled_u(rig, ekran, kadar=f(1.0))
    _postavi(rig, {"glava": ruke1["glava"]}, f(1.0))
    _postavi_stanje(korijen, L="mobitel", R="mobitel")
    del korijen["na_stolu"]
    scn.frame_set(kadar)
    return k1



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


def gleda_kroz_prozor(korijen, kadar, trajanje=4.0, brzina=1.0, tocka=None, daleko=4.0, glava=0.75, seed=0, vrati=True):
    """A22: lik se zagleda kroz prozor (najbliži KT_Pogled ili tocka): glava se okrene prema prozoru (do 45°), oči
    gledaju van (daleko m iza stakla) i polako prate stvari vani (mali pomaci pogleda svakih 0,7-1,6 s, glava za njima
    malo). Ide preko disanja (ključeve glave u svom trajanju zamijeni). vrati: na kraju glava natrag. Vrati završni kadar."""
    import random
    rnd = random.Random(seed * 1000 + int(korijen.get("broj", 0)) + 53)
    rig = rig_od(korijen); g = rig.pose.bones["glava"]; g.rotation_mode = "XYZ"; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina)
    if tocka is None:
        w, van = najblizi_pogled(korijen); tocka = w + van * daleko * KT.MJ
        bok = Vector((-van.y, van.x, 0))
    else:
        tocka = Vector(tocka); bok = Vector((1, 0, 0))
    scn.frame_set(kadar); r0 = g.rotation_euler.copy()
    scn.frame_set(k1); r1 = g.rotation_euler.copy()
    _ocisti(rig, ("glava",), kadar + 1, k1 - 1)
    g.rotation_euler = r0; g.keyframe_insert("rotation_euler", frame=kadar)
    ulaz = _kadrovi(0.6, brzina); izlaz = _kadrovi(0.6, brzina) if vrati else 0
    f = kadar + ulaz; t = tocka.copy()
    while f < k1 - izlaz:
        scn.frame_set(f); gledaj(korijen, t, glava=glava, najvise=45.0)
        g.keyframe_insert("rotation_euler", frame=f); lik3_lice.pogled_u(rig, t, kadar=f)
        f += _kadrovi(rnd.uniform(0.7, 1.6), brzina)
        t = tocka + bok * rnd.uniform(-1.2, 1.2) * KT.MJ + Vector((0, 0, rnd.uniform(-0.3, 0.4) * KT.MJ))
    if vrati:
        scn.frame_set(k1 - izlaz); gledaj(korijen, t, glava=glava, najvise=45.0); g.keyframe_insert("rotation_euler", frame=k1 - izlaz)
        g.rotation_euler = r1; g.keyframe_insert("rotation_euler", frame=k1); lik3_lice.pogled(rig, 0, 0, kadar=k1)
    scn.frame_set(kadar)
    return k1


# ---------------- drugi set: A31 vuče kovčeg na kotačićima ----------------
def vuci_kofer(korijen, kofer, k0, k1, ruka="R", nagib=40.0, povecanje=None, saka_postoji=False):
    """A31: kovčeg (instanca AE_KoferKotaci, KT_Hvat + KT_Kotaci) vuče se iza lika: šaka 'ruka' drži ručku malo
    iza i sa strane bedra, kovčeg je nagnut (nagib ° od okomice) i kotačići su u svakom kadru na tlu. Pozvati POSLIJE
    hoda (hoda(..., zauzeta=ruka)) - za svaki kadar k0..k1 postavi šaku i kovčeg. povecanje: None = kovčeg toliko
    velik da ga lik drži pod zadanim nagibom (stilizirano, 0,45-1,0). saka_postoji: šaku ne postavljaj, kovčeg samo
    prati postojeću (drugi prolaz poslije popravi_sudare). Vrati povećanje."""
    scn = bpy.context.scene; rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones
    _mjere(korijen); a = korijen["ruka"]; r = korijen["m_saka"]; sx = 1 if ruka == "L" else -1
    rame = b["nadlaktica_" + ruka].head_local
    saka = Vector((rame.x + sx * 0.12 * a, rame.y + 0.32 * a, rame.z - 0.86 * a))    # malo iza i sa strane
    k = kofer.instance_collection
    kt = {t["kt"]: t.matrix_world.translation.copy() for t in k.all_objects if "kt" in t}
    hv, kot = kt["Hvat"] - k.instance_offset, kt["Kotaci"] - k.instance_offset   # prostor kolekcije (×MJ kod kontakata)
    r_kot = 0.035 * KT.MJ
    scn.frame_set(k0); _osvjezi()
    Mw = korijen.matrix_world
    if povecanje is None:
        hw = (Mw @ saka).z - AN_tlo(Mw @ saka, kofer)
        L1 = (hv - kot).length                                         # duljina kovčega od kotača do ručke (pov = 1)
        povecanje = max(0.45, min(1.0, (hw - r_kot) / (math.cos(math.radians(nagib)) * L1)))
    kofer.rotation_mode = "QUATERNION"
    for f in range(k0, k1 + 1):
        scn.frame_set(f); _osvjezi(); Mw = korijen.matrix_world
        if not saka_postoji:
            _kost_na(rig, "IK_saka_" + ruka, saka); pbs["IK_saka_" + ruka].keyframe_insert("location", frame=f)
        _osvjezi(); H = rig.matrix_world @ pbs["IK_saka_" + ruka].head      # ručka u šaci
        naprijed = Mw.to_3x3() @ Vector((0, -1, 0)); naprijed.z = 0; naprijed.normalize()
        L = (hv - kot).length * povecanje / KT.MJ * KT.MJ
        zk = None
        for _ in range(3):                                            # kotači na tlu iza lika
            h = H.z - ((zk if zk is not None else AN_tlo(H - naprijed * 0.3 * L, kofer)) + r_kot * povecanje)
            c = max(-1.0, min(1.0, h / L)); dh = L * math.sqrt(1 - c * c)
            W = H - naprijed * dh; zk = AN_tlo(W, kofer)
        W = H - naprijed * dh; W.z = zk + r_kot * povecanje
        z = (H - W).normalized(); x = naprijed.cross(Vector((0, 0, 1))).normalized(); y = z.cross(x)
        R3 = Matrix((x, y, z)).transposed()
        S = povecanje
        kofer.matrix_world = Matrix.Translation(W - R3 @ (kot * S)) @ R3.to_4x4() @ Matrix.Scale(S, 4)
        kofer.keyframe_insert("location", frame=f); kofer.keyframe_insert("rotation_quaternion", frame=f); kofer.keyframe_insert("scale", frame=f)
    _postavi_stanje(korijen, **{ruka: "kofer"})
    scn.frame_set(k0)
    return round(povecanje, 2)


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


# ---------- A45 skakanje: samo zamah i doskok, bez leta (V-06) ----------
def skok_zamah(korijen, kadar, trajanje=0.9, brzina=1.0, intenzitet=1.0):
    """A45 (faza zamaha): koljena se saviju, ruke idu natrag, pa naprijed i gore, trup se nagne naprijed; završi na vrhu
    zamaha (tu ide rez - let se ne animira). Stopala stoje. Ruke moraju biti prazne. Vrati završni kadar (vrh zamaha)."""
    _trazi(korijen, tijelo="stoji", L="prazno", R="prazno", ime="skok_zamah")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); i = intenzitet
    noga = _duljina_noge(korijen); a = korijen["ruka"]
    t_rest = b["tijelo"].head_local.copy(); M_rest = b["tijelo"].matrix_local
    sake = {x: b["IK_saka_" + x].head_local.copy() for x in ("L", "R")}
    kosti = ("tijelo", "glava", "IK_saka_L", "IK_saka_R")
    scn.frame_set(kadar); poc = _snimak(rig, kosti); gr0 = poc["glava"][1]
    _ocisti(rig, kosti, kadar, k1 + 1); _postavi(rig, poc, kadar)
    g = pbs["glava"]
    #          t    spust (noga) nagib  ruke: natrag (+y), gore (udio ruke) - u prostoru trupa
    for t, dz, kut, ry, rz in ((0.45, -0.16, 20.0, 0.40, 0.10), (0.78, -0.09, 12.0, -0.45, 0.45), (1.0, -0.03, 6.0, -0.30, 0.80)):
        f = round(kadar + t * (k1 - kadar))
        _kost_na(rig, "tijelo", t_rest + Vector((0, 0, dz * i * noga)), Matrix.Rotation(math.radians(kut * i), 3, "X")); _osvjezi()
        _kljucaj(pbs["tijelo"], f)
        M = pbs["tijelo"].matrix @ M_rest.inverted()
        for x, sx in (("L", 1), ("R", -1)):
            _saka_na(rig, x, M @ (sake[x] + Vector((sx * 0.06 * a, ry * a * i, rz * a * i))), f)
        g.rotation_euler = (gr0.x - math.radians(0.8 * kut * i), gr0.y, gr0.z); g.keyframe_insert("rotation_euler", frame=f)
    lik3_lice.izraz(rig, "neutralan", kadar=kadar); lik3_lice.obrve(rig, -0.35, -0.3, kadar=round(kadar + 0.4 * (k1 - kadar)))
    lik3_lice.usta(rig, "ravna", 1.0, kadar=round(kadar + 0.4 * (k1 - kadar)))
    scn.frame_set(kadar)
    return k1


def skok_doskok(korijen, kadar, trajanje=1.0, brzina=1.0, raskorak=1.0, intenzitet=1.0):
    """A45 (faza doskoka): korijen je već na mjestu doskoka (postavlja ga pozivatelj, iza reza). Na kadru: stopala u
    raskoraku (lijevo naprijed), koljena savijena, ruke raširene za ravnotežu; malo se još spusti (amortizira), pa se
    uspravi koliko raskorak dopušta. Stopala ostaju u raskoraku. Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", L="prazno", R="prazno", ime="skok_doskok")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); i = intenzitet
    noga = _duljina_noge(korijen); a = korijen["ruka"]
    t_rest = b["tijelo"].head_local.copy(); M_rest = b["tijelo"].matrix_local
    sake = {x: b["IK_saka_" + x].head_local.copy() for x in ("L", "R")}
    off = {"L": Vector((0.05 * noga, -0.26 * noga * raskorak, 0)), "R": Vector((-0.05 * noga, 0.20 * noga * raskorak, 0))}
    sred = (off["L"] + off["R"]) / 2
    hor = max((off[x] - sred).length for x in off)
    dz_kraj = -(noga - math.sqrt(max(0.0, noga * noga - hor * hor))) / noga - 0.05   # uspravno koliko raskorak dopušta (i mjesta za disanje, A36)
    kosti = KOSTI_TIJELA + ("glava",)
    scn.frame_set(kadar); gr0 = _snimak(rig, ("glava",))["glava"][1]
    _ocisti(rig, kosti, kadar - 1, k1 + 1)
    for x in ("L", "R"):
        _kost_na(rig, "IK_stopalo_" + x, b["IK_stopalo_" + x].head_local + off[x])
        for f in (kadar, k1): _kljucaj(pbs["IK_stopalo_" + x], f)
    g = pbs["glava"]
    #          t     spust  nagib  ruke: van, naprijed, gore (udio ruke)
    for t, dz, kut, rx, ry, rz in ((0.0, -0.17, 16.0, 0.42, -0.10, 0.32), (0.3, -0.21, 20.0, 0.45, -0.05, 0.16),
                                  (0.75, dz_kraj - 0.01, 4.0, 0.10, 0.0, 0.02), (1.0, dz_kraj, 0.0, 0.0, 0.0, 0.0)):
        f = round(kadar + t * (k1 - kadar))
        _kost_na(rig, "tijelo", t_rest + Vector((0, sred.y, dz * i * noga)), Matrix.Rotation(math.radians(kut * i), 3, "X")); _osvjezi()
        _kljucaj(pbs["tijelo"], f)
        M = pbs["tijelo"].matrix @ M_rest.inverted()
        for x, sx in (("L", 1), ("R", -1)):
            _saka_na(rig, x, M @ (sake[x] + Vector((sx * rx * a * i, ry * a * i, rz * a * i))), f)
        g.rotation_euler = (gr0.x - math.radians(0.7 * kut * i), gr0.y, gr0.z); g.keyframe_insert("rotation_euler", frame=f)
    korijen["raskorak"] = raskorak
    scn.frame_set(kadar)
    return k1


# ---------- A179 poseže za predmetom izvan dosega (V-02) ----------
def posegni(korijen, cilj, kadar, trajanje=1.6, ruka=None, ploca=None, brzina=1.0, najvise=None):
    """A179: lik (sjedi ili stoji) poseže za predmetom (cilj, točka u svijetu) izvan dosega: ruka se pruži do kraja
    (0,97 duljine), trup se nagne prema cilju koliko kostur dopušta (sjedi 22°, stoji 15°; os nagiba na dnu trupa /
    u kukovima), šaka zastane i kratko zatreperi (tri titraja), pa ruka klone: ploca = visina ploče stola u svijetu ->
    šaka legne na ploču i ostane na njoj, trup se vrati; bez ploče se ruka vrati. Glava i oči u cilj.
    Vrati (završni kadar, koliko nedostaje u cm svijeta)."""
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    inv = rig.matrix_world.inverted(); sk = rig.matrix_world.to_scale().x
    tc = inv @ Vector(cilj)
    if ruka is None: ruka = "L" if tc.x > 0 else "R"
    _trazi(korijen, **{ruka: "prazno"}, ime="posegni")
    _mjere(korijen)
    a = korijen["ruka"]; r = korijen["m_saka"]; druga = "R" if ruka == "L" else "L"
    sjedi = stanje(korijen)[0] == "sjedi"
    if najvise is None: najvise = 22.0 if sjedi else 15.0
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    kosti = ("tijelo", "glava", "IK_saka_L", "IK_saka_R")
    poc = _snimak(rig, kosti); Mt0 = pbs["tijelo"].matrix.copy(); gr0 = poc["glava"][1]
    sake0 = {x: pbs["IK_saka_" + x].head.copy() for x in ("L", "R")}
    rame0 = pbs["nadlaktica_" + ruka].head.copy()
    pivot = _dno_trupa(korijen) if sjedi else _kukovi(korijen)
    _ocisti(rig, kosti, kadar, k1 + 1); _postavi(rig, poc, kadar)
    h = tc - rame0; hn = Vector((h.x, h.y, 0)); hn = hn.normalized() if hn.length > 1e-6 else Vector((0, -1, 0))
    kx, ky = najvise * max(0.0, -hn.y), 0.5 * najvise * hn.x

    def nagib(udio, ft=None):
        T = _oko_tocke(pivot, _okret(kx * udio, ky * udio)); _tijelo_mat(rig, T @ Mt0, ft); return T
    T = nagib(1.0); rame1 = pbs["nadlaktica_" + ruka].head.copy()
    d = tc - rame1; dist = d.length; d.normalize()
    p = rame1 + d * min(0.97 * a, max(0.0, dist - 1.05 * r))                 # šaka stane prije predmeta
    pz = (inv @ Vector((cilj[0], cilj[1], ploca))).z + r if ploca is not None else None
    if pz is not None: p.z = max(p.z, pz)
    nedostaje = max(0.0, dist - r - 0.97 * a) * sk * 100
    e1 = d.cross(Vector((0, 0, 1))); e1 = e1.normalized() if e1.length > 1e-6 else Vector((1, 0, 0))
    # pruži se
    T = nagib(1.0, f(0.35)); _saka_na(rig, ruka, p, f(0.35)); _saka_na(rig, druga, T @ sake0[druga], f(0.35))
    for j, t in enumerate((0.43, 0.5, 0.57, 0.64, 0.71, 0.78)):               # zatreperi
        zn = 1 if j % 2 == 0 else -1
        _saka_na(rig, ruka, p + e1 * (0.035 * a * zn) + Vector((0, 0, 0.02 * a * (j % 2))), f(t))
    T = nagib(1.0, f(0.78)); _saka_na(rig, druga, T @ sake0[druga], f(0.78))
    # klone
    T = nagib(0.55, f(0.9)); _saka_na(rig, druga, T @ sake0[druga], f(0.9))
    pk = p.copy(); pk.z = pz if pz is not None else p.z - 0.3 * a
    _saka_na(rig, ruka, _do_dosega(pbs["nadlaktica_" + ruka].head, pk, 0.95 * a), f(0.9))
    T = nagib(0.0, f(1.0)); _saka_na(rig, druga, sake0[druga], f(1.0))
    if pz is not None:                                                     # šaka ostane ležati na ploči
        pe = rame0 + hn * 0.8 * a; pe.z = pz
        if (pe - rame0).length > 0.93 * a:
            v = math.sqrt(max(0.0, (0.93 * a) ** 2 - (pz - rame0.z) ** 2)); pe = rame0 + hn * v; pe.z = pz
        _saka_na(rig, ruka, pe, f(1.0))
    else:
        _saka_na(rig, ruka, sake0[ruka], f(1.0))
    g = pbs["glava"]; dg = tc - g.head
    n_ = max(-30.0, min(30.0, 0.6 * math.degrees(math.atan2(-dg.z, max(1e-6, dg.xy.length))) - 0.8 * kx))
    o_ = max(-30.0, min(30.0, 0.6 * math.degrees(math.atan2(dg.x, -dg.y))))
    for t, kim, okr in ((0.0, 0, 0), (0.3, n_, o_), (0.8, n_, o_), (0.92, n_ * 0.5 + 6, o_ * 0.5), (1.0, 4, 0)):
        g.rotation_euler = (gr0.x + math.radians(kim), gr0.y + math.radians(okr), gr0.z); g.keyframe_insert("rotation_euler", frame=f(t))
    lik3_lice.pogled_u(rig, Vector(cilj), kadar=f(0.15)); lik3_lice.pogled_u(rig, Vector(cilj), kadar=f(0.85))
    lik3_lice.pogled(rig, 0.0, 0.0, kadar=f(1.0))
    _lice_osnovno(rig, kadar); lik3_lice.usta(rig, "o", 0.4, kadar=f(0.35)); lik3_lice.obrve(rig, 0.4, 0.5, kadar=f(0.35))
    lik3_lice.usta(rig, "o", 0.4, kadar=f(0.78)); lik3_lice.obrve(rig, 0.4, 0.5, kadar=f(0.78))
    lik3_lice.izraz(rig, "tuzan", kadar=f(0.92)); lik3_lice.izraz(rig, "neutralan", kadar=f(1.0))
    korijen["posegni_ruka"] = ruka
    scn.frame_set(kadar)
    return k1, round(nedostaje, 1)


# ---------- A180 pusti rukohvat, zanjiše se i ponovno uhvati (V-03) ----------
def pusti_stup(korijen, kadar, trajanje=1.5, smjer=None, kut=7.0, korak=0.35, brzina=1.0):
    """A180: lik koji drži stup (drzi_stup) pusti ga i vozilo ga zanjiše: tijelo se zaljulja u smjeru njihanja (smjer:
    vektor u svijetu; None = od stupa prema liku), za kut (°) oko stopala; stopalo na toj strani iskorači pola koraka
    (korak = udio duljine noge), ruke idu u stranu za ravnotežu, pa se ruka vrati točno na stup (doseg 0). Stopalo na
    tlu ne klizi; poslije stoji u novom raskoraku. Vrati završni kadar."""
    _, l, r_ = stanje(korijen)
    ruka = "L" if l == "rukohvat" else ("R" if r_ == "rukohvat" else None)
    if ruka is None: raise GreskaStanja("pusti_stup: nijedna ruka ne drži stup")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    inv = rig.matrix_world.inverted(); noga = _duljina_noge(korijen); a = korijen["ruka"]
    druga = "R" if ruka == "L" else "L"
    kosti = KOSTI_TIJELA + ("glava",)
    poc = _snimak(rig, kosti); Mt0 = pbs["tijelo"].matrix.copy()
    sake0 = {x: pbs["IK_saka_" + x].head.copy() for x in ("L", "R")}
    st0 = {x: pbs["IK_stopalo_" + x].matrix.copy() for x in ("L", "R")}
    stup = bpy.data.objects[korijen["stup"]]; os_ = inv @ KT.kt(stup, "Stup").translation
    if smjer is None: dv = pbs["tijelo"].head - os_
    else: dv = inv.to_3x3() @ Vector((smjer[0], smjer[1], 0))
    dv.z = 0; dv.normalize()
    pivot = (st0["L"].translation + st0["R"].translation) / 2
    kx, ky = -dv.y * kut, dv.x * kut
    iskorak = max(("L", "R"), key=lambda x: st0[x].translation.dot(dv))      # stopalo na strani njihanja
    ostalo = "R" if iskorak == "L" else "L"
    kv = dv * korak * noga
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    _ocisti(rig, kosti, kadar, k1 + 1); _postavi(rig, poc, kadar)

    def tijelo(t, udio, pomak):
        T = _oko_tocke(pivot, _okret(kx * udio, ky * udio), pomak); _tijelo_mat(rig, T @ Mt0, f(t)); return T

    def ravnoteza(x, T, jac):                                             # ruke u stranu za ravnotežu (od ramena), jac 0..1
        rame = pbs["nadlaktica_" + x].head.copy(); sx = 1 if x == "L" else -1
        M = pbs["tijelo"].matrix @ rig.data.bones["tijelo"].matrix_local.inverted()
        mirna = M @ rig.data.bones["IK_saka_" + x].head_local if x == ruka else T @ sake0[x]
        return mirna.lerp(rame + Vector((sx * 0.72 * a, -0.12 * a, -0.28 * a)) - dv * 0.1 * a, jac)
    # pusti
    T = tijelo(0.12, 0.25, dv * 0.01 * noga)
    _saka_na(rig, ruka, sake0[ruka] + (pbs["tijelo"].head - sake0[ruka]).normalized() * 0.1 * a - Vector((0, 0, 0.1 * a)), f(0.12))
    _saka_na(rig, druga, T @ sake0[druga], f(0.12))
    # zaljulja se, ruke za ravnotežu
    T = tijelo(0.4, 1.0, dv * 0.06 * noga)
    for x in ("L", "R"): _saka_na(rig, x, ravnoteza(x, T, 1.0), f(0.4))
    T = tijelo(0.58, 0.45, dv * 0.05 * noga + kv * 0.3)
    for x in ("L", "R"): _saka_na(rig, x, ravnoteza(x, T, 0.6), f(0.58))
    # natrag na stup
    T = tijelo(0.82, 0.0, kv * 0.45); _saka_na(rig, ruka, sake0[ruka], f(0.82)); _saka_na(rig, druga, T @ sake0[druga], f(0.82))
    T = tijelo(1.0, 0.0, kv * 0.4); _saka_na(rig, ruka, sake0[ruka], f(1.0)); _saka_na(rig, druga, T @ sake0[druga], f(1.0))
    # iskorak: stopalo se digne, prenese i spusti (ne klizi dok je na tlu)
    pb = pbs["IK_stopalo_" + iskorak]; pb.rotation_mode = "XYZ"
    for t, u, gore in ((0.3, 0.0, 0.0), (0.43, 0.5, 0.06), (0.56, 1.0, 0.0), (1.0, 1.0, 0.0)):
        pb.matrix = Matrix.Translation(kv * u + Vector((0, 0, gore * noga))) @ st0[iskorak]; _osvjezi(); _kljucaj(pb, f(t))
    pbs["IK_stopalo_" + ostalo].matrix = st0[ostalo]; _osvjezi(); _kljucaj(pbs["IK_stopalo_" + ostalo], f(1.0))
    g = pbs["glava"]; gr0 = poc["glava"][1]
    for t, kim, nag in ((0.0, 0.0, 0.0), (0.4, 6.0, -0.6), (0.82, 0.0, 0.0)):
        g.rotation_euler = (gr0.x + math.radians(kim), gr0.y, gr0.z + math.radians(nag * kut)); g.keyframe_insert("rotation_euler", frame=f(t))
    _lice_osnovno(rig, kadar); lik3_lice.izraz(rig, "iznenadjen", kadar=f(0.25)); lik3_lice.izraz(rig, "iznenadjen", kadar=f(0.6))
    _lice_osnovno(rig, f(1.0))
    lik3_lice.pogled_u(rig, rig.matrix_world @ sake0[ruka], kadar=f(0.55)); lik3_lice.pogled(rig, 0.0, 0.0, kadar=f(1.0))
    scn.frame_set(kadar)
    return k1


# ---------- A181 naginje se u stranu sjedeći (V-12) ----------
def nagni_se_u_stranu(korijen, kadar, strana="L", kut=16.0, trajanje=0.7, do=None, glava=6.0, cilj=None, brzina=1.0):
    """A181: lik koji sjedi nagne trup u stranu (strana lika L/R) oko dna trupa (dno ne klizi po sjedalu), glava se
    nagne još malo (glava, °), ruke idu s trupom; poza se drži do kadra 'do' (None = kraj scene; disanje se u tom
    rasponu briše). cilj: točka u svijetu u koju gleda (npr. ekran pokraj sjenila). Vrati završni kadar nagiba."""
    _trazi(korijen, tijelo="sjedi", ime="nagni_se_u_stranu")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    k1 = kadar + _kadrovi(trajanje, brzina)
    do = max(k1, scn.frame_end if do is None else do)
    kosti = ("tijelo", "glava", "IK_saka_L", "IK_saka_R")
    poc = _snimak(rig, kosti); Mt0 = pbs["tijelo"].matrix.copy(); gr0 = poc["glava"][1]
    sake0 = {x: pbs["IK_saka_" + x].head.copy() for x in ("L", "R")}
    pivot = _dno_trupa(korijen); sx = 1 if strana == "L" else -1
    _ocisti(rig, kosti, kadar, do + 1); _postavi(rig, poc, kadar)
    g = pbs["glava"]
    for fk, udio in ((round(kadar + 0.75 * (k1 - kadar)), 1.08), (k1, 1.0), (do, 1.0)):
        T = _oko_tocke(pivot, _okret(0.0, sx * kut * udio)); _tijelo_mat(rig, T @ Mt0, fk)
        for x in ("L", "R"): _saka_na(rig, x, T @ sake0[x], fk)
        g.rotation_euler = (gr0.x, gr0.y, gr0.z - sx * math.radians(glava * udio)); g.keyframe_insert("rotation_euler", frame=fk)
    if cilj is not None:
        lik3_lice.pogled_u(rig, Vector(cilj), kadar=k1); lik3_lice.pogled_u(rig, Vector(cilj), kadar=do)
    korijen["nagnut"] = strana
    scn.frame_set(kadar)
    return k1


# ---------- A182 baca ili ispušta mali predmet iz šake (V-13) ----------
def _saka_tocka(korijen, ruka):
    """središte kuglice šake u svijetu (kraj podlaktice), trenutni kadar"""
    rig = rig_od(korijen); _osvjezi()
    return rig.matrix_world @ rig.pose.bones["podlaktica_" + ruka].tail


def u_saci(korijen, predmet, k0, k1, ruka="R", smjer=None):
    """predmet (objekt) je u šaci od k0 do k1: ključ položaja na svakom kadru, malo ispred kuglice šake
    (smjer: vektor u svijetu kamo predmet viri; None = naprijed od lika)."""
    scn = bpy.context.scene; rig = rig_od(korijen)
    rb = max(predmet.dimensions) / 2; r = korijen["m_saka"] * rig.matrix_world.to_scale().x
    for fk in range(k0, k1 + 1):
        scn.frame_set(fk); _osvjezi()
        s = Vector(smjer) if smjer is not None else rig.matrix_world.to_3x3() @ Vector((0, -1, 0))
        s = (Vector((s.x, s.y, 0)).normalized() + Vector((0, 0, 0.6))).normalized()
        predmet.location = _saka_tocka(korijen, ruka) + s * (0.55 * r + 0.45 * rb)
        predmet.keyframe_insert("location", frame=fk)


def baci(korijen, predmet, cilj, kadar, trajanje=0.8, ruka="R", zamah=True, odskok=0.3, kotrljanje=0.35, brzina=1.0):
    """A182: lik baci predmet iz šake (zamah podlaktice: šaka natrag uz uho, pa naprijed i gore, otpuštanje, ruka
    nastavi dolje i vrati se uz tijelo) ili ga samo ispusti (zamah=False: šaka se malo digne, predmet padne okomito).
    Predmet je u šaci do otpuštanja, zatim leti po paraboli (brzina se na otpuštanju nastavlja - šaka zadnja dva kadra
    ide istom brzinom), padne u cilj (svijet; z = podloga), odskoči (odskok) i otkotrlja se (kotrljanje, s).
    Vrati (kadar otpuštanja, kadar pada, kadar kraja kotrljanja)."""
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene; fps = _fps()
    scn.frame_set(kadar); _osvjezi()
    inv = rig.matrix_world.inverted(); a = korijen["ruka"]; sx = 1 if ruka == "L" else -1
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    kosti = ("tijelo", "glava", "IK_saka_L", "IK_saka_R")
    poc = _snimak(rig, kosti); s0 = pbs["IK_saka_" + ruka].head.copy(); rame = pbs["nadlaktica_" + ruka].head.copy()
    C = Vector(cilj); tc = inv @ C
    hn = Vector((tc.x - rame.x, tc.y - rame.y, 0)); hn = hn.normalized() if hn.length > 1e-6 else Vector((0, -1, 0))
    rb = max(predmet.dimensions) / 2
    M = pbs["tijelo"].matrix @ b["tijelo"].matrix_local.inverted(); uz = M @ b["IK_saka_" + ruka].head_local
    _ocisti(rig, kosti, kadar, k1 + 1); _postavi(rig, poc, kadar)
    t_tijelo = pbs["tijelo"]; tr0 = poc["tijelo"][1]
    if zamah:
        t_rel = 0.55
        for t, p, kut in ((0.35, rame + Vector((sx * 0.16 * a, 0, 0)) - hn * 0.18 * a + Vector((0, 0, 0.3 * a)), -5.0),
                          (t_rel, rame + hn * 0.8 * a + Vector((0, 0, 0.3 * a)), 6.0),
                          (0.75, rame + hn * 0.72 * a - Vector((0, 0, 0.4 * a)), 8.0), (1.0, uz, 0.0)):
            _saka_na(rig, ruka, _do_dosega(rame, p, 0.95 * a), f(t))
            t_tijelo.rotation_euler = (tr0.x + math.radians(kut), tr0.y, tr0.z); t_tijelo.keyframe_insert("rotation_euler", frame=f(t))
    else:
        t_rel = 0.35
        for t, p in ((t_rel, s0 + Vector((0, 0, 0.04 * a))), (0.65, s0 + Vector((0, 0, 0.04 * a))), (1.0, s0)):
            _saka_na(rig, ruka, p, f(t))
    fr = f(t_rel)
    smjer_w = rig.matrix_world.to_3x3() @ hn
    scn.frame_set(fr); _osvjezi()
    r_w = korijen["m_saka"] * rig.matrix_world.to_scale().x
    s_ = (Vector((smjer_w.x, smjer_w.y, 0)).normalized() + Vector((0, 0, 0.6))).normalized(); odmak = s_ * (0.55 * r_w + 0.45 * rb)
    P0 = _saka_tocka(korijen, ruka) + odmak
    g = Vector((0, 0, -GRAVITACIJA))
    if zamah:                                                              # najmanja brzina koja pogađa cilj
        naj = None
        for i in range(5, 61):
            T = i * 0.025
            v = Vector(((C.x - P0.x) / T, (C.y - P0.y) / T, (C.z + rb - P0.z + 0.5 * GRAVITACIJA * T * T) / T))
            if naj is None or v.length < naj[1].length: naj = (T, v)
        v0 = naj[1]
        for k in (2, 1):                                                   # šaka zadnja dva kadra ide brzinom predmeta
            scn.frame_set(fr - k); _osvjezi(); rm = pbs["nadlaktica_" + ruka].head.copy()
            _saka_na(rig, ruka, _do_dosega(rm, inv @ (P0 - v0 * k / fps - odmak), 0.95 * a), fr - k)
        scn.frame_set(fr + 1); _osvjezi()
        _saka_na(rig, ruka, _do_dosega(pbs["nadlaktica_" + ruka].head, inv @ (P0 + v0 * 0.6 / fps - odmak), 0.95 * a), fr + 1)
    else:
        v0 = Vector((0, 0, 0)); C = Vector((P0.x, P0.y, C.z))
    u_saci(korijen, predmet, kadar, fr, ruka, smjer_w)
    # let, pad, odskok, kotrljanje (ključ na svakom kadru)
    predmet.rotation_mode = "QUATERNION"; q = predmet.rotation_quaternion.copy()
    putanja = []
    t = 0.0; dno = C.z + rb
    while True:                                                            # let do podloge
        t += 1.0 / fps; Pn = P0 + v0 * t + 0.5 * g * t * t
        if Pn.z <= dno:
            v = Vector((v0.x, v0.y, v0.z - GRAVITACIJA * t)); putanja.append(Vector((Pn.x, Pn.y, dno))); break
        putanja.append(Pn)
    f_pad = fr + len(putanja)
    vb = Vector((v.x * 0.5, v.y * 0.5, abs(v.z) * odskok)); P1 = putanja[-1]
    if vb.z > 0.05:
        tb = 2 * vb.z / GRAVITACIJA
        for k in range(1, max(1, round(tb * fps)) + 1):
            tt = k / fps; Pn = P1 + vb * tt + 0.5 * g * tt * tt; Pn.z = max(dno, Pn.z); putanja.append(Pn)
    P2 = putanja[-1]; vr = Vector((vb.x, vb.y, 0)); brz = vr.length * 0.8
    if brz > 1e-3 and kotrljanje > 0:
        n = max(1, round(2 * kotrljanje * fps)); smj = vr.normalized()
        for k in range(1, n + 1):
            u = k / n; put = brz * 2 * kotrljanje * (u - 0.5 * u * u)           # jednoliko usporava do 0
            putanja.append(P2 + smj * put)
    zadnja = P0
    for k, Pn in enumerate(putanja):
        fk = fr + 1 + k
        d = Pn - zadnja
        if d.length > 1e-6:
            os_ = Vector((0, 0, 1)).cross(d) if Pn.z <= dno + 1e-4 else Vector((1, 0.3, 0.2))
            if os_.length > 1e-6: q = Quaternion(os_.normalized(), d.length / max(1e-4, rb)) @ q
        predmet.location = Pn; predmet.rotation_quaternion = q
        predmet.keyframe_insert("location", frame=fk); predmet.keyframe_insert("rotation_quaternion", frame=fk)
        zadnja = Pn
    lik3_lice.pogled_u(rig, Vector(cilj), kadar=kadar); lik3_lice.pogled_u(rig, Vector(cilj), kadar=f(0.9))
    _postavi_stanje(korijen, **{ruka: "prazno"})
    scn.frame_set(kadar)
    return fr, f_pad, fr + len(putanja)


# ---------- A183 hoda po pokretnoj traci (V-17) ----------
def pomakni_s_trakom(korijen, k0, k1, brzina, smjer, objekti=()):
    """korijen (i objekti) putuju s pokretnom trakom od k0 do k1: brzina u m/s svijeta, smjer = vektor trake u svijetu.
    Ključ na svakom kadru = dosadašnji položaj + put trake od k0. Za lik koji samo stoji na traci (A01) i za A183.
    Ključevi korijena poslije k1 ne dobivaju pomak: jedan poziv neka pokrije cijelo vrijeme na traci."""
    scn = bpy.context.scene; fps = _fps(); d = Vector((smjer[0], smjer[1], 0)).normalized()
    obj = [korijen] + list(objekti); stari = {}
    for fk in range(k0, k1 + 1):
        scn.frame_set(fk); stari[fk] = [o.location.copy() for o in obj]
    for fk, pp in stari.items():
        for o, p in zip(obj, pp):
            o.location = p + d * brzina * (fk - k0) / fps; o.keyframe_insert("location", frame=fk)
    scn.frame_set(k0)
    return k1


def hoda_na_traci(korijen, kadar, trajanje, traka, smjer, brzina=1.0, **kw):
    """A183: lik hoda po pokretnoj traci. smjer = kamo lik hoda (svijet), traka = brzina trake u m/s svijeta (traka ide
    suprotno). Hod se izračuna kao A02 po ravnom putu (brzina hoda × trajanje), a onda cijeli lik (korijen; stopala su u
    prostoru korijena) putuje s trakom: oslonjeno stopalo ide zajedno sa spojem trake. Brzina trake = brzina hoda ->
    lik u svijetu stoji na mjestu. Vrati završni kadar (stopala jedno uz drugo; dalje pomakni_s_trakom)."""
    _mjere(korijen)
    scn = bpy.context.scene; scn.frame_set(kadar)
    d = Vector((smjer[0], smjer[1], 0)).normalized()
    v = kw.get("brzina_hoda", 0.8) * KT.MJ * brzina
    P0 = korijen.matrix_world.translation.copy()
    kraj = hoda(korijen, [P0, P0 + d * v * trajanje], kadar, brzina=brzina, **kw)
    pomakni_s_trakom(korijen, kadar, kraj, traka, -d)
    return kraj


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


def pritisni_poklopac(korijen, poklopac, kadar, trajanje=1.1, brzina=1.0):
    """A184: lik stoji pred otvorenim kovčegom i zatvara ga podlakticama. poklopac = objekt s ishodištem u šarki,
    zakret oko lokalne osi x (0 = zatvoreno); na kadru je otvoren. Šake (kuglice na kraju podlaktica) legnu na poklopac
    blizu prednjeg ruba, trup se nagne naprijed (najmanji nagib s kojim ramena dosežu zatvoreni poklopac), poklopac se
    spušta zajedno s podlakticama (ključ na svakom kadru, doseg 0) i ostaje pritisnut. Ruke prazne -> 'poklopac'.
    Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", L="prazno", R="prazno", ime="pritisni_poklopac")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    a = korijen["ruka"]; noga = _duljina_noge(korijen)
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    poklopac.rotation_mode = "XYZ"; kut0 = poklopac.rotation_euler.x
    kosti = ("tijelo", "glava", "IK_saka_L", "IK_saka_R")
    poc = _snimak(rig, kosti); Mt0 = pbs["tijelo"].matrix.copy(); gr0 = poc["glava"][1]
    pivot = _kukovi(korijen)

    def nagib_za(sake):
        for kut in range(0, 50):
            for dz in (0.0, -0.03, -0.06):
                _tijelo_mat(rig, _oko_tocke(pivot, _okret(kut), Vector((0, 0, dz * noga))) @ Mt0)
                if all((pbs["nadlaktica_" + x].head - sake[x]).length <= 0.93 * a for x in ("L", "R")): return kut, dz
        return 49, -0.06
    S0 = _sake_na_poklopcu(korijen, poklopac, kut0); n0 = nagib_za(S0)
    S1 = _sake_na_poklopcu(korijen, poklopac, 0.0); n1 = nagib_za(S1)
    n1 = (max(n1[0], n0[0]), min(n1[1], n0[1]))
    _ocisti(rig, kosti, kadar, k1 + 1); _postavi(rig, poc, kadar)
    _ocisti(poklopac, None, kadar, k1 + 1); poklopac.rotation_euler.x = kut0; poklopac.keyframe_insert("rotation_euler", frame=kadar)
    # šake na otvoreni poklopac
    _tijelo_mat(rig, _oko_tocke(pivot, _okret(n0[0]), Vector((0, 0, n0[1] * noga))) @ Mt0, f(0.3))
    S = _sake_na_poklopcu(korijen, poklopac, kut0)
    for x in ("L", "R"): _saka_na(rig, x, S[x], f(0.3))
    poklopac.keyframe_insert("rotation_euler", frame=f(0.3))
    # pritisak: poklopac i podlaktice zajedno
    fa, fb = f(0.3), f(0.85)
    for fk in range(fa + 1, fb + 1):
        u = (fk - fa) / (fb - fa); u = u * u * (3 - 2 * u)
        kut = kut0 * (1 - u)
        _tijelo_mat(rig, _oko_tocke(pivot, _okret(n0[0] + (n1[0] - n0[0]) * u), Vector((0, 0, (n0[1] + (n1[1] - n0[1]) * u) * noga))) @ Mt0, fk)
        S = _sake_na_poklopcu(korijen, poklopac, kut)
        for x in ("L", "R"): _saka_na(rig, x, S[x], fk)
        poklopac.keyframe_insert("rotation_euler", frame=fk)
    _tijelo_mat(rig, _oko_tocke(pivot, _okret(n1[0] + 2.0), Vector((0, 0, n1[1] * noga))) @ Mt0, k1)
    S = _sake_na_poklopcu(korijen, poklopac, 0.0)
    for x in ("L", "R"): _saka_na(rig, x, S[x], k1)
    poklopac.keyframe_insert("rotation_euler", frame=k1)
    g = pbs["glava"]
    for t, kim in ((0.0, 0.0), (0.3, 10.0), (1.0, 8.0)):
        g.rotation_euler = (gr0.x + math.radians(kim), gr0.y, gr0.z); g.keyframe_insert("rotation_euler", frame=f(t))
    _lice_osnovno(rig, kadar); lik3_lice.obrve(rig, -0.5, -0.5, kadar=f(0.35)); lik3_lice.usta(rig, "ravna", 1.0, kadar=f(0.35))
    lik3_lice.pogled_u(rig, poklopac.matrix_world.translation, kadar=f(0.2))
    _postavi_stanje(korijen, L="poklopac", R="poklopac")
    korijen["poklopac"] = poklopac.name; korijen["poklopac_kut0"] = kut0; korijen["poklopac_nagib"] = list(n1)
    scn.frame_set(kadar)
    return k1


def odskoci_poklopac(korijen, poklopac, kadar, kut=None, trajanje=0.8, brzina=1.0):
    """uz A184: pritisnuti poklopac odskoči (na kut, None = kut prije pritiska) - podlaktice odlete s njim prva tri kadra,
    pa se ruke vrate uz tijelo; trup se trgne unatrag i umiri. Ruke -> prazne. Vrati završni kadar."""
    _trazi(korijen, L="poklopac", R="poklopac", ime="odskoci_poklopac")
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    a = korijen["ruka"]; noga = _duljina_noge(korijen)
    if kut is None: kut = korijen["poklopac_kut0"]
    k1 = kadar + _kadrovi(trajanje, brzina)
    kosti = ("tijelo", "glava", "IK_saka_L", "IK_saka_R")
    poc = _snimak(rig, kosti); Mt = pbs["tijelo"].matrix.copy(); gr0 = poc["glava"][1]
    pivot = _kukovi(korijen); n = korijen.get("poklopac_nagib", [20.0, 0.0])
    Mt0 = _oko_tocke(pivot, _okret(n[0] + 2.0), Vector((0, 0, n[1] * noga))).inverted() @ Mt   # uspravno (prije pritiska)
    _ocisti(rig, kosti, kadar, k1 + 1); _postavi(rig, poc, kadar)
    _ocisti(poklopac, None, kadar, k1 + 1); poklopac.rotation_euler.x = 0.0; poklopac.keyframe_insert("rotation_euler", frame=kadar)
    for fk, u in ((kadar + 2, 0.55), (kadar + 3, 0.85), (kadar + 5, 1.08), (kadar + 8, 0.97), (kadar + 11, 1.0)):
        S = _sake_na_poklopcu(korijen, poklopac, kut * u)
        poklopac.keyframe_insert("rotation_euler", frame=fk)
        if fk <= kadar + 2:                                               # podlaktice odlete s poklopcem (dok ga doseže)
            for x in ("L", "R"): _saka_na(rig, x, S[x], fk)
    M = lambda T: T @ Mt0 @ b["tijelo"].matrix_local.inverted()
    T = _oko_tocke(pivot, _okret(-7.0)); _tijelo_mat(rig, T @ Mt0, kadar + 6)
    for x, sx in (("L", 1), ("R", -1)):
        _saka_na(rig, x, M(T) @ (b["IK_saka_" + x].head_local + Vector((sx * 0.2 * a, 0.1 * a, 0.35 * a))), kadar + 6)
    T = _oko_tocke(pivot, _okret(1.5)); _tijelo_mat(rig, T @ Mt0, round(kadar + 0.7 * (k1 - kadar)))
    T = _oko_tocke(pivot, _okret(0.0)); _tijelo_mat(rig, T @ Mt0, k1)
    for x in ("L", "R"): _saka_na(rig, x, M(T) @ b["IK_saka_" + x].head_local, k1)
    g = pbs["glava"]
    for fk, kim in ((kadar, gr0.x), (kadar + 6, gr0.x - math.radians(12)), (k1, gr0.x - math.radians(4))):
        g.rotation_euler = (kim, gr0.y, gr0.z); g.keyframe_insert("rotation_euler", frame=fk)
    lik3_lice.izraz(rig, "iznenadjen", kadar=kadar + 2); lik3_lice.izraz(rig, "iznenadjen", kadar=k1 - 4)
    _postavi_stanje(korijen, L="prazno", R="prazno")
    scn.frame_set(kadar)
    return k1


# ---------- potpis lika 104: pojačani spori treptaj (V-00a, prijedlog) ----------
def spori_treptaj(korijen, kadar, kim=7.0, nagni=6.0):
    """potpis lika 104 (pojačano, V-00a): oko zatvoreno 8 sličica, obrve opuštene dolje, glava se malo nagne i kimne,
    osmijeh, pa zadovoljan izraz - čita se i u srednjem planu na mobitelu. Vrati završni kadar."""
    rig = rig_od(korijen); g = rig.pose.bones["glava"]; g.rotation_mode = "XYZ"; scn = bpy.context.scene
    scn.frame_set(kadar); gr0 = g.rotation_euler.copy(); _ocisti(rig, ("glava",), kadar, kadar + 30)
    lik3_lice.izraz(rig, "neutralan", kadar=kadar)
    for fk, t in ((kadar, 0.0), (kadar + 7, 1.0), (kadar + 15, 1.0), (kadar + 22, 0.0)): lik3_lice.treptaj(rig, t, kadar=fk)
    for fk, v in ((kadar, 0.0), (kadar + 7, -0.45), (kadar + 15, -0.45), (kadar + 22, 0.1)): lik3_lice.obrve(rig, v, 0.0, kadar=fk)
    for fk, k, n in ((kadar, 0, 0), (kadar + 9, kim, nagni), (kadar + 15, kim, nagni), (kadar + 30, 0, 0)):
        g.rotation_euler = (gr0.x + math.radians(k), gr0.y, gr0.z + math.radians(n)); g.keyframe_insert("rotation_euler", frame=fk)
    lik3_lice.usta(rig, "osmijeh", 1.0, kadar=kadar + 7); lik3_lice.izraz(rig, "zadovoljan", kadar=kadar + 22)
    return kadar + 30


# ---------------- četvrti set (19. 12., Video-Sprint): trzaj pri kočenju (V-02) ----------------
def _profil(t, tocke):
    """glatka krivulja kroz (vrijeme, vrijednost) točke - smoothstep među susjednima"""
    if t <= tocke[0][0]: return tocke[0][1]
    for (t0, v0), (t1, v1) in zip(tocke, tocke[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0); u = u * u * (3 - 2 * u)
            return v0 + (v1 - v0) * u
    return tocke[-1][1]


def trzaj(korijen, kadar, smjer="naprijed", jacina=1.0, trajanje=0.9):
    """A16/A01 parametar: trzaj vozila pri kočenju ili kretanju. Trup se trgne (oko kukova) u smjeru 'naprijed' (lik
    pada prema licu - sjedi u smjeru vožnje) ili 'natrag' (pritisne ga u naslon), prebaci se i umiri; glava kasni
    i ode malo dalje (bič). Radi preko postojećih ključeva (disi, njihanje): sve poslije trzaja ostaje. Šake ostaju
    gdje jesu (krilo, stol, stup). Ključevi na svakoj sličici za tijelo i glavu. Vrati završni kadar."""
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    t, g = pbs["tijelo"], pbs["glava"]
    for pb in (t, g): pb.rotation_mode = "XYZ"
    k1 = kadar + _kadrovi(trajanje)
    zn = 1.0 if smjer == "naprijed" else -1.0
    A = 9.0 * jacina * (1.0 if zn > 0 else 0.45)                           # naslon zaustavi trup natrag
    G = 6.0 * jacina                                                       # glava: bič
    tocke = [(0.0, 0.0), (0.10, 0.55), (0.20, 1.0), (0.42, -0.32), (0.66, 0.1), (0.9, 0.0)]
    s_ = trajanje / 0.9
    baza = {}
    for f in range(kadar, k1 + 1):
        scn.frame_set(f); baza[f] = (t.matrix.copy(), g.rotation_euler.copy())
    for f in range(kadar, k1 + 1):
        sek = (f - kadar) / _fps() / s_
        kut = zn * A * _profil(sek, tocke)
        M = baza[f][0]; R3 = Matrix.Rotation(math.radians(kut), 3, "X") @ M.to_3x3()
        m = R3.to_4x4(); m.translation = M.translation; t.matrix = m
        t.keyframe_insert("rotation_euler", frame=f)
        gk = zn * G * _profil(max(0.0, sek - 0.07), tocke)
        e = baza[f][1]; g.rotation_euler = (e.x + math.radians(gk), e.y, e.z)
        g.keyframe_insert("rotation_euler", frame=f)
    return k1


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


def odmakni_se_od_stola(korijen, stol, kadar, trajanje=0.6, zazor=0.06, najvise=0.9, dodatno=0.0):
    """sjedeći lik se zajedno sa stolicom odmakne od stola (smjer stol -> stolica) toliko da lik koji stoji pred
    sjedalom (stani_pred, kraj A05b) trbuhom bude izvan ploče stola za zazor. Zatim ustaje. Vrati završni kadar;
    korijen['odmak_ustajanje'] = pomak (m)."""
    _trazi(korijen, tijelo="sjedi", ime="odmakni_se_od_stola")
    ime, mjesto = korijen["sjedalo"].rsplit(":", 1); stolica = bpy.data.objects[ime]; mjesto = int(mjesto)
    bpy.context.scene.frame_set(kadar)
    x0, x1, y0, y1, vrh = _ploca_stola(stol)
    smjer = _smjer_od_stola(stolica, stol)
    pred, kut = tocka_pred(korijen, stolica, mjesto)
    sk = rig_od(korijen).matrix_world.to_scale().x
    trbuh = pred + Matrix.Rotation(kut, 3, "Z") @ Vector((0, -abs(korijen["m_sprijeda"]) * sk, 0))
    d = 0.0
    while d < najvise:
        p = trbuh + smjer * d
        if not (x0 - zazor <= p.x <= x1 + zazor and y0 - zazor <= p.y <= y1 + zazor): break
        d += 0.01
    d += dodatno                                                            # dodatno: mjesto i za sljedećeg lika (sjedanje s nagibom)
    korijen["odmak_ustajanje"] = round(d, 3)
    if d < 0.005: return kadar
    return _pomakni_sa_stolicom(korijen, stolica, kadar, trajanje, smjer * d)


def primakni_se_stolu(korijen, stol, kadar, trajanje=0.6, korak=0.01, najvise=0.9):
    """nakon sjedanja (A05a) na odmaknutu stolicu: lik se zajedno sa stolicom primakne stolu dok ga ne bi dirnuo
    (trup / glava pod rubom ploče, koljena u ploči). Isti put natrag = odmakni_se_od_stola. Vrati završni kadar;
    korijen['primak'] = pomak (m)."""
    _trazi(korijen, tijelo="sjedi", ime="primakni_se_stolu")
    ime, _ = korijen["sjedalo"].rsplit(":", 1); stolica = bpy.data.objects[ime]
    bpy.context.scene.frame_set(kadar)
    smjer = _smjer_od_stola(stolica, stol)
    k0, s0 = korijen.location.copy(), stolica.location.copy(); d = 0.0
    while d < najvise:
        korijen.location = k0 - smjer * (d + korak); stolica.location = s0 - smjer * (d + korak)
        if _dira_stol(korijen, stol): break
        d += korak
    korijen.location, stolica.location = k0, s0; _osvjezi()
    korijen["primak"] = round(d, 3); korijen["stol"] = stol.name
    if d < 0.005: return kadar
    return _pomakni_sa_stolicom(korijen, stolica, kadar, trajanje, -smjer * d)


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


def _stopala_sad(korijen, f):
    """položaj gležnjeva (glava IK_stopalo) u svijetu na kadru f i njihova visina iznad korijena"""
    rig = rig_od(korijen); bpy.context.scene.frame_set(f); _osvjezi()
    p = {s: rig.matrix_world @ rig.pose.bones["IK_stopalo_" + s].head for s in "LR"}
    return p, {s: p[s].z - korijen.matrix_world.translation.z for s in "LR"}


def _korijen_na(korijen, loc, f):
    korijen.location = Vector(loc); korijen.keyframe_insert("location", frame=f); korijen.keyframe_insert("rotation_euler", frame=f)


def _drzanje(korijen, predmet):
    """točka držanja ispred trupa (svijet) i pola širine predmeta po osi lijevo"""
    rig = rig_od(korijen); _osvjezi()
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen)
    bb = [predmet.matrix_world @ Vector(c) for c in predmet.bound_box]
    sir = max(abs((p - predmet.matrix_world.translation).dot(l)) for p in bb)
    dub = max(abs((p - predmet.matrix_world.translation).dot(n)) for p in bb)
    trup = rig.matrix_world @ rig.pose.bones["tijelo"].head
    c = korijen.matrix_world.translation + n * (abs(korijen.get("m_sprijeda", -0.12)) * rig.matrix_world.to_scale().x + dub + 0.03)
    c.z = trup.z + 0.02
    return c, sir, dub


def _predmet_za_sakama(korijen, predmet, f0, f1, pomak):
    rig = rig_od(korijen); scn = bpy.context.scene
    for f in range(f0, f1 + 1):
        scn.frame_set(f); _osvjezi()
        sr = (rig.matrix_world @ rig.pose.bones["IK_saka_L"].head + rig.matrix_world @ rig.pose.bones["IK_saka_R"].head) / 2
        predmet.location = sr + pomak; predmet.keyframe_insert("location", frame=f)


def podigni_predmet(korijen, predmet, kadar, trajanje=1.1):
    """A147: lik stoji licem prema predmetu na tlu, sagne se (trup naprijed i dolje), uhvati ga šakama sa strana i digne
    pred trbuh. Predmet ostaje u rukama (korijen['drzi'] = ime, korijen['drzi_pomak']). Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje)
    f0, f1, f2, f3 = kadar, kadar + int(T * 0.4), kadar + int(T * 0.55), kadar + T
    _ocisti(rig, KOSTI_TIJELA, f0, f3); scn.frame_set(f0); kljuc(korijen, f0)
    l = _lijevo_lika(korijen); c0 = predmet.matrix_world.translation.copy()
    bb = [predmet.matrix_world @ Vector(c) for c in predmet.bound_box]
    sir = max(abs((p - c0).dot(l)) for p in bb); h = max(p.z for p in bb) - c0.z
    hvat = c0 + Vector((0, 0, h * 0.5))
    for f in (f1, f2):
        _tijelo_poza(korijen, f, naprijed=35, dz=-0.3)
        _saka_svijet(korijen, "L", hvat + l * (sir + 0.01), f, najvise=1.0); _saka_svijet(korijen, "R", hvat - l * (sir + 0.01), f, najvise=1.0)
    _tijelo_poza(korijen, f3, 0.0, 0.0)
    scn.frame_set(f3); c, sir, dub = _drzanje(korijen, predmet)
    _saka_svijet(korijen, "L", c + l * (sir + 0.01), f3, najvise=1.0); _saka_svijet(korijen, "R", c - l * (sir + 0.01), f3, najvise=1.0)
    predmet.keyframe_insert("location", frame=f2)
    scn.frame_set(f2); _osvjezi()
    sr = (rig.matrix_world @ rig.pose.bones["IK_saka_L"].head + rig.matrix_world @ rig.pose.bones["IK_saka_R"].head) / 2
    pomak = predmet.location - sr
    _predmet_za_sakama(korijen, predmet, f2 + 1, f3, pomak)
    korijen["drzi"] = predmet.name; korijen["drzi_pomak"] = list(pomak)
    _postavi_stanje(korijen, L="predmet", R="predmet")
    return f3


def nosi_predmet(korijen, predmet, f0, f1):
    """A146: predmet u objema rukama pred trbuhom od f0 do f1 (i dok lik hoda ili se okreće - hodati s njihanje_ruku=0).
    Poziva se NAKON hoda/okreta u tom rasponu."""
    rig = rig_od(korijen); scn = bpy.context.scene; l = None
    for f in range(f0, f1 + 1):
        scn.frame_set(f); c, sir, dub = _drzanje(korijen, predmet); l = _lijevo_lika(korijen)
        _saka_svijet(korijen, "L", c + l * (sir + 0.01), f, najvise=1.0); _saka_svijet(korijen, "R", c - l * (sir + 0.01), f, najvise=1.0)
    _predmet_za_sakama(korijen, predmet, f0, f1, Vector(korijen.get("drzi_pomak", (0, 0, 0))))
    return f1


def spusti_predmet(korijen, predmet, cilj, kadar, trajanje=1.1):
    """A148: predmet iz ruku na cilj (svijet: sredina dna predmeta; tlo ili vrh druge kutije); sagne se koliko treba,
    pusti, uspravi se, ruke uz tijelo. Vrati završni kadar."""
    scn = bpy.context.scene; T = _kadrovi(trajanje); rig = rig_od(korijen)
    f0, f1, f2 = kadar, kadar + int(T * 0.55), kadar + T
    _ocisti(rig, KOSTI_TIJELA, f0, f2); scn.frame_set(f0); kljuc(korijen, f0)
    p0 = predmet.matrix_world.translation.copy(); cilj = Vector(cilj)
    nisko = max(0.0, min(1.0, (p0.z - cilj.z) / max(0.05, _duljina_noge(korijen))))
    l = _lijevo_lika(korijen)
    bb = [predmet.matrix_world @ Vector(c) for c in predmet.bound_box]
    sir = max(abs((p - p0).dot(l)) for p in bb); h = max(p.z for p in bb) - p0.z
    _tijelo_poza(korijen, f1, naprijed=10 + 30 * nisko, dz=-0.3 * nisko)
    for f in range(f0 + 1, f1 + 1):                                     # predmet po luku do cilja, šake na njemu
        t = (f - f0) / (f1 - f0); t = t * t * (3 - 2 * t)
        p = p0.lerp(cilj, t); p.z += 0.06 * math.sin(math.pi * t)
        predmet.location = p; predmet.keyframe_insert("location", frame=f)
        if f in (f0 + 1, (f0 + f1) // 2, f1):
            hv = p + Vector((0, 0, h * 0.5))
            _saka_svijet(korijen, "L", hv + l * (sir + 0.01), f, najvise=1.0); _saka_svijet(korijen, "R", hv - l * (sir + 0.01), f, najvise=1.0)
    _tijelo_poza(korijen, f2, 0.0, 0.0); _sake_mirno(korijen, f2)
    predmet.location = cilj; predmet.keyframe_insert("location", frame=f2)
    for k in ("drzi", "drzi_pomak"):
        if k in korijen: del korijen[k]
    _postavi_stanje(korijen, L="prazno", R="prazno")
    return f2


def penji_se_na(korijen, vrh, kadar, trajanje=1.6):
    """A185: lik stoji licem prema kutiji i popne se na nju: desna noga gore na rub, ruke se oslone na vrh, trup naprijed,
    odgurne se (korijen gore i naprijed), lijeva noga dođe uz desnu, uspravi se. vrh = točka na gornjoj plohi (svijet)
    gdje lik na kraju stoji. Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); n = _duljina_noge(korijen)
    fs = [kadar + int(T * t) for t in (0.0, 0.25, 0.45, 0.7, 0.85, 1.0)]
    _ocisti(rig, KOSTI_TIJELA, fs[0], fs[-1]); _ocisti(korijen, None, fs[0], fs[-1])
    scn.frame_set(fs[0]); kljuc(korijen, fs[0]); P0 = korijen.matrix_world.translation.copy(); _korijen_na(korijen, P0, fs[0])
    st, vis = _stopala_sad(korijen, fs[0]); vrh = Vector(vrh); fw = _naprijed_lika(korijen)
    o = {s: (st[s] - P0) for s in "LR"}
    for s in "LR": o[s].z = 0
    P1 = Vector((vrh.x, vrh.y, vrh.z)); rub = P0 + fw * max(0.12, (P1 - P0).dot(fw) - 0.12); rub.z = vrh.z
    ruke = P0.lerp(P1, 0.6); ruke.z = vrh.z + 0.01
    l = _lijevo_lika(korijen)
    # 1: desna noga gore (luk iznad ruba)
    _korijen_na(korijen, P0, fs[1]); _stopalo_svijet(korijen, "L", st["L"], fs[1])
    _stopalo_svijet(korijen, "R", rub + o["R"] + Vector((0, 0, vis["R"] + 0.12 * n)), fs[1]); _tijelo_poza(korijen, fs[1], 18, -0.05)
    # 2: desna na vrhu, ruke na vrhu, trup naprijed
    _korijen_na(korijen, P0 + fw * 0.03, fs[2]); _stopalo_svijet(korijen, "L", st["L"], fs[2])
    _stopalo_svijet(korijen, "R", rub + o["R"] + Vector((0, 0, vis["R"])), fs[2]); _tijelo_poza(korijen, fs[2], 30, -0.12)
    for f in (fs[2], fs[3]):
        _saka_svijet(korijen, "L", ruke + l * 0.12, f, najvise=1.0); _saka_svijet(korijen, "R", ruke - l * 0.12, f, najvise=1.0)
    # 3: odgurne se - korijen gore i naprijed, lijeva se odvoji od tla
    P3 = P0.lerp(P1, 0.75); P3.z = P0.z + (vrh.z - P0.z) * 0.85
    _korijen_na(korijen, P3, fs[3]); _stopalo_svijet(korijen, "R", rub + o["R"] + Vector((0, 0, vis["R"])), fs[3])
    _stopalo_svijet(korijen, "L", st["L"].lerp(P1 + o["L"], 0.35) + Vector((0, 0, (vrh.z - P0.z) * 0.6)), fs[3]); _tijelo_poza(korijen, fs[3], 22, -0.08)
    # 4: na vrhu, lijeva u zraku iznad mjesta
    _korijen_na(korijen, P1, fs[4]); _stopalo_svijet(korijen, "R", P1 + o["R"] + Vector((0, 0, vis["R"])), fs[4])
    _stopalo_svijet(korijen, "L", P1 + o["L"] + Vector((0, 0, vis["L"] + 0.08 * n)), fs[4]); _tijelo_poza(korijen, fs[4], 8, 0.0); _sake_mirno(korijen, fs[4])
    # 5: stoji na vrhu
    _korijen_na(korijen, P1, fs[5])
    for s in "LR": _stopalo_svijet(korijen, s, P1 + o[s] + Vector((0, 0, vis[s])), fs[5])
    _tijelo_poza(korijen, fs[5], 0.0, 0.0); _sake_mirno(korijen, fs[5])
    return fs[5]


def sidji_s(korijen, dolje, kadar, trajanje=1.3):
    """A186: lik silazi s kutije unatrag (licem i dalje prema naprijed): desna noga natrag i dolje na tlo, korijen se
    spusti, lijeva dođe uz nju. dolje = točka na tlu (svijet) gdje lik na kraju stoji. Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); n = _duljina_noge(korijen)
    fs = [kadar + int(T * t) for t in (0.0, 0.3, 0.55, 0.8, 1.0)]
    _ocisti(rig, KOSTI_TIJELA, fs[0], fs[-1]); _ocisti(korijen, None, fs[0], fs[-1])
    scn.frame_set(fs[0]); kljuc(korijen, fs[0]); P0 = korijen.matrix_world.translation.copy(); _korijen_na(korijen, P0, fs[0])
    st, vis = _stopala_sad(korijen, fs[0]); P1 = Vector(dolje)
    o = {s: (st[s] - P0) for s in "LR"}
    for s in "LR": o[s].z = 0
    # 1: desna se digne i ide natrag preko ruba
    _korijen_na(korijen, P0, fs[1]); _stopalo_svijet(korijen, "L", st["L"], fs[1])
    _stopalo_svijet(korijen, "R", P0.lerp(P1, 0.5) + o["R"] + Vector((0, 0, vis["R"] + 0.06 * n)), fs[1]); _tijelo_poza(korijen, fs[1], 12, -0.15)
    # 2: desna na tlu, korijen se spusti
    P2 = P0.lerp(P1, 0.6); P2.z = P1.z + (P0.z - P1.z) * 0.35
    _korijen_na(korijen, P2, fs[2]); _stopalo_svijet(korijen, "L", st["L"], fs[2])
    _stopalo_svijet(korijen, "R", P1 + o["R"] + Vector((0, 0, vis["R"])), fs[2]); _tijelo_poza(korijen, fs[2], 15, -0.1)
    # 3: lijeva u zraku
    _korijen_na(korijen, P1, fs[3]); _stopalo_svijet(korijen, "R", P1 + o["R"] + Vector((0, 0, vis["R"])), fs[3])
    _stopalo_svijet(korijen, "L", P1 + o["L"] + Vector((0, 0, vis["L"] + 0.08 * n)), fs[3]); _tijelo_poza(korijen, fs[3], 5, 0.0)
    # 4: stoji na tlu
    _korijen_na(korijen, P1, fs[4])
    for s in "LR": _stopalo_svijet(korijen, s, P1 + o[s] + Vector((0, 0, vis[s])), fs[4])
    _tijelo_poza(korijen, fs[4], 0.0, 0.0)
    return fs[4]


def propni_se(korijen, kadar, trajanje=0.4, do=None, visina=0.05):
    """A187: lik se digne na prste (korijen gore za visinu, gležnjevi ostaju gdje jesu u visini - stopala se nagnu),
    drži do kadra do pa se spusti istim trajanjem. Vrati kadar kraja (spušten)."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje)
    do = do if do is not None else kadar + T + _kadrovi(0.8)
    scn.frame_set(kadar); kljuc(korijen, kadar); P0 = korijen.matrix_world.translation.copy(); _korijen_na(korijen, P0, kadar)
    st, vis = _stopala_sad(korijen, kadar)
    for f, dz in ((kadar + T, visina), (do, visina), (do + T, 0.0)):
        _korijen_na(korijen, P0 + Vector((0, 0, dz)), f)
        for s in "LR":
            _stopalo_svijet(korijen, s, st[s] + Vector((0, 0, dz * 0.6)), f)
            pb = rig.pose.bones["IK_stopalo_" + s]; pb.rotation_mode = "XYZ"
            pb.rotation_euler.x = math.radians(-28 if dz else 0.0); pb.keyframe_insert("rotation_euler", frame=f)
    return do + T

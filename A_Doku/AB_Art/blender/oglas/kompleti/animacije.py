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
            _kost_na(rig, "IK_stopalo_" + s, stopalo)
    _osvjezi()
    _postavi_stanje(korijen, tijelo="sjedi")
    korijen["noge"] = "ispruzene" if ispruzene else "savijene"
    korijen["sjedalo"] = "%s:%d" % (sjedalo.name, mjesto)
    if kadar is not None: kljuc(korijen, kadar)
    return kadar


# ---------------- A06 drži mobitel objema rukama ----------------
def _mobitel(korijen, povecanje):
    ime = "EK_Telefon_" + korijen.name
    o = bpy.data.objects.get(ime)
    if o is None:
        if "EK_Telefon" not in bpy.data.collections:
            import uredjaji; uredjaji.izgradi_kit()
            KT.dodaj_kontakte()
        o = bpy.data.objects.new(ime, None)
        o.instance_type = "COLLECTION"; o.instance_collection = bpy.data.collections["EK_Telefon"]
        korijen.users_collection[0].objects.link(o)
        o.parent = korijen; o.matrix_parent_inverse = Matrix.Identity(4)
    o.scale = (povecanje,) * 3
    return o


def _kt_lokalno(kol, ime):
    for o in bpy.data.collections[kol].all_objects:
        if o.get("kt") == ime: return o.matrix_world.translation.copy()
    raise KeyError(ime)


def drzi_mobitel(korijen, povecanje=None, visina=0.45, daljina=0.30, glava=0.55, kadar=None):
    """A06: mobitel ispred prsa objema rukama, ekran prema očima; glava se spusti, oči gledaju ekran.
    visina / daljina: udio duljine ruke ispod ramena / ispred trbuha. Vrati objekt mobitela.
    povecanje: None = mobitel u ruci širok kao kuglica šake (stilizirano; probe 18. 12.: 2,0-2,4 x)."""
    _trazi(korijen, L=("prazno", "mobitel"), R=("prazno", "mobitel"), ime="drzi_mobitel")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones
    a = korijen["ruka"]; r_saka = korijen["m_saka"]
    if povecanje is None: povecanje = round(1.07 * 2 * r_saka / (0.072 * KT.MJ), 2)
    _osvjezi()
    rame = {s: pbs["nadlaktica_" + s].head.copy() for s in ("L", "R")}
    sred = (rame["L"] + rame["R"]) / 2
    trbuh_y = pbs["tijelo"].head.y + korijen["m_sprijeda"]
    oci = (pbs["oko_L"].head + pbs["oko_R"].head) / 2

    P = Vector((sred.x, trbuh_y - daljina * a, sred.z - visina * a))
    mob = _mobitel(korijen, povecanje)
    hv = {s: _kt_lokalno("EK_Telefon", "Hvat_" + s) for s in ("L", "R")}
    for _ in range(12):                                                   # približi mobitel dok ga ruke ne dosegnu
        n = (oci - P).normalized()
        R3 = n.to_track_quat("Z", "Y").to_matrix()                       # ekran (+z) prema očima, vrh slike gore-naprijed
        M = Matrix.Translation(P) @ R3.to_4x4() @ Matrix.Scale(povecanje, 4)
        ruke = {}
        for s, smjer in (("L", -1.0), ("R", 1.0)):
            van = (R3 @ Vector((smjer, 0, 0))).normalized()
            ruke[s] = M @ hv[s] + van * r_saka * 0.55
        dalje = max((ruke[s] - rame[s]).length for s in ruke)
        if dalje <= 0.96 * a: break
        P = sred + (P - sred) * 0.93
    mob.matrix_basis = M                                                  # korijen = prostor armature
    mob["r_saka"] = r_saka
    for s in ("L", "R"):
        _kost_na(rig, "IK_saka_" + s, ruke[s])
    gledaj(korijen, korijen.matrix_world @ (M @ _kt_lokalno("EK_Telefon", "Ekran")), glava=glava)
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
    nagib = math.degrees(math.atan2(-d.z, max(1e-6, -d.y)))              # + = pogled dolje
    okret = math.degrees(math.atan2(d.x, max(1e-6, -d.y)))               # + = prema +x (lijevo lika)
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
    mob = bpy.data.objects["EK_Telefon_" + korijen.name]
    M = mob.matrix_basis.copy(); R3 = M.to_3x3().normalized(); sk = mob.scale.x
    n = R3 @ Vector((0, 0, 1)); ox = R3 @ Vector((1, 0, 0)); oy = R3 @ Vector((0, 1, 0))
    E = M @ _kt_lokalno("EK_Telefon", "Ekran")
    r = mob.get("r_saka", 0.05)
    sw = (0.072 - 0.006) * KT.MJ * sk / 2; sh = (0.155 - 0.012) * KT.MJ * sk / 2      # pola ekrana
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
    _postavi_stanje(korijen, tijelo="sjedi")
    return k1


def ustaje(korijen, kadar, trajanje=1.2, brzina=1.0):
    """A05b: obrnuto od A05a - stopala se privuku, trup naprijed, digne se i uspravi pred sjedalom. Vrati završni kadar."""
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
    ekran = korijen.matrix_world @ (M1 @ _kt_lokalno("EK_Telefon", "Ekran"))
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
    mob = bpy.data.objects["EK_Telefon_" + korijen.name]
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
        self.mob = bpy.data.objects["EK_Telefon_" + korijen.name] if mobitel else None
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
        return self.k.matrix_world @ (self.mob.matrix_basis @ _kt_lokalno("EK_Telefon", "Ekran"))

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
    R = _Reakcija(korijen, kadar, trajanje, brzina, "razocaranje")
    a = R.a; dolje = Vector((0, 0.05 * a, -0.22 * a * intenzitet))
    for s in ("L", "R"):
        R.saka(s, R.s0[s] + dolje, 0.3); R.saka(s, R.s0[s] + dolje, 0.8)
    R.mobitel(0.3, dolje); R.mobitel(0.8, dolje)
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
def mase(korijen, kadar, trajanje=1.2, brzina=1.0, ruka="R", intenzitet=1.0):
    """A18: pozdrav - slobodna ruka se digne uz glavu i tri puta mahne lijevo-desno, glava se malo nagne, izraz veseo.
    Ruka mora biti prazna (drugom može držati mobitel ili rukohvat)."""
    _trazi(korijen, ime="mase", **{ruka: "prazno"})
    R = _Reakcija(korijen, kadar, trajanje, brzina, "mase", mobitel=False)
    s = 1 if ruka == "L" else -1; a = R.a
    gore = R.rame[ruka] + Vector((s * 0.32 * a, -0.18 * a, 0.72 * a * intenzitet))     # uz glavu, malo naprijed
    van = Vector((s * 0.13 * a, 0, -0.03 * a))
    R.saka(ruka, gore, 0.22)
    for i, t in enumerate((0.33, 0.44, 0.55, 0.66, 0.76)):
        R.saka(ruka, gore + (van if i % 2 == 0 else -van * 0.7), t)
    R.saka(ruka, gore, 0.84)
    R.tijelo(0.22, naprijed_kut=-2); R.tijelo(0.84, naprijed_kut=-2)
    R.glava(0.22, kim=-4, nagni=s * 6); R.glava(0.84, kim=-4, nagni=s * 6)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.15), "veseo"); _lice(R.rig, R.f(0.85), "veseo")
    _lice_osnovno(R.rig, R.f(1.0))
    return R.zavrsi()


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
    mob = bpy.data.objects["EK_Telefon_" + korijen.name]; _osvjezi()
    return korijen.matrix_world @ (mob.matrix_basis @ _kt_lokalno("EK_Telefon", "Ekran"))


def pokazi_mobitel(korijen, drugi, kadar, trajanje=1.5, brzina=1.0, udio=0.45):
    """A09: lik okrene mobitel ekranom prema drugome i pruži ga prema njemu (udio = koliko puta prema drugome,
    u granici dosega), glava i oči prema drugome, izraz veseo; drži pa vrati mobitel k sebi. Obje ruke ostaju na mobitelu."""
    R = _Reakcija(korijen, kadar, trajanje, brzina, "pokazi_mobitel")
    rig, mob, a = R.rig, R.mob, R.a
    M0 = mob.matrix_basis.copy(); sk = mob.scale.x
    _kljuc_mobitel(mob, M0, sk, R.k0); _kljuc_mobitel(mob, M0, sk, R.k1)
    inv = rig.matrix_world.inverted()
    oci_d = inv @ _oci_svijet(drugi)
    hv = {x: _kt_lokalno("EK_Telefon", "Hvat_" + x) for x in ("L", "R")}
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
    return R.k1, korijen.matrix_world @ (M @ _kt_lokalno("EK_Telefon", "Ekran"))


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


def _tocke_lika(korijen, bez_ruku=False):
    """vrhovi svih mreža lika u svijetu (s pozom); bez_ruku: bez mreža na kostima ruku"""
    rig = rig_od(korijen); _osvjezi(); dg = bpy.context.evaluated_depsgraph_get(); pts = []
    for o in rig.users_collection[0].all_objects:
        if o.type != "MESH": continue
        if bez_ruku and o.parent_type == "BONE" and o.parent_bone.split("_")[0] in ("nadlaktica", "podlaktica", "saka"): continue
        e = o.evaluated_get(dg); M = o.matrix_world
        pts += [M @ v.co for v in e.data.vertices]
    return pts


def _ploca_stola(stol):
    """(xmin, xmax, ymin, ymax, vrh) ploče stola (instanca) u svijetu"""
    dg = bpy.context.evaluated_depsgraph_get(); xs, ys = [], []
    for inst in dg.object_instances:
        if inst.is_instance and inst.parent and inst.parent.original == stol and inst.object.type == "MESH":
            for c in inst.object.bound_box:
                p = inst.matrix_world @ Vector(c); xs.append(p.x); ys.append(p.y)
    return min(xs), max(xs), min(ys), max(ys), tlo(stol.location.x, stol.location.y)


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
    korijen["odmak_stolice"] = round(pomak, 3)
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


def hoda(korijen, put, kadar, brzina=1.0, korak=None, trajanje_koraka=0.32, njihanje_ruku=1.0, seed=0):
    """A02: lik hoda po putu (lista točaka u svijetu, z = tlo; npr. (x, y, tlo(x, y))). Stopalo na tlu stoji na mjestu
    (ne klizi) dok drugo zakoračí po luku; trup lagano poskakuje i uvija se, ruke se njišu suprotno nogama, na kraju
    stopala jedno uz drugo. korak = razmak stopala naprijed (svijet; None = 0,8 duljine noge), trajanje_koraka (s).
    Lik mora stajati praznih ruku ili s rukama koje se ne diraju (njihanje_ruku=0). Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", ime="hoda")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones
    P = _Put(put)
    sk = rig.matrix_world.to_scale().x
    noga = (b["natkoljenica_L"].length + b["potkoljenica_L"].length)
    if korak is None: korak = 0.8 * noga * sk                           # kratke noge: dug korak, brz ritam (19. 12.)
    T = _kadrovi(trajanje_koraka, brzina)
    # tragovi stopala: naizmjence D/L, svaki korak pola razmaka dalje od drugoga
    tragovi = []; d = 0.0; strana = "R"
    while True:
        d = min(P.duz, d + korak); tragovi.append((strana, d))
        if d >= P.duz:
            tragovi.append(("L" if strana == "R" else "R", P.duz)); break
        strana = "L" if strana == "R" else "R"
    stopala = {x: b["IK_stopalo_" + x].head_local.copy() for x in ("L", "R")}
    sake = {x: b["IK_saka_" + x].head_local.copy() for x in ("L", "R")}
    t_rest = b["tijelo"].head_local.copy()
    a = korijen["ruka"]
    kraj = kadar + T * len(tragovi)
    poz = {"L": 0.0, "R": 0.0}                                          # udaljenost stopala po putu

    def svijet_stopala(x, dd):
        n = P.smjer(dd); bok = Vector((-n.y, n.x, 0))                     # lijevo od smjera hoda
        return P.tocka(dd) + bok * (stopala[x].x * sk)                    # lokalni +x lika = lijevo od smjera hoda

    for pb in pbs: pb.rotation_mode = "XYZ"
    gotovo = 0
    for f in range(kadar, kraj + 1):
        j = min(len(tragovi) - 1, (f - kadar) // T); u = ((f - kadar) - j * T) / T if f < kraj else 1.0
        while gotovo < j: poz[tragovi[gotovo][0]] = tragovi[gotovo][1]; gotovo += 1
        x, cilj = tragovi[j]
        od = poz[x]
        if f >= kraj: u = 1.0
        us = u * u * (3 - 2 * u)                                          # glatko
        dd = {s_: poz[s_] for s_ in ("L", "R")}; dd[x] = od + (cilj - od) * us
        dr = (dd["L"] + dd["R"]) / 2                                     # korijen između stopala
        n = P.smjer(dr); kut = math.atan2(n.x, -n.y)
        korijen.matrix_world = Matrix.Translation(P.tocka(dr)) @ Matrix.Rotation(kut, 4, "Z")
        korijen.keyframe_insert("location", frame=f); korijen.keyframe_insert("rotation_euler", frame=f)
        _osvjezi(); inv = rig.matrix_world.inverted()
        dizanje = 0.05 * noga * math.sin(math.pi * u) * (1.0 if cilj > od + 1e-6 else 0.0)
        for s_ in ("L", "R"):
            w = inv @ svijet_stopala(s_, dd[s_])
            p = Vector((w.x, w.y, stopala[s_].z + (dizanje if s_ == x else 0.0)))
            _kost_na(rig, "IK_stopalo_" + s_, p); pbs["IK_stopalo_" + s_].keyframe_insert("location", frame=f)
            pbs["IK_stopalo_" + s_].keyframe_insert("rotation_euler", frame=f)
        razlika = max(-1.0, min(1.0, (dd["R"] - dd["L"]) / korak))       # + = desna noga naprijed
        tb = pbs["tijelo"]
        _kost_na(rig, "tijelo", t_rest + Vector((0, 0, 0.012 * noga * abs(math.sin(math.pi * u)))),
                 Matrix.Rotation(math.radians(-4.0 * razlika), 3, "Z") @ Matrix.Rotation(math.radians(3.0), 3, "X"))
        tb.keyframe_insert("location", frame=f); tb.keyframe_insert("rotation_euler", frame=f)
        if njihanje_ruku:
            for s_, zn in (("L", 1.0), ("R", -1.0)):                    # lijeva ruka naprijed kad je desna noga naprijed
                sw = 0.16 * a * njihanje_ruku * razlika * zn
                _kost_na(rig, "IK_saka_" + s_, sake[s_] + Vector((0, -sw, 0.03 * a * abs(sw) / max(1e-6, 0.16 * a))))
                pbs["IK_saka_" + s_].keyframe_insert("location", frame=f)
    _postavi_stanje(korijen, tijelo="stoji")
    return kraj


# ---------------- tlo ispod lika ----------------
def tlo(x, y, iznad=3.0):
    """visina najviše plohe ispod točke (x, y) u svijetu (i u instancama kolekcija); likovi (Lik3_*) se ne broje.
    Svaki lik koji stoji postavlja se na tlo(x, y), nikad na ručno upisanu visinu (19. 12.: likovi na kolniku lebdjeli).
    iznad: visina s koje zraka kreće - ispod nadstrešnica i krovova zadati nisko (npr. 0,6), inače je tlo krov."""
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get(); P = Vector((x, y, iznad)); naj = None
    likovi = {o.name for k in bpy.data.collections if k.name.startswith("Lik3_") for o in k.all_objects}
    for inst in dg.object_instances:
        o = inst.object
        if o.type != "MESH" or o.name in likovi or o.original.name in likovi: continue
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
def spremi_blend(ime, kamere=None):
    """spremi trenutnu scenu (likovi, rekviziti, kamere, sve animacije) u kompleti/<ime>.blend.
    Sve probe i filmići spremaju svoju .blend datoteku, da se mogu otvoriti, pustiti i ručno mijenjati.
    kamere: lista (ime, objekt kamere, (w, h)) - pamti se na sceni (svojstvo 'kadrovi') za kasnije renderiranje."""
    scn = bpy.context.scene
    if kamere:
        scn["kadrovi"] = ";".join("%s=%s=%dx%d" % (i, c.name, w, h) for i, c, (w, h) in kamere)
        scn.camera = kamere[0][1]
        scn.render.resolution_x, scn.render.resolution_y = kamere[0][2]
    put = D + ime + ".blend"
    bpy.ops.wm.save_as_mainfile(filepath=put, check_existing=False)
    print("SPREMLJENO", put)
    return put

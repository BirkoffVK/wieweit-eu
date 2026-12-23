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

# 20. 12. 2026. PRAVILO: svaka animacija ima šifru iz KATALOG_ANIMACIJA.md u imenu (A185_penji_se_na) i dekorator
# @sifra("A185"); jedna šifra = jedna funkcija. Sve ostalo (mjere, tlo, kosti, spremanje) je u alati.py.
# Stara imena (hoda, sjeda ...) na dnu su zamjenska samo za stare skripte - nove skripte zovu imena sa šifrom.
from alati import *




# ---------------- A04 sjedi ----------------
@sifra("A04")
def A04_sjedni(korijen, sjedalo, mjesto=1, nagib=-4.0, razmak=0.004, noge="auto", kadar=None):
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


@sifra("A06")
def A06_drzi_mobitel(korijen, povecanje=None, visina=0.45, daljina=0.30, glava=0.55, kadar=None, uredjaj=None):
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
        if R3.col[1].y > 0: R3 = R3 @ Matrix.Rotation(math.pi, 3, "Z")    # 22. 12.: lik nagnut nad mobitel - ne okreći ga naopako (ruke križane)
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
    A174_gledaj(korijen, korijen.matrix_world @ (M @ _kt_lokalno(_ur(korijen), "Ekran")), glava=glava)
    _postavi_stanje(korijen, L="mobitel", R="mobitel")
    if kadar is not None: kljuc(korijen, kadar)
    return mob


# ---------------- gledaj ----------------
@sifra("A174")
def A174_gledaj(korijen, tocka, glava=0.5, najvise=28.0, kadar=None):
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


@sifra("A01")
def A01_disi(korijen, kadar, trajanje=4.0, brzina=1.0, intenzitet=1.0, amplituda=1.0, treptanje=True, seed=0, njihanje=0.0):
    """A01: disanje preko trenutne poze (sjedeći i stojeći); stojeći i lagano prebacivanje težine.
    Glava se polako malo okreće, oči trepću. Ključevi samo na kostima tijelo i glava. Vrati završni kadar.
    njihanje > 0: vozilo se njiše (A16 u busu i vlaku) - trup se naginje naprijed-natrag i u stranu (dva vala), glava malo
    ispravlja; 1.0 = najviše oko 3°."""
    import random
    rig = rig_od(korijen); pbs = rig.pose.bones
    rnd = random.Random(seed * 1000 + int(korijen.get("broj", 0)))
    t, g = pbs["tijelo"], pbs["glava"]
    bpy.context.scene.frame_set(kadar)                                    # 21. 12.: poza iz početnog kadra, ne iz zadnjeg postavljenog
    for pb in (t, g): pb.rotation_mode = "XYZ"                          # (EP25: nagib s kraja A202 ostao je zapečen u disanju)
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


@sifra("A07")
def A07_tipkaj(korijen, kadar, trajanje=2.0, drzi="2", brzina=1.0, intenzitet=1.0, amplituda=1.0, seed=0):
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
@sifra("A17b")
def A17b_za_racunalo(korijen, racunalo, stolica, doseg=0.8, rub_stola=0.275, kadar=None):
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
        A04_sjedni(korijen, stolica, 1, noge="na_rubu")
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
    A174_gledaj(korijen, E, glava=0.45)
    korijen["racunalo"] = racunalo.name
    if kadar is not None: kljuc(korijen, kadar)
    rame = {s: korijen.matrix_world @ pbs["nadlaktica_" + s].head for s in ("L", "R")}
    return round(max((korijen.matrix_world @ pbs["IK_saka_" + s].head - rame[s]).length for s in rame) / a, 2)


@sifra("A17")
def A17_tipkaj_racunalo(korijen, kadar, trajanje=2.0, brzina=1.0, intenzitet=1.0, amplituda=1.0, seed=0):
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
@sifra("A16")
def A16_drzi_stup(korijen, stup, ruka="R", smjer=0.0, visina=0.55, kadar=None):
    """A16 poza: lik stoji uz okomiti stup (KT_Stup) i drži ga rukom 'ruka' iznad ramena. smjer: kut (rad) u svijetu
    kamo lik gleda (0 = -y, pi/2 = +x). visina: šaka iznad ramena, udio duljine ruke. Druga ruka ostaje kakva jest.
    U vožnji: A01_disi(..., njihanje=1.0)."""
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


def _sjedanje(korijen, sjedalo, mjesto, noge):
    """poze za sjedanje: stoji, čučne (trup naprijed, kukovi natrag), sjedne na rub (stopala još na podu), sjedi"""
    rig = rig_od(korijen); pbs = rig.pose.bones
    _postavi_stanje(korijen, tijelo="stoji"); stani_pred(korijen, sjedalo, mjesto)   # poze se uvijek računaju iznova
    stoji = _snimak(rig); h0 = pbs["tijelo"].head.copy()
    A04_sjedni(korijen, sjedalo, mjesto, noge=noge); _ruke_uz_tijelo(korijen)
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


@sifra("A05a")
def A05a_sjeda(korijen, sjedalo, mjesto=1, kadar=1, trajanje=1.2, brzina=1.0, noge="auto"):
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


@sifra("A05b")
def A05b_ustaje(korijen, kadar, trajanje=1.2, brzina=1.0, odgurni=0.0):
    """A05b: obrnuto od A05a - stopala se privuku, trup naprijed, digne se i uspravi pred sjedalom. Vrati završni kadar.
    odgurni (m, svijet; 19. 12., V-04): sjedalo (stolica na kotačićima) klizne toliko unatrag od lika dok se lik diže
    i još malo dokliže nakon ustajanja. Sjedalo mora biti samostalan objekt (instanca), ne dio scene."""
    _trazi(korijen, tijelo="sjedi", L=("prazno",), R=("prazno",), ime="ustaje")
    rig = rig_od(korijen)
    ime, mjesto = korijen["sjedalo"].rsplit(":", 1); sjedalo = bpy.data.objects[ime]
    k1 = kadar + _kadrovi(trajanje, brzina)
    bpy.context.scene.frame_set(kadar)
    sad = _snimak(rig)                                                     # 21. 12.: početak = stvarna poza (npr. A17b za računalom), bez skoka
    stoji, cucne, na_rubu, sjedi = _sjedanje(korijen, sjedalo, int(mjesto), korijen.get("noge", "auto"))
    na_rubu_noge = dict(na_rubu); na_rubu_noge.update({k: stoji[k] for k in ("IK_stopalo_L", "IK_stopalo_R")})
    _ocisti(rig, KOSTI_TIJELA, kadar, k1)
    f = lambda t: round(kadar + t * (k1 - kadar))
    for t, p in ((0.0, sad), (0.3, na_rubu_noge), (0.62, cucne), (1.0, stoji)):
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


@sifra("A08a")
def A08a_vadi_mobitel(korijen, kadar, trajanje=0.8, brzina=1.0, ruka="R"):
    """A08a: ruka ode do džepa, izvuče mobitel (mobitel izraste iz šake), obje ruke ga dignu u A06, glava se spusti.
    Vrati završni kadar."""
    _trazi(korijen, L="prazno", R="prazno", ime="vadi_mobitel")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    scn.frame_set(kadar)
    ruke0 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava")); dzep = _dzep(korijen, ruka)
    mob = A06_drzi_mobitel(korijen)                                            # krajnja poza (A06)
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


@sifra("A08b")
def A08b_spremi_mobitel(korijen, kadar, trajanje=0.8, brzina=1.0, ruka="R"):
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


@sifra("A19")
def A19_pogledaj_okolo(korijen, kadar, trajanje=8.0, brzina=1.0, amplituda=1.0, razmak=(1.2, 3.0), strana=None, vrste=None, seed=0):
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


@sifra("A11")
def A11_razmisli(korijen, kadar, trajanje=2.0, brzina=1.0, ruka="R"):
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


@sifra("A12")
def A12_veselje(korijen, kadar, trajanje=1.1, brzina=1.0, ruka="R", intenzitet=1.0):
    """A12: točan odgovor - slobodna ruka stisnuta skoči gore dvaput ("jes!"), trup poskoči, izraz veseo."""
    mob = stanje(korijen)[1] == "mobitel" or stanje(korijen)[2] == "mobitel"   # 20. 12. (EP25): i praznih ruku
    R = _Reakcija(korijen, kadar, trajanje, brzina, "veselje", mobitel=mob)
    s = 1 if ruka == "L" else -1; a = R.a
    gore = R.rame[ruka] + Vector((s * 0.28 * a, -0.08 * a, 0.9 * a * intenzitet))     # iznad glave, u granici dosega
    R.saka(ruka, gore, 0.22); R.saka(ruka, gore - Vector((0, 0, 0.16 * a)), 0.38); R.saka(ruka, gore, 0.52)
    R.saka(ruka, gore - Vector((0, 0, 0.05 * a)), 0.7)
    R.tijelo(0.22, gore=0.012 * intenzitet, naprijed_kut=-3); R.tijelo(0.38, gore=0.0); R.tijelo(0.52, gore=0.01, naprijed_kut=-3)
    R.glava(0.22, kim=-8); R.glava(0.6, kim=-6)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.12), "smijeh"); _lice(R.rig, R.f(0.75), "veseo")
    _lice_osnovno(R.rig, R.f(1.0))
    return R.zavrsi()


@sifra("A13")
def A13_razocaranje(korijen, kadar, trajanje=1.5, brzina=1.0, intenzitet=1.0):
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


@sifra("A14")
def A14_pobjeda(korijen, kadar, trajanje=1.6, brzina=1.0, ruka_mobitel="R", intenzitet=1.0):
    """A14: pobjeda - obje ruke gore (mobitel ostaje u ruci ruka_mobitel i ide gore s njom), trup poskakuje, smijeh."""
    mob = stanje(korijen)[1] == "mobitel" or stanje(korijen)[2] == "mobitel"   # 20. 12. (EP25): i praznih ruku
    R = _Reakcija(korijen, kadar, trajanje, brzina, "pobjeda", mobitel=mob)
    a = R.a; gore = {}
    for s, sx in (("L", 1), ("R", -1)):
        gore[s] = R.rame[s] + Vector((sx * 0.25 * a, -0.12 * a, 0.78 * a * intenzitet))
    pom = gore[ruka_mobitel] - R.s0[ruka_mobitel]                       # mobitel ide s rukom
    for t, dz in ((0.2, 0.0), (0.35, -0.06), (0.5, 0.0), (0.65, -0.06), (0.8, 0.0)):
        d = Vector((0, 0, dz * a))
        for s in ("L", "R"): R.saka(s, gore[s] + d, t)
        if mob: R.mobitel(t, pom + d)
        R.tijelo(t, gore=0.012 if dz == 0 else 0.0, naprijed_kut=-5)
    R.glava(0.2, kim=-14); R.glava(0.8, kim=-12)
    _lice_osnovno(R.rig, R.f(0.0)); _lice(R.rig, R.f(0.12), "smijeh"); _lice(R.rig, R.f(0.85), "smijeh")
    _lice_osnovno(R.rig, R.f(1.0))
    lik3_lice.pogled(R.rig, 0, 0.3, kadar=R.f(0.2)); lik3_lice.pogled(R.rig, 0, 0.3, kadar=R.f(0.85))
    if mob: lik3_lice.pogled_u(R.rig, R.ekran_svijet(), kadar=R.f(1.0))
    return R.zavrsi()


# ---------------- A18 maše, A03 čeka (stoji, prazne ruke) ----------------
@sifra("A18")
def A18_mase(korijen, kadar, trajanje=1.2, brzina=1.0, ruka="R", intenzitet=1.0, broj=3, mah=1.0):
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


@sifra("A03")
def A03_ceka(korijen, kadar, trajanje=3.0, brzina=1.0, ruka="L", ulica=None):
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


@sifra("A09")
def A09_pokazi_mobitel(korijen, drugi, kadar, trajanje=1.5, brzina=1.0, udio=0.45, ruka=None, otvori=0.0):
    """A09: lik okrene mobitel ekranom prema drugome i pruži ga prema njemu (udio = koliko puta prema drugome,
    u granici dosega), glava i oči prema drugome, izraz veseo; drži pa vrati mobitel k sebi. Obje ruke ostaju na mobitelu.
    ruka="L"/"R" (EP41): kad obje ne dosežu, mobitel drži baš ta (ona na strani drugoga) ispruženu
    prema njemu, a druga ide u krilo; otvori = koliko se ekran usput okrene prema naprijed (da ga vidi i kamera)."""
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
    if ruka or max((ruke[x] - R.rame[x]).length for x in ruke) > 0.95 * a:      # kratke ruke: drži samo bliža ruka
        jedna = ruka or min(ruke, key=lambda x: (ruke[x] - R.rame[x]).length)
        druga = "R" if jedna == "L" else "L"
        sx = 1 if druga == "L" else -1                                     # u krilo: dolje-naprijed od ramena, u dosegu
        ruke[druga] = R.rame[druga] + Vector((sx * 0.1, -0.45, -0.8)).normalized() * 0.9 * a
        if ruka:                                                           # EP41: ispružena prema drugome, malo ispod ramena
            sm = oci_d - R.rame[jedna]; sm.z = 0; sm = (sm.normalized() + Vector((0, -0.55, -0.12))).normalized()
            cilj = R.rame[jedna] + sm * 0.9 * a; n = ((oci_d - cilj).normalized() + Vector((0, -otvori, 0))).normalized()
            R3 = n.to_track_quat("Z", "Y").to_matrix(); sm_ = -1.0 if jedna == "L" else 1.0
            M = Matrix.Translation(P) @ R3.to_4x4() @ Matrix.Scale(sk, 4)
            h = M @ hv[jedna] + (R3 @ Vector((sm_, 0, 0))).normalized() * R.r * 0.55
            M = Matrix.Translation(cilj - h) @ M; ruke[jedna] = cilj
        elif (ruke[jedna] - R.rame[jedna]).length > 0.95 * a:                   # i ta ruka: mobitel bliže ramenu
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


@sifra("A10")
def A10_gledaj_tudji(korijen, tocka, kadar, trajanje=1.5, brzina=1.0, nagib=5.0, susjedi=()):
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
            A174_gledaj(korijen, tocka, glava=gu, najvise=40); _osvjezi()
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
    g = A174_gledaj(korijen, tocka, glava=gu, najvise=40)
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


@sifra("A04b")
def A04b_odmakni_od_stola(korijen, stolica, stol, mjesto=1, korak=0.01, najvise=0.5, **kw):
    """A04 za stolom: lik sjedne na stolicu; dok mu neki dio (koljena, stopala, trbuh) ulazi u ploču stola,
    stolica se odmiče od stola po korak (svijet), lik ide sa stolicom. Ruke se ne broje (idu u krilo ili na stol). Vrati pomak."""
    x0, x1, y0, y1, vrh = _ploca_stola(stol)
    smjer = Vector((stolica.location.x - stol.location.x, stolica.location.y - stol.location.y, 0)).normalized()
    pomak = 0.0
    while True:
        A04_sjedni(korijen, stolica, mjesto, **kw)
        u = [p for p in _tocke_lika(korijen, bez_ruku=True) if x0 - 0.01 <= p.x <= x1 + 0.01 and y0 - 0.01 <= p.y <= y1 + 0.01
             and vrh - 0.07 <= p.z <= vrh + 0.03]
        if not u or pomak >= najvise: break
        stolica.location += smjer * korak; pomak += korak; _osvjezi()
    korijen["odmak_stolice"] = round(pomak, 3); korijen["stol"] = stol.name      # drzi_mobitel pazi na ploču
    return pomak


@sifra("A15")
def A15_pije_kavu(korijen, salica, kadar, trajanje=2.5, brzina=1.0, ruka="R", nagib=38.0):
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


@sifra("A02")
def A02_hoda(korijen, put, kadar, brzina=1.0, korak=None, brzina_hoda=0.8, njihanje_ruku=1.0, seed=0, zauzeta=None, po_tlu=False,
             nagib=3.0, dizanje=0.05, poskok=0.012, mah=0.16, ruke_gore=0.0):
    """A02: lik hoda po putu (lista točaka u svijetu, z = tlo; npr. (x, y, tlo(x, y))). Tijelo ide RAVNOMJERNO
    (brzina_hoda m/s, ista za sve likove - 19. 12.), samo u prvom koraku ubrza i u zadnjem uspori. Stopalo na tlu stoji
    na svom tragu (ne klizi), drugo ga prestigne po luku; trup lagano poskakuje i uvija se, ruke se njišu suprotno
    nogama, na kraju stopala jedno uz drugo (pa A37 zaustavi_se). korak = razmak tragova (svijet; None = 0,8 duljine
    noge - mali lik radi više kraćih     noga), brzina = množitelj vremena. Vrati završni kadar.
    po_tlu (19. 12., V-11): visina svakog traga iz tlo() (rubnik, stuba): stopalo u zamahu digne se preko ruba
    (gore: digne se rano, dolje: spusti se kasno), korijen ide uz niže stopalo + 20 % razlike (više koljeno se savije).
    nagib (° trupa naprijed), dizanje (stopalo, udio noge), poskok (trup, udio noge), mah (šake), ruke_gore (udio ruke):
    zadano = hod; A173 trčanje ih zadaje jače (20. 12., EP24)."""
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
        dizanje_ = dizanje * noga * math.sin(math.pi * u) * (1.0 if cilj > od + 1e-6 else 0.0)
        for s_ in ("L", "R"):
            w = inv @ svijet_stopala(s_, dd[s_])
            p = Vector((w.x, w.y, stopala[s_].z + (dizanje_ if s_ == x else 0.0)))
            if po_tlu: p.z += (zg[s_] - T0.z + dig[s_]) / sk
            _kost_na(rig, "IK_stopalo_" + s_, p); pbs["IK_stopalo_" + s_].keyframe_insert("location", frame=f)
            pbs["IK_stopalo_" + s_].keyframe_insert("rotation_euler", frame=f)
        razlika = max(-1.0, min(1.0, (dd["R"] - dd["L"]) / korak))       # + = desna noga naprijed
        tb = pbs["tijelo"]
        _kost_na(rig, "tijelo", t_rest + Vector((0, 0, poskok * noga * abs(math.sin(math.pi * u)))),
                 Matrix.Rotation(math.radians(-4.0 * razlika), 3, "Z") @ Matrix.Rotation(math.radians(nagib), 3, "X"))
        tb.keyframe_insert("location", frame=f); tb.keyframe_insert("rotation_euler", frame=f)
        if njihanje_ruku:
            for s_, zn in (("L", 1.0), ("R", -1.0)):                    # lijeva ruka naprijed kad je desna noga naprijed
                if s_ == zauzeta: continue                                # zauzeta ruka (prtljaga) se ne njiše
                sw = mah * a * njihanje_ruku * razlika * zn
                _kost_na(rig, "IK_saka_" + s_, sake[s_] + Vector((0, -sw, 0.03 * a * abs(sw) / max(1e-6, 0.16 * a) + ruke_gore * a)))
                pbs["IK_saka_" + s_].keyframe_insert("location", frame=f)
    _postavi_stanje(korijen, tijelo="stoji")
    return kraj


@sifra("A37")
def A37_zaustavi_se(korijen, kadar, trajanje=0.5, brzina=1.0, intenzitet=1.0):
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


@sifra("A20")
def A20_okreni_se(korijen, cilj, kadar, trajanje=0.6, brzina=1.0, glava_vodi=True, smjer=None):
    """A20: lik koji stoji okrene se prema točki cilj (svijet; drugi lik, predmet). Glava krene prva, tijelo se
    okreće oko korijena, a stopala se premjeste u dva koraka (bliža strani okreta prvo) - stopalo na tlu ne klizi.
    smjer = +1 ulijevo / -1 udesno (20. 12.: okret od prepreke, npr. s kutijom uz šank); None = kraćim putem.
    Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", ime="okreni_se")
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene
    scn.frame_set(kadar); _osvjezi()
    M0 = korijen.matrix_world.copy(); loc = M0.translation.copy()
    kut0 = _kut_korijena(korijen)
    sm = Vector(cilj) - loc
    kut1 = math.atan2(sm.x, -sm.y)                                       # lik gleda -y lokalno
    d = (kut1 - kut0 + math.pi) % (2 * math.pi) - math.pi
    if smjer and d * smjer < 0: d += smjer * 2 * math.pi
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


@sifra("A36")
def A36_slegne_ramenima(korijen, kadar, trajanje=1.0, brzina=1.0, intenzitet=1.0):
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
@sifra("A57")
def A57_kimni(korijen, kadar, trajanje=0.4, puta=1, kut=22.0, brzina=1.0):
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


@sifra("A178")
def A178_odmjeri(korijen, cilj, kadar, trajanje=0.75, ruka=None, oko=None, drzi=False, brzina=1.0, kim=18.0, namig=False):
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


@sifra("A26")
def A26_odlozi_mobitel(korijen, stol, kadar, trajanje=0.9, brzina=1.0, ruka="R", glava=0.5):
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
    A174_gledaj(korijen, ekran, glava=glava); g.keyframe_insert("rotation_euler", frame=f(0.7))
    g.rotation_euler = (0, 0, 0); g.keyframe_insert("rotation_euler", frame=f(1.0))
    lik3_lice.pogled_u(rig, ekran, kadar=f(0.7)); lik3_lice.pogled(rig, 0, 0, kadar=f(1.0))
    _postavi_stanje(korijen, L="prazno", R="prazno")
    korijen["na_stolu"] = mob.name
    scn.frame_set(kadar)
    return k1


@sifra("A27")
def A27_uzmi_mobitel(korijen, kadar, trajanje=0.9, brzina=1.0, ruka="R", glava=0.55):
    """A27: obrnuto od A26 - ruka 'ruka' ode do uređaja na stolu, digne ga, druga ruka ga prihvati i lik ga drži
    pred sobom (A06 / A28), glava se spusti prema ekranu. Vrati završni kadar."""
    _trazi(korijen, L="prazno", R="prazno", ime="uzmi_mobitel")
    if not korijen.get("na_stolu"): raise GreskaStanja("uzmi_mobitel: lik nema uređaj na stolu (najprije odlozi_mobitel)")
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje, brzina); f = lambda t: round(kadar + t * (k1 - kadar))
    scn.frame_set(kadar); _osvjezi()
    mob = _mob_obj(korijen); M0 = mob.matrix_basis.copy(); sk = mob.scale.x
    ruke0 = _snimak(rig, ("IK_saka_L", "IK_saka_R", "glava"))
    A06_drzi_mobitel(korijen, povecanje=sk, glava=glava)                       # krajnja poza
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
    A174_gledaj(korijen, M0w, glava=0.45); g.keyframe_insert("rotation_euler", frame=f(0.3))
    lik3_lice.pogled_u(rig, M0w, kadar=f(0.3)); lik3_lice.pogled_u(rig, ekran, kadar=f(1.0))
    _postavi(rig, {"glava": ruke1["glava"]}, f(1.0))
    _postavi_stanje(korijen, L="mobitel", R="mobitel")
    del korijen["na_stolu"]
    scn.frame_set(kadar)
    return k1


@sifra("A22")
def A22_gleda_kroz_prozor(korijen, kadar, trajanje=4.0, brzina=1.0, tocka=None, daleko=4.0, glava=0.75, seed=0, vrati=True):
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
        scn.frame_set(f); A174_gledaj(korijen, t, glava=glava, najvise=45.0)
        g.keyframe_insert("rotation_euler", frame=f); lik3_lice.pogled_u(rig, t, kadar=f)
        f += _kadrovi(rnd.uniform(0.7, 1.6), brzina)
        t = tocka + bok * rnd.uniform(-1.2, 1.2) * KT.MJ + Vector((0, 0, rnd.uniform(-0.3, 0.4) * KT.MJ))
    if vrati:
        scn.frame_set(k1 - izlaz); A174_gledaj(korijen, t, glava=glava, najvise=45.0); g.keyframe_insert("rotation_euler", frame=k1 - izlaz)
        g.rotation_euler = r1; g.keyframe_insert("rotation_euler", frame=k1); lik3_lice.pogled(rig, 0, 0, kadar=k1)
    scn.frame_set(kadar)
    return k1


# ---------------- drugi set: A31 vuče kovčeg na kotačićima ----------------
@sifra("A31")
def A31_vuci_kofer(korijen, kofer, k0, k1, ruka="R", nagib=40.0, povecanje=None, saka_postoji=False):
    """A31: kovčeg (instanca AE_KoferKotaci, KT_Hvat + KT_Kotaci) vuče se iza lika: šaka 'ruka' drži ručku malo
    iza i sa strane bedra, kovčeg je nagnut (nagib ° od okomice) i kotačići su u svakom kadru na tlu. Pozvati POSLIJE
    hoda (A02_hoda(..., zauzeta=ruka)) - za svaki kadar k0..k1 postavi šaku i kovčeg. povecanje: None = kovčeg toliko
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


# ---------- A45 skakanje: samo zamah i doskok, bez leta (V-06) ----------
@sifra("A45")
def A45_skok_zamah(korijen, kadar, trajanje=0.9, brzina=1.0, intenzitet=1.0):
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


@sifra("A45b")
def A45b_skok_doskok(korijen, kadar, trajanje=1.0, brzina=1.0, raskorak=1.0, intenzitet=1.0):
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
@sifra("A179")
def A179_posegni(korijen, cilj, kadar, trajanje=1.6, ruka=None, ploca=None, brzina=1.0, najvise=None):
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
@sifra("A180")
def A180_pusti_stup(korijen, kadar, trajanje=1.5, smjer=None, kut=7.0, korak=0.35, brzina=1.0):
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
@sifra("A181")
def A181_nagni_se_u_stranu(korijen, kadar, strana="L", kut=16.0, trajanje=0.7, do=None, glava=6.0, cilj=None, brzina=1.0):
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


@sifra("A182b")
def A182b_u_saci(korijen, predmet, k0, k1, ruka="R", smjer=None):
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


@sifra("A182")
def A182_baci(korijen, predmet, cilj, kadar, trajanje=0.8, ruka="R", zamah=True, odskok=0.3, kotrljanje=0.35, brzina=1.0):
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
    A182b_u_saci(korijen, predmet, kadar, fr, ruka, smjer_w)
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
@sifra("A183b")
def A183b_pomakni_s_trakom(korijen, k0, k1, brzina, smjer, objekti=()):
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


@sifra("A183")
def A183_hoda_na_traci(korijen, kadar, trajanje, traka, smjer, brzina=1.0, **kw):
    """A183: lik hoda po pokretnoj traci. smjer = kamo lik hoda (svijet), traka = brzina trake u m/s svijeta (traka ide
    suprotno). Hod se izračuna kao A02 po ravnom putu (brzina hoda × trajanje), a onda cijeli lik (korijen; stopala su u
    prostoru korijena) putuje s trakom: oslonjeno stopalo ide zajedno sa spojem trake. Brzina trake = brzina hoda ->
    lik u svijetu stoji na mjestu. Vrati završni kadar (stopala jedno uz drugo; dalje pomakni_s_trakom)."""
    _mjere(korijen)
    scn = bpy.context.scene; scn.frame_set(kadar)
    d = Vector((smjer[0], smjer[1], 0)).normalized()
    v = kw.get("brzina_hoda", 0.8) * KT.MJ * brzina
    P0 = korijen.matrix_world.translation.copy()
    kraj = A02_hoda(korijen, [P0, P0 + d * v * trajanje], kadar, brzina=brzina, **kw)
    A183b_pomakni_s_trakom(korijen, kadar, kraj, traka, -d)
    return kraj


@sifra("A184")
def A184_pritisni_poklopac(korijen, poklopac, kadar, trajanje=1.1, brzina=1.0):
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


@sifra("A184b")
def A184b_odskoci_poklopac(korijen, poklopac, kadar, kut=None, trajanje=0.8, brzina=1.0):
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
@sifra("A189")
def A189_spori_treptaj(korijen, kadar, kim=7.0, nagni=6.0):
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


@sifra("A188")
def A188_trzaj(korijen, kadar, smjer="naprijed", jacina=1.0, trajanje=0.9):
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


@sifra("A190")
def A190_odmakni_se_od_stola(korijen, stol, kadar, trajanje=0.6, zazor=0.06, najvise=0.9, dodatno=0.0):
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


@sifra("A191")
def A191_primakni_se_stolu(korijen, stol, kadar, trajanje=0.6, korak=0.01, najvise=0.9):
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


@sifra("A147")
def A147_podigni_predmet(korijen, predmet, kadar, trajanje=1.1):
    """A147: lik stoji licem prema predmetu na tlu, sagne se (trup naprijed i dolje), uhvati ga šakama sa strana i digne
    pred trbuh (stražnja ploha 3 cm ispred trbuha, predmet se okreće s likom). Predmet ostaje u rukama
    (korijen['drzi'] = ime, korijen['drzi_rel'] = zakret prema liku). Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje)
    f0, f1, f2, f3 = kadar, kadar + int(T * 0.4), kadar + int(T * 0.55), kadar + T
    _ocisti(rig, KOSTI_TIJELA, f0, f3); scn.frame_set(f0); kljuc(korijen, f0)
    rel = _yaw(predmet) - _yaw(korijen); pod = predmet.matrix_world.translation.copy()
    predmet.keyframe_insert("location", frame=f2); predmet.keyframe_insert("rotation_euler", frame=f2)
    l, n = _lijevo_lika(korijen), _naprijed_lika(korijen); o = predmet.matrix_world.translation
    bb = [predmet.matrix_world @ Vector(c) for c in predmet.bound_box]
    sir = max(abs((p - o).dot(l)) for p in bb); dub = max(abs((p - o).dot(n)) for p in bb); h = max(p.z for p in bb) - o.z
    _tijelo_poza(korijen, f1, naprijed=35, dz=-0.3); _tijelo_poza(korijen, f2, naprijed=35, dz=-0.3); _tijelo_poza(korijen, f3, 0.0, 0.0)
    for f in (f1, f2): _sake_na_predmetu(korijen, predmet, f, pod, sir, dub, h)
    for f in range(f2 + 1, f3 + 1):
        u = (f - f2) / max(1, f3 - f2); u = u * u * (3 - 2 * u)
        _u_rukama(korijen, predmet, f, rel, od=pod, udio=u)
    korijen["drzi"] = predmet.name; korijen["drzi_rel"] = rel
    _postavi_stanje(korijen, L="predmet", R="predmet")
    return f3


@sifra("A146")
def A146_nosi_predmet(korijen, predmet, f0, f1, gore=0.0):
    """A146: predmet u objema rukama ispred trbuha od f0 do f1 (i dok lik hoda ili se okreće - hodati s njihanje_ruku=0);
    okreće se s likom, ne ulazi u lika. Poziva se NAKON hoda/okreta u tom rasponu. gore (m): drži ga više, npr. pred prsima
    iznad kovčega (EP21, 20. 12.)."""
    rel = korijen.get("drzi_rel", _yaw(predmet) - _yaw(korijen))
    # 20. 12. (Kresimir): dok hoda, trup se lagano gega (nagib u stranu ±2,5°, uvijanje ±2°), predmet s njim (±1 cm, ±2°)
    rig = rig_od(korijen); scn = bpy.context.scene; pb = rig.pose.bones["tijelo"]; pb.rotation_mode = "XYZ"
    korak = 0.8 * _duljina_noge(korijen) * rig.matrix_world.to_scale().x
    poz = []
    for f in range(f0, f1 + 1): scn.frame_set(f); poz.append(korijen.matrix_world.translation.copy())
    s, faza = 0.0, []
    for i in range(len(poz)):
        s += (poz[i] - poz[i - 1]).length if i else 0.0; faza.append(s)
    v = [((poz[min(i + 2, len(poz) - 1)] - poz[max(i - 2, 0)]).length / 4) for i in range(len(poz))]
    vmax = max(v) if max(v) > 1e-4 else 1.0
    for i, f in enumerate(range(f0, f1 + 1)):
        w = min(1.0, v[i] / (0.6 * vmax)) if max(v) > 1e-4 else 0.0
        g = w * math.sin(math.pi * faza[i] / korak)                     # jedan pun val na dva koraka
        scn.frame_set(f); _osvjezi()
        M = pb.matrix.copy(); R = (Matrix.Rotation(math.radians(2.5 * g), 3, "Y") @ Matrix.Rotation(math.radians(2.0 * g), 3, "Z")).to_4x4()
        Mn = R @ M; Mn.translation = M.translation; pb.matrix = Mn; _osvjezi(); _kljucaj(pb, f)
        _u_rukama(korijen, predmet, f, rel + math.radians(2.0 * g), bocno=0.01 * g, gore=gore)
    return f1


@sifra("A148")
def A148_spusti_predmet(korijen, predmet, cilj, kadar, trajanje=1.1, zakret=None, nagib=None, simetrican=True):
    """A148: predmet iz ruku na cilj (svijet: sredina dna predmeta; tlo ili vrh druge kutije); sagne se koliko treba,
    predmet po luku do cilja sa šakama na njemu, pusti, uspravi se, ruke uz tijelo. zakret (rad, svijet): predmet se usput zakrene u taj položaj (najbliži za 180°,
    npr. kad ga lik spušta stojeći postrance - 20. 12.). Vrati završni kadar."""
    scn = bpy.context.scene; T = _kadrovi(trajanje); rig = rig_od(korijen)
    f0, f1, f2 = kadar, kadar + int(T * 0.55), kadar + T
    _ocisti(rig, KOSTI_TIJELA, f0, f2); scn.frame_set(f0); kljuc(korijen, f0)
    p0 = predmet.matrix_world.translation.copy(); cilj = Vector(cilj)
    nisko = max(0.0, min(1.0, (p0.z - cilj.z) / max(0.05, _duljina_noge(korijen))))
    l, n = _lijevo_lika(korijen), _naprijed_lika(korijen); o = predmet.matrix_world.translation
    bb = [predmet.matrix_world @ Vector(c) for c in predmet.bound_box]
    sir = max(abs((p - o).dot(l)) for p in bb); dub = max(abs((p - o).dot(n)) for p in bb); h = max(p.z for p in bb) - o.z
    _tijelo_poza(korijen, f1, naprijed=(10 + 30 * nisko) if nagib is None else nagib, dz=-0.3 * nisko)   # nagib (°): cilj daleko naprijed (EP21)
    z0 = predmet.rotation_euler.z; z1 = z0
    if zakret is not None:
        if simetrican: dz_ = (zakret - z0 + math.pi / 2) % math.pi - math.pi / 2   # simetričan predmet: najbliži za 180°
        else: dz_ = (zakret - z0 + math.pi) % (2 * math.pi) - math.pi                 # maketa vozila: točno taj smjer (EP24)
        z1 = z0 + dz_
    for f in range(f0 + 1, f1 + 1):                                     # predmet po luku do cilja, šake na njemu
        t = (f - f0) / (f1 - f0); t = t * t * (3 - 2 * t)
        p = p0.lerp(cilj, t); p.z += 0.06 * math.sin(math.pi * t)
        predmet.rotation_euler.z = z0 + (z1 - z0) * t
        predmet.location = p; predmet.keyframe_insert("location", frame=f); predmet.keyframe_insert("rotation_euler", frame=f)
        _sake_na_predmetu(korijen, predmet, f, p, sir, dub, h)
    _tijelo_poza(korijen, f2, 0.0, 0.0); _sake_mirno(korijen, f2)
    predmet.location = cilj; predmet.keyframe_insert("location", frame=f2)
    for k in ("drzi", "drzi_rel", "drzi_pomak"):
        if k in korijen: del korijen[k]
    _postavi_stanje(korijen, L="prazno", R="prazno")
    return f2


@sifra("A185")
def A185_penji_se_na(korijen, vrh, kadar, trajanje=1.6):
    """A185: lik stoji licem prema kutiji i popne se na nju: desna noga gore na rub, ruke se oslone na vrh, trup naprijed,
    odgurne se (korijen gore i naprijed), lijeva noga dođe uz desnu, uspravi se. vrh = točka na gornjoj plohi (svijet)
    gdje lik na kraju stoji. Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); n = _duljina_noge(korijen)
    kp = {"L": [], "R": []}                                                 # kontrolne točke stopala (svijet)
    fs = [kadar + int(T * t) for t in (0.0, 0.25, 0.45, 0.7, 0.85, 1.0)]
    _ocisti(rig, KOSTI_TIJELA, fs[0], fs[-1]); _ocisti(korijen, None, fs[0], fs[-1])
    scn.frame_set(fs[0]); kljuc(korijen, fs[0]); P0 = korijen.matrix_world.translation.copy(); _korijen_na(korijen, P0, fs[0])
    st, vis = _stopala_sad(korijen, fs[0]); vrh = Vector(vrh); fw = _naprijed_lika(korijen)
    o = {s: (st[s] - P0) for s in "LR"}
    for s in "LR": kp[s].append((fs[0], st[s].copy()))
    for s in "LR": o[s].z = 0
    P1 = Vector((vrh.x, vrh.y, vrh.z)); dd = (P1 - P0).dot(fw); rub = P0 + fw * max(0.12, dd - 0.12, dd * 0.7); rub.z = vrh.z
    ruke = P0.lerp(P1, 0.6); ruke.z = vrh.z + 0.01
    l = _lijevo_lika(korijen); ODIZ = 0.06                                 # 20. 12.: stopalo 6 cm iznad gornje plohe, ne kroz rub
    # 1a: desna se digne gotovo okomito iznad visine vrha
    fa = (fs[0] + fs[1]) // 2; nad = lambda p, s: Vector((p.x, p.y, vrh.z + vis[s] + ODIZ))
    _korijen_na(korijen, P0, fa); kp["L"].append((fa, st["L"]))
    kp["R"].append((fa, nad(st["R"] + fw * 0.03, "R"))); _tijelo_poza(korijen, fa, 10, -0.03)
    # 1: desna noga gore, iznad ruba
    _korijen_na(korijen, P0, fs[1]); kp["L"].append((fs[1], st["L"]))
    kp["R"].append((fs[1], nad(rub + o["R"], "R"))); _tijelo_poza(korijen, fs[1], 18, -0.05)
    # 2: desna na vrhu, ruke na vrhu, trup naprijed
    _korijen_na(korijen, P0 + fw * 0.03, fs[2]); kp["L"].append((fs[2], st["L"]))
    kp["R"].append((fs[2], rub + o["R"] + Vector((0, 0, vis["R"])))); _tijelo_poza(korijen, fs[2], 30, -0.12)
    for f in (fs[2], fs[3]):
        _saka_svijet(korijen, "L", ruke + l * 0.12, f, najvise=1.0); _saka_svijet(korijen, "R", ruke - l * 0.12, f, najvise=1.0)
    # 3: odgurne se - korijen gore i naprijed, lijeva se odvoji od tla
    P3 = P0.lerp(P1, 0.75); P3.z = P0.z + (vrh.z - P0.z) * 0.85
    _korijen_na(korijen, P3, fs[3]); kp["R"].append((fs[3], rub + o["R"] + Vector((0, 0, vis["R"]))))
    kp["L"].append((fs[3], nad(st["L"], "L"))); _tijelo_poza(korijen, fs[3], 22, -0.08)
    # 4: na vrhu, lijeva u zraku iznad mjesta
    _korijen_na(korijen, P1, fs[4]); kp["R"].append((fs[4], P1 + o["R"] + Vector((0, 0, vis["R"]))))
    kp["L"].append((fs[4], P1 + o["L"] + Vector((0, 0, vis["L"] + max(0.08 * n, 0.03))))); _tijelo_poza(korijen, fs[4], 8, 0.0); _sake_mirno(korijen, fs[4])
    # 5: stoji na vrhu
    _korijen_na(korijen, P1, fs[5])
    for s in "LR": kp[s].append((fs[5], P1 + o[s] + Vector((0, 0, vis[s]))))
    _tijelo_poza(korijen, fs[5], 0.0, 0.0); _sake_mirno(korijen, fs[5])
    _stopala_po_kadrima(korijen, kp)                                    # 20. 12.: stopalo na plohi ne klizi ni ne tone
    return fs[5]


@sifra("A186")
def A186_sidji_s(korijen, dolje, kadar, trajanje=1.3):
    """A186: lik silazi s kutije unatrag (licem i dalje prema naprijed): desna noga natrag i dolje na tlo, korijen se
    spusti, lijeva dođe uz nju. dolje = točka na tlu (svijet) gdje lik na kraju stoji. Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); n = _duljina_noge(korijen)
    kp = {"L": [], "R": []}                                                 # kontrolne točke stopala (svijet)
    fs = [kadar + int(T * t) for t in (0.0, 0.3, 0.55, 0.8, 1.0)]
    _ocisti(rig, KOSTI_TIJELA, fs[0], fs[-1]); _ocisti(korijen, None, fs[0], fs[-1])
    scn.frame_set(fs[0]); kljuc(korijen, fs[0]); P0 = korijen.matrix_world.translation.copy(); _korijen_na(korijen, P0, fs[0])
    st, vis = _stopala_sad(korijen, fs[0]); P1 = Vector(dolje)
    o = {s: (st[s] - P0) for s in "LR"}
    for s in "LR": kp[s].append((fs[0], st[s].copy()))
    for s in "LR": o[s].z = 0
    ODIZ = 0.05; nad = lambda p, s: Vector((p.x, p.y, P0.z + vis[s] + ODIZ))   # 20. 12.: stopalo iznad gornje plohe dok prelazi rub
    # 1: desna se digne i ide natrag preko ruba
    _korijen_na(korijen, P0, fs[1]); kp["L"].append((fs[1], st["L"]))
    kp["R"].append((fs[1], nad(P0.lerp(P1, 0.75) + o["R"], "R"))); _tijelo_poza(korijen, fs[1], 12, -0.15)
    # 2: desna na tlu, korijen se spusti
    P2 = P0.lerp(P1, 0.6); P2.z = P1.z + (P0.z - P1.z) * 0.35
    _korijen_na(korijen, P2, fs[2]); kp["L"].append((fs[2], st["L"]))
    kp["R"].append((fs[2], P1 + o["R"] + Vector((0, 0, vis["R"])))); _tijelo_poza(korijen, fs[2], 15, -0.1)
    # 2b: lijeva se digne i prijeđe rub iznad gornje plohe
    fm = (fs[2] + fs[3]) // 2; _korijen_na(korijen, P2.lerp(P1, 0.4), fm)
    kp["R"].append((fm, P1 + o["R"] + Vector((0, 0, vis["R"]))))
    kp["L"].append((fm, nad(P0.lerp(P1, 0.75) + o["L"], "L"))); _tijelo_poza(korijen, fm, 10, -0.05)
    # 3: lijeva u zraku
    _korijen_na(korijen, P1, fs[3]); kp["R"].append((fs[3], P1 + o["R"] + Vector((0, 0, vis["R"]))))
    kp["L"].append((fs[3], P1 + o["L"] + Vector((0, 0, vis["L"] + 0.08 * n)))); _tijelo_poza(korijen, fs[3], 5, 0.0)
    # 4: stoji na tlu
    _korijen_na(korijen, P1, fs[4])
    for s in "LR": kp[s].append((fs[4], P1 + o[s] + Vector((0, 0, vis[s]))))
    _tijelo_poza(korijen, fs[4], 0.0, 0.0)
    _stopala_po_kadrima(korijen, kp)                                    # 20. 12.: stopalo na plohi ne klizi ni ne tone
    return fs[4]


@sifra("A187")
def A187_propni_se(korijen, kadar, trajanje=0.4, do=None, udio=0.17):
    """A187: lik se digne na prste (korijen gore za udio × duljina noge (903: 0,17 × 0,296 = 5 cm), gležnjevi ostaju gdje jesu u visini - stopala se nagnu),
    drži do kadra do pa se spusti istim trajanjem. Vrati kadar kraja (spušten)."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje)
    do = do if do is not None else kadar + T + _kadrovi(0.8)
    scn.frame_set(kadar); kljuc(korijen, kadar); P0 = korijen.matrix_world.translation.copy(); _korijen_na(korijen, P0, kadar)
    st, vis = _stopala_sad(korijen, kadar)
    visina = udio * _duljina_noge(korijen) * rig.matrix_world.to_scale().x
    prsti = 0.45 * _duljina_noge(korijen) * rig.matrix_world.to_scale().x          # gležanj -> vrh prstiju (mjereno 20. 12.)
    kut = min(28.0, math.degrees(math.asin(min(1.0, visina / prsti))))           # vrh prstiju ostaje na plohi
    for f, dz in ((kadar + T, visina), (do, visina), (do + T, 0.0)):
        _korijen_na(korijen, P0 + Vector((0, 0, dz)), f)
        for s in "LR":
            _stopalo_svijet(korijen, s, st[s] + Vector((0, 0, dz)), f)          # 20. 12.: prsti ne tonu u plohu
            pb = rig.pose.bones["IK_stopalo_" + s]; pb.rotation_mode = "XYZ"
            pb.rotation_euler.x = math.radians(-kut if dz else 0.0); pb.keyframe_insert("rotation_euler", frame=f)
    return do + T

# ---------------- emocije s tijelom (20. 12., Kresimir: iz starih filmića za oglas - lice i tijelo zajedno) ----------------
# Pokret tijela je stara animacija (A11, A12, A13, A14, A36), lice je iz tablice emocije.json u stupnju slab/srednji/jak.
# Isto što i emocije.emocija(..., tijelo=True); ovo je ista stvar kao zasebna animacija sa šifrom (ključ i u Unityju).
def _emocija_tijelo(korijen, ime, kadar, trajanje, stupanj, cilj):
    import emocije as EM
    do = kadar + int(round(trajanje * _fps()))
    return EM.emocija(korijen, ime, stupanj, od=kadar, do=do, cilj=cilj, tijelo=True)


@sifra("A192")
def A192_razmislja_tijelo(korijen, kadar, trajanje=2.0, stupanj="srednji", cilj=None):
    """A192: razmišlja - ruka pod bradu, glava nagnuta, pogled gore u stranu (A11) + lice 'razmislja' (lijeva obrva viša).
    Lik drži mobitel (kao A11). Vrati završni kadar."""
    return _emocija_tijelo(korijen, "razmislja", kadar, trajanje, stupanj, cilj)


@sifra("A193")
def A193_veseo_tijelo(korijen, kadar, trajanje=1.1, stupanj="srednji", cilj=None):
    """A193: veseo - slobodna šaka skoči gore dvaput, trup poskoči (A12) + lice 'veseo'. Vrati završni kadar."""
    return _emocija_tijelo(korijen, "veseo", kadar, trajanje, stupanj, cilj)


@sifra("A194")
def A194_razocaran_tijelo(korijen, kadar, trajanje=1.5, stupanj="srednji", cilj=None):
    """A194: razočaran - ramena (i mobitel) padnu, glava odmahne (A13) + lice 'razocaran'. Vrati završni kadar."""
    return _emocija_tijelo(korijen, "razocaran", kadar, trajanje, stupanj, cilj)


@sifra("A195")
def A195_odusevljen_tijelo(korijen, kadar, trajanje=1.6, stupanj="srednji", cilj=None):
    """A195: oduševljen - obje ruke gore, trup poskakuje (A14 pobjeda) + lice 'odusevljen'. Vrati završni kadar."""
    return _emocija_tijelo(korijen, "odusevljen", kadar, trajanje, stupanj, cilj)


@sifra("A196")
def A196_rezigniran_tijelo(korijen, kadar, trajanje=1.0, stupanj="srednji", cilj=None):
    """A196: rezigniran - slegne ramenima, dlanovi van (A36, prazne ruke) + lice 'rezigniran'. Vrati završni kadar."""
    return _emocija_tijelo(korijen, "rezigniran", kadar, trajanje, stupanj, cilj)


# ---------------- 20. 12. (EP14, Kresimir): penjanje i silazak s okretom - lik ide najkraćim putem, pokret se prilagodi mjestu ----------------
def _okret_kut(korijen, gleda):
    """predznačeni kut (rad) od smjera lika do smjera gleda (vektor), u (-pi, pi]"""
    if gleda is None: return 0.0
    fw = _naprijed_lika(korijen); g = Vector((gleda[0], gleda[1], 0))
    if g.length < 1e-6: return 0.0
    return (math.atan2(g.y, g.x) - math.atan2(fw.y, fw.x) + math.pi) % (2 * math.pi) - math.pi


@sifra("A197")
def A197_penji_se_s_okretom(korijen, vrh, kadar, gleda=None, trajanje=1.8, nagib=30.0):
    """A197: lik stoji uz kutiju (licem ili bokom prema njoj) i popne se na nju, a za vrijeme penjanja se okrene prema
    smjeru gleda (vektor) - na vrhu nema zasebnog okreta. Prvo ide noga čije je završno mjesto bliže, stavi se odmah
    na svoje mjesto na vrhu; ruke se oslone na vrh (raširene po završnom smjeru), odgurne se, druga noga dođe uz nju.
    vrh = točka na gornjoj plohi (svijet). Bez gleda = A185 s bilo koje strane. nagib = najveći nagib trupa naprijed (°),
    manji kad je ispred viša prepreka. Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); n = _duljina_noge(korijen)
    kp = {"L": [], "R": []}
    fs = [kadar + int(T * t) for t in (0.0, 0.25, 0.45, 0.7, 0.85, 1.0)]; fa = (fs[0] + fs[1]) // 2
    _ocisti(rig, KOSTI_TIJELA, fs[0], fs[-1]); _ocisti(korijen, None, fs[0], fs[-1])
    scn.frame_set(fs[0]); kljuc(korijen, fs[0]); P0 = korijen.matrix_world.translation.copy()
    st, vis = _stopala_sad(korijen, fs[0]); P1 = Vector(vrh); fw = _naprijed_lika(korijen)
    d = _okret_kut(korijen, gleda); R = Matrix.Rotation(d, 3, "Z"); z0 = korijen.rotation_euler.z
    o = {s: (st[s] - P0) for s in "LR"}
    for s in "LR": o[s].z = 0
    ok = {s: R @ o[s] for s in "LR"}                                           # mjesta stopala na kraju (oko vrha)
    a = min("LR", key=lambda s: ((P1 + ok[s]) - P0).length); b = "L" if a == "R" else "R"
    nad = lambda p, s: Vector((p.x, p.y, P1.z + vis[s] + 0.06))
    cilj = {s: P1 + ok[s] + Vector((0, 0, vis[s])) for s in "LR"}
    # pomak u stranu (okomito na prvi smjer) ide ranije od pomaka naprijed: tijelo ne zahvati ono što je uz vrh
    sm = P1 - P0; sm.z = 0; lat = sm - fw * sm.dot(fw); P2 = P0 + fw * 0.03 + lat * 0.4
    P3 = P0 + fw * (sm.dot(fw) * 0.75) + lat; P3.z = P0.z + (P1.z - P0.z) * 0.85
    for f_, P_, u in ((fs[0], P0, 0.0), (fa, P0, 0.05), (fs[1], P0, 0.15), (fs[2], P2, 0.3), (fs[3], P3, 0.7), (fs[4], P1, 1.0), (fs[5], P1, 1.0)):
        korijen.rotation_euler.z = z0 + d * u; _korijen_na(korijen, P_, f_)
    # stopala: prva noga ravno gore, iznad svog mjesta na vrhu, dolje; druga stoji, pa gore i uz nju
    kp[a] += [(fs[0], st[a].copy()), (fa, nad(st[a], a)), (fs[1], nad(cilj[a], a)), (fs[2], cilj[a]), (fs[5], cilj[a])]
    kp[b] += [(fs[0], st[b].copy()), (fs[2], st[b].copy()), (fs[3], nad(st[b], b)),
              (fs[4], cilj[b] + Vector((0, 0, max(0.08 * n, 0.03)))), (fs[5], cilj[b])]
    for f_, nap, dz in ((fa, 10, -0.03), (fs[1], 18, -0.05), (fs[2], 30, -0.12), (fs[3], 22, -0.08), (fs[4], 8, 0.0), (fs[5], 0.0, 0.0)):
        _tijelo_poza(korijen, f_, nap * nagib / 30.0, dz)
    l1 = R @ _lijevo_lika(korijen); ruke = P0.lerp(P1, 0.6); ruke.z = P1.z + 0.01
    for f_ in (fs[2], fs[3]):
        _saka_svijet(korijen, "L", ruke + l1 * 0.12, f_, najvise=1.0); _saka_svijet(korijen, "R", ruke - l1 * 0.12, f_, najvise=1.0)
    for f_ in (fs[4], fs[5]): _sake_mirno(korijen, f_)
    _stopala_po_kadrima(korijen, kp)
    return fs[5]


@sifra("A198")
def A198_sidji_s_okretom(korijen, dolje, kadar, gleda=None, trajanje=1.4):
    """A198: lik silazi s kutije na bilo koju stranu (u stranu, naprijed, natrag) i usput se okrene prema smjeru gleda
    (vektor), pa dolje stoji već licem kamo dalje ide. Prva ide noga na strani silaska: digne se iznad gornje plohe,
    prijeđe rub, spusti se na tlo; korijen se spusti; druga prijeđe rub i dođe uz nju. dolje = točka na tlu (svijet).
    Vrati završni kadar."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); n = _duljina_noge(korijen)
    kp = {"L": [], "R": []}
    fs = [kadar + int(T * t) for t in (0.0, 0.3, 0.55, 0.8, 1.0)]; fm = (fs[2] + fs[3]) // 2
    _ocisti(rig, KOSTI_TIJELA, fs[0], fs[-1]); _ocisti(korijen, None, fs[0], fs[-1])
    scn.frame_set(fs[0]); kljuc(korijen, fs[0]); P0 = korijen.matrix_world.translation.copy()
    st, vis = _stopala_sad(korijen, fs[0]); P1 = Vector(dolje)
    d = _okret_kut(korijen, gleda); R = Matrix.Rotation(d, 3, "Z"); z0 = korijen.rotation_euler.z
    o = {s: (st[s] - P0) for s in "LR"}
    for s in "LR": o[s].z = 0
    ok = {s: R @ o[s] for s in "LR"}; sm = (P1 - P0); sm.z = 0
    a = max("LR", key=lambda s: o[s].dot(sm)); b = "L" if a == "R" else "R"
    nad = lambda p, s: Vector((p.x, p.y, P0.z + vis[s] + 0.05))
    cilj = {s: P1 + ok[s] + Vector((0, 0, vis[s])) for s in "LR"}
    P2 = P0.lerp(P1, 0.6); P2.z = P1.z + (P0.z - P1.z) * 0.35
    for f_, P_, u in ((fs[0], P0, 0.0), (fs[1], P0, 0.2), (fs[2], P2, 0.5), (fm, P2.lerp(P1, 0.4), 0.75), (fs[3], P1, 1.0), (fs[4], P1, 1.0)):
        korijen.rotation_euler.z = z0 + d * u; _korijen_na(korijen, P_, f_)
    kp[a] += [(fs[0], st[a].copy()), (fs[1], nad(P0.lerp(P1, 0.75) + o[a], a)), (fs[2], cilj[a]), (fs[4], cilj[a])]
    kp[b] += [(fs[0], st[b].copy()), (fs[2], st[b].copy()), (fm, nad(P0.lerp(P1, 0.75) + ok[b], b)),
              (fs[3], cilj[b] + Vector((0, 0, 0.08 * n))), (fs[4], cilj[b])]
    for f_, nap, dz in ((fs[1], 10, -0.12), (fs[2], 12, -0.1), (fm, 8, -0.05), (fs[3], 4, 0.0), (fs[4], 0.0, 0.0)):
        _tijelo_poza(korijen, f_, nap, dz)
    _stopala_po_kadrima(korijen, kp)
    return fs[4]


@sifra("A199")
def A199_stavi_na_glavu(korijen, predmet, kadar, trajanje=2.0, spust=None, nagib_glave=28.0, nagib_tijela=12.0, hvat=None):
    """A199 (20. 12., EP20): lik stoji uz stol, nagne se i uhvati predmet (kapu, ishodište na dnu) objema šakama za rub,
    digne ga pred lice, glavu nagne naprijed i navuče ga odozgo na glavu (kratke ruke i velika glava: glava ide u kapu,
    ne kapa preko glave; predmet ne prolazi kroz glavu), pusti ga i uspravi glavu. Od spuštanja predmet ide s glavom
    (Child Of na kost glava). spust (m): dno predmeta ispod tjemena (None = sjedne na tjeme; velika kapa = visina krune,
    pa prekrije oči). nagib_tijela: naklon trupa dok navlači (mali lik s velikom kapom: duboko, da glava uđe u kapu sprijeda).
    hvat (m): polumjer hvata u prostoru predmeta (None = rub oboda; velika kapa i kratke ruke: kruna). Kapa najprije ide
    naprijed od lica, pa gore (lice ne ulazi u kapu). Vrati (završni kadar, kadar kad je predmet na glavi)."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); pb = rig.pose.bones["glava"]
    f0, f1, f2, f3, f4 = kadar, kadar + int(T * 0.28), kadar + int(T * 0.62), kadar + int(T * 0.8), kadar + T
    _ocisti(rig, KOSTI_TIJELA + ("glava",), f0, f4); scn.frame_set(f0); kljuc(korijen, f0); pb.keyframe_insert("rotation_euler", frame=f0)
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen)
    Mh = lambda: rig.matrix_world @ pb.matrix
    # tjeme (glava + kosa) u prostoru kosti glave, iz uspravne glave na f0
    gl = [o for o in rig.children if o.type == "MESH" and o.parent_bone == "glava" and o.name.endswith("_head")]
    mr = gl + [c for o in gl for c in o.children if c.type == "MESH" and c.visible_get()]
    bb = [o.matrix_world @ Vector(c) for o in mr for c in o.bound_box]
    sx = sum(p.x for p in bb) / len(bb); sy = sum(p.y for p in bb) / len(bb)
    vrh = Vector((sx, sy, max(p.z for p in bb)))
    M0 = Mh(); Mi = M0.inverted(); up_l = (Mi.to_3x3() @ Vector((0, 0, 1))).normalized()
    pbb = [Vector(c) for c in predmet.bound_box]; hk = max(p.z for p in pbb) - min(p.z for p in pbb)
    rb = max(max(abs(p.x), abs(p.y)) for p in pbb) * max(predmet.matrix_world.to_scale())
    sp = 0.004 if spust is None else spust
    rh = rb if hvat is None else hvat; zh = 0.02 * hk if hvat is None else 0.3 * hk
    M_stol = predmet.matrix_world.copy()
    Ml = Matrix.Translation(Mi @ vrh - up_l * sp) @ (Mi.to_3x3() @ M_stol.to_3x3()).to_4x4()      # predmet na glavi, prostor glave
    Mnad = Matrix.Translation(up_l * (hk + 0.03)) @ Ml                                              # iznad tjemena (nagnute glave)
    # doseg do stola: nagib trupa iz visine ramena i duljine ruke
    b = rig.data.bones; ruka = (b["nadlaktica_L"].length + b["podlaktica_L"].length) * rig.matrix_world.to_scale().x
    rame = (rig.matrix_world @ b["nadlaktica_L"].head_local).z
    d_h = max(0.0, ((M_stol.translation - korijen.matrix_world.translation) * Vector((1, 1, 0))).length - rh - 0.08)   # do bližeg ruba
    d_v = max(0.0, rame - M_stol.translation.z - 0.02)
    treba = math.hypot(d_h, d_v) / max(0.05, ruka)
    naprijed = max(8.0, min(40.0, 40.0 * (treba - 0.65) / 0.6 + 8.0)); dz = -max(0.0, min(0.25, 0.3 * (treba - 0.95)))
    _tijelo_poza(korijen, f1, naprijed=naprijed, dz=dz)
    _tijelo_poza(korijen, f2, naprijed=nagib_tijela * 0.85, dz=0.0); _tijelo_poza(korijen, f3, naprijed=nagib_tijela, dz=0.0); _tijelo_poza(korijen, f4, 0.0, 0.0)
    oci_z = vrh.z - 0.6 * (vrh.z - (rig.matrix_world @ pb.head).z)
    p_kim = korijen.matrix_world.translation + n * 0.6 + Vector((0, 0, oci_z - 0.6 * math.tan(math.radians(nagib_glave))))
    p_ravno = korijen.matrix_world.translation + n * 2.0 + Vector((0, 0, oci_z))
    for f_, p_, u_ in ((f1, M_stol.translation, 0.5), (f2, p_kim, 1.0), (f3, p_kim, 1.0), (f4, p_ravno, 0.6)):
        scn.frame_set(f_); A174_gledaj(korijen, p_, glava=u_, najvise=nagib_glave + 6.0); pb.keyframe_insert("rotation_euler", frame=f_)
    def rub(M):                                                           # šake na rubu, na strani bližoj ramenu (i malo u stranu)
        c = M @ Vector((0, 0, zh)); out = []
        for s_, bok in (("L", l), ("R", -l)):
            ra = rig.matrix_world @ rig.pose.bones["nadlaktica_" + s_].head; d_ = ra - c; d_.z = 0
            d_ = (d_.normalized() if d_.length > 1e-4 else bok) + bok * 0.9 * min(1.0, 0.08 / max(rb, 1e-3))   # mali predmet: šake razmaknute
            d_ = d_ - (M.to_3x3() @ Vector((0, 0, 1))).normalized() * d_.dot((M.to_3x3() @ Vector((0, 0, 1))).normalized())   # u ravnini hvata
            out.append(c + d_.normalized() * (rh + 0.01))
        return out
    def postavi(f_, M):
        predmet.matrix_world = M; _osvjezi(); predmet.keyframe_insert("location", frame=f_); predmet.keyframe_insert("rotation_euler", frame=f_)
        pL, pR = rub(M); _saka_svijet(korijen, "L", pL, f_, najvise=1.0); _saka_svijet(korijen, "R", pR, f_, najvise=1.0)
    predmet.keyframe_insert("location", frame=f0); predmet.keyframe_insert("rotation_euler", frame=f0)
    for f_ in range(f0 + int((f1 - f0) * 0.4), f1 + 1):                    # šake do ruba (predmet miruje)
        scn.frame_set(f_); _osvjezi(); u = (f_ - f0) / max(1, f1 - f0)
        if f_ == f1: postavi(f_, M_stol)
    def blend(Ma, Mb, u):
        u = u * u * (3 - 2 * u); q = Ma.to_quaternion().slerp(Mb.to_quaternion(), u)
        return Matrix.Translation(Ma.translation.lerp(Mb.translation, u)) @ q.to_matrix().to_4x4()
    for f_ in range(f1 + 1, f2 + 1):                                      # digne pred lice i iznad nagnute glave (luk)
        scn.frame_set(f_); _osvjezi(); u = (f_ - f1) / max(1, f2 - f1)
        W = Matrix.Translation(n * 0.14 + Vector((0, 0, 0.06))) @ M_stol           # prvo naprijed od lica i malo gore
        M = blend(M_stol, W, u / 0.35) if u < 0.35 else blend(W, Mh() @ Mnad, (u - 0.35) / 0.65)
        postavi(f_, M)
    for f_ in range(f2 + 1, f3 + 1):                                      # navuče na glavu
        scn.frame_set(f_); _osvjezi(); u = (f_ - f2) / max(1, f3 - f2)
        postavi(f_, blend(Mh() @ Mnad, Mh() @ Ml, u))
    scn.frame_set(f3); _osvjezi(); Mp = Mh(); predmet.matrix_world = Mp @ Ml; _osvjezi()
    predmet.keyframe_insert("location", frame=f3); predmet.keyframe_insert("rotation_euler", frame=f3)
    for fc in _fcurves(predmet):
        for kp in fc.keyframe_points:
            if kp.co.x >= f3: kp.interpolation = "CONSTANT"
    c = predmet.constraints.new("CHILD_OF"); c.target = rig; c.subtarget = "glava"; c.inverse_matrix = Mp.inverted()
    c.influence = 0.0; c.keyframe_insert("influence", frame=f3 - 1); c.influence = 1.0; c.keyframe_insert("influence", frame=f3)
    predmet["A199_glava"] = [list(r) for r in Mp]                          # za kasnije pomicanje na glavi (npr. kapa klizne natrag)
    _sake_mirno(korijen, f4)
    _postavi_stanje(korijen, L="prazno", R="prazno")
    return f4, f3


@sifra("A200")
def A200_baci_na_glavu(korijen, predmet, kadar, trajanje=1.7, spust=None, hvat=None, visina_leta=0.3):
    """A200 (20. 12., EP20): lik kratkih ruku i velike glave ne može predmet (veliku kapu) držati iznad glave, pa ga baci:
    nagne se, uhvati ga sa strana (hvat = polumjer hvata u prostoru predmeta, None = obod), digne pred prsa (ispred lica,
    ne kroz njega), zamahne rukama gore i pusti; predmet leti lukom iznad tjemena i padne okomito na glavu (spust kao A199).
    Glava prati let pa je uspravna kad predmet sjedne. Od pada predmet ide s glavom (Child Of na kost glava).
    Vrati (završni kadar, kadar kad je predmet na glavi)."""
    rig = rig_od(korijen); scn = bpy.context.scene; T = _kadrovi(trajanje); pb = rig.pose.bones["glava"]
    f0 = kadar; f1 = kadar + int(T * 0.25); f2 = kadar + int(T * 0.45); f2b = kadar + int(T * 0.52)
    f3 = kadar + int(T * 0.8); f4 = kadar + T
    _ocisti(rig, KOSTI_TIJELA + ("glava",), f0, f4); scn.frame_set(f0); kljuc(korijen, f0); pb.keyframe_insert("rotation_euler", frame=f0)
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen); Mh = lambda: rig.matrix_world @ pb.matrix
    gl = [o for o in rig.children if o.type == "MESH" and o.parent_bone == "glava" and o.name.endswith("_head")]
    mr = gl + [c for o in gl for c in o.children if c.type == "MESH" and c.visible_get()]
    bb = [o.matrix_world @ Vector(c) for o in mr for c in o.bound_box]
    sx = sum(p.x for p in bb) / len(bb); sy = sum(p.y for p in bb) / len(bb); vrh = Vector((sx, sy, max(p.z for p in bb)))
    brada = min(p.z for p in bb)
    M0 = Mh(); Mi = M0.inverted(); up_l = (Mi.to_3x3() @ Vector((0, 0, 1))).normalized()
    pbb = [Vector(c) for c in predmet.bound_box]; hk = max(p.z for p in pbb) - min(p.z for p in pbb)
    rb = max(max(abs(p.x), abs(p.y)) for p in pbb) * max(predmet.matrix_world.to_scale())
    rh = rb if hvat is None else hvat; zh = 0.02 * hk if hvat is None else 0.3 * hk
    sp = 0.004 if spust is None else spust
    M_stol = predmet.matrix_world.copy(); R_stol = M_stol.to_3x3().to_4x4()
    Ml = Matrix.Translation(Mi @ vrh - up_l * sp) @ (Mi.to_3x3() @ M_stol.to_3x3()).to_4x4()
    b = rig.data.bones; ruka = (b["nadlaktica_L"].length + b["podlaktica_L"].length) * rig.matrix_world.to_scale().x
    rame = rig.matrix_world @ b["nadlaktica_L"].head_local
    d_h = max(0.0, ((M_stol.translation - korijen.matrix_world.translation) * Vector((1, 1, 0))).length - rh - 0.05)
    d_v = max(0.0, rame.z - M_stol.translation.z - zh)
    treba = math.hypot(d_h, d_v) / max(0.05, ruka)
    _tijelo_poza(korijen, f1, naprijed=max(6.0, min(22.0, 45.0 * (treba - 0.75))), dz=0.0)   # nos iznad krune
    _tijelo_poza(korijen, f2, naprijed=4.0, dz=0.0); _tijelo_poza(korijen, f2b, naprijed=-6.0, dz=0.02)
    _tijelo_poza(korijen, f3, naprijed=-3.0, dz=0.0); _tijelo_poza(korijen, f4, 0.0, 0.0)
    oci_z = vrh.z - 0.6 * (vrh.z - (rig.matrix_world @ pb.head).z); k0 = korijen.matrix_world.translation
    for f_, p_, u_ in ((f1, M_stol.translation, 0.15), (f2, k0 + n * 0.8 + Vector((0, 0, oci_z - 0.15)), 0.5),
                       (f2b + 3, k0 + n * 0.5 + Vector((0, 0, vrh.z + 0.6)), 0.6), (f3 - 2, k0 + n * 2.0 + Vector((0, 0, oci_z)), 0.8)):
        scn.frame_set(f_); A174_gledaj(korijen, p_, glava=u_, najvise=40.0); pb.keyframe_insert("rotation_euler", frame=f_)
    def hvat_tocke(M):
        c = M @ Vector((0, 0, zh)); ax = (M.to_3x3() @ Vector((0, 0, 1))).normalized(); out = []
        for s_, bok in (("L", l), ("R", -l)):
            ra = rig.matrix_world @ rig.pose.bones["nadlaktica_" + s_].head; d_ = ra - c; d_ -= ax * d_.dot(ax)
            d_ = (d_.normalized() if d_.length > 1e-4 else bok) + bok * 0.9 * min(1.0, 0.08 / max(rh, 1e-3))
            d_ -= ax * d_.dot(ax); out.append(c + d_.normalized() * (rh + 0.01))
        return out
    def postavi(f_, M, ruke=True):
        predmet.matrix_world = M; _osvjezi(); predmet.keyframe_insert("location", frame=f_); predmet.keyframe_insert("rotation_euler", frame=f_)
        if ruke:
            pL, pR = hvat_tocke(M); _saka_svijet(korijen, "L", pL, f_, najvise=1.0); _saka_svijet(korijen, "R", pR, f_, najvise=1.0)
    def blend(Ma, Mb, u):
        u = u * u * (3 - 2 * u); q = Ma.to_quaternion().slerp(Mb.to_quaternion(), u)
        return Matrix.Translation(Ma.translation.lerp(Mb.translation, u)) @ q.to_matrix().to_4x4()
    predmet.keyframe_insert("location", frame=f0); predmet.keyframe_insert("rotation_euler", frame=f0)
    scn.frame_set(f1); postavi(f1, M_stol)
    # pred prsa: ispod brade, naprijed toliko da kruna ne dira lice
    P_prsa = k0 + n * (0.25 + rh + 0.03) + Vector((0, 0, min(rame.z + 0.02, brada - hk * 0.3)))   # lice nagnutog lika ~0,3 m ispred korijena
    P_prsa.z = max(P_prsa.z, M_stol.translation.z + 0.04)
    M_prsa = Matrix.Translation(P_prsa) @ R_stol
    for f_ in range(f1 + 1, f2 + 1):
        scn.frame_set(f_); _osvjezi(); u = (f_ - f1) / max(1, f2 - f1)
        M_pod = Matrix.Translation(Vector((P_prsa.x, P_prsa.y, M_stol.translation.z + 0.03))) @ R_stol   # prvo naprijed nisko, pa gore
        M = blend(M_stol, M_pod, u / 0.45) if u < 0.45 else blend(M_pod, M_prsa, (u - 0.45) / 0.55); postavi(f_, M)
    # zamah gore i pusti (f2 -> f2b), let (f2b -> f3): luk iznad tjemena, zadnji dio okomito dolje
    P_rel = P_prsa + Vector((0, 0, 0.12)) - n * 0.03
    for f_ in range(f2 + 1, f2b + 1):
        scn.frame_set(f_); _osvjezi(); u = (f_ - f2) / max(1, f2b - f2)
        postavi(f_, blend(M_prsa, Matrix.Translation(P_rel) @ R_stol, u))
    rel = f2b
    for f_ in range(rel + 1, f3 + 1):
        scn.frame_set(f_); _osvjezi(); u = (f_ - rel) / max(1, f3 - rel)
        Mt = Mh() @ Ml; P_nad = Mt.translation + Vector((0, 0, hk * 0.9))
        if u < 0.7:
            v = u / 0.7; A, C = P_rel, P_nad; B = (A + C) / 2 + Vector((0, 0, visina_leta + max(0.0, C.z - A.z) * 0.3))
            p = A * (1 - v) ** 2 + B * 2 * v * (1 - v) + C * v * v
            q = R_stol.to_quaternion().slerp(Mt.to_quaternion(), v); M = Matrix.Translation(p) @ q.to_matrix().to_4x4()
            M = M @ Matrix.Rotation(math.radians(12) * math.sin(math.pi * v), 4, "X")       # malo se zaljulja u letu
        else:
            v = (u - 0.7) / 0.3; v = v * v                                      # pada sve brže
            M = Matrix.Translation(P_nad.lerp(Mt.translation, v)) @ Mt.to_quaternion().to_matrix().to_4x4()
        postavi(f_, M, ruke=False)
    # ruke: zamah gore pa polako dolje
    for f_, vis in ((f2b, 0.2), (f2b + 4, 0.24), (f3, 0.12)):
        scn.frame_set(f_); _osvjezi(); c = rame + n * 0.1 + Vector((0, 0, vis))
        _saka_svijet(korijen, "L", c + l * 0.06, f_, najvise=1.0); _saka_svijet(korijen, "R", c - l * 0.06 - l * 2 * (rame - k0).dot(l), f_, najvise=1.0)
    scn.frame_set(f3); _osvjezi(); Mp = Mh(); predmet.matrix_world = Mp @ Ml; _osvjezi()
    predmet.keyframe_insert("location", frame=f3); predmet.keyframe_insert("rotation_euler", frame=f3)
    for fc in _fcurves(predmet):
        for kp in fc.keyframe_points:
            if kp.co.x >= f3: kp.interpolation = "CONSTANT"
    c = predmet.constraints.new("CHILD_OF"); c.target = rig; c.subtarget = "glava"; c.inverse_matrix = Mp.inverted()
    c.influence = 0.0; c.keyframe_insert("influence", frame=f3 - 1); c.influence = 1.0; c.keyframe_insert("influence", frame=f3)
    predmet["A199_glava"] = [list(r) for r in Mp]
    _sake_mirno(korijen, f4)
    _postavi_stanje(korijen, L="prazno", R="prazno")
    return f4, f3


# ---------------- stara imena (zamjenska, samo za stare skripte i Arhivu) ----------------
disi = A01_disi
hoda = A02_hoda
ceka = A03_ceka
sjedni = A04_sjedni
odmakni_od_stola = A04b_odmakni_od_stola
sjeda = A05a_sjeda
ustaje = A05b_ustaje
drzi_mobitel = A06_drzi_mobitel
tipkaj = A07_tipkaj
vadi_mobitel = A08a_vadi_mobitel
spremi_mobitel = A08b_spremi_mobitel
pokazi_mobitel = A09_pokazi_mobitel
gledaj_tudji = A10_gledaj_tudji
razmisli = A11_razmisli
veselje = A12_veselje
razocaranje = A13_razocaranje
pobjeda = A14_pobjeda
nosi_predmet = A146_nosi_predmet
podigni_predmet = A147_podigni_predmet
spusti_predmet = A148_spusti_predmet
pije_kavu = A15_pije_kavu
drzi_stup = A16_drzi_stup
tipkaj_racunalo = A17_tipkaj_racunalo
gledaj = A174_gledaj
odmjeri = A178_odmjeri
posegni = A179_posegni
za_racunalo = A17b_za_racunalo
mase = A18_mase
pusti_stup = A180_pusti_stup
nagni_se_u_stranu = A181_nagni_se_u_stranu
baci = A182_baci
u_saci = A182b_u_saci
hoda_na_traci = A183_hoda_na_traci
pomakni_s_trakom = A183b_pomakni_s_trakom
pritisni_poklopac = A184_pritisni_poklopac
odskoci_poklopac = A184b_odskoci_poklopac
penji_se_na = A185_penji_se_na
sidji_s = A186_sidji_s
propni_se = A187_propni_se
trzaj = A188_trzaj
spori_treptaj = A189_spori_treptaj
pogledaj_okolo = A19_pogledaj_okolo
odmakni_se_od_stola = A190_odmakni_se_od_stola
primakni_se_stolu = A191_primakni_se_stolu
okreni_se = A20_okreni_se
gleda_kroz_prozor = A22_gleda_kroz_prozor
odlozi_mobitel = A26_odlozi_mobitel
uzmi_mobitel = A27_uzmi_mobitel
vuci_kofer = A31_vuci_kofer
slegne_ramenima = A36_slegne_ramenima
zaustavi_se = A37_zaustavi_se
skok_zamah = A45_skok_zamah
skok_doskok = A45b_skok_doskok
kimni = A57_kimni


@sifra("A173")
def A173_trci(korijen, put, kadar, brzina=1.0, brzina_trka=2.0, korak=None, zauzeta=None, njihanje_ruku=1.0, seed=0, po_tlu=False):
    """A173 (20. 12., EP24): trčanje po putu - A02 s duljim korakom, većom brzinom, trupom nagnutim naprijed (12°),
    stopalom visoko u zamahu, većim poskokom trupa i savijenim rukama koje jače mašu. Ubrza u prvom i uspori u zadnjem
    koraku (kao A02). Nosi li lik predmet, njihanje_ruku=0 i poslije A146 u istom rasponu. Vrati završni kadar."""
    rig = rig_od(korijen); b = rig.data.bones
    noga = b["natkoljenica_L"].length + b["potkoljenica_L"].length
    if korak is None: korak = 1.3 * noga * rig.matrix_world.to_scale().x
    return A02_hoda(korijen, put, kadar, brzina=brzina, korak=korak, brzina_hoda=brzina_trka, njihanje_ruku=njihanje_ruku,
                    seed=seed, zauzeta=zauzeta, po_tlu=po_tlu, nagib=12.0, dizanje=0.22, poskok=0.05, mah=0.30, ruke_gore=0.22)


@sifra("A201")
def A201_pritisni_dugme(korijen, tocka, kadar, trajanje=0.9, ruka="R", dubina=0.03, drzi=0.3):
    """A201 (20. 12., EP24): lik stoji pred velikim dugmetom i pritisne ga jednom rukom: šaka do tocka (svijet, vrh
    dugmeta), trup se nagne koliko treba da rame dosegne, šaka se spusti za dubina (dugme ide s njom - dugme ključa
    skripta), drži drzi s, pusti i uspravi se, ruka uz tijelo. Vrati (kadar pritiska, završni kadar)."""
    _trazi(korijen, tijelo="stoji", L="prazno", R="prazno", ime="pritisni_dugme")
    _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + int(T * 0.45); f2 = f1 + max(3, int(T * 0.2)); f3 = f2 + _kadrovi(drzi); f4 = f3 + int(T * 0.45)
    _ocisti(rig, KOSTI_TIJELA, kadar, f4); scn.frame_set(kadar); kljuc(korijen, kadar)
    a = korijen["ruka"]; inv = rig.matrix_world.inverted()
    cilj = inv @ Vector(tocka); dolje = inv @ (Vector(tocka) - Vector((0, 0, dubina)))
    kut_ = 0.0
    for k in range(0, 46, 2):                                             # najmanji nagib s kojim rame dosegne dugme
        _tijelo_poza(korijen, f1, naprijed=k, dz=-0.05 * k / 45)
        if (pbs["nadlaktica_" + ruka].head - dolje).length <= 0.93 * a: kut_ = k; break
        kut_ = k
    _tijelo_poza(korijen, f1, naprijed=kut_, dz=-0.05 * kut_ / 45); _saka_na(rig, ruka, cilj + Vector((0, 0, 0.02)), f1)
    _tijelo_poza(korijen, f2, naprijed=kut_ + 3, dz=-0.05 * kut_ / 45 - 0.01); _saka_na(rig, ruka, dolje, f2)
    _tijelo_poza(korijen, f3, naprijed=kut_ + 3, dz=-0.05 * kut_ / 45 - 0.01); _saka_na(rig, ruka, dolje, f3)
    _tijelo_poza(korijen, f4, 0.0, 0.0); _sake_mirno(korijen, f4)
    druga = "L" if ruka == "R" else "R"
    pb = pbs["IK_saka_" + druga]
    for f in (kadar, f1, f2, f3): scn.frame_set(f); pb.keyframe_insert("location", frame=f)
    lik3_lice.pogled_u(rig, Vector(tocka), kadar=kadar + 2)
    _postavi_stanje(korijen, L="prazno", R="prazno")
    return f2, f4



# ---------------- Gemini krug 2 (20. 12. 2026., priče 25-33): A176, A177, A202-A212 ----------------
def _gore_svijet(korijen, s, p_svijet, f, najvise=0.97):
    """pomoćno: šaka s na točku svijeta na kadru f (ključ)"""
    _saka_svijet(korijen, s, p_svijet, f, najvise=najvise)


def _nagib_do(korijen, ruka, cilj_svijet, f, najvise=45, faktor=0.93):
    """najmanji nagib trupa (°) s kojim rame dosegne cilj (kao A201); postavi trup na kadru f i vrati kut"""
    rig = rig_od(korijen); pbs = rig.pose.bones; a = korijen["ruka"]; inv = rig.matrix_world.inverted()
    c = inv @ Vector(cilj_svijet); kut_ = 0
    for k in range(0, najvise + 1, 3):
        _tijelo_poza(korijen, f, naprijed=k, dz=-0.05 * k / 45); kut_ = k
        if (pbs["nadlaktica_" + ruka].head - c).length <= faktor * a: break
    return kut_


@sifra("A176")
def A176_padne(korijen, kadar, trajanje=0.5, lezi=0.7, ustaje=0.9, nagib=60.0):
    """A176 (20. 12., priče 28 i 33): lik padne naprijed na koljena i ruke (trup se spusti i nagne, šake na tlo pred
    njim), ostane lezi s, pa se uspravi (ustaje=0: ostane dolje). Stopala ostaju na tlu. Vrati završni kadar."""
    _mjere(korijen); rig = rig_od(korijen); scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + T; f2 = f1 + _kadrovi(lezi); f3 = f2 + (_kadrovi(ustaje) if ustaje else 0)
    _ocisti(rig, KOSTI_TIJELA, kadar, f3 + 1); scn.frame_set(kadar); kljuc(korijen, kadar)
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen); P = korijen.matrix_world.translation.copy()
    nog = _duljina_noge(korijen) * rig.matrix_world.to_scale().x; r = korijen["m_saka"] * rig.matrix_world.to_scale().x
    fm = kadar + max(1, T // 2)
    _tijelo_poza(korijen, fm, naprijed=nagib * 0.5, dz=-0.15); _tijelo_poza(korijen, f1, naprijed=nagib, dz=-0.5)
    _tijelo_poza(korijen, f2, naprijed=nagib, dz=-0.5)
    for s, sx in (("L", 1), ("R", -1)):
        p = P + n * 0.95 * nog + l * sx * 0.2 * nog + Vector((0, 0, r))
        _saka_svijet(korijen, s, p + n * 0.15 * nog + Vector((0, 0, 0.35 * nog)), fm, najvise=1.0)
        _saka_svijet(korijen, s, p, f1, najvise=1.0); _saka_svijet(korijen, s, p, f2, najvise=1.0)
    if ustaje:
        _tijelo_poza(korijen, f3, 0.0, 0.0); _sake_mirno(korijen, f3)
    return f3 if ustaje else f2


@sifra("A177")
def A177_gura_veliki_predmet(korijen, tocka, kadar, trajanje=1.5, pomak=None, napor=1.0, sirina=0.16):
    """A177 (20. 12., priče 26 i 32): lik gura velik predmet (vrata, kolica) objema rukama: šake na tocka (svijet,
    lijevo-desno za sirina × noga), trup nagnut naprijed (25° + napor), šake i trup titraju od napora. pomak (vektor
    svijeta): lik se za toliko pomakne tijekom guranja (predmet pomiče skripta; bez pomaka stopala proklizavaju u
    mjestu). Na kraju ruke uz tijelo. Vrati završni kadar."""
    _mjere(korijen); rig = rig_od(korijen); scn = bpy.context.scene
    T = _kadrovi(trajanje); k1 = kadar + T; f0 = kadar + _kadrovi(0.25); f9 = k1 - _kadrovi(0.25)
    _ocisti(rig, KOSTI_TIJELA, kadar, k1 + 1); scn.frame_set(kadar); kljuc(korijen, kadar)
    P = korijen.matrix_world.translation.copy(); l = _lijevo_lika(korijen); n = _naprijed_lika(korijen)
    nog = _duljina_noge(korijen) * rig.matrix_world.to_scale().x; pomak = Vector(pomak) if pomak is not None else Vector()
    nk = max(3, int((f9 - f0) / 5))
    for i in range(nk + 1):
        f = f0 + round(i * (f9 - f0) / nk); u = i / nk; tr = (0.012 if i % 2 else -0.012) * napor * nog
        d = pomak * u
        if pomak.length == 0: d = -n * (0.04 * nog * napor if i % 2 else 0.0)            # stopala proklizavaju
        _korijen_na(korijen, P + d, f)
        _tijelo_poza(korijen, f, naprijed=25 + 6 * napor + (3 if i % 2 else 0), dz=-0.06)
        for s, sx in (("L", 1), ("R", -1)):
            _saka_svijet(korijen, s, Vector(tocka) + pomak * u + l * sx * sirina * nog + n * tr, f, najvise=1.0)
    _korijen_na(korijen, P + pomak, k1); _tijelo_poza(korijen, k1, 0.0, 0.0); _sake_mirno(korijen, k1)
    return k1


@sifra("A202")
def A202_gurne_rukom(korijen, tocka, kadar, trajanje=0.8, ruka="R", dubina=0.06, drzi=0.15):
    """A202 (20. 12., priče 25, 26, 29, 30): lik jednom rukom gurne (ili pritisne) predmet ispred sebe vodoravno:
    šaka do tocka (svijet), trup se nagne koliko treba, šaka ode naprijed za dubina (predmet pomiče skripta), drži,
    vrati se. Prekidač na zidu, vrata, kofer, vrata hladnjaka. Vrati (kadar dodira, završni kadar)."""
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + int(T * 0.45); f2 = f1 + max(3, int(T * 0.2)); f3 = f2 + _kadrovi(drzi); f4 = f3 + int(T * 0.45)
    _ocisti(rig, KOSTI_TIJELA, kadar, f4 + 1); scn.frame_set(kadar); kljuc(korijen, kadar)
    n = _naprijed_lika(korijen); c = Vector(tocka); c2 = c + n * dubina
    kut_ = _nagib_do(korijen, ruka, c2, f1)
    _saka_svijet(korijen, ruka, c - n * 0.02, f1, najvise=1.0)
    _tijelo_poza(korijen, f2, naprijed=kut_ + 3, dz=-0.05 * kut_ / 45); _saka_svijet(korijen, ruka, c2, f2, najvise=1.0)
    _tijelo_poza(korijen, f3, naprijed=kut_ + 3, dz=-0.05 * kut_ / 45); _saka_svijet(korijen, ruka, c2, f3, najvise=1.0)
    _tijelo_poza(korijen, f4, 0.0, 0.0); _sake_mirno(korijen, f4)
    druga = "L" if ruka == "R" else "R"; pb = pbs["IK_saka_" + druga]
    for f in (kadar, f1, f2, f3): scn.frame_set(f); pb.keyframe_insert("location", frame=f)
    lik3_lice.pogled_u(rig, c, kadar=kadar + 2)
    return f2, f4


def _sake_kod_glave(korijen, kadar, trajanje, tocka_fn, razmak, natrag=0.0, drzi=None, kim=0.0, ime="sake_glava", do=None):
    """pomoćno za A203-A205 i A208: obje šake do točke uz glavu (tocka_fn(korijen) u svijetu, razmak lijevo-desno
    u udjelu polumjera glave), trup natrag za natrag °, drži, ruke dolje.
    do (EP42): poza se drži do kadra do (šake gore za 9 sličica, dolje za 12), trajanje i drzi se tada ne gledaju."""
    if do: trajanje = (do + 12 - kadar) / bpy.context.scene.render.fps
    R = _Reakcija(korijen, kadar, trajanje, 1.0, ime, mobitel=False)
    rig = R.rig; inv = rig.matrix_world.inverted(); scn = bpy.context.scene
    g = _glava_r(korijen)
    t_do = 0.25; t_drzi = 0.8 if drzi is None else min(0.9, t_do + drzi)
    if do: t_do, t_drzi = 9 / (R.k1 - R.k0), (do - kadar) / (R.k1 - R.k0)
    scn.frame_set(R.f(t_do)); _osvjezi(); c = inv @ tocka_fn(korijen)
    for s, sx in (("L", 1), ("R", -1)):
        p = c + Vector((sx * razmak * g, 0, 0))
        R.saka(s, p, t_do); R.saka(s, p, t_drzi)
    R.tijelo(t_do, naprijed_kut=-natrag); R.tijelo(t_drzi, naprijed_kut=-natrag)
    R.glava(t_do, kim=kim); R.glava(t_drzi, kim=kim)
    return R.zavrsi()


@sifra("A203")
def A203_ruke_na_usta(korijen, kadar, trajanje=1.4, drzi=None, do=None):
    """A203 (20. 12., priča 25): šok - obje šake brzo pred usta, trup se malo trgne natrag, drži, ruke dolje."""
    _mjere(korijen); n = _naprijed_lika(korijen)
    return _sake_kod_glave(korijen, kadar, trajanje, lambda k: _usta_svijet(k) + n * 0.5 * _glava_r(k) * rig_od(k).matrix_world.to_scale().x,
                           0.35, natrag=8, drzi=drzi, kim=-6, ime="ruke_na_usta", do=do)


@sifra("A204")
def A204_ruke_na_glavu(korijen, kadar, trajanje=1.4, drzi=None, do=None):
    """A204 (20. 12., priča 32): užas - obje šake na tjeme (sa strane), glava malo naprijed, drži, ruke dolje."""
    _mjere(korijen)
    def t(k):
        sk = rig_od(k).matrix_world.to_scale().x; return _sredina_glave(k) + Vector((0, 0, 0.75 * _glava_r(k) * sk))
    return _sake_kod_glave(korijen, kadar, trajanje, t, 0.7, natrag=4, drzi=drzi, kim=8, ime="ruke_na_glavu", do=do)


@sifra("A205")
def A205_pokrije_oci(korijen, kadar, trajanje=1.4, drzi=None, do=None):
    """A205 (20. 12., priča 32): ne može gledati - obje šake pred oči, glava se spusti, drži, ruke dolje."""
    _mjere(korijen); n = _naprijed_lika(korijen)
    return _sake_kod_glave(korijen, kadar, trajanje, lambda k: _oci_svijet(k) + n * 0.6 * _glava_r(k) * rig_od(k).matrix_world.to_scale().x,
                           0.3, natrag=-4, drzi=drzi, kim=12, ime="pokrije_oci", do=do)


@sifra("A206")
def A206_trzne_se(korijen, kadar, trajanje=0.7, uzmak=0.25, smjer=None):
    """A206 (20. 12., priče 25 i 26): trzaj šoka - lik odskoči korak unatrag (ili u smjer, vektor svijeta) za uzmak ×
    noga, trup se zabaci, šake skoče pred prsa, pa se smiri. Vrati završni kadar."""
    _mjere(korijen); rig = rig_od(korijen); scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + max(2, int(T * 0.3)); k1 = kadar + T
    _ocisti(rig, KOSTI_TIJELA, kadar, k1 + 1); scn.frame_set(kadar); kljuc(korijen, kadar)
    P = korijen.matrix_world.translation.copy(); n = _naprijed_lika(korijen); l = _lijevo_lika(korijen)
    nog = _duljina_noge(korijen) * rig.matrix_world.to_scale().x
    d = (Vector(smjer).normalized() if smjer is not None else -n) * uzmak * nog
    st, _v = _stopala_sad(korijen, kadar)
    _korijen_na(korijen, P + d, f1); _korijen_na(korijen, P + d, k1)
    _stopalo_svijet(korijen, "L", st["L"] + d * 0.5 + Vector((0, 0, 0.08 * nog)), kadar + max(1, int(T * 0.15)))
    for s in "LR": _stopalo_svijet(korijen, s, st[s] + d, f1); _stopalo_svijet(korijen, s, st[s] + d, k1)
    _tijelo_poza(korijen, f1, naprijed=-12, dz=0.02); _tijelo_poza(korijen, k1, 0.0, 0.0)
    scn.frame_set(f1); _osvjezi(); prsa = rig.matrix_world @ rig.pose.bones["tijelo"].tail
    for s, sx in (("L", 1), ("R", -1)):
        _saka_svijet(korijen, s, prsa + n * 0.2 * nog + l * sx * 0.12 * nog, f1)
    _sake_mirno(korijen, k1)
    return k1


@sifra("A207")
def A207_potapsa(korijen, tocka, kadar, puta=2, trajanje=1.0, ruka="R", visina=0.07):
    """A207 (20. 12., priče 25 i 28): lik dlanom tapše (ili lupka) po vrhu ili boku predmeta: šaka do tocka (svijet),
    puta puta gore za visina i dolje, trup se nagne koliko treba, pa ruka uz tijelo. Vrati (kadar zadnjeg dodira, kraj)."""
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + int(T * 0.3); kor = max(3, int(T * 0.4 / max(1, puta))); fz = f1 + kor * 2 * (puta - 1)
    k1 = fz + int(T * 0.3)
    _ocisti(rig, KOSTI_TIJELA, kadar, k1 + 1); scn.frame_set(kadar); kljuc(korijen, kadar)
    c = Vector(tocka); kut_ = _nagib_do(korijen, ruka, c, f1)
    for i in range(puta):
        fd = f1 + i * 2 * kor
        _tijelo_poza(korijen, fd, naprijed=kut_, dz=-0.05 * kut_ / 45); _saka_svijet(korijen, ruka, c, fd, najvise=1.0)
        if i < puta - 1:
            _tijelo_poza(korijen, fd + kor, naprijed=kut_, dz=-0.05 * kut_ / 45)
            _saka_svijet(korijen, ruka, c + Vector((0, 0, visina)) - _naprijed_lika(korijen) * 0.02, fd + kor, najvise=1.0)
    _tijelo_poza(korijen, k1, 0.0, 0.0); _sake_mirno(korijen, k1)
    druga = "L" if ruka == "R" else "R"; pb = pbs["IK_saka_" + druga]
    for f in (kadar, fz): scn.frame_set(f); pb.keyframe_insert("location", frame=f)
    lik3_lice.pogled_u(rig, c, kadar=kadar + 2)
    return fz, k1


@sifra("A208")
def A208_popravi_kapu(korijen, kadar, trajanje=1.0, kapa=None):
    """A208 (20. 12., priče 25 i 26): obje šake na obod kape (šešira) uz glavu, kratko je namjesti, ruke dolje.
    kapa (objekt, nije obavezno): ako je nakrivljena, vrati joj zakret na kapa["rot0"] (ili nulu) između dodira i pola trajanja."""
    _mjere(korijen)
    def t(k):
        sk = rig_od(k).matrix_world.to_scale().x; return _sredina_glave(k) + Vector((0, 0, 0.45 * _glava_r(k) * sk))
    k1 = _sake_kod_glave(korijen, kadar, trajanje, t, 1.0, natrag=0, drzi=0.35, kim=-4, ime="popravi_kapu")
    if kapa is not None:
        f0 = kadar + _kadrovi(trajanje * 0.25); f1 = kadar + _kadrovi(trajanje * 0.55)
        kapa.keyframe_insert("rotation_euler", frame=f0); r0 = kapa.rotation_euler.copy()
        kapa.rotation_euler = tuple(kapa.get("rot0", (0.0, 0.0, r0.z))); kapa.keyframe_insert("rotation_euler", frame=f1)
        _kapa_oko_glave(korijen, kapa, f0, f1)                             # 23. 12. (Kresimir): kapa se uvijek okreće oko središta kugle glave
    return k1


@sifra("A209")
def A209_poskakuje(korijen, kadar, puta=3, visina=0.18, skok=0.45, ruke="gore", mlatara=True):
    """A209 (20. 12., priče 27, 29, 30): uzaludni poskoci na mjestu - puta skokova (visina × noga, svaki skok traje
    skok s): čučne, odrazi se, doskoči. ruke="gore": obje šake iznad glave (mlatara: lijevo-desno naizmjence);
    "prazno": ruke uz tijelo. Vrati završni kadar."""
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    Tk = _kadrovi(skok); k1 = kadar + puta * Tk + _kadrovi(0.2)
    _ocisti(rig, KOSTI_TIJELA, kadar, k1 + 1); scn.frame_set(kadar); kljuc(korijen, kadar); _osvjezi()
    P = korijen.matrix_world.translation.copy(); nog = _duljina_noge(korijen) * rig.matrix_world.to_scale().x
    a = korijen["ruka"]; rame = {s: pbs["nadlaktica_" + s].head.copy() for s in "LR"}
    st0 = {s: pbs["IK_stopalo_" + s].head.copy() for s in "LR"}
    for i in range(puta):
        f0 = kadar + i * Tk; fc = f0 + max(1, int(Tk * 0.2)); fg = f0 + int(Tk * 0.55); fd = f0 + Tk
        _korijen_na(korijen, P, f0); _tijelo_poza(korijen, f0, 0, 0)
        _korijen_na(korijen, P, fc); _tijelo_poza(korijen, fc, naprijed=8, dz=-0.12)
        _korijen_na(korijen, P + Vector((0, 0, visina * nog)), fg); _tijelo_poza(korijen, fg, naprijed=-3, dz=0.0)
        _korijen_na(korijen, P, fd); _tijelo_poza(korijen, fd, naprijed=6, dz=-0.08)
        for s in "LR":
            pb = pbs["IK_stopalo_" + s]
            for f in (f0, fc, fd): _kost_na(rig, pb.name, st0[s]); _kljucaj(pb, f, rot=False)
            _kost_na(rig, pb.name, st0[s] + Vector((0, 0.04, 0.02))); _kljucaj(pb, fg, rot=False)
        for s, sx in (("L", 1), ("R", -1)):
            if ruke == "gore":
                m = (0.18 * a if (i + (s == "L")) % 2 else -0.1 * a) if mlatara else 0.0
                for f, dz in ((fc, 0.55), (fg, 0.92), (fd, 0.7)):
                    _saka_na(rig, s, rame[s] + Vector((sx * (0.22 * a + m), -0.12 * a, dz * a)), f)
    _korijen_na(korijen, P, k1); _tijelo_poza(korijen, k1, 0, 0); _sake_mirno(korijen, k1)
    return k1


@sifra("A210")
def A210_rasiri_se(korijen, kadar, trajanje=0.8):
    """A210 (20. 12., priča 28): lik koji sjedi raširi se - ruke na naslon lijevo i desno, trup se zavali, preko
    cijelog kauča. Ostaje tako (sljedeća animacija ga vrati). Vrati završni kadar."""
    _trazi(korijen, tijelo="sjedi", ime="rasiri_se")
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    k1 = kadar + _kadrovi(trajanje); scn.frame_set(kadar); kljuc(korijen, kadar, kosti=("tijelo", "IK_saka_L", "IK_saka_R", "glava")); _osvjezi()
    a = korijen["ruka"]; rame = {s: pbs["nadlaktica_" + s].head.copy() for s in "LR"}
    M0 = pbs["tijelo"].matrix.copy(); pivot = _dno_trupa(korijen)
    _tijelo_mat(rig, _oko_tocke(pivot, _okret(kut_x=-12)) @ M0, k1)
    for s, sx in (("L", 1), ("R", -1)):
        _saka_na(rig, s, rame[s] + Vector((sx * 0.85 * a, 0.25 * a, 0.05 * a)), k1, najvise=1.0)
    return k1


@sifra("A211")
def A211_klikne(korijen, predmet, cilj, kadar, trajanje=0.7, ruka="R"):
    """A211 (20. 12., priča 28): lik ispruži ruku s predmetom (daljinski) prema cilju (svijet) u visini prsa i
    kratko klikne (šaka trzne naprijed), pa ruku spusti pred trbuh. Predmet ide sa šakom (A182b u istom rasponu).
    Vrati (kadar klika, završni kadar)."""
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + int(T * 0.4); fk = f1 + 3; k1 = kadar + T
    kosti = ("IK_saka_" + ruka,); _ocisti(rig, kosti, kadar, k1 + 1)
    scn.frame_set(kadar); _osvjezi(); pbs["IK_saka_" + ruka].keyframe_insert("location", frame=kadar)
    a = korijen["ruka"]; rame = pbs["nadlaktica_" + ruka].head.copy(); inv = rig.matrix_world.inverted()
    sm = (inv @ Vector(cilj)) - rame; sm.z = max(-0.2 * sm.length, min(0.3 * sm.length, sm.z)); sm.normalize()
    p1 = rame + sm * 0.85 * a; p2 = rame + sm * 0.95 * a
    for f, p in ((f1, p1), (fk, p2), (fk + 3, p1), (k1 - 2, p1)): _saka_na(rig, ruka, p, f, najvise=1.0)
    _saka_na(rig, ruka, pbs["IK_saka_" + ruka].bone.head_local + Vector((0, -0.35 * a, 0.15 * a)), k1, najvise=1.0)
    A182b_u_saci(korijen, predmet, kadar, k1, ruka=ruka)
    return fk, k1


@sifra("A212")
def A212_visi_na_rucki(korijen, rucka, k0, k1, ispod=0.08, iza=0.55, skok=0.3):
    """A212 (20. 12., priča 32): lik visi na ručki koja se kreće (rucka: objekt, npr. prazni cilj na ručki kolica):
    na svakom kadru šake na ručki, ramena ispod nje (ispod × noga), tijelo iza (iza × ruka), zabačeno, noge u zraku
    i savijene unatrag. Smjer lika ostaje kakav je na k0. skok (s): lik od svog mjesta na k0 doskoči na ručku. Vrati k1."""
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    scn.frame_set(k0); _osvjezi(); kljuc(korijen, k0)
    sk = rig.matrix_world.to_scale().x; nog = _duljina_noge(korijen) * sk; a_w = korijen["ruka"] * sk
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen)
    rame_z = (rig.matrix_world @ rig.data.bones["nadlaktica_L"].head_local).z - korijen.matrix_world.translation.z
    st0 = {s: rig.data.bones["IK_stopalo_" + s].head_local.copy() for s in "LR"}
    P0 = korijen.matrix_world.translation.copy(); T = max(1, _kadrovi(skok))  # 21. 12.: skok na ručku, ne teleport
    _ocisti(rig, KOSTI_TIJELA, k0, k1 + 1); _ocisti(korijen, None, k0, k1 + 1)
    for f in range(k0 + 1, k1 + 1):
        scn.frame_set(f); h = rucka.matrix_world.translation.copy()
        K = h - n * iza * a_w; K.z = h.z - ispod * nog - rame_z
        if f - k0 < T:
            u = (f - k0) / T; u = u * u * (3 - 2 * u); K = P0.lerp(K, u)
        _korijen_na(korijen, K, f); _osvjezi()
        _tijelo_poza(korijen, f, naprijed=-10 + 4 * math.sin(f * 0.6), dz=0.0)
        for s, sx in (("L", 1), ("R", -1)):
            _saka_svijet(korijen, s, h + l * sx * 0.07, f, najvise=1.0)
            pb = pbs["IK_stopalo_" + s]
            _kost_na(rig, pb.name, st0[s] + Vector((0, (0.25 + 0.06 * math.sin(f * 0.9 + sx)) * nog / sk, 0.12 * nog / sk))); _kljucaj(pb, f, rot=False)
    return k1


@sifra("A213")
def A213_premjesti_rukom(korijen, predmet, cilj, kadar, trajanje=1.6, ruka="R", hvat=0.0, podigni=0.12, bok=(0, 0, 0)):
    """A213 (20. 12., priča 31): lik (stoji ili sjedi) jednom rukom uhvati predmet na stolu za vrh (hvat: visina hvata
    iznad ishodišta predmeta, m), digne ga za podigni, prenese lukom i spusti tako da ishodište dođe u cilj (svijet),
    pusti i vrati ruku. bok (EP43): pomak hvata u stranu (svijet), da šaka drži rub i ne prekrije predmet.
    Trup se nagne koliko treba. Stakleno zvono preko kroasana, čaša, tanjur.
    Vrati (kadar hvata, kadar puštanja, završni kadar)."""
    _mjere(korijen); rig = rig_od(korijen); scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + int(T * 0.3); f2 = f1 + int(T * 0.4); f3 = kadar + T
    _ocisti(rig, KOSTI_TIJELA, kadar, f3 + 1); scn.frame_set(kadar); kljuc(korijen, kadar)
    scn.frame_set(kadar); _osvjezi()
    sjedi = stanje(korijen)[0] == "sjedi"                                 # EP43: tko sjedi ostaje na sjedalu, trup se nagne oko dna
    if sjedi:
        Mt0 = rig.pose.bones["tijelo"].matrix.copy(); dno = _dno_trupa(korijen); mir = _snimak(rig, ("IK_saka_L", "IK_saka_R"))
    def poza(f, kut):
        if sjedi: _tijelo_mat(rig, _oko_tocke(dno, _okret(kut)) @ Mt0, f)
        else: _tijelo_poza(korijen, f, naprijed=kut, dz=-0.05 * kut / 45)
    def nagib(cilj, f):
        if not sjedi: return _nagib_do(korijen, ruka, cilj, f)
        c = rig.matrix_world.inverted() @ Vector(cilj)
        for k in range(0, 46, 3):
            poza(f, k)
            if (rig.pose.bones["nadlaktica_" + ruka].head - c).length <= 0.93 * korijen["ruka"]: break
        return k
    A = predmet.matrix_world.translation.copy(); B = Vector(cilj); H = Vector((0, 0, hvat)) + Vector(bok)
    predmet.keyframe_insert("location", frame=f1)
    kut1 = nagib(A + H, f1); kut2 = nagib(B + H, f2)
    poza(f1, kut1); _saka_svijet(korijen, ruka, A + H, f1, najvise=1.0)
    n = 6
    for i in range(1, n + 1):
        u = i / n; f = round(f1 + u * (f2 - f1)); P = A.lerp(B, u) + Vector((0, 0, podigni * math.sin(math.pi * u)))
        kut = kut1 + (kut2 - kut1) * u
        poza(f, kut); _saka_svijet(korijen, ruka, P + H, f, najvise=1.0)
        predmet.location = predmet.location + (P - predmet.matrix_world.translation) if predmet.parent is None else predmet.location
        predmet.keyframe_insert("location", frame=f)
    if sjedi: poza(f3, 0.0); _postavi(rig, mir, f3)
    else: _tijelo_poza(korijen, f3, 0.0, 0.0); _sake_mirno(korijen, f3)
    druga = "L" if ruka == "R" else "R"; pb = rig.pose.bones["IK_saka_" + druga]
    for f in (kadar, f1, f2): scn.frame_set(f); pb.keyframe_insert("location", frame=f)
    lik3_lice.pogled_u(rig, A, kadar=kadar + 2); lik3_lice.pogled_u(rig, B, kadar=f1 + 2)
    return f1, f2, f3


@sifra("A214")
def A214_izvuci_stolicu(korijen, stolica, stol, kadar, trajanje=0.8, ruka=None, zazor=0.06, dodatno=0.0):
    """A214 (21. 12., EP26): lik stoji uz stolicu koja je pod stolom (iza nje, malo sa strane) i jednom rukom je za
    naslon izvuče od stola (smjer stol -> stolica) toliko da lik koji stoji pred sjedalom (stani_pred) trbuhom bude
    izvan ploče za zazor (+ dodatno) - kao A190, samo stojeći, pa sjedne (A05a) i primakne se (A191). Ruka = bliža
    naslonu (None: sama izabere), trup se nagne koliko treba, pri povlačenju se malo uspravi. Vrati (kadar kad je
    stolica izvučena, završni kadar); korijen['izvukao'] = pomak (m)."""
    _mjere(korijen); rig = rig_od(korijen); scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + int(T * 0.35); f2 = f1 + max(3, int(T * 0.4)); f3 = kadar + T
    _ocisti(rig, KOSTI_TIJELA, kadar, f3 + 1); scn.frame_set(kadar); kljuc(korijen, kadar); _osvjezi()
    x0, x1, y0, y1, vrh = _ploca_stola(stol)
    smjer = _smjer_od_stola(stolica, stol)
    pred, kut = tocka_pred(korijen, stolica, 1)
    sk = rig.matrix_world.to_scale().x
    trbuh = pred + Matrix.Rotation(kut, 3, "Z") @ Vector((0, -abs(korijen["m_sprijeda"]) * sk, 0))
    d = 0.0
    while d < 0.9:
        p = trbuh + smjer * d
        if not (x0 - zazor <= p.x <= x1 + zazor and y0 - zazor <= p.y <= y1 + zazor): break
        d += 0.01
    d += dodatno; korijen["izvukao"] = round(d, 3)
    # hvat: vrh naslona (najdalji rub stolice od stola), na strani bližoj liku
    dg = bpy.context.evaluated_depsgraph_get(); pts = []
    for inst in dg.object_instances:
        if inst.is_instance and inst.parent and inst.parent.original == stolica and inst.object.type == "MESH":
            pts += [inst.matrix_world @ Vector(c) for c in inst.object.bound_box]
    if not pts: pts = [stolica.matrix_world.translation + Vector((0, 0, 0.6))]
    bok = Vector((-smjer.y, smjer.x, 0)); S = stolica.matrix_world.translation
    straga = max((q - S).dot(smjer) for q in pts); vis = max(q.z for q in pts)
    sir = max(abs((q - S).dot(bok)) for q in pts)
    P = korijen.matrix_world.translation
    strana = 1.0 if (P - S).dot(bok) >= 0 else -1.0
    A = S + smjer * (straga - 0.02) + bok * strana * max(0.0, sir - 0.04); A.z = vis - 0.01
    B = A + smjer * d
    if ruka is None: ruka = "L" if (A - P).dot(_lijevo_lika(korijen)) > 0 else "R"
    kut1 = _nagib_do(korijen, ruka, A, f1); kut2 = _nagib_do(korijen, ruka, B, f2)
    _tijelo_poza(korijen, f1, naprijed=kut1, dz=-0.05 * kut1 / 45); _saka_svijet(korijen, ruka, A, f1, najvise=1.0)
    s0 = stolica.location.copy(); stolica.keyframe_insert("location", frame=f1)
    n = 4
    for i in range(1, n + 1):
        u = i / n; e = u * u * (3 - 2 * u); f = round(f1 + u * (f2 - f1)); kk = kut1 + (kut2 - kut1) * e
        stolica.location = s0 + smjer * d * e; stolica.keyframe_insert("location", frame=f)
        _tijelo_poza(korijen, f, naprijed=kk, dz=-0.05 * kk / 45); _saka_svijet(korijen, ruka, A + smjer * d * e, f, najvise=1.0)
    _tijelo_poza(korijen, f3, 0.0, 0.0); _sake_mirno(korijen, f3)
    druga = "L" if ruka == "R" else "R"; pb = rig.pose.bones["IK_saka_" + druga]
    for f in (kadar, f1, f2): scn.frame_set(f); pb.keyframe_insert("location", frame=f)
    lik3_lice.pogled_u(rig, A, kadar=kadar + 2); lik3_lice.pogled_u(rig, B, kadar=f2)
    return f2, f3


@sifra("A215")
def A215_mase_rukama(korijen, kadar, trajanje=2.4, mahova=2, visina=0.85, sirina=0.12, propni=False, udio=0.15):
    """A215 (21. 12., EP25): obje ruke se njišu lijevo-desno (zajedno, mahova puta tamo-amo) na visini visina × ruka
    (0,85 = iznad glave, sretan; 0,35 = pred prsima, nervozno mrdanje). propni=True: istodobno se digne na prste kao da
    gleda u daljinu (vrh prstiju ostaje na plohi, kao A187). Na kraju ruke dolje, spusti se. Vrati završni kadar."""
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    T = _kadrovi(trajanje); Td = min(_kadrovi(0.45), max(2, T // 4)); k1 = kadar + T
    _ocisti(rig, KOSTI_TIJELA, kadar, k1 + 1); scn.frame_set(kadar); kljuc(korijen, kadar); _osvjezi()
    P = korijen.matrix_world.translation.copy(); a = korijen["ruka"]
    rame = {s: pbs["nadlaktica_" + s].head.copy() for s in "LR"}
    _korijen_na(korijen, P, kadar); _tijelo_poza(korijen, kadar, 0, 0); _sake_mirno(korijen, kadar)
    g0, g1 = kadar + Td, k1 - Td
    if propni:
        st, _ = _stopala_sad(korijen, kadar)
        vis = udio * _duljina_noge(korijen) * rig.matrix_world.to_scale().x
        prsti = 0.45 * _duljina_noge(korijen) * rig.matrix_world.to_scale().x
        kut = min(28.0, math.degrees(math.asin(min(1.0, vis / prsti))))
        for f, dz in ((kadar, 0.0), (g0 + Td, vis), (g1, vis), (k1, 0.0)):
            _korijen_na(korijen, P + Vector((0, 0, dz)), f)
            for s in "LR":
                _stopalo_svijet(korijen, s, st[s] + Vector((0, 0, dz)), f)
                pb = pbs["IK_stopalo_" + s]; pb.rotation_mode = "XYZ"
                pb.rotation_euler.x = math.radians(-kut if dz else 0.0); pb.keyframe_insert("rotation_euler", frame=f)
    n = max(1, 2 * mahova)
    for j in range(n + 1):
        f = g0 + (g1 - g0) * j // n
        m = (sirina * a * (1 if j % 2 else -1)) if 0 < j < n else 0.0
        for s, sx in (("L", 1), ("R", -1)):
            _saka_na(rig, s, rame[s] + Vector((sx * 0.22 * a + m, -0.1 * a, visina * a)), f)
        _tijelo_poza(korijen, f, naprijed=-3 if visina > 0.5 else 2, dz=0.0)
    _tijelo_poza(korijen, k1, 0, 0); _sake_mirno(korijen, k1)
    return k1


# ---------- A216-A218 ležanje na kauču (21. 12., EP28) ----------
def _kosti_trupa(rig):
    """kosti tijela + savitljivi trup (trbuh, prsa - recept trup3.py) ako ih lik ima"""
    return KOSTI_TIJELA + tuple(n for n in ("trbuh", "prsa") if n in rig.pose.bones)


def _savij(rig, trbuh=0.0, prsa=0.0, okret=0.0):
    """savitljivi trup (trup3): trbuh i prsa naprijed (+) / natrag (-) u °, okret oko osi trupa u ° (+ = lice ulijevo,
    pola na svaku kost; os Y kosti = uz trup)"""
    for n, a in (("trbuh", trbuh), ("prsa", prsa)):
        if n in rig.pose.bones: rig.pose.bones[n].rotation_mode = "XYZ"; rig.pose.bones[n].rotation_euler = (math.radians(a), math.radians(okret / 2), 0.0)


def _na_tijelu(korijen, p, n, razmak=0.01):
    """21. 12.: točka p (prostor kostura) pomaknuta na površinu trupa (savijenog) uzduž smjera n (prema van) + polumjer
    šake + razmak - šaka leži NA tijelu, ne u njemu. Bez pogotka vrati p."""
    rig = rig_od(korijen); _osvjezi(); dg = bpy.context.evaluated_depsgraph_get(); Mw = rig.matrix_world
    n = Vector(n).normalized(); izvor = Mw @ (Vector(p) + n * 0.5); smjer = (Mw.to_3x3() @ -n).normalized()
    naj = None
    for o in [o for o in rig.children if o.type == "MESH" and (("trbuh" in o.vertex_groups) or (o.parent_type == "BONE" and o.parent_bone == "tijelo"))]:
        Mi = o.matrix_world.inverted()
        ok, loc, nor, _ = o.ray_cast(Mi @ izvor, (Mi.to_3x3() @ smjer).normalized(), distance=1.0, depsgraph=dg)
        if ok:
            w = o.matrix_world @ loc
            if naj is None or (w - izvor).length < (naj - izvor).length: naj = w
    if naj is None: return Vector(p)
    r = korijen["m_saka"] * Mw.to_scale().x + razmak
    return Mw.inverted() @ (naj - smjer * r)


def _lezi_poza(korijen, sjedalo, prema, mjesto=2, glava_do=None, pomak=0.0, nagib=-78.0, ruke="glava", noge_z=None,
               prekrizene=False, oslonac=None, utone=0.025, savij=(22.0, 32.0), ruke_sirina=0.07, ruke_razmak=0.01):
    """postavi ležeću pozu (bez ključeva): korijen na podu ispod kukova, lice lika (smjer -y) prema 'prema' (noge tamo),
    trup zavaljen za nagib (° od uspravnog, -90 = ravno), leđa na sjedalu; glava_do (svijet) = gdje je tjeme.
    Lik sa savitljivim trupom (trup3, 21. 12.): zdjelica gotovo ravno (nagib), trbuh i prsa se savinu naprijed za
    savij (°), pa se gornji dio leđa i glava podignu uz naslonjač (oslonac) - leži na kauču, gleda niz tijelo."""
    _mjere(korijen); rig = rig_od(korijen); b = rig.data.bones; pbs = rig.pose.bones
    W = KT.kt(sjedalo, "Sjedalo_%d" % mjesto); pod_z = sjedalo.matrix_world.translation.z
    rub = KT.kt_svojstvo(sjedalo, "Sjedalo_%d" % mjesto, "rub", 0.29)
    naprijed = W.to_3x3().normalized() @ Vector((0, -1, 0)); naprijed.z = 0; naprijed.normalize()
    sred = W.translation + naprijed * (rub * 0.5)
    d = Vector(prema) - sred; d.z = 0; d.normalize()
    th = b["tijelo"].head_local; sk = rig.matrix_world.to_scale().x if rig.parent is None else korijen.matrix_world.to_scale().x
    savitljiv = savij is not None and "trbuh" in b
    th_ = math.radians(-nagib); ms = korijen["m_straga"]
    Hz = W.translation.z + max(0.9 * ms * math.sin(th_), -0.9 * korijen["m_dno"] * math.cos(th_)) - utone
    if savitljiv and oslonac is not None:                              # vrat iznad unutarnjeg ruba naslonjača
        Ls = (b["tijelo"].tail_local.z - th.z) / 3 * sk; a0 = th_; a1 = a0 - math.radians(savij[0]); a2 = a1 - math.radians(savij[1])
        doseg = Ls * (math.sin(a0) + math.sin(a1) + math.sin(a2))
        E = Vector(oslonac); e = Vector((E.x - sred.x, E.y - sred.y, 0)).dot(d)
        kuk = sred + d * (e + doseg + 0.4 * ms * math.cos(a2))
    elif oslonac is not None:                                          # 21. 12.: leđa naslonjena na rub naslonjača (oslonac)
        E = Vector(oslonac); e = Vector((E.x - sred.x, E.y - sred.y, 0)).dot(d)
        u = (E.z - Hz + ms * math.sin(th_)) / max(0.15, math.cos(th_))
        kuk = sred + d * (e + ms * math.cos(th_) + u * math.sin(th_))
    elif glava_do is not None:                                         # kukovi tako da tjeme dođe u glava_do
        duz = (b["glava"].tail_local.z - th.z) * math.cos(math.radians(90 + nagib)) * sk
        g = Vector(glava_do); g.z = 0; s0 = sred.copy(); s0.z = 0
        kuk = g + d * duz
        kuk = kuk + naprijed * (s0 - kuk).dot(naprijed)               # na sredini dubine sjedala
    else:
        kuk = sred + d * pomak
    korijen.matrix_world = Matrix.Translation(Vector((kuk.x, kuk.y, pod_z))) @ Matrix.Rotation(math.atan2(d.x, -d.y), 4, "Z")
    _osvjezi()
    Rt = Matrix.Rotation(math.radians(nagib), 3, "X")
    _kost_na(rig, "tijelo", Vector((th.x, 0.0, (Hz - pod_z) / sk)), Rt)
    _savij(rig, *(savij if savitljiv else (0.0, 0.0)))
    _osvjezi()
    for s in ("L", "R"):
        kuk_s = pbs["natkoljenica_" + s].head.copy()
        Ln = b["natkoljenica_" + s].length + b["potkoljenica_" + s].length
        z = (noge_z - pod_z) / sk if noge_z is not None else kuk_s.z + 0.02
        st = Vector((kuk_s.x * 1.15, kuk_s.y - 0.99 * Ln, z))
        if prekrizene and s == "R": st = Vector((-kuk_s.x * 0.3, st.y + 0.02, z + 0.045))   # gležanj preko gležnja
        _kost_na(rig, "IK_stopalo_" + s, st, Matrix.Rotation(math.radians(-70), 3, "X"))
    _osvjezi()
    T = pbs["tijelo"].head.copy(); G = pbs["glava"].head.copy()
    iza = lambda sx: G + Rt @ Vector((sx * 0.11, 0.12, 0.12))
    if savitljiv:              # trbuh: ispred kosti trbuh (lokalna os Z kosti = naprijed)
        trbuh = lambda sx: pbs["trbuh"].matrix @ Vector((sx * ruke_sirina, 0.06, -korijen["m_sprijeda"] + 0.03))
    else:
        trbuh = lambda sx: T + Rt @ Vector((sx * 0.06, korijen["m_sprijeda"] - 0.03, 0.2))
    cilj = {"glava": (iza(1), iza(-1)), "trbuh": (trbuh(1), trbuh(-1)), "jedna": (iza(1), trbuh(-0.5))}[ruke]
    ntr = (pbs["trbuh"].matrix.to_3x3() @ Vector((0, 0, 1))) if savitljiv else (Rt @ Vector((0, -1, 0)))
    na_trbuhu = {"glava": (), "trbuh": (0, 1), "jedna": (1,)}[ruke]
    for i, (s, p) in enumerate(zip("LR", cilj)):                       # šaka na trbuhu: na površini, ne u tijelu
        _saka_na(rig, s, _na_tijelu(korijen, p, ntr, ruke_razmak) if i in na_trbuhu else p, None, najvise=0.97)
    _osvjezi()
    _postavi_stanje(korijen, tijelo="lezi")
    korijen["sjedalo"] = "%s:%d" % (sjedalo.name, mjesto)


@sifra("A216")
def A216_lezi(korijen, sjedalo, prema, kadar=None, mjesto=2, glava_do=None, pomak=0.0, nagib=-78.0, ruke="glava",
              noge_z=None, prekrizene=False, oslonac=None, savij=(22.0, 32.0), ruke_sirina=0.07, ruke_razmak=0.01):
    """A216 (21. 12., EP28): lik leži na kauču na leđima, uzduž sjedala - noge prema točki 'prema' (svijet).
    Lik sa savitljivim trupom (trup3: kosti trbuh, prsa): zdjelica gotovo ravno na jastuku (nagib npr. -86°), trbuh i
    prsa savijeni naprijed za savij (°), gornja leđa i glava uz naslonjač - vrat iznad oslonca (unutarnji gornji rub
    naslonjača), gleda niz tijelo (TV iza nogu). Krut lik: trup ravan pod nagibom, tjeme u glava_do ili leđa na
    osloncu. noge_z = visina gležnjeva (npr. na jastucima sjedala), prekrizene = desni gležanj preko lijevog.
    ruke: "glava" (obje iza glave), "trbuh" (obje na trbuhu), "jedna" (lijeva iza glave, desna na trbuhu).
    ruke_sirina / ruke_razmak (21. 12.): šake na trbuhu toliko u stranu od sredine / od površine (deblji lik: šire,
    da nadlaktice ne prolaze kroz trup - srednji 0,15 / 0,03, mali 0,07 / 0,01). Stanje tijela "lezi". Vrati kadar."""
    _trazi(korijen, tijelo=("stoji", "sjedi", "lezi"), ime="lezi")
    _lezi_poza(korijen, sjedalo, prema, mjesto, glava_do, pomak, nagib, ruke, noge_z, prekrizene, oslonac, savij=savij,
               ruke_sirina=ruke_sirina, ruke_razmak=ruke_razmak)
    if kadar is not None: kljuc(korijen, kadar, kosti=_kosti_trupa(rig_od(korijen)))
    return kadar


@sifra("A217")
def A217_ustane_iz_lezanja(korijen, kadar, trajanje=1.6, mjesto=None):
    """A217 (21. 12., EP28): iz ležanja (A216) se lik podigne (zdjelica gore, savijeni trup se ispravlja) i sjedne
    licem od naslona (noge preko ruba na pod), pa ustane (A05b) i stane pred kauč (korijen pod noge). Vrati završni kadar."""
    _trazi(korijen, tijelo="lezi", ime="ustane_iz_lezanja")
    rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene; KT_ = _kosti_trupa(rig)
    ime, mj = korijen["sjedalo"].rsplit(":", 1); sjedalo = bpy.data.objects[ime]; mjesto = mjesto or int(mj)
    T = _kadrovi(trajanje); f0 = kadar; fm = f0 + int(T * 0.2); f1 = f0 + int(T * 0.45)
    scn.frame_set(f0); _osvjezi(); kljuc(korijen, f0, kosti=KT_); e0 = korijen.rotation_euler.copy()
    # polusjed: zdjelica do -40°, trup se pola ispravi, koljena se savinu (stopala bliže), ruke se odupru o sjedalo
    pb = pbs["tijelo"]; M = pb.matrix.copy()
    _kost_na(rig, "tijelo", M.translation, Matrix.Rotation(math.radians(-40), 3, "X"))
    _savij(rig, 8.0, 10.0); _osvjezi()
    for s in "LR":
        st = pbs["IK_stopalo_" + s].matrix.copy(); kuk = pbs["natkoljenica_" + s].head
        st.translation = Vector((st.translation.x, kuk.y + (st.translation.y - kuk.y) * 0.6, st.translation.z + 0.06)); pbs["IK_stopalo_" + s].matrix = st
        _saka_na(rig, s, pbs["tijelo"].head + Vector(((1 if s == "L" else -1) * 0.2, 0.08, 0.02)), None)
    _osvjezi(); kljuc(korijen, fm, kosti=KT_)
    # sjedne (A04) licem od naslona, trup ravan
    _postavi_stanje(korijen, tijelo="sjedi")
    _savij(rig, 0.0, 0.0)
    A04_sjedni(korijen, sjedalo, mjesto, noge="auto")
    e = korijen.rotation_euler.copy(); e.make_compatible(e0); korijen.rotation_euler = e; _osvjezi()
    for s in "LR":
        pb = pbs["IK_saka_" + s]; _kost_na(rig, pb.name, pb.bone.head_local)
    kljuc(korijen, f1, kosti=KT_)
    k = A05b_ustaje(korijen, f1 + 2, trajanje=max(0.5, trajanje * 0.5))
    return korijen_pod_noge(korijen, k + 1)


@sifra("A218")
def A218_skoci_i_legne(korijen, sjedalo, prema, kadar, trajanje=1.0, mjesto=2, glava_do=None, nagib=-78.0, ruke="jedna",
                       noge_z=None, visina=0.3, oslonac=None, savij=(22.0, 32.0), ruke_sirina=0.07, ruke_razmak=0.01):
    """A218 (21. 12., EP28): lik stoji pred kaučem, čučne, odrazi se, u zraku se okreće uzduž kauča i zavaljuje
    (koljena gore, ruke mlataraju, savitljivi trup se savije), pa doskoči u ležanje (A216) i malo propadne u jastuke.
    Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", ime="skoci_i_legne")
    _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; b = rig.data.bones; scn = bpy.context.scene; KT_ = _kosti_trupa(rig)
    T = _kadrovi(trajanje); f0 = kadar; fc = f0 + int(T * 0.25); fo = f0 + int(T * 0.4); fa = f0 + int(T * 0.65); f1 = f0 + T
    _ocisti(rig, KT_, f0 + 1, f1 + 12)
    scn.frame_set(f0); _osvjezi(); kljuc(korijen, f0, kosti=KT_)
    M0 = korijen.matrix_world.copy(); e0 = korijen.rotation_euler.copy(); l0 = korijen.location.copy()
    _tijelo_poza(korijen, fc, naprijed=14, dz=-0.2)                     # čučne
    for s, sx in (("L", 1), ("R", -1)): _saka_na(rig, s, b["IK_saka_" + s].head_local + Vector((0, 0.12, 0.0)), fc)
    korijen.keyframe_insert("location", frame=fc); korijen.keyframe_insert("rotation_euler", frame=fc)
    _tijelo_poza(korijen, fo, naprijed=4, dz=0.04)                      # odraz
    for s in "LR": _saka_na(rig, s, b["IK_saka_" + s].head_local + Vector((0, -0.15, 0.25)), fo)
    korijen.keyframe_insert("location", frame=fo); korijen.keyframe_insert("rotation_euler", frame=fo)
    # doskok u ležanje
    _postavi_stanje(korijen, tijelo="stoji")
    _lezi_poza(korijen, sjedalo, prema, mjesto, glava_do, 0.0, nagib, ruke, noge_z, oslonac=oslonac, savij=savij,
               ruke_sirina=ruke_sirina, ruke_razmak=ruke_razmak)
    e1 = korijen.rotation_euler.copy(); e1.make_compatible(e0); korijen.rotation_euler = e1; _osvjezi()
    l1 = korijen.location.copy(); kljuc(korijen, f1, kosti=KT_)
    # vrh skoka: korijen gore, pola okreta, trup zavaljen -35° (savitljivi malo savijen), koljena gore, ruke u zraku
    korijen.location = l0.lerp(l1, 0.6) + Vector((0, 0, visina))
    korijen.rotation_euler = (e0.x, e0.y, e0.z + (e1.z - e0.z) * 0.6); _osvjezi()
    th = b["tijelo"].head_local
    _kost_na(rig, "tijelo", Vector((th.x, 0, th.z)), Matrix.Rotation(math.radians(-35), 3, "X"))
    _savij(rig, *((savij[0] * 0.5, savij[1] * 0.5) if savij else (0.0, 0.0))); _osvjezi()
    for s, sx in (("L", 1), ("R", -1)):
        _kost_na(rig, "IK_stopalo_" + s, b["IK_stopalo_" + s].head_local + Vector((0, -0.12, 0.2)), Matrix.Rotation(math.radians(-40), 3, "X"))
        _saka_na(rig, s, pbs["nadlaktica_" + s].head + Vector((sx * 0.2, -0.05, 0.22)), None)
    _osvjezi(); kljuc(korijen, fa, kosti=KT_)
    # propadne u jastuke i vrati se
    scn.frame_set(f1); _osvjezi()
    pb = pbs["tijelo"]; m = pb.matrix.copy(); m2 = m.copy(); m2.translation.z -= 0.04
    pb.matrix = m2; _osvjezi(); _kljucaj(pb, f1 + 4)
    pb.matrix = m; _osvjezi(); _kljucaj(pb, f1 + 10)
    _postavi_stanje(korijen, tijelo="lezi")
    return f1 + 10


@sifra("A219")
def A219_odmahne_glavom(korijen, kadar, trajanje=1.0, puta=3, kut=20.0):
    """A219 (21. 12., EP28): "ne" - glava se puta-put okrene lijevo-desno (kut ° najviše, val se pojača i smiri) preko
    pogleda koji je već upisan (zove se NAKON pogleda i zaglađivanja glave, jer bi ga ono izgladilo). Vrati završni kadar."""
    rig = rig_od(korijen); pb = rig.pose.bones["glava"]; scn = bpy.context.scene
    T = _kadrovi(trajanje); f1 = kadar + T; baza = {}
    for f in range(kadar, f1 + 1):
        scn.frame_set(f); baza[f] = pb.rotation_euler.copy()
    for f in range(kadar, f1 + 1):
        u = (f - kadar) / T; e = baza[f].copy()
        e.y += math.radians(kut) * math.sin(math.pi * u) * math.sin(2 * math.pi * puta * u)
        pb.rotation_euler = e; pb.keyframe_insert("rotation_euler", frame=f)
    return f1


@sifra("A220")
def A220_proklizi(korijen, kadar, duljina=0.9, trajanje=None):
    """A220 (22. 12., EP26): lik se usred trka (A173) ne uspije zaustaviti - od kadra dalje briše trk i kliže naprijed za
    duljina (m) usporavajući od trenutne brzine: noge raskoračene, trup zabačen, ruke mlate zrakom; na kraju ga zanese
    naprijed i uspravi se. trajanje None = iz brzine trka (bez skoka brzine). Vrati (kraj klizanja, završni kadar)."""
    _mjere(korijen); rig = rig_od(korijen); b = rig.data.bones; scn = bpy.context.scene
    scn.frame_set(kadar - 2); _osvjezi(); P0 = korijen.matrix_world.translation.copy()
    scn.frame_set(kadar); kljuc(korijen, kadar); _osvjezi(); P = korijen.matrix_world.translation.copy()
    n = _naprijed_lika(korijen); v = max(0.02, (P - P0).length / 2)                   # m po sličici
    T = _kadrovi(trajanje) if trajanje else max(8, min(_kadrovi(1.2), round(3 * duljina / v)))
    k1 = kadar + T; k2 = k1 + _kadrovi(0.35)
    _ocisti(rig, KOSTI_TIJELA, kadar, 10 ** 6); _ocisti(korijen, None, kadar, 10 ** 6)
    for f in range(kadar + 1, k1 + 1):
        u = (f - kadar) / T; _korijen_na(korijen, P + n * duljina * (1 - (1 - u) ** 3), f)
    _korijen_na(korijen, P + n * duljina, k2)
    a = korijen["ruka"]; nog = _duljina_noge(korijen); fs = kadar + 3
    for f, kut, dz in ((fs, -16, -0.1), (kadar + int(T * 0.6), -20, -0.12), (k1, 12, -0.05), (k2, 0, 0)): _tijelo_poza(korijen, f, naprijed=kut, dz=dz)
    for s, dy in (("L", -0.32), ("R", 0.16)):                                        # lik gleda -y: L naprijed, R natrag; kližu s korijenom
        ime = "IK_stopalo_" + s; h = b[ime].head_local
        for f, u in ((fs, 1.0), (k1, 1.0), (k2, 0.0)): _kost_na(rig, ime, h + Vector((0, dy * nog * u, 0))); _kljucaj(rig.pose.bones[ime], f)
    for i, f in enumerate(range(fs, k1 + 1, 4)):                                     # mlaćenje rukama: jedna gore, druga dolje
        for s, sx in (("L", 1), ("R", -1)):
            gore = (i + (s == "L")) % 2 == 0
            _saka_na(rig, s, b["nadlaktica_" + s].head_local + Vector((sx * 0.62 * a, -0.15 * a, (0.6 if gore else -0.05) * a)), f)
    _sake_mirno(korijen, k2)
    return k1, k2


def _savij_trup(korijen, f, trbuh, prsa):
    """savitljivi trup (trup3): nagib trbuha i prsa naprijed (°, minus = zabačeno) na kadru f"""
    pbs = rig_od(korijen).pose.bones
    for ime, kut in (("trbuh", trbuh), ("prsa", prsa)):
        if ime not in pbs: continue
        pb = pbs[ime]; pb.rotation_mode = "XYZ"; pb.rotation_euler = (math.radians(kut), 0, 0)
        pb.keyframe_insert("rotation_euler", frame=f)
    _osvjezi()


@sifra("A221")
def A221_razbudi_se(korijen, kadar, trajanje=0.9, natrag=11.0, ruke=0.38):
    """A221 (22. 12., EP46): lik koji SJEDI naglo se "električno" ispravi - pogrbljen trup (trbuh i prsa, trup3) trzne
    natrag za natrag °, prazne ruke skoče u stranu (ruke = udio ruke) i zadrhte, glava se digne, uši mrdnu, pa se smiri
    uspravan. Kukovi ostaju na sjedalu (A206 je za lika koji stoji). S mobitelom u rukama (EP41): mobitel ostaje u desnoj
    šaci i ide s njom, na kraju se vrati među obje. Vrati završni kadar."""
    mob = stanje(korijen)[1] == "mobitel"
    _trazi(korijen, L="mobitel" if mob else "prazno", R="mobitel" if mob else "prazno", ime="razbudi_se")
    R = _Reakcija(korijen, kadar, trajanje, 1.0, "razbudi_se", mobitel=mob)
    rig = R.rig; a = R.a; pbs = rig.pose.bones
    _ocisti(rig, ("trbuh", "prsa"), kadar, 10 ** 6)
    for ime in ("trbuh", "prsa"):
        if ime in pbs: pbs[ime].keyframe_insert("rotation_euler", frame=kadar)
    for t, u in ((0.2, -1.0), (0.45, 0.15), (0.62, -0.35), (1.0, 0.0)): _savij_trup(korijen, R.f(t), natrag * u, natrag * u)
    bpy.context.scene.frame_set(R.f(0.2)); _osvjezi(); rame = {s: pbs["nadlaktica_" + s].head.copy() for s in ("L", "R")}
    for i, t in enumerate((0.2, 0.3, 0.4, 0.5, 0.6)):
        for s, sx in (("L", 1), ("R", -1)):
            p = rame[s] + Vector((sx * ruke * a, -0.32 * a, (-0.22 + (0.05 if i % 2 else -0.05)) * a)); R.saka(s, p, t)
            if mob and s == "R": R.mobitel(t, p - R.s0["R"])
    R.glava(0.2, kim=-10)
    for i, t in enumerate((0.3, 0.4, 0.5, 0.6)): R.glava(t, kim=-6, okret=5 if i % 2 else -5)
    lik3_lice.mrdni_usima(rig, R.f(0.1), trajanje=max(8, int(0.8 * (R.k1 - R.k0))))
    return R.zavrsi()


@sifra("A222")
def A222_odlozi_u_krilo(korijen, kadar, trajanje=0.7):
    """A222 (22. 12., EP42): lik koji SJEDI objema rukama spusti uređaj (mobitel ili tablet) u krilo - legne na bedra ekranom
    gore i ondje miruje do kraja; šake se maknu pokraj njega, ruke su prazne (za A14, A203-A205). Vrati završni kadar."""
    _trazi(korijen, tijelo="sjedi", L="mobitel", R="mobitel", ime="odlozi_u_krilo")
    _mjere(korijen); R = _Reakcija(korijen, kadar, trajanje, 1.0, "odlozi_u_krilo"); rig, mob, pbs = R.rig, R.mob, R.pbs
    M0 = mob.matrix_basis.copy(); sk = mob.scale.x; r = korijen["m_saka"]; inv = rig.matrix_world.inverted(); _ocisti(mob, None, kadar, 10 ** 6)
    P = [inv @ o.matrix_world @ v.co for o in bpy.data.objects if o.type == "MESH" and o.parent == rig and o.parent_type == "BONE"
         and o.parent_bone in ("natkoljenica_L", "natkoljenica_R") for v in o.data.vertices]
    b = [pbs["natkoljenica_" + s] for s in "LR"]; sir, vis = (d * sk for d in _dim(_ur(korijen)))
    trbuh = pbs["tijelo"].head.y + korijen["m_sprijeda"]                    # rub trupa sprijeda (-y)
    c = Vector(((b[0].head.x + b[1].head.x) / 2, min(trbuh - vis / 2 - 0.01, (b[0].head.y + b[0].tail.y) / 2), 0))
    kod = [p.z for p in P if abs(p.y - c.y) < 0.5 * vis] or [p.z for p in P]; c.z = max(kod) + 0.006
    M = Matrix.Translation(c) @ Matrix(((-1, 0, 0), (0, -1, 0), (0, 0, 1))).to_4x4() @ Matrix.Scale(sk, 4)
    q0, q1 = M0.to_quaternion(), M.to_quaternion()
    for t, w in ((0.0, 0.0), (0.25, 0.4), (0.5, 0.85), (0.65, 1.0), (1.0, 1.0)):
        _kljuc_mobitel(mob, Matrix.Translation(M0.translation.lerp(M.translation, w)) @ q0.slerp(q1, w).to_matrix().to_4x4() @ Matrix.Scale(sk, 4), sk, R.f(t))
    for s, sx in (("L", 1), ("R", -1)):
        uz = c + Vector((sx * (sir / 2 + 0.55 * r), 0, r * 0.4)); siroko = sir / 2 > 0.9 * abs(R.rame[s].x)          # tablet: šake ostanu uz njegov rub
        kraj = uz if siroko else c + Vector((sx * max(sir / 2 + 1.3 * r, 0.9 * abs(R.rame[s].x)), 0.02, r * 0.9))
        for t, w in ((0.25, 0.4), (0.5, 0.85), (0.65, 1.0)): _saka_na(rig, s, R.s0[s].lerp(uz, w), R.f(t))
        _saka_na(rig, s, kraj, R.f(1.0)); _saka_na(rig, s, kraj, R.f(1.0) + 1)
    _postavi_stanje(korijen, L="prazno", R="prazno")
    return R.zavrsi()


def _kapa_oko_glave(korijen, kapa, f0, f1):
    """22. 12. (EP47, Kresimir): nakrivljena kapa klizi po glavi, tj. okreće se oko SREDIŠTA KUGLE glave, a ne oko svojeg ishodišta na
    tjemenu (tada se rub digne i glava proviri ispod kape). Zakret je već upisan ključevima; ovdje se na svakoj sličici f0-f1 upiše i
    položaj koji mu pripada. Ravan položaj pamte kapa["rot0"] i kapa["loc0"]."""
    from mathutils import Euler
    scn = bpy.context.scene; gl = next(o for o in rig_od(korijen).children if o.type == "MESH" and o.name.endswith("_head"))
    if "loc0" not in kapa: kapa["loc0"] = tuple(kapa.location)
    scn.frame_set(f0); _osvjezi(); b = [Vector(v) for v in gl.bound_box]; c = (kapa.parent.matrix_world @ kapa.matrix_parent_inverse).inverted() @ gl.matrix_world @ (sum(b, Vector()) / 8)
    R0 = Euler(kapa.get("rot0", (0, 0, 0))).to_matrix().inverted(); r = Vector(kapa["loc0"]) - c
    for f in range(f0, f1 + 1):
        scn.frame_set(f); kapa.location = c + kapa.rotation_euler.to_matrix() @ R0 @ r; kapa.keyframe_insert("location", frame=f)


@sifra("A223")
def A223_zanjise_se_i_uhvati_stup(korijen, stup, hvat, kadar, trajanje=1.8, smjer=(1, 0), ruka="R", kut=15.0, korak=0.25, kapa=None, nakrivi=16.0):
    """A223 (22. 12., EP47): lik STOJI pokraj stupa i drži mobitel objema rukama, a vozilo naglo zakoči: tijelo se zaljulja u smjer
    (svijet) za kut ° oko stopala, stopalo iskorači, ruka 'ruka' maše po zraku i jednom promaši stup, pa ga uhvati i povuče lika natrag.
    Mobitel ostaje u drugoj ruci i ide s njom. hvat = točka na stupu (prostor armature), npr. položaj šake nakon A16_drzi_stup.
    kapa: objekt kape koji se pri trzaju nakrivi (kapa["rot0"] pamti ravan položaj). Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", L="mobitel", R="mobitel", ime="zanjise_se_i_uhvati_stup"); _mjere(korijen)
    rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene; mob = _mob_obj(korijen)
    scn.frame_set(kadar); _osvjezi()
    druga = "R" if ruka == "L" else "L"; a = korijen["ruka"]; noga = _duljina_noge(korijen); inv = rig.matrix_world.inverted()
    kosti = KOSTI_TIJELA + ("glava",); poc = _snimak(rig, kosti); Mt0 = pbs["tijelo"].matrix.copy()
    s0 = {x: pbs["IK_saka_" + x].head.copy() for x in "LR"}; st0 = {x: pbs["IK_stopalo_" + x].matrix.copy() for x in "LR"}; M0 = mob.matrix_basis.copy(); sk = mob.scale.x
    dv = inv.to_3x3() @ Vector((smjer[0], smjer[1], 0)); dv.z = 0; dv.normalize(); hvat = Vector(hvat)
    pivot = (st0["L"].translation + st0["R"].translation) / 2; isk = max("LR", key=lambda x: st0[x].translation.dot(dv)); ost = "R" if isk == "L" else "L"
    k1 = kadar + _kadrovi(trajanje); f = lambda t: round(kadar + t * (k1 - kadar)); kv = dv * korak * noga
    _ocisti(rig, kosti, kadar, 10 ** 6); _ocisti(mob, None, kadar, 10 ** 6); _postavi(rig, poc, kadar); _kljuc_mobitel(mob, M0, sk, kadar)
    van = lambda x: Vector((1 if x == "L" else -1, 0, 0))
    #  t, nagib (udio kuta), pomak trupa prema iskoraku, ruka koja traži stup, ruka s mobitelom (udjeli ruke od ramena: van, naprijed, gore)
    plan = ((0.10, -0.22, 0.0, None, None), (0.26, 1.0, 0.35, (0.62, 0.30, 0.55), (0.80, 0.30, 0.25)), (0.38, 0.72, 0.5, "promasi", (0.72, 0.42, 0.55)),
            (0.49, 1.05, 0.5, (0.70, 0.35, 0.20), (0.85, 0.25, 0.10)), (0.62, 0.40, 0.45, hvat, (0.60, 0.45, 0.05)), (0.78, -0.18, 0.35, hvat, None), (1.0, 0.0, 0.35, hvat, None))
    for t, u, p, cilj, dm in plan:
        T = _oko_tocke(pivot, _okret(-dv.y * kut * u, dv.x * kut * u), kv * p); _tijelo_mat(rig, T @ Mt0, f(t))
        rame = {x: pbs["nadlaktica_" + x].head.copy() for x in "LR"}
        if cilj is None: c = s0[ruka].lerp(hvat, 0.25)
        elif cilj == "promasi": c = hvat + (rame[ruka] - hvat).normalized() * 0.22 * a - Vector((0, 0, 0.18 * a))
        elif isinstance(cilj, tuple): c = rame[ruka] + van(ruka) * cilj[0] * a + Vector((0, -cilj[1] * a, cilj[2] * a))
        else: c = cilj
        _saka_na(rig, ruka, c, f(t))
        m = T @ s0[druga] if dm is None else rame[druga] + van(druga) * dm[0] * a + Vector((0, -dm[1] * a, dm[2] * a))
        _saka_na(rig, druga, m, f(t))
        g = pbs["glava"]; r0 = poc["glava"][1]; g.rotation_euler = (r0.x - math.radians(10 * max(0, u)), r0.y, r0.z - math.radians(0.5 * kut * u)); g.keyframe_insert("rotation_euler", frame=f(t))
    pb = pbs["IK_stopalo_" + isk]; pb.rotation_mode = "XYZ"
    for t, u, gore in ((0.12, 0.0, 0.0), (0.22, 0.6, 0.09), (0.32, 1.0, 0.0), (1.0, 1.0, 0.0)):
        pb.matrix = Matrix.Translation(kv * u + Vector((0, 0, gore * noga))) @ st0[isk]; _osvjezi(); _kljucaj(pb, f(t))
    pbs["IK_stopalo_" + ost].matrix = st0[ost]; _osvjezi(); _kljucaj(pbs["IK_stopalo_" + ost], f(1.0))
    if kapa is not None:
        r = kapa.rotation_euler.copy(); kapa["rot0"] = tuple(r); kapa.keyframe_insert("rotation_euler", frame=f(0.10))
        for t, u in ((0.26, 1.25), (0.38, 0.8), (0.49, 1.15), (0.62, 1.0)):
            kapa.rotation_euler = (r.x, r.y + math.radians(nakrivi * u), r.z); kapa.keyframe_insert("rotation_euler", frame=f(t))
        _kapa_oko_glave(korijen, kapa, f(0.10), f(0.62))
    for k in range(kadar, k1 + 1):                                        # mobitel prati šaku na svakoj sličici
        scn.frame_set(k); _osvjezi(); _kljuc_mobitel(mob, Matrix.Translation(pbs["IK_saka_" + druga].head - s0[druga]) @ M0, sk, k)
    _postavi_stanje(korijen, **{ruka: "rukohvat"}); korijen["stup"] = stup.name; scn.frame_set(kadar)
    return k1


def _mahni_s_mobitelom(korijen, kadar, trajanje, ruka, tocke, glava=()):
    """pomoćno (EP47): mobitel drži samo 'ruka', druga ostaje gdje jest (npr. na stupu); tocke = [(t, pomak šake u prostoru armature)]"""
    st = stanje(korijen); _postavi_stanje(korijen, L="mobitel", R="mobitel")
    R = _Reakcija(korijen, kadar, trajanje, 1.0, "mahni_s_mobitelom"); _postavi_stanje(korijen, L=st[1], R=st[2])
    for t, p in tocke: R.saka(ruka, R.s0[ruka] + p, t); R.mobitel(t, p)
    for t, kim, nag in glava: R.glava(t, kim=kim, nagni=nag)
    return R


@sifra("A224")
def A224_popravi_kapu_jednom(korijen, kadar, kapa, trajanje=1.4, ruka="L"):
    """A224 (22. 12., EP47): lik jednom rukom (u njoj smije ostati mobitel) gurne nakrivljenu kapu na mjesto; druga ruka ostaje na
    stupu. Kapa se vrati na kapa["rot0"] dok je šaka uz obod. Vrati završni kadar."""
    _mjere(korijen); scn = bpy.context.scene; scn.frame_set(kadar); _osvjezi(); rig = rig_od(korijen); sx = 1 if ruka == "L" else -1
    g = _glava_r(korijen); c = rig.matrix_world.inverted() @ _sredina_glave(korijen); s0 = rig.pose.bones["IK_saka_" + ruka].head.copy()
    cilj = c + Vector((sx * 1.12 * g, -0.15 * g, 0.42 * g)) - s0; dalje = c + Vector((sx * 1.35 * g, -0.25 * g, 0.20 * g)) - s0
    R = _mahni_s_mobitelom(korijen, kadar, trajanje, ruka, ((0.28, dalje), (0.42, cilj), (0.60, cilj + Vector((-sx * 0.10 * g, 0, 0.10 * g))), (0.74, dalje)), ((0.42, -3, 0), (0.60, -3, 4 * sx), (0.8, 0, 0)))
    kapa.keyframe_insert("rotation_euler", frame=R.f(0.42)); kapa.rotation_euler = tuple(kapa.get("rot0", (0, 0, 0))); kapa.keyframe_insert("rotation_euler", frame=R.f(0.60))
    _kapa_oko_glave(korijen, kapa, R.f(0.42), R.f(0.60))
    return R.zavrsi()


@sifra("A44")
def A44_cucni(korijen, kadar, dubina=0.5, trajanje=0.45, do=None, ustaje=0.6, nagib=16.0, leda=10.0, ruke="koljena", drhti=0.0):
    """A44 (23. 12., EP51 i EP59): lik koji stoji čučne na mjestu - stopala ostaju gdje jesu, tijelo se spusti za dubina × noga (0,65 = najniže),
    trup se nagne naprijed (nagib °) i zaobli (leda °, samo uz trup3). ruke: "koljena" (na natkoljenice), "glava" (na sljepoočnice, ispod
    oboda šešira - prvo šake, onda čučanj) ili "prazno" (uz tijelo). drhti: 0-1, sitno drhtanje dok je dolje. do = kadar do kojeg ostaje dolje
    (None = ostane do sljedeće animacije); zatim ustane za ustaje s. Vrati završni kadar."""
    _trazi(korijen, tijelo="stoji", ime="cucni"); _mjere(korijen); rig = rig_od(korijen); pbs = rig.pose.bones; scn = bpy.context.scene
    sk = rig.matrix_world.to_scale().x; T = _kadrovi(trajanje); f0 = kadar + (8 if ruke == "glava" else 0); fp = f0 + max(2, int(T * 0.25)); f1 = f0 + T
    kraj = (do if do is not None else f1) + 1; st, _v = _stopala_sad(korijen, kadar)
    _ocisti(rig, KOSTI_TIJELA + ("trbuh", "prsa"), kadar, kraj + _kadrovi(ustaje) + 1); scn.frame_set(kadar); kljuc(korijen, kadar)
    n, l = _naprijed_lika(korijen), _lijevo_lika(korijen); g = _glava_r(korijen) * sk; nog = _duljina_noge(korijen) * sk
    def poza(f, u, sake=True):
        """u = udio čučnja (0 stoji, 1 dolje)"""
        scn.frame_set(f); _tijelo_poza(korijen, f, naprijed=nagib * u, dz=-dubina * u); _savij_trup(korijen, f, leda * u, leda * u)
        for s in "LR": _stopalo_svijet(korijen, s, st[s], f)
        if not sake: return
        scn.frame_set(f); _osvjezi()
        for s, sx in (("L", 1), ("R", -1)):
            if ruke == "glava": p = _oci_svijet(korijen) - n * 0.25 * g + Vector((0, 0, 0.1 * g)) + l * sx * 1.05 * g
            elif ruke == "koljena": p = st[s] + n * 0.45 * nog + l * sx * 0.05 * nog + Vector((0, 0, (0.95 - 0.55 * dubina * u) * nog))
            else: continue
            _saka_svijet(korijen, s, p, f, najvise=0.95)
    if ruke == "glava": poza(f0, 0.0)
    poza(fp, 0.12); poza(f0 + int(T * 0.7), 1.06); poza(f1, 1.0)
    if do is not None:
        if drhti:
            for i, f in enumerate(range(f1 + 3, do - 2, 3)): poza(f, 1.0 + (0.022 if i % 2 else -0.022) * drhti)
        poza(do, 1.0); k1 = do + _kadrovi(ustaje)
        poza(do + int((k1 - do) * 0.55), 0.45, sake=False)
        _tijelo_poza(korijen, k1, 0.0, 0.0); _savij_trup(korijen, k1, 0.0, 0.0); _sake_mirno(korijen, k1)
        for s in "LR": _stopalo_svijet(korijen, s, st[s], k1)
        f1 = k1
    scn.frame_set(kadar)
    return f1

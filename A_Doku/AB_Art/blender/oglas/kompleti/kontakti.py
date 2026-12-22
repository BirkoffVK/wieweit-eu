# Točke kontakta (KT) na rekvizitima - KATALOG_ANIMACIJA.md, odjeljak 2.
# Točka = EMPTY u kolekciji rekvizita, ime "<kolekcija>_KT_<točka>", svojstvo o["kt"] = "<točka>".
# Položaji su u stvarnim metrima lokalno (kao rekvizit), objekt ih dobiva pomnožene s MJ (svijet likova).
# Os -y točke = kamo lik gleda. dodaj_kontakte() se smije zvati više puta (postojeće točke se ne dupliraju);
# radi i na već spremljenim scenama (kolekcije rekvizita su u datoteci).
#
# KT_Sjedalo_<n>: na površini sjedala, NA CRTI NASLONA; svojstvo "rub" = dubina do prednjeg ruba sjedala (y naslona); funkcija sjedni() lika pomakne naprijed
# za debljinu njegovih leđa, pa svaki lik sjedne naslonjen bez prolaska kroz naslon.
import bpy, math
from mathutils import Vector, Euler
MJ = 0.686
PI2 = math.pi / 2


def _sjedala(xs, y, z, rot=0.0, os_="x", rub=0.42):
    """niz mjesta duž osi x (lice -y) ili y (lice +x, rot = pi/2)"""
    t = []
    for i, c in enumerate(xs):
        p = (c, y, z) if os_ == "x" else (y, c, z)
        t.append(("Sjedalo_%d" % (i + 1), p, rot, rub))
    return t


STOLICA_DRV = _sjedala([0.0], 0.19, 0.51, rub=0.42)
KONTAKTI = {
    # dnevni boravak
    "DB_Kauc": _sjedala([-0.6, 0.0, 0.6], 0.22, 0.50, rub=0.60),
    "DB_Fotelja": _sjedala([0.0], 0.17, 0.49, rub=0.51),
    # stolice
    "IN_StolicaDrv": STOLICA_DRV, "KU_Stolica": STOLICA_DRV, "KH_Stolica": STOLICA_DRV,
    "UL_Stolica": _sjedala([0.0], 0.19, 0.478, rub=0.41),
    "UR_Stolica": _sjedala([0.0], 0.20, 0.51, rub=0.43),
    # klupe i sjedala u nizu
    "KO_Klupa": _sjedala([-0.4, 0.4], 0.20, 0.47, rub=0.45),                    # dva mjesta (18. 12. 2026: likovi su široki)
    "AE_Sjedala3": _sjedala([-0.6, 0.0, 0.6], 0.195, 0.47, rub=0.475),
    "AE_Sjedala3_Teal": _sjedala([-0.6, 0.0, 0.6], 0.195, 0.47, rub=0.475),
    # bus i vlak: lice prema +x, naslon na -x
    "BU_Sjedalo2": _sjedala([-0.215, 0.215], -0.15, 0.51, PI2, "y", rub=0.39),
    "BU_Sjedalo2_BezStupa": _sjedala([-0.215, 0.215], -0.15, 0.51, PI2, "y", rub=0.39),
    "VL_Sjedalo2": _sjedala([-0.24, 0.24], -0.145, 0.535, PI2, "y", rub=0.415),
    # uređaji (telefon leži ekranom gore, vrh slike prema +y; desna ruka lika je na +x kad ga drži)
    "EK_Telefon": [("Hvat_R", (0.036, -0.025, 0.004), 0.0), ("Hvat_L", (-0.036, -0.025, 0.004), 0.0),
                   ("Hvat", (0.0, -0.045, 0.004), 0.0), ("Ekran", (0.0, 0.0, 0.0084), 0.0)],
    "EK_Telefon_Stoji": [("Ekran", (0.0, -0.0044, 0.0775), 0.0)],
    "EK_Tablet_Lezi": [("Hvat_R", (0.09, -0.06, 0.0035), 0.0), ("Hvat_L", (-0.09, -0.06, 0.0035), 0.0),
                       ("Ekran", (0.0, 0.0, 0.0074), 0.0)],
    "EK_Laptop": [("Ekran", (0.0, 0.134, 0.119), 0.0), ("Tipke", (0.0, 0.02, 0.018), 0.0)],
    "UR_Racunalo": [("Ekran", (0.0, 0.0715, 0.34), 0.0), ("Tipke", (0.0, -0.15, 0.024), 0.0)],
    "DB_TVKomoda": [("Ekran", (0.0, -0.0035, 0.93), 0.0)],
    # rukohvati: okomiti stup - točka na podu u osi stupa, rub = polumjer stupa (A16)
    "BU_Stup": [("Stup", (0.0, 0.0, 0.0), 0.0, 0.02)],
    "VL_Stup": [("Stup", (0.0, 0.0, 0.0), 0.0, 0.02)],
    # A22: cilj pogleda u sredini stakla svakog prozora (lijeva stjenka, y = +1.41; desna je ista instanca zakrenuta)
    "VL_Stjenka": [("Pogled_%d" % i, (-7.7 + (i + 0.5) * 2.2, 1.41, 1.25), 0.0) for i in range(7)],
    "AE_KoferKotaci": [("Hvat", (0.0, 0.08, 0.98), 0.0), ("Kotaci", (0.0, 0.08, 0.04), 0.0, 0.035)],
}


def dodaj_kontakte():
    """doda KT točke u sve postojeće kolekcije rekvizita iz KONTAKTI; vrati broj novih točaka"""
    n = 0
    for kol, tocke in KONTAKTI.items():
        k = bpy.data.collections.get(kol)
        if k is None or k.library:                              # povezani kit (kitovi/) već ima svoje točke
            continue
        ima = {o.get("kt") for o in k.objects}
        for ime, p, rz, *dod in tocke:
            if ime in ima:
                continue
            o = bpy.data.objects.new("%s_KT_%s" % (kol, ime), None)
            o.empty_display_type = "ARROWS"; o.empty_display_size = 0.05
            o.location = Vector(p) * MJ; o.rotation_euler = Euler((0, 0, rz))
            o["kt"] = ime
            if dod: o["rub"] = dod[0] * MJ                      # sjedalo: od naslona do prednjeg ruba (svijet)
            o.hide_render = True
            k.objects.link(o); n += 1
    return n


def tocke(instanca):
    """imena KT točaka instance rekvizita"""
    return sorted(o["kt"] for o in instanca.instance_collection.all_objects if "kt" in o)


def kt(instanca, ime):
    """svjetska matrica točke ime na instanci (instanca je pomaknuta, zakrenuta i možda skalirana)"""
    k = instanca.instance_collection
    for o in k.all_objects:
        if o.get("kt") == ime:
            from mathutils import Matrix
            return instanca.matrix_world @ Matrix.Translation(-k.instance_offset) @ o.matrix_world
    raise KeyError("%s nema točku KT_%s (ima: %s)" % (k.name, ime, ", ".join(tocke(instanca))))


def kt_svojstvo(instanca, ime, kljuc, zadano=None):
    """svojstvo točke (npr. "rub" sjedala) u jedinicama svijeta; skalira se s instancom"""
    for o in instanca.instance_collection.all_objects:
        if o.get("kt") == ime:
            v = o.get(kljuc, zadano)
            return v * instanca.matrix_world.to_scale().x if isinstance(v, float) else v
    return zadano

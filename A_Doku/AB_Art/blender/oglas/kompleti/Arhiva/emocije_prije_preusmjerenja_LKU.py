# emocije.py -- emocija lika u stupnju (slab / srednji / jak) iz emocije.json (20. 12. 2026.)
# Sve vrijednosti analogne (min..max u tablici). Lice: obrve, kapci, mješavina usta, zjenice; glava: nagib, odmahivanje,
# trzaj; uši. Poziv:  emocije.emocija(korijen, "ljut", "srednji", od=177, do=269, cilj=tocka)
#   cilj: točka u svijetu prema kojoj lik gleda (glava i oči); None = ravno naprijed.
import json, math, os
import bpy
from mathutils import Vector
import animacije as AN, lik3_lice

PUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "emocije.json")
_T = None

def tablica():
    global _T
    if _T is None:
        with open(PUT, encoding="utf-8") as f:
            _T = json.load(f)
    return _T

def vrijednosti(ime, stupanj):
    t = tablica(); v = dict(t["emocije"][ime][stupanj])
    for k, p in t["parametri"].items():                                # stegni u raspon
        if k in v:
            v[k] = max(p["min"], min(p["max"], float(v[k])))
    return v

def _lice(rig, v, f):
    asim = v.get("obrve_asimetrija", 0.0)                             # 20. 12.: razmišlja (A11) - lijeva obrva viša
    if asim:
        lik3_lice.obrve(rig, v.get("obrve_visina", 0.0) + asim / 2, v.get("obrve_nagib", 0.0), strana="L", kadar=f)
        lik3_lice.obrve(rig, v.get("obrve_visina", 0.0) - asim / 2, v.get("obrve_nagib", 0.0), strana="R", kadar=f)
    else:
        lik3_lice.obrve(rig, v.get("obrve_visina", 0.0), v.get("obrve_nagib", 0.0), kadar=f)
    lik3_lice.treptaj(rig, v.get("kapci", 0.0), kadar=f)
    kb = bpy.data.objects[rig["usta"]].data.shape_keys.key_blocks
    for k in list(kb)[1:]:
        k.value = v.get("usta_" + k.name, 0.0); k.keyframe_insert("value", frame=f)

def _naprijed(korijen):
    n = korijen.matrix_world.to_3x3() @ Vector((0, -1, 0)); n.z = 0
    return n.normalized() if n.length > 1e-6 else Vector((0, -1, 0))

def _glava(korijen, rig, cilj, nagib, bocno, f):
    oci = korijen.get("_oci_ime")
    o = bpy.data.objects.get(oci) if oci else None
    bpy.context.scene.frame_set(f)
    oc = o.matrix_world.translation.copy() if o else rig.matrix_world @ rig.pose.bones["glava"].tail
    n = _naprijed(korijen)
    baza = (Vector(cilj) - oc) if cilj is not None else n.copy()
    baza.z = 0; d = max(baza.length, 0.5); baza.normalize()
    desno = baza.cross(Vector((0, 0, 1)))
    t = oc + baza * d + desno * (math.tan(math.radians(bocno)) * d)
    t.z = (Vector(cilj).z if cilj is not None else oc.z) + math.tan(math.radians(nagib)) * d
    AN.A174_gledaj(korijen, t, glava=0.9, kadar=f); rig.pose.bones["glava"].keyframe_insert("rotation_euler", frame=f)
    return t

LICE_KOSTI = ("kapak_L", "kapak_R", "obrva_L", "obrva_R", "zjenica_L", "zjenica_R")

def _tijelo(korijen, rig, ime, stupanj, od, do):
    """20. 12.: pokret tijela emocije (animacija sa šifrom iz tablice 'tijelo'), pa njeno lice van - lice daje tablica."""
    t = tablica().get("tijelo", {}); fn = t.get("animacija", {}).get(ime)
    if not fn:
        return
    f = getattr(AN, fn); kw = {}
    import inspect
    par = inspect.signature(f).parameters
    if "intenzitet" in par: kw["intenzitet"] = t.get("intenzitet", {}).get(stupanj, 1.0)
    if "trajanje" in par: kw["trajanje"] = max(0.5, (do - od) / AN._fps())
    f(korijen, od, **kw)
    AN._ocisti(rig, LICE_KOSTI, od - 1, do + 2)
    usta = bpy.data.objects.get(rig.get("usta", ""))
    if usta and usta.data.shape_keys:
        AN._ocisti(usta.data.shape_keys, None, od - 1, do + 2)

def emocija(korijen, ime, stupanj="srednji", od=1, do=None, cilj=None, prijelaz=5, glava=True, tijelo=False):
    """Postavi emociju od kadra od (izraz dosegne puni oblik za prijelaz kadrova) do kadra do (drži se).
    glava=False: samo lice i oči (bez nagiba, trzaja i odmahivanja) - dok lik hoda, okreće se ili nosi (20. 12.).
    tijelo=True: i pokret tijela iz starih filmića (A11 razmisli, A12 veselje, A13 razočaranje, A14 pobjeda, A36 slegne
    ramenima - vidi 'tijelo' u emocije.json); glava tada ostaje animaciji (nagib/odmahivanje iz tablice se ne dodaje)."""
    rig = AN.rig_od(korijen); v = vrijednosti(ime, stupanj); fps = AN._fps()
    korijen["_oci_ime"] = "L3_%s_ANCHOR_eyes" % rig.name.split("_")[1]
    do = do if do is not None else od + int(fps)
    if tijelo and tablica().get("tijelo", {}).get("animacija", {}).get(ime):
        _tijelo(korijen, rig, ime, stupanj, od, do); glava = False
    f1 = od + prijelaz
    _lice(rig, v, f1); _lice(rig, v, max(f1, do))
    # zjenice: pogled (+ kolutanje na početku)
    px, py = v.get("pogled_x", 0.0), v.get("pogled_y", 0.0)
    kol = v.get("pogled_kolutanje", 0.0)
    if kol > 0:
        for i, (x, y) in enumerate(((0.0, -0.8), (0.8, -0.2), (0.5, 0.8), (-0.5, 0.8))):
            lik3_lice.pogled(rig, x * kol, y * kol, kadar=od + 2 + 3 * i)
    if px or py:
        lik3_lice.pogled(rig, px, py, kadar=f1 + (14 if kol > 0 else 0)); lik3_lice.pogled(rig, px, py, kadar=max(f1, do))
    elif cilj is not None:
        lik3_lice.pogled_u(rig, Vector(cilj), kadar=f1); lik3_lice.pogled_u(rig, Vector(cilj), kadar=max(f1, do))
    # glava: nagib, trzaj na početku, odmahivanje kroz emociju
    nag = v.get("glava_nagib", 0.0); trz = v.get("glava_trzaj", 0.0); odm = v.get("glava_odmahivanje", 0.0)
    if glava and (nag or trz or odm):
        if trz:
            _glava(korijen, rig, cilj, nag * 0.5, trz, od + 2)
        if odm:
            korak = max(4, int(round(0.4 * fps)))
            for i, f in enumerate(range(f1, max(f1 + 1, do - korak), korak)):
                _glava(korijen, rig, cilj, nag, odm * (1 if i % 2 else -1), f)
        _glava(korijen, rig, cilj, nag, 0.0, max(f1, do - (0 if not odm else 2)))
        if not odm:
            _glava(korijen, rig, cilj, nag, 0.0, f1)
    if v.get("usi", 0.0) > 0:
        lik3_lice.mrdni_usima(rig, od + 1, kut=lik3_lice.USI_KUT * v["usi"])
    return max(f1, do)

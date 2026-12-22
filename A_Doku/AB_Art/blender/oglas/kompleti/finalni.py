# finalni.py - finalni modeli (Kresimir 21. 12. 2026.): likovi, predmeti i karte iz finalnih filmova vode se u
# blender/oglas/finalni/ i ZAMJENJUJU modele u kitovima i epizodama (jednom dorađen model, svaka upotreba isti).
# Izvor istine: blender/oglas/KATALOG_FINALNIH.md (tablica "2. Modeli" i "3. Veze").
#   povezi epizodu:   blender -b <epizoda>.blend --python finalni.py -- povezi [spremi]
#   zamjena u kitu:   blender -b kitovi/<KIT>.blend --python finalni.py -- u_kit <KIT>   (kitovi.py gradi to radi sam)
#   provjera:         blender -b --factory-startup --python finalni.py -- provjeri [sve]    -> "U REDU"
#                     (sve = i filmovi iz poglavlja 4 i kitovi: nema li negdje lokalne kopije finalnog modela)
#   gradnja modela:   blender -b --factory-startup --python finalni.py -- gradi FP001 [FP002 ... | sve]
# PRAVILO (21. 12.): jedan model = jedna skripta finalni/<skupina>/<ŠIFRA>_<Naziv>.py; samo ona piše svoj .blend.
# Mreža finalnog modela je gotova geometrija (modifikatori zapečeni), pa povezivanje skida modifikatore geometrije
# s objekta u filmu/kitu - u filmu je točno ono što je u finalnoj datoteci.
# Objekt u epizodi ostaje svoj (položaj, animacija, roditelj), a geometrija i materijali se povezuju iz finalne datoteke.
import bpy, sys, os, re

OG = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/"
FIN = OG + "finalni/"
KAT = OG + "KATALOG_FINALNIH.md"
GEOM = {"BEVEL", "SOLIDIFY", "BOOLEAN", "SUBSURF", "MIRROR", "ARRAY", "WELD", "TRIANGULATE", "WEIGHTED_NORMAL",
        "EDGE_SPLIT", "DISPLACE", "REMESH", "SMOOTH", "SCREW", "DECIMATE", "CAST", "SIMPLE_DEFORM", "NODES"}
AB = OG + "../../"                                                         # A_Doku/AB_Art/ (putanje u poglavlju 4)
SIFRA = re.compile(r"^(FL\d{3}|FP\d{3}|FK\d{2})$")
INFO = lambda *a: print("FINALNI", *a)


# ---------------- katalog ----------------
def _tablica(naslov):
    """redovi markdown tablice ispod naslova koji počinje s `naslov` (npr. "2. Modeli"), kao rječnici"""
    redovi, unutra, zag = [], False, None
    for l in open(KAT, encoding="utf-8"):
        l = l.rstrip("\n")
        if l.startswith("#"):
            if unutra and redovi: break
            unutra = l.lstrip("#").strip().startswith(naslov); zag = None; continue
        if unutra and l.startswith("|"):
            st = [c.replace("`", "").strip() for c in l.strip().strip("|").split("|")]
            if zag is None: zag = st; continue
            if set("".join(st)) <= set("-: "): continue
            redovi.append(dict(zip(zag, st)))
    return redovi


def modeli():
    return {r["Šifra"]: r for r in _tablica("2. Modeli")}


def veze():
    return _tablica("3. Veze")


def put_modela(sifra):
    return FIN + modeli()[sifra]["Datoteka"]


def cilj(o, red):
    """finalni dio za objekt o po redu tablice Veze, ili None"""
    uz = red["Objekt (uzorak)"]
    if "/" in uz:
        kol, uz = uz.split("/", 1)
        if kol not in [c.name for c in o.users_collection]: return None
    rx = "^" + re.escape(uz).replace(r"\*", "(.*)").replace(r"\?", "(.)") + "$"
    m = re.match(rx, o.name)
    if not m: return None
    c = red["Finalni dio"]
    return c.replace("*", m.group(1)) if "*" in c and m.groups() else c


def plan(objekti, kit=None):
    """[(objekt, finalni dio)] za objekte s geometrijom; kit=None: svi aktivni redovi, inače samo redovi tog kita"""
    redovi = [r for r in veze() if r["Aktivno"] == "da" and (kit is None or r["Kit"] == kit)]
    out = []
    for o in objekti:
        if o.library or o.type not in ("MESH", "CURVE"): continue
        for r in redovi:
            c = cilj(o, r)
            if c: out.append((o, c)); break
    return out


# ---------------- povezivanje ----------------
def _ucitaj(put, mreze=(), krivulje=(), kolekcije=()):
    """poveži imenovane podatke iz finalne datoteke; vrati {ime: ID} i popis onih kojih nema"""
    rel = bool(bpy.data.filepath)
    with bpy.data.libraries.load(put, link=True, relative=rel) as (src, dst):
        ima = {"m": set(src.meshes), "c": set(src.curves), "k": set(src.collections)}
        dst.meshes = [n for n in mreze if n in ima["m"]]
        dst.curves = [n for n in krivulje if n in ima["c"]]
        dst.collections = [n for n in kolekcije if n in ima["k"]]
    nadjeno = {i.name: i for i in list(dst.meshes) + list(dst.curves) + list(dst.collections) if i}
    nema = [n for n in list(mreze) + list(krivulje) + list(kolekcije) if n not in nadjeno]
    return nadjeno, nema


def _scena_objekti():
    """objekti scene i objekti kolekcija koje scena instancira (npr. lokalna kopija EK_Tablet u EP24)"""
    out, vidjeno, red = [], set(), list(bpy.context.scene.objects)
    while red:
        o = red.pop()
        if o.name_full in vidjeno: continue
        vidjeno.add(o.name_full); out.append(o)
        if o.instance_type == "COLLECTION" and o.instance_collection: red += list(o.instance_collection.all_objects)
    return out


def _boja(podaci):
    """osnovna boja prvog materijala (Principled), ili None"""
    m = podaci.materials[0] if getattr(podaci, "materials", None) and len(podaci.materials) else None
    for n in (m.node_tree.nodes if m and m.node_tree else []):
        if n.type == "BSDF_PRINCIPLED" and not n.inputs["Base Color"].links: return tuple(n.inputs["Base Color"].default_value)[:3]
    return None


def _boja_objekta(podaci):
    """True ako prvi materijal boju uzima iz boje objekta (Object Info) - npr. FP009 kofer"""
    m = podaci.materials[0] if len(podaci.materials) else None
    return bool(m and m.node_tree and any(n.type == "OBJECT_INFO" and n.outputs["Color"].links for n in m.node_tree.nodes))


def _kopija_s_oblicima(stari, povezana, ime):
    """Dio s oblicima (shape keys, npr. usta): oblici i njihova animacija pripadaju mreži, a animacija je epizodina.
    Zato se takav dio ne povezuje nego se pri svakom povezivanju KOPIRA iz finalne datoteke (<dio>_kopija), a
    vrijednosti i animacija oblika prenesu se sa starog dijela. Dorada finalnog dijela stigne kod sljedećeg povezivanja."""
    lok = povezana.copy(); lok.name = ime + "_kopija"
    ks, kn = stari.shape_keys, lok.shape_keys
    if ks and kn:
        for kb in kn.key_blocks:
            s = ks.key_blocks.get(kb.name)
            kb.value = s.value if s else 0.0
        if kn.animation_data: kn.animation_data_clear()
        ad = ks.animation_data
        if ad and ad.action:
            nd = kn.animation_data_create(); nd.action = ad.action
            if hasattr(ad, "action_slot") and ad.action_slot is not None:
                try: nd.action_slot = ad.action_slot
                except Exception as e: INFO("NALAZ utor animacije", ime, e)
    return lok


def _maketa_model(o, k):
    """maketa (spojena umanjena mreža vozila, npr. EP24_Vlak) -> dijete <ime>_Model s instancom finalne kolekcije;
    mjerilo iz duljine stare makete, ishodište = sredina dna. Stara mreža ostaje skrivena (BOUNDS)."""
    from mathutils import Vector, Matrix
    scn = bpy.context.scene
    def okvir(mj):
        e = bpy.data.objects.new("_tmp", None); e.instance_type = "COLLECTION"; e.instance_collection = k
        scn.collection.objects.link(e); e.scale = (mj,) * 3; bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get(); lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
        for inst in dg.object_instances:
            if inst.is_instance and inst.parent and inst.parent.name == "_tmp" and inst.object.type == "MESH" and not inst.object.original.hide_render:
                Mw = inst.matrix_world.copy()
                for v in inst.object.original.data.vertices:
                    p = Mw @ v.co; lo = Vector(map(min, lo, p)); hi = Vector(map(max, hi, p))
        bpy.data.objects.remove(e, do_unlink=True); return lo, hi
    lo, hi = okvir(1.0)
    st = [v.co.x for v in o.data.vertices]
    mj = (max(st) - min(st)) / (hi.x - lo.x)
    sr = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z)) * mj
    m = bpy.data.objects.new(o.name + "_Model", None); m.instance_type = "COLLECTION"; m.instance_collection = k
    for c_ in o.users_collection: c_.objects.link(m)
    m.parent = o; m.matrix_parent_inverse = Matrix.Identity(4)
    m.location = -sr; m.scale = (mj,) * 3; m.empty_display_size = 0.05
    o.hide_render = True; o.display_type = "BOUNDS"
    INFO("maketa", o.name, "->", k.name, "mjerilo", round(mj, 4))


def povezi(objekti=None, kit=None):
    """geometriju objekata iz tablice Veze zamijeni povezanom iz finalnih datoteka. Vrati (zamijenjeno, nalazi)."""
    if objekti is None:
        objekti = _scena_objekti() if kit is None else list(bpy.data.objects)
    P = plan(objekti, kit)
    po_dat = {}
    for o, c in P:
        s = c.split(":", 1)[1].split("_")[0] if c.startswith("kolekcija:") else c.split("_")[0]
        po_dat.setdefault(s, []).append((o, c))
    zam, nalazi, M = 0, [], modeli()
    for s, lista in po_dat.items():
        if s not in M: nalazi.append("šifra %s nije u katalogu" % s); continue
        put = put_modela(s)
        if not os.path.exists(put): nalazi.append("nema datoteke " + put); continue
        mreze = sorted({c for o, c in lista if o.type == "MESH" and not c.startswith("kolekcija:")})
        kriv = sorted({c for o, c in lista if o.type == "CURVE"})
        kol = sorted({c.split(":", 1)[1] for o, c in lista if c.startswith("kolekcija:")})
        nadjeno, nema = _ucitaj(put, mreze, kriv, kol)
        nalazi += ["%s nema u %s" % (n, os.path.basename(put)) for n in nema]
        for o, c in lista:
            if c.startswith("kolekcija:"):
                k = nadjeno.get(c.split(":", 1)[1])
                inst = [ch for ch in o.children if ch.instance_type == "COLLECTION" and ch.name == o.name + "_Model"]
                if not k: continue
                if not inst: _maketa_model(o, k); zam += 1; o["fin"] = c; continue
                if inst[0].instance_collection != k: inst[0].instance_collection = k; zam += 1
                o["fin"] = c; continue
            novi = nadjeno.get(c)
            if novi is None: continue
            for md in [md for md in o.modifiers if md.type in GEOM]: o.modifiers.remove(md); zam += 0
            if o.data == novi: continue
            stari = o.data; b = _boja(stari)
            if o.type == "MESH" and (stari.shape_keys or novi.shape_keys):
                novi = _kopija_s_oblicima(stari, novi, c)                     # usta: animacija oblika je epizodina
            o.data = novi; o["fin"] = c; zam += 1
            if b and _boja_objekta(novi) and tuple(o.color)[:3] == (1.0, 1.0, 1.0): o.color = (*b, 1.0)
            if stari.users == 0:
                (bpy.data.meshes if o.type == "MESH" else bpy.data.curves).remove(stari)
            if not o.data.library: o.data.name = c + "_kopija"
    INFO("povezano", zam, "objekata iz", len(po_dat), "finalnih datoteka", ("kit " + kit) if kit else "")
    for n in nalazi: INFO("NALAZ", n)
    return zam, nalazi


# ---------------- spremanje finalnog modela ----------------
def lokaliziraj(me):
    """povezane materijale (i slike/grupe u njima) mreže zamijeni lokalnim kopijama"""
    for i, m in enumerate(me.materials):
        if m is None: continue
        if m.library: m = m.copy(); me.materials[i] = m
        if m.node_tree:
            for n in m.node_tree.nodes:
                if getattr(n, "image", None) is not None and n.image.library: n.image = n.image.copy()
                if getattr(n, "node_tree", None) is not None and n.node_tree.library: n.node_tree = n.node_tree.copy()


def zapisi(put, sifra, objekti, ime_kolekcije, kolekcije=(), meta=None):
    """napiši finalnu datoteku: kolekcija ime_kolekcije (objekti) i/ili gotove kolekcije; zatim (drugi Blender)
    scena <sifra> s tim kolekcijama. (Zapis scene kroz libraries.write ruši Blender 5.2 u pozadini.)"""
    import subprocess
    os.makedirs(os.path.dirname(put), exist_ok=True)
    k = bpy.data.collections.new(ime_kolekcije) if objekti else None
    if k:
        for o in objekti: k.objects.link(o)
    for o in objekti:
        if o.type in ("MESH", "CURVE") and o.data and not o.data.library: lokaliziraj(o.data)
    kol = ([k] if k else []) + list(kolekcije); imena = [kk.name for kk in kol]
    bpy.data.libraries.write(put, set(kol), path_remap="RELATIVE_ALL", fake_user=True, compress=True)
    if k: bpy.data.collections.remove(k)
    sk = ("import bpy\nbpy.context.preferences.filepaths.save_version = 0\nsc = bpy.context.scene; sc.name = %r\nfor k in bpy.data.collections:\n"
          "    if k.use_fake_user and not k.library: sc.collection.children.link(k); k.use_fake_user = False\n"
          "t = bpy.data.texts.new('FIN_META'); t.write(%r); t.use_fake_user = True\n"
          "bpy.ops.wm.save_mainfile(compress=True, relative_remap=True)\n" % (sifra, __import__("json").dumps(meta or {}, ensure_ascii=False)))
    r = subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", put, "--python-expr", sk], capture_output=True, text=True)
    if r.returncode != 0: INFO("GREŠKA scena", put, r.stderr[-400:])
    INFO("zapisano", put, len(objekti), "objekata", imena)


# ---------------- provjera ----------------
def _lokalne():
    """objekti ove datoteke koji imaju finalni model, a geometrija im nije povezana iz finalni/ (ispis LOKALNO)"""
    kit = os.path.basename(bpy.data.filepath)[:-6]
    kit = kit if kit in {r["Kit"] for r in veze()} else None
    for o, c in plan(_scena_objekti() if not kit else list(bpy.data.objects), kit=kit):
        if c.startswith("kolekcija:"):
            ok = any(ch.instance_collection and ch.instance_collection.library and ch.instance_collection.name == c[10:] for ch in o.children)
        else:
            ok = bool(o.data.library) or o.data.name == c + "_kopija"
        if not ok: print("LOKALNO", o.name, "->", c)
        if any(md.type in GEOM for md in o.modifiers): print("LOKALNO", o.name, "ima modifikatore geometrije")


def _provjeri_upotrebe():
    """filmovi iz poglavlja 4 i kitovi s aktivnim vezama: nigdje lokalne kopije finalnog modela"""
    import subprocess
    dat = [AB + r["Datoteka"].split(" (")[0] for r in _tablica("4. Filmovi")]
    dat += [OG + "kompleti/kitovi/%s.blend" % k for k in sorted({r["Kit"] for r in veze() if r["Aktivno"] == "da" and r["Kit"] not in ("", "-")})]
    gr = []
    for d in dat:
        if not os.path.exists(d): gr.append("nema datoteke " + d); continue
        r = subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", d, "--python", os.path.abspath(__file__), "--", "lokalne"],
                           capture_output=True, text=True)
        gr += ["%s: %s" % (os.path.basename(d), l[8:]) for l in r.stdout.splitlines() if l.startswith("LOKALNO")]
        if r.returncode: gr.append("%s: greška pri otvaranju" % os.path.basename(d))
    return gr


def gradi(sifre):
    """pokreni skriptu svakog modela (sve = svi iz kataloga)"""
    import subprocess
    M = modeli(); sifre = list(M) if sifre == ["sve"] else sifre
    for s in sifre:
        sk = FIN + M[s]["Datoteka"][:-6] + ".py"
        r = subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", "--python", sk], capture_output=True, text=True)
        for l in r.stdout.splitlines():
            if l.startswith("FINALNI"): print(l)
        if r.returncode or "Traceback" in r.stderr + r.stdout: print("FINALNI GREŠKA", s, (r.stderr + r.stdout)[-800:])


def provjeri(sve=False):
    gr = []
    M = modeli()
    for s, r in M.items():
        if not SIFRA.match(s): gr.append("šifra krivog oblika: " + s)
        put = FIN + r["Datoteka"]
        if not os.path.basename(put).startswith(s + "_"): gr.append("datoteka ne počinje šifrom: " + r["Datoteka"])
        if not os.path.exists(put): gr.append("nema datoteke: " + put); continue
    imena = {}
    for s, r in M.items():
        put = FIN + r["Datoteka"]
        if os.path.exists(put):
            with bpy.data.libraries.load(put, link=True) as (src, dst):
                imena[s] = set(src.meshes) | set(src.curves) | set(src.collections)
    for r in veze():
        c = r["Finalni dio"]
        c2 = c.split(":", 1)[1] if c.startswith("kolekcija:") else c
        s = c2.split("_")[0]
        if s not in M: gr.append("veza na nepoznatu šifru: %s -> %s" % (r["Objekt (uzorak)"], c)); continue
        if r["Aktivno"] not in ("da", "ne"): gr.append("Aktivno mora biti da/ne: " + r["Objekt (uzorak)"])
        if s not in imena: continue
        if "*" in c2:
            if not any(n.startswith(c2.split("*")[0]) for n in imena[s]): gr.append("nema dijelova " + c2)
        elif c2 not in imena[s]: gr.append("nema dijela %s u %s" % (c2, M[s]["Datoteka"]))
    import hashlib, json
    for s, r in M.items():                                                 # jedna skripta po modelu (21. 12.: kontrola ZASTARIO maknuta na Kresimirov zahtjev)
        put = FIN + r["Datoteka"]; sk = put[:-6] + ".py"
        if not os.path.exists(sk): gr.append("nema skripte modela: " + os.path.relpath(sk, FIN)); continue
        if not os.path.exists(put): continue
        with bpy.data.libraries.load(put, link=True) as (src, dst):
            dst.texts = ["FIN_META"] if "FIN_META" in src.texts else []
        if not dst.texts: gr.append("%s nije izgrađen skriptom (nema FIN_META)" % s); continue
    for kor, _, dat in os.walk(FIN):
        if "Arhiva" in kor or "izvor" in kor: continue
        for d in dat:
            if d.endswith(".blend"):
                rel = os.path.relpath(os.path.join(kor, d), FIN).replace("\\", "/")
                if rel not in [r["Datoteka"] for r in M.values()]: gr.append("datoteka nije u katalogu: " + rel)
    if sve: gr += _provjeri_upotrebe()
    print("PROVJERA FINALNIH: modela %d, veza %d" % (len(M), len(veze())))
    for g in gr: print("  -", g)
    print("PROVJERA FINALNIH:", "U REDU" if not gr else "%d nalaza" % len(gr))
    return gr


if __name__ == "__main__" and "--" in sys.argv:
    arg = sys.argv[sys.argv.index("--") + 1:]
    if arg and arg[0] == "povezi":
        povezi()
        if "spremi" in arg: bpy.ops.wm.save_mainfile(relative_remap=True); INFO("spremljeno", bpy.data.filepath)
    elif arg and arg[0] == "u_kit":
        povezi(kit=arg[1]); bpy.ops.wm.save_mainfile(relative_remap=True); INFO("spremljeno", bpy.data.filepath)
    elif arg and arg[0] == "provjeri":
        provjeri(sve="sve" in arg)
    elif arg and arg[0] == "gradi":
        gradi(arg[1:])
    elif arg and arg[0] == "lokalne":
        _lokalne()

# finalni_prvi_set.py - prvi set finalnih modela (21. 12. 2026., KATALOG_FINALNIH.md): 1:1 kopije iz finalnih filmova
# u blender/oglas/finalni/. Izvorna datoteka se NE sprema (radi se samo u memoriji). Pokretanje po izvoru:
#   blender -b "Video -2 krug/EP13_Ured_Strijelac_clean.blend" --python finalni_prvi_set.py -- ep13
#   ... ep14 | ep20 | ep25 (Video -2 krug), ep24 (Video-Karte/EP24_Karta_Pod.blend), ku (kitovi/KU_Kit.blend),
#   ek (kitovi/EK_Kit.blend), vozila (scena_oglas_sve.blend)
# Maketa u EP24 (poslije povezivanja): blender -b EP24_Karta_Pod.blend --python finalni_prvi_set.py -- makete
import bpy, sys, os
from mathutils import Matrix, Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import finalni as F

arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
NACIN = arg[0] if arg else ""
O = bpy.data.objects
bpy.context.scene.frame_set(1)
MAT = {}


def mat_kopija(m, sifra):
    """lokalna kopija materijala; EPNN_ime -> <sifra>_ime (jedna kopija po izvornom materijalu)"""
    if m is None: return None
    if m.name not in MAT:
        n = m.copy()
        if m.name.startswith("EP"): n.name = sifra + "_" + m.name.split("_", 1)[1]
        MAT[m.name] = n
    return MAT[m.name]


def predmet(sifra, naziv, dijelovi, sastavljen=True, prije=None):
    """dijelovi = [(izvorni objekt, ime dijela)]. Kopije objekata i mreža; sastavljen: međusobni položaj kao u filmu
    (prvi dio u ishodištu), inače dijelovi u redu po x. prije(kopija, izvor) - dorada kopije prije spremanja."""
    kop, ref, x = [], O[dijelovi[0][0]].matrix_world.translation.copy(), 0.0
    for izv, dio in dijelovi:
        s = O[izv]; c = s.copy(); c.data = s.data.copy()
        c.animation_data_clear(); c.parent = None
        for k in list(c.constraints): c.constraints.remove(k)
        c.hide_render = c.hide_viewport = False
        if sastavljen:
            c.matrix_world = Matrix.Translation(-ref) @ s.matrix_world
        else:
            r_, sc_ = s.matrix_world.to_quaternion(), s.matrix_world.to_scale()
            c.matrix_world = Matrix.LocRotScale(Vector((x, 0, 0)), r_, sc_); x += max(s.dimensions) + 0.05
        c.name = dio; c.data.name = dio
        for i, m in enumerate(c.data.materials): c.data.materials[i] = mat_kopija(m, sifra)
        if prije: prije(c, s)
        kop.append(c)
    put = F.FIN + F.modeli()[sifra]["Datoteka"]
    F.zapisi(put, sifra, kop, sifra + "_" + naziv)


def lik(broj, naziv):
    """cijeli lik (korijen, kostur, sidra, dijelovi) u mirovanju, korijen u ishodištu; mreže -> FL<broj>_<dio>"""
    kor = O["L3_%d" % broj]
    svi = [kor] + [o for o in kor.children_recursive if o.name.startswith("L3_%d_" % broj)]   # bez predmeta u ruci
    imena = {o.name for o in svi}
    for o in svi:
        o.animation_data_clear()
        if o.type == "MESH":
            if o.data.animation_data: o.data.animation_data_clear()
            if o.data.shape_keys:                                         # usta: oblici bez animacije, osnovni oblik
                o.data.shape_keys.animation_data_clear()
                for kb in o.data.shape_keys.key_blocks: kb.value = 0.0
        for k in list(o.constraints):
            if getattr(k, "target", None) is not None and k.target.name not in imena: o.constraints.remove(k)
        if o.type == "ARMATURE":
            for pb in o.pose.bones:
                pb.matrix_basis = Matrix.Identity(4)
                for k in list(pb.constraints):
                    if getattr(k, "target", None) is not None and k.target.name not in imena: pb.constraints.remove(k)
        if o.type == "MESH":
            o.data.name = "FL%d_%s" % (broj, o.name[len("L3_%d_" % broj):])
            o.hide_render = o.hide_viewport = False
    kor.matrix_world = Matrix.Identity(4)
    F.zapisi(F.FIN + F.modeli()["FL%d" % broj]["Datoteka"], "FL%d" % broj, svi, "FL%d_%s" % (broj, naziv))


def kofer_boja(c, s):
    """FP009: jedan materijal kofera, boja iz boje objekta (Object Info) - četiri kofera, jedna mreža"""
    if c.name == "FP009_Rucka": c.data.materials[0].name = "FP009_Rucka"
    if c.name != "FP009_Kofer": return
    star = s.data.materials[0]
    b0 = next(n for n in star.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    m = bpy.data.materials.new("FP009_Kofer"); m.use_nodes = True
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    for ul in ("Roughness", "Metallic"): b.inputs[ul].default_value = b0.inputs[ul].default_value
    oi = nt.nodes.new("ShaderNodeObjectInfo"); oi.location = (-300, 200)
    nt.links.new(oi.outputs["Color"], b.inputs["Base Color"])
    c.data.materials[0] = m
    c.color = tuple(b0.inputs["Base Color"].default_value)


if NACIN == "ep13":
    lik(100, "Srednji")
    predmet("FP001", "Kos", [("EP13_Kos", "FP001_Kos")])
    predmet("FP002", "Kuglica", [("EP13_Kuglica_%d" % i, "FP002_Kuglica_%d" % i) for i in (1, 2, 3)], sastavljen=False)
elif NACIN == "ep14":
    lik(107, "Mali"); lik(127, "Cura")
    predmet("FP003", "Kutija", [("EP14_Kutija_1", "FP003_Kutija_1"), ("EP14_Kutija_2", "FP003_Kutija_2")], sastavljen=False)
    predmet("FP004", "Muffin", [("EP14_Muffin_Kosarica", "FP004_Kosarica"), ("EP14_Muffin_Kapica", "FP004_Kapica")])
    predmet("FP005", "Tanjuric", [("EP14_Tanjuric", "FP005_Tanjuric")])
elif NACIN == "ep20":
    predmet("FP007", "Kapa", [("EP20_Kapa_Velika", "FP007_Kapa_Velika"), ("EP20_Kapa_Mala", "FP007_Kapa_Mala")], sastavljen=False)
    predmet("FP008", "Stolic", [("EP20_Stolic", "FP008_Stolic")])
elif NACIN == "ep25":
    predmet("FP009", "Kofer", [("EP25_Kofer_1", "FP009_Kofer"), ("EP25_Rucka_1", "FP009_Rucka")], prije=kofer_boja)
elif NACIN == "ku":
    predmet("FP006", "Sank", [("KU_Sank", "FP006_Sank")])
elif NACIN == "ek":
    predmet("FP011", "Tablet", [("EK_Tablet", "FP011_Tablet"), ("EK_Tablet_Ekran", "FP011_Ekran")])
elif NACIN == "ep24":
    predmet("FP010", "Dugme", [("EP24_DugmeStalak", "FP010_Stalak"), ("EP24_DugmeRub", "FP010_Rub"),
                               ("EP24_Dugme", "FP010_Dugme"), ("EP24_PlayZnak", "FP010_Play")])
    MAT.clear()
    predmet("FP012", "StalakTableta", [("EP24_TabletStalak", "FP012_Stalak")])
    # karta: izvorni objekti (imena ostaju, podaci -> FK01_*), korijen Karta_Mjerilo
    dijelovi = [(o, c) for o, c in F.plan(list(bpy.context.scene.objects)) if c.startswith("FK01_")]
    svi = [O["Karta_Mjerilo"]] + [o for o, c in dijelovi]
    for o, c in dijelovi:
        o.data.name = c; o.animation_data_clear()
    F.zapisi(F.FIN + F.modeli()["FK01"]["Datoteka"], "FK01", svi, "FK01_Karta_DACH")
    F.INFO("karta", len(dijelovi), "dijelova")
elif NACIN == "vozila":
    for s, kol in (("FP013", "ModerniVlak"), ("FP014", "Autobus"), ("FP015", "Auto")):
        k = bpy.data.collections[kol]
        an = [o.name for o in k.all_objects if o.animation_data and o.animation_data.action]
        nv = sum(len(o.data.vertices) for o in k.all_objects if o.type == "MESH")
        k.name = s + "_" + kol
        F.INFO(s, kol, "objekata", len(k.all_objects), "vrhova", nv, "animirani", an)
        F.zapisi(F.FIN + F.modeli()[s]["Datoteka"], s, [], k.name, kolekcije=[k])
elif NACIN == "makete":
    # EP24: maketa (spojena umanjena mreža) -> dijete <ime>_Model s instancom povezane finalne kolekcije vozila.
    # Položaj kao u ep24_karta_na_podu.maketa(): ishodište = sredina dna umanjenog vozila.
    scn = bpy.context.scene
    for ime, s, kol, mj in (("EP24_Vlak", "FP013", "FP013_ModerniVlak", 0.07), ("EP24_Bus", "FP014", "FP014_Autobus", 0.14),
                            ("EP24_Auto", "FP015", "FP015_Auto", 0.2)):
        o = O[ime]
        if any(ch.name == ime + "_Model" for ch in o.children): F.INFO(ime, "već ima model"); continue
        nadjeno, nema = F._ucitaj(F.put_modela(s), kolekcije=[kol]); k = nadjeno[kol]
        e = O.new("_tmp", None); e.instance_type = "COLLECTION"; e.instance_collection = k
        scn.collection.objects.link(e); e.scale = (mj,) * 3; bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get(); lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
        for inst in dg.object_instances:
            if inst.is_instance and inst.parent and inst.parent.name == "_tmp" and inst.object.type == "MESH":
                Mw = inst.matrix_world.copy()
                for v in inst.object.original.data.vertices:
                    p = Mw @ v.co; lo = Vector(map(min, lo, p)); hi = Vector(map(max, hi, p))
        O.remove(e, do_unlink=True)
        sr = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))
        m = O.new(ime + "_Model", None); m.instance_type = "COLLECTION"; m.instance_collection = k
        for c_ in o.users_collection: c_.objects.link(m)
        m.parent = o; m.matrix_parent_inverse = Matrix.Identity(4)
        m.location = -sr; m.scale = (mj,) * 3; m.empty_display_size = 0.05
        st_lo = Vector([min(v.co[i] for v in o.data.vertices) for i in range(3)])
        st_hi = Vector([max(v.co[i] for v in o.data.vertices) for i in range(3)])
        F.INFO(ime, "maketa stara", tuple(round(x, 4) for x in st_lo), tuple(round(x, 4) for x in st_hi),
               "nova", tuple(round(x, 4) for x in lo - sr), tuple(round(x, 4) for x in hi - sr))
        o.hide_render = True; o.display_type = "BOUNDS"; o["fin"] = "kolekcija:" + kol
    bpy.ops.wm.save_mainfile(relative_remap=True); F.INFO("spremljeno", bpy.data.filepath)
elif NACIN == "boje_kofera":
    # EP25 je povezan prije prijenosa boje (21. 12.): boje četiri kofera iz arhivske kopije u boju objekta
    arh = os.path.join(os.path.dirname(bpy.data.filepath), "Arhiva", "EP25_Aerodrom_Kofer_clean_prije_finalnih.blend")
    imena = ["EP25_Kofer_%d" % i for i in (1, 2, 3, 4)]
    with bpy.data.libraries.load(arh, link=False) as (src, dst): dst.materials = list(imena)
    for i, m in zip(imena, dst.materials):
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value
        O[i].color = (b[0], b[1], b[2], 1.0); F.INFO(i, tuple(round(x, 3) for x in b[:3]))
        bpy.data.materials.remove(m)
    bpy.ops.wm.save_mainfile(relative_remap=True); F.INFO("spremljeno", bpy.data.filepath)
else:
    print("FINALNI nepoznat način:", NACIN)

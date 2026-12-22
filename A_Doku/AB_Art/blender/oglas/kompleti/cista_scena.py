# Čista bijela scena (V-00-Pregled 5.7, Kresimir 19. 12. 2026.): u sceni ostaje samo ono što priča koristi, sve u
# jednom bijelom materijalu EP_Bijelo; u boji su samo likovi. Poziva se iz skripte epizode na kraju slaganja:
#   import cista_scena as CS; CS.ocisti(["I_KO_Klupa", "EP08_*"], sivo=["EP08_Mlaz*"])
# ostaje = imena ili uzorci (fnmatch) objekata scene; djeca zadržanih objekata ostaju. Instance kolekcija koje ostaju
# pretvore se u stvarne objekte (isti položaj i roditelj = prazni objekt instance, pa animacija ostaje), da im se
# materijal može zamijeniti na objektu. Kitovi i osnovne scene se ne mijenjaju.
import bpy, fnmatch

def _mat(ime, boja, hrap=0.6, alfa=1.0):
    m = bpy.data.materials.get(ime)
    if m: return m
    m = bpy.data.materials.new(ime); m.use_nodes = True; m.diffuse_color = boja + (alfa,)
    pb = m.node_tree.nodes["Principled BSDF"]
    pb.inputs["Base Color"].default_value = boja + (1.0,); pb.inputs["Roughness"].default_value = hrap
    for n in ("Specular IOR Level", "Coat Weight"):
        if n in pb.inputs: pb.inputs[n].default_value = 0.0
    if alfa < 1.0:
        pb.inputs["Alpha"].default_value = alfa
        try: m.surface_render_method = "BLENDED"
        except Exception: pass
    return m

def bijelo(): return _mat("EP_Bijelo", (0.9, 0.9, 0.9), 0.6)
def sivo(): return _mat("EP_SvijetloSivo", (0.72, 0.72, 0.72), 0.5)
def prozirno(): return _mat("EP_Prozirno", (0.85, 0.9, 0.92), 0.1, alfa=0.55)

def _lik(o):
    return o.name.startswith("L3_") or any(c.name.startswith("Lik3_") for c in o.users_collection)

def _boji(o, m):
    if o.type not in ("MESH", "CURVE", "FONT", "SURFACE", "META"): return
    if not o.material_slots:
        try: o.data.materials.append(m) if o.data.library is None else None
        except Exception: pass
    for sl in o.material_slots:
        sl.link = "OBJECT"; sl.material = m

def ocisti(ostaje, sivo_=(), prozirno_=(), scn=None, oznaka="EP"):
    scn = scn or bpy.context.scene
    ima = lambda o, uz: any(fnmatch.fnmatchcase(o.name, u) for u in uz)
    def zadrzan(o):
        p = o
        while p:
            if ima(p, ostaje) or ima(p, sivo_) or ima(p, prozirno_): return True
            p = p.parent
        return False
    # 1) sakrij sve što nije na popisu
    for o in list(scn.objects):
        if o.type in ("CAMERA", "LIGHT") or _lik(o) or "_KT_" in o.name or o.name.startswith("KT_"): continue
        if not zadrzan(o): o.hide_render = o.hide_viewport = True
    # 2) instance koje ostaju -> stvarni objekti
    inst = [o for o in scn.objects if o.instance_type == "COLLECTION" and o.instance_collection and not o.hide_render and not _lik(o)]
    if inst:
        bpy.ops.object.select_all(action="DESELECT")
        for o in inst: o.hide_set(False); o.select_set(True)
        bpy.context.view_layer.objects.active = inst[0]
        bpy.ops.object.duplicates_make_real(use_base_parent=True, use_hierarchy=True)
    # 3) materijali
    vidljivi = []
    for o in scn.objects:
        if o.hide_render or o.type in ("CAMERA", "LIGHT") or _lik(o): continue
        p, m = o, bijelo()
        while p:
            if ima(p, prozirno_): m = prozirno(); break
            if ima(p, sivo_): m = sivo(); break
            p = p.parent
        _boji(o, m)
        if o.type != "EMPTY" or o.instance_collection: vidljivi.append(o.name)
    print(oznaka, "čista scena - vidljivo:", sorted(vidljivi)[:80], "(ukupno %d)" % len(vidljivi))
    return vidljivi

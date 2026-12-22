# Primjena mjerila (Apply Scale) na SVE objekte svih scena datoteke - veličina u svijetu ostaje ista, mjerilo postaje 1.
# Za razliku od Ctrl+A ovo čuva animacije: ključevi i driveri položaja/mjerila djece skaliranih roditelja se preračunaju,
# Follow Path i Track To ostaju. Mreže dobiju mjerilo u vrhove (i modifikator Bevel širinu); krivulje u točke, extrude
# i bevel; prazni objekti veličinu prikaza. Iznimke (ostaju s mjerilom, ispiše ih):
#  - instance kolekcija (stabla) - mjerilo je dio instance; ako sve instance jedne kolekcije imaju isto mjerilo,
#    ono se upiše u samu kolekciju (npr. pribadače) pa instance dobiju 1
#  - kamere (mjerilo kamere ne utječe na sliku - postavi se 1)
#  - objekti kojima je mjerilo animirano (npr. Lok_Tijelo, para) - animacija mjerila ostaje ista, faktor roditelja
#    ide u njihove podatke i djecu
#  - krivulja s nejednakim mjerilom i bevelom (Trag): upiše se jednaki dio, ostatak ostaje (bevel ne može biti spljošten)
# blender -b X.blend --python primijeni_mjerilo.py       (sprema datoteku; usporedba: snimka_svijeta.py prije/poslije)
import bpy
from mathutils import Matrix, Vector

I3 = Matrix.Identity(3)
EPS = 1e-5

def je_I(m, e=EPS):
    n = len(m)
    return all(abs(m[i][j] - (1.0 if i == j else 0.0)) < e for i in range(n) for j in range(n))

def jednako(m, e=1e-4):
    """m (3x3) = u * I ? vrati u ili None"""
    u = m[0][0]
    if abs(u) < 1e-12: return None
    return u if all(abs(m[i][j] - (u if i == j else 0.0)) < e * abs(u) for i in range(3) for j in range(3)) else None

def kanali(o):
    """animirani / drivani kanali objekta: {'location', 'scale', ...}"""
    out = set(); ad = o.animation_data
    if not ad: return out
    if ad.action:
        for f in fkrivulje(o): out.add(f.data_path)
    for d in ad.drivers: out.add(d.data_path)
    return out

def fkrivulje(o):
    ad = o.animation_data
    if not ad or not ad.action: return []
    act = ad.action; out = []
    for l in act.layers:
        for s in l.strips:
            cb = s.channelbag(ad.action_slot) if ad.action_slot else None
            if cb: out += list(cb.fcurves)
    return out

objekti = {o for s in bpy.data.scenes for o in s.objects}
def dubina(o):
    d = 0
    while o.parent: o = o.parent; d += 1
    return d
redom = sorted(objekti, key=lambda o: (dubina(o), o.name))

G = {}          # linearni dio koji je "upisan" u lokalni okvir objekta (djeca ga dobiju kao Gp)
plan = {}       # o -> dict
upozorenja = []

for o in redom:
    Gp = G.get(o.parent, I3) if o.parent else I3
    if o.parent and o.parent_type != "OBJECT" and not je_I(Gp):
        upozorenja.append(f"{o.name}: roditelj tipa {o.parent_type} sa skaliranim roditeljem - preskočeno")
        G[o] = I3; continue
    kan = kanali(o)
    anim_loc = "location" in kan
    anim_sc = "scale" in kan or "delta_scale" in kan
    p = {"Gp": Gp}
    if anim_loc or anim_sc:
        s = jednako(Gp)
        if s is None or not je_I(o.matrix_parent_inverse):
            upozorenja.append(f"{o.name}: animiran, a roditelj nije jednako skaliran ili ima parent inverse - preskočeno")
            G[o] = I3; continue
        p["vrsta"] = "anim"; p["s"] = s
        if anim_sc: Go = Matrix.Diagonal(Vector((s, s, s)))     # animirano mjerilo ostaje kakvo jest, s ide u podatke/djecu
        else: Go = Matrix.Diagonal(Vector(o.scale) * s)
        p["anim_sc"] = anim_sc
    else:
        M = Gp.to_4x4() @ o.matrix_parent_inverse @ o.matrix_basis
        loc, rot, sc = M.decompose()
        TR = Matrix.LocRotScale(loc, rot, None)
        Go = (TR.inverted() @ M).to_3x3()
        p["vrsta"] = "stat"; p["TR"] = TR; p["M"] = M
    p["Go"] = Go
    if je_I(Gp) and je_I(Go):
        G[o] = I3; continue
    # što objekt može primiti
    if o.instance_type == "COLLECTION" and o.instance_collection:
        p["inst"] = True; G[o] = I3                      # mjerilo ostaje na instanci
    elif o.type == "MESH":
        G[o] = Go
        if o.modifiers and jednako(Go) is None:
            p["primijeni_mod"] = True
    elif o.type == "CURVE":
        u = jednako(Go)
        if u is None:
            d = [Go[i][i] for i in range(3)]
            diag = all(abs(Go[i][j]) < 1e-6 * max(map(abs, d)) for i in range(3) for j in range(3) if i != j)
            if not diag:
                upozorenja.append(f"{o.name}: krivulja s kosim mjerilom - preskočeno"); G[o] = I3; continue
            u = max(d, key=abs)
            p["ostatak"] = Vector([x / u for x in d])
        p["u"] = u; G[o] = Matrix.Diagonal(Vector((u, u, u)))
    elif o.type == "EMPTY":
        G[o] = Go
    elif o.type == "CAMERA":
        G[o] = Go; p["kamera"] = True
    else:
        upozorenja.append(f"{o.name}: tip {o.type} - mjerilo ostaje na objektu"); p["zadrzi"] = True; G[o] = I3
    plan[o] = p

# 1) modifikatori koji ne podnose nejednako mjerilo: mreža iz evaluiranog stanja (prije ikakve promjene)
dg = bpy.context.evaluated_depsgraph_get()
nove_mreze = {}
for o, p in plan.items():
    if p.get("primijeni_mod"):
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        nove_mreze[o] = me

def skaliraj_fkrivulju(f, s):
    for k in f.keyframe_points:
        k.co[1] *= s; k.handle_left[1] *= s; k.handle_right[1] *= s

def skaliraj_driver(d, s):
    if d.driver.type == "SCRIPTED": d.driver.expression = f"({d.driver.expression})*{s:.9g}"
    else: upozorenja.append(f"driver {d.data_path} tipa {d.driver.type} - nije skaliran")

akcije_kopirane = set()
for o in redom:
    p = plan.get(o)
    if not p: continue
    Go = p["Go"]
    # transformacija objekta
    if p["vrsta"] == "anim":
        s = p["s"]
        ad = o.animation_data
        if ad and ad.action and ad.action.users > 1 and ad.action not in akcije_kopirane:
            ad.action = ad.action.copy(); akcije_kopirane.add(ad.action)
        o.location = Vector(o.location) * s
        for f in fkrivulje(o):
            if f.data_path == "location": skaliraj_fkrivulju(f, s)
        if ad:
            for d in ad.drivers:
                if d.data_path == "location": skaliraj_driver(d, s)
        if p["anim_sc"]: pass
        elif not p.get("inst") and not p.get("zadrzi"): o.scale = (1, 1, 1)
    else:
        o.matrix_parent_inverse = Matrix.Identity(4)
        if p.get("inst") or p.get("zadrzi"): o.matrix_basis = p["M"]
        else: o.matrix_basis = p["TR"]
    # upis u podatke
    if p.get("inst") or p.get("zadrzi") or p.get("kamera"):
        continue
    if o.type == "MESH" and not je_I(Go):
        if o in nove_mreze:
            o.data = nove_mreze[o]; o.modifiers.clear()
        elif o.data.users > 1:
            o.data = o.data.copy()
        o.data.transform(Go.to_4x4(), shape_keys=True)
        if Go.determinant() < 0: o.data.flip_normals()
        o.data.update()
        u = jednako(Go)
        if u:
            for m in o.modifiers:
                if m.type == "BEVEL" and m.offset_type != "PERCENT": m.width *= abs(u)
                elif m.type == "SOLIDIFY": m.thickness *= u
                elif m.type == "WELD": m.merge_threshold *= abs(u)
                elif m.type == "DISPLACE": m.strength *= u
                elif m.type == "ARRAY": m.constant_offset_displace = Vector(m.constant_offset_displace) * u
    elif o.type == "CURVE":
        u = p["u"]
        if o.data.users > 1: o.data = o.data.copy()
        e0, b0 = o.data.extrude, o.data.bevel_depth
        radijusi = [[p.radius for p in (sp.bezier_points if sp.type == "BEZIER" else sp.points)] for sp in o.data.splines]
        o.data.transform(Matrix.Diagonal(Vector((u, u, u, 1.0))))
        for sp, rr in zip(o.data.splines, radijusi):                                   # transform skalira i radijus točaka - vrati
            for pt, r in zip(sp.bezier_points if sp.type == "BEZIER" else sp.points, rr): pt.radius = r
        if abs(o.data.extrude - e0) < 1e-12 and abs(o.data.bevel_depth - b0) < 1e-12:   # Blender ih (ne) skalira sam
            o.data.extrude *= abs(u); o.data.bevel_depth *= abs(u); o.data.offset *= u
        if "ostatak" in p: o.scale = p["ostatak"]; upozorenja.append(f"{o.name}: krivulja - ostaje mjerilo {tuple(round(x, 4) for x in p['ostatak'])}")
    elif o.type == "EMPTY":
        o.empty_display_size *= max(abs(Go[i][i]) for i in range(3))

# 2) kolekcije instanci: ako sve instance imaju isto jednako mjerilo k != 1, upiši ga u kolekciju
def obradi_kolekciju(kol, k):
    Kk = Matrix.Diagonal(Vector((k, k, k, 1.0)))
    for o in sorted(kol.all_objects, key=dubina):          # i korijeni (oko ishodišta kolekcije) i djeca: koordinate x k
        M = Kk @ o.matrix_parent_inverse @ o.matrix_basis
        loc, rot, sc = M.decompose(); TR = Matrix.LocRotScale(loc, rot, None); Go = (TR.inverted() @ M).to_3x3()
        o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = TR
        if o.type == "MESH":
            if o.data.users > 1: o.data = o.data.copy()
            o.data.transform(Go.to_4x4()); o.data.update()
            for m in o.modifiers:
                if m.type == "BEVEL" and m.offset_type != "PERCENT": m.width *= k
        elif o.type == "EMPTY": o.empty_display_size *= k
    kol.instance_offset = Vector(kol.instance_offset) * k

instance = {}
for o in objekti:
    if o.instance_type == "COLLECTION" and o.instance_collection:
        instance.setdefault(o.instance_collection, []).append(o)
for kol, insts in instance.items():
    sc = [tuple(round(x, 5) for x in o.matrix_basis.to_scale()) for o in insts]
    k = sc[0][0]
    if len(set(sc)) == 1 and abs(sc[0][0] - sc[0][1]) < 1e-5 and abs(sc[0][0] - sc[0][2]) < 1e-5 and abs(k - 1) > 1e-3:
        drugi = [x for x in bpy.data.objects if x.instance_collection == kol and x not in insts]
        if not drugi:
            obradi_kolekciju(kol, k)
            for o in insts:
                l, r, s = o.matrix_basis.decompose(); o.matrix_basis = Matrix.LocRotScale(l, r, None)
            print("MJ kolekcija", kol.name, "mjerilo", k, "upisano,", len(insts), "instanci")
            continue
    raspon = sorted(set(round(x[0], 3) for x in sc))
    upozorenja.append(f"instance {kol.name} ({len(insts)}): mjerilo ostaje {raspon[0]}..{raspon[-1]}")

# 3) materijali koji ovise o lokalnim koordinatama objekta (Object koordinate) - samo upozorenje
promijenjeni = {o for o, p in plan.items() if not je_I(G.get(o, I3)) and o.type in ("MESH", "CURVE")}
mats = {m for o in promijenjeni for m in getattr(o.data, "materials", []) if m and m.node_tree}
for m in mats:
    for n in m.node_tree.nodes:
        if n.bl_idname == "ShaderNodeTexCoord" and n.outputs["Object"].is_linked:
            upozorenja.append(f"materijal {m.name}: koristi Object koordinate (uzorak će biti drugačije veličine)")

for s in bpy.data.scenes: s["mjerilo_primijenjeno"] = 1
bpy.data.orphans_purge(do_recursive=True)
for u in upozorenja: print("MJ upozorenje", u)
print("MJ gotovo: promijenjeno", len(plan), "objekata")
bpy.ops.wm.save_mainfile()

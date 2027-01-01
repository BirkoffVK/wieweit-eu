# clean_epizoda.py -- drugi prolaz: od EP .blend napravi <ime>_clean.blend u Video-Out-clean
# Ostaju: likovi (Lik3_*), aktivni predmeti (svoji materijali), predmeti u koje lik gleda (bijelo),
# jedna ravna bijela ploha; sve ostalo van. Jedna kamera bez rezova prati radnju i izraze lica.
# Pokretanje: blender -b Video-Out-blender/EPNN_*.blend --python clean_epizoda.py -- EPNN
import bpy, sys, os, re, math
from mathutils import Vector, Matrix

EP = sys.argv[sys.argv.index("--") + 1]
OUT = os.path.normpath(os.path.join(os.path.dirname(bpy.data.filepath), "..", "Video-Out-clean"))
scn = bpy.context.scene

# --- popis po epizodi: (kolekcija kita, koliko najbližih likovima, aktivno) i imena objekata (ime, aktivno) ---
# objekti s prefiksom EPNN_ su aktivni, osim onih u BIJELO
BLIZU = {
    "EP02": [("VL_Sjedalo2", 2, True), ("VL_Stolic", 1, True)],
    "EP03": [("BU_Stup", 1, True), ("BU_Sjedalo2_BezStupa", 1, True)],
    "EP04": [("UR_RadniStol", 1, True), ("UR_Racunalo", 1, True), ("UR_Stolica", 1, True)],
    "EP05": [("UL_TeglaGrm", 1, False)],
    "EP07": [],
    "EP08": [("KO_Klupa", 1, True), ("PK_Fontana", 1, True), ("PK_Fontana_Suha", 1, True)],
    "EP09": [("VL_Sjedalo2", 1, True)],
    "EP10": [("AE_Salter", 1, True)],
    "EP11": [("UL_Prijelaz", 1, True), ("UL_Stanica", 1, True), ("KO_Klupa", 1, True), ("UL_Cesta", 2, False)],
    "EP12": [("DB_TVKomoda", 1, True), ("DB_Fotelja", 1, True), ("DB_Kauc", 1, True), ("DB_Lampa", 1, True)],
    "EP16": [("KO_Kolosijek", 2, False)],
    # EP20: stolić je lokalna kopija EP20_Stolic (bez zdjele s voćem, 20. 12.) - aktivna po prefiksu
    "EP21": [("DB_Stolic", 1, True)],
}
IMENA = {
    "EP04": [("I_UR_PolicaZid", False)],
    "EP09": [("I_VL_Stjenka", False), ("I_VL_KoferiPolica_1", False), ("I_VL_KoferiPolica_2", False)],
    "EP11": [("Autobus", True)],
    "EP14": [("I_KU_Sank", True)],
    "EP23": [("I_DB_Lampa", True), ("I_DB_ZidDesno_Akcent", False)],
}
BIJELO = {"EP17": ["EP17_Stup", "EP17_Zid"], "EP20": ["EP20_Zid"], "EP21": ["EP21_Zid"]}

likovi_kol = [c for c in bpy.data.collections if c.name.startswith("Lik3_")]
likovi = set()
for c in likovi_kol:
    likovi |= set(c.all_objects)
rigovi = [o for o in likovi if o.type == 'ARMATURE' and re.match(r"L3_\d+_RIG$", o.name)]

def potomci(o):
    r = [o]
    for ch in o.children:
        r += potomci(ch)
    return r

def bbox_svijet(o):
    """kutovi u svijetu; za instancu kolekcije kutovi svih mreža u njoj"""
    if o.type == 'EMPTY' and o.instance_type == 'COLLECTION' and o.instance_collection:
        ic = o.instance_collection
        m0 = o.matrix_world @ Matrix.Translation(-ic.instance_offset)
        pts = []
        for x in ic.all_objects:
            if x.type in ('MESH', 'CURVE', 'FONT'):
                pts += [m0 @ x.matrix_world @ Vector(c) for c in x.bound_box]
        return pts
    if o.type in ('MESH', 'CURVE', 'FONT'):
        return [o.matrix_world @ Vector(c) for c in o.bound_box]
    return []

# --- točke putanje likova (za „najbliže") ---
f0, f1 = scn.frame_start, scn.frame_end
put = []
for f in range(f0, f1 + 1, 6):
    scn.frame_set(f)
    for r in rigovi:
        put.append(r.matrix_world @ r.pose.bones[0].head)

def udaljenost_2d(o):
    pts = bbox_svijet(o) or [o.matrix_world.translation]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts)))
    best = 1e9
    for p in put:
        dx = max(lo.x - p.x, 0, p.x - hi.x); dy = max(lo.y - p.y, 0, p.y - hi.y)
        best = min(best, math.hypot(dx, dy))
    return best

aktivni, bijeli = set(), set()
for o in scn.objects:
    if o.name.startswith(EP + "_") and o.type not in ('CAMERA', 'LIGHT'):
        (bijeli if o.name in BIJELO.get(EP, []) else aktivni).add(o)
    elif o.animation_data and o.type in ('MESH', 'EMPTY') and not o.name.startswith(("I_", "SC", "CAM", "KT_")) and o not in likovi \
            and udaljenost_2d(o) < 3.0:
        aktivni.add(o)                                              # predmet koji se kreće uz likove
for ime, akt in IMENA.get(EP, []):
    o = scn.objects.get(ime)
    if o:
        (aktivni if akt else bijeli).add(o)
# predmeti koje skripta epizode koristi po imenu (O["I_..."]) - to su objekti s kojima lik radi
import glob
skripta = glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ep%s_*.py" % EP[2:]))
iz_skripte = set()
for sp in skripta:
    txt = open(sp, encoding="utf-8").read()
    iz_skripte |= set(re.findall(r'(?:O|objects)\["((?:I_[^"]+)|Autobus)"\]', txt))
pasivne_kol = {kol for kol, n, akt in BLIZU.get(EP, []) if not akt}
pasivna_imena = {ime for ime, akt in IMENA.get(EP, []) if not akt}
koristene_kol = set()
for ime in iz_skripte:
    o = scn.objects.get(ime)
    if not o:
        continue
    kol = o.instance_collection.name if o.instance_collection else ""
    koristene_kol.add(kol)
    (bijeli if (kol in pasivne_kol or ime in pasivna_imena) else aktivni).add(o)
for kol, n, akt in BLIZU.get(EP, []):
    if kol in koristene_kol:
        continue
    kand =[o for o in scn.objects if o.type == 'EMPTY' and o.instance_collection and o.instance_collection.name == kol]
    kand.sort(key=udaljenost_2d)
    for o in kand[:n]:
        (aktivni if akt else bijeli).add(o)

# pratioci zadržanih (npr. I_UL_Salica.002_Tanjuric uz šalicu)
for o in list(scn.objects):
    for k in list(aktivni) + list(bijeli):
        if o.name.startswith(k.name + "_"):
            (aktivni if k in aktivni else bijeli).add(o)
            break

# zadržani: likovi, gornji skupovi, njihovi potomci, predmeti vezani na likove, svjetla
zadrzi = set(likovi)
for o in list(aktivni) + list(bijeli):
    for p in potomci(o):
        zadrzi.add(p)
        if p not in bijeli:
            aktivni.add(p)
for o in scn.objects:
    if o.type == 'LIGHT':
        zadrzi.add(o)
    p = o.parent
    while p:
        if p in likovi:
            zadrzi.add(o); aktivni.add(o); break
        p = p.parent
# preci zadržanih ostaju (inače skok transformacije), ali se ne renderiraju
preci = set()
for o in list(zadrzi):
    p = o.parent
    while p:
        if p not in zadrzi:
            preci.add(p)
        p = p.parent
# objekti kolekcija koje zadržani instanciraju se ne brišu
zasticeni = set()
for o in zadrzi:
    if o.instance_collection:
        zasticeni |= set(o.instance_collection.all_objects)

# --- ploha: ispod nogu likova i dna zadržanih predmeta (sličica 1) ---
scn.frame_set(f0)
dg = bpy.context.evaluated_depsgraph_get()
noge = []
for f in range(f0, f1 + 1, 12):                                    # stopala dotaknu pod barem u hodu
    scn.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    for o in likovi:
        if o.type == 'MESH' and not o.hide_render:
            e = o.evaluated_get(dg)
            noge.append(min((o.matrix_world @ Vector(c)).z for c in e.bound_box))
scn.frame_set(f0)
z_noge = min(noge) if noge else 0.0
dna = [z_noge]
for o in aktivni | bijeli:
    if o not in likovi:
        pts = bbox_svijet(o)
        if pts:
            z = min(p.z for p in pts)
            if z_noge - 0.15 < z < z_noge:                  # predmet na podu (npr. traka) ne smije biti ispod plohe
                dna.append(z)
z_plohe = min(dna) - 0.003
PLOHA_Z = {"EP32": -0.005, "EP27": 0.104}                                # 20. 12.: peron - ploha na tlu ispod kolosijeka, rub perona ostaje vidljiv; 29. 12.: EP27 pod na pločniku (likovi su lebdjeli 12 cm)
z_plohe = PLOHA_Z.get(EP, z_plohe)

# izbačeno iz čiste scene na Kresimirov zahtjev (20. 12.: EP04 bez police i lokomotive)
IZBACI = {"EP04": ["EP04_Lokomotiva", "I_UR_PolicaZid"]}
for ime_ in IZBACI.get(EP, []):
    for o in [o for o in zadrzi | aktivni | bijeli if o.name == ime_ or o.name.startswith(ime_ + "_")]:
        for x in set(potomci(o)):
            zadrzi.discard(x); aktivni.discard(x); bijeli.discard(x)

# --- brisanje ostalog ---
for o in list(scn.objects):
    if o in zadrzi or o in zasticeni or o.name in ("CAM_EP04_1_Bocno", "CAM_EP11_0_Cijela", "CAM_EP14_0_Cijela", "CAM_EP16_9x16", "CAM_EP16_Cilj", "CAM_EP17_9x16_B_Trake", "CAM_EP20_9x16_Dvojac", "CAM_EP21_9x16") or re.match(r"CAM_EP(2[5-9]|3[0-3])_9x16$", o.name):   # referentne kamere (REF_KAM), EP16 kamera s ciljem
        continue
    if o in preci:
        o.hide_render = True
        continue
    bpy.data.objects.remove(o, do_unlink=True)
for m in list(scn.timeline_markers):
    scn.timeline_markers.remove(m)

# --- bijeli materijal ---
bijelo = bpy.data.materials.new("EP_Bijelo")
bijelo.use_nodes = True
bsdf = bijelo.node_tree.nodes.get("Principled BSDF")
bsdf.inputs["Base Color"].default_value = (0.9, 0.9, 0.9, 1.0)
bsdf.inputs["Roughness"].default_value = 0.6
bijelo.diffuse_color = (0.9, 0.9, 0.9, 1.0)

def obojaj(o):
    if o.type not in ('MESH', 'CURVE', 'FONT') or o.data is None:
        return
    if o.data.library or o.data.users > 1:
        o.data = o.data.copy()
    if not o.material_slots:
        o.data.materials.append(bijelo)
    for s in o.material_slots:
        s.link = 'DATA'
    for i in range(len(o.data.materials)):
        o.data.materials[i] = bijelo

def u_stvarne(o, m=None):
    """instancu kolekcije pretvori u stvarne (lokalne) objekte da im se može dati bijeli materijal"""
    ic = o.instance_collection
    m0 = (m if m is not None else o.matrix_world) @ Matrix.Translation(-ic.instance_offset)
    novi = []
    for x in ic.all_objects:
        if x.type == 'EMPTY' and x.instance_type == 'COLLECTION' and x.instance_collection:
            novi += u_stvarne(x, m0 @ x.matrix_world)
        elif x.type in ('MESH', 'CURVE', 'FONT') and x.data:
            n = bpy.data.objects.new(o.name + "_" + x.name, x.data)
            n.matrix_world = m0 @ x.matrix_world
            scn.collection.objects.link(n)
            novi.append(n)
    if m is None:
        o.instance_type = 'NONE'
    return novi

red = [o for o in bijeli]
while red:
    o = red.pop()
    if o.type == 'EMPTY' and o.instance_type == 'COLLECTION' and o.instance_collection:
        red += u_stvarne(o)
    else:
        obojaj(o)

bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, z_plohe))
ploha = bpy.context.active_object
ploha.name = EP + "_Clean_Ploha"
ploha.data.materials.append(bijelo)

w = scn.world or bpy.data.worlds.new("Svijet")
scn.world = w
w.use_nodes = True
bg = w.node_tree.nodes.get("Background")
if bg:
    for l in list(bg.inputs["Color"].links):
        w.node_tree.links.remove(l)
    bg.inputs["Color"].default_value = (0.9, 0.9, 0.9, 1.0)
    bg.inputs["Strength"].default_value = 1.0

# --- kamera bez rezova ---
REF_KAM = {"EP04": "CAM_EP04_1_Bocno", "EP11": "CAM_EP11_0_Cijela", "EP14": "CAM_EP14_0_Cijela"}       # smjer kamere: sa strane
# epizode u kojima ostaje ručno postavljena mirna kamera (cijela priča u kadru)
ZADRZI = {"EP14"}                                                       # (EP11 20. 12.: opet prati likove, lica u portretu)
# 20. 12.: epizode u kojima ostaje kamera iz skripte epizode sa svom animacijom (zum, cilj) - EP16 v2 (lice u 3/4, zum na namig)
ZADRZI_ANIM = {"EP16": "CAM_EP16_9x16", "EP17": "CAM_EP17_9x16_B_Trake", "EP20": "CAM_EP20_9x16_Dvojac", "EP21": "CAM_EP21_9x16"}
ZADRZI_ANIM.update({"EP%d" % n: "CAM_EP%d_9x16" % n for n in range(25, 34)})   # 20. 12.: krug 2 (priče 25-33), mirna kamera iz skripte
stare = [o for o in scn.objects if o.type == 'CAMERA']
ref = scn.objects.get(REF_KAM.get(EP, "")) or (scn.camera if scn.camera in stare else (stare[0] if stare else None))
if ref:
    d = (ref.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
else:
    d = Vector((0, 1, -0.3)).normalized()
az = math.atan2(d.y, d.x)
nag = max(math.radians(-30), min(math.radians(-6), math.asin(max(-1, min(1, d.z)))))
# ručno zadan smjer kamere (azimut, nagib u stupnjevima) po Kresimirovoj slici
REF_SMJER = {"EP09": (80.0, -8.0), "EP14": (-90.0, -10.0)}                                   # 20. 12.: sprijeda preko hodnika prema prozoru, oba lica
if EP in REF_SMJER:
    az, nag = (math.radians(v) for v in REF_SMJER[EP])
NAGIB = {"EP13": -12.0}                                               # 20. 12.: niža kamera - lik i koš stanu od početka
if EP in NAGIB:
    nag = math.radians(NAGIB[EP])
d = Vector((math.cos(nag) * math.cos(az), math.cos(nag) * math.sin(az), math.sin(nag)))
ref_loc = ref.matrix_world.translation.copy() if ref else None
ref_mat = ref.matrix_world.copy() if ref else None; ref_lens = ref.data.lens if ref else 35.0
for o in stare:
    if ZADRZI_ANIM.get(EP) == o.name: continue
    bpy.data.objects.remove(o, do_unlink=True)

# mirna kamera na početku: s mjesta originalne kamere pomaknuta natrag, dok lik ne izađe iz scene
# EP: (lik koji izlazi, metara natrag)
MIRNO = {"EP05": ("L3_127_RIG", 1.0)}
LENS = {"EP05": 24.0}.get(EP, 35.0)
cd = bpy.data.cameras.new(EP + "_Clean"); cd.lens = LENS; cd.clip_start = 0.05; cd.clip_end = 2000
cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24.0
kam = bpy.data.objects.new("CAM_" + EP + "_Clean", cd)
scn.collection.objects.link(kam)
scn.camera = kam
scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
tan_v = 12.0 / LENS
tan_h = tan_v * 1080 / 1920
desno = d.cross(Vector((0, 0, 1))).normalized()
gore = desno.cross(d).normalized()

def lice_stanje(r):
    v = []
    for b in ("kapak_L", "kapak_R", "obrva_L", "obrva_R"):
        pb = r.pose.bones.get(b)
        if pb:
            v += list(pb.location) + list(pb.rotation_euler) + list(pb.scale)
    us = bpy.data.objects.get(r.get("usta", "")) if r.get("usta") else None
    if us and us.data and us.data.shape_keys:
        v += [k.value for k in us.data.shape_keys.key_blocks]
    P = r.name[:-3]
    for s in ("L", "R"):
        u = bpy.data.objects.get(P + "uho_" + s)
        if u:
            v += list(u.rotation_quaternion)
    return v

predmeti = [o for o in (aktivni | bijeli) if o.name in scn.objects and o not in likovi and o.type != 'LIGHT']
N = f1 - f0 + 1
siroko, usko, izraz = [], [], []
proslo = {}
vidljiv = {}                                                         # rig -> zadnja sličica (indeks) u kojoj se vidi
lica = []                                                            # (smjer lica, težina) po sličici i liku
for i, f in enumerate(range(f0, f1 + 1)):
    scn.frame_set(f)
    pts, glave, akt = [], [], []
    for r in rigovi:
        P = r.name[:-3]
        oko = [bpy.data.objects.get(P + "oko_" + s) for s in ("L", "R")]
        tijelo = [x for x in r.children if x.type == 'MESH']
        if tijelo and all(x.hide_render for x in tijelo):
            continue
        vidljiv[r.name] = i
        kosti = [r.matrix_world @ pb.head for pb in r.pose.bones] + [r.matrix_world @ pb.tail for pb in r.pose.bones]
        pts += kosti
        oc = (oko[0].matrix_world.translation + oko[1].matrix_world.translation) / 2 if all(oko) else max(kosti, key=lambda p: p.z)
        h = max(0.5, oc.z - min(p.z for p in kosti))
        pts.append(oc + Vector((0, 0, 0.25 * h)))
        st = lice_stanje(r)
        if r.name in proslo and any(abs(a - b) > 1e-4 for a, b in zip(st, proslo[r.name])):
            akt.append(r.name)
        proslo[r.name] = st
        glave.append((r.name, oc, h))
        gl = r.pose.bones.get("glava")
        if gl:                                                       # smjer lica: od glave prema očima
            nap = oc - r.matrix_world @ gl.head; nap.z = 0
            if nap.length > 1e-4:
                lica.append((nap.normalized(), 1.0))
    for o in predmeti:
        bp = bbox_svijet(o)
        if not bp:
            continue
        lo = Vector((min(p.x for p in bp), min(p.y for p in bp), min(p.z for p in bp)))
        hi = Vector((max(p.x for p in bp), max(p.y for p in bp), max(p.z for p in bp)))
        if (hi - lo).length > 12:
            continue
        c = (lo + hi) / 2
        if glave and min(math.hypot(c.x - g[1].x, c.y - g[1].y) for g in glave) > 6:
            continue
        pts += bp
    siroko.append(pts)
    usko.append(glave)
    izraz.append(akt)

# 20. 12. (Kresimir): lice lika se u pravilu uvijek vidi - smjer kamere (±90° od originalne) u kojem su lica
# najviše okrenuta kameri; epizode s ručno zadanim smjerom ostaju kako jesu
FIKSNO = {"EP04", "EP05", "EP06", "EP07", "EP09", "EP11", "EP14"}
if EP not in FIKSNO and lica:
    najbolje, az_b = -1.0, az
    for kk in range(-12, 13):
        a = az + math.radians(15 * kk)
        prema_kameri = Vector((-math.cos(a), -math.sin(a), 0))
        sc = sum(w8 * max(0.0, f.dot(prema_kameri)) for f, w8 in lica) * (1 - 0.15 * abs(kk) / 12)
        if sc > najbolje:
            najbolje, az_b = sc, a
    az = az_b
    d = Vector((math.cos(nag) * math.cos(az), math.cos(nag) * math.sin(az), math.sin(nag)))
    desno = d.cross(Vector((0, 0, 1))).normalized()
    gore = desno.cross(d).normalized()

def okvir(pts, mv=0.7, mh=0.85):
    if not pts:
        return None
    c = sum(pts, Vector()) / len(pts)
    xs = [(p - c).dot(desno) for p in pts]; ys = [(p - c).dot(gore) for p in pts]
    c = c + desno * (max(xs) + min(xs)) / 2 + gore * (max(ys) + min(ys)) / 2
    D = 1.2
    for p in pts:
        q = p - c
        x, y, z = abs(q.dot(desno)), abs(q.dot(gore)), q.dot(d)
        D = max(D, x / (tan_h * mh) + z, y / (tan_v * mv) + z)
    return c, D

# težina izraza: prozor ±12 sličica oko promjena lica
tez = [0.0] * N
for i in range(N):
    if izraz[i]:
        for j in range(max(0, i - 12), min(N, i + 13)):
            tez[j] = max(tez[j], 1.0 - abs(j - i) / 13.0)
cs, Ds = [], []
zadnji = None
for i in range(N):
    s = okvir(siroko[i]) or zadnji or (Vector(), 5.0)
    zadnji = s
    c, D = s
    if tez[i] > 0:
        imena = set(n for k in range(max(0, i - 12), min(N, i + 13)) for n in izraz[k])
        gl = [g for g in usko[i] if g[0] in imena] or usko[i]
        gp = []
        for _, oc, h in gl:
            for dx in (-0.3, 0.3):
                for dz in (-0.45, 0.25):
                    gp.append(oc + desno * dx * h + Vector((0, 0, dz * h)))
        u = okvir(gp)
        if u:
            uc, uD = u
            uD = max(uD, 0.55 * D)
            w8 = tez[i]
            c = c.lerp(uc, w8 * 0.7)
            D = D + (uD - D) * w8
    cs.append(c); Ds.append(D)

if EP in MIRNO and ref_loc is not None:
    rig_ime, natrag = MIRNO[EP]
    iF = vidljiv.get(rig_ime, 0)
    poz = ref_loc - d * natrag
    PRIJELAZ = 36
    for i in range(N):
        if i <= iF:
            w8 = 1.0
        elif i <= iF + PRIJELAZ:
            t = (i - iF) / PRIJELAZ; w8 = 1.0 - t * t * (3 - 2 * t)
        else:
            break
        auto = cs[i] - d * Ds[i]
        p = poz.lerp(auto, 1.0 - w8)
        Ds[i] = 3.0; cs[i] = p + d * 3.0

def glatko(v, s=8):
    out = []
    for i in range(len(v)):
        acc, ws = None, 0.0
        for j in range(max(0, i - 3 * s), min(len(v), i + 3 * s + 1)):
            w8 = math.exp(-((j - i) ** 2) / (2 * s * s))
            acc = v[j] * w8 if acc is None else acc + v[j] * w8
            ws += w8
        out.append(acc / ws)
    return out

cs = glatko(cs); Ds = glatko(Ds)
# mirna kamera: jedan pogled koji obuhvati cijelu radnju (20. 12.: EP04 po Kresimirovoj slici)
MIRNA = {"EP04", "EP14"}                                         # EP14 v3: sa strane šanka, mali desno, oba lica
if EP in MIRNA:
    c_sr = sum(cs, Vector()) / len(cs); cs = [c_sr] * len(cs); Ds = [max(Ds) * 1.05] * len(Ds)
# mirna kamera na početnom postavu (20. 12.: EP12 - početni kadar odgovara do kraja)
POCETNA = {"EP12"}
if EP in POCETNA:
    cs = [cs[0]] * len(cs); Ds = [Ds[0]] * len(Ds)
# 20. 12. (Kresimir, EP13): točka fokusa uvijek na pola puta između lika i rekvizita; kamera se samo pomiče,
# zum gotovo stalan (bez skakanja)
SREDINA = {"EP13": ("L3_100", "EP13_Kos")}
if EP in SREDINA:
    lk_, pr_ = SREDINA[EP]; po_ = scn.objects[pr_]; oc_ = scn.objects[lk_ + "_ANCHOR_eyes"]
    mid_ = []
    for f in range(f0, f1 + 1):
        scn.frame_set(f)
        a_ = oc_.matrix_world.translation.copy(); a_.z = z_plohe + (a_.z - z_plohe) * 0.55
        mid_.append((a_ + po_.matrix_world.translation + Vector((0, 0, 0.12))) / 2)
    D0_ = max(Ds[:24]) * 1.08
    Ds = glatko([0.75 * D0_ + 0.25 * x for x in Ds], 24); cs = glatko(mid_, 10)
kam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
for i, f in enumerate(range(f0, f1 + 1)):
    kam.location = cs[i] - d * Ds[i]
    kam.keyframe_insert("location", frame=f)
if EP in ZADRZI and ref_mat is not None:
    kam.animation_data_clear(); kam.matrix_world = ref_mat; cd.lens = ref_lens
if EP in ZADRZI_ANIM and scn.objects.get(ZADRZI_ANIM[EP]):
    scn.camera = scn.objects[ZADRZI_ANIM[EP]]; bpy.data.objects.remove(kam, do_unlink=True); kam = scn.camera
scn.frame_set(f0)

# 20. 12. (Kresimir): svaki lik mora imati obrve (bez njih nema emocije). Lik3 ima kost obrva_L/R i sidrište, ali ne i
# obrvu; ovdje se dodaje tanka zakrivljena obrva na kost (prati obrve() iz emocija). Za LKU/Unity ide u sprint.
import bmesh
def _obrva_mesh(ime, w, h, dub):
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); n = 6; red = []
    for i in range(n + 1):
        x = -w / 2 + w * i / n; y = 0.25 * h * (1 - (2 * i / n - 1) ** 2)          # blagi luk
        red.append([bm.verts.new((x, y + dy, dz)) for dy, dz in ((-h / 2, 0), (h / 2, 0), (h / 2, dub), (-h / 2, dub))])
    for i in range(n):
        a, b = red[i], red[i + 1]
        for j in range(4):
            bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]))
    bm.faces.new(red[0][::-1]); bm.faces.new(red[-1])
    bm.normal_update(); bm.to_mesh(me); bm.free(); return me
mat_obrva = bpy.data.materials.get("EP_Obrva") or bpy.data.materials.new("EP_Obrva")
mat_obrva.use_nodes = True; mat_obrva.diffuse_color = (0.12, 0.08, 0.05, 1.0)
mat_obrva.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.12, 0.08, 0.05, 1.0)
mat_obrva.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.7
scn.frame_set(f0)
for r in [o for o in scn.objects if o.type == 'ARMATURE' and o.name.startswith("L3_") and o.name.endswith("_RIG")]:
    n = r.name[3:-4]
    for s in "LR":
        if ("obrva_" + s) not in r.pose.bones or scn.objects.get("L3_%s_obrva_%s" % (n, s)):
            continue
        oko = scn.objects.get("L3_%s_oko_%s" % (n, s))
        w = (oko.dimensions.x * 1.15) if oko else 0.07
        me = _obrva_mesh("L3_%s_obrva_%s" % (n, s), w, w * 0.2, w * 0.17); me.materials.append(mat_obrva)
        ob = bpy.data.objects.new(me.name, me)
        kol = bpy.data.collections.get("Lik3_" + n) or scn.collection
        kol.objects.link(ob)
        ob.parent = r; ob.parent_type = 'BONE'; ob.parent_bone = "obrva_" + s
        ob.matrix_world = r.matrix_world @ r.pose.bones["obrva_" + s].matrix @ Matrix.Translation((0, 0, -w * 0.06))
# 21. 12. 2026. (Kresimir): u _clean smiju biti samo pod, zid u pozadini (odmaknut od scene) i objekti koji se u sceni
# koriste - sve ostalo van, ni ne učitava se. Instance iz kitova postaju lokalni objekti (svoji materijali), veze na
# kitove (kitovi/*.blend) se brišu, nekorišteni podaci se čiste.
def _zid_pozadine():
    cam = scn.camera
    if cam is None:
        return None
    sred = f0 + (f1 - f0) // 2
    scn.frame_set(sred)
    C = cam.matrix_world.translation.copy()
    dh = cam.matrix_world.to_3x3() @ Vector((0, 0, -1)); dh.z = 0
    if dh.length < 1e-6:
        return None
    dh.normalize()
    sve = [p for pts in siroko for p in pts]
    if not sve:
        return None
    dalje = max((p - C).dot(dh) for p in sve)
    sr = sum(sve, Vector()) / len(sve)
    T = C + dh * (dalje + 2.0)                                       # 2 m iza najdaljeg dijela radnje
    T = T + (sr - C - dh * (sr - C).dot(dh)); T.z = z_plohe - 0.01
    me = bpy.data.meshes.new(EP + "_Clean_Zid")
    w, h = 200.0, 80.0
    me.from_pydata([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], [], [(0, 1, 2, 3)])
    me.materials.append(bijelo)
    zid = bpy.data.objects.new(EP + "_Clean_Zid", me)
    scn.collection.objects.link(zid)
    zid.location = T
    zid.rotation_euler = (0.0, 0.0, math.atan2(dh.y, dh.x) - math.pi / 2)   # ploha okomita na smjer kamere
    scn.frame_set(f0)
    return zid

def _samo_koristeno():
    kit = lambda lib: lib is not None and "/kitovi/" in bpy.path.abspath(lib.filepath).replace("\\", "/")
    for s in [s for s in bpy.data.scenes if s != scn]:                 # npr. "Scene" sa svim kitovima (iz gradnje scene)
        bpy.data.scenes.remove(s)
    # instance kolekcija iz kitova -> lokalni objekti (isti položaj, roditelj, animacija ostaje na praznom roditelju)
    for o in [o for o in scn.objects if o.type == 'EMPTY' and o.instance_type == 'COLLECTION' and o.instance_collection
              and kit(o.instance_collection.library)]:
        dijelovi = u_stvarne(o)
        for n in dijelovi:
            M = n.matrix_world.copy(); n.parent = o; n.matrix_world = M      # dijete instance: ide s njom (stolica se miče)
            n.hide_render = o.hide_render; n.hide_viewport = o.hide_viewport
        o.instance_collection = None
    for o in scn.objects:                                                # već pretvorene (bijeli) ne drže kolekciju
        if o.instance_type != 'COLLECTION' and o.instance_collection:
            o.instance_collection = None
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    # što je iz kitova još u upotrebi (mreže, materijali, slike) -> lokalno
    zbirke = (bpy.data.meshes, bpy.data.materials, bpy.data.images, bpy.data.node_groups, bpy.data.curves,
              bpy.data.textures, bpy.data.fonts, bpy.data.collections, bpy.data.objects, bpy.data.actions)
    for _ in range(6):
        ima = False
        for zb in zbirke:
            for idb in list(zb):
                if idb.library and kit(idb.library) and idb.users > 0:
                    idb.make_local(); ima = True
        if not ima:
            break
    for lib in [l for l in bpy.data.libraries if kit(l)]:
        bpy.data.libraries.remove(lib)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)

_samo_koristeno()
ZID_POZ = _zid_pozadine()
# 21. 12. 2026.: likovi i predmeti s finalnim modelom povlače geometriju iz blender/oglas/finalni/ (KATALOG_FINALNIH.md)
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import finalni; finalni.povezi()
os.makedirs(OUT, exist_ok=True)
ime = os.path.splitext(os.path.basename(bpy.data.filepath))[0] + "_clean.blend"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, ime), relative_remap=True)
print("CLEAN", EP, ime, "z_plohe", round(z_plohe, 3), "aktivnih", len(aktivni), "bijelih", len(bijeli), "objekata", len(scn.objects))
print("SADRZAJ", EP, "veze", [bpy.path.basename(l.filepath) for l in bpy.data.libraries], "objekti", sorted(o.name for o in scn.objects if not o.name.startswith("L3_")),
      "nepovezani u datoteci", sorted(o.name for o in bpy.data.objects if o.name not in scn.objects)[:20])
print("ZADRZANO", EP, sorted(o.name for o in (aktivni | bijeli) if o.name in scn.objects and not o.name.startswith(EP) and o not in likovi and o.parent not in likovi)[:30])

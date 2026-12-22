# Uređaji s pravim ekranom iz igre: telefon, tablet, laptop (kit EK_Kit) + ekran za monitor (UR_Racunalo) i TV (DB_TVKomoda).
# Ekran je zaseban objekt (ploha s UV-om) s materijalom EK_Ekran_<vrsta>, koji svijetli slikom iz mape oglas/ekrani/:
#   telefon, tablet, laptop, monitor, tv  ->  <vrsta>.mp4 (video) ili <vrsta>.png / .jpg (slika); video ima prednost.
# Zamjena: staviti novu datoteku pod istim imenom pa u Blenderu pokrenuti osvjezi_ekrane() (ili ponovno izgraditi scenu).
# Omjeri: telefon 9 : 19,5 (1080 x 2340), tablet 3 : 4 uspravno (1536 x 2048), laptop / monitor / TV 16 : 9 (1920 x 1080).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
D = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/"
EKRANI = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/ekrani/"
if D not in sys.path: sys.path.insert(0, D)
import interijer as IN
from interijer import T, V, RX, RY, RZ, MJ, M
from vozila_lib import Gradnja
KIT = IN.Kit("EK_Kit")
VRSTE = ("telefon", "tablet", "laptop", "monitor", "tv")

U = dict(
    tamno=M("EK_KucisteTamno", "#2B2E33", 0.35, metal=0.3), srebro=M("EK_KucisteSrebro", "#C8CCD1", 0.3, metal=0.7),
    okvir=M("EK_OkvirEkrana", "#111316", 0.3), tipke=M("EK_Tipke", "#3A3E44", 0.5), kamera=M("EK_Kamera", "#0B0C0E", 0.2),
)

# ---------------- materijal ekrana ----------------
def _datoteka(vrsta):
    for ext in (".mp4", ".mov", ".webm", ".png", ".jpg", ".jpeg"):
        p = EKRANI + vrsta + ext
        if os.path.exists(p): return p
    return None

def _postavi_sliku(m, vrsta):
    tex = m.node_tree.nodes.get("EK_Slika"); p = _datoteka(vrsta)
    if not p: return None
    img = bpy.data.images.load(p, check_existing=True)
    if img.filepath != p: img.filepath = p
    img.reload()
    video = p.lower().endswith((".mp4", ".mov", ".webm"))
    img.source = "MOVIE" if video else "FILE"
    tex.image = img
    iu = tex.image_user
    if video:
        iu.frame_duration = max(1, img.frame_duration); iu.frame_start = 1; iu.use_auto_refresh = True; iu.use_cyclic = True
    return p

def ekran_mat(vrsta, svjetlina=1.0):
    ime = "EK_Ekran_" + vrsta.capitalize()
    m = bpy.data.materials.get(ime)
    if m is None:
        m = bpy.data.materials.new(ime); m.use_nodes = True
        nt = m.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        em = nt.nodes.new("ShaderNodeEmission"); em.name = "EK_Svjetlo"; em.inputs["Strength"].default_value = svjetlina
        tex = nt.nodes.new("ShaderNodeTexImage"); tex.name = "EK_Slika"; tex.extension = "CLIP"
        nt.links.new(tex.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], out.inputs["Surface"])
    _postavi_sliku(m, vrsta)
    return m

def osvjezi_ekrane():
    """nakon zamjene datoteka u oglas/ekrani/ – svaki ekran ponovno učita svoju sliku ili video"""
    return {v: _postavi_sliku(bpy.data.materials[n], v) for v in VRSTE for n in ["EK_Ekran_" + v.capitalize()] if n in bpy.data.materials}

def ekran_ploha(kol, ime, c, w, h, vrsta, rot=None):
    """ploha w x h (stvarni metri) u lokalnoj ravnini XZ, lice prema -y (nakon rot), UV 0..1; vrh slike = lokalni +z"""
    me = bpy.data.meshes.new(ime); bm = bmesh.new(); uv = bm.loops.layers.uv.new("UV")
    R = (rot or Matrix.Identity(4)).to_3x3(); c = Vector(c)
    pts = [(-w / 2, -h / 2, 0, 0), (w / 2, -h / 2, 1, 0), (w / 2, h / 2, 1, 1), (-w / 2, h / 2, 0, 1)]
    vs = [bm.verts.new(c + R @ Vector((x, 0, z))) for x, z, _, _ in pts]
    f = bm.faces.new(vs)
    for lp, (_, _, u, v) in zip(f.loops, pts): lp[uv].uv = (u, v)
    bm.normal_update()
    if (R @ Vector((0, -1, 0))).dot(f.normal) < 0: f.normal_flip()
    bm.to_mesh(me); bm.free(); me.materials.append(ekran_mat(vrsta))
    o = bpy.data.objects.new(ime, me); kol.objects.link(o); o.scale = (MJ, MJ, MJ)
    return o

# ---------------- uređaji ----------------
def telefon(ime="EK_Telefon", lezi=True):
    """telefon 7,2 x 15,5 cm; lezi=True: leži ekranom gore (vrh slike prema +y); inače stoji, ekran prema -y"""
    W, L, d = 0.072, 0.155, 0.008
    g = Gradnja(ime, [U["tamno"]])
    rot = RX(math.radians(-90)) if lezi else None
    if lezi:
        g.box(V(0, 0, d / 2), (W, L, d), U["tamno"]); g.box(V(0, 0, d - 0.0002), (W - 0.003, L - 0.003, 0.0012), U["okvir"])   # 19. 12.: slojevi ≥ 0,8 mm
        g.cyl(V(-0.018, 0.055, 0.0002), 0.007, 0.001, U["kamera"], seg=12)
        c = (0, 0, d + 0.0014)
    else:
        g.box(V(0, 0, L / 2), (W, d, L), U["tamno"]); g.box(V(0, -d / 2 + 0.0002, L / 2), (W - 0.003, 0.0012, L - 0.003), U["okvir"])
        c = (0, -d / 2 - 0.0014, L / 2)
    o = KIT.zavrsi(g, ime, bevel=0.003, segs=3)
    ekran_ploha(bpy.data.collections[ime], ime + "_Ekran", c, W - 0.006, L - 0.012, "telefon", rot)
    return o

def tablet(ime="EK_Tablet", stalak=True):
    """tablet 18 x 25 cm uspravno; stalak=True: naslonjen na stalak (70°), ekran prema -y; inače leži ekranom gore"""
    # 21. 12. 2026.: FINALNI model je FP011 (s stalkom) (finalni/predmeti/FP011_Tablet.py) - kit ga povezuje; dorada samo tamo, ne ovdje.
    W, L, d = 0.18, 0.25, 0.007
    g = Gradnja(ime, [U["srebro"]])
    if stalak:
        a = math.radians(20)                                                # nagib od okomice
        R = RX(-a); cz = 0.02 + L / 2 * math.cos(a); cy = L / 2 * math.sin(a)
        g.box(V(0, cy, cz), (W, d, L), U["srebro"], rot=R)
        g.box(V(0, cy, cz) + (R.to_3x3() @ V(0, -d / 2 + 0.0002, 0)), (W - 0.004, 0.0012, L - 0.004), U["okvir"], rot=R)
        g.box(V(0, 0.02, 0.006), (0.12, 0.16, 0.012), U["tamno"]); g.box(V(0, -0.02, 0.018), (0.12, 0.012, 0.03), U["tamno"])
        g.box(V(0, 0.1, 0.07), (0.1, 0.012, 0.14), U["tamno"], rot=RX(math.radians(-35)))
        c = V(0, cy, cz) + (R.to_3x3() @ V(0, -d / 2 - 0.0014, 0)); rot = R
    else:
        g.box(V(0, 0, d / 2), (W, L, d), U["srebro"]); g.box(V(0, 0, d - 0.0002), (W - 0.004, L - 0.004, 0.0012), U["okvir"])
        c = V(0, 0, d + 0.0014); rot = RX(math.radians(-90))
    o = KIT.zavrsi(g, ime, bevel=0.002, segs=2)
    ekran_ploha(bpy.data.collections[ime], ime + "_Ekran", c, W - 0.016, (W - 0.016) * 4 / 3, "tablet", rot)
    return o

def laptop(ime="EK_Laptop", kut=105):
    """laptop 32 x 22 cm, poklopac otvoren pod kutom 'kut' (°); korisnik na -y, ekran gleda prema -y"""
    W, Dd = 0.32, 0.22; Hs = 0.205
    g = Gradnja(ime, [U["srebro"]])
    g.box(V(0, 0, 0.008), (W, Dd, 0.016), U["srebro"])
    g.box(V(0, 0.02, 0.0165), (W - 0.04, 0.1, 0.002), U["tipke"])
    for i in range(12):
        for j in range(4): g.box(V(-0.125 + i * 0.0227, -0.012 + j * 0.022, 0.0172), (0.018, 0.017, 0.0016), U["tamno"])
    g.box(V(0, -0.07, 0.0163), (0.1, 0.06, 0.0012), U["tipke"])
    a = math.radians(kut - 90); R = RX(-a)                                  # od okomice unatrag
    p = V(0, Dd / 2 - 0.004, 0.016)
    g.box(p + R.to_3x3() @ V(0, 0.0035, Hs / 2), (W, 0.007, Hs), U["srebro"], rot=R)
    g.box(p + R.to_3x3() @ V(0, -0.0002, Hs / 2), (W - 0.01, 0.0012, Hs - 0.01), U["okvir"], rot=R)
    o = KIT.zavrsi(g, ime, bevel=0.002, segs=2)
    sw = W - 0.03; sh = sw * 9 / 16
    ekran_ploha(bpy.data.collections[ime], ime + "_Ekran", p + R.to_3x3() @ V(0, -0.0012, Hs / 2 + 0.004), sw, sh, "laptop", R)
    return o

def ekran_monitora():
    """dodaje ekran u UR_Racunalo (monitor 0.58 x 0.36, lice na y = 0.072, središte z = 0.34)"""
    k = bpy.data.collections.get("UR_Racunalo")
    if k is None or "UR_Racunalo_Ekran" in bpy.data.objects: return
    ekran_ploha(k, "UR_Racunalo_Ekran", (0, 0.0715, 0.34), 0.53, 0.53 * 9 / 16, "monitor")

def ekran_tv():
    """dodaje ekran u DB_TVKomoda (TV 1.25 x 0.72, lice na y = -0.003, središte z = 0.93)"""
    k = bpy.data.collections.get("DB_TVKomoda")
    if k is None or "DB_TVKomoda_Ekran" in bpy.data.objects: return
    ekran_ploha(k, "DB_TVKomoda_Ekran", (0, -0.0035, 0.93), 1.16, 1.16 * 9 / 16, "tv")

def izgradi_kit():
    telefon(); telefon("EK_Telefon_Stoji", lezi=False); tablet(); tablet("EK_Tablet_Lezi", stalak=False); laptop()
    KIT.iskljuci()

# Wie weit? – render neutralnih zastava IR liga (15. 12. 2026). U Blenderu:
#   exec(open(r"C:\B_U_26\wieweit-eu\A_Doku\AB_Art\blender\render_zastave.py", encoding="utf-8").read()); zastave()
# Ulaz svg/zastave/<znak>.svg (ir_zastave_svg.py), izlaz render/zastave/<znak>.png + webp/<znak>.webp (512, prozirno), pregled render/_zastave.png.
# Scena je spremljena u zastave.blend (15. 12. 2026): ploča „zastava“, kamera i svjetla; simboli se uvoze iz svg/zastave/ pri svakom renderu.
import bpy, os, math
BASE = r"C:\B_U_26\wieweit-eu\A_Doku\AB_Art\blender"
exec(open(os.path.join(BASE, 'render_ikone.py'), encoding='utf-8').read())
_z = open(os.path.join(BASE, 'ir_zastave_svg.py'), encoding='utf-8').read()
ZASTAVA_FARBE = {}
exec(_z[_z.index('ZASTAVA_FARBE = {'):_z.index('def vrh_vijadukt')])  # samo boje

def ploca():  # pravokutnik 3:2 s obljenim rubovima (kao disk ikona, ali oblik zastave)
    import bmesh
    if 'zastava' in bpy.data.objects: return bpy.data.objects['zastava']
    me = bpy.data.meshes.new('zastava'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('zastava', me); bpy.context.scene.collection.objects.link(o)
    o.scale = (2.22, 0.13, 1.48); o.location = (0, 0, 0)
    me.materials.append(mat('zastava_boja', (0.5, 0.5, 0.5), 0, 0.35))
    b = o.modifiers.new('bev', 'BEVEL'); b.width = 0.05; b.segments = 5; b.limit_method = 'NONE'
    for f in me.polygons: f.use_smooth = True
    try: o.modifiers.new('ws', 'WEIGHTED_NORMAL')
    except Exception: pass
    return o

def zastava(znak):
    o = ploca(); o.data.materials[0] = siva()  # 17. 12. 2026: siva ploča, simbol u boji lige (render_ikone.py › oboji)
    zeige('zastava')
    e, ob = ikona(os.path.join(BASE, 'svg', 'zastave', znak + '.svg'), 1.18, -0.12); oboji(ob, ZASTAVA_FARBE[znak])
    render('zastave', znak); weg(e, ob)

def zastave_webp_pregled(S=128, cols=6, samo=None, pregled='_zastave'):  # samo = popis znakova (28. 12. 2026: pregled novih)
    import numpy as np
    sc = bpy.context.scene; s = sc.render.image_settings
    os.makedirs(os.path.join(BASE, 'render', 'zastave', 'webp'), exist_ok=True)
    s.file_format = 'WEBP'; s.color_mode = 'RGBA'; s.quality = 90
    kodovi = list(samo or ZASTAVA_FARBE)
    for kod in kodovi:
        im = bpy.data.images.load(os.path.join(BASE, 'render', 'zastave', kod + '.png'))
        im.save_render(os.path.join(BASE, 'render', 'zastave', 'webp', kod + '.webp'), scene=sc); bpy.data.images.remove(im)
    s.file_format = 'PNG'
    n = len(kodovi); rows = (n + cols - 1) // cols
    for ime, bg in ((pregled, (0.96, 0.96, 0.94)), (pregled + '-tamno', (0.10, 0.12, 0.15))):
        Wd, Hd = cols * (S + 8) + 8, rows * (S + 8) + 8
        A = np.ones((Hd, Wd, 4), dtype=np.float32); A[..., :3] = bg
        for i, kod in enumerate(kodovi):
            im = bpy.data.images.load(os.path.join(BASE, 'render', 'zastave', kod + '.png'))
            px = np.array(im.pixels[:], dtype=np.float32).reshape(512, 512, 4); bpy.data.images.remove(im)
            f = 512 // S; px = px.reshape(S, f, S, f, 4).mean(axis=(1, 3))
            r, c = i // cols, i % cols; y0 = Hd - (8 + r * (S + 8)) - S; x0 = 8 + c * (S + 8)
            a = px[..., 3:4]; A[y0:y0 + S, x0:x0 + S, :3] = px[..., :3] * a + A[y0:y0 + S, x0:x0 + S, :3] * (1 - a)
        out = bpy.data.images.new(ime, Wd, Hd, alpha=True); out.pixels[:] = A.ravel()
        out.filepath_raw = os.path.join(BASE, 'render', ime + '.png'); out.file_format = 'PNG'; out.save(); bpy.data.images.remove(out)

def zastave(samo=None):
    scena(); ploca()
    cam = bpy.context.scene.camera; cam.location = (0.55, -6, 0.6); look(cam)
    for kod in (samo or ZASTAVA_FARBE): zastava(kod)
    if not samo: zastave_webp_pregled()

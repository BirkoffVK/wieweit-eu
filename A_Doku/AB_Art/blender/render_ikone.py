# Wie weit? – Blender scena za ikone (26. 11. 2026). U Blenderu: exec(open(r"...\render_ikone.py").read()), zatim pozvati
# scena(), pa erfolg(id, gruppe) / stufe(material) / fahrzeug(id) / frei(id). Izlaz: render/<vrsta>/<id>.png (512 px, prozirno).
import bpy, math, mathutils, os
BASE = r"C:\B_U_26\wieweit-eu\A_Doku\AB_Art\blender"
def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
GRUPPEN = {'fahren': '#1C6E8C', 'wissen': '#5B3F8C', 'karte': '#2E7D4F', 'duell': '#A23B3B', 'gemeinsam': '#B0386E', 'zuege': '#1F3A68', 'geheim': '#2B2B33'}
FAHRZEUG_FARBE = {'zu_fuss': '#8A949A', 'fahrrad': '#3FAD6A', 'bus': '#2A8DB0', 'auto': '#E8743B', 'zug': '#D64545', 'schnellzug': '#9B5DE5', 'flugzeug': '#F4B41E', 'rakete': '#FF4FA3'}
KLASSEN = {'g': '#F4B41E', 'd': '#1A2530', 'w': '#F2F2EA', 'v': '#5B3F8C'}
STUFEN = ['holz', 'stein', 'kupfer', 'bronze', 'silber', 'gold', 'platin', 'diamant']
def P(m): return m.node_tree.nodes['Principled BSDF']
def mat(name, col, metal=0.0, rough=0.4, coat=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True; m.use_fake_user = True
    p = P(m); p.inputs['Base Color'].default_value = (*col, 1); p.inputs['Metallic'].default_value = metal
    p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat
    return m
def textur(name, kind, c0, c1, rough, bump=0.0):
    m = mat(name, c0, 0, rough); nt = m.node_tree; p = P(m)
    for n in [n for n in nt.nodes if n.bl_idname in ('ShaderNodeTexWave', 'ShaderNodeTexNoise', 'ShaderNodeValToRGB', 'ShaderNodeBump')]: nt.nodes.remove(n)
    if kind == 'holz':
        t = nt.nodes.new('ShaderNodeTexWave'); t.wave_type = 'RINGS'; t.inputs['Scale'].default_value = 3; t.inputs['Distortion'].default_value = 6
    else:
        t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 14; t.inputs['Detail'].default_value = 8
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*c0, 1); cr.color_ramp.elements[1].color = (*c1, 1)
    nt.links.new(t.outputs['Fac'], cr.inputs[0]); nt.links.new(cr.outputs[0], p.inputs['Base Color'])
    if bump:
        b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump
        nt.links.new(t.outputs['Fac'], b.inputs['Height']); nt.links.new(b.outputs['Normal'], p.inputs['Normal'])
    return m
def look(o, target=(0, 0, 0)):
    o.rotation_euler = (mathutils.Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()
def cyl(name, r, depth, y, m, verts=96, bev=0.04, seg=4):
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r, depth=depth)
    bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = seg > 1
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, y, 0); me.materials.append(m)
    b = o.modifiers.new('bev', 'BEVEL'); b.width = bev; b.segments = seg; b.harden_normals = False
    if seg > 1:
        try: o.modifiers.new('ws', 'WEIGHTED_NORMAL')
        except Exception: pass
    return o
def scena():
    bpy.ops.wm.read_homefile(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE'
    sc.render.resolution_x = sc.render.resolution_y = 512; sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB')
    bg = nt.nodes.new('ShaderNodeBackground'); out = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], cr.inputs[0])
    cr.color_ramp.elements[0].color = (0.55, 0.55, 0.58, 1); cr.color_ramp.elements[0].position = 0.3
    cr.color_ramp.elements[1].color = (1, 1, 1, 1); cr.color_ramp.elements[1].position = 0.75
    nt.links.new(cr.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], out.inputs[0])
    cd = bpy.data.cameras.new('cam'); cd.type = 'ORTHO'; cd.ortho_scale = 2.35
    cam = bpy.data.objects.new('Camera', cd); sc.collection.objects.link(cam); cam.location = (0.9, -6, 1.0); look(cam); sc.camera = cam
    for n, loc, e, s, col in (('key', (-3, -4, 4), 600, 3, (1, 1, 1)), ('fill', (4, -3, 0), 150, 4, (0.85, 0.9, 1)), ('rim', (0, 3, 3), 300, 2, (1, 1, 1))):
        l = bpy.data.lights.new(n, 'AREA'); l.energy = e; l.size = s; l.color = col
        o = bpy.data.objects.new(n, l); sc.collection.objects.link(o); o.location = loc; look(o)
    # materijali
    for k, h in KLASSEN.items(): mat('k_' + k, lin(h), 0, 0.35)
    for g, h in GRUPPEN.items(): mat('gruppe_' + g, lin(h), 0, 0.35)
    for f, h in FAHRZEUG_FARBE.items(): mat('fz_' + f, lin(h), 0, 0.35)
    textur('stufe_holz', 'holz', (0.22, 0.10, 0.04), (0.55, 0.30, 0.12), 0.6)
    textur('stufe_stein', 'stein', (0.08, 0.08, 0.09), (0.30, 0.30, 0.31), 0.85, 0.5)
    mat('stufe_kupfer', (0.93, 0.42, 0.27), 1, 0.30)
    mat('stufe_bronze', (0.45, 0.27, 0.10), 1, 0.40)
    mat('stufe_silber', (0.97, 0.97, 0.98), 1, 0.12)
    mat('stufe_gold', (1.0, 0.66, 0.10), 1, 0.22)
    mat('stufe_platin', (0.55, 0.62, 0.74), 1, 0.05, 1.0)
    d = mat('stufe_diamant', (0.75, 0.95, 1.0), 0.6, 0.04, 1.0)
    P(d).inputs['Emission Color'].default_value = (0.6, 0.9, 1.0, 1); P(d).inputs['Emission Strength'].default_value = 0.15
    # predmeti
    cyl('rand', 1.0, 0.22, 0, bpy.data.materials['stufe_gold'], bev=0.06, seg=5)
    cyl('rand_diamant', 1.0, 0.22, 0, bpy.data.materials['stufe_diamant'], verts=16, bev=0.08, seg=1)
    cyl('flaeche', 0.64, 0.24, -0.005, bpy.data.materials['gruppe_fahren'], bev=0.025, seg=3)
    cyl('scheibe', 1.0, 0.22, 0, bpy.data.materials['fz_bus'], bev=0.06, seg=5)
    zeige()
def zeige(*names):
    for o in bpy.data.objects:
        if o.type == 'MESH': o.hide_render = o.name not in names
def klasse(m):
    if m is None: return 'g'
    c = m.diffuse_color[:3]; best = None
    for k, h in KLASSEN.items():
        r = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        for ref in (r, lin(h)):
            dd = sum((a - b) ** 2 for a, b in zip(c, ref))
            if best is None or dd < best[0]: best = (dd, k)
    return best[1]
def ikona(pfad, groesse, y):
    sc = bpy.context.scene; before = set(bpy.data.objects)
    bpy.ops.import_curve.svg(filepath=pfad)
    objs = [o for o in bpy.data.objects if o not in before and o.type == 'CURVE']
    pts = []
    for o in objs:
        for s in o.data.splines:
            pts += [o.matrix_world @ p.co for p in s.bezier_points] + [o.matrix_world @ p.co.xyz for p in s.points]
    mn = mathutils.Vector((min(p.x for p in pts), min(p.y for p in pts), 0)); mx = mathutils.Vector((max(p.x for p in pts), max(p.y for p in pts), 0))
    cen = (mn + mx) / 2; k = groesse / max(mx.x - mn.x, mx.y - mn.y)
    emp = bpy.data.objects.new('ikona', None); sc.collection.objects.link(emp)
    for i, o in enumerate(objs):
        mw = o.matrix_world.copy()
        for s in o.data.splines:
            for p in s.bezier_points:
                for a in ('co', 'handle_left', 'handle_right'):
                    v = mw @ getattr(p, a); setattr(p, a, ((v.x - cen.x) * k, (v.y - cen.y) * k, 0))
                p.radius = 1.0
            for p in s.points:
                v = mw @ p.co.xyz; p.co = ((v.x - cen.x) * k, (v.y - cen.y) * k, 0, p.co[3]); p.radius = 1.0
        o.matrix_world = mathutils.Matrix.Identity(4)
        kl = klasse(o.data.materials[0] if o.data.materials else None)
        o.data.materials.clear(); o.data.materials.append(bpy.data.materials['k_' + kl])
        f = groesse / 0.88
        o.data.extrude = 0.035 * f; o.data.bevel_depth = 0.022 * f; o.data.bevel_resolution = 4; o.data.fill_mode = 'BOTH'
        o.location.z = 0.015 * f * i; o.parent = emp  # slojevi malo jedan iznad drugoga
    emp.rotation_euler = (math.radians(90), 0, 0); emp.location = (0, y, 0)
    return emp, objs
def weg(emp, objs):
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.objects.remove(emp, do_unlink=True)
def render(vrsta, name):
    os.makedirs(os.path.join(BASE, 'render', vrsta), exist_ok=True)
    sc = bpy.context.scene; sc.render.filepath = os.path.join(BASE, 'render', vrsta, name + '.png'); bpy.ops.render.render(write_still=True)
def erfolg(id, gruppe):  # podloga + ikona (bez ruba) – rub se slaže preko u CSS-u
    bpy.data.objects['flaeche'].data.materials[0] = bpy.data.materials['gruppe_' + gruppe]; zeige('flaeche')
    e, o = ikona(os.path.join(BASE, 'svg', 'erfolge', id + '.svg'), 0.88, -0.175); render('erfolge', id); weg(e, o)  # ikona cijela ispred podloge
def stufe(n, name):  # samo rub (bez podloge)
    if name == 'diamant': zeige('rand_diamant')
    else: bpy.data.objects['rand'].data.materials[0] = bpy.data.materials['stufe_' + name]; zeige('rand')
    render('stufen', f'{n}-{name}')
def fahrzeug(id):
    bpy.data.objects['scheibe'].data.materials[0] = bpy.data.materials['fz_' + id]; zeige('scheibe')
    e, o = ikona(os.path.join(BASE, 'svg', 'fahrzeuge', id + '.svg'), 1.25, -0.175); render('fahrzeuge', id); weg(e, o)
def frei_aus(vrsta, id, name):  # slobodna ikona iz drugog skupa (npr. prozori vlakova iz Erfolga)
    zeige(); e, o = ikona(os.path.join(BASE, 'svg', vrsta, id + '.svg'), 1.9, 0); render('sonstiges', name); weg(e, o)
SONSTIGE = ['fahrschein', 'gruppenfahrschein', 'bahnpunkte', 'radar', 'stufe', 'tausch', 'streckenmeister', 'abo']
FENSTER = {'fenster_frueh': 'fruehzug', 'fenster_pendler': 'pendlerzug', 'fenster_mittag': 'mittagszug', 'fenster_feierabend': 'feierabendzug'}
def alles():
    scena()
    for n, s_ in enumerate(STUFEN): stufe(n + 1, s_)
    for g, ids in ERFOLG_GRUPPE.items():
        for i in ids: erfolg(i, g)
    for f in FAHRZEUG_FARBE: fahrzeug(f)
    for s_ in SONSTIGE: frei(s_)
    for n, i in FENSTER.items(): frei_aus('erfolge', i, n)
def frei(id):
    zeige(); e, o = ikona(os.path.join(BASE, 'svg', 'sonstiges', id + '.svg'), 1.9, 0); render('sonstiges', id); weg(e, o)
ERFOLG_GRUPPE = {
  'fahren': ['fahrten', 'serie', 'ziel', 'kilometer', 'grosser_tag', 'regio_reisender'],
  'wissen': ['raketen', 'volltreffer', 'raritaet', 'tagesbester', 'mitautor'],
  'karte': ['erobert', 'bahnhoefe', 'landesmeister'],
  'duell': ['duelle_gespielt', 'duelle_gewonnen', 'siegesserie', 'perfektes_duell', 'duell_rang'],
  'gemeinsam': ['gruppe_gestartet', 'gruppensieg', 'volle_zehn', 'freundesligen', 'mitspieler', 'liga_tagessieger', 'werber'],
  'zuege': ['fruehzug', 'pendlerzug', 'mittagszug', 'feierabendzug'],
  'geheim': ['geheim', 'mitternacht', 'fruehaufsteher', 'geblitzt', 'punktlandung', 'knapp_daneben', 'doppelrakete',
             'einsamer_wolf', 'heimspiel', 'feiertag', 'gleichstand', 'aufholjagd', 'andenken'],
}
# Sprint 82-B (12. 12. 2026): ikone kategorija – disk u boji kategorije + simbol (stil vozila). kategorien() = svih 33:
# render/kategorien/<kod>.png (512, prozirno), render/kategorien/webp/<kod>.webp, pregled render/_kategorien.png i _kategorien-tamno.png.
import colorsys
KATEGORIEN_KODOVI = [f'{i:02d}' for i in range(1, 25)] + ['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional']
def _hex(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, l, s); return '#%02X%02X%02X' % (round(r * 255), round(g * 255), round(b * 255))
# 24 grupe: krug boja bez žute (70° … 400°), 01 plava, susjedne šifre udaljene; 9 starih područja: prigušeni, tamniji tonovi
KATEGORIE_FARBE = {f'{i + 1:02d}': _hex(70 + ((i * 7) % 24 * 330 / 24 + 145) % 330, 0.48, 0.42) for i in range(24)}
KATEGORIE_FARBE.update({k: _hex(80 + i * 37, 0.32, 0.38) for i, k in enumerate(KATEGORIEN_KODOVI[24:])})
# 17. 12. 2026 (Kresimir, varijanta B): podloga svima ista siva, simbol u boji – bijeli dijelovi u boji kategorije / lige,
# žuti u tamnijoj nijansi iste boje, tamni ostaju (simbol jednobojan, mirno)
SIVA = '#8A8F97'
def tamnije(h, f=0.62):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    hh, l, s = colorsys.rgb_to_hls(r, g, b); r, g, b = colorsys.hls_to_rgb(hh, l * f, min(1, s * 1.1))
    return '#%02X%02X%02X' % (round(r * 255), round(g * 255), round(b * 255))
def siva(): return mat('siva', lin(SIVA), 0, 0.45)
def oboji(objs, boja):
    mw = mat('sim_' + boja, lin(boja), 0, 0.35); mg = mat('sim_t_' + boja, lin(tamnije(boja)), 0, 0.35)
    for o in objs:
        n = o.data.materials[0].name
        if n == 'k_w': o.data.materials[0] = mw
        elif n == 'k_g': o.data.materials[0] = mg
def kategorie(kod):
    bpy.data.objects['scheibe'].data.materials[0] = siva(); zeige('scheibe')
    e, o = ikona(os.path.join(BASE, 'svg', 'kategorien', kod + '.svg'), 1.2, -0.175); oboji(o, KATEGORIE_FARBE[kod])
    render('kategorien', kod); weg(e, o)
def kategorien_webp():
    sc = bpy.context.scene; s = sc.render.image_settings; alt = (s.file_format, s.quality)
    os.makedirs(os.path.join(BASE, 'render', 'kategorien', 'webp'), exist_ok=True)
    s.file_format = 'WEBP'; s.color_mode = 'RGBA'; s.quality = 90
    for kod in KATEGORIEN_KODOVI:
        im = bpy.data.images.load(os.path.join(BASE, 'render', 'kategorien', kod + '.png'))
        im.save_render(os.path.join(BASE, 'render', 'kategorien', 'webp', kod + '.webp'), scene=sc); bpy.data.images.remove(im)
    s.file_format = 'PNG'; s.quality = alt[1]
def kategorien_pregled(S=128, cols=8):
    import numpy as np
    n = len(KATEGORIEN_KODOVI); rows = (n + cols - 1) // cols
    for ime, bg in (('_kategorien', (0.96, 0.96, 0.94)), ('_kategorien-tamno', (0.10, 0.12, 0.15))):
        Wd, Hd = cols * (S + 8) + 8, rows * (S + 8) + 8
        A = np.ones((Hd, Wd, 4), dtype=np.float32); A[..., :3] = bg
        for i, kod in enumerate(KATEGORIEN_KODOVI):
            im = bpy.data.images.load(os.path.join(BASE, 'render', 'kategorien', kod + '.png'))
            px = np.array(im.pixels[:], dtype=np.float32).reshape(512, 512, 4); bpy.data.images.remove(im)
            f = 512 // S; px = px.reshape(S, f, S, f, 4).mean(axis=(1, 3))
            r, c = i // cols, i % cols; y0 = Hd - (8 + r * (S + 8)) - S; x0 = 8 + c * (S + 8)  # slike u Blenderu idu odozdo
            a = px[..., 3:4]; A[y0:y0 + S, x0:x0 + S, :3] = px[..., :3] * a + A[y0:y0 + S, x0:x0 + S, :3] * (1 - a)
        out = bpy.data.images.new(ime, Wd, Hd, alpha=True); out.pixels[:] = A.ravel()
        out.filepath_raw = os.path.join(BASE, 'render', ime + '.png'); out.file_format = 'PNG'; out.save(); bpy.data.images.remove(out)
def kategorien():
    scena()
    for kod in KATEGORIEN_KODOVI: kategorie(kod)
    kategorien_webp(); kategorien_pregled()

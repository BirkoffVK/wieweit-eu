"""Kvaliteta rendera za epizode (Kresimir 20. 12.): primijeni na KOPIJU epizode, original ostaje.
blender -b <epizoda.blend> --python kvaliteta.py -- <izlaz.blend> [fokus_objekt]
Stupanj 1: rezolucija 100 %, 128 uzoraka, ray tracing, mekše sjene, zamućenje pokreta, blaga dubinska oštrina.
Stupanj 2 (bez Cyclesa): studijsko svjetlo za odsjaje (studio.exr iz Blendera), jedan jezik materijala
(likovi mat vinil, vozila i dugme sjajna plastika, pod mat), zaobljeni rubovi dugmeta i stalka.
Prikaz boja ostaje Standard (AgX zatamni clipove na tabletu).
21. 12. 2026.: na početku finalni.povezi() (finalni modeli); povezane materijale ne mijenja - jezik materijala ide u finalni model."""
import bpy, sys, os, math
from mathutils import Vector
arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
IZLAZ = arg[0] if arg else None
FOKUS = arg[1] if len(arg) > 1 else "EP24_Dugme"
sc = bpy.context.scene; r = sc.render; e = sc.eevee
INFO = lambda *a: print("KVALITETA", *a)
# 21. 12. 2026.: kopija prvo povuče finalne modele (blender/oglas/finalni/, KATALOG_FINALNIH.md)
sys.path.insert(0, r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/")
import finalni; finalni.povezi()

# ---- stupanj 1: render ----
r.resolution_percentage = 100
e.taa_render_samples = 128
e.use_raytracing = True; e.ray_tracing_method = "SCREEN"
if hasattr(e, "use_fast_gi"): e.use_fast_gi = True
e.fast_gi_method = "GLOBAL_ILLUMINATION"
e.use_shadows = True; e.shadow_ray_count = 3; e.shadow_step_count = 12
r.use_motion_blur = True; r.motion_blur_shutter = 0.5
if hasattr(e, "motion_blur_steps"): e.motion_blur_steps = 2
for o in sc.objects:
    if o.type == "LIGHT" and o.data.type == "SUN": o.data.angle = math.radians(8.0)        # mekše sjene
cam = sc.camera
if cam:
    f_ = bpy.data.objects.get(FOKUS)
    d_ = ((f_.matrix_world.translation if f_ else Vector((0, 0, 0))) - cam.matrix_world.translation).length
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = d_ * 1.3; cam.data.dof.aperture_fstop = 1.4   # oštro likovi i bliža karta, daleka karta meka
    INFO("fokus", round(cam.data.dof.focus_distance, 2), "m f/1.4")

# ---- stupanj 2: svjetlo za odsjaje ----
w = sc.world
if w and w.use_nodes:
    nt = w.node_tree
    mix = next((n for n in nt.nodes if n.type == "MIX_SHADER"), None)
    bg = mix.inputs[1].links[0].from_node if mix and mix.inputs[1].links else next((n for n in nt.nodes if n.type == "BACKGROUND"), None)
    if bg and not bg.inputs["Color"].links:
        put = os.path.join(bpy.utils.system_resource("DATAFILES"), "studiolights", "world", "studio.exr")
        env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(put, check_existing=True)
        nt.links.new(env.outputs["Color"], bg.inputs["Color"])
        INFO("svijet: studio.exr za osvjetljenje i odsjaje, jakost", round(bg.inputs["Strength"].default_value, 2))

# ---- stupanj 2: jezik materijala ----
def pr(m):
    return [n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"] if m and m.use_nodes else []
def stavi(m, rough, coat=0.0):
    for n in pr(m):
        if n.inputs["Transmission Weight"].default_value > 0.1 or n.inputs["Alpha"].default_value < 0.99: continue   # staklo ostaje
        n.inputs["Roughness"].default_value = rough
        if "Coat Weight" in n.inputs: n.inputs["Coat Weight"].default_value = coat; n.inputs["Coat Roughness"].default_value = 0.15
gotovo = set(); brojac = {}
def skupina(ime, objekti, rough, coat=0.0):
    for o in objekti:
        for m in getattr(o.data, "materials", []) or []:
            if m and m.library:                                           # finalni (povezani) materijal: jezik
                brojac["povezani, ne mijenja se"] = brojac.get("povezani, ne mijenja se", 0) + 1; continue   # materijala je u finalnom modelu
            if m and m.name not in gotovo:
                stavi(m, rough, coat); gotovo.add(m.name); brojac[ime] = brojac.get(ime, 0) + 1
rigovi = [o for o in sc.objects if o.type == "ARMATURE" and o.name.startswith("L3_")]
likovi = [o for o in sc.objects if o.type == "MESH" and (o.parent in rigovi or any(md.type == "ARMATURE" and md.object in rigovi for md in o.modifiers))]
skupina("likovi (mat vinil)", likovi, 0.55, 0.08)
skupina("vozila i dugme (sjajna plastika)", [o for o in sc.objects if o.name in ("EP24_Vlak", "EP24_Bus", "EP24_Auto", "EP24_Dugme", "EP24_DugmeRub")], 0.3, 0.35)
skupina("pod (mat)", [o for o in sc.objects if o.name == "EP24_Pod"], 0.85)
INFO("materijali", brojac)

# ---- stupanj 2: zaobljeni rubovi ----
for ime in ("EP24_DugmeStalak", "EP24_DugmeRub", "EP24_TabletStalak"):
    o = bpy.data.objects.get(ime)
    if o and o.get("fin"):                                                # finalni model: rub ide u skriptu modela
        INFO("rub preskočen (finalni model %s - zaobljenje u skripti modela)" % o["fin"], ime); continue
    if o and not any(md.type == "BEVEL" for md in o.modifiers):
        b = o.modifiers.new("Rub", "BEVEL"); b.width = 0.012; b.segments = 3; b.limit_method = "ANGLE"; b.harden_normals = True
        INFO("rub", ime)

# ---- izlaz: mp4 uz .blend ----
r.image_settings.media_type = "VIDEO"; r.image_settings.file_format = "FFMPEG"
r.ffmpeg.format = "MPEG4"; r.ffmpeg.codec = "H264"; r.ffmpeg.constant_rate_factor = "HIGH"; r.ffmpeg.ffmpeg_preset = "GOOD"; r.ffmpeg.audio_codec = "NONE"
if IZLAZ:
    r.filepath = "//render/" + os.path.splitext(os.path.basename(IZLAZ))[0] + "_"
    bpy.ops.wm.save_as_mainfile(filepath=IZLAZ, compress=True, relative_remap=True)
    INFO("spremljeno", IZLAZ, "render ->", r.filepath, r.resolution_x, "x", r.resolution_y, "sličice", sc.frame_start, "-", sc.frame_end)

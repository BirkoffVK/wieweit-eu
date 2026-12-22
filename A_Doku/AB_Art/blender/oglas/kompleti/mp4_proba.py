# mp4_proba.py (21. 12. 2026.) - postavke izlaza za brzi MP4 za mobitel / WhatsApp (Kresimirove postavke iz EP13).
# 540x960 (1080x1920 na 50 %), Video, FFmpeg, MPEG-4, H.264, Medium Quality, Good, bez zvuka.
# Izlaz: AB_Art/Video-MPEG-proba/<EPNN>-<Mjesto>_0001-0312.mp4 (putanja relativna prema .blend datoteci).
# Mijenja SAMO postavke izlaza (render), ništa u sceni.
#
#   blender -b "<EP datoteka>.blend" --python mp4_proba.py -- spremi      (postavi i spremi)
#   ... -- spremi v3      (oznaka verzije u imenu videa: EP13-Ured_v3_0001-0324.mp4)
#   u otvorenom Blenderu: Text Editor -> otvori ovu skriptu -> Run Script (samo postavi; spremiš sam)
import bpy, os, re, sys

ARGV = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def ime_videa():
    ime = os.path.splitext(os.path.basename(bpy.data.filepath))[0]       # EP13_Ured_Strijelac_clean
    m = re.match(r"(EP\d+)_([^_]+)", ime)
    ver = next((a for a in ARGV if re.fullmatch(r"v\d+", a)), "")
    return (("%s-%s_" % m.groups()) if m else ime + "_") + (ver + "_" if ver else "")


def postavi(scn):
    r = scn.render; f = r.ffmpeg
    r.resolution_percentage = 50
    r.image_settings.media_type = "VIDEO"
    r.image_settings.file_format = "FFMPEG"
    r.image_settings.color_mode = "RGB"
    f.format = "MPEG4"; f.codec = "H264"
    f.constant_rate_factor = "MEDIUM"; f.ffmpeg_preset = "GOOD"
    f.audio_codec = "NONE"
    r.use_file_extension = True
    r.filepath = "//..\\Video-MPEG-proba\\" + ime_videa()


for scn in bpy.data.scenes:
    postavi(scn)
print("MP4 PROBA", os.path.basename(bpy.data.filepath), "->", bpy.context.scene.render.filepath)
if "spremi" in ARGV:
    bpy.ops.wm.save_mainfile()

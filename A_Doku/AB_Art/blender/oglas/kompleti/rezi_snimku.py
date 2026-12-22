"""Reže snimku igre (Playwright video.webm + oznake.json) na po jednu datoteku za svako pitanje (pitanje_N.mp4).
blender -b --factory-startup --python rezi_snimku.py -- <video.webm> <oznake.json> <izlazna_mapa>"""
import bpy, sys, json, os
arg = sys.argv[sys.argv.index("--") + 1:]; VID, OZN, IZ = arg[0], arg[1], arg[2]
FPS = 25
oznake = json.load(open(OZN, encoding="utf-8"))
sc = bpy.context.scene
sc.render.fps = FPS; sc.render.fps_base = 1
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"   # tvornički AgX zatamni i ispere snimku
se = sc.sequence_editor_create()
st = se.strips.new_movie("snimka", VID, channel=1, frame_start=1)
w, h = st.elements[0].orig_width, st.elements[0].orig_height
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
r = sc.render; r.image_settings.media_type = "VIDEO"; r.image_settings.file_format = "FFMPEG"
r.ffmpeg.format = "MPEG4"; r.ffmpeg.codec = "H264"; r.ffmpeg.constant_rate_factor = "HIGH"; r.ffmpeg.audio_codec = "NONE"
os.makedirs(IZ, exist_ok=True)
for o in oznake:
    sc.frame_start = 1 + round(o["od"] / 1000 * FPS); sc.frame_end = 1 + round(o["do"] / 1000 * FPS)
    r.filepath = os.path.join(IZ, "pitanje_%d_" % o["br"])
    bpy.ops.render.render(animation=True)
    print("REZ", o["br"], sc.frame_start, sc.frame_end, o["odgovor"])
json.dump(oznake, open(os.path.join(IZ, "pitanja.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("SNIMKA", w, h, st.frame_final_duration, "sličica")

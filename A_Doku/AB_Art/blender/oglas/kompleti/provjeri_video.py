# Provjera MP4 filmića iz renderi/: veličina i broj kadrova (ovdje nema ffmpega, pa čita Blender).
# blender -b --factory-startup --python provjeri_video.py
import bpy, glob
for p in glob.glob(r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/blender/oglas/kompleti/renderi/*.mp4"):
    im = bpy.data.images.load(p); im.source = "MOVIE"
    print("VID", p.split("/")[-1], im.size[:], im.frame_duration)

# Spoji probne slike u jednu (pregled): blender -b --factory-startup --python ep01_pregled_slika.py -- <izlaz.png> [--16x9] <slika> <slika> ...
import bpy, sys
a = sys.argv[sys.argv.index("--") + 1:]; izlaz, fs = a[0], a[1:]
lezece = "--16x9" in fs; fs = [f for f in fs if f != "--16x9"]
W, H, cols = (450, 253, 3) if lezece else (270, 480, 5); rows = (len(fs) + cols - 1) // cols
out = bpy.data.images.new("m", W * cols, H * rows); px = [0.0] * (W * cols * H * rows * 4)
for i, f in enumerate(fs):
    im = bpy.data.images.load(f); im.scale(W, H); p = list(im.pixels); c = i % cols; r = rows - 1 - i // cols
    for y in range(H):
        o = ((r * H + y) * W * cols + c * W) * 4; px[o:o + W * 4] = p[y * W * 4:(y + 1) * W * 4]
out.pixels = px; out.filepath_raw = izlaz; out.file_format = "PNG"; out.save(); print("PREGLED", izlaz)

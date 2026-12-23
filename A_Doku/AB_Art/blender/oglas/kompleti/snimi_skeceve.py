# snimi_skeceve.py (23. 12. 2026.) - snimi skečeve u punoj veličini (1080x1920) u Video-MPEG-proba/Exx-Skecevi, jedan za drugim
#   python snimi_skeceve.py               -> svi skečevi kojih nema ili su stariji od svoje .blend scene (ostale preskače)
#   python snimi_skeceve.py EP13 EP28     -> samo ti skečevi, i ako već postoje
#   python snimi_skeceve.py --proba EP20  -> samo prvih 10 sličica, u radnu mapu (provjera da radi)
# Scene se samo otvaraju i nikad ne spremaju. Smije se prekinuti s Ctrl+C; gotovi skečevi ostaju, prekinuti ide ispočetka.
import glob, os, re, subprocess, sys, time
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

SKECEVI = ["EP13", "EP14", "EP20", "EP25", "EP26", "EP27", "EP28", "EP29", "EP30"]
BLENDER = r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
ART = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
SCENE = os.path.join(ART, "Video -2 krug")
CILJ = os.path.join(ART, "Video-MPEG-proba", "Exx-Skecevi")
RADNO = os.path.join(SCENE, "_rad", "skecevi")              # snima se ovdje; u CILJ dolazi tek kad je video cijeli

U_BLENDERU = r'''
import bpy, sys
izlaz, proba = sys.argv[sys.argv.index("--") + 1:][:2]
s = bpy.context.scene; r = s.render; f = r.ffmpeg
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
r.image_settings.media_type = "VIDEO"; r.image_settings.file_format = "FFMPEG"; r.image_settings.color_mode = "RGB"
f.format = "MPEG4"; f.codec = "H264"; f.constant_rate_factor = "HIGH"; f.ffmpeg_preset = "GOOD"; f.audio_codec = "NONE"
r.use_file_extension = False; r.filepath = izlaz
if proba == "1": s.frame_end = s.frame_start + 9
def slicica(sc, *_): print("SLICICA %d %d" % (sc.frame_current - sc.frame_start + 1, sc.frame_end - sc.frame_start + 1), flush=True)
bpy.app.handlers.render_post.append(slicica)
bpy.ops.render.render(animation=True)
print("SNIMLJENO", flush=True)
'''


def scena(ep):
    k = glob.glob(os.path.join(SCENE, ep + "_*_clean.blend"))
    if len(k) != 1: sys.exit("%s: u mapi %s očekujem jednu scenu, a našao sam %d." % (ep, SCENE, len(k)))
    return k[0]


def ime(ep): return re.match(r"(EP\d+_[^_]+)", os.path.basename(scena(ep))).group(1).replace("_", "-") + "_1080.mp4"


def gotov(ep):
    v = os.path.join(CILJ, ime(ep))
    return os.path.exists(v) and os.path.getmtime(v) > os.path.getmtime(scena(ep))


def snimi(ep, proba):
    radni = os.path.join(RADNO, ("proba_" if proba else "") + ime(ep)); zapis = []; cijeli = False
    if os.path.exists(radni): os.remove(radni)                # ostatak prekinutog snimanja
    p = subprocess.Popen([BLENDER, "-b", scena(ep), "--python-exit-code", "1", "--python-expr", U_BLENDERU, "--", radni, "1" if proba else "0"],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    try:
        for red in p.stdout:
            m = re.match(r"SLICICA (\d+) (\d+)", red)
            if m: print("\r%s  sličica %s od %s   " % (ep, m.group(1), m.group(2)), end="", flush=True)
            else: zapis.append(red)
            cijeli = cijeli or red.startswith("SNIMLJENO")
        p.wait()
    except KeyboardInterrupt:
        p.kill(); p.wait(); raise
    if p.returncode or not cijeli or not os.path.exists(radni): print("\n%s GREŠKA\n%s" % (ep, "".join(zapis)[-1200:]), flush=True); return False
    if not proba: os.replace(radni, os.path.join(CILJ, ime(ep)))
    return radni if proba else os.path.join(CILJ, ime(ep))


def main():
    arg = [a.upper() for a in sys.argv[1:]]; proba = "--PROBA" in arg; trazeni = [a for a in arg if a != "--PROBA"]
    krivi = [a for a in trazeni if a not in SKECEVI]
    if krivi: sys.exit("Nepoznat skeč: %s\nPostoje: %s" % (" ".join(krivi), " ".join(SKECEVI)))
    os.makedirs(CILJ, exist_ok=True); os.makedirs(RADNO, exist_ok=True)
    posao = trazeni or [e for e in SKECEVI if not gotov(e)]; greske = []
    print("Za snimiti: %d od %d skečeva" % (len(posao), len(SKECEVI)), flush=True)
    for i, ep in enumerate(posao, 1):
        t = time.time(); v = snimi(ep, proba)
        if v: print("\r[%d/%d] %s gotov za %d min %02d s: %s" % (i, len(posao), ep, *divmod(int(time.time() - t), 60), v), flush=True)
        else: greske.append(ep)
    if not proba: print("\nU mapi je %d od %d skečeva: %s" % (sum(map(gotov, SKECEVI)), len(SKECEVI), CILJ))
    if greske: print("Nije uspjelo:", " ".join(greske), "- pokreni naredbu još jednom."); sys.exit(1)


if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: print("\nPrekinuto. Gotovi skečevi ostaju; ponovno pokretanje nastavlja s ostalima.")

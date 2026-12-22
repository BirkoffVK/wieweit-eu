# oglas_natpisi.py (22. 12. 2026.) - zajednički 2D natpisi za oglase EP41-EP49 (gornja trećina kadra) i spajanje s 3D videom.
# Epizoda ima svoju kratku skriptu build_epNN.py s blokom CONFIG (tekstovi, vremena, verzije) i zove glavna(CONFIG, __file__).
#   python build_epNN.py                      -> EPNN-Oglas_<jezik>.mp4 u Video-MPEG-proba/ (treba 3D render)
#   python build_epNN.py --pregled <mapa>     -> bez rendera: natpisi preko sličica iz krug2.sh, slika pregled_<verzija>.png u toj mapi
#   python build_epNN.py --video <mp4> --izlaz <mapa>     -> drugi video, druga mapa
#   python build_epNN.py --oznaka 1080        -> ime datoteke EPNN-Oglas_<jezik>_1080.mp4
#   python build_epNN.py --iste-slicice       -> 3D sličice se ne rastavljaju ponovno (drugi jezik istog videa)
# Pismo kao u aplikaciji (web/app/globals.css): Poppins, a znak koji Poppins nema (ćirilica, grčki, armenski, gruzijski, ħ) iz Segoe UI, znak po znak
# Vremena u CONFIG-u su SLIČICE 3D videa; jedna verzija od 17 s za sve mreže (Kresimir 22. 12.); više njih samo kad se stvarno razlikuju ("verzije" u CONFIG-u).
# Izgled: vizualni identitet igre (logo, Poppins, #1C6E8C, #F4B41E), sličice vozila iz aplikacije (blender/render/fahrzeuge).
import glob, json, math, os, re, subprocess, sys
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

R = r"C:/B_U_26/wieweit-eu/"
PROBA = R + "A_Doku/AB_Art/Video-MPEG-proba/"
RAD = R + "A_Doku/AB_Art/Video -2 krug/_rad/natpisi/"
VOZILA = R + "A_Doku/AB_Art/blender/render/fahrzeuge/%s.png"
FONT = R + "B_App/web/public/fonts/poppins-%s-%d-normal.woff2"
SEGOE = {500: "segoeui", 600: "seguisb", 700: "segoeuib"}   # 500 -> obični, kao u pregledniku
BLENDER = r"C:/Program Files/Blender Foundation/Blender 5.2/blender.exe"
FPS, W, H = 24, 1080, 1920
VRH = 44                                                    # natpisi počinju 44 px od vrha, kraj najviše oko y 690 (šešir je ispod)
PLAVA, ZUTA, ZELENA, SIVA = "#1C6E8C", "#F4B41E", "#2E9E5B", "#7C8A8F"
TAMNA, PODLOGA, BIJELA = "#14191B", (245, 246, 243, 250), (255, 255, 255, 252)


# ---------------- vrijeme ----------------
def karta_vremena(n, usporeno):
    """za svaku izlaznu sličicu položaj u 3D videu (1..n, decimalno); usporeno = [(od, do, koliko puta sporije)]"""
    out, p = [], 1.0
    while p <= n + 1e-6:
        k = next((k for a, b, k in usporeno if a <= p < b - 1e-6), 1.0)
        if k == 1.0: p = float(round(p))                    # izvan usporenog dijela samo cijele sličice (inače su ruke udvojene)
        out.append(min(p, n)); p += 1.0 / k
    if out[-1] < n: out.append(float(n))
    return out


# ---------------- kartice ----------------
class Kartice:
    """sve mjere u kadru 1080 x 1920, z = povećanje slova i kartica (zadano 1.0)"""
    def __init__(s, z=1.0):
        from PIL import Image, ImageDraw, ImageFont
        s.I, s.D, s.IF, s.z, s.f = Image, ImageDraw, ImageFont, z, {}
        s.nema = {}
        s.m = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    def px(s, v): return int(round(v * s.z))
    def pismo(s, t, v):
        if (t, v) not in s.f: s.f[(t, v)] = [s.IF.truetype(FONT % (p, t), v) for p in ("latin", "latin-ext")] + [s.IF.truetype("C:/Windows/Fonts/%s.ttf" % SEGOE[t], v)]
        return s.f[(t, v)]
    def dijelovi(s, tekst):
        """naši znakovi (č, ć, š, ž, đ …) su u drugoj datoteci fonta"""
        out = []
        for c in tekst:
            k = 1 if 0x100 <= ord(c) < 0x2000 and c not in "ıŒœ" else 0
            if s.bez(c, k): k = 2
            if out and out[-1][0] == k: out[-1][1] += c
            else: out.append([k, c])
        return out
    def bez(s, c, k):
        """True ako Poppins nema znak (crta isti prazni kvadratić kao za nepostojeći znak)"""
        if (c, k) not in s.nema:
            f = s.pismo(600, 60)[k]; a, b = f.getmask(c), f.getmask("\U0010FFFF"); s.nema[(c, k)] = c != " " and a.size == b.size and bytes(a) == bytes(b)
        return s.nema[(c, k)]
    def sirina(s, tekst, t, v): return sum(s.m.textlength(d, font=s.pismo(t, v)[k]) for k, d in s.dijelovi(tekst))
    def pisi(s, d, x, y, tekst, t, v, boja, gdje="l"):
        """y = osnovna linija; gdje l / m / r"""
        x -= {"l": 0, "m": 0.5, "r": 1}[gdje] * s.sirina(tekst, t, v)
        for k, dio in s.dijelovi(tekst):
            f = s.pismo(t, v)[k]; d.text((x, y), dio, font=f, fill=boja, anchor="ls"); x += s.m.textlength(dio, font=f)
    def stane(s, tekst, t, v, sir):
        """najveće slovo (do v) s kojim tekst stane u jedan red"""
        while v > 20 and s.sirina(tekst, t, v) > sir: v -= 2
        return v
    def prelomi(s, tekst, t, v, sir):
        redovi, red = [], ""
        for r in tekst.split():
            n = (red + " " + r).strip()
            if s.sirina(n, t, v) <= sir or not red: red = n
            else: redovi.append(red); red = r
        return redovi + [red]
    def ploca(s, w, h, r, boja, rub=None, deb=0):
        S = 3; im = s.I.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        s.D.Draw(im).rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, fill=boja, outline=rub, width=deb * S)
        return im.resize((w, h), s.I.LANCZOS)
    def logo(s, vis):
        """znak iz wieweit-logo.svg (kao compose_ep24_promo.py), nacrtan u 4x pa smanjen"""
        S = 4 * vis / 190.0; P = lambda x, y: ((x - 26) * S, (y - 21) * S)
        im = s.I.new("RGBA", (int(144 * S) + 1, int(190 * S) + 1), (0, 0, 0, 0)); d = s.D.Draw(im)
        def krug(c, r, boja=PLAVA): cx, cy = P(*c); d.ellipse((cx - r * S, cy - r * S, cx + r * S, cy + r * S), fill=boja)
        def kapsula(a, b, r):
            for i in range(25): krug((a[0] + (b[0] - a[0]) * i / 24, a[1] + (b[1] - a[1]) * i / 24), r)
        def bez(*p):
            return [tuple(sum(c * q[k] for c, q in zip(((1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3), p)) for k in (0, 1)) for t in (i / 40 for i in range(41))]
        van = bez((112.67, 36.42), (80.08, 35.37), (49.78, 53.39), (34.83, 82.60)) + bez((34.83, 82.60), (19.88, 111.82), (22.84, 147.14), (42.45, 173.40))
        unu = bez((54.895, 164.105), (38.83, 142.59), (36.40, 113.64), (48.66, 89.68)) + bez((48.66, 89.68), (60.92, 65.72), (85.60, 51.09), (112.17, 51.94))
        d.polygon([P(*q) for q in van + unu], fill=PLAVA)
        krug((48.67, 168.75), 7.77); krug((112.42, 44.18), 7.77)
        kapsula((146.76, 77.96), (146.76, 166.15), 7.48); kapsula((88.65, 148.15), (75.88, 170.03), 7.5); kapsula((89.33, 194.04), (118.67, 194.18), 7.32)
        krug((61.50, 194.0), 16); krug((146.51, 194.14), 16); krug((104.01, 122.16), 18); krug((146.74, 43.96), 22, ZUTA)
        return im.resize((im.width // 4, im.height // 4), s.I.LANCZOS)
    def naziv(s, d, x, y, v):
        s.pisi(d, x, y, "Wie weit", 700, v, TAMNA); s.pisi(d, x + s.sirina("Wie weit", 700, v), y, "?", 700, v, ZUTA)
    def vozilo(s, ime, vel):
        im = s.I.open(VOZILA % ime).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); im.thumbnail((vel, vel), s.I.LANCZOS)
        return im

    def zaglavlje(s):
        h = 104; lg = s.logo(78); w = int(26 + lg.width + 16 + s.sirina("Wie weit?", 700, 48) + 32)
        im = s.ploca(w, h, h // 2, PODLOGA); im.alpha_composite(lg, (26, (h - lg.height) // 2))
        s.naziv(s.D.Draw(im), 26 + lg.width + 16, 70, 48)
        return im
    def pitanje(s, tekst):
        v = s.px(56); redovi = s.prelomi(tekst, 600, v, 890); red = int(v * 1.28); h = s.px(38) * 2 + int(v * 0.75) + red * (len(redovi) - 1)
        im = s.ploca(980, h, 36, PLAVA); im.alpha_composite(s.ploca(966, h, 34, BIJELA), (14, 0)); d = s.D.Draw(im)
        for i, r in enumerate(redovi): s.pisi(d, 50, s.px(38) + int(v * 0.74) + i * red, r, 600, v, TAMNA)
        return im
    def traka(s, tekst):
        """objašnjenje, npr. „Što rjeđi odgovor, to dalje stigneš.“; dulji tekst ide u dva reda (lom iza zareza) umjesto sitnih slova"""
        v = s.stane(tekst, 600, s.px(46), 890); redovi = [tekst]
        if v < s.px(46) * 0.88:
            i = tekst.find(",") + 1; redovi = [tekst[:i].strip(), tekst[i:].strip()] if i else s.prelomi(tekst, 600, s.px(50), 860)
            v = min(s.stane(r, 600, s.px(50), 860) for r in redovi)
        red = int(v * 1.32); h = s.px(118) + red * (len(redovi) - 1); im = s.ploca(980, h, 36, PLAVA); d = s.D.Draw(im)
        for i, r in enumerate(redovi): s.pisi(d, 490, s.px(118) // 2 + int(v * 0.35) + i * red, r, 600, v, "#FFFFFF", "m")
        return im
    def rezultat(s, oznaka, odgovor, vozilo, naziv, km, jak=False):
        """oznaka („Prije kave“) gore lijevo; sličica vozila, odgovor i vozilo, kilometri desno; jak = najbolji rezultat (žuto)"""
        h = s.px(272); im = s.ploca(980, h, 40, BIJELA, ZUTA if jak else SIVA, 12 if jak else 6); d = s.D.Draw(im)
        vo, y0 = s.px(36), s.px(28); wo = int(s.sirina(oznaka, 700, vo)) + s.px(48); ho = s.px(56)
        im.alpha_composite(s.ploca(wo, ho, ho // 2, ZUTA if jak else SIVA), (36, y0))
        s.pisi(d, 36 + wo / 2, y0 + ho / 2 + vo * 0.35, oznaka, 700, vo, "#111111" if jak else "#FFFFFF", "m")
        vel = s.px(164); ic = s.vozilo(vozilo, vel); im.alpha_composite(ic, (36 + (vel - ic.width) // 2, y0 + ho + (h - 2 * s.px(20) - ho - ic.height + s.px(10)) // 2))
        vk = int((88 if jak else 76) * (1 + (s.z - 1) * 0.3)); s.pisi(d, 940, s.px(192), km, 700, vk, ZELENA if jak else TAMNA, "r")
        x = 36 + vel + s.px(26); sl = 940 - s.sirina(km, 700, vk) - 40 - x
        s.pisi(d, x, s.px(168), odgovor, 700, s.stane(odgovor, 700, s.px(72), sl), TAMNA)
        s.pisi(d, x, s.px(226), naziv, 500, s.px(44), PLAVA)
        return im
    def poziv(s, naslov, podnaslov, domena):
        h = min(s.px(580), 640); im = s.ploca(980, h, 48, PLAVA); im.alpha_composite(s.ploca(980, h - 16, 48, PODLOGA)); d = s.D.Draw(im)
        lg = s.logo(s.px(160)); vn = s.px(100); x0 = (980 - lg.width - 24 - s.sirina("Wie weit?", 700, vn)) / 2
        im.alpha_composite(lg, (int(x0), s.px(32))); s.naziv(d, x0 + lg.width + 24, s.px(146), vn)
        s.pisi(d, 490, s.px(278), naslov, 700, s.stane(naslov, 700, s.px(60), 840), TAMNA, "m")
        s.pisi(d, 490, s.px(354), podnaslov, 500, s.stane(podnaslov, 500, s.px(48), 900), PLAVA, "m")
        vd = s.px(62); wd = int(s.sirina(domena, 700, vd)) + 100; hd = s.px(108)
        im.alpha_composite(s.ploca(wd, hd, hd // 2, ZUTA), ((980 - wd) // 2, s.px(408))); s.pisi(d, 490, s.px(408) + hd // 2 + vd * 0.33, domena, 700, vd, "#111111", "m")
        return im


def iskoci(t, t0, t1, ulaz=0.3, izlaz=0.2):
    """skala i prozirnost kartice (s): brzi ulaz s malim prebačajem, kratki izlaz; t1 None = ostaje do kraja"""
    if t < t0 or (t1 is not None and t >= t1): return 0.0, 0.0
    u = (t - t0) / ulaz; sk = 0.7 + 0.33 * math.sin(u * math.pi / 2) if u < 1 else 1.0 + 0.03 * max(0.0, 1 - (u - 1) * 3)
    return sk, min(1.0, 0.25 + u * 2, 1.0 if t1 is None else (t1 - t) / izlaz)


def VER(cfg): return cfg.get("verzije") or {"sve": {}}      # bez "verzije" u CONFIG-u: jedna verzija


def pripremi(cfg, ver):
    """kartice s mjestom i vremenom u sekundama izlaza"""
    V = VER(cfg)[ver]; K = Kartice(V.get("slova", 1.0)); KV = karta_vremena(cfg["slicica"], V.get("usporeno", []))
    sek = lambda f: None if f is None else next((i for i, p in enumerate(KV) if p >= f - 1e-6), len(KV)) / FPS
    zg = K.zaglavlje(); red, y = [], VRH + zg.height + 18
    L = [(zg, 50 + zg.width / 2, VRH + zg.height / 2, 0.0, sek(cfg["poziv"]["od"]), False)]
    if cfg.get("pitanje"):
        p = cfg["pitanje"]; k = K.pitanje(p["tekst"]); L.append((k, W / 2, y + k.height / 2, sek(p["od"]) if p["od"] > 1 else -0.2, sek(p["do"]), True)); y += k.height + 18
    for o in cfg["kartice"]:
        k = K.traka(o["traka"]) if "traka" in o else K.rezultat(*(o[n] for n in ("oznaka", "odgovor", "vozilo", "naziv", "km")), jak=o.get("jak", False))
        L.append((k, W / 2, y + k.height / 2, sek(o["od"]), sek(o["do"]), True)); red.append(y + k.height)
    c = cfg["poziv"]; k = K.poziv(c["naslov"], c["podnaslov"], c["domena"]); L.append((k, W / 2, VRH + k.height / 2, sek(c["od"]), None, True))
    print("NATPISI", cfg["ep"], ver, "sličica", len(KV), "trajanje %.1f s" % (len(KV) / FPS), "natpisi do y", max(red + [VRH + k.height]))
    return KV, L


def nalijepi(kadar, L, t):
    from PIL import Image
    m = kadar.width / W
    for k, x, y, t0, t1, skok in L:
        sk, a = iskoci(t, t0, t1)
        if a <= 0: continue
        sk = (sk if skok else 1.0) * m; q = k.resize((max(1, int(k.width * sk)), max(1, int(k.height * sk))), Image.LANCZOS)
        if a < 1: q.putalpha(q.getchannel("A").point(lambda v: int(v * a)))
        kadar.alpha_composite(q, (max(0, int(x * m - q.width / 2)), max(0, int(y * m - q.height / 2))))
    return kadar


def _dio(arg):
    """jedan dio sličica (usporedno): 3D sličica (kod usporenja prijelaz između dvije susjedne) + natpisi"""
    from PIL import Image
    cfg, ver, ulaz, izlaz, i0, korak, mjera = arg; KV, L = pripremi_tiho(cfg, ver)
    for i in range(i0, len(KV), korak):
        a = int(KV[i]); u = KV[i] - a; im = Image.open(ulaz + "k_%04d.png" % a).convert("RGB")
        if u > 0.02: im = Image.blend(im, Image.open(ulaz + "k_%04d.png" % (a + 1)).convert("RGB"), u)
        if im.size != mjera: im = im.resize(mjera, Image.LANCZOS)
        nalijepi(im.convert("RGBA"), L, i / FPS).convert("RGB").save(izlaz + "s_%04d.png" % (i + 1), compress_level=1)


def pripremi_tiho(cfg, ver):
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): return pripremi(cfg, ver)


def blender(zadatak):
    r = subprocess.run([BLENDER, "-b", "--factory-startup", "--python", os.path.abspath(__file__), "--", json.dumps(zadatak)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if "BLENDER GOTOVO" not in r.stdout: sys.exit("Blender greška:\n" + (r.stdout + r.stderr)[-1500:])


def u_blenderu(z):
    """rastavi: MP4 -> sličice; spoji: sličice -> MP4 (H.264, bez zvuka)"""
    import bpy
    scn = bpy.context.scene; r = scn.render; r.fps = FPS; r.resolution_percentage = 100
    sed = scn.sequence_editor_create(); st = sed.strips if hasattr(sed, "strips") else sed.sequences
    if z["radi"] == "rastavi":
        s = st.new_movie("v", z["video"], channel=1, frame_start=1, fit_method="ORIGINAL"); e = s.elements[0]
        r.resolution_x, r.resolution_y = e.orig_width, e.orig_height; n = s.frame_final_duration
        if n < z["slicica"]: raise SystemExit("Video ima samo %d sličica, treba %d" % (n, z["slicica"]))
        scn.frame_start, scn.frame_end = 1, z["slicica"]
    else:
        ime = sorted(f for f in os.listdir(z["mapa"]) if f.startswith("s_"))
        s = st.new_image("s", z["mapa"] + ime[0], channel=1, frame_start=1, fit_method="ORIGINAL")
        for i in ime[1:]: s.elements.append(i)
        r.resolution_x, r.resolution_y = z["mjera"]; scn.frame_start, scn.frame_end = 1, len(ime)
    scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"; r.use_sequencer = True; r.use_compositing = False; im = r.image_settings
    if z["radi"] == "rastavi":
        im.file_format = "PNG"; im.color_mode = "RGB"; im.compression = 5; r.filepath = z["mapa"] + "k_####"
    else:
        if hasattr(im, "media_type"): im.media_type = "VIDEO"
        im.file_format = "FFMPEG"; r.ffmpeg.format = "MPEG4"; r.ffmpeg.codec = "H264"; r.ffmpeg.constant_rate_factor = "HIGH"; r.ffmpeg.audio_codec = "NONE"
        r.use_file_extension = False; r.filepath = z["izlaz"]
    bpy.ops.render.render(animation=True); print("BLENDER GOTOVO")


def ocisti(mapa, pocetak):
    """samo vlastite međusličice ovog alata (_rad/natpisi)"""
    os.makedirs(mapa, exist_ok=True)
    for f in glob.glob(glob.escape(mapa) + pocetak + "*.png"): os.remove(f)


def glavna(cfg):
    from concurrent.futures import ProcessPoolExecutor
    from PIL import Image
    A = sys.argv[1:]; opc = lambda n, z=None: A[A.index(n) + 1] if n in A else z
    verzije = [opc("--verzija")] if "--verzija" in A else list(VER(cfg))
    if "--pregled" in A:
        mapa = opc("--pregled").rstrip("/\\") + "/"; sl = sorted(f for f in glob.glob(glob.escape(mapa) + cfg["ep"] + "_*.png") if re.search(r"_\d{4}\.png$", f))
        for ver in verzije:
            KV, L = pripremi(cfg, ver); red = []
            for f in sl:
                n = int(f[-8:-4]); i = min(range(len(KV)), key=lambda j: abs(KV[j] - n))
                red.append(nalijepi(Image.open(f).convert("RGBA").resize((540, 960), Image.LANCZOS), L, i / FPS))
            sve = Image.new("RGB", (548 * len(red) - 8, 960), "white")
            for j, k in enumerate(red): sve.paste(k.convert("RGB"), (548 * j, 0))
            sve.save(mapa + "pregled_%s.png" % ver); print("PREGLED", mapa + "pregled_%s.png" % ver)
        return
    kand = [f for f in glob.glob(PROBA + cfg["ep"] + "-*.mp4") if "Oglas" not in f]; video = opc("--video") or (max(kand, key=os.path.getmtime) if kand else None)
    if not video: sys.exit("Nema 3D videa %s-*.mp4 u %s - najprije render u Blenderu." % (cfg["ep"], PROBA))
    print("3D VIDEO", video); ul = RAD + cfg["ep"] + "/3d/"
    izvor, biljeska = "%s %d" % (os.path.abspath(video), os.path.getmtime(video)), ul + "izvor.txt"      # sličice vrijede samo za isti video
    if not ("--iste-slicice" in A and os.path.exists(biljeska) and open(biljeska, encoding="utf-8").read() == izvor and len(glob.glob(glob.escape(ul) + "k_*.png")) == cfg["slicica"]):
        ocisti(ul, "k_"); blender(dict(radi="rastavi", video=video, mapa=ul, slicica=cfg["slicica"])); open(biljeska, "w", encoding="utf-8").write(izvor)
    mjera = Image.open(ul + "k_0001.png").size; izl = (opc("--izlaz") or PROBA).rstrip("/\\") + "/"; jezgri = max(2, min(8, (os.cpu_count() or 4) - 2))
    for ver in verzije:
        pripremi(cfg, ver); m = RAD + cfg["ep"] + "/" + ver + "/"; ocisti(m, "s_")
        with ProcessPoolExecutor(jezgri) as ex: list(ex.map(_dio, [(cfg, ver, ul, m, i, jezgri, mjera) for i in range(jezgri)]))
        cilj = izl + "%s-Oglas_%s%s%s.mp4" % (cfg["ep"], cfg["jezik"], "_" + ver if len(VER(cfg)) > 1 else "", "_" + opc("--oznaka") if "--oznaka" in A else ""); blender(dict(radi="spoji", mapa=m, mjera=mjera, izlaz=cilj)); print("GOTOVO", cilj)


if __name__ == "__main__" and "--" in sys.argv: u_blenderu(json.loads(sys.argv[sys.argv.index("--") + 1]))

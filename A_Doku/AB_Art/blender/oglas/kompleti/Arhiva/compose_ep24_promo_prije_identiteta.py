# compose_ep24_promo.py (21. 12. 2026.) - 2D natpisi (gornja trećina kadra) za EP24 promo i spajanje s 3D videom.
# Nova varijanta = promijeni CONFIG i pokreni ponovno; 3D se NE renderira ponovno.
#   1. natpisi + spajanje (treba 3D video: EP24_Promo_3D.blend, Render Animation s postavkama probe -> Video-MPEG-proba):
#        python compose_ep24_promo.py
#   2. samo natpisi (PNG sličice u render/ep24_natpisi/):
#        python compose_ep24_promo.py --samo-png
# Spajanje radi Blender (VSE, ugrađeni FFmpeg) - zasebni FFmpeg nije potreban; skripta ga sama pokrene.
# Tekstovi zasad iz spremljenih odgovora (Video-Karte/odgovori/pitanja.json) - Kresimir 21. 12.: ispravni odgovori dolaze kasnije.
import json, math, os, subprocess, sys
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

# ============================== CONFIG ==============================
KARTE = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-Karte/"
PROBA = r"C:/B_U_26/wieweit-eu/A_Doku/AB_Art/Video-MPEG-proba/"      # 3D se renderira s postavkama probe (mp4_proba.py)
VIDEO_3D = PROBA + "EP24-Promo_0001-0408.mp4"
PNG_MAPA = KARTE + "render/ep24_natpisi/"
IZLAZ = PROBA + "EP24-Promo_Final.mp4"
POSTO = 50                                    # izlaz u % od 1080 x 1920 (proba 50 % = 540 x 960; konačni 100)
BLENDER = r"C:/Program Files/Blender Foundation/Blender 5.2/blender.exe"
FPS, SLICICA, W, H = 24, 408, 1080, 1920
POJAS = 620                                   # gornjih 620 px kadra = mjesto za natpise (3D sadržaj je ispod)

PITANJA = {p["br"]: p for p in json.load(open(KARTE + "odgovori/pitanja.json", encoding="utf-8"))}
# svaka vožnja: pitanje i odgovor (iz pitanja.json po broju), oznaka rijetkosti, boja oznake, vozilo, vrijeme (s)
ODGOVORI = [
    dict(pitanje=PITANJA[2]["pitanje"], odgovor=PITANJA[2]["odgovor"], oznaka="Sehr häufig", boja="#F08A1C", vozilo="Bus", od=0.0, do=6.0),
    dict(pitanje=PITANJA[1]["pitanje"], odgovor=PITANJA[1]["odgovor"], oznaka="Selten", boja="#22B37A", vozilo="Auto", od=6.0, do=10.0),
    dict(pitanje=PITANJA[5]["pitanje"], odgovor=PITANJA[5]["odgovor"], oznaka="SUPER SELTEN!", boja="#F5B70A", vozilo="Rakete", od=10.0, do=14.0),
]
ODGOVOR_OD = [2.0, 6.6, 10.4]                  # kad iskoči kartica odgovora (prvo pitanje samo 0-2 s)
CTA = dict(naslov="WIE WEIT?", podnaslov="Je seltener die Antwort, desto weiter!", domena="wieweit.com", od=14.0, do=17.0)
FONT_B = r"C:/Windows/Fonts/segoeuib.ttf"
FONT_R = r"C:/Windows/Fonts/segoeui.ttf"
# =====================================================================


def natpisi():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(PNG_MAPA, exist_ok=True)
    fb = lambda v: ImageFont.truetype(FONT_B if os.path.exists(FONT_B) else "arialbd.ttf", v)
    fr = lambda v: ImageFont.truetype(FONT_R if os.path.exists(FONT_R) else "arial.ttf", v)

    def prelomi(d, tekst, font, sirina):
        rijeci, redovi, red = tekst.split(), [], ""
        for r in rijeci:
            t = (red + " " + r).strip()
            if d.textlength(t, font=font) <= sirina: red = t
            else: redovi.append(red); red = r
        return redovi + ([red] if red else [])

    def kartica_pitanja(tekst):
        f = fb(46); m = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        redovi = prelomi(m, tekst, f, 900); vis = 40 + len(redovi) * 58 + 30
        im = Image.new("RGBA", (980, vis), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 979, vis - 1), 36, fill=(255, 255, 255, 240))
        for i, r in enumerate(redovi): d.text((40, 30 + i * 58), r, font=f, fill=(24, 30, 48, 255))
        return im

    def kartica_odgovora(o):
        im = Image.new("RGBA", (980, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 979, 169), 40, fill=(20, 26, 44, 235), outline=o["boja"], width=6)
        fv = fb(34); tv = o["vozilo"].upper(); wv = d.textlength(tv, font=fv) + 40
        d.rounded_rectangle((28, 28, 28 + wv, 82), 27, fill=o["boja"]); d.text((48, 31), tv, font=fv, fill=(20, 20, 20, 255))
        fa = fb(78); d.text((32, 82), o["odgovor"], font=fa, fill=(255, 255, 255, 255))
        fo = fb(38); to = o["oznaka"]; wo = d.textlength(to, font=fo) + 48
        d.rounded_rectangle((950 - wo, 100, 950, 152), 26, fill=o["boja"]); d.text((950 - wo + 24, 103), to, font=fo, fill=(20, 20, 20, 255))
        return im

    def kartica_cta():
        im = Image.new("RGBA", (980, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 979, 469), 48, fill=(255, 255, 255, 245))
        fn = fb(150); tn = CTA["naslov"]; d.text(((980 - d.textlength(tn, font=fn)) / 2, 40), tn, font=fn, fill=(20, 26, 44, 255))
        fp = fr(48)
        for i, r in enumerate(prelomi(d, CTA["podnaslov"], fp, 880)):
            d.text(((980 - d.textlength(r, font=fp)) / 2, 235 + i * 60), r, font=fp, fill=(40, 48, 70, 255))
        fd = fb(60); td = CTA["domena"]; wd = d.textlength(td, font=fd) + 80
        d.rounded_rectangle(((980 - wd) / 2, 350, (980 + wd) / 2, 440), 45, fill=(245, 183, 10, 255))
        d.text(((980 - wd) / 2 + 40, 357), td, font=fd, fill=(20, 26, 44, 255))
        return im

    def iskoci(t, t0, t1, ulaz=0.3, izlaz=0.2):
        """skala i prozirnost kartice u trenutku t: brzi ulaz (pop-in s malim prebačajem), kratki izlaz"""
        if t < t0 or t > t1: return 0.0, 0.0
        u = (t - t0) / ulaz
        sk = 1.0 if u >= 1 else 0.6 + 0.48 * math.sin(min(1, u) * math.pi * 0.62) / math.sin(math.pi * 0.62)
        if u >= 1: sk = 1.0 + 0.08 * max(0.0, 1 - (u - 1) * 3)
        a = min(1.0, u * 2, (t1 - t) / izlaz)
        return max(0.0, sk), max(0.0, a)

    def zalijepi(okvir, kartica, sredina, sk, a):
        if a <= 0 or sk <= 0: return
        w, h = int(kartica.width * sk), int(kartica.height * sk)
        k = kartica.resize((max(1, w), max(1, h)), Image.LANCZOS)
        if a < 1: k.putalpha(k.getchannel("A").point(lambda v: int(v * a)))
        okvir.alpha_composite(k, (int(sredina[0] - w / 2), int(sredina[1] - h / 2)))

    KP = [kartica_pitanja(o["pitanje"]) for o in ODGOVORI]; KO = [kartica_odgovora(o) for o in ODGOVORI]; KC = kartica_cta()
    for f in range(1, SLICICA + 1):
        t = (f - 1) / FPS; okvir = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for i, o in enumerate(ODGOVORI):
            kp = KP[i]; y_p = 40 + kp.height / 2
            sk, a = iskoci(t, o["od"], o["do"]); zalijepi(okvir, kp, (W / 2, y_p), sk, a)
            sk, a = iskoci(t, ODGOVOR_OD[i], o["do"]); zalijepi(okvir, KO[i], (W / 2, 40 + kp.height + 24 + 85), sk, a)
        sk, a = iskoci(t, CTA["od"], CTA["do"] + 1, ulaz=0.35); zalijepi(okvir, KC, (W / 2, 40 + 235), sk, a)
        okvir.save(PNG_MAPA + "n_%04d.png" % f, optimize=False, compress_level=3)
    print("NATPISI", SLICICA, "sličica u", PNG_MAPA)


def spoji():
    """u Blenderu (VSE): 3D video na kanalu 1, natpisi (PNG s prozirnošću) preko njega, izlaz MP4 1080 x 1920"""
    import bpy
    scn = bpy.context.scene
    scn.render.fps = FPS; scn.frame_start, scn.frame_end = 1, SLICICA
    scn.render.resolution_x, scn.render.resolution_y, scn.render.resolution_percentage = W, H, POSTO
    sed = scn.sequence_editor_create(); st = sed.strips if hasattr(sed, "strips") else sed.sequences   # prazna kolekcija je "False"
    v = st.new_movie("3D", VIDEO_3D, channel=1, frame_start=1, fit_method="FIT")          # proba 540 x 960 -> razvuče se na kadar
    sl = sorted(n for n in os.listdir(PNG_MAPA) if n.endswith(".png"))
    n = st.new_image("Natpisi", PNG_MAPA + sl[0], channel=2, frame_start=1, fit_method="FIT")
    for ime in sl[1:]: n.elements.append(ime)
    n.blend_type = "ALPHA_OVER"
    r = scn.render; r.use_sequencer = True; r.use_compositing = False
    im = r.image_settings
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"; r.ffmpeg.format = "MPEG4"; r.ffmpeg.codec = "H264"
    r.ffmpeg.constant_rate_factor = "HIGH"; r.ffmpeg.audio_codec = "NONE"
    r.filepath = IZLAZ; r.use_file_extension = False
    bpy.ops.render.render(animation=True)
    print("SPOJENO", IZLAZ)


if __name__ == "__main__":
    try:
        import bpy  # noqa: F401  (pokrenuto iz Blendera)
        spoji()
    except ImportError:
        natpisi()
        if "--samo-png" not in sys.argv:
            if not os.path.exists(VIDEO_3D):
                sys.exit("Nema 3D videa: " + VIDEO_3D + " - najprije Render Animation u EP24_Promo_3D.blend")
            subprocess.run([BLENDER, "-b", "--factory-startup", "--python", os.path.abspath(__file__)], check=True)

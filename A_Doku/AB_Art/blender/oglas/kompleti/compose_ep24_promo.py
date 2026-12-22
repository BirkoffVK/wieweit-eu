# compose_ep24_promo.py (21. 12. 2026.) - 2D natpisi (gornja trećina kadra) za EP24 promo i spajanje s 3D videom.
# Nova varijanta = promijeni CONFIG i pokreni ponovno; 3D se NE renderira ponovno.
#   1. natpisi + spajanje (treba 3D video: EP24_Promo_3D.blend, Render Animation s postavkama probe -> Video-MPEG-proba):
#        python compose_ep24_promo.py
#   2. samo natpisi (PNG sličice u render/ep24_natpisi/):
#        python compose_ep24_promo.py --samo-png
# Spajanje radi Blender (VSE, ugrađeni FFmpeg) - zasebni FFmpeg nije potreban; skripta ga sama pokrene.
# Tekstovi privremeni (pitanje br 5 iz Video-Karte/odgovori/pitanja.json, skraćeno) - Kresimir 21. 12.: ispravni odgovori dolaze kasnije.
# Izgled: vizualni identitet igre (logo, Poppins, plava #1C6E8C, žuta #F4B41E).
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

# vizualni identitet (B_App/web: og.png, wieweit-logo.svg, Poppins, boje iz globals.css)
FONTOVI = r"C:/B_U_26/wieweit-eu/B_App/web/public/fonts/poppins-latin-%d-normal.woff2"
PLAVA, ZUTA, ZELENA, SIVA = "#1C6E8C", "#F4B41E", "#2E9E5B", "#7C8A8F"
TAMNA, PODLOGA = (17, 17, 17, 255), (245, 246, 243, 248)

# Gemini 2 (21. 12.): JEDNO kratko pitanje 0-14 s, tri logična odgovora; tekst privremen (Kresimir: ispravni odgovori dolaze kasnije)
PITANJE = "Nenne ein Instrument der Volksmusik."
ODGOVORI = [   # odgovor, oznaka rijetkosti, boja oznake, boja teksta oznake, vozilo, od (s), do (s)
    dict(odgovor="Akkordeon", oznaka="Sehr häufig", boja=SIVA, tekst="#FFFFFF", vozilo="Bus", od=2.0, do=6.4),
    dict(odgovor="Hackbrett", oznaka="Selten", boja=ZELENA, tekst="#FFFFFF", vozilo="Auto", od=6.6, do=10.2),
    dict(odgovor="Maultrommel", oznaka="SUPER SELTEN!", boja=ZUTA, tekst="#111111", vozilo="Rakete", od=10.4, do=14.0),
]
PITANJE_OD, PITANJE_DO = 0.0, 14.0
CTA = dict(podnaslov="Je seltener die Antwort, desto weiter!", domena="wieweit.com", od=14.0, do=17.0)
# =====================================================================


def natpisi():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(PNG_MAPA, exist_ok=True)
    F = lambda tezina, v: ImageFont.truetype(FONTOVI % tezina, v)

    def prelomi(d, tekst, font, sirina):
        rijeci, redovi, red = tekst.split(), [], ""
        for r in rijeci:
            t = (red + " " + r).strip()
            if d.textlength(t, font=font) <= sirina: red = t
            else: redovi.append(red); red = r
        return redovi + ([red] if red else [])

    def logo(vis):
        """znak iz wieweit-logo.svg (viewBox 200 x 250), nacrtan u 4x pa smanjen; isječak x 26-170, y 21-211"""
        S = 4 * vis / 190.0; ox, oy = 26, 21
        P = lambda x, y: ((x - ox) * S, (y - oy) * S)
        im = Image.new("RGBA", (int(144 * S) + 1, int(190 * S) + 1), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        def kapsula(a, b, r):
            n = 24
            for i in range(n + 1):
                x = a[0] + (b[0] - a[0]) * i / n; y = a[1] + (b[1] - a[1]) * i / n
                (cx, cy) = P(x, y); d.ellipse((cx - r * S, cy - r * S, cx + r * S, cy + r * S), fill=PLAVA)
        def krug(c, r, boja=PLAVA):
            (cx, cy) = P(*c); d.ellipse((cx - r * S, cy - r * S, cx + r * S, cy + r * S), fill=boja)
        def bez(p0, p1, p2, p3, n=40):
            return [tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * p1[k] + 3 * (1 - t) * t * t * p2[k] + t ** 3 * p3[k] for k in (0, 1))
                    for t in (i / n for i in range(n + 1))]
        van = bez((112.67, 36.42), (80.08, 35.37), (49.78, 53.39), (34.83, 82.60)) + bez((34.83, 82.60), (19.88, 111.82), (22.84, 147.14), (42.45, 173.40))
        unu = bez((54.895, 164.105), (38.83, 142.59), (36.40, 113.64), (48.66, 89.68)) + bez((48.66, 89.68), (60.92, 65.72), (85.60, 51.09), (112.17, 51.94))
        d.polygon([P(*q) for q in van + unu], fill=PLAVA)
        krug((48.67, 168.75), 7.77); krug((112.42, 44.18), 7.77)
        kapsula((146.76, 77.96), (146.76, 166.15), 7.48); kapsula((88.65, 148.15), (75.88, 170.03), 7.5); kapsula((89.33, 194.04), (118.67, 194.18), 7.32)
        krug((61.50, 194.0), 16); krug((146.51, 194.14), 16); krug((104.01, 122.16), 18); krug((146.74, 43.96), 22, ZUTA)
        return im.resize((im.width // 4, im.height // 4), Image.LANCZOS)

    def naziv(d, x, y, f):
        """„Wie weit“ tamno + „?“ žuto (kao og.png), y = osnovna linija"""
        d.text((x, y), "Wie weit", font=f, fill=TAMNA, anchor="ls")
        d.text((x + d.textlength("Wie weit", font=f), y), "?", font=f, fill=ZUTA, anchor="ls")
        return d.textlength("Wie weit?", font=f)

    def zaglavlje():
        lg = logo(92); f = F(700, 56); m = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        w = 28 + lg.width + 18 + int(m.textlength("Wie weit?", font=f)) + 34
        im = Image.new("RGBA", (w, 124), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, 123), 62, fill=PODLOGA)
        im.alpha_composite(lg, (28, (124 - lg.height) // 2)); naziv(d, 28 + lg.width + 18, 82, f)
        return im

    def kartica_pitanja(tekst):
        f = F(600, 50); m = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        redovi = prelomi(m, tekst, f, 880); vis = 56 + len(redovi) * 66 + 40
        im = Image.new("RGBA", (980, vis), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 979, vis - 1), 36, fill=PLAVA)
        d.rounded_rectangle((14, 0, 979, vis - 1), 36, fill=(255, 255, 255, 250))
        for i, r in enumerate(redovi): d.text((52, 56 + 48 + i * 66), r, font=f, fill=TAMNA, anchor="ls")
        return im

    def kartica_odgovora(o):
        vis = 210
        im = Image.new("RGBA", (980, vis), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 979, vis - 1), 40, fill=(255, 255, 255, 250), outline=PLAVA, width=6)
        fv = F(700, 32); tv = o["vozilo"].upper(); wv = d.textlength(tv, font=fv) + 44
        d.rounded_rectangle((32, 28, 32 + wv, 80), 26, fill=PLAVA); d.text((32 + wv / 2, 55), tv, font=fv, fill="#FFFFFF", anchor="mm")
        fo = F(700, 36); to = o["oznaka"]; wo = d.textlength(to, font=fo) + 52
        d.rounded_rectangle((946 - wo, 26, 946, 82), 28, fill=o["boja"]); d.text((946 - wo / 2, 55), to, font=fo, fill=o["tekst"], anchor="mm")
        fa = F(700, 80); d.text((34, 166), o["odgovor"], font=fa, fill=TAMNA, anchor="ls")   # osnovna linija 166: silazni potezi ostaju u kartici
        return im

    def kartica_cta():
        vis = 590
        im = Image.new("RGBA", (980, vis), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 979, vis - 1), 48, fill=PLAVA)
        d.rounded_rectangle((0, 0, 979, vis - 17), 48, fill=(245, 246, 243, 252))
        lg = logo(190); fn = F(700, 116); m = d.textlength("Wie weit?", font=fn)
        x0 = (980 - (lg.width + 26 + m)) / 2
        im.alpha_composite(lg, (int(x0), 36)); naziv(d, x0 + lg.width + 26, 170, fn)
        fp = F(500, 44)
        for i, r in enumerate(prelomi(d, CTA["podnaslov"], fp, 880)):
            d.text((490, 300 + i * 60), r, font=fp, fill=PLAVA, anchor="mm")
        fd = F(700, 58); td = CTA["domena"]; wd = d.textlength(td, font=fd) + 96
        d.rounded_rectangle(((980 - wd) / 2, 430, (980 + wd) / 2, 530), 50, fill=ZUTA)
        d.text((490, 480), td, font=fd, fill=TAMNA, anchor="mm")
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

    ZG = zaglavlje(); KP = kartica_pitanja(PITANJE); KO = [kartica_odgovora(o) for o in ODGOVORI]; KC = kartica_cta()
    y_zg = 30 + ZG.height / 2; y_p = 30 + ZG.height + 22 + KP.height / 2; y_o = 30 + ZG.height + 22 + KP.height + 22 + KO[0].height / 2
    kraj = SLICICA / FPS + 1                                       # CTA ostaje do zadnje sličice (bez izlaza)
    for f in range(1, SLICICA + 1):
        t = (f - 1) / FPS; okvir = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sk, a = iskoci(t, 0.0, CTA["od"], ulaz=0.25); zalijepi(okvir, ZG, (50 + ZG.width / 2, y_zg), 1.0, a)
        sk, a = iskoci(t, PITANJE_OD, PITANJE_DO); zalijepi(okvir, KP, (W / 2, y_p), sk, a)
        for i, o in enumerate(ODGOVORI):
            sk, a = iskoci(t, o["od"], o["do"]); zalijepi(okvir, KO[i], (W / 2, y_o), sk, a)
        sk, a = iskoci(t, CTA["od"], kraj, ulaz=0.35); zalijepi(okvir, KC, (W / 2, 30 + KC.height / 2), sk, a)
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
    scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"   # bez AgX preko gotovog videa (inače sivo i mutno)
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

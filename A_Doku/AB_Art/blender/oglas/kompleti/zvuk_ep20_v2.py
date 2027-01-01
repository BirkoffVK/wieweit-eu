# zvuk_ep20_v2.py (29. 12. 2026.) - zvuk za skeč EP20, ver2: isti efekti kao zvuk_ep20.py i crkutanje likova (zvuk_alati.py), bez glazbe.
# Svi zvukovi nastaju ovdje iz formula (numpy), nema tuđih snimaka. Izvorni video se samo čita.
#   blender -b --factory-startup --python-exit-code 1 --python zvuk_ep20_v2.py -- <radna mapa za WAV> [samo-wav]
# Sličice su iz ep20_savrsena_kapa.py, provjerene na gotovom videu (24 sl./s).
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zvuk_alati as Z

arg = sys.argv[sys.argv.index("--") + 1:]
WAV = os.path.join(arg[0], "EP20-Dnevni_1080.wav")
MPEG = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "Video-MPEG-proba"))
IZVOR = os.path.join(MPEG, "Exx-Skecevi", "EP20-Dnevni_1080.mp4")
IZLAZ = os.path.join(os.path.dirname(MPEG), "A_Video_Zvuk", "EP20-Dnevni_1080_zvuk_ver2.mp4")   # Kresimir 29. 12.: videa sa zvukom (bez glazbe) idu ovamo
SR, FPS, SLICICA = 48000, 24, 240
N = SR * SLICICA // FPS
rng = np.random.default_rng(20)
mix = np.zeros((N, 2)); soba = np.zeros((N, 2))
MALI, CURA, SREDINA = -0.35, 0.3, 0.0                                     # položaj u kadru: mali lijevo, cura desno


def t_(sek): return np.arange(int(sek * SR)) / SR


def ovoj(n, ulaz, izlaz):                                                 # meki početak i kraj (sekunde)
    e = np.ones(n); a, b = max(2, int(ulaz * SR)), max(2, int(izlaz * SR))
    e[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2; e[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return e


def sum_pojas(n, od, do):                                                 # šum samo između dviju frekvencija
    X = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / (1 + (od / np.maximum(f, 1)) ** 4) / (1 + (f / do) ** 4)
    x = np.fft.irfft(X, n); return x / np.max(np.abs(x))


def sum_klizi(f0, q):                                                     # šum kroz filtar koji mijenja visinu (f0 = niz)
    x = rng.standard_normal(len(f0)); y = np.zeros(len(f0)); lo = ba = 0.0
    g = 2 * np.sin(np.pi * np.minimum(f0, SR / 7) / SR)
    for i in range(len(f0)):
        lo += g[i] * ba; hi = x[i] - lo - ba / q; ba += g[i] * hi; y[i] = ba
    return y / np.max(np.abs(y))


def ton(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)


def stavi(kadar, x, jacina, mjesto=SREDINA, jeka=0.18):                   # kadar = sličica na kojoj zvuk počinje
    i = int(round((kadar - 1) / FPS * SR)); x = x[:max(0, N - i)] * jacina; k = (mjesto + 1) * np.pi / 4
    s = np.stack([x * np.cos(k), x * np.sin(k)], 1)
    mix[i:i + len(x)] += s; soba[i:i + len(x)] += s * jeka


# ---------------- zvukovi ----------------
def zamah(sek, dolje, gore):                                              # zrak: tiho - jače - tiho
    t = t_(sek); u = t / sek
    return sum_klizi(dolje + (gore - dolje) * np.sin(np.pi * u), 1.4) * np.sin(np.pi * u) ** 1.5


def zvoncic():                                                            # namig
    t = t_(0.55); return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((2350, 1, 9), (4720, 0.4, 14), (7100, 0.15, 22))) * ovoj(len(t), 0.002, 0.05)


def povlaci(sek):                                                         # filc po drvenom stolu
    n = int(sek * SR); return sum_pojas(n, 250, 1700) * (0.6 + 0.4 * np.abs(sum_pojas(n, 8, 30))) * ovoj(n, 0.03, 0.06)


def let(sek):                                                             # fućkalica: gore pa dolje
    t = t_(sek); u = t / sek; f = 480 + 620 * np.sin(np.pi * u ** 0.85) + 10 * np.sin(2 * np.pi * 7 * t)
    return (ton(f) + 0.18 * ton(2 * f) + 0.06 * sum_pojas(len(t), 900, 3000)) * ovoj(len(t), 0.03, 0.05)


def flop():                                                               # velika meka kapa sjedne
    t = t_(0.42); n = len(t)
    return 0.95 * ton(62 + 95 * np.exp(-t * 28)) * np.exp(-t * 13) + 0.55 * sum_pojas(n, 120, 900) * np.exp(-t * 30) + 0.12 * sum_pojas(n, 900, 3500) * np.exp(-t * 16)


def pop(f0, f1, sek=0.09):                                                # mali čep
    t = t_(sek); return ton(f0 + (f1 - f0) * (t / sek) ** 0.6) * np.exp(-t * 32) * ovoj(len(t), 0.0015, 0.02)


def kuc(f, pad=70):                                                       # sitan drveni dodir
    t = t_(0.09); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.7 * t)) * np.exp(-t * pad) * ovoj(len(t), 0.001, 0.02)


def skripa(sek):                                                          # kapa klizi natrag: kratki trzaji koji se penju
    t = t_(sek); u = t / sek; f = 330 + 420 * u ** 1.4 + 22 * np.sin(2 * np.pi * 5 * t); trzaj = 0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(13 + 11 * u) / SR)
    s = ton(f) + 0.45 * ton(2 * f) + 0.25 * ton(3 * f)
    return (0.6 * s + 0.35 * sum_pojas(len(t), 500, 2500)) * trzaj ** 1.6 * ovoj(len(t), 0.08, 0.06) * (0.45 + 0.55 * u)


# ---------------- raspored (sličica, zvuk, jačina, mjesto) ----------------
_tih = sum_pojas(N, 90, 700); mix += np.stack([_tih, np.roll(_tih, 700)], 1) * 0.006 * ovoj(N, 0.3, 0.3)[:, None]      # jedva čujna soba
stavi(33, zamah(0.28, 350, 1100), 0.24, MALI)                             # mali okrene glavu prema njoj
stavi(37, zamah(0.28, 400, 1300), 0.20, CURA)                             # ona prema njemu
stavi(52, zvoncic(), 0.16, MALI)                                          # namig
stavi(65, povlaci(0.36), 0.30, MALI)                                      # povuče veliku kapu sa stola
stavi(74, zamah(0.30, 300, 1500), 0.24, MALI)                             # zamah
stavi(78, let(0.53), 0.17, MALI)                                          # kapa leti
stavi(91, flop(), 0.55, MALI, 0.25)                                       # sjedne mu preko lica
stavi(80, kuc(1500), 0.14, CURA)                                          # ona uhvati malu kapu
stavi(101, pop(520, 1250), 0.42, CURA, 0.25)                              # mala kapa sjedne na tjeme
stavi(117, zamah(0.22, 450, 1500), 0.24, CURA)                            # ona ga ugleda pod kapom
stavi(140, zamah(0.40, 250, 800), 0.20, MALI); stavi(149, skripa(0.75), 0.36, MALI)                                       # zabaci glavu, kapa klizi natrag
stavi(164, pop(380, 900), 0.40, MALI, 0.25); stavi(167, pop(480, 1150), 0.40, MALI, 0.25)      # oči provire: jedno, drugo
stavi(189, zamah(0.26, 350, 1100), 0.24, MALI)                            # okrene se prema njoj
for i in range(6): stavi(206 + i * 3.0, kuc(620 + 160 * (i % 2), 45), 0.20 * (1 - 0.08 * i), MALI)                      # mrda ušima
stavi(218, kuc(2100, 90), 0.16, CURA); stavi(226, kuc(2500, 90), 0.16, CURA)                                            # spori treptaj: zatvori, otvori

# glasovi likova, isti kao u ostalim videima (jačina, mjesto)
Z.pocetak(SLICICA, seed=20)
stavi(40, Z.crkut("mali", "pitanje"), 0.35, MALI, 0.12)                   # mali pita nju, pa namigne
stavi(119, Z.crkut("cura", "cudjenje"), 0.37, CURA, 0.12)                 # ona ga ugleda pod velikom kapom
stavi(192, Z.crkut("mali", "veselje"), 0.39, MALI, 0.12)                  # nasmije joj se ispod kape

# mala soba: kratka jeka
n_j = int(0.32 * SR); od = np.exp(-np.arange(n_j) / SR * 17)
for c in range(2):
    ir = rng.standard_normal(n_j) * od; ir[:int(0.006 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2)); m = N + n_j
    mix[:, c] += np.fft.irfft(np.fft.rfft(soba[:, c], m) * np.fft.rfft(ir, m), m)[:N]
mix = np.tanh(mix * 1.25); mix *= 10 ** (-2 / 20) / np.max(np.abs(mix)); mix *= ovoj(N, 0.01, 0.08)[:, None]             # vrh na -2 dB
os.makedirs(arg[0], exist_ok=True)
with wave.open(WAV, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
np.save(os.path.join(arg[0], "EP20_mix.npy"), mix.astype("f4"))
print("WAV", WAV, "vrh %.2f" % np.max(np.abs(mix)), "RMS %.1f dB" % (20 * np.log10(np.sqrt(np.mean(mix ** 2)))))

# ---------------- spajanje u novu datoteku (izvorni video ostaje isti) ----------------
if "samo-wav" not in arg:
    import bpy
    scn = bpy.context.scene; st = scn.sequence_editor_create().strips; r = scn.render; f = r.ffmpeg
    v = st.new_movie("Video", IZVOR, channel=1, frame_start=1); assert v.frame_final_duration == SLICICA, v.frame_final_duration
    st.new_sound("Efekti", WAV, channel=2, frame_start=1)
    scn.frame_start, scn.frame_end = 1, SLICICA; r.fps, r.fps_base = FPS, 1.0
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
    scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"
    r.use_sequencer = True; r.use_compositing = False; im = r.image_settings
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"; im.color_mode = "RGB"
    f.format = "MPEG4"; f.codec = "H264"; f.constant_rate_factor = "PERC_LOSSLESS"; f.ffmpeg_preset = "GOOD"
    f.audio_codec = "AAC"; f.audio_bitrate = 192; f.audio_mixrate = SR; f.audio_channels = "STEREO"
    r.use_file_extension = False; r.filepath = IZLAZ
    bpy.ops.render.render(animation=True); print("SPOJENO", IZLAZ)

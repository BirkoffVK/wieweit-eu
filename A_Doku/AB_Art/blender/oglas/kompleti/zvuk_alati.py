# zvuk_alati.py (29. 12. 2026.) - zajednički alati za zvuk skečeva i oglasa: efekti i crkutanje likova (bez riječi), bez glazbe.
# Zvukovi nastaju iz formula (numpy), nema tuđih snimaka. Zvukove iz odobrene probe EP20 (zvuk_ep20.py) ne mijenjati.
# Uporaba (uzor zvuk_ep25.py):
#   import zvuk_alati as Z
#   Z.pocetak(266); Z.stavi(sličica, Z.pop(520, 1250), jačina, mjesto); Z.zavrsi("Exx-Skecevi/EP25-Aerodrom_1080.mp4", radna_mapa)
# Izvorni video se samo čita; novi ide u A_Video_Zvuk/<ime>_zvuk.mp4.
import os, wave
import numpy as np

SR, FPS = 48000, 24
AB_ART = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
IZVORI, CILJ = os.path.join(AB_ART, "Video-MPEG-proba"), os.path.join(AB_ART, "A_Video_Zvuk")
S = {}                                                                    # stanje: N, mix, soba, dogadjaji


def pocetak(slicica, seed=20):
    S.update(slicica=slicica, N=SR * slicica // FPS, rng=np.random.default_rng(seed), dog=[])
    S["mix"] = np.zeros((S["N"], 2)); S["soba"] = np.zeros((S["N"], 2))
    x = sum_pojas(S["N"], 90, 700)                                        # jedva čujna soba
    S["mix"] += np.stack([x, np.roll(x, 700)], 1) * 0.006 * ovoj(S["N"], 0.3, 0.3)[:, None]


def stavi(kadar, x, jacina, mjesto=0.0, jeka=0.18, ime=None):             # kadar = sličica početka; mjesto -1 lijevo … 1 desno
    N = S["N"]; i = int(round((kadar - 1) / FPS * SR)); x = x[:max(0, N - i)] * jacina; k = (mjesto + 1) * np.pi / 4
    s = np.stack([x * np.cos(k), x * np.sin(k)], 1); S["mix"][i:i + len(x)] += s; S["soba"][i:i + len(x)] += s * jeka
    if ime: S["dog"].append((ime, kadar, min(0.4, len(x) / SR)))


# ---------------- osnovno ----------------
def t_(sek): return np.arange(int(sek * SR)) / SR
def ton(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)


def ovoj(n, ulaz, izlaz):                                                 # meki početak i kraj (sekunde)
    e = np.ones(n); a, b = max(2, int(ulaz * SR)), max(2, int(izlaz * SR))
    e[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2; e[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return e


def sum_pojas(n, od, do):                                                 # šum samo između dviju frekvencija
    X = np.fft.rfft(S["rng"].standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / (1 + (od / np.maximum(f, 1)) ** 4) / (1 + (f / do) ** 4)
    x = np.fft.irfft(X, n); return x / np.max(np.abs(x))


def sum_klizi(f0, q):                                                     # šum kroz filtar koji mijenja visinu (f0 = niz)
    x = S["rng"].standard_normal(len(f0)); y = np.zeros(len(f0)); lo = ba = 0.0
    g = 2 * np.sin(np.pi * np.minimum(f0, SR / 7) / SR)
    for i in range(len(f0)):
        lo += g[i] * ba; hi = x[i] - lo - ba / q; ba += g[i] * hi; y[i] = ba
    return y / np.max(np.abs(y))


# ---------------- iz EP20 (odobreno 29. 12.) ----------------
def zamah(sek, dolje, gore):                                              # zrak: okret glave, ruka, bacanje
    u = t_(sek) / sek; return sum_klizi(dolje + (gore - dolje) * np.sin(np.pi * u), 1.4) * np.sin(np.pi * u) ** 1.5


def zvoncic():                                                            # namig
    t = t_(0.55); return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((2350, 1, 9), (4720, 0.4, 14), (7100, 0.15, 22))) * ovoj(len(t), 0.002, 0.05)


def pop(f0, f1, sek=0.09):                                                # mali čep
    t = t_(sek); return ton(f0 + (f1 - f0) * (t / sek) ** 0.6) * np.exp(-t * 32) * ovoj(len(t), 0.0015, 0.02)


def kuc(f, pad=70):                                                       # sitan drveni dodir (uši, treptaj, njihanje)
    t = t_(0.09); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.7 * t)) * np.exp(-t * pad) * ovoj(len(t), 0.001, 0.02)


# ---------------- novo uz EP25 ----------------
def klak(visina=1.0):                                                     # tvrdi kofer udari u kofer
    t = t_(0.22); n = len(t)
    tijelo = sum(a * np.sin(2 * np.pi * f * visina * t) * np.exp(-t * d) for f, a, d in ((235, 1, 26), (520, 0.7, 34), (930, 0.45, 48), (1710, 0.2, 70)))
    x = tijelo + 0.7 * sum_pojas(n, 500, 3200) * np.exp(-t * 75); return x / np.max(np.abs(x)) * ovoj(n, 0.0008, 0.03)


def tres(visina=1.0, zveket=0.35):                                        # kofer padne na pod: tup udarac, plastika i kotačići
    t = t_(0.6); n = len(t); x = 0.9 * ton((70 + 90 * np.exp(-t * 30)) * visina) * np.exp(-t * 12) + 0.6 * sum_pojas(n, 180, 1400) * np.exp(-t * 28)
    x[:int(0.22 * SR)] += 0.45 * klak(0.75 * visina)
    for o, a in ((0.075, 1.0), (0.125, 0.7), (0.165, 0.45), (0.195, 0.3)):                                  # kotačići zazveckaju
        i = int(o * SR); k = kuc(1150 * visina, 60); x[i:i + len(k)] += zveket * a * k
    return x / np.max(np.abs(x)) * ovoj(n, 0.0008, 0.1)


def skripi(sek, f0, f1, trzaja=14):                                       # plastika / drvo škripi dok se naginje
    t = t_(sek); u = t / sek; f = f0 + (f1 - f0) * u; tr = (0.5 + 0.5 * np.sin(2 * np.pi * trzaja * t)) ** 1.6
    return (0.6 * ton(f) + 0.27 * ton(2 * f) + 0.15 * ton(3 * f) + 0.3 * sum_pojas(len(t), 500, 2500)) * tr * ovoj(len(t), 0.05, 0.05)


def fuckalica(sek, f0, f1):                                               # klizeći zvižduk (pad: f0 > f1)
    t = t_(sek); u = t / sek; f = f0 * (f1 / f0) ** (u ** 1.3) + 9 * np.sin(2 * np.pi * 7 * t)
    return (ton(f) + 0.18 * ton(2 * f) + 0.06 * sum_pojas(len(t), 900, 3000)) * ovoj(len(t), 0.03, 0.03)


def opruga(sek=0.3, f0=210, f1=430):                                      # poskok: „boing“
    t = t_(sek); u = t / sek; f = (f0 + (f1 - f0) * u ** 0.7) * (1 + 0.07 * np.sin(2 * np.pi * 26 * t) * (1 - u))
    return (ton(f) + 0.35 * ton(2 * f) + 0.15 * ton(3 * f)) * np.exp(-t * 7) * ovoj(len(t), 0.004, 0.06)


def korak(visina=1.0):                                                    # cipela na podu
    t = t_(0.14); x = ton((85 + 75 * np.exp(-t * 60)) * visina) * np.exp(-t * 38) + 0.5 * sum_pojas(len(t), 350, 2200) * np.exp(-t * 65)
    return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.03)


def taps():                                                               # dlan po koferu
    t = t_(0.16); x = 0.7 * np.sin(2 * np.pi * 310 * t) * np.exp(-t * 45) + sum_pojas(len(t), 350, 1900) * np.exp(-t * 60)
    return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.03)


# ---------------- novo uz EP13 ----------------
def suska(sek, gustoca=70):                                               # papir se gužva u ruci: mnogo sitnih pucketaja
    n = int(sek * SR); x = 0.12 * sum_pojas(n, 1500, 6000)
    for _ in range(int(gustoca * sek)):
        i = int(S["rng"].integers(0, max(1, n - 900))); m = int(S["rng"].integers(150, 900))
        x[i:i + m] += sum_pojas(m, 1200, 7000) * np.exp(-np.arange(m) / m * 5) * S["rng"].uniform(0.2, 1.0)
    return x / np.max(np.abs(x)) * ovoj(n, 0.03, 0.08)


def papir(visina=1.0):                                                    # papirnata kuglica padne na pod: lagano „pat“
    t = t_(0.12); x = 0.6 * ton((190 + 160 * np.exp(-t * 70)) * visina) * np.exp(-t * 55) + 0.8 * sum_pojas(len(t), 700, 4200) * np.exp(-t * 70)
    return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.02)


def kosara():                                                             # pogodak u prazan koš: šuplje „tunk“ koje kratko zvoni
    t = t_(0.7); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((196, 1, 9), (415, 0.75, 11), (742, 0.4, 14), (1290, 0.22, 20), (2080, 0.1, 30)))
    x += 0.5 * sum_pojas(len(t), 400, 3500) * np.exp(-t * 60); return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.12)


# ---------------- novo uz EP14 ----------------
def karton(visina=1.0):                                                   # kartonska kutija sjedne na pod ili netko stane na nju: šuplje „bup“
    t = t_(0.32); x = 0.8 * ton((118 + 70 * np.exp(-t * 45)) * visina) * np.exp(-t * 20) + 0.45 * np.sin(2 * np.pi * 287 * visina * t) * np.exp(-t * 30)
    x += 0.55 * sum_pojas(len(t), 250, 1800) * np.exp(-t * 42); return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.06)


def karton_klizi(sek):                                                    # dlanovi po kartonu, kutija se odvoji od poda
    n = int(sek * SR); x = sum_pojas(n, 450, 2600) * (0.55 + 0.45 * np.abs(sum_pojas(n, 10, 45)))
    return x / np.max(np.abs(x)) * ovoj(n, 0.04, 0.10)


# ---------------- glasovi likova: crkutanje (Krešimir 29. 12.: „kao govor, super“; nastalo iz skripi() u EP14) ----------------
GLAS = {"mali": (470, 16), "cura": (370, 14), "srednji": (250, 11)}       # visina (Hz) i titraja u sekundi; mali "pitanje" = zvuk iz EP14
GOVOR = {                                                                 # slogovi: (sekunde, početak, kraj) kao udio visine; hrapavost
    "pitanje":  (((0.32, 0.81, 1.19),), 1.0),
    "cudjenje": (((0.24, 0.95, 1.65),), 1.0),
    "tuga":     (((0.42, 1.10, 0.70),), 1.0),
    "veselje":  (((0.13, 1.00, 1.30), (0.13, 1.10, 1.45), (0.20, 1.20, 1.65)), 0.8),
    "smijeh":   (((0.11, 1.50, 1.30), (0.11, 1.45, 1.25), (0.11, 1.38, 1.18), (0.14, 1.30, 1.05)), 0.8),
    "da":       (((0.15, 0.95, 0.85), (0.24, 0.95, 1.20)), 0.8),
    "ljutnja":  (((0.20, 0.95, 0.80), (0.15, 0.90, 0.78), (0.30, 0.85, 0.62)), 2.0),
    "napor":    (((0.45, 0.70, 0.95), (0.45, 0.75, 1.10)), 2.0),
    "zalet":    (((0.45, 0.70, 1.60),), 1.8),
    "uzbuna":   (((0.16, 1.30, 1.70), (0.50, 1.75, 0.95)), 1.0),
    "hop":      (((0.17, 0.95, 1.50),), 1.0),                                 # EP27: uz svaki skok
}


def crkut(lik, sto):
    f, tr = GLAS[lik]; slogovi, hrap = GOVOR[sto]; van = []
    for sek, a, b in slogovi:
        t = t_(sek); u = t / sek; fr = f * (a + (b - a) * u); d = min(0.05, sek * 0.28)
        titra = (0.5 + 0.5 * np.sin(2 * np.pi * tr * (1.35 if hrap > 1.5 else 1.0) * t)) ** 1.6
        van += [(0.6 * ton(fr) + 0.27 * ton(2 * fr) + 0.15 * ton(3 * fr) + 0.3 * hrap * sum_pojas(len(t), 500, 2500)) * titra * ovoj(len(t), d, d), np.zeros(int(0.035 * SR))]
    x = np.concatenate(van); return x / np.max(np.abs(x))


# ---------------- novo uz EP26 ----------------
def staklo():                                                             # tijelo udari u staklena vrata: tup udarac i drhtaj stakla
    t = t_(0.55); x = 0.9 * ton(95 + 80 * np.exp(-t * 40)) * np.exp(-t * 16) + 0.4 * sum_pojas(len(t), 250, 1800) * np.exp(-t * 45)
    x += sum(a * np.sin(2 * np.pi * f_ * t) * np.exp(-t * d) for f_, a, d in ((640, 0.4, 14), (1370, 0.28, 13), (2240, 0.16, 16))) * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * t))
    return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.1)


def grebe(sek):                                                           # noge stolice po podu
    t = t_(sek); n = len(t); u = t / sek; tr = 0.45 + 0.55 * np.abs(np.sin(np.pi * 27 * t + 2 * sum_pojas(n, 2, 12)))
    x = (sum_pojas(n, 300, 1700) + 0.5 * ton(205 + 40 * u) + 0.3 * ton(415 + 80 * u)) * tr * ovoj(n, 0.03, 0.06); return x / np.max(np.abs(x))


def proklizi(sek):                                                        # potplati kližu po podu i stanu
    t = t_(sek); n = len(t); u = t / sek; f = 980 - 420 * u + 35 * np.sin(2 * np.pi * 23 * t)
    x = (0.45 * ton(f) + 0.2 * ton(2 * f) + 0.7 * sum_pojas(n, 700, 4200)) * (1 - 0.55 * u) * ovoj(n, 0.02, 0.12); return x / np.max(np.abs(x))


# ---------------- novo uz EP27 ----------------
def autobus(sek, vrh):                                                    # prolazak: brujanje raste do trenutka vrh (s), pa se udalji i ton padne
    t = t_(sek); n = len(t); d = t - vrh; g = np.where(d < 0, 1 / (1 + (d / 0.62) ** 2), 1 / (1 + (d / 0.42) ** 2))
    f = 88 * (1.06 - 0.12 / (1 + np.exp(-d * 7))); mot = sum(ton(f * k) / k ** 0.7 for k in (1, 2, 3, 4, 6)) * (0.8 + 0.2 * np.sin(2 * np.pi * 13 * t))
    x = (0.5 * mot + 0.5 * sum_pojas(n, 120, 700) + 0.45 * sum_pojas(n, 700, 3200) * g) * g * ovoj(n, 0.3, 0.5); return x / np.max(np.abs(x))


def lisce(sek):                                                           # grana se strese: šuštanje u nekoliko naleta
    t = t_(sek); n = len(t); nalet = 0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 3.1 * t + 0.6))
    x = (sum_pojas(n, 1800, 8000) + 0.5 * sum_pojas(n, 600, 1800)) * (0.55 + 0.45 * np.abs(sum_pojas(n, 8, 40))) * nalet * np.exp(-t * 2.2 / sek) * ovoj(n, 0.01, 0.12)
    return x / np.max(np.abs(x))


def lopta():                                                              # napuhana lopta u rukama: šupalj "bok"
    t = t_(0.26); x = ton(175 + 130 * np.exp(-t * 45)) * np.exp(-t * 20) + 0.35 * ton(520 + 120 * np.exp(-t * 50)) * np.exp(-t * 38) + 0.25 * sum_pojas(len(t), 700, 3000) * np.exp(-t * 90)
    return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.05)


# ---------------- novo uz EP28 ----------------
def televizor(pali):                                                      # slika se sažme u crtu (ton padne) ili raširi (ton se digne)
    t = t_(0.42); u = t / 0.42; f = 260 + 1500 * u ** 1.6 if pali else 1900 * (1 - u) ** 2 + 130
    x = (0.6 * ton(f) + 0.25 * ton(2 * f)) * (0.35 + 0.65 * u if pali else (1 - u) ** 0.8) + 0.5 * ton(120 + 60 * np.exp(-t * 60)) * np.exp(-t * 26) + 0.25 * sum_pojas(len(t), 2500, 9000) * np.exp(-t * 14)
    return x / np.max(np.abs(x)) * ovoj(len(t), 0.002, 0.08)


def kauc():                                                               # tijelo padne u jastuke: mekan udarac i prigušena opruga
    t = t_(0.55); n = len(t); x = ton(82 + 75 * np.exp(-t * 28)) * np.exp(-t * 13) + 0.55 * sum_pojas(n, 180, 1100) * np.exp(-t * 22)
    x += 0.22 * ton(330 * (1 + 0.05 * np.sin(2 * np.pi * 17 * t))) * np.exp(-t * 9); return x / np.max(np.abs(x)) * ovoj(n, 0.003, 0.12)


# ---------------- novo uz EP29 ----------------
def hladnjak():                                                           # guma se odlijepi, vrata se otvore, boce u vratima zveckaju
    t = t_(0.75); n = len(t); x = ton(150 + 190 * np.exp(-t * 30)) * np.exp(-t * 24) + 0.8 * sum_pojas(n, 250, 1600) * np.exp(-t * 28)
    x += 0.28 * sum_pojas(n, 400, 2200) * np.sin(np.pi * np.clip(t / 0.32, 0, 1)) ** 2
    for t0, f, g in ((0.27, 2350, 0.30), (0.31, 2910, 0.24), (0.37, 2520, 0.20), (0.46, 3080, 0.12)):
        d = np.clip(t - t0, 0, None); x += (t >= t0) * g * (np.sin(2 * np.pi * f * d) + 0.4 * np.sin(2 * np.pi * 1.51 * f * d)) * np.exp(-d * 32)
    return x / np.max(np.abs(x)) * ovoj(n, 0.002, 0.1)


def tanjur(visina=1.0):                                                   # tanjur s tortom takne stol ili policu
    t = t_(0.45); x = sum(a * np.sin(2 * np.pi * f * visina * t) * np.exp(-t * d) for f, a, d in ((1180, 0.6, 17), (2070, 0.45, 20), (3260, 0.25, 28), (4400, 0.12, 36)))
    x += 0.7 * ton(190 * visina) * np.exp(-t * 40) + 0.35 * sum_pojas(len(t), 500, 3000) * np.exp(-t * 80); return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.08)


# ---------------- novo uz EP30 ----------------
def tipkanje(sek, brzina=8.5):                                            # tipkovnica: neravnomjerni sitni udarci, svaki malo drukčiji
    n = int(sek * SR); x = np.zeros(n + SR // 10); r = S["rng"]; p = 0.03
    while p < sek - 0.05:
        t = t_(0.05); v = r.uniform(0.85, 1.2)
        y = 0.6 * np.sin(2 * np.pi * 620 * v * t) * np.exp(-t * 110) + 0.35 * np.sin(2 * np.pi * 1650 * v * t) * np.exp(-t * 150) + 0.8 * sum_pojas(len(t), 900, 5500) * np.exp(-t * 170)
        i = int(p * SR); x[i:i + len(t)] += y * r.uniform(0.5, 1.0) * ovoj(len(t), 0.0008, 0.01); p += r.uniform(0.55, 1.5) / brzina
    x = x[:n]; return x / np.max(np.abs(x)) * ovoj(n, 0.001, 0.005)


def prekidac(pali):                                                       # sklopka "klik-klak"; pri paljenju svjetlo kratko zazvoni, pri gašenju ton padne
    t = t_(0.5); n = len(t); x = np.zeros(n)
    for t0, f, g in ((0.0, 1500 if pali else 1050, 1.0), (0.035, 2100 if pali else 760, 0.7)):
        d = np.clip(t - t0, 0, None); x += (t >= t0) * g * (np.sin(2 * np.pi * f * d) + 0.7 * np.sin(2 * np.pi * 0.41 * f * d)) * np.exp(-d * 90)
    x += 0.3 * ton(520 + 620 * np.clip(t / 0.12, 0, 1)) * np.exp(-t * 9) * ovoj(n, 0.03, 0.2) if pali else 0.45 * ton(430 * np.exp(-t * 4.5) + 70) * np.exp(-t * 7)
    return x / np.max(np.abs(x)) * ovoj(n, 0.0008, 0.1)


# ---------------- novo uz EP24 (oglasi) ----------------
def kartica(razina):                                                      # kartica odgovora iskoči: 1 često, 2 rijetko, 3 super rijetko (što rjeđe, to više i svjetlije)
    n = int(1.1 * SR); x = np.zeros(n); p_ = pop(260 + 60 * razina, 620 + 140 * razina, 0.10); x[:len(p_)] += p_
    for i in range(razina):
        t = t_(0.75); f = (784, 988, 1319)[i]; y = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 14)) * np.exp(-t * 7) * ovoj(len(t), 0.002, 0.08)
        a = int((0.05 + 0.075 * i) * SR); x[a:a + len(y)] += 0.45 * y
    return x / np.max(np.abs(x)) * ovoj(n, 0.001, 0.05)


def motoric(sek, f0, f1, takt=11, stane=True):                            # igračka na motor: krene, vozi, uspori
    t = t_(sek); n = len(t); u = t / sek; g = np.sin(np.pi * np.clip(u, 0, 1)) ** 0.5
    x = sum(ton((f0 + (f1 - f0) * g) * k) / k for k in (1, 2, 3, 5)) * (0.7 + 0.3 * np.sin(2 * np.pi * takt * t * (0.8 + 0.2 * g))) + 0.35 * sum_pojas(n, 500, 2600) * g
    return x / np.max(np.abs(x)) * ovoj(n, 0.05, 0.12)


def uzdah_kocnice():                                                      # autobus stane: "pšš"
    n = int(0.42 * SR); t = np.arange(n) / SR; x = sum_pojas(n, 2200, 8000) * np.exp(-t * 9); return x / np.max(np.abs(x)) * ovoj(n, 0.01, 0.1)


def raketa(drhti, leti):                                                  # drhtaj na startu, uzlet, pa zvižduk koji u padu tone; stane kad raketa sleti
    n1 = int(drhti * SR); n = n1 + int(leti * SR); t = np.arange(n) / SR; u = np.clip((t - drhti) / leti, 0, 1); r_ = np.clip(t / drhti, 0, 1)
    sum1 = sum_pojas(n, 90, 900) * (0.35 * r_ * (0.6 + 0.4 * np.sin(2 * np.pi * 24 * t)) * (t < drhti) + (t >= drhti) * (1 - u) ** 0.8)
    sum2 = sum_klizi(500 + 2300 * np.sin(np.pi * np.clip(u * 1.1, 0, 1)), 1.2); sum2 = sum2 / np.max(np.abs(sum2)) * (t >= drhti) * (0.7 - 0.45 * u)
    zv = ton(np.where(u < 0.45, 520 + 1500 * u, 1195 - 1150 * (u - 0.45))) * (t >= drhti) * np.clip(u * 6, 0, 1) * 0.16
    x = sum1 / 1.0 * 0.9 + sum2 * 0.8 + zv; return x / np.max(np.abs(x)) * ovoj(n, 0.02, 0.06)


# ---------------- novo uz EP41 ----------------
def tapka(sek, brzina=8.0, visina=1.0):                                   # tipkanje po mobitelu: meki sitni "tok" prsta po staklu
    n = int(sek * SR); x = np.zeros(n + SR // 10); r = S["rng"]; p = 0.03
    while p < sek - 0.06:
        t = t_(0.06); v = visina * r.uniform(0.9, 1.12)
        y = np.sin(2 * np.pi * (1150 * v + 500 * np.exp(-t * 300)) * t) * np.exp(-t * 95) + 0.35 * np.sin(2 * np.pi * 2450 * v * t) * np.exp(-t * 160)
        i = int(p * SR); x[i:i + len(t)] += y * r.uniform(0.6, 1.0) * ovoj(len(t), 0.0015, 0.01); p += r.uniform(0.6, 1.4) / brzina
    x = x[:n]; return x / np.max(np.abs(x)) * ovoj(n, 0.001, 0.005)


# ---------------- novo uz EP43 (duel) ----------------
def traka(sek, f0, f1, koraka=8):                                         # traka se puni: niz sitnih "tik" koji se penju
    n = int(sek * SR); x = np.zeros(n + SR // 5)
    for i in range(koraka):
        t = t_(0.11); f = f0 * (f1 / f0) ** (i / max(1, koraka - 1)); y = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 38) * ovoj(len(t), 0.002, 0.02)
        k = int(i * sek / koraka * SR); x[k:k + len(t)] += y * (0.7 + 0.3 * i / koraka)
    return x / np.max(np.abs(x))


def netocno():                                                            # krivi odgovor: dva kratka niska "bup-bup", drugi niži
    x = np.zeros(int(0.42 * SR))
    for t0, f in ((0.0, 196), (0.16, 147)):
        t = t_(0.2); y = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(6 * np.pi * f * t)) * np.exp(-t * 15) * ovoj(len(t), 0.004, 0.04)
        k = int(t0 * SR); x[k:k + len(t)] += y
    return x / np.max(np.abs(x))


# ---------------- novo uz EP44 (kviz) ----------------
def dugme(visina=1.0, drzi=0.25):                                         # veliko dugme: dlan ga utisne ("bup" s oprugom), pa se vrati ("klik")
    n = int((drzi + 0.25) * SR); x = np.zeros(n); t = t_(0.2)
    y = np.sin(2 * np.pi * (165 * visina * t + 1.6 * (1 - np.exp(-t * 50)))) * np.exp(-t * 24) + 0.4 * sum_pojas(len(t), 500, 2600) * np.exp(-t * 90) + 0.22 * np.sin(2 * np.pi * 660 * visina * t) * np.exp(-t * 32)
    x[:len(y)] += y * ovoj(len(y), 0.001, 0.03)
    t = t_(0.09); y = (np.sin(2 * np.pi * 980 * visina * t) + 0.5 * sum_pojas(len(t), 900, 4000)) * np.exp(-t * 85); k = int(drzi * SR); x[k:k + len(y)] += 0.3 * y * ovoj(len(y), 0.001, 0.01)
    return x / np.max(np.abs(x))


# ---------------- novo uz EP45 (ured) ----------------
def kotacici(sek):                                                        # uredska stolica se kotrlja: tiho brujanje i sitno klopotanje, ubrza pa uspori
    t = t_(sek); n = len(t); u = t / sek; g = np.sin(np.pi * np.clip(u, 0, 1)) ** 0.8; faza = 2 * np.pi * np.cumsum(9 + 22 * g) / SR
    x = (0.8 * sum_pojas(n, 110, 620) + 0.35 * sum_pojas(n, 900, 2600) * (0.5 + 0.5 * np.sin(faza)) ** 4 + 0.22 * ton(120 + 70 * g)) * g * ovoj(n, 0.03, 0.05)
    return x / np.max(np.abs(x))


# ---------------- novo uz EP46 (kava) ----------------
def srk(sek=0.55):                                                        # gutljaj vruće kave: srkanje koje se penje, pa kratko "glk"
    n = int(sek * SR); t = np.arange(n) / SR; u = t / sek; mj = 0.55 + 0.45 * np.sin(2 * np.pi * (26 + 14 * u) * t + 1.5 * sum_pojas(n, 3, 15))
    y = sum_klizi(1100 + 1500 * u, 3.0); y = (y / np.max(np.abs(y)) + 0.3 * sum_pojas(n, 2500, 6500)) * mj * (0.35 + 0.65 * u) * ovoj(n, 0.08, 0.05)
    g = t_(0.16); glk = ton(230 + 240 * np.clip(g / 0.09, 0, 1) ** 2) * np.exp(-g * 20) * ovoj(len(g), 0.004, 0.04)
    x = np.zeros(n + int(0.09 * SR) + len(g)); x[:n] += 0.75 * y / np.max(np.abs(y)); x[-len(g):] += 0.8 * glk
    return x / np.max(np.abs(x))


def struja(sek=0.42):                                                     # kava proradi: kratko zujanje koje naglo skoči uvis i zaiskri
    t = t_(sek); n = len(t); u = t / sek; f = 170 * (7.0 ** np.clip(u * 1.5, 0, 1)); tr = (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t)) ** 1.5
    x = (0.5 * ton(f) + 0.3 * ton(2 * f) + 0.2 * ton(3 * f)) * (0.35 + 0.65 * tr) * (1 - 0.6 * u) + 0.3 * sum_pojas(n, 3000, 8000) * tr * np.exp(-t * 6)
    return x / np.max(np.abs(x)) * ovoj(n, 0.01, 0.14)


# ---------------- novo uz EP47 (autobus iznutra) ----------------
def bus_iznutra(sek, tocke):                                              # brujanje u kabini; tocke = ((sekunda, brzina 0-1), ...): brzina diže ton i šum ceste, 0 = motor u mjestu
    t = t_(sek); n = len(t); v = np.interp(t, [a for a, _ in tocke], [b for _, b in tocke]); f = 46 + 34 * v
    mot = sum(ton(f * k) / k ** 0.6 for k in (1, 2, 3, 4)) * (0.82 + 0.18 * np.sin(2 * np.pi * 7 * t))
    x = mot * (0.16 + 0.34 * v) + 0.85 * sum_pojas(n, 90, 520) * v + 0.22 * sum_pojas(n, 600, 2200) * v ** 2
    return x / np.max(np.abs(x)) * ovoj(n, 0.15, 0.35)


def kocenje(sek=0.75):                                                    # kočnice zacvile i na kraju popuste
    t = t_(sek); n = len(t); u = t / sek; f = 1450 - 520 * u ** 2 + 22 * np.sin(2 * np.pi * 19 * t)
    x = (0.5 * ton(f) + 0.25 * ton(1.51 * f) + 0.45 * sum_pojas(n, 600, 3500)) * (0.6 + 0.4 * np.sin(2 * np.pi * 33 * t)) * (1 - 0.5 * u)
    return x / np.max(np.abs(x)) * ovoj(n, 0.04, 0.12)


def stup():                                                               # šaka uhvati metalni stup: tup udarac i kratka zvonjava cijevi
    t = t_(0.5); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((412, 0.6, 9), (1130, 0.4, 13), (2210, 0.2, 19)))
    x += 0.8 * ton(130 + 90 * np.exp(-t * 50)) * np.exp(-t * 32) + 0.4 * sum_pojas(len(t), 400, 2500) * np.exp(-t * 80); return x / np.max(np.abs(x)) * ovoj(len(t), 0.001, 0.1)


# ---------------- miks i spajanje ----------------
def zavrsi(izvor, radno, verzija=""):
    """izvor = put unutar Video-MPEG-proba; radno = mapa za WAV. Sprema A_Video_Zvuk/<ime>_zvuk<verzija>.mp4 (oglase u njihovu mapu, npr. A_Video_Zvuk/E24-Oglas-24/) i ispiše mjere iz gotove datoteke."""
    import aud, bpy
    N, mix, soba = S["N"], S["mix"], S["soba"]; ime = os.path.splitext(os.path.basename(izvor))[0]
    mapa = os.path.dirname(izvor); cilj = os.path.join(CILJ, mapa) if "-Oglas-" in mapa else CILJ          # skečevi ostaju u korijenu
    izvor = os.path.join(IZVORI, izvor); izlaz = os.path.join(cilj, ime + "_zvuk" + verzija + ".mp4"); wav = os.path.join(radno, ime + ".wav")
    os.makedirs(radno, exist_ok=True); os.makedirs(cilj, exist_ok=True)
    n_j = int(0.32 * SR); od = np.exp(-np.arange(n_j) / SR * 17)          # mala soba: kratka jeka
    for c in range(2):
        ir = S["rng"].standard_normal(n_j) * od; ir[:int(0.006 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2)); m = N + n_j
        mix[:, c] += np.fft.irfft(np.fft.rfft(soba[:, c], m) * np.fft.rfft(ir, m), m)[:N]
    mix = np.tanh(mix * 1.25); mix *= 10 ** (-2 / 20) / np.max(np.abs(mix)); mix *= ovoj(N, 0.01, 0.08)[:, None]   # vrh -2 dB
    with wave.open(wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())

    scn = bpy.context.scene; st = scn.sequence_editor_create().strips; r = scn.render; f = r.ffmpeg
    v = st.new_movie("Video", izvor, channel=1, frame_start=1)
    if v.frame_final_duration != S["slicica"]: raise SystemExit("Video ima %d sličica, u skripti piše %d" % (v.frame_final_duration, S["slicica"]))
    st.new_sound("Efekti", wav, channel=2, frame_start=1)
    scn.frame_start, scn.frame_end = 1, S["slicica"]; r.fps, r.fps_base = FPS, 1.0
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
    scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"
    r.use_sequencer = True; r.use_compositing = False; im = r.image_settings
    if hasattr(im, "media_type"): im.media_type = "VIDEO"
    im.file_format = "FFMPEG"; im.color_mode = "RGB"
    f.format = "MPEG4"; f.codec = "H264"; f.constant_rate_factor = "PERC_LOSSLESS"; f.ffmpeg_preset = "GOOD"
    f.audio_codec = "AAC"; f.audio_bitrate = 192; f.audio_mixrate = SR; f.audio_channels = "STEREO"
    r.use_file_extension = False; r.filepath = izlaz
    bpy.ops.render.render(animation=True); print("SPOJENO", izlaz)

    d = aud.Sound(izlaz).data(); n = min(len(d), N); a, b = d[:n].mean(1), mix[:n].mean(1)            # mjere iz gotove datoteke
    c = np.fft.irfft(np.fft.rfft(a, 2 * n) * np.conj(np.fft.rfft(b, 2 * n))); k = int(np.argmax(c)); k = k - 2 * n if k > n else k
    dB = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    print("MJERA zvuk %.2f s, video %.2f s, vrh %.2f, RMS %.1f dB, pomak %.1f ms" % (len(d) / SR, S["slicica"] / FPS, np.abs(d).max(), dB(d), k / SR * 1000))
    for im_, kad, sek in S["dog"]:
        i = int((kad - 1) / FPS * SR); x = d[i:i + int(sek * SR)]
        print("MJERA %-22s sl. %5.1f  %5.2f s  RMS %6.1f dB  vrh %.2f" % (im_, kad, (kad - 1) / FPS, dB(x), np.abs(x).max()))
